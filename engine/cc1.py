"""Space: the cotton candy planet (Kepler-51 super-puffs), loop. Clean style (no flashes/shake/speedlines), natural elbows.
Usage: python3 cc1.py still T.. | sheet | partN | mix"""
from eng import *
from shots import *
from shots import _hand
import meteor3 as M
from touch3 import thud
import iron3 as I
import eng as _E
_ik0 = _E.ik
def _ik_down(sx, sy, tx, ty, l1, l2, bend=1):
    a = _ik0(sx, sy, tx, ty, l1, l2, 1); b = _ik0(sx, sy, tx, ty, l1, l2, -1)
    return a if a[0][1] >= b[0][1] else b
_E.ik = _ik_down
OUT = "/home/claude/v3/cc1"; JOB = "/home/claude/cc"
WD = json.load(open(f"{JOB}/words.json"))
def w(i): return WD[i][1]
END = 35.63
blink = M.blink; vgrad = I.vgrad
PINK = (255, 170, 210); PINK_D = (235, 120, 175); PINK_L = (255, 215, 235); BLUE = (150, 200, 255); BLUE_L = (205, 230, 255)
def lbl(o, T, items, size=76, y=230):
    cur = None
    for t0, tx, rd in items:
        if T >= t0 - 0.1: cur = (t0, tx, rd)
    if cur: kinetic(o, cur[1], T - (cur[0] - 0.1), y, size if len(cur[1]) < 20 else int(size * 0.8), red=tuple(cur[2]) if isinstance(cur[2], (list, tuple)) else (cur[2],))
def fin(o, T, lut=None, bloom=0.35, vig=0.8): return finish(o, T, lut=lut or LUT_DAY, bloom=bloom, vig=vig)

# ---------------- art
def stars_bg(seed=3):
    im = vgrad((14, 10, 40), (40, 20, 70)); c = Cv(); rr = np.random.default_rng(seed)
    for i in range(160): c.circ(rr.uniform(0, W), rr.uniform(0, H), rr.uniform(1.2, 4), (255, 255, 255, int(rr.uniform(80, 240))))
    im.alpha_composite(c.out()); glow(im, 200, 400, 600, (180, 90, 200), 60); glow(im, 900, 1500, 700, (90, 120, 230), 50); return im
STARS = stars_bg()
def fluff(c, x, y, r, col=PINK, n=7, seed=0, T=0.0):
    rr = np.random.default_rng(seed)
    for i in range(n):
        a = rr.uniform(0, 2 * math.pi); d = rr.uniform(0.2, 0.75) * r; rr_ = r * rr.uniform(0.35, 0.6)
        c.circ(x + math.cos(a) * d + 4 * math.sin(T + i), y + math.sin(a) * d * 0.7, rr_, col)
    c.circ(x, y, r * 0.55, col)
    for i in range(3): c.circ(x - r * 0.2 + i * r * 0.15, y - r * 0.35, r * 0.18, shade(col, 1.08) if col != PINK_L else (255, 240, 248))
