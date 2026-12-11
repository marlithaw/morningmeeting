# Spark Week 10 scenes: Finish Strong, Shine Bright (growth since August, celebrating the Matchbook way, ready to rest and return). Winter touches.
from art2 import kid, text, bubble, flame, points, wall, svg, INK, RED, YEL, BLUE, GREEN, PURP, ORNG, PINK, TEAL
from art3 import banner, table, huddle
from art6 import flakes, window, NAVY, ICE, CRAN


def huddle_fs():
    s = huddle().replace(text(480, 36 + 40 + 34 * .36, 'STRONGER TOGETHER · MÁS FUERTES JUNTOS', 34, YEL),
                         text(480, 36 + 40 + 30 * .36, 'FINISH STRONG · TERMINAMOS FUERTES', 30, YEL))
    return s.replace('Every voice!', 'Look how far!').replace('¡Cada voz!', '¡Cuánto crecimos!') + flakes([(60, 300), (870, 320), (40, 420), (880, 200)], col='#9FC6E8', s=.8)


def lights(y=128):
    cols = [RED, YEL, GREEN, BLUE, ORNG, PINK]
    out = [f'<path d="M40 {y} Q245 {y + 34} 450 {y} Q655 {y + 34} 860 {y}" stroke="{INK}" stroke-width="3" fill="none"/>']
    for i, x in enumerate(range(70, 860, 60)):
        u = ((x - 40) % 410) / 410
        dy = 34 * 2 * u * (1 - u) + 12
        out.append(f'<ellipse cx="{x}" cy="{y + dy}" rx="8" ry="12" fill="{cols[i % 6]}" stroke="{INK}" stroke-width="2"/>')
    return ''.join(out)


def spot(x, y=476, r=70, col='#9FC6E8'):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="16" fill="none" stroke="{col}" stroke-width="6" stroke-dasharray="14 8"/>'


# ---------------- Tuesday · Picture of the Day ----------------
def party_spots():
    b = [wall('#EAF2FA', '#C9B48E'), banner('CLASS PARTY · FIESTA', CRAN, '#fff', fs=36), lights()]
    for x, sk, c, h, pose in ((170, 0, PINK, 'puffs', 'both'), (450, 3, GREEN, 'fade', 'wave'), (730, 1, ORNG, 'braids', 'both')):
        b.append(spot(x))
        b.append(kid(x, 476, .9, skin=sk, top=c, hair=h, pose=pose, face='open'))
    b.append(f'<g transform="translate(450,190)">{flakes([(0, 0), (-260, 40), (260, 40)], col="#9FC6E8", s=1.1)}</g>')
    b.append(bubble(560, 200, 240, 58, 'Go, friends!', 24, 'right'))
    return ''.join(b)


def circle_invite():
    b = [wall('#EAF2FA', '#C9B48E'), banner('CLASS PARTY · FIESTA', NAVY, '#fff', fs=36), lights()]
    for x, sk, c, h in ((350, 4, BLUE, 'locs'), (470, 2, YEL, 'curly'), (590, 5, TEAL, 'ponytail')):
        b.append(kid(x, 470, .82, skin=sk, top=c, hair=h, pose='both', face='open'))
    b.append(kid(160, 480, .9, skin=0, top=PINK, hair='puffs', pose='stand', face='worried'))
    b.append(kid(760, 480, .95, skin=1, top=GREEN, hair='braids', pose='point', face='smile', flip=True))
    b.append(bubble(560, 170, 290, 60, 'Come join us!', 26, 'right'))
    return ''.join(b)


