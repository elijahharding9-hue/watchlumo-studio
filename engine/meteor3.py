"""Style 3.1 hybrid: Ann Hodges, the only person hit by a meteorite. Usage: python3 meteor3.py still T.. | partN | mix"""
from eng import *
import dust3 as D
from touch3 import inset, zmap, thud
OUT = "/home/claude/v3/meteor3"
WD = json.load(open("/home/claude/v15/words.json"))
def w(i): return WD[i][1]
ZD = 0.8
def blink(T, off=0.0): return 1.0 if ((T + off) % 3.4) < 0.12 else 0.0
ANN = dict(outfit="cardigan", col=((225, 120, 150), (190, 96, 124)), hair="bun", hair_col=(70, 46, 30))
LANDLADY = dict(outfit="cardigan", col=((130, 90, 160), (104, 70, 130)), hair="bun", glasses=True)
POLICE = dict(outfit="suit", col=((40, 52, 96), (28, 38, 72)), hat="police")
AIRMAN = dict(outfit="suit", col=((112, 122, 96), (88, 96, 76)), hat="police", hat_col=(90, 100, 78))
JUDGE = dict(outfit="suit", col=((30, 30, 36), (18, 18, 24)), hair="puff")
FARMER = dict(outfit="coat", col=((80, 112, 164), (60, 86, 130)), hat="straw")
REPORTER = dict(outfit="suit", col=((120, 120, 128), (96, 96, 104)), hat="trilby")

# ---------------- living room ----------------
SOFA_Y = 1445
def build_living():
    im = D.ROOM.copy(); c = Cv(); teal, td = (70, 140, 150), (52, 110, 120)
    c.rect(450, 1120, 960, 1520, td, 40); c.rect(470, 1140, 700, 1500, teal, 30); c.rect(710, 1140, 940, 1500, teal, 30)
    c.rect(430, 1500, 980, 1590, teal, 24); c.rect(430, 1560, 980, 1590, td, 10)
    for x in (450, 940): c.rect(x, 1590, x + 24, 1640, (90, 60, 40), 6)
    # console radio
    c.rect(150, 1180, 380, 1600, (120, 76, 44), 18); c.rect(150, 1180, 380, 1210, (150, 98, 60), 12)
    c.rect(180, 1240, 350, 1420, (210, 190, 150), 16)
    for k in range(7): c.line([(196, 1260 + k * 24), (334, 1260 + k * 24)], (150, 120, 90), 4)
    c.circ(215, 1480, 22, (230, 210, 160)); c.circ(315, 1480, 22, (230, 210, 160)); c.rect(170, 1600, 192, 1640, (90, 60, 40)); c.rect(338, 1600, 360, 1640, (90, 60, 40))
    # door on the right
    c.rect(1000, 700, 1080, 1640, (160, 104, 64)); c.rect(990, 690, 1000, 1640, (240, 232, 220))
    im.alpha_composite(c.out()); return im
LIVING = build_living()
def build_arms():
    c = Cv(); teal = (70, 140, 150)
    for x in (396, 934): c.rect(x, 1340, x + 84, 1610, teal, 36); c.rect(x, 1340, x + 84, 1384, shade(teal, 1.12), 30); c.rect(x, 1580, x + 84, 1610, (52, 110, 120), 12)
    return c.out()
ARMS = build_arms()
PLANT = D.PLANT.resize((380, 532))
def living(T, chars=None, extra_back=None, extra=None, hole=0.0, arms=False):
    out = LIVING.copy()
    if hole > 0:
        d = ImageDraw.Draw(out); d.polygon([(470, 0), (600, 0), (580, 30 * hole), (520, 46 * hole), (480, 24 * hole)], fill=(40, 34, 30))
        lay = Image.new("L", (W, H), 0); ImageDraw.Draw(lay).polygon([(480, 0), (590, 0), (700, 1640), (380, 1640)], fill=int(70 * hole))
        out.paste(Image.new("RGBA", (W, H), (255, 245, 210, 255)), (0, 0), lay.filter(ImageFilter.GaussianBlur(30)))
    if extra_back: extra_back(out)
    D.motes(out, T, n=40)
    if chars: c = Cv(); chars(c); out.alpha_composite(c.out())
    if arms: out.alpha_composite(ARMS)
    if extra: extra(out)
    out.alpha_composite(PLANT, (-170, 1520)); return out
def sitter(x, T, kw, asleep=False):
    r = Rig(x=x, fy=1640, s=1.3, face=1, bob=-200 * 1.3, footR=(30, 200), footL=(-30, 200), handR=(10, 196), handL=(10, 196), mouth="smile", look=(0.3, 0.3))
    r.__dict__.update(kw); r.blink = 1.0 if asleep else blink(T)
    if asleep: r.tilt = 0.7; r.mouth = "flat"; r.squash = 1 + 0.012 * math.sin(T * 1.6)
    return r
