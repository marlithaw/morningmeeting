#!/usr/bin/env python3
"""One Light builder: Morning Meeting, Morning Spark and Ember from the same weekly content files as build_mm.py and build_se.py.

    MMWEEK=17 python3 _build/weekly/builders/light/build_light.py            # writes to preview/
    MMWEEK=17 OUTROOT=resources python3 .../build_light.py                   # writes into resources/

Content lives in content_mm_wN.py and content_se_wN.py. Optional art picks live in light/picks_wN.py.
"""
import os, re, sys, json, html, shutil, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE)
REPO = os.environ.setdefault('REPO', os.path.abspath(os.path.join(UP, '..', '..', '..')))
sys.path[:0] = [HERE, UP]
WEEKN = os.environ.setdefault('MMWEEK', '17')
import rig; rig.install()
import art2, content_mm, content_se
if os.environ.get('THEME') != 'winter': content_mm.WINTER = content_se.WINTER = False
import build_mm as M
from icons import ICONS
C, E = content_mm, content_se
try: P = importlib.import_module('picks_w' + WEEKN)
except ImportError: P = type('P', (), {'K2': {}, 'WYR': {}})
ART = importlib.import_module(E.ART)
ROOT = os.path.join(REPO, os.environ.get('OUTROOT', 'preview'))
MMOUT, SEOUT = f'{ROOT}/{C.SLUG}', f'{ROOT}/spark-ember/{E.SE_SLUG}'
KIT = f'{REPO}/_build/k2-toolkit/assets'
W4 = f'{REPO}/resources/spark-ember/week-4-everyone-belongs'
FONTS = {'oswald': f'{W4}/shared/c92b62da7f9d.woff2', 'inter': f'{W4}/shared/0b6239deef37.woff2', 'andika-400': f'{KIT}/fonts/andika-latin-400-normal.woff2',
         'andika-700': f'{KIT}/fonts/andika-latin-700-normal.woff2', 'lilita': f'{KIT}/fonts/lilita-one-latin-400-normal.woff2',
         'anton': f'{REPO}/resources/week-12-everyone-belongs/shared/matchbook-display.woff2', 'icons': f'{W4}/shared/19d25093bf07.woff2'}
e = lambda s: html.escape(s, quote=False)
a = lambda s: html.escape(s, quote=True)
two = lambda t, cls='': f'<span class="en {cls}">{e(t[0])}</span><span class="es" lang="es">{e(t[1])}</span>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 2.5v19l16-9.5z" fill="currentColor"/></svg>'
NOTE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18.5V5l11-2.5V16" fill="none" stroke="currentColor" stroke-width="2.6"/><ellipse cx="6.3" cy="18.5" rx="3.6" ry="3" fill="currentColor"/><ellipse cx="17.3" cy="16" rx="3.6" ry="3" fill="currentColor"/></svg>'
words = lambda s: ' '.join(f'<span class="wd">{e(w)}</span>' for w in s.split())
sents = lambda s: [x.strip() for x in re.split(r'(?<=[.!?])\s+', s) if x.strip()]



def shared(out):
    os.makedirs(f'{out}/shared', exist_ok=True)
    for k, v in FONTS.items(): shutil.copy(v, f'{out}/shared/{k}.woff2')
    for f in ('light.css', 'light.js', 'ember.css'): shutil.copy(f'{HERE}/{f}', f'{out}/shared/{f}')
    shutil.copy(f'{KIT}/img/flame-logo.svg', f'{out}/shared/flame.svg')


