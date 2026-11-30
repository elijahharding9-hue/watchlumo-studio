"""Style 3.1 hybrid: teleported to the age of giant bugs. Usage: python3 bugs3.py still T.. | partN | mix"""
from eng import *
import dust3 as D
OUT = "/home/claude/v3/bugs3"
WD = json.load(open("/home/claude/v14/words.json"))
def w(i): return WD[i][1]
ZD = 0.8
def blink(T, off=0.0): return 1.0 if ((T + off) % 3.4) < 0.12 else 0.0

# ---------------- swamp set ----------------
def lyco(h=1300, seed=0, col=(70, 82, 56), leaf=(80, 130, 60)):
    """giant club-moss tree sprite; base at bottom centre of a (600 x h+300) image."""
    r = np.random.default_rng(seed); Wd, Hh = 600, h + 300; c = Cv(Wd, Hh); cx = Wd / 2; base = Hh
    tw = 54; c.poly([(cx - tw / 2 - 18, base), (cx + tw / 2 + 18, base), (cx + tw / 2, base - h * 0.85), (cx - tw / 2, base - h * 0.85)], col)
    for yy in range(int(base - h * 0.85), int(base), 26):
        for xx in (-14, 6):
            c.poly([(cx + xx, yy), (cx + xx + 8, yy + 10), (cx + xx, yy + 20), (cx + xx - 8, yy + 10)], shade(col, 0.8))
    top = base - h * 0.85
    for k, a in enumerate((-0.9, -0.35, 0.3, 0.85)):
        ex, ey = cx + math.sin(a) * 200, top - math.cos(a) * 180 - r.uniform(0, 60)
        c.line([(cx, top + 20), ((cx + ex) / 2, top - 70), (ex, ey)], col, 26)
        for j in range(26):
            aa = r.uniform(0, 2 * math.pi); L_ = r.uniform(40, 90); c.line([(ex, ey), (ex + math.cos(aa) * L_, ey + math.sin(aa) * L_ * 0.8)], leaf, 8)
    return c.out()
TREES = [lyco(1300, i, col=shade((70, 82, 56), 0.9 + 0.06 * i)) for i in range(3)]
def fern(Wd=520, Hh=520, col=(60, 120, 60), seed=1):
    c = Cv(Wd, Hh); r = np.random.default_rng(seed)
    for k in range(7):
        a = -2.6 + k * 0.36; pts = []
        for j in range(14):
            q = j / 13; pts.append((Wd / 2 + math.cos(a) * 420 * q, Hh - 10 + math.sin(a) * 440 * q + 120 * q * q))
        c.line(pts, shade(col, 0.8), 8)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            nx, ny = -(y1 - y0), (x1 - x0); n = math.hypot(nx, ny) or 1; L_ = 40 * (1 - (pts.index((x0, y0)) / 14) * 0.6)
            for sg in (-1, 1): c.line([(x0, y0), (x0 + sg * nx / n * L_ + (x1 - x0) * 0.6, y0 + sg * ny / n * L_ + (y1 - y0) * 0.6)], col, 12)
    return c.out()
FERN = fern()
def build_swamp():
    a = np.linspace(0, 1, H)[:, None]
    arr = (np.array([196, 214, 168]) * (1 - a) + np.array([130, 160, 110]) * a)[:, None, :] * np.ones((1, W, 1)); im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    glow(im, 760, 380, 700, (255, 250, 210), 120)
    far = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for i, x in enumerate((-60, 180, 420, 690, 930)):
        t = TREES[i % 3].resize((360, int(TREES[0].height * 0.6))); far.alpha_composite(t, (x - 180, 1400 - t.height))
    far = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 0)), far, 1.0); fa = far.split()[3].point(lambda v: int(v * 0.45)); far2 = Image.new("RGBA", (W, H), (150, 175, 130, 0)); far2.putalpha(fa)
    im.alpha_composite(far2.filter(ImageFilter.GaussianBlur(3)))
    for i, x in enumerate((60, 820)):
        t = TREES[i]; im.alpha_composite(t, (x - 300, 1480 - t.height))
    c = Cv(); c.rect(0, 1440, W, H, (70, 86, 62))
    for k in range(9): c.rect(0, 1460 + k * 50, W, 1470 + k * 50, (90, 110, 80, 120))
    c.ell(-300, 1470, 760, 1760, (96, 78, 52)); c.ell(-300, 1500, 740, 1760, (110, 90, 60))
    im.alpha_composite(c.out())
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle([0, 900, W, 1500], fill=(230, 240, 210, 50)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(80)))
    return im
