// 真浏览器回归（2026-12-09）：本机 Chrome 无头跑首页 + 5 个案例页，中英 × 1440 / 390。先 python3 build.py 再跑：
//   node tests/browser_regress.mjs            （在 portfolio-web/ 下）
// 查什么：
//   1. 每一页 0 条控制台报错（脚本异常、console.error、浏览器 Log 里的 error；warn 只列出来不算失败）；
//   2. 首页往下滚以后：作品叠卡、图带、关于、课程与实验的巨字都出来了（1440×900 上还要真的叠起来：.can-stack + sticky）；
//      口味第 3、4、6、8 件（2026-12-09）的样子：卡片淡边、巨字上亮下暗（白底 HOW I WORK 不变）、EXPLORATIONS 在栏里、图带两头渐隐；
//   3. 中文 PlayBook 查章节导航和宽度（storyChecks），其余案例页查壳：顶栏吸顶、浅色纸有圆角（1440 是 60px，390 是 28px）、巨字不出栏、整页没有横向滚动条；
//      顶栏（2026-12-14 顶栏统一，取代原来的胶囊 .is-pill）：首页和案例页同一个顶栏，页面顶部、中间、底部三块深色玻璃的位置、大小、颜色一样，
//      导航胶囊在视口正中；案例页「作品」亮，首页按滚到的区亮；手机菜单四种关法；案例页滚到中间按 Tab 进顶栏 scrollY 不变（中文 PlayBook 也查顶栏和菜单）；
//   4. 开「减少动态效果」：首页和案例页不滚也全部看得见（没有停在透明的东西），也不叠卡、字全亮。
//   5. 首屏 2.5D 形象（卡 20261210-003）：能开 WebGL2 就画出来、图片藏起来、画布和图片框对齐，滚走就停、滚回来接着画；
//      鼠标靠近时只平移不再平面倾斜；手机上画布接手指（竖滑照常滚）；减少动态效果只画一帧；把 WebGL 关掉再开一遍首页，退回静态图、0 条报错。
//      Chrome 用软件 WebGL（swiftshader），画面和真显卡一样，只是慢。
// 只用 Node 自带的东西（node:http、fetch、WebSocket，要 Node ≥ 22）和本机装的 Chrome，不装任何包。
// 退出码：0 = 全过；1 = 有没过的；2 = 跳过（找不到 Chrome 或 Node 太旧），跳过不算通过。
// Chrome 位置：先看环境变量 CHROME，再按系统找常见位置（Windows / Mac / Linux）。调试端口 9399（环境变量 CHROME_DEBUG_PORT 可换）。
import { spawn } from 'node:child_process';
import { existsSync, mkdtempSync, rmSync, readFileSync, statSync } from 'node:fs';
import { createServer } from 'node:http';
import { tmpdir } from 'node:os';
import { join, extname, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(fileURLToPath(new URL('..', import.meta.url)));
const DIST = join(ROOT, 'dist');
const DEBUG_PORT = Number(process.env.CHROME_DEBUG_PORT) || 9399;   // 9399 被别的东西占着时用环境变量换一个
const SLUGS = ['agent-matrix', 'playbook', 'smt', 'commons-fridge', 'qingju'];
const SIZES = [{ name: '1440', w: 1440, h: 900, mobile: false }, { name: '390', w: 390, h: 844, mobile: true }];
const sleep = ms => new Promise(r => setTimeout(r, ms));

function skip(why) { console.log(`跳过：${why}。这不算通过。`); process.exit(2); }

export function findChrome() {
  if (process.env.CHROME) return existsSync(process.env.CHROME) ? process.env.CHROME : null;
  const home = process.env.HOME || process.env.USERPROFILE || '';
  const local = process.env.LOCALAPPDATA || '';
  const list = {
    win32: ['C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
      join(local, 'Google/Chrome/Application/chrome.exe')],
    darwin: ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', join(home, 'Applications/Google Chrome.app/Contents/MacOS/Google Chrome')],
    linux: ['/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium', '/usr/bin/chromium-browser'],
  }[process.platform] || [];
  return list.find(p => p && existsSync(p)) || null;
}

// ---------- 本地静态服务器（端口让系统给，不占 4173/4183–4185 这些预览口） ----------
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json',
  '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.svg': 'image/svg+xml', '.woff2': 'font/woff2',
  '.mp4': 'video/mp4', '.webm': 'video/webm', '.xml': 'application/xml', '.txt': 'text/plain', '.ico': 'image/x-icon', '.pdf': 'application/pdf', '.gif': 'image/gif' };
export function serve() {
  const srv = createServer((req, res) => {
    let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
    let f = resolve(join(DIST, p));
    if (!f.startsWith(DIST + sep) && f !== DIST) { res.writeHead(403).end(); return; }
    try { if (statSync(f).isDirectory()) f = join(f, 'index.html'); } catch (_) {}
    if (!existsSync(f)) { res.writeHead(404).end('not found'); return; }
    res.writeHead(200, { 'Content-Type': TYPES[extname(f).toLowerCase()] || 'application/octet-stream', 'Cache-Control': 'no-store' });
    res.end(readFileSync(f));
  });
  return new Promise((resolve, reject) => {
    srv.once('error', reject);
    srv.listen(0, '127.0.0.1', () => resolve(srv));
  });
}

