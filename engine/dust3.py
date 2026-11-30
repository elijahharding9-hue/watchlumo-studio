"""Style 3.1 showcase: the space dust Short. Usage: python3 dust3.py still T.. | partN | mix"""
from eng import *
OUT = "/home/claude/v3/dust3"
LW = json.load(open("/home/claude/batch/v11/words.json"))
def L(li, k=0):
    ws = [x for x in LW if x[0] == li]; return ws[min(k, len(ws) - 1)][2]
ZD = 0.8
DUST = (235, 230, 220)
SCI = dict(outfit="labcoat", col=((240, 242, 246), (205, 208, 216)), glasses=True, hair="puff")

# ---------------- room ----------------
WIN = (110, 470, 470, 980); SHELF_Y = 1020
def build_room():
    c = Cv()
    a = np.linspace(0, 1, H)[:, None]
    for i in range(0, W, 54): c.rect(i, 0, i + 27, 1300, (236, 222, 202, 255)); c.rect(i + 27, 0, i + 54, 1300, (230, 214, 192, 255))
    c.rect(0, 1300, W, H, (164, 112, 74)); rr = np.random.default_rng(12); y = 1300; hgt = 34
    while y < H:
        x = -rr.uniform(0, 400)
        while x < W:
            ln = rr.uniform(380, 700); col = shade((164, 112, 74), rr.uniform(0.9, 1.08)); c.rect(x, y, x + ln, y + hgt, col); c.rect(x + ln - 3, y, x + ln, y + hgt, (138, 92, 60)); x += ln
        c.rect(0, y + hgt - 3, W, y + hgt, (140, 94, 62)); y += hgt; hgt *= 1.12
    c.rect(0, 1280, W, 1312, (240, 232, 220)); c.rect(0, 1306, W, 1316, (200, 190, 175))
    # window with view
    c.rect(WIN[0] - 26, WIN[1] - 26, WIN[2] + 26, WIN[3] + 26, (248, 244, 236), 10)
    c.rect(*WIN, (150, 200, 245), 4); c.rect(WIN[0], WIN[1] + 330, WIN[2], WIN[3], (130, 190, 110)); c.circ(380, 700, 90, (90, 160, 90)); c.circ(300, 740, 70, (110, 175, 100))
    c.rect(WIN[0], (WIN[1] + WIN[3]) / 2 - 8, WIN[2], (WIN[1] + WIN[3]) / 2 + 8, (248, 244, 236)); c.rect((WIN[0] + WIN[2]) / 2 - 8, WIN[1], (WIN[0] + WIN[2]) / 2 + 8, WIN[3], (248, 244, 236))
    c.rect(WIN[0] - 60, WIN[1] - 60, WIN[0] - 10, WIN[3] + 60, (190, 80, 70), 20); c.rect(WIN[0] - 60, WIN[1] - 60, WIN[0] - 40, WIN[3] + 60, (165, 65, 58), 10)
    # picture
    c.rect(560, 300, 860, 520, (120, 84, 56), 8); c.rect(578, 318, 842, 502, (250, 200, 120), 4); c.circ(720, 420, 50, (240, 140, 70))
    # shelf with books + plant
    c.rect(560, SHELF_Y, 1040, SHELF_Y + 26, (140, 94, 60), 4); c.rect(560, SHELF_Y + 26, 1040, SHELF_Y + 36, (110, 72, 46))
    for x, h, col in ((590, 150, (190, 70, 70)), (636, 128, (70, 120, 190)), (680, 166, (230, 190, 80)), (724, 118, (90, 150, 100)), (762, 140, (150, 90, 160))):
        c.rect(x, SHELF_Y - h, x + 40, SHELF_Y, col, 4); c.rect(x + 28, SHELF_Y - h, x + 40, SHELF_Y, shade(col, 0.8), 4)
    c.poly([(880, SHELF_Y), (980, SHELF_Y), (990, SHELF_Y - 90), (870, SHELF_Y - 90)], (200, 110, 70))
    for bx, by, r in ((930, SHELF_Y - 150, 60), (890, SHELF_Y - 120, 40), (975, SHELF_Y - 125, 42)): c.circ(bx, by, r, (70, 150, 80)); c.circ(bx - r * 0.3, by - r * 0.3, r * 0.5, (100, 180, 100))
    # rug
    c.ell(250, 1560, 1000, 1760, (110, 130, 180)); c.ell(290, 1580, 960, 1740, (130, 150, 200))
    im = c.out()
    # volumetric sunbeam + glow
    lay = Image.new("L", (W, H), 0); ImageDraw.Draw(lay).polygon([(WIN[0], WIN[1]), (WIN[2], WIN[1]), (W + 200, 1900), (560, 1900)], fill=60)
    im.paste(Image.new("RGBA", (W, H), (255, 240, 200, 255)), (0, 0), lay.filter(ImageFilter.GaussianBlur(40)))
    glow(im, 300, 720, 520, (255, 220, 160), 70)
    return im
