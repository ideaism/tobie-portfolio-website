// 托企鹅说一声（只有默认界面「冰箱贴」）。规格：相互提醒/小样打算.md。
// 我托：别人的、共用的东西，卡最底下多一行，点一句就算说了（5 秒内能撤销）；这一行换成“企鹅记下了”，48 小时内只一次（小样里时间不走，刷新就复位）。
// 有人托了我：我的、共用的东西，企鹅先说这句（marks.js 的气泡来要），点气泡打开那件；卡上多一条牛皮纸条。
// 冻着的没有计划，不托；我的、没人认的不托；有人要处理的不托（已经有人接了）。
// 样子在 nudge.css；气泡、卡、按钮都由 marks.js 来要（tick / bubbleTap / sheet / act）。只存内存，不存是谁托的。
(function () {
  const AP = window.__app, K = AP && AP.mk, D = window.FRIDGE;
  if (!K || !window.SKIN || SKIN.name !== 'a') return;   // 旧界面 ?skin=0、方向 B：什么都不做
  // 短句：btn 卡上的小按钮，note 牛皮纸条，say 气泡（n 名字，d 放了几天）
  const SAY = {
    look: { btn: '该看看了', note: '有人想起它了', say: (n, d) => d > 0 ? `${n}放了 <b>${d} 天</b>，有人想起它了。` : `有人想起${n}了。` },
    leak: { btn: '好像漏了', note: '有人看到它好像漏了', say: n => `${n}好像漏了，有人看到了。` },
    eat: { btn: '能吃吗？', note: '有人想问能吃吗', say: n => `有人想问，${n}能吃吗？` }
  };
  // sent 我托过的（id → 哪句）；asks 有人托了、还没答的 { id, k }，先托的在前；answered 答过的 id
  // hot：共用的刚托完、卡还没放下的那件（自己刚说的，不马上冒出牛皮纸条）；msg 正亮着的撤销提示条的字
  const S = { sent: new Map(), asks: [], answered: new Set(), hot: null, msg: '' };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const nameOf = it => { const c = [...(it.name || D.names[it.img])]; return esc(c.slice(0, 6).join('') + (c.length > 6 ? '…' : '')); };
  const recOf = id => { for (const F of K.FR) if (F.recs[id]) return F.recs[id]; return null; };
  const toMe = it => it.kind === 'mine' || it.kind === 'shared';
  const askOf = id => S.asks.find(a => a.id === id);
  const away = () => !!window.MARKS && MARKS.away;

  // 预置的（data.js 里 nudge: 哪句）最早
  K.FR.forEach(F => Object.values(F.recs).forEach(r => { if (SAY[r.it.nudge]) S.asks.push({ id: r.it.id, k: r.it.nudge }); }));

  // ---------- 有人托了我 ----------
  // 答过的不再说：知道了、我打算处理它、开放多久（marks.js 来叫 answer）；处理掉、放进冷冻的在 sweep 里收（之后撤销也不再说）
  function answer(id) { if (!askOf(id)) return; S.asks = S.asks.filter(a => a.id !== id); S.answered.add(id); }
  function sweep() {
    S.asks.slice().forEach(a => {
      const r = recOf(a.id);
      if (!r || r.frz != null) answer(a.id);
      else if (a.own && r.it.kind !== 'shared') { S.asks = S.asks.filter(x => x !== a); S.sent.delete(a.id); }   // 我托的共用件改成了别的归属：不拿我自己的话说给我听；改回共用能重新托
    });
    const held = K.mode === 'picked' ? K.lifted : null;
    if (S.hot && !(held && held.it.id === S.hot)) S.hot = null;
    // 撤销提示条还亮着：卡变高了跟着往上，卡放回去了挪到顶上（和“处理掉”的撤销同一处）
    if (!S.msg) return;
    if (AP.toast !== S.msg) { S.msg = ''; return; }
    const el = document.getElementById('toast'), top = (held ? K.aboveSheet() : 104) + 'px';
    if (el && el.style.top !== top) { el.style.top = top; if (!AP.rm) el.animate([{ opacity: 0 }, { opacity: 1 }], 200); }
  }
  // 这台现在要说的那件：我不在时都不说；只看我的开着只说我的
  function next(F) {
    if (away()) return null;
    const a = S.asks.find(x => { const r = F.recs[x.id]; return r && r.frz == null && toMe(r.it) && !(K.mine && r.it.kind !== 'mine'); });
    return a ? { a, it: F.recs[a.id].it } : null;
  }
  function line(F) { sweep(); const n = next(F); return n ? SAY[n.a.k].say(nameOf(n.it), n.it.days) : ''; }
  // 点气泡打开哪件：气泡上正是这句才算（企鹅正说“放进冷冻了”之类的不算）
  function now(F) {
    const n = next(F); if (!n) return null;
    const t = document.createElement('i'); t.innerHTML = SAY[n.a.k].say(nameOf(n.it), n.it.days);
    return t.textContent === document.getElementById('bubble').textContent ? n.a.id : null;
  }
  // 卡上的牛皮纸条（有它，“我打算处理它”就一定在）。我不在时先不说，卡上也先不出
  const asked = rec => (rec.frz == null && toMe(rec.it) && !away() && S.hot !== rec.it.id && askOf(rec.it.id)) || null;
  const strip = rec => { const a = asked(rec); return a ? `<div class="mkhold ngask"><span>${SAY[a.k].note}</span><button data-act="mk-nudge-ok">知道了</button></div>` : ''; };

  // ---------- 我托企鹅说 ----------
  function row(rec) {
    const it = rec.it;
    if (rec.frz != null || (it.kind !== 'other' && it.kind !== 'shared')) return '';
    if (S.sent.has(it.id)) return asked(rec) ? '' : '<div class="ng ngdone">企鹅记下了</div>';
    if (+it.hold > 0) return '';
    const ks = Object.keys(SAY).filter(k => k !== 'eat' || (it.kind === 'other' && !MARKS.offered(it)));   // 共用的、贴了“请吃”的本来就能吃
    return `<div class="ng"><div class="ngq"><b>托企鹅说一声</b> · 不写是谁</div><div class="seg">${ks.map(k => `<button data-act="mk-nudge" data-d="${k}">${SAY[k].btn}</button>`).join('')}</div></div>`;
  }
  function send(rec, k, done) {
    const it = rec.it; if (!SAY[k] || S.sent.has(it.id)) return;
    const a = it.kind === 'shared' && !askOf(it.id) ? { id: it.id, k, own: true } : null;   // 已有一条没答的，不多说一次；别人的只有主人那边会说
    S.sent.set(it.id, k);
    if (a) { S.asks.push(a); S.hot = it.id; }
    done();
    const msg = it.kind === 'shared' ? '企鹅会说给全屋听' : `${D.ownerNames[it.owner]}打开时，企鹅会说`;
    // 不传 rec：app.js 的 undoLive 对带 rec 的要求“已开”（“开了”专用），传了下一帧就被收掉
    K.toast(msg, K.aboveSheet(), { label: '撤销', ms: 5000, fn: () => {
      S.sent.delete(it.id); S.msg = '';
      if (a) S.asks = S.asks.filter(x => x !== a);
      const on = K.mode === 'picked';
      if (on && K.lifted === rec && !AP.edit) K.refill(rec);   // 卡还开着：那一行回来
      K.toast('已撤销', on ? K.aboveSheet() : 104);
    } });
    S.msg = msg;
  }
  // 卡上的 mk-nudge*（marks.js 转过来；done 是它收尾那一套：气泡对一遍、卡重画）
  function act(a, rec, b, done) {
    if (a === 'mk-nudge') send(rec, b.dataset.d, done);
    else if (a === 'mk-nudge-ok') { answer(rec.it.id); done(); }
    else return false;
    return true;
  }

  // 层板拉着时点气泡（app.js 这时不转给 bubbleTap）：也打开那件
  const bub = document.getElementById('bubble'); let onTray = false, tapAt = -1e9;
  bub.addEventListener('pointerdown', () => { onTray = K.mode === 'open' && K.tray.on && !K.tray.closing && +bub.style.opacity >= 0.5; });
  bub.addEventListener('click', () => { if (!onTray) return; onTray = false; const id = now(K.cur); if (id && AP.showItem(id)) tapAt = performance.now(); });
  // 连点两下：第二下会落在暗处（卡收掉）或正升上来的「处理掉 / 放进冷冻」上（误操作），0.7 秒内落在气泡那块的都不算
  ['pointerdown', 'pointerup', 'click'].forEach(t => addEventListener(t, e => {
    const b = bub.getBoundingClientRect();
    if (performance.now() - tapAt < 700 && e.clientX > b.left && e.clientX < b.right && e.clientY > b.top && e.clientY < b.bottom) e.stopPropagation();
  }, true));

  window.NUDGE = { line, now, asked, strip, row, act, answer,
    get says() { return K.FR.map(F => line(F).replace(/<[^>]+>/g, '')); }, get sent() { return Object.fromEntries(S.sent); },
    get asks() { return S.asks.map(a => ({ ...a })); }, get answered() { return [...S.answered]; } };
})();
