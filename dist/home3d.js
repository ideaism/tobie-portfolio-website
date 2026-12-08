/* 首页试做「3D 首屏」版（2026-12-08，预览分支 preview/3d-hero）：只在首页引入。
   1. 进视口淡入一次  2. 半身像磁吸（鼠标）  3. 跟着滚动：图带横移、叠卡缩小、逐字亮起。
   滚动监听 passive + requestAnimationFrame；系统开了「减少动态效果」时 2、3 全部不做，页面直接是最终样子。 */
(() => {
  if (!document.body.classList.contains('home3d')) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

  /* 1. 进视口触发一次 */
  const ins = [...document.querySelectorAll('.h3-in, .h3-about__hero')];
  if (!reduce && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
    }), { rootMargin: '0px 0px -10% 0px' });
    ins.forEach(el => io.observe(el));
  } else ins.forEach(el => el.classList.add('is-in'));

  /* 2. 磁吸：鼠标进到半身像外扩 150px 的范围内，位移 =（鼠标 − 中心）÷ 3，再按位置转最多 ±6°；柔光朝反方向挪。
     触屏（没有悬停）不接，CSS 里改成缓慢上下浮动。 */
  const bust = document.querySelector('[data-magnet]');
  if (bust && !reduce && matchMedia('(hover: hover) and (pointer: fine)').matches) {
    const body = bust.querySelector('.h3-bust__body'), glow = bust.querySelector('.h3-bust__glow');
    let mx = 0, my = 0, raf = 0, near = false;
    const apply = () => {
      raf = 0;
      const r = bust.getBoundingClientRect();     // 外层不跟着动，量它才稳
      const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      const inside = mx >= r.left - 150 && mx <= r.right + 150 && my >= r.top - 150 && my <= r.bottom + 150;
      if (inside) {
        const dx = (mx - cx) / 3, dy = (my - cy) / 3;
        const ry = clamp((mx - cx) / (r.width / 2 + 150), -1, 1) * 6;
        const rx = clamp(-(my - cy) / (r.height / 2 + 150), -1, 1) * 6;
        body.classList.add('is-near');
        body.style.transform = `perspective(1000px) translate3d(${dx.toFixed(1)}px,${dy.toFixed(1)}px,0) rotateX(${rx.toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg)`;
        if (glow) glow.style.transform = `translate3d(${(-dx * .35).toFixed(1)}px,${(-dy * .35).toFixed(1)}px,0)`;
      } else if (near) {
        body.classList.remove('is-near');
        body.style.transform = '';
        if (glow) glow.style.transform = '';
      }
      near = inside;
    };
    const move = e => { mx = e.clientX; my = e.clientY; if (!raf) raf = requestAnimationFrame(apply); };
    window.addEventListener('pointermove', move, { passive: true });
    document.documentElement.addEventListener('pointerleave', () => { mx = my = -1e5; if (!raf) raf = requestAnimationFrame(apply); });
    window.addEventListener('scroll', () => { if (near && !raf) raf = requestAnimationFrame(apply); }, { passive: true });
  }

  if (reduce) return;

  /* 3a. 逐字亮起：拆成一个个字（英文按词包一层不断行），读屏读的是另放的一整句 */
  const chars = document.querySelector('[data-chars]');
  let cells = [];
  if (chars) {
    const text = chars.textContent.trim();
    const sr = document.createElement('span'); sr.className = 'h3-sr'; sr.textContent = text;
    const vis = document.createElement('span'); vis.setAttribute('aria-hidden', 'true');
    for (const tok of text.match(/[A-Za-z0-9’'\-]+|\s+|./gu) || []) {
      if (/^\s+$/.test(tok)) { vis.appendChild(document.createTextNode(' ')); continue; }
      const host = tok.length > 1 ? vis.appendChild(Object.assign(document.createElement('span'), { className: 'w' })) : vis;
      for (const ch of tok) {
        const c = document.createElement('span'); c.className = 'c'; c.textContent = ch;
        host.appendChild(c); cells.push(c);
      }
    }
    chars.textContent = ''; chars.append(sr, vis);
  }

  /* 3b. 图带：每行内容重复了三遍；起点往左挪一份，两头都不露底 */
  const band = document.querySelector('[data-band]');
  const rows = band ? [...band.querySelectorAll('.h3-band__row')] : [];
  let sets = [];
  const measure = () => { sets = rows.map(r => r.scrollWidth / 3); };

  /* 3c. 叠卡：只在 ≥768 宽、≥700 高时（和 CSS 同一个条件）。第 i 张从它吸住开始、到最后一张吸住为止，从 1 缩到 1 − (总数 − 1 − i) × 0.03 */
  const stackMQ = matchMedia('(min-width: 768px) and (min-height: 700px)');
  const stack = document.querySelector('[data-stack]');
  const items = stack ? [...stack.querySelectorAll('.h3-stack__item')] : [];

  let ticking = false;
  const update = () => {
    ticking = false;
    const vh = innerHeight;
    if (band) {
      const r = band.getBoundingClientRect();
      if (r.bottom > -200 && r.top < vh + 200) {
        const offset = (vh - r.top) * 0.3;
        rows.forEach((row, n) => {
          const x = n === 0 ? -sets[n] + offset - 200 : -sets[n] - offset + 200;
          row.style.transform = `translate3d(${x.toFixed(1)}px,0,0)`;
        });
      }
    }
    if (items.length) {
      if (stackMQ.matches) {
        const n = items.length, top0 = stack.getBoundingClientRect().top + scrollY;
        const H = vh * .85, topPx = parseFloat(getComputedStyle(items[0]).top) || 128;
        const start = i => top0 + i * H - (topPx + i * 28);
        const end = start(n - 1);
        items.forEach((it, i) => {
          const p = i === n - 1 ? 0 : clamp((scrollY - start(i)) / Math.max(1, end - start(i)), 0, 1);
          it.firstElementChild.style.setProperty('--s', (1 - p * (n - 1 - i) * 0.03).toFixed(4));
        });
      } else items.forEach(it => it.firstElementChild.style.removeProperty('--s'));
    }
    if (cells.length) {
      const r = chars.getBoundingClientRect();
      const p = clamp((vh * .8 - r.top) / (vh * .6 + r.height), 0, 1) * cells.length;
      cells.forEach((c, i) => { c.style.opacity = (0.2 + 0.8 * clamp(p - i, 0, 1)).toFixed(3); });
    }
  };
  const ask = () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
  measure(); update();
  window.addEventListener('scroll', ask, { passive: true });
  window.addEventListener('resize', () => { measure(); ask(); }, { passive: true });
})();