ROOM = build_room()
def plant_fg():
    c = Cv(500, 700)
    c.poly([(150, 700), (350, 700), (370, 560), (130, 560)], (190, 100, 70))
    for a in range(9):
        ang = -2.4 + a * 0.22; c.line([(250, 560), (250 + math.cos(ang) * 260, 560 + math.sin(ang) * 300)], (50, 120, 60), 34)
    return c.out().filter(ImageFilter.GaussianBlur(10))
PLANT = plant_fg()
def motes(im, T, n=70, box=(150, 450, 1080, 1700), seed=1):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = np.random.default_rng(seed)
    for i in range(n):
        x = r.uniform(box[0], box[2]) + math.sin(T * 0.7 + i) * 30; y = box[1] + (r.uniform(0, 1) * (box[3] - box[1]) + T * 22) % (box[3] - box[1])
        inb = abs((x - 290) - (y - 470) * 0.62) < 300
        s = r.uniform(2.5, 5.5) * (1.4 if inb else 0.8); a = int((230 if inb else 120) * (0.6 + 0.4 * math.sin(T * 3 + i)))
        d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 248, 225, a))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1))); im.alpha_composite(lay)
def room_scene(T, chars_fn, camx=0.0, extra=None):
    out = ROOM.copy()
    if camx: out = out.transform(out.size, Image.AFFINE, (1, 0, camx * 0.85, 0, 1, 0), resample=Image.BILINEAR)
    c = Cv(); chars_fn(c); cl = c.out()
    sh = cl.split()[3].point(lambda v: int(v * 0.3)); shl = Image.new("RGBA", (W, H), (60, 40, 30, 0)); shl.putalpha(sh)
    shl = shl.transform(shl.size, Image.AFFINE, (1, -2.5, 2.5 * 1640, 0, 5.0, -4.0 * 1640), resample=Image.BILINEAR).filter(ImageFilter.GaussianBlur(12))
    out.alpha_composite(shl); out.alpha_composite(cl)
    if extra: extra(out)
    motes(out, T); out.alpha_composite(PLANT, (int(-120 - camx * 1.3), 1350))
    return out

