"""Absurd True History: Napoleon vs the rabbits (loop). Usage: python3 2026-12-01-1830.py still T.. | sheet | partN | mix"""
import sys
sys.path.insert(0, "/home/claude/v3")
from eng import *
_src = open("/home/claude/v3/shots.py").read().split('if __name__ == "__main__":')[0]
_src = _src.replace("import meteor3 as M\nblink = M.blink", "def blink(T, off=0.0): return 1.0 if ((T + off) % 3.4) < 0.12 else 0.0")
exec(_src)
SLOT = "2026-12-01-1830"
OUT = f"/home/claude/v3/{SLOT}"; JOB = f"/home/claude/{SLOT}"
WD = json.load(open(f"{JOB}/words.json"))
def w(i): return WD[i][1]
END = 38.78
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0
def vgrad(a, b):
    k = np.linspace(0, 1, H)[:, None]; arr = (np.array(a) * (1 - k) + np.array(b) * k)[:, None, :] * np.ones((1, W, 1)); return Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
def stamp(im, text, t, x=540, y=1000, col=RED, size=120, rot=-8):
    if t < 0: return
    k = clamp(t / 0.18); sc = lerp(2.4, 1.0, ease(k)); a = int(255 * k)
    f = F(int(size * sc), True); dd = ImageDraw.Draw(im); tw_ = dd.textlength(text, font=f)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([x - tw_ / 2 - 30 * sc, y - size * 0.75 * sc, x + tw_ / 2 + 30 * sc, y + size * 0.75 * sc], radius=int(20 * sc), fill=(255, 255, 255, int(a * 0.85)), outline=col + (a,), width=int(12 * sc))
    dl.text((x, y), text, font=f, fill=col + (a,), anchor="mm"); im.alpha_composite(lay.rotate(rot, center=(x, y), resample=Image.BICUBIC))
def lab(o, text, t, red, size=None):
    size = size or (76 if len(text) < 16 else 64 if len(text) < 22 else 54)
    kinetic(o, text, t, 230, size, red=red)
def wrap(o, t, T, lut=LUT_DAY, d=1, bloom=0.25, vig=0.75):
    if t < 0.2: o = whip(o, 1 - t / 0.2, d)
    return finish(o, T, lut=lut, bloom=bloom, vig=vig)

# ---------------- characters ----------------
EMP_COL = ((44, 58, 128), (32, 42, 96))
STAFF_COL = ((60, 110, 70), (44, 84, 52))
SOLDIER_COL = ((150, 40, 44), (118, 30, 34))
def bicorne(c, r):
    s = r.s; hx, hy = r.P(r.tilt * 10, 640); f = r.face
    pts = [(hx + dx * s, hy - 52 * s - 92 * s * math.sin(math.pi * (dx + 150) / 300) ** 0.8) for dx in range(-150, 151, 15)]
    c.poly(pts + [(hx + 150 * s, hy - 48 * s), (hx - 150 * s, hy - 48 * s)], (20, 20, 26))
    c.line([(hx - 146 * s, hy - 52 * s), (hx + 146 * s, hy - 52 * s)], (60, 60, 72), 8 * s)
    cx = hx + f * 40 * s; cy = hy - 104 * s
    c.circ(cx, cy, 22 * s, (40, 70, 190)); c.circ(cx, cy, 14 * s, WHITE); c.circ(cx, cy, 7 * s, RED)
def epaulettes(c, r):
    s = r.s
    for sd in (-1, 1):
        x, y = r.P(sd * 58, 520); c.ell(x - 30 * s, y - 12 * s, x + 30 * s, y + 14 * s, GOLD)
        for k in range(-2, 3): c.line([(x + k * 11 * s, y + 10 * s), (x + k * 11 * s, y + 28 * s)], GOLD, 5 * s)
def emperor(c, T, x, fy, s, draw=True, **kw):
    r = Rig(x=x, fy=fy, s=s, face=1, outfit="coat", col=EMP_COL, look=(1, 0), mouth="smile"); r.__dict__.update(kw)
    if "blink" not in kw: r.blink = blink(T, 0.7)
    if draw:
        r.draw(c); epaulettes(c, r)
        bx, by = r.P(0, 330); c.rect(bx - 52 * s, by - 10 * s, bx + 52 * s, by + 10 * s, (240, 240, 236))   # white belt
        bicorne(c, r)
    return r
def staff(c, T, x, fy, s, **kw):
    r = Rig(x=x, fy=fy, s=s, face=-1, outfit="coat", col=STAFF_COL, look=(-1, 0), mouth="grin", hat="police", hat_col=(30, 34, 40)); r.__dict__.update(kw)
    if "blink" not in kw: r.blink = blink(T, 1.9)
    r.draw(c); epaulettes(c, r); return r
def soldier(c, T, x, fy, s, i=0, **kw):
    r = Rig(x=x, fy=fy, s=s, face=1, outfit="coat", col=SOLDIER_COL, look=(1, 0), mouth="smile", hat="police", hat_col=(24, 26, 34)); r.__dict__.update(kw)
    if "blink" not in kw: r.blink = blink(T, i * 1.3)
    r.draw(c); return r
