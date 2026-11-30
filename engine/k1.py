"""Space Is Scary: the planet where it snows sunscreen (Kepler-13Ab), loop. Clean style: no flashes/shake/speedlines. Usage: python3 k1.py still T.. | sheet | partN | mix"""
from eng import *
from shots import *
from shots import _hand
import meteor3 as M
from touch3 import thud
import iron3 as I
import eng as _E
_ik0 = _E.ik
def _ik_down(sx, sy, tx, ty, l1, l2, bend=1):   # elbows always bend downward (owner: arms bugging)
    a = _ik0(sx, sy, tx, ty, l1, l2, 1); b = _ik0(sx, sy, tx, ty, l1, l2, -1)
    return a if a[0][1] >= b[0][1] else b
_E.ik = _ik_down
OUT = "/home/claude/v3/k1"; JOB = "/home/claude/k1"
WD = json.load(open(f"{JOB}/words.json"))
def w(i): return WD[i][1]
END = 40.45
blink = M.blink; vgrad = I.vgrad
HOT = grade_lut((40, 14, 20), (255, 230, 190), 1.06); COLD = grade_lut((8, 14, 40), (220, 235, 255), 1.06)
def lbl(o, T, items, size=74, y=230):
    cur = None
    for t0, tx, rd in items:
        if T >= t0 - 0.1: cur = (t0, tx, rd)
    if cur: kinetic(o, cur[1], T - (cur[0] - 0.1), y, size if len(cur[1]) < 20 else int(size * 0.8), red=tuple(cur[2]) if isinstance(cur[2], (list, tuple)) else (cur[2],))
def fin(o, T, lut=None, bloom=0.3, vig=0.85): return finish(o, T, lut=lut or LUT_NIGHT, bloom=bloom, vig=vig)

# ---------------- art ----------------
RS = np.random.default_rng(5); FLAKES = [(RS.uniform(-80, W + 80), RS.uniform(0, 1), RS.uniform(14, 34), RS.uniform(140, 320), RS.uniform(0, 6), RS.uniform(-60, 60)) for _ in range(46)]
def flake(c, x, y, r, rot, col=(250, 250, 255)):
    for k in range(3):
        a = rot + k * math.pi / 3; dx, dy = math.cos(a) * r, math.sin(a) * r
        c.line([(x - dx, y - dy), (x + dx, y + dy)], col, max(3, r * 0.22))
    c.circ(x, y, r * 0.28, (255, 255, 255)); c.circ(x + r * 0.4, y - r * 0.5, r * 0.12, (255, 255, 255, 220))
def snow(c, T, speed=1.0, ysp=2300, scale=1.0, col=(250, 250, 255)):
    for x, ph, r, sp, r0, sway in FLAKES:
        y = -150 + (ph * ysp + T * sp * speed) % ysp; flake(c, x + sway * math.sin(T * 1.3 + r0), y, r * scale, r0 + T * 0.8, col)
def night_bg(T):
    im = vgrad((8, 12, 40), (30, 44, 96)); c = Cv(); rr = np.random.default_rng(3)
    for i in range(90): c.circ(rr.uniform(0, W), rr.uniform(0, H * 0.7), rr.uniform(1.5, 4), (255, 255, 255, int(rr.uniform(90, 230))))
    im.alpha_composite(c.out()); im.alpha_composite(I.scroll(I.cloud_strip(8, 2400, (40, 60, 120, 150), (110, 140, 210, 150), 18).filter(ImageFilter.GaussianBlur(8)), -T * 90)); return im
NIGHT = None
def nightsky(T):
    global NIGHT
    if NIGHT is None: NIGHT = [night_bg(0)]
    im = NIGHT[0].copy(); return im
def day_bg(T):
    im = vgrad((255, 150, 60), (255, 230, 150)); glow(im, 540, 260, 520, (255, 250, 220), 220); c = Cv(); c.circ(540, 260, 150, (255, 252, 230))
    for i in range(8): y = 700 + i * 140 + 10 * math.sin(T * 4 + i); c.line([(x, y + 14 * math.sin(x / 50 + T * 6 + i)) for x in range(0, W + 40, 40)], (255, 255, 255, 50), 6)   # heat shimmer
    im.alpha_composite(c.out()); return im