# ---------------- other sets ----------------
def build_night():
    c = Cv(); a = np.linspace(0, 1, H)[:, None]
    arr = (np.array([12, 16, 46]) * (1 - a) + np.array([60, 50, 100]) * a)[:, None, :] * np.ones((1, W, 1)); im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im); r = np.random.default_rng(3)
    for i in range(260): x, y, s = r.uniform(0, W), r.uniform(0, 1100), r.uniform(0.6, 2.2); d.ellipse([x - s, y - s, x + s, y + s], fill=(235, 240, 255, int(r.uniform(80, 255))))
    glow(im, 800, 420, 360, (200, 210, 255), 90); d.ellipse([720, 340, 880, 500], fill=(240, 240, 228)); d.ellipse([760, 380, 790, 410], fill=(215, 215, 205)); d.ellipse([810, 430, 850, 470], fill=(220, 220, 210))
    for layer, (col, base, hmin, hmax, seed) in enumerate((((40, 40, 80), 1450, 300, 650, 4), ((24, 26, 52), 1560, 250, 520, 9))):
        r = np.random.default_rng(seed); x = -40
        while x < W:
            wd = r.uniform(140, 240); h = r.uniform(hmin, hmax); c.rect(x, base - h, x + wd, H, col)
            for yy in range(int(base - h + 40), base - 40, 70):
                for xx in range(int(x + 24), int(x + wd - 30), 50):
                    on = r.uniform() < 0.45; c.rect(xx, yy, xx + 24, yy + 36, (255, 214, 130) if on else shade(col, 1.25), 3)
            x += wd + r.uniform(-10, 20)
    c.rect(0, 1720, W, H, (38, 38, 54)); im.alpha_composite(c.out())
    for lx in (200, 760):
        glow(im, lx, 1300, 260, (255, 210, 140), 80); d = ImageDraw.Draw(im); d.rectangle([lx - 8, 1300, lx + 8, 1720], fill=(30, 30, 40)); d.ellipse([lx - 26, 1280, lx + 26, 1320], fill=(255, 230, 170))
    return im
NIGHT = build_night()
def build_roofs():
    c = Cv(); a = np.linspace(0, 1, H)[:, None]
    arr = (np.array([120, 180, 240]) * (1 - a) + np.array([230, 225, 215]) * a)[:, None, :] * np.ones((1, W, 1)); im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    glow(im, 820, 360, 400, (255, 230, 170), 90)
    r = np.random.default_rng(6); x = -40
    while x < W:
        wd = r.uniform(120, 220); h = r.uniform(300, 600); c.rect(x, 1100 - h, x + wd, 1200, (175, 190, 215)); x += wd + 10
    c.rect(0, 1150, W, H, (160, 110, 90)); c.rect(0, 1150, W, 1180, (120, 80, 66))
    for x in range(0, W, 70): c.rect(x, 1180, x + 60, H, (172, 120, 98))
    c.rect(780, 980, 860, 1160, (150, 90, 70)); c.rect(770, 965, 870, 990, (120, 70, 56))
    c.rect(0, 1520, W, H, (120, 82, 66))
    im.alpha_composite(c.out()); return im
ROOFS = build_roofs()
def build_hill():
    im = NIGHT.copy().crop((0, 0, W, H)); c = Cv()
    c.d.ellipse([-600 * K, 1380 * K, 1700 * K, 2600 * K], fill=(26, 44, 40)); c.d.ellipse([-300 * K, 1520 * K, 1400 * K, 2600 * K], fill=(18, 32, 30))
    im2 = Image.new("RGBA", (W, H));
    base = NIGHT.copy(); d = ImageDraw.Draw(base); d.rectangle([0, 1000, W, H], fill=(28, 30, 60))
    base.alpha_composite(c.out()); return base
HILL = build_hill()

# ---------------- props ----------------
def cloth(c, hx, hy, s=1.0):
    c.poly([(hx - 10, hy - 40), (hx + 70, hy - 50), (hx + 80, hy + 10), (hx, hy + 20)], (230, 90, 90)); c.line([(hx, hy + 20), (hx + 80, hy + 10)], (200, 70, 70), 6)