// ---------- Chrome（CDP） ----------
export async function launch(chrome, prof, port = DEBUG_PORT) {
  const proc = spawn(chrome, ['--headless=new', '--disable-gpu', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`,
    '--no-first-run', '--no-default-browser-check', '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' });
  let target, launchError;
  proc.once('error', e => { launchError = e; });
  for (let i = 0; i < 80 && !target; i++) {
    if (launchError) throw launchError;
    if (proc.exitCode !== null || proc.signalCode) break;
    try { target = (await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()).find(t => t.type === 'page'); } catch (_) {}
    if (!target) await sleep(250);
  }
  if (!target) { proc.kill(); throw new Error(`Chrome 没起来（调试端口 ${port} 连不上，可能被占用）`); }
  const ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((r, j) => { ws.addEventListener('open', r); ws.addEventListener('error', j); });
  let id = 0; const pend = new Map(); const logs = [];
  ws.addEventListener('message', e => {
    const m = JSON.parse(e.data);
    if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') logs.push({ err: true, t: '脚本异常 ' + (m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text) });
    if (m.method === 'Runtime.consoleAPICalled') logs.push({ err: m.params.type === 'error' || m.params.type === 'assert', t: 'console.' + m.params.type + ' ' + m.params.args.map(a => a.value ?? a.description).join(' ') });
    if (m.method === 'Log.entryAdded') logs.push({ err: m.params.entry.level === 'error', t: 'Log.' + m.params.entry.level + ' ' + m.params.entry.text + ' ' + (m.params.entry.url || '') });
  });
  const cmd = (method, params = {}) => new Promise(r => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  const ev = async expr => {
    const r = await cmd('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
    if (r.result?.exceptionDetails) throw new Error('页面里求值出错：' + (r.result.exceptionDetails.exception?.description || r.result.exceptionDetails.text));
    return r.result?.result?.value;
  };
  await cmd('Runtime.enable'); await cmd('Log.enable'); await cmd('Page.enable');
  const page = {
    logs, ev, cmd,
    async size(s) {
      await cmd('Emulation.setDeviceMetricsOverride', { width: s.w, height: s.h, deviceScaleFactor: 1, mobile: s.mobile });
      await cmd('Emulation.setTouchEmulationEnabled', { enabled: s.mobile, maxTouchPoints: s.mobile ? 5 : 0 });
      page.H = s.h;
    },
    async reduce(on) { await cmd('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: on ? 'reduce' : 'no-preference' }] }); },
    async go(url) {
      logs.length = 0;
      await cmd('Page.navigate', { url });
      for (let i = 0; i < 150; i++) { await sleep(100); if (await ev(`document.readyState==='complete'`).catch(() => false)) break; }
      await ev('document.fonts.ready.then(()=>1)');
      await sleep(700);
    },
    // 真滚轮一点点滚到 y（滚轮到不了的余数用 scrollTo），每步等滚动停下，让 IntersectionObserver 和 rAF 都跑到
    async wheelTo(y) {
      const maxY = await ev('document.documentElement.scrollHeight-innerHeight');
      y = Math.round(Math.max(0, Math.min(maxY, y)));
      for (let k = 0; k < 200; k++) {
        const cur = await ev('scrollY'); const d = y - cur; if (Math.abs(d) < 3) break;
        await cmd('Input.dispatchMouseEvent', { type: 'mouseWheel', x: 6, y: Math.round(page.H / 2), deltaX: 0, deltaY: Math.max(-500, Math.min(500, d)) });
        let last = -1; for (let j = 0; j < 20; j++) { await sleep(40); const s = await ev('scrollY'); if (s === last) break; last = s; }
        if (last === cur) break;
      }
      if (Math.abs((await ev('scrollY')) - y) >= 3) await ev(`scrollTo({top:${y},behavior:'instant'})`);
      await ev('new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(1))))');
      await sleep(900);   // 淡入 0.7s 走完
    },
    async close() {
      try { await Promise.race([cmd('Browser.close'), sleep(2000)]); } catch (_) {}
      try { ws.close(); } catch (_) {}
      await sleep(500); try { proc.kill(); } catch (_) {}
    },
  };
  return page;
}

// ---------- 页面里量的东西 ----------
// 一个元素「看得见」：有尺寸，自己和祖先都不是 display:none / visibility:hidden，祖先链上的 opacity 乘起来 ≥ 0.99
const VISIBLE_FN = `const vis=e=>{if(!e)return false;const b=e.getBoundingClientRect();if(b.width<1||b.height<1)return false;let o=1;for(let n=e;n&&n.nodeType===1;n=n.parentElement){const c=getComputedStyle(n);if(c.display==='none'||c.visibility==='hidden')return false;o*=+c.opacity}return o>=0.99};`;
const NO_HSCROLL = `document.documentElement.scrollWidth<=innerWidth+1`;

const results = [];
function check(page, name, ok, detail = '') { results.push({ page, name, ok: !!ok, detail }); }

// 首屏 2.5D 形象（卡 20261210-003）：这个浏览器能不能开 WebGL2（试完马上释放，不占上下文名额）、画没画出来、图片藏没藏、画布框和图片框的比
const AVATAR = `(()=>{const b=document.querySelector('.h3-bust'),i=b.querySelector('.h3-bust__img'),c=b.querySelector('canvas.h3-bust__gl');
  let gl2=false;try{const x=document.createElement('canvas').getContext('webgl2');gl2=!!x;x&&x.getExtension('WEBGL_lose_context')?.loseContext()}catch(_){}
  const ib=i.getBoundingClientRect(),cb=c&&c.getBoundingClientRect(),cs=c&&getComputedStyle(c);
  return{gl2,isGl:b.classList.contains('is-gl'),canvas:!!c,frames:window.__avatarFrames||0,img:getComputedStyle(i).visibility,
    ratio:cb?[+(cb.width/ib.width).toFixed(3),+(cb.height/ib.height).toFixed(3)]:null,
    offset:cb?[Math.round(ib.left-cb.left-ib.width*.06),Math.round(ib.top-cb.top-ib.height*.06)]:null,
    touch:cs?[cs.pointerEvents,cs.touchAction]:null}})()`;
const FRAMES = 'window.__avatarFrames||0';

async function avatarChecks(p, label, s) {
  const av = await p.ev(AVATAR);
  if (!av.gl2) { check(label, '首屏形象：这个浏览器开不了 WebGL2，是静态图', !av.isGl && av.img === 'visible', JSON.stringify(av)); return av; }
  check(label, '首屏形象：WebGL 画出来了，图片藏起来（占位不变）', av.isGl && av.canvas && av.frames > 0 && av.img === 'hidden', JSON.stringify(av));
  check(label, '首屏形象：画布比图片框大 12%、四边各多 6%', av.ratio[0] === 1.12 && av.ratio[1] === 1.12 && av.offset.every(d => Math.abs(d) <= 1), JSON.stringify(av));
  check(label, s.mobile ? '首屏形象：手机上画布接手指，竖着滑照常滚（pan-y）' : '首屏形象：电脑上画布不挡鼠标',
    s.mobile ? av.touch[0] === 'auto' && av.touch[1] === 'pan-y' : av.touch[0] === 'none', JSON.stringify(av.touch));
  await sleep(400);
  const f = await p.ev(FRAMES);
  check(label, '首屏形象：首屏在视口里一直在画', f > av.frames, `${av.frames} → ${f}`);
  if (!s.mobile) {
    // 鼠标移到半身像上：磁吸只平移，倾斜交给 3D（transform 里两个 rotate 都是 0）
    const c = await p.ev(`(()=>{const r=document.querySelector('.h3-bust').getBoundingClientRect();return[Math.round(r.left+r.width*.7),Math.round(r.top+r.height*.4)]})()`);
    await p.cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x: c[0], y: c[1] });
    await sleep(300);
    const tf = await p.ev(`document.querySelector('.h3-bust__body').style.transform`);
    const rot = [...tf.matchAll(/rotate[XY]\((-?[\d.]+)deg\)/g)].map(m => +m[1]);
    check(label, '首屏形象：鼠标靠近时磁吸只平移、不再平面倾斜', /translate3d\(-?[1-9]/.test(tf) && rot.length === 2 && rot.every(r => r === 0), tf);
    await p.cmd('Input.dispatchMouseEvent', { type: 'mouseMoved', x: 2, y: 2 });
  }
  return av;
}

async function homeChecks(p, label, s) {
  const av = await avatarChecks(p, label, s);
  // 作品叠卡
  const stackTop = await p.ev(`document.querySelector('[data-stack]').getBoundingClientRect().top+scrollY`);
  await p.wheelTo(stackTop - 40);
  const firstCard = await p.ev(`(()=>{${VISIBLE_FN}const c=document.querySelector('.h3-stack .h3-card');return vis(c)&&c.classList.contains('is-in')})()`);
  check(label, '作品卡出来了（第一张淡入完、看得见）', firstCard);
  if (s.w >= 768) {
    // 1440×900：要真叠起来。滚到第三张卡吸住的位置，看前面几张是不是还吸在各自的 top 上
    const can = await p.ev(`document.querySelector('[data-stack]').classList.contains('can-stack')`);
    check(label, '叠卡开着（.can-stack）', can);
    const it3 = await p.ev(`(()=>{const it=document.querySelectorAll('.h3-stack__item');return it.length>=3?it[2].getBoundingClientRect().top+scrollY:null})()`);
    if (it3 != null) {
      await p.wheelTo(it3 - 128 - 56 + 200);
      const st = await p.ev(`(()=>{const it=[...document.querySelectorAll('.h3-stack__item')].slice(0,3);return it.map(e=>({pos:getComputedStyle(e).position,top:Math.round(e.getBoundingClientRect().top),css:Math.round(parseFloat(getComputedStyle(e).top))}))})()`);
      const stuck = st.every(x => x.pos === 'sticky' && Math.abs(x.top - x.css) <= 2);
      check(label, '前三张卡吸在各自的 top 上（叠起来了）', stuck, JSON.stringify(st));
      const scaled = await p.ev(`(()=>{const c=document.querySelector('.h3-stack .h3-card');return +getComputedStyle(c).getPropertyValue('--s')||1})()`);
      check(label, '被盖住的第一张卡缩小了', scaled < 0.999, 'scale=' + scaled);
    }
  } else {
    // 手机上不叠：逐张真滚过去看每张都淡入
    const allCards = await p.ev(`document.querySelectorAll('.h3-stack .h3-card').length`);
    let bad = [];
    for (let i = 0; i < allCards; i++) {
      const y = await p.ev(`document.querySelectorAll('.h3-stack .h3-card')[${i}].getBoundingClientRect().top+scrollY`);
      await p.wheelTo(y - 100);
      if (!(await p.ev(`(()=>{${VISIBLE_FN}const c=document.querySelectorAll('.h3-stack .h3-card')[${i}];return vis(c)})()`))) bad.push(i + 1);
    }
    check(label, `${allCards} 张作品卡逐张滚到都看得见`, allCards >= 5 && bad.length === 0, bad.length ? '没出来：第 ' + bad.join('、') + ' 张' : '');
    check(label, '手机上不叠卡', !(await p.ev(`document.querySelector('[data-stack]').classList.contains('can-stack')`)));
    // 图注不被来源标签挤窄（2026-12-09）：英文第 4、5 张的标签有 225px 宽，原来把图注挤到 47px、折 9 到 10 行
    const caps = await p.ev(`[...document.querySelectorAll('.h3-stack .h3-card .frame-label__name')].map(e=>Math.round(e.getBoundingClientRect().width))`);
    check(label, '手机上每张作品卡的图注至少 140px 宽（来源标签太长就掉到下一行）', caps.length >= 5 && caps.every(w => w >= 140), JSON.stringify(caps));
  }
  // 图带（在作品上面）：滚到它，看两行都动起来了（有 transform）且图看得见
  const bandTop = await p.ev(`document.querySelector('[data-band]').getBoundingClientRect().top+scrollY`);
  await p.wheelTo(bandTop - s.h / 2);
  const band = await p.ev(`(()=>{${VISIBLE_FN}const rows=[...document.querySelectorAll('.h3-band__row')];return {rows:rows.length,moved:rows.every(r=>/translate/.test(r.style.transform)),img:vis(rows[0]&&rows[0].querySelector('img'))}})()`);
  check(label, '图带出来了（两行、在动、图看得见）', band.rows === 2 && band.moved && band.img, JSON.stringify(band));
  // 关于
  const aboutTop = await p.ev(`document.querySelector('.h3-about').getBoundingClientRect().top+scrollY`);
  await p.wheelTo(aboutTop + 40);
  const about = await p.ev(`(()=>{${VISIBLE_FN}const h=document.querySelector('.h3-about .h3-head');return {head:vis(h)&&h.classList.contains('is-in'),giant:vis(document.querySelector('.h3-about .h3-giant'))}})()`);
  check(label, '关于出来了（标题淡入完、巨字看得见）', about.head && about.giant, JSON.stringify(about));
  const charsTop = await p.ev(`document.querySelector('[data-chars]').getBoundingClientRect().top+scrollY`);
  await p.wheelTo(charsTop - s.h * 0.3);
  const lit = await p.ev(`(()=>{const cs=[...document.querySelectorAll('[data-chars] .c')];return cs.length?Math.min(...cs.map(c=>+getComputedStyle(c).opacity)):-1})()`);
  check(label, '关于那段话滚到窗口上部时字全亮', lit >= 0.99, 'min opacity=' + lit);
  // 课程与实验段头的巨字 EXPLORATIONS（口味第 6 件）：滚到段头，巨字看得见、整词在段头栏里、在 h2 上面、靠左、读屏跳过
  const exTop = await p.ev(`document.querySelector('.h3-explore').getBoundingClientRect().top+scrollY`);
  await p.wheelTo(exTop - s.h * 0.2);
  const ex = await p.ev(`(()=>{${VISIBLE_FN}const h=document.querySelector('.h3-explore .h3-head'),g=h&&h.querySelector('.h3-giant'),t=h&&h.querySelector('h2');
    if(!g||!t)return {missing:true};const hb=h.getBoundingClientRect(),gb=g.firstElementChild.getBoundingClientRect(),tb=t.getBoundingClientRect();
    return {in:h.classList.contains('is-in'),vis:vis(g),text:g.textContent,aria:g.getAttribute('aria-hidden'),fs:parseFloat(getComputedStyle(g).fontSize),
      inCol:gb.left>=hb.left-1&&gb.right<=hb.right+1,above:gb.bottom<=tb.top+1,left:Math.abs(gb.left-tb.left)<=4}})()`);
  check(label, '课程与实验：巨字 EXPLORATIONS 出来了、整词在栏里、在 h2 上面靠左、读屏跳过（口味第 6 件）',
    ex.in && ex.vis && ex.text === 'EXPLORATIONS' && ex.aria === 'true' && ex.fs >= 40 && ex.inCol && ex.above && ex.left, JSON.stringify(ex));
  // 口味第 3、4、8 件（2026-12-09）：算出来的样式
  const taste = await p.ev(`(()=>{const cs=e=>getComputedStyle(e);const c=document.querySelector('.h3-card'),band=document.querySelector('.h3-band');
    return {card:[cs(c).borderTopWidth,cs(c).borderTopStyle,cs(c).borderTopColor,cs(c).backgroundColor,cs(c).boxShadow],mask:cs(band).maskImage||cs(band).webkitMaskImage,
      giants:[...document.querySelectorAll('.h3-giant')].map(e=>({t:e.textContent,how:!!e.closest('.h3-how'),bg:cs(e).backgroundImage}))}})()`);
  const [bw, bs, bc, bg, sh] = taste.card;
  check(label, '作品卡：1px 22% 淡边、#111214 底、卡顶上方投影（口味第 3 件）',
    bw === '1px' && bs === 'solid' && bc === 'rgba(215, 226, 234, 0.22)' && bg === 'rgb(17, 18, 20)' && sh === 'rgba(0, 0, 0, 0.65) 0px -24px 48px 0px', JSON.stringify(taste.card));
  const dark = taste.giants.filter(g => !g.how), white = taste.giants.filter(g => g.how);
  check(label, '巨字：深色底上 4 个（首屏、WORK、ABOUT ME、EXPLORATIONS）都是上亮下暗，白底 HOW I WORK 仍是深色渐变（口味第 4 件）',
    dark.length === 4 && dark.every(g => g.bg === GIANT_BG) && white.length === 1 && white[0].bg === 'linear-gradient(rgb(12, 12, 12) 0%, rgb(100, 105, 115) 100%)', JSON.stringify(taste.giants));
  check(label, '图带：左右各 5% 渐隐（口味第 8 件）', taste.mask === 'linear-gradient(90deg, rgba(0, 0, 0, 0), rgb(0, 0, 0) 5%, rgb(0, 0, 0) 95%, rgba(0, 0, 0, 0))', taste.mask);
  check(label, '没有横向滚动条', await p.ev(NO_HSCROLL));
  if (av.gl2) {
    // 这时已经滚到首屏下面很远：形象不再画；滚回顶上接着画
    const a = await p.ev(FRAMES); await sleep(400); const b = await p.ev(FRAMES);
    check(label, '首屏形象：滚走以后不再画', a === b, `${a} → ${b}`);
    await p.wheelTo(0);
    const c = await p.ev(FRAMES); await sleep(400); const d = await p.ev(FRAMES);
    check(label, '首屏形象：滚回首屏接着画', d > c && c >= b, `${b} → ${c} → ${d}`);
  }
  // 顶栏（2026-12-14）：放在首屏形象那两条后面，免得滚回顶上把形象唤醒、搅了「滚走不画」
  await spyChecks(p, label, s);
  await topbarChecks(p, label, s, true);
  await menuChecks(p, label, s);
}
// 深色底巨字的渐变（口味第 4 件：上亮下暗；首页和案例页页头共用 styles.css 第 21 节同一条）
const GIANT_BG = 'linear-gradient(rgb(232, 239, 245) 0%, rgb(152, 166, 179) 65%, rgb(92, 100, 110) 100%)';

async function storyChecks(p, label, s, reduced = false) {
  check(label, '没有横向滚动条', await p.ev(NO_HSCROLL));
  const nav = await p.ev(`(()=>{${VISIBLE_FN}
    const n=document.querySelector('.st-side'), r=n.getBoundingClientRect();
    const buttons=[...n.querySelectorAll('a')].filter(vis);
    return {visible:vis(n),fixed:getComputedStyle(n).position==='fixed',left:r.left,width:r.width,bottom:innerHeight-r.bottom,
      buttons:buttons.map(a=>[a.offsetWidth,a.offsetHeight]),top:vis(n.querySelector('[data-top]'))};
  })()`);
  if (s.w > 1080) {
    check(label, '章节侧栏固定在左侧 24px，宽 232px', nav.visible && nav.fixed && nav.left === 24 && nav.width === 232 && nav.buttons.length === 8, JSON.stringify(nav));
  } else {
    check(label, '章节底部条有 7 个按钮，每个至少 44×44', nav.visible && nav.fixed && nav.bottom >= 14 && nav.bottom < 80 &&
      !nav.top && nav.buttons.length === 7 && nav.buttons.every(([w,h]) => w >= 44 && h >= 44), JSON.stringify(nav));
  }
  if (reduced) {
    for (const y of [0, 1e7]) {
      if (y) await p.wheelTo(y);
      const content = await p.ev(`(()=>{${VISIBLE_FN}
        const sections=document.querySelectorAll('.st-sec');
        const els=[...document.querySelectorAll('.st-sec, .st-sec>*, .st-zoom, .st-zoom img, .st-end, .contact')];
        return {count:sections.length,hidden:els.filter(e=>!vis(e)).map(e=>e.className)};
      })()`);
      check(label, y ? '滚到底后各章内容可见' : '不滚动各章内容也可见', content.count === 6 && !content.hidden.length, JSON.stringify(content));
    }
  } else {
    // 顶栏（2026-12-14 顶栏统一）：骨架页用的也是全站同一个 topbar()，照案例页那几条查：三处一样、「作品」亮、手机菜单四种关法、Tab 进顶栏不滚
    await topbarChecks(p, label, s, false);
    await menuChecks(p, label, s);
    await tabChecks(p, label, s);
  }
}

async function caseChecks(p, label, s) {
  const r = await p.ev(`(()=>{const g=document.querySelector('.case-giant');const gb=g.getBoundingClientRect();const w=g.parentElement.getBoundingClientRect();
    return {giantRight:gb.right,giantLeft:gb.left,giantSW:g.scrollWidth,giantCW:g.clientWidth,colRight:w.right,vw:innerWidth,
      radius:getComputedStyle(document.querySelector('.case-paper')).borderTopLeftRadius,
      topPos:getComputedStyle(document.querySelector('.topbar')).position}})()`);
  check(label, '巨字整个在栏里（不出栏）', r.giantLeft >= -1 && r.giantRight <= r.colRight + 1 && r.giantRight <= r.vw, JSON.stringify(r));
  check(label, '没有横向滚动条', await p.ev(NO_HSCROLL));
  const want = s.w >= 1024 ? '60px' : s.w >= 768 ? '50px' : '28px';
  check(label, `浅色纸圆角 ${want}`, r.radius === want, r.radius);
  check(label, '顶栏 position: sticky', r.topPos === 'sticky', r.topPos);
  await p.wheelTo(1600);
  const bar = await p.ev(`(()=>{const b=document.querySelector('.topbar').getBoundingClientRect();return {top:Math.round(b.top),h:Math.round(b.height),y:scrollY}})()`);
  check(label, '往下滚 1600px 后顶栏还贴在屏幕顶上', bar.y > 1000 && bar.top === 0 && bar.h > 40, JSON.stringify(bar));
  check(label, '往下滚以后仍没有横向滚动条', await p.ev(NO_HSCROLL));
  await topbarChecks(p, label, s, false);
  await tasteChecks(p, label, s);
  await tabChecks(p, label, s);
}

// 口味卡（2026-12-09，案例页深色壳 6 处）：每处一组，改回去就查得出
async function tasteChecks(p, label, s) {
  await p.wheelTo(0);
  // 第 1 处：巨字封顶 72px（原来 96）；手机上跟着栏宽走、远小于 72
  const g = await p.ev(`parseFloat(getComputedStyle(document.querySelector('.case-giant')).fontSize)`);
  check(label, '口味 1：巨字封顶 72px', s.w >= 768 ? g === 72 : g > 30 && g < 45, 'font-size=' + g);
  // 第 2 处：「← 全部作品」在巨字上面，下面留 20px；源码先后也是它在前（键盘 Tab、读屏跟着画面走）；SMT 的两个 tab 名留在巨字下面
  const b2 = await p.ev(`(()=>{const top=document.querySelector('main .case-top'),b=top.querySelector('.back'),g=top.querySelector('.case-giant');
    const bb=b.getBoundingClientRect(),gb=g.getBoundingClientRect();const tl=top.querySelector('.case-tabs__list');
    const foc=[...document.querySelectorAll('main a[href],main button,main [tabindex]')].find(e=>e.tabIndex>=0&&e.offsetParent!==null);
    return {gap:Math.round(gb.top-bb.bottom),above:bb.bottom<=gb.top,srcFirst:!!(b.compareDocumentPosition(g)&Node.DOCUMENT_POSITION_FOLLOWING),
      firstFocus:foc===b,outsideHead:!b.closest('.case-head,.case-tabs'),tabsBelow:tl?tl.getBoundingClientRect().top>=gb.bottom:null}})()`);
  check(label, '口味 2：返回链接在巨字上面、下面留 20px（520 以下 12px）、源码和 Tab 顺序在巨字前', b2.above && b2.gap === (s.w <= 520 ? 12 : 20) && b2.srcFirst && b2.firstFocus && b2.outsideHead && b2.tabsBelow !== false, JSON.stringify(b2));
  // 第 3 处：「下一个项目」缩小一档：上 48 / 下 clamp(56,4.5vw,64)；项目名上限 52px、一行；箭头圆钮上限 68px
  const n3 = await p.ev(`(()=>{const n=document.querySelector('.case-next'),nm=n.querySelector('.next__name'),a=n.querySelector('.next__arrow'),cs=getComputedStyle(n);
    return {pt:parseFloat(cs.paddingTop),pb:parseFloat(cs.paddingBottom),name:parseFloat(getComputedStyle(nm).fontSize),lines:Math.round(nm.getBoundingClientRect().height/parseFloat(getComputedStyle(nm).lineHeight)),
      arrow:Math.round(a.getBoundingClientRect().width)}})()`);
  const w3 = s.w >= 1440 ? { pb: 64, name: [50, 52], arrow: 65, lines: 1 } : { pb: 56, name: [28, 28], arrow: 48, lines: 2 }   // 390 上长名字（Industrial Securities · 兴业 SMT）改前 32px 折 3 行，改后 28px 最多 2 行;
  check(label, '口味 3：下一个项目缩小（留白、项目名、箭头）', n3.pt === 48 && n3.pb === w3.pb && n3.name >= w3.name[0] && n3.name <= w3.name[1] && n3.lines <= w3.lines && n3.arrow === w3.arrow, JSON.stringify(n3));
  // 第 4 处：摘要顶线压到 28%；事实卡底下不画线（1440 四格都没有；390 一列只有最后一格没有）
  const l4 = await p.ev(`(()=>{const t=document.querySelector('main .case-brief').closest('.case-top');return {top:getComputedStyle(t.querySelector('.case-brief')).borderTopColor,
    sp:[...t.querySelectorAll('.case-spec>div')].map(d=>parseFloat(getComputedStyle(d).borderBottomWidth))}})()`);
  const want4 = s.w >= 861 ? [0, 0, 0, 0] : [1, 1, 1, 0];
  check(label, '口味 4：摘要顶线压暗、事实卡底线去掉', l4.top === 'rgba(215, 226, 234, 0.28)' && JSON.stringify(l4.sp) === JSON.stringify(want4), JSON.stringify(l4));
  // 第 5 处：520 以下页头收紧一档（页头顶 12、返回链接下 12、摘要上 24、摘要行和事实格上下 12）；电脑上不变（24 / 20 / 32 / 16）
  const t5 = await p.ev(`(()=>{const t=document.querySelector('main>.case-top'),b=t.querySelector('.back'),g=t.querySelector('.case-giant'),hd=document.querySelector('main .case-brief').closest('.case-top'),br=hd.querySelector('.case-brief');
    const rows=[...hd.querySelectorAll('.case-brief>div,.case-spec>div')].map(d=>getComputedStyle(d));   // 兴业 SMT 的摘要在第一个 tab 的页头里
    return {top:parseFloat(getComputedStyle(t).paddingTop),back:Math.round(g.getBoundingClientRect().top-b.getBoundingClientRect().bottom),brief:br?parseFloat(getComputedStyle(br).marginTop):null,
      rows:[...new Set(rows.map(c=>c.paddingTop+'/'+c.paddingBottom))]}})()`);
  const want5 = s.w <= 520 ? { top: 12, back: 12, brief: 24, rows: ['12px/12px'] } : { top: 24, back: 20, brief: 32, rows: ['16px/16px'] };
  check(label, '口味 5：手机上页头间距收紧（电脑不变）', t5.top === want5.top && t5.back === want5.back && t5.brief === want5.brief && JSON.stringify(t5.rows) === JSON.stringify(want5.rows), JSON.stringify(t5));
  await menuChecks(p, label, s);
}

// ---------- 顶栏（2026-12-14 顶栏统一）----------
// 三块深色玻璃：品牌、导航（860 以下收进菜单）、语言钮（860 以下旁边多一个「菜单」）；滚动不换样子
const GLASS = 'rgba(16, 16, 16, 0.86)|blur(14px) saturate(1.2)|rgba(215, 226, 234, 0.14) 0px 0px 0px 1px inset, rgba(0, 0, 0, 0.5) 0px 10px 30px -14px|999px';
const TB = `(()=>{const q=s=>document.querySelector(s),b=q('.topbar'),cw=document.documentElement.clientWidth;
  const f=e=>{const c=getComputedStyle(e),r=e.getBoundingClientRect();return {d:c.display,x:Math.round(r.left*10)/10,y:Math.round(r.top*10)/10,w:Math.round(r.width*10)/10,h:Math.round(r.height*10)/10,
    g:[c.backgroundColor,c.backdropFilter,c.boxShadow,c.borderTopLeftRadius].join('|')}};
  const nav=q('.topbar .nav'),nr=nav.getBoundingClientRect();
  const items=[...nav.querySelectorAll('a')].map(a=>{const c=getComputedStyle(a);return {cur:a.getAttribute('aria-current'),h:Math.round(a.getBoundingClientRect().height),s:[c.paddingLeft,c.fontSize,c.fontWeight,c.borderTopLeftRadius].join('|'),bg:c.backgroundColor,fg:c.color}});
  return {bar:[getComputedStyle(b).position,Math.round(b.getBoundingClientRect().top),Math.round(b.getBoundingClientRect().height),getComputedStyle(b).pointerEvents].join('|'),
    brand:f(q('.topbar .brand')),nav:f(nav),lang:f(q('.topbar__lang')),menu:f(q('.topbar .menu-btn')),items,
    mid:nav.offsetParent?Math.round((nr.left+nr.width/2-cw/2)*100)/100:null,cls:b.className,old:!!q('.h3-nav,.is-pill,.nav__lang'),hs:document.documentElement.scrollWidth>innerWidth+1}})()`;
async function topbarChecks(p, label, s, isHome) {
  const maxY = await p.ev('document.documentElement.scrollHeight-innerHeight');
  const got = [];
  for (const y of [0, maxY / 2, maxY]) {
    await p.wheelTo(y);
    await sleep(700);   // 首页当前项换色有 160ms 过渡，页底很重时无头 Chrome 里要走近 1s
    got.push(await p.ev(TB));
  }
  const shape = t => JSON.stringify([t.bar, t.brand, t.lang, t.menu, s.mobile ? t.nav.d : [t.nav.y, t.nav.h, t.nav.g], [...new Set(t.items.map(i => i.h + '|' + i.s))]]);
  const t = got[0];
  check(label, '顶栏：顶部、中间、底部三处一模一样（位置、大小、深色玻璃），滚动不换样子', got.every(x => shape(x) === shape(t)) && got.every(x => x.cls === 'topbar' && !x.old && !x.hs), got.map(shape).join(' / '));
  check(label, '顶栏：sticky、69 高、贴顶、条本身不挡点击', t.bar === 'sticky|0|69|none', t.bar);
  check(label, '顶栏：品牌高 44、语言钮 44×44，都是同一种深色玻璃', t.brand.h === 44 && t.brand.g === GLASS && t.lang.w === 44 && t.lang.h === 44 && t.lang.g === GLASS, JSON.stringify([t.brand, t.lang]));
  if (s.mobile) check(label, '顶栏（860 以下）：导航收起，「菜单」钮高 44、同一种玻璃、在最右边', t.nav.d === 'none' && t.menu.d === 'flex' && t.menu.h === 44 && t.menu.g === GLASS && Math.abs(t.menu.x + t.menu.w - (s.w - 12)) <= 1, JSON.stringify(t.menu));
  else {
    check(label, '顶栏：导航高 48、同一种玻璃、项高 40 左右 18 字 14/500 全圆角；没有菜单钮', t.nav.h === 48 && t.nav.g === GLASS && t.menu.d === 'none' && t.items.every(i => i.h === 40 && i.s === '18px|14px|500|999px'), JSON.stringify([t.nav, t.items[0]]));
    check(label, '顶栏：导航胶囊在视口正中（差 ≤1px，三处都是）', got.every(x => Math.abs(x.mid) <= 1), got.map(x => x.mid).join(', '));
    check(label, '顶栏：亮的项白底 #0C0C0C 字、不亮的透明底 78% 白字（三处都是）', got.every(x => x.items.every(i => i.cur ? i.bg === 'rgb(255, 255, 255)' && i.fg === 'rgb(12, 12, 12)' : i.bg === 'rgba(0, 0, 0, 0)' && i.fg === 'rgba(255, 255, 255, 0.78)')),
      got.map(x => x.items.map(i => (i.cur || '-') + ' ' + i.bg + ' ' + i.fg).join(' ; ')).join(' / '));
  }
  if (!isHome) check(label, '顶栏：案例页只有「作品」亮（aria-current=page），三处都是', got.every(x => x.items.map(i => i.cur || '').join(',') === 'page,,,'), got.map(x => x.items.map(i => i.cur || '-').join(',')).join(' / '));
  await p.wheelTo(0);
}
// 首页当前项跟着滚动走：首屏不亮；滚到作品、关于、探索、联系各亮各的（aria-current=location）；「我怎么工作」不亮
async function spyChecks(p, label, s) {
  const seq = [];
  const cur = `[...document.querySelectorAll('.topbar .nav a')].filter(a=>a.hasAttribute('aria-current')).map(a=>a.getAttribute('href')+'='+a.getAttribute('aria-current')).join(',')`;
  await p.wheelTo(0); seq.push(['top', await p.ev(cur)]);
  for (const id of ['work', 'how', 'about', 'explorations', 'contact']) {
    await p.wheelTo(await p.ev(`document.getElementById('${id}').getBoundingClientRect().top+scrollY-innerHeight*0.2`));
    seq.push([id, await p.ev(cur)]);
  }
  const want = { top: '', work: '#work=location', how: '', about: '#about=location', explorations: '#explorations=location', contact: '#contact=location' };
  check(label, '顶栏：首页当前项跟着滚动走（首屏和「我怎么工作」不亮）', seq.every(([k, v]) => v === want[k]), JSON.stringify(seq));
}
// 手机菜单（860 以下）：顶栏下面一张深色卡片，左右 12、圆角 20、内边距 8，行 48 高 12 圆角，语言钮不在卡里；
// 四种关法：再点菜单、Esc（焦点回菜单钮）、点卡片外、点任一项
const MENU = `(()=>{const n=document.querySelector('.topbar .nav'),m=document.querySelector('.topbar .menu-btn'),c=getComputedStyle(n),r=n.getBoundingClientRect();
  return {open:n.classList.contains('is-open'),exp:m.getAttribute('aria-expanded'),d:c.display,rect:[r.left,r.top,r.right,r.bottom].map(Math.round),vw:innerWidth,vh:innerHeight,pad:c.padding,rad:c.borderTopLeftRadius,
    rows:[...new Set([...n.querySelectorAll('a')].map(a=>Math.round(a.getBoundingClientRect().height)+'|'+getComputedStyle(a).borderTopLeftRadius))],lang:!!n.querySelector('[hreflang]'),focusMenu:document.activeElement===m}})()`;
async function menuChecks(p, label, s) {
  if (s.w > 860) { check(label, '顶栏：电脑宽度没有菜单钮', (await p.ev(`getComputedStyle(document.querySelector('.topbar .menu-btn')).display`)) === 'none'); return; }
  const frames = () => p.ev('new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(1))))');
  const clickAt = async (x, y) => { for (const type of ['mousePressed', 'mouseReleased']) await p.cmd('Input.dispatchMouseEvent', { type, x, y, button: 'left', clickCount: 1 }); await frames(); await sleep(200); };
  const center = sel => p.ev(`(()=>{const r=document.querySelector('${sel}').getBoundingClientRect();return [Math.round(r.left+r.width/2),Math.round(r.top+r.height/2)]})()`);
  const open = async () => { const [x, y] = await center('.topbar .menu-btn'); await clickAt(x, y); return p.ev(MENU); };
  await p.wheelTo(await p.ev(`document.documentElement.scrollHeight/3`));
  let m = await open();
  check(label, '手机菜单：点「菜单」展开成顶栏下的深色卡片（左右 12、在视口里、内边距 8、圆角 20、行 48 高 12 圆角、卡里没有语言钮）',
    m.open && m.exp === 'true' && m.d === 'grid' && m.rect[0] === 12 && m.rect[2] === m.vw - 12 && m.rect[1] >= 0 && m.rect[3] <= m.vh && m.pad === '8px' && m.rad === '20px' && JSON.stringify(m.rows) === '["48|12px"]' && !m.lang, JSON.stringify(m));
  { const [x, y] = await center('.topbar .menu-btn'); await clickAt(x, y); }
  m = await p.ev(MENU); check(label, '手机菜单：再点「菜单」收起', !m.open && m.exp === 'false' && m.d === 'none', JSON.stringify(m));
  await open();
  for (const type of ['keyDown', 'keyUp']) await p.cmd('Input.dispatchKeyEvent', { type, key: 'Escape', code: 'Escape', windowsVirtualKeyCode: 27 });
  await frames();
  m = await p.ev(MENU); check(label, '手机菜单：按 Esc 收起，焦点回到「菜单」', !m.open && m.exp === 'false' && m.focusMenu, JSON.stringify(m));
  await open();
  const out = await p.ev(`(()=>{const nb=document.querySelector('.topbar .nav').getBoundingClientRect().bottom;for(let y=innerHeight-10;y>nb+10;y-=20)for(let x=10;x<innerWidth-10;x+=30){const e=document.elementFromPoint(x,y);if(e&&!e.closest('a,button,summary,label,input,[tabindex],.topbar,canvas,img,figure,video'))return [Math.round(x),Math.round(y)]}return null})()`);
  const href = await p.ev('location.href');
  if (!out) { check(label, '手机菜单：点卡片外面收起', false, '卡片外找不到一个不是链接、按钮、图片的点'); return; }
  await clickAt(out[0], out[1]);
  m = await p.ev(MENU); check(label, '手机菜单：点卡片外面收起（页面不跳）', !m.open && m.exp === 'false' && (await p.ev('location.href')) === href, JSON.stringify(out));
  await open();
  { const [x, y] = await center('.topbar .nav a[href$="#contact"]'); await clickAt(x, y); await sleep(600); }
  m = await p.ev(MENU); check(label, '手机菜单：点一项（联系）收起', !m.open && m.exp === 'false', JSON.stringify(m));
}
// 案例页滚到中间，从「跳到正文」开始按 Tab 进顶栏：顺序对、scrollY 一直不变（2026-12-09 的 scroll-margin 修法还在）
async function tabChecks(p, label, s) {
  await p.wheelTo(await p.ev('(document.documentElement.scrollHeight-innerHeight)/2'));
  const y0 = await p.ev('scrollY');
  await p.ev(`document.querySelector('.skip').focus({preventScroll:true})`);
  const steps = [];
  for (let i = 0; i < (s.mobile ? 3 : 6); i++) {
    for (const type of ['keyDown', 'keyUp']) await p.cmd('Input.dispatchKeyEvent', { type, key: 'Tab', code: 'Tab', windowsVirtualKeyCode: 9 });
    await p.ev('new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(1))))'); await sleep(150);
    steps.push(await p.ev(`[(document.activeElement.className||document.activeElement.tagName).split(' ')[0],scrollY,getComputedStyle(document.activeElement).outlineStyle]`));
  }
  const order = steps.map(x => x[0]).join(' ');
  check(label, 'Tab 进顶栏：顺序是 品牌 → ' + (s.mobile ? '语言 → 菜单' : '四项 → 语言') + '，焦点环看得见', order === (s.mobile ? 'brand topbar__lang menu-btn' : 'brand A A A A topbar__lang') && steps.every(x => x[2] === 'solid'), JSON.stringify(steps));
  check(label, 'Tab 进顶栏：scrollY 一直不变', steps.every(x => x[1] === y0), `${y0} → ${steps.map(x => x[1]).join(',')}`);
  await p.ev('document.activeElement.blur()');
}

async function reducedChecks(p, label, isHome) {
  // 不滚动，直接看整页：靠脚本淡入的东西都不该停在透明
  const r = await p.ev(`(()=>{${VISIBLE_FN}
    const sel=${JSON.stringify(isHome ? '.h3-in, .h3-corner, .h3-enter, .h3-head, .h3-card, .h3-step, .h3-band__row img, [data-chars]' : '.case-top, .case-giant, .case-paper, .case-hero, .case-next, .contact')};
    const els=[...document.querySelectorAll(sel)];const hidden=els.filter(e=>!vis(e)&&getComputedStyle(e).display!=='none').map(e=>e.className.toString().slice(0,40));
    const out={n:els.length,hidden:hidden.slice(0,6),nHidden:hidden.length};
    if(${isHome}){const cs=[...document.querySelectorAll('[data-chars] .c')];out.dim=cs.filter(c=>+getComputedStyle(c).opacity<0.99).length;out.stack=document.querySelector('[data-stack]').classList.contains('can-stack');
      out.moved=[...document.querySelectorAll('.h3-band__row')].some(r=>r.style.transform)}
    return out})()`);
  check(label, '减少动态效果：不滚动也全部看得见', r.n > 0 && r.nHidden === 0, JSON.stringify(r));
  if (isHome) check(label, '减少动态效果：不叠卡、字全亮、图带不动', !r.stack && !r.dim && !r.moved, JSON.stringify(r));
  if (isHome) {
    const av = await p.ev(AVATAR); await sleep(400); const f = await p.ev(FRAMES);
    check(label, '减少动态效果：首屏形象只画一张，不动', av.gl2 ? av.isGl && av.frames >= 1 && f === av.frames : !av.isGl && av.img === 'visible', `${JSON.stringify(av)} → ${f}`);
  }
  // 滚到底再看一次（滚动不应把东西藏起来）
  await p.wheelTo(1e7);
  const again = await p.ev(`(()=>{${VISIBLE_FN}return [...document.querySelectorAll(${JSON.stringify(isHome ? '.h3-in, .h3-corner' : '.case-paper, .case-next, .contact')})].filter(e=>!vis(e)&&getComputedStyle(e).display!=='none').length})()`);
  check(label, '减少动态效果：滚到底以后仍全部看得见', again === 0, '藏着的 ' + again);
}

// ---------- 主流程 ----------
// 章节导航验收复用上面的静态服务器和 Chrome 会话，导入时不启动全站回归。
if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const [major] = process.versions.node.split('.').map(Number);
  if (major < 22 || typeof WebSocket === 'undefined') skip(`Node ${process.versions.node} 没有自带 WebSocket（要 22 以上）`);
  const chrome = findChrome();
  if (!chrome) skip('找不到 Chrome（可用环境变量 CHROME 指定位置）');
  if (!existsSync(join(DIST, 'index.html'))) { console.log('dist/ 里没有 index.html，先跑 python3 build.py'); process.exit(1); }

  const srv = await serve();
  const base = `http://127.0.0.1:${srv.address().port}`;
  const prof = mkdtempSync(join(tmpdir(), 'portfolio-browser-regress-'));
  console.log(`Chrome：${chrome}\n站点：${base}（dist/）\n`);
  let p;
  try {
    p = await launch(chrome, prof);
    const pages = [];
    for (const lang of ['zh', 'en']) {
      const pre = lang === 'en' ? '/en' : '';
      pages.push({ url: `${pre}/`, home: true });
      for (const s of SLUGS) pages.push({ url: `${pre}/work/${s}/`, home: false, story: lang === 'zh' && s === 'playbook' });
    }
    for (const s of SIZES) {
      await p.size(s);
      await p.reduce(false);
      for (const pg of pages) {
        const label = `${pg.url} @${s.name}`;
        await p.go(base + pg.url);
        if (pg.home) await homeChecks(p, label, s);
        else if (pg.story) await storyChecks(p, label, s);
        else await caseChecks(p, label, s);
        const errs = p.logs.filter(l => l.err), warns = p.logs.filter(l => !l.err);
        check(label, '控制台 0 条报错', errs.length === 0, errs.map(l => l.t).join(' | ').slice(0, 600));
        if (warns.length) console.log(`  提示（不算失败）${label}：` + warns.map(l => l.t).join(' | ').slice(0, 300));
      }
      // 减少动态效果：首页和第一个案例页，中英各一，另查中文章节页
      await p.reduce(true);
      for (const pg of pages.filter(x => x.home || x.story || x.url.endsWith('/agent-matrix/'))) {
        const label = `${pg.url} @${s.name} 减少动态效果`;
        await p.go(base + pg.url);
        if (pg.story) await storyChecks(p, label, s, true);
        else await reducedChecks(p, label, pg.home);
        const errs = p.logs.filter(l => l.err);
        check(label, '控制台 0 条报错', errs.length === 0, errs.map(l => l.t).join(' | ').slice(0, 600));
      }
      await p.reduce(false);
      // 开不了 WebGL（老浏览器、关了显卡加速）：首页退回静态图，0 条报错（卡 20261210-003）
      const noGl = await p.cmd('Page.addScriptToEvaluateOnNewDocument', { source:
        `HTMLCanvasElement.prototype.getContext=new Proxy(HTMLCanvasElement.prototype.getContext,{apply(f,t,a){return /webgl/i.test(a[0])?null:Reflect.apply(f,t,a)}})` });
      for (const pg of pages.filter(x => x.home)) {
        const label = `${pg.url} @${s.name} 没有 WebGL`;
        await p.go(base + pg.url);
        const av = await p.ev(AVATAR);
        check(label, '首屏形象：退回静态图、看得见，不留空画布', !av.gl2 && !av.isGl && !av.canvas && av.img === 'visible', JSON.stringify(av));
        const errs = p.logs.filter(l => l.err);
        check(label, '控制台 0 条报错', errs.length === 0, errs.map(l => l.t).join(' | ').slice(0, 600));
      }
      await p.cmd('Page.removeScriptToEvaluateOnNewDocument', { identifier: noGl.result.identifier });
    }
  } catch (e) {
    results.push({ page: '（运行）', name: '脚本跑完', ok: false, detail: e.stack || String(e) });
  } finally {
    if (p) await p.close();
    srv.close();
    try { rmSync(prof, { recursive: true, force: true }); } catch (_) {}
  }

  const bad = results.filter(r => !r.ok);
  let lastPage = '';
  for (const r of results) {
    if (r.page !== lastPage) { console.log(r.page); lastPage = r.page; }
    console.log(`  ${r.ok ? '过' : '没过'}  ${r.name}${!r.ok && r.detail ? '  ' + r.detail : ''}`);
  }
  console.log(`\n共 ${results.length} 项：过 ${results.length - bad.length}，没过 ${bad.length}，跳过 0。`);
  process.exit(bad.length ? 1 : 0);
}
