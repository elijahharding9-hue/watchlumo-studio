"""WatchLumo Short: What If Everyone Vanished Except You? Style B (style_hh illustrated street), vertical 1080x1920.
Shots are drawn on the 16:9 world canvas and a 9:16 window is cropped from it.
python3 vanished.py stills | render A B OUT"""
import math, random, os, sys, json, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ep1, ep1_open as O, ep1_day1 as D, style_hh as S
from ep1 import C, P, INK, figure, who, YOU, street_base, pet_store, cage, parrot, rooftop, ins_phone, ins_calls, walkers_right, NOANIM, FONTB, stars
W, H, SS, FPS = 1920, 1080, 2, 30
OW, OH = 1080, 1920
JOB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "jobs", "vanished")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [w[0].lower().strip('.,?!…') for w in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]
    return WORDS[hits[n]][1] - 0.12
END = WORDS[-1][2] + 0.75   # loop: no tail, cut straight back to frame 1
def label(im, txt, t, key=None):
    """kinetic label: navy box, red keyword, pops in"""
    d = ImageDraw.Draw(im, "RGBA"); s = min(1.0, 0.6 + t * 4); f = FONTB(int(86 * s))
    w = d.textlength(txt, font=f)
    if w > OW - 140: f = FONTB(int(86 * s * (OW - 140) / w)); w = d.textlength(txt, font=f)
    x0, y0 = OW / 2 - w / 2 - 34, 200
    d.rounded_rectangle([x0, y0, x0 + w + 68, y0 + 130 * s], radius=26, fill=(20, 28, 64, 235))
    d.text((OW / 2, y0 + 65 * s), txt, font=f, fill=(255, 70, 60) if key else (255, 255, 255), anchor="mm")
def litter_blow(c, t):
    rr = random.Random(3)
    for k in range(6):
        x = (rr.uniform(-200, 1900) + t * rr.uniform(220, 420)) % 2200 - 150; y = 880 + rr.uniform(-60, 120) + 30 * math.sin(t * 3 + k)
        a = t * 4 + k; c.poly([(x + 40 * math.cos(a), y + 15 * math.sin(a)), (x - 40 * math.cos(a), y - 15 * math.sin(a)), (x - 30 * math.cos(a) + 10, y + 30), (x + 30 * math.cos(a) + 10, y + 30)], (240, 236, 226), 2)
def lamps_off(c, t):
    for Z in range(9, 170, 18):
        for sg in (-1, 1):
            X = sg * 5.6; arm = S.proj(X - math.copysign(1.3, X), 6.2, Z); k = S.ppm(Z); r = max(2.5, k * 0.28)
            if t < 0.3 + (Z - 9) / 160 * 1.0:
                c.ell(arm[0], arm[1] + r * 0.4, r, r * 0.55, (255, 238, 186), 0); c.d.ellipse([P(arm[0] - r * 4, arm[1] - r * 2), P(arm[0] + r * 4, arm[1] + r * 4)], fill=(255, 220, 150, 40))
def bus_exhaust(c, t):
    for j in range(5):
        u = (t * 0.8 + j / 5) % 1; p = S.proj(4.9 + u * 0.9, 0.5 + u * 0.7, 17.0); k = S.ppm(17)
        c.d.ellipse([P(p[0] - (0.15 + 0.4 * u) * k, p[1] - (0.12 + 0.3 * u) * k), P(p[0] + (0.15 + 0.4 * u) * k, p[1] + (0.12 + 0.3 * u) * k)], fill=(230, 230, 236, int(190 * (1 - u))))
def hello_far(c, t):
    p = S.proj(-1.0, 3.0, 70); a = min(1, t * 2.5); s = 1 + 0.08 * math.sin(t * 9)
    d = c.d; f = FONTB(int(70 * s * SS)); w = d.textlength("HELLO?", font=f) / SS
    d.rounded_rectangle([P(p[0] - w / 2 - 26, p[1] - 60), P(p[0] + w / 2 + 26, p[1] + 40)], radius=30 * SS, fill=(255, 255, 255, int(235 * a)), outline=INK, width=5 * SS)
    d.polygon([P(p[0] - 10, p[1] + 38), P(p[0] + 18, p[1] + 38), P(p[0] - 6, p[1] + 80)], fill=(255, 255, 255, int(235 * a)))
    d.text(P(p[0], p[1] - 10), "HELLO?", font=f, fill=(20, 20, 30, int(255 * a)), anchor="mm")