def streak_rain(im, T, cx, cy, R0=300, n=130, seed=2):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = np.random.default_rng(seed)
    for i in range(n):
        a = r.uniform(0, 2 * math.pi); ph = (r.uniform(0, 1) + T * 0.3) % 1; R = 1200 * (1 - ph) + R0
        x, y = cx + math.cos(a) * R, cy + math.sin(a) * R; tl = 40 + 70 * ph; hot = ph > 0.86
        d.line([(x + math.cos(a) * tl, y + math.sin(a) * tl), (x, y)], fill=((255, 190, 110) if hot else (230, 225, 215)) + (int(255 * min(1, ph * 3)),), width=6 if hot else 3)
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4))); im.alpha_composite(lay)
def comet(im, x, y, s, T):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(50):
        q = k / 50; w_ = (12 + 90 * q) * s
        d.ellipse([x + 560 * q * s - w_, y - 300 * q * s - w_, x + 560 * q * s + w_, y - 300 * q * s + w_], fill=(255, 230, 190, int(60 * (1 - q) ** 1.4)))
    for k in range(40):
        q = k / 40; d.line([(x + 600 * q * s, y - 400 * q * s), (x + 600 * (q + 0.03) * s, y - 400 * (q + 0.03) * s)], fill=(120, 190, 255, int(120 * (1 - q))), width=int(10 * s))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14))); glow(im, x, y, 120 * s, (200, 230, 255), 160)
    ImageDraw.Draw(im).ellipse([x - 16 * s, y - 16 * s, x + 16 * s, y + 16 * s], fill=(255, 255, 250))
def asteroid(im, x, y, r, T):
    c = Cv(); ang = T * 0.35
    pts = [(x + math.cos(a + ang) * r * (1 + 0.16 * math.sin(a * 3 + 1)), y + math.sin(a + ang) * r * (1 + 0.16 * math.sin(a * 3 + 1))) for a in np.linspace(0, 2 * math.pi, 28)]
    c.poly(pts, (110, 100, 92))
    c.poly([(x + (px - x) * 0.82 - r * 0.12, y + (py - y) * 0.82 - r * 0.12) for px, py in pts], (140, 130, 120))
    for k in range(4):
        cx_, cy_ = x + math.cos(k * 1.9 + ang) * r * 0.45, y + math.sin(k * 1.9 + ang) * r * 0.45; rr = r * (0.13 + 0.04 * k)
        c.circ(cx_, cy_, rr, (100, 92, 86)); c.circ(cx_ - rr * 0.2, cy_ - rr * 0.2, rr * 0.7, (122, 112, 104))
    im.alpha_composite(c.out())
def crumbs(im, x, y, T, n=100, seed=3, ang=math.pi * 0.85, spread=0.5, dist=650):
    d = ImageDraw.Draw(im); r = np.random.default_rng(seed)
    for i in range(n):
        ph = (r.uniform(0, 1) + T * 0.18) % 1; a = r.uniform(-spread, spread) + ang
        px, py = x + math.cos(a) * dist * ph, y + math.sin(a) * dist * ph; s = r.uniform(2, 5)
        d.ellipse([px - s, py - s, px + s, py + s], fill=(235, 225, 205, int(255 * (1 - ph))))
def sphere(d, x, y, r):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(120, 106, 96)); d.ellipse([x - r * 0.8, y - r * 0.85, x + r * 0.4, y + r * 0.35], fill=(150, 136, 124))
    for k in range(6): a = k * 1.1; cx_, cy_ = x + math.cos(a) * r * 0.55, y + math.sin(a) * r * 0.55; d.ellipse([cx_ - r * 0.12, cy_ - r * 0.12, cx_ + r * 0.12, cy_ + r * 0.12], fill=(96, 86, 78))
    d.ellipse([x - r * 0.55, y - r * 0.6, x - r * 0.25, y - r * 0.3], fill=(200, 190, 175))
def inset(im, x, y, r, k, draw_fn):
    if k <= 0: return
    rr = r * k; lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([x - rr + 12, y - rr + 16, x + rr + 12, y + rr + 16], fill=(0, 0, 0, 90)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.ellipse([x - rr - 14, y - rr - 14, x + rr + 14, y + rr + 14], fill=(245, 245, 248)); d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(20, 26, 42))
    if k > 0.8: draw_fn(d, x, y, rr)