def cutout(src, dst, h=1000):
    """Lift a white-background character onto any colour."""
    import cv2, numpy as np
    im = cv2.imread(src); H, W = im.shape[:2]
    mask = np.zeros((H + 2, W + 2), np.uint8)
    for x in range(0, W, 40):
        for y in (2, H - 3):
            if mask[y + 1, x + 1] == 0 and im[y, x].min() > 200: cv2.floodFill(im.copy(), mask, (x, y), 0, (5,) * 3, (5,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
    bg = mask[1:-1, 1:-1]
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); bg[(hsv[..., 1] < 26) & (hsv[..., 2] > 150) & (cv2.dilate(bg, np.ones((41, 41), np.uint8)) > 0)] = 255
    al = cv2.GaussianBlur(cv2.erode(255 - bg, np.ones((3, 3), np.uint8)), (0, 0), 1.2)
    ys, xs = np.where(al > 60); im = np.dstack([im, al])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    k = h / im.shape[0]
    if k < 1: im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    cv2.imwrite(dst, im)


def pic(out, name, alt='', cls=''):
    shutil.copy(f'{KIT}/img/{name}.jpg', f'{out}/shared/{name}.jpg')
    return f'<img{" class=" + chr(34) + cls + chr(34) if cls else ""} src="shared/{name}.jpg" alt="{a(alt)}">'


ICON_PIC = {'heart': 'ff_proud', 'eye': 'ff_notice', 'speech': 'gm_words', 'hand': 'fistbump', 'lungs': 'bb_belly', 'clock': 'ab_timer', 'seat': 'cc_breathe', 'stop': 'sw_stop',
            'adult': 'c_grownup', 'walk': 'to_corner', 'friends': 'high_five', 'kindwords': 'sw_sorry', 'please': 'ga_hand', 'blocks': 'building', 'ball': 'ball', 'book': 'cc_book',
            'pencil': 'ts_draw', 'ear': 'rv_talk', 'fix': 'ft_help', 'join': 'handing', 'home': 'leave', 'circle': 'mm_circle', 'quiet': 'rv_s2', 'hands': 'kiara_hi5'}
# Breathing films for grades 6 to 8 (resources/breathing, drawn by breathing_films.py). They alternate by day; picks_wN.py can set FILM = {day: name}.
FILMS = {'4-7-8-city': ('4-7-8 breathing', 'Respiración 4-7-8', '50% 50%'), 'box-breathing-court': ('Box breathing', 'Respiración en cuadro', '50% 0')}
film_for = lambda day: getattr(P, 'FILM', {}).get(day) or list(FILMS)[(day + 1) % 2]
CASTNAMES = {'Malik': (0, 'fade', '#2B6CB0'), 'Ava': (5, 'ponytail', '#D53F8C'), 'Sofia': (3, 'braids', '#2F855A'), 'Andre': (1, 'locs', '#1F8A8A'), 'Jordan': (4, 'fade', '#E21C24'),
             'Isaiah': (1, 'curly', '#2B6CB0'), 'Brianna': (0, 'puffs', '#7B4FBF'), 'Camila': (3, 'ponytail', '#F2A007'), 'Nadia': (2, 'hijab', '#1F8A8A')}


def portrait(text, expr):
    for n, v in CASTNAMES.items():
        if n in text: return rig.bust(*v, expr)
    v = rig.CAST[sum(map(ord, text)) % len(rig.CAST)]; return rig.bust(*v, expr)


# ---------------------------------------------------------------- the page

def btns(extra=''):
    return ('<div class="btns"><button data-say="en" aria-label="Read aloud in English">EN</button><button data-say="es" aria-label="Leer en español">ES</button>'
            '<button data-do="menu" aria-label="Teacher menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg></button>'
            '<button data-do="prev" aria-label="Back"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 4l-8 8 8 8" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button>'
            '<button class="nx" data-do="next" aria-label="Next"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 4l8 8-8 8" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div>')


def page(title, band, mode, slides, who, track, links, notes, days=''):
    lk = ''.join(f'<a href="{h}">{e(t)}</a>' for t, h in links)
    rep = '<button id="rep" aria-pressed="false">Repeat aloud: off</button>' if mode == 'sp' else ''
    nb = ''.join(f'<div class="nb" data-n="{i}" hidden>{n}</div>' for i, n in enumerate(notes))
    cls = f'{"b" + band if band in ("35", "45", "23", "68") else band}{" k2" if band == "k1" else ""}{" spk" if mode == "sp" else ""}'
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title>'
            f'<link rel="stylesheet" href="shared/light.css"></head><body class="{cls}" data-mode="{mode}"><div id="view"><main id="stage">{"".join(slides)}'
            f'<footer class="line">{who}{days}<div class="track">{track}<span class="mk" aria-hidden="true"><img src="shared/flame.svg" alt=""></span></div>'
            f'<button class="time" aria-label="Pause or resume the clock"><span></span><small></small></button>{btns()}</footer>'
            f'<div id="menu" hidden>{lk}<button data-do="notes">Teacher notes (N)</button><button data-do="teach">Teacher window</button><button data-do="all">All slides (O)</button><button data-do="full">Full screen (F)</button>{rep}</div></main></div>'
            f'<div id="desk"><div class="ctl"><button data-do="prev">Back</button><output></output><button class="nx" data-do="next">Next</button></div><div class="lk">{days.replace("<div class=" + chr(34) + "days" + chr(34) + ">", "").replace("</div>", "") if days else ""}{lk}<button data-do="all">All slides</button></div></div>'
            f'<aside id="notes" aria-label="Teacher notes" hidden>{nb}<p class="up" id="up"></p></aside>'
            '<script>if(/[?&]teach=1/.test(location.search)||innerWidth<innerHeight*.95){document.body.classList.add("teach");document.getElementById("desk").append(document.getElementById("notes"))}</script>'
            '<script src="shared/light.js"></script></body></html>')


KEYS = r'(Say: |Then say |Equity stick:|Equity stick check|Talk move:|LiveSchool · |Look for:|Access:|Behavior support:|Model: |Name it: |Answer: |Strong response:|Close with|0:00–0:30)'
def note(head, text, screen):
    text = text.replace('Press “Watch 60 seconds.”', 'Press play.')
    parts = [x for x in re.split(r'(?=' + KEYS[1:-1] + ')', text) if x.strip()]
    out = ''.join('<p>' + re.sub(r'^([A-Z][A-Za-z ]+)(:| ·)', r'<b class="k">\1\2</b>', e(x.strip())) + '</p>' for x in parts)
    return f'<h3>{e(head)}</h3><p><b class="k">On the screen:</b> {e(screen)}</p>{out}'


SCREEN = ['Leave this up while students come to the circle.',
          'Press Next to start the light. It leads three breaths, then stops by itself.',
          'Tap a word when the class says it. It turns red.',
          'Press play and the video fills the screen. Press Next when it ends.',
          'Press Next to bring up the choices, then again for the answer.',
          'The bar at the bottom moves from model, to work, to share. The clock runs three minutes.',
          'Tap a word at the bottom to drop it into the sentence. Tap it again to clear it.',
          'Press Start the beat (or B). The screen says when to listen and when it is the class’s turn.']


# ---------------------------------------------------------------- Morning Meeting

PH = [('Regulate', 2), ('Orient', 2), ('Connect', 3), ('Practice', 3), ('Commit', 3), ('Transition', 2)]


