/* One Light engine. Slides are <section class="s">; [data-show="1-2"] parts appear on those beats of a slide. */
{
const $ = (q, r = document) => r.querySelector(q), $$ = (q, r = document) => [...r.querySelectorAll(q)];
const B = document.body, stage = $('#stage'), S = $$('.s', stage), RM = matchMedia('(prefers-reduced-motion:reduce)').matches;
const popup = /[?&]teach=1/.test(location.search), days = [...new Set(S.map(s => s.dataset.day).filter(Boolean))];
const mmss = t => Math.floor(t / 60) + ':' + String(Math.floor(t % 60)).padStart(2, '0');
const store = { get(k) { try { return localStorage.getItem(k) } catch (e) { return null } }, set(k, v) { try { localStorage.setItem(k, v) } catch (e) {} } };
let i = 0, beat = 0, t0 = 0, held = 0, paused = false, stops = [];
const cur = () => S[i];
const onLeave = f => stops.push(f);
const every = (ms, f) => { const h = setInterval(f, ms); onLeave(() => clearInterval(h)); return h };
const later = (ms, f) => { const h = setTimeout(f, ms); onLeave(() => clearTimeout(h)); return h };

/* ---- size */
function size() {
  const teach = popup || innerWidth < innerHeight * .95; B.classList.toggle('teach', teach);
  const W = teach ? B.clientWidth : innerWidth, k = teach ? W / 1600 : Math.min(innerWidth / 1600, innerHeight / 900);
  $('#view').style.height = teach ? 900 * k + 'px' : '';
  stage.style.transform = `translate(${(W - 1600 * k) / 2}px,${teach ? 0 : (innerHeight - 900 * k) / 2}px) scale(${k})`;
}
/* shrink type (never clip) when a week's copy runs long */
function fit(s) {
  $$('[data-fit]', s).forEach(e => { let k = 1; e.style.setProperty('--k', k);
    while (k > .5 && (e.scrollHeight > e.clientHeight + 1 || e.scrollWidth > e.clientWidth + 1)) e.style.setProperty('--k', k = +(k - .03).toFixed(2)) });
}

/* ---- beats and slides */
const top_ = s => +s.dataset.beats || 0;
function paint() {
  const s = cur(); s.dataset.beat = beat;
  $$('[data-show]', s).forEach(e => { const [a, b] = e.dataset.show.split('-'); e.classList.toggle('off', !(beat >= +a && beat <= (b === undefined ? +a : +(b || 99)))) });
  fit(s);
}
function show(n, b = 0, quiet) {
  stops.splice(0).forEach(f => f()); hush(); drums.stop();
  const same = n === i && cur().classList.contains('on');
  S.forEach((s, j) => s.classList.toggle('on', j === n)); i = n; beat = b;
  if (!same) { t0 = Date.now(); held = 0; paused = false }
  paint(); enter(cur()); marks(); tick();
  if (!quiet) tell();
}
function next() { if (beat < top_(cur())) { beat++; paint(); enter(cur(), true); tick(); tell() } else { const n = i + 1; if (n < S.length && S[n].dataset.day === cur().dataset.day) show(n) } }
function prev() { if (beat > 0) show(i, beat - 1); else if (i > 0 && S[i - 1].dataset.day === cur().dataset.day) show(i - 1, top_(S[i - 1])) }
function goDay(d) { const n = S.findIndex(s => s.dataset.day === d); if (n < 0) return; try { history.replaceState(null, '', '#' + d) } catch (e) {} show(n) }

/* ---- teacher window stays in step with the projector */
let ch = null; try { ch = new BroadcastChannel('one-light:' + location.pathname) } catch (e) {}
const tell = () => ch && ch.postMessage({ i, beat });
if (ch) ch.onmessage = e => { if (e.data.hello) return tell(); if (e.data.i !== i || e.data.beat !== beat) show(e.data.i, e.data.beat, true) };

/* ---- the line of light */
const track = $('.track'), spark = $('.mk'), segs = $$('.seg', track), clock = $('.line .time');
const MODE = B.dataset.mode;
function marks() {
  $$('.days button').forEach(b => b.classList.toggle('cur', b.dataset.go === cur().dataset.day));
  $$('.nb').forEach(n => n.hidden = +n.dataset.n !== i);
  const up = S[i + 1]; const u = $('#up'); if (u) u.textContent = up && up.dataset.day === cur().dataset.day ? 'Next: ' + up.getAttribute('aria-label') : 'Last slide of the ' + (days.length ? 'day' : 'meeting');
}
const elapsed = () => ((paused || Date.now()) - t0 - held) / 1000;
function tick() {
  const s = cur(); let txt = '', sub = '', over = false;
  if (MODE === 'mm') {
    const dur = +s.dataset.min * 60 || 0, ph = s.dataset.ph, from = (+s.dataset.from || 0) * 60, el = dur ? Math.min(elapsed(), dur) : 0;
    let past = true;
    segs.forEach(g => { const on = g.dataset.ph === ph, m = +g.dataset.min * 60; if (on) past = false;
      const p = on ? Math.min(1, (from + el) / m) : past && ph !== 'Welcome' ? 1 : 0;
      g.classList.toggle('on', on); g.classList.toggle('did', !on && p === 1); g.style.setProperty('--p', p);
      if (on) spark.style.left = g.offsetLeft + g.offsetWidth * p + 'px' });
    if (ph === 'Welcome') spark.style.left = '0px';
    if (dur) { const left = dur - elapsed(); over = left <= 0; txt = over ? 'Wrap up' : mmss(left + .9); sub = over ? 'Cierra' : paused ? 'Paused · Pausa' : '' } else { txt = '15:00'; sub = 'Ready · Listos' }
    if (s.dataset.parts) { const e = elapsed(), k = e < 30 ? 0 : e < 150 ? 1 : 2; $$('.parts div', s).forEach((d, j) => d.classList.toggle('on', j === k)); const b = $('.big', s); if (b) b.textContent = over ? '0:00' : mmss(dur - e + .9) }
  } else {
    const d = new Date(), m = d.getHours() * 60 + d.getMinutes() + d.getSeconds() / 60, A = 435, Z = 465, live = m >= A && m <= Z;
    const p = live ? (m - A) / (Z - A) : s.dataset.kind === 'do' ? 0 : s.dataset.kind === 'reveal' ? .8 : 1;
    segs[0].style.setProperty('--p', p); spark.style.left = p * segs[0].offsetWidth + 'px';
    if (live) { const stop = m < 457; const left = (stop ? 457 : Z) - m; txt = Math.ceil(left) + ' min'; sub = stop ? 'until announcements' : 'until Meeting' }
    else { txt = ((d.getHours() + 11) % 12 + 1) + ':' + String(d.getMinutes()).padStart(2, '0'); sub = '' }
  }
  clock.classList.toggle('over', over); clock.firstChild.textContent = txt; clock.lastChild.textContent = sub;
  const o = $('#desk output'); if (o) o.textContent = txt;
}
clock.onclick = () => { if (MODE !== 'mm') return; if (paused) { held += Date.now() - paused; paused = false } else paused = Date.now(); tick() };
setInterval(tick, 500);

/* ---- what a slide does when it opens */
function enter(s, stepped) {
  if (s.classList.contains('breath')) { if (stepped) stops.splice(0).forEach(f => f()); breathe(s) }
  const duo = $('.duo', s); if (duo && beat === 1) partners(duo);
  const z = $('[data-zoom]', s); if (z && !(stepped && beat > 0)) zoom(z, s); else if (z && beat > 0) { cancelAnimationFrame(z._raf); z.setAttribute('viewBox', z.dataset.to) }
}
function breathe(s) {
  const film = $('.film', s); if (film) return play(film, s);
  const cue = $('.cue', s), num = $('.num', s), dots = $$('.rounds i', s);
  const put = (en, es) => { cue.firstElementChild.textContent = en; cue.lastElementChild.textContent = es };
  s.classList.remove('in');
  if (beat === 0) { dots.forEach(d => d.classList.remove('lit')); put('Get ready to breathe', 'Prepárate para respirar'); if (num) num.textContent = ''; return }
  if (beat >= 2) { dots.forEach(d => d.classList.add('lit')); put(s.dataset.end, s.dataset.endes); if (num) num.textContent = ''; return }
  let n = 0;
  const go = () => { const c = n % 8, r = Math.floor(n / 8); if (r > 2) { beat = 2; paint(); enter(s, true); return }
    s.classList.toggle('in', c < 4); if (c === 0) put('Breathe in', 'Inhala'); if (c === 4) put('Breathe out', 'Exhala'); if (num) num.textContent = c % 4 + 1;
    dots.forEach((d, j) => d.classList.toggle('lit', j < r || (j === r && c >= 4))); n++ };
  go(); every(1000, () => beat === 1 && go());
}
/* grades 6 to 8: the breathing film. If it cannot load, the slide says so and the teacher leads the breaths */
function play(v, s) {
  const cue = $('.cue', s), put = (en, es) => { cue.firstElementChild.textContent = en; cue.lastElementChild.textContent = es };
  s.classList.toggle('rolling', beat === 1);
  if (beat === 0) { v.pause(); try { v.currentTime = 0 } catch (e) {} v.load(); put('Get ready to breathe', 'Prepárate para respirar'); return }
  if (beat >= 2) { v.pause(); v.load(); put(s.dataset.end, s.dataset.endes); return }
  const slow = () => { s.classList.remove('rolling'); put('Breathe in slowly. Breathe out slowly.', 'Inhala despacio. Exhala despacio.') };
  v.muted = popup; v.onended = () => { if (cur() === s && beat === 1) { beat = 2; paint(); enter(s, true); tell() } }; v.onerror = slow;
  onLeave(() => { v.pause(); v.onended = v.onerror = null });
  v.play().catch(() => { v.muted = true; v.play().catch(e => { if (e.name !== 'AbortError') slow() }) });
}
function partners(d) {
  const P = [...d.children], st = Date.now();
  const f = () => { const e = (Date.now() - st) / 1000; const k = e < 30 ? 0 : 1; d.classList.toggle('go', e < 60);
    P.forEach((p, j) => { p.classList.toggle('now', j === k); $('.t i', p).style.transform = `scaleX(${Math.max(0, Math.min(1, 1 - (e - j * 30) / 30))})` }) };
  f(); every(250, f);
}
function zoom(svg, s) {
  const a = svg.dataset.from.split(' ').map(Number), b = svg.dataset.to.split(' ').map(Number); svg.setAttribute('viewBox', svg.dataset.from);
  if (s.dataset.kind !== 'reveal') return;
  const end = () => { svg.setAttribute('viewBox', svg.dataset.to); if (beat === 0 && cur() === s) { beat = 1; paint() } };
  if (RM) return end();
  const st = performance.now(); const f = n => { const p = Math.max(0, Math.min(1, (n - st - 1200) / 7000)), t = p * p * (3 - 2 * p); svg.setAttribute('viewBox', a.map((v, k) => v + (b[k] - v) * t).join(' ')); if (p < 1) svg._raf = requestAnimationFrame(f); else end() };
  svg._raf = requestAnimationFrame(f); onLeave(() => cancelAnimationFrame(svg._raf));
}

/* ---- video plays on the slide; where embedding is blocked the button is an ordinary link */
const embeds = /github\.io$|localhost|127\.0\.0\.1/.test(location.hostname);
$$('.vid .play').forEach(a => a.addEventListener('click', e => { if (!embeds) return; e.preventDefault(); const v = a.closest('.vid'), s = a.closest('.s'), f = document.createElement('iframe');
  f.src = a.dataset.embed; f.title = a.getAttribute('aria-label'); f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true; v.append(f); s.classList.add('theater'); paused = false;
  const end = () => { f.remove(); s.classList.remove('theater') }; onLeave(end) }));

/* ---- the good morning video fills the slide, then hands back to it */
$$('.pill[data-film]').forEach(a => a.addEventListener('click', e => { e.preventDefault(); e.stopPropagation(); const s = a.closest('.s'); if ($('video.film', s)) return; const v = document.createElement('video');
  const end = () => { v.pause(); v.remove() }; v.className = 'film'; v.controls = true; v.playsInline = true; v.src = a.href; v.setAttribute('aria-label', 'Good morning video');
  v.onended = end; v.onerror = () => { if (v.isConnected) { end(); open(a.href, '_blank', 'noopener') } }; v.onclick = e => e.stopPropagation();
  v.onkeydown = e => { if (e.key === ' ') { e.preventDefault(); e.stopPropagation(); v.paused ? v.play() : v.pause() } else if (e.key === 'Escape') { e.stopPropagation(); end() } };
  s.append(v); onLeave(end); v.play().catch(() => {}); v.tabIndex = 0; v.focus() }));

/* ---- touch: light a word, choose A or B, build the sentence, vote */
$$('.goal .r button').forEach(b => b.onclick = () => b.classList.toggle('lit'));
$$('.ab button').forEach(b => b.onclick = () => { beat = Math.max(beat, 2); paint(); tell() });
$$('.mine').forEach(s => { const slot = $('.slot', s); $$('.bank button', s).forEach(b => b.onclick = () => { const t = b.dataset.w; slot.textContent = slot.textContent.trim() === t ? '\u00a0' : t; fit(s) }) });
$$('.vote button').forEach(b => { const o = $('span', b); b.onclick = () => o.textContent = +o.textContent + 1; b.oncontextmenu = e => { e.preventDefault(); o.textContent = Math.max(0, o.textContent - 1) } });
$$('.replay').forEach(b => b.onclick = e => { e.stopPropagation(); show(i, 0) });

/* ---- read aloud */
const T = 'speechSynthesis' in window && 'SpeechSynthesisUtterance' in window ? speechSynthesis : null; let talk = null;
function hush() { clearTimeout(talk); try { T && T.cancel() } catch (e) {} $$('.talking').forEach(b => b.classList.remove('talking')) }
function say(l, then) { const s = cur(), btn = $(`.btns [data-say=${l}]`); if (!T) return;
  const u = new SpeechSynthesisUtterance(s.dataset[l]), v = T.getVoices().find(v => (v.lang || '').startsWith(l)); if (v) u.voice = v; u.lang = v ? v.lang : l === 'es' ? 'es-US' : 'en-US'; u.rate = .85;
  btn.classList.add('talking'); u.onend = () => { btn.classList.remove('talking'); then && then() }; try { T.speak(u) } catch (e) {} }
$$('[data-say]').forEach(b => b.onclick = () => { const on = b.classList.contains('talking'); hush(); if (!on) say(b.dataset.say) });
const rep = $('#rep'); let repT;
if (rep) rep.onclick = () => { const on = rep.getAttribute('aria-pressed') !== 'true'; rep.setAttribute('aria-pressed', on); rep.textContent = 'Repeat aloud: ' + (on ? 'on' : 'off'); clearInterval(repT);
  const r = () => { if (cur().dataset.kind === 'do') { hush(); say('en', () => talk = setTimeout(() => say('es'), 700)) } }; if (on) { r(); repT = setInterval(r, 90000) } else hush() };

/* ---- the beat: call, response, everybody. Drums are made here, so there is nothing to load or license */
const drums = (() => { let ac, on = null;
  const noise = () => { const b = ac.createBuffer(1, ac.sampleRate * .3, ac.sampleRate), d = b.getChannelData(0); for (let k = 0; k < d.length; k++) d[k] = Math.random() * 2 - 1; return b }; let nb;
  const env = (n, t, v, d) => { const g = ac.createGain(); g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.001, t + d); n.connect(g).connect(ac.destination); n.start(t); n.stop(t + d) };
  const kick = t => { const o = ac.createOscillator(); o.frequency.setValueAtTime(130, t); o.frequency.exponentialRampToValueAtTime(44, t + .14); env(o, t, .95, .3) };
  const hiss = (t, f, v, d) => { const n = ac.createBufferSource(); n.buffer = nb; const h = ac.createBiquadFilter(); h.type = 'highpass'; h.frequency.value = f; n.connect(h); const g = ac.createGain(); g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.001, t + d); h.connect(g).connect(ac.destination); n.start(t); n.stop(t + d) };
  const bass = (t, f) => { const o = ac.createOscillator(); o.type = 'triangle'; o.frequency.value = f; env(o, t, .4, .32) };
  function stop() { if (!on) return; on.h.forEach(clearTimeout); on.box.classList.remove('beating'); $$('.wd', on.box).forEach(w => w.classList.remove('lit')); on.role.textContent = ''; on.lab.textContent = 'Start the beat'; on = null; if (ac) { ac.close(); ac = null } }
  function start(btn) { const box = btn.closest('[data-chant]'), lines = $$('[data-line]', box).map(l => $$('.wd', l)); stop();
    ac = new (window.AudioContext || window.webkitAudioContext)(); nb = noise(); const q = 60 / 88, h = []; on = { h, box, role: $('.role', box), lab: $('b', btn) }; on.lab.textContent = 'Stop';
    const seq = []; lines.forEach(l => seq.push(['Listen · Escucha', l], ['Your turn · Te toca', l])); seq.push(['Everybody · Todos', lines.flat()]);
    const len = seq.map(([, l]) => l.length > 9 ? 2 : 1); let bar = 1; const at0 = ac.currentTime + .12, total = 1 + len.reduce((a, b) => a + b, 0);
    for (let b = 0; b < total; b++) { const t = at0 + b * 4 * q; [0, 1.75, 2.5].forEach(x => kick(t + x * q)); [1, 3].forEach(x => { hiss(t + x * q, 1400, .5, .16) }); for (let x = 0; x < 8; x++) hiss(t + x * q / 2 + (x % 2 ? q * .08 : 0), 7500, x % 2 ? .1 : .18, .05); [[0, 55], [1.75, 55], [2.5, 65.4], [3.5, 49]].forEach(([x, f]) => bass(t + x * q, f)) }
    for (let x = 0; x < total * 4; x++) h.push(setTimeout(() => { btn.classList.remove('hit'); void btn.offsetWidth; btn.classList.add('hit') }, 120 + x * q * 1000));
    h.push(setTimeout(() => { on.role.textContent = 'Feel it · Siéntelo'; box.classList.add('beating') }, 120));
    seq.forEach(([r, l], k) => { const st = 120 + bar * 4 * q * 1000, dur = len[k] * 4 * q * 1000 * .86; bar += len[k];
      h.push(setTimeout(() => { on.role.textContent = r; $$('.wd', box).forEach(w => w.classList.remove('lit')) }, st)); l.forEach((w, m) => h.push(setTimeout(() => w.classList.add('lit'), st + dur * m / l.length))) });
    h.push(setTimeout(stop, 120 + total * 4 * q * 1000)) }
  return { stop, toggle(b) { on ? stop() : start(b) } } })();
