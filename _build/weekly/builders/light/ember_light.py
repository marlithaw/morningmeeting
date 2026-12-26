"""Ember board. The clock, steps, videos, practice mode, read-aloud and release rail are the approved Week 4 logic and markup;
only the composition is new. Dismissal wording, groups, times and order are never typed here: they come from that file."""
import re, json, html, os, shutil
import rig

INK = '#1D1817'
PACK = ('<svg viewBox="0 0 320 270" aria-hidden="true"><ellipse cx="160" cy="240" rx="96" ry="12" fill="#1d181733"/><path d="M118 62c0-46 84-46 84 0" fill="none" stroke="#8c1420" stroke-width="14"/><path d="M80 236V122c0-88 160-88 160 0v114q0 8-10 8H90q-10 0-10-8z" fill="#E21C24"/><path d="M160 54c50 0 80 24 80 68v114q0 8-10 8h-42c14-60 10-140-28-190z" fill="#B3121A"/><rect x="104" y="150" width="112" height="78" rx="16" fill="#FF7A3C"/><path d="M104 174h112" stroke="#8c1420" stroke-width="7"/><circle cx="160" cy="186" r="7" fill="#fff"/><path d="M98 118c4-26 16-38 34-44" stroke="#ff8d83" stroke-width="8" stroke-linecap="round" fill="none"/></svg>')
LAP = ('<svg viewBox="0 0 320 270" aria-hidden="true"><path d="M30 206h260v26H30z" fill="#A9743F"/><path d="M30 206h260v8H30z" fill="#C98F5C"/><path d="M62 190l22-66h118l16 66z" fill="#2B3440"/><path d="M84 124h118l3 12H80z" fill="#4C596A"/><path d="M58 190h164v14q0 4-6 4H64q-6 0-6-4z" fill="#1D1817"/><circle cx="143" cy="158" r="11" fill="#E21C24"/><g transform="translate(236,176) rotate(8)"><rect width="46" height="30" fill="#fff"/><path d="M7 9h30M7 17h22" stroke="#1d181766" stroke-width="3"/></g><path d="M226 200l52-52 9 9-52 52-13 4z" fill="#FFD34E"/><path d="M278 148l9 9 7-7-9-9z" fill="#E21C24"/></svg>')
SEAT = lambda: '<svg viewBox="0 0 320 270" aria-hidden="true"><g transform="translate(160,292) scale(1.18)">' + rig.head(-150, rig.SKIN[1], 'locs', 'smile') + '<path d="M-44 -30Q-48 -112 -14 -116 Q0 -104 14 -116 Q48 -112 44 -30Z" fill="#1F8A8A"/><path d="M14 -116Q48 -112 44 -30H14Q28 -80 14 -116Z" fill="#17686a"/></g><path d="M26 214h268v22H26z" fill="#A9743F"/><path d="M26 214h268v7H26z" fill="#C98F5C"/><path d="M50 236v34M270 236v34" stroke="#1D1817" stroke-width="10"/><ellipse cx="128" cy="210" rx="26" ry="10" fill="#98613A"/><ellipse cx="190" cy="210" rx="26" ry="10" fill="#7A4A2A"/></svg>'
BOOK = '<svg viewBox="0 0 200 160" aria-hidden="true"><path d="M100 40Q60 14 14 26v104q46-12 86 14 40-26 86-14V26q-46-12-86 14z" fill="#fff"/><path d="M100 40Q140 14 186 26v104q-46-12-86 14z" fill="#f0e4da"/><path d="M100 40v104" stroke="#1D1817" stroke-width="5"/><path d="M34 52q26-4 48 8M34 76q26-4 48 8M118 60q22-12 48-8M118 84q22-12 48-8" stroke="#E21C24" stroke-width="6" stroke-linecap="round" fill="none"/></svg>'
DRAW = '<svg viewBox="0 0 200 160" aria-hidden="true"><rect x="22" y="22" width="126" height="124" fill="#fff"/><circle cx="64" cy="62" r="18" fill="#FFD34E"/><path d="M22 146l40-46 28 26 24-22 34 42z" fill="#1F8A8A"/><path d="M104 104L172 22l18 15-68 82-24 10z" fill="#E21C24"/><path d="M172 22l18 15 6-8-17-15z" fill="#FF7A3C"/><path d="M104 104l18 15-24 10z" fill="#1D1817"/></svg>'
FJS = '''/* grades 6 to 8: the breathing film stands in when the day's video will not play */
{const v=document.getElementById('bfilm'),d=document.getElementById('breathe'),f=()=>{if(!d.hidden&&d.offsetParent)v.play().catch(()=>{});else v.pause()};v.onerror=()=>v.remove();new MutationObserver(f).observe(d,{attributes:true});new MutationObserver(f).observe(document.documentElement,{attributes:true,subtree:true,attributeFilter:['data-step']})}
'''
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v19l16-9.5z" fill="currentColor"/></svg>'
FILM = '<video class="film" id="bfilm" preload="none" playsinline loop poster="../../breathing/box-breathing-court.jpg" src="../../breathing/box-breathing-court.mp4" aria-label="Box breathing"></video>'
CH = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def land():
    """The neighborhood at the end of the day: houses, the school, trees, a bus."""
    o = ['<svg class="land" viewBox="0 0 1130 812" preserveAspectRatio="none" aria-hidden="true"><g class="sun_"><circle cx="905" cy="250" r="150" fill="#FFF0B8" opacity=".28"/><circle cx="905" cy="250" r="104" fill="#FFF0B8"/></g>',
         '<path d="M0 560q180-60 380-24t420-30 330 20v286H0z" fill="#B3363B" opacity=".55"/>']
    def house(x, y, w, h, c):
        s = f'<path d="M{x} {y}l{w/2} {-h*.42} {w/2} {h*.42}v{h}H{x}z" fill="{c}"/>'
        for i in range(2): s += f'<rect x="{x+w*.18+i*w*.4:.0f}" y="{y+h*.18:.0f}" width="{w*.22:.0f}" height="{h*.26:.0f}" fill="#FFD34E"/>'
        return s
    for a in ((20, 590, 110, 110), (136, 604, 92, 96), (238, 584, 120, 116), (880, 596, 104, 104), (992, 580, 124, 120)): o.append(house(*a, '#5B1A33'))
    o.append('<path d="M420 700V566h90v-46h180v46h120v134z" fill="#4A142C"/><path d="M600 470v52" stroke="#4A142C" stroke-width="7"/><path d="M603 472h44l-12 14 12 14h-44z" fill="#E21C24"/>')
    for x in (442, 480, 532, 580, 628, 712, 752): o.append(f'<rect x="{x}" y="{590 if x<520 or x>700 else 548}" width="24" height="34" fill="#FFD34E"/>')
    o.append('<rect x="586" y="634" width="42" height="66" fill="#FFD34E"/>')
    for x, y, r in ((384, 640, 44), (846, 636, 48), (1120, 650, 40)): o.append(f'<rect x="{x-5}" y="{y}" width="10" height="70" fill="#32101F"/><circle cx="{x}" cy="{y}" r="{r}" fill="#32101F"/><circle cx="{x+r*.5:.0f}" cy="{y+14}" r="{r*.7:.0f}" fill="#32101F"/>')
    o.append('<path d="M0 696h1130v116H0z" fill="#32101F"/></svg>')
    return ''.join(o)