RCOLS = [((236, 232, 226), (210, 204, 196)), ((168, 130, 96), (140, 104, 74)), ((120, 116, 112), (96, 92, 90)), ((210, 170, 120), (180, 140, 96)), ((70, 62, 58), (52, 46, 44))]
def rabbit(c, x, y, s, face=1, col=0, T=0.0, hop=0.0, ears=0.0, look=None, mouth=False):
    """cartoon rabbit, y = ground under its feet. hop 0..1 lifts and stretches it"""
    body, dark = RCOLS[col % len(RCOLS)]; f = face
    lift = 70 * s * math.sin(math.pi * clamp(hop)); y = y - lift; st = 1 + 0.18 * math.sin(math.pi * clamp(hop))
    c.ell(x - 30 * s * f - 18 * s, y - 70 * s, x - 30 * s * f + 18 * s, y - 36 * s, WHITE)          # tail
    c.ell(x - 60 * s * st, y - 110 * s, x + 50 * s * st, y, body)                                   # body
    c.ell(x + f * 10 * s - 22 * s, y - 26 * s, x + f * 10 * s + 34 * s, y + 4 * s, dark)            # back foot
    hx, hy = x + f * 54 * s * st, y - 120 * s
    for k, (dx, a) in enumerate(((-12, -0.25 + ears), (12, 0.15 + ears))):   # ears
        ex, ey = hx + f * dx * s, hy - 30 * s; L = 100 * s
        tip = (ex + f * math.sin(a) * L, ey - math.cos(a) * L)
        c.line([(ex, ey), tip], body, 30 * s); c.line([(ex + f * math.sin(a) * 14 * s, ey - math.cos(a) * 14 * s), (ex + f * math.sin(a) * L * 0.85, ey - math.cos(a) * L * 0.85)], (240, 170, 180), 12 * s)
    c.circ(hx, hy, 48 * s, body)
    c.ell(x + f * 30 * s - 14 * s, y - 20 * s, x + f * 30 * s + 14 * s, y + 4 * s, dark)            # front paw
    lx, ly = look if look else (f, 0)
    exx = hx + f * 16 * s; eyy = hy - 8 * s
    c.circ(exx, eyy, 14 * s, WHITE); c.circ(exx + lx * 4 * s, eyy + ly * 4 * s, 8 * s, INK); c.circ(exx + lx * 4 * s + 3 * s, eyy + ly * 4 * s - 3 * s, 3 * s, WHITE)
    c.circ(hx + f * 44 * s, hy + 8 * s, 8 * s, (240, 130, 150))
    if mouth: c.ell(hx + f * 30 * s - 8 * s, hy + 20 * s, hx + f * 30 * s + 8 * s, hy + 36 * s, (90, 30, 40))
    for dy in (-4, 6): c.line([(hx + f * 44 * s, hy + 10 * s), (hx + f * 80 * s, hy + (10 + dy * 2) * s)], (60, 60, 60), 2.5 * s)
def swarm(c, T, n, x0, x1, y0, y1, s0, s1, face=1, speed=1.0, seed=3, drift=0.0):
    """many hopping rabbits in a band; back rows smaller. drift = px/s they travel (wraps)"""
    rr = np.random.default_rng(seed); pts = []
    for i in range(n):
        u, v = rr.uniform(), rr.uniform(); ph = rr.uniform()
        pts.append((v, u, ph, rr.integers(0, 5)))
    pts.sort()
    span = x1 - x0
    for v, u, ph, col in pts:
        x = x0 + ((u * span + drift * T * (0.8 + 0.4 * ph)) % (span + 200)) - 100; y = y0 + (y1 - y0) * v; s = s0 + (s1 - s0) * v
        rabbit(c, x, y, s, face, col, T, hop=((T * 2.6 * speed + ph) % 1))

# ---------------- sets ----------------
def build_meadow():
    im = vgrad((120, 190, 245), (220, 236, 240)); c = Cv()
    c.circ(860, 420, 110, (255, 236, 150)); c.circ(860, 420, 86, (255, 246, 200))
    for x, y, r_ in ((140, 330, 70), (230, 300, 90), (330, 340, 64), (620, 250, 60), (700, 230, 80)): c.circ(x, y, r_, (255, 255, 255, 230))
    c.ell(-400, 1080, 700, 1600, (120, 180, 90)); c.ell(300, 1040, 1500, 1640, (104, 166, 80))
    for x, y, s_ in ((120, 1130, 1.0), (300, 1100, 0.8), (960, 1080, 0.9), (820, 1120, 0.7)):
        c.rect(x - 12 * s_, y - 40 * s_, x + 12 * s_, y + 60 * s_, (100, 70, 50)); c.circ(x, y - 80 * s_, 70 * s_, (60, 130, 70)); c.circ(x - 40 * s_, y - 40 * s_, 50 * s_, (70, 145, 80))
    c.rect(0, 1300, W, H, (96, 170, 74))
    rr = np.random.default_rng(2)
    for i in range(260):
        x, y = rr.uniform(0, W), rr.uniform(1320, H); h_ = rr.uniform(16, 40) * (0.6 + (y - 1300) / 900)
        c.line([(x, y), (x + rr.uniform(-6, 6), y - h_)], (70, 140, 60), 4)
    for i in range(30):
        x, y = rr.uniform(0, W), rr.uniform(1340, H); c.circ(x, y, 7, (255, 250, 240) if i % 3 else (250, 210, 80))
    im.alpha_composite(c.out()); return im
MEADOW = build_meadow()
def grass_fg(o, T):
    def dr(c):
        for i in range(16):
            x = i * 75 + 20 * math.sin(T + i); c.line([(x, H + 20), (x + 30 * math.sin(T * 1.5 + i), H - 140 - 40 * (i % 3))], (50, 110, 50), 26)
    return fg_layer(o, dr, 6)
def cage(c, x, y, s, open_k=0.0, bunny=None, T=0.0):
    c.rect(x - 90 * s, y - 130 * s, x + 90 * s, y, (150, 110, 70), 8 * s); c.rect(x - 76 * s, y - 116 * s, x + 76 * s, y - 14 * s, (60, 40, 30))
    if bunny is not None:
        rabbit(c, x + 20 * s, y - 16 * s, 0.6 * s, -1, bunny, T, look=(-0.6, 0.4))
    if open_k < 1:
        ang = open_k * 1.4; L = 152 * s; hx_ = x - 76 * s
        x2 = hx_ + L * math.cos(ang)
        for k in range(7):
            yy = y - 116 * s + k * 17 * s; c.line([(hx_, yy), (x2, yy - L * math.sin(ang) * 0.12)], (190, 190, 200), 4 * s)
        for k in range(6):
            xx = hx_ + (x2 - hx_) * k / 5; c.line([(xx, y - 116 * s), (xx, y - 14 * s)], (190, 190, 200), 4 * s)
    c.rect(x - 96 * s, y - 140 * s, x + 96 * s, y - 124 * s, (120, 84, 50), 4 * s)
