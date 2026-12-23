#!/usr/bin/env python3
"""Add (or refresh) the Today launchpad on index.html. Safe to run again: it replaces its own blocks and touches nothing else.

Today reads the weekly tables already on the hub, so a new week appears by itself once its sections are added (WORKFLOW.md, step 4).
    python3 _build/weekly/builders/light/install_hub.py [index.html] [--open 2026-12-08]
"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rig
args = [x for x in sys.argv[1:] if not x.startswith('--') and not re.match(r'\d{4}-', x)]
HUB = args[0] if args else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'index.html')
OPEN = sys.argv[sys.argv.index('--open') + 1] if '--open' in sys.argv else ''
FL = '<path d="M70.5 2c-2.8 10.4-9.6 18.2-17.9 25.3C41.7 36.8 28.4 45.9 22.7 61.2c-6.6 17.7-2.4 36.8 11.4 48.9-3.1-7.9-3.3-16.4.6-23.9 3.2-6.2 8.6-10.4 13.7-15 .8 9.7-1.2 18.9 3.6 28 4.3 8.2 13 13.4 13.3 23.6 6.9-5.2 11-12.5 12.2-20.7 6.1 4.2 9.2 10.6 9.3 18.2 10.9-9.3 17.4-22.6 16.9-37.1-.6-17.9-11.6-31.2-19.5-46.3C90.9 26.4 87 13.9 70.5 2Z"/><path d="M11.5 96.8 2 116.2l21.5-9.2c-4.8-2.6-8.8-6.1-12-10.2Z"/>'
rays = ''.join(f'<path d="M200 230L{200+420*__import__("math").cos(a)-0:.0f} {230-420*__import__("math").sin(a):.0f} {200+420*__import__("math").cos(a+.14):.0f} {230-420*__import__("math").sin(a+.14):.0f}z" fill="#FFE68F"/>' for a in [x * .285 for x in range(0, 11)])
house = lambda x, w, h: f'<path d="M{x} {230-h}l{w/2} {-w*.4:.0f} {w/2} {w*.4:.0f}V230H{x}z" fill="#3A1730"/><rect x="{x+w*.2:.0f}" y="{240-h}" width="{w*.2:.0f}" height="{w*.24:.0f}" fill="#FFD34E"/><rect x="{x+w*.58:.0f}" y="{240-h}" width="{w*.2:.0f}" height="{w*.24:.0f}" fill="#FFD34E"/>'
ART = {
    'spark': f'<svg viewBox="0 0 400 230" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{rays}<circle cx="200" cy="230" r="112" fill="#E21C24"/><g fill="#FFD34E" transform="translate(164,140) scale(.6)">{FL}</g></svg>',
    'meet': '<svg viewBox="0 0 400 230" aria-hidden="true">' + ''.join(
        f'<circle cx="{x}" cy="{y}" r="39" fill="{c}"/><clipPath id="td{i}"><circle cx="{x}" cy="{y}" r="39"/></clipPath><g clip-path="url(#td{i})">{rig.face(x, y+3, .84, s, h, "open" if i%2 else "smile")}</g>' for i, (x, y, s, h, c) in enumerate(((60, 118, 0, 'puffs', '#FFD34E'), (126, 56, 3, 'curly', '#2B6CB0'), (274, 56, 2, 'hijab', '#BFE4F6'), (340, 118, 4, 'locs', '#1F8A8A'), (126, 180, 5, 'ponytail', '#F2A007'), (274, 180, 1, 'fade', '#FFD34E')))) + f'<g fill="#fff" transform="translate(164,64) scale(.6)">{FL}</g></svg>',
    'ember': '<svg viewBox="0 0 400 230" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="dk" x2="0" y2="1"><stop stop-color="#5A1C42"/><stop offset=".6" stop-color="#C2432F"/><stop offset="1" stop-color="#FF9A45"/></linearGradient></defs><rect width="400" height="230" fill="url(#dk)"/><circle cx="208" cy="168" r="52" fill="#FFF0B8"/>' + house(-8, 74, 66) + house(74, 60, 50) + house(142, 80, 74) + house(236, 58, 46) + house(300, 72, 62) + house(376, 60, 44) + '<rect y="206" width="400" height="24" fill="#26101F"/></svg>'}

CSS = '''<style id="today-css">
#today{--red:#E21C24;--sun:#FFD34E;--ink:#1D1817;--sky:#BFE4F6}
.td-top{display:flex;flex-wrap:wrap;gap:14px 28px;align-items:flex-end;margin-bottom:18px}
.td-top fieldset{border:0;padding:0;margin:0;min-width:0}
.td-top legend,.td-wk span{font:600 15px/1.2 Inter,sans-serif;color:#4A4A4A;margin-bottom:8px;display:block}
.td-g{display:flex;flex-wrap:wrap;gap:6px}
.td-g button,.td-d button{min-width:46px;height:46px;border-radius:12px;background:#fff;box-shadow:inset 0 0 0 2px #1d181722;font:600 19px/1 Oswald,sans-serif;color:var(--ink);padding:0 12px}
.td-g button[aria-pressed=true]{background:var(--ink);color:#fff}
.td-wk select{height:46px;border-radius:12px;border:2px solid #1d181722;background:#fff;font:500 16px Inter,sans-serif;padding:0 12px;max-width:100%}
.td-d{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:18px}
.td-d button{height:auto;padding:10px 16px;text-align:left}
.td-d button small{display:block;font:500 14px/1.3 Inter,sans-serif;margin-top:4px;opacity:.8}
.td-d button[aria-pressed=true]{background:var(--sun)}
.td-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-radius:22px;overflow:hidden}
.td-c{display:flex;flex-direction:column;position:relative;min-height:520px}
.td-c>svg{width:100%;height:190px;display:block;flex:none}
.td-c .in{padding:22px 24px 26px;display:flex;flex-direction:column;gap:12px;flex:1}
.td-c time{font:600 22px/1 Oswald,sans-serif}
.td-c h2{font:600 34px/1.05 Oswald,sans-serif;margin:0}
.td-c .t{font:700 20px/1.25 Inter,sans-serif;margin:0}
.td-c .q{font:400 16px/1.5 Inter,sans-serif;margin:0}
.td-c .go{margin-top:auto;display:flex;flex-direction:column;gap:8px;padding-top:12px}
.td-c a.open{border-radius:14px;padding:16px 20px;font:700 18px/1.2 Inter,sans-serif;text-decoration:none;text-align:center}
.td-c a.more{font:600 15px/1.35 Inter,sans-serif;text-decoration:underline;text-underline-offset:3px;padding:6px 0}
.td-spark{background:var(--sun);color:var(--ink)}.td-spark a.open{background:var(--ink);color:#fff}
.td-meet{background:var(--red);color:#fff}.td-meet a.open{background:#fff;color:var(--ink)}
.td-ember{background:#26101F;color:#fff}.td-ember a.open{background:#FF7A3C;color:var(--ink)}
.td-now{position:absolute;right:16px;top:16px;background:#fff;color:var(--ink);border-radius:30px;padding:9px 16px;font:700 15px/1 Inter,sans-serif}
.td-say{font:500 16px/1.5 Inter,sans-serif;margin:0 0 16px;color:#4A4A4A}
nav button.deliver-today{background:linear-gradient(90deg,#FFD34E,#FF9A45)!important;color:#1D1817!important}nav button.deliver-today i{color:#1D1817!important}nav button.deliver-today.deliver-on{box-shadow:0 0 0 3px #1D1817!important}
.wk-t{border:0;cursor:pointer;background:var(--mb-yellow);color:var(--ink);border-radius:50px;padding:11px 20px;font:600 14px/1.1 Inter,sans-serif;white-space:nowrap;margin:0 18px 18px}
.wk-shut>*:not(:first-child):not(.wk-t){display:none!important}.wk-shut>:first-child p{display:none}
#hub-menu{display:none}
@media(max-width:1000px){.td-3{grid-template-columns:1fr}.td-c{min-height:0}.td-c>svg{height:180px}}
@media(max-width:767px){
header{position:relative}#hub-menu{display:block;position:absolute;right:14px;top:50%;transform:translateY(-50%);background:var(--ink);color:#fff;border-radius:12px;min-height:46px;padding:0 18px;font:600 16px/1 Inter,sans-serif}
nav.w-64{position:fixed;left:0;top:0;bottom:0;z-index:60;width:min(320px,86vw);transform:translateX(-102%);transition:transform .25s;visibility:hidden}
body.hub-open nav.w-64{transform:none;visibility:visible;box-shadow:0 0 0 100vmax #0009}
main.p-8{padding:18px 14px}
main .max-w-5xl>div:first-child{margin-bottom:18px;gap:10px}main .max-w-5xl>div:first-child>h1:first-child,main .max-w-5xl>div:first-child>svg{display:none}
header .font-display:first-child{font-size:20px}.td-wk,.td-wk select{width:100%}.td-g{display:grid;grid-template-columns:repeat(9,1fr)}.td-g button{min-width:0;padding:0}.td-g,.td-top fieldset{width:100%}.td-d button{flex:1 1 28%;padding:9px 12px}
main .tab-content{overflow-wrap:anywhere}main table{display:block;overflow-x:auto;overflow-wrap:normal}main td,main th{min-width:150px}
}
@media(prefers-reduced-motion:reduce){nav.w-64{transition:none}}
</style>'''
NAV = '''<li id="today-nav"><button onclick="switchTab('today')" id="tab-btn-today" data-tone="today" class="nav-btn"><span class="flex items-center"><i class="fa-solid fa-sun w-5"></i> Today</span><i class="fa-solid fa-chevron-right text-[10px] opacity-0"></i></button></li>'''
card = lambda k, t, n: f'<article class="td-c td-{k}" data-c="{k}">{ART[k]}<span class="td-now" hidden>Up now</span><div class="in"><time>{t}</time><h2>{n}</h2><p class="t"></p><p class="q"></p><div class="go"></div></div></article>'
TAB = f'''<!--today--><div id="today" class="tab-content active" data-open="{OPEN}">
<div class="td-top"><fieldset><legend>Pick a grade</legend><div class="td-g">{"".join(f'<button type="button" aria-pressed="false" data-g="{g}">{g}</button>' for g in "K12345678")}</div></fieldset>
<label class="td-wk"><span>Week</span><select id="td-week"></select></label></div>
<div class="td-d" role="group" aria-label="Day"></div><p class="td-say" id="td-say" hidden></p>
<div class="td-3">{card("spark", "7:15", "Morning Spark")}{card("meet", "7:45", "Morning Meeting")}{card("ember", "2:05", "Ember")}</div></div><!--/today-->
'''
JS = '''<script id="today-js">
/* Today: reads the weekly tables on this page. Add a week to the Spark, Units and Ember tabs and it shows up here. */
{
const q=(s,r=document)=>r.querySelector(s),qa=(s,r=document)=>[...r.querySelectorAll(s)],T=document.getElementById('today');
const MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],D={},W=[];
const dateOf=(t,y)=>{const m=t.match(/(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (\\d{1,2})/);if(!m)return null;return `${y}-${String(MON.indexOf(m[1])+1).padStart(2,'0')}-${m[2].padStart(2,'0')}`};
const secs=(tab,p)=>qa(`#${tab} section[aria-labelledby]`).filter(s=>p.test(s.getAttribute('aria-labelledby')));
const each=(tab,p,f)=>secs(tab,p).forEach(s=>{const y=(s.textContent.match(/20\\d\\d/)||[new Date().getFullYear()])[0],title=q('h2',s).textContent.trim();qa('table tbody tr',s).forEach(r=>{const c=r.cells[0],k=c&&dateOf(c.textContent,y);if(k)f(D[k]??={k},r,title,s)})});
each('morning-spark',/^spark-week/,(d,r,t)=>{d.week=t;d.fmt=(r.cells[0].innerText||r.cells[0].textContent).replace(/.*\\d{1,2}/s,'').trim();d.sp={};qa('td',r).forEach(c=>{const a=q('a[href*="/morning-spark-"]',c),b=a&&a.href.match(/spark-(k1|23|45|68)\\.html/);if(b)d.sp[b[1]]={u:a.href,t:(q('p',c)||{}).textContent||''}})});
each('instructional-units',/^week\\d+-title/,(d,r,t)=>{d.week??=t;d.mt=r.cells[1].textContent.trim();d.mm={};d.lt=[];qa('a[href]',r).forEach(a=>{const b=a.href.match(/lesson-(\\d+)-(k2|35|68)\\.html/);if(b)d.mm[b[2]]={u:a.href,n:b[1]};if(/k2-behavior-toolkit\\//.test(a.href)&&!d.lt.length)d.lt.push([a.textContent.trim(),a.href])})});
each('ember',/^ember-week/,(d,r)=>{d.em={};qa('td',r).forEach(c=>{const a=q('a[href*="/ember-"]',c),v=q('a[href*="youtu"]',c),b=a&&a.href.match(/ember-(k1|23|45|68)\\.html/);if(b)d.em[b[1]]={u:a.href,v:v?v.textContent:'',t:(q('p',c)||{}).textContent||''}})});
const keys=Object.keys(D).filter(k=>D[k].sp||D[k].mm).sort(),wk=k=>{const d=new Date(k+'T12:00');d.setDate(d.getDate()-(d.getDay()+6)%7);return d.toLocaleDateString('en-CA')};
keys.forEach(k=>{const w=wk(k);(W.find(x=>x.w===w)||(W.push({w,k:[]}),W.at(-1))).k.push(k)});
const now=new Date(),today=now.toLocaleDateString('en-CA'),want=T.dataset.open;let g=null;try{g=localStorage.getItem('mb-grade')}catch(e){}g=g||'K';
let day=D[want]?want:D[today]?today:keys.find(k=>k>today)||keys.at(-1);
const nice=(k,o)=>new Date(k+'T12:00').toLocaleDateString('en-US',o),SP={K:'k1',1:'k1',2:'23',3:'23',4:'45',5:'45',6:'68',7:'68',8:'68'},MM={K:'k2',1:'k2',2:'k2',3:'35',4:'35',5:'35',6:'68',7:'68',8:'68'};
const link=(c,t,u)=>{const a=document.createElement('a');a.className=c;a.textContent=t;a.href=u;return a};
function card(k,t,p,links){const c=q(`[data-c=${k}]`,T);q('.t',c).textContent=t;q('.q',c).textContent=p;q('.go',c).replaceChildren(...links.filter(Boolean))}
function draw(){const d=D[day];if(!d)return;const s=d.sp&&d.sp[SP[g]],m=d.mm&&d.mm[MM[g]],e=d.em&&d.em[SP[g]];
qa('.td-g button',T).forEach(b=>b.setAttribute('aria-pressed',b.dataset.g===g));const w=W.find(x=>x.k.includes(day));q('#td-week').value=w.w;
q('.td-d',T).replaceChildren(...w.k.map(k=>{const b=document.createElement('button'),n=document.createElement('small');b.type='button';b.textContent=nice(k,{weekday:'long'});n.textContent=nice(k,{month:'short',day:'numeric'});b.append(n);b.setAttribute('aria-pressed',k===day);b.onclick=()=>{day=k;draw()};return b}));
const y=q('#td-say');y.hidden=day===today||!!want;y.textContent=y.hidden?'':'No deck is posted for today, '+nice(today,{weekday:'long',month:'long',day:'numeric'})+'. This is the '+(day>today?'next':'most recent')+' posted day.';
card('spark',s?d.fmt||'Arrival work':'Not posted for this day',s?s.t:'',s?[link('open','Open Morning Spark',s.u),link('more','Print student pages',s.u.replace(/\\.html.*/,'-student-pages.pdf'))]:[]);
card('meet',m?d.mt:/Fri/.test(nice(day,{weekday:'short'}))?'Friday Cypher':'Friday Cypher, or no lesson posted',m?'':'Cypher runs at the Morning Meeting time.',m?[link('open','Open Morning Meeting',m.u),MM[g]==='k2'&&d.lt.length?link('more',d.lt[0][0],d.lt[0][1]):null,link('more','Print the lesson page',m.u.replace(/lesson-(\\d+)-(\\w+)\\.html.*/,'printables-$2.html#day-$1')),link('more','Teacher script',m.u.replace(/lesson-(\\d+)-(\\w+)\\.html.*/,'teacher-guide.html#day-$1-$2'))]:[]);
card('ember',e?e.v:'Not posted for this day',e?e.t:'',e?[link('open','Open Ember',e.u),link('more','Print reflection slips',e.u.replace(/\\.html.*/,'-reflection-slips.pdf'))]:[]);
const h=now.getHours()+now.getMinutes()/60,u=day===today?h>=6&&h<7.7?'spark':h<8.2&&h>=7.7?'meet':h>=13.5&&h<14.6?'ember':'':'';qa('.td-now',T).forEach(n=>n.hidden=n.parentNode.dataset.c!==u)}
if(keys.length){q('#td-week').append(...[...W].reverse().map(w=>{const o=document.createElement('option');o.value=w.w;o.textContent=nice(w.k[0],{month:'short',day:'numeric'})+' to '+nice(w.k.at(-1),{month:'short',day:'numeric'})+': '+(D[w.k[0]].week||'');return o}));
q('#td-week').onchange=e=>{day=W.find(w=>w.w===e.target.value).k[0];draw()};qa('.td-g button',T).forEach(b=>b.onclick=()=>{g=b.dataset.g;try{localStorage.setItem('mb-grade',g)}catch(e){}draw()});draw()}
/* earlier weeks stay on the page, folded to their title */
[['morning-spark',/^spark-week/],['instructional-units',/^week\\d+-title/],['ember',/^ember-(week|title)/]].forEach(([t,p])=>secs(t,p).slice(1).forEach(s=>{s.classList.add('wk-shut');const b=document.createElement('button');b.type='button';b.className='wk-t';b.textContent='Open this week';b.setAttribute('aria-expanded','false');b.style.marginTop='18px';b.onclick=()=>{const c=s.classList.toggle('wk-shut');b.textContent=c?'Open this week':'Fold this week';b.setAttribute('aria-expanded',!c)};s.firstElementChild.after(b)}));
/* phone menu */
const b=document.createElement('button');b.id='hub-menu';b.type='button';b.textContent='Menu';b.setAttribute('aria-expanded','false');const set=o=>{document.body.classList.toggle('hub-open',o);b.setAttribute('aria-expanded',o)};b.onclick=e=>{e.stopPropagation();set(!document.body.classList.contains('hub-open'))};q('header>div,header').append(b);
document.addEventListener('click',e=>{if(!e.target.closest('nav.w-64')||e.target.closest('nav button,nav a'))set(false)});addEventListener('keydown',e=>e.key==='Escape'&&set(false));
}
</script>'''


def install(s):
    s = re.sub(r'<style id="today-css">.*?</style>\n?', '', s, flags=re.S); s = re.sub(r'<script id="today-js">.*?</script>\n?', '', s, flags=re.S)
    s = re.sub(r'<!--today-->.*?<!--/today-->\n', '', s, flags=re.S); s = re.sub(r'<li id="today-nav">.*?</li>\n?\s*', '', s, flags=re.S)
    def put(a, b):
        nonlocal s
        assert s.count(a) >= 1, f'hub changed: {a[:60]}'
        s = s.replace(a, b, 1)
    put('</head>', CSS + '\n</head>')
    put('<ul class="space-y-2 mb-8 deliver-list">', '<ul class="space-y-2 mb-8 deliver-list">\n                    ' + NAV)
    s = s.replace('<div id="overview" class="tab-content active">', '<div id="overview" class="tab-content">')
    i = s.index('<!-- 1. OVERVIEW TAB -->'); s = s[:i] + TAB + s[i:]
    if "'today':" not in s: s = re.sub(r"(const titles = \{)", r"\1\n            'today': 'Today',", s, count=1)
    assert "'today':" in s, 'titles map not found'
    put('</body>', JS + '\n</body>') if s.count('</body>') == 1 else None
    return s


if __name__ == '__main__':
    t = open(HUB, encoding='utf-8').read(); open(HUB, 'w', encoding='utf-8').write(install(t)); print('Today installed on', HUB)