_PL = {}
def planet(im, x, y, r, T, lx=-1.0, ly=-0.2, face=False):
    r = int(r)
    if r not in _PL:
        yy, xx = np.mgrid[-r:r, -r:r].astype(np.float32); _PL[r] = (xx, yy, np.sqrt(xx ** 2 + yy ** 2) / r)
    xx, yy, d = _PL[r]; inside = d <= 1; z = np.sqrt(np.clip(1 - d ** 2, 0, 1))
    L = np.array([lx, ly, 0.6]); L /= np.linalg.norm(L); lit = np.clip((xx / r) * L[0] + (yy / r) * L[1] + z * L[2], 0, 1)
    band = 0.5 + 0.5 * np.sin(yy / r * 8 + 0.5 * np.sin(xx / r * 3 + T * 0.3))
    R = 40 + (215 + 20 * band) * lit; G = 26 + (110 + 40 * band) * lit ** 1.3; B = 60 + 20 * lit
    spr = Image.fromarray(np.stack([R, G, B], -1).clip(0, 255).astype(np.uint8)).convert("RGBA"); spr.putalpha(Image.fromarray((inside * 255).astype(np.uint8)))
    glow(im, x + lx * r * 0.4, y, r * 2.0, (255, 140, 60), 90); im.alpha_composite(spr, (int(x - r), int(y - r)))
def star(im, x, y, r):
    glow(im, x, y, r * 3, (255, 230, 160), 200); c = Cv(); c.circ(x, y, r, (255, 248, 220)); im.alpha_composite(c.out())
def lumo(T, x, fy, s, **kw):
    r = I.astro(T, x, fy, s); r.__dict__.update(kw); return r
def draw_lumo(c, r, glare=(255, 170, 90)): r.draw(c); I.helmet(c, r, glare=glare)
def sunscreen(c, x, y, s=1.0, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang); P = lambda u, v: (x + (u * ca - v * sa) * s, y + (u * sa + v * ca) * s)
    c.poly([P(-60, -130), P(60, -130), P(70, 140), P(-70, 140)], (250, 240, 220)); c.poly([P(-36, -130), P(36, -130), P(30, -190), P(-30, -190)], (240, 120, 50))
    c.poly([P(-64, -20), P(66, -20), P(68, 70), P(-66, 70)], (255, 170, 60)); c.circ(*P(0, 25), 26 * s, (255, 230, 120))
def ship(c, x, y, s=1.0, face=1):
    P = lambda u, v: (x + u * s * face, y + v * s)
    c.poly([P(-260, 40), P(160, 40), P(300, 0), P(160, -60), P(-200, -70), P(-260, -20)], (226, 230, 240))
    c.poly([P(60, -55), P(200, -45), P(160, -5), P(70, -10)], (90, 160, 230)); c.poly([P(-240, -60), P(-300, -150), P(-200, -66)], (200, 70, 60))
    c.poly([P(-262, -10), P(-330, 0), P(-262, 20)], (255, 170, 60))

# ---------------- hook / loop ----------------
LOOPL = END - (w(128) - 0.1)
def hook_scene(Tm, label_t):
    im = nightsky(Tm); c = Cv(); snow(c, Tm, 1.6, scale=1.1); im.alpha_composite(c.out())
    c = Cv(); r = lumo(Tm, 540, 1760, 1.35, look=(0.2, -1), mouth="open", handR=(120, -40), handL=(-110, -10), handshapeR="open", handshapeL="open"); r.bob = 20 * math.sin(Tm * 1.5)
    if Tm > END - 0.4 or Tm < 0.25: r.blink = 0
    draw_lumo(c, r, (170, 210, 255)); sunscreen(c, 840, 1000 + 40 * math.sin(Tm * 1.2), 0.8, 0.5 + Tm * 0.6)
    im.alpha_composite(c.out())
    o = cam(im, Tm % 2.5, 2.5, "push", (540, 1150), 0.2)
    kinetic(o, "IT SNOWS SUNSCREEN", label_t, 230, 76, red=("SUNSCREEN",)); kinetic(o, "ON THIS PLANET", label_t - 0.15, 370, 52, red=("PLANET",))
    return fin(o, Tm)
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - (w(128) - 0.1))

