"""WatchLumo Crime #1: the Antwerp diamond heist (loop). Usage: python3 c1.py still T.. | sheet | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import thud
import iron3 as I
OUT = "/home/claude/v3/c1"
WD = json.load(open("/home/claude/c1/words.json"))
def w(i): return WD[i][1]
END = 93.41
blink = M.blink; stamp = M.stamp; vgrad = I.vgrad
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0
YEL = (250, 204, 40)
LEO = ((74, 76, 92), (56, 58, 72))          # Notarbartolo's grey suit
GUARD = ((90, 96, 110), (70, 76, 90))
TRENCH = ((176, 146, 100), (146, 118, 80))
CREW_COLS = [((60, 140, 90), (44, 110, 70)), ((60, 60, 70), (44, 44, 54)), ((150, 90, 40), (120, 70, 30)), ((200, 60, 60), (160, 44, 44))]

# ================= props =================
def diamond(c, x, y, r, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    def P(u, v): return (x + (u * ca - v * sa) * r, y + (u * sa + v * ca) * r)
    top = [P(-1, -0.3), P(-0.55, -0.75), P(0.55, -0.75), P(1, -0.3)]; tip = P(0, 1)
    c.poly(top + [tip], (150, 220, 255))
    c.poly([P(-0.55, -0.75), P(0.55, -0.75), P(0.3, -0.3), P(-0.3, -0.3)], (225, 248, 255))
    c.poly([P(-1, -0.3), P(-0.3, -0.3), tip], (110, 190, 245)); c.poly([P(0.3, -0.3), P(1, -0.3), tip], (190, 235, 255))
    c.poly([P(-0.3, -0.3), P(0.3, -0.3), tip], (240, 252, 255))
def sparkle(c, x, y, r, col=(255, 255, 255)):
    c.poly([(x, y - r), (x + r * 0.22, y - r * 0.22), (x + r, y), (x + r * 0.22, y + r * 0.22), (x, y + r), (x - r * 0.22, y + r * 0.22), (x - r, y), (x - r * 0.22, y - r * 0.22)], col)
def sandwich(x, y, s, bites=2, rot=0.0):
    """half-eaten salami sub on its own layer (bites erase pixels)"""
    c = Cv()
    c.rect(x - 300 * s, y + 10 * s, x + 300 * s, y + 80 * s, (214, 156, 86), 36 * s)        # bottom bun
    c.d.chord([(x - 310 * s) * K, (y - 150 * s) * K, (x + 310 * s) * K, (y + 50 * s) * K], 180, 360, fill=(222, 164, 90))
    c.d.chord([(x - 290 * s) * K, (y - 138 * s) * K, (x + 290 * s) * K, (y + 20 * s) * K], 200, 340, fill=(236, 186, 110))
    for dx in (-160, -60, 40, 140): c.ell(x + dx * s - 12 * s, y - 110 * s, x + dx * s + 12 * s, y - 100 * s, (255, 240, 210))
    for i in range(7): c.circ(x - 250 * s + i * 82 * s, y + 2 * s, 46 * s, (200, 60, 60))   # salami
    for i in range(7): c.circ(x - 250 * s + i * 82 * s, y + 2 * s, 30 * s, (220, 90, 86))
    pts = [(x - 300 * s + i * 30 * s, y - 34 * s + (14 if i % 2 else -6) * s) for i in range(21)]
    c.line(pts, (90, 190, 80), 22 * s)                                                     # lettuce
    c.rect(x - 290 * s, y - 40 * s, x + 290 * s, y - 20 * s, (250, 210, 90), 8 * s)          # cheese
    for i in range(bites):
        bx = x + 300 * s - (i % 2) * 40 * s; by = y - 110 * s + i * 70 * s
        c.d.ellipse([(bx - 72 * s) * K, (by - 72 * s) * K, (bx + 72 * s) * K, (by + 72 * s) * K], fill=(0, 0, 0, 0))
    o = c.out()
    return o.rotate(rot, center=(x, y), resample=Image.BICUBIC) if rot else o
def vault_door(c, x, y, r, spin=0.0, open_k=0.0):
    c.circ(x, y, r * 1.12, (60, 64, 76)); c.circ(x, y, r, (150, 156, 172)); c.circ(x, y, r * 0.86, (122, 128, 144))
    for k in range(12):
        a = k * math.pi / 6; c.circ(x + math.cos(a) * r * 0.93, y + math.sin(a) * r * 0.93, r * 0.05, (90, 94, 108))
    for k in range(3):
        a = k * 2 * math.pi / 3 + spin; c.line([(x, y), (x + math.cos(a) * r * 0.62, y + math.sin(a) * r * 0.62)], (225, 228, 236), r * 0.08)
    c.circ(x, y, r * 0.18, (225, 228, 236)); c.circ(x, y, r * 0.09, (150, 156, 172))
def heat_sensor(c, x, y, s, on=True):
    c.rect(x - 60 * s, y - 40 * s, x + 60 * s, y + 40 * s, (235, 236, 240), 12 * s); c.circ(x, y, 22 * s, (40, 40, 50))
    c.circ(x + 40 * s, y - 24 * s, 8 * s, (255, 60, 60) if on else (90, 90, 96))
def radar(c, x, y, s, T):
    c.line([(x, y + 60 * s), (x, y)], (120, 124, 140), 16 * s); c.d.chord([(x - 70 * s) * K, (y - 70 * s) * K, (x + 70 * s) * K, (y + 40 * s) * K], 160, 380, fill=(235, 236, 240))
    for i in range(3):
        q = (T * 1.2 + i / 3) % 1; rr = 40 * s + q * 140 * s
        c.arc([x - rr, y - 40 * s - rr, x + rr, y - 40 * s + rr], 220, 320, (120, 220, 255, int(255 * (1 - q))), 7 * s)
def magnet(c, x, y, s, T):
    c.arc([x - 70 * s, y - 70 * s, x + 70 * s, y + 70 * s], 180, 360, (220, 60, 60), 44 * s)
    c.rect(x - 92 * s, y - 2 * s, x - 48 * s, y + 70 * s, (220, 60, 60)); c.rect(x + 48 * s, y - 2 * s, x + 92 * s, y + 70 * s, (220, 60, 60))
    c.rect(x - 92 * s, y + 50 * s, x - 48 * s, y + 80 * s, (230, 232, 240)); c.rect(x + 48 * s, y + 50 * s, x + 92 * s, y + 80 * s, (230, 232, 240))
    for i in range(3):
        rr = 50 * s + i * 34 * s + 8 * s * math.sin(T * 4 + i)
        c.arc([x - rr, y + 80 * s - rr * 0.6, x + rr, y + 80 * s + rr * 0.6], 20, 160, (255, 220, 120, 200), 5 * s)
def dial(c, x, y, r, rot):
    c.circ(x, y, r, (60, 62, 74)); c.circ(x, y, r * 0.86, (200, 204, 214))
    for k in range(20):
        a = k * math.pi / 10 + rot; c.line([(x + math.cos(a) * r * 0.66, y + math.sin(a) * r * 0.66), (x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8)], (60, 62, 74), r * 0.05)
    c.circ(x, y, r * 0.3, (60, 62, 74)); c.poly([(x - r * 0.06, y - r * 1.08), (x + r * 0.06, y - r * 1.08), (x, y - r * 0.92)], RED)
def bag(c, x, y, s, col=(78, 80, 92)):
    c.ell(x - 110 * s, y - 100 * s, x + 110 * s, y + 90 * s, col); c.poly([(x - 30 * s, y - 90 * s), (x + 30 * s, y - 90 * s), (x + 50 * s, y - 150 * s), (x - 50 * s, y - 150 * s)], col)
    c.line([(x - 40 * s, y - 120 * s), (x + 40 * s, y - 130 * s)], (200, 180, 60), 8 * s)
def cuffs(c, x, y, s):
    for dx in (-60, 60): c.arc([x + dx * s - 46 * s, y - 46 * s, x + dx * s + 46 * s, y + 46 * s], 0, 360, (210, 214, 226), 14 * s)
    c.line([(x - 14 * s, y), (x + 14 * s, y)], (210, 214, 226), 10 * s)
def notes(c, x, y, s):
    c.rect(x - 90 * s, y - 40 * s, x + 90 * s, y + 40 * s, (110, 170, 100), 8 * s); c.rect(x - 20 * s, y - 40 * s, x + 20 * s, y + 40 * s, (240, 230, 200))
def goldbar(c, x, y, s):
    c.poly([(x - 90 * s, y + 30 * s), (x + 90 * s, y + 30 * s), (x + 60 * s, y - 30 * s), (x - 60 * s, y - 30 * s)], (240, 190, 60))
    c.poly([(x - 60 * s, y - 30 * s), (x + 60 * s, y - 30 * s), (x + 50 * s, y - 20 * s), (x - 50 * s, y - 20 * s)], (255, 225, 120))

def leo(x, fy, s, **kw):
    r = Rig(x=x, fy=fy, s=s, face=1, outfit="suit", col=LEO, look=(1, 0), mouth="smile"); r.__dict__.update(kw); return r
def sirens(im, T, a=70):
    q = 0.5 + 0.5 * math.sin(T * 7)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([-500, -400, 600, 900], fill=(230, 40, 50, int(a * q))); d.ellipse([480, -400, 1580, 900], fill=(40, 90, 240, int(a * (1 - q))))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(120)))

# ================= backdrops =================
def build_city():
    im = vgrad((8, 10, 26), (34, 30, 64)); c = Cv(); rr = np.random.default_rng(4); x = -20
    while x < W:
        bw = rr.uniform(110, 200); bh = rr.uniform(300, 700)
        c.rect(x, 1500 - bh, x + bw, 1700, (18, 20, 36))
        for wy in np.arange(1500 - bh + 30, 1460, 56):
            for wx in np.arange(x + 22, x + bw - 30, 46):
                if rr.random() < 0.4: c.rect(wx, wy, wx + 20, wy + 28, (250, 210, 120))
        x += bw + 10
    c.poly([(470, 1500), (540, 640), (610, 1500)], (24, 26, 44)); c.rect(500, 1100, 580, 1500, (24, 26, 44)); c.circ(540, 1180, 26, (250, 210, 120))   # cathedral spire
    c.rect(0, 1700, W, H, (14, 14, 22))
    im.alpha_composite(c.out()); return im
CITY = build_city()
def build_tower():
    """street facade on top, then two basement floors, vault at the bottom (W x 3600)"""
    HH = 3600; im = vgrad((12, 14, 32), (30, 30, 58), W, HH); c = Cv(W, HH)
    c.rect(120, 300, 960, 1500, (52, 56, 80));
    for row in range(8):
        for col_ in range(5): c.rect(170 + col_ * 158, 360 + row * 130, 270 + col_ * 158, 450 + row * 130, (250, 214, 130) if (row + col_) % 3 else (40, 44, 66), 6)
    c.rect(420, 1330, 660, 1500, (30, 32, 48), 8); c.rect(250, 1235, 830, 1310, (20, 22, 36), 12); c.text(540, 1272, "DIAMOND CENTRE", 46, WHITE, heavy=True)
    c.rect(0, 1500, W, 1540, (90, 92, 104)); c.rect(0, 1540, W, HH, (36, 34, 40))       # street + soil
    for fl, y0 in ((-1, 1700), (-2, 2380)):
        c.rect(80, y0, 1000, y0 + 560, (64, 66, 80), 20); c.rect(100, y0 + 20, 980, y0 + 540, (96, 98, 114), 14)
        c.text(160, y0 + 70, f"FLOOR {fl}", 44, (210, 214, 230), anchor="lm", heavy=True)
    vault_door(c, 540, 2690, 220)
    im.alpha_composite(c.out()); return im
TOWER = build_tower()
def build_corridor(col=(40, 44, 62)):
    im = vgrad((20, 22, 34), (10, 10, 18)); c = Cv()
    c.poly([(0, 0), (W, 0), (760, 700), (320, 700)], (30, 32, 46)); c.poly([(0, H), (W, H), (760, 1150), (320, 1150)], (46, 48, 60))
    c.poly([(0, 0), (320, 700), (320, 1150), (0, H)], col); c.poly([(W, 0), (760, 700), (760, 1150), (W, H)], shade(col, 0.8))
    c.rect(320, 700, 760, 1150, (16, 16, 26))
    im.alpha_composite(c.out()); return im
CORR = build_corridor()
def build_boxes():
    im = vgrad((70, 74, 88), (44, 46, 58)); c = Cv()
    for row in range(9):
        for col_ in range(6): c.rect(60 + col_ * 162, 380 + row * 150, 206 + col_ * 162, 514 + row * 150, (170, 174, 188), 8); c.circ(186 + col_ * 162, 447 + row * 150, 10, (90, 94, 108))
    im.alpha_composite(c.out()); return im
BOXES = build_boxes()
def build_road():
    im = vgrad((6, 8, 22), (24, 26, 50)); c = Cv(); rr = np.random.default_rng(3)
    for i in range(20):
        x = rr.uniform(-100, W + 100); hh = rr.uniform(300, 600); c.poly([(x - 90, 1300), (x, 1300 - hh), (x + 90, 1300)], (12, 30, 24))
    c.rect(0, 1300, W, 1700, (40, 42, 52)); c.rect(0, 1700, W, H, (14, 26, 20))
    im.alpha_composite(c.out()); return im
ROAD = build_road()
def build_woods(day=False):
    im = vgrad((150, 190, 220), (230, 210, 170)) if day else vgrad((8, 12, 26), (20, 30, 40)); c = Cv(); rr = np.random.default_rng(9)
    for i in range(16):
        x = rr.uniform(-60, W + 60); y = rr.uniform(700, 1100); hh = rr.uniform(500, 800)
        c.rect(x - 14, y, x + 14, y + 500, (60, 44, 36) if day else (24, 20, 20)); c.poly([(x - 140, y + 260), (x, y - hh * 0.6), (x + 140, y + 260)], (60, 120, 70) if day else (14, 34, 26))
    c.rect(0, 1450, W, H, (90, 130, 60) if day else (16, 32, 22))
    c.rect(0, 1380, W, 1450, (70, 72, 84) if day else (30, 32, 40))   # motorway edge
    im.alpha_composite(c.out()); return im
WOODS_N = build_woods(False); WOODS_D = build_woods(True)
def build_lobby():
    im = vgrad((214, 206, 192), (180, 170, 156)); c = Cv()
    c.rect(0, 1500, W, H, (120, 110, 100)); c.rect(620, 1080, 1080, 1520, (90, 70, 56), 10); c.rect(600, 1060, 1080, 1100, (60, 46, 38))   # desk
    c.rect(80, 300, 520, 900, (150, 190, 230), 10); c.rect(96, 316, 504, 884, (190, 220, 245), 6)
    c.text(850, 1300, "DIAMOND CENTRE", 34, (230, 210, 180), heavy=True)
    im.alpha_composite(c.out()); return im
LOBBY = build_lobby()
def build_cell():
    im = vgrad((70, 72, 84), (40, 42, 52)); c = Cv(); c.rect(0, 1600, W, H, (60, 60, 66)); c.rect(700, 600, 900, 760, (120, 160, 200), 6)
    im.alpha_composite(c.out()); return im
CELL = build_cell()
def bars(im):
    c = Cv()
    for x in [x_ for x_ in range(60, W, 120) if x_ != 540]: c.rect(x, 0, x + 24, H, (40, 42, 50)); c.rect(x + 4, 0, x + 10, H, (90, 94, 108))
    c.rect(0, 420, W, 450, (40, 42, 50)); im.alpha_composite(c.out())

# ================= hook / loop =================
RD = np.random.default_rng(11); DIA = [(RD.uniform(-80, W + 80), RD.uniform(0, 1), RD.uniform(26, 70), RD.uniform(260, 520), RD.uniform(0, 6)) for _ in range(34)]
def rain_diamonds(c, T, ytop=-200, yspan=2300):
    for x, ph, r, sp, r0 in DIA:
        y = ytop + ((ph * yspan + T * sp) % yspan); diamond(c, x + 30 * math.sin(T + r0), y, r, r0 + T * 1.5)
LOOPL = END - (w(299) - 0.05)
def hook_scene(Tm, label, label_t, sub=None, sub_t=-1):
    lp = math.sin(math.pi * Tm / END)
    im = vgrad((10, 12, 30), (40, 20, 50)); sirens(im, Tm, 90)
    c = Cv(); vault_door(c, 540, 1960, 430, Tm * 0.6); im.alpha_composite(c.out()); glow(im, 540, 1900, 900, (255, 220, 140), 140)
    streak = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(streak); c = Cv()
    for j, (x, ph, r, sp, r0) in enumerate(DIA):
        q = (ph + Tm * sp / 900) % 1; ang = -math.pi / 2 + (x / W - 0.5) * 2.4
        dist = 200 + q * 1900; px = 540 + math.cos(ang) * dist; py = 1900 + math.sin(ang) * dist
        tl = 160 + 120 * q; ds.line([(px, py), (px - math.cos(ang) * tl, py - math.sin(ang) * tl)], fill=(200, 235, 255, 70), width=max(3, int(r * 0.22)))
        if j % 4 == 0: goldbar(c, px, py, 0.5 + 0.3 * q)
        else: diamond(c, px, py, r * (0.6 + 0.6 * q), r0 + Tm * 3)
    im.alpha_composite(streak.filter(ImageFilter.GaussianBlur(4))); im.alpha_composite(c.out())
    glow(im, 540, 1080, 700, (255, 220, 150), 90)
    s = 1.55 + 0.05 * lp; sw = sandwich(520, 1120, s, bites=3, rot=6 * math.sin(Tm * 1.3))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh.putalpha(sw.split()[3].point(lambda v: v // 3)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)), (14, 40))
    im.alpha_composite(sw)
    c = Cv()
    for i, (dx, dy) in enumerate(((-360, -300), (380, -260), (-300, 300), (330, 330))): sparkle(c, 540 + dx, 1120 + dy, 34 + 14 * math.sin(Tm * 5 + i), (255, 255, 255))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0 + 0.03 * lp)
    kinetic(o, label, label_t, 230, 60, red=("SANDWICH",))
    if sub: kinetic(o, sub, sub_t, 1560, 58, red=("$100,000,000",))
    return finish(o, Tm, lut=LUT_NIGHT, bloom=0.45, vig=0.8)
def s_hook(t, d, T):
    return hook_scene(T % END, "A SANDWICH CAUGHT THEM", T + LOOPL, "THE $100,000,000 HEIST", T + LOOPL)
def s_loop(t, d, T):
    return hook_scene(T % END, "A SANDWICH CAUGHT THEM", T - (w(299) - 0.05), "THE $100,000,000 HEIST", T - (w(299) - 0.05))

# ================= scenes =================
def s_city(t, d, T):
    im = CITY.copy(); c = Cv()
    for i in range(6): sparkle(c, 200 + i * 140, 520 + 60 * math.sin(T * 2 + i), 18 + 10 * math.sin(T * 4 + i * 2), (200, 235, 255))
    k = popk(T, w(16) - 0.1)
    if k: diamond(c, 540, 860, 150 * min(1, k), T * 0.8)
    im.alpha_composite(c.out()); sirens(im, T, 30)
    o = zoom(im, 1.0 + 0.02 * t)
    if T < w(16): kinetic(o, "FEBRUARY 2003", T - (w(12) - 0.1), 230, 84, red=("2003",))
    elif T < w(18): kinetic(o, "ANTWERP, BELGIUM", T - (w(16) - 0.1), 230, 78, red=("ANTWERP,",))
    else: kinetic(o, "THE DIAMOND CAPITAL", T - w(18), 230, 74, red=("DIAMOND",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.8)
def s_down(t, d, T):
    k = ease(clamp((T - w(24)) / (w(29) - w(24) + 0.3)))
    oy = int(lerp(0, 3600 - H, k)); im = TOWER.crop((0, oy, W, oy + H))
    o = zoom(im, 1.0)
    if T < w(29): kinetic(o, "2 FLOORS UNDERGROUND", T - (w(24) - 0.1), 230, 66, red=("UNDERGROUND",))
    elif T < w(32): kinetic(o, "THE VAULT", T - w(29), 230, 86, red=("VAULT",))
    else: kinetic(o, "\"IMPOSSIBLE TO ROB\"", T - w(32), 230, 72, red=("IMPOSSIBLE",))
    if T > w(36): stamp(o, "UNROBBABLE", T - w(36), 540, 1560, RED, 92, -6)
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.3, vig=0.8)
def s_layers(t, d, T):
    im = vgrad((24, 26, 44), (12, 12, 22)); c = Cv()
    vault_door(c, 540, 1180, 300, 0.2 * math.sin(T))
    n = 10 if T > w(40) else 0
    for i in range(n):
        q = clamp((T - w(39) - i * 0.08) / 0.3); rr = 330 + i * 12
        if q > 0: c.arc([540 - rr, 1180 - rr, 540 + rr, 1180 + rr], 0, 360 * q, (120, 220, 255, 140 if i % 2 else 220), 8)
    im.alpha_composite(c.out()); c = Cv()
    items = [(w(43), lambda c: heat_sensor(c, 220, 560, 2.2, True)), (w(45), lambda c: radar(c, 860, 600, 2.0, T)), (w(47), lambda c: magnet(c, 230, 1680, 1.7, T))]
    for t0, fn in items:
        if T > t0 - 0.1:
            k = min(1, popk(T, t0 - 0.1)); lay = Cv(); fn(lay); L = lay.out()
            if k < 1: L = L.resize((max(1, int(W * k)), max(1, int(H * k)))).crop((0, 0, W, H)) if False else L
            im.alpha_composite(L)
    if T > w(55) - 0.1:
        dl = Cv(); dial(dl, 860, 1700, 150, T * 6); im.alpha_composite(dl.out())
    o = zoom(im, 1.0)
    if T > w(58) - 0.1:
        num = int(lerp(0, 100_000_000, clamp((T - w(58)) / 1.6))); d_ = ImageDraw.Draw(o)
        d_.rounded_rectangle([170, 1900 - 470, 910, 1900 - 390], radius=30, fill=NAVY + (240,)); d_.text((540, 1470), f"{num:,} COMBOS", font=F(48, True), fill=YEL, anchor="mm")
    if T < w(43): kinetic(o, "10 LAYERS OF SECURITY", T - (w(39) - 0.1), 230, 64, red=("10",))
    elif T < w(45): kinetic(o, "HEAT SENSORS", T - (w(43) - 0.1), 230, 80, red=("HEAT",))
    elif T < w(47): kinetic(o, "DOPPLER RADAR", T - (w(45) - 0.1), 230, 80, red=("RADAR",))
    elif T < w(53): kinetic(o, "A MAGNETIC FIELD", T - (w(47) - 0.1), 230, 76, red=("MAGNETIC",))
    else: kinetic(o, "100 MILLION COMBINATIONS", T - (w(53) - 0.1), 230, 56, red=("100", "MILLION"))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.35, vig=0.8)
def s_howrob(t, d, T):
    im = vgrad((24, 26, 50), (60, 40, 70)); c = Cv()
    # building front with a FOR RENT sign, Leo walks in from the left
    c.rect(560, 520, 1060, 1700, (60, 64, 88), 10)
    for row in range(6):
        for col_ in range(3): c.rect(610 + col_ * 150, 580 + row * 150, 700 + col_ * 150, 680 + row * 150, (250, 214, 130) if (row * 3 + col_) % 4 else (40, 44, 66), 6)
    c.rect(700, 1480, 900, 1700, (30, 32, 48), 8); c.rect(0, 1700, W, H, (40, 40, 50))
    ks = popk(T, w(68) - 0.1)
    if ks:
        c.rect(580, 1330, 1040, 1440, (240, 236, 224), 10); c.text(810, 1385, "OFFICE TO RENT", 46, RED, heavy=True)
    im.alpha_composite(c.out()); c = Cv()
    walk = clamp((T - w(68)) / 2.4) if T > w(68) else 0
    x = lerp(220, 440, walk); r = leo(x, 1840, 1.3, handL=(-30, 236), handR=(40, 210))
    if walk > 0 and walk < 1: walk_pose(r, walk_phase(x - 220, 1.3))
    r.blink = blink(T); r.look = (1, -0.1)
    if T > w(83) - 0.1: r.handR = (90, 80); r.look = (1, -0.6); r.mouth = "grin"
    if T < w(68): r.mouth = "flat"; r.handR = (90, 40); r.handshapeR = "open"; r.brow = 0.5
    r.draw(c)
    if T > w(83) - 0.1:   # diamond held up
        pass
    if T > w(83) - 0.1:
        hx, hy = r.hand_pos; diamond(c, hx + 10, hy - 70, 52, 0.3 * math.sin(T * 3)); sparkle(c, hx + 50, hy - 110, 22 + 8 * math.sin(T * 6))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    if T < w(68): kinetic(o, "SO HOW DO YOU ROB IT?", T - (w(62) - 0.1), 230, 62, red=("ROB",))
    elif T < w(74): kinetic(o, "YOU MOVE IN", T - (w(68) - 0.1), 230, 86, red=("MOVE",))
    elif T < w(83): kinetic(o, "LEONARDO NOTARBARTOLO", T - (w(74) - 0.1), 230, 56, red=("NOTARBARTOLO",))
    else: kinetic(o, "FAKE DIAMOND DEALER", T - (w(83) - 0.1), 230, 66, red=("FAKE",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_DAY, bloom=0.3, vig=0.8)
def s_twoyears(t, d, T):
    im = LOBBY.copy(); c = Cv()
    g = Rig(x=820, fy=1760, s=1.15, face=-1, col=GUARD, hat="police", hat_col=(60, 64, 80), look=(-1, 0), mouth="smile", handR=(30, 236), handL=(-20, 236))
    g.blink = blink(T, 1.1)
    wave_k = 0.5 + 0.5 * math.sin(T * 9)
    r = leo(330, 1780, 1.25, mouth="grin", look=(1, 0), handR=(110, -120 - 30 * wave_k), handshapeR="open")
    if T > w(97) - 0.1: r.mouth = "smile"; r.handR = (40, 210); r.handshapeR = "fist"; r.look = (1, -0.5)
    r.blink = blink(T, 0.4); r.draw(c); g.draw(c)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    # calendar flipping
    d_ = ImageDraw.Draw(o); n = int(clamp((T - w(88)) / 3.5) * 24)
    d_.rounded_rectangle([380, 420, 700, 700], radius=24, fill=(250, 250, 252)); d_.rectangle([380, 420, 700, 500], fill=RED)
    mo = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"][n % 12]
    d_.text((540, 462), mo, font=F(48, True), fill=WHITE, anchor="mm"); d_.text((540, 600), str(2000 + n // 12 + 1), font=F(84, True), fill=INK, anchor="mm")
    if T < w(97): kinetic(o, "FOR OVER 2 YEARS", T - (w(88) - 0.1), 230, 76, red=("2",))
    else: kinetic(o, "HE STUDIED EVERYTHING", T - (w(97) - 0.1), 230, 64, red=("EVERYTHING",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_DAY, bloom=0.25, vig=0.8)
def s_camera(t, d, T):
    im = vgrad((44, 46, 60), (24, 24, 34)); c = Cv()
    c.rect(0, 1650, W, H, (50, 50, 58)); vault_door(c, 330, 1100, 270, 0.0)
    dl_k = math.sin(T * 5) * 0.6
    dial(c, 330, 1100, 80, dl_k)
    c.rect(240, 600, 420, 700, (30, 30, 36), 16); c.circ(400, 650, 38, (60, 140, 220)); c.circ(400, 650, 18, (20, 20, 26))   # tiny camera above door
    c.line([(330, 700), (330, 760)], (30, 30, 36), 14)
    if int(T * 3) % 2: c.circ(270, 626, 14, RED)
    gd = Rig(x=650, fy=1760, s=1.1, face=-1, col=GUARD, hat="police", hat_col=(60, 64, 80), look=(-1, 0.2), mouth="flat", handR=(160, 95), handshapeR="grip", handL=(-20, 236))
    gd.blink = blink(T, 0.9); gd.draw(c)
    # fire extinguisher on the wall (x-ray at "extinguisher")
    ex, ey = 930, 1320
    c.rect(ex - 60, ey - 200, ex + 60, ey + 200, (210, 40, 40), 40); c.rect(ex - 30, ey - 260, ex + 30, ey - 200, (40, 40, 46), 8); c.line([(ex + 30, ey - 240), (ex + 100, ey - 140), (ex + 80, ey + 40)], (30, 30, 36), 14)
    xr = clamp((T - (w(119) - 0.1)) / 0.4) if T > w(115) else 0
    if xr:
        c.rect(ex - 50, ey - 120, ex + 50, ey + 120, (20, 30, 60, int(230 * xr)), 30)
        c.rect(ex - 36, ey - 50, ex + 36, ey + 50, (220, 224, 236, int(255 * xr)), 8); c.circ(ex - 14, ey, 14, (40, 40, 50)); c.circ(ex + 14, ey, 14, (40, 40, 50))   # recorder
    im.alpha_composite(c.out())
    if xr:   # dotted wire from camera to extinguisher
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for q in np.linspace(0, 1, 24):
            px, py = lerp(420, ex, q), lerp(650, ey - 120, q) - 200 * math.sin(math.pi * q)
            if q < xr: dl.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(120, 220, 255, 230))
        im.alpha_composite(lay)
    o = zoom(im, 1.0)
    if T < w(113): kinetic(o, "A HIDDEN CAMERA", T - (w(103) - 0.1), 230, 76, red=("HIDDEN",))
    elif T < w(121): kinetic(o, "HIDDEN IN AN EXTINGUISHER", T - (w(113) - 0.1), 230, 56, red=("EXTINGUISHER",))
    else: kinetic(o, "IT FILMED THE COMBINATION", T - (w(121) - 0.1), 230, 54, red=("COMBINATION",))
    if T > w(125): stamp(o, "REC", T - w(125), 260, 1560, RED, 80, -6)
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.3, vig=0.9)
def s_weekend(t, d, T):
    im = CITY.copy(); sirens(im, T, 20)
    o = zoom(im, 1.0 + 0.03 * t)
    d_ = ImageDraw.Draw(o)
    for i, (dd, x) in enumerate((("SAT", 330), ("SUN", 750))):
        k = min(1, popk(T, w(130) - 0.2 + i * 0.25))
        if k:
            d_.rounded_rectangle([x - 170 * k, 820 - 170 * k, x + 170 * k, 820 + 170 * k], radius=30, fill=(250, 250, 252)); d_.rectangle([x - 170 * k, 820 - 170 * k, x + 170 * k, 820 - 80 * k], fill=RED)
            d_.text((x, 820 - 125 * k), dd, font=F(int(56 * k) + 2, True), fill=WHITE, anchor="mm"); d_.text((x, 860), ("15", "16")[i], font=F(int(110 * k) + 2, True), fill=INK, anchor="mm")
    kinetic(o, "THEN CAME THE WEEKEND", T - (w(129) - 0.1), 230, 62, red=("WEEKEND",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.3, vig=0.8)
def s_lineup(t, d, T):
    im = vgrad((70, 74, 86), (50, 52, 62)); c = Cv()
    for i in range(9):
        y = 1720 - i * 110; c.rect(0, y, W, y + 6, (200, 204, 214)); c.text(40, y - 26, f"{4 + i // 2}'{(i % 2) * 6}\"" if False else "", 28, WHITE)
    c.rect(0, 1720, W, H, (40, 42, 50))
    im.alpha_composite(c.out()); c = Cv()
    names = [("THE GENIUS", w(142)), ("THE MONSTER", w(144)), ("KING OF KEYS", w(146)), ("SPEEDY", w(150))]
    xs = [150, 405, 670, 925]; sc = [1.08, 1.25, 1.08, 1.0]
    for i in range(4):
        hi = T > names[i][1] - 0.1
        r = Rig(x=xs[i], fy=1760, s=sc[i], face=1 if i < 2 else -1, col=CREW_COLS[i], look=(0, 0), mouth="smirk" if hi else "flat", handR=(26, 236), handL=(-26, 236))
        if i == 0: r.glasses = True
        if i == 2: r.hair = "cap"
        r.blink = blink(T, i * 0.7); r.bob = -14 * popk(T, names[i][1] - 0.1, 0.3) if hi else 0
        r.draw(c)
        if i == 2 and hi:   # key ring
            hx, hy = r.hand_pos; c.arc([hx - 28, hy, hx + 28, hy + 56], 0, 360, GOLD, 6); c.line([(hx + 10, hy + 50), (hx + 30, hy + 100)], GOLD, 8); c.line([(hx - 10, hy + 50), (hx - 26, hy + 96)], GOLD, 8)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    d_ = ImageDraw.Draw(o)
    for i in range(4):
        k = min(1, popk(T, names[i][1] - 0.1))
        if k:
            nm = names[i][0]; f = F(int(32 * k) + 2, True); yy_ = 1820 + (i % 2) * 58; tw_ = d_.textlength(nm, font=f)
            d_.rounded_rectangle([max(10, xs[i] - tw_ / 2 - 14), yy_ - 26, min(W - 10, xs[i] + tw_ / 2 + 14), yy_ + 26], radius=18, fill=NAVY + (255,)); d_.text((min(max(xs[i], tw_ / 2 + 24), W - tw_ / 2 - 24), yy_), nm, font=f, fill=YEL, anchor="mm")
    cur = [n for n in names if T > n[1] - 0.1]
    if not cur: kinetic(o, "THE CREW", T - (w(133) - 0.1), 230, 86, red=("CREW",))
    else: kinetic(o, cur[-1][0], T - (cur[-1][1] - 0.1), 230, 84, red=tuple(cur[-1][0].split()[-1:]))
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_DAY, bloom=0.2, vig=0.9)
def s_spray(t, d, T):
    im = CORR.copy(); c = Cv()
    on = T < w(158) + 0.3
    heat_sensor(c, 860, 560, 2.0, on)
    r = Rig(x=330, fy=1820, s=1.3, face=1, col=CREW_COLS[0], glasses=True, look=(1, -0.8), mouth="smirk", handR=(160, 150), handshapeR="grip")
    r.blink = 0; r.draw(c)
    hx, hy = r.hand_pos
    c.rect(hx - 24, hy - 110, hx + 24, hy + 20, (230, 120, 200), 10); c.rect(hx - 14, hy - 136, hx + 14, hy - 110, (240, 240, 245), 4)   # can
    im.alpha_composite(c.out())
    if T > w(153) - 0.1:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rr = np.random.default_rng(int(T * 30))
        for i in range(70):
            q = rr.uniform(0, 1); px = lerp(hx, 860, q) + rr.normal(0, 30 + 60 * q); py = lerp(hy - 130, 560, q) + rr.normal(0, 30 + 60 * q)
            s_ = 6 + 22 * q; dl.ellipse([px - s_, py - s_, px + s_, py + s_], fill=(235, 240, 250, 90))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
    o = zoom(im, 1.0)
    if T < w(158): kinetic(o, "THE HEAT SENSOR?", T - (w(152) - 0.1), 230, 70, red=("HEAT",))
    else: kinetic(o, "HAIRSPRAY", T - (w(158) - 0.1), 230, 92, red=("HAIRSPRAY",))
    if T > w(158) + 0.3: stamp(o, "SENSOR OFF", T - (w(158) + 0.3), 760, 860, (120, 220, 120), 64, -6)
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.35, vig=0.9)
def s_shield(t, d, T):
    # thermal view: cold blue room, the crew is invisible behind a foam board
    im = vgrad((20, 30, 120), (10, 10, 60)); c = Cv()
    for x in range(0, W, 90): c.line([(x, 0), (x, H)], (40, 60, 160, 120), 2)
    c.rect(0, 1650, W, H, (16, 20, 80))
    heat_sensor(c, 880, 520, 1.8, True)
    beam = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(beam); bd.polygon([(880, 560), (-100, 1700), (900, 1700)], fill=(255, 60, 60, 46)); im.alpha_composite(beam)
    k = clamp((T - w(159)) / (w(176) - w(159)))
    x = lerp(300, 560, k)
    r = Rig(x=x - 30, fy=1700, s=1.05, face=1, col=((255, 160, 40), (230, 90, 30)), look=(1, -0.3), mouth="smirk", handR=(150, 160), handL=(120, 120))
    walk_pose(r, walk_phase(x - 160, 1.05) * 0.6)
    r.blink = blink(T); r.draw(c)
    c.rect(x + 40, 1020, x + 230, 1720, (236, 238, 245), 14)   # big foam board held in front
    c.rect(x + 60, 1040, x + 80, 1700, (210, 214, 225)); c.text(x + 135, 1370, "FOAM", 40, (150, 156, 170), heavy=True)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    dd = ImageDraw.Draw(o); dd.rounded_rectangle([60, 1760, 520, 1840], radius=26, fill=(0, 0, 0, 150)); dd.text((290, 1800), "INFRARED VIEW", font=F(40, True), fill=(255, 200, 120), anchor="mm")
    if T < w(166): kinetic(o, "THE INFRARED SENSOR", T - (w(159) - 0.1), 230, 64, red=("INFRARED",))
    elif T < w(169): kinetic(o, "A FOAM SHIELD", T - (w(166) - 0.1), 230, 80, red=("FOAM",))
    else: kinetic(o, "IT COULDN'T SEE THEM", T - (w(169) - 0.1), 230, 64, red=("COULDN'T",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_DAY, bloom=0.3, vig=0.9)
def s_tape(t, d, T):
    im = vgrad((40, 42, 56), (20, 20, 30)); c = Cv()
    if T < w(182):
        # light sensor on the ceiling, a strip of tape slaps over it
        c.rect(0, 0, W, 420, (60, 62, 76)); c.circ(540, 900, 260, (235, 236, 240)); c.circ(540, 900, 120, (255, 230, 120) if T < w(177) + 0.2 else (90, 90, 96))
        k = clamp((T - w(177)) / 0.25) if T > w(177) else 0
        if k: c.poly([(540 - 380, 900 - 110 + (1 - k) * 900), (540 + 380, 900 - 170 + (1 - k) * 900), (540 + 390, 900 + 60 + (1 - k) * 900), (540 - 370, 900 + 120 + (1 - k) * 900)], (200, 190, 150))
        pass
    else:
        # magnetic field: two plates with field lines, a custom metal plate clamps them
        c.rect(120, 600, 510, 1500, (120, 124, 140), 16); c.rect(570, 600, 960, 1500, (120, 124, 140), 16)
        for i in range(7):
            y = 680 + i * 120 + 10 * math.sin(T * 5 + i); c.arc([400, y - 46, 680, y + 46], 0, 360, (255, 220, 120, 210), 8)
        k = clamp((T - w(189)) / 0.4) if T > w(189) else 0
        if k:
            y0 = 900 - (1 - k) * 1100; c.rect(330, y0, 750, y0 + 300, (214, 218, 230), 18)
            for px_, py_ in ((370, 40), (710, 40), (370, 260), (710, 260)): c.circ(px_, y0 + py_, 16, (90, 94, 108))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    if T < w(182): kinetic(o, "TAPE OVER THE LIGHT SENSOR", T - (w(176) - 0.1), 230, 50, red=("TAPE",))
    elif T < w(189): kinetic(o, "THE MAGNETIC FIELD?", T - (w(182) - 0.1), 230, 66, red=("MAGNETIC",))
    else: kinetic(o, "A CUSTOM METAL PLATE", T - (w(189) - 0.1), 230, 62, red=("METAL",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.3, vig=0.9)
def s_boxes(t, d, T):
    im = BOXES.copy(); c = Cv()
    n = int(clamp((T - w(194)) / (w(202) - w(194) + 0.4)) * 54)
    order = np.random.default_rng(3).permutation(54)
    for j in order[:n]:
        row, col_ = divmod(int(j), 6); x0, y0 = 60 + col_ * 162, 380 + row * 150
        c.rect(x0, y0, x0 + 146, y0 + 134, (20, 20, 28), 8); c.poly([(x0, y0), (x0 - 40, y0 + 20), (x0 - 40, y0 + 154), (x0, y0 + 134)], (200, 204, 216))
        diamond(c, x0 + 73, y0 + 74, 30, j)
    im.alpha_composite(c.out()); c = Cv()
    r = Rig(x=820, fy=1960, s=1.2, face=-1, col=CREW_COLS[1], look=(-0.3, -1), mouth="grin", handR=(60, 330), handL=(-60, 330), handshapeR="open", handshapeL="open"); r.blink = blink(T); r.draw(c)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    cnt = int(clamp((T - w(194)) / (w(202) - w(194) + 0.4)) * 109)
    dd = ImageDraw.Draw(o); dd.rounded_rectangle([60, 1740, 560, 1860], radius=34, fill=NAVY + (240,)); dd.text((310, 1800), f"{cnt} BOXES", font=F(70, True), fill=YEL, anchor="mm")
    kinetic(o, "THEY CRACKED THE BOXES", T - (w(192) - 0.1), 230, 60, red=("CRACKED",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_DAY, bloom=0.4, vig=0.9)
LOOT_RD = np.random.default_rng(21); LOOT = [(LOOT_RD.integers(0, 3), LOOT_RD.uniform(160, 920), LOOT_RD.uniform(0, 1), LOOT_RD.uniform(-0.5, 0.5)) for _ in range(46)]
def s_loot(t, d, T):
    im = vgrad((30, 26, 46), (12, 10, 20)); glow(im, 540, 1300, 800, (255, 210, 120), 70); c = Cv()
    for i, (kind, x, ph, rot) in enumerate(LOOT):
        t0 = w(203) - 0.1 + (0 if kind == 0 else (w(204) - w(203) if kind == 1 else w(205) - w(203))) + ph * 0.6
        if T < t0: continue
        q = eout(clamp((T - t0) / 0.5)); stack = 1500 - (i % 8) * 40 - (i // 8) * 30
        y = lerp(-200, stack, q)
        if kind == 0: diamond(c, x, y, 40, rot * 4 + T)
        elif kind == 1: goldbar(c, x, y, 0.8)
        else: notes(c, x, y, 0.9)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0 + 0.02 * t)
    if T > w(206) - 0.1:
        v = int(lerp(0, 100_000_000, clamp((T - w(206)) / 1.4))); dd = ImageDraw.Draw(o)
        dd.rounded_rectangle([160, 1660, 920, 1780], radius=34, fill=NAVY + (240,)); dd.text((540, 1720), f"${v:,}+", font=F(70, True), fill=YEL, anchor="mm")
    if T < w(206): kinetic(o, "DIAMONDS. GOLD. CASH.", T - (w(203) - 0.1), 230, 64, red=("DIAMONDS.",))
    else: kinetic(o, "OVER $100 MILLION", T - (w(206) - 0.1), 230, 70, red=("$100",))
    if T > w(211): stamp(o, "GONE", T - w(211), 540, 1000, RED, 150, -8)
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5, vig=0.8)
def car(c, x, y, s, col=(40, 44, 60)):
    c.rect(x - 220 * s, y - 70 * s, x + 220 * s, y + 30 * s, col, 30 * s); c.poly([(x - 130 * s, y - 70 * s), (x - 70 * s, y - 150 * s), (x + 90 * s, y - 150 * s), (x + 150 * s, y - 70 * s)], col)
    c.poly([(x - 110 * s, y - 76 * s), (x - 60 * s, y - 136 * s), (x + 10 * s, y - 136 * s), (x + 10 * s, y - 76 * s)], (120, 170, 220)); c.poly([(x + 26 * s, y - 76 * s), (x + 26 * s, y - 136 * s), (x + 84 * s, y - 136 * s), (x + 130 * s, y - 76 * s)], (120, 170, 220))
    for dx in (-130, 130): c.circ(x + dx * s, y + 30 * s, 50 * s, (16, 16, 20)); c.circ(x + dx * s, y + 30 * s, 22 * s, (150, 150, 160))
    c.circ(x + 214 * s, y - 40 * s, 14 * s, (255, 240, 180))
def s_road(t, d, T):
    off = (T * 900) % 400; im = ROAD.copy(); c = Cv()
    for x in np.arange(-off, W + 400, 400): c.rect(x, 1500, x + 200, 1520, (230, 230, 200))
    cy_ = 1560 + 4 * math.sin(T * 30); car(c, 540, cy_, 1.4); c.circ(540 + 75, cy_ - 132, 24, INK)
    sx_ = 1200 - ((T - w(212)) * 500) % 1700; c.rect(sx_ - 6, 1100, sx_ + 6, 1300, (120, 124, 140)); c.rect(sx_ - 150, 1000, sx_ + 150, 1110, (30, 110, 60), 10); c.text(sx_, 1055, "E19  BRUSSELS", 36, WHITE, heavy=True)
    beam = Cv(); beam.poly([(840, 1500), (1180, 1420), (1180, 1640)], (255, 240, 180, 60)); im.alpha_composite(beam.out().filter(ImageFilter.GaussianBlur(10)))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    if T < w(217): kinetic(o, "ON THE WAY HOME", T - (w(212) - 0.1), 230, 72, red=("HOME",))
    else: kinetic(o, "ONE MISTAKE", T - (w(217) - 0.1), 230, 90, red=("MISTAKE",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.9)
def s_dump(t, d, T):
    im = WOODS_N.copy(); c = Cv()
    throw = clamp((T - w(225)) / 0.7) if T > w(225) else 0
    r = Rig(x=360, fy=1800, s=1.3, face=1, col=CREW_COLS[3], look=(1, -0.2), mouth="open", brow=0.8, handR=(150, 100 + 220 * throw), handL=(-60, 200), handshapeR="open")
    r.bob = 8 * abs(math.sin(T * 14)); r.blink = 0; r.draw(c)
    for k_ in range(3):   # sweat drops, kept clear of the face
        q = (T * 1.5 + k_ / 3) % 1; c.ell(270 - k_ * 30, 690 + q * 120, 290 - k_ * 30, 720 + q * 120, (150, 210, 255))
    if throw <= 0: hx, hy = r.hand_pos; bag(c, hx + 40, hy + 60, 0.7)
    else:
        bx = lerp(560, 880, throw); by = lerp(900, 1560, throw) - 300 * math.sin(math.pi * throw); bag(c, bx, by, 0.9)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    if T < w(225): kinetic(o, "SPEEDY PANICKED", T - (w(221) - 0.1), 230, 76, red=("PANICKED",))
    else: kinetic(o, "DUMPED THEIR RUBBISH", T - (w(225) - 0.1), 230, 66, red=("RUBBISH",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.3, vig=0.9)
def s_morning(t, d, T):
    im = WOODS_D.copy(); glow(im, 900, 300, 500, (255, 230, 160), 160); c = Cv()
    bag(c, 800, 1600, 0.9)
    phone = T > w(246) - 0.1
    r = Rig(x=380, fy=1820, s=1.3, face=1, col=((150, 110, 80), (120, 86, 60)), outfit="cardigan", hat="straw", look=(1, 0.4) if not phone else (1, -0.2),
            mouth="open" if T > w(243) else "flat", brow=0.5, handR=(60, 150) if phone else (80, 160), handshapeR="grip" if phone else "point")
    r.blink = blink(T, 0.3); r.draw(c)
    if phone:
        hx, hy = r.hand_pos; c.rect(hx - 16, hy - 70, hx + 16, hy + 10, (30, 30, 36), 8)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    if T > w(247): sirens(o, T, 60)
    if T < w(246): kinetic(o, "THE NEXT MORNING", T - (w(238) - 0.1), 230, 72, red=("MORNING",))
    else: kinetic(o, "HE CALLED THE POLICE", T - (w(246) - 0.1), 230, 64, red=("POLICE",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_DAY, bloom=0.3, vig=0.8)
def s_pile(t, d, T):
    im = vgrad((32, 40, 36), (16, 22, 20)); glow(im, 540, 1100, 900, (200, 230, 200), 60)
    c = Cv(); c.ell(100, 1460, 980, 1800, (24, 28, 26)); bag(c, 200, 1560, 0.8)
    for i, (x_, y_) in enumerate(((330, 1700), (720, 1720), (880, 1600), (560, 1560))): c.rect(x_ - 40, y_ - 24, x_ + 40, y_ + 24, [(200, 60, 60), (230, 230, 220), (90, 140, 200), (240, 200, 80)][i], 10)
    im.alpha_composite(c.out())
    kr = min(1, popk(T, w(250) + 0.2))
    if kr:
        lay = Cv(); lay.rect(-110, -150, 110, 150, (250, 250, 246), 6)
        for i in range(8): lay.rect(-80, -110 + i * 30, 60 - (i % 3) * 30, -96 + i * 30, (150, 150, 160))
        L = lay.out().crop((0, 0, 240 * K, 320 * K)) if False else None
        c2 = Cv(); x0, y0 = 820, 760
        c2.rect(x0 - 110, y0 - 150, x0 + 110, y0 + 150, (250, 250, 246), 6)
        for i in range(8): c2.rect(x0 - 80, y0 - 110 + i * 30, x0 + 60 - (i % 3) * 30, y0 - 96 + i * 30, (150, 150, 160))
        im.alpha_composite(c2.out().rotate(-10 * kr, center=(x0, y0), resample=Image.BICUBIC))
    ks = popk(T, w(257) - 0.1)
    if ks:
        s_ = 1.15 * min(1.05, ks); sw = sandwich(470, 1200, s_, bites=3, rot=-4)
        im.alpha_composite(sw)
    o = zoom(im, 1.0)
    if T > w(264) - 0.1:   # DNA match panel (sits under the sandwich)
        k = min(1, popk(T, w(264) - 0.1)); dd = ImageDraw.Draw(o)
        dd.rounded_rectangle([170, 1500, 910, 1660], radius=36, fill=NAVY + (245,))
        for i in range(10):
            yy = 1520 + i * 13; dd.line([(220 + 30 * math.sin(i + T * 4), yy), (300 - 30 * math.sin(i + T * 4), yy)], fill=(120, 220, 255), width=5)
        dd.text((600, 1580), "DNA MATCH", font=F(int(72 * k) + 2, True), fill=(120, 230, 140), anchor="mm")
    if T < w(257): kinetic(o, "A RECEIPT...", T - (w(250) - 0.1), 230, 80, red=("RECEIPT...",))
    elif T < w(262): kinetic(o, "HALF-EATEN SALAMI SANDWICH", T - (w(257) - 0.1), 230, 50, red=("SANDWICH",))
    else: kinetic(o, "WITH THE LEADER'S DNA", T - (w(262) - 0.1), 230, 60, red=("DNA",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_DAY, bloom=0.3, vig=0.9)
def s_arrest(t, d, T):
    im = LOBBY.copy(); c = Cv()
    walk = clamp((T - w(270)) / 1.6) if T > w(270) else 0
    x = lerp(160, 330, walk)
    caught = T > w(278) - 0.1
    r = leo(x, 1780, 1.25, mouth="frown" if caught else "smile", brow=0.8 if caught else 0, look=(1, 0), handR=(40, 210))
    if 0 < walk < 1: walk_pose(r, walk_phase(x - 160, 1.25))
    if caught: r.handR = (70, -100); r.handL = (-30, -110); r.handshapeR = "open"; r.handshapeL = "open"
    r.blink = 0 if caught else blink(T); r.draw(c)
    for i, dx in enumerate((700, 920)):
        dk = min(1, popk(T, w(278) - 0.1 + i * 0.15))
        if dk:
            dt = Rig(x=dx, fy=1780, s=1.2, face=-1, col=TRENCH, outfit="coat", look=(-1, 0), mouth="smirk", handR=(80, 160) if i == 0 else (30, 236)); dt.blink = blink(T, i); dt.bob = -20 * (1 - dk); dt.draw(c)
            if i == 0: hx, hy = dt.hand_pos; c.rect(hx - 50, hy - 70, hx + 50, hy - 6, (200, 170, 60), 8); c.circ(hx, hy - 38, 18, (240, 220, 120))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    if T < w(278): kinetic(o, "5 DAYS LATER...", T - (w(267) - 0.1), 230, 80, red=("5",))
    else: kinetic(o, "DETECTIVES WERE WAITING", T - (w(278) - 0.1), 230, 58, red=("DETECTIVES",))
    if T > w(281): stamp(o, "BUSTED", T - w(281), 540, 640, RED, 120, -8)
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_DAY, bloom=0.25, vig=0.85)
def s_prison(t, d, T):
    im = CELL.copy(); c = Cv()
    r = leo(540, 1820, 1.3, mouth="frown", brow=0.6, look=(0, 0.4), handR=(26, 236), handL=(-26, 236)); r.blink = blink(T, 0.2); r.draw(c)
    im.alpha_composite(c.out()); bars(im)
    o = zoom(im, 1.0 + 0.02 * t)
    kinetic(o, "10 YEARS IN PRISON", T - (w(283) - 0.1), 230, 70, red=("10",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_DAY, bloom=0.2, vig=1.0)
def s_never(t, d, T):
    im = vgrad((6, 8, 20), (20, 16, 40)); c = Cv()
    for i, (x, ph, r_, sp, r0) in enumerate(DIA[:14]):
        y = 500 + (i * 97) % 1100; a = 0.5 + 0.5 * math.sin(T * 2 + r0)
        diamond(c, x if 80 < x < 1000 else 540, y, r_ * 0.9, r0 + T * 0.5)
    lay = c.out(); lay.putalpha(lay.split()[3].point(lambda v: int(v * clamp(1 - (T - w(296)) / 1.2)) if T > w(296) else v))
    im.alpha_composite(lay)
    o = zoom(im, 1.0)
    dd = ImageDraw.Draw(o)
    for i in range(5):
        dd.text((180 + i * 180, 1500 + 40 * math.sin(T * 3 + i)), "?", font=F(110, True), fill=(200, 210, 235), anchor="mm")
    if T < w(294): kinetic(o, "BUT THE DIAMONDS?", T - (w(289) - 0.1), 230, 70, red=("DIAMONDS?",))
    else: kinetic(o, "NEVER FOUND", T - (w(294) - 0.1), 230, 90, red=("NEVER",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.9)

SH = [(0, s_hook), (w(12) - .1, s_city), (w(24) - .1, s_down), (w(39) - .1, s_layers), (w(62) - .1, s_howrob), (w(88) - .1, s_twoyears),
      (w(103) - .1, s_camera), (w(129) - .1, s_weekend), (w(133) - .1, s_lineup), (w(152) - .1, s_spray), (w(159) - .1, s_shield), (w(176) - .1, s_tape),
      (w(192) - .1, s_boxes), (w(203) - .1, s_loot), (w(212) - .1, s_road), (w(221) - .1, s_dump), (w(238) - .1, s_morning), (w(250) - .1, s_pile),
      (w(267) - .1, s_arrest), (w(283) - .1, s_prison), (w(289) - .1, s_never), (w(299) - .05, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/c1_{T:05.2f}.png")
        sys.exit()
    if mode == "sheet":
        ts = []
        for i, (a, fn) in enumerate(SH):
            b = SH[i + 1][0] if i + 1 < len(SH) else END
            ts += [a + 0.35, (a + b) / 2 + 0.3] if b - a > 2.5 else [a + (b - a) * 0.6]
        cols = 8; rows = math.ceil(len(ts) / cols); tw, th = 240, 427
        sheet = Image.new("RGB", (cols * tw, rows * (th + 30)), (255, 255, 255)); ds = ImageDraw.Draw(sheet)
        for j, T in enumerate(ts):
            im = frame(T).resize((tw, th)); x, y = (j % cols) * tw, (j // cols) * (th + 30); sheet.paste(im, (x, y)); ds.text((x + tw / 2, y + th + 15), f"{T:.2f}s", font=F(20, True), fill=(20, 20, 30), anchor="mm")
        sheet.save("/home/claude/c1/review.png"); print(len(ts), "stills"); sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.22)
    for i in [16, 18, 29, 32, 43, 45, 47, 53, 68, 74, 83, 97, 113, 121, 142, 144, 146, 150, 158, 166, 169, 182, 189, 206, 217, 225, 246, 257, 262, 278, 294]: place(fx, w(i), pop(), 0.26)
    for i in [36, 61, 202, 264, 298]: place(fx, w(i), ding(1320, 1.0, 0.45), 0.6)
    for i in [125, 211, 281, 230]: place(fx, w(i), thud(), 0.5)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/c1/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
