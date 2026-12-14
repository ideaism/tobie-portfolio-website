// 中文章节页真浏览器验收。先构建，再运行 node tests/story_nav.mjs。
// OUT=目录 时保存截图和 report.json。退出码 0 全过，1 有失败，2 未能启动。
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { findChrome, serve, launch } from './browser_regress.mjs';

const ROOT = fileURLToPath(new URL('..', import.meta.url));
const OUT = process.env.OUT ? resolve(process.env.OUT) : null;
const PORT = Number(process.env.CHROME_DEBUG_PORT) || 9402;
const SIZES = [[1440,900], [1220,900], [1100,900], [1080,900], [1060,900], [768,1024], [760,1000], [390,844], [360,780]];
const IDS = ['overview', 'challenge', 'mechanism', 'decisions', 'outcome', 'reflection'];
const NAMES = ['全部作品', '项目概述', '设计挑战', '用户与产品机制', '关键发现与设计决策', '最终设计与项目成果', '个人复盘', '回到顶部'];
const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));
const report = { port: PORT, results: [], screenshots: [] };
let page, width, height, mobile, url;

function check(name, ok, data) {
  report.results.push({ width, height, name, ok: !!ok, data });
  console.log(`${width}×${height}  ${ok ? '过' : '没过'}  ${name}`, ok ? '' : JSON.stringify(data));
}

async function command(method, params) {
  const reply = await page.cmd(method, params);
  if (reply.error) throw new Error(`${method} 执行失败：${reply.error.message}`);
  return reply.result;
}

// 函数在页面中执行，参数用 JSON 传递。
const evaluate = (fn, ...args) => page.ev(`(${fn})(...${JSON.stringify(args)})`);
const link = id => `.st-side a[href="#${id}"]:not([data-top])`;

async function shot(name) {
  if (!OUT) return;
  const file = width + '-' + name + '.png';
  const { data } = await command('Page.captureScreenshot', { format: 'png' });
  writeFileSync(join(OUT, file), Buffer.from(data, 'base64'));
  report.screenshots.push(file);
}

async function openPage(hash = '') {
  // 先离开原文档，确保再次打开带锚点的地址时真的重新加载。
  await page.go('about:blank');
  await page.go(url + hash);
  await sleep(300);
  if (await page.ev('location.href') !== url + hash) throw new Error('未能打开指定页面 ' + url + hash);
}

function checkErrors(label) {
  const errors = page.logs.filter(entry => entry.err);
  check(label + '控制台没有报错', errors.length === 0, errors);
}

async function point(selector) {
  return evaluate(sel => {
    const el = document.querySelector(sel);
    const r = el.getBoundingClientRect();
    const x = Math.round(r.left + r.width / 2), y = Math.round(r.top + r.height / 2);
    if (!el.contains(document.elementFromPoint(x, y))) throw new Error('点不到元素中心 ' + sel);
    return { x, y };
  }, selector);
}

const touch = (type, ...touchPoints) => command('Input.dispatchTouchEvent', { type, touchPoints });
const mouse = (type, params) => command('Input.dispatchMouseEvent', { type, ...params });
const wheel = deltaY => mouse('mouseWheel', { x: 8, y: Math.round(height / 2), deltaX: 0, deltaY });

async function click(xy) {
  if (mobile) {
    await touch('touchStart', xy);
    await sleep(40);
    await touch('touchEnd');
  } else {
    await mouse('mouseMoved', xy);
    const button = { ...xy, button: 'left', clickCount: 1 };
    await mouse('mousePressed', button);
    await mouse('mouseReleased', button);
  }
}

async function key(name) {
  const code = { Tab: 9, Escape: 27, ArrowLeft: 37, ArrowRight: 39 }[name];
  for (const type of ['keyDown', 'keyUp']) {
    await command('Input.dispatchKeyEvent', { type, key: name, code: name, windowsVirtualKeyCode: code });
  }
}

async function drag() {
  const x = 24, y = Math.round(height * 0.75);
  await touch('touchStart', { x, y });
  for (let n = 1; n <= 8; n++) {
    await sleep(16);
    await touch('touchMove', { x, y: y - n * 40 });
  }
  await sleep(120); // 停稳再抬指，避免惯性跨章。
  await touch('touchEnd');
}

