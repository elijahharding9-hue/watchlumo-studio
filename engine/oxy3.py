"""5 Seconds: What if oxygen vanished for 5 seconds (loop). Usage: python3 oxy3.py still T.. | sheet | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import thud
import iron3 as I
import spin3 as S
import grav3 as G
from shots import *
SLOT = "2026-12-01-1230"
WK = f"/home/claude/{SLOT}"
OUT = "/home/claude/v3/oxy3"
WD = json.load(open(f"{WK}/words.json"))
def w(i): return WD[i][1]
END = WD[-1][2] + 0.03
blink = M.blink
def whip(im, k, direction=1):
    """wrap-around whip pan (no black edge)"""
    if k <= 0: return im
    dx = int(direction * W * 0.45 * ease(k)); out = ImageChops.offset(im, -dx, 0)
    return out.filter(ImageFilter.BoxBlur(int(2 + 30 * clamp(k))))
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0
LOOP0 = w(117) - 0.05; LOOPL = END - LOOP0
OXR = (232, 68, 58)
CONC = ((176, 172, 166), (150, 146, 140), (196, 190, 182), (160, 158, 156))

def sec_n(T):
    for n, i in ((5, 97), (4, 81), (3, 66), (2, 46), (1, 13)):
        if T >= w(i) - 0.1: return n
    return 0
def sec_k(T):
    b = [w(13), w(46), w(66), w(81), w(97), END]; n = sec_n(T)
    if n == 0: return 1.0
    return clamp((T - b[n - 1]) / (b[n] - b[n - 1]))
def cd(o, T): S.countdown(o, sec_n(T), sec_k(T))

# ---------------- crumbling city ----------------
BLD = [(-60, 300, 1050, 0), (230, 240, 760, 1), (450, 280, 1180, 2), (720, 220, 860, 3), (930, 220, 980, 0)]
def jag_top(x, wd, top, seed):
    rr = np.random.default_rng(seed); pts = [(x, top + rr.uniform(40, 140))]
    n = 7
    for k in range(1, n): pts.append((x + wd * k / n, top + rr.uniform(0, 180)))
    pts.append((x + wd, top + rr.uniform(40, 160))); return pts
def build_ruins():
    im = I.vgrad((196, 186, 170), (226, 214, 196)); c = Cv()
    for i, (x, wd, ht, ci) in enumerate(BLD):
        top = 1500 - ht; col = CONC[ci]
        pts = jag_top(x, wd, top, i + 3); c.poly(pts + [(x + wd, 1500), (x, 1500)], col)
        for wy in range(int(top + 200), 1440, 110):
            for wx in range(int(x + 30), int(x + wd - 40), 80): c.rect(wx, wy, wx + 44, wy + 60, (70, 76, 90))
        rr = np.random.default_rng(i + 11)
        for k in range(3):
            cx0 = rr.uniform(x + 30, x + wd - 30); cy0 = top + rr.uniform(160, 300); pts2 = [(cx0, cy0)]
            for j in range(6): pts2.append((pts2[-1][0] + rr.uniform(-40, 40), pts2[-1][1] + rr.uniform(50, 110)))
            c.line(pts2, (60, 56, 52), 8)
    c.rect(0, 1500, W, 1600, (190, 186, 180)); c.rect(0, 1600, W, H, (80, 80, 86))
    for x in range(0, W, 220): c.rect(x + 40, 1760, x + 160, 1780, (230, 230, 230))
    for x, y, r in ((120, 1560, 70), (420, 1590, 90), (760, 1570, 80), (980, 1600, 60)): c.ell(x - r * 1.5, y - r * 0.6, x + r * 1.5, y + r * 0.6, (150, 144, 136))
    im.alpha_composite(c.out()); return im
RUINS = build_ruins()
def chunks(im, T, n=26, seed=4, area=(0, W), y0=300, y1=1550, period=1.3):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rr = np.random.default_rng(seed)
    for i in range(n):
        x0 = rr.uniform(*area); ph = rr.uniform(); sp = rr.uniform(0.8, 1.2); q = (T / period * sp + ph) % 1
        yt = rr.uniform(y0, y0 + 500); y = yt + (y1 - yt) * q * q; x = x0 + rr.uniform(-60, 60) * q; s_ = rr.uniform(14, 36)
        a = q * 6 + i; col = CONC[i % 4]
        pts = [(x + math.cos(a + k * 1.7) * s_ * (0.7 + 0.3 * (k % 2)), y + math.sin(a + k * 1.7) * s_) for k in range(5)]
        d.polygon(pts, fill=col + (255,), outline=(90, 86, 80, 255))
    im.alpha_composite(lay)
def dust_clouds(im, T, pts, a=170, period=2.0, col=(214, 204, 190)):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, (x, y, r) in enumerate(pts):
        for k in range(3):
            q = ((T / period) + k / 3 + i * 0.37) % 1; rr_ = r * (0.5 + q); al = int(a * math.sin(math.pi * q))
            d.ellipse([x - rr_ * 1.4 + k * 30, y - rr_ - 120 * q, x + rr_ * 1.4 + k * 30, y + rr_ * 0.6 - 120 * q], fill=col + (al,))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14)))
def shocked(T, x, fy, s=1.25, face=1, off=1.0, **kw):
    r = Rig(x=x, fy=fy, s=s, face=face, look=(0.5, -0.9), mouth="open", mouth_k=1.4, brow=1.0,
            handR=(150, -60), handL=(-150, -60), handshapeR="open", handshapeL="open")
    r.__dict__.update(kw); r.blink = blink(T, off); return r
def hook_scene(Tm, label_t):
    im = RUINS.copy()
    dust_clouds(im, Tm, [(120, 1450, 120), (520, 1450, 150), (900, 1450, 120), (380, 600, 90), (800, 700, 90)], period=2.0)
    chunks(im, Tm, period=1.0)
    c = Cv(); r = shocked(Tm, 330, 1890, 1.3, 1, 1.7); r.lean = -0.08; r.draw(c); im.alpha_composite(c.out())
    o = zoom(im, 1.03, shake=5, T=Tm)
    S.countdown(o, 5, 1.0)
    kinetic(o, "NO OXYGEN FOR 5 SECONDS", label_t, 230, 60, red=("OXYGEN",))
    return finish(o, Tm, bloom=0.2, vig=0.75)
stamp = M.stamp
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - LOOP0)

# ---------------- tower crumbles ----------------
def s_tower(t, d, T):
    im = I.vgrad((150, 196, 236), (214, 226, 236)); c = Cv(); k = clamp(t / d)
    x0, x1 = 250, 830; top = 260 + 520 * ease(k)
    pts = jag_top(x0, x1 - x0, top, int(T * 6) % 3 + 20) if k > 0.05 else [(x0, top), (x1, top)]
    c.poly(pts + [(x1, H), (x0, H)], CONC[0]); c.rect(x0 - 10, H - 160, x1 + 10, H, CONC[1])
    for wy in range(int(top + 120), H - 180, 120):
        for wx in range(x0 + 40, x1 - 60, 100): c.rect(wx, wy, wx + 56, wy + 74, (120, 160, 200))
    rr = np.random.default_rng(7)
    for j in range(4):
        cx0 = rr.uniform(x0 + 60, x1 - 60); pts2 = [(cx0, top + 80)]
        for m in range(int(3 + 8 * k)): pts2.append((pts2[-1][0] + rr.uniform(-40, 40), pts2[-1][1] + rr.uniform(60, 120)))
        c.line(pts2, (60, 56, 52), 9)
    im.alpha_composite(c.out())
    chunks(im, T, 30, 9, (x0 - 100, x1 + 100), top - 60, H, 0.9)
    dust_clouds(im, T, [(x0 + 80, top + 40, 120), (x1 - 80, top + 20, 110), (540, top - 20, 140)], 200, 1.4)
    o = cam(im, t, d, "crash", (540, 700), 0.6)
    o = zoom(o, 1.0, shake=10, T=T)
    kinetic(o, "EVERY CONCRETE BUILDING", T - (w(6) - 0.1), 230, 60, red=("CONCRETE",))
    if T > w(12): stamp(o, "CRUMBLES", T - w(12), 540, 1500, size=110)
    return finish(o, T, bloom=0.2, vig=0.75)

# ---------------- living room ----------------
SOFA_X = 700
def build_table():
    c = Cv(); wood, dark = (150, 96, 60), (118, 74, 46)
    c.rect(40, 1700, 400, 1734, wood, 8); c.rect(60, 1734, 86, 1880, dark, 6); c.rect(354, 1734, 380, 1880, dark, 6)
    return c.out()
TABLE = build_table()
def candle(c, x, y, flame=1.0, T=0.0, s=1.0):
    c.rect(x - 26 * s, y - 110 * s, x + 26 * s, y, (246, 240, 226), 10 * s); c.ell(x - 26 * s, y - 120 * s, x + 26 * s, y - 100 * s, (255, 250, 238))
    c.line([(x, y - 112 * s), (x, y - 134 * s)], INK, 5 * s)
    if flame > 0.45:
        fl = flame * (1 + 0.08 * math.sin(T * 30)); fx = x + 4 * math.sin(T * 17) * s
        c.ell(fx - 18 * s * fl, y - 190 * s * fl - 110 * s, fx + 18 * s * fl, y - 128 * s, (255, 190, 70))
        c.ell(fx - 9 * s * fl, y - 160 * s * fl - 110 * s + 40 * s, fx + 9 * s * fl, y - 132 * s, (255, 250, 200))
def smoke(im, x, y, t, s=1.0):
    if t <= 0: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(10):
        q = k / 10; yy = y - 40 * s - q * 400 * s * min(1, t / 0.8); xx = x + 30 * s * math.sin(q * 7 + t * 3)
        r_ = (10 + 26 * q) * s; d.ellipse([xx - r_, yy - r_, xx + r_, yy + r_], fill=(200, 200, 210, int(160 * (1 - q) * min(1, t / 0.3))))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
def sit_you(T, x=SOFA_X, **kw):
    r = Rig(x=x, fy=1640, s=1.3, face=-1, sit=True, bob=-150 * 1.3, footR=(142, 140), footL=(120, 140),
            handR=(95, 190), handL=(78, 196), mouth="smile", look=(1, 0.2))
    r.blink = blink(T, 0.9); r.__dict__.update(kw); return r
def phone_at(c, r):
    hx, hy = r.hand_pos; c.rect(hx - 34, hy - 70, hx + 34, hy + 40, (30, 30, 40), 10); c.rect(hx - 26, hy - 60, hx + 26, hy + 28, (120, 200, 250), 6)
def room_scene(T, rig=None, flame=1.0, smoke_t=0.0, crack=0.0, floor_gap=0.0, phone=True, extra=None):
    def chars(c):
        if rig: rig.draw(c); phone and phone_at(c, rig)
    def ex(out):
        out.alpha_composite(TABLE); c = Cv(); candle(c, 220, 1702, flame, T); out.alpha_composite(c.out())
        smoke(out, 220, 1570, smoke_t)
        if floor_gap > 0:
            d = ImageDraw.Draw(out); g = 160 * floor_gap; rr = np.random.default_rng(4)
            top = [(x, 1760 + 40 * math.sin(x / 70) - g * 0.5) for x in range(-20, W + 60, 60)]
            bot = [(x, 1760 + 40 * math.sin(x / 70) + g * 0.6 + rr.uniform(-10, 10)) for x in range(W + 40, -60, -60)]
            d.polygon(top + bot, fill=(14, 10, 8)); d.line(top, fill=(90, 60, 40), width=8)
        if extra: extra(out)
    def back_(out):
        if crack > 0: draw_crack(out, crack, 860, 1300, 6)
    return M.living(T, chars, extra_back=back_, extra=ex, arms=True)
def draw_crack(im, k, x, y, seed, wid=10, up=900):
    d = ImageDraw.Draw(im); rr = np.random.default_rng(seed); pts = [(x, y)]; n = 14
    for i in range(int(n * k)): pts.append((pts[-1][0] + rr.uniform(-50, 50), pts[-1][1] - up / n))
    if len(pts) > 1: d.line(pts, fill=(40, 30, 26), width=wid, joint="curve")
    for i in range(2, len(pts), 4):
        bx, by = pts[i]; d.line([(bx, by), (bx + rr.choice([-1, 1]) * 70, by - 50)], fill=(40, 30, 26), width=wid // 2)
    return pts[-1]

def s_sofa(t, d, T):
    r = sit_you(T, look=(1, 0.6), mouth="smile", handR=(110, 150), handL=(80, 196))
    im = room_scene(T, r)
    o = cam(im, t, d, "push", (560, 1250), 0.8)
    cd(o, T)
    kinetic(o, "SECOND ONE", T - (w(13) - 0.1), 230, 70, red=("ONE",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.25, vig=0.7)
def pop_burst(im, x, y, k, col=(255, 255, 255)):
    if k <= 0: return
    d = ImageDraw.Draw(im)
    for i in range(8):
        a = i / 8 * 2 * math.pi; r0 = 40 + 60 * k; r1 = r0 + 80 * k
        d.line([(x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a) * r1, y + math.sin(a) * r1)], fill=col, width=12)
def s_ears(t, d, T):
    im = M.living(T).filter(ImageFilter.GaussianBlur(10))
    tp = w(22)
    lay = closeup(T, 540, 1150, 3.9, mouth="open" if T > tp else "flat", brow=1.0 if T > tp else 0.2, look=(0, -0.3), blink=0, face=1)
    im.alpha_composite(lay)
    k = popk(T, tp, 0.35)
    pop_burst(im, 70, 1150, min(1, k)); pop_burst(im, 1010, 1150, min(1, k))
    o = cam(im, t, d, "dutch", (540, 1100), 0.4)
    if T > tp: stamp(o, "POP!", T - tp, 540, 1700, size=130)
    cd(o, T)
    return finish(o, T, bloom=0.2, vig=0.8)
def plane_sprite():
    c = Cv(700, 320)
    c.rect(40, 120, 620, 200, (240, 242, 246), 40); c.poly([(600, 120), (690, 150), (620, 200)], (240, 242, 246))
    c.poly([(90, 130), (40, 20), (110, 20), (190, 130)], (40, 90, 200)); c.poly([(260, 170), (380, 300), (450, 300), (400, 170)], (210, 214, 222))
    for x in range(200, 560, 50): c.circ(x, 150, 12, (90, 140, 200))
    c.poly([(560, 130), (640, 150), (600, 170)], (90, 140, 200))
    return c.out()
PLANE = plane_sprite()
def s_plane(t, d, T):
    im = I.vgrad((110, 170, 235), (220, 234, 246)); c = Cv()
    for x, y, r in ((180, 500, 70), (260, 480, 90), (760, 820, 80), (850, 800, 60)): c.circ(x, y, r, (250, 252, 255))
    c.rect(0, 1500, W, H, (110, 160, 90)); c.rect(0, 1560, W, 1720, (70, 72, 80))
    for x in range(0, W, 200): c.rect(x + 30, 1630, x + 140, 1650, (240, 240, 240))
    im.alpha_composite(c.out()); k = clamp(t / d)
    S.paste_rot(im, PLANE, lerp(260, 760, k), lerp(1440, 900, k), 14 + 6 * k, 1.1)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for j in range(4): dl.line([(lerp(260, 760, k) - 320 - 60 * j, lerp(1440, 900, k) + 80 + 30 * j), (lerp(260, 760, k) - 600 - 60 * j, lerp(1440, 900, k) + 160 + 30 * j)], fill=(255, 255, 255, 150), width=8)
    im.alpha_composite(lay)
    o = cam(im, t, d, "tilt_up", (540, 1100), 1.0)
    kinetic(o, "LIKE A PLANE TAKING OFF", T - (w(23) - 0.1), 230, 58, red=("PLANE",))
    cd(o, T)
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, bloom=0.25, vig=0.7)
RRM = np.random.default_rng(21); MOLS = [(RRM.uniform(80, 1000), RRM.uniform(520, 1800), RRM.uniform(0, 6.28), i % 5 == 0) for i in range(40)]
def molecule(d, x, y, a, col, r=30, alpha=255):
    dx, dy = math.cos(a) * r * 0.8, math.sin(a) * r * 0.8
    for sx in (-1, 1): d.ellipse([x + sx * dx - r, y + sx * dy - r, x + sx * dx + r, y + sx * dy + r], fill=col + (alpha,), outline=(255, 255, 255, alpha), width=4)
HEAD_AIR = [0, 0]
def s_air(t, d, T):
    ry = sit_you(T, look=(-0.6, -0.8), mouth="open", brow=0.8); HEAD_AIR[:] = ry.P(0, 640)
    im = M.living(T, lambda c: ry.draw(c), arms=True).filter(ImageFilter.GaussianBlur(4))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); tv = w(34)
    for i, (x, y, a, ox) in enumerate(MOLS):
        xx = x + 30 * math.sin(T * 1.3 + i); yy = y + 30 * math.cos(T * 1.1 + i)
        if math.hypot(xx - HEAD_AIR[0], yy - HEAD_AIR[1]) < 230 or yy > 1660: continue
        if ox:
            k = clamp((T - tv) / 0.3) if T > tv else 0
            if k < 1: molecule(dl, xx, yy, a + T, OXR, 34 * (1 + 0.4 * k), int(255 * (1 - k)))
            if 0 < k < 1: dl.ellipse([xx - 80 * k - 20, yy - 80 * k - 20, xx + 80 * k + 20, yy + 80 * k + 20], outline=(255, 255, 255, int(255 * (1 - k))), width=6)
        else: molecule(dl, xx, yy, a + T * 0.8, (90, 140, 230), 28)
    im.alpha_composite(lay)
    o = cam(im, t, d, "pan_r", (540, 1100), 1.0)
    dd = ImageDraw.Draw(o)
    dd.rounded_rectangle([170, 1700, 910, 1800], radius=30, fill=NAVY + (235,)); dl2 = 220
    dd.ellipse([200, 1730, 240, 1770], fill=OXR); dd.text((256, 1750), "oxygen", font=F(40, True), fill=WHITE, anchor="lm")
    dd.ellipse([520, 1730, 560, 1770], fill=(90, 140, 230)); dd.text((576, 1750), "rest of air", font=F(40, True), fill=WHITE, anchor="lm")
    kinetic(o, "A FIFTH OF THE AIR: GONE", T - (w(28) - 0.1), 230, 58, red=("GONE",))
    cd(o, T)
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.2, vig=0.75)

# ---------------- candle (POV) ----------------
def s_candle(t, d, T):
    im = M.living(T).filter(ImageFilter.GaussianBlur(9)); c = Cv(); to = w(40)
    c.rect(-40, 1300, W + 40, H, (150, 96, 60), 0); c.rect(-40, 1300, W + 40, 1330, (176, 116, 74))
    for y in (1420, 1560, 1720): c.line([(0, y), (W, y + 10)], (130, 82, 50), 4)
    fl = 1.0 if T < to else max(0, 1 - (T - to) / 0.12)
    candle(c, 540, 1360, fl, T, 2.2)
    pov_hands(c, T, spread=1.25, lift=-120)
    im.alpha_composite(c.out())
    if fl > 0: glow(im, 540, 1360 - 2.2 * 160, 260, (255, 190, 90), int(110 * fl))
    smoke(im, 540, 1360 - 2.2 * 134, (T - to) if T > to else 0, 2.0)
    if T > to: im = Image.blend(im.convert("RGB"), Image.new("RGB", (W, H), (20, 24, 40)), 0.25 * clamp((T - to) / 0.3)).convert("RGBA")
    o = cam(im, t, d, "push", (540, 1100), 0.7)
    if T < to: kinetic(o, "THE CANDLE?", T - (w(35) - 0.1), 230, 72, red=("CANDLE?",))
    else: kinetic(o, "OUT.", T - to, 230, 90, red=("OUT.",))
    cd(o, T)
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, bloom=0.3, vig=0.85)

# ---------------- fire everywhere goes out ----------------
def flames(c, x, y, k, T, s=1.0, col=((255, 150, 50), (255, 220, 120))):
    if k <= 0: return
    for i in range(5):
        fx = x + (i - 2) * 50 * s; h = (120 + 50 * math.sin(T * 13 + i * 2)) * s * k
        c.poly([(fx - 30 * s, y), (fx + 30 * s, y), (fx + 6 * math.sin(T * 9 + i) * s, y - h)], col[0])
        c.poly([(fx - 14 * s, y), (fx + 14 * s, y), (fx, y - h * 0.55)], col[1])
def s_fire(t, d, T):
    im = G.KITCHEN.copy(); c = Cv(); tout = w(44)
    k = 1.0 if T < tout else max(0, 1 - (T - tout) / 0.15)
    c.rect(60, 1300, 700, 1760, (60, 60, 68), 16); c.rect(60, 1300, 700, 1340, (90, 90, 100), 12)
    for x in (220, 540): c.ell(x - 110, 1290, x + 110, 1330, (40, 40, 46))
    c.rect(130, 1190, 310, 1300, (170, 176, 186), 14); c.rect(110, 1180, 330, 1206, (190, 196, 206), 10)
    flames(c, 220, 1310, k, T, 0.7, ((60, 120, 250), (170, 210, 255)))
    flames(c, 540, 1300, k, T, 1.0)
    r = Rig(x=880, fy=1880, s=1.15, face=-1, look=(1, 0.4), mouth="open", brow=1.0, handR=(-60, 60), handL=(-150, 30), handshapeR="open", handshapeL="open")
    r.blink = blink(T, 2.1); r.draw(c)
    im.alpha_composite(c.out())
    if k > 0: glow(im, 540, 1220, 260, (255, 170, 80), int(120 * k))
    if T > tout: smoke(im, 540, 1300, T - tout, 1.6); smoke(im, 220, 1300, T - tout - 0.05, 1.2)
    o = cam(im, t, d, "pan_l", (540, 1300), 1.0)
    kinetic(o, "FIRE NEEDS OXYGEN", T - (w(41) - 0.1), 230, 66, red=("OXYGEN",))
    cd(o, T)
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.3, vig=0.75)

# ---------------- crack (POV) ----------------
CRACK_PT = [None]
def wall_bg():
    c = Cv()
    for i in range(0, W, 54): c.rect(i, 0, i + 27, 1500, (236, 222, 202)); c.rect(i + 27, 0, i + 54, 1500, (230, 214, 192))
    c.rect(0, 1500, W, 1540, (240, 232, 220)); c.rect(0, 1540, W, H, (164, 112, 74))
    c.rect(640, 300, 940, 520, (120, 80, 50), 6); c.rect(660, 320, 920, 500, (250, 200, 110)); c.circ(790, 410, 60, (240, 130, 70))
    return c.out()
WALL = wall_bg()
def s_crack(t, d, T):
    im = WALL.copy(); k = clamp((T - w(49)) / (w(53) - w(49) + 0.3)) if T > w(49) else 0
    tip = draw_crack(im, k, 420, 1500, 6, 16, 1250)
    if k > 0: chunks(im, T, 10, 2, (300, 560), 900, 1540, 0.8)
    c = Cv(); pov_hands(c, T, spread=1.15, lift=40 * k); im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (440, 900), 0.6)
    o = zoom(o, 1.0, shake=6 * k, T=T)
    o = zoom_through(o, t, d, pt_out=(tip[0], tip[1] + 200))
    if T < w(48): kinetic(o, "SECOND TWO", T - (w(46) - 0.1), 230, 70, red=("TWO",))
    else: kinetic(o, "A CRACK RUNS UP YOUR WALL", T - (w(48) - 0.1), 230, 54, red=("CRACK",))
    cd(o, T)
    return finish(o, T, bloom=0.2, vig=0.75)

# ---------------- concrete glue (macro) ----------------
RRG = np.random.default_rng(5); GRAINS = [(x, y, RRG.uniform(70, 110), RRG.integers(0, 4)) for y in range(560, 1800, 230) for x in range(120 + (y // 230 % 2) * 110, 1000, 230)]
def s_glue(t, d, T):
    im = I.vgrad((70, 66, 62), (40, 38, 36)); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    sep = clamp((T - w(59)) / 0.9) if T > w(59) else 0
    pos = [(x + (x - 540) * 0.25 * sep + 6 * math.sin(T * 3 + x), y + (y - 1150) * 0.2 * sep, r, ci) for x, y, r, ci in GRAINS]
    for i, (x, y, r, ci) in enumerate(pos):
        for j, (x2, y2, r2, _) in enumerate(pos):
            if j > i and math.hypot(x2 - x, y2 - y) < 290 * (1 + 0.3 * sep):
                mx, my = (x + x2) / 2, (y + y2) / 2; a = int(255 * (1 - sep))
                dl.line([(x, y), (x2, y2)], fill=(255, 140, 130, a), width=8)
                pr = 26 * (1 + 0.15 * math.sin(T * 8 + i))
                dl.ellipse([mx - pr, my - pr, mx + pr, my + pr], fill=OXR + (a,), outline=(255, 255, 255, a), width=4)
                if a > 200: dl.text((mx, my), "O", font=F(30, True), fill=(255, 255, 255, a), anchor="mm")
    for x, y, r, ci in pos: dl.ellipse([x - r, y - r, x + r, y + r], fill=CONC[ci] + (255,), outline=(110, 106, 100, 255), width=6)
    im.alpha_composite(lay)
    o = cam(im, t, d, "pull", (540, 1100), 0.8)
    o = zoom_through(o, t, d, pt_in=(540, 1150))
    kinetic(o, "OXYGEN HOLDS CONCRETE TOGETHER", T - (w(54) - 0.1), 230, 50, red=("OXYGEN",))
    cd(o, T)
    return finish(o, T, bloom=0.2, vig=0.8)

# ---------------- your building turns to dust ----------------
def build_block():
    c = Cv(1080, 1300)
    c.rect(140, 0, 940, 1300, CONC[2]); c.rect(140, 0, 940, 30, CONC[1])
    for fy in range(80, 1150, 260):
        for fx in range(200, 900, 230): c.rect(fx, fy, fx + 150, fy + 170, (140, 190, 230), 8); c.rect(fx, fy + 80, fx + 150, fy + 90, CONC[2])
    c.rect(460, 1060, 620, 1300, (150, 96, 60), 8)
    return c.out()
BLOCK = build_block()
def s_dust(t, d, T):
    im = I.vgrad((150, 196, 236), (214, 226, 236)); c = Cv(); c.rect(0, 1720, W, H, (90, 90, 96)); im.alpha_composite(c.out())
    k = clamp((T - w(63)) / 1.2) if T > w(63) else 0.15 * clamp(t / 0.6)
    drop = int(700 * ease(k)); blk = BLOCK.crop((0, 0, W, 1300 - drop))
    im.alpha_composite(blk, (0, 420 + drop))
    chunks(im, T, 30, 6, (140, 940), 420 + drop - 100, 1760, 0.8)
    dust_clouds(im, T, [(200, 1680, 140), (540, 1700, 180), (880, 1680, 140), (540, 420 + drop, 160)], 210, 1.3)
    c = Cv(); r = Rig(x=lerp(520, 300, ease(clamp(t / d))), fy=1880, s=1.2, face=-1, look=(1, 0)); run_pose(r, T, 0.9); r.blink = 0; r.draw(c)
    debris(c, T, 540, 1300, 12, 4, 600); im.alpha_composite(c.out())
    o = zoom(im, 1.03, shake=14 * k, T=T)
    o = cam(o, t, d, "pan_r", (540, 1200), 1.0)
    kinetic(o, "YOUR BUILDING TURNS TO DUST", T - (w(60) - 0.1), 230, 52, red=("DUST",))
    cd(o, T)
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, bloom=0.2, vig=0.75)

# ---------------- ocean ----------------
def beach_bg(T, sea=1.0, fizz=0.0):
    im = I.vgrad((120, 180, 240), (230, 238, 246)); c = Cv(); top = lerp(1050, 1650, 1 - sea)
    c.poly([(0, 1050), (W, 1050), (W, 1900), (0, 1900)], (150, 130, 110))
    for x in range(0, W, 140): c.ell(x, 1500 + (x % 3) * 60, x + 100, 1540 + (x % 3) * 60, (130, 112, 96))
    c.rect(0, top, W, 1900, (40, 120, 190)); c.rect(0, top, W, top + 24, (120, 190, 240))
    c.rect(0, 1700, W, H, (236, 214, 160))
    im.alpha_composite(c.out())
    if fizz > 0:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rr = np.random.default_rng(8)
        for i in range(90):
            x = rr.uniform(0, W); ph = rr.uniform(); q = (T * rr.uniform(0.5, 1.0) + ph) % 1; y = lerp(1700, 200, q); r_ = rr.uniform(8, 22) * (1 + q)
            if y < top + 40 or rr.uniform() < 0.5:
                al = int(220 * fizz * (1 - q * 0.6)); dl.ellipse([x - r_, y - r_, x + r_, y + r_], outline=(255, 255, 255, al), width=4)
                if r_ > 26 and al > 120: dl.text((x, y), "H", font=F(int(r_), True), fill=(255, 255, 255, al), anchor="mm")
        im.alpha_composite(lay)
    return im, top
def boat(c, x, y, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang); P = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    c.poly([P(-150, -40), P(150, -40), P(110, 30), P(-110, 30)], (200, 70, 60)); c.line([P(0, -40), P(0, -260)], (90, 60, 40), 10)
    c.poly([P(8, -250), P(8, -60), P(130, -70)], (250, 250, 250))
def s_beach(t, d, T):
    im, top = beach_bg(T); c = Cv(); boat(c, 760, top - 10 + 8 * math.sin(T * 2), 0.04 * math.sin(T * 1.7))
    r = Rig(x=300, fy=1860, s=1.25, face=1, look=(1, 0), mouth="smile", handR=(110, 80), handL=(-40, 220)); r.blink = blink(T, 0.4); r.draw(c)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_down", (540, 1000), 1.0)
    kinetic(o, "SECOND THREE", T - (w(66) - 0.1), 230, 70, red=("THREE",))
    cd(o, T)
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.3, vig=0.7)
def s_drop(t, d, T):
    im, top = beach_bg(T); im = im.filter(ImageFilter.GaussianBlur(10))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); cx, cy = 540, 1150; R = 360
    dl.ellipse([cx - R, cy - R + 80, cx + R, cy + R + 80], fill=(90, 170, 240, 230), outline=(255, 255, 255, 255), width=10)
    dl.polygon([(cx - R * 0.72, cy - R * 0.45), (cx, cy - R * 1.35), (cx + R * 0.72, cy - R * 0.45)], fill=(90, 170, 240, 230))
    dl.line([(cx - R * 0.72, cy - R * 0.45), (cx, cy - R * 1.35), (cx + R * 0.72, cy - R * 0.45)], fill=(255, 255, 255, 255), width=10)
    k = popk(T, w(69), 0.4); bob = 8 * math.sin(T * 3)
    if k > 0:
        ro = 130 * min(1.05, k); dl.ellipse([cx - ro, cy + 80 - ro + bob, cx + ro, cy + 80 + ro + bob], fill=OXR + (255,), outline=(255, 255, 255, 255), width=8)
        dl.text((cx, cy + 80 + bob), "O", font=F(int(120 * min(1, k)), True), fill=WHITE, anchor="mm")
        for sx in (-1, 1):
            hx, hy = cx + sx * 175 * min(1, k), cy - 40 + bob; rh = 60 * min(1, k)
            dl.ellipse([hx - rh, hy - rh, hx + rh, hy + rh], fill=(250, 250, 250, 255), outline=(150, 160, 180, 255), width=5)
            dl.text((hx, hy), "H", font=F(int(56 * min(1, k)), True), fill=INK, anchor="mm")
    im.alpha_composite(lay)
    o = cam(im, t, d, "push", (540, 1150), 0.5)
    o = zoom_through(o, t, d, pt_out=(540, 1230))
    kinetic(o, "NEARLY 90% OXYGEN", T - (w(68) - 0.1), 230, 70, red=("90%",))
    cd(o, T)
    return finish(o, T, bloom=0.3, vig=0.75)
def s_fizz(t, d, T):
    k = clamp((T - w(77)) / 1.6) if T > w(77) else 0
    im, top = beach_bg(T, 1 - 0.85 * ease(k), 0.4 + 0.6 * clamp(t / 0.6))
    c = Cv(); boat(c, 760, top - 10, 0.25 * ease(k))
    r = shocked(T, 260, 1860, 1.2, 1, 2.5, look=(1, -0.2), handR=(140, -40), handL=(-140, -40)); r.draw(c); im.alpha_composite(c.out())
    o = cam(im, t, d, "pull", (600, 1100), 0.9)
    o = zoom_through(o, t, d, pt_in=(540, 1230))
    kinetic(o, "THE OCEANS FIZZ AWAY", T - (w(74) - 0.1), 230, 62, red=("FIZZ",))
    cd(o, T)
    return finish(o, T, bloom=0.3, vig=0.7)

# ---------------- ground ----------------
def s_floorcrack(t, d, T):
    k = clamp(t / d)
    r = sit_you(T, look=(1, 1), mouth="open", brow=1.0, handR=(150, 230), handL=(-60, 220), handshapeR="open", handshapeL="open")
    im = room_scene(T, r, flame=0, floor_gap=0.2 + 0.8 * k, phone=False)
    o = cam(im, t, d, "dutch", (540, 1300), 0.4)
    o = zoom(o, 1.0, shake=10 * k, T=T)
    kinetic(o, "SECOND FOUR", T - (w(81) - 0.1), 230, 70, red=("FOUR",))
    cd(o, T)
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.2, vig=0.8)
RRD = np.random.default_rng(31); GDOTS = [(RRD.uniform(40, 1040), RRD.uniform(1110, 1880), RRD.uniform(12, 26)) for _ in range(160)]
def s_ground(t, d, T):
    im = I.vgrad((120, 180, 240), (200, 224, 246)); c = Cv()
    c.rect(0, 1000, W, 1080, (90, 160, 80)); c.rect(0, 1080, W, 1300, (120, 86, 60)); c.rect(0, 1300, W, 1600, (150, 120, 100)); c.rect(0, 1600, W, H, (110, 100, 96))
    for x in range(0, W, 120): c.ell(x, 1350 + (x * 7) % 200, x + 90, 1400 + (x * 7) % 200, (130, 104, 86))
    r = Rig(x=540, fy=1020, s=0.85, face=1, look=(0, 1), mouth="open", brow=0.8, handR=(110, 90), handL=(-110, 90), handshapeR="open", handshapeL="open"); r.blink = blink(T, 1.3); r.draw(c)
    im.alpha_composite(c.out())
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); kk = clamp((T - w(88)) / 0.6) if T > w(88) else 0
    for i, (x, y, s_) in enumerate(GDOTS):
        red = i % 100 < 46
        if red:
            if kk > 0: dl.ellipse([x - s_, y - s_, x + s_, y + s_], fill=OXR + (int(255 * kk),), outline=(255, 255, 255, int(255 * kk)), width=3)
        else: dl.ellipse([x - s_ * 0.8, y - s_ * 0.8, x + s_ * 0.8, y + s_ * 0.8], fill=(80, 70, 66, 200))
    im.alpha_composite(lay)
    o = cam(im, t, d, "tilt_down", (540, 1100), 1.0)
    kinetic(o, "ALMOST HALF THE GROUND", T - (w(83) - 0.1), 230, 60, red=("HALF",))
    if kk > 0.5:
        dd = ImageDraw.Draw(o); dd.rounded_rectangle([250, 1730, 830, 1850], radius=36, fill=NAVY + (240,)); dd.text((540, 1790), "= OXYGEN", font=F(64, True), fill=OXR, anchor="mm")
    cd(o, T)
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, bloom=0.2, vig=0.75)
def s_fall(t, d, T):
    im = I.vgrad((60, 46, 40), (10, 8, 8)); c = Cv()
    for x0, sg in ((0, 1), (W, -1)):
        pts = [(x0, -100)] + [(x0 + sg * (120 + 60 * math.sin(y / 90 + T * 6)), y) for y in range(-100, H + 200, 100)] + [(x0, H + 200)]
        c.poly(pts, (110, 84, 64))
    im.alpha_composite(c.out())
    c = Cv(); debris(c, T, 540, 300, 24, 3, 900)
    S.paste_rot  # noqa
    r = Rig(x=540, fy=1500, s=1.15, face=1); fall_pose(r, T); r.look = (0, -1); r.blink = 0; r.draw(c)
    c.rect(700 + 40 * math.sin(T * 3), 420, 980 + 40 * math.sin(T * 3), 560, (70, 140, 150), 30)
    im.alpha_composite(c.out()); speedlines(im, T, 30, (255, 230, 200))
    o = cam(im, t, d, "crash", (540, 1000), 0.5); o = zoom(o, 1.0, shake=12, T=T)
    if T < w(95): kinetic(o, "THE FLOOR DROPS", T - (w(90) - 0.1), 230, 70, red=("DROPS",))
    else: kinetic(o, "AND YOU FALL", T - w(95), 230, 76, red=("FALL",))
    cd(o, T)
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.2, vig=0.85)

# ---------------- oxygen's back ----------------
def s_back(t, d, T):
    im = I.vgrad((120, 190, 245), (230, 240, 250)); c = Cv()
    for x, y, r in ((150, 500, 80), (240, 470, 100), (860, 640, 90), (950, 620, 70)): c.circ(x, y, r, (255, 255, 255))
    im.alpha_composite(c.out())
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for i in range(12):
        q = (T * 0.5 + i / 12) % 1; x = 540 + math.cos(i * 2.4) * (500 - 300 * q); y = 1150 + math.sin(i * 2.4) * (600 - 350 * q)
        molecule(dl, x, y, i + T, OXR, 22, int(230 * (1 - q)))
    im.alpha_composite(lay)
    rel = T > w(99)
    im.alpha_composite(closeup(T, 540, 1200, 4.4, mouth="smile" if rel else "open", brow=-0.4 if rel else 1.0, look=(0, -0.5), blink=1.0 if 0.0 < T - w(99) < 0.14 else 0))
    o = cam(im, t, d, "pull", (540, 1200), 0.8)
    if T < w(99): kinetic(o, "SECOND FIVE", T - (w(97) - 0.1), 230, 70, red=("FIVE",))
    else: kinetic(o, "OXYGEN'S BACK", T - (w(99) - 0.05), 230, 72, red=("BACK",))
    cd(o, T)
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, bloom=0.3, vig=0.7)
def s_you(t, d, T):
    im = I.vgrad((26, 34, 60), (12, 16, 30)); c = Cv()
    r = Rig(x=540, fy=1820, s=1.5, face=1, look=(-0.4, 0.3), mouth="open", brow=0.9, handR=(70, 200), handL=(-70, 200), handshapeR="open", handshapeL="open"); r.blink = blink(T, 1.9); r.draw(c)
    body = c.out(); im.alpha_composite(body)
    k = clamp((T - w(102)) / 1.2) if T > w(102) else 0
    lvl = 1820 - 640 * 1.5 * (2 / 3) * ease(k)
    mask = body.getchannel("A"); cut = Image.new("L", (W, H), 0); ImageDraw.Draw(cut).rectangle([0, max(lvl, r.P(0, 540)[1]), W, H], fill=255)
    mask = ImageChops.multiply(mask, cut)
    fill = Image.new("RGBA", (W, H), OXR + (150,)); dlf = ImageDraw.Draw(fill); rr = np.random.default_rng(3)
    for i in range(60):
        x = rr.uniform(300, 780); y = (rr.uniform(900, 1900) - T * 120) % 1000 + 900; s_ = rr.uniform(8, 20); dlf.ellipse([x - s_, y - s_, x + s_, y + s_], outline=(255, 210, 200, 255), width=4)
    im.paste(fill, (0, 0), mask)
    o = cam(im, t, d, "push", (540, 1300), 0.6)
    kinetic(o, "YOU'RE TWO THIRDS OXYGEN", T - (w(101) - 0.1), 230, 56, red=("OXYGEN",))
    if k > 0.3:
        dd = ImageDraw.Draw(o); x0 = 120; y0 = 1500; dd.line([(250, lvl), (360, lvl)], fill=WHITE, width=6); dd.text((240, lvl), "2/3", font=F(64, True), fill=WHITE, anchor="rm")
    cd(o, T)
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.25, vig=0.85)
def s_never(t, d, T):
    def ex(out):
        c = Cv(); c.rect(640, 1440, 720, 1480, (30, 30, 40), 10); c.rect(650, 1446, 710, 1474, (120, 200, 250), 6)
        for k in range(14): x = 760 + (k * 37) % 160; c.circ(x, 1470 - (k % 3) * 8, 18, (150, 144, 136))
        out.alpha_composite(c.out())
    im = room_scene(T, None, flame=0, phone=False, extra=ex)
    o = cam(im, t, d, "pan_l", (700, 1350), 1.0)
    kinetic(o, "YOU'D NEVER SEE IT", T - (w(107) - 0.1), 230, 68, red=("NEVER",))
    cd(o, T)
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, bloom=0.2, vig=0.8)
def s_lucky(t, d, T):
    r = sit_you(T, look=(1, 0.3), mouth="grin", brow=-0.5, handR=(150, 20), handshapeR="thumb", handL=(78, 196))
    im = room_scene(T, r, flame=1.0, phone=False)
    o = cam(im, t, d, "crash", (640, 1100), 0.5)
    kinetic(o, "LUCKY...", T - (w(114) - 0.1), 230, 80, red=("LUCKY...",))
    if t < 0.2: o = whip(o, 1 - t / 0.2, -1)
    return finish(o, T, bloom=0.25, vig=0.7)

SH = [(0, s_hook), (w(6) - .1, s_tower), (w(13) - .1, s_sofa), (w(19) - .1, s_ears), (w(23) - .1, s_plane), (w(28) - .1, s_air),
      (w(35) - .1, s_candle), (w(41) - .1, s_fire), (w(46) - .1, s_crack), (w(54) - .1, s_glue), (w(60) - .1, s_dust),
      (w(66) - .1, s_beach), (w(68) - .1, s_drop), (w(74) - .1, s_fizz), (w(81) - .1, s_floorcrack), (w(83) - .1, s_ground),
      (w(90) - .1, s_fall), (w(97) - .1, s_back), (w(101) - .1, s_you), (w(107) - .1, s_never), (w(114) - .1, s_lucky), (LOOP0, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
def sheet(times, path, cols=6):
    ims = []
    for T in times:
        im = frame(T).convert("RGB").resize((270, 480)); d = ImageDraw.Draw(im); d.rectangle([0, 0, 90, 30], fill=(0, 0, 0)); d.text((5, 15), f"{T:.2f}", font=F(20, True), fill=WHITE, anchor="lm"); ims.append(im)
    rows = math.ceil(len(ims) / cols); sh = Image.new("RGB", (cols * 270, rows * 480), (255, 255, 255))
    for i, im in enumerate(ims): sh.paste(im, ((i % cols) * 270, (i // cols) * 480))
    sh.save(path)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).convert("RGB").resize((540, 960)).save(f"{WK}/st_{T:05.2f}.png")
        sys.exit()
    if mode == "sheet":
        ts = []
        for i, (a, fn) in enumerate(SH):
            b = SH[i + 1][0] if i + 1 < len(SH) else END
            ts += [a + 0.04, (a + b) / 2] if b - a > 1.2 else [(a + b) / 2]
        ts = [0.0] + ts[1:] + [END - 0.04]
        sheet(ts, sys.argv[2] if len(sys.argv) > 2 else f"{WK}/review.png"); print(" ".join(f"{t:.2f}" for t in ts)); sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.22)
    for t_ in [w(22), w(40), w(34), w(69), w(88), w(102), w(107), w(95)]: place(fx, t_, pop(), 0.28)
    for t_ in [w(99), w(117)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.6)
    for t_ in [w(12), w(63), w(93)]: place(fx, t_, thud(), 0.9)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{WK}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
