"""Style 3.1 hybrid: 'You've never actually touched anything'. Usage: python3 touch3.py still T.. | partN | mix"""
from eng import *
import dust3 as D
OUT = "/home/claude/v3/touch3"
WD = json.load(open("/home/claude/v13/words.json"))
def w(i): return WD[i][1]
ZD = 0.8
CX, S_ = 700, 1.3            # sitter position / scale
HIP_Y = 1640 - 150 * S_      # 1445
SEAT_Y = HIP_Y + 20
GAP_X = (585, 790)

# ---------------- set ----------------
def build_furniture():
    c = Cv(); wood, dark = (150, 96, 60), (118, 74, 46)
    # table (left)
    c.rect(262, 1352, 290, 1640, dark, 6); c.rect(462, 1352, 490, 1640, dark, 6)
    c.rect(240, 1326, 512, 1356, wood, 8); c.rect(240, 1350, 512, 1362, dark, 4)
    c.rect(300, 1252, 360, 1328, (230, 90, 80), 10); c.arc([344, 1268, 384, 1312], 270, 90, (230, 90, 80), 10)   # mug
    # chair (backrest on the right, he faces left)
    c.rect(586, SEAT_Y + 26, 610, 1640, dark, 6); c.rect(772, SEAT_Y + 26, 796, 1640, dark, 6)
    c.rect(560, SEAT_Y, 812, SEAT_Y + 30, wood, 8); c.rect(560, SEAT_Y + 24, 812, SEAT_Y + 34, dark, 4)
    c.rect(780, 1120, 812, SEAT_Y + 4, wood, 10); c.rect(766, 1120, 826, 1150, dark, 10)
    return c.out()
FURN = build_furniture()
def build_room():
    im = D.ROOM.copy(); sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.ellipse([200, 1610, 540, 1680], fill=(50, 30, 20, 120)); d.ellipse([540, 1610, 860, 1680], fill=(50, 30, 20, 120))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); return im
ROOMB = build_room()
PLANT = D.PLANT.resize((380, 532))

def sitter(T, hov=0.0, **kw):
    r = Rig(x=CX, fy=1640 - hov, s=S_, face=-1, sit=True, bob=-150 * S_, footR=(142, 140), footL=(120, 140),
            handR=(95, 190), handL=(78, 196), mouth="smile", look=(1, 0.1))
    r.blink = 1.0 if (T % 3.3) < 0.12 else 0.0; r.squash = 1 + 0.008 * math.sin(T * 2.4)
    r.__dict__.update(kw); return r
def room(T, rig_fn, furn_alpha=1.0, aura=0.0, gap=0.0, hov=0.0):
    out = ROOMB.copy(); D.motes(out, T, n=50)
    if furn_alpha >= 0.99: out.alpha_composite(FURN)
    else:
        f = FURN.copy(); f.putalpha(f.split()[3].point(lambda v: int(v * furn_alpha))); out.alpha_composite(f)
    c = Cv(); rig = rig_fn(c); cl = c.out()
    if aura > 0:
        a = cl.split()[3].resize((W // 4, H // 4)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(5)).resize((W, H))
        lay = Image.new("RGBA", (W, H), (110, 200, 255, 0)); lay.putalpha(a.point(lambda v: int(v * aura))); out.alpha_composite(lay)
    out.alpha_composite(cl)
    if gap > 0:
        y = SEAT_Y - hov / 2 - 2
        glow(out, (GAP_X[0] + GAP_X[1]) / 2, y, 300, (120, 210, 255), int(170 * gap))
        d = ImageDraw.Draw(out); d.line([(GAP_X[0], y), (GAP_X[1], y)], fill=(210, 240, 255, int(255 * gap)), width=4)
    out.alpha_composite(PLANT, (-150, 1500))
    return out, rig
def zmap(x, y, z, cx, cy):
    cw, ch = W / z, H / z; cx = clamp(cx, cw / 2, W - cw / 2); cy = clamp(cy, ch / 2, H - ch / 2)
    return (x - (cx - cw / 2)) * z, (y - (cy - ch / 2)) * z

# ---------------- micro world (atoms) ----------------
def build_micro():
    a = np.linspace(0, 1, H)[:, None]
    arr = (np.array([4, 10, 28]) * (1 - a) + np.array([12, 26, 56]) * a)[:, None, :] * np.ones((1, W, 1))
    im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA"); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = np.random.default_rng(4)
    for i in range(30):
        x, y, s = r.uniform(0, W), r.uniform(0, H), r.uniform(30, 120); d.ellipse([x - s, y - s, x + s, y + s], fill=(60, 120, 220, 26))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30))); return im
