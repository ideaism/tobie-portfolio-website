/* 案例页顶栏：压在浅色纸上时变成一颗白玻璃胶囊（2026-12-09，卡 20261209-003 选「白玻璃 · 松开并加宽」）。
   只在案例页引入（build.py case_page()）；样子写在 case3d.css「顶栏压在浅色纸上」一段，这里只管加、去 .topbar 上的两个类：
   .is-pill  显示着的那张纸（兴业 SMT 有两张，用 offsetParent 认）把顶栏那一条整个垫住时加：纸顶 ≤ 0 且纸底 ≥ 顶栏高（69px）。
             在深色页头、「下一个项目」、页脚上面时去掉，顶栏是原来的深色。
   .is-ready 刚打开、刷新、从前进后退缓存回来时先不加：那几帧里浏览器自己跳到锚点或恢复滚动位置，顶栏直接到位、不走变形过渡；
             页面 load 完再过两帧才加（过渡写在 .is-ready 下面，系统开了「减少动态效果」也没有过渡）。
   脚本没加载时两个类都没有，顶栏就是深色。 */
(() => {
  const bar = document.querySelector('.case3d .topbar');
  const papers = [...document.querySelectorAll('.case3d .case-paper')];
  if (!bar || !papers.length) return;

  let raf = 0;
  const sync = () => {
    raf = 0;
    const paper = papers.find(el => el.offsetParent !== null);
    let on = false;
    if (paper) {
      const r = paper.getBoundingClientRect();
      on = r.top <= 0 && r.bottom >= bar.offsetHeight;
    }
    bar.classList.toggle('is-pill', on);
  };
  const queue = () => { if (!raf) raf = requestAnimationFrame(sync); };   // 滚动、改窗口大小：每帧最多算一次
  const ready = () => requestAnimationFrame(() => requestAnimationFrame(() => bar.classList.add('is-ready')));

  sync();
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', queue, { passive: true });
  if (document.readyState === 'complete') ready();
  else addEventListener('load', () => { sync(); ready(); }, { once: true });
  // 从前进后退缓存回来：窗口大小可能变了，先不带过渡地重新判断
  addEventListener('pageshow', e => {
    if (!e.persisted) return;
    bar.classList.remove('is-ready');
    sync();
    ready();
  });
  // 兴业 SMT 切换分页：显示着的那张纸换了（site.js 切换时也会发一次 scroll，这里不靠它）
  const tabs = document.querySelectorAll('.case3d .case-tab');
  if (tabs.length && 'MutationObserver' in window) {
    const mo = new MutationObserver(queue);
    tabs.forEach(t => mo.observe(t, { attributes: true, attributeFilter: ['hidden'] }));
  }
})();
