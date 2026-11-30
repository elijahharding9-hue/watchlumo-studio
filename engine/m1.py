"""5 Seconds: the bottom of the ocean (story + new shot style, loop). Usage: python3 m1.py still T.. | sheet | partN | mix"""
from eng import *
from shots import *
import meteor3 as M
from touch3 import thud
import iron3 as I
import spin3 as S
OUT = "/home/claude/v3/m1"; JOB = "/home/claude/m1"
WD = json.load(open(f"{JOB}/words.json"))
def w(i): return WD[i][1]
END = 39.21
stamp = M.stamp; vgrad = I.vgrad
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0
def lbl(o, T, items, size=70):
    cur = None
    for t0, tx, rd in items:
        if T >= t0 - 0.1: cur = (t0, tx, rd)
    if cur: kinetic(o, cur[1], T - (cur[0] - 0.1), 230, size if len(cur[1]) < 20 else int(size * 0.8), red=tuple(cur[2]) if isinstance(cur[2], (list, tuple)) else (cur[2],))
def fin(o, T, lut=LUT_NIGHT, bloom=0.4, vig=1.0): return finish(o, T, lut=lut, bloom=bloom, vig=vig)
def count(o, n, k): S.countdown(o, n, k)

# ---------------- sets & props ----------------
RS = np.random.default_rng(5); SNOW = [(RS.uniform(0, W), RS.uniform(0, H), RS.uniform(2, 6), RS.uniform(10, 40)) for _ in range(160)]
def abyss(T, glow_xy=None, depth_k=1.0):
    im = vgrad(mix((10, 30, 60), (2, 4, 12), depth_k), (0, 0, 4)); c = Cv()
    for x, y, r_, sp in SNOW: c.circ((x + 10 * math.sin(T + y)) % W, (y + T * sp) % H, r_, (200, 220, 240, 90))
    im.alpha_composite(c.out())
    if glow_xy: glow(im, glow_xy[0], glow_xy[1], 700, (90, 170, 220), 90)
    return im
def amphipod(c, x, y, s, T):
    """little pale shrimp-like creature, glowing"""
    for i in range(6): c.line([(x - 40 * s + i * 22 * s, y + 18 * s), (x - 44 * s + i * 22 * s + 10 * s * math.sin(T * 9 + i), y + 52 * s)], (230, 220, 210), 5 * s)
    segs = 7
    for i in range(segs):
        q = i / (segs - 1); c.ell(x - 90 * s + i * 30 * s, y - 34 * s + 10 * s * math.sin(q * 3), x - 40 * s + i * 30 * s, y + 26 * s + 10 * s * math.sin(q * 3), mix((245, 236, 226), (220, 205, 195), q))
    c.circ(x + 100 * s, y - 6 * s, 9 * s, INK); c.line([(x + 110 * s, y - 20 * s), (x + 190 * s, y - 70 * s + 15 * s * math.sin(T * 3))], (230, 220, 210), 4 * s); c.line([(x + 110 * s, y - 16 * s), (x + 200 * s, y - 30 * s + 15 * s * math.sin(T * 3 + 1))], (230, 220, 210), 4 * s)
def plastic_bag(c, x, y, s, T):
    wob = math.sin(T * 1.7)
    c.poly([(x - 120 * s, y - 120 * s + 10 * wob * s), (x + 120 * s, y - 110 * s), (x + 150 * s, y + 130 * s), (x - 140 * s, y + 140 * s + 10 * wob * s)], (235, 238, 242, 200))
    c.poly([(x - 120 * s, y - 120 * s), (x - 70 * s, y - 230 * s), (x - 30 * s, y - 120 * s)], (235, 238, 242, 200)); c.poly([(x + 30 * s, y - 115 * s), (x + 80 * s, y - 230 * s), (x + 120 * s, y - 110 * s)], (235, 238, 242, 200))
    c.text(x, y + 20 * s, "THANK YOU", 34 * s, (200, 60, 60), heavy=True)
