(() => {
  // 站点给 html 开了 scroll-behavior:smooth。这一页的跳章动画由下面的脚本自己做；
  // 浏览器自带的平滑滚动留着的话，换井号时它会在我们定好位以后再推几像素。只在这一页关掉。
  document.documentElement.style.scrollBehavior = 'auto';
  const side = document.querySelector('.st-side');
  const main = document.querySelector('.st-main');
  const footer = document.querySelector('#contact');
  const links = [...side.querySelectorAll('a[href^="#"]:not([data-top])')];
  const sections = links.map(a => document.getElementById(a.hash.slice(1)));
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  let current = -1;

  function measureTop() {
    const height = document.querySelector('.topbar')?.offsetHeight || 69;
    document.body.style.setProperty('--st-top', height + 'px');
    return height;
  }

  function mark() {
    const line = innerHeight * 0.35;
    let index = 0;
    sections.forEach((section, i) => {
      if (section.getBoundingClientRect().top <= line) index = i;
    });
    if (main.getBoundingClientRect().bottom <= innerHeight) index = sections.length - 1;

    const away = footer.getBoundingClientRect().top <= side.getBoundingClientRect().bottom;
    if (away !== side.inert) {
      side.classList.toggle('is-away', away);
      side.inert = away;
    }
    if (index === current) return;
    current = index;
    links.forEach((link, i) => {
      link.classList.toggle('on', i === current);
      if (i === current) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    });
    if (side.scrollWidth > side.clientWidth) {
      const a = links[current];
      side.scrollTo({ left: a.offsetLeft - (side.clientWidth - a.offsetWidth) / 2,
        behavior: calm.matches ? 'instant' : 'smooth' });
    }
  }

  function layout() {
    measureTop();
    current = -1;
    mark();
  }
  window.addEventListener('scroll', mark, { passive: true });
  window.addEventListener('resize', layout);
  layout();

  // 所有入口都以章为单位，图上的旧锚点也落到所在章的小字。
  const chapter = hash => hash && document.getElementById(hash.slice(1))?.closest('.st-sec');
  const scroll = top => window.scrollTo({ top, behavior: 'instant' });
  let frame = null;
  let pendingHash = location.hash;

  function stop() {
    pendingHash = '';
    if (frame !== null) cancelAnimationFrame(frame);
    frame = null;
  }

  for (const type of ['wheel', 'touchstart', 'keydown', 'pointerdown']) {
    window.addEventListener(type, event => {
      if ((type === 'pointerdown' || type === 'touchstart') && event.target.closest?.('.st-side a')) return;
      stop();
    }, { passive: true });
  }

  function go(section, animate) {
    stop();
    const bar = measureTop();
    const from = scrollY;
    const to = section === sections[0] ? 0 : section.querySelector('.st-kicker').getBoundingClientRect().top + from - bar - 24;
    function finish() {
      frame = null;
      scroll(to);
      mark();
      section.focus({ preventScroll: true });
    }
    if (!animate || calm.matches || Math.abs(to - from) < 1) return finish();
    const start = performance.now();
    function step(now) {
      const t = Math.max(0, (now - start) / 900);
      if (t >= 1) return finish();
      const progress = t < 0.5 ? 4 * t ** 3 : 1 - (-2 * t + 2) ** 3 / 2;
      scroll(from + (to - from) * progress);
      frame = requestAnimationFrame(step);
    }
    frame = requestAnimationFrame(step);
  }

  document.querySelectorAll('.st-side a[href^="#"], .st-end [data-top], #contact a[href="#main"]').forEach(a => {
    a.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      const top = a.hasAttribute('data-top') || a.hash === '#main';
      history.replaceState(history.state, '', top ? location.pathname + location.search : a.hash);
      go(top ? sections[0] : chapter(a.hash), true);
    });
  });
  window.addEventListener('hashchange', () => {
    stop();
    const section = chapter(location.hash);
    if (section) go(section, false);
  });
  // 等浏览器自己的锚点定位及字体排版完成。期间若有用户操作，不再抢回滚动位置。
  window.addEventListener('load', async () => {
    await document.fonts.ready;
    requestAnimationFrame(() => {
      layout();
      const section = pendingHash && chapter(pendingHash);
      if (section && location.hash === pendingHash) go(section, false);
    });
  }, { once: true });

  const box = document.querySelector('.st-box');
  const view = box.querySelector('.st-box__view');
  const prev = box.querySelector('[data-prev]');
  const next = box.querySelector('[data-next]');
  let opener, gallery, index;

  // 长图下面还有内容时给底边加渐隐，滚到底就去掉。
  function more() {
    view.classList.toggle('is-more', view.scrollHeight - view.clientHeight - view.scrollTop > 4);
  }
  view.addEventListener('scroll', more, { passive: true });
  window.addEventListener('resize', () => { if (box.open) more(); });

  function show(i) {
    if (i < 0 || i >= gallery.length) return;
    index = i;
    const button = gallery[i];
    const picture = button.querySelector('img').cloneNode();
    picture.removeAttribute('loading');
    picture.removeAttribute('style');
    view.classList.toggle('is-phone', !!button.closest('.st-phone'));
    view.replaceChildren(picture);
    view.scrollTop = 0;
    picture.addEventListener('load', more);
    more();
    // 图注分成两段（如首图的「画面说明」和「署名」）时用 · 隔开，免得读成「App App」。
    const caption = button.closest('figure').querySelector(':scope > figcaption');
    const parts = caption ? [...caption.children].filter(el => el.tagName === 'SPAN') : [];
    box.querySelector('.st-box__caption').textContent =
      (parts.length ? parts.map(el => el.textContent.trim()).join(' · ') : caption?.textContent.trim()) || picture.alt;
    box.querySelector('.st-box__count').textContent = (i + 1) + ' / ' + gallery.length;
    prev.disabled = i === 0;
    next.disabled = i === gallery.length - 1;
  }

  main.querySelectorAll('[data-st-zoom]').forEach(button => {
    button.addEventListener('click', () => {
      opener = button;
      gallery = [...button.closest('.st-sec').querySelectorAll('[data-st-zoom]')];
      show(gallery.indexOf(button));
      document.body.classList.add('st-locked');
      box.showModal();
    });
  });
  prev.addEventListener('click', () => show(index - 1));
  next.addEventListener('click', () => show(index + 1));
  box.addEventListener('keydown', event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    show(index + (event.key === 'ArrowLeft' ? -1 : 1));
  });
  box.addEventListener('click', event => {
    if (event.target === box || event.target.closest('[data-close]')) box.close();
  });
  // Esc 的原生关闭和鼠标关闭共用清理逻辑。
  box.addEventListener('close', () => {
    document.body.classList.remove('st-locked');
    view.replaceChildren();
    opener.focus({ preventScroll: true });
  });
})();