SWAMP = build_swamp()
FG = FERN.resize((560, 560)).filter(ImageFilter.GaussianBlur(6))
def swamp(T, chars=None, camx=0.0, dim=0.0):
    out = SWAMP.copy()
    if camx: out = out.transform(out.size, Image.AFFINE, (1, 0, camx * 0.6, 0, 1, 0), resample=Image.BILINEAR)
    D.motes(out, T, n=40, box=(0, 300, W, 1500), seed=4)
    if chars:
        c = Cv(); chars(c); out.alpha_composite(c.out())
    out.alpha_composite(FG, (int(700 - camx * 1.4), 1480)); out.alpha_composite(FG.transpose(Image.FLIP_LEFT_RIGHT), (int(-260 - camx * 1.4), 1560))
    if dim: out = Image.blend(out.convert("RGB"), Image.new("RGB", (W, H), (10, 16, 26)), dim).convert("RGBA")
    return out

# ---------------- creatures ----------------
def dragonfly(c, x, y, s, T, face=-1, flap=1.0, ang=None):
    """top-down dragonfly. default: head left, tail right. wingspan ~ 370*s, body ~ 350*s."""
    th = ang if ang is not None else (0.0 if face < 0 else math.pi)
    ca, sa = math.cos(th), math.sin(th)
    def P(u, v): return (x + (u * ca - v * sa) * s, y + (u * sa + v * ca) * s)
    body, dark, hi = (40, 128, 142), (24, 86, 104), (120, 210, 210)
    for root, ph, sweep in ((0, 0.0, 0.18), (34, 0.9, 0.32)):
        for sg in (-1, 1):
            L = 185 * (0.5 + 0.5 * abs(math.cos(T * 38 * flap + ph))) if flap else 185
            dv = sg; du = sweep
            n = math.hypot(du, dv); du, dv = du / n, dv / n
            cx_, cy_ = root + du * L / 2, dv * L / 2
            pts = [P(cx_ + du * L / 2 * math.cos(q) - (-dv) * 0 + dv * 24 * math.sin(q) * sg * 0, 0) for q in ()]
            pts = []
            for q in np.linspace(0, 2 * math.pi, 28):
                a_, b_ = L / 2 * math.cos(q), 23 * math.sin(q)
                pts.append(P(cx_ + du * a_ - dv * b_, cy_ + dv * a_ + du * b_))
            c.poly(pts, (225, 242, 250, 120)); c.line(pts + [pts[0]], (175, 210, 225, 210), 2.5 * s)
            c.line([P(root, 0), P(root + du * L * 0.95, dv * L * 0.95)], (175, 210, 225, 200), 2.5 * s)
            c.circ(*P(root + du * L * 0.82, dv * L * 0.82), 6 * s, (60, 70, 80, 200))
    for k in range(13):
        u = 44 + k * 21; r_ = 17 - k * 0.7; c.circ(*P(u, 0), r_ * s, dark if k % 2 else body)
    c.circ(*P(318, 0), 8 * s, dark)
    c.circ(*P(14, 0), 34 * s, body); c.circ(*P(4, -10), 14 * s, hi)
    c.circ(*P(-36, 0), 24 * s, body)
    for sg in (-1, 1): c.circ(*P(-48, sg * 17), 19 * s, (70, 190, 140)); c.circ(*P(-54, sg * 21), 6 * s, (235, 255, 245))
def millipede(c, x0, y, s, T, n=28):
    """crawls right; head at x0, body behind (to the left)."""
    pts = []
    for k in range(n):
        u = x0 - k * 44 * s; v = y - 18 * s * math.sin(k * 0.45 - T * 5)
        pts.append((u, v))
    for k, (u, v) in reversed(list(enumerate(pts))):
        ph = T * 14 - k * 0.8
        for sg in (-1, 1):
            lx = u + math.sin(ph + (0 if sg > 0 else math.pi)) * 16 * s; c.line([(u, v + 10 * s), (lx, v + 58 * s)], (60, 40, 30), 9 * s)
        c.rect(u - 26 * s, v - 40 * s, u + 26 * s, v + 30 * s, (96, 62, 44), 18 * s); c.rect(u - 26 * s, v - 40 * s, u + 26 * s, v - 22 * s, (140, 96, 64), 10 * s)
        c.rect(u - 26 * s, v + 14 * s, u + 26 * s, v + 30 * s, (70, 44, 32), 10 * s)
    u, v = pts[0]; c.circ(u + 30 * s, v - 2 * s, 34 * s, (80, 50, 36)); c.circ(u + 46 * s, v - 14 * s, 8 * s, (20, 20, 20))
    c.line([(u + 50 * s, v - 20 * s), (u + 110 * s, v - 70 * s + 10 * s * math.sin(T * 8))], (60, 40, 30), 6 * s); c.line([(u + 50 * s, v - 10 * s), (u + 120 * s, v - 30 * s + 10 * s * math.cos(T * 7))], (60, 40, 30), 6 * s)

