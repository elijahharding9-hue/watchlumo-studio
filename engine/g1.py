"""5-second-style science story: why the second draw wins (Western duel, loop). Usage: python3 g1.py still T.. | sheet | partN | mix"""
from eng import *
from shots import *
from shots import _hand
import meteor3 as M
from touch3 import thud
import iron3 as I

# owner 30 Nov: arms bugging + no crazy effects -> elbows always bend downward, no flashes/shake/speedlines/zoom-throughs
import eng as _E
_ik0 = _E.ik
def _ik_down(sx, sy, tx, ty, l1, l2, bend=1):
    a = _ik0(sx, sy, tx, ty, l1, l2, 1); b = _ik0(sx, sy, tx, ty, l1, l2, -1)
    return a if a[0][1] >= b[0][1] else b
_E.ik = _ik_down
def speedlines(o, *a, **k): return o
def flash(o, *a, **k): return o
def zoom_through(o, *a, **k): return o
def muzzle(*a, **k): return None
OUT = "/home/claude/v3/g1"; JOB = "/home/claude/g1"
WD = json.load(open(f"{JOB}/words.json"))
def w(i): return WD[i][1]
END = 45.30
vgrad = I.vgrad; blink = M.blink
SAND = (226, 186, 128); SAND_D = (196, 150, 96); WOOD = (150, 96, 58); WOOD_D = (112, 68, 40); LEATHER = (120, 70, 36)
STRANGER = ((58, 50, 46), (40, 34, 30)); TAN_HAT = (196, 150, 90); BLACK_HAT = (30, 28, 30)
WEST = grade_lut((60, 30, 20), (255, 236, 200), 1.08)
def lbl(o, T, items, size=70, y=230):
    cur = None
    for t0, tx, rd in items:
        if T >= t0 - 0.1: cur = (t0, tx, rd)
    if cur: kinetic(o, cur[1], T - (cur[0] - 0.1), y, size if len(cur[1]) < 20 else int(size * 0.8), red=tuple(cur[2]) if isinstance(cur[2], (list, tuple)) else (cur[2],))
def fin(o, T, lut=WEST, bloom=0.3, vig=0.85): return finish(o, T, lut=lut, bloom=bloom, vig=vig)
def shake(o, T, a): return o
def _old_shake(o, T, a): return o if not a else o.transform(o.size, Image.AFFINE, (1, 0, a * math.sin(T * 61), 0, 1, a * math.cos(T * 53)), resample=Image.BICUBIC)

# ---------------- props ----------------
def srect(c, x0, y0, x1, y1, col, r=0): c.rect(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1), col, r)
def head_of(r): return r.P(r.tilt * 10, 640)
def cowboy(c, r, col=TAN_HAT, off=(0, 0), spin=0.0):
    hx, hy = head_of(r); s = r.s; hx += off[0]; hy += off[1]
    ca, sa = math.cos(spin), math.sin(spin)
    P = lambda u, v: (hx + (u * ca - v * sa) * s, hy + (u * sa + v * ca) * s)
    c.poly([P(-140, -58), P(-110, -72), P(110, -72), P(140, -58), P(150, -84), P(120, -50), P(-120, -50), P(-150, -84)], shade(col, 0.85))   # brim, curled up at the ends
    c.poly([P(-64, -58), P(-58, -136), P(-20, -150), P(0, -138), P(20, -150), P(58, -136), P(64, -58)], col)   # crown with a dent
    c.poly([P(-64, -60), P(64, -60), P(62, -80), P(-62, -80)], shade(col, 0.55))   # band
def gun(c, x, y, dirx=1, s=1.0, tilt=0.0, toy=False, flag=0.0):
    """side-view revolver, barrel pointing dirx. tilt rotates (radians, + = barrel up)."""
    ca, sa = math.cos(-tilt), math.sin(-tilt)
    P = lambda u, v: (x + (u * ca - v * sa) * s * dirx, y + (u * sa * dirx + v * ca) * s if dirx > 0 else y + (u * sa * -1 + v * ca) * s)
    if dirx < 0: P = lambda u, v: (x - (u * ca - v * sa) * s, y + (u * sa + v * ca) * s)
    metal = (240, 120, 40) if toy else (150, 156, 166); dk = (200, 90, 30) if toy else (100, 104, 116)
    c.poly([P(-6, -16), P(120, -16), P(120, 4), P(-6, 4)], metal)   # barrel
    c.poly([P(-30, -24), P(30, -24), P(30, 20), P(-30, 20)], dk)   # frame
    c.circ(*P(6, -2), 24 * s, metal); c.circ(*P(6, -2), 9 * s, dk)   # cylinder
    c.poly([P(-30, 4), P(-6, 10), P(-26, 74), P(-58, 66)], (220, 220, 230) if toy else (120, 70, 40))   # grip
    if toy: srect(c, *P(112, -18), *P(126, 6), (250, 220, 60), 4)
    if flag > 0:   # a toy 'BANG!' flag pops out of the barrel
        k = back(flag / 0.3, 1.6); fx, fy = P(120 + 60 * k, -8); c.line([P(120, -8), (fx, fy)], (90, 90, 90), 6)
        c.rect(fx - 10 if dirx > 0 else fx - 170 * k, fy - 60 * k, fx + 170 * k if dirx > 0 else fx + 10, fy + 10, (255, 255, 255), 8)
        if k > 0.6: c.text(fx + (80 if dirx > 0 else -80) * k, fy - 25 * k, "BANG!", int(44 * k), RED, heavy=True)
