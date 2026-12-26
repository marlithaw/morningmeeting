/* Morning Meeting Playbook hub.
   The Today page has no content of its own: it reads the dated tables in the Morning Spark,
   Instructional Units, and Ember tabs. Publish a week there and Today, search, and the
   week picker pick it up. Table shape it relies on: a first cell with a date ("Mon Dec 14"),
   and columns headed by grade bands ("K–2", "3–5"). */
(() => {
'use strict';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const el = (tag, at = {}, ...kids) => {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(at || {})) {
    if (v === false || v == null) continue;
    if (k.startsWith('on')) n.addEventListener(k.slice(2), v);
    else if (k === 'cls') n.className = v;
    else n.setAttribute(k, v === true ? '' : v);
  }
  n.append(...kids.flat(9).filter(k => k != null && k !== false));
  return n;
};
const icon = n => el('i', { cls: 'fa-solid fa-' + n, 'aria-hidden': 'true' });
const store = {
  get(k) { try { return localStorage.getItem('mmhub.' + k); } catch { return null; } },
  set(k, v) { try { v == null ? localStorage.removeItem('mmhub.' + k) : localStorage.setItem('mmhub.' + k, v); } catch { /* private mode */ } }
};
const sess = {
  get(k) { try { return JSON.parse(sessionStorage.getItem('mmhub.' + k)); } catch { return null; } },
  set(k, v) { try { sessionStorage.setItem('mmhub.' + k, JSON.stringify(v)); } catch { /* private mode */ } }
};
const clean = s => (s || '').replace(/\s+/g, ' ').trim();

/* If someone adds classes without rebuilding the stylesheet, load Tailwind the old way so nothing breaks. */
{
  const set = new Set();
  $$('body [class], body[class]').forEach(n => (n.getAttribute('class') || '').split(/\s+/).forEach(c => c && set.add(c)));
  let h = 5381;
  for (const ch of [...set].sort().join(' ')) h = ((h * 33) ^ ch.codePointAt(0)) >>> 0;
  const want = document.documentElement.dataset.classes;
  if (want && want !== h.toString(16)) {
    console.info('Hub stylesheet is out of date (' + h.toString(16) + '). Run python3 _build/hub/build.py');
    document.head.append(el('script', { src: 'https://cdn.tailwindcss.com' }));
  }
}

/* ---------- dates: the school runs on Indianapolis time ---------- */
const MON = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];
const iso = (y, m, d) => `${y}-${String(m).padStart(2, '0')}-${String(d).padStart(2, '0')}`;
const asDate = k => new Date(k + 'T12:00:00Z');
const fmt = (k, o) => new Intl.DateTimeFormat('en-US', { timeZone: 'UTC', ...o }).format(asDate(k));
const longDay = k => fmt(k, { weekday: 'long', month: 'long', day: 'numeric' });
function now() {
  const t = new URLSearchParams(location.search).get('now');      // ?now=2026-12-14T07:20 shows any moment
  const m = t && t.match(/^(\d{4}-\d\d-\d\d)T(\d\d):(\d\d)$/);
  if (m) return { key: m[1], min: +m[2] * 60 + +m[3] };
  const p = Object.fromEntries(new Intl.DateTimeFormat('en-US', {
    timeZone: 'America/Indiana/Indianapolis', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', hourCycle: 'h23'
  }).formatToParts(new Date()).map(x => [x.type, +x.value]));
  return { key: iso(p.year, p.month, p.day), min: p.hour * 60 + p.minute };
}

/* ---------- grades ---------- */
const GRADES = ['K', '1', '2', '3', '4', '5', '6', '7', '8'];
const chipText = g => g == null ? 'Pick grade' : 'Grade ' + GRADES[g];
const gName = g => g === 0 ? 'Kindergarten' : 'Grade ' + g;
let grade = (() => { const g = parseInt(store.get('grade'), 10); return g >= 0 && g <= 8 ? g : null; })();
function band(label) {
  const m = clean(label).replace(/^Grades?\s+/i, '').match(/^(K|\d)(?:\s*[–-]\s*(\d))?$/);
  return m ? [m[1] === 'K' ? 0 : +m[1], m[2] ? +m[2] : m[1] === 'K' ? 0 : +m[1]] : null;
}
const covers = (b, g) => !!b && g != null && g >= b[0] && g <= b[1];

/* ---------- read the published weeks ---------- */
const days = {};        // '2026-12-14' -> { spark, mm, ember }
const weeks = {};       // Monday key -> { days:[], mm:{}, spark:{}, ember:{} }
const mondayOf = k => { const d = asDate(k); d.setUTCDate(d.getUTCDate() - ((d.getUTCDay() + 6) % 7)); return d.toISOString().slice(0, 10); };
function readTab(tabId, kind) {
  $$('#' + tabId + ' section').forEach(sec => {
    const table = $('table', sec); if (!table) return;
    const heads = [...table.rows[0].cells].map(c => clean(c.textContent));
    const title = clean($('h2', sec)?.textContent);
    const eyebrow = clean($('h2', sec)?.previousElementSibling?.textContent);
    [...table.rows].slice(1).forEach(row => {
      const cells = [...row.cells].flatMap(c => [c, ...Array(c.colSpan - 1).fill(null)]), first = clean(cells[0].innerText || cells[0].textContent);
      const m = first.match(/\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2})/i);
      if (!m) return;
      const mo = MON.indexOf(m[1].toLowerCase()) + 1, key = iso(mo >= 8 ? 2026 : 2027, mo, +m[2]);
      const col = re => cells[heads.findIndex(h => re.test(h))];
      const fmtCell = cells[heads.indexOf('Format')] ;
      const entry = {
        bands: heads.map((h, i) => ({ band: band(h), label: h, cell: cells[i] })).filter(x => x.band && x.cell && x.cell.colSpan === 1),
        format: kind === 'spark' ? clean(fmtCell ? $('span', fmtCell)?.textContent : cells[0].innerHTML.split(/<br\s*\/?>/i)[1]) : '',
        lesson: kind === 'mm' ? clean((col(/^Lesson$/) || cells[1]).textContent) : '',
        videos: col(/^Videos$/), first5: col(/^Do Now/), guide: col(/^Teacher Guide$/), sec, row, title
      };
      if ((days[key] ||= {})[kind]) return;                        // newest section wins
      days[key][kind] = entry;
      const w = weeks[mondayOf(key)] ||= { days: new Set() };
      w.days.add(key); w[kind] ||= { sec, title, eyebrow };
    });
  });
}
readTab('morning-spark', 'spark'); readTab('instructional-units', 'mm'); readTab('ember', 'ember');
const dayKeys = Object.keys(days).sort(), weekKeys = Object.keys(weeks).sort();
const weekTitle = w => (w.mm || w.spark || w.ember).title;
const weekNo = w => ((w.mm?.eyebrow || '').match(/Week \d+/) || [''])[0];

const linkIn = (cell, re) => cell && $$('a', cell).find(a => re.test(a.getAttribute('href')));
const forGrade = (entry, g) => entry?.bands.find(b => covers(b.band, g));
const href = a => a && a.getAttribute('href');