# ---------------- shots ----------------
def phone_guy(T, x=700, look_phone=True, **kw):
    r = Rig(x=x, fy=1640, s=1.4, face=-1, handR=(50, 55), handL=(-22, 236), handshapeR="fist", look=(1, 0.75) if look_phone else (1, 0), mouth="smile")
    r.blink = blink(T); r.__dict__.update(kw); return r
PH = [None]
def phone(c, hx, hy, s=1.4):
    box = (hx - 34 * s, hy - 112 * s, hx + 34 * s, hy + 8 * s); c.rect(*box, (22, 22, 30), 12 * s)
    c.rect(box[0] + 5 * s, box[1] + 7 * s, box[2] - 5 * s, box[3] - 7 * s, (120, 220, 255), 8 * s)
    c.circ(hx, hy + 2 * s, 24 * s, INK); c.circ(hx - 26 * s, hy - 30 * s, 11 * s, INK)
    return box
def sh_open(t, d, T):
    def chars(c):
        r = phone_guy(T, mouth="open" if T > w(3) else "smile", brow=0.8 if T > w(3) else 0); r.draw(c)
        hx, hy = r.hand_pos; PH[0] = phone(c, hx, hy)
    out = D.room_scene(T, chars); glow(out, (PH[0][0] + PH[0][2]) / 2, (PH[0][1] + PH[0][3]) / 2, 240, (140, 220, 255), int(130 + 60 * math.sin(T * 12)))
    zs = d - ZD; pcx, pcy = (PH[0][0] + PH[0][2]) / 2, (PH[0][1] + PH[0][3]) / 2
    z = keyed(t, [(0, 1.25), (zs, 2.2)]); cx = keyed(t, [(0, 640), (zs, pcx)]); cy = keyed(t, [(0, 1050), (zs, pcy)])
    o = zoom(out, z, cx, cy)
    if t > zs:
        from touch3 import zmap
        x0, y0 = zmap(PH[0][0] + 6, PH[0][1] + 8, z, cx, cy); x1, y1 = zmap(PH[0][2] - 6, PH[0][3] - 8, z, cx, cy)
        return finish(portal(o, earth_img(0, T), "rect", (x0, y0, x1, y1), (t - zs) / ZD), T)
    kinetic(o, "TELEPORTED", T + 0.3, 230, 84, red=("TELEPORTED",))
    return finish(o, T)
def earth_img(t, T):
    im = space3(T, t * 20, 0); planet3(im, 540, 1000, 360, -T * 30 - 40); return im
def sh_earth(t, d, T):
    im = earth_img(t, T); zz = 1.0 + 2.5 * ease((t - (d - 0.45)) / 0.45) if t > d - 0.45 else 1.0
    o = zoom(im, zz, 540, 1000)
    n = int(300 * eout(t / (d - 0.3))); kinetic(o, f"{n} MILLION YEARS AGO", 1.0, 230, 64, red=(str(n), "MILLION"), box=True)
    if t > d - 0.25: o = Image.blend(o.convert("RGB"), Image.new("RGB", (W, H), (255, 255, 255)), ease((t - (d - 0.25)) / 0.25)).convert("RGBA")
    return finish(o, T, lut=LUT_NIGHT, bloom=0.45, vig=0.8)
