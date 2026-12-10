// 滚动交接回归（2026-12-10）：PlayBook 页里自己能滑的框——05 Studio 活动页的三栏、06 节的滑动窗（作品详情，页签里的挑战页）——
// 用本机 Chrome 无头真滚轮、真手指拖（Input.dispatchTouchEvent），每一下都记滑前、滑后的整页 scrollY 和框里的 scrollTop。
//   node tests/scroll_handoff.mjs                          （在 portfolio-web/ 下，先 python3 build.py）
//   DIST=别的dist OUT=证据目录 node tests/scroll_handoff.mjs    （量改之前的版本；OUT 下存 JSON 和截图）
//   ONLY=zh 只跑中文页；不设就中英都跑（英文页只跑一部分）
// 要的结果（2026-12-10 试审报告第三节第 1 处：overscroll-behavior:contain 让整页卡住）：
//   1440 滚轮：框里滑到头的那一串滚轮，整页不动（M-11，卡 20261126-005）；停一下再滚，整页动；框在顶上时往上滚，整页直接动。
//   1440 手指：拖到头的那一下整页不动；下一下拖，整页动。
//   390：活动页三栏不在栏里滑、滑动窗不在窗里滑，手指或滚轮落在上面直接滚整页；滑动窗点一下打开整张大图。
// 只用 Node 自带的东西（要 Node ≥ 22）和本机装的 Chrome。退出码：0 = 全过；1 = 有没过的；2 = 跳过（找不到 Chrome），跳过不算通过。
import { spawn } from 'node:child_process';
import { existsSync, mkdtempSync, rmSync, readFileSync, statSync, mkdirSync, writeFileSync } from 'node:fs';
import { createServer } from 'node:http';
import { tmpdir } from 'node:os';
import { join, extname, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(fileURLToPath(new URL('..', import.meta.url)));
const DIST = process.env.DIST ? resolve(process.env.DIST) : join(ROOT, 'dist');
const OUT = process.env.OUT ? resolve(process.env.OUT) : null;
const DEBUG_PORT = Number(process.env.CHROME_DEBUG_PORT) || 9398;
const sleep = ms => new Promise(r => setTimeout(r, ms));
if (OUT) mkdirSync(OUT, { recursive: true });

function findChrome() {
  if (process.env.CHROME) return existsSync(process.env.CHROME) ? process.env.CHROME : null;
  const home = process.env.HOME || process.env.USERPROFILE || '', local = process.env.LOCALAPPDATA || '';
  const list = {
    win32: ['C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe', join(local, 'Google/Chrome/Application/chrome.exe')],
    darwin: ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', join(home, 'Applications/Google Chrome.app/Contents/MacOS/Google Chrome')],
    linux: ['/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium', '/usr/bin/chromium-browser'],
  }[process.platform] || [];
  return list.find(p => p && existsSync(p)) || null;
}

const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.webp': 'image/webp',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.mp4': 'video/mp4', '.webm': 'video/webm', '.gif': 'image/gif' };
function serve() {
  const srv = createServer((req, res) => {
    const p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
    let f = resolve(join(DIST, p));
    if (!f.startsWith(DIST + sep) && f !== DIST) { res.writeHead(403).end(); return; }
    try { if (statSync(f).isDirectory()) f = join(f, 'index.html'); } catch (_) {}
    if (!existsSync(f)) { res.writeHead(404).end('not found'); return; }
    res.writeHead(200, { 'Content-Type': TYPES[extname(f).toLowerCase()] || 'application/octet-stream', 'Cache-Control': 'no-store' });
    res.end(readFileSync(f));
  });
  return new Promise(r => srv.listen(0, '127.0.0.1', () => r(srv)));
}