async function layoutChecks() {
  const r = await evaluate(() => {
    const nav = document.querySelector('.st-side'), box = nav.getBoundingClientRect();
    const bar = document.querySelector('.topbar').getBoundingClientRect();
    const buttons = [...nav.querySelectorAll('a')].filter(a => a.getClientRects().length);
    const mainEl = document.querySelector('main'), main = mainEl.getBoundingClientRect(), ms = getComputedStyle(mainEl);
    // 内容一栏最宽 940 指的是去掉左右内边距以后的宽度（≤1080 时 main 自带左右各 20）
    const content = main.width - parseFloat(ms.paddingLeft) - parseFloat(ms.paddingRight);
    return { viewport: innerWidth, page: document.documentElement.scrollWidth, height: innerHeight,
      bar: bar.bottom, top: box.top, bottom: box.bottom, left: box.left, right: box.right, width: box.width,
      mainLeft: main.left, mainWidth: content, fixed: getComputedStyle(nav).position === 'fixed',
      visible: getComputedStyle(nav).visibility === 'visible' && +getComputedStyle(nav).opacity === 1,
      scrollable: nav.scrollWidth <= nav.clientWidth || ['auto','scroll'].includes(getComputedStyle(nav).overflowX),
      hasTop: !!nav.querySelector('[data-top]').getClientRects().length,
      buttons: buttons.map(a => [a.offsetWidth, a.offsetHeight]) };
  });
  check('指定宽度，页面无横向滚动条', r.viewport === width && r.page <= width && r.mainWidth <= 940, r);
  if (width > 1080) {
    check('侧栏固定，位于顶栏下方并垂直居中', r.fixed && r.visible && r.left === 24 && r.width === 232 &&
      r.top >= r.bar && r.right < r.mainLeft && Math.abs(r.top + r.bottom - r.bar - r.height) <= 1 &&
      r.buttons.length === 8 && r.hasTop, r);
  } else {
    check('底部条不出界，可横滑，按钮至少 44×44', r.fixed && r.visible && !r.hasTop &&
      r.bottom <= r.height - 14 && r.bottom >= r.height - 80 && r.left >= 0 && r.right <= r.viewport &&
      Math.abs(r.left + r.right - r.viewport) <= 1 && r.scrollable &&
      r.buttons.length === 7 && r.buttons.every(([w,h]) => w >= 44 && h >= 44), r);
  }
}

// 从各章的实际位置独立算出当前章，记录每一步，包括最后一段页脚。
function reading() {
  const sections = [...document.querySelectorAll('.st-sec')];
  const tops = sections.map(s => s.getBoundingClientRect().top);
  const end = document.querySelector('main').getBoundingClientRect().bottom;
  const crossed = tops.findLastIndex(y => y <= innerHeight * 0.35);
  const expected = end <= innerHeight ? sections.at(-1).id : sections[Math.max(0, crossed)].id;
  const active = [...document.querySelectorAll('.st-side a.on')];
  const aria = [...document.querySelectorAll('.st-side a[aria-current]')];
  return { scrollY, tops, end, expected, current: active.length === 1 ? active[0].hash.slice(1) : null,
    aria: aria.length === 1 && aria[0] === active[0] && aria[0].getAttribute('aria-current') === 'true',
    atEnd: scrollY + innerHeight >= document.documentElement.scrollHeight - 1 };
}