def carriage(c, x, y, s, door=0.0, col=(40, 90, 60)):
    for wx in (-170, 170):
        c.circ(x + wx * s, y - 90 * s, 90 * s, (60, 40, 30)); c.circ(x + wx * s, y - 90 * s, 70 * s, (200, 160, 90))
        for a in range(0, 360, 45): c.line([(x + wx * s, y - 90 * s), (x + wx * s + math.cos(math.radians(a)) * 70 * s, y - 90 * s + math.sin(math.radians(a)) * 70 * s)], (60, 40, 30), 8 * s)
        c.circ(x + wx * s, y - 90 * s, 16 * s, (60, 40, 30))
    c.rect(x - 250 * s, y - 520 * s, x + 250 * s, y - 150 * s, col, 50 * s); c.rect(x - 250 * s, y - 540 * s, x + 250 * s, y - 500 * s, shade(col, 0.7), 16 * s)
    c.rect(x - 236 * s, y - 470 * s, x + 236 * s, y - 452 * s, GOLD)
    c.rect(x - 90 * s, y - 440 * s, x + 90 * s, y - 170 * s, (30, 30, 36), 16 * s)    # doorway (dark)
    if door < 1:
        dw = 180 * s * (1 - door); c.rect(x - 90 * s, y - 440 * s, x - 90 * s + dw, y - 170 * s, shade(col, 0.85), 16 * s)
        if dw > 60 * s: c.rect(x - 90 * s + 20 * s, y - 420 * s, x - 90 * s + dw - 20 * s, y - 330 * s, (170, 210, 230), 8 * s)
    else:
        c.poly([(x - 90 * s, y - 440 * s), (x - 170 * s, y - 420 * s), (x - 170 * s, y - 190 * s), (x - 90 * s, y - 170 * s)], shade(col, 0.85))
    c.rect(x - 220 * s, y - 430 * s, x - 120 * s, y - 330 * s, (170, 210, 230), 8 * s); c.rect(x + 120 * s, y - 430 * s, x + 220 * s, y - 330 * s, (170, 210, 230), 8 * s)
def parchment():
    im = vgrad((236, 214, 170), (214, 186, 140)); c = Cv(); rr = np.random.default_rng(9)
    for i in range(60): x, y = rr.uniform(0, W), rr.uniform(0, H); c.circ(x, y, rr.uniform(20, 80), (200, 170, 120, 40))
    for i in range(14):   # faint map coastlines
        pts = [(rr.uniform(0, W), rr.uniform(0, H))]
        for k in range(8): pts.append((pts[-1][0] + rr.uniform(-90, 90), pts[-1][1] + rr.uniform(-90, 90)))
        c.line(pts, (150, 120, 80, 120), 5)
    im.alpha_composite(c.out()); return im
PARCH = parchment()

# ================= HOOK / LOOP: the emperor flees a wave of rabbits =================
LOOP0 = w(112) - 0.08; LOOPL = END - LOOP0
def hook_scene(Tm, label_t, t_in=1.0):
    im = MEADOW.copy(); c = Cv()
    carriage(c, 930, 1780, 0.9, door=1.0)
    swarm(c, Tm, 34, -120, 760, 1420, 1900, 0.55, 1.15, 1, 1.4, seed=5, drift=0)
    r = emperor(c, Tm, 600, 1820, 1.1, draw=False, face=1, look=(-1, -0.2), mouth="open", mouth_k=1.3, brow=1.0)
    run_pose(r, Tm * 0.9); r.look = (-1, -0.2); r.handshapeL = r.handshapeR = "open"
    r.blink = 0.0 if (Tm < 0.4 or Tm > END - 0.5) else blink(Tm, 0.7)
    r.draw(c); epaulettes(c, r); bicorne(c, r)
    for i, (dx, dy) in enumerate(((-60, 90), (40, 150), (-20, 230))):   # rabbits clinging to his legs
        lx, ly = r.P(dx, dy); rabbit(c, lx, ly + 50, 0.5, 1, i + 1, Tm, ears=0.2 * math.sin(Tm * 9 + i))
    for i in range(6):   # the front row hopping right under the camera
        q = (Tm * 1.5 + i / 6) % 1; rabbit(c, -150 + i * 200 + 120 * q, 1930, 1.2, 1, i, Tm, hop=(Tm * 2.6 + i * 0.3) % 1)
    im.alpha_composite(c.out()); o = grass_fg(im, Tm)
    o = _crop(o, 1.17 + 0.02 * math.sin(Tm * 0.9), 560, 1150, rot=2.2 * math.sin(Tm * 1.1))
    speedlines(o, Tm + 1000, 20, cx=900, cy=1100)
    lab(o, "NAPOLEON LOST TO RABBITS", label_t, ("RABBITS",), 58)
    return finish(o, Tm, bloom=0.25, vig=0.7)
def s_hook(t, d, T): return hook_scene(T, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T - END, T - LOOP0)