# ---------------- shots ----------------
SPK = [None]
def sh_room(t, d, T):
    tstop = 1.4; tdust = L(0, 7)
    def chars(c):
        wx = keyed(T, [(0, 1250), (tstop, 820)], fn=lambda v: v)
        r = Rig(x=wx, fy=1640, s=1.4, face=-1, mouth="smile")
        if T < tstop: walk_pose(r, walk_phase(1250 - wx, 1.4))
        else:
            q = T - tstop; r.bob = -6 * math.exp(-q * 6) * math.cos(q * 18)
            reach = ease((T - tstop) / 0.35); wipe = math.sin(T * 10) * 22 * (tstop + 0.4 < T < tdust)
            lift = ease((T - tdust) / 0.4) if T > tdust else 0
            r.handR = (lerp(22, 150, reach) - 60 * lift + wipe, lerp(236, 150, reach) - 120 * lift); r.handL = (-22, 236); r.handshapeR = "grip"
            r.lean = 0.12 * reach * (1 - lift); r.look = (1, 0.4) if lift < 0.5 else (1, -0.2)
            if lift > 0.5: r.mouth = "open"; r.brow = 0.8; r.tilt = 0.3
        r.draw(c)
        if T > tstop + 0.2:
            hx, hy = r.hand_pos; cloth(c, hx - 40, hy - 4)
            if T > tdust + 0.3:
                fl = ease((T - tdust - 0.3) / 0.8); SPK[0] = (hx - 2 - 40 * fl, hy - 30 - 140 * fl); c.circ(SPK[0][0], SPK[0][1], 10, (255, 245, 210))
    out = room_scene(T, chars)
    if T > tdust + 0.3 and SPK[0]: glow(out, SPK[0][0], SPK[0][1], 50, (180, 220, 255), int(150 * (0.6 + 0.4 * math.sin(T * 8))))
    z = keyed(T, [(0, 1.0), (tdust, 1.12), (d - ZD, 1.5)]); cx = keyed(T, [(0, 540), (tdust, 700), (d - ZD, SPK[0][0] if SPK[0] else 700)]); cy = keyed(T, [(0, 960), (tdust, 960), (d - ZD, SPK[0][1] + 120 if SPK[0] else 900)])
    zc = clamp(cx, W / z / 2, W - W / z / 2); zy = clamp(cy, H / z / 2, H - H / z / 2)
    o = zoom(out, z, cx, cy)
    zs = d - ZD
    if t > zs and SPK[0]:
        sx = (SPK[0][0] - zc) * z + W / 2; sy = (SPK[0][1] - zy) * z + H / 2; r_ = 10 * z
        return finish(portal(o, space_shot_img(0, T), "circle", (sx - r_, sy - r_, sx + r_, sy + r_), (t - zs) / ZD), T)
    if T < L(0, 4): kinetic(o, "EVERY SINGLE DAY", T - L(0, 1), 230, 66, red=("DAY",))
    else: kinetic(o, "14 TONNES OF DUST", T - L(0, 4), 230, 70, red=("14", "TONNES"))
    return finish(o, T)
def space_shot_img(t, T):
    im = space3(T, t * 20, -t * 8); planet3(im, 540, 1280, 330 + 10 * t, T); streak_rain(im, T, 540, 1280, 300); return im
def sh_space(t, d, T):
    im = space_shot_img(t, T); o = zoom(im, 1.0 + 0.02 * t, shake=10 * max(0, 1 - (T - L(0, 12)) / 0.4) if T > L(0, 12) else 0, T=T)
    kinetic(o, "FROM SPACE", T - L(0, 11), 360, 110, red=("SPACE",), box=False)
    if t > d - 0.25: o = whip(o, (t - (d - 0.25)) / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.8)
