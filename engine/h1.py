"""Absurd True History: the Great Molasses Flood (story + new shot style, loop). Usage: python3 h1.py still T.. | sheet | partN | mix"""
from eng import *
from shots import *
import meteor3 as M
from touch3 import thud
import iron3 as I
import c1 as C
OUT = "/home/claude/v3/h1"; JOB = "/home/claude/h1"
WD = json.load(open(f"{JOB}/words.json"))
def w(i): return WD[i][1]
END = 44.81
stamp = M.stamp; vgrad = I.vgrad; blink = M.blink
YEL = (250, 204, 40); MOL = (92, 46, 18); MOL_HI = (150, 86, 40); MOL_D = (60, 28, 10)
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0
def lbl(o, T, items, size=70):
    cur = None
    for t0, tx, rd in items:
        if T >= t0 - 0.1: cur = (t0, tx, rd)
    if cur: kinetic(o, cur[1], T - (cur[0] - 0.1), 230, size if len(cur[1]) < 20 else int(size * 0.8), red=tuple(cur[2]) if isinstance(cur[2], (list, tuple)) else (cur[2],))
def fin(o, T, lut=LUT_DAY, bloom=0.3, vig=0.85): return finish(o, T, lut=lut, bloom=bloom, vig=vig)
def shake(o, T, a): return o if not a else o.transform(o.size, Image.AFFINE, (1, 0, a * math.sin(T * 61), 0, 1, a * math.cos(T * 53)), resample=Image.BICUBIC)
SEPIA = grade_lut((40, 26, 14), (255, 236, 200), 1.08)

