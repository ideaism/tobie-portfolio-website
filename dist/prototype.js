// Demos built from original screens. No network calls except the optional
// embed of the public Commons Fridge prototype, loaded only on request.
// (The recipe rules further down have no DOM in them; tests load this file in Node to run them.)
const inBrowser = typeof document !== 'undefined';
const reduce = inBrowser && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const read = el => JSON.parse(el.dataset.proto || el.dataset.tour || el.dataset.smt || '{}');

/* ---------- 1. Screen-flow player ---------- */
function flowPlayer(root) {
  const data = read(root);
  const layer = root.querySelector('.proto__hotspots');
  const screens = [...root.querySelectorAll('.proto__screen')];
  const note = root.querySelector('[data-note]');
  const next = root.querySelector('[data-next]');
  const rail = [...root.querySelectorAll('.rail button')];
  const order = rail.map(b => b.dataset.go);
  const screenBox = root.querySelector('.proto__screens');
  let current = data.start;
  const visited = new Set([current]);

  function endCard() {
    const end = document.createElement('div');
    end.className = 'proto__end';
    end.innerHTML = `<div><p></p><button type="button" class="btn btn--small">↺ ${data.labels.restart}</button></div>`;
    end.querySelector('p').textContent = data.end;
    end.querySelector('button').addEventListener('click', () => { end.remove(); go(data.start, true); });
    screenBox.append(end);
    end.querySelector('button').focus();
  }

  function go(id, focus) {
    if (id === '@end') { endCard(); return; }
    const s = data.screens[id];
    if (!s) return;
    current = id; visited.add(id);
    screenBox.querySelector('.proto__end')?.remove();
    screens.forEach(img => {
      if (img.dataset.screen === id) img.removeAttribute('data-hidden');
      else img.setAttribute('data-hidden', '');
    });
    note.textContent = s.note;
    next.textContent = s.next;
    root.querySelectorAll('[data-pins-for]').forEach(el => { el.hidden = el.dataset.pinsFor !== id; });   // numbered pins belong to one screen (2026-11-26)
    rail.forEach(b => {
      b.toggleAttribute('aria-current', false);
      if (b.dataset.go === id) b.setAttribute('aria-current', 'step');
      b.classList.toggle('is-done', visited.has(b.dataset.go) && b.dataset.go !== id && order.indexOf(b.dataset.go) < order.indexOf(id));
    });
    layer.replaceChildren(...s.hotspots.map(h => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'hotspot';
      Object.assign(b.style, { left: h.x + '%', top: h.y + '%', width: h.w + '%', height: h.h + '%' });
      b.setAttribute('aria-label', h.label);
      b.addEventListener('click', () => {
        if (h.go) go(h.go, true);
        else if (h.note) { note.textContent = h.note; }
      });
      return b;
    }));
    if (focus) layer.querySelector('.hotspot')?.focus({ preventScroll: true });
  }

  rail.forEach(b => b.addEventListener('click', () => go(b.dataset.go)));
  root.querySelector('[data-action="restart"]')?.addEventListener('click', () => { visited.clear(); visited.add(data.start); go(data.start); });
  root.querySelector('[data-action="hint"]')?.addEventListener('click', () => {
    root.classList.remove('is-hinting'); void root.offsetWidth; root.classList.add('is-hinting');
    setTimeout(() => root.classList.remove('is-hinting'), 2600);
  });
  go(current);
}

/* ---------- 2. Guided tour of one original screen ---------- */
function tour(root) {
  const data = read(root);
  const viewport = root.querySelector('.tour__viewport');
  const canvas = root.querySelector('.tour__canvas');
  const mark = root.querySelector('.tour__mark');
  viewport.append(mark);                           // keep the outline crisp while zoomed
  const note = root.querySelector('[data-note]');
  const rail = [...root.querySelectorAll('.rail button')];
  const branchRow = root.querySelector('[data-branch-row]');
  const dims = { true: root.querySelector('[data-branch="true"]'), false: root.querySelector('[data-branch="false"]') };
  const place = (el, b) => Object.assign(el.style, { left: b[0] + '%', top: b[1] + '%', width: b[2] + '%', height: b[3] + '%' });
  place(dims.true, data.true); place(dims.false, data.false);
  let selected = true;
  const initialNote = note.textContent;

  function setBranch(value) {
    selected = value;
    root.querySelectorAll('[data-selected]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.selected === String(value))));
    // dim the path that does not apply
    dims.false.hidden = !value; dims.true.hidden = value;
  }
  function frame(box) {
    if (!box) {
      canvas.style.transform = 'none';
      mark.setAttribute('data-off', '');
      return;
    }
    const [x, y, w, h] = box;
    const s = Math.min(3, Math.max(1, Math.min(88 / w, 88 / h)));
    let tx = 50 - (x + w / 2) * s, ty = 50 - (y + h / 2) * s;
    tx = Math.min(0, Math.max(100 - 100 * s, tx));
    ty = Math.min(0, Math.max(100 - 100 * s, ty));
    canvas.style.transform = `translate(${tx}%, ${ty}%) scale(${s})`;
    mark.removeAttribute('data-off');
    Object.assign(mark.style, { left: (tx + x * s) + '%', top: (ty + y * s) + '%', width: (w * s) + '%', height: (h * s) + '%' });
  }
  function step(i) {
    const st = data.steps[i];
    rail.forEach((b, n) => { b.toggleAttribute('aria-current', false); if (n === i) b.setAttribute('aria-current', 'step'); b.classList.toggle('is-done', n < i); });
    note.textContent = st.note;
    frame(st.box);
    const isBranch = st.id === 'branches';
    branchRow.hidden = !isBranch;
    if (isBranch) setBranch(selected); else { dims.true.hidden = true; dims.false.hidden = true; }
  }
  rail.forEach((b, i) => b.addEventListener('click', () => step(i)));
  root.querySelectorAll('[data-selected]').forEach(b => b.addEventListener('click', () => setBranch(b.dataset.selected === 'true')));
  root.querySelector('[data-action="overview"]').addEventListener('click', () => {
    rail.forEach(b => b.removeAttribute('aria-current'));
    frame(null); branchRow.hidden = true; dims.true.hidden = true; dims.false.hidden = true; note.textContent = initialNote;
  });
  if (reduce) canvas.style.transition = mark.style.transition = 'none';
}

/* ---------- 3. SMT component states ---------- */
function smt(root) {
  const data = read(root);
  const rows = [...root.querySelectorAll('tbody tr')];
  const note = root.querySelector('[data-note]');
  const rail = [...root.querySelectorAll('.rail button')];
  const first = rows[0];
  const cells = [...first.children].map(td => td.innerHTML);
  function state(name) {
    rail.forEach(b => { b.toggleAttribute('aria-current', false); if (b.dataset.state === name) b.setAttribute('aria-current', 'step'); });
    rows.forEach(r => r.classList.remove('is-hover'));
    first.classList.toggle('is-empty', name === 'empty');
    [...first.children].forEach((td, i) => td.innerHTML = name === 'empty' ? '&nbsp;' : cells[i]);
    if (name === 'selected') { rows.forEach(r => r.classList.remove('is-selected')); first.classList.add('is-selected'); }
    if (name === 'default' || name === 'empty') rows.forEach(r => r.classList.remove('is-selected'));
    if (name === 'hover') first.classList.add('is-hover');
    note.textContent = data.notes[name];
  }
  rail.forEach(b => b.addEventListener('click', () => state(b.dataset.state)));
  rows.forEach(r => {
    const pick = () => {
      if (r.classList.contains('is-empty')) return;
      rows.forEach(x => x.classList.remove('is-selected')); r.classList.add('is-selected');
      rail.forEach(b => { b.toggleAttribute('aria-current', false); if (b.dataset.state === 'selected') b.setAttribute('aria-current', 'step'); });
      note.textContent = data.notes.selected;
    };
    r.addEventListener('click', pick);
    r.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(); } });
  });
  state('default');
}

/* ---------- 4. Live prototype embed ---------- */
function live(root) {
  const url = root.dataset.live;
  const screen = root.querySelector('.phone__screen');
  const routes = [...root.querySelectorAll('[data-route]')];
  const reload = root.querySelector('[data-action="reset-frame"]');
  let frame;
  function load(route = 'home') {
    if (!frame) {
      frame = document.createElement('iframe');
      frame.title = root.querySelector('.frame-label__name span').textContent;
      frame.loading = 'lazy';
      frame.referrerPolicy = 'no-referrer';
      frame.setAttribute('sandbox', 'allow-scripts allow-same-origin allow-forms');
      screen.querySelector('.live__poster').remove();
      screen.append(frame);
      routes.forEach(b => b.disabled = false);
      reload.disabled = false;
    }
    frame.src = routes.length ? url + '#' + route : url;   // 冰箱 3D 小样（2026-11-24）没有入口按钮，不带 #
  }
  root.querySelector('[data-action="load"]').addEventListener('click', () => { load(); frame.focus(); });
  routes.forEach(b => b.addEventListener('click', () => load(b.dataset.route)));
  reload.addEventListener('click', () => { if (frame) frame.src = frame.src; });
}

/* ---------- 5. Recording tabs ---------- */
function clips(root) {
  const tabs = [...root.querySelectorAll('[data-clip]')];
  // 2026-11-26: posters and video sources wait in data-poster / data-src until the fold around them is opened,
  // so nothing from /assets/motion/ is requested before someone asks for the recordings
  const fill = () => root.querySelectorAll('video').forEach(v => {
    if (v.dataset.poster) { v.poster = v.dataset.poster; delete v.dataset.poster; }
    const s = v.querySelector('source[data-src]');
    if (s) { s.src = s.dataset.src; s.removeAttribute('data-src'); v.load(); }
  });
  const fold = root.closest('details');
  if (!fold) fill();
  else fold.addEventListener('toggle', () => { if (fold.open) fill(); else root.querySelectorAll('video').forEach(v => v.pause()); });
  tabs.forEach(tab => tab.addEventListener('click', () => {
    tabs.forEach(t => t.setAttribute('aria-pressed', String(t === tab)));
    root.querySelectorAll('[data-clip-panel]').forEach(p => {
      const on = p.dataset.clipPanel === tab.dataset.clip;
      p.hidden = !on;
      if (!on) p.querySelector('video')?.pause();
    });
  }));
}

/* ---------- 6. PlayBook Studio, rebuilt in code (2026-11-16) ----------
   Three small interfaces that can be operated freely inside stated limits.
   What they look like comes from the source (recording frames, icons cut from
   them, sizes and colours measured on them); see prototypes.py STUDIO. */

/* 6a. Recipe rules: plain data in, plain data out. No DOM in here, so
   tests/recipe_rules.test.js runs the same code in Node.
   A recipe is { require: [piece], optional: [piece], groups: [{ choose, items: [piece], joins }], joins }.
   `joins` are the And / Or between neighbours: inside a group, and between groups. */
const recipeRules = (() => {
  const blank = () => ({ require: [], optional: [], groups: [], joins: [], seq: 0 });
  const fit = (a, n, fill) => { n = Math.max(0, n); while (a.length < n) a.push(fill); a.length = n; };
  const at = (i, n) => Math.min(Math.max(i ?? n, 0), n);
  function tidy(s) {   // keep the joins in step with what they join
    s.groups = s.groups.filter(g => g.items.length);
    s.groups.forEach(g => {
      fit(g.joins, g.items.length - 1, 'or');
      if (g.items.length < 2) g.choose = false;
      if (g.choose) g.joins.fill('or');
    });
    fit(s.joins, s.groups.length - 1, 'and');
    return s;
  }
  function load(spec) {
    const s = blank();
    const piece = (id, pct) => (pct == null ? { uid: 'p' + (++s.seq), id } : { uid: 'p' + (++s.seq), id, pct });
    s.require = (spec.require || []).map(id => piece(id));
    s.optional = (spec.optional || []).map(id => piece(id));
    s.groups = (spec.groups || []).map(g => ({ choose: !!g.choose, items: g.items.map(([id, pct]) => piece(id, pct)), joins: [...(g.joins || [])] }));
    s.joins = [...(spec.joins || [])];
    return tidy(s);
  }
  function find(s, uid) {
    for (const zone of ['require', 'optional']) {
      const i = s[zone].findIndex(p => p.uid === uid);
      if (i >= 0) return { zone, index: i, item: s[zone][i] };
    }
    for (let g = 0; g < s.groups.length; g++) {
      const i = s.groups[g].items.findIndex(p => p.uid === uid);
      if (i >= 0) return { zone: 'output', group: g, index: i, item: s.groups[g].items[i] };
    }
    return null;
  }
  const sideOf = (s, zone) => (zone === 'output' ? s.groups.flatMap(g => g.items) : [...s.require, ...s.optional]);
  // May item `id` go to `to`? '' means yes; otherwise the reason. `moving` is the uid of a piece that is already placed.
  function check(s, id, to, lim, moving) {
    if (!to || !['require', 'optional', 'output'].includes(to.zone)) return 'nowhere';
    if (sideOf(s, to.zone).some(p => p.id === id && p.uid !== moving)) return 'dup';
    if (to.zone !== 'output') return s[to.zone].filter(p => p.uid !== moving).length >= lim[to.zone] ? 'full' : '';
    if (to.group == null) {
      const from = moving ? find(s, moving) : null;
      const alone = from && from.zone === 'output' && s.groups[from.group].items.length === 1;   // its own group leaves with it
      return s.groups.length - (alone ? 1 : 0) >= lim.groups ? 'groups' : '';
    }
    const g = s.groups[to.group];
    if (!g) return 'nowhere';
    return g.items.filter(p => p.uid !== moving).length >= lim.group ? 'groupfull' : '';
  }
  function insert(s, item, to) {
    if (to.zone !== 'output') { s[to.zone].splice(at(to.index, s[to.zone].length), 0, item); return; }
    if (to.group == null) {
      const i = at(to.index, s.groups.length);
      s.groups.splice(i, 0, { choose: false, items: [item], joins: [] });
      if (s.groups.length > 1) s.joins.splice(Math.min(i, s.joins.length), 0, 'and');
      return;
    }
    const g = s.groups[to.group], i = at(to.index, g.items.length);
    g.items.splice(i, 0, item);
    if (g.items.length > 1) g.joins.splice(Math.min(i, g.joins.length), 0, 'or');
  }
  function detach(s, loc) {
    if (loc.zone !== 'output') { s[loc.zone].splice(loc.index, 1); return; }
    const g = s.groups[loc.group];
    g.items.splice(loc.index, 1);
    if (g.joins.length) g.joins.splice(Math.min(loc.index, g.joins.length - 1), 1);
    if (!g.items.length) {
      s.groups.splice(loc.group, 1);
      if (s.joins.length) s.joins.splice(Math.min(loc.group, s.joins.length - 1), 1);
    }
  }
  function add(s, id, to, lim, pct) {
    const why = check(s, id, to, lim);
    if (why) return why;
    const item = { uid: 'p' + (++s.seq), id };
    if (to.zone === 'output') item.pct = pct;
    insert(s, item, to);
    tidy(s);
    return '';
  }
  function move(s, uid, to, lim, pct) {
    const from = find(s, uid);
    if (!from) return 'nowhere';
    const why = check(s, from.item.id, to, lim, uid);
    if (why) return why;
    let t = { ...to };
    const gone = from.zone === 'output' && s.groups[from.group].items.length === 1;   // the group disappears with its last piece
    detach(s, from);
    // the piece has left: positions after it have shifted by one
    if (t.zone !== 'output') {
      if (t.zone === from.zone && t.index > from.index) t.index--;
    } else if (from.zone === 'output') {
      if (t.group == null) { if (gone && t.index > from.group) t.index--; }
      else if (gone && t.group === from.group) t = { zone: 'output', group: null, index: from.group };   // dropped on itself
      else if (gone && t.group > from.group) t.group--;
      else if (!gone && t.group === from.group && t.index > from.index) t.index--;
    }
    const item = from.item;
    if (t.zone === 'output') { if (item.pct == null) item.pct = pct; } else delete item.pct;
    insert(s, item, t);
    tidy(s);
    return '';
  }
  function remove(s, uid) {
    const loc = find(s, uid);
    if (!loc) return false;
    detach(s, loc);
    tidy(s);
    return true;
  }
  function nudge(s, uid, d) {   // one step earlier (-1) or later (+1): inside its list, or its whole group along the chain
    const loc = find(s, uid);
    if (!loc) return false;
    const solo = loc.zone === 'output' && s.groups[loc.group].items.length === 1;
    const list = solo ? s.groups : loc.zone === 'output' ? s.groups[loc.group].items : s[loc.zone];
    const i = solo ? loc.group : loc.index, j = i + d;
    if (j < 0 || j >= list.length) return false;
    [list[i], list[j]] = [list[j], list[i]];
    return true;
  }
  function toggleJoin(s, group, i) {
    const g = group == null ? null : s.groups[group];
    const a = g ? g.joins : s.joins;
    if (group != null && !g) return false;
    if (i < 0 || i >= a.length || (g && g.choose)) return false;
    a[i] = a[i] === 'and' ? 'or' : 'and';
    return true;
  }
  function toggleChoose(s, group) {
    const g = s.groups[group];
    if (!g || g.items.length < 2) return false;
    g.choose = !g.choose;
    tidy(s);
    return true;
  }
  function setPct(s, uid, value) {
    const loc = find(s, uid);
    if (!loc || loc.zone !== 'output' || !Number.isFinite(value)) return false;
    loc.item.pct = Math.min(100, Math.max(0, Math.round(value / 5) * 5));
    return true;
  }
  const count = s => s.require.length + s.optional.length + s.groups.reduce((n, g) => n + g.items.length, 0);
  return { blank, load, find, check, add, move, remove, nudge, toggleJoin, toggleChoose, setPct, count };
})();