# ================= story =================
def s_year(t, d, T):   # "It's 1807"
    im = PARCH.copy(); c = Cv(); k = popk(T, w(11))
    for i, (x, y) in enumerate(((230, 1500), (840, 1450), (540, 1650))):
        c.rect(x - 8, y - 260, x + 8, y + 120, (90, 60, 40))
        wv = 14 * math.sin(T * 5 + i); c.poly([(x + 8, y - 260), (x + 180, y - 240 + wv), (x + 180, y - 150 + wv), (x + 8, y - 170)], ((40, 70, 190), WHITE, RED)[i])
    im.alpha_composite(c.out())
    if k: dd = ImageDraw.Draw(im); dd.text((540, 960), "1807", font=F(int(300 * min(1.1, k)), True), fill=INK, anchor="mm")
    o = cam(im, t, d, "push", (540, 960))
    o = zoom_through(o, t, d, pt_out=(540, 960))
    return wrap(o, t, T)
def s_war(t, d, T):   # "He's just won a war"
    im = vgrad((250, 180, 120), (250, 220, 170)); c = Cv()
    for i in range(7): x = 80 + i * 160; c.circ(x, 1300 + 30 * math.sin(i), 120 + 20 * math.sin(T + i), (200, 190, 180, 160))   # smoke
    c.ell(-200, 1500, 1280, 2300, (110, 150, 80))
    for i in range(5): soldier(c, T, 120 + i * 210, 1880 + (i % 2) * 20, 0.6, i, handR=(60, 200), handL=(-60, 30) if i % 2 else (-90, 160), mouth="grin")
    r = emperor(c, T, 540, 1560, 1.0, mouth="grin", look=(0.2, -0.6), handR=(40, 250), handL=(-120, 40))
    hx, hy = r.hand_pos; c.line([(hx, hy), (hx, hy - 330)], (90, 60, 40), 12); wv = 16 * math.sin(T * 6)
    c.poly([(hx, hy - 330), (hx + 170, hy - 310 + wv), (hx + 170, hy - 220 + wv), (hx, hy - 240)], (40, 70, 190))
    im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_up", (540, 1100)); lab(o, "HE JUST WON A WAR", T - w(14) + 0.1, ("WON",))
    return wrap(o, t, T, d=-1, vig=0.6)
def s_party(t, d, T):   # "and wants a celebration hunt"
    im = MEADOW.copy(); c = Cv()
    r = emperor(c, T, 460, 1800, 1.25, mouth="grin", look=(1, -0.2), handR=(150, 170), handL=(110, 120))
    hx, hy = r.hand_pos; c.line([(hx - 120, hy + 50), (hx + 240, hy - 90)], (80, 54, 36), 16); c.line([(hx + 80, hy - 30), (hx + 300, hy - 114)], (60, 60, 70), 10)
    for i in range(18):   # confetti
        rr = np.random.default_rng(i); x = rr.uniform(0, W); y = (rr.uniform(0, H) + T * 300) % H; c.rect(x, y, x + 22, y + 12, (RED, GOLD, (40, 70, 190), WHITE)[i % 4])
    im.alpha_composite(c.out()); o = cam(im, t, d, "pan_r", (540, 1300)); lab(o, "A CELEBRATION HUNT", T - w(20) + 0.1, ("HUNT",))
    return wrap(o, t, T)
def s_staff(t, d, T):   # "So his chief of staff rounds up rabbits"
    im = MEADOW.copy(); c = Cv()
    for i, (x, y) in enumerate(((120, 1560), (330, 1560), (120, 1420), (330, 1420), (225, 1280))): cage(c, x, y, 0.9, 0, bunny=i, T=T)
    r = staff(c, T, 720, 1850, 1.15, handR=(130, 200), handL=(-60, 60), look=(-1, -0.2))
    hx, hy = r.hand_pos   # a net on a pole with a rabbit in it
    c.line([(hx, hy), (hx - 230, hy - 220)], (110, 80, 50), 12); c.circ(hx - 260, hy - 250, 70, (220, 220, 220, 120))
    rabbit(c, hx - 270, hy - 200, 0.55, -1, 1, T, ears=0.3 * math.sin(T * 7))
    for i in range(3):
        q = (T * 1.2 + i / 3) % 1; rabbit(c, 1100 - q * 500, 1900 - 20 * i, 0.7, -1, i + 2, T, hop=(T * 2.6 + i * 0.4) % 1)
    im.alpha_composite(c.out()); o = cam(im, t, d, "pull", (600, 1300)); lab(o, "CHIEF OF STAFF", T - w(25) + 0.1, ("STAFF",))
    return wrap(o, t, T, d=-1)
def cage_wall(c, T, rows, cols, s, y0=420):
    for j in range(rows):
        for i in range(cols):
            x = 1080 * (i + 0.5) / cols; y = y0 + j * 175 * s / 0.8; cage(c, x, y, s, 0, bunny=(i + j) % 5, T=T + i * 0.3)
def s_hundreds(t, d, T):
    im = vgrad((130, 100, 70), (90, 70, 50)); c = Cv(); cage_wall(c, T, 9, 5, 0.95, 380); im.alpha_composite(c.out())
    o = cam(im, t, d, "crash", (540, 1000)); stamp(o, "HUNDREDS", T - w(32), 540, 1000, size=120)
    return wrap(o, t, T, d=1)
def s_thousands(t, d, T):
    im = vgrad((130, 100, 70), (90, 70, 50)); c = Cv(); cage_wall(c, T, 20, 10, 0.45, 120); im.alpha_composite(c.out())
    o = cam(im, t, d, "pull", (540, 960)); stamp(o, "THOUSANDS?", T - w(34), 540, 1000, size=110, rot=6)
    return wrap(o, t, T, d=-1)
def s_sun(t, d, T):   # POV: warm sun
    im = MEADOW.copy(); c = Cv()
    for a in range(0, 360, 20):
        aa = math.radians(a + T * 10); c.line([(860 + math.cos(aa) * 130, 420 + math.sin(aa) * 130), (860 + math.cos(aa) * 220, 420 + math.sin(aa) * 220)], (255, 240, 170, 200), 14)
    pov_hands(c, T, col=EMP_COL[0], spread=0.9, lift=60)
    im.alpha_composite(c.out()); o = cam(im, t, d, "tilt_up", (700, 900)); lens = o
    lab(lens, "WARM SUN", T - w(37) + 0.1, ("SUN",))
    return wrap(lens, t, T, bloom=0.45, d=1)