# ---------------- sets & props ----------------
def bricks(c, x0, y0, x1, y1, col=(150, 80, 60)):
    c.rect(x0, y0, x1, y1, col)
    for y in range(int(y0), int(y1), 40):
        off = 0 if (y // 40) % 2 else 40
        for x in range(int(x0) - off, int(x1), 80): c.rect(max(x0, x + 3), y + 3, min(x1, x + 77), y + 37, shade(col, 1.06), 2)
def street_set(T, sky=((200, 210, 220), (235, 225, 205)), wave_x=None):
    im = vgrad(*sky); c = Cv()
    bricks(c, -20, 700, 330, 1560, (150, 80, 60)); bricks(c, 750, 650, 1100, 1560, (130, 90, 70))
    for x0 in (-20, 750):
        for row in range(4):
            for col_ in range(3): c.rect(x0 + 40 + col_ * 100, 760 + row * 190, x0 + 100 + col_ * 100, 860 + row * 190, (60, 70, 90), 4)
    c.rect(0, 520, W, 560, (60, 60, 66));
    for x in range(140, W, 380): c.rect(x, 560, x + 22, 1560, (60, 60, 66))   # elevated railway
    c.rect(0, 1560, W, H, (120, 110, 100))
    for x in range(0, W, 70): c.rect(x, 1580, x + 60, 1610, (110, 100, 92), 6)   # cobbles
    im.alpha_composite(c.out()); return im
def tank(c, x, base, s=1.0, crack=0.0, T=0.0):
    w_, h_ = 360 * s, 620 * s
    c.rect(x - w_, base - h_, x + w_, base, (140, 140, 132)); c.ell(x - w_, base - h_ - 50 * s, x + w_, base - h_ + 50 * s, (160, 160, 152))
    for row in range(8):
        for i in range(14): c.circ(x - w_ + 20 * s + i * 52 * s, base - h_ + 60 * s + row * 75 * s, 7 * s, (100, 100, 94))
    c.line([(x - w_, base - h_ * 0.6), (x + w_, base - h_ * 0.6)], (110, 110, 104), 6 * s)
    if crack > 0:
        pts = [(x - 40 * s, base), (x - 10 * s, base - 200 * s * crack), (x - 50 * s, base - 380 * s * crack), (x + 10 * s, base - 600 * s * crack)]
        c.line(pts, MOL_D, 26 * s); c.line(pts, MOL, 16 * s)
def wave(c, x_front, base, h, T, facing=1):
    """a big curling wave of molasses: low at the back, rising to a crest that curls forward at x_front"""
    R = max(90, h * 0.2); cx, cy = x_front - R * 0.5, base - h + R
    pts = [(-300, base)]
    for i in range(30):
        q = i / 29; x = lerp(-300, cx - R * 0.6, q); y = base - h * (0.3 + 0.62 * q ** 1.6) + 14 * math.sin(x / 55 + T * 5) * (1 - q)
        pts.append((x, y))
    for a in np.linspace(math.pi * 0.85, -0.35, 16): pts.append((cx + math.cos(a) * R, cy - math.sin(a) * R))   # crest curling forward
    pts += [(cx + R * 0.55, cy + R * 0.6), (x_front + R * 0.2, base - h * 0.35), (x_front + R * 0.9, base)]
    c.poly(pts, MOL)
    hi = [(x, y + 26) for x, y in pts[12:31]]; c.line(hi, MOL_HI, 28)   # glossy band along the top
    for k_ in range(1, 5):   # flow lines following the slope, so it reads as moving liquid
        fl = [(x - 40 * k_, y + 90 * k_ + 10 * math.sin(x / 40 + T * 6 + k_)) for x, y in pts[6:30]]; c.line(fl, MOL_D, 10)
    c.arc([cx - R * 0.6, cy - R * 0.2, cx + R * 0.9, cy + R * 1.1], 200, 330, MOL_D, R * 0.12)   # shadow under the curling lip
    for i in range(6):
        dx = cx - R - i * 150; y0 = base - h * (0.3 + 0.62 * max(0, (dx + 300) / (cx - R * 0.6 + 300)) ** 1.6) + 30; L = 60 + 40 * math.sin(T * 3 + i)
        c.line([(dx, y0), (dx + 6, y0 + L)], MOL_HI, 14); c.circ(dx + 6, y0 + L, 12, MOL_HI)   # drips
    for i in range(10): q = (T * 1.5 + i / 10) % 1; c.circ(cx + R + 200 * q, cy - R * 0.3 + 600 * q * q, 14, MOL)   # splatter flying off the crest
def horse(c, x, y, s, T, stuck=0.0):
    """side-view horse facing right: body, legs, arched neck, long head, ear, mane, tail"""
    col = (140, 96, 62); dk = (100, 66, 42)
    c.line([(x - 160 * s, y - 200 * s), (x - 230 * s, y - 120 * s + 20 * s * math.sin(T * 4))], dk, 26 * s)   # tail
    for dx, ph in ((-120, 0), (-80, 1.5), (90, 0.7), (130, 2.2)): c.line([(x + dx * s, y - 150 * s), (x + dx * s + 8 * s * math.sin(T * 7 + ph), y - 70 * s), (x + dx * s, y)], dk if dx in (-80, 130) else col, 24 * s)
    c.ell(x - 170 * s, y - 260 * s, x + 170 * s, y - 130 * s, col)
    c.poly([(x + 110 * s, y - 230 * s), (x + 160 * s, y - 250 * s), (x + 240 * s, y - 400 * s), (x + 190 * s, y - 410 * s)], col)   # neck
    c.poly([(x + 190 * s, y - 420 * s), (x + 250 * s, y - 410 * s), (x + 330 * s, y - 330 * s), (x + 300 * s, y - 300 * s)], col)   # head
    c.poly([(x + 200 * s, y - 420 * s), (x + 210 * s, y - 470 * s), (x + 228 * s, y - 418 * s)], dk)   # ear
    c.line([(x + 195 * s, y - 410 * s), (x + 150 * s, y - 280 * s), (x + 115 * s, y - 230 * s)], (60, 40, 28), 16 * s)   # mane
    c.circ(x + 250 * s, y - 385 * s, 9 * s, INK); c.circ(x + 318 * s, y - 318 * s, 6 * s, (60, 40, 28))
    if stuck: c.rect(x - 300 * s, y - 150 * s * stuck, x + 300 * s, y + 60 * s, MOL, 30 * s); c.ell(x - 300 * s, y - 175 * s * stuck, x + 300 * s, y - 125 * s * stuck, MOL_HI)
def sandwich_hold(c, x, y):
    c.rect(x - 90, y - 10, x + 90, y + 30, (214, 156, 86), 16); c.rect(x - 90, y - 40, x + 90, y - 10, (200, 70, 60), 6); c.rect(x - 92, y - 70, x + 92, y - 36, (222, 164, 90), 20)
def candles(c, T, n):
    for i in range(n):
        x = 160 + (i % 7) * 125; y = 1250 + (i // 7) * 160
        c.rect(x - 18, y - 70, x + 18, y + 40, (240, 232, 214), 6); f = 6 * math.sin(T * 9 + i)
        c.ell(x - 12 + f * 0.3, y - 118, x + 12 + f * 0.3, y - 74, (255, 200, 90)); c.ell(x - 6, y - 104, x + 6, y - 82, (255, 245, 200))

# ---------------- hook / loop ----------------
LOOPL = END - (w(139) - 0.05)
def hook_scene(Tm, label_t):
    lp = math.sin(math.pi * Tm / END)
    im = street_set(Tm); c = Cv()
    bw = Cv(); wave(bw, 380 + 30 * math.sin(Tm * 2 + 1), 1700, 900, Tm + 1); lay = bw.out(); lay = Image.eval(lay, lambda v: v) ; c.im.alpha_composite(bw.im)   # a second crest behind
    wave(c, 700 + 30 * math.sin(Tm * 2), 1760, 1250, Tm)
    debris(c, Tm, 450, 1300, n=16, seed=3, cols=((90, 70, 50), (140, 110, 80), (60, 60, 66)))
    r = Rig(x=880, fy=1880, s=0.8, face=1, look=(-1, -0.2)); run_pose(r, Tm, 1.6); r.look = (-1, -0.1); r.blink = 0; r.draw(c)
    im.alpha_composite(c.out())
    o = cam(im, Tm % 2.4, 2.4, "push", (560, 1100), 0.15); o = shake(o, Tm, 5)
    kinetic(o, "A WAVE OF SYRUP", label_t, 230, 76, red=("SYRUP",)); kinetic(o, "TALLER THAN A HOUSE", label_t - 0.15, 380, 56, red=("HOUSE",))
    return fin(o, Tm, SEPIA, 0.3, 0.9)
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - (w(139) - 0.05))

# ---------------- shots ----------------
def s_boston(t, d, T):
    im = street_set(T); c = Cv()
    tank(c, 540, 1560, 0.45); x = lerp(-200, 1300, (t / d) * 0.6 + 0.1); horse(c, x, 1760, 0.7, T); c.rect(x - 400, 1580, x - 160, 1700, (100, 70, 50), 10); c.circ(x - 360, 1730, 40, (60, 40, 30)); c.circ(x - 200, 1730, 40, (60, 40, 30))
    for i, xx in enumerate((120, 860)): r = Rig(x=xx + 60 * t, fy=1860, s=0.9, face=1, look=(1, 0), mouth="smile", hat="trilby", outfit="coat", col=[((90, 70, 60), (70, 54, 46)), ((60, 70, 60), (46, 54, 46))][i]); walk_pose(r, T * 6 + i * 2); r.blink = blink(T, i); r.draw(c)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_r", (540, 1200)); lbl(o, T, [(w(13), "LUNCHTIME", "LUNCHTIME"), (w(16), "BOSTON, 1919", "1919")], 82)
    return fin(o, T, SEPIA)
def s_lunch(t, d, T):
    im = street_set(T, ((150, 200, 240), (230, 220, 190))); glow(im, 880, 300, 400, (255, 240, 170), 180); c = Cv(); c.circ(880, 300, 90, (255, 240, 170))
    c.rect(0, 1500, W, H, (120, 110, 100)); pov_hands(c, T, hold=lambda c, x, y: sandwich_hold(c, x, y + 40), col=(110, 90, 70))
    c.rect(80, 600, 230, 1000, (240, 240, 236), 70); c.circ(155, 940, 60, (220, 60, 50)); c.rect(140, 660, 170, 940, (220, 60, 50), 14)   # thermometer
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (540, 1100)); lbl(o, T, [(w(20), "WEIRDLY WARM", "WARM"), (w(25), "YOU'RE EATING OUTSIDE", "EATING")], 76)
    return fin(o, T, SEPIA, 0.4)