def sh_comets(t, d, T):
    im = space3(T, t * 90, 0); cx_ = 300 + t * 30; comet(im, cx_, 760, 1.6, T); crumbs(im, cx_, 760, T, n=140)
    ax = 760 - t * 40; asteroid(im, ax, 1260, 170, T); crumbs(im, ax, 1260, T, n=120, seed=5, ang=math.pi * 0.7)
    kz = back((T - L(1, 12)) / 0.4, 1.6) if T > L(1, 12) else 0
    o = zoom(im, 1.0 + 0.04 * t)
    inset(o, 720, 760, 230, kz, lambda d_, x, y, r: sphere(d_, x, y, r * 0.5))
    if T < L(1, 12): kinetic(o, "COMETS + ASTEROIDS", T - L(1, 4), 230, 64, red=("COMETS", "ASTEROIDS"))
    else: kinetic(o, "MICROSCOPIC", T - L(1, 12), 230, 76, red=("MICROSCOPIC",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.8)
def sh_burn(t, d, T):
    im = space3(T, t * 30, 0); planet3(im, 540, 2350, 1250, T)
    glow(im, 540, 1150, 1100, (120, 180, 255), 90)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); r = np.random.default_rng(8)
    for i in range(14):
        ph = (r.uniform(0, 1) + T * 0.6) % 1; x0 = r.uniform(-300, 900); y0 = r.uniform(100, 600)
        x = x0 + 520 * ph; y = y0 + 560 * ph; hot = y > 950
        dl.line([(x - 170, y - 180), (x, y)], fill=((255, 170, 80) if hot else (225, 225, 235)) + (230,), width=10 if hot else 4)
        if hot:
            dl.ellipse([x - 16, y - 16, x + 16, y + 16], fill=(255, 235, 170, 255))
            for k in range(4): a = r.uniform(0, 6.28); dl.line([(x, y), (x + math.cos(a) * 30, y + math.sin(a) * 30)], fill=(255, 200, 90, 200), width=3)
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(5))); im.alpha_composite(lay)
    o = zoom(im, 1.0 + 0.03 * t)
    if T < L(2, 6): kinetic(o, "HERE'S THE COOL PART", T - L(2, 0), 230, 60, red=("COOL",))
    else: kinetic(o, "THE BIG BITS BURN UP", T - L(2, 6), 230, 64, red=("BURN", "UP"))
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5, vig=0.8)
def sh_star(t, d, T):
    out = HILL.copy(); c = Cv()
    k = ease((T - L(2, 12)) / 1.0)
    for i, (x, sp) in enumerate(((420, dict()), (700, dict(hair="cap", col=((240, 170, 60), (200, 140, 40)), s=0.95)))):
        kw = dict(x=x, fy=1640, s=1.25, face=1, mouth="open" if T > L(2, 14) else "smile", look=(0.8, -1), handshapeR="point", handR=(120, -40) if i == 0 else (90, 30)); kw.update(sp)
        r = Rig(**kw); r.noface = False; r.draw(c)
    out.alpha_composite(c.out())
    if T > L(2, 12):
        x = 1000 - 900 * k; y = 260 + 420 * k; lay = Image.new("RGBA", out.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.line([(x + 520, y - 240), (x, y)], fill=(255, 240, 200, 230), width=14); out.alpha_composite(lay.filter(ImageFilter.GaussianBlur(8))); out.alpha_composite(lay)
        glow(out, x, y, 120, (255, 235, 190), 200); ImageDraw.Draw(out).ellipse([x - 12, y - 12, x + 12, y + 12], fill=(255, 255, 250))
    o = zoom(out, 1.0 + 0.04 * t, 540, 1000)
    kinetic(o, "THAT'S A SHOOTING STAR", T - L(2, 13), 230, 60, red=("SHOOTING", "STAR"))
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5)
def sh_float(t, d, T):
    out = NIGHT.copy(); lay = Image.new("RGBA", out.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); r = np.random.default_rng(4)
    for i in range(120):
        x = r.uniform(0, W) + math.sin(T * 0.8 + i) * 30; y = (r.uniform(0, 1) * 1800 + T * 35) % 1800; s = r.uniform(2.5, 6)
        a = int(200 * (0.6 + 0.4 * math.sin(T * 4 + i))); dl.ellipse([x - s, y - s, x + s, y + s], fill=(230, 235, 255, a))
    out.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2))); out.alpha_composite(lay)
    o = zoom(out, 1.25, 540, keyed(t, [(0, 700), (d, 1150)]))
    if T < L(3, 7): kinetic(o, "TINY ONES DON'T BURN", T - L(3, 3), 230, 62, red=("DON'T",))
    else: kinetic(o, "THEY FLOAT FOR DAYS", T - L(3, 9), 230, 64, red=("DAYS",))
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5)
def sh_roof(t, d, T):
    out = ROOFS.copy(); c = Cv()
    r = Rig(x=460, fy=1150, s=1.1, face=1, mouth="smile", look=(1, 0.8), handshapeR="grip", handR=(150, 230), **SCI)
    r.squash = 0.9; r.kneeR = r.kneeL = 0.4; r.lean = 0.3; r.draw(c); hx, hy = r.hand_pos
    c.line([(hx, hy), (hx + 60, hy + 60)], (90, 60, 40), 16); c.circ(hx + 100, hy + 100, 56, (60, 60, 70)); c.circ(hx + 100, hy + 100, 46, (210, 235, 250))
    out.alpha_composite(c.out())
    lay = Image.new("RGBA", out.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rr = np.random.default_rng(6)
    for i in range(60):
        x = rr.uniform(0, W) + math.sin(T + i) * 20; y = (rr.uniform(0, 1) * 1150 + T * 40) % 1150; s = rr.uniform(2, 4.5); dl.ellipse([x - s, y - s, x + s, y + s], fill=(255, 250, 235, 220))
    out.alpha_composite(lay)
    o = zoom(out, keyed(t, [(0, 1.0), (d, 1.15)]), 600, 1100)
    k = back((T - L(4, 7)) / 0.4, 1.6) if T > L(4, 7) else 0
    inset(o, 780, 760, 200, k, lambda d_, x, y, r_: sphere(d_, x, y, r_ * 0.45))
    if T < L(4, 4): kinetic(o, "IT LANDS EVERYWHERE", T - L(4, 2), 230, 64, red=("EVERYWHERE",))
    else: kinetic(o, "ON CITY ROOFTOPS", T - L(4, 11), 230, 70, red=("ROOFTOPS",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T)
def sh_house(t, d, T):
    shock = T > L(5, 19)
    def chars(c):
        r = Rig(x=820, fy=1640, s=1.4, face=-1, mouth="open" if shock else "flat", look=(1, 0.3) if not shock else (0, 0))
        if shock: r.handR = (60, -40); r.handL = (-60, -40); r.handshapeR = r.handshapeL = "open"; r.brow = 1.0; r.squash = 1 + 0.05 * math.exp(-(T - L(5, 19)) * 5) * math.sin((T - L(5, 19)) * 25)
        r.draw(c)
    def extra(out):
        lay = Image.new("RGBA", out.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); r = np.random.default_rng(9)
        for i in range(60):
            ph = (r.uniform(0, 1) + T * 0.2) % 1; x0, y0 = r.uniform(130, 460), r.uniform(500, 960)
            x = lerp(x0, 820, ph) + math.sin(T + i) * 18; y = lerp(y0, SHELF_Y - 8, ph) - math.sin(ph * math.pi) * 80; s = r.uniform(3, 6)
            dl.ellipse([x - s, y - s, x + s, y + s], fill=(240, 245, 255, int(230 * (0.5 + 0.5 * math.sin(T * 5 + i)))))
        out.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1))); out.alpha_composite(lay)
    out = room_scene(T, chars, extra=extra)
    o = zoom(out, keyed(t, [(0, 1.0), (d, 1.12)]), 640, 1000)
    if T < L(5, 19): kinetic(o, "BLOWN INTO YOUR HOUSE", T - L(5, 10), 230, 60, red=("HOUSE",))
    else: kinetic(o, "ON YOUR SHELF", T - L(5, 19), 230, 76, red=("SHELF",))
    return finish(o, T)