# ---------------- shots ----------------
def s_hatch(t, d, T):   # you step out of the ship into an oven
    im = day_bg(T); c = Cv(); c.rect(0, 1500, W, H, (150, 70, 40))
    c.rect(-40, 600, 420, 1520, (220, 224, 234), 40); c.rect(70, 760, 330, 1500, (40, 44, 60), 20)   # ship hull + open hatch
    c.poly([(330, 1500), (600, 1560), (600, 1600), (330, 1540)], (190, 194, 206))   # ramp
    k = ease(clamp(t / 0.9)); r = lumo(T, lerp(260, 560, k), 1600, 1.25, face=1, look=(1, -0.2), mouth="open" if T > w(15) else "smile")
    if T > w(15) - 0.1: r.handR = (100, -90); r.handL = (-40, -110); r.handshapeR = r.handshapeL = "open"; r.lean = -0.25; r.brow = 1.0
    else: walk_pose(r, T * 6)
    draw_lumo(c, r)
    for i in range(5): yy = 900 + i * 110 + 20 * math.sin(T * 5 + i); c.line([(800 + 30 * math.sin(yy / 40 + T * 6), yy), (860 + 30 * math.sin(yy / 40 + T * 6 + 1), yy - 60)], (255, 255, 255, 120), 8)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_r", (540, 1200)); lbl(o, T, [(w(18), "LIKE AN OPEN OVEN", "OVEN")], 76)
    return fin(o, T, HOT)
def s_temp(t, d, T):   # close-up: sweating behind the visor, a thermometer shooting up
    im = day_bg(T); c = Cv(); r = Rig(x=540, fy=1300 + 640 * 3.4, s=3.4, face=1, col=I.SUIT, look=(0.2, -0.3), mouth="open", mouth_k=1.3, brow=1.0); r.handR = (40, 236); r.handL = (-40, 236); r.blink = 0
    draw_lumo(c, r, (255, 200, 120))
    for i in range(3): q = (T * 0.8 + i / 3) % 1; c.ell(700 + i * 30, 1180 + 240 * q, 724 + i * 30, 1216 + 240 * q, (180, 220, 255, int(255 * (1 - q))))   # sweat
    k = ease(clamp((T - w(22)) / 1.2)); c.rect(870, 520, 990, 1400, (250, 250, 250), 60); c.circ(930, 1400, 90, (220, 60, 50)); c.rect(905, 1400 - 820 * k, 955, 1400, (220, 60, 50), 24)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (600, 1200)); lbl(o, T, [(w(22), "NEARLY 5,000°F", "5,000°F")], 80)
    return fin(o, T, HOT)
def s_planet(t, d, T):   # meet Kepler-13Ab
    im = I.vgrad((4, 6, 20), (14, 16, 40)); c = Cv(); rr = np.random.default_rng(9)
    for i in range(140): c.circ(rr.uniform(0, W), rr.uniform(0, H), rr.uniform(1, 3.5), (255, 255, 255, int(rr.uniform(80, 230))))
    im.alpha_composite(c.out()); star(im, -60, 520, 210); planet(im, 600, 1150, 420, T, -1, -0.4)
    o = cam(im, t, d, "pull", (600, 1150)); lbl(o, T, [(w(28), "KEPLER-13Ab", "13Ab")], 84)
    return fin(o, T, LUT_NIGHT, 0.4)
def s_locked(t, d, T):   # it always shows the same face to its star
    im = I.vgrad((4, 6, 20), (14, 16, 40)); star(im, 540, 980, 150); c = Cv()
    c.arc([540 - 400, 980 - 400, 540 + 400, 980 + 400], 0, 360, (255, 255, 255, 70), 5); im.alpha_composite(c.out())
    a = -1.2 + (t / d) * 2.2; px, py = 540 + math.cos(a) * 400, 980 + math.sin(a) * 400
    planet(im, px, py, 120, T, (540 - px) / 400, (980 - py) / 400)
    c = Cv(); fx, fy_ = px + (540 - px) * 0.18, py + (980 - py) * 0.18
    c.circ(fx - 22, fy_ - 10, 12, INK); c.circ(fx + 22, fy_ - 10, 12, INK); c.arc([fx - 26, fy_ - 10, fx + 26, fy_ + 24], 20, 160, INK, 7)   # a face that always looks at the star
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_l", (540, 980)); lbl(o, T, [(w(36), "SAME FACE TO ITS STAR", "SAME")], 72)
    return fin(o, T, LUT_NIGHT, 0.4)