def s_hear(t, d, T):
    im = vgrad((200, 190, 170), (150, 130, 110)); im.alpha_composite(closeup(T, mouth="flat", look=(-1, -0.2), brow=0.6, blink=0))
    c = Cv()
    for i in range(3): rr = 120 + ((T * 2 + i / 3) % 1) * 260; c.arc([180 - rr, 900 - rr, 180 + rr, 900 + rr], 140, 220, (255, 255, 255, 160), 10)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (420, 1000)); o = zoom_through(o, t, d, pt_out=(200, 980))
    lbl(o, T, [(w(30), "THEN YOU HEAR IT", "HEAR")], 78)
    return fin(o, T, SEPIA)
def s_pops(t, d, T):
    im = vgrad((120, 120, 116), (90, 90, 86)); c = Cv()
    c.rect(0, 0, W, H, (150, 150, 142))
    for row in range(10):
        for i in range(8): c.circ(80 + i * 135, 300 + row * 160, 22, (110, 110, 104))
    pops = [w(34), w(35), w(36)]; spots = [(350, 780), (700, 1100), (480, 1420)]
    for t0, (x, y) in zip(pops, spots):
        if T > t0 - 0.05:
            k = clamp((T - t0) / 0.5); c.circ(x, y, 26, (40, 30, 24)); c.circ(x + 300 * k, y - 400 * k + 600 * k * k, 22, (110, 110, 104))
            for j in range(8): a = j * 0.8; c.line([(x, y), (x + math.cos(a) * 90 * (1 - k), y + math.sin(a) * 90 * (1 - k))], (255, 220, 120), 8)
            if k < 1: c.rect(x - 14, y, x + 14, y + 200 * k, MOL, 10)
    im.alpha_composite(c.out())
    c = Cv()
    for t0, (x, y) in zip(pops, spots):
        if T > t0:
            k = clamp((T - t0) / 0.35); r_ = 20 + 260 * k * k; c.circ(lerp(x, 540, k), lerp(y, 960, k), r_, (90, 90, 84, int(255 * (1 - k * 0.3))))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "crash", spots[min(2, sum(T > p for p in pops) - 1)] if T > pops[0] else (540, 960), 0.4)
    o = flash(o, max([0.7 * (1 - clamp((T - p) / 0.12)) for p in pops if T > p] + [0]), (255, 230, 170))
    o = shake(o, T, 10 * max([1 - clamp((T - p) / 0.25) for p in pops if T > p] + [0]))
    lbl(o, T, [(w(34), "POP.", "POP."), (w(35), "POP. POP.", "POP."), (w(37), "LIKE GUNFIRE", "GUNFIRE")], 96)
    return fin(o, T, SEPIA)