def _muzzle_old(c, x, y, k, dirx=1, size=1.0):
    if k <= 0 or k >= 1: return
    r_ = (60 + 120 * k) * size; a = int(255 * (1 - k))
    pts = []
    for i in range(16): ang = i / 16 * 2 * math.pi; rr = r_ * (1.0 if i % 2 == 0 else 0.5); pts.append((x + dirx * r_ * 0.6 + math.cos(ang) * rr, y + math.sin(ang) * rr))
    c.poly(pts, (255, 220, 90, a)); c.circ(x + dirx * r_ * 0.6, y, r_ * 0.35, (255, 255, 230, a))
def holster(c, r):
    x, y = r.P(64, 290); s = r.s
    c.poly([(x - 26 * s, y - 20 * s), (x + 26 * s, y - 20 * s), (x + 18 * s, y + 100 * s), (x - 14 * s, y + 104 * s)], LEATHER)
    c.line([r.P(-56, 300), r.P(60, 300)], (90, 54, 28), 18 * s); srect(c, *r.P(-8, 312), *r.P(14, 290), (230, 190, 80), 4 * s)
def holstered_gun(c, r):
    x, y = r.P(64, 290); s = r.s; f = r.face
    c.poly([(x - 10 * f * s, y - 16 * s), (x + 14 * f * s, y - 20 * s), (x + 30 * f * s, y - 74 * s), (x + 2 * f * s, y - 80 * s)], (120, 70, 40))
def held(c, r, tilt=0.0, toy=False, flag=0.0, s_=None):
    hx, hy = r.hand_pos; gun(c, hx + r.face * 6 * r.s, hy - 4 * r.s, r.face, s_ or r.s * 0.95, tilt, toy, flag)
    return hx + r.face * 125 * r.s, hy - 10 * r.s
def tumbleweed(c, x, y, r_, T, seed=1):
    rr = np.random.default_rng(seed); rot = T * 4
    for i in range(18):
        a0 = rr.uniform(0, 2 * math.pi) + rot; pts = [(x + math.cos(a0 + j * 0.5) * r_ * rr.uniform(0.4, 1.0), y + math.sin(a0 + j * 0.5) * r_ * rr.uniform(0.4, 1.0)) for j in range(5)]
        c.line(pts, (170, 130, 80) if i % 2 else (140, 100, 60), max(3, r_ * 0.05))
def dust(c, T, n=18, seed=2, y0=1300, y1=1900, col=(240, 210, 160)):
    rr = np.random.default_rng(seed)
    for i in range(n):
        x = (rr.uniform(0, W) + T * rr.uniform(60, 160)) % (W + 100) - 50; y = rr.uniform(y0, y1) + 10 * math.sin(T * 2 + i)
        c.circ(x, y, rr.uniform(4, 12), col + (int(rr.uniform(80, 170)),))
def west_set(T, horizon=1350, sun=(820, 330)):
    im = vgrad((255, 196, 120), (250, 232, 196)); glow(im, sun[0], sun[1], 360, (255, 240, 190), 170)
    c = Cv(); c.circ(*sun, 90, (255, 244, 200))
    c.poly([(-50, horizon), (120, horizon - 220), (330, horizon - 230), (400, horizon)], (214, 128, 80)); c.poly([(640, horizon), (760, horizon - 160), (980, horizon - 170), (1130, horizon)], (200, 116, 74))   # mesas
    c.rect(0, horizon, W, H, SAND)
    for i in range(7): y = horizon + 40 + i * i * 14; c.line([(0, y), (W, y + 6)], SAND_D, 4 + i)
    def front(x0, x1, top, name, col):
        c.rect(x0, top, x1, horizon + 40, col); c.rect(x0 - 10, top - 20, x1 + 10, top + 30, shade(col, 0.8), 6)
        for x in range(int(x0), int(x1), 34): c.line([(x, top + 30), (x, horizon + 40)], shade(col, 0.88), 3)
        c.rect(x0 + 30, top + 60, x1 - 30, top + 150, (250, 236, 200), 8); c.text((x0 + x1) / 2, top + 105, name, 44, (120, 40, 30), heavy=True)
        for xx in (x0 + 40, x1 - 130): c.rect(xx, top + 210, xx + 90, top + 330, (60, 46, 40), 6)
        c.rect(x0 - 10, horizon - 170, x1 + 10, horizon - 150, shade(col, 0.7))   # porch roof
        for xx in (x0, x1 - 14): c.rect(xx, horizon - 150, xx + 14, horizon + 40, shade(col, 0.7))
    front(-40, 300, horizon - 560, "SALOON", WOOD); front(780, 1120, horizon - 520, "BANK", (170, 120, 80))
    im.alpha_composite(c.out()); return im
def you(x, fy, s, face=1, **kw):
    r = Rig(x=x, fy=fy, s=s, face=face, look=(face, 0)); r.__dict__.update(kw); return r
def stranger(x, fy, s, face=-1, **kw):
    r = Rig(x=x, fy=fy, s=s, face=face, col=STRANGER, outfit="coat", look=(face, 0), mouth="flat", brow=-0.7); r.__dict__.update(kw); return r
