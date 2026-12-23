"""One Light character rig: full-body kids, portraits, and rooms.

kid() keeps the signature of art2.kid, so every existing scene is redrawn by calling install()
before the scene modules are imported. No outlines: each form is a base, a shadow plane and a light edge.
"""
SKIN = [('#7A4A2B', '#5E3620', '#94603C'), ('#98613A', '#7A4A2A', '#B47C52'), ('#AF7446', '#8E5930', '#C99061'),
        ('#C98F5C', '#A97040', '#DDAA7B'), ('#55331F', '#3E2314', '#6F4730'), ('#DDB183', '#BE8F60', '#EDCAA3')]
HAIR, HAIR2 = '#1B120E', '#3A2820'
INK = '#1D1817'


def _hx(c):
    c = c.lstrip('#')
    c = ''.join(x * 2 for x in c) if len(c) == 3 else c
    return [int(c[i:i + 2], 16) for i in (0, 2, 4)]


def mix(c, d, t):
    a, b = _hx(c), _hx(d)
    return '#%02x%02x%02x' % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


dark = lambda c, t=.24: mix(c, '#1a0c14', t)
lite = lambda c, t=.22: mix(c, '#fff6df', t)

ARMS = {
    'stand': [((-31, -130), (-47, -104), (-40, -76)), ((31, -130), (47, -104), (40, -76))],
    'wave': [((-31, -130), (-47, -104), (-40, -76)), ((31, -130), (66, -132), (62, -188))],
    'hold': [((-31, -130), (-47, -104), (-40, -76)), ((31, -130), (54, -106), (86, -128))],
    'both': [((-31, -130), (-66, -132), (-58, -190)), ((31, -130), (66, -132), (58, -190))],
    'tray': [((-31, -130), (-50, -98), (-14, -98)), ((31, -130), (50, -98), (14, -98))],
    'point': [((-31, -130), (-47, -104), (-40, -76)), ((31, -130), (58, -122), (90, -150))],
    'phone': [((-31, -130), (-52, -100), (-10, -112)), ((31, -130), (47, -104), (40, -76))],
}


