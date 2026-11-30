"""Space Is Scary: it rains diamonds on Neptune (loop). Usage: python3 n1.py still T.. | sheet | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import thud
import iron3 as I
from c1 import diamond, sparkle
OUT = "/home/claude/v3/n1"; JOB = "/home/claude/n1"
WD = json.load(open(f"{JOB}/words.json"))
def w(i): return WD[i][1]
END = 37.50
blink = M.blink; stamp = M.stamp; vgrad = I.vgrad
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0

NEP_BG = vgrad((6, 14, 50), (30, 80, 170))
CL_FAR = I.cloud_strip(5, 2400, (60, 110, 200, 150), (150, 200, 255, 150), 22).filter(ImageFilter.GaussianBlur(10))
CL_NEAR = I.cloud_strip(6, 2400, (40, 80, 170, 200), (170, 220, 255, 200), 14).filter(ImageFilter.GaussianBlur(6))
_m = Image.new("L", (W, 2400), 0); ImageDraw.Draw(_m).rectangle([0, 0, 300, 2400], fill=255); ImageDraw.Draw(_m).rectangle([W - 300, 0, W, 2400], fill=255)
CL_NEAR.putalpha(ImageChops.multiply(CL_NEAR.split()[3], _m.filter(ImageFilter.GaussianBlur(80))))
def blue_sky(T, speed=320, side=0.0):
    im = NEP_BG.copy(); im.alpha_composite(I.scroll(CL_FAR, -T * speed * 0.45))
    if side:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rr = np.random.default_rng(2)
        for i in range(40):
            y = rr.uniform(0, H); x = (rr.uniform(0, W * 2) - T * 2200 * side) % (W + 600) - 300; L = rr.uniform(200, 500)
            d.line([(x, y), (x + L, y)], fill=(220, 240, 255, 120), width=int(rr.uniform(3, 8)))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
    return im
def near(im, T, speed=320): im.alpha_composite(I.scroll(CL_NEAR, -T * speed))
_NP = {}
def neptune(im, x, y, r, T):
    r = int(r)
    if r not in _NP:
        yy, xx = np.mgrid[-r:r, -r:r].astype(np.float32); d = np.sqrt(xx ** 2 + yy ** 2) / r
        _NP[r] = (xx, yy, d)
    xx, yy, d = _NP[r]; inside = d <= 1
    band = 0.5 + 0.5 * np.sin(yy / r * 9 + 0.6 * np.sin(xx / r * 3 + T * 0.4))
    lit = np.clip(0.35 + 0.75 * (-(xx * 0.55 + yy * 0.45) / r) + 0.3 * np.sqrt(np.clip(1 - d ** 2, 0, 1)), 0.15, 1.2)
    R = (30 + 20 * band) * lit; G = (80 + 40 * band) * lit; B = (190 + 50 * band) * lit
    spr = Image.fromarray(np.stack([R, G, B], -1).clip(0, 255).astype(np.uint8)).convert("RGBA"); spr.putalpha(Image.fromarray((inside * 255).astype(np.uint8)))
    glow(im, x, y, r * 2.4, (90, 150, 255), 110); im.alpha_composite(spr, (int(x - r), int(y - r)))
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.ellipse([x - r * 0.3, y + r * 0.05, x - r * 0.05, y + r * 0.2], fill=(20, 40, 110, 200))   # dark spot
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4)))
RD = np.random.default_rng(13); HAIL = [(RD.uniform(-60, W + 60), RD.uniform(0, 1), RD.uniform(18, 46), RD.uniform(500, 900), RD.uniform(0, 6)) for _ in range(40)]
def diamond_hail(c, T, speed=1.0, ysp=2300):
    for x, ph, r, sp, r0 in HAIL:
        y = -200 + (ph * ysp + T * sp * speed) % ysp; diamond(c, x, y, r, r0 + T * 2)
def lumo_fall(c, T, x=540, fy=1700, s=1.3, panic=0.0, **kw):
    r = I.astro(T, x, fy, s, **kw); I.falling_pose(r, T, panic); r.update = None
    for k, v in kw.items(): setattr(r, k, v)
    r.draw(c); I.helmet(c, r, glare=(170, 210, 255)); return r

# ---------------- hook / loop ----------------
LOOPL = END - (w(117) - 0.05)
def hook_scene(Tm, label_t):
    lp = math.sin(math.pi * Tm / END)
    im = blue_sky(Tm, 420); c = Cv(); diamond_hail(c, Tm, 1.3); im.alpha_composite(c.out())
    c = Cv(); r = lumo_fall(c, Tm, 540, 1700, 1.45, look=(0, -1), mouth="open", handR=(120, -60), handL=(-120, -40), handshapeR="open", handshapeL="open")
    if Tm > END - 0.4 or Tm < 0.25: r.blink = 0
    im.alpha_composite(c.out()); near(im, Tm, 420)
    c = Cv()
    for x, ph, r_, sp, r0 in HAIL[:10]:
        y = -200 + (ph * 2600 + Tm * sp * 1.6) % 2600; xx = (x * 1.3) % W; xx = xx if abs(xx - 540) > 230 else (xx - 540) * 0.2 + (300 if xx < 540 else 780)
        diamond(c, xx, y, r_ * 1.7, r0 + Tm * 2)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0 + 0.03 * lp)
    kinetic(o, "IT RAINS DIAMONDS", label_t, 230, 76, red=("DIAMONDS",))
    kinetic(o, "ON NEPTUNE", label_t - 0.15, 380, 58, red=("NEPTUNE",))
    return finish(o, Tm, lut=LUT_NIGHT, bloom=0.5, vig=0.8)
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - (w(117) - 0.05))

def s_planet(t, d, T):
    im = M.space3(T, 40, 0) if hasattr(M, "space3") else space3(T, 40, 0)
    neptune(im, 540, 1120, 470 + 20 * t, T)
    o = zoom(im, 1.0)
    if T < w(9): kinetic(o, "NOT ON THE SURFACE...", T - (w(5) - 0.1), 230, 62, red=("SURFACE...",))
    else:
        kinetic(o, "THERE ISN'T ONE", T - (w(9) - 0.1), 230, 76, red=("ISN'T",))
        stamp(o, "NO GROUND", T - w(10), 540, 1760, RED, 90, -6)
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.8)
def s_winds(t, d, T):
    windy = T > w(17) - 0.1
    im = blue_sky(T, 360, 1.0 if windy else 0.0); c = Cv()
    r = lumo_fall(c, T, 540 + (40 * math.sin(T * 6) if windy else 0), 1720, 1.35, panic=1.0 if windy else 0.0, look=(0.4, 0.4) if not windy else (0, 0.8), mouth="flat" if not windy else "open")
    im.alpha_composite(c.out()); near(im, T, 360)
    o = zoom(im, 1.0, shake=6 if windy else 0, T=T)
    if T < w(17): kinetic(o, "FREEZING CLOUDS", T - (w(12) - 0.1), 230, 76, red=("FREEZING",))
    else:
        kinetic(o, "THE FASTEST WINDS", T - (w(17) - 0.1), 230, 76, red=("FASTEST",))
        k = popk(T, w(22))
        if k: kinetic(o, "IN THE SOLAR SYSTEM", T - w(22), 380, 52)
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.3, vig=0.9)
def s_deep(t, d, T):
    k = clamp((T - w(25)) / (w(43) - w(25)))
    im = vgrad(mix((30, 80, 170), (10, 20, 60), k), mix((10, 30, 90), (40, 10, 30), k)); c = Cv()
    # depth bar
    c.rect(70, 420, 130, 1800, (20, 30, 60), 20); c.rect(70, 420, 130, 420 + 1380 * k, (120, 200, 255), 20)
    r = lumo_fall(c, T, 600, 1720, 1.35, look=(0, 0.6), mouth="open" if T > w(32) else "flat", brow=0.6)
    r.squash = 1.0
    im.alpha_composite(c.out())
    if T > w(32) - 0.1:   # pressure arrows squeezing in
        q = popk(T, w(32) - 0.1); lay = Cv()
        for ang in (0, 30, 150, 180, 210, 330):
            a = math.radians(ang); R0 = 620 - 60 * math.sin(T * 6) * min(1, q); cx, cy = 600, 1450
            p1 = (cx + math.cos(a) * R0, cy + math.sin(a) * R0 * 1.1); p2 = (cx + math.cos(a) * (R0 - 140), cy + math.sin(a) * (R0 - 140) * 1.1)
            lay.line([p1, p2], (255, 90, 80, 230), 22)
            lay.poly([p2, (p2[0] + math.cos(a + 2.6) * 50, p2[1] + math.sin(a + 2.6) * 50), (p2[0] + math.cos(a - 2.6) * 50, p2[1] + math.sin(a - 2.6) * 50)], (255, 90, 80, 230))
        im.alpha_composite(lay.out())
    o = zoom(im, 1.0, shake=4 if T > w(32) else 0, T=T)
    dd = ImageDraw.Draw(o); km = int(lerp(0, 7000, ease(min(1, k * 1.6))))
    dd.text((100, 1860), f"{km:,} KM", font=F(40, True), fill=(200, 230, 255), anchor="lm")
    if T < w(32): kinetic(o, "THOUSANDS OF KM DOWN", T - (w(25) - 0.1), 230, 60, red=("THOUSANDS",))
    else: kinetic(o, "1,000,000x EARTH'S PRESSURE", T - (w(32) - 0.1), 230, 54, red=("1,000,000x",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.3, vig=1.0)
RC = np.random.default_rng(4); ATOMS = [(RC.uniform(140, 940), RC.uniform(700, 1600)) for _ in range(26)]
def s_squeeze(t, d, T):
    im = vgrad((40, 14, 40), (14, 6, 20)); glow(im, 540, 1150, 800, (255, 120, 80), 90); c = Cv()
    k = ease(clamp((T - w(46)) / (w(52) - w(46) + 0.3)))
    for x, y in ATOMS:
        px, py = lerp(x, 540 + (x - 540) * 0.12, k), lerp(y, 1150 + (y - 1150) * 0.12, k)
        if k < 0.95: c.circ(px, py, 58 * (1 - 0.5 * k), (70, 72, 86)); c.circ(px - 16 * (1 - 0.5 * k), py - 16 * (1 - 0.5 * k), 14 * (1 - 0.5 * k), (120, 124, 140)); c.text(px, py, "C", 54 * (1 - 0.5 * k) + 2, WHITE, heavy=True)
    if k > 0.85:
        q = clamp((k - 0.85) / 0.15); diamond(c, 540, 1150, 260 * back(q, 1.6), T * 0.6)
        for i in range(6): sparkle(c, 540 + 330 * math.cos(i + T), 1150 + 330 * math.sin(i + T), 30 * q)
    im.alpha_composite(c.out())
    # crushing walls
    wl = Cv(); off = 380 * k; wl.rect(-200, 560, 60 + off * 0.5, 1760, (60, 24, 36), 30); wl.rect(1020 - off * 0.5, 560, W + 200, 1760, (60, 24, 36), 30); im.alpha_composite(wl.out())
    o = zoom(im, 1.0, shake=5 * (1 - k) if T > w(46) else 0, T=T)
    if T < w(49): kinetic(o, "CRUSHING ENOUGH...", T - (w(43) - 0.1), 230, 70, red=("CRUSHING",))
    else: kinetic(o, "CARBON INTO DIAMOND", T - (w(49) - 0.1), 230, 66, red=("DIAMOND",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5, vig=0.9)
def s_hail(t, d, T):
    im = vgrad((10, 20, 60), (60, 20, 30)); glow(im, 540, 2100, 1300, (255, 160, 90), 200)
    c = Cv(); diamond_hail(c, T, 1.1); im.alpha_composite(c.out())
    c = Cv(); r = I.astro(T, 300, 1600, 1.2, look=(0.3, -1), mouth="open", handR=(110, -120), handL=(-110, -110), handshapeR="open", handshapeL="open"); r.bob = 20 * math.sin(T * 1.3); r.draw(c); I.helmet(c, r, glare=(170, 210, 255))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    if T < w(60): kinetic(o, "THEY FALL LIKE HAIL", T - (w(54) - 0.1), 230, 72, red=("HAIL",))
    else: kinetic(o, "ALL THE WAY TO THE CORE", T - (w(60) - 0.1), 230, 58, red=("CORE",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.45, vig=0.85)
def build_lab():
    im = vgrad((210, 220, 232), (170, 180, 196)); c = Cv()
    c.rect(0, 1560, W, H, (120, 128, 140)); c.rect(560, 1330, 1060, 1380, (80, 86, 100), 8); c.rect(600, 1380, 630, 1560, (70, 74, 86)); c.rect(990, 1380, 1020, 1560, (70, 74, 86))
    c.rect(-20, 900, 380, 1060, (60, 64, 80), 24); c.rect(330, 940, 420, 1020, (40, 44, 56), 10)   # laser body
    c.text(180, 980, "LASER", 50, (255, 210, 90), heavy=True)
    im.alpha_composite(c.out()); return im
LAB = build_lab()
def bottle(c, x, y, s):
    c.rect(x - 50 * s, y - 120 * s, x + 50 * s, y + 140 * s, (170, 220, 240, 200), 30 * s); c.rect(x - 22 * s, y - 180 * s, x + 22 * s, y - 110 * s, (170, 220, 240, 200), 8 * s); c.rect(x - 26 * s, y - 200 * s, x + 26 * s, y - 175 * s, (230, 80, 80))
    c.rect(x - 50 * s, y - 20 * s, x + 50 * s, y + 40 * s, (230, 80, 80, 220))
def s_lab(t, d, T):
    im = LAB.copy(); c = Cv()
    fire = w(77) - 0.1 < T < w(90) + 0.6
    bottle(c, 820, 1170, 1.0)
    if fire:
        q = 0.5 + 0.5 * math.sin(T * 30); c.rect(420, 960 - 14 - 6 * q, 790, 960 + 14 + 6 * q, (255, 60, 60, 230), 10)
    if T > w(91) - 0.1:
        k = min(1, popk(T, w(91) - 0.1))
        for i in range(7): diamond(c, 820 + 140 * math.cos(i * 0.9 + T), 1120 + 120 * math.sin(i * 0.9 + T), 26 * k, T * 2 + i); sparkle(c, 820 + 200 * math.cos(i * 1.3), 1150 + 180 * math.sin(i * 1.3), 20 * k)
    a = Rig(x=250, fy=1820, s=1.05, face=1, outfit="labcoat", glasses=True, hair="puff", look=(1, -0.1), mouth="open" if T > w(91) else "smile", handR=(80, 140), handshapeR="point")
    b = Rig(x=560, fy=1820, s=1.0, face=1, outfit="labcoat", shirt=(200, 90, 90), look=(1, -0.3), mouth="grin" if T > w(91) else "flat", handR=(40, 60), handL=(-30, 236))
    a.blink = blink(T); b.blink = blink(T, 1.4); a.draw(c); b.draw(c)
    if fire:   # goggles
        for rr in (a, b):
            hx, hy = rr.P(rr.tilt * 10, 640); s_ = rr.s; c.rect(hx - 40 * s_, hy - 34 * s_, hx + 70 * s_, hy + 4 * s_, (40, 40, 50, 230), 14 * s_)
    im.alpha_composite(c.out())
    if fire: glow(im, 800, 960, 260, (255, 120, 100), 120)
    o = zoom(im, 1.0)
    if T < w(73): kinetic(o, "AND THEY MADE IT", T - (w(67) - 0.1), 230, 76, red=("MADE",))
    elif T < w(77): kinetic(o, "IN A LAB", T - (w(73) - 0.1), 230, 90, red=("LAB",))
    elif T < w(84): kinetic(o, "A GIANT LASER", T - (w(77) - 0.1), 230, 80, red=("LASER",))
    elif T < w(91): kinetic(o, "AT DRINK-BOTTLE PLASTIC", T - (w(84) - 0.1), 230, 56, red=("PLASTIC",))
    else: kinetic(o, "TINY DIAMONDS!", T - (w(91) - 0.1), 230, 82, red=("DIAMONDS!",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_DAY, bloom=0.35, vig=0.8)
def s_treasure(t, d, T):
    im = space3(T, 70, 0); neptune(im, 640, 1020, 380, T)
    c = Cv()
    for i in range(8): sparkle(c, 640 + 300 * math.cos(i * 0.8 + T * 0.5) * 0.9, 1020 + 300 * math.sin(i * 0.8 + T * 0.5) * 0.9, 18 + 12 * math.sin(T * 5 + i))
    r = I.astro(T, 230, 1820, 1.05, look=(1, -0.5), mouth="open" if T > w(103) else "smile", handR=(120, 160), handshapeR="open"); r.bob = 18 * math.sin(T * 1.2); r.tilt = 0.1; r.draw(c); I.helmet(c, r, glare=(170, 210, 255))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    if T < w(101): kinetic(o, "RIGHT NOW...", T - (w(94) - 0.1), 230, 82, red=("NOW...",))
    elif T < w(104): kinetic(o, "IT'S RAINING TREASURE", T - (w(101) - 0.1), 230, 62, red=("TREASURE",))
    else: kinetic(o, "NOBODY CAN REACH IT", T - (w(104) - 0.1), 230, 66, red=("NOBODY",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, 1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.45, vig=0.85)
def s_lookup(t, d, T):
    im = blue_sky(T, 300); c = Cv(); diamond_hail(c, T * 0.6, 0.8); im.alpha_composite(c.out())
    c = Cv(); lumo_fall(c, T, 540, 1720, 1.4, look=(0, -1), mouth="smile"); im.alpha_composite(c.out()); near(im, T, 300)
    o = zoom(im, 1.0)
    if T < w(115): kinetic(o, "IF YOU EVER FALL IN...", T - (w(108) - 0.1), 230, 64, red=("FALL",))
    else: kinetic(o, "LOOK UP", T - (w(115) - 0.1), 230, 96, red=("UP",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.85)

SH = [(0, s_hook), (w(5) - .1, s_planet), (w(12) - .1, s_winds), (w(25) - .1, s_deep), (w(43) - .1, s_squeeze), (w(54) - .1, s_hail),
      (w(67) - .1, s_lab), (w(94) - .1, s_treasure), (w(108) - .1, s_lookup), (w(117) - .05, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/n1_{T:05.2f}.png")
        sys.exit()
    if mode == "sheet":
        ts = []
        for i, (a, fn) in enumerate(SH):
            b = SH[i + 1][0] if i + 1 < len(SH) else END
            ts += [a + 0.35, (a + b) / 2 + 0.3, b - 0.15] if b - a > 4 else ([a + 0.35, (a + b) / 2 + 0.3] if b - a > 1.5 else [a + (b - a) * 0.6])
        cols = 8; rows = math.ceil(len(ts) / cols); tw, th = 240, 427
        sheet = Image.new("RGB", (cols * tw, rows * (th + 30)), (255, 255, 255)); ds = ImageDraw.Draw(sheet)
        for j, T in enumerate(ts):
            im = frame(T).resize((tw, th)); x, y = (j % cols) * tw, (j // cols) * (th + 30); sheet.paste(im, (x, y)); ds.text((x + tw / 2, y + th + 15), f"{T:.2f}s", font=F(20, True), fill=(20, 20, 30), anchor="mm")
        sheet.save(f"{JOB}/review.png"); print(len(ts), "stills"); sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.22)
    for i in [9, 17, 32, 49, 60, 73, 77, 84, 101, 104, 115]: place(fx, w(i), pop(), 0.26)
    for i in [52, 91]: place(fx, w(i), ding(1320, 1.0, 0.45), 0.6)
    for i in [10, 32]: place(fx, w(i), thud(), 0.5)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{JOB}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