def beach(T):
    im = vgrad((120, 190, 245), (200, 230, 250)); glow(im, 860, 340, 420, (255, 240, 180), 200); c = Cv(); c.circ(860, 340, 110, (255, 240, 170))
    c.poly([(0, 1050)] + [(x, 1050 + 14 * math.sin(x / 80 + T * 2)) for x in range(0, W + 40, 40)] + [(W, 1400), (0, 1400)], (60, 150, 200))
    c.poly([(0, 1300)] + [(x, 1300 + 20 * math.sin(x / 60 + T * 2.5)) for x in range(0, W + 40, 40)] + [(W, 1380), (0, 1380)], (235, 245, 250))
    c.rect(0, 1360, W, H, (240, 214, 160)); im.alpha_composite(c.out()); return im
def everest(c, x, base, h, s=1.0):
    c.poly([(x - 420 * s, base), (x - 60 * s, base - h), (x + 40 * s, base - h + 60 * s), (x + 460 * s, base)], (120, 110, 110))
    c.poly([(x - 140 * s, base - h + 160 * s), (x - 60 * s, base - h), (x + 40 * s, base - h + 60 * s), (x + 110 * s, base - h + 190 * s), (x - 20 * s, base - h + 140 * s)], (245, 248, 252))
def jet(c, x, y, s, col=(230, 232, 238)):
    c.rect(x - 220 * s, y - 26 * s, x + 220 * s, y + 26 * s, col, 26 * s); c.poly([(x - 40 * s, y), (x + 60 * s, y), (x - 10 * s, y + 130 * s), (x - 90 * s, y + 130 * s)], shade(col, 0.85))
    c.poly([(x - 220 * s, y - 10 * s), (x - 170 * s, y - 10 * s), (x - 200 * s, y - 90 * s), (x - 236 * s, y - 90 * s)], shade(col, 0.85)); c.circ(x + 200 * s, y - 4 * s, 18 * s, (90, 140, 200))
def swimmer(T, x, y, s, **kw):
    r = Rig(x=x, fy=y + 640 * s * 0.0 + 700 * s, s=s, face=1, look=(0, -0.4), mouth="open", brow=0.9); fall_pose(r, T); r.__dict__.update(kw); return r

# ---------------- hook / loop ----------------
LOOPL = END - (w(125) - 0.05)
def hook_scene(Tm, label_t):
    lp = math.sin(math.pi * Tm / END)
    im = abyss(Tm, (540, 1300)); sq = 0.82 + 0.05 * math.sin(Tm * 9)
    im.alpha_composite(closeup(Tm, mouth="open", mouth_k=1.4, brow=1.0, look=(0.1, -0.5), squash=sq, blink=0, y=1100 - 640 * 4.6 * (1 - sq), s=4.6))
    c = Cv()
    for i in range(14): q = (Tm * 0.6 + i / 14) % 1; c.circ(140 + 60 * math.sin(i * 2 + Tm) + (i % 2) * 800, 1700 - q * 1300, 10 + 14 * q, (180, 220, 255, int(200 * (1 - q))))   # bubbles at the sides
    for k_ in range(6):   # screen cracks from the corners
        rr = np.random.default_rng(k_); x0, y0 = [(0, 520), (W, 600), (0, 1900), (W, 1880), (60, 1200), (W - 40, 1300)][k_]; pts = [(x0, y0)]
        for j in range(4): pts.append((pts[-1][0] + (1 if x0 < 540 else -1) * rr.uniform(40, 110), pts[-1][1] + rr.uniform(-90, 90)))
        c.line(pts, (220, 240, 255, 200), 5)
    im.alpha_composite(c.out())
    o = cam(im, Tm % 2.0, 2.0, "crash", (540, 1150), 0.35); o = shake(o, Tm, 7)
    dd = ImageDraw.Draw(o); dd.rounded_rectangle([300, 1700, 780, 1820], radius=36, fill=NAVY + (240,)); dd.text((540, 1760), "10,935 m DOWN", font=F(54, True), fill=YEL, anchor="mm")
    kinetic(o, "5 SECONDS AT THE BOTTOM", label_t, 230, 60, red=("BOTTOM",)); kinetic(o, "OF THE OCEAN", label_t - 0.15, 380, 56, red=("OCEAN",))
    count(o, 5, 1 - (Tm % 1.0) if Tm < LOOPL * 0 + 3 else 1.0)
    return fin(o, Tm, vig=1.2)
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - (w(125) - 0.05))

