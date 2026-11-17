document.documentElement.classList.add('js');

/* top bar: hairline once the page scrolls */
const bar = document.querySelector('.topbar');
const onScroll = () => bar?.classList.toggle('is-scrolled', window.scrollY > 8);
onScroll(); window.addEventListener('scroll', onScroll, { passive: true });

/* mobile menu */
const menu = document.querySelector('.menu-btn');
const nav = document.querySelector('.nav');
if (menu && nav) {
  const set = open => { menu.setAttribute('aria-expanded', String(open)); nav.classList.toggle('is-open', open); };
  menu.addEventListener('click', () => { const open = menu.getAttribute('aria-expanded') !== 'true'; set(open); if (open) nav.querySelector('a')?.focus(); });
  nav.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') { set(false); menu.focus(); } });
}

/* reveal on scroll */
const reveal = [...document.querySelectorAll('.reveal')];
if ('IntersectionObserver' in window && reveal.length) {
  const io = new IntersectionObserver(entries => entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  reveal.forEach(el => io.observe(el));
} else reveal.forEach(el => el.classList.add('is-in'));

/* hero: the objects in the portrait and the method steps point at each other.
   Hover / focus shows a note beside the object and dims the rest; a tap pins it (touch has no hover). */
const hot = document.querySelector('.portrait .hot');
if (hot) {
  const dim = hot.querySelector('.hot__dim'), note = hot.querySelector('.hot__note');
  const spots = [...hot.querySelectorAll('.hot__spot')], steps = [...document.querySelectorAll('.method__step')];
  let pinned = null;
  const show = key => {
    const mine = spots.filter(s => s.dataset.key === key), step = steps.find(s => s.dataset.key === key);
    if (!mine.length || (!step && !mine[0].dataset.title)) return;
    const w = hot.clientWidth;
    // one round hole in the dim layer per object
    const holes = mine.map(s => { const r = s.dataset.r * w / 100; return `radial-gradient(circle at ${s.dataset.x}% ${s.dataset.y}%, transparent ${r}px, #000 ${r + 16}px)`; }).join(',');
    dim.style.maskImage = dim.style.webkitMaskImage = holes;
    dim.style.maskComposite = 'intersect'; dim.style.webkitMaskComposite = 'source-in';
    note.querySelector('b').textContent = step ? step.querySelector('b').textContent : mine[0].dataset.title;   // objects that are not a method step carry their own note
    note.querySelector('span').textContent = step ? step.querySelector('small').textContent : mine[0].dataset.sub;
    // which side of the object the note sits on, so it never leaves the frame
    const { x, y, r, side } = mine[0].dataset, X = +x, Y = +y, R = +r;
    note.style.cssText = '';
    if (side === 'right') { note.style.left = (X + R + 2) + '%'; note.style.top = (Y - 6) + '%'; }
    if (side === 'left') { note.style.right = (100 - X + R + 2) + '%'; note.style.top = (Y - 6) + '%'; }
    if (side === 'below') { note.style.right = (100 - X - R) + '%'; note.style.top = (Y + R + 2) + '%'; }
    hot.classList.add('is-on');
    spots.forEach(s => s.classList.toggle('is-active', s.dataset.key === key));
    steps.forEach(s => s.classList.toggle('is-active', s.dataset.key === key));
  };
  const clear = () => {
    if (pinned) return show(pinned);
    hot.classList.remove('is-on');
    spots.forEach(s => s.classList.remove('is-active')); steps.forEach(s => s.classList.remove('is-active'));
  };
  [...spots, ...steps].forEach(el => {
    el.addEventListener('mouseenter', () => show(el.dataset.key));
    el.addEventListener('mouseleave', clear);
    el.addEventListener('focus', () => show(el.dataset.key));
    el.addEventListener('blur', clear);
    el.addEventListener('click', e => { e.stopPropagation(); pinned = pinned === el.dataset.key ? null : el.dataset.key; pinned ? show(pinned) : clear(); });
  });
  document.addEventListener('click', () => { if (pinned) { pinned = null; clear(); } });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && pinned) { pinned = null; clear(); } });
}