def s_split(t, d, T):   # endless day on top, endless night below; Lumo in both
    im = day_bg(T); night = nightsky(T); im.paste(night.crop((0, 960, W, H)), (0, 960)); c = Cv()
    c.rect(0, 940, W, 980, (255, 255, 255, 120))
    r1 = lumo(T, 540, 940, 0.6, look=(0, -1), mouth="open", handR=(60, -100), handL=(-60, -100), handshapeR="open", handshapeL="open"); r1.bob = 6 * abs(math.sin(T * 8)); draw_lumo(c, r1)
    r2 = lumo(T, 540, 1860, 0.78, look=(0.6, 0.3), mouth="flat", handR=(-40, 200), handL=(40, 200)); r2.bob = 4 * math.sin(T * 30); draw_lumo(c, r2, (170, 210, 255))   # shivering, arms hugging
    sc = Cv(); snow(sc, T, 0.6, scale=0.6); sl = sc.out(); sl.paste((0, 0, 0, 0), (0, 0, W, 980)); im.alpha_composite(sl); im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (540, 1000), 0.5); lbl(o, T, [(w(45), "ENDLESS DAY", "DAY"), (w(51), "ENDLESS NIGHT", "NIGHT")], 76)
    return fin(o, T)
def s_fly(t, d, T):   # you fly into the dark side
    im = Image.new("RGBA", (W, H)); k = clamp(t / d); a = day_bg(T); b = nightsky(T)
    m = Image.linear_gradient("L").rotate(90).resize((W, H)); m = m.point(lambda v: int(clamp((v / 255 - (0.9 - k * 0.8)) * 4) * 255))
    im = Image.composite(b, a, m); c = Cv()
    ship(c, lerp(200, 880, ease(k)), 1100 + 60 * math.sin(T * 2), 1.35, 1)
    for i in range(6): c.line([(lerp(200, 880, ease(k)) - 360 - i * 60, 1100 - 30 + i * 12), (lerp(200, 880, ease(k)) - 460 - i * 60, 1100 - 30 + i * 12)], (255, 220, 160, 120), 6)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_r", (540, 1100)); lbl(o, T, [(w(57), "TO THE DARK SIDE", "DARK")], 80)
    return fin(o, T)
def s_window(t, d, T):   # POV: in the cockpit, flakes drifting past the window
    im = nightsky(T); c = Cv(); snow(c, T, 0.7, scale=1.3); im.alpha_composite(c.out())
    c = Cv(); c.rect(0, 0, W, 300, (60, 66, 84)); c.rect(0, 0, 150, H, (60, 66, 84)); c.rect(930, 0, W, H, (60, 66, 84)); c.rect(0, 1250, W, H, (50, 56, 72))
    c.rect(150, 300, 930, 330, (90, 96, 116)); c.rect(150, 1220, 930, 1250, (90, 96, 116))
    for i, x in enumerate((260, 420, 660, 820)): c.circ(x, 1340, 30, [(255, 170, 60), (90, 200, 120), (230, 70, 60), (90, 160, 230)][i])
    pov_hands(c, T, col=(232, 236, 244), spread=0.9, lift=-20, grip=True)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (540, 800), 0.8); lbl(o, T, [(w(65), "SOMETHING DRIFTS PAST", "DRIFTS")], 70, y=150)
    return fin(o, T)
def s_flakes(t, d, T):   # macro: glittering titanium oxide flakes
    im = nightsky(T); c = Cv()
    for i in range(7):
        x = 160 + (i * 157) % 800; y = 600 + (i * 233) % 1100 + T * 40; flake(c, x, y % 1900, 70 + (i % 3) * 30, T * 0.4 + i)
        for j in range(3): a = T * 3 + i + j * 2; c.circ(x + math.cos(a) * 110, (y % 1900) + math.sin(a) * 110, 6, (255, 255, 255, 200))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_l", (540, 1000)); lbl(o, T, [(w(69), "TITANIUM OXIDE", "TITANIUM")], 80)
    return fin(o, T)
def s_bottle(t, d, T):   # POV: the same stuff that's in your sunscreen
    im = vgrad((150, 210, 250), (250, 230, 180)); glow(im, 840, 330, 300, (255, 245, 200), 200); c = Cv(); c.circ(840, 330, 90, (255, 246, 210))
    c.rect(0, 1100, W, H, (240, 214, 150)); c.rect(0, 1050, W, 1110, (90, 170, 220))
    pov_hands(c, T, col=(46, 96, 210), spread=1.0, lift=80, hold=lambda c, x, y: sunscreen(c, x - 40, y - 80, 1.1, -0.15))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (560, 1150)); lbl(o, T, [(w(76), "SAME STUFF AS SUNSCREEN", "SUNSCREEN")], 70)
    return fin(o, T, LUT_DAY)