def mm_lesson(day, band):
    D, X = C.DAYINFO[day], C.L[(day, band)]; num, dl, _ = C.DAYS[day - 1]; k2 = band == 'k2'
    T = D['title']; A = P.K2.get(day, {}); O = MMOUT; S = []
    def s(ph, mins, label, en, es, body, cls='', beats=0, frm=0, extra=''):
        S.append(f'<section class="s {cls}" data-ph="{ph}" data-min="{mins}" data-from="{frm}" data-beats="{beats}" aria-label="{a(label)}" data-en="{a(en)}" data-es="{a(es)}"{extra}>{body}</section>')
    # Welcome
    if k2: art = pic(O, A.get('hello', 'mm_circle'), 'Lee, Tee and their class', 'full')
    elif band == '35': art = f'<svg viewBox="0 0 800 800" style="position:absolute;right:20px;top:6px;width:800px;height:800px" aria-hidden="true">{rig.ring()}<image href="shared/flame.svg" x="290" y="250" width="220" height="275" style="filter:brightness(0) invert(1)"/></svg>'
    else:
        who = [CASTNAMES['Brianna'], CASTNAMES['Isaiah'], CASTNAMES['Andre']]
        art = '<svg viewBox="0 0 860 812" preserveAspectRatio="none" style="position:absolute;inset:0;width:100%;height:100%" aria-hidden="true"><rect x="0" width="287" height="812" fill="#FFD34E"/><rect x="287" width="287" height="812" fill="#1D1817"/><rect x="574" width="286" height="812" fill="#BFE4F6"/>' + \
              ''.join(f'<svg x="{i*287}" width="{287 if i<2 else 286}" height="812" viewBox="{150+(i-1)*14} 0 {340} {962}" preserveAspectRatio="xMidYMax slice"><g transform="translate(-60,190) scale(1.2)">{rig.bust(*w, x)}</g></svg>' for i, (w, x) in enumerate(zip(who, ('smile', 'flat', 'smile')))) + '</svg>'
    body = (f'<div class="art">{art}</div><div class="txt" data-fit><h1>{two(T)}</h1><p>{two(D["welcome"])}</p>'
            f'<a class="pill" data-film target="_blank" rel="noopener" href="{M.opener(band, day)}">{PLAY}Good morning video</a></div>')
    s('Welcome', 0, f'Welcome: {T[0]}', f'{T[0]}. {D["welcome"][0]}', f'{T[1]}. {D["welcome"][1]}', body, 'hello red')
    # Regulate
    r3 = D['reg3']
    who = '<img class="kid" src="shared/breathe.png" alt="Tee sits and breathes with a hand on his belly">' if k2 else '<div class="num" aria-hidden="true"></div>'
    body = f'<div class="halo"></div><div class="glow"></div>{who}<h2>{two(("Breathe and settle", "Respira y cálmate"))}</h2><div class="rounds" aria-hidden="true"><i></i><i></i><i></i></div><div class="cue"><div class="d"></div><div class="es" lang="es"></div></div>'
    if band == '68':
        fk = film_for(day); fn = FILMS[fk]; V = f'../breathing/{fk}'
        body = (f'<video class="film" preload="metadata" playsinline poster="{V}.jpg" src="{V}.mp4" style="object-position:{fn[2]}" aria-label="{fn[0]}: a light leads each breath in, hold and breath out"></video>'
                f'<div class="veil"></div><h2>{two(fn[:2])}</h2><div class="cue"><div class="d"></div><div class="es" lang="es"></div></div>')
    s('Regulate', 2, 'Regulate: Breathe and Settle', f'Breathe and settle. Breathe in slowly. Breathe out slowly. {r3[0]}.', f'Respira y cálmate. Inhala despacio. Exhala despacio. {r3[1]}.', body, 'breath dark', 2, 0, f' data-end="{a(r3[0])}" data-endes="{a(r3[1])}"')
    # Orient
    t, oi = X['target'], X['oitems']
    if k2:
        g = A.get('goal') or [ICON_PIC.get(o[0], 'mm_try') for o in oi]
        r = ''.join(f'<button>{pic(O, n, "")}<span class="w"><span class="d">{e(o[1])}</span><span class="es" lang="es">{e(o[2])}</span></span></button>' for n, o in zip(g, oi))
    else: r = ''.join(f'<button><span class="d">{e(o[1])}</span><span class="es" lang="es">{e(o[2])}</span></button>' for o in oi)
    body = f'<div class="goal" style="position:absolute;inset:0"><div class="l sun" data-fit><h2>{two(t)}</h2></div><div class="r">{r}</div></div>'
    s('Orient', 2, f'Orient: {t[0]}', t[0] + ' ' + ' '.join(o[1] + '.' for o in oi), t[1] + ' ' + ' '.join(o[2] + '.' for o in oi), body, '')
    # Look
    v, vt, vc = X['video']; w, lk = X['watch'], X['look']
    q = 'start=0&end=60&cc_load_policy=1&rel=0'
    body = (f'<div class="look"><div class="l" data-fit>{two(lk)}</div><div><div class="vid"><img src="https://i.ytimg.com/vi/{v}/hqdefault.jpg" alt="" onerror="this.remove()">'
            f'<a class="play" target="_blank" rel="noopener" aria-label="Play video: {a(vt)}" href="https://www.youtube.com/embed/{v}?{q}" data-embed="https://www.youtube-nocookie.com/embed/{v}?{q}&autoplay=1&playsinline=1"><b>{PLAY}</b><span>{e(vt)}<small>{e(vc)} · 60 seconds · captions on</small></span></a></div>'
            f'<div class="watch sun" data-fit><span class="tag">Watch for · Busca</span><span class="d">{e(w[0])}</span><span class="es" lang="es">{e(w[1])}</span></div></div></div>')
    s('Connect', 2, f'Connect · Look: {T[0]}', f'{lk[0]} Watch for this: {w[0]}', f'{lk[1]} Busca esto: {w[1]}', body, '')
    # Share
    sh = X['share']
    if k2:
        c1, c2, fr = X['A'], X['B'], X['sframe']; yes = 'A' if re.search(r'choice A', X['answer_share']) else 'B'
        img = lambda key, c: pic(O, A.get(key) or ICON_PIC.get(c[0], 'mm_try'), '')
        body = (f'<div class="scene" data-show="0">{pic(O, A.get("share", "talk"), sh[0], "full")}<div class="cap"><div class="d">{e(sh[0])}</div><div class="es" lang="es">{e(sh[1])}</div></div></div>'
                f'<div class="ab" data-show="1-9">' + ''.join(f'<button class="{"yes" if L == yes else ""} {bg}"><span class="ltr">{L}</span><span class="pic">{img(L, c)}</span><span class="w" data-fit><span class="d">{e(c[1])}</span><span class="es" lang="es">{e(c[2])}</span></span></button>' for L, c, bg in (('A', c1, 'sun'), ('B', c2, 'sky'))) + '</div>'
                f'<div class="nameit" data-show="2-9">{e(X["name_it"])}</div>')
        s('Connect', 1, f'Connect · Share: {sh[0]}', f'{sh[0]} A: {c1[1]} B: {c2[1]} {fr[0]}', f'{sh[1]} A: {c1[2]} B: {c2[2]} {fr[1]}', body, '', 2, 2)
    else:
        qs, co = X['qs'], X['callout']; ex = {'Isaiah': 'flat', 'Andre': 'worried', 'Ava': 'worried', 'Sofia': 'worried', 'Camila': 'worried', 'Brianna': 'flat'}
        expr = next((x for n, x in ex.items() if n in sh[0]), 'upset')
        body = (f'<div class="tale" data-show="0"><div class="l" data-fit><p class="d">{e(sh[0])}</p><p class="es" lang="es">{e(sh[1])}</p></div><div class="r red"><svg viewBox="0 -70 640 710" aria-hidden="true">{portrait(sh[0], expr)}</svg></div></div>'
                '<div class="duo" data-show="1">' + ''.join(f'<div class="{bg}" data-fit><span class="p">Partner {L} · Compañero {L}</span><span class="d">{e(q[0])}</span><span class="es" lang="es">{e(q[1])}</span><div class="t"><i></i></div></div>' for L, q, bg in (('A', qs[0], 'sun'), ('B', qs[1], 'sky'))) + '</div>'
                f'<div class="bigline red" data-show="2-9" data-fit><p class="d">{e(co[0])}</p><p class="es" lang="es">{e(co[1])}</p></div>')
        s('Connect', 1, f'Connect · Share: {sh[0]}', f'{sh[0]} {qs[0][0]} {qs[1][0]} {co[0]}', f'{sh[1]} {qs[0][1]} {qs[1][1]} {co[1]}', body, '', 2, 2)
    # Practice
    st = X['steps']; esd = dict(Monday='lunes', Tuesday='martes', Wednesday='miércoles', Thursday='jueves', Friday='viernes')[dl.split()[0]]
    if k2: g = A.get('practice') or [ICON_PIC.get(o[0], 'mm_try') for o in X['picons']]; low = '<div class="pics3">' + ''.join(f'<figure>{pic(O, n, "")}<figcaption>{e(o[1])}<span class="es" lang="es">{e(o[2])}</span></figcaption></figure>' for n, o in zip(g, X['picons'])) + '</div>'
    else: low = ''
    story = f'<div class="stp" data-fit><span><span class="d">{e(X["story"][0])}</span><span class="es" lang="es">{e(X["story"][1])}</span></span></div>' if 'story' in X else ''
    body = (f'<div class="l sun" data-fit><h2>{e(X["ws"])}</h2><p><b>{C.BANDLABEL[band]} toolkit, {dl.split()[0]} page</b><br><span lang="es">Hoja del {esd}</span></p><div class="big" aria-hidden="true">3:00</div></div><div class="r">{low}{story}'
            + ''.join(f'<div class="stp"><span class="n">{i+1}</span><span><span class="d">{e(x[1])}</span><span class="es" lang="es">{e(x[2])}</span></span></div>' for i, x in enumerate(st))
            + '<div class="parts"><div><span>Watch me</span><span class="es" lang="es">Mírame</span></div><div><span>You work</span><span class="es" lang="es">Trabaja</span></div><div><span>Two share</span><span class="es" lang="es">Dos comparten</span></div></div></div>')
    s('Practice', 3, f'Practice: {X["ws"]}', f'Use your {X["ws"]} page. ' + ' '.join(x[1] for x in st), f'Usa tu hoja {X["ws"]}. ' + ' '.join(x[2] for x in st), body, 'work', 0, 0, ' data-parts="1"')
    # Commit
    c, h = X['commit'], X['home']
    bank = [(o[1], o[2]) for o in X['picons']] if k2 else X['chips']
    fr = re.sub(r'(…|_+|\.\.\.)', ' <span class="slot">&nbsp;</span>', e(c[0]), count=1)
    if 'slot' not in fr: fr += ' <span class="slot">&nbsp;</span>'
    fr = re.sub(r'…|_{2,}', '…', fr)
    body = (f'<div class="top sun" data-fit><p class="d f">{fr}</p><p class="es" lang="es">{e(c[1])}</p><div class="bank">' + ''.join(f'<button data-w="{a(b[0])}">{e(b[0])}<span class="es" lang="es">{e(b[1])}</span></button>' for b in bank) + '</div></div>'
            f'<div class="home"><div class="red"><span class="d">Take it home</span><span class="es" lang="es">Para la casa</span></div><div class="q" data-fit><span class="en">{e(h[1])}</span><span class="es" lang="es">{e(h[2])}</span></div></div>')
    s('Commit', 3, f'Commit: {h[0]}', f'My commitment. {c[0]} Take home: {h[0]}. Family chat: {h[1]}', f'Mi compromiso. {c[1]} Para la casa: {h[0]}. Charla en familia: {h[2]}', body, 'mine')
    # Transition
    if k2: crew = '<img class="crew" src="shared/cheer.png" alt="Lee and Tee">'
    else:
        w2 = [CASTNAMES[n] for n in (('Malik', 'Sofia') if band == '35' else ('Camila', 'Jordan'))]
        crew = f'<svg class="crew" viewBox="0 0 900 770" aria-hidden="true"><g transform="translate(330,150)">{rig.bust(*w2[1], "open")}</g><g transform="translate(-10,210) scale(.96)">{rig.bust(*w2[0], "smile")}</g></svg>'
    tl, tp, th = X['trans_l'], X['trans'], X['trans_h']; L1, L2 = sents(tl[0]), sents(tl[1]); L2 += [''] * (len(L1) - len(L2))
    body = (f'<div data-chant><div class="chant" data-fit>' + ''.join(f'<p data-line><span class="en">{words(x)}</span><span class="es" lang="es">{e(y)}</span></p>' for x, y in zip(L1, L2)) + '</div>'
            f'<div class="side">{crew}<button class="beat">{NOTE}<b>Start the beat</b><small lang="es">Pon el ritmo</small></button><div class="role" aria-live="polite"></div></div></div>'
            f'<div class="next dark" data-fit>{two(tp)}</div>')
    s('Transition', 2, f'Transition: {th[0]}', f'{th[0]}. {tp[0]} {tl[0]}', f'{th[1]}. {tp[1]} {tl[1]}', body, 'out red')
    notes = [note(hh, tt, sc) for (hh, tt), sc in zip(M.notes_for(day, band), SCREEN)]
    if band == '68':
        fn = FILMS[film_for(day)][0]; hh, tt = M.notes_for(day, band)[1]; a0 = 'Breathe in slowly. Breathe out slowly.” Model three comfortable breaths.'; assert a0 in tt
        notes[1] = note(hh, tt.replace(a0, f'Follow the light.” Breathe along with the film so students see you do it. If holding feels uncomfortable for anyone, they skip the hold and breathe slowly.').replace('read the third card aloud', 'read the last line aloud'), f'Press Next to play {fn}. It has sound, lasts about 90 seconds, and stops by itself. Press Next again to move on sooner.')
    who = f'<div class="who">Morning Meeting<small>{e(dl)} · {C.BANDGRADES[band]}</small></div>'
    track = ''.join(f'<button class="seg" data-ph="{p}" data-min="{m}" style="flex:{m}">{p}<i></i></button>' for p, m in PH)
    links = [('Week hub', 'index.html'), ('Printable toolkit', f'printables-{band}.html#day-{num}'), ('Teacher guide', f'teacher-guide.html#day-{num}-{band}')]
    open(f'{O}/lesson-{num}-{band}.html', 'w').write(page(f'Week {C.WEEK} · {T[0]} · {C.BANDLABEL[band]}', band, 'mm', S, who, track, links, notes))