# ---------------- shots ----------------
def s_beachpov(t, d, T):
    im = beach(T); c = Cv()
    def icecream(c, x, y):
        c.poly([(x - 50, y), (x + 50, y), (x, y + 170)], (220, 170, 110)); c.circ(x, y - 20, 62, (255, 200, 220)); c.circ(x - 20, y - 60, 30, (255, 220, 235))
    pov_hands(c, T, hold=icecream, col=(46, 96, 210)); im.alpha_composite(c.out())
    o = cam(im, t, d, "pull", (540, 1200)); o = zoom_through(o, t, d, pt_out=(790, 1180))
    lbl(o, T, [(w(10), "ONE SECOND AGO...", "AGO...")], 76)
    return fin(o, T, LUT_DAY, 0.4, 0.7)
def s_black(t, d, T):
    im = abyss(T, (540, 1300)); im.alpha_composite(closeup(T, mouth="open", brow=1.0, look=(0.2, 0.3), mouth_k=1.6, blink=0))
    shiver = T > w(23)
    if shiver:
        c = Cv()
        for i in range(8): a = i * 0.8; c.poly([(540 + math.cos(a) * 520, 1150 + math.sin(a) * 520), (540 + math.cos(a + 0.15) * 600, 1150 + math.sin(a + 0.15) * 600), (540 + math.cos(a - 0.1) * 640, 1150 + math.sin(a - 0.1) * 640)], (200, 230, 255, 160))
        im.alpha_composite(c.out())
    o = zoom_through(cam(im, t, d, "push", (540, 1100)), t, d, pt_in=(540, 1150)); o = _shake(o, T, 6 if shiver else 0)
    lbl(o, T, [(w(19), "PITCH BLACK", "BLACK"), (w(24), "AND FREEZING", "FREEZING")], 86)
    return fin(o, T, vig=1.3)
def shake(o, T, a): return _shake(o, T, a)
def _shake(o, T, a):
    return o if not a else o.transform(o.size, Image.AFFINE, (1, 0, a * math.sin(T * 61), 0, 1, a * math.cos(T * 53)), resample=Image.BICUBIC)
def s_lookup(t, d, T):
    im = vgrad((70, 140, 200), (2, 4, 12)); c = Cv()
    for x, y, r_, sp in SNOW[:80]: c.circ(x, (y - T * sp * 3) % H, r_, (200, 220, 240, 90))
    c.ell(400, 120, 680, 200, (230, 245, 255, 200))   # tiny far surface light
    r = Rig(x=540, fy=2350, s=1.75, face=1, look=(0, -1), mouth="open", brow=0.6, handR=(150, -120), handL=(-150, -100), handshapeR="open", handshapeL="open"); r.blink = 0; r.draw(c)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_up", (540, 960)); dd = ImageDraw.Draw(o); m = int(lerp(0, 10935, clamp(t / (d * 0.8))))
    dd.rounded_rectangle([60, 600, 360, 700], radius=30, fill=NAVY + (235,)); dd.text((210, 650), f"{m:,} m", font=F(52, True), fill=YEL if 'YEL' in globals() else (250, 204, 40), anchor="mm")
    lbl(o, T, [(w(26), "ABOVE YOUR HEAD...", "HEAD..."), (w(30), "11 KM OF WATER", "11")], 76)
    return fin(o, T)