def closeup_hat(T, hatcol, x=540, y=1150, s=5.0, **kw):
    c = Cv(); r = Rig(x=x, fy=y + 640 * s, s=s, face=kw.pop("face", 1)); r.look = (0.3, 0); r.mouth = "open"; r.__dict__.update(kw)
    r.handR = (40, 236); r.handL = (-40, 236); r.blink = kw.get("blink", blink(T, 0.4)); r.draw(c); cowboy(c, r, hatcol); return c.out()

# ---------------- hook / loop ----------------
LOOPL = END - (w(138) - 0.05)
def hook_scene(Tm, label_t):
    im = west_set(Tm, horizon=1700, sun=(860, 520)); c = Cv(); dust(c, Tm, 16, 2, 1600, 1900)
    st = stranger(840, 1900, 1.45, face=-1, handR=(120, 0), handshapeR="fist", look=(-1, 0)); st.lean = -0.08; st.blink = 0; st.draw(c); holster(c, st); held(c, st, 0.0); cowboy(c, st, BLACK_HAT)
    r = you(250, 2050, 1.25, face=1, handR=(150, 110), mouth="open", mouth_k=1.4, brow=1.0, look=(1, -0.2)); r.lean = -0.12; r.blink = 0; r.draw(c); holster(c, r)
    hx, hy = r.hand_pos; gun(c, hx + 6, hy, 1, 1.2, -0.3)
    q = (Tm * 1.3) % 1; cowboy(c, r, TAN_HAT, off=(160 + 200 * q, -300 - 120 * q), spin=-0.6 - 2.5 * q)   # your hat flying off
    im.alpha_composite(c.out())
    o = cam(im, Tm % 2.4, 2.4, "push", (560, 1250), 0.15); speedlines(o, Tm, 26, (255, 250, 230), 520, 1180); o = shake(o, Tm, 4)
    kinetic(o, "THE FASTEST IN THE WEST", label_t, 230, 52, red=("FASTEST",)); kinetic(o, "NEVER DRAWS FIRST", label_t - 0.15, 360, 80, red=("FIRST",))
    return fin(o, Tm)
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - (w(138) - 0.05))

# ---------------- shots ----------------
def s_noon(t, d, T):   # low angle: tumbleweed rolling past, the sun straight overhead, a clock at twelve
    im = west_set(T, horizon=1620, sun=(540, 300)); c = Cv()
    c.rect(700, 520, 1000, 1640, WOOD_D); c.circ(850, 700, 120, (250, 240, 214)); c.circ(850, 700, 120 - 12, (250, 240, 214))
    for i in range(12): a = i / 12 * 2 * math.pi; c.circ(850 + math.sin(a) * 96, 700 - math.cos(a) * 96, 7, INK)
    c.line([(850, 700), (850, 610)], INK, 12); c.line([(850, 700), (850, 620)], INK, 7); c.circ(850, 700, 12, RED)
    tumbleweed(c, lerp(-200, 900, t / d), 1600 - abs(math.sin(T * 5)) * 120, 190, T)
    dust(c, T, 24, 4, 1400, 1900); im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_down", (540, 1000)); lbl(o, T, [(w(9), "HIGH NOON", "NOON")], 86)
    return fin(o, T, WEST, 0.45)
def s_street(t, d, T):   # wide, over your shoulder: the stranger at the far end of the street
    im = west_set(T); c = Cv()
    st = stranger(560, 1440, 0.42, face=-1, handR=(40, 210)); st.draw(c); cowboy(c, st, BLACK_HAT)
    dust(c, T, 20, 6, 1350, 1900)
    r = you(400, 2150, 1.55, face=1, handR=(60, 180), handshapeR="open", look=(1, -0.2), mouth="flat"); r.bob = 4 * math.sin(T * 2); r.draw(c); holster(c, r); holstered_gun(c, r); cowboy(c, r)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_l", (540, 1150)); lbl(o, T, [(w(15), "A DUSTY STREET", "DUSTY")], 78)
    return fin(o, T)
def s_hand(t, d, T):   # POV, looking down: your hand over your gun, the stranger waiting up the street
    im = vgrad((255, 200, 130), (250, 226, 180)); c = Cv()
    c.rect(0, 520, W, H, SAND); c.line([(0, 520), (W, 520)], SAND_D, 6)
    c.rect(-20, 330, 160, 540, WOOD); c.rect(920, 340, 1100, 540, (170, 120, 80))
    st = stranger(300, 540, 0.24, face=1, handR=(40, 205)); st.draw(c); cowboy(c, st, BLACK_HAT)
    for i in range(12): c.circ((i * 173) % W, 700 + (i * 311) % 1100, 10 + i % 3 * 6, SAND_D)
    for sx in (-1, 1):   # your legs going down to your boots
        c.poly([(540 + sx * 40, 760), (540 + sx * 300, 760), (540 + sx * 230, 1700), (540 + sx * 90, 1700)], (60, 80, 130))
        c.ell(540 + sx * 160 - 120, 1660, 540 + sx * 160 + 120, 1820, (110, 66, 36))
    c.rect(150, 560, 930, 820, HOODIE[0], 60); c.rect(150, 740, 930, 820, HOODIE[1], 30)   # hoodie hem
    c.rect(170, 810, 910, 880, (90, 54, 28), 10); c.rect(500, 800, 580, 890, (230, 190, 80), 10)   # belt
    c.poly([(700, 860), (880, 860), (860, 1300), (720, 1310)], LEATHER); c.poly([(740, 880), (800, 640), (860, 660), (830, 880)], (120, 70, 40))   # holster + grip
    tw = 10 * math.sin(T * 14)
    c.line([(W + 120, 400), (900, 470)], HOODIE[0], 170); c.line([(900, 470), (860, 500)], HOODIE[1], 176)
    _hand(c, 830, 540 + tw * 0.3, math.pi * 0.62, 1.3, 1, grip=False)   # fingers twitching over the grip
    for i in range(3): yy = 450 + i * 50; c.line([(690 - i * 20, yy + tw), (650 - i * 20, yy + 20 + tw)], (255, 255, 255, 200), 6)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (700, 800), 0.9); lbl(o, T, [(w(17), "HAND OVER YOUR GUN", "GUN")], 72)
    return fin(o, T)
