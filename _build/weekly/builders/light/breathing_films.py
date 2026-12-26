"""Breathing films for grades 6 to 8. Original scenes, drawn here: no stock footage, no licensed audio.
    python3 breathing_films.py city still 3 9 20      python3 breathing_films.py court render
Needs inter.ttf beside it (shared/inter.woff2 saved as TTF with fonttools). Finished copies are in resources/breathing."""
import sys, math, subprocess, os, wave
import numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1920, 1080, 30
rng = np.random.default_rng(7)
GOLD, WHITE = (255, 214, 120), (255, 250, 240)
ease = lambda x: x * x * (3 - 2 * x)
clamp = lambda x, a=0., b=1.: max(a, min(b, x))

def canvas(draw, w=W, h=H):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); draw(c); s.flush()
    a = np.frombuffer(s.get_data(), np.uint8).reshape(h, s.get_stride() // 4, 4)[:, :w]
    return a[..., [2, 1, 0]].copy(), a[..., 3].copy()          # premultiplied RGB, alpha

def grad(stops, n=H):
    """vertical gradient as float rows"""
    y = np.linspace(0, 1, n); p = [s[0] for s in stops]
    return np.stack([np.interp(y, p, [s[1][k] for s in stops]) for k in range(3)], 1)

def dither(f): return np.clip(f + rng.normal(0, 1.1, f.shape[:2])[..., None] + rng.uniform(-.5, .5, f.shape), 0, 255).astype(np.uint8)

def glow(r, core, col, fall=2.4, amp=1.):
    """soft light sprite: white-hot core into colour"""
    y, x = np.mgrid[-r:r, -r:r].astype(np.float32); d = np.sqrt(x * x + y * y)
    halo = np.clip(1 - d / r, 0, 1) ** fall * amp; hot = np.clip((core + 1.2 - d) / 2.4, 0, 1); rim = np.exp(-np.clip(d - core, 0, None) / (core * .55)) * .75
    o = np.stack([np.clip(halo * col[k] * .62 + rim * col[k] + hot * 255, 0, 255) for k in range(3)], 2)
    return dither(o) * (d < r)[..., None].astype(np.uint8)

def add(fr, sp, x, y, k=1.):
    r = sp.shape[0] // 2; x, y = int(round(x)) - r, int(round(y)) - r
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + 2 * r), min(H, y + 2 * r)
    if x1 <= x0 or y1 <= y0: return
    s = sp[y0 - y:y1 - y, x0 - x:x1 - x]
    if k < .995: s = cv2.convertScaleAbs(s, alpha=k)
    fr[y0:y1, x0:x1] = cv2.add(fr[y0:y1, x0:x1], s)

_f = {}
def font(sz, wt):
    if (sz, wt) not in _f:
        f = ImageFont.truetype('inter.ttf', sz); ax = f.get_variation_axes(); f.set_variation_by_axes([wt if len(ax) == 1 else (min(32, 32) if i == 0 and len(ax) == 2 else wt) for i in range(len(ax))]); _f[sz, wt] = f
    return _f[sz, wt]

class Text:
    """pre-drawn line, composited with alpha k; a soft shadow keeps it readable over light"""
    def __init__(s, t, sz, wt, col=WHITE, shade=.55):
        f = font(sz, wt); b = f.getbbox(t); p = 44; s.w, s.h = b[2] - b[0], b[3] - b[1]
        im = Image.new('L', (s.w + 2 * p, s.h + 2 * p)); ImageDraw.Draw(im).text((p - b[0], p - b[1]), t, font=f, fill=255)
        s.a = np.asarray(im); s.sh = cv2.convertScaleAbs(cv2.GaussianBlur(s.a, (0, 0), 14), alpha=shade * 1.7); s.c, s.p = col, p; s.asc = -b[1]
    def put(s, fr, cx, cy, k=1., left=False):
        if k <= .01: return
        x = int(round(cx - (0 if left else s.w / 2))) - s.p; y = int(round(cy - s.h / 2)) - s.p; h, w = s.a.shape
        r = fr[y:y + h, x:x + w].astype(np.uint16); sh = (255 - (s.sh * k)).astype(np.uint16)[..., None]; r = r * sh // 255
        a = (s.a * k).astype(np.uint16)[..., None]; r = (r * (255 - a) + np.array(s.c, np.uint16) * a) // 255; fr[y:y + h, x:x + w] = r.astype(np.uint8)