def s_grass(t, d, T):   # low angle: boots in wet grass
    im = vgrad((150, 200, 240), (200, 230, 240)); c = Cv(); c.rect(0, 1100, W, H, (90, 160, 70)); rr = np.random.default_rng(7)
    for i in range(140):
        x = rr.uniform(-40, W + 40); y = rr.uniform(1100, H); hgt = rr.uniform(80, 260) * (0.5 + (y - 1100) / 820)
        c.line([(x, y), (x + 20 * math.sin(T * 1.5 + i), y - hgt)], (60 + (i % 3) * 15, 140, 60), 10)
    for k, x in enumerate((300, 760)):   # two big boots stepping
        lift_ = 60 * max(0, math.sin(T * 4 + k * math.pi)); c.rect(x - 100, -40, x + 20, 760 - lift_, (230, 230, 226), 20); c.rect(x - 110, 700 - lift_, x + 30, 1480 - lift_, (24, 24, 30), 30); c.ell(x - 150, 1400 - lift_, x + 170, 1560 - lift_, (24, 24, 30))
    for i in range(40): x = rr.uniform(0, W); y = rr.uniform(1150, H); c.circ(x, y, 9, (230, 245, 255, 220)); c.circ(x - 3, y - 3, 3, WHITE)
    im.alpha_composite(c.out()); o = cam(im, t, d, "pan_l", (540, 1300))
    lab(o, "WET GRASS", T - w(39) + 0.1, ("WET",))
    return wrap(o, t, T, d=-1)
def s_guns(t, d, T):
    im = MEADOW.copy(); c = Cv(); k = ease(clamp(t / 0.5))
    for i, x in enumerate((200, 540, 880)):
        r = soldier(c, T, x, 1880 - (i == 1) * 40, 0.95, i, handR=(150, lerp(40, 160, k)), handL=(110, lerp(10, 120, k)), look=(1, -0.1), mouth="flat")
        hx, hy = r.hand_pos; a = lerp(0.5, 1.2, k)
        c.line([(hx - 120 * math.cos(a), hy + 120 * math.sin(a)), (hx + 220 * math.cos(a), hy - 220 * math.sin(a))], (80, 54, 36), 14)
    im.alpha_composite(c.out()); o = cam(im, t, d, "push", (540, 1350)); lab(o, "GUNS READY", T - w(41) + 0.1, ("READY",))
    return wrap(o, t, T, d=1)
def s_cages(t, d, T):   # POV: the cage swings open (zoom-through into it)
    im = MEADOW.copy(); c = Cv(); k = ease(clamp((T - w(45)) / 0.5))
    cage(c, 540, 1500, 2.6, open_k=k, bunny=0, T=T)
    pov_hands(c, T, col=STAFF_COL[0], spread=1.05, lift=-60, grip=True)
    im.alpha_composite(c.out()); o = cam(im, t, d, "push", (560, 1230), amt=0.5)
    o = zoom_through(o, t, d, pt_out=(600, 1250)); lab(o, "THE CAGES OPEN", T - w(44) + 0.1, ("OPEN",))
    return wrap(o, t, T, d=-1)
def s_stay(t, d, T):   # the rabbits don't run away
    im = MEADOW.copy(); c = Cv()
    for i in range(7): rabbit(c, 80 + i * 150, 1700 + (i % 2) * 90, 0.9, -1, i, T, look=(-1, -0.3), ears=0.1 * math.sin(T * 4 + i))
    r = emperor(c, T, 950, 1500, 0.6, face=-1, look=(-1, 0.2), mouth="flat", brow=0.6, handR=(90, 130), handL=(-60, 30))
    im.alpha_composite(c.out()); o = zoom_through(cam(im, t, d, "pan_r", (540, 1500)), t, d, pt_in=(540, 1600))
    if T > w(50): stamp(o, "?", T - w(50), 300, 1300, size=140, rot=-4)
    lab(o, "THEY DON'T RUN AWAY", T - w(50) + 0.1, ("DON'T",))
    return wrap(o, t, T, d=1)
def s_charge(t, d, T):   # they run straight at him (toward camera)
    im = MEADOW.copy(); c = Cv()
    rr = np.random.default_rng(11); B = []
    for i in range(26):
        z = (rr.uniform() + T * 0.9) % 1; B.append((z, rr.uniform(-1, 1), i))
    for z, u, i in sorted(B):
        s_ = 0.25 + 1.6 * z * z; x = 540 + u * (200 + 600 * z); y = 1350 + 650 * z
        rabbit(c, x, y, s_, 1 if u < 0 else -1, i, T, hop=(T * 3 + i * 0.37) % 1, look=(0, 0.3), mouth=True)
    im.alpha_composite(c.out()); o = cam(im, t, d, "crash", (540, 1400), amt=0.6)
    o = zoom(o, 1.0, shake=10, T=T); speedlines(o, T, 30, cx=540, cy=1300)
    lab(o, "STRAIGHT AT HIM", T - w(55) + 0.1, ("HIM",))
    return wrap(o, t, T, d=1)