def head(hy, sk, hair, face, r=30, accent='#E21C24'):
    b, d, l = sk
    o = []
    H = HAIR
    if hair == 'puffs':
        for x in (-29, 29):
            o.append(f'<circle cx="{x}" cy="{hy-25}" r="19" fill="{H}"/><circle cx="{x-4}" cy="{hy-31}" r="8" fill="{HAIR2}"/><circle cx="{x*.72}" cy="{hy-15}" r="4.5" fill="{accent}"/>')
    if hair == 'locs':
        for x, y in ((-31, 24), (-24, 38), (24, 38), (31, 24)):
            o.append(f'<path d="M{x*.8} {hy-12} Q{x*1.2} {hy+8} {x*1.05} {hy+y}" stroke="{H}" stroke-width="9" stroke-linecap="round" fill="none"/>')
    if hair == 'braids':
        for x, c in ((-29, accent), (29, '#F9DC7C')):
            o.append(f'<path d="M{x*.85} {hy-6} Q{x*1.32} {hy+28} {x*1.08} {hy+58}" stroke="{H}" stroke-width="11" stroke-linecap="round" fill="none"/><path d="M{x*1.1} {hy+14} l{-x*.1} 8 M{x*1.18} {hy+30} l{-x*.12} 8" stroke="{HAIR2}" stroke-width="3" stroke-linecap="round"/><circle cx="{x*1.08}" cy="{hy+63}" r="6" fill="{c}"/>')
    if hair == 'ponytail':
        o.append(f'<path d="M12 {hy-26} Q62 {hy-30} 46 {hy+34} Q40 {hy+2} 20 {hy-8} Z" fill="{H}"/><circle cx="24" cy="{hy-20}" r="5" fill="{accent}"/>')
    if hair == 'hijab':
        o.append(f'<path d="M-39 {hy+52} Q-46 {hy-40} 0 {hy-42} Q46 {hy-40} 39 {hy+52} Q0 {hy+66} -39 {hy+52} Z" fill="{accent}"/><path d="M14 {hy-40} Q46 {hy-36} 39 {hy+52} Q24 {hy+60} 8 {hy+60} Q34 {hy+20} 14 {hy-40} Z" fill="{dark(accent)}"/>')
    if hair != 'hijab':
        o.append(f'<ellipse cx="{-r}" cy="{hy+3}" rx="6" ry="8" fill="{d}"/><ellipse cx="{r}" cy="{hy+3}" rx="6" ry="8" fill="{d}"/>')
    # face: slightly narrower at the chin, shadow on the right
    o.append(f'<path d="M{-r} {hy-4} C{-r} {hy-38} {r} {hy-38} {r} {hy-4} C{r} {hy+18} 14 {hy+32} 0 {hy+32} C-14 {hy+32} {-r} {hy+18} {-r} {hy-4} Z" fill="{b}"/>')
    o.append(f'<path d="M12 {hy-31} C27 {hy-26} {r} {hy-16} {r} {hy-4} C{r} {hy+18} 14 {hy+32} 0 {hy+32} C20 {hy+22} 24 {hy-8} 12 {hy-31} Z" fill="{d}" opacity=".5"/>')
    cap = f'M{-r-1} {hy-1} C{-r-3} {hy-46} {r+3} {hy-46} {r+1} {hy-1} C{r-5} {hy-16} 16 {hy-20} 0 {hy-20} C-16 {hy-20} {-r+5} {hy-16} {-r-1} {hy-1} Z'
    if hair in ('fade', 'puffs', 'braids', 'ponytail', 'locs'):
        o.append(f'<path d="{cap}" fill="{H}"/>')
        o.append(f'<path d="M-20 {hy-27} Q-10 {hy-36} 4 {hy-35}" stroke="{HAIR2}" stroke-width="4" stroke-linecap="round" fill="none"/>')
        if hair in ('puffs', 'braids'):
            o.append(f'<path d="M0 {hy-36} V{hy-20}" stroke="{b}" stroke-width="2" opacity=".7"/>')
        if hair == 'locs':
            for x in (-20, -9, 3, 14):
                o.append(f'<path d="M{x} {hy-34} q-3 8 0 15" stroke="{HAIR2}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    if hair == 'curly':
        for x, y, q in ((-27, -10, 11), (-23, -24, 13), (-10, -33, 14), (6, -35, 14), (20, -27, 13), (28, -11, 11), (-2, -23, 10)):
            o.append(f'<circle cx="{x}" cy="{hy+y}" r="{q}" fill="{H}"/>')
        for x, y in ((-20, -28), (-6, -38), (10, -39)):
            o.append(f'<circle cx="{x}" cy="{hy+y}" r="5" fill="{HAIR2}"/>')
    if hair == 'cap':
        o.append(f'<path d="{cap}" fill="{accent}"/><path d="M8 {hy-21} Q38 {hy-24} 50 {hy-11} Q30 {hy-14} 8 {hy-14} Z" fill="{dark(accent)}"/><path d="M-18 {hy-28} Q-6 {hy-36} 8 {hy-34}" stroke="{lite(accent)}" stroke-width="4" stroke-linecap="round" fill="none"/>')
    if hair == 'hijab':
        o.append(f'<path d="M{-r-2} {hy+8} C{-r-6} {hy-46} {r+6} {hy-46} {r+2} {hy+8} C{r-2} {hy-16} 16 {hy-23} 0 {hy-23} C-16 {hy-23} {-r+2} {hy-16} {-r-2} {hy+8} Z" fill="{accent}"/><path d="M-20 {hy-28} Q-6 {hy-36} 8 {hy-34}" stroke="{lite(accent)}" stroke-width="4" stroke-linecap="round" fill="none"/>')
    # features
    ey = hy + 1
    brow = {'smile': (-1, -1), 'open': (-3, -3), 'flat': (0, 0), 'worried': (-4, 3), 'upset': (4, -2)}[face]
    for s in (-1, 1):
        o.append(f'<ellipse cx="{s*11}" cy="{ey}" rx="4.2" ry="5.2" fill="{INK}"/><circle cx="{s*11-1.4}" cy="{ey-1.8}" r="1.5" fill="#fff"/>')
        o.append(f'<path d="M{s*5} {ey-10+brow[0]} L{s*17} {ey-10+brow[1]}" stroke="{H}" stroke-width="3.2" stroke-linecap="round"/>' if hair != 'x' else '')
    o.append(f'<path d="M-3 {hy+11} Q0 {hy+13.5} 3.5 {hy+11}" stroke="{d}" stroke-width="3" stroke-linecap="round" fill="none"/>')
    o.append({'smile': f'<path d="M-9 {hy+17} Q0 {hy+26} 9 {hy+17}" stroke="{INK}" stroke-width="3" stroke-linecap="round" fill="none"/>',
              'open': f'<path d="M-10 {hy+16} Q0 {hy+19} 10 {hy+16} Q8 {hy+28} 0 {hy+28} Q-8 {hy+28} -10 {hy+16} Z" fill="#4a1014"/><path d="M-7 {hy+17.5} Q0 {hy+19.5} 7 {hy+17.5} L6 {hy+20.5} H-6 Z" fill="#fff"/>',
              'flat': f'<path d="M-7 {hy+20} H7" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>',
              'upset': f'<path d="M-8 {hy+21} Q0 {hy+18} 8 {hy+21}" stroke="{INK}" stroke-width="3.4" stroke-linecap="round" fill="none"/>',
              'worried': f'<path d="M-8 {hy+22} Q0 {hy+16} 8 {hy+22}" stroke="{INK}" stroke-width="3" stroke-linecap="round" fill="none"/>'}[face])
    if face in ('smile', 'open'):
        o.append(f'<circle cx="-18" cy="{hy+12}" r="5" fill="#D9543A" opacity=".28"/><circle cx="18" cy="{hy+12}" r="5" fill="#D9543A" opacity=".28"/>')
    return ''.join(o)


def kid(x, y, s=1.0, skin=0, top='#E21C24', pants='#2D3748', hair='fade', pose='stand', face='smile', shoes='#fff', flip=False, extra=''):
    sk = SKIN[skin % len(SKIN)]
    f = -1 if flip else 1
    td, tl, pd = dark(top), lite(top), dark(pants, .35)
    o = [f'<g transform="translate({x},{y}) scale({s*f},{s})"><ellipse cx="4" cy="0" rx="50" ry="8" fill="#2a1408" opacity=".22"/>']
    o.append(f'<path d="M-27 -78 L-29 -10 H-7 L-2 -60 L4 -10 H29 L27 -78 Z" fill="{pants}"/><path d="M8 -78 L11 -10 H29 L27 -78 Z" fill="{pd}"/>')
    for a, b in ((-34, -5), (3, 32)):
        o.append(f'<path d="M{a} 0 Q{a-2} -14 {a+13} -15 H{b-3} Q{b+3} -6 {b} 0 Z" fill="{shoes}"/><path d="M{a} 0 H{b} V-4 H{a} Z" fill="{dark(shoes,.3)}"/>')
    A = ARMS[pose]
    def arm(p, col, back=False):
        (x0, y0), (x1, y1), (x2, y2) = p
        t = .76
        mx, my = [(1-t)**2*a + 2*(1-t)*t*b + t*t*c for a, b, c in ((x0, x1, x2), (y0, y1, y2))]
        q1 = (x0 + (x1-x0)*t, y0 + (y1-y0)*t)
        return (f'<path d="M{x0} {y0} Q{x1} {y1} {x2} {y2}" stroke="{sk[0]}" stroke-width="13" fill="none" stroke-linecap="round"/>'
                f'<path d="M{x0} {y0} Q{q1[0]:.1f} {q1[1]:.1f} {mx:.1f} {my:.1f}" stroke="{col}" stroke-width="19" fill="none" stroke-linecap="round"/>'
                f'<circle cx="{x2}" cy="{y2}" r="8.5" fill="{sk[0]}"/>')
    front = pose in ('tray', 'phone')
    if not front:
        o += [arm(A[0], top), arm(A[1], td)]
    o.append(f'<path d="M-9 -160 H9 V-136 Q0 -128 -9 -136 Z" fill="{sk[1]}"/>')
    o.append(f'<path d="M-32 -72 Q-36 -112 -35 -128 Q-30 -146 -10 -147 Q0 -138 10 -147 Q30 -146 35 -128 Q36 -112 32 -72 Q0 -66 -32 -72 Z" fill="{top}"/>')
    o.append(f'<path d="M10 -147 Q30 -146 35 -128 Q36 -112 32 -72 Q22 -69 10 -69 Q22 -110 10 -147 Z" fill="{td}"/>')
    o.append(f'<path d="M-29 -122 Q-27 -138 -15 -141" stroke="{tl}" stroke-width="4" stroke-linecap="round" fill="none"/>')
    if front:
        o += [arm(A[0], top), arm(A[1], td)]
    acc = '#7B4FBF' if hair == 'hijab' else ('#2B6CB0' if hair == 'cap' else ('#F9DC7C' if _hx(top)[0] > 200 and _hx(top)[1] < 90 else '#E21C24'))
    o.append(head(-184, sk, hair, face, accent=acc))
    o.append(extra + '</g>')
    return ''.join(o)


def face(cx, cy, s, skin, hair, expr='smile', accent='#7B4FBF'):
    """Head only, centred on (cx, cy)."""
    return f'<g transform="translate({cx},{cy}) scale({s})">{head(0, SKIN[skin % 6], hair, expr, accent=accent)}</g>'


def bust(skin, hair, top, expr='flat', accent='#E21C24', hood=True):
    """Head and shoulders, large enough to read from the back row. viewBox 0 0 640 640."""
    td, tl = dark(top), lite(top)
    sk = SKIN[skin % 6]
    o = [f'<path d="M20 640 C30 500 110 452 236 430 Q320 470 404 430 C530 452 610 500 620 640 Z" fill="{top}"/>',
         f'<path d="M404 430 C530 452 610 500 620 640 H410 Q452 520 404 430 Z" fill="{td}"/>',
         f'<path d="M62 610 C76 530 120 492 196 472" stroke="{tl}" stroke-width="10" stroke-linecap="round" fill="none"/>']
    if hood:
        o.append(f'<path d="M190 446 Q200 392 262 388 H378 Q440 392 450 446 Q400 500 320 520 Q240 500 190 446 Z" fill="{td}"/><path d="M236 430 Q250 408 280 404 H360 Q390 408 404 430 Q370 472 320 482 Q270 472 236 430 Z" fill="{dark(top,.45)}"/>')
        o.append(f'<path d="M282 486 V570 M358 486 V552" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<path d="M268 340 H372 V436 Q320 480 268 436 Z" fill="{sk[1]}"/>')
    o.append(f'<g transform="translate(320,238) scale(5.4)">{head(0, sk, hair, expr, accent=accent)}</g>')
    return ''.join(o)


CAST = [(0, 'puffs', '#FFD34E'), (3, 'curly', '#2B6CB0'), (5, 'ponytail', '#D53F8C'), (4, 'locs', '#1F8A8A'),
        (2, 'hijab', '#7B4FBF'), (1, 'braids', '#F2A007'), (3, 'fade', '#2F855A'), (0, 'cap', '#2B6CB0'), (2, 'curly', '#FFD34E'), (4, 'puffs', '#F2A007')]


_N = [0]
def ring(n=10, R=300, s=1.75, cx=400, cy=400):
    """The circle: faces around the light."""
    import math
    o = []; _N[0] += 1; u = _N[0]
    order = sorted(range(n), key=lambda i: math.sin(2*math.pi*i/n - math.pi/2))
    for i in order:
        t = 2*math.pi*i/n - math.pi/2
        k, h, c = CAST[i % len(CAST)]
        x, y = cx + R*math.cos(t), cy + R*math.sin(t)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{44*s:.0f}" fill="{c}"/><clipPath id="rc{u}-{i}"><circle cx="{x:.0f}" cy="{y:.0f}" r="{44*s:.0f}"/></clipPath><g clip-path="url(#rc{u}-{i})"><path d="M{x-46*s:.0f} {y+70*s:.0f} Q{x:.0f} {y+14*s:.0f} {x+46*s:.0f} {y+70*s:.0f} Z" fill="{dark(c)}"/>{face(round(x), round(y+3*s), s*.92, k, h, "open" if i % 3 == 0 else "smile")}</g>')
    return ''.join(o)


def wall(color='#EAD9B8', floor='#C9A979'):
    c, f = color, floor
    return (f'<rect width="900" height="560" fill="{c}"/><path d="M0 0 H420 L180 432 H0 Z" fill="{lite(c,.45)}" opacity=".7"/>'
            f'<path d="M560 0 H760 L560 432 H360 Z" fill="{lite(c,.45)}" opacity=".5"/>'
            f'<rect y="414" width="900" height="18" fill="{dark(c,.18)}"/><rect y="432" width="900" height="128" fill="{f}"/><rect y="432" width="900" height="14" fill="{dark(f,.2)}" opacity=".6"/>')


def install():
    """Redraw the scene library with this rig. Call before importing art3..artN."""
    import art2
    art2.kid, art2.wall = kid, wall
