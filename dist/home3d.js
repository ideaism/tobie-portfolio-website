/* 首页试做「3D 首屏」版（2026-12-08，预览分支 preview/3d-hero）：只在首页引入。
   1. 进视口淡入一次  2. 半身像磁吸（鼠标）  3. 跟着滚动：图带横移、叠卡缩小、逐字亮起。
   第 1 轮修改（worktrees/portfolio-3d-hero-brief/修改单-第1轮.md，注释里的 A2、C4 等是它的条目号）：
   - 要靠脚本才显示的东西只认这里加的 html.h3-ready（H1）；
   - 「减少动态效果」随时切换都跟着变（H2）；
   - 滚动里每帧先集中读布局、再集中写样式，不在视口附近的区块跳过，will-change 只在靠近时加（H7）。 */
(() => {
  if (!document.body.classList.contains('home3d')) return;
  const root = document.documentElement;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const smooth = t => t * t * (3 - 2 * t);
  const rmq = matchMedia('(prefers-reduced-motion: reduce)');
  let reduce = rmq.matches;
  const hasIO = 'IntersectionObserver' in window;

  /* ---------- 1. 进视口触发一次（D1：rootMargin 0、threshold .05）；四角小物件各自进视口才滑入（E3） ---------- */
  const ins = [...document.querySelectorAll('.h3-in, .h3-corner')];
  const showAll = () => ins.forEach(el => el.classList.add('is-in'));
  let inIO = null;
  if (hasIO) {
    inIO = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('is-in'); inIO.unobserve(e.target); }
    }), { rootMargin: '0px', threshold: 0.05 });
    ins.forEach(el => inIO.observe(el));
  } else showAll();

  /* ---------- 2. 磁吸（A2、H3） ----------
     鼠标在半身像外扩 150px 的带子里，力度按离半身像边缘的距离从 0 平滑升到 1（smoothstep），进到半身像范围内才是全力度。
     位移 =（鼠标 − 中心）÷ 3 × 力度，水平 ±90px、竖直 −40 ~ +28px；倾斜最多 ±6°。只处理真鼠标；首屏不在视口里时不处理。
     2026-12-10：2.5D 形象画出来以后（avatar3d.js 给 .h3-bust 加 is-gl），转动交给它，这里只平移、不再平面倾斜；开不了 WebGL 时照旧倾斜。 */
  const bust = document.querySelector('[data-magnet]');
  const hero = document.querySelector('.h3-hero');
  const fine = matchMedia('(hover: hover) and (pointer: fine)');
  const mag = { on: false, heroIn: true, mx: -1e5, my: -1e5, raf: 0, near: false, rect: null };
  const body = bust && bust.querySelector('.h3-bust__body'), glow = bust && bust.querySelector('.h3-bust__glow');
  const magReset = () => {
    if (mag.raf) { cancelAnimationFrame(mag.raf); mag.raf = 0; }
    mag.mx = mag.my = -1e5; mag.near = false;
    if (body) { body.classList.remove('is-near'); body.style.transform = ''; }
    if (glow) glow.style.transform = '';
  };
  const magApply = () => {
    mag.raf = 0;
    if (!mag.rect) { const r = bust.getBoundingClientRect(); mag.rect = { l: r.left, t: r.top + scrollY, w: r.width, h: r.height }; }  // 外层不跟着动；滚动、改窗口大小时作废重量
    const R = mag.rect, l = R.l, t = R.t - scrollY, r = l + R.w, b = t + R.h;
    const ox = Math.max(l - mag.mx, 0, mag.mx - r), oy = Math.max(t - mag.my, 0, mag.my - b);
    const k = smooth(clamp(1 - Math.hypot(ox, oy) / 150, 0, 1));
    if (k > 0) {
      const cx = l + R.w / 2, cy = t + R.h / 2;
      const dx = clamp((mag.mx - cx) / 3 * k, -90, 90), dy = clamp((mag.my - cy) / 3 * k, -40, 28);
      const tilt = bust.classList.contains('is-gl') ? 0 : 6 * k;
      const ry = clamp((mag.mx - cx) / (R.w / 2 + 150), -1, 1) * tilt;
      const rx = clamp(-(mag.my - cy) / (R.h / 2 + 150), -1, 1) * tilt;
      body.classList.add('is-near');
      body.style.transform = `perspective(1000px) translate3d(${dx.toFixed(1)}px,${dy.toFixed(1)}px,0) rotateX(${rx.toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg)`;
      if (glow) glow.style.transform = `translate3d(${(-dx * .35).toFixed(1)}px,${(-dy * .35).toFixed(1)}px,0)`;
      mag.near = true;
    } else if (mag.near) magReset();
  };
  const magAsk = () => { if (!mag.raf) mag.raf = requestAnimationFrame(magApply); };
  const onMove = e => {
    if (e.pointerType !== 'mouse' || !mag.heroIn) return;
    mag.mx = e.clientX; mag.my = e.clientY; magAsk();
  };
  const onLeave = () => { if (mag.near) magReset(); };
  const onOut = e => { if (!e.relatedTarget) onLeave(); };   // 鼠标离开文档
  const magOn = () => {
    if (mag.on || !bust || !body || reduce || !fine.matches) return;
    mag.on = true; mag.rect = null;
    addEventListener('pointermove', onMove, { passive: true });
    addEventListener('pointercancel', onLeave);
    addEventListener('blur', onLeave);
    document.addEventListener('mouseout', onOut);
  };
  const magOff = () => {
    if (!mag.on) return;
    mag.on = false;
    removeEventListener('pointermove', onMove);
    removeEventListener('pointercancel', onLeave);
    removeEventListener('blur', onLeave);
    document.removeEventListener('mouseout', onOut);
    magReset();
  };
  if (hero && hasIO) new IntersectionObserver(es => {
    mag.heroIn = es[es.length - 1].isIntersecting;
    if (!mag.heroIn && mag.near) magReset();
  }).observe(hero);
  fine.addEventListener?.('change', () => (fine.matches ? magOn() : magOff()));

  /* ---------- 3a. 逐字亮起：拆成一个个字（英文按词，标点并进前一个词；中文标点并进前一个字，都不断开 E2），读屏读另放的一整句 ---------- */
  const chars = document.querySelector('[data-chars]');
  const text = chars ? chars.textContent.trim() : '';
  let cells = [];
  const splitChars = () => {
    if (!chars || cells.length) return;
    const sr = document.createElement('span'); sr.className = 'h3-sr'; sr.textContent = text;
    const vis = document.createElement('span'); vis.setAttribute('aria-hidden', 'true');
    const toks = text.match(/[A-Za-z0-9’'\-]+[,.;:—!?…]*|[㐀-鿿][，。、；：！？—…」』）]*|\s+|./gu) || [];
    for (const tok of toks) {
      if (/^\s+$/.test(tok)) { vis.appendChild(document.createTextNode(' ')); continue; }
      const host = tok.length > 1 ? vis.appendChild(Object.assign(document.createElement('span'), { className: 'w' })) : vis;
      for (const ch of tok) {
        const c = document.createElement('span'); c.className = 'c'; c.textContent = ch;
        host.appendChild(c); cells.push(c);
      }
    }
    chars.textContent = ''; chars.append(sr, vis);
  };
  const joinChars = () => { if (chars && cells.length) { chars.textContent = text; cells = []; } };

  /* ---------- 3b. 图带：每行内容重复了三遍；起点往左挪一份，两头都不露底。行宽在图片加载完、窗口改大小时重量（B2） ---------- */
  const band = document.querySelector('[data-band]');
  const rows = band ? [...band.querySelectorAll('.h3-band__row')] : [];
  let sets = [];
  const measureBand = () => { sets = rows.map(r => r.scrollWidth / 3); ask(); };

  /* ---------- 3c. 叠卡（C4） ----------
     实测：每张卡的真实高度都 ≤ 窗口高 − 这张卡的 top − 24px（且宽 ≥768）才给容器加 .can-stack，CSS 和这里都只认这个类。
     各卡的 top、高度、文档位置在初始化、改窗口大小、卡片尺寸变化（字体加载完、文字放大）时算好缓存，滚动里不读样式。 */
  const stack = document.querySelector('[data-stack]');
  const items = stack ? [...stack.querySelectorAll('.h3-stack__item')] : [];
  const cards = items.map(it => it.firstElementChild);
  const st = { can: false, start: [], end: 0 };
  const px = v => parseFloat(v) || 0;
  const layoutStack = () => {
    if (!stack) return;
    const cs = getComputedStyle(stack), top0 = px(cs.getPropertyValue('--h3-top')), step = px(cs.getPropertyValue('--h3-step'));
    const tops = items.map((_, i) => top0 + i * step);
    const vh = innerHeight;
    const fits = !reduce && innerWidth >= 768 && cards.every((c, i) => c.offsetHeight <= vh - tops[i] - 24);
    if (fits !== st.can) { stack.classList.toggle('can-stack', fits); st.can = fits; }
    if (!fits) { cards.forEach(c => c.style.removeProperty('--s')); return; }
    // 吸住的起点 = 这一层在文档里的自然位置 − 它的 top（层高是 CSS 定的，按顺序累加）
    let y = stack.getBoundingClientRect().top + scrollY;
    st.start = items.map((it, i) => { const s = y - tops[i]; y += it.offsetHeight; return s; });
    st.end = st.start[st.start.length - 1];
    ask();
  };

  /* ---------- 哪些区块靠近视口（H7）：只更新靠近的，will-change 也只在靠近时加 ---------- */
  const live = new Map();
  const liveIO = hasIO ? new IntersectionObserver(es => {
    es.forEach(e => { live.set(e.target, e.isIntersecting); e.target.classList.toggle('is-live', e.isIntersecting && !reduce); });
    ask();
  }, { rootMargin: '300px 0px' }) : null;
  const isLive = el => !liveIO || live.get(el) === true;

  /* ---------- 每帧：先读、后写 ---------- */
  let ticking = 0;
  const update = () => {
    ticking = 0;
    if (reduce) return;
    // —— 读
    const vh = innerHeight, sy = scrollY;
    const bandR = band && isLive(band) ? band.getBoundingClientRect() : null;
    const stackOn = st.can && isLive(stack);
    const charsR = cells.length && isLive(chars) ? chars.getBoundingClientRect() : null;
    // —— 写
    if (bandR) {
      const offset = (vh - bandR.top) * 0.3;
      rows.forEach((row, n) => {
        const x = n === 0 ? -sets[n] + offset - 200 : -sets[n] - offset + 200;
        row.style.transform = `translate3d(${x.toFixed(1)}px,0,0)`;
      });
    }
    if (stackOn) {
      const n = items.length;
      cards.forEach((c, i) => {
        const p = i === n - 1 ? 0 : clamp((sy - st.start[i]) / Math.max(1, st.end - st.start[i]), 0, 1);
        c.style.setProperty('--s', (1 - p * (n - 1 - i) * 0.03).toFixed(4));
      });
    }
    if (charsR) {
      // E1：段落顶边刚进窗口底部时开始，顶边到窗口高 55% 处全部亮完
      const p = clamp((vh - charsR.top) / (vh * 0.45), 0, 1) * cells.length;
      cells.forEach((c, i) => { c.style.opacity = (0.32 + 0.68 * clamp(p - i, 0, 1)).toFixed(3); });
    }
  };
  function ask() { if (!ticking && !reduce) ticking = requestAnimationFrame(update); }
  const onScroll = () => { mag.rect = null; ask(); };
  let resizeT = 0;
  const onResize = () => { mag.rect = null; clearTimeout(resizeT); resizeT = setTimeout(() => { measureBand(); layoutStack(); }, 80); };

  /* ---------- 开、关（H2：「减少动态效果」随时切换） ---------- */
  const ro = 'ResizeObserver' in window ? new ResizeObserver(() => { measureBand(); layoutStack(); }) : null;
  const start = () => {
    splitChars();
    magOn();
    if (liveIO) [band, stack, chars].forEach(el => el && liveIO.observe(el));
    if (ro) { rows.forEach(r => ro.observe(r)); cards.forEach(c => ro.observe(c)); }
    band && band.querySelectorAll('img').forEach(img => { if (!img.complete) img.addEventListener('load', measureBand, { once: true }); });
    addEventListener('scroll', onScroll, { passive: true });
    addEventListener('resize', onResize, { passive: true });
    measureBand(); layoutStack(); ask();
  };
  const stop = () => {
    if (ticking) { cancelAnimationFrame(ticking); ticking = 0; }
    magOff();
    removeEventListener('scroll', onScroll);
    removeEventListener('resize', onResize);
    if (liveIO) liveIO.disconnect();
    live.clear();
    if (ro) ro.disconnect();
    [band, stack].forEach(el => el && el.classList.remove('is-live'));
    rows.forEach(r => { r.style.transform = ''; });
    cards.forEach(c => c.style.removeProperty('--s'));
    if (stack) { stack.classList.remove('can-stack'); st.can = false; }
    joinChars();
    if (inIO) inIO.disconnect();
    showAll();
  };
  rmq.addEventListener?.('change', e => {
    reduce = e.matches;
    if (reduce) stop();
    else {
      if (inIO) ins.forEach(el => { if (!el.classList.contains('is-in')) inIO.observe(el); });
      start();
    }
  });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { if (!reduce) { measureBand(); layoutStack(); } });
  addEventListener('load', () => { if (!reduce) { measureBand(); layoutStack(); } });

  if (reduce) { showAll(); if (inIO) inIO.disconnect(); }
  else start();
  root.classList.add('h3-ready');   // H1：到这里脚本已经跑起来，CSS 才开始把待淡入的东西先藏起来
})();