def sh_arrive(t, d, T):
    th, td = w(14), w(17)
    def chars(c):
        turned = T > th
        r = Rig(x=330, fy=1560, s=1.25, face=1 if turned else -1, mouth="open" if turned else "flat", brow=1.0 if T > td else 0.3,
                look=(1, -0.6) if turned else (1, 0.2)); r.blink = blink(T)
        if T > td: r.handR = (105, 70); r.handL = (-95, 70); r.handshapeR = r.handshapeL = "open"; r.lean = -0.1
        r.draw(c)
        if T > td - 0.4:
            k = ease((T - (td - 0.4)) / 1.2); dragonfly(c, lerp(1300, 700, k) + 20 * math.sin(T * 3), lerp(620, 860, k) + 18 * math.sin(T * 5), 1.25, T)
    out = swamp(T, chars)
    o = zoom(out, keyed(t, [(0, 1.15), (d, 1.28)]), 560, 1150)
    if t < 0.35: o = Image.blend(o.convert("RGB"), Image.new("RGB", (W, H), (255, 255, 255)), 1 - t / 0.35).convert("RGBA")
    if T < td: kinetic(o, "THE FIRST THING YOU HEAR...", T - w(10), 230, 52, red=("HEAR...",))
    else: kinetic(o, "PIGEON-SIZED DRAGONFLY", T - td, 230, 58, red=("PIGEON-SIZED",))
    return finish(o, T)
def sh_wings(t, d, T):
    tw_ = w(26)
    def chars(c):
        arm = T > tw_
        r = Rig(x=330, fy=1560, s=1.25, face=1, mouth="grin" if arm else "open", brow=0.6, look=(1, -0.2)); r.blink = blink(T)
        if arm: k = ease((T - tw_) / 0.4); r.handR = (lerp(22, 235, k), lerp(236, 0, k)); r.handshapeR = "open"
        r.draw(c); dragonfly(c, 600 + 10 * math.sin(T * 2), 520 + 12 * math.sin(T * 4), 1.0, T, ang=math.pi / 2)
    out = swamp(T, chars)
    o = zoom(out, keyed(t, [(0, 1.25), (d, 1.4)]), 560, 1000)
    if T > tw_ + 0.3:
        k = ease((T - tw_ - 0.3) / 0.4); dd = ImageDraw.Draw(o); from touch3 import zmap
        z = keyed(t, [(0, 1.25), (d, 1.4)]); y_ = 610
        (ax, _), (bx, _) = zmap(600 - 185, 0, z, 560, 1000), zmap(600 - 185 + 370 * k, 0, z, 560, 1000)
        _, ay = zmap(0, y_, z, 560, 1000)
        dd.line([(ax, ay), (bx, ay)], fill=RED, width=8); dd.line([(ax, ay - 24), (ax, ay + 24)], fill=RED, width=8); dd.line([(bx, ay - 24), (bx, ay + 24)], fill=RED, width=8)
    if T < tw_: kinetic(o, "MEGANEURA", T - w(24), 230, 84, red=("MEGANEURA",))
    else: kinetic(o, "70 CM WINGS", T - tw_, 230, 76, red=("70", "CM"))
    return finish(o, T)
def sh_feet(t, d, T):
    tm = w(42)
    def chars(c):
        sc = T > tm + 0.3
        r = Rig(x=330 - 30 * ease((T - tm - 0.3) / 0.3) if sc else 330, fy=1560 - (40 * math.sin(clamp((T - tm - 0.3) / 0.4) * math.pi) if sc else 0), s=1.25, face=1,
                mouth="open" if sc else "flat", brow=1.0 if sc else 0.2, look=(1, 1)); r.blink = blink(T)
        if sc: r.handR = (110, 50); r.handL = (-100, 50); r.handshapeR = r.handshapeL = "open"; r.lean = -0.15
        r.draw(c)
        if T > tm - 0.6: hx = lerp(-200, 1300, clamp((T - (tm - 0.6)) / 6.0)); millipede(c, hx, 1660, 1.3, T)
    out = swamp(T, chars)
    cy = keyed(T, [(w(36), 1000), (w(38) + 0.4, 1085)]); o = zoom(out, 1.15, 540, cy)
    kb = back((T - w(46)) / 0.4, 1.6) if T > w(46) else 0
    def bed(im_, d_, x, y, r):
        d_.rectangle([x - r * 0.75, y - r * 0.1, x + r * 0.55, y + r * 0.25], fill=(240, 240, 245)); d_.rectangle([x - r * 0.75, y + r * 0.25, x + r * 0.55, y + r * 0.38], fill=(140, 96, 64))
        d_.rectangle([x - r * 0.8, y - r * 0.45, x - r * 0.68, y + r * 0.5], fill=(140, 96, 64)); d_.ellipse([x - r * 0.65, y - r * 0.3, x - r * 0.25, y - r * 0.05], fill=(255, 255, 255))
        d_.rectangle([x - r * 0.3, y - r * 0.22, x + r * 0.55, y + r * 0.02], fill=(90, 130, 210))
        d_.line([(x - r * 0.75, y + r * 0.62), (x + r * 0.55, y + r * 0.62)], fill=WHITE, width=5); d_.text((x, y + r * 0.78), "2 M", font=F(int(r * 0.2), True), fill=WHITE, anchor="mm")
    from touch3 import inset
    inset(o, 780, 640, 200, kb * (1 - ease((T - w(47)) / 0.3)), bed)
    if T < w(41): kinetic(o, "DOWN BY YOUR FEET?", T - w(36), 230, 64, red=("FEET?",))
    elif T < w(47): kinetic(o, "LONGER THAN YOUR BED", T - w(42), 230, 60, red=("BED",))
    elif T < w(49): kinetic(o, "ARTHROPLEURA", T - w(47), 230, 84, red=("ARTHROPLEURA",))
    else: kinetic(o, "2.5 METRES LONG", T - w(49), 230, 72, red=("2.5", "METRES"))
    return finish(o, T)