YEL = (250, 204, 40)
def s_everest(t, d, T):
    im = vgrad((40, 90, 150), (4, 8, 24)); c = Cv()
    c.rect(0, 120, W, 200, (120, 190, 240, 200)); c.rect(0, 196, W, 206, WHITE); c.text(540, 160, "SEA LEVEL", 48, INK, heavy=True)
    k = eout(clamp((T - w(36)) / 1.0)); everest(c, 540, 1900 + (1 - k) * 0, 1450 * k + 10, 1.0)
    if k > 0.9:
        c.line([(760, 210), (760, 1900 - 1450)], (250, 204, 40), 8); c.text(800, 330, "2 KM", 60, YEL, anchor="lm", heavy=True)
    rr_ = Rig(x=900, fy=1880, s=0.35, face=-1, look=(-1, -1), mouth="open"); rr_.draw(c)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pull", (540, 1300))
    lbl(o, T, [(w(35), "DROP EVEREST IN...", "EVEREST"), (w(44), "STILL WOULDN'T REACH", "WOULDN'T")], 72)
    return fin(o, T, LUT_NIGHT, 0.3, 0.9)
def s_pressure(t, d, T):
    im = abyss(T, (540, 1200), 1.0); c = Cv()
    r = Rig(x=540, fy=1820, s=1.35, face=1); cower_pose(r, T); r.squash = lerp(0.9, 0.7, clamp(t / d)); r.kneeR = 0.5; r.kneeL = -0.5; r.footR = (60, 0); r.footL = (-60, 0); r.blink = 0
    if T < w(55): r.draw(c)
    q = popk(T, w(51) - 0.1)
    if q:
        for ang in (165, 185, 205, 335, 355, 15):
            a = math.radians(ang); R0 = 560 - 60 * math.sin(T * 7); cx, cy = 540, 1520
            p1 = (cx + math.cos(a) * R0, cy + math.sin(a) * R0 * 1.15); p2 = (cx + math.cos(a) * (R0 - 170), cy + math.sin(a) * (R0 - 170) * 1.15)
            c.line([p1, p2], (255, 90, 80, 230), 24); c.poly([p2, (p2[0] + math.cos(a + 2.6) * 56, p2[1] + math.sin(a + 2.6) * 56), (p2[0] + math.cos(a - 2.6) * 56, p2[1] + math.sin(a - 2.6) * 56)], (255, 90, 80, 230))
    im.alpha_composite(c.out())
    if T >= w(55): im.alpha_composite(closeup(T, mouth="open", mouth_k=1.3, brow=1.0, squash=0.74, blink=0, look=(0, 0.3), s=4.4, y=1200 - 640 * 4.4 * 0.26))
    o = _shake(cam(im, t, d, "crash", (540, 1250), 0.6), T, 7 if T > w(52) else 0)
    count(o, 2, 1 - clamp(t / d))
    lbl(o, T, [(w(49), "TWO SECONDS", "TWO"), (w(51), "THE PRESSURE HITS", "PRESSURE"), (w(55), "1,000x STRONGER", "1,000x")], 76)
    return fin(o, T, vig=1.2)
def s_jets(t, d, T):
    im = abyss(T, (540, 900), 0.8); c = Cv()
    n = int(clamp((T - w(64)) / 1.6) * 50)
    for i in range(min(n, 14)):
        jet(c, 540 + (30 if i % 2 else -30), 1060 - i * 92, 0.8, [(230, 232, 238), (210, 220, 236), (236, 226, 220)][i % 3])
    r = Rig(x=540, fy=1900, s=0.9, face=1); cower_pose(r, T); r.blink = 0; r.draw(c)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_down", (540, 960)); dd = ImageDraw.Draw(o)
    dd.rounded_rectangle([700, 560, 1040, 670], radius=34, fill=NAVY + (240,)); dd.text((870, 615), f"x{n} JETS", font=F(56, True), fill=YEL, anchor="mm")
    lbl(o, T, [(w(64), "50 JUMBO JETS ON YOU", "50")], 72)
    return fin(o, T)
