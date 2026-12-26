# Spark Week 11 scenes: New Year, Strong Start (routines, a small goal, celebrating). K-1 and 2-3 use Lee and Tee photographs from the K-2 toolkit.
import base64, os
import art7
from art2 import kid, text, bubble, wall, INK, RED, YEL, BLUE, GREEN, PURP, ORNG, PINK, TEAL
from art3 import banner, table, huddle

IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'k2-toolkit', 'assets', 'img')


def photo(name):
    d = base64.b64encode(open(f'{IMG}/{name}.jpg', 'rb').read()).decode()
    return f'<image href="data:image/jpeg;base64,{d}" width="900" height="560" preserveAspectRatio="xMidYMid slice"/>'


def huddle_ny():
    return huddle().replace('STRONGER TOGETHER · MÁS FUERTES JUNTOS', 'STRONG START · COMIENZO FUERTE').replace('Every voice!', 'Welcome back!').replace('¡Cada voz!', '¡Bienvenidos!')


def clock(x, y, h, m, r=44):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M{x} {y} V{y-24}" stroke="{INK}" stroke-width="7" stroke-linecap="round" transform="rotate({h*30+m*.5} {x} {y})"/>'
            f'<path d="M{x} {y} V{y-34}" stroke="{RED}" stroke-width="5" stroke-linecap="round" transform="rotate({m*6} {x} {y})"/>')


# ---------------- Tuesday · Picture of the Day ----------------
def first_five():
    b = [wall('#F3E3C3', '#C9A979')]
    b.append(f'<rect x="50" y="50" width="470" height="230" rx="10" fill="#234B3A" stroke="{INK}" stroke-width="8"/>' + text(285, 100, 'DO NOW', 40, YEL)
             + text(285, 148, '1. Materials out', 28, '#fff', fam='Andika,sans-serif') + text(285, 190, '2. Read the board', 28, '#fff', fam='Andika,sans-serif') + text(285, 232, '3. Start on your own', 28, '#fff', fam='Andika,sans-serif'))
    b.append(clock(600, 110, 7, 15))
    b.append(kid(190, 470, 1.0, skin=0, top=RED, hair='puffs', pose='tray') + table(70, 390, 240))
    b.append(kid(450, 470, 1.0, skin=3, top=BLUE, hair='fade', pose='tray') + table(340, 390, 220))
    b.append(f'<rect x="690" y="110" width="170" height="320" fill="#7FB3E6" stroke="{INK}" stroke-width="6"/><circle cx="712" cy="280" r="9" fill="{YEL}" stroke="{INK}" stroke-width="3"/>')
    b.append(kid(770, 490, 1.08, skin=4, top=ORNG, hair='locs', pose='stand', face='smile', flip=True))
    b.append(f'<rect x="792" y="352" width="54" height="66" rx="14" fill="{PURP}" stroke="{INK}" stroke-width="4"/>')
    return ''.join(b)


def hall_minute():
    b = [wall('#E3D6BC', '#C7AE86')]
    for x in range(40, 900, 120):
        b.append(f'<rect x="{x}" y="150" width="100" height="280" fill="#94A3B8" stroke="{INK}" stroke-width="5"/><path d="M{x+24} 182 h52 M{x+24} 198 h52" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<rect x="330" y="24" width="240" height="100" rx="14" fill="{INK}"/>' + text(450, 66, 'NEXT CLASS IN', 24, '#fff') + text(450, 110, '1:00', 42, YEL))
    b.append(kid(150, 490, 1.05, skin=1, top=TEAL, hair='curly', pose='stand', face='open'))
    b.append(kid(300, 490, 1.05, skin=5, top=PINK, hair='ponytail', pose='stand', face='open', flip=True))
    b.append(kid(680, 490, 1.08, skin=0, top='#4A5568', hair='fade', pose='wave', face='smile'))
    b.append(''.join(f'<path d="M{560-i*26} {380+i*34} h-70" stroke="{INK}" stroke-width="6" stroke-linecap="round" opacity=".55"/>' for i in range(3)))
    b.append(bubble(40, 170, 300, 64, 'Wait, one more thing!', 24))
    b.append(bubble(600, 170, 280, 64, 'Tell me at lunch!', 26))
    return ''.join(b)


# ---------------- Wednesday · Zoom In ----------------
def goal_board():
    keep, art7.flakes = art7.flakes, lambda *a, **k: ''
    try: s = art7.january_door()
    finally: art7.flakes = keep
    return (s.replace('SEE YOU IN JANUARY · NOS VEMOS EN ENERO', 'WELCOME BACK · BIENVENIDOS').replace('Rest. Return.', 'Back. Ready.')
             .replace('#E8EEF5', '#F3E3C3').replace(art7.NAVY, INK).replace(art7.CRAN, RED))


# ---------------- Thursday · Would You Rather ----------------
def wyr_ny(kind):
    keep, art7.flakes = art7.flakes, lambda *a, **k: ''
    try: s = art7.wyr_fs(kind)
    finally: art7.flakes = keep
    return s.replace('#EAF2FA', '#F2E7CC').replace('#CFE7F8" stroke="%s" stroke-width="4"/><text' % INK, '%s" stroke="%s" stroke-width="4"/><text' % (YEL, INK)).replace(art7.CRAN, RED).replace(art7.NAVY, INK)


HUDDLE = huddle_ny
WYR = wyr_ny
TUE = {'k1': lambda: photo('rv_hall'), '23': lambda: photo('rv_present'), '45': first_five, '68': hall_minute}
WED = {'k1': lambda: photo('bb_belly'), '23': goal_board, '45': goal_board, '68': goal_board}
