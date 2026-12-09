/* 首屏 2.5D 形象（2026-12-10，卡 20261210-003 选 C「保留原表情」）：原图 + 深度图 + 法线图 → 按深度鼓起来的网格，跟着鼠标转。
   只在首页引入。页面里的 <img class="h3-bust__img"> 是兜底：浏览器开不了 WebGL2、贴图没加载上、上下文丢了，都退回这张静态图。
   贴图地址写在 .h3-bust 的 data-depth、data-normal 上（build.py 生成，带内容号），彩色图就用 <img> 自己那张。
   三张图同一个画框：源图和生成办法见 tools/prepare_assets.py 的 tobie/bust 和 MAPS。
   磁吸位移还是 home3d.js 管；画出第一帧后 .h3-bust 带上 is-gl，home3d.js 就不再做 CSS 平面倾斜，转动全交给这里。
   鼠标：整个首屏范围都跟（像在看你）。手指：在人像上左右拖就转，竖着滑照常滚页面。没人动时先自己转一趟、再轻轻晃。
   首屏滚出去、切到别的标签页就停，回来接着画。「减少动态效果」只画一张正脸，不动。
   测试用：地址带 ?yaw=度数&pitch=度数 就停在那个角度不动（截图对比用）。 */
(() => {
  const bust = document.querySelector('.h3-bust[data-depth][data-normal]');
  const body = bust && bust.querySelector('.h3-bust__body');
  const img = body && body.querySelector('.h3-bust__img');
  const hero = document.querySelector('.h3-hero');
  if (!img) return;

  const q = new URLSearchParams(location.search);
  const rmq = matchMedia('(prefers-reduced-motion: reduce)');
  let reduce = rmq.matches;
  const MAXYAW = 13, MAXPITCH = 6, DEPTH = 0.32;
  const OVER = 1.12;                         // 画布比图片框大 12%（四边各 6%，见 home3d.css 的 .h3-bust__gl），转动时边缘不被裁
  const W0 = +img.getAttribute('width'), H0 = +img.getAttribute('height');
  const ASPECT = W0 && H0 ? H0 / W0 : 1414 / 1042;   // 网格比例跟着图片走（build.py 按 manifest 写的宽高）
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

  const canvas = document.createElement('canvas');
  canvas.className = 'h3-bust__gl';
  canvas.setAttribute('aria-hidden', 'true');
  let gl = null;
  try { gl = canvas.getContext('webgl2', { antialias: true, premultipliedAlpha: true, alpha: true }); } catch (_) {}
  if (!gl) return;

  const VS = `#version 300 es
in vec2 aUV;
uniform sampler2D uDepth; uniform mat4 uP, uMV; uniform float uAspect, uDepthScale;
out vec2 vUV;
void main(){
  vUV = aUV;
  float d = texture(uDepth, aUV).r;
  vec3 p = vec3(aUV.x - .5, (.5 - aUV.y) * uAspect, d * uDepthScale);
  gl_Position = uP * uMV * vec4(p, 1.);
}`;
  const FS = `#version 300 es
precision highp float;
in vec2 vUV;
uniform sampler2D uColor, uNormal; uniform mat3 uRot; uniform vec3 uKey;
out vec4 o;
void main(){
  vec4 c = texture(uColor, vUV);
  if (c.a < .01) discard;
  vec3 n = normalize(uRot * (texture(uNormal, vUV).xyz * 2. - 1.));
  vec3 L = normalize(uKey);
  float ndl = max(dot(n, L), 0.);
  float spec = pow(max(dot(n, normalize(L + vec3(0., 0., 1.))), 0.), 96.);
  float rim = pow(1. - max(n.z, 0.), 3.);
  vec3 rgb = c.rgb / c.a;
  rgb *= .9 + .16 * ndl;
  rgb += vec3(1., .94, .86) * spec * .1 + vec3(.85, .9, 1.) * rim * .14;
  o = vec4(rgb * c.a, c.a);
}`;
  let prog;
  try {
    const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
    prog = gl.createProgram();
    gl.attachShader(prog, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog));
  } catch (e) { console.warn('[avatar3d] 退回静态图：', e); return; }
  gl.useProgram(prog);
  const U = n => gl.getUniformLocation(prog, n);

  // 网格：横 260 格，竖按图片比例
  const NX = 260, NY = Math.round(NX * ASPECT);
  const uv = new Float32Array((NX + 1) * (NY + 1) * 2);
  for (let j = 0, k = 0; j <= NY; j++) for (let i = 0; i <= NX; i++) { uv[k++] = i / NX; uv[k++] = j / NY; }
  const idx = new Uint32Array(NX * NY * 6);
  for (let j = 0, k = 0; j < NY; j++) for (let i = 0; i < NX; i++) {
    const a = j * (NX + 1) + i, b = a + 1, c = a + NX + 1, d = c + 1;
    idx.set([a, c, b, b, c, d], k); k += 6;
  }
  gl.bindVertexArray(gl.createVertexArray());
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, uv, gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(prog, 'aUV'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, idx, gl.STATIC_DRAW);

  // 彩色图按浏览器的颜色管理、预乘透明度读；深度图、法线图的数值就是数据，原样读
  function tex(unit, im, premul) {
    const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t);
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, premul);
    gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, premul ? gl.BROWSER_DEFAULT_WEBGL : gl.NONE);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im);
    gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  }
  const load = src => new Promise((ok, no) => { const i = new Image(); i.decoding = 'async'; i.onload = () => ok(i); i.onerror = no; i.src = src; });

  // 相机：图片平面（深度 0）在距离 D 处正好填满画布的 1/OVER，和兜底图的框对齐；转轴在深度量程 45% 处
  const FOV = 24 * Math.PI / 180, ZC = DEPTH * .45;
  const D = OVER * ASPECT / (2 * Math.tan(FOV / 2));
  const persp = (asp, n, f) => { const t = 1 / Math.tan(FOV / 2); return [t / asp,0,0,0, 0,t,0,0, 0,0,(f + n) / (n - f),-1, 0,0,2 * f * n / (n - f),0]; };
  function mv(yaw, pitch) {
    const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
    const r = [cy, sp * sy, -cp * sy, 0, cp, sp, sy, -sp * cy, cp * cy];
    const m = [r[0],r[1],r[2],0, r[3],r[4],r[5],0, r[6],r[7],r[8],0, 0,0,0,1];
    m[12] = -(r[6] * ZC); m[13] = -(r[7] * ZC); m[14] = -(r[8] * ZC) - (D - ZC);
    return { m, r };
  }

  // ---------- 状态 ----------
  const S = { tx: 0, ty: 0, x: 0, y: 0, active: false, last: 0, intro: null, t0: 0, drag: null };
  let ready = false, visible = true, raf = 0, frames = 0;
  const STILL = q.has('yaw');
  if (STILL) { S.tx = S.x = clamp(+q.get('yaw') / MAXYAW, -1, 1); S.ty = S.y = clamp((+q.get('pitch') || 0) / MAXPITCH, -1, 1); S.active = true; S.last = 1e12; }

  // 鼠标：整个首屏范围都跟，不用凑到人像上
  addEventListener('pointermove', e => {
    if (e.pointerType !== 'mouse' || reduce || STILL || !visible) return;
    const r = canvas.getBoundingClientRect();
    const cx = r.left + r.width / 2, cy = r.top + r.height * .45;
    S.tx = clamp((e.clientX - cx) / (innerWidth * .4), -1, 1);
    S.ty = clamp((e.clientY - cy) / (innerHeight * .45), -1, 1);
    S.active = true; S.last = performance.now();
    kick();
  }, { passive: true });

  // 手指：在人像上左右拖就转（画布在手机上才接手指，竖着滑照常滚页面：touch-action: pan-y）
  canvas.addEventListener('pointerdown', e => {
    if (e.pointerType === 'mouse' || reduce || STILL) return;
    S.drag = { id: e.pointerId, x0: e.clientX, y0: e.clientY, tx0: S.x, ty0: S.y };
  });
  addEventListener('pointermove', e => {
    const g = S.drag; if (!g || e.pointerId !== g.id) return;
    const r = canvas.getBoundingClientRect();
    S.tx = clamp(g.tx0 + (e.clientX - g.x0) / (r.width * .45), -1, 1);
    S.ty = clamp(g.ty0 + (e.clientY - g.y0) / (r.height * .6), -1, 1);
    S.active = true; S.last = performance.now(); kick();
  }, { passive: true });
  const endDrag = e => { if (S.drag && e.pointerId === S.drag.id) { S.drag = null; S.last = performance.now() - 2500; } };
  addEventListener('pointerup', endDrag); addEventListener('pointercancel', endDrag);

  // ---------- 画 ----------
  function resize() {
    const dpr = Math.min(devicePixelRatio || 1, 2);
    let w = canvas.clientWidth * dpr, h = canvas.clientHeight * dpr;
    const cap = 1800 / Math.max(w, h); if (cap < 1) { w *= cap; h *= cap; }
    w = Math.round(w); h = Math.round(h);
    if (w && h && (canvas.width !== w || canvas.height !== h)) { canvas.width = w; canvas.height = h; }
    gl.viewport(0, 0, canvas.width, canvas.height);
  }
  function draw(now) {
    resize();
    const moving = !reduce && !STILL;
    if (moving && S.intro === null) { S.intro = Math.max(now, 1300); S.t0 = S.intro + 1800; }   // 等首屏入场动画（1.3s）走完再自己转一趟
    const inIntro = moving && !S.active && now < S.t0;
    if (inIntro) {
      const p = clamp((now - S.intro) / 1800, 0, 1);
      S.tx = Math.sin(p * Math.PI * 2); S.ty = -Math.sin(p * Math.PI * 2) * .3;
    } else if (moving && !S.drag && (!S.active || now - S.last > 4000)) {
      const t = Math.max(0, now - S.t0) / 1000;           // 没人动的时候轻轻自己晃
      S.tx = Math.sin(t * .5) * .45; S.ty = Math.sin(t * .37) * .25;
    }
    const k = !moving ? 1 : inIntro ? .25 : S.drag ? .3 : .08;
    S.x += (S.tx - S.x) * k; S.y += (S.ty - S.y) * k;
    const { m, r } = mv(S.x * MAXYAW * Math.PI / 180, S.y * MAXPITCH * Math.PI / 180);
    gl.uniformMatrix4fv(U('uP'), false, persp(canvas.width / canvas.height, .1, 20));
    gl.uniformMatrix4fv(U('uMV'), false, m);
    gl.uniformMatrix3fv(U('uRot'), false, r);
    gl.uniform3f(U('uKey'), -.45 - S.x * .5, .55 - S.y * .3, .7);
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.drawElements(gl.TRIANGLES, idx.length, gl.UNSIGNED_INT, 0);
    frames++; window.__avatarFrames = frames;
    if (frames === 1) bust.classList.add('is-gl');
  }
  function loop(now) {
    raf = 0;
    if (!ready || !visible || document.hidden) return;
    draw(now);
    if (!reduce && !STILL) raf = requestAnimationFrame(loop);
  }
  function kick() { if (!raf && ready && visible && !document.hidden) raf = requestAnimationFrame(loop); }

  if (hero && 'IntersectionObserver' in window) new IntersectionObserver(es => {
    visible = es[es.length - 1].isIntersecting;
    kick();
  }).observe(hero);
  document.addEventListener('visibilitychange', kick);
  addEventListener('resize', () => { if (reduce || STILL) kick(); });
  // 「减少动态效果」随时切换：打开就回到正脸停住，关掉就接着动
  rmq.addEventListener?.('change', e => {
    reduce = e.matches;
    if (reduce) { S.drag = null; S.tx = S.ty = S.x = S.y = 0; S.active = false; }
    kick();
  });
  canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); ready = false; bust.classList.remove('is-gl'); });

  body.appendChild(canvas);
  const color = img.currentSrc || img.src;
  Promise.all([load(color), load(bust.dataset.depth), load(bust.dataset.normal)]).then(([ci, di, ni]) => {
    tex(0, ci, true); tex(1, di, false); tex(2, ni, false);
    gl.uniform1i(U('uColor'), 0); gl.uniform1i(U('uDepth'), 1); gl.uniform1i(U('uNormal'), 2);
    gl.uniform1f(U('uAspect'), ASPECT); gl.uniform1f(U('uDepthScale'), DEPTH);
    gl.enable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    ready = true; kick();
  }).catch(e => { console.warn('[avatar3d] 退回静态图：', e); canvas.remove(); });
})();