MICRO = build_micro()
def build_atom(R=150):
    S = int(R * 4); im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); c = S / 2
    glow(im, c, c, R * 2.3, (70, 140, 255), 90)
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for phi in (0.0, 1.05, 2.1):
        pts = [(c + R * math.cos(t) * math.cos(phi) - R * 0.34 * math.sin(t) * math.sin(phi), c + R * math.cos(t) * math.sin(phi) + R * 0.34 * math.sin(t) * math.cos(phi)) for t in np.linspace(0, 2 * math.pi, 80)]
        d.line(pts + [pts[0]], fill=(150, 205, 255, 150), width=3)
    im.alpha_composite(lay)
    glow(im, c, c, R * 0.35, (255, 120, 90), 200); d = ImageDraw.Draw(im)
    for k, (dx, dy) in enumerate(((0, 0), (5, -4), (-5, 3), (3, 6), (-4, -5))): d.ellipse([c + dx - 6, c + dy - 6, c + dx + 6, c + dy + 6], fill=(240, 90, 80) if k % 2 else (200, 205, 220))
    return im
ATOM = build_atom()
def electrons_on(d, x, y, R, T, seed=0, size=7):
    for k, phi in enumerate((0.0, 1.05, 2.1)):
        t = T * (2.2 + 0.4 * k) + seed + k * 2
        ex = x + R * math.cos(t) * math.cos(phi) - R * 0.34 * math.sin(t) * math.sin(phi); ey = y + R * math.cos(t) * math.sin(phi) + R * 0.34 * math.sin(t) * math.cos(phi)
        d.ellipse([ex - size * 2.2, ey - size * 2.2, ex + size * 2.2, ey + size * 2.2], fill=(120, 190, 255, 90)); d.ellipse([ex - size, ey - size, ex + size, ey + size], fill=(225, 240, 255, 255))
def atom_at(im, x, y, R, T, seed=0):
    if x < -R * 2 or x > W + R * 2 or y < -R * 2 or y > H + R * 2: return
    sp = ATOM.resize((max(2, int(R * 4)), max(2, int(R * 4))), Image.BILINEAR); im.alpha_composite(sp, (int(x - R * 2), int(y - R * 2)))
    electrons_on(ImageDraw.Draw(im), x, y, R, T, seed, max(2, R * 0.05))
def lattice(T, z, cx=540, cy=1000):
    im = MICRO.copy()
    for j in range(-5, 6):
        for i in range(-3, 4):
            x0 = 540 + i * 300 + (150 if j % 2 else 0); y0 = 1000 + j * 260
            atom_at(im, cx + (x0 - 540) * z, cy + (y0 - 1000) * z, 105 * z, T, seed=i * 7 + j)
    return im

# ---------------- stadium ----------------
SCX, SCY = 540, 1080
def build_stadium():
    a = np.linspace(0, 1, H)[:, None]
    arr = (np.array([10, 14, 40]) * (1 - a) + np.array([40, 40, 80]) * a)[:, None, :] * np.ones((1, W, 1))
    im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im); r = np.random.default_rng(2)
    for i in range(200): x, y, s = r.uniform(0, W), r.uniform(0, 700), r.uniform(0.6, 2); d.ellipse([x - s, y - s, x + s, y + s], fill=(230, 235, 255, int(r.uniform(80, 230))))
    c = Cv()
    c.ell(SCX - 560, SCY - 420, SCX + 560, SCY + 470, (54, 56, 70)); c.ell(SCX - 520, SCY - 380, SCX + 520, SCY + 420, (80, 84, 102))
    c.ell(SCX - 470, SCY - 330, SCX + 470, SCY + 360, (120, 70, 70))
    im.alpha_composite(c.out()); d = ImageDraw.Draw(im)
    for i in range(5000):   # crowd speckle in the stands ring
        t = r.uniform(0, 2 * math.pi); rr = r.uniform(0.74, 1.0)
        x = SCX + math.cos(t) * 470 * rr; y = SCY + 15 + math.sin(t) * 345 * rr
        col = [(230, 80, 70), (240, 240, 245), (70, 110, 210), (240, 200, 80), (60, 60, 70)][i % 5]; d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=col)
    c = Cv()
    pitch = [(SCX - 250, SCY - 220), (SCX + 250, SCY - 220), (SCX + 320, SCY + 250), (SCX - 320, SCY + 250)]
    c.poly(pitch, (70, 150, 80))
    for k in range(8):
        if k % 2: continue
        y0 = SCY - 220 + k * 470 / 8; y1 = y0 + 470 / 8; f0 = (y0 - (SCY - 220)) / 470; f1 = (y1 - (SCY - 220)) / 470
        c.poly([(SCX - 250 - 70 * f0, y0), (SCX + 250 + 70 * f0, y0), (SCX + 250 + 70 * f1, y1), (SCX - 250 - 70 * f1, y1)], (82, 164, 92))
    c.line(pitch + [pitch[0]], (240, 245, 240), 5); c.line([(SCX - 285, SCY + 15), (SCX + 285, SCY + 15)], (240, 245, 240), 5)
    c.arc([SCX - 80, SCY - 40, SCX + 80, SCY + 70], 0, 360, (240, 245, 240), 5)
    im.alpha_composite(c.out())
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)   # big white arch
    d.arc([SCX - 560, SCY - 720, SCX + 560, SCY + 160], 200, 340, fill=(245, 245, 250, 255), width=22)
    im.alpha_composite(lay)
    for fx, fy in ((SCX - 500, SCY - 300), (SCX + 500, SCY - 300), (SCX - 540, SCY + 330), (SCX + 540, SCY + 330)): glow(im, fx, fy, 260, (255, 240, 200), 90)
    return im