/* ---------- tabs ---------- */
const titles = {
  today: 'Today', overview: 'Overview', 'run-of-show': 'Run of Show', 'morning-spark': 'Morning Spark', ember: 'Ember',
  systems: 'Systems & Procedures', 'procedure-tools': 'Procedure Tools', 'weekly-arc': 'Weekly Cycle', 'culture-camp': 'Culture Camp',
  'instructional-units': 'Instructional Units', 'message-board': 'Message Boards', 'practice-moves': 'Practice Moves',
  adaptations: 'Adaptations', 'student-roles': 'Student Roles', 'share-prompts': 'Share Prompts', 'harm-vs-error': 'Harm vs. Error',
  'equity-guardrails': 'Equity Guardrails', 'friday-cypher': 'Friday Cypher', 'family-connection': 'Family Connection',
  'de-escalation': 'Live De-Escalation', 'data-tracking': 'Data & Conversion', observation: 'Observation Tool',
  'rubric-crosswalk': 'Rubric Crosswalk', 'scenario-bank': 'Scenario Bank'
};
let current = null;
function switchTab(id, { push = true, top = true } = {}) {
  if (!titles[id] || !document.getElementById(id)) return;
  const v = $('#overview-video'); if (id !== 'overview' && v && !v.paused) v.pause();
  $$('.tab-content').forEach(t => t.classList.toggle('active', t.id === id));
  $('#page-title').textContent = titles[id];
  document.body.dataset.tab = id; siblings(id);
  document.title = (id === 'today' ? '' : titles[id] + ' · ') + 'Matchbook Morning Meeting Playbook';
  $$('[data-tabgo], nav button[id^="tab-btn-"]').forEach(b => {
    const on = (b.dataset.tabgo || b.id.replace('tab-btn-', '')) === id;
    on ? b.setAttribute('aria-current', 'page') : b.removeAttribute('aria-current');
  });
  if (push && current && current !== id) { try { history.pushState(null, '', '#' + id); } catch { /* embedded preview */ } }
  current = id; menu(false);
  if (top) window.scrollTo(0, 0);
}
function fromHash() {
  const id = decodeURIComponent(location.hash.slice(1));
  if (titles[id]) return switchTab(id, { push: false }), true;
  const t = id && document.getElementById(id), tab = t && t.closest('.tab-content');
  if (tab) { switchTab(tab.id, { push: false }); reveal(t); return true; }
  return false;
}
function reveal(node) {
  const w = node.closest('.wk[hidden]') || node.querySelector?.('.wk[hidden]'); if (w) openWeek(w, true);
  node.scrollIntoView({ block: 'start' });
}
const groups = $$('#hub-nav h2').map((h, i) => { const ul = h.nextElementSibling; return { h, ul, i, name: clean(h.textContent), ids: $$('button[id^="tab-btn-"]', ul).map(b => b.id.replace('tab-btn-', '')) }; });
groups.forEach((g, i) => { if (!i) return;
  g.ul.id = 'nav-group-' + i; const b = el('button', { type: 'button', cls: 'nav-group', 'aria-controls': g.ul.id, onclick: () => fold(g, !g.ul.hidden) }, g.name, icon('chevron-down')); g.h.replaceChildren(b); g.b = b;
  fold(g, g.name !== 'Classroom Tools'); });                     // Classroom Tools stays open: the K–2 SEL Toolkit button lives there
function fold(g, shut) { g.ul.hidden = shut; g.b.setAttribute('aria-expanded', String(!shut)); }
function siblings(id) {
  const g = groups.find(x => x.i && x.ids.includes(id)), nav = $('#page-sibs'); nav.hidden = !g; if (!g) return;
  fold(g, false); nav.setAttribute('aria-label', g.name);
  nav.replaceChildren(...g.ids.map(x => el('button', { type: 'button', 'aria-current': x === id ? 'page' : null, onclick: () => switchTab(x) }, titles[x])));
  const cur = $('[aria-current]', nav); nav.scrollLeft = cur.offsetLeft - 16;
}
function menu(open) {
  document.body.classList.toggle('menu-open', open);
  $('#menu-btn').setAttribute('aria-expanded', String(open));
  if (open) $('#hub-nav button, #hub-nav a').focus();
}