def star_sky(c, t):
    """looking straight up: sky packed with stars, a milky way band, rooftops at the edges"""
    ep1.gradient(c, (6, 8, 26), (20, 24, 60), 0, H); rr = random.Random(8)
    for k in range(900):
        x, y = rr.uniform(0, W), rr.uniform(0, H); r = rr.choice((1, 1, 1, 1.5, 2, 2.5)); tw = 0.6 + 0.4 * math.sin(t * rr.uniform(1, 4) + k)
        c.d.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=(255, 250, 230, int(255 * tw)))
    for k in range(2200):   # milky way band
        u = rr.random(); x = u * W; y = 820 - u * 640 + rr.gauss(0, 70); r = rr.choice((0.8, 1, 1.2))
        c.d.ellipse([P(x - r, y - r), P(x + r, y + r)], fill=(220, 210, 255, rr.randint(60, 200)))
    c.d.ellipse([P(-300, 120), P(W + 300, 1000)], fill=(140, 120, 200, 14))
    for sx, sg in ((0, 1), (W, -1)):   # building tops leaning in at the frame edges (we're looking up)
        c.poly([(sx, 0), (sx + sg * 260, 0), (sx + sg * 520, H), (sx, H)], (10, 12, 22), 0)
        c.poly([(sx + sg * 260, 0), (sx + sg * 300, 0), (sx + sg * 560, H), (sx + sg * 520, H)], (24, 26, 44), 0)
    if int(t * 0.7) % 2 == 0 and (t % 1.43) < 0.5:   # a shooting star
        u = (t % 1.43) / 0.5; x0, y0 = 1200 - u * 500, 150 + u * 220; c.line([(x0, y0), (x0 + 140, y0 - 60)], 4, (255, 255, 255))
def shopfront(c, t):
    ep1.gradient(c, (200, 214, 230), (230, 236, 242), 0, 300); c.d.rectangle([P(0, 300), P(W, H)], fill=(200, 110, 80))
    c.d.rectangle([P(560, 190), P(1360, 330)], fill=(40, 120, 90), outline=INK, width=8 * SS)
    c.d.text(P(960, 262), "PET SHOP", font=FONTB(100 * SS), fill=(255, 236, 140), anchor="mm")
    c.d.rectangle([P(600, 380), P(1320, 940)], fill=(140, 196, 220), outline=INK, width=10 * SS)
    for x in (840, 1080): c.line([(x, 380), (x, 940)], 8)
    cage(c, 1.15 * 0 + 0.0, 0.0, 3.0, 1.0) if False else None
    cx, cy = 960, 820   # cage + parrot behind the glass
    for j in range(9): xx = cx - 150 + j * 37; c.line([(xx, cy - 330), (xx, cy)], 5, (190, 170, 110))
    c.d.arc([P(cx - 150, cy - 430), P(cx + 150, cy - 230)], 180, 360, fill=(190, 170, 110), width=8 * SS)
    parrot(c, cx, cy - 200, 34, t, talk=True, d=-1)
    for k in range(3): c.poly([(640 + k * 220, 400), (700 + k * 220, 400), (600 + k * 220, 920), (560 + k * 220, 920)], (255, 255, 255, 0), 0); c.d.polygon([P(640 + k * 240, 390), P(690 + k * 240, 390), P(600 + k * 240, 930), P(570 + k * 240, 930)], fill=(255, 255, 255, 40))
    c.d.rectangle([P(0, 960), P(W, H)], fill=(170, 166, 160))
def big_parrot(c, t):
    ep1.gradient(c, (150, 200, 225), (200, 225, 240), 0, H)
    for j in range(16): xx = 400 + j * 75; c.line([(xx, 0), (xx, H)], 7, (190, 170, 110))
    parrot(c, 1000, 600, 66, t, talk=True, d=-1)
    a = 0.5 + 0.5 * abs(math.sin(t * 5)); d = c.d; f = FONTB(110 * SS)
    d.rounded_rectangle([P(740, 110), P(1180, 290)], radius=40 * SS, fill=(255, 255, 255, int(240 * a)), outline=INK, width=6 * SS)
    d.text(P(960, 200), "HELLO?", font=f, fill=(20, 20, 30, int(255 * a)), anchor="mm")
CROWD = []
_r = random.Random(11)
for k in range(26):
    Z = _r.uniform(4.5, 32.0); X = _r.uniform(-7.6, -5.45)   # left pavement, inside the vertical frame
    CROWD.append(dict(X=X, Z=Z, v=_r.choice((-1.1, 1.1)), vt=_r.uniform(0, 0.9), spec=dict(top=_r.choice([(200, 80, 70), (70, 110, 190), (230, 180, 60), (120, 160, 90), (150, 90, 150), (236, 236, 236), (40, 40, 50), (220, 120, 60)]), pants=_r.choice([(54, 62, 90), (40, 40, 48), (90, 80, 70)]), hair=_r.choice(["short", "long", "bun", "cap"]), hcol=_r.choice([(30, 28, 34), (110, 72, 44), (226, 196, 120), (70, 46, 30)]), pose="walk", expr="calm", seed=_r.random() * 9, h=_r.uniform(0.9, 1.05))))