async function scrollChecks() {
  const steps = [await evaluate(reading)];
  let stuck = 0;
  while (!steps.at(-1).atEnd && steps.length < 80 && stuck < 3) {
    if (mobile) await drag();
    else await wheel(320);
    let last = -1;
    for (let i = 0; i < 24; i++) {
      await sleep(50);
      const y = await page.ev('scrollY');
      if (y === last) break;
      last = y;
    }
    const state = await evaluate(reading);
    stuck = state.scrollY === steps.at(-1).scrollY ? stuck + 1 : 0;
    steps.push(state);
  }
  const seen = [...new Set(steps.map(s => s.current))];
  check(mobile ? '手指逐次上拖至页底，逐步核对高亮' : '滚轮逐次滚到页底，逐步核对高亮',
    steps[0].scrollY <= 1 && steps.at(-1).atEnd && steps.every(s => s.expected === s.current && s.aria), steps);
  check('六章依次亮过', seen.join() === IDS.join(), seen);
  await sleep(350);
  const end = await evaluate(() => {
    const nav = document.querySelector('.st-side');
    return { away: nav.classList.contains('is-away'), visibility: getComputedStyle(nav).visibility,
      inert: nav.inert, pointer: getComputedStyle(nav).pointerEvents };
  });
  check('进入页脚后导航隐藏且不能交互', end.away && end.visibility === 'hidden' && end.inert && end.pointer === 'none', end);
}

function landing(id) {
  const bar = document.querySelector('.topbar').getBoundingClientRect();
  const kicker = document.querySelector('#' + id + ' .st-kicker').getBoundingClientRect();
  return { scrollY, gap: kicker.top - bar.bottom, hash: location.hash, focus: document.activeElement.id,
    current: document.querySelector('.st-side a.on[aria-current="true"]')?.hash, page: document.documentElement.scrollWidth };
}

function landed(r, id, hash = '#' + id) {
  return (id === 'overview' ? r.scrollY <= 1 : Math.abs(r.gap - 24) <= 1) &&
    r.current === '#' + id && r.hash === hash && r.page <= width;
}

async function clickChecks() {
  for (const id of IDS) {
    await click(await point(link(id)));
    await sleep(1400);
    const r = await evaluate(landing, id);
    check('点按 #' + id + ' 的落点、高亮、地址和焦点', landed(r, id) && r.focus === id, r);
    if (id === 'decisions') await shot('decisions');
  }
}

async function interruptCheck() {
  await page.ev("window.scrollTo({top:0,behavior:'instant'})");
  await sleep(400);
  const target = (await evaluate(landing, 'reflection')).gap - 24;
  await click(await point(link('reflection')));
  await sleep(200);
  const moving = await page.ev('scrollY');
  if (mobile) await click({ x: 8, y: Math.round(height / 2) });
  else await wheel(64);
  await sleep(100);
  const first = await page.ev('scrollY');
  await sleep(500);
  const second = await page.ev('scrollY');
  check('动画开始后打断，100ms 和 600ms 的位置相差不到 5px',
    moving > 0 && Math.abs(first - second) < 5 && target - second > height, { target, moving, first, second });
}

function viewer() {
  const box = document.querySelector('.st-box'), view = box.querySelector('.st-box__view');
  const img = view.querySelector('img');
  return { open: box.open, src: img?.src, caption: box.querySelector('.st-box__caption').textContent,
    count: box.querySelector('.st-box__count').textContent, scrollTop: view.scrollTop,
    long: view.scrollHeight > view.clientHeight, prev: box.querySelector('[data-prev]').disabled,
    next: box.querySelector('[data-next]').disabled, locked: getComputedStyle(document.body).overflowY === 'hidden',
    focus: document.activeElement === document.querySelector('#decisions [data-st-zoom]') };
}

async function zoomChecks(label) {
  const images = await evaluate(() => {
    const buttons = [...document.querySelectorAll('#decisions [data-st-zoom]')];
    buttons[0].scrollIntoView({ block: 'center', behavior: 'instant' });
    return buttons.map(b => ({ src: b.querySelector('img').src, caption: b.closest('figure').querySelector('figcaption').textContent }));
  });
  await sleep(400);
  await click(await point('#decisions [data-st-zoom]'));
  await sleep(200);
  const first = await evaluate(viewer);
  check(label + '打开第 04 章第一张长图，图注正确且从顶部开始',
    first.open && first.src === images[0].src && first.caption === images[0].caption && first.count === '1 / 5' &&
    first.locked && first.prev && !first.next && first.long && !first.scrollTop, first);
  await key('ArrowRight');
  await sleep(100);
  const second = await evaluate(viewer);
  check(label + '右方向键切换到第二张', second.open && second.src === images[1].src &&
    second.caption === images[1].caption && second.count === '2 / 5' && !second.prev && !second.next, second);
  await key('Escape');
  await sleep(150);
  const closed = await evaluate(viewer);
  check(label + 'Esc 关闭，焦点回到第一张图', !closed.open && !closed.locked && closed.focus, closed);
}