def blanket(c, x, k=1.0):
    c.rect(x - 120, 1440, x + 120, 1610, (226, 206, 170), 30)
    for j in range(3): c.line([(x - 110, 1480 + j * 44), (x + 110, 1480 + j * 44)], (200, 160, 130), 6)
    c.rect(x - 120, 1440, x + 120, 1462, (240, 226, 196), 12)
def zzz(im, x, y, T):
    d = ImageDraw.Draw(im)
    for k in range(3):
        q = ((T * 0.5 + k / 3) % 1); d.text((x + 60 * q + k * 10, y - 160 * q), "Z", font=F(int(40 + 40 * q), True), fill=(255, 255, 255, int(255 * (1 - q))), anchor="mm", stroke_width=4, stroke_fill=(30, 30, 50))
def rock(d, x, y, r, hot=0.0, ang=0.0):
    pts = [(x + math.cos(a + ang) * r * (1 + 0.18 * math.sin(a * 3 + 1)), y + math.sin(a + ang) * r * (1 + 0.18 * math.sin(a * 3 + 1))) for a in np.linspace(0, 2 * math.pi, 18)]
    d.polygon(pts, fill=mix((40, 36, 34), (255, 140, 60), hot)); d.polygon([(x + (px - x) * 0.6 - r * 0.2, y + (py - y) * 0.6 - r * 0.25) for px, py in pts], fill=mix((70, 64, 60), (255, 220, 150), hot))
def stamp(im, text, t, x=540, y=1000, col=RED, size=120, rot=-8):
    if t < 0: return
    k = clamp(t / 0.18); sc = lerp(2.4, 1.0, ease(k)); a = int(255 * k)
    f = F(int(size * sc), True); dd = ImageDraw.Draw(im); tw_ = dd.textlength(text, font=f)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([x - tw_ / 2 - 30 * sc, y - size * 0.75 * sc, x + tw_ / 2 + 30 * sc, y + size * 0.75 * sc], radius=int(20 * sc), outline=col + (a,), width=int(12 * sc))
    dl.text((x, y), text, font=f, fill=col + (a,), anchor="mm"); im.alpha_composite(lay.rotate(rot, center=(x, y), resample=Image.BICUBIC))

# ---------------- house exterior ----------------
def build_house():
    a = np.linspace(0, 1, H)[:, None]
    arr = (np.array([120, 180, 240]) * (1 - a) + np.array([210, 230, 240]) * a)[:, None, :] * np.ones((1, W, 1)); im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    c = Cv()
    for x, y, r in ((120, 1060, 160), (980, 1000, 190), (860, 1100, 140)): c.circ(x, y, r, (90, 150, 90)); c.circ(x - r * 0.3, y - r * 0.3, r * 0.6, (110, 170, 100))
    c.rect(0, 1300, W, H, (120, 180, 90))
    c.rect(220, 900, 860, 1420, (244, 240, 230))
    for y in range(920, 1420, 34): c.line([(220, y), (860, y)], (220, 214, 204), 4)
    c.poly([(180, 920), (540, 640), (900, 920)], (150, 70, 60)); c.poly([(180, 920), (540, 640), (560, 656), (220, 930)], (170, 84, 70))
    for x in (290, 680): c.rect(x, 1000, x + 120, 1140, (130, 180, 220), 6); c.rect(x - 10, 990, x + 130, 1004, (255, 255, 255), 4)
    c.rect(480, 1180, 600, 1420, (120, 76, 50), 6); c.rect(200, 1410, 880, 1440, (210, 200, 190))
    c.rect(780, 700, 830, 830, (150, 90, 70))
    im.alpha_composite(c.out()); return im
HOUSE = build_house()
def sepia(im, k=1.0):
    g = im.convert("L"); s = Image.merge("RGB", [g.point(lambda v: min(255, int(v * 1.05 + 20))), g.point(lambda v: int(v * 0.9 + 10)), g.point(lambda v: int(v * 0.7))])
    return Image.blend(im.convert("RGB"), s, k).convert("RGBA")
def fireball(im, x, y, ang, L, T, s=1.0):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); ca, sa = math.cos(ang), math.sin(ang)
    for k in range(30):
        q = k / 30; w_ = (34 - 26 * q) * s; px, py = x - ca * L * q, y - sa * L * q
        dl.ellipse([px - w_, py - w_, px + w_, py + w_], fill=(255, int(200 - 120 * q), 80, int(200 * (1 - q))))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10))); glow(im, x, y, 200 * s, (255, 170, 80), 200)
    ImageDraw.Draw(im).ellipse([x - 18 * s, y - 18 * s, x + 18 * s, y + 18 * s], fill=(255, 250, 220))