/* 6a'. Campaign drafting assistant (PlayBook 04; section 11 until 2026-11-24): a new design concept from 2026, not one of
   the three rebuilds. Plain data in, plain data out, so tests/draft_rules.test.js runs it in Node.
   A draft comes from 02-playbook/case-study/ai-起草助手-数据.json (prototypes.py writes it into the page).
   The visitor's changes are { tasks: {id: {qty, removed, accepted}}, recipes: {id: {qty: {item: n}, removed, accepted}} }. */
const draftRules = (() => {
  const R = recipeRules;
  const MIN = 1, MAX = 9;
  const times = (task, days) => (task.frequency.kind === 'daily' ? days : 1);   // once, Fridays only: 1
  function fresh(d) {
    const st = { tasks: {}, recipes: {} };
    d.tasks.forEach(t => { st.tasks[t.id] = { qty: t.reward.qty, removed: false, accepted: false }; });
    d.recipes.forEach(r => { st.recipes[r.id] = { qty: Object.fromEntries(r.require.map(m => [m.item, m.qty])), removed: false, accepted: false }; });
    return st;
  }
  // has the visitor changed or removed anything? (accepting alone is not a change)
  const changed = (d, st) => d.tasks.some(t => st.tasks[t.id].removed || st.tasks[t.id].qty !== t.reward.qty)
    || d.recipes.some(r => st.recipes[r.id].removed || r.require.some(m => st.recipes[r.id].qty[m.item] !== m.qty));
  const removedCount = (d, st) => d.tasks.filter(t => st.tasks[t.id].removed).length + d.recipes.filter(r => st.recipes[r.id].removed).length;
  // a quantity between 1 and 9; false when it would leave that range or the part is removed
  function setQty(d, st, kind, id, item, n) {
    const s = (kind === 'task' ? st.tasks : st.recipes)[id];
    if (!s || s.removed || !Number.isFinite(n) || n < MIN || n > MAX) return false;
    if (kind === 'task') { if (d.tasks.find(t => t.id === id).reward.item !== item) return false; s.qty = n; }
    else { if (!(item in s.qty)) return false; s.qty[item] = n; }
    return true;
  }
  // the draft as it stands: removed parts left out, quantities as changed
  const tasksLeft = (d, st) => d.tasks.filter(t => !st.tasks[t.id].removed).map(t => ({ ...t, reward: { ...t.reward, qty: st.tasks[t.id].qty } }));
  const asChanged = (r, st) => ({ ...r, require: r.require.map(m => ({ ...m, qty: st.recipes[r.id].qty[m.item] })) });
  const recipesLeft = (d, st) => d.recipes.filter(r => !st.recipes[r.id].removed).map(r => asChanged(r, st));
  // the most of each item the remaining missions can hand out over the campaign
  function supply(d, tasks) {
    const max = {};
    tasks.forEach(t => { max[t.reward.item] = (max[t.reward.item] || 0) + t.reward.qty * times(t, d.campaign.days); });
    return max;
  }
  // a recipe laid out with the recipe editor's own rules and limits (03 section): the first reason it does not fit, if any
  function canvas(r, lim) {
    const s = R.blank();
    let why = null;
    const put = (item, to, pct) => { const code = R.add(s, item, to, lim, pct); if (code && !why) why = { code, zone: to.zone, item }; };
    r.require.forEach(m => put(m.item, { zone: 'require', index: 99 }));
    (r.optional || []).forEach(m => put(m.item, { zone: 'optional', index: 99 }));
    r.output.items.forEach((o, i) => put(o.item, r.output.choose_one && i && s.groups.length ? { zone: 'output', group: s.groups.length - 1, index: 99 } : { zone: 'output', group: null, index: 99 }, o.pct));
    if (r.output.choose_one && s.groups.length) R.toggleChoose(s, s.groups.length - 1);
    return { state: s, why };
  }
  // the three constraints, again, on the draft as it stands
  function check(d, st, lim) {
    const out = [];
    const tasks = tasksLeft(d, st), recipes = recipesLeft(d, st);
    const max = supply(d, tasks);
    recipes.forEach(r => { const { why } = canvas(r, lim); if (why) out.push({ rule: 'structure', code: 'structure', recipe: r.id, why: why.code, zone: why.zone, item: why.item }); });
    const short = new Set(), uses = {};
    recipes.forEach(r => {
      const crafted = new Set(recipes.filter(o => o.id !== r.id).flatMap(o => o.output.items.map(x => x.item)));   // made by another remaining recipe
      r.require.forEach(m => {
        if (!(m.item in max) && !crafted.has(m.item)) { out.push({ rule: 'reachable', code: 'no_source', recipe: r.id, item: m.item }); return; }
        if (crafted.has(m.item)) return;            // not only from missions: no count to compare against
        if (m.qty > max[m.item]) { short.add(m.item); out.push({ rule: 'reachable', code: 'short', recipe: r.id, item: m.item, max: max[m.item], need: m.qty }); return; }
        (uses[m.item] = uses[m.item] || []).push({ recipe: r.id, need: m.qty });
      });
    });
    Object.entries(uses).forEach(([item, list]) => {
      const need = list.reduce((n, u) => n + u.need, 0);
      if (!short.has(item) && list.length > 1 && need > max[item]) out.push({ rule: 'reachable', code: 'contention', item, recipes: list.map(u => u.recipe), max: max[item], need });
    });
    if (!tasks.length) out.push({ rule: 'platform', code: 'no_tasks' });
    else {
      const k = tasks.filter(t => d.home_platforms.includes(t.platform)).length;
      if (k * 2 < tasks.length) out.push({ rule: 'platform', code: 'platform', n: tasks.length, k });
    }
    return out;
  }
  // ⑭: a sentence the visitor wrote themselves -> the draft whose words it hits most (match: {draft id: [words]}); -1 when none
  function closest(text, drafts, match) {
    const s = String(text).toLowerCase();
    let best = -1, most = 0;
    drafts.forEach((d, i) => {
      const n = (match[d.id] || []).filter(w => s.includes(w.toLowerCase())).length;
      if (n > most) { most = n; best = i; }
    });
    return best;
  }
  return { MIN, MAX, times, fresh, changed, removedCount, setQty, tasksLeft, recipesLeft, asChanged, supply, canvas, check, closest };
})();

/* 6b. Shared pieces of the three demos */
const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
const fillIn = (s, vars) => s.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? vars[k] : m));
let justDragged = false;   // the click a browser fires right after a drag's release must not count as a click

// A press that has moved a little becomes a drag; one that has not stays a click.
// `start(event, x0, y0)` returns { move, end } or nothing to decline.
function dragOn(node, start) {
  node.addEventListener('pointerdown', e => {
    if (e.button || !e.isPrimary) return;
    const x0 = e.clientX, y0 = e.clientY;
    let run = null;
    const stop = () => ['pointermove', 'pointerup', 'pointercancel'].forEach((type, i) => window.removeEventListener(type, i ? end : move));
    const move = ev => {
      if (!run) {
        if (Math.hypot(ev.clientX - x0, ev.clientY - y0) < 6) return;
        run = start(ev, x0, y0);
        if (!run) { stop(); return; }
      }
      ev.preventDefault();
      run.move(ev);
    };
    const end = ev => {
      stop();
      if (!run) return;
      justDragged = true;
      setTimeout(() => { justDragged = false; }, 0);
      run.end(ev, ev.type === 'pointercancel');
    };
    ['pointermove', 'pointerup', 'pointercancel'].forEach((type, i) => window.addEventListener(type, i ? end : move));
  });
}

function studioShell(root) {
  const stage = root.querySelector('[data-stage]');
  const bar = root.querySelector('[data-bar]');
  const status = root.querySelector('[data-status]');
  const tools = root.querySelector('[data-tools]');
  const say = text => { status.textContent = text; };
  const button = (text, fn, o = {}) => {
    const b = el('button', 'studio__btn' + (o.cls ? ' ' + o.cls : ''), text);
    b.type = 'button';
    if (o.key) b.dataset.key = o.key;
    if (o.label) b.setAttribute('aria-label', o.label);
    if (o.pressed != null) b.setAttribute('aria-pressed', String(o.pressed));
    if (o.off) b.setAttribute('aria-disabled', 'true');
    b.addEventListener('click', () => (o.off ? say(o.off) : fn()));   // a blocked button says why instead of going dead
    return b;
  };
  const tool = (text, fn) => { const b = el('button', 'tool-btn', text); b.type = 'button'; b.addEventListener('click', fn); tools.append(b); return b; };
  // keep the keyboard where it was when part of the demo is drawn again
  const keepFocus = draw => {
    const key = root.contains(document.activeElement) ? document.activeElement.dataset.key : null;
    draw();
    if (key) root.querySelector(`[data-key="${key}"]`)?.focus({ preventScroll: true });
  };
  // the stage tells the stylesheet how wide it is; narrow screens get their own arrangement
  const watch = fn => {
    const run = () => { const w = stage.clientWidth; if (w) fn(w, w < 620); };
    new ResizeObserver(run).observe(stage);
    run();
  };
  // "Enlarge": the demo takes over the window, so the parts are big enough to grab on a laptop
  const big = root.querySelector('[data-action="big"]');
  if (big) {
    const close = el('button', 'studio__close btn btn--small', '✕ ' + big.dataset.on);
    close.type = 'button';
    root.append(close);
    const enlarge = on => {
      root.toggleAttribute('data-big', on);
      document.documentElement.classList.toggle('studio-open', on);
      big.textContent = '⤢ ' + (on ? big.dataset.on : big.dataset.off);
      if (on) { root.scrollTop = 0; close.focus({ preventScroll: true }); } else { big.focus({ preventScroll: true }); root.scrollIntoView({ block: 'nearest' }); }
    };
    big.hidden = false;
    big.addEventListener('click', () => enlarge(!root.hasAttribute('data-big')));
    close.addEventListener('click', () => enlarge(false));
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && !e.defaultPrevented && root.hasAttribute('data-big')) enlarge(false); });
  }
  stage.replaceChildren();   // the still picture is only for pages without JavaScript
  return { stage, bar, status, say, button, tool, keepFocus, watch, cfg: JSON.parse(root.dataset.config) };
}