CROSS = [dict(X0=-4.5 - k * 1.7, Z=17.2 + (k % 2) * 1.1, vt=_r.uniform(0, 0.9), spec=dict(top=_r.choice([(200, 80, 70), (70, 110, 190), (230, 180, 60)]), hcol=(30, 28, 34), seed=k * 1.7)) for k in range(4)]
def crowd(c, t, vanish=None):
    """busy street: people walking on both pavements + crossing. vanish: shot-time when they start popping out"""
    items = []
    for p in CROWD:
        Z = p["Z"] + p["v"] * t; items.append((Z, "f", p))
    for p in CROSS: items.append((p["Z"], "s", p))
    for Z, kind, p in sorted(items, key=lambda q: -q[0]):
        if Z < 3.0: continue
        X = p["X"] if kind == "f" else p["X0"] + 1.3 * t
        if vanish is not None and t > vanish + p["vt"]:
            u = t - vanish - p["vt"]
            if u < 0.25:
                q = S.proj(X, 0.9, Z); k = S.ppm(Z); r = (0.4 + u * 2.5) * k
                c.d.ellipse([P(q[0] - r, q[1] - r), P(q[0] + r, q[1] + r)], outline=(255, 255, 255, int(255 * (1 - u / 0.25))), width=max(2, int(0.06 * k * SS)))
            continue
        if kind == "f": figure(c, X, Z, dict(p["spec"], back=p["v"] > 0))
        else: S.side_walker(c, X, Z, p["spec"])
def walk_signal(c, t):
    ep1.gradient(c, (110, 170, 230), (205, 228, 245), 0, H); c.d.rectangle([P(0, 760), P(W, H)], fill=(80, 80, 88))
    for j in range(8): c.d.rectangle([P(300 + j * 170, 820), P(400 + j * 170, 1080)], fill=(236, 236, 230))
    c.limb([(960, H), (960, 560)], 30, (40, 44, 52), 6)
    c.d.rounded_rectangle([P(760, 120), P(1160, 600)], radius=26 * SS, fill=(30, 32, 40), outline=INK, width=8 * SS)
    on = int(t * 2) % 2 == 0
    if on:   # green walking man
        g = (70, 240, 120); cx, cy = 960, 300
        c.ell(cx, cy - 90, 34, 34, g, 0); c.limb([(cx, cy - 50), (cx - 10, cy + 60)], 28, g, 0)
        c.limb([(cx - 10, cy + 60), (cx - 70, cy + 150)], 22, g, 0); c.limb([(cx - 10, cy + 60), (cx + 50, cy + 150)], 22, g, 0)
        c.limb([(cx, cy - 30), (cx - 70, cy + 30)], 18, g, 0); c.limb([(cx, cy - 30), (cx + 70, cy + 20)], 18, g, 0)
        c.d.ellipse([P(760, 120), P(1160, 470)], fill=g + (30,))
    c.d.text(P(960, 530), f"{max(0, 9 - int(t * 2) % 10)}", font=FONTB(90 * SS), fill=(255, 150, 60), anchor="mm")
def bus_doors(c, t):
    ep1.gradient(c, (110, 170, 230), (205, 228, 245), 0, 260); jx = 3 * math.sin(t * 38)
    c.d.rectangle([P(0 + jx, 200), P(W + jx, 900)], fill=(230, 180, 50), outline=INK, width=8 * SS)
    for k in range(4): c.d.rectangle([P(80 + k * 330 + jx, 280), P(330 + k * 330 + jx, 520)], fill=(150, 196, 225), outline=INK, width=6 * SS)
    c.d.rectangle([P(1420 + jx, 260), P(1800 + jx, 900)], fill=(250, 240, 200), outline=INK, width=6 * SS)   # open doorway, lit inside
    for k in range(3): c.d.rounded_rectangle([P(1470 + k * 110 + jx, 600 - k * 40), P(1560 + k * 110 + jx, 720 - k * 40)], radius=12 * SS, fill=(60, 90, 150), outline=INK, width=4 * SS)
    c.line([(1480 + jx, 420), (1760 + jx, 420)], 10, (190, 190, 196))
    for sx in (1380, 1840): c.d.rectangle([P(sx - 40 + jx, 260), P(sx + jx, 900)], fill=(60, 64, 72), outline=INK, width=5 * SS)   # folded doors
    c.d.rectangle([P(0, 900), P(W, H)], fill=(170, 166, 160)); c.ell(350, 900, 110, 110, (40, 40, 44), 8); c.ell(1200, 900, 110, 110, (40, 40, 44), 8)