def sh_why(t, d, T):
    def chars(c):
        r = Rig(x=540, fy=1560, s=1.35, face=1, mouth="frown", brow=0.9, look=(0.3, -0.5), handR=(90, 120), handL=(90, 120), handshapeR="open", handshapeL="open")
        r.blink = blink(T); r.tilt = 0.4 * math.sin(T * 2); r.draw(c)
        dragonfly(c, 860 - t * 120, 560 + 20 * math.sin(T * 4), 0.75, T)
    out = swamp(T, chars, camx=-80)
    o = zoom(out, keyed(t, [(0, 1.2), (d, 1.3)]), 540, 1000)
    kinetic(o, "WHY IS EVERYTHING MASSIVE?", T - w(54), 230, 52, red=("MASSIVE?",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)
def bubbles(im, T, n=40, seed=3, box=(0, 300, W, 1600)):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay); r = np.random.default_rng(seed)
    for i in range(n):
        x = r.uniform(box[0], box[2]) + math.sin(T * 1.3 + i) * 20; y = box[3] - ((r.uniform(0, 1) * (box[3] - box[1]) + T * 90) % (box[3] - box[1])); s = r.uniform(16, 34)
        d.ellipse([x - s, y - s, x + s, y + s], outline=(220, 245, 255, 200), width=4); d.text((x, y), "O2", font=F(int(s * 0.8), True), fill=(220, 245, 255, 210), anchor="mm")
    im.alpha_composite(lay)