def s_drift(t, d, T):
    im = abyss(T, (540, 1000)); c = Cv()
    x = lerp(1250, -200, clamp(t / (d * 1.2))); amphipod(c, x, 900, 1.6, T)
    pov_hands(c, T, spread=1.15, lift=-40); im.alpha_composite(c.out()); glow(im, x, 900, 300, (220, 240, 255), 70)
    o = cam(im, t, d, "pan_l", (540, 1000))
    count(o, 3, 1 - clamp(t / d))
    lbl(o, T, [(w(73), "THREE SECONDS", "THREE"), (w(75), "SOMETHING DRIFTS PAST", "DRIFTS")], 72)
    return fin(o, T)
def s_creature(t, d, T):
    im = abyss(T, (540, 1100)); c = Cv(); amphipod(c, 520, 1150, 3.2, T); im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (600, 1150)); o = zoom_through(o, t, d, pt_out=(830, 1130))
    lbl(o, T, [(w(81), "IT LIVES DOWN HERE", "LIVES")], 72)
    return fin(o, T, bloom=0.5)
def s_floor(t, d, T):
    im = abyss(T, (540, 1300)); c = Cv()
    c.poly([(0, 1500)] + [(x, 1500 + 40 * math.sin(x / 140)) for x in range(0, W + 60, 60)] + [(W, H), (0, H)], (70, 66, 60))
    for i in range(12): rr = np.random.default_rng(i); c.ell(rr.uniform(0, W) - 40, rr.uniform(1560, 1880), rr.uniform(0, W) + 40 if False else 0, 0, (0, 0, 0, 0)) if False else None
    if T < w(99) - 0.1: c.poly([(700, 1520), (760, 1400), (880, 1390), (950, 1520)], (30, 34, 44))   # something half-buried
    else: plastic_bag(c, 820, 1380, 1.1, T)
    r = Rig(x=360, fy=1820, s=1.2, face=1, look=(1, 0.5), mouth="open", brow=0.6, handR=(200, 40), handshapeR="open"); r.squash = 0.82; r.kneeR = 0.6; r.kneeL = -0.5; r.lean = 0.3; r.blink = 0; r.draw(c)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_r", (540, 1300)); count(o, 4, 1 - clamp(t / d))
    lbl(o, T, [(w(93), "FOUR SECONDS", "FOUR"), (w(95), "YOU SPOT SOMETHING...", "SPOT")], 72)
    return fin(o, T)
def s_bag(t, d, T):
    im = abyss(T, (540, 1100)); c = Cv(); plastic_bag(c, 540, 1150, 2.4, T); im.alpha_composite(c.out())
    o = cam(im, t, d, "dutch", (540, 1150)); o = zoom_through(o, t, d, pt_in=(830, 1130), pt_out=(540, 1150))
    lbl(o, T, [(w(99), "A PLASTIC BAG", "BAG"), (w(102), "HUMANS GOT HERE FIRST", "FIRST")], 72)
    if T > w(104): stamp(o, "1998", T - w(104), 540, 1620, YEL, 90, -6)
    return fin(o, T)