def debris(im, x, y, t, n=40, seed=2, col=(110, 70, 56)):
    if t < 0: return
    d = ImageDraw.Draw(im); r = np.random.default_rng(seed)
    for i in range(n):
        a = r.uniform(-math.pi, 0); v = r.uniform(300, 900); px = x + math.cos(a) * v * t; py = y + math.sin(a) * v * t + 900 * t * t; s = r.uniform(6, 16)
        if t < 1.5: d.polygon([(px, py - s), (px + s, py), (px, py + s), (px - s, py)], fill=col)
    if t < 1.2: glow(im, x, y, 260 * (1 + t), (200, 190, 180), int(160 * (1 - t / 1.2)))

# ---------------- shots ----------------
def sh_nap(t, d, T):
    def chars(c):
        sitter(700, T, {}, asleep=True).draw(c); blanket(c, 700)
    def ex(out):
        zzz(out, 790, 900, T)
        if T > 0.8: k = (T - 0.8) / 1.4; fireball(out, lerp(500, 180, k), lerp(480, 900, k), math.radians(120), 240, T, 0.5)
    out = living(T, chars, extra=ex, arms=True)
    o = zoom(out, keyed(t, [(0, 1.3), (d, 1.4)]), 640, 1150)
    kinetic(o, "YOU'RE NAPPING...", T + 0.3, 230, 74, red=("NAPPING...",))
    return finish(o, T)