_PL = {}
def candy_planet(im, x, y, r, T, shrink=1.0):
    r = int(r * shrink); key = r
    if key not in _PL:
        c = Cv(2 * r + 200, 2 * r + 200); cx = cy = r + 100
        c.circ(cx, cy, r, PINK_D); rr = np.random.default_rng(7)
        for i in range(int(90)):
            a = rr.uniform(0, 2 * math.pi); d = math.sqrt(rr.uniform(0, 1)) * r * 0.92; px, py = cx + math.cos(a) * d, cy + math.sin(a) * d
            col = [PINK, PINK_L, BLUE, BLUE_L, PINK][i % 5]; fluff(c, px, py, r * rr.uniform(0.12, 0.26), col, 6, i)
        for i in range(40):   # fluffy rim
            a = i / 40 * 2 * math.pi; fluff(c, cx + math.cos(a) * r * 0.97, cy + math.sin(a) * r * 0.97, r * 0.13, [PINK, PINK_L, BLUE][i % 3], 5, 100 + i)
        spr = c.out(); sh = Image.new("RGBA", spr.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([cx - r * 0.9 + r * 0.5, cy - r * 0.9 + r * 0.4, cx + r * 1.2 + r * 0.5, cy + r * 1.2 + r * 0.4], fill=(40, 10, 60, 120))
        sh = sh.filter(ImageFilter.GaussianBlur(r * 0.25)); m = Image.new("L", spr.size, 0); ImageDraw.Draw(m).ellipse([cx - r * 1.15, cy - r * 1.15, cx + r * 1.15, cy + r * 1.15], fill=255)
        sh.putalpha(ImageChops.multiply(sh.split()[3], m)); spr.alpha_composite(sh); _PL[key] = spr
    spr = _PL[key]; glow(im, x, y, r * 1.6, (255, 150, 210), 90); im.alpha_composite(spr, (int(x - spr.width / 2), int(y - spr.height / 2)))
def fluff_land(T, sky_dark=0.0):
    im = vgrad(mix((255, 200, 230), (60, 30, 90), sky_dark), mix((255, 235, 245), (120, 70, 140), sky_dark)); c = Cv()
    for row in range(6):
        y = 1150 + row * 170
        for i in range(9): fluff(c, (i * 150 + row * 60 + T * 8 * (row % 2 * 2 - 1)) % (W + 300) - 150, y, 150 + row * 18, [PINK, PINK_L, BLUE_L, PINK][(i + row) % 4], 6, row * 20 + i, T)
    im.alpha_composite(c.out()); return im
def candy_stick(c, x, y, s=1.0, bite=0.0, melt=0.0):
    c.line([(x, y), (x, y + 260 * s)], (240, 230, 210), 12 * s)
    r = 120 * s * (1 - 0.6 * melt)
    if r > 8: fluff(c, x, y - r * 0.6, r * 1.06, (120, 170, 235), 8, 3); fluff(c, x, y - r * 0.6, r, BLUE, 8, 3)
def lumo(T, x, fy, s, **kw):
    r = I.astro(T, x, fy, s); r.__dict__.update(kw); return r
def draw_lumo(c, r, glare=(255, 170, 220)): r.draw(c); I.helmet(c, r, glare=glare)

# ---------------- hook / loop
LOOPL = END - (w(110) - 0.1)
def hook_scene(Tm, label_t):
    im = STARS.copy(); candy_planet(im, 540, 1180, 470, Tm)
    c = Cv(); r = lumo(Tm, 860, 760, 0.42, look=(-1, 0.5), mouth="open", handR=(120, 30), handL=(-60, 120), handshapeR="open"); r.tilt = 0.15 * math.sin(Tm * 1.3); r.bob = 20 * math.sin(Tm * 1.1)
    if Tm > END - 0.4 or Tm < 0.25: r.blink = 0
    draw_lumo(c, r); im.alpha_composite(c.out())
    o = cam(im, Tm % 2.6, 2.6, "push", (540, 1150), 0.25)
    kinetic(o, "COTTON CANDY PLANET", label_t, 230, 74, red=("CANDY",)); kinetic(o, "IT'S REAL", label_t - 0.15, 370, 56, red=("REAL",))
    return fin(o, Tm, LUT_NIGHT, 0.45, 0.8)
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - (w(110) - 0.1))

# ---------------- shots
def s_zoom(t, d, T):   # imagine you're there: dive from space toward the fluff
    im = STARS.copy(); candy_planet(im, 540, 1180, 470, T)
    k = ease(t / d); o = I.vgrad((0, 0, 0), (0, 0, 0)); from shots import _crop
    o = _crop(im, 1.0 + 3.2 * k * k, 540, lerp(1180, 900, k))
    lbl(o, T, [(w(8), "IMAGINE YOU'RE THERE", "THERE")], 74)
    return fin(o, T, LUT_NIGHT, 0.45, 0.8)
