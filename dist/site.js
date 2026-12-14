document.documentElement.classList.add('js');

/* top bar (2026-12-14, one bar on every page; it no longer changes on scroll) */
/* mobile menu: the Menu pill opens the nav as a card under the bar; the pill again, Esc, a tap outside the card or on any link closes it */
const menu = document.querySelector('.topbar .menu-btn');
const nav = document.querySelector('.topbar .nav');
if (menu && nav) {
  const isOpen = () => menu.getAttribute('aria-expanded') === 'true';
  const set = open => { menu.setAttribute('aria-expanded', String(open)); nav.classList.toggle('is-open', open); };
  menu.addEventListener('click', () => { const open = !isOpen(); set(open); if (open) nav.querySelector('a')?.focus(); });
  nav.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && isOpen()) { set(false); menu.focus(); } });
  document.addEventListener('click', e => { if (isOpen() && !nav.contains(e.target) && !menu.contains(e.target)) set(false); });
}

/* home: light the nav item for the section on screen (#work, #explorations, #about, #contact); none on the hero or between them.
   The section that crosses a line 40% down the screen counts; at the very bottom, the last one (the footer is short). */
if (nav && nav.hasAttribute('data-spy')) {
  const items = [...nav.querySelectorAll('a[href^="#"]')].map(a => [a, document.getElementById(a.getAttribute('href').slice(1))]).filter(([, el]) => el);
  let raf = 0;
  const spy = () => {
    raf = 0;
    const line = innerHeight * 0.4;
    const bottom = innerHeight + scrollY >= document.documentElement.scrollHeight - 2;
    let on = null;
    items.forEach(([a, el]) => { const r = el.getBoundingClientRect(); if (r.height && r.top <= line && r.bottom > line) on = a; });
    if (bottom && items.length) on = items[items.length - 1][0];
    items.forEach(([a]) => { if (a === on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current'); });
  };
  const queue = () => { if (!raf) raf = requestAnimationFrame(spy); };
  spy(); addEventListener('scroll', queue, { passive: true }); addEventListener('resize', queue, { passive: true });
}

/* reveal on scroll */
const reveal = [...document.querySelectorAll('.reveal')];
if ('IntersectionObserver' in window && reveal.length) {
  const io = new IntersectionObserver(entries => entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  reveal.forEach(el => io.observe(el));
} else reveal.forEach(el => el.classList.add('is-in'));

/* case tabs (2026-11-18, only smt for now): one case page holding two projects.
   The page is built as jump links over stacked panels (readable without JS); this turns them into tabs.
   A hash opens its tab: #daton opens that panel, and a hash inside a panel (#section-3, #try) opens the panel holding it. */
const tabList = document.querySelector('[data-tablist]');
if (tabList) {
  const tabs = [...tabList.querySelectorAll('[data-tab]')];
  const panels = tabs.map(tab => document.getElementById(tab.dataset.tab));
  tabList.setAttribute('role', 'tablist');
  tabs.forEach((tab, n) => {
    tab.setAttribute('role', 'tab'); tab.setAttribute('aria-controls', panels[n].id);
    panels[n].setAttribute('role', 'tabpanel'); panels[n].setAttribute('aria-labelledby', tab.id);
  });
  const select = n => {
    tabs.forEach((tab, k) => { const on = k === n; tab.setAttribute('aria-selected', String(on)); tab.tabIndex = on ? 0 : -1; panels[k].hidden = !on; });
    window.dispatchEvent(new Event('scroll'));   // re-run the contents highlight for the panel now shown
  };
  const target = () => { try { return document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch { return null; } };
  const openHash = () => {
    const el = location.hash.length > 1 && target();
    const n = el ? panels.findIndex(p => p.contains(el)) : -1;
    if (n < 0) return false;
    const wasHidden = panels[n].hidden;
    select(n);
    if (panels.includes(el)) {   // a tab link: show the tab bar and the head of that tab
      const top = () => window.scrollTo({ top: 0, behavior: 'instant' });
      top();
      if (document.readyState !== 'complete') window.addEventListener('load', () => requestAnimationFrame(top), { once: true });   // the browser's own jump to the hash comes after this script
    }
    else if (wasHidden) el.scrollIntoView({ behavior: 'instant' });               // the browser could not scroll to it while it was hidden
    return true;
  };
  if (!openHash()) select(0);
  window.addEventListener('hashchange', openHash);
  const choose = n => {
    select(n); tabs[n].focus();
    history.replaceState(null, '', n === 0 ? location.pathname + location.search : '#' + panels[n].id);   // the first tab keeps the plain address
  };
  tabs.forEach((tab, n) => tab.addEventListener('click', e => { e.preventDefault(); choose(n); }));
  tabList.addEventListener('keydown', e => {
    const n = tabs.indexOf(document.activeElement);
    if (n < 0) return;
    const to = { ArrowRight: n + 1, ArrowLeft: n - 1, Home: 0, End: tabs.length - 1 }[e.key];
    if (to !== undefined) { e.preventDefault(); choose((to + tabs.length) % tabs.length); }
    else if (e.key === ' ') { e.preventDefault(); choose(n); }
  });
}

/* case contents: highlight the section being read */
const tocLinks = [...document.querySelectorAll('.toc a')];
let sections = [...document.querySelectorAll('.case-section')];
if (tocLinks.length) {
  let ticking = false;
  const update = () => {
    ticking = false;
    let current = null;
    for (const s of sections) if (s.offsetParent && s.getBoundingClientRect().top < window.innerHeight * 0.35) current = s.id;   // skip sections in a hidden tab
    tocLinks.forEach(a => a.classList.toggle('is-current', a.hash === '#' + current));
  };
  window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
  window.addEventListener('storychange', () => {
    sections = [...document.querySelectorAll('.case-section')];
    requestAnimationFrame(update);
  });
  update();
}

/* lightbox for figures */
const box = document.querySelector('.lightbox');
if (box) {
  let trigger;
  const img = box.querySelector('img'), cap = box.querySelector('p'), link = box.querySelector('a');
  document.addEventListener('click', e => {
    const btn = e.target.closest('[data-enlarge]');
    if (!btn) return;
    trigger = btn;
    const pic = btn.querySelector('img') || btn.closest('.frame, figure').querySelector('img');   // 'scroll' figures: the button sits beside the picture, not around it (2026-12-05: after the window, so the first img in the figure)
    img.src = btn.dataset.full || pic.currentSrc || pic.src; img.alt = pic.alt; link.href = img.src;   // data-full (2026-11-26): the page shows a smaller copy, the lightbox the full one
    cap.textContent = btn.closest('figure')?.querySelector('figcaption')?.textContent || pic.alt;
    box.showModal(); document.body.style.overflow = 'hidden';
  });
  box.querySelector('.lightbox__close').addEventListener('click', () => box.close());
  box.addEventListener('click', e => { if (e.target === box || e.target.classList.contains('lightbox__inner')) box.close(); });
  box.addEventListener('close', () => { document.body.style.overflow = ''; img.removeAttribute('src'); trigger?.focus(); });
}

/* figures with 'scroll': the picture scrolls inside a 16:9 window (CSS only);
   this hides the "scroll to see more" hint once the bottom has been reached, and (2026-11-25) hands the scroll
   distance to the 'sticky' layer as --st so a side column can ride up and then stay, like it does in the real app */
document.querySelectorAll('[data-scroll-shot]').forEach(shot => {
  const view = shot.querySelector('.shot-scroll__view');
  const sticky = shot.querySelector('.shot-scroll__sticky');
  const update = () => {
    shot.classList.toggle('is-end', view.scrollHeight - view.scrollTop - view.clientHeight < 4);
    if (sticky) shot.style.setProperty('--st', view.scrollTop);
  };
  view.addEventListener('scroll', update, { passive: true });
  view.querySelector('img')?.addEventListener('load', update);
  window.addEventListener('resize', update, { passive: true });
  // 2026-11-27: inside a hidden tab panel (figure kind 'tabs') the window measures 0 tall and reads as "at the end";
  // re-measure when the panel is shown, otherwise the hint and fade stay hidden on a picture that still scrolls
  if ('ResizeObserver' in window) new ResizeObserver(update).observe(view);
  update();
});

/* Scroll hand-off (2026-12-10, 设计审查库 trial 「滚动卡住」). The scroll windows above and the three campaign columns
   (prototype.js campaignLab) used to keep overscroll-behavior:contain all the time (card 20261126-005, rule M-11: reaching
   the end must not drag the page along). That also stopped every later wheel and swipe: with the pointer over a box at its
   end, the page would not scroll at all. Now contain is on only while a wheel or the keys are moving the box ([data-held],
   styles.css) and comes off once the box has been still for HOLD_MS; a wheel that keeps turning against the end keeps it on.
   So the push that reaches the end stays inside, and the next one scrolls the page. Touch never sets it: the browser keeps a
   swipe on the box it started in, and a new swipe should move the page at once. When a box comes to rest a fraction of a
   pixel short of an end, it is put on the end, so the next push is not spent on that fraction.
   "At its end" is asked of where the box last came to rest, not of where it is: the wheel listener is passive, so by the
   time it runs the browser has already moved the box, and a column with less room than one notch (the item and recipe
   columns: 96 px) would already read as "at the end" and never be held (measured 2026-12-10).
   Phones (≤640 px): the boxes do not scroll inside (styles.css); a tap on a window opens the whole picture in the lightbox. */
{
  const BOX = '.shot-scroll__view, .cp__col', HOLD_MS = 350;
  const rest = new WeakMap(), restTop = new WeakMap();   // restTop: where the box last came to rest (boxes start at the top)
  const room = (box, dir) => { const at = restTop.get(box) ?? 0; return dir > 0 ? box.scrollHeight - box.clientHeight - at : at; };
  const settle = box => {
    box.removeAttribute('data-held');
    const end = box.scrollHeight - box.clientHeight;
    if (box.scrollTop !== end && end - box.scrollTop < 1) box.scrollTop = end;
    else if (box.scrollTop > 0 && box.scrollTop < 1) box.scrollTop = 0;
    restTop.set(box, box.scrollTop);
  };
  const wait = box => { clearTimeout(rest.get(box)); rest.set(box, setTimeout(settle, HOLD_MS, box)); };
  // a wheel or key push: hold the box if it will move, or if it is already held (still the same push)
  const push = (box, dir) => {
    if (!box || !dir || box.scrollHeight - box.clientHeight < 1) return;
    if (!box.hasAttribute('data-held') && room(box, dir) < 1) return;   // at its end and resting: let the page have it
    box.setAttribute('data-held', '');
    wait(box);
  };
  document.addEventListener('wheel', e => push(e.target.closest?.(BOX), Math.sign(e.deltaY)), { passive: true });
  const KEYS = { ArrowDown: 1, PageDown: 1, End: 1, ' ': 1, ArrowUp: -1, PageUp: -1, Home: -1 };
  document.addEventListener('keydown', e => push(e.target.closest?.(BOX), (KEYS[e.key] || 0) * (e.key === ' ' && e.shiftKey ? -1 : 1)));
  // any movement (wheel, keys, touch, scrollbar, script) starts the count to rest again
  document.addEventListener('scroll', e => { if (e.target.matches?.(BOX)) wait(e.target); }, { capture: true, passive: true });

  /* Whole pixels. A 16:9 window 526.5 tall over a picture 957.83 tall has 431.33 to scroll; Chrome stops a finger at 431 and
     the next swipe is then spent on the last third of a pixel instead of moving the page (the challenge page at 1440 wide,
     measured 2026-12-10; with both heights rounded the next swipe moves the page). So both heights are rounded, again
     whenever the window changes size; a window in a hidden tab panel measures 0 and is done when its panel opens. */
  const fit = view => {
    const img = view.querySelector('img');
    if (!img) return;
    view.style.height = img.style.height = '';
    const vh = view.getBoundingClientRect().height, ih = img.getBoundingClientRect().height;
    if (vh && ih) { view.style.height = Math.round(vh) + 'px'; img.style.height = Math.round(ih) + 'px'; }
  };
  if ('ResizeObserver' in window) {
    const ro = new ResizeObserver(list => requestAnimationFrame(() => list.forEach(e => fit(e.target))));
    document.querySelectorAll('.shot-scroll__view').forEach(v => ro.observe(v));
  }

  const phone = matchMedia('(max-width:640px)');
  document.addEventListener('click', e => {
    const view = phone.matches && e.target.closest?.('.shot-scroll__view');
    if (view) view.closest('figure')?.querySelector('.shot-scroll__zoom')?.click();
  });
}

/* 「更多系统模块」 (2026-11-25, card 20261126-005): an open row's header sticks under the top bar (CSS).
   Closing it while it is stuck would leave the reader far below, in whatever came after the long body;
   so after closing, bring the row back to the top of the screen */
document.querySelectorAll('.case-module > summary').forEach(sum => {
  const d = sum.parentElement;
  sum.addEventListener('click', () => {
    if (!d.open) return;
    const bar = document.querySelector('.topbar')?.getBoundingClientRect().bottom || 0;
    if (d.getBoundingClientRect().top >= bar - 1) return;
    requestAnimationFrame(() => window.scrollBy({ top: d.getBoundingClientRect().top - bar, behavior: 'instant' }));   // not scrollIntoView: the page's scroll-padding (96px, for anchor jumps) would leave a gap
  });
});

/* decision log (2026-12-10, round 3 of the Agent Matrix page; build.py decisions_html): the page ships every decision laid flat,
   one after another (that is what shows without scripts and in print). Here it becomes "pick on the left, read on the right":
   a vertical tablist; all panels sit in one grid cell (CSS), so the card is as tall as the tallest and nothing below moves on a switch.
   At <=1000px the list is a sticky, sideways-scrolling strip under the top bar and only the current panel shows.
   If the panel's top has scrolled away when the reader switches, bring it back under the bar (or under the strip).
   "My pick" in the options row fills in ~200ms after a panel is first seen, once per panel; not with reduced motion */
document.querySelectorAll('[data-decisions]').forEach(box => {
  const tabs = [...box.querySelectorAll('[role="tab"]')];
  const panels = [...box.querySelectorAll('[data-panel]')];
  if (tabs.length < 2 || tabs.length !== panels.length) return;
  const rail = box.querySelector('[role="tablist"]');
  const count = box.querySelector('.decision__count');
  const steps = [...box.querySelectorAll('[data-step]')];
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const narrow = matchMedia('(max-width: 1000px)');
  const topbar = document.querySelector('.topbar');
  const setTop = () => box.style.setProperty('--decision-top', (topbar ? topbar.offsetHeight : 0) + 'px');
  setTop(); window.addEventListener('resize', setTop, { passive: true });
  box.classList.add('is-tabs');
  panels.forEach((p, k) => {
    p.setAttribute('role', 'tabpanel'); p.setAttribute('aria-labelledby', tabs[k].id); p.tabIndex = 0;
    if (!still.matches && p.querySelector('.decision__opt.is-picked')) p.classList.add('is-pre');
  });
  let cur = -1;
  const play = p => { if (!p.classList.contains('is-pre') || p.dataset.play) return; p.dataset.play = '1'; setTimeout(() => p.classList.remove('is-pre'), 200); };
  const seen = el => { const r = el.getBoundingClientRect(); return r.height > 0 && r.top < innerHeight * 0.85 && r.bottom > innerHeight * 0.15; };
  const maybePlay = p => { const o = p.querySelector('.decision__opts'); if (o && seen(o)) play(p); };
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { const p = e.target.closest('[data-panel]'); if (e.isIntersecting && p === panels[cur]) play(p); }),
      { rootMargin: '-15% 0px -15% 0px' });
    panels.forEach(p => { const o = p.querySelector('.decision__opts'); if (o) io.observe(o); });
  } else panels.forEach(p => p.classList.remove('is-pre'));
  const select = (i, focus) => {
    if (i === cur || i < 0 || i >= tabs.length) return;
    const first = cur < 0; cur = i;
    tabs.forEach((t, k) => { t.setAttribute('aria-selected', String(k === i)); t.tabIndex = k === i ? 0 : -1; });
    panels.forEach((p, k) => { p.classList.toggle('is-current', k === i); p.classList.remove('is-enter'); });
    if (!first && !still.matches) { void panels[i].offsetWidth; panels[i].classList.add('is-enter'); }
    if (count) count.textContent = `${i + 1} / ${tabs.length}`;
    steps.forEach(b => b.setAttribute('aria-disabled', String(b.dataset.step < 0 ? i === 0 : i === tabs.length - 1)));
    if (focus) tabs[i].focus({ preventScroll: true });
    if (narrow.matches) {   // keep the current pill in view inside the strip only: never moves the page
      const t = tabs[i];
      rail.scrollTo({ left: t.offsetLeft - (rail.clientWidth - t.offsetWidth) / 2, behavior: first || still.matches ? 'instant' : 'smooth' });
    }
    if (first) return;
    const under = narrow.matches ? rail.getBoundingClientRect().bottom : (topbar ? topbar.getBoundingClientRect().bottom : 0) + 16;
    const top = (narrow.matches ? panels[i].parentElement : box).getBoundingClientRect().top;   // the panel itself is mid fade-in (moved down a few px)
    if (top < under - 1) window.scrollBy({ top: top - under, behavior: 'instant' });   // not scrollIntoView: the page's scroll-padding would leave a gap
    maybePlay(panels[i]);
  };
  tabs.forEach((t, k) => t.addEventListener('click', () => select(k)));
  rail.addEventListener('keydown', e => {
    const k = e.key;
    const to = k === 'ArrowDown' || k === 'ArrowRight' ? cur + 1 : k === 'ArrowUp' || k === 'ArrowLeft' ? cur - 1 : k === 'Home' ? 0 : k === 'End' ? tabs.length - 1 : null;
    if (to === null) return;
    e.preventDefault(); select((to + tabs.length) % tabs.length, true);
  });
  steps.forEach(b => b.addEventListener('click', () => { if (b.getAttribute('aria-disabled') !== 'true') select(cur + Number(b.dataset.step)); }));
  const d = Number(box.dataset.default) || 0;
  select(d < tabs.length ? d : 0);
});

/* numbered pins (2026-11-26): pointing at or tabbing to a line under a figure enlarges the pin with the same number
   (styles.css keeps it still when the system asks for reduced motion) */
document.querySelectorAll('.pin-notes li[data-pin]').forEach(li => {
  const scope = li.closest('[data-pins]');
  if (!scope) return;
  const on = v => scope.querySelectorAll(`.pin-layer .pin[data-pin="${li.dataset.pin}"]`).forEach(p => p.classList.toggle('is-active', v));
  li.addEventListener('pointerenter', () => on(true));
  li.addEventListener('pointerleave', () => on(false));
  li.addEventListener('focus', () => on(true));
  li.addEventListener('blur', () => on(false));
});

/* image placeholders (2026-11-26): until a case picture has arrived its box shows the page colour, not the white frame
   behind it, so a jump through the contents on a slow connection does not flash white rectangles */
document.querySelectorAll('.case-body img').forEach(im => {
  if (im.complete) return;
  im.classList.add('is-wait');
  const done = () => im.classList.remove('is-wait');
  im.addEventListener('load', done, { once: true });
  im.addEventListener('error', done, { once: true });
});

/* structure mode: shows the components this page is built from */
const structure = document.querySelector('.structure-toggle');
if (structure) {
  structure.addEventListener('click', () => {
    const on = structure.getAttribute('aria-pressed') !== 'true';
    structure.setAttribute('aria-pressed', String(on));
    document.body.classList.toggle('show-structure', on);
  });
}

/* before/after box (2026-11-28, Agent Matrix 03): --pos is where the line sits, from the left; the "after" picture is cut away left of it.
   Mouse: press anywhere to jump there, then drag. Touch: only a sideways drag moves the line, an up-down swipe scrolls the page
   (styles.css touch-action: pan-y). Keyboard and screen readers use the hidden range on top. The two tags push the line to one end;
   with reduced motion they jump without the slide */
document.querySelectorAll('[data-compare]').forEach(box => {
  const range = box.querySelector('.compare__range');
  const calm = window.matchMedia('(prefers-reduced-motion: reduce)');
  const set = (v, anim) => {
    v = Math.max(0, Math.min(100, Math.round(v * 10) / 10));
    box.classList.toggle('is-anim', !!anim && !calm.matches);
    box.style.setProperty('--pos', v + '%');
    range.value = Math.round(v);
    range.setAttribute('aria-valuetext', Math.round(v) + '%');
  };
  const at = e => { const r = box.getBoundingClientRect(); return (e.clientX - r.left) / r.width * 100; };
  range.addEventListener('input', () => set(+range.value, false));
  box.querySelectorAll('.compare__tag').forEach(b => b.addEventListener('click', e => { e.stopPropagation(); set(+b.dataset.to, true); }));
  let drag = null;
  box.addEventListener('pointerdown', e => {
    if (e.target.closest('.compare__tag') || e.button > 0) return;
    drag = { id: e.pointerId, x: e.clientX, y: e.clientY, live: e.pointerType === 'mouse' };
    if (drag.live) { e.preventDefault(); box.setPointerCapture(e.pointerId); set(at(e), false); }
  });
  box.addEventListener('pointermove', e => {
    if (!drag || e.pointerId !== drag.id) return;
    if (!drag.live) {
      const dx = Math.abs(e.clientX - drag.x), dy = Math.abs(e.clientY - drag.y);
      if (dy > dx && dy > 6) { drag = null; return; }   // up-down: leave it to the page scroll
      if (dx < 6) return;
      drag.live = true;
      try { box.setPointerCapture(e.pointerId); } catch (_) {}
    }
    set(at(e), false);
  });
  const end = e => { if (drag && e.pointerId === drag.id) drag = null; };
  box.addEventListener('pointerup', end);
  box.addEventListener('pointercancel', end);
});

/* 「一张卡走一圈」 (2026-11-27, card 20261127-009; prototypes.py loop()). The page is drawn as version 3 with plain <span> blocks,
   so it reads the same without JS and in print; this turns the blocks into buttons, switches the three versions and opens one block's detail at a time.
   2026-12-10 (Agent Matrix regroup, preview branch, brief 07 §3B): the states are versions 1 / 2 / 3, cumulative; blocks added in the chosen
   version carry the dot. Switching fades leaving blocks out (200ms), then new ones in, and the stage eases to its new height (260ms), so what
   is below the diagram slides instead of jumping; none of it under reduced motion. The version buttons sit above the stage and do not move.
   Desktop: the detail sits at the bottom of the diagram. Phone (≤700px): stations start collapsed, the station name opens one,
   and the detail sits inside that station (or rail) under the block. Pictures get their src only when their block is opened. */
(() => {
  const roots = document.querySelectorAll('[data-loop]');
  if (!roots.length) return;
  const narrow = matchMedia('(max-width:700px)');
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const how = () => (still.matches ? 'instant' : 'smooth');
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  roots.forEach(root => {
    let cfg;
    try { cfg = JSON.parse(root.dataset.config); } catch { return; }
    const I = cfg.i18n, B = cfg.b;
    const stage = root.querySelector('[data-stage]'), detail = root.querySelector('[data-detail]');
    const seg = root.querySelector('[data-seg]'), segBtns = [...seg.querySelectorAll('[data-state]')];
    const boxes = [...root.querySelectorAll('[data-box]')];
    const stations = boxes.filter(b => b.classList.contains('lp-st'));
    const rails = boxes.filter(b => b.classList.contains('lp-rail'));
    let state = cfg.def, openBtn = null, before = null, after = null, leaving = 0;

    const ids = box => cfg.boxes[box].filter(id => B[id].v <= state);
    const blockHTML = id => {
      const isNew = B[id].v === state;
      return `<button type="button" class="lp-b${isNew ? ' lp-b--new' : ''}" data-id="${id}" aria-pressed="false">`
        + (isNew ? '<span class="lp-b__dot" aria-hidden="true"></span>' : '')
        + `<span class="lp-b__t">${esc(B[id].n)}</span>` + (isNew ? `<span class="sr-only">${esc(I.sr_new)}</span>` : '') + '</button>';
    };

    /* phone: station name → open / close; the badge says how many blocks the station has now, 「收起」 while open */
    const badge = st => {
      const t = st.querySelector('[data-badge]');
      if (t) t.textContent = st.classList.contains('is-open') ? I.close : String(st.querySelectorAll('.lp-b').length);
    };
    const setOpen = (st, on) => {
      st.classList.toggle('is-open', on);
      st.querySelector('.lp-st__tog')?.setAttribute('aria-expanded', String(on));
      badge(st);
    };
    stations.forEach(st => {
      const tog = document.createElement('button');
      tog.type = 'button'; tog.className = 'lp-st__tog';
      tog.setAttribute('aria-expanded', 'false'); tog.setAttribute('aria-controls', st.querySelector('[data-list]').id);
      tog.innerHTML = `<span class="lp-st__tl">${st.querySelector('.lp-st__label').innerHTML}</span><span class="lp-st__badge" data-badge></span>`;
      st.querySelector('.lp-st__h').appendChild(tog);
      tog.addEventListener('click', () => {
        // keep this station's top edge where it is on screen, also when its detail goes with it
        const top = st.getBoundingClientRect().top, on = !st.classList.contains('is-open');
        if (!on && openBtn && st.contains(openBtn)) close(false);
        setOpen(st, on);
        const d = st.getBoundingClientRect().top - top;
        if (Math.abs(d) >= 0.5) window.scrollBy({ top: d, behavior: 'instant' });
      });
    });

    const render = animate => {
      boxes.forEach(box => {
        const list = box.querySelector('[data-list]');
        const had = new Set([...list.querySelectorAll('[data-id]')].map(b => b.dataset.id));
        list.innerHTML = ids(box.dataset.box).map(blockHTML).join('');
        if (animate) list.querySelectorAll('.lp-b').forEach(b => { if (!had.has(b.dataset.id)) b.classList.add('is-enter'); });
      });
      rails.forEach(r => r.classList.toggle('is-empty', !r.querySelector('.lp-b')));
      stations.forEach(st => {
        const empty = !st.querySelector('.lp-b');
        st.classList.toggle('is-empty', empty);
        if (empty) setOpen(st, false); else badge(st);
      });
    };

    /* the detail */
    const fill = id => {
      const b = B[id], im = b.img;
      const fig = im ? `<figure class="lp-fig"><button type="button" class="enlarge" data-enlarge aria-label="${esc(I.zoom + b.n)}">`
        + `<img src="${esc(im.src)}"${im.w ? ` width="${im.w}" height="${im.h}"` : ''} alt="${esc(b.n)}" decoding="async"></button>`
        + `<figcaption>${esc(I.cap)}</figcaption></figure>` : '';
      detail.innerHTML = `<div class="lp-detail__body${im ? ' lp-detail__body--img' : ''}"><dl>`
        + `<dt>${esc(I.q)}</dt><dd class="lp-q">${esc(b.q)}</dd>`
        + `<dt>${esc(I.a)}</dt><dd>${esc(b.a)}</dd></dl>${fig}</div>`;
    };
    window.addEventListener('storychange', () => {
      Object.assign(B, JSON.parse(root.dataset.config).b);
      if (openBtn) fill(openBtn.dataset.id);
    });
    const open = btn => {
      const ref = btn.getBoundingClientRect().top;
      if (!openBtn) { before = window.scrollY; after = null; }
      openBtn?.setAttribute('aria-pressed', 'false');
      openBtn = btn; btn.setAttribute('aria-pressed', 'true');
      const host = narrow.matches ? btn.closest('.lp-st, .lp-rail') : stage;
      if (detail.parentElement !== host) host.appendChild(detail);
      fill(btn.dataset.id);
      // moving the detail out of a station above this one must not move the block that was just tapped
      const d = btn.getBoundingClientRect().top - ref;
      if (Math.abs(d) >= 0.5) window.scrollBy({ top: d, behavior: 'instant' });
      // if the detail's bottom is off screen, scroll only until it is all in view ('nearest'), never past its top
      const r = detail.getBoundingClientRect();
      if (r.bottom > innerHeight) {
        const bar = document.querySelector('.topbar')?.getBoundingClientRect().bottom || 0;
        const by = Math.min(r.bottom - innerHeight + 8, r.top - bar - 8);
        if (by > 0) {
          const max = document.documentElement.scrollHeight - innerHeight;
          after = Math.min(max, Math.round(window.scrollY + by));
          window.scrollTo({ top: after, behavior: how() });
        }
      }
    };
    // closing puts the page back where it was before the detail scrolled it into view (if the reader has not scrolled since)
    function close(restore = true) {
      if (!openBtn) return null;
      const btn = openBtn;
      btn.setAttribute('aria-pressed', 'false'); openBtn = null;
      detail.innerHTML = '';
      if (restore && after !== null && Math.abs(window.scrollY - after) < 2) window.scrollTo({ top: before, behavior: how() });
      before = after = null;
      return btn;
    }

    /* the stage follows its content's height; when switching it eases from the old height to the new one (2026-12-10 small fix 3) */
    let want = state, sizing = 0;
    const unsize = () => { clearTimeout(sizing); stage.style.height = ''; stage.classList.remove('is-sizing'); };
    const resize = h0 => {
      const h1 = stage.offsetHeight;
      if (Math.abs(h1 - h0) < 1) return;
      stage.style.height = h0 + 'px';
      stage.classList.add('is-sizing');
      void stage.offsetHeight;
      stage.style.height = h1 + 'px';
      sizing = setTimeout(unsize, 300);
    };
    const setState = (s, animate = true) => {
      if (s === want) return;
      close();
      clearTimeout(leaving);
      stage.querySelectorAll('.lp-b.is-leave').forEach(b => b.classList.remove('is-leave'));
      const next = want = s, anim = animate && !still.matches;
      segBtns.forEach(b => b.setAttribute('aria-pressed', String(Number(b.dataset.state) === next)));
      const go = () => {
        if (next === state) return;
        const h0 = stage.getBoundingClientRect().height;
        unsize();
        state = next; render(anim);
        if (anim) resize(h0);
      };
      const out = anim ? [...stage.querySelectorAll('.lp-b')].filter(b => B[b.dataset.id].v > next) : [];
      if (!out.length || next === state) { go(); return; }
      out.forEach(b => b.classList.add('is-leave'));
      leaving = setTimeout(go, 200);
    };

    stage.addEventListener('click', e => {
      const b = e.target.closest('button.lp-b');
      if (!b) return;
      if (b === openBtn) close(); else open(b);
    });
    root.addEventListener('keydown', e => {
      if (e.key !== 'Escape' || !openBtn) return;
      e.preventDefault();
      close()?.focus({ preventScroll: true });
    });
    segBtns.forEach(b => b.addEventListener('click', () => setState(Number(b.dataset.state))));
    narrow.addEventListener?.('change', () => close(false));
    // print is always version 3
    let printed = null;
    window.addEventListener('beforeprint', () => { if (state !== cfg.def) { printed = state; setState(cfg.def, false); } });
    window.addEventListener('afterprint', () => { if (printed) { setState(printed, false); printed = null; } });

    seg.hidden = false;
    root.classList.add('is-js');
    render(false);
  });
})();