# --------------------------------------------------------------- timing

class Film:
    intro, outro = 7.0, 5.0
    def __init__(s): s.cyc = sum(n for _, n in s.phases); s.T = s.intro + s.rounds * s.cyc + s.outro
    def at(s, t):
        """round, phase index, seconds into phase, breath fullness 0..1"""
        u = t - s.intro
        if u < 0: return -1, 0, 0., 0.
        r = int(u // s.cyc)
        if r >= s.rounds: return s.rounds, 0, 0., 0.
        u -= r * s.cyc
        for i, (k, n) in enumerate(s.phases):
            if u < n: break
            u -= n
        b = {'in': ease(u / n), 'hold': 1., 'out': 1 - ease(u / n), 'rest': 0.}[k]
        return r, i, u, b
    def words(s, fr, t, r, i, u):
        k, n = s.phases[i]
        if 0 <= r < s.rounds:
            c = int(u); f = clamp((u - c) / .22); s.num[int(n) - c].put(fr, *s.numat, k=.55 + .45 * f)
            f = clamp(u / .35) * clamp((n - u) / .25); en, es = s.lab[i]; en.put(fr, W / 2, s.wy, f); es.put(fr, W / 2, s.wy + 74, f)
        for q in range(s.rounds):
            on = r > q or (r == q); cx, cy = s.dots[0] + q * 46, s.dots[1]; cv2.circle(fr, (int(cx), int(cy)), 11, GOLD if on else (120, 104, 104), -1 if on else 2, cv2.LINE_AA)
        if t < s.intro:
            f = clamp(t / .8) * clamp((s.intro - t) / .7)
            for tx, y in s.introt: tx.put(fr, W / 2, y, f)
        if r == s.rounds:
            v = t - (s.T - s.outro); f = clamp((v - .3) / .9)
            for tx, y in s.outrot: tx.put(fr, W / 2, y, f)
    def build(s):
        s.num = {n: Text(str(n), 320, 400, WHITE, .4) for n in range(1, 9)}
        s.lab = [(Text(a, 74, 600), Text(b, 44, 400, (255, 232, 190))) for a, b in s.copy]

# --------------------------------------------------------------- 4-7-8 over the city

class City(Film):
    name, title, rounds = 'city', '4-7-8', 4
    phases = [('in', 4), ('hold', 7), ('out', 8)]
    copy = [('Breathe in through your nose', 'Inhala por la nariz'), ('Hold. Stay loose', 'Mantén el aire. Sin tensión'), ('Breathe out slowly through your mouth', 'Exhala despacio por la boca')]
    numat, wy, dots = (W / 2, 392), 905, (1660, 118)
    X0, X1, HZ, TOP = 150, 1770, 742, 205
    def path(s, p):
        x = s.X0 + (s.X1 - s.X0) * p; a, b = 4 / 19, 11 / 19; h = s.HZ - s.TOP
        y = s.HZ - h * ease(p / a) if p < a else s.TOP if p < b else s.TOP + h * ease((p - b) / (1 - b))
        return x, y
    def build(s):
        super().build(); r = np.random.default_rng(11); hz = s.HZ
        low = grad([(0, (9, 8, 22)), (.35, (22, 13, 38)), (.62, (56, 20, 48)), (hz / H, (120, 42, 50)), (hz / H + .001, (22, 10, 26)), (1, (7, 5, 14))])
        high = grad([(0, (30, 16, 50)), (.3, (84, 28, 66)), (.52, (176, 62, 60)), (hz / H, (255, 160, 86)), (hz / H + .001, (70, 26, 42)), (1, (16, 8, 24))])
        s.low, s.high = [np.repeat(g[:, None], W, 1) for g in (low, high)]
        for _ in range(230):
            x, y, m = r.integers(0, W), int(r.uniform(0, 1) ** 1.5 * 560), r.uniform(.25, 1) * 190; cv2.circle(s.low, (int(x), y), 1, (m, m * .95, m * .85), -1, cv2.LINE_AA)
        # thin cloud bands catch the light
        cl = cv2.resize(r.normal(0, 1, (26, 14)).astype(np.float32), (W, 560), interpolation=cv2.INTER_CUBIC); cl = np.clip(cl - .35, 0, 1.4) * np.sin(np.linspace(0, np.pi, 560))[:, None]
        s.high[130:690] += cl[..., None] * np.array([60, 26, 14]); s.low[130:690] += cl[..., None] * np.array([12, 5, 12])
        # skyline in three depths; windows carry a threshold so the city lights up with the breath
        sky_a = np.zeros((H, W), np.uint8); win = np.zeros((H, W), np.uint8); cols = []
        def tower(c, x, w, h, top):
            c.rectangle(x, hz - h, w, h + 2)
            if top == 'spire': c.move_to(x + w * .3, hz - h); c.line_to(x + w * .5, hz - h - 74); c.line_to(x + w * .7, hz - h)
            if top == 'twin':
                for q in (.24, .76): c.rectangle(x + w * q - 3, hz - h - 66, 6, 68)
                c.rectangle(x + w * .12, hz - h - 18, w * .76, 20)
            if top == 'step': c.rectangle(x + w * .2, hz - h - 24, w * .6, 26); c.rectangle(x + w * .36, hz - h - 44, w * .28, 24)
            if top == 'slant': c.move_to(x, hz - h); c.line_to(x + w, hz - h - 42); c.line_to(x + w, hz - h)
            if top == 'dome': c.arc(x + w / 2, hz - h, w * .4, math.pi, 0)
        layers = []
        for depth, (lo, hi, wl, wh, dens) in enumerate(((60, 170, 60, 120, 0), (70, 215, 56, 104, 1), (34, 120, 70, 150, 1))):
            B = []; x = -20
            while x < W + 20:
                w = int(r.uniform(wl, wh)); mid = math.exp(-((x + w / 2 - W * .5) / (W * .3)) ** 2); h = int(lo + (hi - lo) * (.25 + .75 * mid) * r.uniform(.55, 1)); B.append([x, w, h, r.choice(['flat', 'flat', 'step', 'slant', 'dome', 'flat'])]); x += w + int(r.uniform(-4, 10 if depth else 2))
            if depth == 1:
                k = min(range(len(B)), key=lambda i: abs(B[i][0] - W * .44)); B[k][2:] = [262, 'twin']; B[k + 2][2:] = [232, 'spire']; B[k - 3][2:] = [205, 'step']
            _, a = canvas(lambda c: [tower(c, *b) or c.fill() for b in B]); layers.append(a)
            if dens:
                for x0, w, h, _ in B:
                    win[hz - h:hz, max(0, x0):max(0, x0 + w)] = 0
                    for yy in range(hz - h + 12, hz - 12, 15):
                        for xx in range(x0 + 9, x0 + w - 12, 13):
                            if 0 <= xx < W - 8 and r.random() < .5: win[yy:yy + 7, xx:xx + 6] = r.integers(12, 250)
        # monument: a slim column that reads against the sky
        def mon(c): c.rectangle(1246, hz - 176, 16, 176); c.fill(); c.rectangle(1236, hz - 186, 36, 12); c.fill(); c.arc(1254, hz - 200, 9, 0, 7); c.fill(); c.move_to(1218, hz); c.line_to(1242, hz - 40); c.line_to(1266, hz - 40); c.line_to(1290, hz); c.fill()
        _, m = canvas(mon); layers[1] = cv2.max(layers[1], m); win[m > 0] = 0
        for a, cl_, ch in zip(layers, ((58, 22, 46), (30, 13, 32), (15, 8, 20)), ((150, 58, 62), (66, 26, 44), (26, 12, 26))):
            k = a[..., None] / 255.; s.low = s.low * (1 - k) + np.array(cl_) * k; s.high = s.high * (1 - k) + np.array(ch) * k
        s.win = win; tint = r.uniform(0, 1, (H // 15 + 1, W // 13 + 1)); s.wc = np.zeros((H, W, 3), np.uint8); s.wc[win > 0] = (255, 206, 120); s.wb = cv2.GaussianBlur(s.wc, (0, 0), 7)
        # path, unlit in the sky and lit as a separate additive layer
        pts = [s.path(i / 600) for i in range(601)]
        def line(w, col, al): return lambda c: (c.set_source_rgba(*[v / 255 for v in col], al), c.set_line_width(w), c.set_line_join(1), c.set_line_cap(1), c.move_to(*pts[0]), [c.line_to(*p) for p in pts], c.stroke())
        u, _ = canvas(line(3, (255, 236, 214), .30)); s.low += u; s.high += u
        L, _ = canvas(line(6, (255, 236, 190), 1)); G = cv2.GaussianBlur(canvas(line(16, (255, 170, 80), .9))[0], (0, 0), 16); s.lit = cv2.add(L, G)
        s.low, s.high = dither(s.low), dither(s.high)
        s.orb, s.big = glow(230, 24, (255, 190, 96)), glow(620, 2, (255, 128, 58), 2.1, .8); s.big[600:640, 600:640] = s.big[600:640, 590:591]
        s.tick = [Text(t, 46, 600, (255, 224, 170), .3) for t in '478']; yy, xx = np.mgrid[0:H - hz, 0:W].astype(np.float32); s.gx, s.gy = xx, yy
        s.introt = [(Text('4-7-8 breathing', 150, 600), 330), (Text('In for 4. Hold for 7. Out for 8.', 60, 500), 480), (Text('Inhala en 4. Mantén 7. Exhala en 8.', 42, 400, (255, 232, 190)), 552), (Text('If holding does not feel good, just breathe slowly.', 46, 500), 900), (Text('Si no te sientes bien al mantener el aire, solo respira despacio.', 36, 400, (255, 232, 190)), 962)]
        s.outrot = [(Text('Let your breath go back to normal.', 74, 600), 440), (Text('Deja que tu respiración vuelva a la normalidad.', 44, 400, (255, 232, 190)), 520)]
    def frame(s, t):
        r, i, u, b = s.at(t); hz = s.HZ; act = 0 <= r < s.rounds; bb = .06 + .94 * b
        p = (sum(n for _, n in s.phases[:i]) + u) / s.cyc if act else 0; x, y = s.path(p); vis = clamp((t - s.intro + 1.2) / 1.2) if r < 0 else 1 if act else clamp(1 - (t - s.T + s.outro) / 1.5)
        if r == s.rounds: x, y = s.path(1)
        fr = cv2.addWeighted(s.high, bb, s.low, 1 - bb, 0)
        add(fr, s.big, x, y, (.35 + .65 * b) * vis)
        # keep the towers in front of the light
        lut = np.clip((bb * 285 - np.arange(256)) * 9, 0, 255).astype(np.uint8); lut[0] = 0
        y0 = hz - 300; m = cv2.LUT(s.win[y0:hz], lut); lw = cv2.multiply(s.wc[y0:hz], cv2.merge([m] * 3), scale=1 / 255 * .92); fr[y0:hz] = cv2.add(fr[y0:hz], lw); fr[y0:hz] = cv2.add(fr[y0:hz], cv2.convertScaleAbs(s.wb[y0:hz], alpha=.5 * b))
        if act:
            xi = int(x); a = max(0, int(s.X0) - 40); q = clamp(min(1, (1 - p) / .06)) if p > .94 else 1; seg = s.lit[:, a:xi]; fr[:, a:xi] = cv2.add(fr[:, a:xi], seg if q == 1 else cv2.convertScaleAbs(seg, alpha=max(.0, q)))
        add(fr, s.orb, x, y, vis)
        # water: the scene mirrored, rippled, darkened
        n = H - hz; mir = fr[hz - n:hz][::-1]; ph = t * 1.5; dep = s.gy / n
        mx = s.gx + (np.sin(s.gy * .23 + ph * 1.7) * 7 + np.sin(s.gy * .071 - ph) * 12) * (.25 + dep); my = np.clip(s.gy * 1.0 + np.sin(s.gy * .35 + s.gx * .012 + ph * 2) * 5 * dep, 0, n - 1)
        w = cv2.remap(mir, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); w = cv2.GaussianBlur(w, (1, 5), 0)
        fr[hz:] = cv2.addWeighted(w, .5, fr[hz:], .42, 0); fr[hz:hz + 2] = cv2.add(fr[hz:hz + 2], (40, 20, 16, 0))
        # sun glitter column under the orb
        if t >= 0:
            for tx, pos, k in zip(s.tick, (.085, .395, .85), range(3)):
                px, py = s.path(pos); tx.put(fr, px + (-52 if k == 0 else 0 if k == 1 else 52), py - (6 if k == 0 else 78 if k == 1 else 34), .95 if act and i == k else .42)
        s.words(fr, t, r, i, u); return fr

# --------------------------------------------------------------- box breathing around the paint

class Court(Film):
    name, title, rounds = 'court', 'Box breathing', 5
    phases = [('in', 4), ('hold', 4), ('out', 4), ('rest', 4)]
    copy = [('Breathe in', 'Inhala'), ('Hold', 'Mantén el aire'), ('Breathe out', 'Exhala'), ('Rest', 'Descansa')]
    numat, wy, dots = (W / 2, 520), 700, (1620, 118)
    def build(s):
        super().build(); r = np.random.default_rng(5); S = 1600                              # court drawn flat, then laid down in perspective
        a = r.normal(0, 1, (S, S)).astype(np.float32); tex = cv2.GaussianBlur(a, (0, 0), 1.1) * 15 + cv2.resize(r.normal(0, 1, (40, 40)).astype(np.float32), (S, S), interpolation=cv2.INTER_CUBIC) * 9
        base = np.empty((S, S, 3), np.float32); base[:] = (58, 66, 104); bx0, bx1, by0, by1 = 560, 1040, 540, 1020; s.box = (bx0, bx1, by0, by1); base[by0:by1, bx0:bx1] = (196, 62, 48)
        base += tex[..., None]
        for q_ in range(5):   # hairline cracks, kept off the paint
            p = np.array([[380., 700.], [1240., 860.], [300., 1100.], [1300., 560.], [800., 1300.]][q_]); d = r.uniform(0, 6.28)
            for _ in range(60): d += r.normal(0, .25); q = p + 16 * np.array([math.cos(d), math.sin(d)]); (bx0 - 20 < q[0] < bx1 + 20 and by0 - 20 < q[1] < by1 + 20) or cv2.line(base, tuple(p.astype(int).tolist()), tuple(q.astype(int).tolist()), (30, 32, 52), 2, cv2.LINE_AA); p = q
        def ln(c):
            c.set_source_rgb(1, 1, 1); c.set_line_width(13); c.rectangle(bx0, by0, bx1 - bx0, by1 - by0); c.stroke(); c.arc((bx0 + bx1) / 2, by1, 240, 0, math.pi); c.stroke(); c.set_dash([34, 30]); c.arc((bx0 + bx1) / 2, by1, 240, math.pi, 2 * math.pi); c.stroke(); c.set_dash([])
            c.move_to(-50, by0); c.line_to(S + 50, by0); c.stroke(); c.arc((bx0 + bx1) / 2, by0 + 90, 730, .02, math.pi - .02); c.stroke()
            for y in (640, 730, 820, 910):
                for x, d in ((bx0, -34), (bx1, 34)): c.move_to(x, y); c.line_to(x + d, y); c.stroke()
        _, la = canvas(ln, S, S); wear = np.clip(.80 + tex / 60, .35, 1); k = (la / 255 * wear)[..., None]; base = base * (1 - k) + np.array([236, 230, 220]) * k
        dst = np.float32([[430, 214], [1490, 214], [1900, 930], [20, 930]]); src = np.float32([[bx0 - 60, by0 - 40], [bx1 + 60, by0 - 40], [bx1 + 60, by1 + 40], [bx0 - 60, by1 + 40]]); M = cv2.getPerspectiveTransform(src, dst); s.M = M
        fl = cv2.warpPerspective(np.clip(base, 0, 255), M, (W, H), flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        s.floor = dither(fl); hy = 150                                                                # night above the baseline: fence and far lights
        sky = np.repeat(grad([(0, (8, 7, 20)), (1, (44, 20, 48))], hy)[:, None], W, 1); s.hy = hy
        for _ in range(40): x = int(r.integers(0, 1500)); y = int(r.integers(30, hy - 14)); rad = int(r.integers(5, 17)); o = np.zeros_like(sky, np.uint8); cv2.circle(o, (x, y), rad, [(150, 80, 40), (130, 50, 40), (60, 60, 110)][int(r.integers(3))], -1, cv2.LINE_AA); sky += cv2.GaussianBlur(o, (0, 0), 1.6) * .55
        o = np.zeros((hy, W), np.uint8)
        for x in range(-hy, W + hy, 26): cv2.line(o, (x, 0), (x + hy, hy), 70, 1, cv2.LINE_AA); cv2.line(o, (x, hy), (x + hy, 0), 70, 1, cv2.LINE_AA)
        for x in range(120, W, 340): cv2.line(o, (x, 0), (x, hy), 150, 5, cv2.LINE_AA)
        sky += o[..., None] * np.array([.5, .42, .5]); s.sky = dither(sky)
        def hoop(c):
            c.set_line_join(1); c.set_source_rgba(.95, .93, .96, .20); c.rectangle(838, 14, 244, 112); c.fill(); c.set_source_rgba(.95, .93, .96, .9); c.set_line_width(6); c.rectangle(838, 14, 244, 112); c.stroke(); c.set_line_width(5); c.rectangle(918, 62, 84, 50); c.stroke()
            c.set_source_rgba(1, 1, 1, .55); c.set_line_width(2.4)
            for j in range(9):
                x0 = 908 + j * 13; c.move_to(x0, 132); c.line_to(960 + (x0 - 960) * .62 + (9 if j % 2 else -9), 202); c.stroke()
                c.move_to(x0, 132); c.line_to(960 + (x0 - 960) * .62 + (-9 if j % 2 else 9), 202); c.stroke()
            c.set_source_rgba(1, .42, .18, 1); c.set_line_width(8); c.save(); c.translate(960, 132); c.scale(1, .24); c.arc(0, 0, 56, 0, 7); c.restore(); c.stroke()
        s.hoop = canvas(hoop, W, 230)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vig = np.clip(1.18 - (((xx - W / 2) / 1250) ** 2 + ((yy - 560) / 820) ** 2), .12, 1); s.amb = np.stack([vig * c for c in (62, 58, 92)], 2)
        s.pool = {}; y, x = np.mgrid[-900:900, -900:900].astype(np.float32); d = np.sqrt((x / 1.35) ** 2 + (y / .8) ** 2); f = np.clip(1 - d / 660, 0, 1) ** 1.7; s.poolm = np.stack([f * c for c in (255, 206, 150)], 2)
        s.orb, s.halo = glow(210, 30, (255, 176, 84)), glow(520, 2, (255, 120, 50), 2.2, .55)
        P = [(bx0, by1), (bx0, by0), (bx1, by0), (bx1, by1)]; s.P = P
        # each side of the box lights as the breath passes along it
        s.side = []
        for i in range(4):
            q0, q1 = s.pt(P[i]), s.pt(P[(i + 1) % 4])
            def dl(c, w, al): c.set_source_rgba(1, .86, .62, al); c.set_line_width(w); c.set_line_cap(1); c.move_to(*q0); c.line_to(*q1); c.stroke()
            s.side.append(cv2.add(canvas(lambda c: dl(c, 12, 1))[0], cv2.GaussianBlur(canvas(lambda c: dl(c, 34, .8))[0], (0, 0), 20)))
        s.introt = [(Text('Box breathing', 150, 600), 400), (Text('Four sides. Four counts each.', 60, 500), 550), (Text('Cuatro lados. Cuatro tiempos cada uno.', 42, 400, (255, 232, 190)), 622), (Text('If holding does not feel good, just breathe slowly.', 46, 500), 880), (Text('Si no te sientes bien al mantener el aire, solo respira despacio.', 36, 400, (255, 232, 190)), 942)]
        s.outrot = [(Text('Let your breath go back to normal.', 74, 600), 520), (Text('Deja que tu respiración vuelva a la normalidad.', 44, 400, (255, 232, 190)), 600)]
    def pt(s, p): v = s.M @ np.array([p[0], p[1], 1.]); return v[0] / v[2], v[1] / v[2]
    def frame(s, t):
        r, i, u, b = s.at(t); act = 0 <= r < s.rounds; n = 4.
        a, c = s.P[i], s.P[(i + 1) % 4]; e = u / n if act else 0; x, y = s.pt((a[0] + (c[0] - a[0]) * e, a[1] + (c[1] - a[1]) * e))
        vis = clamp((t - s.intro + 1.5) / 1.5) if r < 0 else 1 if act else clamp(1 - (t - s.T + s.outro) / 2.); lv = (.55 + .6 * b) * vis
        L = s.amb * (.75 + .5 * b); ix, iy = int(x), int(y); L = L.astype(np.float32); x0, y0 = max(0, ix - 900), max(0, iy - 900); x1, y1 = min(W, ix + 900), min(H, iy + 900)
        L[y0:y1, x0:x1] += s.poolm[y0 - iy + 900:y1 - iy + 900, x0 - ix + 900:x1 - ix + 900].astype(np.float32) * lv; L = np.clip(L, 0, 255).astype(np.uint8)
        fr = cv2.multiply(s.floor, L, scale=1 / 215.); fr[:s.hy] = s.sky; fr[s.hy - 3:s.hy + 3] = 16; hc, ha = s.hoop; near = clamp(1 - abs(x - 960) / 700) * (1 if y < 400 else .3) * vis; fr[:230] = cv2.add(cv2.multiply(fr[:230], cv2.merge([255 - ha] * 3), scale=1 / 255), cv2.convertScaleAbs(hc, alpha=.42 + .5 * near))
        if act:
            for j in range(i): fr = cv2.add(fr, cv2.convertScaleAbs(s.side[j], alpha=.8 if i < 3 or u < 3.2 else .8 * (4 - u) / .8))
            m = s.side[i]; d = np.array([c[0] - a[0], c[1] - a[1]]); q0, q1 = s.pt(a), s.pt(c)
            if abs(q1[0] - q0[0]) > abs(q1[1] - q0[1]): lo, hi = sorted((int(q0[0]) + (-30 if q1[0] > q0[0] else 30), ix)); lo = max(0, lo); fr[:, lo:hi] = cv2.add(fr[:, lo:hi], m[:, lo:hi]) if hi > lo else fr[:, lo:hi]
            else: lo, hi = sorted((int(q0[1]) + (-30 if q1[1] > q0[1] else 30), iy)); lo = max(0, lo); fr[lo:hi] = cv2.add(fr[lo:hi], m[lo:hi]) if hi > lo else fr[lo:hi]
        add(fr, s.halo, x, y, (.5 + .5 * b) * vis); add(fr, s.orb, x, y - 14, vis); s.words(fr, t, r, i, u); return fr

# --------------------------------------------------------------- sound: soft keys, breath of air, a low pulse

def sound(f, out):
    sr = 48000; N = int(f.T * sr); t = np.arange(N) / sr; mix = np.zeros((N, 2)); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    lvl = np.interp(np.arange(0, f.T, .02), np.arange(0, f.T, .02), [f.at(x)[3] for x in np.arange(0, f.T, .02)]); lvl = np.interp(t, np.arange(0, f.T, .02), lvl)
    chords = [(41, 57, 60, 64, 67), (45, 55, 60, 64, 71), (38, 53, 57, 60, 64), (43, 55, 59, 62, 69), (41, 57, 60, 64, 67)]
    def keys(at, notes, v, ln=6.):
        n = min(N - int(at * sr), int(ln * sr))
        if n <= 0: return
        x = np.arange(n) / sr; o = np.zeros((n, 2))
        for j, m in enumerate(notes):
            w = hz(m); y = (np.sin(2 * np.pi * w * x + 1.1 * np.exp(-x * 5) * np.sin(2 * np.pi * w * x)) + .16 * np.sin(4 * np.pi * w * x) * np.exp(-x * 3)) * np.exp(-x * .55) * np.minimum(1, x / .02) * np.minimum(1, (n / sr - x) / .4); tr = .12 * np.sin(2 * np.pi * 3.2 * x + j)
            o += np.stack([y * (.5 + tr), y * (.5 - tr)], 1)
        mix[int(at * sr):int(at * sr) + n] += o * v / len(notes) ** .5
    keys(.3, chords[0], .26, 7)
    seg = f.cyc
    for r in range(f.rounds):
        st = f.intro + r * seg; c = chords[r % 5]; i0, i1 = int((st - .8) * sr), int(min(N, (st + seg + .8) * sr)); x = t[i0:i1] - st; env = np.clip((x + .8) / 1.6, 0, 1) * np.clip((seg + .8 - x) / 1.6, 0, 1)
        for m in c:
            w = hz(m)
            for d, pan in ((-.35, .7), (.35, .3)): y = (np.sin(2 * np.pi * (w + d) * x) + .22 * np.sin(4 * np.pi * (w + d) * x) * lvl[i0:i1]) * env * (.022 + .05 * lvl[i0:i1]); mix[i0:i1, 0] += y * pan; mix[i0:i1, 1] += y * (1 - pan)
        q = st
        for (k, n), top in zip(f.phases, (72, 76, 69, 64)):
            keys(q, [c[1] + 12, top] if k != 'out' else [c[0] + 12, c[2], top], .24, 5)
            for z in range(int(n)):
                j = int((q + z) * sr); m = int(.16 * sr); x = np.arange(m) / sr; mix[j:j + m] += (np.sin(2 * np.pi * 98 * x) * np.exp(-x * 26) * np.minimum(1, x / .004) * .10)[:, None]
            q += n
    keys(f.T - f.outro + .2, chords[0], .3, 5)
    # air: noise that opens on the way in and falls away on the way out
    ns = np.random.default_rng(3).normal(0, 1, (N, 2)); F = np.fft.rfftfreq(N, 1 / sr)
    band = lambda lo, hi: np.fft.irfft(np.fft.rfft(ns, axis=0) * (np.exp(-((np.log2(np.maximum(F, 1)) - math.log2((lo * hi) ** .5)) / (math.log2(hi / lo) / 2)) ** 2))[:, None], N, axis=0)
    ph = np.array([(lambda q: ({'in': 1, 'out': 2}.get(f.phases[q[1]][0], 0), q[2] / f.phases[q[1]][1]) if 0 <= q[0] < f.rounds else (0, 0))(f.at(x)) for x in np.arange(0, f.T, .02)])
    g = np.sin(np.pi * np.clip(ph[:, 1], 0, 1)) ** 1.2; ti = np.arange(0, f.T, .02)
    for which, b, v in ((1, band(900, 3200), .055), (2, band(350, 1500), .075)): e = np.interp(t, ti, g * (ph[:, 0] == which)); y = b / b.std() * v; mix += y * e[:, None]
    mix *= np.minimum(1, (f.T - t) / 2.)[:, None]; mix = np.tanh(mix * 1.1); mix *= .72 / np.abs(mix).max()
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32767).astype('<i2').tobytes())

if __name__ == '__main__':
    f = {'city': City, 'court': Court}[sys.argv[1]](); f.build()
    if sys.argv[2] == 'still':
        import time
        for x in sys.argv[3:]: a = time.time(); im = f.frame(float(x)); print(x, round(time.time() - a, 3)); Image.fromarray(im).save(f'{f.name}_{x}.jpg', quality=90)
    else:
        sound(f, f.name + '.wav'); n = int(round(f.T * FPS)); a, z = (int(v) for v in sys.argv[3:5]) if len(sys.argv) > 3 else (0, n)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f.name + '.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-x264-params', 'aq-mode=3', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', f.name + '_tmp.mp4'], stdin=subprocess.PIPE)
        for k in range(n): p.stdin.write(f.frame(k / FPS).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.replace(f.name + '_tmp.mp4', f.name + '.mp4'); print('ok', f.name, f.T)
