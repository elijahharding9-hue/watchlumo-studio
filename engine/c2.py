"""WatchLumo Crime #2: the 1962 Alcatraz escape (loop, ~40 shots). Usage: python3 c2.py still T.. | sheet | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import thud
import iron3 as I
import c1 as C
OUT = "/home/claude/v3/c2"; JOB = "/home/claude/c2"
WD = json.load(open(f"{JOB}/words.json"))
def w(i): return WD[i][1]
END = 84.93
blink = M.blink; stamp = M.stamp; vgrad = I.vgrad; popk = C.popk
YEL = (250, 204, 40); INMATE = ((120, 150, 196), (96, 122, 166)); GUARD = C.GUARD; SKINLESS = None
def lbl(o, T, items, size=70):
    """items: list of (t_start, text, red_words); shows the latest started"""
    cur = None
    for t0, tx, rd in items:
        if T >= t0 - 0.1: cur = (t0, tx, rd)
    if cur: kinetic(o, cur[1], T - (cur[0] - 0.1), 230, size if len(cur[1]) < 20 else int(size * 0.8), red=rd_tuple(cur[2]))
def rd_tuple(r): return tuple(r) if isinstance(r, (list, tuple)) else (r,)
def wrapup(o, t, T, lut=LUT_DAY, d=1, bloom=0.3, vig=0.85):
    if t < 0.22: o = whip(o, 1 - t / 0.22, d)
    return finish(o, T, lut=lut, bloom=bloom, vig=vig)
def inmate(x, fy, s, **kw):
    r = Rig(x=x, fy=fy, s=s, face=1, col=INMATE, look=(1, 0), mouth="smile"); r.__dict__.update(kw); return r
def guard(x, fy, s, **kw):
    r = Rig(x=x, fy=fy, s=s, face=-1, col=GUARD, hat="police", hat_col=(50, 56, 76), look=(-1, 0), mouth="flat"); r.__dict__.update(kw); return r

# ================= props =================
def spoon(c, x, y, s, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda u, v: (x + (u * ca - v * sa) * s, y + (u * sa + v * ca) * s)
    c.line([P(-120, 0), P(60, 0)], (200, 204, 214), 18 * s)
    pts = [P(60 + 70 * (1 + math.cos(a)), 34 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 24)]; c.poly(pts, (215, 218, 228))
def fake_head(c, x, y, s, eyes_closed=True):
    c.circ(x, y, 74 * s, (70, 64, 60)); c.arc([x - 74 * s, y - 74 * s, x + 74 * s, y + 74 * s], 200, 260, (110, 100, 94), 6 * s)
    c.d.chord([(x - 78 * s) * K, (y - 84 * s) * K, (x + 78 * s) * K, (y + 20 * s) * K], 180, 360, fill=(80, 52, 30))
    if eyes_closed:
        for dx in (-22, 22): c.arc([x + dx * s - 14 * s, y - 4 * s, x + dx * s + 14 * s, y + 14 * s], 200, 340, (230, 220, 210), 5 * s)
    c.arc([x - 16 * s, y + 18 * s, x + 16 * s, y + 34 * s], 20, 160, (230, 220, 210), 5 * s)
def bed(c, x, y, s, head=True, eyes=True):
    c.rect(x - 280 * s, y - 40 * s, x + 280 * s, y + 30 * s, (90, 92, 100), 10 * s); c.rect(x - 280 * s, y + 30 * s, x - 260 * s, y + 160 * s, (60, 62, 70)); c.rect(x + 260 * s, y + 30 * s, x + 280 * s, y + 160 * s, (60, 62, 70))
    c.rect(x - 270 * s, y - 110 * s, x + 270 * s, y - 30 * s, (170, 180, 200), 40 * s)   # blanket lump
    c.rect(x - 280 * s, y - 120 * s, x - 120 * s, y - 50 * s, (235, 235, 240), 30 * s)   # pillow
    if head: fake_head(c, x - 200 * s, y - 130 * s, 0.75 * s, eyes)
def vent(c, x, y, s, k_open=0.0, holes=0.0):
    c.rect(x - 110 * s, y - 80 * s, x + 110 * s, y + 80 * s, (110, 114, 126), 8 * s)
    for i in range(6): c.rect(x - 90 * s, y - 64 * s + i * 24 * s, x + 90 * s, y - 52 * s + i * 24 * s, (60, 62, 72))
    n = int(holes * 28)
    for i in range(n):
        q = i / 28; a = q * 2 * math.pi; px = x + math.cos(a) * 118 * s * 1.15; py = y + math.sin(a) * 90 * s
        c.circ(px, py, 6 * s, (30, 30, 36))
def sink(c, x, y, s):
    c.rect(x - 130 * s, y - 60 * s, x + 130 * s, y + 10 * s, (225, 228, 236), 30 * s); c.rect(x - 20 * s, y - 120 * s, x + 20 * s, y - 60 * s, (170, 174, 186), 6 * s)
def island(c, x, y, s):
    c.poly([(x - 380 * s, y + 60 * s), (x - 300 * s, y - 40 * s), (x - 120 * s, y - 90 * s), (x + 200 * s, y - 80 * s), (x + 360 * s, y - 10 * s), (x + 400 * s, y + 60 * s)], (110, 96, 80))
    c.rect(x - 220 * s, y - 230 * s, x + 220 * s, y - 80 * s, (200, 196, 184), 6 * s)
    for i in range(9): c.rect(x - 200 * s + i * 46 * s, y - 200 * s, x - 176 * s + i * 46 * s, y - 120 * s, (70, 72, 84))
    c.rect(x + 230 * s, y - 330 * s, x + 270 * s, y - 80 * s, (210, 206, 196)); c.rect(x + 210 * s, y - 360 * s, x + 290 * s, y - 320 * s, (190, 186, 176), 6 * s)   # lighthouse
    c.circ(x + 250 * s, y - 375 * s, 18 * s, (255, 236, 160))
def waves(c, T, y0, col=(40, 90, 150), amp=18, step=110, rows=5, spd=1.0):
    for r_ in range(rows):
        y = y0 + r_ * 90; pts = [(x, y + amp * math.sin(x / step + T * 2 * spd + r_)) for x in range(-20, W + 40, 20)]
        c.poly(pts + [(W + 40, H), (-20, H)], shade(col, 1 - r_ * 0.08))
def raincoat(c, x, y, s, col=(230, 200, 60)):
    c.poly([(x - 60 * s, y - 90 * s), (x + 60 * s, y - 90 * s), (x + 90 * s, y + 100 * s), (x - 90 * s, y + 100 * s)], col)
    c.poly([(x - 60 * s, y - 90 * s), (x - 110 * s, y + 20 * s), (x - 80 * s, y + 30 * s), (x - 40 * s, y - 40 * s)], shade(col, 0.85)); c.poly([(x + 60 * s, y - 90 * s), (x + 110 * s, y + 20 * s), (x + 80 * s, y + 30 * s), (x + 40 * s, y - 40 * s)], shade(col, 0.85))
    c.line([(x, y - 90 * s), (x, y + 100 * s)], shade(col, 0.7), 5 * s)
def raft(c, x, y, s, col=(60, 62, 70)):
    c.rect(x - 320 * s, y - 60 * s, x + 320 * s, y + 60 * s, col, 60 * s); c.rect(x - 280 * s, y - 34 * s, x + 280 * s, y + 34 * s, shade(col, 1.25), 34 * s)
    for i in range(6): c.line([(x - 250 * s + i * 100 * s, y - 56 * s), (x - 250 * s + i * 100 * s, y + 56 * s)], shade(col, 0.8), 4 * s)
def paddle(c, x, y, s, ang=0.5):
    ca, sa = math.cos(ang), math.sin(ang)
    c.line([(x - ca * 170 * s, y - sa * 170 * s), (x + ca * 120 * s, y + sa * 120 * s)], (150, 110, 70), 14 * s)
    ex, ey = x + ca * 150 * s, y + sa * 150 * s; c.poly([(ex - sa * 34 * s, ey + ca * 34 * s), (ex + sa * 34 * s, ey - ca * 34 * s), (ex + ca * 90 * s + sa * 20 * s, ey + sa * 90 * s - ca * 20 * s), (ex + ca * 90 * s - sa * 20 * s, ey + sa * 90 * s + ca * 20 * s)], (170, 126, 80))
def torch_beam(im, x, y, ang, L=700, a=90):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); sp = 0.22
    d.polygon([(x, y), (x + math.cos(ang - sp) * L, y + math.sin(ang - sp) * L), (x + math.cos(ang + sp) * L, y + math.sin(ang + sp) * L)], fill=(255, 240, 180, a))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14)))
def vacuum(c, x, y, s):
    c.rect(x - 90 * s, y - 60 * s, x + 90 * s, y + 60 * s, (200, 60, 60), 30 * s); c.circ(x - 60 * s, y + 60 * s, 24 * s, (30, 30, 36)); c.circ(x + 60 * s, y + 60 * s, 24 * s, (30, 30, 36))
    c.line([(x + 80 * s, y - 20 * s), (x + 200 * s, y - 160 * s), (x + 240 * s, y - 320 * s)], (50, 50, 60), 18 * s)
def drill(c, x, y, s, T=0.0):
    c.rect(x - 110 * s, y - 50 * s, x + 60 * s, y + 50 * s, (200, 60, 60), 20 * s); c.rect(x - 70 * s, y + 40 * s, x - 20 * s, y + 160 * s, (60, 60, 70), 10 * s)
    c.rect(x + 60 * s, y - 14 * s, x + 200 * s, y + 14 * s, (190, 196, 210), 4 * s)
    for i in range(5): xx = x + 70 * s + i * 26 * s + (T * 200 % 26) * s; c.line([(xx, y - 14 * s), (xx + 12 * s, y + 14 * s)], (120, 126, 140), 4 * s)
def sawblade(c, x, y, s, ang):
    pts = []
    for i in range(32):
        a = ang + i * math.pi / 16; rr = (110 if i % 2 == 0 else 90) * s; pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    c.poly(pts, (200, 204, 216)); c.circ(x, y, 26 * s, (80, 84, 96))
def soap(c, x, y, s): c.rect(x - 90 * s, y - 50 * s, x + 90 * s, y + 50 * s, (240, 230, 200), 30 * s); c.ell(x - 60 * s, y - 30 * s, x + 20 * s, y, (255, 250, 236))
def tp(c, x, y, s):
    c.rect(x - 70 * s, y - 90 * s, x + 70 * s, y + 90 * s, (245, 245, 248), 14 * s); c.ell(x - 70 * s, y - 110 * s, x + 70 * s, y - 70 * s, (230, 230, 236)); c.ell(x - 24 * s, y - 100 * s, x + 24 * s, y - 80 * s, (160, 140, 120))
def paste(c, x, y, s):
    c.poly([(x - 140 * s, y - 34 * s), (x + 80 * s, y - 44 * s), (x + 80 * s, y + 44 * s), (x - 140 * s, y + 34 * s)], (240, 240, 245)); c.rect(x + 80 * s, y - 24 * s, x + 130 * s, y + 24 * s, (60, 120, 220), 6 * s)
    c.poly([(x - 140 * s, y - 34 * s), (x - 60 * s, y - 38 * s), (x - 60 * s, y + 38 * s), (x - 140 * s, y + 34 * s)], (60, 120, 220))
def poster(c, x, y, s, label):
    c.rect(x - 140 * s, y - 200 * s, x + 140 * s, y + 200 * s, (238, 226, 196), 6 * s); c.text(x, y - 150 * s, "WANTED", 54 * s, (150, 40, 30), heavy=True)
    r = Rig(x=x, fy=y + 260 * s, s=0.45 * s, face=1, col=INMATE, look=(0, 0), mouth="flat"); cc = c; r.draw(cc)
    c.rect(x - 130 * s, y + 120 * s, x + 130 * s, y + 190 * s, (238, 226, 196)); c.text(x, y + 155 * s, label, 30 * s, INK, heavy=True)

# ================= backdrops =================
def build_cell():
    im = vgrad((150, 146, 136), (110, 106, 98)); c = Cv()
    for y in range(0, 1600, 80):
        for x in range(-80 if (y // 80) % 2 else -40, W, 160): c.rect(x, y, x + 150, y + 72, (140, 136, 126), 4)
    c.rect(0, 1600, W, H, (90, 88, 84))
    im.alpha_composite(c.out()); return im
CELL = build_cell()
def cell_bars(im, a=255):
    c = Cv()
    for x in range(40, W, 140): c.rect(x, 0, x + 22, H, (40, 42, 50, a))
    c.rect(0, 300, W, 330, (40, 42, 50, a)); im.alpha_composite(c.out())
def build_night_sea():
    im = vgrad((6, 10, 30), (30, 40, 80)); c = Cv(); rr = np.random.default_rng(3)
    for i in range(120): x, y, s_ = rr.uniform(0, W), rr.uniform(0, 1000), rr.uniform(1, 3); c.circ(x, y, s_, (255, 255, 255, int(rr.uniform(100, 255))))
    for x in range(0, W, 60): hh = rr.uniform(80, 260); c.rect(x, 1050 - hh, x + 50, 1050, (24, 30, 56))   # far city
    for x in range(0, W, 60):
        for y in np.arange(1050 - 220, 1040, 30):
            if rr.random() < 0.2: c.rect(x + 10, y, x + 18, y + 10, (250, 220, 140))
    im.alpha_composite(c.out()); return im
NSEA = build_night_sea()
def build_day_sea():
    im = vgrad((150, 200, 240), (220, 236, 245)); c = Cv()
    for x in range(0, W, 60): hh = np.random.default_rng(x).uniform(60, 200); c.rect(x, 1050 - hh, x + 50, 1050, (170, 186, 206))
    im.alpha_composite(c.out()); return im
DSEA = build_day_sea()
def build_corr():
    im = vgrad((120, 116, 110), (80, 78, 74)); c = Cv()
    c.rect(0, 1500, W, H, (70, 68, 66))
    for i in range(3):
        x0 = 40 + i * 340; c.rect(x0, 500, x0 + 300, 1500, (60, 62, 70), 10); c.rect(x0 + 16, 516, x0 + 284, 1500, (150, 146, 136), 6)
        c.text(x0 + 150, 460, f"B-{138 + i * 2}", 40, (230, 230, 236), heavy=True)
    im.alpha_composite(c.out()); return im
CORR = build_corr()
def corr_bars(im):
    c = Cv()
    for i in range(3):
        x0 = 40 + i * 340
        for x in range(int(x0 + 20), x0 + 290, 46): c.rect(x, 516, x + 12, 1500, (40, 42, 50))
    im.alpha_composite(c.out())
def build_roof():
    im = vgrad((8, 12, 34), (34, 30, 60)); c = Cv(); rr = np.random.default_rng(5)
    for i in range(100): x, y, s_ = rr.uniform(0, W), rr.uniform(0, 900), rr.uniform(1, 3); c.circ(x, y, s_, (255, 255, 255, int(rr.uniform(100, 255))))
    c.circ(840, 380, 90, (240, 236, 220)); c.rect(0, 1400, W, H, (60, 60, 70)); c.rect(0, 1380, W, 1410, (90, 90, 100))
    for x in (120, 420): c.rect(x, 1200, x + 70, 1400, (80, 80, 92), 6); c.rect(x - 20, 1180, x + 90, 1210, (100, 100, 112), 6)
    im.alpha_composite(c.out()); return im
ROOF = build_roof()

# ================= hook / loop =================
LOOPL = END - (w(281) - 0.05)
def hook_scene(Tm, label_t):
    lp = math.sin(math.pi * Tm / END)
    im = CELL.copy(); c = Cv()
    bed(c, 570, 1230, 1.55)
    vent(c, 250, 1620, 1.2, holes=1.0)
    spoon(c, 420, 1600, 1.5, -0.5 + 0.25 * math.sin(Tm * 9))
    for i in range(8): q = (Tm * 1.7 + i / 8) % 1; c.circ(300 + 160 * q, 1640 + 200 * q * q, 9, (200, 194, 182))
    im.alpha_composite(c.out()); C.sirens(im, Tm, 50)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); sx = 540 + 500 * math.sin(Tm * 0.9)
    d.polygon([(sx - 60, -50), (sx + 60, -50), (sx + 260, H), (sx - 260, H)], fill=(255, 250, 220, 40)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30)))
    cb = Cv()
    for x in (20, 120, 940, 1040): cb.rect(x, 0, x + 26, H, (40, 42, 50))
    im.alpha_composite(cb.out())
    o = zoom(im, 1.0 + 0.03 * lp)
    kinetic(o, "THEY ESCAPED ALCATRAZ", label_t, 230, 62, red=("ALCATRAZ",))
    kinetic(o, "WITH SPOONS & FAKE HEADS", label_t - 0.2, 380, 50, red=("SPOONS", "FAKE", "HEADS"))
    return finish(o, Tm, lut=LUT_NIGHT, bloom=0.35, vig=0.8)
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - (w(281) - 0.05))

# ================= shots =================
def s_spoonclose(t, d, T):
    im = vgrad((150, 146, 136), (100, 96, 90)); c = Cv()
    c.rect(0, 1200, W, H, (120, 116, 108)); vent(c, 560, 1000, 2.6, holes=clamp(t / d))
    spoon(c, 760, 1150, 2.2, -0.7 + 0.3 * math.sin(T * 12))
    for i in range(14): q = (T * 2 + i / 14) % 1; c.circ(600 + 300 * q * math.cos(i), 1100 + 600 * q * q, 12, (200, 194, 182))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0 + 0.04 * t, shake=3, T=T); lbl(o, T, [(w(9), "SPOONS", "SPOONS")], 100)
    return wrapup(o, t, T)
def s_ingredients(t, d, T):
    im = vgrad((60, 70, 110), (30, 34, 60)); c = Cv()
    k1, k2, k3 = [min(1, popk(T, w(i) - 0.1)) for i in (16, 18, 12)]
    if k1: soap(c, 220, 900, 1.4 * k1)
    if k2: tp(c, 860, 900, 1.3 * k2)
    if True:
        q = max(0.01, min(1, popk(T, w(11) - 0.1))); fake_head(c, 540, 1400, 2.4 * q, True)
        for i in range(6): C.sparkle(c, 540 + 260 * math.cos(i + T), 1400 + 260 * math.sin(i + T), 26 * q)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0); lbl(o, T, [(w(11), "FAKE HEADS?", "FAKE"), (w(16), "SOAP +", "SOAP"), (w(18), "TOILET PAPER", "TOILET")], 84)
    return wrapup(o, t, T, LUT_NIGHT, -1)
def s_island(t, d, T):
    im = DSEA.copy(); c = Cv(); waves(c, T, 1180, (60, 120, 180), rows=6); im.alpha_composite(c.out()); c = Cv()
    island(c, 540, 1180, 1.3 + 0.05 * t); im.alpha_composite(c.out())
    o = zoom(im, 1.0 + 0.03 * t); lbl(o, T, [(w(20), "ALCATRAZ", "ALCATRAZ"), (w(22), "AN ISLAND PRISON", "ISLAND"), (w(25), "SAN FRANCISCO BAY", "BAY")], 80)
    return wrapup(o, t, T, LUT_DAY, 1)
def s_water(t, d, T):
    im = vgrad((30, 60, 110), (10, 24, 60)); c = Cv(); waves(c, T, 900, (40, 90, 150), 30, 90, 10, 2.0); im.alpha_composite(c.out()); c = Cv()
    # thermometer
    c.rect(130, 500, 210, 1100, (240, 240, 245), 40); c.circ(170, 1120, 70, (120, 180, 255)); c.rect(150, 900 - 200 * clamp(1 - t), 190, 1110, (120, 180, 255), 20)
    if T > w(33) - 0.1:
        for i in range(3):
            y = 1300 + i * 170; xx = (T * 700 + i * 300) % (W + 400) - 200
            c.line([(xx - 200, y), (xx + 60, y)], (255, 255, 255, 200), 16); c.poly([(xx + 60, y - 36), (xx + 130, y), (xx + 60, y + 36)], (255, 255, 255, 200))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0, shake=3, T=T); lbl(o, T, [(w(28), "FREEZING WATER", "FREEZING"), (w(33), "BRUTAL CURRENTS", "CURRENTS")], 80)
    return wrapup(o, t, T, LUT_NIGHT, -1)
def s_failed(t, d, T):
    im = vgrad((40, 30, 40), (20, 16, 24)); c = Cv(); o = None
    if T < w(43) - 0.1:
        c.rect(190, 700, 890, 1300, (236, 230, 214), 20); c.text(540, 790, "ESCAPE ATTEMPTS", 52, INK, heavy=True)
        for i in range(12):
            if T > w(35) + i * 0.15: c.line([(250 + (i % 6) * 100, 900 + (i // 6) * 170), (300 + (i % 6) * 100, 1020 + (i // 6) * 170)], RED, 12); c.line([(300 + (i % 6) * 100, 900 + (i // 6) * 170), (250 + (i % 6) * 100, 1020 + (i // 6) * 170)], RED, 12)
        im.alpha_composite(c.out()); o = zoom(im, 1.0); lbl(o, T, [(w(35), "EVERY ESCAPE BEFORE...", "EVERY")], 66)
    else:
        which = 0 if T < w(44) - 0.1 else (1 if T < w(45) else 2)
        if which == 0:
            im = CELL.copy(); c = Cv(); r = inmate(380, 1800, 1.35, mouth="frown", brow=0.8, look=(1, 0.2)); r.draw(c); g = guard(760, 1800, 1.35, mouth="smirk"); g.draw(c)
            C.cuffs(c, 540, 1240, 1.4); im.alpha_composite(c.out())
        elif which == 1:
            im = vgrad((8, 10, 30), (30, 30, 60)); c = Cv(); c.rect(700, 600, 820, 1900, (70, 72, 84)); c.rect(640, 500, 880, 640, (90, 92, 104), 10)
            im.alpha_composite(c.out()); C.torch_beam = None; torch_beam(im, 760, 580, 2.3, 1400, 110); C.sirens(im, T, 60)
        else:
            im = vgrad((30, 60, 110), (6, 14, 40)); c = Cv(); waves(c, T, 700, (30, 70, 130), 20, 100, 14)
            for i in range(10): q = (T * 1.2 + i / 10) % 1; c.circ(540 + 60 * math.sin(i * 3 + T * 3), 1700 - q * 900, 10 + 8 * q, (200, 230, 255, 200))
            im.alpha_composite(c.out())
        o = zoom(im, 1.0, shake=6, T=T)
        txt = ["CAUGHT", "SHOT AT", "DROWNED"][which]; stamp(o, txt, T - [w(43), w(44), w(46)][which] + 0.1, 540, 900, RED, 130, -8)
    return wrapup(o, t, T, LUT_NIGHT, 1)
def s_arrive(t, d, T):
    im = vgrad((150, 200, 240), (210, 226, 236)); c = Cv()
    c.rect(0, 1500, W, H, (150, 146, 136)); c.rect(560, 600, 1080, 1520, (200, 196, 184), 6); c.rect(700, 1150, 940, 1520, (60, 62, 70), 10)
    c.text(820, 700, "U.S. PENITENTIARY", 34, INK, heavy=True); c.text(820, 750, "ALCATRAZ ISLAND", 34, INK, heavy=True)
    k = clamp(t / 1.6); x = lerp(120, 380, k)
    r = inmate(x, 1820, 1.3, mouth="smirk", look=(1, 0), handR=(30, 236), handL=(-30, 236))
    if k < 1: walk_pose(r, walk_phase(x - 120, 1.3))
    r.blink = blink(T); r.draw(c); C.cuffs(c, r.hand_pos[0], r.hand_pos[1] - 10, 0.5)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0); lbl(o, T, [(w(47), "FRANK MORRIS ARRIVES", "MORRIS")], 66)
    return wrapup(o, t, T, LUT_DAY, -1)
def s_file(t, d, T):
    im = vgrad((70, 56, 40), (40, 30, 24)); c = Cv()
    c.rect(170, 520, 910, 1600, (226, 196, 140), 16); c.rect(210, 560, 870, 1560, (246, 240, 226), 8)
    c.text(540, 640, "FBI FILE", 64, (40, 40, 60), heavy=True); c.text(540, 720, "MORRIS, FRANK LEE", 40, INK, heavy=True)
    r = Rig(x=540, fy=1250, s=0.75, face=1, col=INMATE, look=(0.3, 0), mouth="smirk"); r.blink = blink(T); r.draw(c)
    c.text(540, 1330, "CRIMES: BANK ROBBERY", 34, INK, heavy=True)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0 + 0.04 * t)
    if T > w(58) - 0.1: stamp(o, "SUPERIOR INTELLIGENCE", T - (w(58) - 0.1), 540, 1450, RED, 50, -6)
    lbl(o, T, [(w(51), "A BANK ROBBER", "ROBBER"), (w(55), "THE FBI SAID...", "FBI")], 76)
    return wrapup(o, t, T, LUT_DAY, 1)
def s_block(t, d, T):
    im = CORR.copy(); corr_bars(im); c = Cv()
    names = [(w(60), 210, "FRANK"), (w(70), 550, "JOHN"), (w(72), 890, "CLARENCE")]
    for t0, x, nm in names:
        if T > t0 - 0.1:
            k = min(1, popk(T, t0 - 0.1)); r = inmate(x, 1480, 1.0, face=1 if x < 540 else -1, look=(0, 0), mouth="smirk"); r.bob = -20 * (1 - k); r.blink = blink(T, x / 300); r.draw(c)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0); dd = ImageDraw.Draw(o)
    for t0, x, nm in names:
        if T > t0: dd.rounded_rectangle([x - 130, 1560, x + 130, 1630], radius=24, fill=NAVY + (255,)); dd.text((x, 1595), nm, font=F(40, True), fill=YEL, anchor="mm")
    lbl(o, T, [(w(60), "SIDE BY SIDE CELLS", "SIDE"), (w(68), "TWO BROTHERS", "BROTHERS"), (w(73), "THE ANGLINS", "ANGLINS")], 72)
    return wrapup(o, t, T, LUT_DAY, -1)
def s_west(t, d, T):
    im = CELL.copy(); c = Cv(); r = inmate(540, 1820, 1.5, look=(0.3, 0), mouth="grin", handR=(120, 80), handshapeR="thumb", col=((140, 120, 170), (110, 94, 140))); r.blink = blink(T); r.draw(c); im.alpha_composite(c.out())
    o = zoom(im, 1.0); lbl(o, T, [(w(74), "+ ALLEN WEST", "WEST")], 86)
    return wrapup(o, t, T, LUT_DAY, 1)
def s_night(t, d, T):
    im = CELL.copy(); c = Cv()
    dark = Image.new("RGBA", (W, H), (6, 10, 30, 190)); bed(c, 540, 1500, 1.3, head=False)
    im.alpha_composite(c.out()); im.alpha_composite(dark)
    c = Cv(); c.rect(700, 400, 960, 640, (60, 70, 110)); c.circ(860, 480, 50, (240, 236, 210))
    for x in range(710, 960, 40): c.rect(x, 400, x + 10, 640, (20, 20, 30))
    im.alpha_composite(c.out())
    if T > w(83) - 0.1:   # someone digging under the sink, lit by a torch
        c = Cv(); sink(c, 300, 1150, 1.1); vent(c, 300, 1360, 1.1, holes=0.3)
        r = inmate(600, 1820, 1.25, face=-1, look=(-1, 0.6), mouth="smirk", handR=(170, 60), handshapeR="grip"); r.blink = 0; r.draw(c)
        spoon(c, r.hand_pos[0] - 70, r.hand_pos[1], 1.0, math.pi + 0.3 * math.sin(T * 12)); im.alpha_composite(c.out()); torch_beam(im, 520, 1300, math.pi, 400, 70)
    o = zoom(im, 1.0); lbl(o, T, [(w(79), "AT NIGHT...", "NIGHT..."), (w(83), "THEY STARTED DIGGING", "DIGGING")], 72)
    return wrapup(o, t, T, LUT_NIGHT, -1)
def s_tools(t, d, T):
    im = vgrad((50, 50, 70), (24, 24, 36)); c = Cv()
    if T < w(88) - 0.1:
        for i in range(3): spoon(c, 540, 700 + i * 360, 2.0 * min(1, popk(T, w(85) + i * 0.15)), -0.3 + 0.2 * i)
        tx = [(w(85), "SHARPENED SPOONS", "SPOONS")]
    elif T < w(91) - 0.1:
        sawblade(c, 360, 1000, 2.2, T * 3); sawblade(c, 760, 1300, 1.6, -T * 3); tx = [(w(88), "OLD SAW BLADES", "SAW")]
    else:
        q = ease(clamp((T - w(99)) / 1.0)) if T > w(99) else 0
        if q < 1: vacuum(c, 540 - 300 * q, 1200, 2.0 * (1 - q * 0.5))
        if q > 0: drill(c, 540 + 120 * q, 1100, 2.0 * q, T)
        if 0.3 < q < 0.9:
            for i in range(8): C.sparkle(c, 540 + 300 * math.cos(i), 1150 + 300 * math.sin(i), 30)
        tx = [(w(91), "A HOMEMADE DRILL", "DRILL"), (w(100), "FROM A VACUUM CLEANER", "VACUUM")]
    im.alpha_composite(c.out())
    o = zoom(im, 1.0); lbl(o, T, tx, 72)
    return wrapup(o, t, T, LUT_NIGHT, 1)
def s_vent(t, d, T):
    im = CELL.copy(); c = Cv(); sink(c, 540, 820, 2.0); vent(c, 540, 1250, 2.4, holes=clamp((T - w(103)) / 2.0))
    hx, hy = 540 + 260 * math.cos(clamp((T - w(103)) / 2.0) * 6.28), 1250 + 210 * math.sin(clamp((T - w(103)) / 2.0) * 6.28)
    drill(c, hx + 160, hy, 1.0, T)
    for i in range(10): q = (T * 2.5 + i / 10) % 1; c.circ(hx + 40 * math.cos(i), hy + 300 * q * q, 7, (200, 194, 182))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0, shake=3, T=T); lbl(o, T, [(w(103), "AROUND THE AIR VENTS", "VENTS"), (w(109), "UNDER THEIR SINKS", "SINKS")], 66)
    return wrapup(o, t, T, LUT_DAY, -1)
def s_cardboard(t, d, T):
    im = CELL.copy(); c = Cv(); sink(c, 300, 900, 1.3)
    k = ease(clamp((T - w(113)) / 0.5))
    c.rect(300 - 180, 1250 - 130 + (1 - k) * 600, 300 + 180, 1250 + 130 + (1 - k) * 600, (190, 160, 110), 6)
    if k > 0.9: vent(c, 300, 1250, 1.5)   # painted to look like the vent
    g = guard(820, 1820, 1.3, look=(-1, 0.3), mouth="smile" if T > w(116) else "flat"); g.blink = blink(T); g.draw(c)
    im.alpha_composite(c.out()); torch_beam(im, 720, 1250, math.pi + 0.15, 600, 70)
    o = zoom(im, 1.0); lbl(o, T, [(w(112), "HIDDEN BEHIND...", "HIDDEN"), (w(117), "PAINTED CARDBOARD", "CARDBOARD")], 70)
    if T > w(118) + 0.2: stamp(o, "FOOLED", T - (w(118) + 0.2), 540, 1560, RED, 110, -8)
    return wrapup(o, t, T, LUT_DAY, 1)
def s_offisland(t, d, T):
    im = ROOF.copy(); c = Cv()
    for i, x in enumerate((300, 640)):
        r = inmate(x, 1520, 1.0, face=1 if i == 0 else -1, look=(0, 0.6), mouth="smirk", handR=(90, 120), handshapeR="grip"); r.blink = blink(T, i); r.draw(c)
    raincoat(c, 470, 1420, 1.3)
    im.alpha_composite(c.out()); torch_beam(im, 470, 1300, -math.pi / 2, 300, 50)
    o = zoom(im, 1.0 + 0.03 * t); lbl(o, T, [(w(119), "A WAY OFF THE ISLAND", "OFF")], 66)
    return wrapup(o, t, T, LUT_NIGHT, -1)
def s_coats(t, d, T):
    im = vgrad((60, 50, 40), (30, 24, 20)); c = Cv()
    n = int(clamp((T - w(127)) / 1.6) * 50)
    for i in range(n):
        rr = np.random.default_rng(i); raincoat(c, rr.uniform(120, 960), 1700 - (i // 10) * 90 - rr.uniform(0, 40), 0.7, [(230, 200, 60), (200, 180, 50), (240, 214, 90)][i % 3])
    im.alpha_composite(c.out())
    o = zoom(im, 1.0); dd = ImageDraw.Draw(o); dd.rounded_rectangle([300, 600, 780, 740], radius=40, fill=NAVY + (240,)); dd.text((540, 670), f"{n}+ RAINCOATS", font=F(62, True), fill=YEL, anchor="mm")
    lbl(o, T, [(w(127), "MORE THAN 50", "50"), (w(130), "STOLEN RAINCOATS", "STOLEN")], 76)
    return wrapup(o, t, T, LUT_DAY, 1)
def s_raft(t, d, T):
    im = ROOF.copy(); c = Cv()
    lj = min(1, popk(T, w(134) - 0.1)); rf = min(1, popk(T, w(138) - 0.1))
    if lj:
        for i, x in enumerate((220, 860)): c.rect(x - 90 * lj, 700 - 120 * lj, x + 90 * lj, 700 + 120 * lj, (230, 200, 60), 30 * lj); c.line([(x, 590), (x, 810)], (180, 150, 40), 6)
    if rf: raft(c, 540, 1250, 1.3 * rf, (230, 196, 60))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    if T > w(139) - 0.1:
        dd = ImageDraw.Draw(o); dd.line([(124, 1380), (956, 1380)], fill=WHITE, width=6); dd.line([(124, 1360), (124, 1400)], fill=WHITE, width=6); dd.line([(956, 1360), (956, 1400)], fill=WHITE, width=6)
        dd.rounded_rectangle([390, 1410, 690, 1480], radius=24, fill=NAVY + (240,)); dd.text((540, 1445), "14 FEET", font=F(48, True), fill=YEL, anchor="mm")
    lbl(o, T, [(w(132), "LIFE JACKETS...", "JACKETS..."), (w(137), "AND A RAFT", "RAFT")], 80)
    return wrapup(o, t, T, LUT_NIGHT, -1)
def s_steam(t, d, T):
    im = vgrad((60, 60, 70), (30, 30, 38)); c = Cv()
    for y in (700, 1000): c.rect(0, y - 40, W, y + 40, (150, 110, 80), 40)
    raft(c, 540, 1350, 1.2, (230, 196, 60)); im.alpha_composite(c.out())
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for i in range(16): q = (T * 0.8 + i / 16) % 1; x = 100 + (i * 71) % 900; dl.ellipse([x - 40 - 60 * q, 1000 - 400 * q - 40, x + 40 + 60 * q, 1000 - 400 * q + 40], fill=(240, 240, 250, int(160 * (1 - q))))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
    o = zoom(im, 1.0); lbl(o, T, [(w(142), "SEALED ON HOT", "SEALED"), (w(147), "STEAM PIPES", "STEAM")], 80)
    return wrapup(o, t, T, LUT_DAY, 1)
def s_check(t, d, T):
    im = CORR.copy(); dark = Image.new("RGBA", (W, H), (6, 10, 30, 170)); im.alpha_composite(dark); c = Cv()
    x = lerp(1000, 760, clamp(t / 1.5)); g = guard(x, 1820, 1.35, look=(-1, 0.3), handR=(120, 120), handshapeR="grip")
    if t < 1.5: walk_pose(g, walk_phase(1000 - x, 1.35))
    g.blink = blink(T); g.draw(c); im.alpha_composite(c.out()); torch_beam(im, g.hand_pos[0], g.hand_pos[1], math.pi + 0.3, 900, 100)
    corr_bars(im)
    o = zoom(im, 1.0); lbl(o, T, [(w(150), "BUT EVERY TIME...", "EVERY"), (w(158), "GUARDS CHECKED BEDS", "GUARDS")], 70)
    return wrapup(o, t, T, LUT_NIGHT, -1)
def s_makeheads(t, d, T):
    im = vgrad((60, 70, 110), (30, 34, 60)); c = Cv()
    items = [(w(168), lambda: soap(c, 230, 800, 1.2)), (w(169), lambda: tp(c, 850, 800, 1.1)), (w(172), lambda: paste(c, 540, 1050, 1.2))]
    for t0, fn in items:
        if T > t0 - 0.1: fn()
    if T > w(173) - 0.1:   # painted head forms
        q = ease(clamp((T - (w(173) - 0.1)) / 0.6)); fake_head(c, 540, 1450, 2.2 * q, True)
        c.line([(760, 1300), (900, 1120)], (150, 110, 70), 14); c.circ(760, 1300, 16, (220, 170, 130))   # brush
    im.alpha_composite(c.out())
    o = zoom(im, 1.0); lbl(o, T, [(w(164), "SO THEY MADE HEADS", "HEADS"), (w(168), "SOAP", "SOAP"), (w(169), "TOILET PAPER", "PAPER"), (w(172), "TOOTHPASTE", "TOOTHPASTE"), (w(173), "PAINTED LIKE SKIN", "SKIN")], 80)
    return wrapup(o, t, T, LUT_NIGHT, 1)
def s_barber(t, d, T):
    im = vgrad((220, 220, 226), (180, 180, 190)); c = Cv(); c.rect(0, 1500, W, H, (60, 60, 66))
    for x in range(0, W, 120): c.rect(x, 1500, x + 60, 1560, (230, 230, 236))   # checker floor edge
    c.rect(780, 500, 860, 900, (230, 60, 60), 20)
    for i in range(5): c.line([(780, 540 + i * 80 + (T * 80) % 80), (860, 500 + i * 80 + (T * 80) % 80)], WHITE, 14)   # barber pole
    r = inmate(420, 1820, 1.3, face=1, look=(1, 0.6), mouth="smirk", handR=(140, 40), handshapeR="grip"); r.blink = blink(T); r.draw(c)
    hx, hy = r.hand_pos
    for i in range(12): c.line([(hx + 20 + i * 6, hy - 10), (hx + 30 + i * 6, hy - 50 - (i % 3) * 10)], (80, 52, 30), 4)
    fake_head(c, 760, 1300, 1.2, True)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0); lbl(o, T, [(w(176), "REAL HAIR", "HAIR"), (w(179), "FROM THE BARBERSHOP", "BARBERSHOP")], 72)
    return wrapup(o, t, T, LUT_DAY, -1)
def s_date(t, d, T):
    im = vgrad((8, 10, 30), (24, 20, 50)); c = Cv(); c.circ(780, 500, 120, (240, 236, 220)); waves(c, T, 1650, (20, 40, 80), rows=3); island(c, 540, 1660, 1.1); im.alpha_composite(c.out())
    o = zoom(im, 1.0 + 0.05 * t); dd = ImageDraw.Draw(o); k = min(1, popk(T, w(187) - 0.1))
    if k:
        dd.rounded_rectangle([540 - 280 * k, 1000 - 280 * k, 540 + 280 * k, 1000 + 280 * k], radius=40, fill=(250, 250, 252)); dd.rectangle([540 - 280 * k, 1000 - 280 * k, 540 + 280 * k, 1000 - 140 * k], fill=RED)
        dd.text((540, 1000 - 210 * k), "JUNE", font=F(int(80 * k) + 2, True), fill=WHITE, anchor="mm"); dd.text((540, 1060), "11", font=F(int(220 * k) + 2, True), fill=INK, anchor="mm")
    lbl(o, T, [(w(183), "THE NIGHT OF...", "NIGHT"), (w(190), "JUNE 11, 1962", "1962")], 80)
    return wrapup(o, t, T, LUT_NIGHT, 1)
def s_crawl(t, d, T):
    im = vgrad((40, 40, 50), (20, 20, 28)); c = Cv()
    c.rect(0, 860, W, 1300, (70, 70, 80)); c.rect(0, 900, W, 1260, (30, 30, 38))
    x = lerp(-100, 700, clamp(t / d))
    r = Rig(x=x, fy=1260, s=0.75, face=1, col=INMATE, look=(1, 0), mouth="flat", handR=(160, 300), handL=(120, 260)); r.lean = 1.6; r.squash = 0.55; r.blink = 0; r.draw(c)
    im.alpha_composite(c.out()); torch_beam(im, x + 120, 1080, 0, 500, 60)
    o = zoom(im, 1.0); lbl(o, T, [(w(193), "THROUGH THE VENTS", "VENTS")], 76)
    return wrapup(o, t, T, LUT_NIGHT, -1)
def s_climb(t, d, T):
    im = vgrad((24, 24, 34), (40, 40, 52)); c = Cv(); c.rect(480, 0, 560, H, (130, 110, 90), 10); c.rect(600, 0, 660, H, (120, 100, 80), 10)
    for y in range(100, H, 220): c.rect(470, y, 670, y + 24, (100, 84, 70), 6)
    yb = lerp(2100, 1300, clamp(t / d))
    r = Rig(x=560, fy=yb, s=1.1, face=1, col=INMATE, look=(0, -1), mouth="smirk", handR=(-20, 560), handL=(20, 520), footR=(40, 120), footL=(-40, 40), kneeR=0.5, kneeL=-0.3); r.blink = 0; r.draw(c)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0); lbl(o, T, [(w(198), "UP THE PIPES", "PIPES"), (w(201), "TO THE ROOF", "ROOF")], 80)
    return wrapup(o, t, T, LUT_NIGHT, 1)
def s_shore(t, d, T):
    im = NSEA.copy(); c = Cv(); waves(c, T, 1350, (20, 40, 80), rows=3); c.rect(0, 1500, W, H, (60, 56, 50)); im.alpha_composite(c.out()); c = Cv()
    for i, x in enumerate((250, 480, 710)):
        xx = x + 60 * clamp(t / d); r = inmate(xx, 1820, 1.0, look=(1, 0), mouth="flat", handR=(60, 120), handL=(-40, 200)); r.lean = 0.25; walk_pose(r, walk_phase(xx, 1.0) + i); r.blink = 0; r.draw(c)
    im.alpha_composite(c.out())
    sx = 540 + 600 * math.sin(T * 1.4); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).polygon([(900, 0), (960, 0), (sx + 200, H), (sx - 200, H)], fill=(255, 250, 220, 50)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30)))
    o = zoom(im, 1.0); lbl(o, T, [(w(204), "DOWN TO THE SHORE", "SHORE")], 76)
    return wrapup(o, t, T, LUT_NIGHT, -1)
def s_paddle(t, d, T):
    im = NSEA.copy(); c = Cv(); waves(c, T, 1200, (20, 40, 80), rows=7); im.alpha_composite(c.out()); c = Cv()
    x = lerp(300, 760, clamp(t / d)); y = 1300 + 10 * math.sin(T * 3)
    raft(c, x, y, 0.9, (200, 170, 50))
    for i, dx in enumerate((-180, 0, 180)):
        r = Rig(x=x + dx, fy=y - 20, s=0.6, face=1, col=INMATE, look=(1, 0), mouth="flat", handR=(80, 120), sit=True); r.blink = 0; r.draw(c)
        paddle(c, r.hand_pos[0], r.hand_pos[1] + 30, 0.6, 1.2 + 0.4 * math.sin(T * 4 + i))
    im.alpha_composite(c.out())
    island_c = Cv(); island(island_c, 160, 1150, 0.5); im.alpha_composite(island_c.out())
    o = zoom(im, 1.0); lbl(o, T, [(w(209), "INTO THE DARK", "DARK")], 86)
    return wrapup(o, t, T, LUT_NIGHT, 1)
def s_westfail(t, d, T):
    im = CELL.copy(); dark = Image.new("RGBA", (W, H), (6, 10, 30, 150)); im.alpha_composite(dark); c = Cv()
    sink(c, 300, 1000, 1.2); vent(c, 300, 1250, 1.3, holes=0.6)
    stuck = T < w(224) - 0.1
    r = inmate(640, 1820, 1.35, face=-1, col=((140, 120, 170), (110, 94, 140)), look=(-1, 0.5) if stuck else (0, 0.6), mouth="open" if stuck else "frown", brow=0.9,
               handR=(200 + 20 * math.sin(T * 12), 60), handL=(170, 90) if stuck else (-30, 236), handshapeR="open", handshapeL="open")
    r.blink = 0; r.draw(c)
    for k_ in range(3): q = (T * 1.5 + k_ / 3) % 1; c.ell(720 + k_ * 26, 860 + q * 120, 738 + k_ * 26, 890 + q * 120, (150, 210, 255))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0, shake=5 if stuck else 0, T=T)
    lbl(o, T, [(w(214), "BUT ALLEN WEST...", "WEST..."), (w(217), "HIS VENT WOULDN'T OPEN", "WOULDN'T")], 64)
    if not stuck: stamp(o, "LEFT BEHIND", T - (w(224) - 0.1), 540, 600, RED, 100, -6)
    return wrapup(o, t, T, LUT_NIGHT, -1)
def s_morning(t, d, T):
    im = CELL.copy(); c = Cv(); bed(c, 520, 1450, 1.35, head=T < w(240), eyes=True)
    found = T > w(240) - 0.1
    g = guard(880, 1820, 1.3, look=(-1, 0.5), mouth="open" if found else "flat", brow=0.9 if found else 0, handR=(150, 70), handshapeR="open"); g.blink = 0 if found else blink(T); g.draw(c)
    if found:   # head rolls onto the floor
        q = ease(clamp((T - (w(240) - 0.1)) / 0.7)); fake_head(c, lerp(250, 420, q), lerp(1310, 1700, q) - 140 * math.sin(math.pi * q), 1.0, True)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0, shake=6 if found and T < w(240) + 0.6 else 0, T=T)
    lbl(o, T, [(w(228), "THE NEXT MORNING", "MORNING"), (w(232), "A GUARD WENT TO WAKE HIM", "WAKE"), (w(239), "A FAKE HEAD!", "FAKE")], 66)
    return wrapup(o, t, T, LUT_DAY, 1)
def s_washed(t, d, T):
    im = DSEA.copy(); c = Cv(); waves(c, T, 1150, (60, 120, 180), rows=3); c.rect(0, 1400, W, H, (226, 206, 160)); im.alpha_composite(c.out()); c = Cv()
    k = min(1, popk(T, w(247) - 0.1)); k2 = min(1, popk(T, w(250) - 0.1))
    if k: paddle(c, 380, 1600, 1.3 * k, -0.3)
    if k2: c.rect(640, 1500, 900, 1760, (230, 200, 60), 40); c.line([(770, 1510), (770, 1750)], (180, 150, 40), 8)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0); lbl(o, T, [(w(246), "A PADDLE...", "PADDLE..."), (w(249), "AND A LIFE JACKET", "JACKET"), (w(252), "WASHED UP", "WASHED")], 76)
    return wrapup(o, t, T, LUT_DAY, -1)
def s_wanted(t, d, T):
    im = vgrad((120, 100, 80), (80, 64, 50)); c = Cv()
    for i, (nm, x) in enumerate((("MORRIS", 200), ("J. ANGLIN", 540), ("C. ANGLIN", 880))):
        k = min(1, popk(T, w(258) + i * 0.2))
        if k: poster(c, x, 1050, 1.0 * k + 0.0001, nm)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0 + 0.03 * t); lbl(o, T, [(w(258), "BUT THE THREE MEN?", "THREE"), (w(264), "NEVER FOUND", "NEVER")], 74)
    return wrapup(o, t, T, LUT_DAY, 1)
def s_open(t, d, T):
    im = vgrad((70, 56, 40), (40, 30, 24)); c = Cv(); c.rect(170, 520, 910, 1600, (226, 196, 140), 16); c.rect(210, 560, 870, 1560, (246, 240, 226), 8)
    c.text(540, 660, "U.S. MARSHALS", 54, (40, 40, 60), heavy=True); c.text(540, 740, "CASE: ALCATRAZ 1962", 38, INK, heavy=True)
    for i in range(10): c.rect(260, 840 + i * 60, 820 - (i % 3) * 100, 862 + i * 60, (170, 170, 180))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0 + 0.04 * t); stamp(o, "STILL OPEN", T - (w(270) - 0.1), 540, 1300, RED, 110, -8)
    lbl(o, T, [(w(266), "THE CASE TODAY?", "CASE")], 76)
    return wrapup(o, t, T, LUT_DAY, -1)
def s_two(t, d, T):
    im = vgrad((10, 20, 50), (30, 40, 80)); c = Cv()
    # left: drowned (waves). right: got away (sunny road)
    lw = Cv(); waves(lw, T, 1100, (30, 70, 130), rows=8); im.alpha_composite(lw.out().crop((0, 0, 540, H)), (0, 0))
    right = vgrad((150, 200, 240), (230, 220, 180), 540, H); cr = Cv(540, H); cr.rect(0, 1400, 540, H, (90, 92, 100)); cr.rect(0, 1500, 540, 1520, (230, 230, 200))
    C.car(cr, 270 + 30 * math.sin(T * 2), 1460, 0.8, (60, 90, 170)); right.alpha_composite(cr.out()); im.alpha_composite(right, (540, 0))
    o = zoom(im, 1.0); dd = ImageDraw.Draw(o); dd.rectangle([530, 0, 550, H], fill=WHITE)
    dd.rounded_rectangle([90, 700, 450, 800], radius=30, fill=NAVY + (240,)); dd.text((270, 750), "DROWNED?", font=F(54, True), fill=WHITE, anchor="mm")
    dd.rounded_rectangle([630, 700, 990, 800], radius=30, fill=NAVY + (240,)); dd.text((810, 750), "GOT AWAY?", font=F(54, True), fill=YEL, anchor="mm")
    lbl(o, T, [(w(272), "NOBODY KNOWS", "NOBODY")], 84)
    return wrapup(o, t, T, LUT_DAY, 1)

SH = [(0, s_hook), (w(9) - .1, s_spoonclose), (w(11) - .1, s_ingredients), (w(20) - .1, s_island), (w(28) - .1, s_water), (w(35) - .1, s_failed),
      (w(47) - .1, s_arrive), (w(51) - .1, s_file), (w(60) - .1, s_block), (w(74) - .1, s_west), (w(79) - .1, s_night), (w(85) - .1, s_tools),
      (w(103) - .1, s_vent), (w(112) - .1, s_cardboard), (w(119) - .1, s_offisland), (w(127) - .1, s_coats), (w(132) - .1, s_raft), (w(142) - .1, s_steam),
      (w(150) - .1, s_check), (w(164) - .1, s_makeheads), (w(176) - .1, s_barber), (w(183) - .1, s_date), (w(193) - .1, s_crawl), (w(198) - .1, s_climb),
      (w(204) - .1, s_shore), (w(209) - .1, s_paddle), (w(214) - .1, s_westfail), (w(228) - .1, s_morning), (w(246) - .1, s_washed), (w(258) - .1, s_wanted),
      (w(266) - .1, s_open), (w(272) - .1, s_two), (w(281) - .05, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/c2_{T:05.2f}.png")
        sys.exit()
    if mode == "sheet":
        ts = []
        for i, (a, fn) in enumerate(SH):
            b = SH[i + 1][0] if i + 1 < len(SH) else END
            ts += [a + 0.4, b - 0.15] if b - a > 2.2 else [a + (b - a) * 0.65]
        cols = 10; rows = math.ceil(len(ts) / cols); tw, th = 192, 341
        sheet = Image.new("RGB", (cols * tw, rows * (th + 26)), (255, 255, 255)); ds = ImageDraw.Draw(sheet)
        for j, T in enumerate(ts):
            im = frame(T).resize((tw, th)); x, y = (j % cols) * tw, (j // cols) * (th + 26); sheet.paste(im, (x, y)); ds.text((x + tw / 2, y + th + 13), f"{T:.2f}s", font=F(18, True), fill=(20, 20, 30), anchor="mm")
        sheet.save(f"{JOB}/review.png"); print(len(ts), "stills"); sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.2)
    for i in [16, 18, 22, 25, 33, 55, 68, 70, 72, 88, 91, 100, 109, 117, 130, 134, 138, 147, 158, 168, 169, 172, 173, 179, 190, 201, 217, 232, 249, 252, 264]: place(fx, w(i), pop(), 0.24)
    for i in [19, 58, 139, 174, 265]: place(fx, w(i), ding(1320, 1.0, 0.45), 0.55)
    for i in [43, 44, 46, 118, 225, 240, 270]: place(fx, w(i), thud(), 0.5)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{JOB}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