def sh_air(t, d, T):
    out = swamp(T, None, dim=0.55); bubbles(out, T)
    d_ = ImageDraw.Draw(out)
    for (x, tg, pct, col, lab) in ((330, w(65), 35, (240, 110, 70), "THEN"), (750, w(71), 21, (90, 150, 240), "NOW")):
        if T < tg: continue
        k = back((T - tg) / 0.5, 1.3); hgt = pct * 24 * k
        d_.rounded_rectangle([x - 120, 1500 - hgt, x + 120, 1500], radius=24, fill=col)
        d_.text((x, 1500 - hgt - 70), f"{pct}%", font=F(96, True), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(12, 12, 22))
        d_.text((x, 1570), lab, font=F(64, True), fill=WHITE, anchor="mm")
    o = zoom(out, 1.0 + 0.02 * t)
    if T < w(65): kinetic(o, "THE AIR", T - w(59), 230, 84, red=("AIR",))
    elif T < w(71): kinetic(o, "35% OXYGEN", T - w(65), 230, 80, red=("35%",))
    else: kinetic(o, "TODAY: 21%", T - w(71), 230, 80, red=("21%",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    if t > d - 0.25: o = whip(o, (t - (d - 0.25)) / 0.25, 1)
    return finish(o, T)
def sh_tubes(t, d, T):
    from touch3 import navy_bg
    im = navy_bg(); grow = 1.0 + 0.25 * back((T - w(93)) / 0.6, 1.4) if T > w(93) else 1.0
    s = 1.8 * grow; x, y = 540 - 135 * s, 1000
    c = Cv(); dragonfly(c, x, y, s, T, flap=0.25); im.alpha_composite(c.out())
    if T > w(79):
        k = ease((T - w(79)) / 0.6); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        main = [(x - 40 * s, y), (x + 300 * s * k, y + 16 * s * k)]; dl.line(main, fill=(130, 230, 255, 255), width=10)
        for j in range(7):
            u = x + (-20 + j * 48) * s
            if u > main[1][0]: break
            dl.line([(u, y + 4 * s), (u - 10 * s, y + 34 * s)], fill=(130, 230, 255, 255), width=7); dl.ellipse([u - 10 * s - 9, y + 34 * s - 9, u - 10 * s + 9, y + 34 * s + 9], fill=(230, 250, 255))
        for j in range(14):
            q = ((T * 0.6 + j / 14) % 1); px = lerp(main[0][0], main[1][0], q); dl.ellipse([px - 9, y - 9 + 16 * s * q * k, px + 9, y + 9 + 16 * s * q * k], fill=(255, 255, 255, 255))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6))); im.alpha_composite(lay)
    o = zoom(im, 1.0)
    if T < w(79): kinetic(o, "NO LUNGS", T - w(74), 230, 84, red=("NO",))
    elif T < w(87): kinetic(o, "TINY AIR TUBES", T - w(80), 230, 76, red=("TUBES",))
    else: kinetic(o, "MORE OXYGEN = BIGGER", T - w(87), 230, 62, red=("BIGGER",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.45, vig=0.8)
def sh_forest(t, d, T):
    out = swamp(T, None, camx=-120 + 60 * t)
    bubbles(out, T, n=26, seed=8, box=(0, 200, W, 1300))
    o = zoom(out, keyed(t, [(0, 1.3), (d, 1.1)]), 540, keyed(t, [(0, 700), (d, 900)]))
    kinetic(o, "GIANT SWAMP FORESTS", T - w(101), 230, 64, red=("SWAMP",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)
# cross-section
def build_section():
    a = np.linspace(0, 1, H)[:, None]
    arr = (np.array([196, 214, 168]) * (1 - a) + np.array([150, 175, 130]) * a)[:, None, :] * np.ones((1, W, 1)); im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    c = Cv(); c.rect(0, 820, W, 1060, (80, 110, 90)); c.rect(0, 1060, W, H, (92, 70, 50))
    for k in range(10): c.rect(0, 1080 + k * 84, W, 1096 + k * 84, (84, 64, 46))
    im.alpha_composite(c.out()); return im
SECTION = build_section()
TR = [t_.resize((int(t_.width * 0.62), int(t_.height * 0.62))) for t_ in TREES]
def sh_coal(t, d, T):
    td_, ts, tb, tm, tc = w(107), w(109), w(113), w(116), w(121)
    im = SECTION.copy()
    for i, x in enumerate((200, 540, 880)):
        tr = TR[i % 3]; lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bx, by = x, 1060
        lay.alpha_composite(tr, (int(bx - tr.width / 2), int(by - tr.height)))
        rot = 82 * ease((T - td_ - i * 0.15) / 0.6) * (1 if i % 2 else -1) if T > td_ else 0
        sink = 220 * ease((T - ts) / 1.0) if T > ts else 0
        if rot: lay = lay.rotate(rot, center=(bx, by), resample=Image.BICUBIC)
        if sink: lay = lay.transform(lay.size, Image.AFFINE, (1, 0, 0, 0, 1, -sink), resample=Image.BILINEAR)
        if T > ts: lay = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 0)), lay, 1.0); lay = ImageChops.multiply(lay, Image.new("RGBA", (W, H), mix((255, 255, 255), (120, 100, 80), ease((T - ts) / 1.0)) + (255,)))
        if T > tc: lay.putalpha(lay.split()[3].point(lambda v: int(v * (1 - ease((T - tc) / 0.4)))))
        im.alpha_composite(lay)
    c = Cv(); water = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(water).rectangle([0, 820, W, 1060], fill=(80, 130, 110, 110)); im.alpha_composite(water)
    if T > tb:
        k = clamp((T - tb) / 2.0)
        for j, col in enumerate(((196, 168, 120), (160, 150, 140), (180, 140, 100), (140, 120, 104), (200, 180, 140))):
            kj = ease(k * 5 - j); top = 820 - 140 * j
            if kj > 0: c.rect(0, lerp(-200, top - 140, 0) if False else top - 140 * kj, W, 1080 - 0 * j if j == 0 else top, col)
        im.alpha_composite(c.out())
    if T > tc:
        k = ease((T - tc) / 0.4); d_ = ImageDraw.Draw(im); y0, y1 = lerp(1080, 1180, k), lerp(1420, 1300, k)
        d_.rectangle([0, y0, W, y1], fill=(22, 22, 28))
        r = np.random.default_rng(5)
        for i in range(60): x = r.uniform(0, W); y = r.uniform(y0, y1); s = r.uniform(4, 12); d_.polygon([(x, y - s), (x + s, y), (x, y + s), (x - s, y)], fill=(70, 72, 86))
        glow(im, 540, (y0 + y1) / 2, 500, (255, 160, 80), int(60 * (0.6 + 0.4 * math.sin(T * 6))))
    cy = keyed(T, [(tb, 960), (tm, 1150)]); o = zoom(im, keyed(T, [(w(104), 1.0), (tb, 1.05), (tc, 1.25)]), 540, cy, shake=14 * max(0, 1 - (T - tc) / 0.35) if T > tc else 0, T=T)
    if T < ts: kinetic(o, "THE TREES DIED", T - w(104), 230, 72, red=("DIED",))
    elif T < tb: kinetic(o, "SANK INTO THE SWAMP", T - ts, 230, 64, red=("SANK",))
    elif T < tm: kinetic(o, "GOT BURIED", T - tb, 230, 76, red=("BURIED",))
    elif T < tc: kinetic(o, "MILLIONS OF YEARS", T - tm, 230, 72, red=("MILLIONS",))
    else: kinetic(o, "CRUSHED INTO COAL", T - tc, 230, 70, red=("COAL",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    if t > d - 0.25: o = whip(o, (t - (d - 0.25)) / 0.25, 1)
    return finish(o, T)
def build_town():
    a = np.linspace(0, 1, H)[:, None]
    arr = (np.array([236, 170, 120]) * (1 - a) + np.array([130, 110, 120]) * a)[:, None, :] * np.ones((1, W, 1)); im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    glow(im, 300, 560, 600, (255, 210, 150), 120); c = Cv(); r = np.random.default_rng(3)
    for x in (80, 330, 620, 900): c.rect(x, 520, x + 60, 1300, (110, 70, 60)); c.rect(x - 8, 510, x + 68, 540, (90, 56, 48))
    x = -20
    while x < W:
        wd = r.uniform(170, 230); c.rect(x, 1120, x + wd, 1560, (170, 84, 66)); c.poly([(x - 10, 1120), (x + wd / 2, 1040), (x + wd + 10, 1120)], (80, 84, 96))
        for yy in (1190, 1330):
            for xx in (x + 30, x + wd - 80): c.rect(xx, yy, xx + 50, yy + 80, (255, 214, 130) if r.uniform() < 0.6 else (60, 50, 50), 4)
        c.rect(x + wd / 2 - 30, 1440, x + wd / 2 + 30, 1560, (70, 50, 46)); x += wd + 6
    c.rect(0, 1560, W, H, (110, 104, 100))
    for k in range(10):
        for j in range(16): c.rect(j * 70 + (35 if k % 2 else 0), 1580 + k * 36, j * 70 + 64 + (35 if k % 2 else 0), 1610 + k * 36, (126, 120, 116), 4)
    im.alpha_composite(c.out()); return im
TOWN = build_town()
def smoke(im, T, xs=(110, 360, 650, 930), top=510):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, x in enumerate(xs):
        for k in range(10):
            q = ((T * 0.25 + k / 10 + i * 0.13) % 1); px = x + q * 260 + math.sin(T + k) * 20; py = top - q * 520; s = 30 + q * 110
            d.ellipse([px - s, py - s, px + s, py + s], fill=(90, 86, 92, int(170 * (1 - q))))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))