async function launch(chrome, prof) {
  const proc = spawn(chrome, ['--headless=new', '--disable-gpu', `--remote-debugging-port=${DEBUG_PORT}`, `--user-data-dir=${prof}`,
    '--no-first-run', '--no-default-browser-check', '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' });
  let target;
  for (let i = 0; i < 80 && !target; i++) {
    try { target = (await (await fetch(`http://127.0.0.1:${DEBUG_PORT}/json/list`)).json()).find(t => t.type === 'page'); } catch (_) {}
    if (!target) await sleep(250);
  }
  if (!target) { proc.kill(); throw new Error(`Chrome 没起来（调试端口 ${DEBUG_PORT} 连不上，可能被占用；用环境变量 CHROME_DEBUG_PORT 换一个）`); }
  const ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((r, j) => { ws.addEventListener('open', r); ws.addEventListener('error', j); });
  let id = 0; const pend = new Map(); const errors = [];
  ws.addEventListener('message', e => {
    const m = JSON.parse(e.data);
    if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errors.push('脚本异常 ' + (m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text));
    if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') errors.push('console.error ' + m.params.args.map(a => a.value ?? a.description).join(' '));
  });
  const cmd = (method, params = {}) => new Promise(r => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  const ev = async expr => {
    const r = await cmd('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
    if (r.result?.exceptionDetails) throw new Error('页面里求值出错：' + (r.result.exceptionDetails.exception?.description || r.result.exceptionDetails.text));
    return r.result?.result?.value;
  };
  await cmd('Runtime.enable'); await cmd('Page.enable');
  return {
    ev, cmd, errors,
    async size(w, h, touch) {
      await cmd('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile: w < 768 });
      await cmd('Emulation.setTouchEmulationEnabled', { enabled: touch, maxTouchPoints: touch ? 5 : 0 });
    },
    async go(url) {
      errors.length = 0;
      await cmd('Page.navigate', { url });
      for (let i = 0; i < 150; i++) { await sleep(100); if (await ev(`document.readyState==='complete'`).catch(() => false)) break; }
      await ev('document.fonts.ready.then(()=>1)');
      await sleep(600);
    },
    wheel: (x, y, dy) => cmd('Input.dispatchMouseEvent', { type: 'mouseWheel', x, y, deltaX: 0, deltaY: dy }),
    // 一下手指拖：按下、分 10 步挪 dy（每步 16ms）、停 80ms 再抬起（不甩，免得惯性让结果看运气）
    async drag(x, y, dy) {
      await cmd('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] });
      for (let k = 1; k <= 10; k++) { await sleep(16); await cmd('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x, y: y + dy * k / 10 }] }); }
      await sleep(80);
      await cmd('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
    },
    async tap(x, y) {
      await cmd('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] });
      await sleep(60);
      await cmd('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
    },
    async shot(name, clip) {
      if (!OUT) return;
      const r = await cmd('Page.captureScreenshot', { format: 'jpeg', quality: 85, ...(clip ? { clip: { ...clip, scale: 1 } } : {}) });
      writeFileSync(join(OUT, name + '.jpg'), Buffer.from(r.result.data, 'base64'));
    },
    async close() {
      try { await Promise.race([cmd('Browser.close'), sleep(2000)]); } catch (_) {}
      try { ws.close(); } catch (_) {}
      await sleep(500); try { proc.kill(); } catch (_) {}
    },
  };
}

// ---------- 页面里的框 ----------
// 框怎么找：活动页三栏按 data-col；滑动窗按图名（作品详情不在页签里；挑战页在「发起和管理挑战」页签组的第 3 个页签里，先点开）
const BOXES = {
  'cp-missions': { name: '活动页·任务栏', find: `document.querySelector('[data-studio="campaign"] .cp__col[data-col="missions"]')` },
  'cp-items': { name: '活动页·物品栏', find: `document.querySelector('[data-studio="campaign"] .cp__col[data-col="items"]')` },
  'cp-recipes': { name: '活动页·配方栏', find: `document.querySelector('[data-studio="campaign"] .cp__col[data-col="recipes"]')` },
  'remix-detail': { name: '06 作品详情滑动窗', find: `[...document.querySelectorAll('[data-scroll-shot]')].find(s=>!s.closest('[data-live-panel]'))?.querySelector('.shot-scroll__view')` },
  'remix-page': { name: '06 挑战页滑动窗（页签里）', tab: `document.querySelector('.figtabs [data-live-tab="2"]')`, find: `document.querySelector('.figtabs [data-live-panel="2"] .shot-scroll__view')` },
};

// 把框挪到屏幕中间、框里滑回顶、等 0.9 秒（比 site.js 的 350ms 静止判定长），返回框中心坐标和尺寸
async function prep(page, key) {
  const b = BOXES[key];
  return page.ev(`(async()=>{const wait=ms=>new Promise(r=>setTimeout(r,ms));
    ${b.tab ? `const t=${b.tab}; if(t&&t.getAttribute('aria-pressed')!=='true'){t.click(); await wait(300);}` : ''}
    const box=${b.find}; if(!box) return null;
    const p=box.closest('[data-live-panel]'); if(p&&p.hidden&&!${!!b.tab}) return null;
    box.scrollIntoView({block:'center',behavior:'instant'}); await wait(400);
    box.scrollTop=0; await wait(900);
    const r=box.getBoundingClientRect();
    return {x:Math.round(r.left+r.width/2), y:Math.round(r.top+r.height/2), w:Math.round(r.width), h:Math.round(r.height),
      max:box.scrollHeight-box.clientHeight, Y:Math.round(scrollY), overflow:getComputedStyle(box).overflowY}})()`);
}
const state = (page, key) => page.ev(`(()=>{const b=${BOXES[key].find};return{Y:Math.round(scrollY),st:Math.round(b.scrollTop),max:b.scrollHeight-b.clientHeight,
  ob:getComputedStyle(b).overscrollBehaviorY}})()`);
const settle = async (page, key) => { let last = null; for (let i = 0; i < 30; i++) { await sleep(60); const s = await state(page, key); if (last && s.Y === last.Y && s.st === last.st) return s; last = s; } return last; };

const results = [];
function check(where, name, ok, detail) { results.push({ where, name, ok: !!ok, detail }); }

// 滚轮：一串（每 50ms 一下，每下 100）滚到框底，再多滚 6 下 → 整页不该动；停 0.8 秒再滚 4 下 → 整页该动。
// 再来一遍从框顶往上滚 3 下 → 整页该往上动（框在顶上，往上没得滑）。
async function wheelTest(page, where, key, phone) {
  const g = await prep(page, key);
  if (!g) { check(where, `${BOXES[key].name}：找到框`, false, '页面上没找到'); return null; }
  const log = [];
  await page.cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x: g.x, y: g.y });
  const s0 = await state(page, key); log.push({ 步: '开始', ...s0 });
  let n = 0, extra = 0, reached = false;
  for (; n < 80; n++) {
    await page.wheel(g.x, g.y, 100); await sleep(50);
    const s = await state(page, key);
    if (!reached && (s.st >= s.max - 1)) reached = true;
    if (reached && ++extra > 6) break;
    if (!reached && s.Y !== s0.Y && phone) break;   // 手机宽：框不在框里滑，第一下就该滚整页
  }
  const sA = await settle(page, key); log.push({ 步: `一串滚轮 ${n + 1} 下（到框底后又滚 ${Math.max(0, extra - 1)} 下）`, ...sA });
  await sleep(800);
  for (let k = 0; k < 4; k++) { await page.wheel(g.x, g.y, 100); await sleep(50); }
  const sB = await settle(page, key); log.push({ 步: '停 0.8 秒，再滚 4 下', ...sB });
  // 往上：回到同一位置、框滑回顶，往上滚 3 下
  const g2 = await prep(page, key);
  await page.cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x: g2.x, y: g2.y });
  const sC0 = await state(page, key); log.push({ 步: '重新摆好，框在顶上', ...sC0 });
  for (let k = 0; k < 3; k++) { await page.wheel(g2.x, g2.y, -100); await sleep(50); }
  const sC = await settle(page, key); log.push({ 步: '往上滚 3 下', ...sC });
  if (phone) {
    check(where, `${BOXES[key].name}：手机宽框里不滑，滚轮直接滚整页`, sA.st === 0 && sA.Y > s0.Y, `框 ${s0.st}→${sA.st}，整页 ${s0.Y}→${sA.Y}`);
  } else {
    check(where, `${BOXES[key].name}：滚到框底的那一串不带整页`, reached && sA.Y === s0.Y, `框 ${s0.st}→${sA.st}/${sA.max}，整页 ${s0.Y}→${sA.Y}`);
    check(where, `${BOXES[key].name}：停一下再滚，整页动`, sB.Y - sA.Y >= 100, `整页 ${sA.Y}→${sB.Y}`);
  }
  check(where, `${BOXES[key].name}：框在顶上往上滚，整页往上动`, sC0.Y - sC.Y >= 100, `整页 ${sC0.Y}→${sC.Y}`);
  return { 输入: '滚轮', 框: BOXES[key].name, 框尺寸: `${g.w}×${g.h}`, 框里能滑: g.max, overflow: g.overflow, 记录: log };
}

// 手指：一下一下往上拖（每下拖框高的 60%，最多 160px；两下之间隔 250ms），直到整页动了再多拖一下。
async function touchTest(page, where, key, phone) {
  const g = await prep(page, key);
  if (!g) { check(where, `${BOXES[key].name}：找到框`, false, '页面上没找到'); return null; }
  const log = [];
  const dy = -Math.min(Math.round(g.h * 0.6), 160), y = Math.round(g.y + Math.abs(dy) / 2);
  let prev = await state(page, key); log.push({ 步: '开始', ...prev });
  let reachedAt = 0, pageMovedAt = 0, stuckAfterEnd = 0, endDragMovedPage = false;
  for (let k = 1; k <= 14; k++) {
    await page.drag(g.x, y, dy);
    const s = await settle(page, key);
    log.push({ 步: `第 ${k} 下拖 ${dy}px`, ...s });
    const wasAtEnd = prev.st >= prev.max - 1;
    if (!reachedAt && s.st >= s.max - 1 && s.max > 0) { reachedAt = k; if (s.Y !== prev.Y) endDragMovedPage = true; }
    if (s.Y !== prev.Y && !pageMovedAt) pageMovedAt = k;
    if (wasAtEnd && s.Y === prev.Y) stuckAfterEnd++;
    prev = s;
    if (pageMovedAt && k >= pageMovedAt + 1) break;
    await sleep(250);
  }
  if (phone) {
    check(where, `${BOXES[key].name}：手机宽框里不滑，第一下拖就滚整页`, pageMovedAt === 1 && log[1].st === 0, `第 ${pageMovedAt || '—'} 下整页才动；第 1 下框 0→${log[1].st}`);
  } else {
    check(where, `${BOXES[key].name}：拖到框底的那一下不带整页`, reachedAt && !endDragMovedPage, `第 ${reachedAt || '—'} 下到框底`);
    check(where, `${BOXES[key].name}：框到底以后下一下拖，整页动`, reachedAt && pageMovedAt === reachedAt + 1 && stuckAfterEnd === 0,
      `第 ${pageMovedAt || '—'} 下整页才动；到底以后白拖 ${stuckAfterEnd} 下`);
  }
  return { 输入: '手指', 框: BOXES[key].name, 框尺寸: `${g.w}×${g.h}`, 框里能滑: g.max, overflow: g.overflow, 记录: log };
}

// 手机宽：滑动窗点一下打开整张大图（灯箱里是 data-full 那张 2400 宽的），关掉回到原处
async function tapTest(page, where, key) {
  const g = await prep(page, key);
  if (!g) return null;
  const hint = await page.ev(`(()=>{const f=${BOXES[key].find}.closest('figure');const h=f.querySelector('.frame-label .shot-scroll__hint')||f.querySelector('.shot-scroll__hint');return h?h.innerText.trim():''})()`);
  const Y0 = await page.ev('Math.round(scrollY)');
  await page.tap(g.x, g.y); await sleep(700);
  const lb = await page.ev(`(()=>{const d=document.querySelector('dialog.lightbox');const i=d&&d.querySelector('img');return{open:!!(d&&d.open),src:i?i.getAttribute('src'):'',w:i?Math.round(i.getBoundingClientRect().width):0}})()`);
  await page.shot(`${where}-${key}-点开大图`.replace(/[\\/:*?"<>| ]/g, '_'));
  await page.ev(`document.querySelector('dialog.lightbox')?.close()`); await sleep(300);
  const Y1 = await page.ev('Math.round(scrollY)');
  check(where, `${BOXES[key].name}：提示写「点开看整张」类`, /点开|Tap/.test(hint), `提示「${hint}」`);
  check(where, `${BOXES[key].name}：点一下打开整张大图`, lb.open && /\/assets\/work\/playbook\/studio-remix-[a-z-]+\.webp(\?v=[0-9a-f]+)?$/.test(lb.src), `灯箱 ${lb.open ? '开了' : '没开'}，图 ${lb.src}，显示宽 ${lb.w}`);
  check(where, `${BOXES[key].name}：关掉大图回到原处`, Math.abs(Y1 - Y0) <= 2, `整页 ${Y0}→${Y1}`);
  return { 输入: '点一下', 框: BOXES[key].name, 提示: hint, 灯箱: lb, 整页: [Y0, Y1] };
}

// 截图的 clip 是按整页算的（不是按窗口），所以坐标要加上 scrollX / scrollY。
// 字：滑动窗的提示胶囊按屏宽只显示一句（宽屏「可上下滑动」、手机「点开看整张」），不重影、不折行、不出框；
// 活动页侧边卡「三栏各自滑」那条只在宽屏有（手机三栏不在栏里滑）。截近景图（卡 20261210-012 Gemini 初审要的）。
const HINT = { zh: ['可上下滑动', '点开看整张'], en: ['Scroll to see more', 'Tap to see it all'] };
const COLS_TIP = { zh: '三栏各自滑', en: 'scroll on their own' };
async function copyTest(page, where, lang, phone) {
  const out = {};
  const [swipe, tap] = HINT[lang], want = phone ? tap : swipe;
  for (const key of ['remix-detail', 'remix-page']) {
    const g = await prep(page, key);
    if (!g) { check(where, `${BOXES[key].name}：找到框`, false, '页面上没找到'); continue; }
    const h = await page.ev(`(()=>{const v=${BOXES[key].find};const f=v.closest('figure');const h=f.querySelector('.frame-label .shot-scroll__hint')||f.querySelector('.shot-scroll__hint');
      if(!h) return null; const r=h.getBoundingClientRect(), fr=f.getBoundingClientRect(), vr=v.getBoundingClientRect();
      const lh=parseFloat(getComputedStyle(h).fontSize)*1.2+16;
      return {text:h.innerText.trim(), shown:[...h.children].filter(c=>getComputedStyle(c).display!=='none').length, op:+getComputedStyle(h).opacity,
        r:{x:Math.round(r.left),y:Math.round(r.top),w:Math.round(r.width),h:Math.round(r.height)}, lh:Math.round(lh),
        inside:r.left>=fr.left-1&&r.right<=fr.right+1, clip:{x:Math.max(0,Math.round(fr.left+scrollX)),y:Math.round(scrollY+Math.max(0,Math.min(r.top,vr.top)-12)),
        w:Math.round(Math.min(fr.width,innerWidth)),h:Math.round(Math.min(vr.bottom,innerHeight)-Math.max(0,Math.min(r.top,vr.top)-12))}}})()`);
    if (!h) { check(where, `${BOXES[key].name}：有提示胶囊`, false, '没找到'); continue; }
    check(where, `${BOXES[key].name}：提示只显示一句「${want}」`, h.text === want && h.shown === 1 && h.op > 0.5, `显示「${h.text}」，可见 ${h.shown} 句，不透明度 ${h.op}`);
    check(where, `${BOXES[key].name}：提示一行、不出框`, h.r.h <= h.lh && h.inside, `胶囊 ${h.r.w}×${h.r.h}（一行上限 ${h.lh}），${h.inside ? '在图框里' : '出了图框'}`);
    await page.shot(`${where}-${key}-提示近景`.replace(/[\\/:*?"<>| ]/g, '_'), { x: h.clip.x, y: h.clip.y, width: h.clip.w, height: Math.max(40, Math.min(h.clip.h, 420)) });
    out[key] = h.text;
  }
  const how = await page.ev(`(()=>{const s=document.querySelector('[data-studio="campaign"]');const ol=s&&s.querySelector('ol.studio__how');if(!ol) return null;
    ol.scrollIntoView({block:'center',behavior:'instant'});
    const vis=[...ol.children].filter(li=>getComputedStyle(li).display!=='none').map(li=>li.innerText.trim());
    const r=ol.closest('div').getBoundingClientRect();
    return {vis, clip:{x:Math.max(0,Math.round(r.left+scrollX)),y:Math.round(scrollY+Math.max(0,r.top)),w:Math.round(Math.min(r.width,innerWidth)),h:Math.round(Math.min(r.height,innerHeight-Math.max(0,r.top)))}}})()`);
  if (!how) { check(where, '活动页侧边卡：找到操作提示', false, '没找到'); return out; }
  await sleep(300);
  const tip = how.vis.some(t => t.includes(COLS_TIP[lang]));
  check(where, phone ? '活动页侧边卡：手机上不写「三栏各自滑」' : '活动页侧边卡：宽屏写「三栏各自滑」', phone ? !tip && how.vis.length === 2 : tip && how.vis.length === 3,
    `显示 ${how.vis.length} 条：${how.vis.join(' / ')}`);
  await page.shot(`${where}-活动页侧边卡-提示近景`.replace(/[\\/:*?"<>| ]/g, '_'), { x: how.clip.x, y: how.clip.y, width: how.clip.w, height: Math.max(40, how.clip.h) });
  out.活动页提示 = how.vis;
  return out;
}

const chrome = findChrome();
if (!chrome) { console.log('跳过：找不到 Chrome。这不算通过。'); process.exit(2); }
const srv = await serve();
const BASE = `http://127.0.0.1:${srv.address().port}`;
const prof = mkdtempSync(join(tmpdir(), 'scroll-handoff-'));
const page = await launch(chrome, prof);
const report = { dist: DIST, 时间: new Date().toISOString(), 测了: [] };
try {
  const langs = process.env.ONLY === 'zh' ? ['zh'] : ['zh', 'en'];
  for (const lang of langs) {
    const url = `${BASE}${lang === 'en' ? '/en' : ''}/work/playbook/`;
    const keys = lang === 'zh' ? Object.keys(BOXES) : ['cp-items', 'remix-detail'];
    for (const [w, h] of [[1440, 900], [390, 844]]) {
      const phone = w < 768;
      // 滚轮（不开触屏模拟）
      await page.size(w, h, false); await page.go(url);
      report.测了.push({ 页: lang, 宽: w, 输入: '看字', ...(await copyTest(page, `${lang} ${w}`, lang, phone)) });
      await page.go(url);
      for (const key of keys) {
        const where = `${lang} ${w}`;
        const r = await wheelTest(page, where, key, phone);
        if (r) report.测了.push({ 页: lang, 宽: w, ...r });
      }
      // 手指（开触屏模拟）
      await page.size(w, h, true); await page.go(url);
      for (const key of keys) {
        const where = `${lang} ${w}`;
        const r = await touchTest(page, where, key, phone);
        if (r) report.测了.push({ 页: lang, 宽: w, ...r });
        if (phone && key.startsWith('remix')) { const t = await tapTest(page, where, key); if (t) report.测了.push({ 页: lang, 宽: w, ...t }); }
      }
      check(`${lang} ${w}`, '控制台 0 条报错', page.errors.length === 0, page.errors.slice(0, 3).join(' | '));
    }
  }
} finally {
  await page.close(); srv.close();
  try { rmSync(prof, { recursive: true, force: true }); } catch (_) {}
}
report.结果 = results;
if (OUT) writeFileSync(join(OUT, 'scroll_handoff.json'), JSON.stringify(report, null, 1));
const bad = results.filter(r => !r.ok);
for (const r of results) console.log(`${r.ok ? '过 ' : '没过'}  ${r.where}  ${r.name}  ${r.detail || ''}`);
console.log(`\n${results.length} 项，没过 ${bad.length} 项${OUT ? `；记录在 ${OUT}` : ''}`);
process.exit(bad.length ? 1 : 0);