def s_boots(t, d, T):   # they swarm his boots
    im = vgrad((150, 200, 240), (200, 230, 240)); c = Cv(); c.rect(0, 1250, W, H, (96, 170, 74))
    for x in (380, 720):
        c.rect(x - 90, 200, x + 90, 1500, (230, 230, 226), 30); c.rect(x - 110, 1050, x + 110, 1640, (24, 24, 30), 40); c.ell(x - 150, 1560, x + 200, 1720, (24, 24, 30))
    for i in range(16):
        a = i * 0.6 + T; x = 540 + math.cos(a) * (280 + 60 * (i % 3)); y = 1750 + (i % 4) * 50
        rabbit(c, x, y, 0.75, 1 if math.sin(a) > 0 else -1, i, T, hop=(T * 3 + i * 0.29) % 1, look=(0, -0.8))
    for i, (x, y) in enumerate(((300, 1350), (760, 1420))): rabbit(c, x, y, 0.65, 1 if i else -1, i + 2, T, look=(0, -1), ears=0.2 * math.sin(T * 6 + i))
    im.alpha_composite(c.out()); o = cam(im, t, d, "dutch", (540, 1300), amt=0.7); lab(o, "THEY SWARM HIS BOOTS", T - w(59) + 0.1, ("SWARM",))
    return wrap(o, t, T, d=-1)
def s_climb(t, d, T):   # climb up his legs
    im = MEADOW.copy(); c = Cv()
    swarm(c, T, 18, -100, 1180, 1660, 1950, 0.5, 0.85, 1, 1.4, seed=8)
    r = emperor(c, T, 540, 1820, 1.25, draw=False, look=(0, 1), mouth="open", mouth_k=1.4, brow=1.0)
    r.handR = (150, 30 + 40 * math.sin(T * 9)); r.handL = (-150, 40 + 40 * math.sin(T * 9 + 1)); r.handshapeR = r.handshapeL = "open"; r.footR = (40, 40 * max(0, math.sin(T * 8))); r.footL = (-40, 40 * max(0, math.sin(T * 8 + 3)))
    r.draw(c); epaulettes(c, r); bicorne(c, r)
    k = clamp((T - w(62)) / 1.0)
    for i in range(5):
        side = -1 if i % 2 else 1; hgt = 40 + (60 + i * 45) * k
        lx, ly = r.P(side * 30, hgt); rabbit(c, lx - side * 40, ly + 60, 0.5, side, i, T, look=(0, -1), ears=0.2 * math.sin(T * 7 + i))
    im.alpha_composite(c.out()); o = cam(im, t, d, "tilt_up", (540, 1300))
    lab(o, "UP HIS LEGS", T - w(62) + 0.1, ("LEGS",))
    return wrap(o, t, T, d=1)
def s_coming(t, d, T):   # close-up: and keep coming
    o = MEADOW.copy(); cu = closeup(T, x=540, y=1100, s=4.2, outfit="coat", col=EMP_COL, look=(0, 0.9), mouth="open", mouth_k=1.5, brow=1.0)
    o.alpha_composite(cu); c = Cv()
    r = Rig(x=540, fy=1100 + 640 * 4.2, s=4.2, face=1); bicorne(c, r)
    for i in range(9):
        q = (T * 0.8 + i / 9) % 1; rabbit(c, 40 + i * 125, 1960 - 120 * q, 0.9, 1 if i % 2 else -1, i, T, look=(0, -1), ears=0.2 * math.sin(T * 5 + i))
    o.alpha_composite(c.out()); o = cam(o, t, d, "push", (540, 1000), amt=0.4); o = zoom(o, 1.0, shake=6, T=T)
    lab(o, "AND KEEP COMING", T - w(67) + 0.1, ("COMING",))
    return wrap(o, t, T, d=-1)
def s_whips(t, d, T):
    im = MEADOW.copy(); c = Cv()
    for i, x in enumerate((230, 850)):
        sw = math.sin(T * 7 + i * 2); r = soldier(c, T, x, 1700, 0.95, i, face=1 if i == 0 else -1, look=(1 if i == 0 else -1, 0.3), mouth="open", handR=(120, 160 + 90 * sw), handL=(-80, 40))
        hx, hy = r.hand_pos; f_ = r.face
        pts = bezier((hx, hy), (hx + f_ * 260, hy - 200 * sw), (hx + f_ * 380, hy + 120 - 160 * sw), 14); c.line(pts, (60, 40, 30), 7)
        if sw > 0.7: c.text(pts[-1][0], pts[-1][1] - 50, "CRACK!", 40, WHITE, heavy=True)
    for i in range(10):
        q = (T * 1.6 + i / 10) % 1; x = 120 + i * 90 + 30 * math.sin(i); rabbit(c, x, 1900 - 40 * (i % 3), 0.75, 1 if i % 2 else -1, i, T, hop=q)
    im.alpha_composite(c.out()); o = cam(im, t, d, "pan_l", (540, 1400)); lab(o, "WHIPS DON'T WORK", T - w(69) + 0.1, ("DON'T",))
    return wrap(o, t, T, d=1)
def s_sprint(t, d, T):   # the emperor sprints for his carriage
    im = MEADOW.copy(); c = Cv(); u = clamp(t / d)
    carriage(c, 940, 1750, 0.8, door=1.0)
    r = emperor(c, T, lerp(260, 580, u), 1850, 1.0, draw=False, look=(1, 0), mouth="open", brow=1.0); run_pose(r, T * 1.2); r.look = (1, 0)
    r.draw(c); epaulettes(c, r); bicorne(c, r)
    swarm(c, T, 16, -200, r.x - 160, 1700, 1960, 0.5, 0.85, 1, 1.6, seed=12, drift=0)
    im.alpha_composite(c.out()); o = cam(im, t, d, "pan_r", (540, 1400)); speedlines(o, T, 16, cx=1000, cy=1300)
    lab(o, "HE SPRINTS FOR IT", T - w(74) + 0.1, ("SPRINTS",))
    return wrap(o, t, T, d=-1)