def s_tank(t, d, T):
    im = vgrad((180, 200, 215), (225, 220, 205)); c = Cv(); c.rect(0, 1500, W, H, (70, 110, 150))
    for i in range(6): xx = (T * 60 + i * 200) % (W + 200) - 100; c.line([(xx, 1600 + i * 40), (xx + 100, 1600 + i * 40)], (200, 220, 240), 6)
    tank(c, 540, 1500, 1.05); c.rect(0, 1440, W, 1500, (110, 100, 90))
    r = Rig(x=250, fy=1440, s=0.6, face=1, look=(1, -1), mouth="open", handR=(60, -120), handshapeR="open"); r.blink = 0; r.draw(c)   # person for scale
    bx = 820 + 30 * math.sin(T * 0.8); c.poly([(bx - 160, 1560), (bx + 160, 1560), (bx + 120, 1640), (bx - 120, 1640)], (120, 70, 50)); c.rect(bx - 6, 1380, bx + 6, 1560, (90, 60, 40)); c.poly([(bx + 6, 1390), (bx + 120, 1520), (bx + 6, 1520)], (236, 230, 214))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_up", (540, 1000))
    if T > w(51):
        v = int(lerp(0, 2300000, clamp((T - w(51)) / 1.5))); dd = ImageDraw.Draw(o); dd.rounded_rectangle([170, 1700, 910, 1820], radius=36, fill=NAVY + (240,)); dd.text((540, 1760), f"{v:,} GALLONS", font=F(58, True), fill=YEL, anchor="mm")
    lbl(o, T, [(w(39), "THE RIVETS ON A GIANT TANK", "TANK"), (w(54), "FULL OF MOLASSES", "MOLASSES")], 66)
    return fin(o, T, SEPIA)