def build_mm():
    M.OUT = MMOUT; M.setup(); shared(MMOUT)
    cutout(f'{KIT}/img/bb_s2.jpg', f'{MMOUT}/shared/breathe.png', 760)
    cutout(f'{KIT}/img/high_five.jpg', f'{MMOUT}/shared/cheer.png', 700)
    for d, _, _ in C.DAYS:
        for b in C.BANDS: mm_lesson(d, b)
    M.index(); M.media(); M.guide(); M.printables()


# ---------------------------------------------------------------- Morning Spark

FMT = {'mon': ('Check-In', '¿Cómo estás?'), 'tue': ('Picture of the Day', 'Imagen del día'), 'wed': ('Zoom In', 'De cerca'), 'thu': ('Would You Rather?', '¿Qué prefieres?'), 'fri': ('Friday Wonder', 'La pregunta del viernes')}
LONG = dict(mon='Mon', tue='Tue', wed='Wed', thu='Thu', fri='Fri')
SBL = E.SBL


def ixl_snap():
    p = f'{REPO}/resources/spark-ember/{E.SE_SLUG}/ixl-week-{E.IXL_WEEK}-source.json'
    if os.path.exists(p): return json.load(open(p))
    p = os.environ.get('IXL_JSON', '/home/claude/Matchbook_Learning_IXL/public/ixl-data.json')
    if os.path.exists(p):
        full = json.load(open(p)); return {s: {g: {str(E.IXL_WEEK): w.get(str(E.IXL_WEEK), {})} for g, w in full[s].items()} for s in ('math', 'ela')}
    print('WARN: no IXL source for week', E.IXL_WEEK); return {'math': {}, 'ela': {}}