def hype_board():
    b = [wall('#EAF2FA', '#C9B48E'), window(700, 90, 170, 130)]
    b.append(f'<g transform="translate(330,250) rotate(-1.5)"><rect x="-280" y="-190" width="560" height="360" fill="#fff" stroke="{INK}" stroke-width="5"/>'
             + text(0, -142, 'SHOUT-OUT BOARD', 32, CRAN)
             + text(-252, -92, '★ Andre: knows his 5s and 10s!', 22, NAVY, anchor='start', fam='Andika,sans-serif')
             + text(-252, -50, '★ Lucia: helped a new student', 22, NAVY, anchor='start', fam='Andika,sans-serif')
             + text(-226, -18, 'find the cafeteria', 22, NAVY, anchor='start', fam='Andika,sans-serif')
             + text(-252, 24, '★ Room 63: 5 days on time in a row', 22, NAVY, anchor='start', fam='Andika,sans-serif')
             + text(-252, 66, '★ Malik: stayed calm and walked away', 22, NAVY, anchor='start', fam='Andika,sans-serif')
             + text(0, 136, 'Add yours! No put-downs.', 22, BLUE) + '</g>')
    b.append(kid(790, 500, .8, skin=3, top=PURP, hair='hijab', pose='point', flip=True))
    return ''.join(b)


def good_game():
    b = [wall('#E3ECF6', '#C9B48E'), banner('DANCE-OFF · CONCURSO DE BAILE', NAVY, YEL, fs=32), lights(124)]
    b.append(f'<rect x="60" y="150" width="200" height="70" rx="10" fill="{YEL}" stroke="{INK}" stroke-width="4"/>' + text(160, 196, 'WINNERS!', 30, CRAN))
    b.append(kid(170, 480, .9, skin=2, top=CRAN, hair='fade', pose='both', face='open'))
    b.append(kid(380, 480, 1.0, skin=4, top=BLUE, hair='cap', pose='hold', face='smile'))
    b.append(kid(560, 480, 1.0, skin=0, top=GREEN, hair='locs', pose='hold', face='smile', flip=True))
    b.append(f'<circle cx="470" cy="352" r="16" fill="{YEL}" stroke="{INK}" stroke-width="3"/>')
    b.append(kid(760, 480, .9, skin=5, top=TEAL, hair='puffs', pose='stand', face='smile', flip=True))
    b.append(bubble(300, 190, 200, 58, 'Good game.', 24))
    b.append(bubble(560, 250, 260, 58, 'Y’all were fire.', 22, 'right'))
    return ''.join(b)


# ---------------- Wednesday · Zoom In ----------------
def january_door():
    b = [wall('#E8EEF5', '#C9B48E'), banner('SEE YOU IN JANUARY · NOS VEMOS EN ENERO', NAVY, '#fff', fs=30)]
    b.append(f'<rect x="60" y="140" width="170" height="290" fill="#7FB3E6" stroke="{INK}" stroke-width="6"/><circle cx="210" cy="290" r="9" fill="{YEL}" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<rect x="80" y="170" width="130" height="80" rx="6" fill="#fff" stroke="{INK}" stroke-width="3"/>' + text(145, 202, 'ROOM 63', 20, CRAN) + text(145, 232, 'Rest. Return.', 16, NAVY, fam='Andika,sans-serif'))
    b.append(f'<rect x="520" y="140" width="340" height="270" rx="10" fill="#fff" stroke="{INK}" stroke-width="5"/>'
             + text(690, 180, 'MY JANUARY GOAL', 26, CRAN))
    notes = [(540, 200, YEL, 'Read 15 min', 'most days'), (700, 200, '#BFE3C0', '6s facts', '5 min a day'), (540, 300, '#F8C8DC', 'On time', 'every day'), (700, 300, '#CFE7F8', 'Calm tool:', 'belly breath')]
    for x, y, c, l1, l2 in notes:
        b.append(f'<rect x="{x}" y="{y}" width="145" height="90" fill="{c}" stroke="{INK}" stroke-width="3"/>'
                 + text(x + 72, y + 38, l1, 19, INK, fam='Andika,sans-serif') + text(x + 72, y + 68, l2, 17, INK, fam='Andika,sans-serif'))
    b.append(kid(320, 480, .92, skin=2, top=GREEN, hair='curly', pose='wave', face='smile'))
    b.append(kid(430, 490, 1.05, skin=4, top=PURP, hair='locs', pose='point', face='smile', flip=True))
    b.append(f'<path d="M290 330 h70 v60 h-70 z" fill="{BLUE}" stroke="{INK}" stroke-width="3"/><path d="M300 330 q25 -26 50 0" stroke="{INK}" stroke-width="4" fill="none"/>' + text(325, 368, 'CALM', 13, '#fff'))
    b.append(flakes([(880, 110), (480, 110), (30, 120), (480, 300)], col='#9FC6E8', s=.8))
    return ''.join(b)