async function reducedChecks() {
  await page.reduce(true);
  try {
    await click(await point(link('decisions')));
    await sleep(50);
    const r = await evaluate(landing, 'decisions');
    check('减少动态效果时，50ms 内到达第 04 章', landed(r, 'decisions'), r);
    if (width > 1080) {
      await click(await point('.st-side [data-top]'));
      await sleep(50);
      const top = await evaluate(landing, 'overview');
      check('回到顶部同时清除地址中的井号', landed(top, 'overview', '') && top.focus === 'overview', top);
    }
  } finally {
    await page.reduce(false);
  }
}

async function hashChecks() {
  for (const [hash, id] of [['#decisions', 'decisions'], ['#try', 'outcome']]) {
    await openPage(hash);
    const r = await evaluate(landing, id);
    check('带 ' + hash + ' 打开后落到 #' + id, landed(r, id, hash), r);
    checkErrors(hash + ' ');
  }
  await page.ev("location.hash='#mechanism'");
  await sleep(400);
  const changed = await evaluate(landing, 'mechanism');
  check('切换井号后重新定位', landed(changed, 'mechanism'), changed);
  checkErrors('切换井号后');
}

async function accessibilityChecks() {
  const { nodes } = await command('Accessibility.getFullAXTree');
  const byId = new Map(nodes.map(n => [n.nodeId, n]));
  const nav = nodes.find(n => n.role.value === 'navigation' && n.name?.value === '本页章节');
  const names = [];
  function collect(node) {
    if (!node) return;
    if (node.role.value === 'link') names.push(node.name?.value);
    else for (const id of node.childIds || []) collect(byId.get(id));
  }
  collect(nav);
  const expected = mobile ? NAMES.slice(0, -1) : NAMES;
  // Chrome 的可访问性树提供读屏名字，aria-current 另从实际链接上读取。
  const current = await evaluate(() => [...document.querySelectorAll('.st-side a[aria-current]')].map(a =>
    [a.hash, a.getAttribute('aria-current'), a.classList.contains('on')]));
  check('读屏名字和顺序与章节一致，仅当前章有 aria-current',
    names.join() === expected.join() && current.length === 1 && current[0][0] === '#overview' &&
    current[0][1] === 'true' && current[0][2], { names, current });
}

function focusState() {
  const el = document.activeElement, r = el.getBoundingClientRect(), cs = getComputedStyle(el);
  const x = (Math.max(0, r.left) + Math.min(innerWidth, r.right)) / 2;
  const top = Math.max(0, r.top), bottom = Math.min(innerHeight, r.bottom);
  const visible = top < bottom && x >= 0 && x < innerWidth && cs.visibility === 'visible' && +cs.opacity > 0 &&
    [0.25, 0.5, 0.75].some(k => el.contains(document.elementFromPoint(x, top + k * (bottom - top))));
  const ring = cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0 || cs.boxShadow !== 'none';
  return { element: el.tagName, label: el.getAttribute('aria-label') || el.textContent.trim().slice(0, 24),
    index: [...document.querySelectorAll('a,button')].indexOf(el), visible, ring, outline: cs.outline,
    shadow: cs.boxShadow, top: r.top, left: r.left, scrollY };
}

async function tabChecks() {
  // 手机上收起的菜单链接和「回到顶部」不进入 Tab 序列。
  const order = await evaluate(() => {
    const controls = [...document.querySelectorAll('a,button')];
    return ['.skip', '.topbar a,.topbar button', '.st-side a', '.st-main [data-st-zoom]', '.st-end a'].map(sel =>
      [...document.querySelectorAll(sel)].filter(el => el.getClientRects().length && getComputedStyle(el).visibility === 'visible')
        .map(el => controls.indexOf(el)));
  });
  const steps = [];
  for (const expected of order.flat()) {
    await key('Tab');
    let state;
    for (let i = 0; i < 22; i++) {
      await sleep(50);
      state = await evaluate(focusState);
      if (state.visible && state.ring) break;
    }
    steps.push({ expected, ...state });
  }
  check('Tab 从跳转链接、顶栏、章节导航依次到正文图片和页尾，逐项检查可见性和焦点框',
    order[0].length === 1 && order[1].length > 0 && order[2].length === (mobile ? 7 : 8) &&
    order[3].length === 16 && order[4].length === 2 && steps.every(s => s.index === s.expected && s.visible && s.ring),
    steps);
}