def SH():
    sh = []
    def add(phrase, base, anim=NOANIM, cam=(1.0, 1.05, 0, 0, 0, 0), n=0, lab=None):
        sh.append(dict(p=phrase, n=n, base=base, anim=anim, cam=cam, lab=lab))
    STD = lambda **k: (lambda: street_base("day", **k))
    YOUFG = lambda c, t, ex="calm", bl=False: figure(c, -6.25, 2.7, who(YOU, expr=ex, look=(0.15, -0.1), blink=bl))
    add("you blink", STD(bus=False), lambda c, t: (crowd(c, t), figure(c, -6.25, 2.7, who(YOU, expr="calm", look=(0.2, 0), blink=0.45 < t < 0.8))), (1.15, 1.25, -70, -70, 40, 40))
    add("and eight billion", STD(bus=False), lambda c, t: (crowd(c, t + 1.24, vanish=1.24), figure(c, -6.25, 2.7, who(YOU, expr="shock", look=(0.6 * math.sin(t * 3), 0)))), (1.25, 1.1, -70, -50, 40, 40), lab=("8 BILLION GONE", True))
    add("the city doesn't notice", STD(bus=False), lambda c, t: (litter_blow(c, t), S.birds(c), [S.pigeon(c, x, z, 99, False) for x, z in ((-6.8, 4.2), (-7.3, 4.8), (-6.4, 5.4))]), (1.3, 1.15, -140, -100, 140, 100))
    add("traffic lights still", C, lambda c, t: D.traffic_close(c, t), (1.0, 1.08, 330, 350, 0, -20))
    add("for nobody", C, walk_signal, (1.05, 1.12, 0, 0, 0, 0))
    add("a bus sits", STD(), bus_exhaust, (1.1, 1.3, 330, 330, 40, 50))
    add("doors open", C, bus_doors, (1.05, 1.15, 640, 640, 0, 0))
    add("engine running", STD(), bus_exhaust, (2.0, 2.2, 600, 620, 60, 60))
    add("your phone says", C, lambda c, t: ins_phone(c, t), (1.0, 1.08, 0, 0, 0, 0))
    add("you call forty", STD(bus=False), lambda c, t: figure(c, -6.2 + 0.35 * math.sin(t * 1.6), 3.2, who(YOU, pose="phone_up", expr="worried", look=(0.3 * math.sin(t), 0))), (1.15, 1.2, -60, -60, 60, 60))
    add("forty times", C, lambda c, t: ins_calls(c, t + 0.6), (1.0, 1.06, 0, 0, 0, 0))
    add("on the third night", lambda: street_base("evening", lit=0.55), lambda c, t: D.lamps_on(c, 9), (1.05, 1.15, 60, 60, 0, 0), lab=("DAY 3", False))
    add("the power dies", lambda: street_base("night", lit=0.0, lamps=False, bus=False), lamps_off, (1.0, 1.08, 40, 40, 0, 0))
    add("block by block", lambda: street_base("night", lit=0.0, lamps=False, bus=False), lambda c, t: figure(c, -6.0, 3.0, who(YOU, back=True)), (1.15, 1.3, 0, 0, 0, -60))
    add("and you see more", lambda: (lambda c: (rooftop(c, "night"), c)[1])(C()), lambda c, t: figure(c, 0.0, 3.2, who(YOU, expr="shock", look=(0, -1))), (1.2, 1.05, 0, 0, 120, -120))
    add("stars than anyone", C, star_sky, (1.0, 1.12, 0, 120, 0, -40))
    add("then on day six", lambda: street_base("dawn", lit=0.0, lamps=False, bus=False), lambda c, t: (litter_blow(c, t), S.birds(c)), (1.0, 1.08, 60, 60, 0, 0), lab=("DAY 6", False))
    add("you hear it", C, lambda c, t: O.face_close(c, t, YOU, "shock", look=(0.8 * min(1, t * 2), 0)), (1.0, 1.08, 0, 0, 0, 0))
    add("a voice three streets", STD(bus=False), lambda c, t: hello_far(c, t - 1.9), (1.0, 1.15, 60, 60, -20, -20))
    add("shouting hello", STD(bus=False), lambda c, t: hello_far(c, t + 1), (1.6, 2.2, 90, 100, -40, -40))
    add("you run", STD(camx=0.0, bus=False), walkers_right([(YOU, -2.8, 6.0)], speed=4.0), (1.0, 1.0, -400, 20, 60, 60))
    add("you turn the", STD(bus=False), lambda c, t: figure(c, -6.6, 12 - 9 * t, who(YOU, pose="walk", expr="shock")), (1.15, 1.15, -60, -60, 40, 40))
    add("corner", STD(camx=0.0, bus=False), NOANIM, (1.3, 1.0, -500, 500, 0, 0))
    add("and it's a parrot", C, big_parrot, (1.4, 1.05, 0, 0, 40, 0))
    add("in a pet shop", C, shopfront, (1.0, 1.08, 0, 0, 0, -20))
    add("shouting hello at", lambda: (lambda c: (pet_store(c), cage(c, 1.9, 1.0, 7.8), c)[2])(C()), lambda c, t: parrot(c, *S.proj(1.9, 1.5, 7.8), 0.12 * S.ppm(7.8), t, talk=True, d=-1), (1.6, 2.2, 219, 219, 40, 40))
    add("an empty street", STD(bus=False), lambda c, t: litter_blow(c, t), (1.0, 1.1, 0, 0, 0, 0))
    add("every morning", lambda: street_base("dawn", lit=0.0, lamps=False, bus=False), lambda c, t: (S.birds(c), litter_blow(c, t)), (1.1, 1.0, 60, 60, 0, 0))
    add("since the second", STD(bus=False), lambda c, t: (crowd(c, t), figure(c, -6.25, 2.7, who(YOU, expr="calm", look=(0.2, 0), blink=t > 1.05))), (1.25, 1.15, -70, -70, 40, 40))   # last beat: same frame as the open, eyes close = loops into 'You blink'
    return sh