def s_float(t, d, T):   # floating down onto a giant fluffy world
    im = fluff_land(T); c = Cv(); k = ease(t / d)
    r = lumo(T, 540, lerp(1000, 1500, k), 1.1, look=(0, 1), mouth="grin", handR=(140, -40), handL=(-140, -40), handshapeR="open", handshapeL="open"); r.footR = (40, 30); r.footL = (-40, 10); draw_lumo(c, r)
    im.alpha_composite(c.out()); c = Cv()
    for i in range(4): fluff(c, 100 + i * 300, 1820, 200, [PINK, PINK_L, BLUE_L, PINK][i], 6, 50 + i, T)   # foreground fluff
    o = cam(im, t, d, "tilt_down", (540, 1100)); o.alpha_composite(c.out())
    lbl(o, T, [(w(13), "A GIANT FLUFFY WORLD", "FLUFFY"), (w(16), "AS BIG AS JUPITER", "JUPITER")], 74)
    return fin(o, T)
def s_grab(t, d, T):   # POV: grab a handful of cloud
    im = fluff_land(T); c = Cv(); k = ease(clamp((T - w(22)) / 0.5))
    pov_hands(c, T, col=(236, 238, 246), spread=lerp(1.2, 0.95, k), lift=lerp(-80, 60, k), grip=k > 0.5, hold=(lambda c, x, y: fluff(c, x - 120, y + 60, 110, PINK_L, 7, 9, T)) if k > 0.5 else None)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (540, 1200), 0.7); lbl(o, T, [(w(22), "GRAB A HANDFUL", "HANDFUL")], 78)
    return fin(o, T)
def s_eat(t, d, T):   # standing on the fluff, eating cotton candy: just like at the fair
    im = fluff_land(T); c = Cv()
    r = lumo(T, 460, 1640, 1.25, look=(0.6, -0.4), mouth="grin", handR=(150, 140), handshapeR="grip", handL=(-80, 220)); r.bob = 6 * abs(math.sin(T * 4)); draw_lumo(c, r)
    hx, hy = r.hand_pos; candy_stick(c, hx + 10, hy - 30, 1.2, bite=clamp((T - w(29)) / 0.3))
    for i in range(4): fluff(c, 80 + i * 300, 1850, 190, [PINK, PINK_L, BLUE_L, PINK][i], 6, 70 + i, T)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_r", (540, 1250)); lbl(o, T, [(w(29), "SOFT...", "SOFT..."), (w(31), "JUST LIKE AT THE FAIR", "FAIR")], 76)
    return fin(o, T)
def s_lookdown(t, d, T):   # close-up: wait... you look down
    im = fluff_land(T, 0.2); im = im.filter(ImageFilter.GaussianBlur(6)); c = Cv()
    r = Rig(x=540, fy=1250 + 640 * 3.4, s=3.4, face=1, col=I.SUIT, look=(0, 1), mouth="flat", brow=0.8); r.handR = (40, 236); r.handL = (-40, 236); r.blink = 0; draw_lumo(c, r)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pull", (540, 1150)); lbl(o, T, [(w(37), "THEN YOU LOOK DOWN", "DOWN")], 76)
    return fin(o, T)
def s_noground(t, d, T):   # POV down: your boots on the fluff... and fluff going down forever
    k = ease(t / d); im = vgrad((255, 200, 230), (40, 10, 50)); c = Cv()
    for i in range(10):   # layers of fluff getting darker and smaller the deeper they go
        q = i / 9; y = 300 + q * 1500; r = lerp(260, 60, q); col = mix(PINK, (60, 20, 70), q)
        for j in range(5): fluff(c, 540 + (j - 2) * (r * 1.6) + 40 * math.sin(i), y, r, col, 5, i * 10 + j, T)
    for sx in (-1, 1): c.ell(540 + sx * 190 - 110, 1620, 540 + sx * 190 + 110, 1900, (236, 238, 246)); c.ell(540 + sx * 190 - 100, 1560, 540 + sx * 190 + 100, 1700, (200, 204, 216))   # your boots
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (540, 900), 1.0); lbl(o, T, [(w(42), "NO GROUND", "NO"), (w(49), "THOUSANDS OF MILES OF FLUFF", "MILES")], 72)
    return fin(o, T)
