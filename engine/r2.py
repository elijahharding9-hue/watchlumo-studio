"""What if it rained for 100 years (simulation, loop). Usage: python3 r2.py still T.. | sheet | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import thud
import iron3 as I
import c1 as C
OUT = "/home/claude/v3/r2"; JOB = "/home/claude/r2"
WD = json.load(open(f"{JOB}/words.json"))
def w(i): return WD[i][1]
END = 43.38
blink = M.blink; stamp = M.stamp; vgrad = I.vgrad; popk = C.popk
YEL = (250, 204, 40); WATER = (70, 110, 150); MUD = (120, 96, 66)
def lbl(o, T, items, size=70):
    cur = None
    for t0, tx, rd in items:
        if T >= t0 - 0.1: cur = (t0, tx, rd)
    if cur: kinetic(o, cur[1], T - (cur[0] - 0.1), 230, size if len(cur[1]) < 20 else int(size * 0.8), red=tuple(cur[2]) if isinstance(cur[2], (list, tuple)) else (cur[2],))
def hud(o, txt, k):
    """simulation clock: pill + 100-year progress bar"""
    d = ImageDraw.Draw(o); x0, y0 = 240, 360
    d.rounded_rectangle([x0, y0, x0 + 600, y0 + 92], radius=30, fill=(10, 14, 30, 230))
    d.text((x0 + 30, y0 + 46), "SIM", font=F(30, True), fill=(120, 220, 140), anchor="lm"); d.ellipse([x0 + 100, y0 + 38, x0 + 116, y0 + 54], fill=RED)
    d.text((x0 + 140, y0 + 46), txt, font=F(46, True), fill=WHITE, anchor="lm")
    d.rounded_rectangle([x0 + 370, y0 + 38, x0 + 570, y0 + 54], radius=8, fill=(50, 56, 80)); d.rounded_rectangle([x0 + 370, y0 + 38, x0 + 370 + max(16, 200 * k), y0 + 54], radius=8, fill=(120, 200, 255))
def wrap(o, t, T, lut=LUT_DAY, d=1, bloom=0.3, vig=0.85):
    if t < 0.22: o = whip(o, 1 - t / 0.22, d)
    return finish(o, T, lut=lut, bloom=bloom, vig=vig)
RD = np.random.default_rng(4); DROPS = [(RD.uniform(-300, W + 100), RD.uniform(0, 1), RD.uniform(0.8, 1.3)) for _ in range(170)]
def rain(im, T, dens=1.0, slant=0.18, col=(200, 220, 255), a=150):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x0, ph, sp in DROPS[:int(len(DROPS) * dens)]:
        q = (ph + T * 1.3 * sp) % 1; y = -100 + q * (H + 200); x = x0 + slant * y; L = 70 * sp
        d.line([(x - slant * L, y - L), (x, y)], fill=col + (a,), width=4)
    im.alpha_composite(lay)
def you(x, fy, s, **kw):
    r = Rig(x=x, fy=fy, s=s, face=1, look=(1, 0), mouth="smile"); r.__dict__.update(kw); return r
def house(c, x, y, s, col=(200, 120, 90), roof=(90, 60, 60), window_tree=0.0, mould=0.0):
    c.rect(x - 150 * s, y - 300 * s, x + 150 * s, y, col); c.poly([(x - 180 * s, y - 300 * s), (x, y - 450 * s), (x + 180 * s, y - 300 * s)], roof)
    for wx, wy in ((-80, -220), (80, -220), (-80, -110)):
        c.rect(x + wx * s - 40 * s, y + wy * s - 40 * s, x + wx * s + 40 * s, y + wy * s + 40 * s, (60, 70, 90) if window_tree else (250, 220, 140), 4 * s)
        if window_tree:
            k = window_tree; c.line([(x + wx * s, y + wy * s), (x + wx * s + 30 * s * k, y + wy * s - 90 * s * k)], (90, 60, 40), 10 * s)
            c.circ(x + wx * s + 30 * s * k, y + wy * s - 110 * s * k, 60 * s * k, (60, 130, 70))
    c.rect(x + 30 * s, y - 130 * s, x + 110 * s, y, (90, 60, 50), 4 * s)
    for i in range(int(mould * 14)):
        rr = np.random.default_rng(i + int(x)); c.circ(x + rr.uniform(-140, 140) * s, y - rr.uniform(10, 290) * s, rr.uniform(8, 22) * s, (60, 80, 50, 200))
def street(T, flood=0.0, swamp=0.0, lake=0.0, dark=0.0, houses=True, mould=0.0):
    """the same street over 100 years. flood: water depth 0..1 (0..300px); swamp: reeds/trees; lake: water up to roofs"""
    im = vgrad(mix((150, 170, 190), (90, 100, 120), dark), mix((200, 210, 220), (130, 140, 150), dark)); c = Cv()
    c.rect(0, 1500, W, H, mix((100, 104, 110), (80, 110, 70), swamp)); c.rect(0, 1560, W, 1580, (230, 230, 220) if swamp < 0.5 else (70, 100, 60))
    if houses:
        for i, (x, col) in enumerate(((180, (200, 120, 90)), (540, (220, 200, 150)), (900, (150, 170, 200)))):
            house(c, x, 1500, 1.0, col, window_tree=swamp, mould=mould)
    im.alpha_composite(c.out()); c = Cv()
    if swamp > 0:
        for i in range(30):
            rr = np.random.default_rng(i); x = rr.uniform(0, W); h_ = rr.uniform(60, 180) * swamp; c.line([(x, 1700), (x + 10, 1700 - h_)], (70, 120, 60), 8)
    level = 1500 + 60 - flood * 300 - lake * 300
    if flood > 0 or lake > 0:
        pts = [(x, level + 10 * math.sin(x / 70 + T * 3)) for x in range(-20, W + 40, 20)]
        c.poly(pts + [(W + 40, H), (-20, H)], mix((110, 90, 60), WATER, min(1, swamp + lake)) + (225,))
    im.alpha_composite(c.out())
    return im, level

# ================= hook / loop: year 100, the town is a lake =================
LOOPL = END - (w(141) - 0.05)
def lake_scene(Tm, label_t=None, hud_on=True):
    lp = math.sin(math.pi * Tm / END)
    im, level = street(Tm, lake=1.0, swamp=0.0, dark=0.35, houses=False)
    c = Cv()
    for x in (170, 910): c.poly([(x - 170, 1330), (x, 1190), (x + 170, 1330)], (90, 60, 60))   # rooftops poking out
    c.rect(640, 1150, 690, 1240, (90, 60, 60))
    # you on the middle roof with an umbrella
    c.poly([(360, 1330), (540, 1160), (720, 1330)], (110, 80, 70))
    r = you(540, 1185, 0.85, look=(0.4, -0.3), mouth="open", brow=0.6, handR=(62, 70)); r.blink = 0 if (Tm < 0.3 or Tm > END - 0.4) else blink(Tm); r.draw(c); I.umbrella(c, r, 0.0, (40, 90, 170))
    for i in range(5):   # ducks / floating stuff
        c.ell(100 + i * 220 + 30 * math.sin(Tm + i), 1420 + 40 * (i % 2) + 20 * math.sin(Tm * 2 + i), 160 + i * 220 + 30 * math.sin(Tm + i), 1450 + 40 * (i % 2) + 20 * math.sin(Tm * 2 + i), (200, 160, 100))
    sub = Cv()   # things under the water: a car, house walls, a lamp post
    sub.rect(60, 1340, 300, 1700, (60, 80, 110, 160)); sub.rect(780, 1340, 1040, 1700, (60, 80, 110, 160))
    C.car(sub, 540, 1640, 1.0, (50, 70, 100)); sub.rect(860, 1100, 876, 1700, (40, 44, 56)); sub.rect(830, 1080, 910, 1110, (40, 44, 56), 8); sub.circ(870, 1120, 14, (255, 230, 150))
    im.alpha_composite(c.out()); lay = sub.out(); lay.putalpha(lay.split()[3].point(lambda v: v * 6 // 10)); im.alpha_composite(lay); rain(im, Tm, 1.2)
    o = zoom(im, 1.0 + 0.03 * lp)
    if label_t is not None: kinetic(o, "IT RAINED FOR 100 YEARS", label_t, 230, 62, red=("100", "YEARS"))
    if hud_on: hud(o, "YEAR 100", 1.0)
    return finish(o, Tm, lut=LUT_NIGHT, bloom=0.3, vig=0.8)
def s_hook(t, d, T): return lake_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return lake_scene(T % END, T - (w(141) - 0.05))

# ================= timeline =================
def s_day1(t, d, T):
    im = vgrad((230, 200, 160), (200, 170, 130)); c = Cv()
    c.rect(560, 380, 1000, 1000, (240, 240, 236), 12); c.rect(580, 400, 980, 980, (120, 140, 170), 6); im.alpha_composite(c.out())
    win = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rain(win, T, 0.8); m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle([580, 400, 980, 980], fill=255); win.putalpha(ImageChops.multiply(win.split()[3], m)); im.alpha_composite(win)
    c = Cv(); c.rect(560, 680, 1000, 690, (240, 240, 236)); c.rect(775, 400, 785, 980, (240, 240, 236))
    c.rect(0, 1500, W, H, (150, 110, 80)); c.rect(80, 1150, 560, 1500, (170, 60, 60), 30)   # sofa
    r = you(330, 1700, 1.3, look=(1, -0.3), mouth="smile", handR=(90, 120), handshapeR="grip"); r.sit = True; r.blink = blink(T); r.draw(c)
    hx, hy = r.hand_pos; c.rect(hx - 30, hy - 70, hx + 30, hy, (240, 240, 245), 10)
    for i in range(3): q = (T * 0.8 + i / 3) % 1; c.circ(hx + 10 * math.sin(T * 3 + i), hy - 90 - 120 * q, 10 + 10 * q, (255, 255, 255, int(160 * (1 - q))))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0); hud(o, "DAY 1", 0.01); lbl(o, T, [(w(14), "IT'S COSY", "COSY")], 86)
    return wrap(o, t, T, LUT_DAY, -1)
def s_ground(t, d, T):
    im = vgrad((150, 170, 190), (190, 200, 210)); c = Cv()
    c.rect(0, 700, W, 760, (90, 150, 70))
    for i, col in enumerate(((120, 90, 60), (110, 82, 56), (96, 72, 50))): c.rect(0, 760 + i * 380, W, 1140 + i * 380, col)
    k = clamp((T - w(18)) / 2.4); lvl = 1900 - 1140 * k
    c.rect(0, lvl, W, H, (60, 110, 170, 200))
    for i in range(30): rr = np.random.default_rng(i); x, y = rr.uniform(0, W), rr.uniform(800, 1880); c.circ(x, y, 14, (80, 140, 210, 220) if y > lvl else (140, 110, 80))
    im.alpha_composite(c.out()); rain(im, T, 0.7)
    o = zoom(im, 1.0); hud(o, "DAY 3", 0.02)
    lbl(o, T, [(w(18), "THE GROUND IS FULL", "FULL")], 72)
    if T > w(25): stamp(o, "CAN'T SOAK ANY MORE", T - w(25), 540, 1300, YEL, 56, -6)
    return wrap(o, t, T, LUT_DAY, 1)
def s_runoff(t, d, T):
    im, lvl = street(T, flood=0.12); c = Cv()
    for i in range(10): xx = (T * 600 + i * 140) % (W + 200) - 100; c.line([(xx, 1600 + (i % 3) * 40), (xx + 90, 1600 + (i % 3) * 40)], (220, 236, 255, 200), 8)
    r = you(540, 1820, 1.1, look=(0, 0.6), mouth="flat", handR=(62, 70)); r.blink = blink(T); r.draw(c); I.umbrella(c, r, 0, (200, 60, 60))
    im.alpha_composite(c.out()); rain(im, T)
    o = zoom(im, 1.0); hud(o, "DAY 3", 0.03); lbl(o, T, [(w(30), "IT RUNS INTO THE STREETS", "STREETS")], 62)
    return wrap(o, t, T, LUT_DAY, -1)
def s_drain(t, d, T):
    im, lvl = street(T, flood=0.3, dark=0.2); c = Cv()
    q = abs(math.sin(T * 6)); c.ell(380, 1600 - 260 - 60 * q, 700, 1600 - 200 - 60 * q, (60, 62, 70))   # manhole lid flying
    for i in range(24): a = -math.pi / 2 + (i - 12) * 0.06; L = 300 + 80 * math.sin(T * 9 + i); c.line([(540, 1640), (540 + math.cos(a) * L, 1640 + math.sin(a) * L)], (200, 225, 255, 200), 12)
    im.alpha_composite(c.out()); rain(im, T)
    o = zoom(im, 1.0, shake=4, T=T); hud(o, "WEEK 1", 0.05); lbl(o, T, [(w(37), "WEEK ONE", "WEEK"), (w(39), "DRAINS OVERFLOW", "OVERFLOW")], 76)
    return wrap(o, t, T, LUT_DAY, 1)
def s_river(t, d, T):
    im = vgrad((120, 140, 160), (170, 180, 190)); c = Cv(); c.rect(0, 1100, W, H, (90, 130, 70))
    k = clamp(t / d); top = 1400 - 300 * k
    c.poly([(0, top), (W, top - 40), (W, H), (0, H)], WATER)
    for i in range(8): xx = (T * 500 + i * 160) % (W + 200) - 100; c.line([(xx, top + 80 + i * 40), (xx + 120, top + 80 + i * 40)], (200, 220, 240), 6)
    c.rect(200, 1180, 880, 1220, (130, 110, 90)); c.rect(260, 1220, 300, 1400, (110, 90, 70)); c.rect(780, 1220, 820, 1400, (110, 90, 70))   # bridge
    im.alpha_composite(c.out()); rain(im, T)
    o = zoom(im, 1.0, shake=3, T=T); hud(o, "WEEK 1", 0.06); lbl(o, T, [(w(41), "RIVERS BURST", "BURST")], 86)
    return wrap(o, t, T, LUT_DAY, -1)
def s_mould(t, d, T):
    im = vgrad((220, 214, 200), (190, 184, 170)); c = Cv(); c.rect(0, 1500, W, H, (150, 110, 80))
    k = clamp((T - w(44)) / 2.6)
    for i in range(int(60 * k)):
        rr = np.random.default_rng(i); x, y = rr.uniform(40, W - 40), rr.uniform(450, 1450); r_ = rr.uniform(14, 50) * min(1, k * 1.5)
        if abs(x - 330) < 170 and y > 900: continue   # keep clear of the face
        c.circ(x, y, r_, (50, 70, 40, 200)); c.circ(x + r_ * 0.4, y - r_ * 0.3, r_ * 0.5, (70, 90, 50, 200))
    r = you(330, 1820, 1.35, look=(1, -0.5), mouth="frown", brow=0.8, handR=(140, 200), handshapeR="point" if False else "open"); r.blink = blink(T); r.draw(c)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0); hud(o, "WEEK 1", 0.07)
    if T > w(50) - 0.1:
        dd = ImageDraw.Draw(o); dd.rounded_rectangle([600, 1500, 1000, 1640], radius=40, fill=NAVY + (240,)); dd.text((800, 1570), "24-48 HRS", font=F(56, True), fill=YEL, anchor="mm")
    lbl(o, T, [(w(43), "MOULD IN YOUR WALLS", "MOULD"), (w(50), "IT ONLY NEEDS 1-2 DAYS", "1-2")], 66)
    return wrap(o, t, T, LUT_DAY, 1)
def s_crops(t, d, T):
    im = vgrad((130, 140, 150), (170, 170, 160)); c = Cv(); c.rect(0, 1200, W, H, (110, 90, 60))
    k = clamp((T - w(61)) / 1.6)
    for row in range(6):
        for i in range(9):
            x = 60 + i * 120 + (row % 2) * 60; y = 1260 + row * 110; col = mix((90, 160, 60), (110, 90, 50), k)
            c.line([(x, y), (x + 20 * k, y - 90 + 50 * k)], col, 10); c.ell(x - 26 + 20 * k, y - 110 + 50 * k, x + 26 + 20 * k, y - 80 + 50 * k, col)
    c.rect(0, 1500, W, H, (90, 120, 160, 120))
    im.alpha_composite(c.out()); rain(im, T)
    o = zoom(im, 1.0); hud(o, "MONTH 1", 0.1); lbl(o, T, [(w(59), "MONTH ONE", "MONTH"), (w(61), "CROPS ROT", "ROT")], 86)
    return wrap(o, t, T, LUT_DAY, -1)
def s_slide(t, d, T):
    im = vgrad((120, 130, 150), (170, 170, 170)); c = Cv()
    k = ease(clamp(t / d))
    c.poly([(0, 1700), (0, 900), (400, 700), (W, 1300), (W, 1700)], (80, 120, 60))
    c.poly([(150 + 300 * k, 820 + 400 * k), (420 + 300 * k, 720 + 400 * k), (700 + 250 * k, 1050 + 400 * k), (300 + 250 * k, 1150 + 400 * k)], MUD)   # mud tongue
    house(c, 300 + 240 * k, 900 + 380 * k, 0.5, (200, 200, 200))
    c.rect(0, 1700, W, H, (70, 80, 60))
    im.alpha_composite(c.out()); rain(im, T)
    o = zoom(im, 1.0, shake=6, T=T); hud(o, "MONTH 1", 0.12); lbl(o, T, [(w(66), "HILLSIDES SLIDE", "SLIDE")], 82)
    return wrap(o, t, T, LUT_DAY, 1)
def s_roads(t, d, T):
    im, lvl = street(T, flood=0.45, dark=0.25); c = Cv()
    c.poly([(300, 1500), (780, 1500), (700, 1800), (360, 1800)], (60, 50, 40))   # chasm in the road
    for i in range(6): c.rect(380 + i * 60, 1580 + (i % 2) * 40, 430 + i * 60, 1620 + (i % 2) * 40, (100, 104, 110))
    im.alpha_composite(c.out()); rain(im, T)
    o = zoom(im, 1.0); hud(o, "YEAR 1", 0.15); lbl(o, T, [(w(70), "YEAR ONE", "YEAR"), (w(72), "ROADS WASHED AWAY", "WASHED")], 76)
    return wrap(o, t, T, LUT_DAY, -1)
def s_leave(t, d, T):
    im, lvl = street(T, flood=0.5, dark=0.25); c = Cv()
    x = lerp(540, 1300, ease(clamp(t / d))); C.car(c, x, 1620, 1.2, (80, 100, 160))
    for i in range(3): c.rect(x - 160 + i * 110, 1380 - (i % 2) * 30, x - 70 + i * 110, 1460, [(200, 60, 60), (240, 200, 60), (90, 160, 90)][i], 10)
    im.alpha_composite(c.out()); rain(im, T)
    o = zoom(im, 1.0); hud(o, "YEAR 1", 0.17); lbl(o, T, [(w(76), "PEOPLE MOVE OUT", "OUT")], 82)
    return wrap(o, t, T, LUT_DAY, 1)
def s_swamp(t, d, T):
    k = clamp((T - w(82)) / 2.5)
    im, lvl = street(T, flood=0.4, swamp=0.4 + 0.6 * k, dark=0.3); c = Cv()
    for i in range(4):   # frogs
        x = 150 + i * 260; y = 1700 + 30 * math.sin(T * 3 + i); c.ell(x - 40, y - 26, x + 40, y + 20, (90, 160, 70)); c.circ(x - 20, y - 26, 12, WHITE); c.circ(x + 20, y - 26, 12, WHITE); c.circ(x - 20, y - 26, 6, INK); c.circ(x + 20, y - 26, 6, INK)
    im.alpha_composite(c.out()); rain(im, T, 0.8)
    o = zoom(im, 1.0); hud(o, "YEAR 10", 0.3); lbl(o, T, [(w(82), "YEAR TEN", "TEN"), (w(85), "YOUR TOWN = A SWAMP", "SWAMP"), (w(90), "TREES IN THE WINDOWS", "TREES")], 70)
    return wrap(o, t, T, LUT_DAY, -1)
def s_year100(t, d, T):
    o = lake_scene(T, None, False).convert("RGBA")
    hud(o, "YEAR 100", 1.0); lbl(o, T, [(w(97), "100 YEARS LATER?", "100"), (w(102), "IT COULD BE A LAKE", "LAKE")], 72)
    if t < 0.22: o = whip(o, 1 - t / 0.22, 1)
    return o.convert("RGB")
def s_globe(t, d, T):
    im = space3(T, 40, 0); planet3(im, 540, 1150, 380, T * 0.3 + 2.2, "earth")
    k = min(1, popk(T, w(108))); dd = Cv()
    if k: dd.circ(620, 1080, 24 * k, RED); dd.circ(620, 1080, 50 * k, (232, 68, 58, 90))
    im.alpha_composite(dd.out())
    o = zoom(im, 1.0 + 0.05 * t); lbl(o, T, [(w(107), "PEOPLE ALREADY LIVE LIKE THIS", "ALREADY")], 52)
    return wrap(o, t, T, LUT_NIGHT, -1)
def s_mawsynram(t, d, T):
    im = vgrad((150, 170, 170), (200, 210, 200)); c = Cv()
    c.poly([(0, 1300), (300, 900), (600, 1100), (900, 850), (W, 1000), (W, H), (0, H)], (70, 130, 80)); c.poly([(0, 1500), (400, 1250), (W, 1400), (W, H), (0, H)], (60, 115, 70))
    for i, x in enumerate((220, 460, 760)): c.rect(x - 70, 1330 - i * 20, x + 70, 1430 - i * 20, (200, 190, 170)); c.poly([(x - 90, 1330 - i * 20), (x, 1260 - i * 20), (x + 90, 1330 - i * 20)], (90, 90, 100))
    im.alpha_composite(c.out()); rain(im, T, 1.3)
    o = zoom(im, 1.0)
    if T > w(120) - 0.1:   # 12 m vs a person
        dd = ImageDraw.Draw(o); k = clamp((T - (w(120) - 0.1)) / 0.8); top = 1800 - 1100 * k
        dd.rectangle([820, top, 900, 1800], fill=(80, 150, 230, 220)); dd.text((860, top - 40), "12 m", font=F(52, True), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=INK)
        cc = Cv(); r = you(700, 1800, 0.35, look=(1, -1), mouth="open"); r.draw(cc); o.alpha_composite(cc.out())
    lbl(o, T, [(w(116), "MAWSYNRAM, INDIA", "MAWSYNRAM,"), (w(120), "12 METRES A YEAR", "12")], 72)
    return wrap(o, t, T, LUT_DAY, 1)
def rootbridge(c, x0, x1, y, s, k=1.0):
    for i in range(7):
        sag = 120 + i * 8; pts = [(lerp(x0, x1, q), y + i * 10 + sag * math.sin(math.pi * q)) for q in np.linspace(0, k, 20)]
        if len(pts) > 1: c.line(pts, (110, 80, 50), 14 - i)
    c.rect(x0 - 120, y - 400, x0 + 20, y + 300, (90, 70, 50), 30); c.rect(x1 - 20, y - 400, x1 + 120, y + 300, (90, 70, 50), 30)
    c.circ(x0 - 50, y - 480, 200, (60, 120, 60)); c.circ(x1 + 50, y - 480, 200, (60, 120, 60))
def s_bridge(t, d, T):
    im = vgrad((150, 180, 170), (200, 210, 200)); c = Cv(); c.rect(0, 1500, W, H, WATER)
    for i in range(8): xx = (T * 300 + i * 160) % (W + 200) - 100; c.line([(xx, 1560 + i * 40), (xx + 110, 1560 + i * 40)], (200, 220, 240), 6)
    rootbridge(c, 160, 920, 1150, 1.0, 1.0)
    x = lerp(240, 820, clamp(t / d)); r = you(x, 1150 + 130 * math.sin(math.pi * (x - 160) / 760), 0.6, look=(1, 0), mouth="grin"); walk_pose(r, walk_phase(x - 240, 0.6)); r.blink = blink(T); r.draw(c)
    im.alpha_composite(c.out()); rain(im, T)
    o = zoom(im, 1.0); lbl(o, T, [(w(126), "SO THEY GROW BRIDGES", "GROW"), (w(130), "FROM LIVING TREE ROOTS", "ROOTS")], 66)
    return wrap(o, t, T, LUT_DAY, -1)
def s_yours(t, d, T):
    im, lvl = street(T, flood=0.2); c = Cv()
    c.rect(700, 1500, 860, 1560, (110, 80, 60), 10); c.line([(780, 1500), (780, 1430 - 30 * math.sin(T * 2))], (70, 130, 60), 10); c.ell(760, 1400, 820, 1440, (80, 150, 70))   # tiny sapling
    r = you(420, 1820, 1.3, look=(1, 0.4), mouth="grin", handR=(150, 90), handshapeR="grip"); r.blink = blink(T); r.draw(c)
    hx, hy = r.hand_pos; c.rect(hx, hy - 50, hx + 110, hy + 30, (60, 140, 200), 14); c.line([(hx + 110, hy - 30), (hx + 200, hy - 10)], (60, 140, 200), 14)
    for i in range(6): q = (T * 2 + i / 6) % 1; c.circ(hx + 200 + 30 * q, hy - 10 + 200 * q, 8, (150, 200, 255))
    im.alpha_composite(c.out()); rain(im, T, 0.8)
    o = zoom(im, 1.0); lbl(o, T, [(w(135), "START GROWING YOURS", "YOURS")], 70)
    return wrap(o, t, T, LUT_DAY, 1)

SH = [(0, s_hook), (w(14) - .1, s_day1), (w(18) - .1, s_ground), (w(30) - .1, s_runoff), (w(37) - .1, s_drain), (w(41) - .1, s_river), (w(43) - .1, s_mould),
      (w(59) - .1, s_crops), (w(66) - .1, s_slide), (w(70) - .1, s_roads), (w(76) - .1, s_leave), (w(82) - .1, s_swamp), (w(97) - .1, s_year100),
      (w(107) - .1, s_globe), (w(116) - .1, s_mawsynram), (w(126) - .1, s_bridge), (w(135) - .1, s_yours), (w(141) - .05, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/r2_{T:05.2f}.png")
        sys.exit()
    if mode == "sheet":
        ts = []
        for i, (a, fn) in enumerate(SH):
            b = SH[i + 1][0] if i + 1 < len(SH) else END
            ts += [a + 0.4, b - 0.15] if b - a > 2.2 else [a + (b - a) * 0.65]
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
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.2)
    for i in [14, 18, 30, 39, 41, 43, 50, 59, 61, 66, 70, 72, 76, 82, 85, 90, 102, 116, 120, 126, 130, 135]: place(fx, w(i), pop(), 0.24)
    for i in [25, 106, 121]: place(fx, w(i), ding(1320, 1.0, 0.45), 0.55)
    for i in [39, 68, 74]: place(fx, w(i), thud(), 0.5)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{JOB}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