def s_burst(t, d, T):
    im = vgrad((180, 200, 215), (225, 220, 205)); c = Cv(); c.rect(0, 1500, W, H, (110, 100, 90))
    k = clamp((T - w(58)) / 0.8); tank(c, 540, 1500, 1.05, crack=k, T=T)
    if k > 0.4:
        q = (k - 0.4) / 0.6; c.poly([(480, 1500), (520, 1100 + 300 * (1 - q)), (620, 1500)], MOL); splash(c, 540, 1400, q * 0.8, MOL_HI, 18, 1.6)
        debris(c, T, 540, 1300, n=18, seed=5, cols=((140, 140, 132), (100, 100, 94), MOL))
    im.alpha_composite(c.out())
    o = flash(cam(im, t, d, "crash", (540, 1250), 0.6), 0.8 * max(0, 1 - abs(T - w(60)) / 0.2)); o = shake(o, T, 12 if k > 0.3 else 0)
    lbl(o, T, [(w(57), "THE TANK SPLITS OPEN", "SPLITS")], 72)
    return fin(o, T, SEPIA)
def s_tower(t, d, T):
    im = street_set(T); c = Cv(); h = lerp(700, 1350, ease(clamp(t / 1.2)))
    wave(c, 620, 1720, h, T)
    r = Rig(x=820, fy=1800, s=1.0, face=-1, look=(-1, -1), mouth="open", mouth_k=1.5, brow=1.0, handR=(150, -120), handL=(-150, -110), handshapeR="open", handshapeL="open"); r.lean = 0.25; r.bob = 10 * abs(math.sin(T * 20)); r.blink = 0; r.draw(c)
    im.alpha_composite(c.out())
    if T > w(66) - 0.1:   # POV: your hands up as it towers over you
        im = street_set(T); c = Cv(); wave(c, 900, 1900, 1650, T); pov_hands(c, T, spread=1.1, lift=60); im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_up", (600, 1000)); o = shake(o, T, 6)
    dd = ImageDraw.Draw(o); dd.line([(990, 1700), (990, 1700 - h)], fill=YEL, width=8); dd.text((990, 1660 - h), "12 m", font=F(52, True), fill=YEL, anchor="mm", stroke_width=5, stroke_fill=INK)
    lbl(o, T, [(w(61), "A STICKY BROWN WAVE", "WAVE"), (w(66), "UP TO 12 METRES TALL", "12")], 70)
    return fin(o, T, SEPIA)