def build(b, E, W4, OUT, SBL):
    s = open(f'{W4}/ember-{b}.html').read(); X = E.EMBER[b]
    rail = re.search(r'<aside class="rail".*?</aside>', s, re.S).group(0)
    rail = re.sub(r'<div class="called">.*?</div></div>', '', rail, count=1, flags=re.S)
    old = json.loads(re.search(r'const EMBER=(\{.*?\});\n', s, re.S).group(1))
    new = dict(old, videos=[list(v) for v in X['videos']], prompts=[list(p) for p in X['prompts']], bridges=X['bridges'])
    js = re.search(r'\(function\(\)\{\n  const \$=.*?\}\)\(\);', s, re.S).group(0)
    def r(a, c):
        nonlocal js
        assert a in js, f'Ember template changed: {a[:70]}'
        js = js.replace(a, c)
    r("DN[d][0]+' Oct '+(26+i)+' / '+DN[d][1]", "DN[d][0]+' '+" + json.dumps([E.SHORT[d][0].split(', ')[1] for d in E.SDAYS]) + "[i]")
    if list(E.SDAYS) != ['mon', 'tue', 'wed', 'thu', 'fri']:
        r("const DAYS=['mon','tue','wed','thu','fri'];", 'const DAYS=' + json.dumps(E.SDAYS).replace('"', "'").replace(' ', '') + ';')
        r("let day=DAYS[Math.min(Math.max(new Date().getDay(),1),5)-1];", "let day=(w=>DAYS.includes(w)?w:new Date().getDay()>4?DAYS[DAYS.length-1]:DAYS[0])(['sun','mon','tue','wed','thu','fri','sat'][new Date().getDay()]);")
    r("innerWidth/1600,innerHeight/900);stage.style.transform=`translate(-50%,-50%) scale(${s})`", "innerWidth/1600,innerHeight/900);stage.style.transform=`translate(${(innerWidth-1600*s)/2}px,${innerWidth<innerHeight?0:(innerHeight-900*s)/2}px) scale(${s})`")
    a, z = js.index('function loadVideo(){'), js.index('function setStep(n){')
    js = js[:a] + ('function loadVideo(){ if(videoLoaded)return;const v=EMBER.videos[DAYS.indexOf(day)];const L=document.createElement("a");L.className="pl";L.target="_blank";L.rel="noopener";L.href="https://www.youtube.com/watch?v="+v[0];'
                   f"L.innerHTML='<b>{PLAY}</b><span></span>';L.lastChild.textContent=v[1];$('#vid').replaceChildren(L);"
                   "if(/github\\.io$|localhost|127\\.0\\.0\\.1/.test(location.hostname))L.onclick=e=>{e.preventDefault();const f=document.createElement('iframe');f.title=v[1];f.src='https://www.youtube-nocookie.com/embed/'+v[0]+'?rel=0&playsinline=1&start=0&autoplay=1';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;$('#vid').replaceChildren(f);videoLoaded=true}}\n  ") + js[z:]
    r("function tick(){\n    const m=nowMin();", "function look(m){const live=started||practice,t=live?(m-845)/18:step/3*.9,d=Math.max(0,Math.min(1,t));stage.style.setProperty('--dusk',d);document.body.classList.toggle('dim',d>.42);document.body.classList.toggle('started',started);"
      "const el=(Date.now()-stepStart)/1000;$$('.st').forEach(s=>{const k=+s.dataset.s,p=k<step?1:k===step&&started&&DUR[k]?Math.min(1,el/DUR[k]):0;s.style.setProperty('--p',p);if(k===step)$('.mk').style.left=s.offsetLeft+s.offsetWidth*p+'px'})}\n"
      "  function fitq(){const e=$('.fitme');let k=1;e.style.setProperty('--k',k);while(k>.5&&e.offsetParent&&e.scrollHeight>e.clientHeight+1)e.style.setProperty('--k',k=+(k-.04).toFixed(2))}\n"
      "  function tick(){\n    const m=nowMin();look(m);")
    r("hush(); tick() }\n", "hush(); tick(); fitq() }\n")
    r("videoLoaded=false; loadVideo();\n  }", "videoLoaded=false; loadVideo(); fitq();\n  }")
    r("const ctl=$('#ctl'); let idle; function wake(){ctl.classList.remove('hide');clearTimeout(idle);idle=setTimeout(()=>ctl.classList.add('hide'),4000)}\n  addEventListener('mousemove',wake); addEventListener('touchstart',wake); wake();",
      "const menu=$('#menu'); function wake(){} $('#more').onclick=()=>menu.hidden=!menu.hidden; $$('#menu a,#menu button').forEach(b=>b.addEventListener('click',()=>menu.hidden=true)); if(document.fonts)document.fonts.ready.then(fitq);")
    js = re.sub(r"tl\.classList\.add\('open'\); \$\('#tleft'\)\.textContent='Press Start'", "tl.classList.add('open'); $('#tleft').textContent='Starts at 2:05'", js)
    main = re.search(r'<main>(.*?)<aside class="rail"', s, re.S).group(1)
    t2 = lambda en: next(((x, y) for x, y in re.findall(r'<span class="en">([^<]*)</span><span class="es">([^<]*)</span>', main) if (x == en if len(en) < 6 else x.startswith(en))))
    bi = lambda en: '<div class="bi"><span class="en">{}</span><span class="es" lang="es">{}</span></div>'.format(*t2(en))
    steps = ''.join(f'<li class="st" data-s="{i}" style="flex:{w}"><span class="sn">{i+1}</span><span class="en">{en}</span><span class="es">{es}</span><i class="f"></i></li>' for i, (w, (en, es)) in enumerate(zip((3, 5, 2.6, 3.4), re.findall(r'data-s="\d">.*?<span class="en">(.*?)</span><span class="es">(.*?)</span>', s, re.S))))
    cls = {'k1': 'k1 k2', '23': 'b23', '45': 'b45', '68': 'b68'}[b]
    days = ''.join(f'<button aria-label="{E.DATE[d][0]}" class="dchip" data-d="{d}">{d.title()}</button>' for d in E.SDAYS)
    body = f'''<body class="em kid {cls}">
<div aria-label="Ember end of day board" id="stage" role="application">
<div class="sky0"></div><div class="sky1"></div>{land()}
<section aria-live="polite" class="now">
<div class="nowhead"><div class="stitle" id="stepTitle"></div><div class="timer" id="timer"><b id="tleft">3:00</b></div></div>
<div class="body">
<div class="vcol"><div class="vidwrap"><div class="vid" id="vid"></div>
<div class="breathe" hidden id="breathe">{FILM if b == "68" else ""}<div class="orb"></div><div class="bcue"><div class="in">{bi("Breathe in")}</div><div class="out">{bi("Breathe out")}</div></div></div></div>
<div class="vside"><div class="v0"><b>0</b><span class="en">Voice 0</span><span class="es" lang="es">Voz 0</span></div><button id="planb">Won’t play? Breathe</button><a id="vopen" rel="noopener" target="_blank">Open in YouTube</a></div>
<div class="vt"><span id="vtitle"></span><span id="vchan"></span></div><p id="video-bridge"></p></div>
<div class="pane p0"><div class="packs"><div class="pc">{PACK}{bi("Put your things") if any(x.startswith("Put your things") for x, _ in re.findall(r'<span class="en">([^<]*)</span><span class="es">([^<]*)</span>', main)) else bi("Get your things")}</div><div class="pc">{LAP}{bi("Chromebook closed")}</div><div class="pc">{SEAT()}{bi("Stay in your seat") if "Stay in your seat." in main else bi("Get your things")}</div></div></div>
<div class="pane p2"><div class="fitme"><div class="pq" id="pq"></div><div class="frame" id="pframe"></div></div><div class="home">{bi(re.search(r'<div class="home">.*?<span class="en">(.*?)</span>', main, re.S).group(1)[:14])}</div></div>
<div class="pane p3"><div class="waitline">{bi("Wait calmly in your seat")}</div><div class="choices"><div class="ch">{BOOK}{bi("Read")}</div><div class="ch">{DRAW}{bi("Draw")}</div><div class="ch"><div class="mini"></div><div class="bi"><span class="en">Breathe</span><span class="es" lang="es">Respira</span></div></div></div></div>
</div></section>
<footer class="rules"><div class="r"><div class="bi"><span class="en">Stay seated.</span><span class="es" lang="es">Quédate sentado.</span></div></div>
<div class="r"><div class="bi"><span class="en">Group called? Plug your Chromebook into your number in the cart.</span><span class="es" lang="es">¿Llamaron a tu grupo? Conecta tu Chromebook en tu número del carrito.</span></div></div>
<div class="r"><div class="bi"><span class="en">Leave only when your group is called.</span><span class="es" lang="es">Sal solo cuando llamen a tu grupo.</span></div></div></footer>
{rail}
<nav aria-label="Teacher controls" class="line" id="ctl"><div class="who">Ember<small><span id="dayname"></span> · {SBL[b]}</small></div><div class="days">{days}</div>
<div class="track"><ol class="steps">{steps}</ol><span class="mk" aria-hidden="true"><img src="shared/flame.svg" alt=""></span></div>
<div><div class="clock" id="clock">2:05</div><div class="mode" id="mode">Practice</div></div>
<div class="btns"><button id="start">Start</button><button aria-label="Read aloud in English" class="spk" data-lang="en">EN</button><button aria-label="Leer en español" class="spk" data-lang="es">ES</button>
<button id="more" aria-label="Teacher menu">{CH("M3 6h18M3 12h18M3 18h18")}</button><button aria-label="Previous step" id="prev">{CH("M15 4l-8 8 8 8")}</button><button class="nx" aria-label="Next step" id="next">{CH("M9 4l8 8-8 8")}</button></div></nav>
<div id="menu" hidden><button aria-pressed="false" id="practice">Practice mode: off</button><button id="resetg">Reset groups</button><button id="fs">Full screen</button><a href="ember-{b}-reflection-slips.pdf">Reflection slips (PDF)</a><a href="teacher-guide.html">Teacher guide</a><a href="index.html">Week package</a></div>
</div>
<div class="ph"><button onclick="document.getElementById('prev').click()">Back</button><button onclick="document.getElementById('next').click()">Next step</button></div>
<script>const EMBER={json.dumps(new, ensure_ascii=False)};
{js}
{FJS if b == '68' else ''}</script></body></html>'''
    open(f'{OUT}/ember-{b}.html', 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ember {SBL[b]} · {E.RANGE} · {E.THEME[0]}</title><link rel="stylesheet" href="shared/light.css"><link rel="stylesheet" href="shared/ember.css"></head>{body}')