STADIUM = build_stadium()
def walnut(d, x, y, r):
    d.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.8], fill=(160, 110, 60)); d.ellipse([x - r * 0.85, y - r * 0.7, x + r * 0.6, y + r * 0.4], fill=(185, 132, 74))
    d.line([(x, y - r * 0.8), (x, y + r * 0.8)], fill=(120, 80, 44), width=max(2, int(r * 0.08)))
    for k in range(-2, 3):
        for sg in (-1, 1): d.arc([x + sg * r * 0.15 - r * 0.35, y + k * r * 0.25 - r * 0.15, x + sg * r * 0.15 + r * 0.35, y + k * r * 0.25 + r * 0.15], 0 if sg > 0 else 180, 180 if sg > 0 else 360, fill=(130, 88, 48), width=max(2, int(r * 0.06)))

def inset(im, x, y, r, k, fn, ring=(245, 245, 248), bg=(20, 26, 42)):
    if k <= 0.01: return
    rr = r * k; lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([x - rr + 12, y - rr + 16, x + rr + 12, y + rr + 16], fill=(0, 0, 0, 100)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.ellipse([x - rr - 14, y - rr - 14, x + rr + 14, y + rr + 14], fill=ring); d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=bg)
    if k > 0.75: fn(im, d, x, y, rr)

# ---------------- shots ----------------
def sh_open(t, d, T):
    tf = w(8); hov = (24 * back((T - tf) / 0.5, 1.6) + 3 * math.sin(T * 3)) if T > tf else 0
    gap = ease((T - tf) / 0.4) if T > tf else 0
    def rf(c):
        r = sitter(T, hov, mouth="grin" if T > tf + 0.3 else "smile", look=(-0.2, 0.9) if T > tf + 0.2 else (1, 0.1), brow=0.6 if T > tf + 0.2 else 0)
        r.draw(c); return r
    out, _ = room(T, rf, gap=gap, hov=hov)
    zs = d - ZD; gx, gy = (GAP_X[0] + GAP_X[1]) / 2, SEAT_Y - hov / 2
    z = keyed(T, [(0, 1.3), (tf, 1.38), (zs, 1.8), (d, 2.2)]); cx = keyed(T, [(0, 600), (tf, 640), (zs, gx)]); cy = keyed(T, [(0, 1180), (tf, 1240), (zs, gy)])
    o = zoom(out, z, cx, cy)
    if t > zs:
        sx, sy = zmap(gx, gy, z, cx, cy); r_ = 26 * z
        return finish(portal(o, lattice(T, 1.0), "circle", (sx - r_, sy - r_, sx + r_, sy + r_), (t - zs) / ZD), T)
    if T < tf: kinetic(o, "YOU'RE NOT SITTING", T + 0.3, 230, 70, red=("NOT",))
    else: kinetic(o, "YOU'RE FLOATING", T - tf, 230, 76, red=("FLOATING",))
    return finish(o, T)