def s_sink(t, d, T):   # ACTION: you start sinking, slowly... then faster
    im = fluff_land(T, 0.35); c = Cv(); k = clamp((T - w(54)) / 2.2) ** 1.8
    r = lumo(T, 540, 1650 + 700 * k, 1.25, look=(0, -1), mouth="open", mouth_k=1.4, brow=1.0, handR=(150, -120), handL=(-150, -110), handshapeR="open", handshapeL="open"); r.bob = 6 * math.sin(T * 9); draw_lumo(c, r)
    for i in range(5): fluff(c, -60 + i * 260, 1620 + 30 * math.sin(T * 2 + i), 230, [PINK, PINK_L, BLUE_L, PINK, PINK_L][i], 7, 90 + i, T)   # fluff swallowing you
    im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_down", (540, 1200)); lbl(o, T, [(w(54), "YOU START SINKING", "SINKING"), (w(57), "FASTER", "FASTER")], 80)
    return fin(o, T)
def s_kepler(t, d, T):   # the real system: Kepler-51 and its three super-puffs
    im = STARS.copy(); glow(im, 540, 1050, 300, (255, 230, 170), 200); c = Cv(); c.circ(540, 1050, 100, (255, 244, 210)); im.alpha_composite(c.out())
    for i, (rad, sz, ph) in enumerate(((330, 80, 0.3), (520, 105, 2.4), (720, 130, 4.4))):
        a = ph + t * 0.12; candy_planet(im, 540 + math.cos(a) * rad * 0.62, 1050 + math.sin(a) * rad * 0.9, sz, T)
    o = cam(im, t, d, "pull", (540, 1000)); lbl(o, T, [(w(60), "KEPLER-51", "51"), (w(68), "FLUFFIEST EVER FOUND", "FLUFFIEST")], 80)
    return fin(o, T, LUT_NIGHT, 0.45, 0.8)
def jupiter_disc(im, x, y, r, T):
    c = Cv(); c.circ(x, y, r, (200, 160, 120))
    for i in range(7): yy = y - r + (i + 0.5) * 2 * r / 7; ww = math.sqrt(max(0, r * r - (yy - y) ** 2)); c.rect(x - ww, yy - r / 16, x + ww, yy + r / 16, [(170, 120, 90), (230, 200, 160)][i % 2])
    c.ell(x + r * 0.2, y + r * 0.25, x + r * 0.45, y + r * 0.4, (190, 90, 60)); im.alpha_composite(c.out())
def s_scale(t, d, T):   # same size as Jupiter, a hundred times lighter: a balance
    im = STARS.copy(); c = Cv(); tilt = ease(clamp((T - w(75)) / 0.9)) * 0.42
    px, py = 540, 1000; L = 380; ax, ay = px - math.cos(tilt) * L, py + math.sin(tilt) * L; bx, by = px + math.cos(tilt) * L, py - math.sin(tilt) * L
    c.poly([(px - 60, 1650), (px + 60, 1650), (px, py)], (200, 200, 220)); c.line([(ax, ay), (bx, by)], (220, 220, 235), 18)
    for (x_, y_) in ((ax, ay), (bx, by)): c.line([(x_, y_), (x_, y_ + 160)], (220, 220, 235), 6); c.rect(x_ - 170, y_ + 160, x_ + 170, y_ + 180, (220, 220, 235), 8)
    im.alpha_composite(c.out()); jupiter_disc(im, ax, ay - 50, 150, T); candy_planet(im, bx, by - 50, 150, T)
    o = cam(im, t, d, "push", (540, 1000), 0.6); lbl(o, T, [(w(71), "SAME SIZE AS JUPITER", "SIZE"), (w(77), "100x LIGHTER", "100x")], 80)
    return fin(o, T, LUT_NIGHT, 0.4, 0.8)
