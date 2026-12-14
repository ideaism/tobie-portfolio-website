/* 仅在中文六页加载。改的是原节点，深链接和演示只有一份。 */
(() => {
  const data = document.querySelector('#pc-copy');
  if (!data) return;
  const cfg = JSON.parse(data.textContent);
  const screen = matchMedia('(min-width:' + cfg.width + 'px)');
  const track = document.documentElement.dataset.track || 'www';
  const updates = [];
  const bind = (node, field, desktop) => {
    if (!node) throw new Error('missing narrative target: ' + field);
    const mobile = node[field];
    updates.push(pc => { node[field] = pc ? desktop : mobile; });
  };
  const copy = (selector, value) => bind(document.querySelector(selector), 'textContent', value);
  const attr = (node, name, value) => {
    const old = node.getAttribute(name);
    updates.push(pc => node.setAttribute(name, pc ? value : old));
  };
  function home() {
    const lead = document.querySelector('.h3-hero__lead');
    bind(lead.firstChild, 'nodeValue', '');
    for (const el of lead.querySelectorAll('.trk')) bind(el, 'textContent', cfg.leads[el.dataset.t]);
    copy('.h3-hero__path [data-t="www"]', 'AI 产品与体验设计');
    copy('.h3-work .h3-head h2 + p', '每个项目，讲一个改变方案的决定。');
    copy('.h3-about__text p', cfg.about);
    // 只换卡片内的文字；窄屏恢复包含 wbr 断行点的原始标题。
    for (const card of document.querySelectorAll('[data-stack] > [data-slug]')) {
      const [title,summary,look] = cfg.cards[card.dataset.slug];
      const a = card.querySelector('h3 a');
      const orig = [...a.childNodes];
      updates.push(pc => pc ? a.replaceChildren(title) : a.replaceChildren(...orig));
      bind(card.querySelector('.h3-card__copy p'), 'textContent', summary);
      bind(card.querySelector('.h3-card__look').lastChild, 'nodeValue', look);
    }
    document.querySelectorAll('.h3-step__text').forEach((el,i) => {
      bind(el.querySelector('b'), 'textContent', cfg.methods[i][0]);
      bind(el.querySelector('small'), 'textContent', cfg.methods[i][1]);
    });
  }

  function cases() {
    const base = document.querySelector('main');
    const parts = document.createTreeWalker(base, NodeFilter.SHOW_TEXT);
    let node;
    while ((node = parts.nextNode())) {
      const key = node.data.trim();
      if (Object.hasOwn(cfg.text, key) && !node.parentElement.closest('script,style,.toc,.case-section > .label.label--teal')) {
        bind(node, 'nodeValue', node.data.replace(key, () => cfg.text[key]));
      }
    }
    const toc = base.querySelector('.toc');
    const article = base.querySelector('article.case-body');
    const links = [...toc.querySelectorAll('a')];
    const original = links.map(a => a.hash.slice('#section-'.length));
    const order = cfg.order.map(String);
    const sections = original.map(k => document.getElementById('section-' + k));
    if (original.length !== order.length || !original.every(k => order.includes(k))) {
      throw new Error('section order does not match source');
    }
    let num = 0;
    for (const k of order) {
      const idx = original.indexOf(k), label = cfg.labels[k];
      const extra = k === 'more';
      const n = extra ? '+' : String(++num).padStart(2, '0');
      bind(links[idx].querySelector('span'), 'textContent', n);
      bind(links[idx].lastChild, 'nodeValue', label);
      if (!extra) bind(sections[idx].querySelector(':scope > .label'), 'textContent', n + ' · ' + label);
    }
    // 不重建含有滚动位置或表单状态的原型。仅挪动顺序发生变化的整节。
    function place(parent, items, desired, selector) {
      const children = [...parent.querySelectorAll(selector)];
      desired.forEach((k,i) => {
        const el = items[original.indexOf(k)];
        if (el === children[i]) return;
        if (parent.moveBefore) parent.moveBefore(el, children[i]);
        else parent.insertBefore(el, children[i]);
        children.splice(children.indexOf(el), 1);
        children.splice(i, 0, el);
      });
    }
    updates.push(pc => {
      const target = pc ? order : original;
      place(toc,links,target,':scope > a');
      place(article,sections,target,':scope > .case-section');
    });
    attr(base.querySelector('.case-hero__actions a[href="#section-1"]'), 'href', '#section-' + order[0]);
    const next = base.querySelector('.case-next a');
    const [href,name] = cfg.routes[track] || cfg.routes.www;
    attr(next,'href',href);
    bind(next.querySelector('.next__name'),'textContent',name);
    const title = base.querySelector('.case-head h1').textContent.trim();
    if (cfg.text[title]) bind(document,'title',document.title.replace(title,cfg.text[title]));
    for (const el of base.querySelectorAll('[data-sittings],[data-loop]')) {
      const settings = JSON.parse(el.dataset.config);
      if (el.hasAttribute('data-sittings')) {
        const aria = '每个圆点代表一批操作，圆点越大，操作次数越多。';
        Object.assign(settings.i18n,{items:' 次',one:'1 次',span:'首尾相隔 ',aria});
        attr(el.querySelector('[data-plot] svg'),'aria-label',aria);
      } else {
        settings.b.card.a = '每件待定的事写成一张卡。拍板卡列选项，验收卡列自查结果，两类都附证据。最终决定由我做。';
        settings.b.wait.a = '不紧急、只有一个推荐选项的拍板卡，等满 3 天可以先试做可撤回的部分，仍待我决定。';
      }
      attr(el, 'data-config', JSON.stringify(settings));
    }
  }
  if (cfg.cards) home(); else cases();
  function apply(pc) {
    for (const action of updates) action(pc);
    document.documentElement.toggleAttribute('data-pc-story',pc);
    window.dispatchEvent(new Event('storychange'));
  }
  if (screen.matches) apply(true);
  screen.addEventListener('change', e => apply(e.matches));
})();