/* 6c. Recipe editor */
function recipeLab(root) {
  const { stage, bar, say, button, tool, keepFocus, watch, cfg } = studioShell(root);
  const T = cfg.t, LIM = cfg.limits, R = recipeRules;
  const ZONE = { require: 'Require', optional: 'Optional', output: 'Output' };
  const items = Object.fromEntries(cfg.items.map((it, n) => [it.id, { ...it, n }]));
  const readout = root.querySelector('[data-read]');
  readout.hidden = false;
  // optional, for an editor opened from elsewhere (04 drafting assistant): items with their own pictures (`art`),
  // how many of each input (`qty`, by item id; otherwise 1), odds shown inside choose-one groups (`odds`),
  // a tag line over the library (`lib_tag`). None of them is set for the 03 demo, which stays as it was.
  const counted = s => { const q = {}; if (cfg.qty) [...s.require, ...s.optional].forEach(p => { if (cfg.qty[p.id] > 1) q[p.uid] = cfg.qty[p.id]; }); return q; };
  let state = R.load(cfg.start);
  let qty = counted(state);   // piece uid -> how many; a piece keeps its number when it is moved
  let held = null;   // what is in hand: { lib: item id } from the library, or { uid } of a placed piece
  const many = uid => String(qty[uid] || 1);

  const icon = id => {
    const i = el('i', 'rz-ico');
    if (items[id].art) { i.style.backgroundImage = `url("${items[id].art}")`; i.style.backgroundSize = 'contain'; i.style.backgroundPosition = 'center'; return i; }
    i.style.backgroundImage = `url("${cfg.icons}")`;
    i.style.backgroundPosition = `${items[id].n / (cfg.items.length - 1) * 100}% 0`;
    return i;
  };
  stage.classList.add('rz');
  if (cfg.items.some(it => it.art)) stage.dataset.own = '';
  if (cfg.odds) stage.dataset.odds = '';
  const chrome = el('div', 'rz__chrome');
  chrome.style.backgroundImage = `url("${cfg.chrome}")`;
  const lib = el('div', 'rz__lib');
  if (cfg.lib_tag) lib.append(el('span', 'rz__tag', cfg.lib_tag));
  cfg.items.forEach(it => {
    const b = el('button', 'rz-lib');
    b.type = 'button';
    b.dataset.item = it.id; b.dataset.key = 'lib:' + it.id;
    b.style.setProperty('--x', it.lib[0]); b.style.setProperty('--y', it.lib[1]);
    b.setAttribute('aria-label', fillIn(T.lib_item, { name: it.name }));
    const c = el('span', 'rz-lib__ico');
    c.append(icon(it.id));
    b.append(c, el('span', 'rz-lib__name', it.name));
    b.addEventListener('click', () => { if (!justDragged) hold(held && held.lib === it.id ? null : { lib: it.id }); });
    lift(b, { id: it.id });
    lib.append(b);
  });
  const canvas = el('div', 'rz__canvas');
  const panel = (cls, name) => { const p = el('div', 'rz-panel ' + cls); p.append(el('div', 'rz-tab', name)); return p; };
  const pIn = panel('rz-panel--in', 'Input'), pCond = panel('rz-panel--cond', 'Condition'), pOut = panel('rz-panel--out', 'Output');
  const box = (zone, name) => {
    const b = el('div', 'rz-box'), slots = el('div', 'rz-slots');
    b.dataset.zone = zone;
    b.append(el('div', 'rz-tab', name), slots);
    pIn.append(b);
    return [b, slots];
  };
  const [bReq, sReq] = box('require', 'Require'), [bOpt, sOpt] = box('optional', 'Optional');
  const chain = el('div', 'rz-chain');
  pOut.dataset.zone = 'output';
  pOut.append(chain);
  canvas.append(pIn, pCond, pOut);
  const inert = (cls, label, text) => { const b = el('button', 'rz__inert ' + cls); b.type = 'button'; b.setAttribute('aria-label', label); b.addEventListener('click', () => say(text)); return b; };
  stage.append(chrome, el('div', 'rz__title', cfg.heading), lib, canvas, inert('rz__inert--tools', T.tools, T.said_tools), inert('rz__inert--upload', T.upload, T.said_upload));

  const nameOf = id => items[id].name;
  const whyNot = (code, id, to) => fillIn(T['no_' + code], { name: nameOf(id), zone: ZONE[to && to.zone] || '', n: code === 'full' ? LIM[to.zone] : code === 'groups' ? LIM.groups : LIM.group });

  function pill(kind, group, i, locked) {
    const b = el('button', 'rz-pill', kind === 'and' ? 'And' : 'Or');
    b.type = 'button';
    b.dataset.key = `join:${group}:${i}`;
    b.setAttribute('aria-label', fillIn(T.join, { kind: kind === 'and' ? 'And' : 'Or' }));
    b.addEventListener('click', e => {
      e.stopPropagation();
      if (locked) { say(T.said_locked); return; }
      R.toggleJoin(state, group, i);
      draw();
      say(fillIn(T.said_join, { kind: kind === 'and' ? 'Or' : 'And' }));
    });
    return b;
  }
  function paint() {
    const inputs = (slots, zone) => slots.replaceChildren(...state[zone].map(p => {
      const b = el('button', 'rz-in');
      b.type = 'button';
      b.dataset.uid = p.uid; b.dataset.key = 'p:' + p.uid; b.dataset.item = p.id;
      b.setAttribute('aria-label', fillIn(T.in_item, { name: nameOf(p.id), zone: ZONE[zone] }));
      b.append(icon(p.id), el('b', 'rz-n', many(p.uid)));
      lift(b, { id: p.id, uid: p.uid });
      return b;
    }));
    inputs(sReq, 'require'); inputs(sOpt, 'optional');
    const kids = [];
    state.groups.forEach((g, gi) => {
      if (gi) kids.push(pill(state.joins[gi - 1], null, gi - 1));
      const ge = el('div', 'rz-group');
      ge.dataset.group = gi;
      ge.toggleAttribute('data-multi', g.items.length > 1);
      ge.toggleAttribute('data-choose', g.choose);
      if (g.choose) {
        const h = el('button', 'rz-choose', `Choose 1 Out Of ${g.items.length}`);
        h.type = 'button';
        h.dataset.key = 'choose:' + gi;
        h.setAttribute('aria-label', T.choose_off);
        ge.append(h);
      }
      g.items.forEach((p, i) => {
        if (i) ge.append(pill(g.joins[i - 1], gi, i - 1, g.choose));
        const t = el('button', 'rz-tile');
        t.type = 'button';
        t.dataset.uid = p.uid; t.dataset.key = 'p:' + p.uid; t.dataset.item = p.id;
        const odds = !g.choose || cfg.odds;
        t.setAttribute('aria-label', fillIn(T.out_item, { name: nameOf(p.id) }) + (odds ? ` ${p.pct}%` : ''));
        const c = el('span', 'rz-tile__ico');
        c.append(icon(p.id), el('b', 'rz-n', many(p.uid)));
        t.append(c);
        if (odds) t.append(el('span', 'rz-pct', p.pct + '%'));
        t.append(el('span', 'rz-name', items[p.id].out));
        lift(t, { id: p.id, uid: p.uid });
        ge.append(t);
      });
      kids.push(ge);
    });
    chain.replaceChildren(...kids);
    stage.style.setProperty('--out-w', cfg.output_w[Math.min(state.groups.length, cfg.output_w.length - 1)]);
    if (held && held.uid && !R.find(state, held.uid)) held = null;
    lib.querySelectorAll('.rz-lib').forEach(b => b.classList.toggle('is-held', !!held && held.lib === b.dataset.item));
    if (held && held.uid) canvas.querySelector(`[data-uid="${held.uid}"]`)?.classList.add('is-held');
    stage.classList.toggle('is-placing', !!(held && held.lib));
    readout.textContent = sentence();
    controls();
  }
  const draw = () => keepFocus(paint);

  function sentence() {
    if (!R.count(state)) return T.read_empty;
    const names = list => list.map(p => (qty[p.uid] ? fillIn(T.qty, { name: items[p.id].out, n: qty[p.uid] }) : items[p.id].out)).join(T.read_sep);
    let s = T.read + (state.require.length ? fillIn(T.read_in, { list: names(state.require) }) : T.read_no_in);
    if (state.optional.length) s += fillIn(T.read_opt, { list: names(state.optional) });
    if (!state.groups.length) return s + T.read_no_out;
    const word = k => (k === 'and' ? T.read_and : T.read_or);
    const parts = state.groups.map(g => {
      if (g.choose) return fillIn(T.read_choose, { list: cfg.odds ? g.items.map(p => items[p.id].out + ' ' + p.pct + '%').join(T.read_sep) : names(g.items) });
      const inner = g.items.map((p, i) => (i ? word(g.joins[i - 1]) : '') + items[p.id].out + ' ' + p.pct + '%').join('');
      return g.items.length > 1 && state.groups.length > 1 ? fillIn(T.read_wrap, { list: inner }) : inner;
    });
    return s + fillIn(T.read_out, { list: parts.map((p, i) => (i ? word(state.joins[i - 1]) : '') + p).join('') });
  }

  function hold(what) { held = what; draw(); }
  function put(id, to) {
    const why = R.add(state, id, to, LIM, items[id].pct);
    if (why) { say(whyNot(why, id, to)); return false; }
    held = null;
    draw();
    say(fillIn(T.said_put, { name: nameOf(id), zone: ZONE[to.zone] }));
    return true;
  }
  const END = 99;   // "at the end" of whatever list it goes to

  // the row of real-size buttons under the canvas: the same actions without dragging
  function controls() {
    const kids = [];
    const what = text => kids.push(el('span', 'studio__what', text));
    if (held && held.lib) {
      const id = held.lib;
      what(fillIn(T.bar_lib, { name: nameOf(id) }));
      const option = (text, to, key) => { const why = R.check(state, id, to, LIM); return button(text, () => put(id, to), { key, off: why ? whyNot(why, id, to) : '' }); };
      kids.push(option(`Require ${state.require.length}/${LIM.require}`, { zone: 'require', index: END }, 'to:require'),
                option(`Optional ${state.optional.length}/${LIM.optional}`, { zone: 'optional', index: END }, 'to:optional'),
                option(T.bar_new, { zone: 'output', group: null, index: END }, 'to:new'));
      state.groups.forEach((g, gi) => kids.push(option(fillIn(T.bar_join, { n: gi + 1 }), { zone: 'output', group: gi, index: END }, 'to:g' + gi)));
      kids.push(button(T.bar_cancel, () => hold(null), { key: 'cancel', cls: 'studio__btn--quiet' }));
    } else if (held && held.uid) {
      const loc = R.find(state, held.uid), id = loc.item.id, uid = held.uid;
      what(fillIn(T.bar_at, { name: nameOf(id), zone: ZONE[loc.zone] }));
      const step = d => { if (R.nudge(state, uid, d)) draw(); else say(T.no_edge); };
      if (loc.zone === 'output') {
        const g = state.groups[loc.group];
        if (!g.choose || cfg.odds) {
          const pct = v => { R.setPct(state, uid, v); draw(); };
          const stepper = el('span', 'studio__stepper');
          stepper.append(el('span', 'studio__lbl', T.bar_pct), button('−', () => pct(loc.item.pct - 5), { key: 'less', label: T.bar_less }),
                         el('b', '', loc.item.pct + '%'), button('+', () => pct(loc.item.pct + 5), { key: 'more', label: T.bar_more }));
          kids.push(stepper);
        }
        kids.push(button('‹ ' + T.bar_earlier, () => step(-1), { key: 'earlier' }), button(T.bar_later + ' ›', () => step(1), { key: 'later' }));
        if (g.items.length > 1) kids.push(button(fillIn(T.bar_choose, { n: g.items.length }), () => choose(loc.group), { key: 'choose', pressed: g.choose }));
      } else {
        const other = loc.zone === 'require' ? 'optional' : 'require', to = { zone: other, index: END };
        const why = R.check(state, id, to, LIM, uid);
        kids.push(button('‹ ' + T.bar_earlier, () => step(-1), { key: 'earlier' }), button(T.bar_later + ' ›', () => step(1), { key: 'later' }),
                  button(fillIn(T.bar_to, { zone: ZONE[other] }), () => { R.move(state, uid, to, LIM, items[id].pct); draw(); say(fillIn(T.said_moved, { name: nameOf(id), zone: ZONE[other] })); }, { key: 'other', off: why ? whyNot(why, id, to) : '' }));
      }
      kids.push(button(T.bar_remove, () => take(uid), { key: 'remove', cls: 'studio__btn--quiet' }));
    } else kids.push(el('span', 'studio__hint', T.bar_idle));
    bar.replaceChildren(...kids);
  }
  function take(uid) {
    const loc = R.find(state, uid);
    if (!loc) return;
    R.remove(state, uid);
    held = null;
    draw();
    say(fillIn(T.said_removed, { name: nameOf(loc.item.id) }));
  }
  function choose(gi) {
    const g = state.groups[gi];
    if (!g || g.items.length < 2) { say(T.said_choose_need); return; }
    R.toggleChoose(state, gi);
    draw();
    say(g.choose ? fillIn(T.said_choose_on, { n: g.items.length }) : T.said_choose_off);
  }

  // clicks on the canvas: put down what is in hand, pick a piece up, or turn a group into choose-one
  canvas.addEventListener('click', e => {
    if (justDragged) return;
    const hit = sel => e.target.closest(sel);
    const header = hit('.rz-choose'), pieceEl = hit('[data-uid]'), groupEl = hit('.rz-group'), zoneEl = hit('[data-zone]');
    if (held && held.lib) {
      if (!zoneEl) { say(hit('.rz-panel--cond') ? T.said_cond : whyNot('nowhere', held.lib)); return; }
      put(held.lib, groupEl ? { zone: 'output', group: +groupEl.dataset.group, index: END } : zoneEl.dataset.zone === 'output' ? { zone: 'output', group: null, index: END } : { zone: zoneEl.dataset.zone, index: END });
      return;
    }
    if (header) { choose(+groupEl.dataset.group); return; }
    if (pieceEl) { hold(held && held.uid === pieceEl.dataset.uid ? null : { uid: pieceEl.dataset.uid }); return; }
    if (groupEl) { choose(+groupEl.dataset.group); return; }
    if (held) hold(null);
  });
  root.addEventListener('keydown', e => {
    if (e.key === 'Escape' && held) { e.preventDefault(); hold(null); }
    const uid = e.target.dataset && e.target.dataset.uid;
    if (uid && (e.key === 'Delete' || e.key === 'Backspace')) { e.preventDefault(); take(uid); }
  });

  /* dragging: from the library, or a piece that is already placed */
  const rect = n => n.getBoundingClientRect();
  const inside = (n, x, y, pad = 0) => { const r = rect(n); return x >= r.left - pad && x <= r.right + pad && y >= r.top - pad && y <= r.bottom + pad; };
  // how many of the pieces in `box` come before the pointer, along the direction the box lays them out
  const before = (box, sel, x, y) => {
    const down = getComputedStyle(box).flexDirection.startsWith('column');
    return [...box.querySelectorAll(sel)].filter(n => { const r = rect(n); return down ? r.top + r.height / 2 < y : r.left + r.width / 2 < x; }).length;
  };
  function targetAt(x, y) {
    if (inside(bReq, x, y)) return { zone: 'require', index: before(sReq, '.rz-in', x, y) };
    if (inside(bOpt, x, y)) return { zone: 'optional', index: before(sOpt, '.rz-in', x, y) };
    if (inside(pOut, x, y)) {
      const groups = [...chain.querySelectorAll('.rz-group')];
      const gi = groups.findIndex(g => inside(g, x, y, 4));
      if (gi >= 0) return { zone: 'output', group: gi, index: before(groups[gi], '.rz-tile', x, y) };
      return { zone: 'output', group: null, index: before(chain, '.rz-group', x, y) };
    }
    if (inside(lib, x, y)) return { zone: 'library' };
    return null;
  }
  const zoneEl = to => (!to ? null : to.zone === 'library' ? lib : to.zone === 'require' ? bReq : to.zone === 'optional' ? bOpt : to.group == null ? pOut : chain.querySelector(`[data-group="${to.group}"]`));
  let marked = null;
  function mark(to, what) {
    if (marked) marked.classList.remove('is-over', 'is-no');
    marked = to && (to.zone !== 'library' || what.uid) ? zoneEl(to) : null;
    if (marked) marked.classList.add(to.zone !== 'library' && R.check(state, what.id, to, LIM, what.uid) ? 'is-no' : 'is-over');
  }
  function lift(node, what) {
    dragOn(node, () => {
      const ghost = el('div', 'rz-ghost');
      ghost.append(icon(what.id));
      stage.append(ghost);
      node.classList.add('is-lifted');
      stage.classList.add('is-dragging');
      stage.classList.toggle('is-returning', !!what.uid);
      let to = null;
      return {
        move(ev) {
          const r = rect(stage);
          ghost.style.left = ev.clientX - r.left + 'px';
          ghost.style.top = ev.clientY - r.top + 'px';
          to = targetAt(ev.clientX, ev.clientY);
          mark(to, what);
        },
        end(ev, cancelled) {
          mark(null, what);
          stage.classList.remove('is-dragging', 'is-returning');
          node.classList.remove('is-lifted');
          const why = cancelled ? 'nowhere' : drop(what, to);
          if (!why) { ghost.remove(); return; }
          say(whyNot(why, what.id, to));
          // not a legal place: the piece goes back to where it came from
          if (reduce || !node.isConnected) { ghost.remove(); return; }
          const r = rect(stage), n = rect(node);
          ghost.classList.add('is-back');
          ghost.style.left = n.left + n.width / 2 - r.left + 'px';
          ghost.style.top = n.top + n.height / 2 - r.top + 'px';
          setTimeout(() => ghost.remove(), 260);
        },
      };
    });
  }
  function drop(what, to) {
    if (!to) return 'nowhere';
    if (to.zone === 'library') { if (what.uid) take(what.uid); return ''; }   // back to the library: taken out
    const why = what.uid ? R.move(state, what.uid, to, LIM, items[what.id].pct) : R.add(state, what.id, to, LIM, items[what.id].pct);
    if (why) return why;
    held = null;
    draw();
    say(fillIn(what.uid ? T.said_moved : T.said_put, { name: nameOf(what.id), zone: ZONE[to.zone] }));
    return '';
  }

  const set = (next, text) => { state = next; qty = counted(next); held = null; draw(); say(text); };
  root.querySelector('[data-action="reset"]').addEventListener('click', () => set(R.load(cfg.start), T.said_reset));
  tool('⌫ ' + T.clear, () => set(R.blank(), T.said_clear));
  if (cfg.sample) tool('▦ ' + T.sample, () => set(R.load(cfg.sample), T.said_sample));
  watch((w, compact) => {
    root.toggleAttribute('data-compact', compact);
    stage.style.setProperty('--u', w / (compact ? 600 : cfg.frame[0]) + 'px');
  });
  paint();
}