def sh_atoms(t, d, T):
    z = 1.0 + 1.4 * ease(t / d) ** 1.4; im = lattice(T, z)
    if T > w(23):
        k = ease((T - w(23)) / 0.4); dd = ImageDraw.Draw(im); R = 105 * z * 1.4
        dd.ellipse([540 - R, 1000 - R, 540 + R, 1000 + R], outline=(255, 90, 80, int(255 * k)), width=6)
    o = zoom(im, 1.0)
    if T < w(21): kinetic(o, "MADE OF ATOMS", T - w(17), 230, 76, red=("ATOMS",))
    else: kinetic(o, "BASICALLY EMPTY", T - w(23), 230, 76, red=("EMPTY",))
    if t > d - 0.25: o = whip(o, (t - (d - 0.25)) / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5, vig=0.8)
def sh_stadium(t, d, T):
    tw_, tn = w(41), w(48); im = STADIUM.copy()
    dim = ease((T - tn) / 0.5) if T > tn else 0
    if dim: im = Image.blend(im.convert("RGB"), Image.new("RGB", (W, H), (4, 6, 16)), 0.82 * dim).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for k in range(7):   # electrons zipping round the stands
        a = T * (0.9 + 0.13 * k) + k * 0.9; x = SCX + math.cos(a) * 455; y = SCY + 15 + math.sin(a) * 330
        dl.ellipse([x - 20, y - 20, x + 20, y + 20], fill=(120, 190, 255, 120)); dl.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(230, 245, 255, 255))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4))); im.alpha_composite(lay)
    if T > tw_ - 0.3:
        glow(im, SCX, SCY + 15, 70, (255, 200, 120), 220); walnut(ImageDraw.Draw(im), SCX, SCY + 15, 9)
    z = keyed(T, [(0 + w(25), 1.0), (tw_, 1.12), (w(42), 1.12), (tn, 1.0)]) + 0.02 * t
    o = zoom(im, z, SCX, SCY)
    kin = back((T - tw_) / 0.4, 1.6) if T > tw_ else 0
    inset(o, 540, 560, 190, kin * (1 - ease((T - w(42)) / 0.3)), lambda im_, d_, x, y, r: walnut(d_, x, y, r * 0.6), bg=(60, 120, 70))
    if T > tw_ - 0.1 and T < w(42):
        d_ = ImageDraw.Draw(o); sx, sy = zmap(SCX, SCY + 15, z, SCX, SCY); rr = 34 + 6 * math.sin(T * 10)
        d_.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], outline=RED, width=7); d_.line([(sx, sy - rr), (540, 560 + 190 + 14)], fill=RED, width=5)
    if T < tw_: kinetic(o, "SIZE OF WEMBLEY", T - w(30), 230, 72, red=("WEMBLEY",))
    elif T < tn: kinetic(o, "THE MIDDLE = A WALNUT", T - tw_, 230, 62, red=("WALNUT",))
    else: kinetic(o, "THE REST? NOTHING", T - tn, 230, 72, red=("NOTHING",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    if t > d - 0.25: o = whip(o, (t - (d - 0.25)) / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4)
def sh_fall(t, d, T):
    tf = w(53); sink = 70 * ease((T - tf) / 0.35) * (1 - ease((T - w(55) - 0.2) / 0.3)) if T > tf else 0
    def rf(c):
        scared = T > tf
        r = sitter(T, -sink, mouth="open" if scared else "flat", brow=1.0 if scared else 0.3, look=(0, 1) if scared else (1, 0.5))
        if scared: r.handR = (110, 60 + 10 * math.sin(T * 30)); r.handL = (-100, 60 + 10 * math.cos(T * 30)); r.handshapeR = r.handshapeL = "open"
        r.draw(c); return r
    out, _ = room(T, rf, furn_alpha=1 - 0.55 * (sink / 70))
    o = zoom(out, 1.18, 600, 1250, shake=8 * (sink / 70), T=T)
    kinetic(o, "WHAT STOPS YOU FALLING?", T - w(50), 230, 58, red=("FALLING?",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    if t > d - 0.25: o = whip(o, (t - (d - 0.25)) / 0.25, 1)
    return finish(o, T)
SHELL = None
def shell(im, x, y, R, flash=0.0):
    global SHELL
    if SHELL is None:
        S = 640; SHELL = Image.new("RGBA", (S, S), (0, 0, 0, 0)); glow(SHELL, S / 2, S / 2, 520, (70, 150, 255), 110)
        d = ImageDraw.Draw(SHELL); d.ellipse([70, 70, S - 70, S - 70], fill=(80, 150, 255, 90), outline=(170, 220, 255, 255), width=8)
        d.ellipse([140, 130, 260, 230], fill=(220, 240, 255, 90))
        glow(SHELL, S / 2, S / 2, 40, (255, 120, 90), 230); d.ellipse([S / 2 - 7, S / 2 - 7, S / 2 + 7, S / 2 + 7], fill=(255, 140, 110))
    sp = SHELL.resize((int(R * 2.56), int(R * 2.56)), Image.BILINEAR); im.alpha_composite(sp, (int(x - R * 1.28), int(y - R * 1.28)))
def sh_electrons(t, d, T):
    im = MICRO.copy(); R = 230; tm = w(65)
    app = ease(clamp((T - w(56)) / (tm - w(56)))); gap = 2 * R * 0.96
    sep = lerp(1500, gap, app)
    if T > tm: sep = gap + 70 * math.exp(-(T - tm) * 3) * abs(math.sin((T - tm) * 9)) + 8 * math.sin(T * 6)
    xl, xr = 540 - sep / 2, 540 + sep / 2; shell(im, xl, 1050, R); shell(im, xr, 1050, R)
    dd = ImageDraw.Draw(im); electrons_on(dd, xl, 1050, R * 0.9, T, 1, 11); electrons_on(dd, xr, 1050, R * 0.9, T, 4, 11)
    if T > tm:
        k = clamp((T - tm) / 0.6); glow(im, 540, 1050, 260 * (1 + k), (200, 235, 255), int(220 * (1 - k)) + 40)
        dd = ImageDraw.Draw(im)
        for sg in (-1, 1):
            ax = 540 + sg * 60; dd.line([(ax, 1050), (ax + sg * 120, 1050)], fill=WHITE, width=12); dd.polygon([(ax + sg * 150, 1050), (ax + sg * 110, 1020), (ax + sg * 110, 1080)], fill=WHITE)
    o = zoom(im, 1.0 + 0.03 * t, 540, 1050, shake=10 * max(0, 1 - (T - tm) / 0.3) if T > tm else 0, T=T)
    if T < w(63): kinetic(o, "ELECTRONS", T - w(56), 230, 84)
    else: kinetic(o, "THEY REFUSE TO CROWD", T - w(65), 230, 62, red=("REFUSE",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    if t > d - 0.25: o = whip(o, (t - (d - 0.25)) / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5, vig=0.8)
def slap_hand(T, th):
    if T < th - 0.55: return (95, 190), "fist"
    if T < th - 0.2: k = ease((T - (th - 0.55)) / 0.35); return (lerp(95, 150, k), lerp(190, 20, k)), "open"
    if T < th: k = clamp((T - (th - 0.2)) / 0.2) ** 2; return (lerp(150, 176, k), lerp(20, 126, k)), "open"
    return (176, 126 - 8 * math.exp(-(T - th) * 8) * abs(math.sin((T - th) * 20))), "open"
def sh_table(t, d, T):
    th = w(75) + 0.08
    def rf(c):
        hand, shp = slap_hand(T, th)
        r = sitter(T, 0, handR=hand, handshapeR=shp, look=(1, 0.9), mouth="open" if T > th else "smile", brow=0.5 if T > th else 0); r.draw(c); return r
    out, rig = room(T, rf)
    o = zoom(out, 1.35, 520, 1200, shake=12 * max(0, 1 - (T - th) / 0.25) if T > th else 0, T=T)
    k = back((T - w(81)) / 0.4, 1.6) if T > w(81) else 0
    def micro(im_, d_, x, y, r):
        sp = int(r * 0.1 + 10 * math.sin(T * 8) + 14); shell(im_, x - r * 0.42 - sp / 2, y, r * 0.42); shell(im_, x + r * 0.42 + sp / 2, y, r * 0.42)
        d2 = ImageDraw.Draw(im_); d2.text((x, y + r * 0.72), "GAP", font=F(int(r * 0.2), True), fill=WHITE, anchor="mm")
    inset(o, 330, 720, 210, k, micro)
    if T < w(81): kinetic(o, "HAND HITS TABLE", T - w(73), 230, 68, red=("TABLE",))
    else: kinetic(o, "NOTHING TOUCHES", T - w(81), 230, 72, red=("NOTHING",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)
def sh_brain(t, d, T):
    def rf(c):
        r = sitter(T, 0, handR=(176, 126), handshapeR="open", look=(-0.6, -0.8), mouth="smile", brow=0.4); r.draw(c); return r
    out, rig = room(T, rf)
    hx, hy = rig.hand_pos; head = (CX, 1640 - 640 * S_ + 150 * S_); ctrl = (560, 1100)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for k in range(6):
        q = ((T - w(85)) * 0.9 + k / 6) % 1; px = (1 - q) ** 2 * hx + 2 * (1 - q) * q * ctrl[0] + q * q * head[0]; py = (1 - q) ** 2 * hy + 2 * (1 - q) * q * ctrl[1] + q * q * head[1]
        dl.ellipse([px - 22, py - 22, px + 22, py + 22], fill=(255, 220, 120, 110)); dl.ellipse([px - 9, py - 9, px + 9, py + 9], fill=(255, 250, 220, 255))
    out.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4))); out.alpha_composite(lay)
    pulse = 0.6 + 0.4 * math.sin(T * 9); glow(out, head[0], head[1] - 20, 200, (255, 120, 180), int(150 * pulse))
    db = ImageDraw.Draw(out); bx, by = head[0] - 6, head[1] - 34
    db.ellipse([bx - 62, by - 44, bx + 62, by + 44], fill=(250, 150, 190)); db.line([(bx, by - 42), (bx, by + 42)], fill=(210, 100, 150), width=5)
    for k in range(-1, 2):
        for sg in (-1, 1): db.arc([bx + sg * 30 - 22, by + k * 24 - 12, bx + sg * 30 + 22, by + k * 24 + 12], 0 if k % 2 else 180, 180 if k % 2 else 360, fill=(210, 100, 150), width=5)
    o = zoom(out, keyed(t, [(0, 1.45), (d, 1.6)]), 560, 1120)
    if T < w(90): kinetic(o, "\"TOUCH\"?", T - w(87), 230, 82, red=("\"TOUCH\"?",))
    else: kinetic(o, "JUST YOUR BRAIN", T - w(92), 230, 72, red=("BRAIN",))
    return finish(o, T)
def build_crowd():
    c = Cv(); r = np.random.default_rng(11); pal = [(46, 96, 210), (220, 80, 70), (70, 160, 100), (240, 180, 60), (150, 90, 190), (60, 170, 190), (230, 120, 160)]
    for row in range(7):
        y = 760 + row * 150; s = 0.26 + row * 0.035
        for i in range(12):
            x = -40 + i * 102 + (50 if row % 2 else 0) + r.uniform(-20, 20); col = pal[r.integers(0, len(pal))]
            Rig(x=x, fy=y + 330 * s, s=s, face=1 if r.uniform() < 0.5 else -1, col=(col, shade(col, 0.78)), mouth="smile", look=(r.uniform(-1, 1), 0.3),
                hair=["puff", "cap", None, None, "bun"][r.integers(0, 5)]).draw(c)
    return c.out()
CROWD = None
NAVYBG = None
def navy_bg():
    global NAVYBG
    if NAVYBG is None:
        yy, xx = np.mgrid[0:H, 0:W]; g = np.clip(1 - np.sqrt(((xx - 540) / 900) ** 2 + ((yy - 1100) / 1300) ** 2), 0, 1)
        arr = np.stack([14 + 30 * g, 20 + 40 * g, 50 + 70 * g], -1); NAVYBG = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    return NAVYBG.copy()
def sugar(im, x, y, s):
    if s <= 0.02: return
    glow(im, x, y, 300 * s, (255, 245, 210), 180)
    d = ImageDraw.Draw(im); a = 110 * s
    top = [(x, y - a), (x + a, y - a * 0.5), (x, y), (x - a, y - a * 0.5)]
    left = [(x - a, y - a * 0.5), (x, y), (x, y + a), (x - a, y + a * 0.5)]; right = [(x + a, y - a * 0.5), (x, y), (x, y + a), (x + a, y + a * 0.5)]
    d.polygon(top, fill=(252, 252, 255)); d.polygon(left, fill=(226, 228, 236)); d.polygon(right, fill=(200, 204, 216))
    r = np.random.default_rng(1)
    for i in range(40):
        u, v = r.uniform(0, 1), r.uniform(0, 1); px = x - a + u * a + v * a * 0; py = y - a * 0.5 + u * a * 0.5 + v * a; d.point((px, py), fill=(255, 255, 255))
def sh_crowd(t, d, T):
    global CROWD
    if CROWD is None: CROWD = build_crowd()
    im = navy_bg(); tq = w(110); k = ease((T - tq) / 1.5) if T > tq else 0
    if k < 0.995:
        sc = lerp(1.0, 0.01, k ** 0.7); cw, ch = int(W * sc), int(H * sc)
        cr = CROWD.resize((max(1, cw), max(1, ch)), Image.BILINEAR).rotate(160 * k, resample=Image.BILINEAR, expand=False)
        ox, oy = 540 - 540 * sc, 1220 - 1220 * sc + math.sin(T * 6) * 4 * (1 - k); im.alpha_composite(cr, (int(ox), int(oy)))
    if T > tq: glow(im, 540, 1220, 400 * (1 - k) + 80, (180, 210, 255), int(120 * k))
    ts = w(119) - 0.1; sugar(im, 540, 1220, back((T - ts) / 0.45, 1.7) if T > ts else 0)
    o = zoom(im, 1.0 + 0.03 * t)
    if T < w(110): kinetic(o, "SQUEEZE OUT THE SPACE", T - w(100), 230, 60, red=("SPACE",))
    elif T < ts: kinetic(o, "ALL 8 BILLION OF US", T - w(111), 230, 64, red=("8", "BILLION"))
    else: kinetic(o, "IN A SUGAR CUBE", T - ts, 230, 70, red=("SUGAR", "CUBE"))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    if t > d - 0.25: o = whip(o, (t - (d - 0.25)) / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.45, vig=0.8)
def redgiant(im, x, y, r, T, hot=0.0):
    col = mix((255, 110, 60), (190, 225, 255), hot); core = mix((255, 190, 120), (245, 250, 255), hot)
    glow(im, x, y, r * 3.6, col, 110); glow(im, x, y, r * 2.0, col, 170)
    d = ImageDraw.Draw(im); d.ellipse([x - r, y - r, x + r, y + r], fill=core); glow(im, x - r * 0.2, y - r * 0.2, r * 1.0, (255, 255, 245), 120)
def star_scene(T, tc):
    im = space3(T, 0, 0); k = ease((T - tc) / 0.7) if T > tc else 0
    r = lerp(380 + 10 * math.sin(T * 3), 55, k ** 0.6); redgiant(im, 540, 1000, r, T, k)
    if T > tc:
        q = T - tc; lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        R = 120 + q * 900; dl.ellipse([540 - R, 1000 - R, 540 + R, 1000 + R], outline=(200, 230, 255, int(clamp(255 - q * 200, 0, 255))), width=14)
        if k > 0.9:
            a = q * 3.2
            for sg in (0, math.pi):
                aa = a + sg; dl.polygon([(540, 1000), (540 + math.cos(aa - 0.05) * 1300, 1000 + math.sin(aa - 0.05) * 1300), (540 + math.cos(aa + 0.05) * 1300, 1000 + math.sin(aa + 0.05) * 1300)], fill=(190, 220, 255, 110))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10))); im.alpha_composite(lay)
    return im
def sh_window(t, d, T):
    def rf(c):
        r = sitter(T, 0, look=(1, -0.7), mouth="open" if t > 0.6 else "smile", brow=0.6); r.draw(c); return r
    out, _ = room(T, rf)
    WIN = D.WIN; zs = d - ZD; cx, cy = (WIN[0] + WIN[2]) / 2, (WIN[1] + WIN[3]) / 2
    z = keyed(t, [(0, 1.0), (zs, 1.45)]); czx = keyed(t, [(0, 540), (zs, cx)]); czy = keyed(t, [(0, 1100), (zs, cy)])
    o = zoom(out, z, czx, czy)
    if t > zs:
        x0, y0 = zmap(WIN[0], WIN[1], z, czx, czy); x1, y1 = zmap(WIN[2], WIN[3], z, czx, czy)
        return finish(portal(o, star_scene(T, 99), "rect", (x0, y0, x1, y1), (t - zs) / ZD), T)
    kinetic(o, "OUT IN SPACE...", T - w(121), 230, 70, red=("SPACE...",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)
def spoon(im, d, x, y, r):
    d.line([(x + r * 0.15, y + r * 0.05), (x + r * 0.75, y + r * 0.6)], fill=(200, 205, 215), width=int(r * 0.12))
    d.ellipse([x - r * 0.55, y - r * 0.32, x + r * 0.25, y + r * 0.22], fill=(215, 220, 230)); d.ellipse([x - r * 0.47, y - r * 0.26, x + r * 0.17, y + r * 0.14], fill=(170, 176, 190))
    glow(im, x - r * 0.15, y - r * 0.07, r * 0.6, (150, 210, 255), 220); d = ImageDraw.Draw(im); d.ellipse([x - r * 0.38, y - r * 0.2, x + r * 0.08, y + r * 0.06], fill=(220, 240, 255))
def sh_neutron(t, d, T):
    tc = w(131); im = star_scene(T, tc)
    o = zoom(im, 1.0 + 0.03 * t, shake=16 * max(0, 1 - (T - tc) / 0.5) if T > tc else 0, T=T)
    ks = back((T - w(135)) / 0.4, 1.6) if T > w(135) else 0
    inset(o, 540, 1520, 220, ks * (1 - ease((T - w(145) + 0.15) / 0.3)), spoon)
    if T < tc: kinetic(o, "A DEAD STAR", T - w(127), 230, 76, red=("DEAD",))
    elif T < w(135): kinetic(o, "CRUSHED", T - tc, 230, 84, red=("CRUSHED",))
    elif T < w(140): kinetic(o, "ONE TEASPOON", T - w(135), 230, 76, red=("TEASPOON",))
    elif T < w(145): kinetic(o, "1 BILLION TONNES", T - w(140), 230, 76, red=("BILLION", "TONNES"))
    else: kinetic(o, "NEUTRON STAR", T - w(145), 230, 84, red=("NEUTRON",))
    if t > d - 0.25: o = whip(o, (t - (d - 0.25)) / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.55, vig=0.8)
def sh_end(t, d, T):
    tn, tc = w(161), w(168); hov = 24 * back((T - tc) / 0.5, 1.6) + 3 * math.sin(T * 3) if T > tc else 4 * math.sin(T * 3) + 4
    aura = (0.55 + 0.25 * math.sin(T * 6)) * ease((T - w(155)) / 0.5) * (1 - ease((T - tn) / 0.6)) if T > w(155) else 0
    def rf(c):
        r = sitter(T, hov, mouth="grin" if T > tc else "smile", look=(-0.3, 0.9) if T > tc else (1, 0.1)); r.draw(c); return r
    out, _ = room(T, rf, aura=aura, gap=0.4 + 0.6 * (ease((T - tc) / 0.4) if T > tc else 0), hov=hov)
    z = keyed(T, [(0 + w(147) - 0.1, 1.0), (tn, 1.12), (d + w(147), 1.35)]); o = zoom(out, z, 640, keyed(T, [(tn, 1150), (tc, 1350)]))
    if T < w(155): kinetic(o, "THE ONLY REASON...", T - w(148), 230, 66, red=())
    elif T < w(159): kinetic(o, "ELECTRONS PUSH BACK", T - w(156), 230, 66, red=("PUSH", "BACK"))
    elif T < w(165): kinetic(o, "YOU'VE NEVER TOUCHED ANYTHING", T - w(161), 230, 52, red=("NEVER",))
    else: kinetic(o, "NOT EVEN YOUR CHAIR", T - w(165), 230, 66, red=("CHAIR",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)

SH = [(0, sh_open), (w(13) + 0.1, sh_atoms), (w(25) - .1, sh_stadium), (w(49) - .1, sh_fall), (w(56) - .1, sh_electrons), (w(71) - .1, sh_table),
      (w(85) - .1, sh_brain), (w(97) - .1, sh_crowd), (w(121) - .1, sh_window), (w(127) - .1, sh_neutron), (w(147) - .1, sh_end)]
END = WD[-1][2] + 0.7
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
def thud():
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import SR
    n = int(0.35 * SR); tt = np.arange(n) / SR; return np.sin(2 * math.pi * (70 - 30 * tt) * tt) * np.exp(-tt * 14) * 0.9
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/tc_{T:.1f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:]: place(fx, a - 0.16, whoosh(), 0.22)
    for t_ in [0.0, w(17), w(23), w(30), w(41), w(48), w(50), w(65), w(73), w(81), w(87), w(92), w(100), w(111), w(121), w(127), w(135), w(140), w(148), w(156), w(165)]: place(fx, t_, pop(), 0.28)
    for t_ in [w(8), w(41), w(56), w(119), w(145), w(163)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.8)
    for t_ in [w(75) + 0.08, w(131)]: place(fx, t_, thud(), 0.9)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/v13/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
