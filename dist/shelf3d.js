/* Home shelf, 3D version (2026-11-18, card 20261117-025): the boxes on the shelf are real boxes in a three.js scene.
   The HTML shelf (.shelf__row) stays in the page as the accessible layer and as the fallback when WebGL is missing
   or the visitor asked for reduced motion; this module only draws what that markup already says.
   Artwork: every cover and spine is painted on a canvas from the same data the HTML version uses (data-art on each .tape).
   Product screens are only cropped and tilted, never recoloured: covers use an unlit material so their colours stay exact. */
import * as THREE from './vendor/three.module.min.js';

const shelf = document.querySelector('.shelf');
const stage = shelf && shelf.querySelector('.shelf__stage');
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

function webglOk() {
  try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch (e) { return false; }
}

if (shelf && stage && !reduced && webglOk()) start().catch(err => { console.warn('shelf3d: falling back to the flat shelf', err); shelf.classList.remove('shelf--3d'); });

async function start() {
  const tapes = [...shelf.querySelectorAll('.tape')];
  const css = getComputedStyle(shelf);
  const px = name => parseFloat(css.getPropertyValue(name));
  // a slim case, close to a tape sleeve: cover 0.64 of its height, spine 0.165
  const H = 3, W = H * 0.64, D = H * 0.165, GAP = 0.07;
  const SANS = '"Atkinson Hyperlegible Next","PingFang SC","Hiragino Sans GB","Noto Sans SC","Microsoft YaHei",sans-serif';
  const MONO = '"Atkinson Hyperlegible Mono","PingFang SC","Hiragino Sans GB","Noto Sans SC","Microsoft YaHei",monospace';
  try { await Promise.all([document.fonts.load('800 60px "Atkinson Hyperlegible Next"'), document.fonts.load('500 30px "Atkinson Hyperlegible Mono"')]); } catch (e) { /* system fonts will do */ }

  /* ---------- artwork ---------- */
  const items = tapes.map((el, i) => {
    const st = getComputedStyle(el);
    return {
      i, el, kind: el.dataset.kind, small: el.classList.contains('tape--s'),
      colour: st.getPropertyValue('--c').trim(), on: st.getPropertyValue('--on').trim(),
      no: el.querySelector('.tape__no').textContent, name: el.querySelector('.tape__name').textContent, year: el.querySelector('.tape__year').textContent,
      meta: el.querySelector('.tape__band small').textContent, art: JSON.parse(el.dataset.art), href: el.querySelector('.tape__cover').href,
      ext: el.querySelector('.tape__cover').target === '_blank',
    };
  });
  const loadImage = src => new Promise((ok, no) => { const im = new Image(); im.onload = () => ok(im); im.onerror = no; im.src = src; });
  const images = await Promise.all(items.map(it => loadImage(it.art.src)));

  const CH = 1116, CW = Math.round(CH * W / H), SW = Math.round(CH * D / H), K = CH / 372;   // K: canvas px per CSS px when a box is 372px tall
  const roundRect = (g, x, y, w, h, r) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };

  function paintCover(it, im) {
    const c = document.createElement('canvas'); c.width = CW; c.height = CH;
    const g = c.getContext('2d'), a = it.art, bandH = Math.round(76 * K), AH = CH - bandH;
    g.fillStyle = a.bg; g.fillRect(0, 0, CW, AH);
    if (a.glow) { const gr = g.createRadialGradient(CW * .5, AH * .4, 0, CW * .5, AH * .4, CW * .9); gr.addColorStop(0, `rgba(${a.glow},.34)`); gr.addColorStop(.7, `rgba(${a.glow},0)`); g.fillStyle = gr; g.fillRect(0, 0, CW, AH); }
    g.save(); g.beginPath(); g.rect(0, 0, CW, AH); g.clip();
    if (a.mode === 'fill') {            // object-fit: cover, focus at fx% fy%
      const s = Math.max(CW / im.width, AH / im.height), w = im.width * s, h = im.height * s;
      g.drawImage(im, (CW - w) * a.fx / 100, (AH - h) * a.fy / 100, w, h);
    } else {                            // left / top / width in % of the art box, optional top crop to an aspect ratio
      const x = CW * a.x / 100, y = AH * a.y / 100, w = CW * a.w / 100, r = (a.r || 0) * K;
      let sh = im.height, h = w * im.height / im.width;
      if (a.crop) { h = w * a.crop[1] / a.crop[0]; sh = Math.min(im.height, im.width * a.crop[1] / a.crop[0]); }
      if (a.shadow) { g.save(); g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 30 * K; g.shadowOffsetY = 16 * K; g.fillStyle = '#000'; roundRect(g, x + 8 * K, y + 10 * K, w - 16 * K, h - 20 * K, r); g.fill(); g.restore(); }
      g.save(); roundRect(g, x, y, w, h, r); g.clip(); g.drawImage(im, 0, 0, im.width, sh, x, y, w, h); g.restore();
      if (a.line) { g.strokeStyle = 'rgba(255,255,255,.14)'; g.lineWidth = Math.max(1, K); roundRect(g, x, y, w, h, r); g.stroke(); }
    }
    g.restore();
    g.fillStyle = it.colour; g.fillRect(0, AH, CW, bandH);
    g.fillStyle = it.on; g.textBaseline = 'alphabetic';
    g.font = `800 ${Math.round(19.5 * K)}px ${SANS}`; g.fillText(it.name, 16 * K, AH + 35 * K);
    g.globalAlpha = .82; g.font = `500 ${Math.round(11 * K)}px ${MONO}`; g.fillText(it.meta, 16 * K, AH + 56 * K, CW - 32 * K); g.globalAlpha = 1;
    return c;
  }

  function paintSpine(it) {
    const c = document.createElement('canvas'); c.width = SW; c.height = CH;
    const g = c.getContext('2d');
    g.fillStyle = it.colour; g.fillRect(0, 0, SW, CH);
    // a printed sleeve: soft light along the left edge, soft shade along the right
    let gr = g.createLinearGradient(0, 0, SW, 0); gr.addColorStop(0, 'rgba(255,255,255,.20)'); gr.addColorStop(.16, 'rgba(255,255,255,0)'); gr.addColorStop(.8, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,.22)');
    g.fillStyle = gr; g.fillRect(0, 0, SW, CH);
    g.fillStyle = it.on; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.globalAlpha = .8; g.font = `500 ${Math.round(11 * K)}px ${MONO}`; g.fillText(it.no, SW / 2, 22 * K); g.fillText(it.year, SW / 2, CH - 20 * K, SW - 10 * K); g.globalAlpha = 1;
    // the name runs down the spine: CJK upright, Latin turned a quarter clockwise (what writing-mode: vertical-rl does)
    const size = Math.round(21 * K), cjk = /[⺀-鿿豈-﫿＀-￯]/;
    g.font = `800 ${size}px ${SANS}`;
    const runs = []; for (const ch of it.name) { const k = cjk.test(ch) ? 'c' : 'l'; if (runs.length && runs[runs.length - 1].k === k && k === 'l') runs[runs.length - 1].t += ch; else runs.push({ k, t: ch }); }
    runs.forEach(r => { r.len = r.k === 'c' ? size * 1.12 : g.measureText(r.t).width; });
    let y = CH / 2 - runs.reduce((s, r) => s + r.len, 0) / 2;
    runs.forEach(r => {
      if (r.k === 'c') g.fillText(r.t, SW / 2, y + r.len / 2);
      else { g.save(); g.translate(SW / 2, y + r.len / 2); g.rotate(Math.PI / 2); g.fillText(r.t, 0, 0); g.restore(); }
      y += r.len;
    });
    return c;
  }

  /* ---------- scene ---------- */
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.domElement.className = 'shelf__canvas';
  stage.appendChild(renderer.domElement);
  shelf.classList.add('shelf--3d');                      // shows the stage (so it has a size) and tucks the flat row away
  const maxAniso = renderer.capabilities.getMaxAnisotropy();
  const tex = canvas => { const t = new THREE.CanvasTexture(canvas); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = maxAniso; return t; };

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(9, 2, 1, 160);    // a long lens: little distortion, like a product shot
  const VIEW_H = 4.36;                                   // world units visible top to bottom at the shelf
  const camZ = (VIEW_H / 2) / Math.tan(THREE.MathUtils.degToRad(camera.fov / 2));
  camera.position.set(0, camZ * 0.04, camZ); camera.lookAt(0, -0.05, 0);

  scene.add(new THREE.HemisphereLight(0xffffff, 0xcfd8d3, 2.25));
  const key = new THREE.DirectionalLight(0xffffff, 1.15); key.position.set(-5, 4, 9); scene.add(key);             // front-left: models the faces while a box turns
  // the shadow under each box is a soft painted ellipse that follows it: smooth on every device, no shadow maps needed
  const blob = (() => { const c = document.createElement('canvas'); c.width = 256; c.height = 64; const g = c.getContext('2d');
    g.translate(128, 32); g.scale(1, 0.25); const gr = g.createRadialGradient(0, 0, 0, 0, 0, 128); gr.addColorStop(0, 'rgba(14,42,39,.55)'); gr.addColorStop(.45, 'rgba(14,42,39,.26)'); gr.addColorStop(1, 'rgba(14,42,39,0)');
    g.fillStyle = gr; g.fillRect(-128, -128, 256, 256); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const blobGeo = new THREE.PlaneGeometry(1, 1), blobMat = new THREE.MeshBasicMaterial({ map: blob, transparent: true, depthWrite: false });

  const geo = new THREE.BoxGeometry(W, H, D);
  const looks = items.map((it, n) => {
    const side = new THREE.Color(it.colour).multiplyScalar(0.82);
    const edge = new THREE.MeshStandardMaterial({ color: side, roughness: 0.62 });
    const spine = new THREE.MeshStandardMaterial({ map: tex(paintSpine(it)), roughness: 0.5 });
    const cover = new THREE.MeshBasicMaterial({ map: tex(paintCover(it, images[n])) });     // unlit: screen colours stay exact
    const back = new THREE.MeshStandardMaterial({ color: new THREE.Color(it.colour), roughness: 0.62 });
    return [edge, spine, edge, edge, cover, back];        // +x, -x (spine), +y, -y, +z (cover), -z
  });

  /* ---------- the row: a window of slots that wraps around the list ---------- */
  let order = items.filter(it => !it.el.classList.contains('is-away')).map(it => it.i);
  const R = 15, slots = [];
  for (let m = 0; m < 2 * R + 1; m++) {
    const mesh = new THREE.Mesh(geo, looks[0]); scene.add(mesh);
    const shade = new THREE.Mesh(blobGeo, blobMat); shade.renderOrder = -1; scene.add(shade);
    slots.push({ mesh, shade, n: null, open: 0, lift: 0, item: 0 });
  }
  const mod = (a, b) => ((a % b) + b) % b;
  const itemAt = n => order[mod(n, order.length)];
  let sel = Math.max(0, order.indexOf(tapes.findIndex(el => el.classList.contains('is-open'))));   // slot number that is turned to face you
  let pos = sel, hover = null, drag = null, dirty = true;

  // half of the room a box takes along the shelf; the one facing you gets a little air on both sides
  const halfW = (it, o) => { const th = (1 - o) * Math.PI / 2, s = (it.small ? 0.9 : 1) * (1 + o * 0.1); return s * (W / 2 * Math.abs(Math.cos(th)) + D / 2 * Math.abs(Math.sin(th))) + o * 0.16; };
  const ease = t => t * t * (3 - 2 * t);

  function layout(dt) {
    const k = dt === Infinity ? 1 : 1 - Math.exp(-dt * 7.5), kp = dt === Infinity ? 1 : 1 - Math.exp(-dt * 6);
    if (!drag) pos += (sel - pos) * kp;          // while dragging, the pointer sets pos directly
    const base = Math.round(pos);
    // which slot numbers are on screen, and which pooled mesh draws each (a mesh keeps its slot while it stays in the window)
    slots.forEach((s, m) => {
      const n = base + mod(m - base + R, 2 * R + 1) - R;
      if (s.n !== n) { s.n = n; s.item = itemAt(n); s.mesh.material = looks[s.item]; s.open = n === sel ? 1 : 0; s.lift = 0; }
      const want = n === sel && !drag ? 1 : 0;
      s.open += (want - s.open) * k;
      s.lift += ((hover === n && want === 0 ? 1 : 0) - s.lift) * (dt === Infinity ? 1 : 1 - Math.exp(-dt * 12));
    });
    const byN = new Map(slots.map(s => [s.n, s]));
    // centres along x, measured from slot `base`, using each box's current footprint
    const cx = new Map([[base, 0]]);
    for (let n = base + 1; n <= base + R; n++) { const a = byN.get(n - 1), b = byN.get(n); cx.set(n, cx.get(n - 1) + halfW(items[a.item], ease(a.open)) + GAP + halfW(items[b.item], ease(b.open))); }
    for (let n = base - 1; n >= base - R; n--) { const a = byN.get(n + 1), b = byN.get(n); cx.set(n, cx.get(n + 1) - halfW(items[a.item], ease(a.open)) - GAP - halfW(items[b.item], ease(b.open))); }
    const f = pos - Math.floor(pos), lo = Math.floor(pos), at = cx.get(lo) + ((cx.get(lo + 1) ?? cx.get(lo)) - cx.get(lo)) * f;
    let moving = Math.abs(sel - pos) > 0.0005;
    slots.forEach(s => {
      const it = items[s.item], o = ease(s.open), sc = it.small ? 0.9 : 1, th = (1 - o) * Math.PI / 2 - s.lift * 0.2 * (1 - o);
      const depth = sc * (W / 2 * Math.abs(Math.sin(th)) + D / 2 * Math.abs(Math.cos(th)));      // how far the box reaches toward you
      const grow = 1 + o * 0.1;
      s.mesh.position.set(cx.get(s.n) - at, -H / 2 + (H * sc * grow) / 2 + o * 0.02 + s.lift * 0.05, -depth * grow + o * 0.3 + s.lift * 0.3);
      s.mesh.rotation.y = th; s.mesh.scale.setScalar(sc * grow);
      const foot = 2 * sc * grow * (W / 2 * Math.abs(Math.cos(th)) + D / 2 * Math.abs(Math.sin(th)));
      s.shade.position.set(s.mesh.position.x, -H / 2 - 0.035, -0.6); s.shade.scale.set(foot * 1.5 + 0.25, 0.5 + o * 0.16 + s.lift * 0.1, 1);
      if (Math.abs((s.n === sel && !drag ? 1 : 0) - s.open) > 0.002 || (s.lift > 0.002 && s.lift < 0.998)) moving = true;
    });
    return moving;
  }

  /* ---------- loop: draws only while something is moving ---------- */
  let last = performance.now(), running = false;
  function frame(now) {
    const dt = Math.min(0.1, Math.max(0, (now - last) / 1000)); last = now;
    const moving = layout(dt); renderer.render(scene, camera);
    if (moving || dirty || drag) { dirty = false; requestAnimationFrame(frame); } else running = false;
  }
  const wake = () => { dirty = true; if (!running) { running = true; last = performance.now(); requestAnimationFrame(frame); } };

  /* ---------- size ---------- */
  function resize() {
    const w = stage.clientWidth, h = stage.clientHeight; if (!w || !h) return;
    renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
    layout(0); renderer.render(scene, camera);          // resizing clears the canvas, so draw at once, then let the loop settle
    wake();
  }
  new ResizeObserver(resize).observe(stage); resize();

  /* ---------- pointer ---------- */
  const ray = new THREE.Raycaster(), ptr = new THREE.Vector2(), canvas = renderer.domElement;
  const hit = e => {
    const r = canvas.getBoundingClientRect(); ptr.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ptr, camera); const h = ray.intersectObjects(slots.map(s => s.mesh), false)[0];
    return h ? slots.find(s => s.mesh === h.object) : null;
  };
  const pxPerSlot = () => (D + GAP) * canvas.clientHeight / VIEW_H;
  canvas.addEventListener('pointermove', e => {
    if (drag) {
      const dx = e.clientX - drag.x; if (Math.abs(dx) > 6) drag.moved = true;
      if (drag.moved) { pos = drag.pos - dx / pxPerSlot(); sel = Math.round(pos); wake(); }
      return;
    }
    const s = hit(e), n = s ? s.n : null; canvas.style.cursor = s ? 'pointer' : 'grab';
    if (n !== hover) { hover = n; wake(); }
  });
  canvas.addEventListener('pointerleave', () => { if (hover !== null) { hover = null; wake(); } });
  canvas.addEventListener('pointerdown', e => { drag = { x: e.clientX, pos, moved: false, slot: hit(e) }; canvas.setPointerCapture(e.pointerId); });
  const release = e => {
    if (!drag) return; const d = drag; drag = null;
    if (d.moved) { sel = Math.round(pos); pick(); }
    else if (d.slot) { if (d.slot.n === sel) go(items[d.slot.item]); else { sel = d.slot.n; pick(); } }
    wake();
  };
  canvas.addEventListener('pointerup', release); canvas.addEventListener('pointercancel', release);
  const go = it => { if (it.ext) window.open(it.href, '_blank', 'noopener'); else location.href = it.href; };
  let quiet = false;
  const pick = () => { quiet = true; shelf.dispatchEvent(new CustomEvent('shelf:pick', { detail: { i: itemAt(sel) } })); quiet = false; };

  /* ---------- the page tells us what changed (buttons, keys, filter) ---------- */
  const nearest = i => { const at = order.indexOf(i); if (at < 0) return sel; let d = mod(at - mod(sel, order.length), order.length); if (d > order.length / 2) d -= order.length; return sel + d; };
  shelf.addEventListener('shelf:open', e => { if (quiet) return; sel = nearest(e.detail.i); wake(); });
  shelf.addEventListener('shelf:filter', () => {
    const current = itemAt(sel);
    order = items.filter(it => !it.el.classList.contains('is-away')).map(it => it.i);
    sel = Math.max(0, order.indexOf(order.includes(current) ? current : order[0])); pos = sel;
    slots.forEach(s => { s.n = null; }); wake();
  });
  tapes.forEach((el, i) => { const sp = el.querySelector('.tape__spine'); sp.addEventListener('focus', () => { hover = nearest(i); wake(); }); sp.addEventListener('blur', () => { hover = null; wake(); }); });

  resize(); layout(Infinity); renderer.render(scene, camera);
  canvas.style.cursor = 'grab';
  window.__shelf3d = { settle() { layout(Infinity); renderer.render(scene, camera); }, wake, scene, camera, slots, renderer };   // for checking from the console
  wake();
}