SNAP = ixl_snap()
code = lambda s, g, d: ''.join(f'<span class="cd">{x[2]}</span>' for x in SNAP[s].get(g, {}).get(str(E.IXL_WEEK), {}).get(str(E.DAYN[d]), []))


def ixl(band, d, compact=False):
    if band == 'k1': return '<div class="ixl"><div class="d">All done? Read a book.</div><div style="font-size:26px" lang="es">¿Terminaste? Lee un libro.</div></div>'
    r = ''.join(f'<a href="https://marlithaw.github.io/Matchbook_Learning_IXL/#codes/{g}" target="_blank" rel="noopener" aria-label="Grade {g} IXL codes"><b class="g">{g}</b><span>Math {code("math", g, d)}</span><span>Reading {code("ela", g, d)}</span></a>' for g in E.GRADES[band])
    if band == '23': r = '<p><b class="g">2</b>Read a book. <span lang="es">Lee un libro.</span></p>' + r
    return f'<div class="ixl"><div class="d">Finished? Go to IXL <small lang="es">¿Terminaste? Ve a IXL</small></div>{r}</div>'


def monday(band):
    s = open(f'{W4}/morning-spark-{band}.html').read()
    t = next(m.group(0) for m in re.finditer(r'<section class="slide[^>]*>.*?</section>', s, re.S) if 'data-day="mon"' in m.group(0)[:200] or 'data-kind="do"' in m.group(0)[-10:] )
    g = lambda k: html.unescape(re.search(rf'data-{k}="([^"]*)"', t).group(1))
    q = re.search(r'<div class="q"><span class="en">(.*?)</span><span class="es">(.*?)</span>', t).groups()
    slip = re.search(r'<footer.*?<span class="en">(.*?)</span><span class="es">(.*?)</span>', t, re.S).groups()
    tiles = lambda cls: re.findall(rf'<div class="{cls}"[^>]*>(<svg.*?</svg>)?(?:<i></i>)?(?:<b>(\d)</b>)?<span class="en">(.*?)</span><span class="es[^"]*">(.*?)</span>', t, re.S)
    op = lambda x, c='': f'<div class="op {c}">{x[0]}{"<b>" + x[1] + "</b>" if x[1] else ""}<span>{x[2]}</span><span class="es" lang="es">{x[3]}</span></div>'
    lb = lambda en, es: f'<div class="lb">{en}<span class="es" lang="es">{es}</span></div>'
    helpt = ('', '', 'Talk to a grown-up', 'Hablar con un adulto')
    if band == 'k1': rows = '<div class="grid">' + ''.join(op(x) for x in tiles('tile wx')) + op(tiles('tile help')[0], 'help') + '</div>'
    elif band == '23':
        rows = ('<div class="row">' + lb('1. My weather', '1. Mi clima') + ''.join(op(x) for x in tiles('w2wx')) + '</div><div class="row">' + lb('2. My ready move', '2. Mi paso para empezar') + ''.join(op(x) for x in tiles('w2mv')) + op(helpt, 'help') + '</div>')
    elif band == '45':
        rows = ('<div class="row">' + lb('1. My energy', '1. Mi energía') + ''.join(op(('', x[1], x[2], x[3])) for x in tiles('bat')) + '</div><div class="row">' + lb('2. One small move', '2. Un pasito') + ''.join(op(x) for x in tiles('w2mv sm'))
                + '</div><div class="row" style="flex:.55">' + lb('3. Optional', '3. Opcional') + op(('', '', 'What would help me today?', '¿Qué me ayudaría hoy?')) + op(('', '', 'I would like to check in with an adult today.', 'Me gustaría hablar con un adulto hoy.'), 'help') + '</div>')
    else:
        chips = re.findall(r'<span class="chip"><span class="en">(.*?)</span><span class="es">(.*?)</span></span>', t); cut = next(i for i, c in enumerate(chips) if c[0].startswith('Plan'))
        cc = lambda L: '<div class="wds">' + ''.join(f'<span class="c">{x}<span class="es" lang="es">{y}</span></span>' for x, y in L) + '</div>'
        lv = re.findall(r'<div class="w2lv"[^>]*><i></i><b>(\d)</b><span class="en">(.*?)</span><span class="es">(.*?)</span>', t)
        rows = ('<div class="row">' + lb('1. Ready level', '1. Qué tan listo/a') + ''.join(op(('', *x)) for x in lv) + '</div><div class="row">' + lb('2. A word or two', '2. Una o dos palabras') + cc(chips[:cut])
                + '</div><div class="row">' + lb('3. One move in my control', '3. Un paso en mi control') + cc(chips[cut:]) + '<div class="op help" style="flex:0 0 330px">I would like to check in with an adult today.<span class="es" lang="es">Me gustaría hablar con un adulto hoy.</span></div></div>')
    body = f'<div class="q0 sun" data-fit><span class="d">{q[0]}</span><span class="es" lang="es">{q[1]}</span></div>{ixl(band, "mon")}<div class="rows">{rows}</div><div class="slip sun"><span>{slip[0]}</span><span class="es" lang="es">{slip[1]}</span></div>'
    return g('en'), g('es'), body