def s_jumpin(t, d, T):   # some rabbits jump in after him
    im = MEADOW.copy(); c = Cv()
    carriage(c, 560, 1760, 1.35, door=1.0)
    inside = Cv(); sc = 1.35
    emperor(inside, T, 585, 1760 - 170 * sc + 6, 0.5, face=-1, look=(-1, 0.3), mouth="open", mouth_k=1.3, brow=1.0, handR=(90, 150), handL=(-30, 60), handshapeR="open")
    lay = inside.out(); m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rounded_rectangle([560 - 90 * sc, 1760 - 440 * sc - 400, 560 + 90 * sc, 1760 - 170 * sc], 10, fill=255)
    lay.putalpha(ImageChops.multiply(lay.split()[3], m))
    im.alpha_composite(c.out()); im.alpha_composite(lay); c = Cv()
    for i in range(5):
        q = ((T - w(80) + 0.4) * 1.1 + i / 5) % 1
        x0, y0 = 40 + i * 60, 1940; x1, y1 = 470, 1760 - 190 * sc
        x = lerp(x0, x1, q); y = lerp(y0, y1, q) - 260 * math.sin(math.pi * q)
        if q < 0.9: rabbit(c, x, y, 0.7, 1, i, T, hop=0.5, ears=-0.3)
    im.alpha_composite(c.out()); o = cam(im, t, d, "crash", (560, 1350), amt=0.4)
    lab(o, "THEY JUMP IN AFTER HIM", T - w(81) + 0.1, ("JUMP", "IN"))
    return wrap(o, t, T, d=1)
def s_twist(t, d, T):   # close-up: "The twist?"
    o = vgrad((250, 210, 120), (240, 160, 90)); cu = closeup(T, x=540, y=1150, s=4.6, outfit="coat", col=EMP_COL, look=(0.6, -0.6), mouth="flat", brow=-0.8)
    o.alpha_composite(cu); c = Cv(); r = Rig(x=540, fy=1150 + 640 * 4.6, s=4.6, face=1); bicorne(c, r); o.alpha_composite(c.out())
    o = cam(o, t, d, "dutch", (540, 1100), amt=0.5); stamp(o, "THE TWIST", T - w(86), 540, 1640, col=RED, size=110, rot=-6)
    return wrap(o, t, T, d=-1)
def s_quill(t, d, T):   # one of his generals wrote
    im = vgrad((70, 50, 40), (40, 28, 22)); c = Cv()
    c.rect(0, 1350, W, H, (120, 80, 50)); c.rect(220, 1180, 860, 1420, (240, 228, 196), 8)
    for k in range(5): c.line([(260, 1220 + k * 36), (260 + min(560, max(0, (t * 400) - k * 200)), 1220 + k * 36)], (40, 40, 60), 5)
    c.circ(940, 1080, 26, (255, 200, 90)); c.rect(928, 1100, 952, 1300, (240, 236, 220), 6); c.circ(940, 1060, 70, (255, 200, 90, 50))
    r = Rig(x=440, fy=1900, s=1.15, face=1, outfit="coat", col=((90, 60, 110), (70, 46, 86)), look=(0.6, 0.9), mouth="smirk", hat="police", hat_col=(30, 30, 40), handR=(160, 420 + 20 * math.sin(T * 12)), handL=(60, 400))
    r.blink = blink(T, 0.2); r.draw(c); hx, hy = r.hand_pos; c.line([(hx, hy), (hx + 40, hy - 130)], (250, 250, 250), 10)
    im.alpha_composite(c.out()); o = cam(im, t, d, "push", (600, 1250)); lab(o, "A GENERAL WROTE IT DOWN", T - w(90) + 0.1, ("WROTE",))
    return wrap(o, t, T, d=1, lut=LUT_NIGHT, bloom=0.4)
def s_farmer(t, d, T):   # tame, bought from farmers
    im = vgrad((150, 200, 240), (230, 220, 190)); c = Cv(); c.rect(0, 1450, W, H, (150, 120, 80))
    c.rect(40, 900, 420, 1450, (170, 60, 50), 10); c.poly([(20, 900), (230, 700), (440, 900)], (120, 40, 36))   # barn
    c.rect(150, 1150, 310, 1450, (90, 40, 30))
    r = Rig(x=640, fy=1820, s=1.05, face=-1, outfit="coat", col=((80, 112, 164), (60, 86, 130)), hat="straw", look=(-1, -0.2), mouth="grin", handR=(120, 180), handL=(40, 120)); r.blink = blink(T, 0.4); r.draw(c)
    hx, hy = r.hand_pos; rabbit(c, hx - 60, hy + 40, 0.7, -1, 0, T, look=(-1, 0))
    s2 = staff(c, T, 260, 1880, 0.9, face=1, look=(1, -0.2), handR=(130, 170)); h2 = s2.hand_pos
    for k in range(3): c.circ(h2[0] + 30, h2[1] - 20 - k * 16 - 10 * math.sin(T * 6 + k), 18, GOLD)
    for i in range(4): rabbit(c, 700 + i * 110, 1930, 0.55, -1, i + 1, T, look=(-1, -0.4), ears=0.15 * math.sin(T * 5 + i))
    im.alpha_composite(c.out()); o = cam(im, t, d, "pan_l", (540, 1400)); lab(o, "TAME, FROM FARMERS", T - w(95) + 0.1, ("TAME",))
    return wrap(o, t, T, d=-1)