def sh_wipe(t, d, T):
    def chars(c):
        r = Rig(x=820, fy=1640, s=1.4, face=-1, mouth="flat", handshapeR="grip", look=(1, 0.3))
        wipe = math.sin(T * 6) * 18; r.handR = (150 + wipe, 150); r.lean = 0.12; r.draw(c)
        hx, hy = r.hand_pos; cloth(c, hx - 40, hy - 4); fl = ease(t / 1.2); SPK[0] = (hx - 2 - 40 * fl, hy - 30 - 140 * fl); c.circ(SPK[0][0], SPK[0][1], 10, (255, 245, 210))
    out = room_scene(T, chars); glow(out, SPK[0][0], SPK[0][1], 50, (255, 230, 170), 160)
    z = keyed(t, [(0, 1.1), (d - ZD, 1.6)]); cx, cy = SPK[0][0], SPK[0][1] + 100
    zc = clamp(cx, W / z / 2, W - W / z / 2); zy = clamp(cy, H / z / 2, H - H / z / 2)
    o = zoom(out, z, cx, cy)
    zs = d - ZD
    if t > zs:
        sx = (SPK[0][0] - zc) * z + W / 2; sy = (SPK[0][1] - zy) * z + H / 2; r_ = 10 * z
        return finish(portal(o, star_img(0, T), "circle", (sx - r_, sy - r_, sx + r_, sy + r_), (t - zs) / ZD), T)
    kinetic(o, "NEXT TIME YOU DUST...", T - L(6, 1), 230, 62, red=("DUST...",))
    return finish(o, T)