def s_stranger(t, d, T):   # medium on the stranger: dead still, only his coat and the dust move
    im = west_set(T, horizon=1450); c = Cv()
    tumbleweed(c, lerp(1250, -250, t / d), 1700 - abs(math.sin(T * 5)) * 60, 110, T, 3)
    st = stranger(540, 1880, 1.3, face=-1, handR=(40, 205), handshapeR="open", look=(-0.2, 0)); st.blink = 0
    st.draw(c); holster(c, st); holstered_gun(c, st); cowboy(c, st, BLACK_HAT)
    for i in range(3): yy = 1200 + i * 60; c.line([(380, yy), (330 - 30 * math.sin(T * 6 + i), yy + 40)], STRANGER[1], 22)   # coat tail flapping
    dust(c, T, 26, 8, 1400, 1900); im.alpha_composite(c.out())
    o = cam(im, t, d, "dutch", (540, 1150), 0.6); lbl(o, T, [(w(27), "HE DOESN'T MOVE", "MOVE")], 78)
    return fin(o, T)
def s_wait(t, d, T):   # close-up: his eyes, under the hat brim
    im = vgrad((250, 200, 140), (230, 160, 100)); im.alpha_composite(closeup_hat(T, BLACK_HAT, y=1380, s=4.2, face=-1, col=STRANGER, outfit="coat", look=(-0.6, 0), mouth="flat", brow=-0.9, blink=0))
    o = cam(im, t, d, "push", (520, 1150)); o = zoom_through(o, t, d, pt_out=(470, 1330)); o = fg_layer(o, lambda c: tumbleweed(c, 120, 1750, 260, T, 9), 14)
    lbl(o, T, [(w(29), "HE JUST WAITS", "WAITS")], 80)
    return fin(o, T)
def s_draw(t, d, T):   # ACTION: you draw first, faster than ever
    im = west_set(T, horizon=1450); c = Cv(); k = ease(clamp((T - w(34)) / 0.25))
    r = you(400, 1900, 1.35, face=1, handR=(lerp(60, 200, k), lerp(185, 10, k)), mouth="open", mouth_k=1.3, brow=0.8, look=(1, 0)); r.lean = 0.15 * k; r.blink = 0; r.draw(c); holster(c, r)
    if k > 0.05: held(c, r, lerp(-1.2, 0, k))
    else: holstered_gun(c, r)
    cowboy(c, r); debris(c, T, 400, 1880, n=10, seed=4, spread=400, cols=(SAND_D, (240, 210, 160)))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "crash", (560, 1250), 0.5); o = zoom_through(o, t, d, pt_in=(560, 1100))
    if T > w(36) - 0.1: speedlines(o, T, 30, (255, 250, 230), 500, 1300)
    o = shake(o, T, 8 * k * (1 - clamp((T - w(36)) / 1.0)))
    lbl(o, T, [(w(33), "YOU DRAW FIRST", "FIRST"), (w(36), "FASTER THAN EVER", "FASTER")], 80)
    return fin(o, T)
def s_his(t, d, T):   # reverse angle: his hand moves anyway and beats yours
    im = west_set(T, horizon=1400, sun=(260, 330)); c = Cv()
    kY = ease(clamp((T - w(41)) / 1.8)); kH = ease(clamp((T - w(43)) / 0.3))
    r = you(150, 1500, 0.6, face=1, handR=(lerp(60, 160, kY), lerp(185, 90, kY)), mouth="open", look=(1, 0)); r.blink = 0; r.draw(c); holster(c, r); held(c, r, lerp(-1.0, -0.4, kY)); cowboy(c, r)
    st = stranger(700, 2050, 1.5, face=-1, handR=(lerp(40, 120, kH), lerp(205, 0, kH)), look=(-1, 0)); st.lean = -0.1 * kH; st.blink = 0; st.draw(c); holster(c, st)
    if kH > 0.05: held(c, st, lerp(-1.2, 0, kH))
    else: holstered_gun(c, st)
    cowboy(c, st, BLACK_HAT); dust(c, T, 16, 5, 1300, 1900)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_l", (540, 1150))
    if kH > 0.05: speedlines(o, T, 26, (255, 250, 230), 700, 1150)
    lbl(o, T, [(w(41), "BUT HIS HAND MOVES", "MOVES"), (w(46), "AND SOMEHOW...", "SOMEHOW...")], 76)
    return fin(o, T)