def s_blast(t, d, T):   # its star blasts the fluff away into space
    im = STARS.copy(); glow(im, 80, 700, 600, (255, 230, 170), 230); c = Cv(); c.circ(-60, 700, 320, (255, 244, 210)); im.alpha_composite(c.out())
    candy_planet(im, 560, 1050, 300, T); c = Cv(); rr = np.random.default_rng(5)
    for i in range(70):
        q = (T * 0.45 + rr.uniform()) % 1; y0 = 1050 + rr.uniform(-280, 280); x = 760 + q * 600; y = y0 + (y0 - 1050) * q * 0.6
        fluff(c, x, y, lerp(46, 10, q), [PINK, PINK_L, BLUE_L][i % 3], 4, i)
    for i in range(6): yy = 500 + i * 120; c.line([(260, yy), (420, yy + (i - 2.5) * 30)], (255, 240, 200, 150), 10)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_r", (560, 1050)); lbl(o, T, [(w(85), "ITS STAR", "STAR"), (w(88), "BLASTS THE FLUFF AWAY", "BLASTS")], 74)
    return fin(o, T, LUT_NIGHT, 0.45, 0.8)
def s_melt(t, d, T):   # one day the whole planet could just melt away; Lumo watches
    im = STARS.copy(); sh = lerp(1.0, 0.25, ease(clamp((T - w(101)) / 1.6))); candy_planet(im, 540, 900, 380, T, sh)
    c = Cv(); rr = np.random.default_rng(8)
    for i in range(40):
        q = (T * 0.3 + rr.uniform()) % 1; a = rr.uniform(0, 2 * math.pi); d0 = 380 * sh; fluff(c, 540 + math.cos(a) * (d0 + q * 500), 900 + math.sin(a) * (d0 + q * 500), lerp(30, 6, q), PINK_L, 4, i)
    r = lumo(T, 820, 1900, 0.85, look=(-0.7, -0.6), mouth="frown", brow=0.6, handR=(40, 230), handL=(-40, 230)); r.bob = 14 * math.sin(T * 1.2); draw_lumo(c, r)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "pull", (540, 1000)); lbl(o, T, [(w(95), "ONE DAY...", "DAY..."), (w(102), "IT COULD MELT AWAY", "MELT")], 80)
    return fin(o, T, LUT_NIGHT, 0.45, 0.8)
def s_rain(t, d, T):   # like cotton candy in the rain
    im = vgrad((120, 130, 160), (170, 175, 195)); c = Cv(); c.rect(0, 1600, W, H, (90, 96, 110))
    melt = ease(clamp((T - w(107)) / 1.2)); candy_stick(c, 540, 1050, 2.4, melt=melt)
    for i in range(int(16 * melt)): c.ell(480 + (i * 37) % 140, 1100 + (i * 53) % 400 + 300 * ((T * 2 + i / 7) % 1), 494 + (i * 37) % 140, 1130 + (i * 53) % 400 + 300 * ((T * 2 + i / 7) % 1), (255, 150, 200, 200))
    rr = np.random.default_rng(1)
    for i in range(60): x = rr.uniform(0, W); y = (rr.uniform(0, H) + T * 1400) % H; c.line([(x, y), (x - 10, y + 60)], (220, 230, 255, 170), 4)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (540, 1100), 0.8); lbl(o, T, [(w(104), "LIKE CANDY IN THE RAIN", "RAIN")], 76)
    return fin(o, T)

SH = [(0, s_hook), (w(8) - .1, s_zoom), (w(11) - .1, s_float), (w(19) - .1, s_grab), (w(27) - .1, s_eat), (w(35) - .1, s_lookdown), (w(41) - .1, s_noground),
      (w(52) - .1, s_sink), (w(58) - .1, s_kepler), (w(71) - .1, s_scale), (w(85) - .1, s_blast), (w(94) - .1, s_melt), (w(104) - .1, s_rain), (w(110) - .1, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/cc1_{T:05.2f}.png")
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
    for i in [8, 13, 16, 22, 29, 31, 37, 42, 49, 54, 60, 68, 71, 85, 95, 102, 104]: place(fx, w(i), pop(), 0.22)
    for i in [77, 43]: place(fx, w(i), ding(1320, 1.0, 0.45), 0.45)
    for i in [75]: place(fx, w(i), thud(), 0.55)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{JOB}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