SHOTS = []
for s in SH():
    s["t"] = 0.0 if not SHOTS else at(s["p"], s["n"]); SHOTS.append(s)
SHOTS.sort(key=lambda s: s["t"])
_B = {}
def base_for(i):
    if i not in _B:
        if len(_B) > 3: _B.pop(next(iter(_B)))
        c = SHOTS[i]["base"](); _B[i] = (c.im, (S.HY, S.F, S.CAMH, S.CAMX, S.HAZE, S.LITP, S.LAMPON))
    return _B[i]
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s["t"] <= T); s = SHOTS[i]; nxt = SHOTS[i + 1]["t"] if i + 1 < len(SHOTS) else END
    t = T - s["t"]; u = min(1, t / max(0.1, nxt - s["t"])); u = u * u * (3 - 2 * u)
    base, st = base_for(i); S.HY, S.F, S.CAMH, S.CAMX, S.HAZE, S.LITP, S.LAMPON = st; S.TT = T
    c = C(); c.im = base.copy(); c.d = ImageDraw.Draw(c.im, "RGBA"); s["anim"](c, t)
    z0, z1, x0, x1, y0, y1 = s["cam"]; z = z0 + (z1 - z0) * u
    hh = H * SS / 2 / z; hw = hh * OW / OH
    cx = (960 + x0 + (x1 - x0) * u) * SS; cy = (540 + y0 + (y1 - y0) * u) * SS
    cx = min(max(cx, hw), W * SS - hw); cy = min(max(cy, hh), H * SS - hh)
    im = c.im.crop((int(cx - hw), int(cy - hh), int(cx + hw), int(cy + hh))).convert("RGB").resize((OW, OH), Image.BILINEAR)
    if s["lab"]: label(im, s["lab"][0], t, s["lab"][1])
    if t < 0.08 and i > 0: im = Image.blend(Image.new("RGB", (OW, OH)), im, 0.55 + t / 0.08 * 0.45)
    return im
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1]["t"] if i + 1 < len(SHOTS) else END
            for f in (0.2, 0.85):
                T = s["t"] + (nxt - s["t"]) * f; im = frame(T).resize((216, 384)); ImageDraw.Draw(im).text((4, 4), f"{T:.1f} {s['p'][:14]}", fill=(255, 0, 0)); tiles.append(im)
        cols = 10; rows = (len(tiles) + cols - 1) // cols; out = Image.new("RGB", (216 * cols, 384 * rows))
        for k, tl in enumerate(tiles): out.paste(tl, (216 * (k % cols), 384 * (k // cols)))
        out.save("/home/claude/vanished_sheet.png"); print(len(SHOTS), "shots", round(END, 2))
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); print("ok", out)