def s_overhead(t, d, T):
    im = vgrad((120, 110, 100), (110, 100, 92)); c = Cv()
    for i in range(8): c.rect(20 + (i % 2) * 790, 100 + (i // 2) * 450, 270 + (i % 2) * 790, 500 + (i // 2) * 450, [(150, 80, 60), (130, 90, 70), (170, 150, 120)][i % 3], 8); c.rect(40 + (i % 2) * 790, 120 + (i // 2) * 450, 250 + (i % 2) * 790, 160 + (i // 2) * 450, (90, 60, 50))
    front = lerp(-100, 2100, clamp(t / d)); c.rect(290, -100, 790, front, MOL)
    for j in range(7): c.circ(320 + j * 75, front + 25 * math.sin(T * 6 + j), 60, MOL)
    for j in range(5): c.ell(330 + j * 95, front - 120, 400 + j * 95, front - 60, MOL_HI)
    for i in range(3):   # tiny people (top-down heads) running
        y = front + 200 + i * 130 + 40 * math.sin(T * 8 + i); c.circ(400 + i * 140, y, 26, INK); c.circ(400 + i * 140, y + 34, 30, (46, 96, 210))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pull", (540, 1000)); dd = ImageDraw.Draw(o)
    dd.ellipse([760, 1500, 1040, 1780], fill=NAVY + (240,)); dd.text((900, 1610), "35", font=F(96, True), fill=YEL, anchor="mm"); dd.text((900, 1700), "MPH", font=F(40, True), fill=WHITE, anchor="mm")
    lbl(o, T, [(w(71), "DOWN YOUR STREET", "STREET"), (w(76), "AT 35 MPH", "35")], 80)
    return fin(o, T, SEPIA)
def s_run(t, d, T):
    im = street_set(T); c = Cv(); x = lerp(600, 740, clamp(t / d)); wf = lerp(140, 400, clamp(t / d))
    wave(c, wf, 1720, 1000, T); r = Rig(x=x, fy=1860, s=1.25, face=1, look=(-1, -0.2)); run_pose(r, T, 1.7); r.look = (-1, -0.2); r.blink = 0; r.draw(c)
    splash(c, wf + 200, 1700, (T * 1.5) % 1, MOL_HI, 12, 1.0)
    debris(c, T, wf, 1400, n=12, seed=7, cols=((90, 70, 50), (60, 60, 66)))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (620, 1300), 0.6); speedlines(o, T, 16, (255, 240, 220), 700, 1300)
    lbl(o, T, [(w(82), "THICK. HEAVY.", "HEAVY."), (w(88), "FASTER THAN YOU CAN RUN", "FASTER")], 70)
    return fin(o, T, SEPIA)
def s_flatten(t, d, T):
    im = vgrad((200, 205, 210), (220, 210, 190)); c = Cv(); c.rect(0, 1600, W, H, (120, 110, 100))
    k = ease(clamp(t / 0.8)); bricks(c, 300, 700 + 900 * k, 780, 1600, (150, 80, 60))
    if k > 0: debris(c, T, 540, 1500, n=24, seed=9, spread=900, cols=((150, 80, 60), (120, 70, 50), (60, 70, 90)))
    wave(c, 200 + 600 * k, 1700, 700, T)
    im.alpha_composite(c.out())
    o = shake(cam(im, t, d, "crash", (540, 1300), 0.5), T, 10 * (1 - k * 0.5)); lbl(o, T, [(w(93), "IT FLATTENS BUILDINGS", "FLATTENS")], 72)
    return fin(o, T, SEPIA)
def s_rail(t, d, T):
    im = vgrad((200, 205, 210), (220, 210, 190)); c = Cv()
    k = ease(clamp(t / 1.0)); pts = [(x, 820 + 260 * k * math.exp(-((x - 540) / 260) ** 2)) for x in range(-20, W + 40, 40)]
    c.line(pts, (60, 60, 66), 46); c.line([(p[0], p[1] - 30) for p in pts], (40, 40, 46), 10)
    for x in range(0, W, 160):
        y = 820 + 260 * k * math.exp(-((x - 540) / 260) ** 2); tilt = 140 * k * math.exp(-((x - 540) / 260) ** 2) * (1 if x > 540 else -1)
        c.line([(x, y + 20), (x + tilt, 1700)], (60, 60, 66), 22)
    wave(c, 1100, 1750, 600, T); im.alpha_composite(c.out())
    o = shake(cam(im, t, d, "dutch", (540, 1100)), T, 6); lbl(o, T, [(w(96), "IT BENDS A RAILWAY", "RAILWAY")], 76)
    return fin(o, T, SEPIA)
def s_horse(t, d, T):
    im = street_set(T); c = Cv(); horse(c, 540, 1800, 1.4, T, stuck=clamp(t / d) * 0.8 + 0.2); c.rect(0, 1700, W, H, MOL)
    for i in range(10): c.ell(i * 120, 1680 + 10 * math.sin(T * 2 + i), i * 120 + 160, 1720, MOL_HI)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (600, 1450)); lbl(o, T, [(w(100), "HORSES GET STUCK", "STUCK")], 80)
    return fin(o, T, SEPIA)
def s_memorial(t, d, T):
    im = vgrad((30, 26, 22), (12, 10, 8)); c = Cv(); n = min(21, int(clamp((T - w(105)) / 1.4) * 21) + 1); candles(c, T, n); im.alpha_composite(c.out())
    o = cam(im, t, d, "pull", (540, 1350)); dd = ImageDraw.Draw(o); dd.text((540, 900), "21", font=F(220, True), fill=(250, 230, 200), anchor="mm")
    lbl(o, T, [(w(105), "21 PEOPLE DIDN'T MAKE IT", "21")], 64)
    return fin(o, T, SEPIA, 0.6, 1.1)