def s_shock(t, d, T):   # close-up: you, stunned, as your hat flies off
    im = west_set(T); im = im.filter(ImageFilter.GaussianBlur(8)); c = Cv()
    r = Rig(x=540, fy=1200 + 640 * 4.4, s=4.4, face=1, look=(0.3, -0.4), mouth="open", mouth_k=1.6, brow=1.0); r.handR = (40, 236); r.handL = (-40, 236); r.blink = 0; r.draw(c)
    q = clamp((T - w(48)) / 0.9); cowboy(c, r, TAN_HAT, off=(560 + 260 * q, -560 - 160 * q), spin=-0.5 - 1.6 * q)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (540, 1150), 1.0); o = shake(o, T, 10 * (1 - q))
    lbl(o, T, [(w(48), "THAN YOURS?!", "YOURS?!")], 84)
    return fin(o, T)
def office_set(T, tally=0):
    im = vgrad((216, 200, 170), (190, 172, 140)); c = Cv()
    c.rect(0, 1500, W, H, (150, 100, 64))
    for x in range(0, W, 120): c.line([(x, 1500), (x - 60, H)], (130, 86, 54), 4)
    c.rect(90, 380, 990, 980, (110, 80, 50), 14); c.rect(120, 410, 960, 950, (46, 74, 64), 8)   # chalkboard
    ch = (235, 240, 230, 220)
    c.circ(330, 660, 26, ch)
    for a in (0, 1.05, 2.1): c.arc([330 - 140, 660 - 60, 330 + 140, 660 + 60], 0, 360, ch, 5) if a == 0 else None
    c.ell(190, 610, 470, 710, (0, 0, 0, 0)); c.arc([190, 600, 470, 720], 0, 360, ch, 5); c.arc([270, 520, 390, 800], 0, 360, ch, 5)
    c.text(700, 560, "E = hf", 64, ch); c.text(700, 680, "h / 2π", 56, ch)
    if tally:
        c.text(330, 860, "BOHR", 46, ch, heavy=True)
        for i in range(tally): c.line([(470 + i * 40, 830), (470 + i * 40, 890)], ch, 8)
        if tally >= 5: c.line([(455, 880), (650, 836)], ch, 8)
    im.alpha_composite(c.out()); return im
def bohr(x, fy, s, face=-1, **kw):
    r = Rig(x=x, fy=fy, s=s, face=face, outfit="suit", col=((70, 72, 80), (52, 54, 60)), look=(face, 0), mouth="smile"); r.__dict__.update(kw); return r
def friend(x, fy, s, face=1, **kw):
    r = Rig(x=x, fy=fy, s=s, face=face, outfit="suit", col=((110, 80, 60), (84, 60, 44)), look=(face, 0), mouth="smile", hair="puff"); r.__dict__.update(kw); return r
def s_bohr(t, d, T):   # a famous physicist, at his chalkboard
    im = office_set(T); c = Cv()
    r = bohr(700, 2000, 1.55, face=-1, handR=(150, 330 + 20 * math.sin(T * 5)), handshapeR="point", look=(-1, -0.5), mouth="smirk"); r.blink = blink(T); r.draw(c)
    c.rect(r.hand_pos[0] - 34, r.hand_pos[1] - 8, r.hand_pos[0] - 4, r.hand_pos[1] + 8, (250, 250, 250), 4)   # chalk
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (640, 1050), 0.9)
    lbl(o, T, [(w(52), "A FAMOUS PHYSICIST", "PHYSICIST"), (w(56), "NIELS BOHR", "BOHR")], 76)
    return fin(o, T, WEST, 0.3, 0.7)
def s_toys(t, d, T):   # two scientists, toy pistols, cowboy hats
    im = office_set(T); c = Cv()
    f_ = friend(240, 1840, 1.15, face=1, handR=(40, 205), handshapeR="open", look=(1, 0)); f_.blink = blink(T, 1); f_.draw(c); holster(c, f_); holstered_gun(c, f_); cowboy(c, f_, (200, 170, 120))
    b = bohr(840, 1840, 1.15, face=-1, handR=(60, 120)); b.blink = blink(T); b.draw(c); hx, hy = held(c, b, 0.4, toy=True); cowboy(c, b, (90, 70, 60))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_down", (540, 1100))
    lbl(o, T, [(w(60), "TOY PISTOLS", "TOY")], 84)
    return fin(o, T, WEST, 0.3, 0.7)
def s_second(t, d, T):   # ACTION: his friend draws first, Bohr goes second and still wins; tally grows
    n = 1 + int(clamp((T - w(66)) / (w(71) - w(66))) * 4) if T > w(66) else 0
    im = office_set(T, tally=n); c = Cv()
    kF = ease(clamp((T - w(63)) / 0.35)); kB = ease(clamp((T - w(64)) / 0.18)); win = T > w(69) - 0.1
    f_ = friend(240, 1840, 1.15, face=1, handR=(lerp(40, 95, kF), lerp(205, 10, kF)), look=(1, 0), mouth="frown" if win else "open"); f_.blink = 0
    if win: f_.handL = (-120, -60); f_.handshapeL = "open"
    f_.draw(c); holster(c, f_); held(c, f_, 0, toy=True); cowboy(c, f_, (200, 170, 120))
    b = bohr(840, 1840, 1.15, face=-1, handR=(lerp(40, 95, kB), lerp(205, 10, kB)), mouth="grin" if win else "flat", look=(-1, 0)); b.blink = 0
    if win: jump_pose(b, T, w(69) - 0.1, 120); b.handR = (95, 10); b.handL = (-120, -170); b.handshapeL = "open"
    b.draw(c); holster(c, b); held(c, b, 0, toy=True, flag=T - (w(64) + 0.18)); cowboy(c, b, (90, 70, 60))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (620, 1150), 0.6); o = shake(o, T, 6 * (1 - clamp((T - w(64) - 0.2) / 0.4)) if T > w(64) else 0)
    lbl(o, T, [(w(63), "HE ALWAYS WENT SECOND", "SECOND"), (w(69), "WON EVERY TIME", "EVERY")], 74)
    return fin(o, T, WEST, 0.3, 0.7)