async function themeChecks() {
  const original = await page.ev("document.getElementById('st-theme').textContent");
  try {
    for (const name of ['agent-matrix', 'smt']) {
      const css = execFileSync('python3', ['-c', 'import story,sys; print(story.theme_css(story.SAMPLE_THEMES[sys.argv[1]]))', name],
        { cwd: ROOT, encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
      const colors = await evaluate(style => {
        document.getElementById('st-theme').textContent = style;
        return [getComputedStyle(document.body).backgroundColor, getComputedStyle(document.querySelector('.st-main')).color];
      }, css);
      const expected = name === 'agent-matrix' ? ['rgb(14, 23, 22)', 'rgb(230, 239, 236)'] : ['rgb(243, 245, 250)', 'rgb(15, 27, 61)'];
      check('换主题 ' + name + ' 的底色和文字色', colors.join() === expected.join(), colors);
      await sleep(350);
      await shot(name);
    }
  } finally {
    await evaluate(css => { document.getElementById('st-theme').textContent = css; }, original);
  }
}

async function runSize() {
  mobile = width <= 390;
  await page.size({ w: width, h: height, mobile });
  await page.reduce(false);
  await openPage();
  await layoutChecks();
  await shot('top');
  await scrollChecks();
  await zoomChecks('滚动后');
  await clickChecks();
  await zoomChecks('点按后');
  await interruptCheck();
  const extra = width === 1440 || width === 390;
  if (extra) await reducedChecks();
  checkErrors('章节导航和看图后');
  if (!extra) return;
  await hashChecks();
  await openPage();
  await accessibilityChecks();
  if (width === 1440) await themeChecks();
  await tabChecks();
  checkErrors('键盘及读屏检查后');
}

function skip(reason) {
  report.skipped = reason;
  console.log('跳过：' + reason + '。这不算通过。');
  return 2;
}

async function run() {
  if (typeof WebSocket === 'undefined') return skip('需要自带 WebSocket 的 Node 22 或更高版本');
  const chrome = findChrome();
  if (!chrome) return skip('找不到 Chrome');
  if (!existsSync(join(ROOT, 'dist/work/playbook/index.html'))) throw new Error('缺少中文案例页，请先构建');
  let server, profile;
  try {
    server = await serve();
    url = `http://127.0.0.1:${server.address().port}/work/playbook/`;
    profile = mkdtempSync(join(tmpdir(), 'story-nav-'));
    page = await launch(chrome, profile, PORT);
    for ([width, height] of SIZES) {
      try {
        await runSize();
      } catch (error) {
        check('本宽度验收脚本执行完毕', false, error.stack);
        checkErrors('中断前');
      }
    }
  } catch (error) {
    if (!page && (['EPERM', 'EACCES', 'ENOENT'].includes(error.code) || error.message.startsWith('Chrome 没起来'))) {
      return skip('本地服务器或 Chrome 无法启动，' + error.message);
    }
    throw error;
  } finally {
    if (page) await page.close();
    if (server) server.close();
    if (profile) rmSync(profile, { recursive: true, force: true, maxRetries: 3 });
  }
  const failures = report.results.filter(r => !r.ok);
  console.log(`共 ${report.results.length} 项，没过 ${failures.length} 项。`);
  return failures.length ? 1 : 0;
}

if (OUT) mkdirSync(OUT, { recursive: true });
try {
  process.exitCode = await run();
} catch (error) {
  report.error = error.stack;
  console.error('验收脚本出错', error.stack);
  process.exitCode = 1;
} finally {
  if (OUT) writeFileSync(join(OUT, 'report.json'), JSON.stringify(report, null, 2));
}