# ---------------- Thursday · Would You Rather ----------------
def wyr_fs(kind):
    b = [f'<rect width="900" height="560" fill="#EAF2FA"/>' + flakes([(450, 40), (450, 520), (20, 280), (880, 280)], col='#9FC6E8', s=.9)]

    def panel(x, title, inner, letter):
        return (f'<g transform="translate({x},30)"><rect width="410" height="500" rx="22" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                f'<circle cx="46" cy="46" r="30" fill="{CRAN}"/>{text(46, 58, letter, 34, "#fff")}<g>{inner}</g>'
                f'<rect x="20" y="410" width="370" height="70" rx="14" fill="#CFE7F8" stroke="{INK}" stroke-width="4"/>{text(205, 456, title, 24, NAVY)}</g>')
    if kind == 'k1':
        a = kid(205, 390, .95, skin=0, top=PINK, hair='puffs', pose='both', face='open') + text(205, 110, 'BIG CHEER', 28, CRAN)
        bb = kid(205, 390, .95, skin=3, top=GREEN, hair='fade', pose='both', face='smile') + ''.join(f'<path d="M{205 + dx} 170 l-8 -14 M{205 + dx} 170 l8 -14" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>' for dx in (-60, 60)) + text(205, 110, 'SILENT CHEER', 28, BLUE)
        b.append(panel(30, 'BIG CHEER', a, 'A') + panel(460, 'SILENT CHEER', bb, 'B'))
    elif kind == '23':
        a = kid(140, 390, .85, skin=2, top=ORNG, hair='braids', pose='point', face='open') + kid(290, 390, .85, skin=4, top=BLUE, hair='fade', pose='stand', face='smile', flip=True) + text(205, 110, 'GIVE ONE', 28, CRAN)
        bb = kid(140, 390, .85, skin=1, top=TEAL, hair='curly', pose='point', face='open') + kid(290, 390, .85, skin=5, top=PINK, hair='ponytail', pose='both', face='smile', flip=True) + text(205, 110, 'GET ONE', 28, BLUE)
        b.append(panel(30, 'GIVE A SHOUT-OUT', a, 'A') + panel(460, 'GET A SHOUT-OUT', bb, 'B'))
    elif kind == '45':
        a = kid(205, 390, 1.0, skin=1, top=PURP, hair='hijab', pose='both', face='open') + f'<circle cx="205" cy="140" r="28" fill="{YEL}" stroke="{INK}" stroke-width="4"/>' + text(205, 150, '★', 30, CRAN)
        bb = ''.join(kid(90 + i * 115, 390, .7, skin=i + 2, top=[TEAL, CRAN, BLUE][i], hair=['fade', 'puffs', 'locs'][i], pose='both', face='open') for i in range(3)) + text(205, 110, 'TEAM GOAL', 28, BLUE)
        b.append(panel(30, 'MY GOAL, MY WIN', a, 'A') + panel(460, 'OUR CLASS GOAL', bb, 'B'))
    else:
        a = f'<rect x="105" y="130" width="200" height="200" rx="14" fill="{YEL}" stroke="{INK}" stroke-width="5"/>' + text(205, 225, 'ONE', 40, CRAN) + text(205, 270, 'BIG GOAL', 30, NAVY)
        bb = ''.join(f'<rect x="{70 + i * 95}" y="{170 + (i % 2) * 40}" width="80" height="110" rx="10" fill="{c}" stroke="{INK}" stroke-width="4"/>' for i, c in enumerate(['#BFE3C0', '#F8C8DC', '#CFE7F8'])) + text(205, 130, '3 SMALL HABITS', 28, BLUE)
        b.append(panel(30, 'ONE BIG GOAL', a, 'A') + panel(460, 'THREE SMALL HABITS', bb, 'B'))
    return ''.join(b)


HUDDLE = huddle_fs
WYR = wyr_fs
TUE = {'k1': party_spots, '23': circle_invite, '45': hype_board, '68': good_game}
WED = {'k1': january_door, '23': january_door, '45': january_door, '68': january_door}