/* 6d. Items and their relationship web */
function itemsLab(root) {
  const { stage, bar, say, button, keepFocus, watch, cfg } = studioShell(root);
  const T = cfg.t, [W, H] = cfg.frame, G = cfg.grid, WEB = cfg.web;
  let open = 'crane';   // which detail view is showing; null when the panel is folded away
  let last = 'crane';
  let view = 'detail';  // narrow screens only: which part of the page is in view
  let compact = false;
  let P = {};           // where the visitor has put each web node
  const home = () => { P = {}; Object.entries(cfg.webs).forEach(([k, web]) => { P[k] = Object.fromEntries(web.nodes.map(([id, x, y]) => [id, [x, y]])); }); };
  home();

  const place = (n, [x, y, w, h]) => Object.assign(n.style, { left: x / W * 100 + '%', top: y / H * 100 + '%', width: w / W * 100 + '%', height: h / H * 100 + '%' });
  // show the part of a frame that sits at `box`, in place
  const windowOn = (n, src, [x, y, w, h]) => Object.assign(n.style, { backgroundImage: `url("${src}")`, backgroundSize: `${W / w * 100}% ${H / h * 100}%`, backgroundPosition: `${x / (W - w) * 100}% ${y / (H - h) * 100}%` });
  stage.classList.add('iz');
  const sheet = el('div', 'iz__in');
  const bgs = Object.fromEntries(Object.entries(cfg.frames).map(([k, src]) => { const d = el('div', 'iz__bg'); d.style.backgroundImage = `url("${src}")`; sheet.append(d); return [k, d]; }));
  const patches = el('div', 'iz__layer');
  const grid = el('div', 'iz__layer');
  const buttons = Array.from({ length: G.count }, (unused, k) => {
    const detail = cfg.detail[k], b = el('button', 'iz-item');
    b.type = 'button';
    b.dataset.key = 'item:' + k;
    if (detail) b.dataset.detail = detail;
    b.setAttribute('aria-label', detail ? cfg.names[detail] : fillIn(T.item_none, { n: k + 1 }));
    b.addEventListener('click', () => {
      if (detail) { show(detail); return; }
      say(T.said_none);
      b.classList.remove('is-no'); void b.offsetWidth; b.classList.add('is-no');
    });
    grid.append(b);
    return b;
  });
  const handle = el('button', 'iz__handle');
  handle.type = 'button'; handle.dataset.key = 'handle';
  handle.addEventListener('click', () => fold(!!open));
  const cover = el('div', 'iz__cover');
  place(cover, WEB.cover);
  cover.style.background = WEB.bg;
  const title = el('i', 'iz__title');
  place(title, WEB.title);
  windowOn(title, cfg.frames[WEB.title_src], WEB.title);
  const NS = 'http://www.w3.org/2000/svg';
  const svg = document.createElementNS(NS, 'svg');
  svg.setAttribute('class', 'iz__lines');
  svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
  svg.setAttribute('aria-hidden', 'true');
  const nodes = el('div', 'iz__layer');
  sheet.append(patches, grid, handle, cover, title, svg, nodes);
  stage.append(sheet);

  const shown = () => (compact ? open || last : open);
  const at = e => { const r = sheet.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * W, (e.clientY - r.top) / r.height * H]; };

  function lines(key) {
    const R0 = WEB.radius, out = [];
    cfg.webs[key].edges.forEach(([a, b, colour, bend]) => {
      const [ax, ay] = P[key][a], [bx, by] = P[key][b];
      const len = Math.hypot(bx - ax, by - ay);
      if (len < R0 * 2 + 60) return;   // the two are on top of each other: no room for a line
      const ux = (bx - ax) / len, uy = (by - ay) / len;
      const sx = ax + ux * (R0 + 14), sy = ay + uy * (R0 + 14), ex = bx - ux * (R0 + 16), ey = by - uy * (R0 + 16);
      const span = Math.hypot(ex - sx, ey - sy);
      const cx = (sx + ex) / 2 - uy * bend * span, cy = (sy + ey) / 2 + ux * bend * span;
      const tl = Math.hypot(ex - cx, ey - cy) || 1, tx = (ex - cx) / tl, ty = (ey - cy) / tl;   // direction the line arrives in
      const stroke = WEB[colour];
      const path = document.createElementNS(NS, 'path');
      path.setAttribute('d', `M${sx} ${sy} Q${cx} ${cy} ${ex - tx * 8} ${ey - ty * 8}`);
      path.setAttribute('stroke', stroke);
      const dot = document.createElementNS(NS, 'circle');
      dot.setAttribute('cx', sx); dot.setAttribute('cy', sy); dot.setAttribute('r', 6); dot.setAttribute('stroke', stroke);
      const head = document.createElementNS(NS, 'polygon');
      head.setAttribute('points', [[ex + tx * 6, ey + ty * 6], [ex - tx * 14 - ty * 10, ey - ty * 14 + tx * 10], [ex - tx * 14 + ty * 10, ey - ty * 14 - tx * 10]].map(p => p.map(v => v.toFixed(1)).join(',')).join(' '));
      head.setAttribute('fill', stroke);
      out.push(path, dot, head);
    });
    svg.replaceChildren(...out);
  }
  function web(key) {
    const [x0, y0, x1, y1] = WEB.bounds;
    nodes.replaceChildren(...cfg.webs[key].nodes.map(([id, , , detail]) => {
      const b = el('button', 'iz-node');
      b.type = 'button';
      b.dataset.node = id; b.dataset.key = 'node:' + id;
      b.setAttribute('aria-label', fillIn(T.node, { name: cfg.node_names[id] }));
      b.style.width = WEB.node / W * 100 + '%';
      b.style.backgroundImage = `url("${cfg.nodes_src}")`;
      b.style.backgroundSize = `${cfg.sprites.length * 100}% 100%`;
      b.style.backgroundPosition = `${cfg.sprites.indexOf(id) / (cfg.sprites.length - 1) * 100}% 0`;
      const put = () => { b.style.left = P[key][id][0] / W * 100 + '%'; b.style.top = P[key][id][1] / H * 100 + '%'; };
      put();
      b.addEventListener('click', () => {
        if (justDragged) return;
        if (!detail) say(T.said_none);
        else if (detail === key) say(T.said_self);
        else show(detail);
      });
      dragOn(b, (e, cx, cy) => {
        const [px, py] = at({ clientX: cx, clientY: cy }), [sx, sy] = P[key][id];
        b.classList.add('is-held');
        return {
          move(ev) {
            const [x, y] = at(ev);
            P[key][id] = [Math.min(Math.max(sx + x - px, x0), x1), Math.min(Math.max(sy + y - py, y0), y1)];   // the boundary of the web
            put(); lines(key);
          },
          end() { b.classList.remove('is-held'); say(fillIn(T.said_moved, { name: cfg.node_names[id] })); controls(); },
        };
      });
      return b;
    }));
    lines(key);
  }
  function paint() {
    const key = shown(), state = key || 'closed';
    Object.entries(bgs).forEach(([k, d]) => { d.hidden = k !== state; });
    patches.replaceChildren(...(cfg.patches[state] || []).map(p => {
      const d = el('i', 'iz__patch');
      place(d, p.box);
      if (p.from) windowOn(d, cfg.frames[p.from], p.box); else d.style.background = p.fill;
      return d;
    }));
    const L = G[key ? 'open' : 'closed'];
    buttons.forEach((b, k) => {
      const c = (k + 1) % L.cols, r = Math.floor((k + 1) / L.cols);
      place(b, [G.x0 + c * G.dx - G.size / 2, L.rows[r] - G.size / 2, G.size, G.size]);
      b.toggleAttribute('data-current', !!key && b.dataset.detail === key);
    });
    place(handle, cfg.handle[key ? 'open' : 'closed']);
    handle.setAttribute('aria-label', key ? T.handle_open : T.handle_closed);
    [cover, title, svg, nodes].forEach(n => { n.hidden = !key; });
    if (key) web(key); else { nodes.replaceChildren(); svg.replaceChildren(); }
    frame();
    controls();
  }
  const draw = () => keepFocus(paint);
  function frame() {   // narrow screens look at one part of the page at a time
    if (!compact) { sheet.style.width = sheet.style.transform = stage.style.aspectRatio = ''; return; }
    const [x, y, w, h] = cfg.views[view];
    sheet.style.width = W / w * 100 + '%';
    sheet.style.transform = `translate(${-x / W * 100}%, ${-y / H * 100}%)`;
    stage.style.aspectRatio = `${w} / ${h}`;
  }
  function show(key) { open = last = key; view = 'detail'; draw(); say(fillIn(T.said_open, { name: cfg.short[key] })); }
  function fold(yes) { open = yes ? null : last; draw(); say(yes ? T.said_fold : fillIn(T.said_open, { name: cfg.short[last] })); }
  const moved = () => Object.entries(cfg.webs).some(([k, w]) => w.nodes.some(([id, x, y]) => P[k][id][0] !== x || P[k][id][1] !== y));
  function controls() {
    const key = shown();
    const kids = [el('span', 'studio__hint', T.bar_idle)];
    Object.keys(cfg.short).forEach(k => kids.push(button(cfg.short[k], () => show(k), { key: 'show:' + k, pressed: key === k })));
    if (compact) kids.push(button(T.bar_grid, () => { view = 'grid'; draw(); }, { key: 'view:grid', pressed: view === 'grid' }), button(T.bar_detail, () => { view = 'detail'; draw(); }, { key: 'view:detail', pressed: view === 'detail' }));
    else kids.push(button(open ? T.bar_fold : T.bar_unfold, () => fold(!!open), { key: 'fold' }));
    if (moved()) kids.push(button(T.bar_tidy, () => { home(); draw(); say(T.said_tidy); }, { key: 'tidy', cls: 'studio__btn--quiet' }));
    bar.replaceChildren(...kids);
  }
  root.querySelector('[data-action="reset"]').addEventListener('click', () => { home(); open = last = 'crane'; view = 'detail'; draw(); say(T.said_reset); });
  watch((w, narrow) => {
    const changed = narrow !== compact;
    compact = narrow;
    root.toggleAttribute('data-compact', compact);
    if (changed) paint();
  });
  paint();
}

/* 6e. Comments pinned to the image */
function commentLab(root) {
  const { stage, bar, say, button, keepFocus, watch, cfg } = studioShell(root);
  const T = cfg.t, [W, H] = cfg.frame, MAX = cfg.limits.marks;
  const px = v => v / W * 100, py = v => v / H * 100;
  const REG = { x: px(cfg.region[0]), y: py(cfg.region[1]), w: px(cfg.region[2]), h: py(cfg.region[3]) };
  let marks = [];     // { id, x, y, box, text, open } in % of the page
  let draft = null;   // a marked place that has no comment yet
  let seq = 0, compact = false;

  const place = (n, b) => Object.assign(n.style, { left: b.x + '%', top: b.y + '%', width: b.w + '%', height: b.h + '%' });
  const crop = ([x, y, w, h]) => ({ backgroundImage: `url("${cfg.parts}")`, backgroundSize: `${W / w * 100}% ${H / h * 100}%`, backgroundPosition: `${x / (W - w) * 100}% ${y / (H - h) * 100}%` });
  stage.classList.add('cz');
  const sheet = el('div', 'cz__in');
  sheet.style.backgroundImage = `url("${cfg.base}")`;
  const area = el('div', 'cz__area');
  area.setAttribute('role', 'group');
  area.setAttribute('aria-label', T.area);
  place(area, REG);
  const layer = el('div', 'cz__layer');
  sheet.append(area, layer);
  stage.append(sheet);

  const at = e => { const r = sheet.getBoundingClientRect(); return { x: (e.clientX - r.left) / r.width * 100, y: (e.clientY - r.top) / r.height * 100 }; };
  const onImage = p => ({ x: Math.min(Math.max(p.x, REG.x), REG.x + REG.w), y: Math.min(Math.max(p.y, REG.y), REG.y + REG.h) });   // the boundary: the image
  const full = () => { if (marks.length < MAX) return false; say(fillIn(T.said_max, { max: MAX })); return true; };

  dragOn(area, (e, cx, cy) => {
    if (e.pointerType === 'touch' || full()) return null;   // a finger scrolls the page; a tap leaves a point instead
    const from = onImage(at({ clientX: cx, clientY: cy }));
    draft = null;
    paint();
    const sel = el('div', 'cz-sel');
    layer.append(sel);
    const boxTo = ev => { const p = onImage(at(ev)); return { x: Math.min(p.x, from.x), y: Math.min(p.y, from.y), w: Math.abs(p.x - from.x), h: Math.abs(p.y - from.y) }; };
    return { move(ev) { place(sel, boxTo(ev)); }, end(ev, cancelled) { sel.remove(); if (!cancelled) compose(boxTo(ev)); } };
  });
  area.addEventListener('click', e => { if (justDragged || full()) return; const p = onImage(at(e)); compose({ x: p.x, y: p.y, w: 0, h: 0 }); });

  function compose(box) {
    const point = box.w < 0.4 && box.h < 0.4;
    const pin = onImage({ x: box.x + box.w + (point ? 0 : px(cfg.gap[0])), y: box.y + box.h + (point ? 0 : py(cfg.gap[1])) });
    draft = { box: point ? null : box, x: pin.x, y: pin.y };
    marks.forEach(m => { m.open = false; });
    paint();
    say(T.said_draft);
    (compact ? bar : layer).querySelector('textarea')?.focus({ preventScroll: !compact });
  }
  function send(text) {
    text = text.trim();
    if (!text) { say(T.said_empty); return false; }
    const m = { id: ++seq, x: draft.x, y: draft.y, box: draft.box, text, open: true };
    marks.push(m);
    draft = null;
    paint();
    say(T.said_sent);
    layer.querySelector(`[data-key="pin:${m.id}"]`)?.focus({ preventScroll: true });
    return true;
  }
  function cancel() { draft = null; paint(); say(T.said_cancel); }

  function dialog() {
    const [dx, dy, dw, dh] = cfg.dialog;
    const d = { w: px(dw), h: py(dh) };
    d.x = Math.max(0.5, Math.min(draft.x + px(7), 99.5 - d.w));
    d.y = Math.max(0.5, Math.min(draft.y - py(5), 99.5 - d.h));
    const form = el('form', 'cz-reply');
    place(form, d);
    Object.assign(form.style, crop(cfg.dialog));   // the reply box is the recording's own, cut out of the frame
    const part = (tag, [x, y, w, h]) => {
      const n = document.createElement(tag);
      Object.assign(n.style, { left: (x - dx) / dw * 100 + '%', top: (y - dy) / dh * 100 + '%', width: w / dw * 100 + '%', height: h / dh * 100 + '%' });
      form.append(n);
      return n;
    };
    const field = part('textarea', cfg.field);
    field.placeholder = cfg.placeholder; field.maxLength = cfg.limits.chars; field.setAttribute('aria-label', T.field);
    const no = part('button', cfg.cancel);
    no.type = 'button'; no.setAttribute('aria-label', T.cancel);
    no.addEventListener('click', cancel);
    const yes = part('button', cfg.send);
    yes.type = 'submit'; yes.setAttribute('aria-label', T.send);
    field.addEventListener('keydown', e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); form.requestSubmit(); } if (e.key === 'Escape') cancel(); });
    form.addEventListener('submit', e => { e.preventDefault(); if (!send(field.value)) field.focus(); });
    return form;
  }
  function bubble(m) {
    const b = el('div', 'cz-bubble');
    const face = el('i');
    Object.assign(face.style, crop(cfg.avatar));
    b.append(face, el('b', '', cfg.who), el('span', '', m.text));
    // to the right of the dot, as in the recording; on the left when there is no room on the image
    if (m.x + px(16) + 26 <= REG.x + REG.w) b.style.left = m.x + px(16) + '%'; else b.style.right = 100 - m.x + px(16) + '%';
    b.style.top = Math.max(m.y - py(61), REG.y + 0.5) + '%';
    return b;
  }
  function paint() {
    const kids = [];
    const sel = box => { const s = el('div', 'cz-sel'); place(s, box); kids.push(s); };
    marks.forEach((m, n) => {
      if (m.open && m.box) sel(m.box);
      const pin = el('button', 'cz-pin');
      pin.type = 'button';
      pin.dataset.key = 'pin:' + m.id;
      pin.style.left = m.x + '%'; pin.style.top = m.y + '%';
      pin.setAttribute('aria-label', fillIn(T.pin, { n: n + 1, text: m.text }));
      pin.setAttribute('aria-expanded', String(m.open));
      pin.addEventListener('click', () => { if (justDragged) return; const was = m.open; marks.forEach(o => { o.open = false; }); m.open = !was; draw(); });
      dragOn(pin, (e, cx, cy) => {
        const p0 = at({ clientX: cx, clientY: cy }), m0 = { x: m.x, y: m.y, box: m.box && { ...m.box } };
        // the dot and the area it belongs to move together, and both stay on the image
        const lo = { x: REG.x - Math.min(m0.x, m0.box ? m0.box.x : m0.x), y: REG.y - Math.min(m0.y, m0.box ? m0.box.y : m0.y) };
        const hi = { x: REG.x + REG.w - Math.max(m0.x, m0.box ? m0.box.x + m0.box.w : m0.x), y: REG.y + REG.h - Math.max(m0.y, m0.box ? m0.box.y + m0.box.h : m0.y) };
        return {
          move(ev) {
            const p = at(ev), dx = Math.min(Math.max(p.x - p0.x, lo.x), hi.x), dy = Math.min(Math.max(p.y - p0.y, lo.y), hi.y);
            m.x = m0.x + dx; m.y = m0.y + dy;
            if (m.box) { m.box.x = m0.box.x + dx; m.box.y = m0.box.y + dy; }
            paint();
          },
          end() { say(T.said_moved); },
        };
      });
      kids.push(pin);
      if (m.open) kids.push(bubble(m));
    });
    if (draft) {
      if (draft.box) sel(draft.box);
      const pin = el('span', 'cz-pin cz-pin--draft');
      pin.style.left = draft.x + '%'; pin.style.top = draft.y + '%';
      kids.push(pin);
      if (!compact) kids.push(dialog());
    }
    layer.replaceChildren(...kids);
    controls();
  }
  const draw = () => keepFocus(paint);
  function controls() {
    const kids = [];
    if (draft && compact) {   // too small to type inside the picture: the reply is written here
      const form = el('form', 'studio__form');
      const field = el('textarea');
      field.rows = 2; field.maxLength = cfg.limits.chars; field.placeholder = cfg.placeholder; field.setAttribute('aria-label', T.field);
      const yes = el('button', 'studio__btn', T.bar_send);
      yes.type = 'submit';
      form.append(el('span', 'studio__what', T.bar_write), field, yes, button(T.bar_cancel, cancel, { cls: 'studio__btn--quiet' }));
      form.addEventListener('submit', e => { e.preventDefault(); if (!send(field.value)) field.focus(); });
      kids.push(form);
    } else {
      kids.push(el('span', marks.length ? 'studio__what' : 'studio__hint', marks.length ? fillIn(T.bar_count, { n: marks.length, max: MAX }) : T.bar_idle));
      marks.forEach(m => {
        const chip = el('span', 'studio__chip');
        const show = button(m.text, () => { marks.forEach(o => { o.open = o === m; }); draw(); }, { key: 'chip:' + m.id, pressed: m.open });
        const del = button('✕', () => { marks = marks.filter(o => o !== m); draw(); say(T.said_deleted); }, { key: 'del:' + m.id, label: T.bar_delete, cls: 'studio__btn--quiet' });
        chip.append(show, del);
        kids.push(chip);
      });
      kids.push(button('＋ ' + T.bar_add, () => { if (!full()) compose({ x: REG.x + REG.w / 2, y: REG.y + REG.h / 2, w: 0, h: 0 }); }, { key: 'add' }));
      if (marks.length) kids.push(button(T.bar_clear, () => { marks = []; draft = null; draw(); say(T.said_cleared); }, { key: 'clear', cls: 'studio__btn--quiet' }));
    }
    bar.replaceChildren(...kids);
  }
  root.querySelector('[data-action="reset"]').addEventListener('click', () => { marks = []; draft = null; draw(); say(T.said_cleared); });
  watch((w, narrow) => {
    const changed = narrow !== compact;
    compact = narrow;
    root.toggleAttribute('data-compact', compact);
    const [x, y, vw, vh] = cfg.view;
    sheet.style.width = compact ? W / vw * 100 + '%' : '';
    sheet.style.transform = compact ? `translate(${-x / W * 100}%, ${-y / H * 100}%)` : '';
    stage.style.aspectRatio = compact ? `${vw} / ${vh}` : '';
    stage.style.setProperty('--u', sheet.getBoundingClientRect().width / W + 'px');
    if (changed) paint();
  });
  paint();
}

