"""Style 3.1: Why yawns are contagious (loop). Usage: python3 yawn3.py still T.. | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import inset, thud
OUT = "/home/claude/v3/yawn3"
WD = json.load(open("/home/claude/v19/words.json"))
def w(i): return WD[i][1]
blink = M.blink; stamp = M.stamp
END = 30.39
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0
def yk(T, t0, dur=1.4):
    """yawn envelope 0..1..0 starting at t0"""
    if T < t0 or T > t0 + dur: return 0.0
    q = (T - t0) / dur; return ease(min(1, q / 0.35)) * (1 - ease((q - 0.7) / 0.3))
def lerp_t(a, b, k): return (lerp(a[0], b[0], k), lerp(a[1], b[1], k))
def yawn_pose(r, k, arms=True, wide=2.5):
    if k <= 0.02: return r
    r.mouth = "open"; r.mouth_k = 1 + 1.7 * k; r.blink = max(r.blink, 0.92 * ease(k * 1.3)); r.squash = 1 + 0.05 * k; r.look = (0, -0.4)
    if arms:
        a = 0.12 + (wide - 0.12) * ease(min(1, k * 1.2)); L = 232
        r.handR = (L * math.sin(a), L * math.cos(a)); r.handL = (-L * math.sin(a), L * math.cos(a))
    return r
def navy():
    yy, xx = np.mgrid[0:H, 0:W]; g = np.clip(1 - np.sqrt(((xx - 540) / 900) ** 2 + ((yy - 1000) / 1300) ** 2), 0, 1)
    return Image.fromarray(np.stack([14 + 30 * g, 20 + 40 * g, 50 + 70 * g], -1).astype(np.uint8)).convert("RGBA")
NAVY = navy()
def vgrad(a, b):
    k = np.linspace(0, 1, H)[:, None]; arr = (np.array(a) * (1 - k) + np.array(b) * k)[:, None, :] * np.ones((1, W, 1)); return Image.fromarray(arr.astype(np.uint8)).convert("RGBA")

# ---------------- bedroom ----------------
def build_bed():
    im = vgrad((206, 186, 214), (176, 150, 186)); c = Cv()
    c.rect(640, 380, 1000, 860, (230, 220, 200), 10); c.rect(660, 400, 980, 840, (40, 48, 86), 6)          # window (night, no stars)
    c.rect(810, 400, 830, 840, (230, 220, 200)); c.rect(660, 610, 980, 630, (230, 220, 200))
    c.rect(600, 360, 700, 900, (150, 70, 90), 30); c.rect(940, 360, 1040, 900, (150, 70, 90), 30)          # curtains
    c.rect(60, 980, 1020, 1420, (110, 80, 120), 40); c.rect(90, 1010, 990, 1400, (126, 94, 138), 30)        # headboard
    c.rect(30, 1300, 1050, 1560, (240, 236, 245), 30); c.rect(30, 1420, 1050, 1580, (90, 120, 190), 26)     # bed
    c.rect(0, 1580, W, H, (120, 92, 80))
    for y in range(1600, H, 70): c.line([(0, y), (W, y)], (108, 82, 72), 4)
    c.rect(170, 560, 370, 760, (250, 248, 240), 100); c.text(270, 660, "11:58", 50, (200, 60, 60), heavy=True)  # clock
    im.alpha_composite(c.out())
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); d.ellipse([-260, 700, 460, 1400], fill=(255, 220, 150, 60))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(80))); return im
BED = build_bed()
def lamp(c):
    c.rect(-10, 1180, 140, 1600, (150, 110, 80), 10); c.rect(40, 1000, 70, 1180, (60, 60, 70)); c.poly([(-10, 1010), (120, 1010), (90, 900), (20, 900)], (250, 214, 140))
def me_at(T, k, look=(0, 0), mouth="smile"):
    r = Rig(x=540, fy=1800, s=1.45, face=1, look=look, mouth=mouth, handR=(30, 236), handL=(-30, 236)); r.blink = blink(T); return yawn_pose(r, k)
def bedroom(T, k, look=(0, 0), mouth="smile", z=1.18, label=None, conf=0.0):
    out = BED.copy()
    if conf > 0:
        d = ImageDraw.Draw(out); rr = np.random.default_rng(3)
        for i in range(70):
            x0 = rr.uniform(0, W); y = rr.uniform(-1800, -100) + conf * rr.uniform(1800, 2600)
            x = x0 + 40 * math.sin(conf * 6 + i); col = [RED, GOLD, (90, 170, 240), (110, 200, 120), WHITE][i % 5]
            a = rr.uniform(0, 6.28) + conf * 8; L = 16
            d.line([(x - L * math.cos(a), y - L * math.sin(a)), (x + L * math.cos(a), y + L * math.sin(a))], fill=col, width=12)
    c = Cv(); lamp(c); me_at(T, k, look, mouth).draw(c); out.alpha_composite(c.out())
    o = zoom(out, z, 540, 1180)
    return o
# loop: hook frame 0 == end frame
LOOPL = END - w(98)                       # label age at frame 0
def loop_state(T):
    """yawn amount for the loop section: falling at start, rising at end"""
    if T < 2: return 1 - ease(T / 1.1)
    return ease((T - (END - 1.0)) / 1.0)
def s_hook(t, d, T):
    o = bedroom(T, loop_state(T), look=(0.0, 0.1), z=lerp(1.18, 1.24, t / d))
    kinetic(o, "YOU'RE GOING TO YAWN", T + LOOPL, 230, 74, red=("YAWN",))
    return finish(o, T)

# ---------------- chain (contagious) ----------------
CH = [((220, 90, 80), (190, 70, 60)), ((80, 160, 110), (60, 130, 90)), HOODIE, ((230, 170, 60), (200, 140, 40)), ((150, 100, 200), (120, 80, 170))]
def s_chain(t, d, T):
    im = NAVY.copy(); c = Cv(); t0 = w(9) - 0.2
    for i, col in enumerate(CH[:4]):
        x = 150 + i * 260; r = Rig(x=x, fy=1640 + (i % 2) * 150, s=0.88, face=1 if i < 2 else -1, col=col, look=(1 if i < 2 else -1, 0)); r.s = 0.95 if i % 2 == 0 else 0.85; r.blink = blink(T, i * 0.7)
        if i == 2: r.hair = None
        yawn_pose(r, yk(T, t0 + i * 0.32, 1.3), wide=2.95); r.draw(c)
    im.alpha_composite(c.out())
    o = zoom(im, 1.02 + 0.04 * t, 540, 1200)
    kinetic(o, "YAWNS ARE CONTAGIOUS", T - (w(9) - 0.1), 230, 70, red=("CONTAGIOUS",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.8)

# ---------------- triggers: see / hear / read ----------------
def eye_icon(im_, d_, x, y, r):
    d2 = ImageDraw.Draw(im_); d2.ellipse([x - r * 0.7, y - r * 0.38, x + r * 0.7, y + r * 0.38], fill=WHITE); d2.ellipse([x - r * 0.3, y - r * 0.3, x + r * 0.3, y + r * 0.3], fill=(60, 120, 220)); d2.ellipse([x - r * 0.14, y - r * 0.14, x + r * 0.14, y + r * 0.14], fill=INK)
def ear_icon(im_, d_, x, y, r):
    d2 = ImageDraw.Draw(im_); d2.ellipse([x - r * 0.4, y - r * 0.6, x + r * 0.4, y + r * 0.6], fill=(240, 190, 160)); d2.arc([x - r * 0.24, y - r * 0.4, x + r * 0.24, y + r * 0.35], 180, 60, fill=(190, 130, 110), width=int(r * 0.09))
    for k in range(3): d2.arc([x - r * (0.55 + k * 0.17), y - r * (0.55 + k * 0.17), x + r * (0.55 + k * 0.17), y + r * (0.55 + k * 0.17)], 120, 240, fill=WHITE, width=int(r * 0.05))
def word_icon(im_, d_, x, y, r):
    d2 = ImageDraw.Draw(im_); d2.rounded_rectangle([x - r * 0.75, y - r * 0.42, x + r * 0.75, y + r * 0.42], radius=int(r * 0.12), fill=(250, 248, 240)); d2.text((x, y), "yawn", font=F(int(r * 0.42), True), fill=INK, anchor="mm")
def s_trig(t, d, T):
    im = NAVY.copy(); c = Cv(); ts = w(22)
    r = Rig(x=540, fy=1960, s=1.35, face=1, look=(0, -0.6), mouth="flat"); r.blink = blink(T); yawn_pose(r, yk(T, ts - 0.1, 1.6)); r.draw(c); im.alpha_composite(c.out())
    o = zoom(im, 1.0 + 0.03 * t, 540, 1100)
    for i, (tt, fn, lab) in enumerate(((w(13), eye_icon, "SEE"), (w(15), ear_icon, "HEAR"), (w(19), word_icon, "READ"))):
        x = 200 + i * 340; k = popk(T, tt - 0.05)
        inset(o, x, 560, 140, k, fn, bg=(40, 60, 110))
        if k > 0.5: ImageDraw.Draw(o).text((x, 760), lab, font=F(54, True), fill=WHITE, anchor="mm")
    if T < ts: kinetic(o, "ALL IT TAKES IS...", T - (w(13) - 0.1), 230, 70, red=())
    else: kinetic(o, "AND YOU'RE OFF", T - ts, 230, 76, red=("OFF",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.8)

# ---------------- scientist ----------------
def build_lab():
    im = vgrad((214, 226, 236), (190, 204, 218)); c = Cv()
    c.rect(80, 380, 1000, 1000, (200, 200, 205), 14); c.rect(96, 396, 984, 984, (250, 250, 252), 8)
    c.rect(0, 1540, W, H, (150, 160, 175))
    im.alpha_composite(c.out()); return im
LAB = build_lab()
def s_sci(t, d, T):
    out = LAB.copy(); c = Cv()
    # board: doodle face yawning + question marks
    c.circ(340, 690, 150, (40, 40, 50)); c.circ(300, 650, 16, WHITE); c.circ(380, 650, 16, WHITE); c.ell(300, 700, 380, 800, WHITE)
    c.line([(560, 560), (900, 560)], (60, 120, 220), 8); c.line([(560, 640), (840, 640)], (60, 120, 220), 8); c.line([(560, 720), (880, 720)], (60, 120, 220), 8)
    r = Rig(x=780, fy=1860, s=1.45, face=-1, outfit="labcoat", look=(1, -0.3), mouth="frown", brow=0.6,
            handR=(185, -135), handshapeR="point", handL=(-20, 236)); r.blink = blink(T, 1)
    r.draw(c); out.alpha_composite(c.out())
    d_ = ImageDraw.Draw(out)
    for k, (x, y, sz) in enumerate(((880, 690, 110), (990, 760, 90), (760, 740, 70))):
        kk = popk(T, w(28) + k * 0.18)
        if kk: d_.text((x, y), "?", font=F(int(sz * min(1.05, kk)), True), fill=RED, anchor="mm", stroke_width=6, stroke_fill=WHITE)
    o = zoom(out, keyed(t, [(0, 1.0), (d, 1.06)]), 540, 1100)
    kinetic(o, "SCIENTISTS DON'T KNOW WHY", T - (w(26) - 0.1), 230, 58, red=("WHY",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)

# ---------------- empathy ----------------
def build_cafe():
    im = vgrad((246, 222, 190), (230, 200, 166)); c = Cv()
    c.rect(0, 1560, W, H, (170, 120, 84))
    for x in range(-40, W, 260): c.rect(x, 420, x + 200, 900, (220, 190, 150), 18)
    c.rect(330, 1360, 750, 1400, (120, 80, 56), 10); c.rect(520, 1400, 560, 1700, (100, 66, 46))
    im.alpha_composite(c.out()); return im
CAFE = build_cafe()
def heart(d_, x, y, r, col=RED, a=255):
    d_.ellipse([x - r, y - r * 0.8, x, y + r * 0.2], fill=col + (a,)); d_.ellipse([x, y - r * 0.8, x + r, y + r * 0.2], fill=col + (a,)); d_.polygon([(x - r * 0.95, y - r * 0.15), (x + r * 0.95, y - r * 0.15), (x, y + r)], fill=col + (a,))
def s_emp(t, d, T):
    out = CAFE.copy(); c = Cv(); ta, tb = w(38) - 0.2, w(38) + 0.9
    a = Rig(x=230, fy=1760, s=1.15, face=1, look=(1, 0), col=((220, 90, 80), (190, 70, 60)), hair="puff"); a.blink = blink(T); yawn_pose(a, yk(T, ta, 1.5), wide=2.75)
    b = Rig(x=850, fy=1760, s=1.15, face=-1, look=(1, 0)); b.blink = blink(T, 1.3); yawn_pose(b, yk(T, tb, 1.5), wide=2.75)
    if T > w(45) and T < w(45) + 2.6: yawn_pose(b, yk(T, w(45), 1.6), wide=2.75)
    a.draw(c); b.draw(c); out.alpha_composite(c.out())
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    if T > w(44) - 0.2:
        k = popk(T, w(44) - 0.2); q = (T * 1.2) % 1
        for i in range(5):
            x = lerp(330, 750, (i / 5 + q) % 1); dl.ellipse([x - 9, 940 - 9, x + 9, 940 + 9], fill=(255, 255, 255, 200))
        heart(dl, 540, 840, 80 * min(1.05, k))
    out.alpha_composite(lay)
    o = zoom(out, keyed(t, [(0, 1.0), (d, 1.06)]), 540, 1200)
    if T > w(53): stamp(o, "FEEL WHAT OTHERS FEEL", T - w(53), 540, 560, size=56, rot=-5)
    if T < w(45): kinetic(o, "LINKED TO EMPATHY", T - (w(37) - 0.1), 230, 72, red=("EMPATHY",))
    else: kinetic(o, "CATCH MORE YAWNS...", T - w(45), 230, 72, red=("MORE",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)

# ---------------- dogs ----------------
def build_park():
    im = vgrad((150, 200, 240), (200, 226, 240)); c = Cv()
    for x, y, r in ((160, 900, 200), (900, 860, 240), (540, 960, 160)): c.circ(x, y, r, (90, 160, 90))
    c.rect(0, 1100, W, H, (120, 180, 90)); c.rect(0, 1100, W, 1140, (100, 160, 76))
    im.alpha_composite(c.out()); return im
PARK = build_park()
DOGC = (196, 140, 86); DOGD = (150, 100, 60)
def dog(c, x, y, s, f, T, yawn=0.0, wag=1.0):
    P = lambda u, v: (x + u * f * s, y + v * s)
    tw = math.sin(T * 14) * 30 * wag
    c.line([P(-150, -150), P(-210, -230 + tw * 0.4), P(-230 + tw * 0.3, -280)], DOGC, 26 * s)
    for u in (-110, -60, 70, 120): c.line([P(u, -120), P(u + 6, 0)], DOGD if u in (-60, 120) else DOGC, 34 * s)
    c.ell(*P(-170, -230), *P(170, -90), DOGC) if f > 0 else c.ell(x - 170 * s, y - 230 * s, x + 170 * s, y - 90 * s, DOGC)
    hx, hy = P(160, -300); hy -= 20 * yawn * s
    c.circ(hx, hy, 92 * s, DOGC)
    sx, sy = hx + f * 80 * s, hy + 30 * s
    jaw = 70 * yawn
    c.ell(sx - 62 * s, sy - 40 * s, sx + 62 * s, sy + 34 * s, (226, 190, 140))
    if yawn > 0.05:
        c.ell(sx - 50 * s, sy, sx + 56 * s, sy + (30 + jaw) * s, (90, 30, 40)); c.ell(sx - 30 * s, sy + (14 + jaw * 0.6) * s, sx + 30 * s, sy + (28 + jaw) * s, (220, 100, 110))
        c.ell(sx - 60 * s, sy + (20 + jaw) * s, sx + 60 * s, sy + (44 + jaw) * s, (226, 190, 140))
    c.circ(sx + f * 52 * s, sy - 24 * s, 16 * s, INK)
    ex, ey = hx + f * 30 * s, hy - 30 * s
    if yawn > 0.4: c.arc([ex - 16 * s, ey - 10 * s, ex + 16 * s, ey + 12 * s], 200, 340, INK, 6 * s)
    else: c.circ(ex, ey, 13 * s, INK); c.circ(ex + 4 * s, ey - 4 * s, 4 * s, WHITE)
    ax = hx - f * 50 * s; c.ell(ax - 34 * s, hy - 70 * s, ax + 34 * s, hy + 60 * s, DOGD)
def s_dog(t, d, T):
    out = PARK.copy(); c = Cv(); tp, td = w(72) - 0.9, w(72) - 0.1
    p = Rig(x=250, fy=1760, s=1.2, face=1, look=(1, 0.3), col=((80, 160, 110), (60, 130, 90))); p.blink = blink(T); yawn_pose(p, yk(T, tp, 1.4)); p.draw(c)
    dog(c, 800, 1770, 1.2, -1, T, yawn=yk(T, td, 1.6) * 1.0, wag=0.5 if T > td else 1.0)
    out.alpha_composite(c.out())
    o = zoom(out, keyed(t, [(0, 1.0), (d, 1.08)]), 540, 1300)
    if T > w(67): stamp(o, "72%", T - w(67), 760, 620, size=170, rot=-6)
    if T < w(64): kinetic(o, "NOT JUST HUMANS", T - (w(59) - 0.1), 230, 76, red=("HUMANS",))
    else: kinetic(o, "OF DOGS CAUGHT ONE", T - w(64), 230, 70, red=("DOGS",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)
def s_owner(t, d, T):
    out = PARK.copy(); c = Cv(); tt = w(81)
    own = Rig(x=170, fy=1780, s=1.05, face=1, look=(1, 0.3), col=((80, 160, 110), (60, 130, 90))); own.blink = blink(T); yawn_pose(own, yk(T, w(79) - 0.2, 1.4)); own.draw(c)
    st = Rig(x=930, fy=1780, s=1.05, face=-1, look=(-1, 0.3), hat="trilby", outfit="coat", col=((120, 120, 130), (96, 96, 106))); st.blink = blink(T, 2); yawn_pose(st, yk(T, w(79) - 0.2, 1.4)); st.draw(c)
    dog(c, 610, 1790, 1.0, -1, T, yawn=yk(T, w(80) + 0.3, 1.6), wag=1.0)
    out.alpha_composite(c.out())
    o = zoom(out, keyed(t, [(0, 1.04), (d, 1.0)]), 540, 1300)
    lab = ImageDraw.Draw(o)
    kk = popk(T, w(84))
    if kk:
        for x, txt, col in ((170, "OWNER", (60, 160, 90)), (900, "STRANGER", (120, 120, 130))):
            lab.rounded_rectangle([x - 150, 900, x + 150, 980], radius=30, fill=col); lab.text((x, 940), txt, font=F(48, True), fill=WHITE, anchor="mm")
        heart_l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); heart(ImageDraw.Draw(heart_l), 170, 800, 60 * min(1.05, kk)); o.alpha_composite(heart_l)
    kinetic(o, "MOST FROM THEIR OWNER", T - (w(78) - 0.1), 230, 64, red=("OWNER",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)

# ---------------- end (loops into hook) ----------------
def s_end(t, d, T):
    tc = w(91); conf = clamp((T - tc) / 2.0) if T > tc else 0
    k = loop_state(T) if T > END - 1.2 else 0.0
    mouth = "grin" if tc < T < w(94) else "smile"
    o = bedroom(T, k, look=(0.0, 0.1), mouth=mouth, z=1.18 if T > END - 1.2 else lerp(1.10, 1.18, ease(t / max(0.1, END - 1.2 - (w(86) - 0.1)))), conf=conf if T < w(94) + 0.3 else 0)
    if T < tc: kinetic(o, "IF YOU JUST YAWNED...", T - (w(86) - 0.1), 230, 70, red=("YAWNED...",))
    elif T < w(94): kinetic(o, "CONGRATS, YOU CARE", T - tc, 230, 72, red=("CARE",))
    elif T < w(98): kinetic(o, "AND IF YOU HAVEN'T...", T - w(94), 230, 70, red=("HAVEN'T...",))
    else: kinetic(o, "YOU'RE GOING TO YAWN", T - w(98), 230, 74, red=("YAWN",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)

SH = [(0, s_hook), (w(9) - .1, s_chain), (w(13) - .1, s_trig), (w(26) - .1, s_sci), (w(37) - .1, s_emp), (w(59) - .1, s_dog), (w(78) - .1, s_owner), (w(86) - .1, s_end)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/yw_{T:.2f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:]: place(fx, a - 0.16, whoosh(), 0.22)
    for t_ in [w(13), w(15), w(19), w(22), w(28), w(44), w(45), w(64), w(81), w(84), w(91), w(94)]: place(fx, t_, pop(), 0.28)
    for t_ in [w(67), w(91)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.8)
    for t_ in [w(53)]: place(fx, t_, thud(), 0.6)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/v19/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
