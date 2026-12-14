/* 目录沿用 site.js。对比图只在控件就绪后叠放，方向键交给原生滑杆。 */
document.querySelectorAll('body.tpl .tpl-compare__stage').forEach(stage => {
  const range = stage.querySelector('input[type="range"]');
  const update = () => {
    const value = range.valueAsNumber;
    stage.style.setProperty('--tpl-split', value + '%');
    range.setAttribute('aria-valuetext', `改版前 ${value}%，改版后 ${100 - value}%`);
  };
  const move = event => {
    const box = stage.getBoundingClientRect();
    const percent = Math.round(100 * (event.clientX - box.left) / box.width);
    range.valueAsNumber = Math.max(0, Math.min(100, percent));
    update();
  };
  range.addEventListener('input', update);
  let touchStart;
  stage.addEventListener('pointerdown', event => {
    if (!event.isPrimary || event.button !== 0) return;
    touchStart = event.pointerType === 'touch' ? { x: event.clientX, y: event.clientY } : null;
    stage.setPointerCapture(event.pointerId);
    if (!touchStart) {
      range.focus({ preventScroll: true });
      move(event);
    }
  });
  stage.addEventListener('pointermove', event => {
    if (!event.isPrimary || !stage.hasPointerCapture(event.pointerId)) return;
    // 确认是横拖再移动分界线，避免上下翻页时图片突然切换。
    if (touchStart) {
      const dx = Math.abs(event.clientX - touchStart.x);
      if (dx < 6 || dx < Math.abs(event.clientY - touchStart.y)) return;
      touchStart = null;
    }
    move(event);
  });
  // 纵向手势由浏览器接管，取消手势或松手时浏览器自动释放捕获。
  stage.addEventListener('pointerup', event => {
    if (event.isPrimary && stage.hasPointerCapture(event.pointerId)) move(event);
  });
  update();
  stage.classList.add('tpl-compare__stage--ready');
});