def lab_set(T):
    im = vgrad((214, 226, 236), (180, 196, 212)); c = Cv(); c.rect(0, 1420, W, H, (150, 160, 176))
    c.rect(300, 330, 780, 650, (40, 46, 60), 16); c.rect(320, 350, 760, 630, (30, 120, 170), 8)
    for i in range(4): c.rect(350, 520 - i * 40, 350 + 80 + i * 60, 540 - i * 40, (120, 220, 255), 6)
    for x in (60, 900): c.rect(x, 460, x + 120, 1420, (200, 208, 220), 10)
    im.alpha_composite(c.out()); return im
def s_lab(t, d, T):   # lab: two players at buttons, two scientists watching
    im = lab_set(T); c = Cv()
    for i, x in enumerate((170, 910)):
        r = Rig(x=x, fy=1500, s=0.8, face=1 if i == 0 else -1, outfit="labcoat", col=((236, 238, 244), (210, 214, 224)), look=(1 if i == 0 else -1, 0.3), mouth="smile", glasses=True, handR=(60, 110), handshapeR="grip"); r.blink = blink(T, i); r.draw(c)
        hx, hy = r.hand_pos; c.rect(hx - 40, hy - 70, hx + 40, hy + 40, (120, 90, 60), 6); c.rect(hx - 30, hy - 60, hx + 30, hy + 30, (250, 250, 250), 4)
    c.rect(300, 1350, 780, 1420, (120, 90, 70), 8); c.rect(320, 1420, 350, 1700, (90, 70, 56)); c.rect(730, 1420, 760, 1700, (90, 70, 56))
    pr = [Rig(x=300, fy=1800, s=0.95, face=1, look=(1, 0), mouth="flat", handR=(130, 200), brow=0.6), Rig(x=780, fy=1800, s=0.95, face=-1, col=((210, 80, 60), (170, 60, 46)), look=(-1, 0), mouth="flat", handR=(130, 200), brow=0.6)]
    press = [T > w(77) and int((T - w(77)) * 3) % 2 == 0, T > w(78) and int((T - w(78)) * 3) % 2 == 0]
    for j, (r, p) in enumerate(zip(pr, press)):
        if p: r.handR = (140, 170)
        r.blink = blink(T, j + 2); r.draw(c)
        bx = 440 if j == 0 else 640; c.rect(bx - 50, 1320, bx + 50, 1352, (60, 60, 70), 8); c.ell(bx - 36, 1290 + (10 if p else 0), bx + 36, 1336, RED)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pull", (540, 900)); o = zoom_through(o, t, d, pt_out=(540, 490))
    lbl(o, T, [(w(74), "SCIENTISTS", "SCIENTISTS"), (w(77), "LAB GUNFIGHTS", "GUNFIGHTS")], 80)
    return fin(o, T, LUT_DAY, 0.3, 0.7)
def s_react(t, d, T):   # inside the screen: the reactor's move is quicker
    im = vgrad((20, 60, 100), (10, 30, 60)); c = Cv()
    for x in range(0, W, 90): c.line([(x, 0), (x, H)], (40, 90, 130), 2)
    k1 = ease(clamp((T - w(80) - 0.2) / 1.6)); k2 = ease(clamp((T - w(80) - 0.2) / 1.45))
    c.text(540, 640, "TIME TO MOVE", 54, (180, 230, 255), heavy=True)
    for i, (k, nm, col) in enumerate(((k1, "WENT FIRST", (160, 170, 190)), (k2, "REACTED", (120, 220, 255)))):
        y = 820 + i * 260; c.text(170, y - 60, nm, 50, WHITE, anchor="lm", heavy=True); c.rect(170, y, 170 + 640 * k * (0.9 if i else 1.0), y + 110, col, 20); hx_ = 170 + 640 * k * (0.9 if i else 1.0) + 70; c.circ(hx_, y + 55, 52, INK); c.circ(hx_ + 14, y + 44, 12, WHITE); c.circ(hx_ + 40, y + 44, 12, WHITE)
    if T > w(86):
        q = back(clamp((T - w(86)) / 0.35), 1.6); c.rect(540 - 260 * q, 1420 - 80 * q, 540 + 260 * q, 1420 + 80 * q, RED, 40); c.text(540, 1420, "21 ms FASTER", int(64 * q) + 1, WHITE, heavy=True)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_up", (540, 1000)); o = zoom_through(o, t, d, pt_in=(540, 960))
    lbl(o, T, [(w(83), "THE ONE WHO WAITED WON", "WAITED")], 68)
    return fin(o, T, LUT_DAY, 0.4, 0.6)