def s_dinner(t, d, T):   # they thought he was bringing dinner
    im = MEADOW.copy(); c = Cv()
    r = emperor(c, T, 840, 1900, 0.75, face=-1, look=(-1, 0.4), mouth="open", brow=0.8, handR=(60, 60), handL=(-60, 40))
    rabbit(c, 330, 1880, 1.6, 1, 0, T, look=(1, -0.6), ears=0.08 * math.sin(T * 3))
    k = popk(T, w(100)); bx, by = 330, 1050
    if k:
        c.circ(470, 1520, 22 * min(1, k), WHITE); c.circ(430, 1400, 34 * min(1, k), WHITE)
        c.ell(bx - 300 * min(1, k), by - 220 * min(1, k), bx + 300 * min(1, k), by + 220 * min(1, k), WHITE)
        if k > 0.6:   # carrots and lettuce inside the thought
            for i, dx in enumerate((-150, 0, 150)):
                cx_, cy_ = bx + dx, by + 30; c.poly([(cx_ - 30, cy_ - 80), (cx_ + 30, cy_ - 80), (cx_, cy_ + 110)], (240, 130, 40)); c.ell(cx_ - 40, cy_ - 150, cx_ + 40, cy_ - 70, (80, 170, 70))
    im.alpha_composite(c.out()); o = cam(im, t, d, "push", (420, 1200), amt=0.6)
    o = zoom_through(o, t, d, pt_out=(330, 1050)); lab(o, "HE BROUGHT DINNER?", T - w(101) + 0.1, ("DINNER?",))
    return wrap(o, t, T, d=1)
def s_kings(t, d, T):   # he'd beaten kings and whole armies
    im = PARCH.copy(); c = Cv(); k = clamp((T - w(108)) / 1.2)
    for i, x in enumerate((180, 540, 900)):   # toppling crowns
        a = ease(clamp(k * 1.6 - i * 0.25)) * 0.35 * (1 if i != 1 else -1); cx, cy = x, 1600 + 40 * abs(a)
        pts = [(-130, 0), (-130, -150), (-65, -65), (0, -180), (65, -65), (130, -150), (130, 0)]
        c.poly([(cx + px * math.cos(a) - py * math.sin(a), cy + px * math.sin(a) + py * math.cos(a)) for px, py in pts], GOLD)
        RT = lambda px, py: (cx + px * math.cos(a) - py * math.sin(a), cy + px * math.sin(a) + py * math.cos(a))
        c.poly([RT(-130, 0), RT(130, 0), RT(130, -40), RT(-130, -40)], (220, 160, 40))
        for gx in (-70, 0, 70): c.circ(*RT(gx, -20), 14, (RED, (60, 120, 220), RED)[(gx // 70) + 1])
    for i in range(8):   # tiny armies of flags falling over
        x = 80 + i * 130; a = ease(clamp((T - w(110)) * 2 - i * 0.1)) * 1.4
        c.line([(x, 1900), (x + 160 * math.sin(a), 1900 - 160 * math.cos(a))], (90, 60, 40), 8)
    c.ell(260, 1380, 820, 1470, (150, 110, 70)); c.rect(300, 1420, 780, 1450, (120, 86, 54))
    r = emperor(c, T, 540, 1420, 0.85, mouth="grin", look=(1, -0.2), handR=(60, 120), handL=(-60, 120), handshapeR="open")
    im.alpha_composite(c.out()); o = zoom_through(cam(im, t, d, "pull", (540, 1300)), t, d, pt_in=(540, 1000))
    lab(o, "HE BEAT KINGS AND ARMIES", T - w(107) + 0.1, ("KINGS", "ARMIES"), 56)
    return wrap(o, t, T, d=-1)

SH = [(0, s_hook), (w(10) - .1, s_year), (w(14) - .1, s_war), (w(19) - .1, s_party), (w(24) - .1, s_staff), (w(32) - .1, s_hundreds), (w(33) - .1, s_thousands),
      (w(35) - .1, s_sun), (w(39) - .1, s_grass), (w(41) - .1, s_guns), (w(43) - .1, s_cages), (w(47) - .1, s_stay), (w(53) - .1, s_charge), (w(58) - .1, s_boots),
      (w(62) - .1, s_climb), (w(66) - .1, s_coming), (w(69) - .1, s_whips), (w(72) - .1, s_sprint), (w(78) - .1, s_jumpin), (w(85) - .1, s_twist),
      (w(87) - .1, s_quill), (w(95) - .1, s_farmer), (w(99) - .1, s_dinner), (w(106) - .1, s_kings), (LOOP0, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((540, 960)).save(f"{JOB}/st_{T:05.2f}.png")
        sys.exit()
    if mode == "sheet":
        ts = []
        for i, (a, fn) in enumerate(SH):
            b = SH[i + 1][0] if i + 1 < len(SH) else END
            ts += [a + 0.35, b - 0.12] if b - a > 1.8 else [a + (b - a) * 0.6]
        ts = [0.0] + ts[1:] + [END - 1 / FPS]
        cols = 8; rows = math.ceil(len(ts) / cols); tw, th = 240, 427
        sheet = Image.new("RGB", (cols * tw, rows * (th + 28)), (255, 255, 255)); ds = ImageDraw.Draw(sheet)
        for j, T in enumerate(ts):
            im = frame(T).resize((tw, th)); x, y = (j % cols) * tw, (j // cols) * (th + 28); sheet.paste(im, (x, y)); ds.text((x + tw / 2, y + th + 14), f"{T:.2f}s", font=F(18, True), fill=(20, 20, 30), anchor="mm")
        sheet.save(f"{JOB}/review.png"); print(len(ts), "stills"); sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/watchlumo-studio/engine/lib"); from sfx import whoosh, pop, ding, place, write, SR
    def thud():
        n = int(0.35 * SR); tt = np.arange(n) / SR; return np.sin(2 * math.pi * (70 - 30 * tt) * tt) * np.exp(-tt * 14) * 0.9
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:]: place(fx, a - 0.16, whoosh(), 0.2)
    for i in [14, 20, 25, 37, 39, 41, 44, 50, 55, 59, 62, 67, 69, 74, 81, 90, 95, 101, 107]: place(fx, w(i), pop(), 0.24)
    for i in [11, 86, 100]: place(fx, w(i), ding(1320, 1.0, 0.45), 0.55)
    for i in [32, 34, 54, 77]: place(fx, w(i), thud(), 0.5)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{JOB}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