def s_clean(t, d, T):
    im = vgrad((150, 190, 220), (210, 220, 220)); c = Cv(); c.rect(0, 1300, W, H, (110, 70, 40))
    if T > w(118) - 0.1: c.rect(0, 1300, W, H, (96, 52, 22)); c.text(540, 1400, "HARBOUR", 50, (60, 30, 12), heavy=True)
    for i in range(6): xx = (T * 60 + i * 220) % (W + 200) - 100; c.line([(xx, 1400 + i * 70), (xx + 120, 1400 + i * 70)], (150, 100, 60), 8)
    for i, x in enumerate((260, 760)):
        r = Rig(x=x, fy=1820, s=1.1, face=1 if i == 0 else -1, col=((40, 50, 80), (30, 38, 62)), hat="police", hat_col=(30, 36, 56), look=(1 if i == 0 else -1, 0.6), mouth="flat", handR=(130, 120), handshapeR="grip"); r.blink = blink(T, i); r.draw(c)
        hx, hy = r.hand_pos; dirx = 1 if i == 0 else -1
        c.line([(hx, hy), (hx - dirx * 60, 1820)], (40, 40, 40), 10); c.rect(min(hx, hx + dirx * 50) - 8, hy - 14, max(hx, hx + dirx * 50) + 8, hy + 14, (180, 160, 60), 6)   # hose + nozzle
        c.poly([(hx + dirx * 50, hy), (hx + dirx * 360, hy + 260), (hx + dirx * 300, hy + 340)], (200, 225, 255, 170))
        for j in range(10): q = (T * 2 + j / 10) % 1; c.circ(hx + dirx * (60 + 300 * q), hy + 300 * q * q + 20 * math.sin(j), 9, (220, 235, 255, 220))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_l", (540, 1300)); o = zoom_through(o, t, d, pt_out=(540, 1500))
    lbl(o, T, [(w(112), "WEEKS TO CLEAN UP", "WEEKS"), (w(118), "THE HARBOUR TURNED BROWN", "BROWN")], 66)
    return fin(o, T, SEPIA)
def s_smell(t, d, T):
    im = vgrad((150, 200, 240), (250, 230, 190)); glow(im, 860, 320, 420, (255, 230, 150), 200); c = Cv(); c.circ(860, 320, 100, (255, 236, 160))
    c.rect(0, 1600, W, H, (150, 150, 150))
    for i in range(4):   # wavy sweet smell lines
        pts = [(200 + i * 200 + 30 * math.sin(y / 60 + T * 3), y) for y in range(1500, 700, -40)]; c.line(pts, (180, 110, 60, 160), 10)
    im.alpha_composite(c.out())
    if T > w(133) - 0.1: im.alpha_composite(closeup(T, mouth="grin", look=(0.2, -0.3), brow=-0.4, x=540, y=1250, s=4.4))
    else:
        c = Cv(); xw = lerp(260, 640, clamp(t / 3.0)); r = Rig(x=xw, fy=1820, s=1.3, face=1, look=(0.3, -0.6), mouth="smile", handR=(60, 230)); walk_pose(r, walk_phase(xw - 260, 1.3)); r.blink = blink(T); r.draw(c); im.alpha_composite(c.out())
    o = cam(im, t, d, "push" if T < w(133) else "dutch", (540, 1200), 0.6); o = zoom_through(o, t, d, pt_in=(540, 1500))
    lbl(o, T, [(w(123), "DECADES LATER...", "DECADES"), (w(129), "ON HOT SUMMER DAYS", "SUMMER"), (w(137), "IT STILL SMELLED SWEET", "SWEET")], 70)
    return fin(o, T, LUT_DAY, 0.4, 0.7)

SH = [(0, s_hook), (w(13) - .1, s_boston), (w(20) - .1, s_lunch), (w(30) - .1, s_hear), (w(34) - .1, s_pops), (w(39) - .1, s_tank), (w(57) - .1, s_burst),
      (w(61) - .1, s_tower), (w(71) - .1, s_overhead), (w(82) - .1, s_run), (w(93) - .1, s_flatten), (w(96) - .1, s_rail), (w(100) - .1, s_horse),
      (w(105) - .1, s_memorial), (w(112) - .1, s_clean), (w(123) - .1, s_smell), (w(139) - .05, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/h1_{T:05.2f}.png")
        sys.exit()
    if mode == "sheet":
        ts = []
        for i, (a, fn) in enumerate(SH):
            b = SH[i + 1][0] if i + 1 < len(SH) else END
            ts += [a + 0.45, (a + b) / 2, b - 0.12] if b - a > 2.6 else [a + 0.45, b - 0.12]
        cols = 9; rows = math.ceil(len(ts) / cols); tw, th = 210, 373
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
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.24)
    for i in [16, 20, 25, 54, 61, 66, 76, 88, 118, 129, 137]: place(fx, w(i), pop(), 0.24)
    for i in [34, 35, 36]: place(fx, w(i), pop(), 0.6)
    for i in [56, 105]: place(fx, w(i), ding(1320, 1.0, 0.45), 0.5)
    for i in [58, 60, 94, 97]: place(fx, w(i), thud(), 0.6)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{JOB}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