/* case contents: highlight the section being read */
const tocLinks = [...document.querySelectorAll('.toc a')];
const sections = [...document.querySelectorAll('.case-section')];
if (tocLinks.length) {
  let ticking = false;
  const update = () => {
    ticking = false;
    let current = null;
    for (const s of sections) if (s.getBoundingClientRect().top < window.innerHeight * 0.35) current = s.id;
    tocLinks.forEach(a => a.classList.toggle('is-current', a.hash === '#' + current));
  };
  window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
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
    const pic = btn.querySelector('img') || btn.closest('.frame').querySelector('img');   // 'scroll' figures: the button sits beside the picture, not around it
    img.src = pic.currentSrc || pic.src; img.alt = pic.alt; link.href = img.src;
    cap.textContent = btn.closest('figure')?.querySelector('figcaption')?.textContent || pic.alt;
    box.showModal(); document.body.style.overflow = 'hidden';
  });
  box.querySelector('.lightbox__close').addEventListener('click', () => box.close());
  box.addEventListener('click', e => { if (e.target === box || e.target.classList.contains('lightbox__inner')) box.close(); });
  box.addEventListener('close', () => { document.body.style.overflow = ''; img.removeAttribute('src'); trigger?.focus(); });
}

/* figures with 'scroll': the picture scrolls inside a 16:9 window (CSS only);
   this just hides the "scroll to see more" hint once the bottom has been reached */
document.querySelectorAll('[data-scroll-shot]').forEach(shot => {
  const view = shot.querySelector('.shot-scroll__view');
  const update = () => shot.classList.toggle('is-end', view.scrollHeight - view.scrollTop - view.clientHeight < 4);
  view.addEventListener('scroll', update, { passive: true });
  view.querySelector('img')?.addEventListener('load', update);
  window.addEventListener('resize', update, { passive: true });
  update();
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

/* home shelf: one box is turned to show its cover; the others show their spines.
   Click a spine, use the arrows (buttons or keys), or filter by kind. Works without JS as a row of links. */
const shelf = document.querySelector('.shelf');
if (shelf) {
  const tapes = [...shelf.querySelectorAll('.tape')], details = [...shelf.querySelectorAll('.shelf__d')], tabs = [...shelf.querySelectorAll('.shelf__tab')];
  let current = Math.max(0, tapes.findIndex(el => el.classList.contains('is-open')));
  const shown = () => tapes.filter(el => !el.classList.contains('is-away'));
  const open = (i, focus) => {
    current = i;
    tapes.forEach((el, n) => {
      const on = n === i, spine = el.querySelector('.tape__spine'), cover = el.querySelector('.tape__cover');
      el.classList.toggle('is-open', on);
      spine.setAttribute('aria-expanded', on); spine.tabIndex = on ? -1 : 0; cover.tabIndex = on ? 0 : -1;
    });
    details.forEach((d, n) => { d.hidden = n !== i; });
    shelf.dispatchEvent(new CustomEvent('shelf:open', { detail: { i } }));        // the 3D shelf (shelf3d.js) follows
    if (focus) tapes[i].querySelector('.tape__cover').focus({ preventScroll: true });
    const row = shelf.querySelector('.shelf__row');
    if (row.scrollWidth > row.clientWidth) row.scrollTo({ left: Math.max(0, tapes[i].offsetLeft - row.offsetLeft - 24), behavior: 'smooth' });
  };
  const step = d => { const v = shown(), at = v.indexOf(tapes[current]); open(tapes.indexOf(v[(at + d + v.length) % v.length]), false); };
  const filter = kind => {
    tabs.forEach(b => b.setAttribute('aria-pressed', b.dataset.kind === kind));
    tapes.forEach(el => el.classList.toggle('is-away', kind !== 'all' && el.dataset.kind !== kind));
    shelf.dispatchEvent(new CustomEvent('shelf:filter'));
    if (tapes[current].classList.contains('is-away')) open(tapes.indexOf(shown()[0]), false);
  };
  tapes.forEach((el, i) => el.querySelector('.tape__spine').addEventListener('click', () => open(i, true)));
  shelf.querySelector('.shelf__nav--prev').addEventListener('click', () => step(-1));
  shelf.querySelector('.shelf__nav--next').addEventListener('click', () => step(1));
  shelf.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight') { step(1); e.preventDefault(); }
    if (e.key === 'ArrowLeft') { step(-1); e.preventDefault(); }
  });
  tabs.forEach(b => b.addEventListener('click', () => filter(b.dataset.kind)));
  shelf.addEventListener('shelf:pick', e => open(e.detail.i, false));           // a box was chosen in the 3D shelf
  const fromHash = () => { if (location.hash === '#explorations') filter('explore'); };
  addEventListener('hashchange', fromHash); fromHash();
  const pick = new URLSearchParams(location.search).get('box');   // ?box=3 opens the third box (used for screenshots and sharing)
  if (pick && tapes[pick - 1]) open(pick - 1, false);
}