def s_back(t, d, T):
    im = beach(T); c = Cv()
    r = Rig(x=500, fy=1860, s=1.4, face=1, look=(0.6, 0.2), mouth="open", mouth_k=1.5, brow=0.5, handR=(90, 170), handL=(-50, 180), handshapeR="open", handshapeL="open")
    r.squash = 0.74 + 0.04 * math.sin(T * 8); r.kneeR = 0.9; r.kneeL = 0.8; r.footR = (90, 0); r.footL = (-70, 0); r.lean = 0.25; r.blink = 0; r.draw(c)
    for i in range(6): q = (T * 1.4 + i / 6) % 1; c.circ(720 + 160 * q, 1080 - 60 * q, 12 + 10 * q, (255, 255, 255, int(200 * (1 - q))))   # gasping puffs, beside the mouth
    splash(c, 520, 1500, clamp(t / 0.7), (190, 225, 255), 18, 1.3)
    im.alpha_composite(c.out()); o = flash(cam(im, t, d, "crash", (540, 1350), 0.5), 1 - clamp(t / 0.3))
    o = zoom_through(o, t, d, pt_in=(540, 1150))
    count(o, 5, 0.0)
    lbl(o, T, [(w(106), "FIVE SECONDS", "FIVE"), (w(108), "BACK ON THE BEACH", "BEACH")], 76)
    return fin(o, T, LUT_DAY, 0.4, 0.7)
def s_sand(t, d, T):
    im = vgrad((240, 214, 160), (220, 190, 140)); c = Cv()
    for i in range(80): rr = np.random.default_rng(i); c.circ(rr.uniform(0, W), rr.uniform(0, H), rr.uniform(3, 7), (200, 170, 120))
    for sg in (-1, 1):   # POV: looking down at your feet in the sand
        x = 540 + sg * 200; c.line([(x + sg * 140, H + 60), (x + sg * 20, 1330)], (40, 50, 80), 170)
        c.ell(x - 105, 980, x + 105, 1360, INK)   # foot from above
        toes = [(-70, 26, 0), (-30, 24, 1), (8, 22, 2), (44, 20, 3), (76, 17, 4)] if sg < 0 else [(-76, 17, 4), (-44, 20, 3), (-8, 22, 2), (30, 24, 1), (70, 26, 0)]
        for dx, r_, j in toes:
            ty = 980 + abs(dx) * 0.35 + 6 * math.sin(T * 6 + j); c.circ(x + dx, ty, r_, INK); c.ell(x + dx - r_ * 0.5, ty - r_ * 0.6, x + dx + r_ * 0.5, ty, (235, 225, 215))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_down", (540, 1100)); lbl(o, T, [(w(115), "SAND BETWEEN YOUR TOES", "SAND")], 66)
    return fin(o, T, LUT_DAY, 0.3, 0.7)
def s_run(t, d, T):
    im = beach(T); c = Cv(); x = lerp(300, 900, clamp(t / d))
    r = Rig(x=x, fy=1820, s=1.25, face=1, look=(1, 0)); run_pose(r, T, 1.2); r.blink = 0; r.draw(c)
    for i in range(8): q = (T * 2 + i / 8) % 1; c.circ(x - 120 - 200 * q, 1800 - 60 * math.sin(math.pi * q), 10, (240, 214, 160))   # sand kicked up
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_r", (540, 1400)); speedlines(o, T, 14, (255, 255, 255), 540, 1400)
    lbl(o, T, [(w(119), "NEVER SWIMMING AGAIN", "NEVER")], 72)
    o = zoom_through(o, t, d, pt_out=(250, 1180))
    return fin(o, T, LUT_DAY, 0.3, 0.7)

SH = [(0, s_hook), (w(10) - .1, s_beachpov), (w(19) - .1, s_black), (w(26) - .1, s_lookup), (w(35) - .1, s_everest), (w(49) - .1, s_pressure),
      (w(64) - .1, s_jets), (w(73) - .1, s_drift), (w(81) - .1, s_creature), (w(93) - .1, s_floor), (w(99) - .1, s_bag), (w(106) - .1, s_back),
      (w(114) - .1, s_sand), (w(119) - .1, s_run), (w(125) - .05, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/m1_{T:05.2f}.png")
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
    for i in [19, 24, 30, 44, 55, 75, 95, 102, 108, 115, 119]: place(fx, w(i), pop(), 0.24)
    for i in [49, 73, 93, 106]: place(fx, w(i), ding(1320, 1.0, 0.45), 0.55)
    for i in [51, 36, 64, 104]: place(fx, w(i), thud(), 0.55)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{JOB}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