def spark(band):
    S, N = [], []
    k1 = band == 'k1'; PIC = getattr(P, 'SPARK', {}); photo = lambda n, c='': pic(SEOUT, n, '', c)
    def s(d, kind, label, en, es, body, cls='', beats=0, nt=''):
        S.append(f'<section class="s {cls}" data-day="{d}" data-kind="{kind}" data-beats="{beats}" data-dayname="{E.DATE[d][0]}" aria-label="{a(label)}" data-en="{a(en)}" data-es="{a(es)}">{body}</section>'); N.append(nt)
    clean = lambda t: re.sub(r'(<svg[^>]*?) class="[^"]*"', r'\1', t)
    def frame(d, art, ask, foot): return f'<div class="art">{art}</div><div class="ask">{ask}</div>{foot}'
    def name(d):
        f = FMT[d]; todo = ('Point. Tell a friend.<br>Draw.', 'Señala. Dile a un amigo. Dibuja.') if k1 else ('Draw or write<br>your thinking.', 'Dibuja o escribe tu idea.')
        return f'<div class="name sun"><h2>{e(f[0])}<span class="es" lang="es">{f[1]}</span></h2><div class="do">{todo[0]}<span class="es" lang="es">{todo[1]}</span></div></div>'
    def bar(d):
        b = E.BARS[d][band]; lab = ('Chant of the day', 'Canto del día') if band in ('k1', '23') else ('Bar of the day', 'Rima del día')
        parts = re.split(r'(?<=[,:;!.?])\s+', b[0]); mid = min(range(1, len(parts)), key=lambda i: abs(len(' '.join(parts[:i])) - len(b[0]) / 2)) if len(parts) > 1 else 1
        ln = [' '.join(parts[:mid]), ' '.join(parts[mid:])]
        return (f'<div class="barline" data-chant><button class="beat" aria-label="{lab[0]}: start the beat">{NOTE}<b>Start the beat</b></button><div class="b" data-fit style="flex:1;max-height:180px">'
                + ''.join(f'<span class="en" data-line>{words(x)}</span>' for x in ln if x) + f'<span class="es" lang="es">{e(b[1])}</span></div><div class="role" aria-live="polite"></div></div>')
    ask = lambda t, d: f'{ixl(band, d)}<div class="q" data-fit>{two(t)}</div>'
    rev = lambda t, show='': f'<div class="q" data-fit{show}>{two(t)}</div>'
    key = lambda d: {'mon': E.MON_KEY, 'tue': E.TUE_KEY, 'wed': E.WED_KEY, 'thu': E.THU_KEY, 'fri': getattr(E, 'FRI_KEY', {})}[d].get(band)
    def nt(d, kind):
        k = key(d); f = FMT[d][0]
        if kind == 'do': return note(f'{f} · arrival', f'Look for: {k[2]}' if k else '', 'Stays up from 7:15. The light travels to announcements, then to Morning Meeting. For students arriving at different times, turn on Repeat aloud in the menu.')
        if kind == 'reveal': return note(f'{f} · reveal, two minutes', (f'Say: “{k[0]}” Give five seconds of think time, then pull an equity stick. Model: {k[1]} Look for: {k[2]}' if k else ''), {'wed': 'The picture zooms out on its own. The answer appears when it finishes, or press Next.', 'thu': 'Tap A or B for each vote. Press and hold (or right-click) to take one away.'}.get(d, 'Read it together, then start the beat for the last line.'))
        return note('Hand-off', 'Say: “Materials away.” Use your usual cue for moving to the circle.', 'The red button opens today’s Morning Meeting.')
    def hand(d):
        n = E.MM.get(d)
        if n:
            n, en, es = n; R = f'../../{C.SLUG}'
            bt = [('▶ Grade 2: K–2', 'k2'), ('▶ Grade 3: 3–5', '35')] if band == '23' else [(f'▶ {dict(k1="K–2", **{"45": "3–5", "68": "6–8"})[band]}', dict(k1='k2', **{'45': '35', '68': '68'})[band])]
            bt = ''.join(f'<a class="pill" href="{R}/lesson-{n}-{b}.html">{x[2:]} Morning Meeting</a>' if band != '23' else f'<a class="pill" href="{R}/lesson-{n}-{b}.html">{x[2:]}</a>' for x, b in bt)
            if band in ('k1', '23') and n in C.LEETEE:
                sl, ti = C.LEETEE[n]; bt += f'<a class="pill alt" href="{os.environ.get("KITREL", "../../k2-behavior-toolkit")}/{sl}/index.html">Lee &amp; Tee: {e(ti)}</a>'
            go = ('Walk to the circle. Find your spot.', 'Camina al círculo. Busca tu lugar.') if k1 else ('Materials away. Join the circle.', 'Guarda tus materiales. Únete al círculo.')
            body = (f'<svg class="art" viewBox="0 0 800 800" aria-hidden="true">{rig.ring()}<image href="shared/flame.svg" x="290" y="250" width="220" height="275" style="filter:brightness(0) invert(1)"/></svg>'
                    f'<div class="txt"><h2>Bring it to the circle<span class="es" lang="es">Al círculo</span></h2><p>{two(go)}</p><div class="mm"><span class="d">{e(en)}</span><span class="es" lang="es">{e(es)}</span><div>{bt}</div></div></div>')
            s(d, 'handoff', f'Next: Morning Meeting, {en}', f'{go[0]} Next: Morning Meeting. {en}.', f'{go[1]} Sigue: Reunión de la mañana. {es}.', body, 'on2 red', 0, nt(d, 'handoff'))
        else:
            mic = '<g transform="translate(400,400)"><circle r="330" fill="#FFD34E"/><rect x="-62" y="-210" width="124" height="240" rx="62" fill="#1D1817"/><path d="M-30-150V-30" stroke="#5b504b" stroke-width="16" stroke-linecap="round"/><path d="M-120-40a120 120 0 0 0 240 0M0 82v96M-70 182H70" fill="none" stroke="#1D1817" stroke-width="28" stroke-linecap="round"/></g>'
            s(d, 'handoff', 'Time for Friday Cypher', 'Time for Friday Cypher. Safe. Respectful. Responsible.', 'Es hora del Cypher del viernes. Seguros. Respetuosos. Responsables.',
              f'<svg class="art" viewBox="0 0 800 800" aria-hidden="true">{mic}</svg><div class="txt"><h2>Time for Friday Cypher<span class="es" lang="es">Es hora del Cypher del viernes</span></h2><p>{two(("Safe. Respectful. Responsible.", "Seguros. Respetuosos. Responsables."))}</p></div>', 'on2 red', 0, note('Hand-off', 'Report to the hallway when the announcement is made.', 'Leave this up until your class is called.'))
    # Monday
    if 'mon' in E.SDAYS:
        en, es, body = monday(band); s('mon', 'do', 'Check-In', en, es, body, 'ci', 0, nt('mon', 'do'))
        r = E.MON_REV[band]; hud = photo(PIC[('mon', band)], 'full') if ('mon', band) in PIC else clean(art2.svg(ART.HUDDLE(), label=E.HUDDLE_LAB))
        s('mon', 'reveal', 'Check-In reveal', f'{r[0]} {E.BARS["mon"][band][0]}', f'{r[1]} {E.BARS["mon"][band][1]}', frame('mon', hud, rev(r), bar('mon')), 'sp rv', 0, nt('mon', 'reveal')); hand('mon')
    # Tuesday, Friday
    if 'tue' in E.SDAYS:
        for d, D0, R0, scene, lab in (('tue', E.TUE_DO[band], E.TUE_REV[band], lambda: ART.TUE[band](), E.TUE_LAB[band]),):
            sc = photo(PIC[(d, band)], 'full') if (d, band) in PIC else clean(art2.svg(scene(), label=a(lab)))
            s(d, 'do', FMT[d][0], *D0, frame(d, sc, ask(D0, d), name(d)), 'sp', 0, nt(d, 'do'))
            s(d, 'reveal', FMT[d][0] + ' reveal', f'{R0[0]} {E.BARS[d][band][0]}', f'{R0[1]} {E.BARS[d][band][1]}', frame(d, sc, rev(R0), bar(d)), 'sp rv', 0, nt(d, 'reveal')); hand(d)
    # Wednesday
    if 'wed' in E.SDAYS:
        z = lambda: f'<svg xmlns="http://www.w3.org/2000/svg" data-zoom data-from="{E.WED_FROM[band]}" data-to="0 0 900 560" viewBox="{E.WED_FROM[band]}" role="img" aria-label="{a(E.SCENE_LAB[band])}">{ART.WED[band]()}</svg>'
        if ('wed', band) in PIC: nm, box = PIC[('wed', band)]; ph = photo(nm); z = lambda: f'<svg xmlns="http://www.w3.org/2000/svg" data-zoom data-from="{box}" data-to="0 0 1234 768" viewBox="{box}" role="img" aria-label="{a(E.SCENE_LAB[band])}"><image href="shared/{nm}.jpg" x="-71" width="1376" height="768"/></svg>'
        D0, R0 = E.WED_DO[band], E.WED_REV[band]
        s('wed', 'do', 'Zoom In', *D0, frame('wed', z(), ask(D0, 'wed'), name('wed')), 'sp', 0, nt('wed', 'do'))
        wait = f'<div class="q sun" data-show="0"><span class="en">Watch for new clues.</span><span class="es" lang="es">Busca pistas nuevas.</span></div>'
        s('wed', 'reveal', 'Zoom In reveal', f'{R0[0]} {E.BARS["wed"][band][0]}', f'{R0[1]} {E.BARS["wed"][band][1]}', frame('wed', z() + '<button class="replay">Zoom again · Otra vez</button>', wait + rev(R0, ' data-show="1-9"'), bar('wed')), 'sp rv', 1, nt('wed', 'reveal')); hand('wed')
    # Thursday
    if 'thu' in E.SDAYS:
        lbs = P.WYR.get(band) or [(x, '') for x in re.findall(r'Choice [AB]: (.*?)\.', E.WYR_LAB[band])]
        raw = re.sub(r'(<rect width="410" height="500" rx="22") fill="#fff" stroke="[^"]*" stroke-width="5"/>', r'\1 fill="none"/>', ART.WYR(band))
        raw = re.sub(r'<rect width="900" height="560" fill="#F2E7CC"/>', '', raw); raw = re.sub(r'<circle cx="46" cy="46" r="30"[^>]*/><text.*?</text>', '', raw); raw = re.sub(r'<rect x="20" y="410" width="370" height="70"[^>]*/><text.*?</text>', '', raw)
        raw = re.sub(r'<text x="205" y="1[0-4]0".*?</text>', '', raw)
        hv = '<div class="halves">' + ''.join(f'<div class="{bg}"><span class="ltr">{L}</span><svg viewBox="{x} 130 330 320" aria-hidden="true">{raw}</svg><div class="w"><span class="d">{e(t[0])}</span><span class="es" lang="es">{e(t[1])}</span></div></div>' for L, x, t, bg in (('A', 70, lbs[0], 'sun'), ('B', 500, lbs[1], 'sky'))) + '</div>'
        D0, R0 = E.THU[band], E.THU_REV[band]
        s('thu', 'do', 'Would You Rather', *D0, frame('thu', hv, ask(D0, 'thu'), name('thu')), 'sp wyr', 0, nt('thu', 'do'))
        vote = '<div class="vote"><button aria-label="Vote for A"><em>A</em><span>0</span><small>Tap to vote</small></button><button aria-label="Vote for B"><em>B</em><span>0</span><small lang="es">Toca para votar</small></button></div>'
        s('thu', 'reveal', 'Would You Rather reveal', f'{R0[0]} {E.BARS["thu"][band][0]}', f'{R0[1]} {E.BARS["thu"][band][1]}', frame('thu', hv, vote + f'<div class="q" data-fit style="margin-top:168px">{two(R0)}</div>', bar('thu')), 'sp rv', 0, nt('thu', 'reveal')); hand('thu')
    # Friday
    if 'fri' in E.SDAYS:
        do, rv = E.FRI[band]; low = band in ('k1', '23')
        sc = clean(art2.svg(art2.hollers() if low else art2.cypher(), label='Students cheer under bunting at Hallway Hollers.' if low else 'Students stand in a Friday Cypher circle, hyping the student on the mic.'))
        s('fri', 'do', 'Friday Wonder', *do, frame('fri', sc, ask(do, 'fri'), name('fri')), 'sp', 0, nt('fri', 'do'))
        s('fri', 'reveal', 'Friday Wonder reveal', f'{rv[0]} {E.BARS["fri"][band][0]}', f'{rv[1]} {E.BARS["fri"][band][1]}', frame('fri', sc, rev(rv), bar('fri')), 'sp rv', 0, nt('fri', 'reveal')); hand('fri')
    dayb = '<div class="days">' + ''.join(f'<button data-go="{d}" aria-label="{E.DATE[d][0]}">{LONG[d]}</button>' for d in E.SDAYS) + '</div>'
    who = f'<div class="who">Morning Spark<small>{SBL[band]} · Week {E.SE_WEEK}</small></div>'
    track = '<span class="seg on" style="flex:1"><i></i></span><span class="seg on dot" style="left:0;transform:none">7:15</span><span class="seg on dot" style="left:73.4%">Announcements</span><span class="seg on dot" style="left:auto;right:0;transform:none">7:45</span>'
    links = [('Student pages (PDF)', f'morning-spark-{band}-student-pages.pdf'), ('Teacher guide', 'teacher-guide.html'), ('Week package', 'index.html')]
    doc = page(f'Morning Spark · Week {E.SE_WEEK} · {E.RANGE} · {SBL[band]}', band, 'sp', S, who, track, links, N, dayb)
    pin = f'<script>/* IXL codes on the Do Now slides, pinned to IXL Week {E.IXL_WEEK} for {E.RANGE_ASCII}. */\nvar w = {E.IXL_WEEK};\nvar SNAP = {json.dumps(SNAP, ensure_ascii=False)};\n</script>' if not k1 else ''
    open(f'{SEOUT}/morning-spark-{band}.html', 'w').write(doc.replace('<script src="shared/light.js">', pin + '<script src="shared/light.js">'))