def pitwheel(c, x, y, r, T):
    c.line([(x - 150, 1560), (x, y)], (50, 46, 50), 22); c.line([(x + 150, 1560), (x, y)], (50, 46, 50), 22); c.line([(x - 100, 1300), (x + 100, 1300)], (50, 46, 50), 14)
    c.arc([x - r, y - r, x + r, y + r], 0, 360, (40, 38, 44), 16)
    for k in range(8): a = T * 1.5 + k * math.pi / 4; c.line([(x, y), (x + math.cos(a) * r, y + math.sin(a) * r)], (40, 38, 44), 8)
    c.circ(x, y, 20, (40, 38, 44))
def sh_town(t, d, T):
    out = TOWN.copy(); smoke(out, T); c = Cv(); pitwheel(c, 840, 760, 120, T)
    cx_ = lerp(-260, 560, ease(clamp(t / (d * 0.85))))
    r = Rig(x=cx_ - 210, fy=1700, s=1.2, face=1, mouth="smile", look=(1, 0.2), hair="cap"); r.blink = blink(T)
    walk_pose(r, walk_phase(cx_ + 260, 1.2) if t < d * 0.85 else 0); r.handR = (150, 120); r.handL = (150, 126); r.lean = 0.12; r.draw(c)
    c.rect(cx_ - 120, 1530, cx_ + 160, 1660, (60, 58, 64), 10)
    for k in range(9): c.circ(cx_ - 90 + k * 30, 1528 - (k % 3) * 14, 26, (24, 24, 30))
    for wx in (cx_ - 70, cx_ + 110): c.circ(wx, 1680, 28, (40, 38, 44)); c.circ(wx, 1680, 10, (120, 116, 120))
    out.alpha_composite(c.out())
    o = zoom(out, keyed(t, [(0, 1.05), (d, 1.15)]), 540, 1150)
    if T < w(130): kinetic(o, "300 MILLION YEARS LATER", T - w(124), 230, 56, red=("300", "MILLION"))
    elif T < w(141): kinetic(o, "BRITAIN DUG IT UP", T - w(130), 230, 70, red=("BRITAIN",))
    else: kinetic(o, "THE INDUSTRIAL REVOLUTION", T - w(141), 230, 54, red=("INDUSTRIAL",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    if t > d - 0.25: o = whip(o, (t - (d - 0.25)) / 0.25, 1)
    return finish(o, T, bloom=0.4)
def sh_back(t, d, T):
    def chars(c): dragonfly(c, lerp(1250, -300, t / (w(157) - w(144))), 900 + 80 * math.sin(T * 2), 1.1, T)
    out = swamp(T, chars, camx=-40 * t)
    o = zoom(out, 1.2, 540, 1000)
    if T < w(152): kinetic(o, "THAT DRAGONFLY...", T - w(145), 230, 70, red=("DRAGONFLY...",))
    else: kinetic(o, "THE FOREST IT FLEW THROUGH", T - w(152), 230, 54, red=("FOREST",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    if t > d - 0.25: o = whip(o, (t - (d - 0.25)) / 0.25, 1)
    return finish(o, T)
def sh_city(t, d, T):
    out = D.NIGHT.copy(); c = Cv()
    r = Rig(x=540, fy=1720, s=1.3, face=-1, handR=(50, 55), handshapeR="fist", look=(-0.5, -0.9) if t > 0.5 else (1, 0.75), mouth="grin" if t > 0.5 else "smile"); r.blink = blink(T); r.draw(c)
    hx, hy = r.hand_pos; phone(c, hx, hy, 1.3)
    dragonfly(c, lerp(1200, -300, t / d), 520 + 40 * math.sin(T * 3), 0.55, T)
    out.alpha_composite(c.out()); glow(out, hx, hy - 70, 200, (140, 220, 255), 140)
    o = zoom(out, keyed(t, [(0, 1.1), (d, 1.25)]), 540, 1250)
    kinetic(o, "BUILT THE MODERN WORLD", T - w(158), 230, 58, red=("MODERN", "WORLD"))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5)

SH = [(0, sh_open), (w(6), sh_earth), (w(9) - .05, sh_arrive), (w(23) - .1, sh_wings), (w(36) - .1, sh_feet), (w(54) - .1, sh_why),
      (w(59) - .1, sh_air), (w(74) - .1, sh_tubes), (w(96) - .1, sh_forest), (w(104) - .1, sh_coal), (w(124) - .1, sh_town), (w(144) - .1, sh_back), (w(157) - .1, sh_city)]
END = WD[-1][2] + 0.8
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/bg_{T:.1f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    from touch3 import thud
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:]:
        if fn not in (sh_arrive,): place(fx, a - 0.16, whoosh(), 0.22)
    place(fx, w(9) - 0.3, whoosh(0.5), 0.3)
    for t_ in [0.0, w(10), w(17), w(26), w(36), w(42), w(49), w(54), w(65), w(71), w(74), w(80), w(87), w(101), w(104), w(109), w(113), w(116), w(124), w(130), w(141), w(145), w(152), w(158)]: place(fx, t_, pop(), 0.28)
    for t_ in [w(24), w(26) + 0.7, w(47), w(65), w(161)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.8)
    for t_ in [w(42) + 0.3, w(121)]: place(fx, t_, thud(), 0.9)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/v14/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