/* 6e. Campaign drafting assistant (PlayBook 04; section 11 until 2026-11-24). Create a campaign, pick a goal in its one-sentence bar,
   read what the assistant fills in, accept / edit (quantities only) / remove each mission and recipe, see it checked again,
   and double-click a recipe to open it in the recipe editor (.rz). Nothing is sent anywhere.
   2026-11-25 (交接单 ⑪, card 20261125-002 v3 sent back): the pages inside the Studio window follow Studio's own Campaign pages
   (02-playbook/portfolio/figures/参考-本人贴图/): the empty state → Create → the campaign page ("Campaign/新账号", three panels
   Missions / Item Rewards / Crafting Recipes) → the campaign list (Future Campaigns). */
function drafterLab(root) {
  const cfg = JSON.parse(root.dataset.config), T = cfg.t, D = draftRules, LIM = cfg.limits;
  const goals = root.querySelector('[data-goals]'), view = root.querySelector('[data-draft]');
  const status = root.querySelector('[data-status]'), tools = root.querySelector('[data-tools]');
  const say = text => { status.textContent = text; };
  const num = n => T.nums[n - 1] || String(n);
  // made: a campaign exists (Create was clicked). pick: the goal picked in its one-sentence bar (-1: none yet, the panels are empty)
  let made = false, pick = -1, st = null, editing = new Set(), opened = {};   // opened: per honeycomb, the circle whose card is open (⑬)
  const draft = () => cfg.drafts[pick];
  const itemName = id => (draft().items.find(i => i.id === id) || { name: id }).name;
  const taskName = id => fillIn(T.task, { n: id });
  const recipeName = r => fillIn(T.recipe, { n: num(r.id) }) + ' · ' + r.name;
  const qty = (id, n) => fillIn(T.qty, { name: itemName(id), n });
  // the item's picture: decorative (its name is always next to it), lazy, and only ever for the draft on screen
  const itemArt = (id, cls) => {
    const im = el('img', 'dz-art' + (cls ? ' ' + cls : ''));
    im.alt = '';
    im.setAttribute('aria-hidden', 'true');
    im.loading = 'lazy';
    im.decoding = 'async';
    im.width = im.height = 192;
    im.src = fillIn(cfg.item_src, { draft: draft().id, item: id });
    return im;
  };
  // fixed line icons drawn for this window (no data in them); the panels reuse the sidebar's icons from prototypes.py
  const ICON = {
    pencil: '<path d="M14.5 5.5l4 4L9 19H5v-4z"/><path d="M12.5 7.5l4 4"/>',
    trash: '<path d="M5 7h14M10 7V4.5h4V7M7 7l1 13h8l1-13M10.5 11v5M13.5 11v5"/>',
    save: '<path d="M12 4v11M7.5 10.5 12 15l4.5-4.5M5 19.5h14"/>',
    expand: '<path d="M14 5h5v5M10 19H5v-5M19 5l-5.5 5.5M5 19l5.5-5.5"/>',
    cal: '<rect x="4" y="5.5" width="16" height="14" rx="1.5"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/>',
    spark: '<path d="M11 3.5l1.7 5 5 1.7-5 1.7-1.7 5-1.7-5-5-1.7 5-1.7z"/><path d="M18.5 15l.8 1.9 1.9.8-1.9.8-.8 1.9-.8-1.9-1.9-.8 1.9-.8z"/>',
    up: '<path d="m7 14 5-5 5 5"/>',
    ...cfg.icons,
  };
  const ico = (name, cls) => {
    const s = el('span', 'dz-ico' + (cls ? ' ' + cls : ''));
    s.setAttribute('aria-hidden', 'true');
    s.innerHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${ICON[name]}</svg>`;
    return s;
  };

  // a button in the portfolio's own style; a blocked one says why instead of going dead
  const btn = (text, fn, o = {}) => {
    const b = el('button', 'studio__btn' + (o.cls ? ' ' + o.cls : ''), text);
    b.type = 'button';
    if (o.key) b.dataset.key = o.key;
    if (o.label) b.setAttribute('aria-label', o.label);
    if (o.pressed != null) b.setAttribute('aria-pressed', String(o.pressed));
    if (o.expanded != null) b.setAttribute('aria-expanded', String(o.expanded));
    if (o.off) b.setAttribute('aria-disabled', 'true');
    b.addEventListener('click', () => (o.off ? say(o.off) : fn()));
    return b;
  };
  const findings = () => D.check(draft(), st, LIM);
  const summary = () => {
    if (!D.changed(draft(), st)) return '';
    const n = findings().length;
    return T.gap + (n ? fillIn(T.sum_some, { n }) : T.sum_none);
  };

  /* 1. the one-sentence bar, laid out like Figma's data card (⑬): the three goals are tabs at its top left (where Studio has
     Impressions / Money), the black button at its top right drafts (where Studio has View in dashboard), and the grey box under
     them holds the sentence. A tab puts its sentence into the box; Draft fills the three panels with that goal's draft. */
  let sel = -1;   // the goal whose tab is lit (its sentence is in the box); pick is the goal the panels were drafted for
  let drafted = false;   // ⑭: Draft breathes (like Create) until it has been clicked into a draft once
  const tabName = i => (cfg.tabs || {})[cfg.drafts[i].id] || cfg.drafts[i].creator;
  const field = el('textarea', 'dz-field');
  field.rows = 2;
  field.readOnly = false;   // it can be typed in; a sentence of one's own drafts the closest of the three sample drafts (⑭)
  field.placeholder = T.goal_ph;
  field.setAttribute('aria-label', T.goal_ph);
  const lit = () => goals.querySelectorAll('.dz-goal').forEach((b, i) => b.setAttribute('aria-pressed', String(i === sel)));
  cfg.drafts.forEach((d, i) => {
    // ⑭: 「露米 · 万圣节直播」, so it reads as a goal; on a narrow window the name and the goal sit on two lines
    const b = el('button', 'dz-goal'), [who, ...what] = tabName(i).split(' · ');
    b.append(el('span', 'dz-goal__who', who));
    if (what.length) b.append(el('span', 'dz-goal__sep', ' · '), el('span', 'dz-goal__what', what.join(' · ')));
    b.setAttribute('aria-label', tabName(i));
    b.type = 'button';
    b.dataset.key = 'goal:' + i;
    b.title = d.persona;
    b.addEventListener('click', () => {
      sel = i;
      field.value = d.goal;   // the sentence goes into the box; Draft fills in the three panels under it
      lit();
      say(i === pick ? T.said_same : fillIn(T.said_goal, { name: d.creator }));
    });
    goals.append(b);
  });
  field.addEventListener('input', () => { sel = cfg.drafts.findIndex(d => d.goal === field.value.trim()); lit(); });
  field.addEventListener('keydown', e => { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); draftIt(); } });
  function draftIt() {   // what clicking a goal card did before ⑬
    const text = field.value.trim();
    if (!text) { say(T.need_goal); return; }
    let typed = '';
    if (sel < 0) {   // ⑭: a sentence of their own still drafts: the closest of the three (the first when nothing matches), said plainly
      const near = D.closest(text, cfg.drafts, cfg.match || {});
      sel = Math.max(near, 0);
      lit();   // that tab lights up; the box keeps their sentence
      typed = fillIn(near < 0 ? T.typed_none : T.typed_closest, { name: tabName(sel) });
    }
    drafted = true;
    drafting.removeAttribute('data-hint');
    if (sel === pick) { say(typed || T.said_same); return; }
    const d = cfg.drafts[sel], first = pick < 0;
    pick = sel; st = D.fresh(d); editing = new Set(); opened = {};
    draw();
    say(typed || (first ? T.said_filled : fillIn(T.said_pick, { name: fillIn(T.draft, { n: num(pick + 1) }) + ' · ' + d.campaign.name })));
  }
  const drafting = el('button', 'dz-draft', T.draft_go);
  drafting.type = 'button';
  drafting.dataset.key = 'draft:go';
  drafting.addEventListener('click', draftIt);
  const restoreAll = el('button', 'tool-btn', '↺ ' + T.restore_all);
  restoreAll.type = 'button';
  restoreAll.addEventListener('click', () => {
    Object.values(st.tasks).concat(Object.values(st.recipes)).forEach(s => { s.removed = false; });
    draw();
    say(T.said_restore_all + summary());
  });
  tools.append(restoreAll);

  /* 3. accept / edit / remove */
  const partOf = (kind, id) => (kind === 'task' ? st.tasks : st.recipes)[id];
  const nameOf = (kind, id) => (kind === 'task' ? taskName(id) : recipeName(draft().recipes.find(r => r.id === id)));
  function accept(kind, id) {
    const s = partOf(kind, id);
    s.accepted = !s.accepted;
    draw();
    say(fillIn(s.accepted ? T.said_accept : T.said_unaccept, { name: nameOf(kind, id) }));
  }
  function toggleEdit(kind, id) {
    const k = kind + ':' + id;
    if (editing.has(k)) editing.delete(k); else editing.add(k);
    draw();
  }
  function remove(kind, id) {
    const s = partOf(kind, id);
    s.removed = !s.removed;
    if (s.removed) { s.accepted = false; editing.delete(kind + ':' + id); }
    draw();
    say(fillIn(s.removed ? T.said_removed : T.said_restored, { name: nameOf(kind, id) }) + summary());
  }
  function setQty(kind, id, item, n) {
    if (!D.setQty(draft(), st, kind, id, item, n)) { say(n < D.MIN ? T.at_min : T.at_max); return; }
    draw();
    say(fillIn(T.said_qty, { name: nameOf(kind, id), item: itemName(item), n }) + summary());
  }
  /* 5. double-click a recipe: it opens in the recipe editor of section 03 (recipeLab), inside the same Studio window.
     What is changed there stays there: the draft, its check and its score are not touched. */
  const E = cfg.editor, page = root.querySelector('.sk__page'), sk = root.querySelector('.sk');
  const nav = [...root.querySelectorAll('.sk__item[data-nav]')], home = (nav.find(n => n.hasAttribute('data-on')) || {}).dataset?.nav;
  let ed = null, drawn = null;   // ed: { node, id, y, at } while the editor is open; drawn: the goal the panels were last drawn for
  const navTo = k => {   // the sidebar's lit item moves, and the caret with it (the + stays with Campaign)
    const on = nav.find(n => n.hasAttribute('data-on')), to = nav.find(n => n.dataset.nav === k);
    if (!on || !to || on === to) return;
    on.removeAttribute('data-on'); to.setAttribute('data-on', '');
    const caret = on.querySelector('.sk__caret');
    if (caret) to.prepend(caret);
  };
  function openEditor(id) {
    if (ed) return;
    const r = draft().recipes.find(x => x.id === id), name = nameOf('recipe', id);
    if (st.recipes[id].removed) { say(fillIn(T.open_gone, { name })); return; }
    const cur = D.asChanged(r, st), out = r.output.items;
    const conf = {
      ...E, kind: 'recipe', heading: r.name, lib_tag: '#' + draft().campaign.name, odds: true,
      items: draft().items.map((it, n) => ({ id: it.id, name: it.name, out: it.name, pct: E.default_pct, lib: E.lib_at[n], art: fillIn(cfg.item_src, { draft: draft().id, item: it.id }) })),
      start: {
        require: cur.require.map(m => m.item), optional: cur.optional.map(m => m.item),
        groups: r.output.choose_one ? [{ choose: out.length > 1, items: out.map(o => [o.item, o.pct]) }] : out.map(o => ({ items: [[o.item, o.pct]] })),
      },
      qty: Object.fromEntries(cur.require.concat(cur.optional).map(m => [m.item, m.qty])),
    };
    // the same parts studioShell looks for in section 03's markup
    const node = el('div', 'proto dz-ed');
    node.dataset.config = JSON.stringify(conf);
    node.dataset.component = 'Recipe editor';
    const back = btn('← ' + T.back, closeEditor, { key: 'editor:back', cls: 'dz-ed__back' });
    const studio = el('div', 'studio'), stage = el('div', 'studio__stage'), read = el('p', 'studio__read');
    stage.dataset.stage = '';
    stage.setAttribute('role', 'group');
    stage.setAttribute('aria-label', name);
    Object.entries(E.geo).forEach(([k, v]) => stage.style.setProperty('--' + k, v));
    read.dataset.read = '';
    read.hidden = true;
    const bar = el('div', 'studio__bar'), controls = el('div', 'studio__controls'), status = el('p', 'studio__status');
    controls.dataset.bar = '';
    status.dataset.status = '';
    status.setAttribute('role', 'status');
    bar.append(controls, status);
    // no "Enlarge" here: the Studio window around it is a size container, which would hold a fixed overlay inside it
    const tools = el('div', 'proto__tools'), reset = el('button', 'tool-btn', '↺ ' + E.t.reset);
    tools.dataset.tools = '';
    reset.type = 'button';
    reset.dataset.action = 'reset';
    tools.append(reset);
    studio.append(stage, read, bar, tools);
    node.append(back, studio);
    // ⑫: on wide screens the window's content area and each panel scroll on their own; remember them for the way back
    ed = { node, id, y: window.scrollY, at: [page, ...view.querySelectorAll('.dz-panel__body')].map(b => [b, b.scrollTop]) };
    camp.hidden = true;
    root.setAttribute('data-editing', '');
    page.append(node);
    navTo('recipes');
    side();
    recipeLab(node);
    status.textContent = fillIn(T.said_open, { name });
    if (sk.getBoundingClientRect().top < 0) sk.scrollIntoView({ block: 'start', behavior: 'instant' });
    back.focus({ preventScroll: true });
  }
  function closeEditor() {
    if (!ed) return;
    const { node, id, y, at } = ed;
    node.remove();
    ed = null;
    camp.hidden = false;
    at.forEach(([b, top]) => { b.scrollTop = top; });
    root.removeAttribute('data-editing');
    navTo(home);
    side();
    window.scrollTo({ top: y, behavior: 'instant' });   // back where the visitor was: at this recipe (the page scrolls smoothly otherwise)
    const row = view.querySelector(`[data-key="recipe:${id}:open"]`);
    if (row) {
      row.focus({ preventScroll: true });
      const b = row.getBoundingClientRect();
      if (b.top < 0 || b.bottom > innerHeight) row.scrollIntoView({ block: 'center', behavior: 'instant' });
    }
    say(fillIn(T.said_back, { name: nameOf('recipe', id) }));
  }
  // a double-click with a mouse, two taps on a touch screen, Enter from the keyboard; never the row's own buttons
  let tap = { id: null, at: 0 }, touchy = false;
  const ownControl = e => e.target.closest('button, .dz-edit');
  function openable(li, id) {
    li.tabIndex = 0;
    li.dataset.key = `recipe:${id}:open`;
    li.setAttribute('aria-describedby', 'dz-open-hint');
    li.addEventListener('pointerdown', e => { touchy = e.pointerType === 'touch' || e.pointerType === 'pen'; });
    li.addEventListener('mousedown', e => { if (e.detail > 1 && !ownControl(e)) e.preventDefault(); });   // no text selection on a double-click
    li.addEventListener('dblclick', e => { if (!touchy && !ownControl(e)) openEditor(id); });
    li.addEventListener('click', e => {
      if (!touchy || ownControl(e)) return;
      if (tap.id === id && e.timeStamp - tap.at < 450) { tap = { id: null, at: 0 }; openEditor(id); } else tap = { id, at: e.timeStamp };
    });
    li.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target === li) { e.preventDefault(); openEditor(id); } });
  }
  function actions(kind, id, extra = []) {
    const s = partOf(kind, id), k = kind + ':' + id, name = nameOf(kind, id);
    const lbl = act => fillIn(T.act, { act, name });
    const box = el('div', 'dz-acts');
    if (!s.removed) {
      box.append(btn(s.accepted ? '✓ ' + T.accepted : T.accept, () => accept(kind, id), { key: k + ':accept', pressed: s.accepted, label: lbl(T.accept) }),
                 btn(editing.has(k) ? T.edit_done : T.edit, () => toggleEdit(kind, id), { key: k + ':edit', expanded: editing.has(k), label: lbl(T.edit) }), ...extra);
    }
    box.append(btn(s.removed ? T.restore : T.remove, () => remove(kind, id), { key: k + ':remove', cls: 'studio__btn--quiet', label: lbl(s.removed ? T.restore : T.remove) }));
    return box;
  }
  function editor(kind, id, rows) {
    const box = el('div', 'dz-edit');
    box.append(el('span', 'studio__hint', T.edit_hint));
    rows.forEach(([item, n]) => {
      const sp = el('span', 'studio__stepper'), key = `${kind}:${id}:${item}`;
      sp.append(el('span', 'studio__lbl', itemName(item)),
                btn('−', () => setQty(kind, id, item, n - 1), { key: key + ':less', label: fillIn(T.less, { name: itemName(item) }), off: n <= D.MIN ? T.at_min : '' }),
                el('b', '', '× ' + n),
                btn('+', () => setQty(kind, id, item, n + 1), { key: key + ':more', label: fillIn(T.more, { name: itemName(item) }), off: n >= D.MAX ? T.at_max : '' }));
      box.append(sp);
    });
    return box;
  }

  /* 2. the campaign page, as in Studio's "Campaign/新账号": a head card (name, date, days left; the one-sentence bar where Studio
     has Impressions / Money), a cover, then three panels. Empty panels are Studio's dashed frames with "+ Create"
     (illustration only: they say so); once a goal is picked the assistant's missions, items and recipes are in them. */
  const block = (title, cls) => { const b = el('section', 'dz-block' + (cls ? ' ' + cls : '')); b.append(el('h4', 'label dz-block__title', title)); return b; };
  const mark = (li, s) => { li.toggleAttribute('data-removed', s.removed); li.toggleAttribute('data-accepted', s.accepted && !s.removed); };
  function panel(kind, heading, icon, counts) {
    const p = el('section', 'dz-panel dz-panel--' + kind), h = el('div', 'dz-panel__head'), h4 = el('h4', 'dz-panel__h');
    h4.append(ico(icon), el('span', '', heading));
    const t = el('span', 'dz-panel__tools');
    t.append(ico('save'), ico('expand'));
    const tabs = el('p', 'dz-tabs');
    tabs.setAttribute('aria-hidden', 'true');
    // ⑬: once drafted, each tab carries its count in a round block (Figma: the lit one blue with white digits, the other white)
    [[T.tab_all, 'dz-tab dz-tab--on'], [T.tab_on, 'dz-tab']].forEach(([text, cls], n) => {
      const s = el('span', cls, text);
      if (counts) s.append(el('b', 'dz-count', String(counts[n])));
      tabs.append(s);
    });
    h.append(h4, t);
    // ⑫: what goes in the panel sits in its own box, which scrolls inside a panel of fixed size on wide screens
    p.append(h, tabs, el('div', 'dz-panel__body'));
    return p;
  }
  /* ⑬: the empty panels' pictures, redrawn after the original's three (a mission card, a cluster of items, a recipe graph) out of
     the drafter's own 17 item pictures; decoration only. Places are the original's pixels inside the 254-high dashed frame. */
  const pic = (look, item) => fillIn(cfg.item_src, { draft: look, item });
  const disc = (src, x, y, d) => `<span class="dz-disc" style="--x:${x};--y:${y};--d:${d}"><img src="${src}" alt="" loading="lazy" decoding="async" width="96" height="96"></span>`;
  const ART = {
    missions: () => {
      const dots = cls => `<span class="${cls}">${'<i></i>'.repeat(5)}</span>`;
      return '<div class="dz-im__back"><b>Lofi Girl’s First Mission</b>' + dots('dz-im__dots') + '</div>'
        + `<div class="dz-im__card"><b>Lofi Girl’s First Mission</b><span class="dz-im__thumb"><img src="${pic('newsong', 'headphones')}" alt="" loading="lazy" decoding="async" width="96" height="96"></span>`
        + '<span class="dz-im__stat"><small>Time</small><b>20H</b></span><span class="dz-im__stat dz-im__stat--2"><small>Participants</small><b>200</b></span>'
        + '<small class="dz-im__rel">Related Platforms</small>' + dots('dz-im__dots dz-im__dots--on') + '</div>';
    },
    items: () => {   // three rows around the middle, the middle one bigger and wider: 6 × 30, 7 × 36, 6 × 30
      const rows = [[64, 30, [['halloween', 'candy'], ['move', 'key'], ['newsong', 'headphones'], ['move', 'plate'], ['halloween', 'sticker'], ['newsong', 'note']]],
        [103, 36, [['move', 'box'], ['halloween', 'jack'], ['newsong', 'record'], ['move', 'sticker'], ['halloween', 'hat'], ['newsong', 'card'], ['move', 'badge']]],
        [142, 30, [['newsong', 'gold'], ['halloween', 'badge'], ['move', 'stub'], ['newsong', 'signed'], ['halloween', 'candy'], ['move', 'key']]]];
      return rows.map(([y, d, list]) => list.map(([look, item], n) => disc(pic(look, item), 153 + (n - (list.length - 1) / 2) * (d === 36 ? 33 : 32), y, d)).join('')).join('');
    },
    recipes: () => {   // six items around one, joined by arcs with arrowheads: red ones go into it, blue ones come out of it or go elsewhere
      const nodes = [['halloween', 'jack', 65, 60], ['halloween', 'sticker', 147, 38], ['move', 'key', 237, 63], ['newsong', 'headphones', 66, 133],
        ['move', 'box', 139, 156], ['newsong', 'note', 239, 138]].map(([look, item, x, y]) => disc(pic(look, item), x, y, 40)).join('');
      const blue = '#6E8EF5', red = '#F95757';
      const arc = (d, c) => { const k = c === red ? 'r' : 'b'; return `<path d="${d}" stroke="${c}" marker-start="url(#dz-ir-o${k})" marker-end="url(#dz-ir-a${k})"/>`; };
      const mk = (k, c) => `<marker id="dz-ir-a${k}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 8 4 0 8z" fill="${c}"/></marker>`
        + `<marker id="dz-ir-o${k}" viewBox="0 0 8 8" refX="4" refY="4" markerWidth="5" markerHeight="5"><circle cx="4" cy="4" r="2.6" fill="#fff" stroke="${c}" stroke-width="1.4"/></marker>`;
      return '<svg class="dz-ir__lines" viewBox="0 0 307 200" fill="none" stroke-width="1.3">' + `<defs>${mk('b', blue)}${mk('r', red)}</defs>`
        + arc('M84 68Q110 98 136 101', blue) + arc('M177 98Q194 70 170 50', blue) + arc('M56 81Q44 98 58 113', blue)
        + arc('M154 123Q152 133 146 137', blue) + arc('M178 107Q203 112 221 127', blue)
        + arc('M145 58Q139 72 149 85', red) + arc('M217 61Q181 62 162 85', red) + '</svg>'
        + nodes + disc(pic('newsong', 'record'), 157, 103, 38);
    },
  };
  function startHere(p, kind, heading, text) {
    const f = el('div', 'dz-start dz-start--' + kind), art = el('div', 'dz-start__art dz-start__art--' + kind);
    art.setAttribute('aria-hidden', 'true');
    art.innerHTML = ART[kind]();
    const c = createBtn('start:' + kind, () => say(T.blank_only), 'dz-create--sm');
    c.setAttribute('aria-disabled', 'true');
    c.setAttribute('aria-label', fillIn(T.act, { act: T.create, name: heading }));
    f.append(art, c, el('p', 'dz-start__t', text));
    p.append(f);
  }
  // a "+ Create" that is only there to look like Studio: it says so instead of going dead
  const addOnly = (key, cls, name) => {
    const c = createBtn(key, () => say(T.blank_only), cls);
    c.setAttribute('aria-disabled', 'true');
    c.setAttribute('aria-label', fillIn(T.act, { act: T.create, name }));
    return c;
  };
  // the mission's platform as a round icon, as Studio's cards have them
  const PLAT = {
    youtube: '<circle cx="12" cy="12" r="12" fill="#FF0000"/><path d="M10 8.3v7.4l6.2-3.7z" fill="#fff"/>',
    x: '<circle cx="12" cy="12" r="12" fill="#000"/><path d="M8.2 7.5h2.4l5.2 9h-2.4zM15.6 7.5l-7 9" stroke="#fff" stroke-width="1.3" fill="#fff" stroke-linejoin="round"/>',
    twitch: '<circle cx="12" cy="12" r="12" fill="#9146FF"/><path d="M8 7h8.5v5.6l-2.6 2.6h-2.1L10 17v-1.8H8z" fill="#fff"/><path d="M11.4 9.6v2.6M14 9.6v2.6" stroke="#9146FF" stroke-width="1.1"/>',
  };
  const platIcon = name => {
    const s = el('span', 'dz-plat-ico');
    s.setAttribute('role', 'img');
    s.setAttribute('aria-label', name);
    s.title = name;
    s.innerHTML = `<svg viewBox="0 0 24 24">${PLAT[name.toLowerCase()] || '<circle cx="12" cy="12" r="12" fill="#808080"/>'}</svg>`;
    return s;
  };
  /* ⑬ Missions, as in Figma (有数据 / more): a full-width dashed "+ Create", then one card per mission: its title; the reward item's
     picture on a yellow square; how often and how many; Related Platforms; accept / edit / remove on the card's bottom row */
  function missionList(p) {
    const ol = el('ol', 'dz-list dz-mcards');
    draft().tasks.forEach(t => {
      const s = st.tasks[t.id], li = el('li', 'dz-li dz-mis');
      mark(li, s);
      const head = el('div', 'dz-mis__head'), mid = el('div', 'dz-mis__mid'), thumb = el('span', 'dz-mis__thumb'), stats = el('div', 'dz-mis__stats');
      head.append(el('p', 'dz-li__what', t.what), el('span', 'dz-li__id', taskName(t.id)));
      thumb.append(itemArt(t.reward.item));
      const stat = (label, value, more) => {
        const g = el('span', 'dz-mis__stat'), b = el('b', '', value);
        if (more) b.append(el('span', 'sr-only', more));
        g.append(el('small', '', label), b);
        return g;
      };
      stats.append(stat(T.freq, t.frequency.label), stat(T.reward, '×' + s.qty, ' ' + itemName(t.reward.item)));
      mid.append(thumb, stats);
      const foot = el('div', 'dz-mis__foot');
      foot.append(platIcon(t.platform), actions('task', t.id));
      li.append(head, mid, el('p', 'dz-mis__rel', T.platforms), foot);
      if (editing.has('task:' + t.id) && !s.removed) li.append(editor('task', t.id, [[t.reward.item, s.qty]]));
      ol.append(li);
    });
    p.append(addOnly('add:missions', 'dz-create--wide', T.p_missions), ol);
  }
  /* ⑬ Item Rewards and Crafting Recipes: a honeycomb as in Figma, rows of 6 and 5 (the 5 shifted half a cell), round pictures,
     the first cell a dashed "+ Create". A circle's name shows on hover and focus; clicking it (or Enter) opens its card under its row:
     an item's rarity and where it comes from, a recipe's give / get with accept / edit / remove. A recipe still opens in the editor
     on a double-click (two taps on a touch screen), on its circle or on its card. */
  function hive(kind, cells, name) {
    const box = el('div', 'dz-hive'), rows = [];
    [addOnly('add:' + kind, 'dz-cell dz-cell--add', name), ...cells].forEach(c => {
      let row = rows[rows.length - 1];
      if (!row || row.childElementCount === (rows.length % 2 ? 6 : 5)) {
        row = el('div', 'dz-hive__row');
        if (rows.length % 2) row.dataset.odd = '';
        rows.push(row);
        box.append(row);
      }
      row.append(c);
    });
    const open = cells.find(c => c.getAttribute('aria-expanded') === 'true');
    if (open) open.parentNode.after(hiveCard(kind, opened[kind]));
    return box;
  }
  function cell(kind, id, label, s) {
    const c = el('button', 'dz-cell');
    c.type = 'button';
    c.dataset.key = `cell:${kind}:${id}`;
    c.dataset.tip = label;
    const state = s ? (s.removed ? T.gone_tag : s.accepted ? T.accepted : '') : '';
    c.setAttribute('aria-label', label + (state ? T.sep + state : ''));
    c.setAttribute('aria-expanded', String(opened[kind] === id));
    c.setAttribute('aria-controls', 'dz-detail-' + kind);
    if (s) mark(c, s);
    c.addEventListener('click', e => {
      if (kind === 'recipes') {
        if (touchy) {
          if (tap.id === id && e.timeStamp - tap.at < 450) { tap = { id: null, at: 0 }; if (opened.recipes !== id) toggle(kind, id, c); openEditor(id); return; }   // like the mouse: the way back lands on this recipe's card
          tap = { id, at: e.timeStamp };
        } else if (e.detail > 1) return;   // the second click of a double-click: the card stays open and the editor opens (dblclick)
      }
      toggle(kind, id, c);
    });
    if (kind === 'recipes') {
      c.setAttribute('aria-describedby', 'dz-open-hint');
      c.addEventListener('pointerdown', e => { touchy = e.pointerType === 'touch' || e.pointerType === 'pen'; });
      c.addEventListener('mousedown', e => { if (e.detail > 1) e.preventDefault(); });
      c.addEventListener('dblclick', () => {
        if (touchy) return;
        if (opened.recipes !== id) toggle(kind, id, c);   // coming back from the editor lands on this recipe's card
        openEditor(id);
      });
    }
    return c;
  }
  function toggle(kind, id, c) {
    const box = c.closest('.dz-hive');
    box.querySelector('.dz-detail')?.remove();
    opened[kind] = opened[kind] === id ? null : id;
    box.querySelectorAll('.dz-cell[aria-expanded]').forEach(b => b.setAttribute('aria-expanded', String(b === c && opened[kind] === id)));
    if (opened[kind] == null) return;
    const k = hiveCard(kind, id), body = box.closest('.dz-panel__body');
    c.parentNode.after(k);
    if (body && body.scrollHeight > body.clientHeight) {   // wide screens: the card shows inside its panel, the page does not move
      const over = k.getBoundingClientRect().bottom - body.getBoundingClientRect().bottom;
      if (over > 0) body.scrollTop += over + 8;
    }
  }
  function hiveCard(kind, id) {
    const box = kind === 'items' ? itemCard(id) : recipeCard(id);
    box.id = 'dz-detail-' + kind;
    return box;
  }
  function itemCard(id) {
    const i = draft().items.find(x => x.id === id), li = el('div', 'dz-li dz-detail'), head = el('div', 'dz-rc dz-detail__head'), txt = el('span', 'dz-rc__name');
    txt.append(el('strong', '', i.name), el('span', 'dz-li__meta', (T[i.rarity] || i.rarity) + ' · ' + i.source));
    head.append(itemArt(id, 'dz-art--big'), txt);
    li.append(head);
    return li;
  }
  function recipeCard(id) {
    const r = draft().recipes.find(x => x.id === id), s = st.recipes[id], li = el('div', 'dz-li dz-recipe dz-detail');
    const head = el('div', 'dz-rc dz-detail__head'), nm = el('span', 'dz-rc__name');
    mark(li, s);
    nm.append(el('span', 'dz-li__id', fillIn(T.recipe, { n: num(r.id) })), el('strong', '', r.name));
    head.append(itemArt(r.output.items[0].item, 'dz-art--big'), nm);
    const outs = r.output.items;
    const give = r.require.map(m => qty(m.item, s.qty[m.item])).join(T.sep);
    const get = (r.output.choose_one ? fillIn(T.choose, { n: outs.length }) + T.colon : '') + outs.map(o => itemName(o.item) + (o.pct === 100 ? '' : ' ' + o.pct + '%')).join(T.sep);
    li.append(head, el('p', 'dz-li__what', fillIn(T.give_get, { give, get })));
    if (r.optional.length) li.append(el('p', 'dz-li__meta dz-li__opt', T.opt + T.colon + r.optional.map(m => qty(m.item, m.qty) + T.dash + m.effect).join(T.sep)));
    openable(li, r.id);
    li.append(actions('recipe', r.id));
    if (editing.has('recipe:' + r.id) && !s.removed) li.append(editor('recipe', r.id, r.require.map(m => [m.item, s.qty[m.item]])));
    return li;
  }
  function itemGrid(p) {
    const cells = draft().items.map(i => { const c = cell('items', i.id, i.name); c.append(itemArt(i.id)); return c; });
    p.append(hive('items', cells, T.p_items), el('p', 'meta dz-note', T.items_note));
  }
  function recipeList(p) {
    const hint = el('p', 'dz-hint', T.open_hint);
    hint.id = 'dz-open-hint';
    const cells = draft().recipes.map(r => {
      const c = cell('recipes', r.id, recipeName(r), st.recipes[r.id]);
      c.append(itemArt(r.output.items[0].item), ico('recipes', 'dz-cell__mark'));   // the corner mark: a recipe, not an item
      return c;
    });
    p.append(hive('recipes', cells, T.p_recipes), hint);
  }
  // the counts in the tabs: what is left / what is accepted for missions and recipes; all items / the items something still gives
  function counts() {
    const d = draft(), live = new Set();
    d.tasks.forEach(t => { if (!st.tasks[t.id].removed) live.add(t.reward.item); });
    d.recipes.forEach(r => { if (!st.recipes[r.id].removed) r.output.items.forEach(o => live.add(o.item)); });
    const left = (list, map) => list.filter(x => !map[x.id].removed).length;
    const on = (list, map) => list.filter(x => map[x.id].accepted && !map[x.id].removed).length;
    return { missions: [left(d.tasks, st.tasks), on(d.tasks, st.tasks)], items: [d.items.length, live.size], recipes: [left(d.recipes, st.recipes), on(d.recipes, st.recipes)] };
  }
  function selfCheck() {
    const b = block(T.h_self, 'dz-self'), ul = el('ul', 'dz-checks');
    draft().self_check.forEach(c => {
      const li = el('li', 'dz-check dz-check--' + c.kind);
      li.append(el('span', 'dz-check__k', (c.kind === 'ok' ? '✓ ' : c.kind === 'problem' ? '! ' : '') + c.label), el('span', 'dz-check__text', c.text));
      ul.append(li);
    });
    b.append(ul);
    return b;
  }
  function whyBlock() {
    const b = block(T.h_why), ul = el('ul', 'dz-why');
    draft().why.forEach(w => ul.append(el('li', '', w)));
    b.append(ul);
    return b;
  }
  /* 4. checked again, only once something has been changed or removed */
  function recheck() {
    const d = draft(), b = block(T.h_recheck, 'dz-recheck');
    if (!D.changed(d, st)) { b.hidden = true; return b; }
    const list = findings(), ul = el('ul', 'dz-findings');
    const rName = id => fillIn(T.recipe, { n: num(id) }) + ' · ' + d.recipes.find(r => r.id === id).name;
    const zone = { require: 'Require', optional: 'Optional', output: 'Output' };
    list.forEach(f => {
      let where = '', text = '';
      if (f.code === 'no_source') { where = rName(f.recipe); text = fillIn(T.re_no_source, { item: itemName(f.item) }); }
      else if (f.code === 'short') { where = rName(f.recipe); text = fillIn(T.re_short, { item: itemName(f.item), max: f.max, need: f.need }); }
      else if (f.code === 'contention') { where = f.recipes.map(rName).join(T.sep); text = fillIn(T.re_contention, { item: itemName(f.item) }); }
      else if (f.code === 'platform') text = fillIn(T.re_platform, { n: f.n, k: f.k });
      else if (f.code === 'no_tasks') text = T.re_no_tasks;
      else if (f.code === 'structure') {
        where = rName(f.recipe);
        const n = f.why === 'full' ? LIM[f.zone] : f.why === 'groups' ? LIM.groups : LIM.group;
        text = fillIn(T.re_structure, { why: fillIn(T['no_' + f.why] || T.no_nowhere, { name: itemName(f.item), zone: zone[f.zone] || '', n }) });
      }
      const li = el('li', 'dz-finding');
      li.append(el('span', 'dz-finding__rule', cfg.constraints[f.rule] || f.rule), el('span', 'dz-finding__text', (where ? where + T.colon : '') + text));
      ul.append(li);
    });
    if (!list.length) ul.append(el('li', 'dz-finding dz-finding--ok', T.re_none));
    b.append(ul);
    const gone = D.removedCount(d, st);
    if (gone) b.append(el('p', 'meta', fillIn(T.re_removed, { n: gone })));
    return b;
  }

  /* 6. the screens. Studio's "Campaign" with no campaign yet → Create (here, the + next to Campaign or the + in the narrow top bar)
     → the campaign page → Campaign in the sidebar (or ← Campaign) → the campaign list; its card goes back to the campaign page. */
  const news = [...root.querySelectorAll('[data-new]')], toCampaigns = root.querySelector('[data-list]');
  const sub = root.querySelector('[data-sub]'), who = root.querySelector('[data-who]');
  const screen = (cls, ...kids) => { const s = el('div', 'dz-screen ' + cls); s.append(...kids); return s; };
  function createBtn(key, fn, cls) {
    const b = el('button', 'dz-create' + (cls ? ' ' + cls : ''));
    b.type = 'button';
    b.dataset.key = key;
    b.append(ico('plus'), el('span', '', T.create));
    b.addEventListener('click', fn);
    return b;
  }
  // dates: the campaign starts tomorrow (the day after it is made), written the way Studio writes them
  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const nth = n => n + ((n % 100 - n % 10 === 10) ? 'th' : ({ 1: 'st', 2: 'nd', 3: 'rd' })[n % 10] || 'th');
  const day = new Date();
  day.setDate(day.getDate() + 1);
  const longDate = `${MONTHS[day.getMonth()]} ${nth(day.getDate())} ${day.getFullYear()}`, shortDate = `${MONTHS[day.getMonth()].slice(0, 3)} ${nth(day.getDate())}`;

  // the empty state: Studio's stacked campaign card, redrawn (fixed illustration text from the original, no data)
  const illo = el('div', 'dz-illo');
  illo.setAttribute('aria-hidden', 'true');
  illo.innerHTML = '<div class="dz-illo__back"><p><b>Christmas Special Campaign</b><i>6 days Left</i></p><span>Total Earnings</span></div>'
    + '<div class="dz-illo__pic"></div>'
    + '<div class="dz-illo__card"><p><b>Christmas Special Campaign</b><i>6 days Left</i></p><span>Total Earnings</span>'
    + '<p class="dz-illo__money"><b>$800.21</b><i>$60.21 TODAY</i></p><span>Daily Earnings</span>'
    + '<svg viewBox="0 0 240 46" preserveAspectRatio="none"><defs><linearGradient id="dz-illo-fill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F95757" stop-opacity=".55"/><stop offset="1" stop-color="#F95757" stop-opacity="0"/></linearGradient></defs>'
    + '<path d="M0 8C14 3 28 4 44 14S70 30 92 24 120 12 142 20 176 32 200 24 226 14 240 17V46H0z" fill="url(#dz-illo-fill)"/>'
    + '<path d="M0 8C14 3 28 4 44 14S70 30 92 24 120 12 142 20 176 32 200 24 226 14 240 17" fill="none" stroke="#F95757" stroke-width="1.6"/></svg>'
    + '<p class="dz-illo__axis"><span>Jan 1st</span><span>Today</span></p></div>';
  const emptyCreate = createBtn('create:empty', create);
  const empty = screen('dz-void', illo, el('h3', 'dz-void__h', T.empty_h), el('p', 'dz-void__p', T.empty_p), emptyCreate);

  // the campaign page
  const title = el('h3', 'dz-info__title'), left = el('span', 'dz-tag');
  const info = el('section', 'dz-info'), nameRow = el('div', 'dz-info__top'), named = el('div', 'dz-info__name'), acts = el('span', 'dz-info__tools');
  named.append(title, ico('pencil', 'dz-ico--sm'));
  acts.append(ico('trash'), ico('save'));
  nameRow.append(named, acts);
  const date = el('p', 'dz-info__date');
  date.append(ico('cal', 'dz-ico--sm'), el('span', '', longDate), left);
  const ask = el('div', 'dz-ask'), box = el('div', 'dz-ask__box');
  box.append(ico('spark', 'dz-ico--ai'), field);
  const askTop = el('div', 'dz-ask__top');   // ⑬: tabs on the left, Draft on the right, the sentence in the grey box under them
  askTop.append(goals, drafting);
  ask.append(askTop, box);
  info.append(nameRow, date, ask);
  const cover = el('div', 'dz-cover');
  cover.setAttribute('aria-hidden', 'true');
  const top = el('div', 'dz-top');
  top.append(info, cover);
  const back = el('button', 'dz-tolist', '← ' + T.to_list);
  back.type = 'button';
  back.dataset.key = 'camp:list';
  back.addEventListener('click', () => go('list'));
  const camp = screen('dz-camp', back, top, view);

  // the campaign list: Future Campaigns, one card (this campaign, a draft), + Create on the right
  const lcName = el('strong', 'dz-cc__name'), lcArt = el('span', 'dz-cc__art'), card = el('button', 'dz-cc');
  const lcHead = el('span', 'dz-cc__head'), lcText = el('span', 'dz-cc__text');
  lcHead.append(lcName, el('span', 'dz-tag dz-tag--blue', T.draft_tag));
  lcText.append(lcHead, el('span', 'dz-cc__when', fillIn(T.scheduled, { d: shortDate })));
  lcArt.setAttribute('aria-hidden', 'true');
  card.type = 'button';
  card.dataset.key = 'list:card';
  card.append(lcText, lcArt);
  card.addEventListener('click', () => go('camp'));
  const listHead = el('div', 'dz-list__head'), lh = el('h3', 'dz-list__h'), cards = el('div', 'dz-ccs');
  lh.append(el('span', '', T.future), ico('up', 'dz-ico--sm'));
  listHead.append(lh, createBtn('create:list', create));
  cards.append(card);
  const list = screen('dz-campaigns', listHead, cards);
  page.prepend(empty, camp, list);
  const screens = { empty, camp, list };

  function draw() {
    const key = root.contains(document.activeElement) ? document.activeElement.dataset.key : null;
    lit();
    const d = pick < 0 ? null : draft(), name = d ? d.campaign.name : T.untitled;
    title.textContent = lcName.textContent = sub.textContent = name;
    left.textContent = fillIn(T.left, { n: d ? d.campaign.days : 14 });
    who.textContent = d ? d.creator : T.creator;
    cover.dataset.look = lcArt.dataset.look = d ? d.id : '';
    const n = d ? counts() : {};
    const pm = panel('missions', T.p_missions, 'missions', n.missions), pi = panel('items', T.p_items, 'items', n.items), pr = panel('recipes', T.p_recipes, 'recipes', n.recipes);
    const [bm, bi, br] = [pm, pi, pr].map(p => p.lastChild);
    if (d) { missionList(bm); itemGrid(bi); recipeList(br); }
    else { startHere(bm, 'missions', T.p_missions, T.start_missions); startHere(bi, 'items', T.p_items, T.start_items); startHere(br, 'recipes', T.p_recipes, T.start_recipes); }
    // the panels are drawn again after every click: each keeps where it was scrolled to, unless another goal was picked
    const kept = drawn === pick ? [...view.querySelectorAll('.dz-panel__body')].map(b => b.scrollTop) : [];
    drawn = pick;
    const panels = el('div', 'dz-panels');
    panels.append(pm, pi, pr);
    if (d) {   // the assistant's own check and why it is set up this way: white cards under the panels, further down the same page
      const more = el('div', 'dz-more');
      more.append(selfCheck(), recheck(), whyBlock());
      view.replaceChildren(panels, more);
    } else view.replaceChildren(panels);
    [bm, bi, br].forEach((b, n) => { if (kept[n]) b.scrollTop = kept[n]; });
    restoreAll.hidden = !d || !D.removedCount(d, st);
    if (key) root.querySelector(`[data-key="${key}"]`)?.focus({ preventScroll: true });
  }
  function side() {   // the campaign under Campaign in the sidebar: there once made, red while its page is open
    sub.hidden = !made;
    const on = root.dataset.at === 'camp' && !ed;
    sub.toggleAttribute('data-on', on);
    if (on) sub.setAttribute('aria-current', 'page'); else sub.removeAttribute('aria-current');
  }
  function go(k, init) {
    if (ed) closeEditor();
    if (k !== 'empty' && !made) k = 'empty';
    Object.entries(screens).forEach(([n, s]) => { s.hidden = n !== k; });
    root.dataset.at = k;
    side();
    if (init) return;
    say('');
    page.scrollTop = 0;   // ⑫: another page of the window starts at its top
    if (sk.getBoundingClientRect().top < 0) sk.scrollIntoView({ block: 'start', behavior: 'instant' });
    const f = k === 'camp' ? goals.querySelector('.dz-goal[aria-pressed="true"]') || goals.querySelector('.dz-goal') : k === 'list' ? card : emptyCreate;
    f?.focus({ preventScroll: true });
  }
  function create() {   // a new campaign each time: Untitled, empty panels (this concept keeps one campaign)
    made = true;
    pick = -1; sel = 0; st = null; editing = new Set(); opened = {};
    field.value = cfg.drafts[0].goal;   // ⑭: the first goal is already picked (draw() lights its tab), so Draft alone shows a result
    if (!drafted) drafting.setAttribute('data-hint', '');   // and Draft breathes like Create did, until it is used once
    emptyCreate.removeAttribute('data-hint');   // found it: the hint has done its job
    draw();
    go('camp');
    say(T.said_camp);
  }
  news.forEach(b => b.addEventListener('click', create));
  toCampaigns.addEventListener('click', () => go('list'));
  sub.addEventListener('click', () => go('camp'));
  draw();
  go('empty', true);
  say(T.said_start);
  // + Create breathes two or three times once the window is on screen, then stops (CSS; off with reduced motion)
  const hint = () => { if (root.dataset.at === 'empty') emptyCreate.setAttribute('data-hint', ''); };
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); hint(); } }, { rootMargin: '0px 0px -30% 0px' });
    io.observe(sk);
  } else hint();
}

/* 6f. Campaign page (2026-11-27, card 20261127-006 option A)
   The Studio campaign page at its own 1440 × 810 size, scaled to the stage. Missions, items and recipes are three
   scroll boxes of their own (the push that reaches an end stays inside, the next one scrolls the page: site.js «Scroll
   hand-off», 2026-12-10; on phones they do not scroll inside); pointing at an item shows the source's hover card;
   clicking it opens the item page, and "‹ Christmas Event" comes back with every column where it was. */
const CP_EXCL = '<svg class="cp__excl" viewBox="0 0 24 24" fill="none" aria-hidden="true"><mask id="cp-m" fill="#fff"><path d="M14.5981 20.5C13.4434 22.5 10.5566 22.5 9.40192 20.5L2.47372 8.5C1.31902 6.5 2.7624 4 5.0718 4L18.9282 4C21.2376 4 22.681 6.5 21.5263 8.5L14.5981 20.5Z"/></mask><path d="M18.9282 4L5.0718 4C2.7624 4 1.31902 6.5 2.47372 8.5L9.40192 20.5C10.5566 22.5 13.4434 22.5 14.5981 20.5L21.5263 8.5C22.681 6.5 21.2376 4 18.9282 4Z" stroke-width="4" stroke="#F95757" mask="url(#cp-m)"/><path d="M13 7V9H11V7H13ZM11 17V10H13V17H11Z" fill-rule="evenodd" clip-rule="evenodd" fill="#F95757"/></svg>';
const CP_EMPTY = '<svg class="cp__empty" viewBox="0 0 24 24" aria-hidden="true"><path d="M5.5 13.5h3.2l1.3 2h4l1.3-2h3.2M5.5 13.5 7.4 9h9.2l1.9 4.5v4.5H5.5zM12 3.5v2.5M7 5l1.3 2M17 5l-1.3 2" fill="none" stroke="#555" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></svg>';

function campaignLab(root) {
  const { stage, say, watch, cfg } = studioShell(root);
  const T = cfg.t, [W, H] = cfg.frame, I = cfg.item;
  const px = n => n + 'px';
  const place = (n, [x, y, w, h]) => { n.style.left = px(x); n.style.top = px(y); if (w != null) n.style.width = px(w); if (h != null) n.style.height = px(h); return n; };
  const COLS = cfg.sheet_cols, ROWS = Math.ceil(cfg.sprite.length / COLS);
  const sprite = (n, slug) => {
    const k = cfg.sprite.indexOf(slug);
    Object.assign(n.style, { backgroundImage: `url("${cfg.icons}")`, backgroundSize: `${COLS * 100}% ${ROWS * 100}%`,
      backgroundPosition: `${(k % COLS) * 100 / (COLS - 1)}% ${Math.floor(k / COLS) * 100 / (ROWS - 1)}%` });
    return n;
  };
  const real = slug => cfg.warn[slug] || slug;   // the two warning cells of the recipe column are the cassette and the cat
  const img = (cls, src, box) => { const i = place(el('img', cls), box); i.src = src; i.alt = ''; i.draggable = false; return i; };

  stage.classList.add('cp-stage');
  const box = el('div', 'cp');
  box.setAttribute('role', 'group');
  box.setAttribute('aria-label', T.stage);

  /* the campaign page */
  const page = el('div', 'cp__view');
  page.dataset.view = 'campaign';
  page.append(img('cp__base', cfg.page, [0, 0, W, H]));
  const cols = Object.entries(cfg.cols).map(([key, c]) => {
    const col = place(el('div', 'cp__col'), c.box);
    col.dataset.col = key;
    col.setAttribute('role', 'region');
    col.setAttribute('aria-label', c.name);
    const inner = el('div', 'cp__in');
    inner.style.height = px(c.height);
    if (key === 'missions') {
      col.tabIndex = 0;   // nothing in it takes focus (mission cards are not clickable), so the column does: arrow keys scroll it
      inner.append(img('cp__part', cfg.mission_create, c.create));
      c.cards.forEach(([x, y]) => inner.append(img('cp__part', cfg.mission_card, [x, y, ...c.card])));
      const all = el('span', 'cp__all', c.all_text);
      all.style.top = px(c.all);
      inner.append(all);
    } else {
      let i = 0;
      cfg.rows.forEach((n, r) => {
        for (let k = 0; k < n; k++, i++) {
          const slug = c.cells[i];
          const at = [c.grid[0] + (r % 2 ? cfg.shift : 0) + k * cfg.pitch[0], c.grid[1] + r * cfg.pitch[1], cfg.cell, cfg.cell];
          let cell;
          if (!slug) {   // the dashed Create cell
            cell = sprite(el('span', 'cp__cell cp__cell--create'), 'create');
            cell.setAttribute('aria-hidden', 'true');
          } else {
            cell = sprite(el('button', 'cp__cell'), slug);
            cell.type = 'button';
            cell.dataset.item = slug;
            cell.dataset.key = key + ':' + i;
            cell.setAttribute('aria-label', cfg.names[real(slug)]);
          }
          inner.append(place(cell, at));
        }
      });
    }
    col.append(inner);
    page.append(col);
    return col;
  });

  /* the hover card: the small card the owner approved on card 20261127-008 (the source card, 582 wide, covered 49 items;
     card 20261127-007). Name, price and 24 h sales, and the sales line: the crane's three tiers, otherwise "No Sales Channels". */
  const card = el('div', 'cp__card');
  card.id = root.id + '-card';
  card.setAttribute('role', 'tooltip');
  card.hidden = true;
  function fill(slug) {
    const s = real(slug), d = cfg.card, sp = cfg.card_special[s] || {};
    const name = el('p', 'cp__ct');
    name.innerHTML = CP_EXCL;
    name.append(el('span', null, cfg.names[s]));
    const price = el('p', 'cp__price');
    price.append(el('b', null, sp.price || d.price), el('small', null, d.sold));
    const sales = el('div', 'cp__sales');
    if (sp.tiers) {
      sp.tiers.forEach(([, value, count]) => {
        const row = el('div', 'cp__tier'), bar = el('i');
        const [n, of] = count.split('/').map(Number);
        bar.style.setProperty('--p', (100 * n / of) + '%');
        row.append(el('b', null, value), bar, el('small', null, count));
        sales.append(row);
      });
    } else {
      const none = el('div', 'cp__none');
      none.innerHTML = CP_EMPTY;
      none.append(el('span', null, d.none));
      sales.append(none);
    }
    card.replaceChildren(name, price, sales);
  }
  let on = null;
  function hide() {
    if (on) { delete on.dataset.on; on.removeAttribute('aria-describedby'); }
    on = null;
    card.hidden = true;
  }
  function show(cell) {
    if (on === cell) return;
    hide();
    on = cell;
    cell.dataset.on = '';
    cell.setAttribute('aria-describedby', card.id);
    fill(cell.dataset.item);
    card.hidden = false;
    // 10 px right of the item, level with its top; to the item's left when it would run off the page; inside the page at the bottom
    const col = cell.closest('[data-col]'), c = cfg.cols[col.dataset.col];
    const x = c.box[0] + cell.offsetLeft, y = c.box[1] + cell.offsetTop - col.scrollTop;
    const cw = card.offsetWidth, ch = card.offsetHeight;
    let left = x + cfg.cell + 10;
    if (left + cw > W - 8) left = x - 10 - cw;
    card.style.left = px(left);
    card.style.top = px(Math.max(8, Math.min(y - 4, H - 8 - ch)));
  }
  const cellOf = e => e.target.closest?.('.cp__cell[data-item]');
  page.addEventListener('pointerover', e => {
    if (e.pointerType !== 'mouse' && e.pointerType !== 'pen') return;   // touch: a tap opens the item, no card
    const cell = cellOf(e);
    if (cell) show(cell); else hide();
  });
  page.addEventListener('pointerleave', hide);
  page.addEventListener('focusin', e => { const cell = cellOf(e); if (cell && cell.matches(':focus-visible')) show(cell); });
  page.addEventListener('focusout', e => { if (cellOf(e) === on) hide(); });
  cols.forEach(col => col.addEventListener('scroll', hide, { passive: true }));

  /* the item page */
  const item = el('div', 'cp__view');
  item.dataset.view = 'item';
  item.hidden = true;
  item.append(img('cp__base', cfg.detail, [0, 0, W, H]));
  const back = place(el('button', 'cp__back'), I.back);
  back.type = 'button';
  back.setAttribute('aria-label', T.back);
  const title = place(el('div', 'cp__cover cp__title'), I.title);
  const titleText = el('span', 'cp__tt');
  const avatars = place(el('i', 'cp__crop cp__av'), [0, 0, I.avatars[2], I.avatars[3]]);   // the two avatars after the title, from the same picture
  Object.assign(avatars.style, { position: 'static', backgroundImage: `url("${cfg.detail}")`, backgroundSize: `${W}px ${H}px`, backgroundPosition: `${-I.avatars[0]}px ${-I.avatars[1]}px` });
  title.append(titleText, avatars);
  const pic = place(el('div', 'cp__cover'), I.pic);
  const pen = place(el('i', 'cp__crop'), [I.pen[0] - I.pic[0], I.pen[1] - I.pic[1], I.pen[2], I.pen[3]]);   // the pencil in the picture's corner, from the same picture
  Object.assign(pen.style, { backgroundImage: `url("${cfg.detail}")`, backgroundSize: `${W}px ${H}px`, backgroundPosition: `${-I.pen[0]}px ${-I.pen[1]}px` });
  pic.append(pen);
  const picIcon = place(el('i', 'cp__pi'), [I.pic_icon[0], I.pic_icon[1], I.pic_icon[2], I.pic_icon[2]]);
  const desc = place(el('div', 'cp__cover'), I.desc);
  item.append(back, title, pic, picIcon, desc);

  const tops = {};
  let from = null;
  function open(cell) {
    hide();
    const s = real(cell.dataset.item), same = s === I.source;
    // the red headphones are the page as drawn; every other item covers the title, picture and description with its own
    [title, pic, picIcon, desc].forEach(n => { n.hidden = same; });
    if (!same) { titleText.textContent = cfg.names[s]; sprite(picIcon, s); }
    cols.forEach(col => { tops[col.dataset.col] = col.scrollTop; });
    from = cell;
    page.hidden = true;
    item.hidden = false;
    back.focus({ preventScroll: true });
    say(fillIn(T.said_open, { name: cfg.names[s] }));
  }
  function close(text) {
    item.hidden = true;
    page.hidden = false;
    cols.forEach(col => { col.scrollTop = tops[col.dataset.col] || 0; });
    if (from) from.focus({ preventScroll: true });
    say(text);
  }
  page.addEventListener('click', e => { const cell = cellOf(e); if (cell) open(cell); });
  back.addEventListener('click', () => close(T.said_back));
  root.querySelector('[data-action="reset"]').addEventListener('click', () => {
    Object.keys(tops).forEach(k => delete tops[k]);
    from = null;
    close(T.said_reset);
    cols.forEach(col => { col.scrollTop = 0; });
  });

  box.append(page, item, card);
  stage.append(box);
  watch(w => { box.style.transform = `scale(${w / W})`; });
}

/* ---------- 7. The rebuilt demos (four since 2026-11-27): one visible at a time ---------- */
function liveset(root) {
  const tabs = [...root.querySelectorAll('[data-live-tab]')];
  tabs.forEach(tab => tab.addEventListener('click', () => {
    // 2026-11-26: the three panels differ in height; if the set's top has scrolled under the top bar, bring the tab row
    // back to just below the bar so the new panel starts in view instead of somewhere above it
    const bar = document.querySelector('.topbar')?.getBoundingClientRect().bottom || 0;
    const head = root.querySelector('.clips__tabs');
    const before = head.getBoundingClientRect().top;
    tabs.forEach(t => t.setAttribute('aria-pressed', String(t === tab)));
    root.querySelectorAll('[data-live-panel]').forEach(p => { p.hidden = p.dataset.livePanel !== tab.dataset.liveTab; });
    if (before < bar) window.scrollBy({ top: head.getBoundingClientRect().top - bar - 12, behavior: 'instant' });
  }));
}

/* ---------- Agent Matrix 07: review-centre prototype (2026-11-21) ---------- */
function reviewDemo(root) {
  const url = root.dataset.review, screen = root.querySelector('[data-screen]');
  const sizes = [...root.querySelectorAll('[data-size]')], reload = root.querySelector('[data-action="reset-frame"]');
  let frame, reloads = 0;
  // 审核中心 901px 以上才是电脑版。案例正文栏只有 ~870px，所以「电脑宽」按 1100px 渲染再缩小放进框里；手机宽和小屏原样
  const DESK = 1100;
  function fit() {
    if (!frame) return;
    const w = screen.clientWidth, h = screen.clientHeight;
    const s = screen.dataset.size === 'wide' && w >= 600 && w < DESK ? w / DESK : 1;
    frame.style.width = s < 1 ? DESK + 'px' : '';
    frame.style.height = s < 1 ? h / s + 'px' : '';
    frame.style.transform = s < 1 ? `scale(${s})` : '';
  }
  // 2026-11-28 卡 20261128-003 选 A：封面换成点开后真看到的第一屏。框窄于 440 是审核中心手机版（手机那张，375 宽截的）；
  // 440–800 用平板那张（768 宽截的，电脑版缩进框里）；800 以上照旧用电脑那张。只在还没点运行时换
  const poster = screen.querySelector('.rv__poster img');
  function pickPoster() {
    if (!poster || !poster.isConnected) return;
    const w = screen.clientWidth;
    const want = w < 440 ? poster.dataset.posterPhone : w < 800 ? poster.dataset.posterTablet : poster.dataset.posterWide;
    if (want && poster.getAttribute('src') !== want) poster.setAttribute('src', want);
  }
  if (poster) { poster.dataset.posterWide = poster.getAttribute('src'); pickPoster(); }
  // 2026-11-29：框宽过渡（.35s）每帧都会触发这里。原来在回调里同步 fit() 改 iframe 宽高，审核中心页面里自己的 ResizeObserver
  // 就报「ResizeObserver loop completed with undelivered notifications.」（切回电脑宽每次 1 条，连点更多）。改成下一帧统一 fit 一次
  let fitQueued = 0;
  if ('ResizeObserver' in window) new ResizeObserver(() => {
    pickPoster();
    if (!fitQueued) fitQueued = requestAnimationFrame(() => { fitQueued = 0; fit(); });
  }).observe(screen);
  function load() {
    if (!frame) {
      frame = document.createElement('iframe');
      frame.title = root.querySelector('.frame-label__name span').textContent;
      frame.referrerPolicy = 'no-referrer';
      frame.setAttribute('sandbox', 'allow-scripts allow-same-origin allow-forms');
      screen.querySelector('.rv__poster').remove();
      frame.style.transformOrigin = '0 0';
      screen.append(frame);
      fit();
      sizes.forEach(b => b.disabled = false);
      reload.disabled = false;
      frame.src = url;
      return;
    }
    // 2026-11-29：iframe 已经开着时再设同一个地址（或只差 #/card/…），浏览器只在页面里跳锚点、不重新载入，
    // 所以「重新载入」以前不会把演示里点过的卡还原（mock.js：刷新才回到 8 张初始卡）。加个 ?r=次数，让它真的重新载入
    const u = new URL(url, location.href);
    u.searchParams.set('r', ++reloads);
    frame.src = u.pathname + u.search + u.hash;
  }
  root.querySelector('[data-action="load"]').addEventListener('click', () => { load(); frame.focus(); });
  sizes.forEach(b => b.addEventListener('click', () => {
    sizes.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
    screen.dataset.size = b.dataset.size;
    fit();
  }));
  reload.addEventListener('click', () => { if (frame) load(); });
}

/* ---------- Agent Matrix 07: sittings chart (2026-11-21) ----------
   One dot per sitting; a new sitting starts after a pause longer than N minutes (same rule as
   claudestudy/evidence/2026-11-21-审核中心使用数据/recompute.py: gap > N). Dot area ∝ cards handled. */
function sittingGroups(times, verdicts, gapMin) {
  const g = gapMin * 60, out = [];
  let cur = null;
  times.forEach((t, i) => {
    if (!cur || t - times[i - 1] > g) { cur = { start: t, end: t, n: 0, r: 0 }; out.push(cur); }
    cur.end = t; cur.n++; if (verdicts[i] === 'r') cur.r++;
  });
  return out;
}
function median(a) { const s = [...a].sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; }

function sittingsChart(root) {
  const cfg = JSON.parse(root.dataset.config), L = cfg.i18n;
  const plot = root.querySelector('[data-plot]'), svg = plot.querySelector('svg'), tip = root.querySelector('[data-tip]');
  const range = root.querySelector('[data-gap]'), out = root.querySelector('[data-gap-out]');
  const stat = k => root.querySelector(`[data-stat="${k}"]`);
  const NS = 'http://www.w3.org/2000/svg';
  const pad = n => String(n).padStart(2, '0');
  const when = s => { const d = new Date((s + cfg.tz) * 1000); return `${pad(d.getUTCMonth() + 1)}-${pad(d.getUTCDate())} ${pad(d.getUTCHours())}:${pad(d.getUTCMinutes())}`; };
  const radius = n => 3.5 + Math.sqrt(n) * 3.2;
  let groups = [];

  function draw() {
    const gap = +range.value;
    out.textContent = gap + L.min;
    groups = sittingGroups(cfg.t, cfg.v, gap);
    const sizes = groups.map(s => s.n);
    stat('n').textContent = groups.length;
    stat('med').textContent = median(sizes) + L.items;
    stat('one').textContent = sizes.filter(n => n === 1).length;
    stat('max').textContent = Math.max(...sizes) + L.items;
    // flow the dots left to right in time order, wrapping like text
    const W = Math.max(240, plot.clientWidth), gapX = 6, rows = [];
    let row = { items: [], w: 0, h: 0 };
    groups.forEach((s, i) => {
      const r = radius(s.n), d = 2 * r;
      if (row.items.length && row.w + gapX + d > W - 4) { rows.push(row); row = { items: [], w: 0, h: 0 }; }
      row.w += (row.items.length ? gapX : 0) + d; row.h = Math.max(row.h, d);
      row.items.push({ s, r, i });
    });
    if (row.items.length) rows.push(row);
    svg.replaceChildren();
    let y = 2;
    rows.forEach(rw => {
      let x = 2;
      rw.items.forEach(({ s, r, i }) => {
        const c = document.createElementNS(NS, 'circle');
        c.setAttribute('cx', x + r); c.setAttribute('cy', y + rw.h / 2); c.setAttribute('r', r);
        c.setAttribute('class', 'sit__dot');
        c.dataset.i = i;
        svg.append(c);
        x += 2 * r + gapX;
      });
      y += rw.h + 8;
    });
    svg.setAttribute('viewBox', `0 0 ${W} ${y}`); svg.setAttribute('width', W); svg.setAttribute('height', y);
    hide();
  }
  function show(c) {
    const s = groups[+c.dataset.i];
    svg.querySelectorAll('.is-on').forEach(e => e.classList.remove('is-on'));
    c.classList.add('is-on');
    const span = s.end - s.start;
    tip.textContent = `${when(s.start)}${L.from} · ${s.n === 1 ? L.one : s.n + L.items}` +
      (s.n > 1 ? ` · ${L.span}${span < 120 ? span + L.sec : Math.round(span / 60) + L.min}` : '') + (s.r ? ` · ${L.rej}${s.r}` : '');
    tip.hidden = false;
    const pb = plot.getBoundingClientRect(), cb = c.getBoundingClientRect();
    const left = Math.min(Math.max(cb.left - pb.left + cb.width / 2 - tip.offsetWidth / 2, 0), pb.width - tip.offsetWidth);
    tip.style.left = left + 'px'; tip.style.top = (cb.top - pb.top - tip.offsetHeight - 8) + 'px';
  }
  function hide() { tip.hidden = true; svg.querySelectorAll('.is-on').forEach(e => e.classList.remove('is-on')); }
  svg.addEventListener('pointerover', e => { if (e.target.dataset.i !== undefined) show(e.target); });
  svg.addEventListener('pointerdown', e => { if (e.target.dataset.i !== undefined) show(e.target); else hide(); });
  plot.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') hide(); });
  range.addEventListener('input', draw);
  window.addEventListener('storychange', () => {
    Object.assign(L, JSON.parse(root.dataset.config).i18n);
    draw();
  });
  let lastW = 0;
  if ('ResizeObserver' in window) new ResizeObserver(() => { if (plot.clientWidth !== lastW) { lastW = plot.clientWidth; draw(); } }).observe(plot);
  draw();
}

if (inBrowser) {
  const labs = { campaign: campaignLab, recipe: recipeLab, items: itemsLab, comments: commentLab };
  document.querySelectorAll('[data-proto]').forEach(flowPlayer);
  document.querySelectorAll('[data-studio]').forEach(root => labs[root.dataset.studio]?.(root));
  document.querySelectorAll('[data-liveset]').forEach(liveset);
  document.querySelectorAll('[data-drafter]').forEach(drafterLab);
  document.querySelectorAll('[data-tour]').forEach(tour);
  document.querySelectorAll('[data-smt]').forEach(smt);
  document.querySelectorAll('[data-live]').forEach(live);
  document.querySelectorAll('[data-clips]').forEach(clips);
  document.querySelectorAll('[data-sittings]').forEach(sittingsChart);
  document.querySelectorAll('[data-review]').forEach(reviewDemo);
}
if (typeof module !== 'undefined' && module.exports) module.exports = { recipeRules, draftRules, sittingGroups };