if __name__ == '__main__':
    os.makedirs(ROOT, exist_ok=True)
    build_mm()
    os.makedirs(SEOUT, exist_ok=True); shared(SEOUT)
    for b in E.SBANDS: spark(b)
    import ember_light
    draft = os.path.basename(ROOT) == 'preview'
    if not draft:
        os.makedirs(f'{ROOT}/breathing', exist_ok=True)
        for f in os.listdir(f'{REPO}/resources/breathing'):
            if not os.path.exists(f'{ROOT}/breathing/{f}'): shutil.copy(f'{REPO}/resources/breathing/{f}', f'{ROOT}/breathing/{f}')
    for b in E.SBANDS: ember_light.build(b, E, W4, SEOUT, SBL)
    if draft:   # drafts borrow the published films and toolkit instead of copying them
        for f in [f'{o}/{n}' for o in (MMOUT, SEOUT) for n in os.listdir(o) if re.match(r'(lesson|morning-spark|ember)-.*\.html$', n)]:
            t = open(f, encoding='utf-8').read(); u = t.replace('../breathing/', '../../resources/breathing/').replace('../k2-behavior-toolkit/', '../../resources/k2-behavior-toolkit/')
            if u != t: open(f, 'w', encoding='utf-8').write(u)
    json.dump(SNAP, open(f'{SEOUT}/ixl-week-{E.IXL_WEEK}-source.json', 'w'), ensure_ascii=False, indent=1)
    print('One Light built:', MMOUT, SEOUT)