def sh_space(t, d, T):
    im = space3(T, t * 30, 0); planet3(im, 540, 2200, 1100, T)
    k = t / d; fireball(im, lerp(900, 420, k), lerp(300, 1250, k), math.radians(115), 520, T, 1.3 + k)
    o = zoom(im, 1.0 + 0.05 * t)
    kinetic(o, "A ROCK FROM SPACE", T - w(7), 230, 70, red=("SPACE",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5, vig=0.8)
def sh_roof(t, d, T):
    ti = w(14) - 0.05; im = HOUSE.copy()
    if T < ti: k = clamp((T - (ti - 0.6)) / 0.6); fireball(im, lerp(1100, 560, k), lerp(-100, 760, k), math.radians(122), 380, T, 1.0)
    else:
        d_ = ImageDraw.Draw(im); d_.polygon([(510, 740), (600, 730), (620, 790), (530, 800)], fill=(40, 30, 28)); debris(im, 560, 760, T - ti)
    o = zoom(im, 1.12, 540, 980, shake=20 * max(0, 1 - (T - ti) / 0.4) if T > ti else 0, T=T)
    kinetic(o, "THROUGH YOUR ROOF", T - w(11), 230, 70, red=("ROOF",))
    if T > ti and T - ti < 0.15: o = Image.blend(o.convert("RGB"), Image.new("RGB", (W, H), (255, 240, 210)), 0.6 * (1 - (T - ti) / 0.15)).convert("RGBA")
    return finish(o, T)
def sh_true(t, d, T):
    im = HOUSE.copy(); d_ = ImageDraw.Draw(im); d_.polygon([(510, 740), (600, 730), (620, 790), (530, 800)], fill=(40, 30, 28))
    im = sepia(im, ease(t / 0.4)); o = zoom(im, 1.12 + 0.02 * t, 540, 980)
    stamp(o, "TRUE STORY", T - w(16), 540, 1500, size=110)
    kinetic(o, "ALABAMA, 1954", T - w(18), 230, 80, red=("1954",))
    return finish(o, T)
def rock_path(T):
    t0, tr, th = w(36) - 0.1, w(40) + 0.15, w(45) + 0.2
    if T < t0: return None
    if T < tr: k = (T - t0) / (tr - t0); return (lerp(540, 300, k), lerp(-40, 1160, k ** 1.6), 1.0)
    if T < th: k = (T - tr) / (th - tr); return (lerp(300, 640, k), lerp(1160, 1480, k) - math.sin(k * math.pi) * 260, max(0, 1 - k))
    k = clamp((T - th) / 0.5); return (lerp(640, 600, k), lerp(1480, 1620, k) - math.sin(k * math.pi) * 60, 0.0)
def sh_ann(t, d, T):
    th = w(45) + 0.2; awake = T > th; rp = rock_path(T)
    def chars(c):
        kw = dict(ANN)
        if awake:
            q = T - th; kw.update(mouth="open", brow=1.0, look=(0, -0.2), handR=(110, 60), handL=(-100, 60), handshapeR="open", handshapeL="open"); kw["squash"] = 1 + 0.06 * math.exp(-q * 5) * math.sin(q * 30)
        r = sitter(700, T, kw, asleep=not awake)
        if awake: r.squash = kw["squash"]; r.bob = -200 * 1.3 + 40 * math.exp(-(T - th) * 6)
        r.draw(c); blanket(c, 700)
    def back(out):
        if rp: d = ImageDraw.Draw(out); rock(d, rp[0], rp[1], 30, rp[2], T * 6); glow(out, rp[0], rp[1], 160, (255, 150, 70), int(160 * rp[2]))
    def ex(out):
        if not awake: zzz(out, 790, 900, T)
        if T > w(36) - 0.1: debris(out, 540, 20, T - (w(36) - 0.1), n=30, seed=4, col=(230, 220, 200))
        if T > th: glow(out, 670, 1480, 160, (255, 120, 120), int(200 * max(0, 1 - (T - th) / 0.5)))
    out = living(T, chars, extra_back=None, extra=lambda o_: (back(o_), ex(o_)), hole=ease((T - w(36) + 0.1) / 0.2) if T > w(36) - 0.1 else 0, arms=True)
    shake = 0
    for tt in (w(36), w(40) + 0.15, th):
        if T > tt: shake = max(shake, 16 * max(0, 1 - (T - tt) / 0.3))
    z = keyed(T, [(w(22), 1.25), (w(31), 1.32), (w(36), 1.1), (th, 1.15), (d + w(22), 1.3)])
    o = zoom(out, z, keyed(T, [(w(36), 640), (th, 600)]), keyed(T, [(w(36), 1150), (th, 1120)]), shake=shake, T=T)
    if T < w(33): kinetic(o, "ANN WAS ASLEEP", T - w(25), 230, 72, red=("ANN",))
    elif T < w(40): kinetic(o, "A 4KG METEORITE", T - w(33), 230, 72, red=("4KG",))
    elif T < w(45): kinetic(o, "OFF HER RADIO", T - w(40), 230, 76, red=("RADIO",))
    else: kinetic(o, "INTO HER HIP", T - w(45), 230, 80, red=("HIP",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)
def sh_famous(t, d, T):
    fl = [w(50) + 0.1, w(52), w(55), w(58)]
    def chars(c):
        r = Rig(x=560, fy=1640, s=1.35, face=1, mouth="grin", look=(0, 0.2), handR=(30, 200), handL=(60, 120), handshapeL="open", **ANN); r.blink = blink(T); r.draw(c)
        bx, by = r.P(-30, 330); c.ell(bx - 70, by - 50, bx + 30, by + 40, (120, 70, 140)); c.ell(bx - 50, by - 36, bx + 12, by + 22, (150, 90, 170))
        for x, f_ in ((150, 1), (960, -1)):
            rr = Rig(x=x, fy=1700, s=1.2, face=f_, mouth="open", handR=(70, 40), handL=(60, 50), **REPORTER); rr.draw(c); hx, hy = rr.hand_pos
            c.rect(hx - 40, hy - 40, hx + 40, hy + 20, (30, 30, 36), 8); c.circ(hx + f_ * 10, hy - 10, 16, (90, 90, 110)); c.rect(hx - 10, hy - 80, hx + 10, hy - 40, (160, 160, 170)); c.circ(hx, hy - 90, 18, (240, 240, 250))
    out = living(T, chars)
    o = zoom(out, keyed(t, [(0, 1.1), (d, 1.2)]), 560, 1180)
    for f_ in fl:
        if 0 <= T - f_ < 0.25: o = Image.blend(o.convert("RGB"), Image.new("RGB", (W, H), (255, 255, 255)), 0.55 * (1 - (T - f_) / 0.25)).convert("RGBA")
    kinetic(o, "THE ONLY PERSON EVER", T - w(51), 230, 62, red=("ONLY",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)
def sh_rich(t, d, T):
    tp = w(66)
    def chars(c):
        sad = T > tp
        r = Rig(x=420, fy=1640, s=1.35, face=1, mouth="frown" if sad else "grin", look=(0.6, -0.8) if not sad else (0, 0.4), brow=-0.4 if not sad else 0.8, **ANN); r.blink = blink(T); r.draw(c)
    def ex(out):
        k = back((T - w(61)) / 0.4, 1.5) if T > w(61) else 0
        if T > tp: k *= max(0, 1 - (T - tp) / 0.2)
        if k > 0.02:
            d = ImageDraw.Draw(out); bx, by, R = 760, 640, 230 * k
            for i, (dx, dy, rr) in enumerate(((-150, 300, 18), (-110, 230, 28))): d.ellipse([bx + dx * k - rr * k, by + dy * k - rr * k, bx + dx * k + rr * k, by + dy * k + rr * k], fill=(255, 255, 255))
            d.ellipse([bx - R * 1.2, by - R, bx + R * 1.2, by + R], fill=(255, 255, 255))
            if k > 0.8:
                for j in range(3): d.text((bx - 120 + j * 120, by - 10 + 20 * math.sin(T * 6 + j)), "$", font=F(110, True), fill=(60, 170, 90), anchor="mm")
        if T > tp and T - tp < 0.6:
            d = ImageDraw.Draw(out); r = np.random.default_rng(3); q = T - tp
            for i in range(24): a = r.uniform(0, 6.28); v = r.uniform(200, 600); d.ellipse([760 + math.cos(a) * v * q - 10, 640 + math.sin(a) * v * q - 10, 760 + math.cos(a) * v * q + 10, 640 + math.sin(a) * v * q + 10], fill=(255, 255, 255, int(255 * (1 - q / 0.6))))
    out = living(T, chars, extra=ex)
    o = zoom(out, 1.12, 560, 1100)
    if T < tp: kinetic(o, "SO SHE GOT RICH?", T - w(61), 230, 72, red=("RICH?",))
    else: kinetic(o, "NOT EVEN CLOSE", T - tp, 230, 76, red=("NOT",))
    return finish(o, T)
def sh_police(t, d, T):
    ta = w(79)
    def chars(c):
        p = Rig(x=360, fy=1640, s=1.35, face=1, mouth="flat", look=(1, 0), handR=(120, 120), handshapeR="grip", **POLICE); p.blink = blink(T); p.draw(c)
        a = Rig(x=lerp(1250, 760, ease((T - w(75)) / 0.6)) if T > w(75) else 1250, fy=1640, s=1.35, face=-1, mouth="smile", look=(1, 0.3), handR=(120, 120), handshapeR="grip", **AIRMAN); a.blink = blink(T, 1); a.draw(c)
        k = ease((T - ta) / 0.4) if T > ta else 0
        x = lerp(p.hand_pos[0], a.hand_pos[0], k); y = lerp(p.hand_pos[1], a.hand_pos[1], k) - math.sin(k * math.pi) * 80
        rock(c.d, x * K, y * K - 30 * K, 30 * K)
    out = living(T, chars)
    o = zoom(out, 1.1, 560, 1150)
    if T < ta: kinetic(o, "POLICE TOOK IT", T - w(70), 230, 76, red=("POLICE",))
    else: kinetic(o, "GIVEN TO THE AIR FORCE", T - ta, 230, 60, red=("AIR", "FORCE"))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)
def bubble(im, x, y, text, k, size=58, tail=(-1, 1)):
    if k <= 0.02: return
    d = ImageDraw.Draw(im); f = F(int(size * k), True); tw_ = d.textlength(text, font=f); pw, ph = tw_ / 2 + 40 * k, size * 0.9 * k
    d.polygon([(x + tail[0] * 30 * k, y + ph - 4), (x + tail[0] * 100 * k, y + ph + 70 * k), (x + tail[0] * 90 * k, y + ph - 4)], fill=WHITE)
    d.rounded_rectangle([x - pw, y - ph, x + pw, y + ph], radius=int(30 * k), fill=WHITE); d.text((x, y), text, font=f, fill=INK, anchor="mm")
def sh_landlady(t, d, T):
    def chars(c):
        a = Rig(x=330, fy=1640, s=1.35, face=1, mouth="frown", brow=0.8, look=(1, 0.1), handR=(60, 140), handL=(60, 140), handshapeR="grip", **ANN); a.blink = blink(T); a.draw(c)
        rock(c.d, (a.hand_pos[0] + 10) * K, (a.hand_pos[1] - 20) * K, 30 * K)
        l = Rig(x=lerp(1250, 760, ease((T - w(81)) / 0.6)) if T > w(81) else 1250, fy=1640, s=1.35, face=-1, mouth="open" if T > w(85) else "frown", brow=-0.8, look=(1, 0.3), handR=(200, 60), handshapeR="point", **LANDLADY)
        l.blink = blink(T, 1); l.draw(c)
    out = living(T, chars)
    k = back((T - w(85)) / 0.35, 1.5) if T > w(85) else 0
    bubble(out, 760, 700, "MY HOUSE, MY ROCK!", k, 54)
    o = zoom(out, 1.1, 560, 1150)
    kinetic(o, "THEN... THE LANDLADY", T - w(81), 230, 64, red=("LANDLADY",))
    return finish(o, T)
def build_court():
    a = np.linspace(0, 1, H)[:, None]
    arr = (np.array([150, 100, 66]) * (1 - a) + np.array([110, 72, 48]) * a)[:, None, :] * np.ones((1, W, 1)); im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    c = Cv()
    for x in range(0, W, 180): c.rect(x + 10, 120, x + 170, 1200, (160, 110, 74), 10)
    c.circ(540, 380, 120, (230, 200, 90)); c.circ(540, 380, 96, (200, 170, 70)); c.rect(0, 1200, W, H, (90, 60, 42))
    im.alpha_composite(c.out()); return im
COURT = build_court()
def sh_court(t, d, T):
    tg = w(96)
    out = COURT.copy(); c = Cv()
    j = Rig(x=540, fy=1500, s=1.2, face=1, mouth="frown", brow=0.9, look=(0, 0.6), **JUDGE); j.blink = blink(T)
    up = T < tg - 0.15 or T > tg + 0.5
    j.handR = (90, -40) if (T < tg and T > tg - 0.5) else (110, 150); j.handshapeR = "grip"; j.draw(c)
    hx, hy = j.hand_pos; c.line([(hx, hy), (hx + 60, hy - 10)], (110, 70, 44), 12); c.rect(hx + 50, hy - 40, hx + 110, hy + 20, (110, 70, 44), 8)
    c.rect(200, 1080, 880, 1500, (120, 78, 48), 16); c.rect(200, 1080, 880, 1120, (150, 100, 64), 12); c.rect(470, 1180, 610, 1260, (230, 200, 120), 6)
    for x, kw in ((230, ANN), (850, LANDLADY)):
        r = Rig(x=x, fy=1900, s=1.3, face=1 if x < 540 else -1, mouth="frown", brow=0.8, look=(0, -0.8), **kw); r.blink = blink(T, x / 300); r.draw(c)
    c.rect(0, 1720, W, H, (100, 64, 40), 8)
    out.alpha_composite(c.out())
    o = zoom(out, 1.05, 540, 1000, shake=14 * max(0, 1 - (T - tg) / 0.3) if T > tg else 0, T=T)
    if T < w(97): kinetic(o, "TOOK HER TO COURT", T - w(92), 230, 68, red=("COURT",))
    else: kinetic(o, "A YEAR OF FIGHTING", T - w(97), 230, 68, red=("YEAR",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)
def sh_pay(t, d, T):
    tp = w(105)
    def chars(c):
        a = Rig(x=360, fy=1640, s=1.35, face=1, mouth="frown", brow=0.7, look=(1, 0.2), handR=(170, 90) if T > tp - 0.3 else (40, 200), handshapeR="grip", **ANN); a.blink = blink(T); a.draw(c)
        l = Rig(x=760, fy=1640, s=1.35, face=-1, mouth="grin", look=(1, 0.2), handR=(150, 90), handshapeR="open", **LANDLADY); l.blink = blink(T, 1); l.draw(c)
        if T > tp - 0.3:
            hx, hy = a.hand_pos
            for k in range(3): c.rect(hx - 30 + k * 6, hy - 50 - k * 10, hx + 60 + k * 6, hy - 10 - k * 10, (110, 180, 110), 6)
    def ex(out):
        if T > tp:
            d = ImageDraw.Draw(out); r = np.random.default_rng(6); q = T - tp
            for i in range(14):
                x = lerp(520, 640, r.uniform()) + math.sin(T * 3 + i) * 40; y = 800 + ((r.uniform() * 600 + q * 260) % 700)
                d.rectangle([x - 30, y - 16, x + 30, y + 16], fill=(110, 180, 110)); d.text((x, y), "$", font=F(24, True), fill=(40, 100, 50), anchor="mm")
    out = living(T, chars, extra=ex)
    o = zoom(out, 1.1, 560, 1150)
    kinetic(o, "ANN HAD TO PAY HER", T - w(102), 230, 64, red=("PAY",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)
def sh_door(t, d, T):
    def chars(c):
        a = Rig(x=640, fy=1640, s=1.35, face=1, mouth="flat", brow=0.3, look=(1, 0.8), handR=(90, 110), handL=(80, 110), handshapeR="open", handshapeL="open", **ANN)
        a.blink = blink(T); a.tilt = 0.3 * math.sin(T * 2); a.draw(c)
    def ex(out):
        d = ImageDraw.Draw(out); d.polygon([(1000, 700), (900, 760), (900, 1600), (1000, 1640)], fill=(170, 112, 70)); d.ellipse([918, 1150, 946, 1178], fill=GOLD)
        rock(d, 920, 1612, 34)
        if T > w(119): glow(out, 920, 1600, 140, (255, 90, 80), int(120 * (0.6 + 0.4 * math.sin(T * 8))))
    out = living(T, chars, extra=ex)
    o = zoom(out, keyed(t, [(0, 1.1), (d, 1.35)]), 760, 1300)
    kinetic(o, "USED AS A DOORSTOP", T - w(114), 230, 64, red=("DOORSTOP",))
    return finish(o, T)
def build_country():
    a = np.linspace(0, 1, H)[:, None]
    arr = (np.array([130, 190, 245]) * (1 - a) + np.array([230, 236, 230]) * a)[:, None, :] * np.ones((1, W, 1)); im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    glow(im, 820, 300, 400, (255, 245, 200), 120); c = Cv()
    c.ell(-400, 1000, 900, 1500, (130, 180, 100)); c.ell(300, 1050, 1500, 1500, (110, 166, 90))
    c.rect(0, 1250, W, H, (120, 172, 92)); c.rect(0, 1440, W, 1680, (190, 150, 104)); c.rect(0, 1440, W, 1460, (170, 130, 90))
    r = np.random.default_rng(3)
    for i in range(60): x, y = r.uniform(0, W), r.uniform(1470, 1670); c.circ(x, y, r.uniform(3, 7), (160, 122, 84))
    for x in range(40, W, 160): c.rect(x, 1300, x + 16, 1440, (140, 100, 70)); c.line([(x, 1330), (x + 160, 1330)], (140, 100, 70), 8); c.line([(x, 1380), (x + 160, 1380)], (140, 100, 70), 8)
    for x, y, rr in ((150, 1150, 110), (930, 1120, 140)): c.rect(x - 14, y, x + 14, y + 160, (110, 80, 56)); c.circ(x, y, rr, (80, 140, 80)); c.circ(x - rr * 0.3, y - rr * 0.3, rr * 0.6, (100, 160, 90))
    im.alpha_composite(c.out()); return im
COUNTRY = build_country()
def mule(c, x, fy, s, ph, walk=True, ears=0.0):
    col, dark = (128, 104, 88), (100, 80, 66)
    def L(dx, phase):
        sw = math.sin(ph + phase) * 26 * s if walk else 0; c.line([(x + dx * s, fy - 150 * s), (x + dx * s + sw, fy - 70 * s), (x + dx * s + sw * 0.6, fy)], dark, 16 * s)
    L(-80, math.pi); L(70, 0)
    c.ell(x - 120 * s, fy - 230 * s, x + 120 * s, fy - 130 * s, col)
    L(-60, 0); L(90, math.pi)
    c.line([(x + 90 * s, fy - 200 * s), (x + 150 * s, fy - 290 * s)], col, 50 * s); c.ell(x + 120 * s, fy - 330 * s, x + 230 * s, fy - 270 * s, col)
    for k, dx in enumerate((0, 22)):
        a = -1.9 + ears * 0.5 + k * 0.15; c.line([(x + (150 + dx) * s, fy - 320 * s), (x + (150 + dx) * s + math.cos(a) * 80 * s, fy - 320 * s + math.sin(a) * 80 * s)], dark, 16 * s)
    c.circ(x + 210 * s, fy - 312 * s, 7 * s, INK); c.line([(x - 118 * s, fy - 210 * s), (x - 150 * s, fy - 120 * s)], dark, 8 * s)
def sh_farm(t, d, T):
    ts = w(137); walk = T < ts + 0.05
    gx = lerp(-600, 330, ease(clamp((T - w(120)) / (ts - w(120))))) if T > w(120) else -700
    def chars(c):
        ph = gx * 0.05
        c.rect(gx - 190, 1380, gx + 70, 1500, (150, 100, 60), 10); c.circ(gx - 120, 1530, 50, (90, 62, 40)); c.circ(gx - 120, 1530, 18, (60, 40, 28)); c.circ(gx + 20, 1530, 50, (90, 62, 40)); c.circ(gx + 20, 1530, 18, (60, 40, 28))
        f = Rig(x=gx - 60, fy=1640 - 270, s=1.0, face=1, sit=True, bob=-150, footR=(130, 140), footL=(110, 140), handR=(150, 160), handL=(140, 170), mouth="open" if T > ts else "smile",
                look=(1, 0.6), brow=0.6 if T > ts else 0, **FARMER); f.blink = blink(T); f.draw(c)
        c.line([(gx + 80, 1440), (gx + 230, 1420)], (90, 60, 40), 6)
        mule(c, gx + 310, 1600, 0.95, ph, walk, ears=1.0 if T > ts else 0)
    out = COUNTRY.copy(); d_ = ImageDraw.Draw(out); rock(d_, 900, 1580, 30)
    if T > w(142): k = back((T - w(142)) / 0.4, 1.5); rr = 70 * k; d_.ellipse([900 - rr, 1580 - rr, 900 + rr, 1580 + rr], outline=RED, width=8)
    c = Cv(); chars(c); out.alpha_composite(c.out())
    o = zoom(out, 1.15, 640, 1250)
    if T < w(136): kinetic(o, "THE NEXT DAY...", T - w(120), 230, 76, red=("NEXT",))
    elif T < w(141): kinetic(o, "THE MULES REFUSED", T - w(136), 230, 68, red=("REFUSED",))
    else: kinetic(o, "A BLACK ROCK", T - w(141), 230, 76, red=("BLACK", "ROCK"))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)
def car(c, x, y, k):
    if k <= 0.02: return
    s = k; c.rect(x - 170 * s, y - 70 * s, x + 170 * s, y + 10 * s, (220, 90, 90), 40 * s); c.rect(x - 90 * s, y - 140 * s, x + 80 * s, y - 50 * s, (220, 90, 90), 50 * s)
    c.rect(x - 70 * s, y - 126 * s, x - 10 * s, y - 70 * s, (180, 220, 240), 14 * s); c.rect(x + 2 * s, y - 126 * s, x + 62 * s, y - 70 * s, (180, 220, 240), 14 * s)
    c.rect(x - 180 * s, y - 10 * s, x + 180 * s, y + 6 * s, (220, 220, 230), 4 * s)
    for wx in (-100, 100): c.circ(x + wx * s, y + 10 * s, 38 * s, INK); c.circ(x + wx * s, y + 10 * s, 16 * s, (200, 200, 210))
def newhouse(c, x, y, k):
    if k <= 0.02: return
    s = k; c.rect(x - 150 * s, y - 220 * s, x + 150 * s, y, (250, 236, 200)); c.poly([(x - 180 * s, y - 210 * s), (x, y - 360 * s), (x + 180 * s, y - 210 * s)], (190, 80, 70))
    c.rect(x - 30 * s, y - 120 * s, x + 30 * s, y, (120, 80, 50)); c.rect(x - 120 * s, y - 180 * s, x - 60 * s, y - 120 * s, (150, 200, 230)); c.rect(x + 60 * s, y - 180 * s, x + 120 * s, y - 120 * s, (150, 200, 230))
def sh_sold(t, d, T):
    tsd, th_, tc = w(153), w(158), w(161)
    def chars(c):
        newhouse(c, 830, 1460, back((T - th_) / 0.45, 1.6) if T > th_ else 0)
        f = Rig(x=360, fy=1600, s=1.35, face=1, mouth="grin", look=(0.6, -0.8), handR=(40, -60), handshapeR="grip", **FARMER); f.blink = blink(T); f.draw(c)
        if T < tsd + 0.2: rock(c.d, f.hand_pos[0] * K, (f.hand_pos[1] - 40) * K, 34 * K)
        car(c, 760, 1640, back((T - tc) / 0.45, 1.6) if T > tc else 0)
    out = COUNTRY.copy()
    if T < tsd + 0.2: glow(out, 400, 760, 200, (255, 220, 150), 160)
    c = Cv(); chars(c); out.alpha_composite(c.out())
    o = zoom(out, 1.1, 560, 1150)
    if T > tsd: stamp(o, "SOLD!", T - tsd, 720, 820, col=(60, 170, 90), size=110, rot=-10)
    if T < tsd: kinetic(o, "ANOTHER PIECE", T - w(146), 230, 76, red=("PIECE",))
    else: kinetic(o, "A HOUSE AND A CAR", T - w(155), 230, 66, red=("HOUSE", "CAR"))
    return finish(o, T)
def sh_end(t, d, T):
    tw_, tg = w(172), w(175)
    def chars(c):
        if T < tw_: r = sitter(700, T, {}, asleep=True); r.draw(c); blanket(c, 700)
        elif T < tg: r = sitter(700, T, dict(mouth="open", brow=0.9, look=(-1, -0.3))); r.bob = -200 * 1.3 + 30; r.draw(c)
        else:
            q = T - tg; x = 700 + 900 * q ** 1.3; r = Rig(x=x, fy=1640, s=1.3, face=1, mouth="grin", look=(1, 0)); walk_pose(r, walk_phase(x - 700, 1.3) * 1.4, 1.3); r.lean = 0.2; r.draw(c)
    def ex(out):
        if T < tw_: zzz(out, 790, 900, T)
        if w(162) < T < w(172): k = (T - w(162)) / 1.6; fireball(out, lerp(470, 140, k), lerp(480, 960, k), math.radians(120), 260, T, 0.6)
    out = living(T, chars, extra=ex, arms=T < tg)
    o = zoom(out, keyed(t, [(0, 1.3), (d, 1.4)]), 640, 1150)
    if T < tw_: kinetic(o, "IF ONE HITS YOUR HOUSE", T - w(163), 230, 58, red=("HOUSE",))
    elif T < tg: kinetic(o, "DON'T KEEP IT", T - tw_, 230, 80, red=("DON'T",))
    else: kinetic(o, "FIND THE OTHER PIECE", T - tg, 230, 64, red=("OTHER", "PIECE"))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)

SH = [(0, sh_nap), (w(7) - .15, sh_space), (w(11) - 0.1, sh_roof), (w(15) - .1, sh_true), (w(22) - .1, sh_ann), (w(49) - .1, sh_famous), (w(61) - .1, sh_rich),
      (w(69) - .1, sh_police), (w(81) - .1, sh_landlady), (w(92) - .1, sh_court), (w(102) - .1, sh_pay), (w(113) - .1, sh_door), (w(120) - .1, sh_farm), (w(144) - .1, sh_sold), (w(162) - .1, sh_end)]
END = WD[-1][2] + 0.7
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/mt_{T:.1f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:]: place(fx, a - 0.16, whoosh(), 0.22)
    for t_ in [0.0, w(7), w(11), w(18), w(25), w(33), w(40), w(51), w(61), w(66), w(70), w(79), w(81), w(85), w(92), w(97), w(102), w(114), w(120), w(136), w(141), w(146), w(155), w(163), w(172), w(175)]: place(fx, t_, pop(), 0.28)
    for t_ in [w(16), w(52), w(119), w(142), w(158), w(161)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.8)
    for t_ in [w(14) - 0.05, w(36), w(45) + 0.2, w(96), w(153)]: place(fx, t_, thud(), 0.9)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/v15/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