$$('.beat').forEach(b => b.onclick = () => drums.toggle(b));

/* ---- controls */
const menu = $('#menu'), notes = $('#notes'), fsv = () => { try { document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen().catch(() => {}) } catch (e) {} };
const toggleNotes = () => notes.hidden = !notes.hidden;
$$('[data-do]').forEach(b => b.addEventListener('click', () => { const d = b.dataset.do; if (d !== 'menu') menu.hidden = true;
  ({ next, prev, menu: () => menu.hidden = !menu.hidden, notes: toggleNotes, full: fsv, all: overview, teach: () => { let w = null; try { w = open(location.pathname + '?teach=1' + location.hash, 'teach', 'width=460,height=820') } catch (e) {} if (!w) notes.hidden = false } })[d]() }));
$$('[data-go]').forEach(b => b.onclick = () => { menu.hidden = true; goDay(b.dataset.go) });
segs.forEach(g => g.dataset.ph && (g.onclick = () => show(S.findIndex(s => s.dataset.ph === g.dataset.ph))));
function overview() { let a = $('#all'); if (a) return a.remove(); a = document.createElement('div'); a.id = 'all'; let g, d;
  S.forEach((s, n) => { if (!g || s.dataset.day !== d) { d = s.dataset.day; const h = document.createElement('h3'); h.textContent = s.dataset.dayname || document.title; a.append(h); g = document.createElement('div'); g.className = 'g'; a.append(g) }
    const b = document.createElement('button'), w = document.createElement('div'), c = s.cloneNode(true); b.className = 'th'; b.setAttribute('aria-label', s.getAttribute('aria-label')); c.classList.remove('on'); $$('[data-show]', c).forEach(e => { const [x, y] = e.dataset.show.split('-'); e.classList.toggle('off', !(x === '0')) }); w.append(c); b.append(w); b.onclick = () => { a.remove(); show(n) }; g.append(b) });
  B.append(a); const sz = () => $$('.th', a).forEach(b => b.firstChild.style.transform = `scale(${b.clientWidth / 1600})`); sz(); addEventListener('resize', sz) }