def bubble(c, x, y, w_, h_, txt, k, size=54):
    if k <= 0: return
    q = back(clamp(k / 0.3), 1.6); c.ell(x - w_ / 2 * q, y - h_ / 2 * q, x + w_ / 2 * q, y + h_ / 2 * q, (255, 255, 255)); c.text(x, y, txt, max(4, int(size * q)), INK, heavy=True)
def s_decide(t, d, T):   # deciding is slow: you stuck in your own head
    im = west_set(T); im = im.filter(ImageFilter.GaussianBlur(5)); c = Cv()
    r = you(560, 1950, 1.45, face=1, handR=(60, 190), handL=(-30, -60), handshapeL="open", look=(0.3, -1), mouth="flat", brow=0.7); r.tilt = 0.3 * math.sin(T * 3); r.blink = 0; r.draw(c); holster(c, r); holstered_gun(c, r); cowboy(c, r)
    for i, (x, y, tx) in enumerate(((290, 820, "NOW?"), (790, 720, "WAIT..."), (540, 560, "OK... NOW?"))): bubble(c, x, y, 330 if i < 2 else 420, 150, tx, T - (w(88) - 0.1 + i * 0.35))
    c.rect(240, 1780, 840, 1840, (255, 255, 255, 200), 30); c.rect(250, 1790, 250 + 580 * min(0.35, t / d * 0.35), 1830, RED, 22)   # a slow loading bar
    im.alpha_composite(c.out())
    o = cam(im, t, d, "dutch", (540, 1000), 0.6); lbl(o, T, [(w(88), "DECIDING IS SLOW", "SLOW")], 78, y=230)
    return fin(o, T)
def s_reflex(t, d, T):   # reacting skips the thinking: a shortcut from eye to hand
    im = vgrad((26, 36, 78), (10, 14, 36)); c = Cv()
    c.circ(540, 620, 120, (255, 255, 255)); c.circ(560, 620, 50, (40, 110, 220)); c.circ(570, 620, 24, INK)   # eye
    c.rect(330, 860, 750, 1120, (60, 70, 110), 40); c.text(540, 990, "THINKING", 60, (170, 180, 210), heavy=True)
    k = ease(clamp((T - w(91)) / 0.5))
    if k > 0.6: c.line([(330, 1120), (750, 860)], RED, 18); c.line([(330, 860), (750, 1120)], RED, 18)
    _hand(c, 540, 1560, -math.pi / 2, 1.8, 1, grip=True); c.rect(470, 1600, 610, 1800, HOODIE[0], 30)
    pts = [(lerp(400, 400, q), lerp(740, 1460, q)) for q in np.linspace(0, 1, 20)]; pts = [(x - 260 * math.sin(math.pi * i / 19), y) for i, (x, y) in enumerate(pts)]
    n = max(2, int(20 * k)); c.line(pts[:n], (255, 220, 80), 22)
    if k > 0.95: bolt(c, 260, 900, 1400, 3, 10)
    im.alpha_composite(c.out()); o = cam(im, t, d, "push", (420, 1000))
    o = flash(o, 0.5 * max(0, 1 - abs(T - w(92)) / 0.15), (255, 240, 180))
    lbl(o, T, [(w(91), "SKIPS THE THINKING", "SKIPS")], 76)
    return fin(o, T, LUT_DAY, 0.5, 0.6)
def phone(c, x, y, ang=0.0, s=1.0):
    ca, sa = math.cos(ang), math.sin(ang); P = lambda u, v: (x + (u * ca - v * sa) * s, y + (u * sa + v * ca) * s)
    c.poly([P(-70, -140), P(70, -140), P(70, 140), P(-70, 140)], (30, 30, 40)); c.poly([P(-58, -124), P(58, -124), P(58, 124), P(-58, 124)], (90, 150, 230))
def s_phone(t, d, T):   # POV: a phone slides off the table and your hands snap out and catch it
    im = vgrad((236, 226, 210), (210, 196, 176)); c = Cv()
    c.rect(0, 1040, W, H, (180, 130, 90)); c.rect(0, 1040, W, 1080, (150, 104, 70))   # table top
    c.rect(700, 420, 960, 760, (250, 240, 220), 12); c.rect(720, 440, 940, 740, (150, 200, 230), 8)   # a window behind
    tc = w(100) - 0.1; q = clamp((T - (w(95) - 0.1)) / (tc - w(95) + 0.1))
    if T < tc:
        px, py = lerp(640, 700, q), lerp(1000, 1500, q * q); phone(c, px, py, 2.4 * q, 1.1)
        for i in range(3): c.line([(px - 80 + i * 80, py - 220), (px - 80 + i * 80, py - 320)], (255, 255, 255, 180), 8)
        pov_hands(c, T, spread=1.3, lift=-260)
    else:
        kk = eout(clamp((T - tc) / 0.15)); pov_hands(c, T, spread=lerp(1.3, 0.9, kk), lift=lerp(-260, 40, kk), grip=True, hold=lambda c, x, y: phone(c, x - 100, y + 90, 0.3, 0.9))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "crash", (640, 1250), 0.4); o = flash(o, 0.4 * max(0, 1 - abs(T - tc) / 0.1))
    lbl(o, T, [(w(96), "FALLING PHONE?", "PHONE?"), (w(107), "THAT'S IT", "THAT'S")], 70)
    return fin(o, T, LUT_DAY, 0.3, 0.7)