def star_img(t, T):
    im = space3(T, t * 40, 0); k = ease(t / 1.8); x = 120 + 860 * k; y = 640 + 520 * k
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.line([(x - 640, y - 390), (x, y)], fill=(255, 225, 170, 240), width=22); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12))); im.alpha_composite(lay)
    r = np.random.default_rng(2)
    for i in range(30):
        q = r.uniform(0, 1); px, py = x - 640 * q + r.uniform(-20, 20), y - 390 * q + r.uniform(-20, 20); s = r.uniform(2, 5); ImageDraw.Draw(im).ellipse([px - s, py - s, px + s, py + s], fill=(255, 240, 200, int(255 * (1 - q))))
    glow(im, x, y, 200, (255, 230, 180), 220); ImageDraw.Draw(im).ellipse([x - 20, y - 20, x + 20, y + 20], fill=(255, 255, 250))
    return im
def sh_end(t, d, T):
    o = zoom(star_img(t, T), 1.0)
    kinetic(o, "A SHOOTING STAR", T - L(7, 6), 360, 100, red=("STAR",), box=False)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.6, vig=0.8)

SH = [(0, sh_room), (L(0, 11) - .1, sh_space), (L(1) - .1, sh_comets), (L(2) - .1, sh_burn), (L(2, 12) - .1, sh_star), (L(3) - .1, sh_float),
      (L(4) - .1, sh_roof), (L(5) - .1, sh_house), (L(6) - .1, sh_wipe), (L(7) - .1, sh_end)]
END = LW[-1][3] + 0.8
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/ds_{T:.1f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, lp, rng, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:]: place(fx, a - 0.16, whoosh(), 0.22)
    for t_ in [L(0, 1), L(0, 4), L(1, 4), L(1, 12), L(2, 0), L(2, 6), L(2, 13), L(3, 3), L(3, 9), L(4, 2), L(4, 11), L(5, 10), L(5, 19), L(6, 1)]: place(fx, t_, pop(), 0.28)
    for t_ in [L(0, 12), L(1, 12), L(2, 14), L(4, 7), L(7, 6)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.8)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/batch/v11/vo.mp3", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