def s_lab(t, d, T):   # scientists think...
    im = vgrad((214, 226, 236), (180, 196, 212)); c = Cv(); c.rect(0, 1420, W, H, (150, 160, 176))
    c.rect(200, 380, 880, 900, (40, 46, 60), 16); c.rect(220, 400, 860, 880, (14, 18, 40), 8); c.im.alpha_composite(Image.new("RGBA", c.im.size, (0, 0, 0, 0)))
    im.alpha_composite(c.out()); planet(im, 540, 640, 170, T, -1, -0.2); c = Cv()
    for i, x in enumerate((250, 820)):
        r = Rig(x=x, fy=1850, s=1.0, face=1 if i == 0 else -1, outfit="labcoat", glasses=True, look=(0.3 if i == 0 else -0.3, -0.8), mouth="open" if i else "smile", handR=(110, 300) if i == 0 else (40, 200), handshapeR="point" if i == 0 else "fist", hair="puff" if i else None, shirt=(200, 90, 90) if i else None)
        r.blink = blink(T, i); r.draw(c)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pull", (540, 1000)); lbl(o, T, [(w(81), "SCIENTISTS THINK...", "THINK...")], 76)
    return fin(o, T, LUT_DAY, 0.3, 0.7)
def s_wind(t, d, T):   # winds carry it from the burning side to the night side, where it freezes
    im = I.vgrad((4, 6, 20), (14, 16, 40)); star(im, -120, 1100, 220); planet(im, 600, 1100, 400, T, -1, 0)
    c = Cv()
    for i in range(14):
        q = (T * 0.35 + i / 14) % 1; a = math.pi * (1.0 - q); x = 600 + math.cos(a) * 470; y = 1100 - math.sin(a) * 470 + (i % 3) * 30
        if q < 0.55: c.circ(x, y, 14, (255, 150, 70))
        else: flake(c, x, y, 24, T + i)
    c.arc([600 - 470, 1100 - 470, 600 + 470, 1100 + 470], 190, 350, (255, 255, 255, 130), 8)
    c.poly([(1060, 1060), (1100, 1120), (1030, 1120)], (255, 255, 255, 170))
    c.text(330, 1700, "DAY", 56, (255, 190, 120), heavy=True); c.text(800, 1700, "NIGHT", 56, (180, 210, 255), heavy=True)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_r", (600, 1100)); lbl(o, T, [(w(84), "WINDS CARRY IT OVER", "WINDS"), (w(93), "IT FREEZES", "FREEZES")], 76)
    return fin(o, T, LUT_NIGHT, 0.4)
def s_snow(t, d, T):   # ACTION: it snows, and you leap to catch it
    im = nightsky(T); c = Cv(); snow(c, T, 1.4, scale=1.2); c.rect(0, 1720, W, H, (200, 210, 236)); c.ell(-100, 1680, 600, 1780, (220, 228, 246)); c.ell(500, 1690, 1200, 1790, (214, 222, 244))
    r = lumo(T, 540, 1760, 1.2, look=(0.2, -1), mouth="grin"); jump_pose(r, T, w(97) - 0.3, 220); r.handR = (90, -170); r.handL = (-90, -170); r.handshapeR = r.handshapeL = "open"; draw_lumo(c, r, (170, 210, 255))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_down", (540, 1150)); lbl(o, T, [(w(96), "AND IT SNOWS", "SNOWS")], 84)
    return fin(o, T)
def s_gravity(t, d, T):   # gravity six times Jupiter's: you get squashed
    im = nightsky(T); c = Cv(); c.rect(0, 1720, W, H, (200, 210, 236))
    k = ease(clamp((T - w(104)) / 0.5)); r = lumo(T, 540, 1760, 1.3, mouth="open", brow=1.0, look=(0, -1)); r.squash = lerp(1.0, 0.72, k); r.handR = (60, 230); r.handL = (-60, 230)
    if k > 0.3: r.handR = (90, -60); r.handL = (-90, -60); r.handshapeR = r.handshapeL = "open"
    draw_lumo(c, r, (170, 210, 255))
    for i in range(5): x = 140 + i * 200; y0 = 520 + 30 * math.sin(T * 4 + i); c.line([(x, y0), (x, y0 + 220)], (255, 255, 255, 200), 18); c.poly([(x - 40, y0 + 200), (x + 40, y0 + 200), (x, y0 + 270)], (255, 255, 255, 200))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (540, 1350)); lbl(o, T, [(w(101), "GRAVITY", "GRAVITY"), (w(104), "6x JUPITER'S", "6x")], 84)
    return fin(o, T)