def s_catch(t, d, T):   # the catch: over the stranger's shoulder, a stopwatch while he spots your move
    im = west_set(T); c = Cv()
    r = you(520, 1520, 0.8, face=1, handR=(230, 20), look=(1, 0), mouth="open"); r.draw(c); holster(c, r); held(c, r, 0); cowboy(c, r)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_down", (560, 1150), 0.8)
    def fg(c):
        st = stranger(1050, 2400, 1.9, face=-1, noface=True); st.draw(c); cowboy(c, st, BLACK_HAT)
    o = fg_layer(o, fg, 6)
    q = clamp((T - w(111)) / (w(121) - w(111))); dd = ImageDraw.Draw(o)
    dd.ellipse([90, 1440, 450, 1800], fill=(250, 250, 250, 255), outline=INK, width=14); dd.rectangle([250, 1400, 290, 1450], fill=INK)
    a = -math.pi / 2 + q * 2 * math.pi * 0.98; dd.line([(270, 1620), (270 + math.cos(a) * 140, 1620 + math.sin(a) * 140)], fill=RED, width=12)
    dd.text((270, 1700), f"{0.2 * q:.2f} s", font=F(52, True), fill=INK, anchor="mm")
    o = zoom_through(o, t, d, pt_out=(560, 1000))
    lbl(o, T, [(w(109), "THE CATCH?", "CATCH?"), (w(118), "1/5 OF A SECOND", "1/5")], 78)
    return fin(o, T)
def s_lose(t, d, T):   # ACTION: in a real duel, you'd fire first. His hat flies, he lands on his backside
    im = west_set(T, horizon=1450); c = Cv(); tb = w(124); q = clamp((T - tb) / 0.9)
    r = you(220, 1900, 1.1, face=1, handR=(110, 10), mouth="grin" if q > 0.5 else "open", look=(1, 0)); r.blink = 0; r.draw(c); holster(c, r); mx, my = held(c, r, 0.1 * q); cowboy(c, r)
    muzzle(c, mx, my, clamp((T - tb) / 0.3), 1, 1.0)
    st = stranger(830, 1880, 1.05, face=-1, handR=(60, 200)); st.blink = 0
    if q > 0.2: fall_pose(st, T); st.tilt = -0.35; st.bob = -20 * clamp((q - 0.2) / 0.3); st.squash = lerp(1, 0.8, clamp((q - 0.2) / 0.3))
    st.draw(c); holster(c, st); holstered_gun(c, st)
    cowboy(c, st, BLACK_HAT, off=(220 * q, -420 * q + 300 * q * q), spin=3.5 * q)
    if q > 0.25: splash(c, 830, 1880, clamp((q - 0.25) / 0.6), (236, 210, 160), 14, 0.8)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_up", (520, 1300)); o = zoom_through(o, t, d, pt_in=(300, 1250))
    o = flash(o, 0.6 * max(0, 1 - abs(T - tb) / 0.12), (255, 240, 200)); o = shake(o, T, 10 * max(0, 1 - abs(T - tb) / 0.4))
    lbl(o, T, [(w(125), "IN A REAL DUEL...", "REAL"), (w(128), "HE'D PROBABLY LOSE", "LOSE")], 76)
    return fin(o, T)
def s_won(t, d, T):   # but in Bohr's game, waiting won
    im = office_set(T, tally=5); c = Cv()
    b = bohr(560, 1880, 1.4, face=1, handR=(110, -150), look=(0.4, -0.2), mouth="grin", brow=-0.3); b.blink = blink(T)
    b.handL = (-170, -60); b.handshapeL = "open"; b.bob = 30 * abs(math.sin(T * 6)); b.draw(c); held(c, b, 1.45, toy=True, flag=1.0); cowboy(c, b, (90, 70, 60))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pull", (560, 1150)); lbl(o, T, [(w(136), "WAITING WON", "WON")], 86)
    return fin(o, T, WEST, 0.3, 0.7)

SH = [(0, s_hook), (w(9) - .1, s_noon), (w(11) - .1, s_street), (w(17) - .1, s_hand), (w(22) - .1, s_stranger), (w(29) - .1, s_wait),
      (w(32) - .1, s_draw), (w(41) - .1, s_his), (w(48) - .1, s_shock), (w(52) - .1, s_bohr), (w(58) - .1, s_toys), (w(63) - .1, s_second),
      (w(72) - .1, s_lab), (w(80) - .1, s_react), (w(88) - .1, s_decide), (w(91) - .1, s_reflex), (w(95) - .1, s_phone), (w(109) - .1, s_catch),
      (w(122) - .1, s_lose), (w(132) - .1, s_won), (w(138) - .05, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/g1_{T:05.2f}.png")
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
    for i in [9, 15, 27, 29, 33, 41, 48, 56, 60, 77, 88, 91, 109, 118, 128, 136]: place(fx, w(i), pop(), 0.22)
    for i in [69, 86, 100]: place(fx, w(i), ding(1320, 1.0, 0.45), 0.5)
    for i in [34, 43, 124]: place(fx, w(i), thud(), 0.6)
    place(fx, w(64) + 0.18, pop(), 0.6)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{JOB}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