/* ---------- Today ---------- */
let pick = null;   // selected day
let lead = null;   // the period on the stage; null follows the clock
const phone = matchMedia('(max-width:700px)');
const STOPS = [
  { t: 435, at: 3, ph: 5, time: '7:15', name: 'Morning Spark', go: 'spark' },
  { t: 457, at: 19, ph: 30, time: '7:37', name: 'Announcements', minor: true },
  { t: 465, at: 32, ph: 50, time: '7:45', name: 'Morning Meeting', go: 'mm' },
  { t: 480, at: 46, ph: 62, time: '8:00', name: 'Learning day', minor: true },
  { t: 845, at: 74, ph: 83, time: '2:05', name: 'Ember', go: 'ember' },
  { t: 863, at: 98, ph: 100, time: '2:23', name: 'Last buses', minor: true }
];
const at = s => phone.matches ? s.ph : s.at;
function burn(min) {
  if (min <= STOPS[0].t) return min >= 420 ? 0 : null;
  for (let i = 1; i < STOPS.length; i++) if (min <= STOPS[i].t) {
    const a = STOPS[i - 1], b = STOPS[i]; return at(a) + (at(b) - at(a)) * (min - a.t) / (b.t - a.t);
  }
  return 100;
}
/* what a teacher needs next: Spark until announcements end, the meeting until class starts, then Ember */
const leadAt = m => m < 462 ? 'spark' : m < 485 ? 'mm' : 'ember';
/* _build/hub/previews.py names the pictures the same way */
const shotOf = u => { const m = (u || '').match(/resources\/([^#?]+)\.html(?:#(\w+))?$/); return m && `./assets/hub/previews/${m[1].replaceAll('/', '_')}${m[2] ? '_' + m[2] : ''}.webp`; };
const PERIOD = { spark: { time: '7:15', name: 'Morning Spark', ic: 'bolt' }, mm: { time: '7:45', name: 'Morning Meeting', ic: 'book-open-reader' }, ember: { time: '2:05', name: 'Ember', ic: 'fire-flame-curved' } };
const phaseNow = m => m >= 430 && m < 465 ? 'spark' : m >= 465 && m < 480 ? 'mm' : m >= 835 && m < 870 ? 'ember' : null;

const btn = (label, ic, url, extra = {}) => el('a', { cls: 'go', href: url, target: '_blank', rel: 'noopener', ...extra }, icon(ic), label);
const line = (label, ic, url, extra = {}) => el('li', {}, el('a', { href: url, target: '_blank', rel: 'noopener', ...extra }, icon(ic), el('span', {}, label)));
const isCypher = (k, d) => /Cypher/.test(d.mm?.lesson || '') || !d.mm && (/Friday Cypher/.test(d.spark?.row.textContent || '') || asDate(k).getUTCDay() === 5);

function card(kind, k, d) {
  const e = d[kind], P = PERIOD[kind], cy = kind === 'mm' && isCypher(k, d);
  const box = (title, desc, main, list = [], url = null) => ({ kind, time: P.time, name: cy ? 'Friday Cypher' : P.name, ic: cy ? 'microphone-lines' : P.ic, title, desc, main, list, url });
  if (cy) return box('Time for Friday Cypher', 'Students report to the hallway once the announcement is made.',
    el('button', { cls: 'go', type: 'button', onclick: () => switchTab('friday-cypher') }, icon('microphone-lines'), 'Open the Cypher scripts'));
  if (!e) return box('Nothing dated for this day', 'Choose another day above, or browse the full library.',
    el('button', { cls: 'go', type: 'button', onclick: () => switchTab({ spark: 'morning-spark', mm: 'instructional-units', ember: 'ember' }[kind]) }, icon('folder-open'), 'Browse ' + P.name));

  const re = { spark: /morning-spark-[^/]*\.html/, mm: /./, ember: /ember-[^/]*\.html/ }[kind];
  if (grade == null) {
    const all = e.bands.map(b => ({ b, a: linkIn(b.cell, re) })).filter(x => x.a);
    return box(kind === 'spark' ? e.format : kind === 'mm' ? e.lesson : 'Pack up, watch, reflect', 'Open the file for your grade band.',
      el('div', { cls: 'bands' }, all.map(({ b, a }) => el('a', { cls: 'go', href: href(a), target: '_blank', rel: 'noopener', 'aria-label': `Present ${P.name}, grades ${b.label}` }, b.label))), [], all[0] && href(all[0].a));
  }
  const b = forGrade(e, grade), a = b && linkIn(b.cell, re);
  if (!a) return box('No ' + P.name + ' file for ' + gName(grade), null, null);
  if (kind === 'spark') {
    const desc = clean((b.cell.querySelector(':scope > p, :scope > div') || {}).textContent);
    const base = href(a).split('#')[0], pdf = $$('a', e.sec).find(x => href(x) === base.replace('.html', '-student-pages.pdf'));
    const guide = linkIn(e.sec, /teacher-guide\.html|#teacher-guide/);
    return box(e.format, desc, btn('Present Morning Spark', 'play', href(a)), [
      pdf && line('Student pages', 'print', href(pdf)),
      guide && line('Teacher guide', 'book-open', href(guide)),
      line('Preview the whole week', 'eye', base + '#week')
    ].filter(Boolean), href(a));
  }
  if (kind === 'ember') {
    const vid = linkIn(b.cell, /youtu/), ps = $$('p', b.cell).map(p => clean(p.textContent).replace(/^Reflect:\s*/, ''))[0];
    const base = href(a).split('#')[0], pdf = $$('a', e.sec).find(x => href(x) === base.replace('.html', '-reflection-slips.pdf'));
    return box(ps || 'Pack up, watch, reflect', vid && 'Video: ' + clean(vid.textContent), btn('Open the Ember board', 'play', href(a)), [
      pdf && line('Reflection slips', 'print', href(pdf)),
      vid && line('Test the video', 'video', href(vid))
    ].filter(Boolean), href(a));
  }
  const key = (href(a).match(/lesson-\d+-(\w+?)(?:-student-deck)?\.html/) || [])[1];
  let g = e.guide && href($('a', e.guide));
  if (g && key && /-k2$/.test(g)) g = g.replace(/-k2$/, '-' + key);          // the table links K–2; send each grade to its own script
  const pr = key && linkIn(e.sec, new RegExp('printables-' + key + '\\.html'));
  const dayNo = (href(a).match(/lesson-(\d+)/) || [])[1];
  const extra = $$('a', b.cell).slice(1).map(x => line(clean(x.textContent), 'hand-holding-heart', href(x)));
  const vids = (cell, name) => cell && $$('a', cell).map(x => el('a', { href: href(x), target: '_blank', rel: 'noopener', 'aria-label': name + ' ' + clean(x.textContent) }, clean(x.textContent)));
  const vrow = (cell, name, ic) => cell && el('li', { cls: 'pair' }, icon(ic), el('span', {}, name), vids(cell, name));
  // a link with data-bands is one band's opening video; the originals stay one row below it
  const f5rows = cell => {
    if (!cell) return [];
    const mine = $$('a[data-bands]', cell).filter(x => covers(band(x.dataset.bands), grade)), old = $$('a:not([data-bands])', cell);
    const row = (list, name, ic, say) => list.length && el('li', { cls: 'pair' }, icon(ic), el('span', {}, name), list.map(x => el('a', { href: href(x), target: '_blank', rel: 'noopener', 'aria-label': say + ' ' + clean(x.textContent) }, clean(x.textContent.replace(/^.*·/, '')))));
    return [row(mine, 'First 5', 'hourglass-start', 'First 5'), row(old, mine.length ? 'Original First 5' : 'First 5', mine.length ? 'clock-rotate-left' : 'hourglass-start', 'Original First 5')].filter(Boolean);
  };
  return box(e.lesson, 'Six phases, 15 minutes.', btn('Present the lesson', 'play', href(a)), [
    g && line('Script for this lesson', 'book-open', g),
    pr && line('Print toolkit', 'print', href(pr) + (dayNo && /\/week-\d/.test(href(pr)) ? '#day-' + dayNo : '')),
    vrow(e.videos, 'Weekly video', 'video'), ...f5rows(e.first5), ...extra
  ].filter(Boolean), href(a));
}

/* on Cypher days the stage shows the run of show from the Friday Cypher page */
const cypherRun = () => el('ol', { cls: 'runs' }, $$('#friday-cypher .mb-card-dark .grid > div').map(x => { const [t, n] = clean(x.children[0].textContent).split(' - '); return el('li', {}, el('b', {}, t), el('div', {}, el('strong', {}, n), el('span', {}, clean(x.children[1].textContent)))); }));
const MORE = { spark: 'Pages and teacher guide', mm: 'Script, print pages, and videos', ember: 'Reflection slips and video' };
function choose(k) { pick = k; lead = null; renderToday(); }
/* the slide itself is the picture; a plain panel stands in when a week has none yet */
function shot(c, cls) {
  const none = () => el('span', { cls: cls + ' noshot', 'aria-hidden': 'true' }, icon(c.ic));
  if (!shotOf(c.url)) return none();
  const im = el('img', { src: shotOf(c.url), alt: '', width: 800, height: 450, onerror: () => box.replaceWith(none()) });
  const box = el('a', { cls, href: c.url, target: '_blank', rel: 'noopener', tabindex: -1, 'aria-hidden': 'true' }, im);
  return box;
}
const gradeSeg = after => el('div', { cls: 'seg grades', role: 'group', 'aria-label': 'Your grade' },
  GRADES.map((g, i) => el('button', { type: 'button', 'data-k': 'g' + i, 'aria-pressed': String(grade === i), 'aria-label': gName(i), onclick: () => { setGrade(i); after?.(); } }, g)));
function renderToday() {
  const root = $('#today-app'), n = now(), isToday = !!days[n.key] && pick === n.key;
  if (!dayKeys.length) { root.replaceChildren(el('p', {}, 'Open Morning Spark, Instructional Units, or Ember from the menu.')); return; }
  const d = days[pick], wk = mondayOf(pick), w = weeks[wk], wi = weekKeys.indexOf(wk);
  const next = dayKeys.find(x => x > n.key), cy = isCypher(pick, d);
  const live = isToday ? phaseNow(n.min) : null, on = lead || (isToday ? leadAt(n.min) : 'mm');
  const status = isToday ? 'Today' : days[n.key] ? null : next === pick ? 'No lessons today. Next up:' : 'No lessons today. Showing:';
  const focus = document.activeElement?.dataset?.k;

  const list = [...w.days].sort();
  const step = (dir, ic, label) => { const t = weekKeys[wi + dir]; return el('button', { cls: 'step', type: 'button', 'data-k': 's' + dir, 'aria-label': label, disabled: !t, onclick: () => choose([...weeks[t].days].sort()[0]) }, icon(ic)); };
  const dayRow = el('div', { cls: 'seg days', role: 'group', 'aria-label': 'Day' }, step(-1, 'chevron-left', 'Previous week'),
    list.map(k => el('button', { type: 'button', 'data-k': 'd' + k, 'aria-pressed': String(k === pick), 'aria-label': longDay(k) + (k === n.key ? ', today' : ''), onclick: () => choose(k) },
      el('span', {}, fmt(k, { weekday: 'short' })), el('b', {}, fmt(k, { day: 'numeric' })), k === n.key && el('i', { cls: 'dot', title: 'Today' }))), step(1, 'chevron-right', 'Next week'));
  const sel = el('select', { id: 'week-pick', 'aria-label': 'Choose a week', 'data-k': 'week', onchange: ev => choose([...weeks[ev.target.value].days].sort()[0]) },
    [...weekKeys].reverse().map(k => el('option', { value: k, selected: k === wk }, `${[weekNo(weeks[k]), weekTitle(weeks[k])].filter(Boolean).join(': ')}`)));

  const b = isToday ? burn(n.min) : null;
  const match = el('div', { cls: 'match' + (b == null ? '' : ' lit') + (b === 100 ? ' out' : ''), style: `--b:${b ?? 0}%` },
    el('div', { cls: 'stick', 'aria-hidden': 'true' }, el('i', { cls: 'head' }), el('i', { cls: 'char' }), el('i', { cls: 'flame' })),
    el('ol', { cls: 'stops' }, STOPS.map(s => {
      const inner = [el('b', {}, s.time), el('span', {}, s.go === 'mm' && cy ? 'Friday Cypher' : s.name)];
      return el('li', { style: `--at:${s.at}%`, cls: (s.go ? 'go-' + s.go : 'minor') + (s.at === 98 ? ' end' : s.at === 3 ? ' start' : '') },
        s.go ? el('button', { type: 'button', 'data-k': 'p' + s.go, 'aria-pressed': String(on === s.go), onclick: () => { lead = s.go; renderToday(); } }, inner) : inner);
    })));

  const cards = Object.fromEntries(['spark', 'mm', 'ember'].map(k => [k, card(k, pick, d)]));
  const c = cards[on], flag = live === on ? 'Now' : isToday && !lead && n.min < 863 ? 'Up next' : null;
  const stageCard = el('section', { cls: 'lead k-' + on + (c.list.length > 3 ? ' long' : ''), id: 'card-' + on, 'aria-label': c.name },
    on === 'mm' && cy ? cypherRun() : shot(c, 'shot'),
    el('div', { cls: 'lead-body' }, el('p', { cls: 'when' }, el('b', {}, c.time), ' ', c.name, flag && el('span', { cls: 'now' }, flag)),
      el('h2', { cls: 'h-title' + (c.title.length > 48 ? ' h-long' : '') }, c.title), c.desc && el('p', { cls: 'desc' }, c.desc), c.main, c.list.length ? el('ul', { cls: 'links' }, c.list) : null));
  const rest = el('section', { cls: 'rest', 'aria-label': 'Also this day' }, ['spark', 'mm', 'ember'].filter(k => k !== on).map(k => { const r = cards[k];
    return el('article', { cls: 'row k-' + k, id: 'card-' + k }, shot(r, 'thumb'),
      el('div', {}, el('p', { cls: 'when' }, el('b', {}, r.time), ' ', r.name, live === k && el('span', { cls: 'now' }, 'Now')), el('h3', {}, r.title),
        el('div', { cls: 'row-acts' }, r.url && grade != null ? btn('Present', 'play', r.url, { 'aria-label': 'Present ' + r.name }) : null,
          el('button', { type: 'button', cls: 'more', 'data-k': 'm' + k, onclick: () => { lead = k; renderToday(); $('.lead').scrollIntoView({ block: 'nearest' }); $(`[data-k="p${k}"]`).focus({ preventScroll: true }); } }, r.url && grade != null ? MORE[k] : k === 'mm' && cy ? 'See the run of show' : r.url ? 'Choose your grade band' : 'Open')))); }));

  const links = [];
  if (grade != null) {
    const addPdf = (kind, re, label) => { const x = forGrade(d[kind], grade), a = x && linkIn(x.cell, re); if (!a) return;
      const u = href(a).split('#')[0].replace('.html', kind === 'spark' ? '-student-pages.pdf' : '-reflection-slips.pdf');
      if ($$('a', d[kind].sec).some(z => href(z) === u)) links.push(line(label, 'file-pdf', u)); };
    addPdf('spark', /morning-spark-/, 'Morning Spark student pages, whole week'); addPdf('ember', /ember-/, 'Ember reflection slips, whole week');
    const mb = forGrade(d.mm || days[[...w.days].find(k => days[k].mm)]?.mm, grade), key = mb && (href(linkIn(mb.cell, /./))?.match(/lesson-\d+-(\w+)\.html/) || [])[1];
    const p = key && w.mm && linkIn(w.mm.sec, new RegExp('printables-' + key + '\\.html')); if (p) links.push(line('Morning Meeting print toolkit, whole week', 'print', href(p).split('#')[0]));
  }
  const tg = w.spark && linkIn(w.spark.sec, /teacher-guide\.pdf/); if (tg) links.push(line('Spark and Ember teacher guide', 'file-pdf', href(tg)));
  const zip = w.spark && linkIn(w.spark.sec, /\.zip$/); if (zip) links.push(line('Every Spark and Ember file, one download', 'file-zipper', href(zip), { target: null, download: '' }));

  const tool = (cls, ic, title, text, fn) => el('button', { type: 'button', cls: 'tool ' + cls, onclick: fn }, icon(ic), el('b', {}, title), el('span', {}, text));
  root.replaceChildren(...[
    el('section', { cls: 'hero', 'aria-label': 'Choose your day' },
      el('div', { cls: 'hero-top' },
        el('div', {}, el('p', { cls: 'status', role: 'status' }, status && el('span', {}, status), ' ', el('b', {}, longDay(pick))), el('div', { cls: 'weekpick' }, sel, icon('chevron-down'))),
        dayRow),
      grade == null ? el('div', { cls: 'askgrade' }, el('p', {}, el('b', {}, 'Which grade do you teach?'), ' This device remembers it.'), gradeSeg()) : null,
      match),
    stageCard, rest,
    el('section', { cls: 'tools', 'aria-label': 'Live classroom tools' }, el('h2', {}, 'Tools for the projector'), el('div', { cls: 'toolrow' },
      tool('', 'stopwatch', 'Run the meeting', 'Six phases, 15 minutes, on the projector', openTimer),
      tool('', 'comments', 'Pick a share prompt', 'By value and grade, big enough to read', openPrompts),
      tool('', 'chalkboard', 'Make a message board', 'Type it once and project it', openBoard),
      tool('', 'users-gear', 'Rehearse a scenario', 'Decide what you would say, then check', () => drill()))),
    links.length ? el('section', { cls: 'prep' }, el('div', {}, el('h2', {}, 'Print and prep the week'), el('p', {}, `${weekTitle(w)}, ${fmt([...w.days].sort()[0], { month: 'long', day: 'numeric' })} to ${fmt([...w.days].sort().pop(), { month: 'long', day: 'numeric' })}`), offlineBtn(w)), el('ul', { cls: 'links' }, links)) : null
  ].filter(Boolean));
  if (focus) $(`[data-k="${focus}"]`, root)?.focus();
}
function setGrade(g) {
  grade = g; store.set('grade', g == null ? null : String(g));
  $('#grade-chip').textContent = chipText(g);
  applyGrade(); renderToday();
}

/* ---------- save a week for days the wifi drops ---------- */
const canSave = 'serviceWorker' in navigator && 'caches' in window && /^https?:$/.test(location.protocol) && window.top === window;
function offlineBtn(w) {
  if (!canSave || grade == null) return null;
  const msg = el('span', { role: 'status', cls: 'savemsg' });
  return el('div', {}, el('button', { type: 'button', cls: 'ghost', onclick: async ev => {
    const b = ev.currentTarget; b.disabled = true; msg.textContent = 'Saving…';
    const urls = new Set(['./', 'index.html']);
    for (const k of w.days) for (const kind of ['spark', 'mm', 'ember']) {
      const x = forGrade(days[k][kind], grade); if (x) $$('a', x.cell).map(href).filter(u => /^\.\/resources\/(week|spark-ember)/.test(u)).forEach(u => urls.add(u.split('#')[0]));
    }
    try {
      const c = await caches.open('mm-week'); let bad = 0;
      const grab = async u => { const r = await fetch(u); if (!r.ok) throw 0; await c.put(u, r.clone()); return r; };
      await Promise.all([...urls].map(async u => { try {
        const r = await grab(u), abs = r.url;
        if (!/html/.test(r.headers.get('content-type')) || u === './' || u === 'index.html') return;
        const refs = [...(await r.text()).matchAll(/\b(?:src|href)="([^"#?:{}]+\.(?:css|js|svg|png|jpe?g|webp|woff2?))"/g)].map(m => new URL(m[1], abs).href);
        await Promise.all([...new Set(refs)].map(x => grab(x).catch(() => bad++)));
      } catch { bad++; } }));
      msg.textContent = bad ? `Saved, except ${bad} file${bad > 1 ? 's' : ''}. Try again on a stronger connection.` : 'Saved in this browser. Videos still need the internet.';
    } catch { msg.textContent = 'This browser could not save the week. Use the ZIP download instead.'; }
    b.disabled = false;
  } }, icon('cloud-arrow-down'), 'Save this week for offline'), msg);
}
if (canSave) navigator.serviceWorker.register('sw.js').catch(() => {});

/* ---------- library tabs: newest week open, earlier weeks folded, one grade at a time ---------- */
function openWeek(body, open) { body.hidden = !open; body.previousElementSibling.setAttribute('aria-expanded', String(open)); }
['morning-spark', 'instructional-units', 'ember'].forEach(id => {
  const secs = $$('#' + id + ' section').filter(s => $('table', s) || $('h2', s)).filter(s => s.getAttribute('aria-labelledby') !== 'spark-guide-title');
  secs.forEach((s, i) => {
    if (!i) return;
    const h = $('h2', s), eyebrow = clean(h?.previousElementSibling?.textContent);
    const body = el('div', { cls: 'wk', hidden: true, id: 'wk-' + id + '-' + i }); s.before(el('div', { cls: 'fold' }));
    const f = s.previousElementSibling;
    if (i === 1) f.before(el('h2', { cls: 'earlier' }, 'Earlier lessons'));
    f.append(el('button', { type: 'button', cls: 'foldbtn', 'aria-expanded': 'false', 'aria-controls': body.id, onclick: () => openWeek(body, body.hidden) },
      el('span', {}, el('b', {}, clean(h?.textContent) || 'Lessons'), el('small', {}, eyebrow.replace(/^Dismissal · /, '').split(' · Four grade')[0])), icon('chevron-down')), body);
    body.append(s);
  });
});
const bandTables = $$('.tab-content table').map(t => ({ t, cols: [...t.rows[0].cells].map(c => band(c.textContent)) })).filter(x => x.cols.filter(Boolean).length > 1);
bandTables.forEach(({ t }) => { t.classList.add('bt'); const heads = [...t.rows[0].cells].map(c => clean(c.textContent)); [...t.rows].slice(1).forEach(r => { let i = 0; [...r.cells].forEach(c => { c.dataset.l = c.colSpan > 1 ? '' : heads[i] || ''; c.classList.toggle('deck', !!band(heads[i] || '')); i += c.colSpan; }); }); });
const bandCards = $$('#morning-spark section h3, #ember section h3, #instructional-units section h3').map(h => ({ a: h.closest('article') || h.closest('.grid > *'), b: band(h.textContent) })).filter(x => x.a && x.b);
/* the unit tables link the K–2 script on every row; send a chosen grade to its own */
const guides = $$('#instructional-units table a[href$="-k2"]').filter(a => /teacher-guide\.html#day-\d-k2$/.test(href(a))).map(a => ({ a, was: href(a) }));
let showAll = false;
function applyGrade() {
  const on = grade != null && !showAll;
  bandTables.forEach(({ t, cols }) => { const has = cols.some(b => covers(b, grade)); [...t.rows].forEach(r => { if (r.cells.length === cols.length) [...r.cells].forEach((c, i) => c.classList.toggle('offband', on && has && !!cols[i] && !covers(cols[i], grade))); }); });
  bandCards.forEach(({ a, b }) => a.classList.toggle('offband', on && !covers(b, grade)));
  guides.forEach(({ a, was }) => a.setAttribute('href', on && grade > 2 ? was.replace(/-k2$/, grade > 5 ? '-68' : '-35') : was));
  $$('.gradebar').forEach(g => {
    g.replaceChildren(grade == null ? el('span', {}, 'Showing every grade band.') : el('span', {}, on ? `Showing ${gName(grade)} only.` : 'Showing every grade band.'),
      el('button', { type: 'button', onclick: () => { if (grade == null) gradePop(true); else { showAll = !showAll; applyGrade(); } } }, grade == null ? 'Pick your grade' : on ? 'Show all grades' : `Show ${gName(grade)} only`));
  });
}
const sysCards = $$('#systems article .grid > div').map(a => ({ a, b: band(a.firstElementChild?.textContent) })).filter(x => x.b); bandCards.push(...sysCards);
['morning-spark', 'instructional-units', 'ember', 'culture-camp', 'systems'].forEach(id => $('#' + id + ' section').before(el('div', { cls: 'gradebar' })));
$('#systems section').before(el('nav', { cls: 'jump', 'aria-label': 'Jump to a system or procedure' }, $$('#systems article').map(a => el('a', { href: '#' + a.id, onclick: e => { e.preventDefault(); a.scrollIntoView({ block: 'start', behavior: 'smooth' }); } }, clean($('h3', a).textContent)))));

/* ---------- search ---------- */
const TOPICS = [['00-our-morning-meeting', 'Our Morning Meeting', 'relax breathe start here'], ['01-naming-my-feelings', 'Naming My Feelings', 'emotions mad sad'], ['02-calm-corner', 'Calm Corner', 'break upset regulate'], ['03-belly-breathing', 'Belly Breathing', 'calm regulate'], ['04-asking-for-a-break', 'Asking for a Break', 'running out leaving elopement'], ['05-grown-up-attention', 'Getting Grown-Up Attention', 'calling out interrupting'], ['06-fixing-it', 'Fixing It', 'repair sorry apology'], ['07-gentle-hands', 'Gentle Hands', 'hitting fighting pushing peers'], ['08-gentle-hands-grown-ups', 'Gentle Hands With Grown-Ups', 'hitting teacher'], ['09-things-stay-safe', 'Things Stay Safe', 'throwing objects'], ['10-school-words', 'School Words', 'profanity cursing language'], ['11-right-size-voice', 'Right-Size Voice', 'screaming yelling loud noise']];
let index = null;
function buildIndex() {
  const out = [], add = (t, s, kw, go, w = 0) => out.push({ t, s, kw: (t + ' ' + s + ' ' + kw).toLowerCase(), tl: t.toLowerCase(), go, w });
  for (const [id, t] of Object.entries(titles)) add(t, 'Page', /morning-spark|instructional|ember|today/.test(id) ? '' : clean($('#' + id).textContent).slice(0, 3000), () => switchTab(id), 3);
  add('Run the meeting timer', 'Live tool', '15 minute countdown clock projector phases', openTimer, 3); add('Share prompt picker', 'Live tool', 'question random projector', openPrompts, 3);
  add('Message board maker', 'Live tool', 'project display', openBoard, 3); add('Rehearse a scenario', 'Live tool', 'practice random warm demander', () => drill(), 3);
  for (const k of dayKeys) {
    const d = days[k], when = fmt(k, { month: 'short', day: 'numeric' }), go = () => { switchTab('today'); choose(k); };
    if (d.mm) add(d.mm.lesson, `Morning Meeting, ${when}`, d.mm.title, go, 1);
    if (d.spark) add(`${d.spark.format}: ${d.spark.title}`, `Morning Spark, ${when}`, clean(d.spark.row.textContent), go);
    if (d.ember) d.ember.bands.forEach(b => { const v = linkIn(b.cell, /youtu/); if (v) add(clean(v.textContent), `Ember video, ${b.label}, ${when}`, clean(b.cell.textContent), go, -1); });
  }
  $$('#systems article').forEach(a => add(clean($('h3', a).textContent), 'System or procedure', clean(a.textContent), () => { switchTab('systems'); reveal(a); }, 2));
  $$('#scenario-bank [onclick]').forEach(c => { const h = clean($('h3', c)?.textContent); if (h) add(h, 'Scenario', clean(c.textContent), () => { switchTab('scenario-bank'); c.click(); }, 1); });
  TOPICS.forEach(([slug, t, kw]) => add(t, 'K–2 SEL Toolkit', kw + ' lee tee', `./resources/k2-behavior-toolkit/${slug}/index.html`, 2));
  return out;
}
function find(q) {
  const ws = q.toLowerCase().split(/\s+/).filter(Boolean); if (!ws.length) return [];
  return index.map(it => { let s = it.w; for (const w of ws) { if (!it.kw.includes(w)) return null; s += it.tl.startsWith(w) ? 9 : it.tl.includes(w) ? 6 : 1; } return { it, s }; }).filter(Boolean).sort((a, b) => b.s - a.s).slice(0, 30).map(x => x.it);
}
const dlg = $('#search'), inp = $('#search-in'), list = $('#search-out'); let sel = 0, hits = [];
function openSearch() { index ||= buildIndex(); menu(false); if (!dlg.open) dlg.showModal(); inp.value = ''; paint(); inp.focus(); }
function paint() {
  const q = inp.value.trim(); sel = 0;
  hits = q ? find(q) : index.filter(i => i.s === 'Live tool').concat(['Morning Entry', 'Dismissal'].flatMap(t => index.filter(i => i.t === t && /System/.test(i.s))));
  list.replaceChildren(...hits.map((h, i) => el('li', {}, el('button', { type: 'button', cls: i ? '' : 'sel', onclick: () => take(h) }, el('b', {}, h.t), el('span', {}, h.s)))));
  $('#search-n').textContent = q ? (hits.length ? `${hits.length === 30 ? 'Top 30' : hits.length} result${hits.length > 1 ? 's' : ''}` : 'Nothing matches. Try one word, such as hallway, breathing, or respect.') : 'Common places to start';
}
function take(h) { dlg.close(); if (typeof h.go === 'string') el('a', { href: h.go, target: '_blank', rel: 'noopener' }).click(); else h.go(); }
inp.addEventListener('input', paint);
dlg.addEventListener('keydown', e => {
  if (e.key === 'Enter' && e.target === inp && hits[sel]) { e.preventDefault(); take(hits[sel]); }
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); if (!hits.length) return; sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + hits.length) % hits.length; $$('button', list).forEach((b, i) => { b.classList.toggle('sel', i === sel); if (i === sel) b.scrollIntoView({ block: 'nearest' }); }); }
});
dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });

/* ---------- the projector stage, shared by the live tools ---------- */
const stage = $('#stage'), stageBody = $('#stage-body'); let onStageClose = null, opener = null;
function openStage(cls, ...kids) { opener = document.activeElement; stage.className = cls; stageBody.replaceChildren(...kids); if (!stage.open) stage.showModal(); }
stage.addEventListener('close', () => { onStageClose?.(); onStageClose = null; if (document.fullscreenElement) document.exitFullscreen().catch(() => {}); opener?.isConnected && opener.focus(); });
$('#stage-x').addEventListener('click', () => stage.close());
$('#stage-full').addEventListener('click', () => { document.fullscreenElement ? document.exitFullscreen() : stage.requestFullscreen?.().catch(() => {}); });

/* Meeting timer */
const PH = [['Regulate', 2, 'Breathe together.', 'Lead the breathing. Model a calm posture.'], ['Orient', 2, 'Know today’s value and goal.', 'State the value and objective. Connect to yesterday.'], ['Connect', 3, 'Share, listen, or pass.', 'Present the share prompt. Protect every voice.'], ['Practice', 3, 'Try the move with a partner.', 'Model the move, then walk and note evidence for Cypher.'], ['Commit', 3, 'Say it: “I will…”', 'Invite commitments and record them.'], ['Transition', 2, 'Move with purpose. Ready to learn.', 'Give the signal. Connect to the first lesson.']];
function openTimer() {
  let i = 0, left = PH[0][1] * 60, end = 0, run = false, sound = store.get('sound') !== 'off', ac = null, lock = null, done = false;
  const name = el('h2', {}), say = el('p', { cls: 'say' }), clock = el('div', { cls: 'clock', role: 'timer' }), cue = el('p', { cls: 'cue' }), live = el('p', { cls: 'sr', role: 'status' });
  const bar = el('div', { cls: 'match lit', 'aria-hidden': 'true' }, el('div', { cls: 'stick' }, el('i', { cls: 'head' }), el('i', { cls: 'char' }), el('i', { cls: 'flame' })));
  const steps = el('ol', { cls: 'steps' }, PH.map((p, j) => el('li', {}, el('button', { type: 'button', onclick: () => go(j) }, p[0], el('small', {}, p[1] + ' min')))));
  const ring = () => { if (!sound || !ac) return; [523, 784].forEach((f, j) => { const o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime + j * .22; o.frequency.value = f; g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(.16, t + .03); g.gain.exponentialRampToValueAtTime(.0001, t + 1.1); o.connect(g).connect(ac.destination); o.start(t); o.stop(t + 1.2); }); };
  const go = j => { i = Math.max(0, Math.min(PH.length - 1, j)); done = false; left = PH[i][1] * 60; end = Date.now() + left * 1000; live.textContent = `${PH[i][0]}, ${PH[i][1]} minutes`; draw(); };
  const play = b('Start', 'play', () => {
    if (done) go(0);
    run = !run;
    if (run) { end = Date.now() + left * 1000; try { ac ||= new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); } catch { /* no audio */ } navigator.wakeLock?.request('screen').then(l => { if (stage.open) lock = l; else l.release(); }).catch(() => {}); }
    draw();
  }, 'main');
  const snd = b('', 'bell', () => { sound = !sound; store.set('sound', sound ? 'on' : 'off'); draw(); });
  function b(t, ic, fn, cls = '') { return el('button', { type: 'button', cls: 'ctl ' + cls, onclick: fn }, icon(ic), el('span', {}, t)); }
  function draw() {
    const total = PH[i][1] * 60, before = PH.slice(0, i).reduce((s, p) => s + p[1] * 60, 0);
    name.textContent = done ? 'Ready to learn' : PH[i][0]; say.textContent = done ? 'Culture is practiced before pressure.' : PH[i][2]; cue.textContent = done ? '' : 'Teacher: ' + PH[i][3];
    const s = Math.max(0, Math.ceil(left)); clock.textContent = done ? '0:00' : `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
    bar.style.setProperty('--b', done ? '100%' : ((before + Math.max(0, total - left)) / 9) + '%'); bar.classList.toggle('out', done);
    $$('li', steps).forEach((l, j) => { l.className = done || j < i ? 'past' : j === i ? 'on' : ''; });
    play.replaceChildren(icon(run ? 'pause' : 'play'), el('span', {}, run ? 'Pause' : done ? 'Start again' : i || left < total ? 'Resume' : 'Start'));
    snd.replaceChildren(icon(sound ? 'bell' : 'bell-slash'), el('span', {}, sound ? 'Chime on' : 'Chime off')); snd.setAttribute('aria-pressed', String(sound));
  }
  const tick = setInterval(() => { if (!run) return; left = (end - Date.now()) / 1000; if (left <= 0) { ring(); if (i < PH.length - 1) go(i + 1); else { left = 0; run = false; done = true; live.textContent = 'Meeting complete'; } } draw(); }, 200);
  openStage('s-timer', steps, el('div', { cls: 'mid' }, name, clock, say), bar, cue, live, el('div', { cls: 'ctls' }, b('Back', 'backward-step', () => go(i - 1)), play, b('Next', 'forward-step', () => go(i + 1)), b('30 seconds', 'plus', () => { left += 30; end += 30000; done = false; draw(); }), snd));
  onStageClose = () => { clearInterval(tick); lock?.release?.().catch(() => {}); ac?.close?.().catch(() => {}); };
  draw(); play.focus();
}

/* Share prompts: the first in each list is the Playbook's own */
const VAL = ['Safe', 'Respectful', 'Responsible'], VI = ['shield-heart', 'handshake-simple', 'list-check'];
const PROMPTS = {
  'K–2': { Safe: ['What makes you feel safe in our classroom?', 'What can your hands do to be helpful today?', 'Who at school can you go to when you need help?', 'Show us a breath that helps your body feel calm.', 'What does a safe line look like?'], Respectful: ['How do you show respect with your words?', 'What is a kind way to ask for a turn?', 'How can your eyes and ears show someone you are listening?', 'What is something nice you could say to a classmate today?', 'How do you like to be greeted in the morning?'], Responsible: ['What is one classroom job you are responsible for?', 'What do you do first when you walk into our room?', 'What can you do when you spill or drop something?', 'What is one thing you can do all by yourself now?', 'How do you take care of our books and crayons?'] },
  '3–5': { Safe: ['Tell about a time you helped keep someone safe.', 'What is one thing that helps your body settle when you are frustrated?', 'What makes a hallway feel safe for younger students?', 'What could you say to a friend who is about to make an unsafe choice?', 'What helps our class feel safe enough to make mistakes?'], Respectful: ['When have you felt respected by a classmate?', 'How can you tell when someone is really listening to you?', 'What is a respectful way to say “I see it differently”?', 'How can you include someone who is standing alone?', 'What does respect sound like when you are upset?'], Responsible: ['Describe a time you completed a task when no one watched.', 'What is one thing you do to get ready to learn?', 'What do you do when you realize you made a mistake?', 'How can you help a partner without doing the work for them?', 'What is one habit you want to get better at this week?'] },
  '6–8': { Safe: ['What does safety mean to you beyond physical safety?', 'What tells you that a space is safe enough to be yourself?', 'How can someone step away from conflict and keep their dignity?', 'What is one way a bystander can help without making things worse?', 'What do adults here do that builds trust?'], Respectful: ['How can you disagree respectfully with someone’s opinion?', 'How does tone change the meaning of the same words?', 'What is the difference between respect and just being quiet?', 'When is it hardest to stay respectful, and what helps?', 'What does respect look like online?'], Responsible: ['How do you take responsibility for your learning?', 'What does it look like to own a mistake without excuses?', 'What is one commitment you kept recently? What helped you keep it?', 'Who counts on you, and how do you show up for them?', 'What would your future self thank you for doing today?'] }
};
const bandForGrade = () => grade == null || grade > 5 ? '6–8' : grade > 2 ? '3–5' : 'K–2';
const seg = (label, opts, val, fn) => el('div', { cls: 'seg', role: 'group', 'aria-label': label }, opts.map(o => el('button', { type: 'button', 'aria-pressed': String(o === val), onclick: () => fn(o) }, o)));
function openPrompts(start) {
  let b = grade == null ? 'K–2' : bandForGrade(), v = VAL.includes(start) ? start : 'Safe', n = 0;
  const wrap = el('div', { cls: 'fill' }); openStage('s-prompt', wrap);
  const draw = () => {
    const L = PROMPTS[b][v]; wrap.className = 'fill v-' + v.toLowerCase();
    wrap.replaceChildren(el('div', { cls: 'bar' }, seg('Value', VAL, v, x => { v = x; n = 0; draw(); }), seg('Grade band', Object.keys(PROMPTS), b, x => { b = x; n = 0; draw(); })),
      el('div', { cls: 'mid' }, icon(VI[VAL.indexOf(v)]), el('p', { cls: 'big', role: 'status' }, L[n]), el('p', { cls: 'say' }, 'You can share, or you can pass.')),
      el('div', { cls: 'ctls' }, el('button', { type: 'button', cls: 'ctl main', id: 'np', onclick: () => { n = (n + 1) % L.length; draw(); $('#np').focus(); } }, icon('shuffle'), 'Next prompt'), el('span', {}, `${n + 1} of ${L.length}`)));
  };
  draw();
}

/* Message board */
const BOARD = { Safe: ['What helps you feel safe at school?', 'Use calming breaths. Keep hands and feet to yourself.', 'Today I will keep myself and others safe by…'], Respectful: ['How do you show respect with your words?', 'Use body language to show you are listening.', 'I show respect by…'], Responsible: ['What do you do when you make a mistake?', 'Admit mistakes and repair them. “My bad, I’ll fix it.”', 'Today I will be responsible by…'] };
function openBoard() {
  let v = 'Safe', edited = store.get('board'); try { edited = edited && JSON.parse(edited); } catch { edited = null; }
  let f = edited?.f?.length === 3 && VAL.includes(edited.v) ? (v = edited.v, edited.f.map(String)) : [...BOARD[v]];
  const wrap = el('div', { cls: 'fill' }); openStage('s-board', wrap);
  const save = () => store.set('board', JSON.stringify({ v, f }));
  const draw = () => {
    wrap.className = 'fill v-' + v.toLowerCase();
    const block = (i, label) => el('label', { cls: 'blk b' + i }, el('span', {}, label), (() => { const t = el('textarea', { rows: 1, maxlength: 160, spellcheck: 'true' }); t.value = f[i]; const fit = () => { t.style.height = 'auto'; t.style.height = t.scrollHeight + 'px'; }; t.addEventListener('input', () => { f[i] = t.value; save(); fit(); }); requestAnimationFrame(fit); return t; })());
    wrap.replaceChildren(el('div', { cls: 'bar' }, seg('Value', VAL, v, x => { v = x; f = [...BOARD[v]]; save(); draw(); }), el('span', {}, 'Tap any words to change them. This device keeps your board.')),
      el('div', { cls: 'board' }, el('div', { cls: 'vname' }, icon(VI[VAL.indexOf(v)]), 'We are ' + v), block(0, 'Share prompt'), block(1, 'Practice move'), block(2, 'Commitment')));
  };
  draw();
}

/* ---------- scenarios ---------- */
const modal = $('#scenario-modal'); let modalFrom = null;
function openModal(title, id, rehearse) {
  modalFrom = document.activeElement; $('#modal-title').textContent = title;
  const body = $('#modal-body'); body.innerHTML = document.getElementById(id).innerHTML;
  if (rehearse) {
    const g = $('.grid', body); g.hidden = true; g.style.display = 'none';
    const r = el('button', { type: 'button', cls: 'mb-btn', onclick: () => { g.hidden = false; g.style.display = ''; r.remove(); } }, 'Show what lands');
    g.before(el('p', { cls: 'rehearse' }, 'Say your response out loud first. One sentence, calm voice.'), r);
  }
  $('#modal-again').hidden = !rehearse;
  modal.classList.add('open'); document.body.style.overflow = 'hidden'; $('#modal-x').focus();
}
function closeModal(e) {
  if (e && e.target !== modal) return;
  modal.classList.remove('open'); document.body.style.overflow = ''; modalFrom?.isConnected && modalFrom.focus();
}
const scen = $$('#scenario-bank [onclick^="openModal"]').map(c => (c.getAttribute('onclick').match(/openModal\('((?:[^'\\]|\\.)*)',\s*'([^']+)'/) || []).slice(1)).filter(x => x.length);
let bag = [];
function drill() { if (!bag.length) bag = [...scen].sort(() => Math.random() - .5); const [t, id] = bag.pop(); openModal(t.replace(/\\'/g, '’'), id, true); }
$('#modal-again').addEventListener('click', drill);
$$('#scenario-bank [onclick^="openModal"]').forEach(c => { c.tabIndex = 0; c.setAttribute('role', 'button'); c.addEventListener('keydown', e => { if (e.target === c && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); c.click(); } }); });
modal.addEventListener('keydown', e => {
  if (e.key !== 'Tab') return; const f = $$('button', modal).filter(b => b.offsetParent); const a = f[0], z = f[f.length - 1];
  if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
});

/* ---------- tool buttons inside the reference tabs ---------- */
const launch = (tab, label, ic, fn) => $('#' + tab + ' > div')?.append(el('button', { type: 'button', cls: 'go inline', onclick: fn }, icon(ic), label));
launch('run-of-show', 'Run the meeting on the projector', 'play', openTimer);
launch('share-prompts', 'Project a prompt', 'comments', () => openPrompts());
launch('message-board', 'Make and project a board', 'chalkboard', openBoard);
launch('scenario-bank', 'Rehearse one at random', 'shuffle', () => drill());

const copy = async (text, out) => { try { await navigator.clipboard.writeText(text); out.textContent = 'Copied.'; } catch { out.textContent = 'Copying is blocked here. Select the text instead.'; } };

/* Observation: a working form built from the indicator table */
{
  const t = $('#observation table'), rows = [...t.rows].slice(1).map(r => [clean(r.cells[0].textContent), clean(r.cells[1].textContent)]);
  let s = sess.get('obs') || { who: '', date: now().key, r: {} }; const out = el('span', { role: 'status', cls: 'savemsg' });
  const save = () => sess.set('obs', s);
  const summary = () => { const pick = m => rows.filter(([n]) => s.r[n]?.m === m).map(([n]) => `- ${n}${s.r[n].note ? ': ' + s.r[n].note : ''}`); const a = pick('s'), b = pick('g'), c = rows.filter(([n]) => s.r[n]?.note && !s.r[n].m).map(([n]) => `- ${n}: ${s.r[n].note}`);
    return [`Morning Meeting observation${s.who ? ', ' + s.who : ''}${s.date ? ', ' + longDay(s.date) : ''}`, a.length && '\nStrengths\n' + a.join('\n'), b.length && '\nGrowth\n' + b.join('\n'), c.length && '\nNotes\n' + c.join('\n')].filter(Boolean).join('\n'); };
  const form = el('form', { cls: 'obs', onsubmit: e => e.preventDefault() });
  const draw = () => form.replaceChildren(
    el('div', { cls: 'two' }, el('label', {}, 'Room or class', el('input', { type: 'text', id: 'obs-who', value: s.who, oninput: e => { s.who = e.target.value; save(); } })), el('label', {}, 'Date', el('input', { type: 'date', id: 'obs-date', value: s.date, oninput: e => { s.date = e.target.value; save(); } }))),
    ...rows.map(([n, look], i) => { const r = s.r[n] ||= {}; const mk = (m, l) => el('button', { type: 'button', cls: 'm-' + m, 'aria-pressed': String(r.m === m), onclick: e => { r.m = r.m === m ? null : m; save(); $$('button', e.currentTarget.parentNode).forEach(b => b.setAttribute('aria-pressed', String(b.classList.contains('m-' + r.m)))); } }, l);
      return el('fieldset', {}, el('legend', {}, n), el('p', {}, look), el('div', { cls: 'seg' }, mk('s', 'Strength'), mk('g', 'Growth')), el('input', { type: 'text', id: 'obs-n' + i, 'aria-label': n + ' evidence', placeholder: 'What did you see or hear?', value: r.note || '', oninput: e => { r.note = e.target.value; save(); } })); }),
    el('div', { cls: 'acts' }, el('button', { type: 'button', cls: 'go', onclick: () => copy(summary(), out) }, icon('copy'), 'Copy feedback summary'), el('button', { type: 'button', cls: 'ghost', onclick: () => print() }, icon('print'), 'Print'), el('button', { type: 'button', cls: 'ghost', onclick: () => { s = { who: '', date: now().key, r: {} }; save(); draw(); out.textContent = 'Cleared.'; } }, 'Start a new one'), out),
    el('p', { cls: 'fine' }, 'Notes stay in this browser tab and clear when it closes. Nothing is sent anywhere.'));
  draw(); (t.closest('.mb-card') || t.parentNode).replaceWith(form);
}
/* Participation tracker: follow-up comes from the conversion logic printed above it */
{
  const t = $('#data-tracking table'), out = el('span', { role: 'status', cls: 'savemsg' });
  const blank = () => ({ n: '', p: '', m: '', c: '' }); let s = sess.get('track') || Array.from({ length: 6 }, blank);
  const next = r => [r.m === '3' && 'Cypher nomination', r.c === '3' && 'Shout-Out Call', (r.p === '1' || r.m === '1') && 'Private Check-In or Growth Call'].filter(Boolean).join(', ');
  const save = () => sess.set('track', s), tb = t.tBodies[0];
  [...t.rows[0].cells].forEach((c, i) => c.textContent = ['Student initials', 'Present', 'Practiced move', 'Commitment', 'Follow-up'][i] ?? ''); t.rows[0].cells[5]?.remove();
  const draw = () => tb.replaceChildren(...s.map((r, i) => { const f = el('td', { cls: 'fu', 'data-l': 'Follow-up' }, next(r)); const pick = (k, l) => el('td', { 'data-l': l }, (() => { const x = el('select', { 'aria-label': `${l}, row ${i + 1}`, onchange: e => { r[k] = e.target.value; f.textContent = next(r); save(); } }, ['', '1', '2', '3'].map(o => el('option', { value: o }, o || '–'))); x.value = r[k]; return x; })());
    return el('tr', {}, el('td', { 'data-l': 'Student' }, el('input', { type: 'text', maxlength: 12, 'aria-label': `Student initials, row ${i + 1}`, value: r.n, oninput: e => { r.n = e.target.value; save(); } })), pick('p', 'Present'), pick('m', 'Practiced move'), pick('c', 'Commitment'), f); }));
  draw(); t.classList.add('track');
  t.parentNode.after(el('div', { cls: 'acts pad' }, el('button', { type: 'button', cls: 'go', onclick: () => copy([['Date', 'Student', 'Present', 'Practiced move', 'Commitment', 'Follow-up'], ...s.filter(r => r.n).map(r => [now().key, r.n, r.p, r.m, r.c, next(r)])].map(r => r.join('\t')).join('\n'), out) }, icon('copy'), 'Copy for a spreadsheet'), el('button', { type: 'button', cls: 'ghost', onclick: () => { s.push(blank()); save(); draw(); } }, icon('plus'), 'Add a row'), el('button', { type: 'button', cls: 'ghost', onclick: () => { s = Array.from({ length: 6 }, blank); save(); draw(); } }, 'Clear'), out),
    el('p', { cls: 'fine pad' }, 'Use initials. Entries stay in this browser tab and clear when it closes.'));
}

/* ---------- names the page markup calls ---------- */
window.switchTab = switchTab; window.openModal = (t, id) => openModal(t, id); window.closeModal = closeModal;
window.playOverviewVideo = () => { const v = $('#overview-video'); $('#overview-video-cover').classList.add('hidden'); $('#overview-video-stage').classList.remove('hidden'); v.controls = true; v.play()?.catch?.(() => {}); };
window.toggleLesson = (id, b) => { const c = document.getElementById(id), open = c.classList.toggle('hidden') === false; b.classList.toggle('is-open', open); b.setAttribute('aria-expanded', String(open)); b.replaceChildren(icon(open ? 'times' : 'bolt'), open ? ' Close script' : ' Take it live!'); };

$('#menu-btn').addEventListener('click', () => menu(!document.body.classList.contains('menu-open')));
$('#scrim').addEventListener('click', () => menu(false));
$$('[data-search]').forEach(b => b.addEventListener('click', openSearch));
$$('[data-tabgo]').forEach(b => b.addEventListener('click', () => switchTab(b.dataset.tabgo)));
const pop = el('div', { id: 'grade-pop', hidden: true, role: 'dialog', 'aria-label': 'Choose your grade' }), chip = $('#grade-chip');
$('.top').append(pop); chip.setAttribute('aria-expanded', 'false'); chip.setAttribute('aria-haspopup', 'dialog');
function gradePop(open) {
  pop.hidden = !open; chip.setAttribute('aria-expanded', String(open)); if (!open) return;
  const done = () => { gradePop(false); chip.focus(); };
  pop.replaceChildren(el('p', {}, 'Which grade do you teach?'), gradeSeg(done), grade == null ? '' : el('button', { type: 'button', cls: 'more', onclick: () => { setGrade(null); done(); } }, 'Show every grade band'));
  ($('[aria-pressed=true]', pop) || $('button', pop)).focus();
}
chip.addEventListener('click', () => gradePop(pop.hidden));
document.addEventListener('pointerdown', e => { if (!pop.hidden && !pop.contains(e.target) && !chip.contains(e.target)) gradePop(false); });
phone.addEventListener('change', renderToday);
document.addEventListener('keydown', e => {
  const typing = /INPUT|TEXTAREA|SELECT/.test(e.target.tagName);
  if ((e.key === 'k' && (e.metaKey || e.ctrlKey)) || (e.key === '/' && !typing && !stage.open)) { e.preventDefault(); if (!stage.open) openSearch(); }
  if (e.key === 'Escape') { if (!pop.hidden) { gradePop(false); chip.focus(); } else if (modal.classList.contains('open')) closeModal(); else menu(false); }
});
window.addEventListener('hashchange', fromHash); window.addEventListener('popstate', () => { if (!location.hash) switchTab('today', { push: false }); });

const n0 = now();
pick = days[n0.key] ? n0.key : dayKeys.find(k => k > n0.key) || (weekKeys.length ? [...weeks[weekKeys[weekKeys.length - 1]].days].sort()[0] : null);
$('#grade-chip').textContent = chipText(grade);
applyGrade(); renderToday();
if (!fromHash()) switchTab('today', { push: false });
let last = n0;
setInterval(() => {                                        // keep the match burning; roll over at midnight
  const n = now(); if (n.key !== last.key && days[n.key]) pick = n.key;
  if ((n.min !== last.min) && current === 'today' && !stage.open && !dlg.open && !$('#today-app').contains(document.activeElement)) renderToday();
  last = n;
}, 20000);
document.documentElement.classList.add('ready');
})();