def s_drag(t, d, T):   # ACTION: the snow gets dragged deep down and trapped; you sink with it
    k = clamp(t / d); im = vgrad(mix((30, 44, 96), (10, 10, 24), k), mix((14, 20, 50), (2, 2, 8), k)); c = Cv()
    for i in range(6): y = (i * 360 - T * 400) % 2200 - 200; c.rect(0, y, W, y + 26, (255, 255, 255, 30))   # layers rushing up = falling down
    snow(c, T, -1.2, scale=1.0)
    r = lumo(T, 540, 1500, 1.1, look=(0, 1), mouth="open"); fall_pose(r, T); draw_lumo(c, r, (170, 210, 255))
    if T > w(115) - 0.1:
        q = back(clamp((T - w(115) + 0.1) / 0.4), 1.4)
        for x in range(140, W, 160): c.rect(x, 1680 - 200 * q, x + 22, 1900, (150, 160, 190))
        c.rect(80, 1660 - 200 * q, 1000, 1690 - 200 * q, (150, 160, 190), 8)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_down", (540, 1100)); lbl(o, T, [(w(111), "DRAGGED DEEP DOWN", "DEEP"), (w(115), "TRAPPED", "TRAPPED")], 80)
    return fin(o, T)
def s_twist(t, d, T):   # the day side: you need sunscreen most, and there's none
    im = day_bg(T); c = Cv(); c.rect(0, 1600, W, H, (150, 70, 40))
    if T < w(125) - 0.1:
        r = lumo(T, 460, 1820, 1.35, face=1, look=(1, -0.6), mouth="open", handR=(140, -40), handshapeR="grip"); r.bob = 4 * abs(math.sin(T * 9)); draw_lumo(c, r)
        hx, hy = r.hand_pos; sunscreen(c, hx + 30, hy - 120, 0.9, math.pi * 0.95)   # shaking an empty bottle upside down
        c.circ(hx + 30, hy - 10 + 60 * ((T * 2) % 1), 0, (255, 255, 255))
        im.alpha_composite(c.out()); o = cam(im, t, d, "dutch", (540, 1200), 0.5)
    else:
        c2 = Cv(); r = Rig(x=540, fy=1250 + 640 * 3.6, s=3.6, face=1, col=I.SUIT, look=(0, 0), mouth="frown", brow=0.9); r.handR = (40, 236); r.handL = (-40, 236); r.blink = 0; draw_lumo(c2, r)
        im.alpha_composite(c2.out()); o = cam(im, t - (w(125) - 0.1 - (SH_T0['s_twist'])), max(0.5, d - (w(125) - 0.1 - SH_T0['s_twist'])), "push", (540, 1250))
    lbl(o, T, [(w(117), "THE ONE SIDE YOU NEED IT", "NEED"), (w(125), "NEVER GETS ANY", "NEVER")], 72)
    return fin(o, T, HOT)

SH = [(0, s_hook), (w(7) - .1, s_hatch), (w(22) - .1, s_temp), (w(26) - .1, s_planet), (w(32) - .1, s_locked), (w(41) - .1, s_split),
      (w(53) - .1, s_fly), (w(62) - .1, s_window), (w(69) - .1, s_flakes), (w(74) - .1, s_bottle), (w(81) - .1, s_lab), (w(84) - .1, s_wind),
      (w(96) - .1, s_snow), (w(99) - .1, s_gravity), (w(107) - .1, s_drag), (w(116) - .1, s_twist), (w(128) - .1, s_loop)]
SH_T0 = {fn.__name__: a for a, fn in SH}
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/k1_{T:05.2f}.png")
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
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.22)
    for i in [18, 22, 28, 36, 45, 51, 57, 65, 76, 81, 84, 93, 101, 111, 117]: place(fx, w(i), pop(), 0.22)
    for i in [69, 96, 125]: place(fx, w(i), ding(1320, 1.0, 0.45), 0.45)
    for i in [104, 115]: place(fx, w(i), thud(), 0.55)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{JOB}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