addEventListener('keydown', e => { if (/INPUT|TEXTAREA/.test(e.target.tagName)) return; const k = e.key;
  if (k === 'ArrowRight' || k === 'PageDown' || (k === ' ' && e.target.tagName !== 'BUTTON')) { e.preventDefault(); next() } else if (k === 'ArrowLeft' || k === 'PageUp') { e.preventDefault(); prev() }
  else if (/^[1-5]$/.test(k) && days[k - 1]) goDay(days[k - 1]); else if (/^n$/i.test(k)) toggleNotes(); else if (/^o$/i.test(k)) overview(); else if (/^f$/i.test(k)) fsv(); else if (/^b$/i.test(k)) { const b = $('.beat', cur()); b && drums.toggle(b) } else if (k === 'Escape') { menu.hidden = true; $('#all') && $('#all').remove() } });
stage.addEventListener('click', e => { if (!menu.hidden && !e.target.closest('#menu,[data-do=menu]')) menu.hidden = true });
let tx = 0; $('#view').addEventListener('touchstart', e => tx = e.changedTouches[0].clientX, { passive: true });
$('#view').addEventListener('touchend', e => { const d = e.changedTouches[0].clientX - tx; if (Math.abs(d) > 60) d < 0 ? next() : prev() }, { passive: true });

/* ---- open on today */
let h = ''; try { h = location.hash.slice(1) } catch (e) {}
const wd = ['sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat'][new Date().getDay()];
const start = days.length ? S.findIndex(s => s.dataset.day === (days.includes(h) ? h : days.includes(wd) ? wd : days[0])) : /^\d+$/.test(h) ? Math.min(+h, S.length) - 1 : 0;
size(); show(Math.max(0, start), 0, true); if (popup && ch) ch.postMessage({ hello: 1 });
addEventListener('resize', () => { size(); fit(cur()) }); addEventListener('hashchange', () => { const d = location.hash.slice(1); if (days.includes(d) && d !== cur().dataset.day) goDay(d) });
if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { fit(cur()); tick() });
if (h === 'week') overview();
}
