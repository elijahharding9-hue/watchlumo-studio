"""5 Seconds: What if Earth stopped spinning for 5 seconds (loop). Usage: python3 spin3.py still T.. | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import thud
import iron3 as I
OUT = "/home/claude/v3/spin3"
WD = json.load(open("/home/claude/v25/words.json"))
def w(i): return WD[i][1]
END = WD[-1][2] + 0.03
blink = M.blink
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0

# ---------------- sprites ----------------
def spr(fn, w_, h_):
    c = Cv(w_, h_); fn(c); return c.out()
def _car(c, col=(60, 120, 210)):
    c.rect(20, 70, 380, 170, col, 30); c.rect(90, 20, 300, 90, shade(col, 0.9), 28); c.rect(110, 34, 190, 80, (200, 230, 250), 10); c.rect(205, 34, 285, 80, (200, 230, 250), 10)
    for x in (100, 300): c.circ(x, 172, 40, (30, 30, 36)); c.circ(x, 172, 18, (160, 160, 170))
def _van(c): c.rect(10, 20, 420, 190, (236, 236, 240), 26); c.rect(300, 40, 400, 100, (200, 230, 250), 10); [ (c.circ(x, 196, 42, (30, 30, 36)), c.circ(x, 196, 18, (160, 160, 170))) for x in (90, 340)]
def _tree(c):
    c.rect(130, 200, 170, 460, (110, 76, 50), 12)
    for x, y, r in ((150, 150, 110), (90, 200, 80), (210, 200, 80), (150, 250, 90)): c.circ(x, y, r, (70, 150, 80))
    for k in range(5): c.line([(150 + (k - 2) * 20, 455), (150 + (k - 2) * 40, 490)], (110, 76, 50), 10)
def _pigeon(c): c.ell(20, 30, 120, 90, (150, 156, 170)); c.circ(115, 40, 26, (120, 126, 140)); c.circ(122, 34, 5, INK); c.poly([(136, 42), (156, 48), (136, 52)], (230, 160, 60)); c.poly([(40, 40), (90, 0), (100, 50)], (130, 136, 150))
def _mug(c): c.rect(20, 20, 110, 130, (230, 80, 70), 14); c.arc([90, 45, 140, 105], 270, 90, (230, 80, 70), 14)
def _bin(c): c.rect(20, 30, 140, 220, (60, 70, 80), 12); c.rect(10, 10, 150, 40, (80, 90, 100), 10)
CAR = spr(_car, 400, 220); CAR2 = spr(lambda c: _car(c, (220, 70, 60)), 400, 220); VAN = spr(_van, 430, 240); TREE = spr(_tree, 300, 500)
PIGEON = spr(_pigeon, 160, 100); MUG = spr(_mug, 150, 150); BIN = spr(_bin, 160, 230)
def paste_rot(im, sp, x, y, ang, scale=1.0):
    s_ = sp.resize((max(2, int(sp.width * scale)), max(2, int(sp.height * scale))), Image.LANCZOS).rotate(ang, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(s_, (int(x - s_.width / 2), int(y - s_.height / 2)))

# ---------------- city street ----------------
def build_city():
    im = I.vgrad((150, 200, 240), (210, 230, 245)); c = Cv()
    for i, (x, wd, ht, col) in enumerate(((-40, 260, 900, (150, 160, 190)), (230, 220, 700, (180, 170, 160)), (460, 300, 1000, (140, 150, 170)), (770, 340, 800, (170, 180, 200)))):
        c.rect(x, 1400 - ht, x + wd, 1400, col)
        for wy in range(int(1400 - ht + 60), 1360, 110):
            for wx in range(int(x + 30), int(x + wd - 40), 80): c.rect(wx, wy, wx + 44, wy + 60, (220, 235, 250))
    c.rect(0, 1400, W, 1500, (200, 200, 205)); c.rect(0, 1500, W, H, (70, 72, 80))
    for x in range(0, W, 220): c.rect(x + 40, 1690, x + 160, 1710, (240, 240, 240))
    im.alpha_composite(c.out()); return im
CITY = build_city()
def windlines(im, T, n=40, a=170, speed=2.4):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rr = np.random.default_rng(14)
    for i in range(n):
        y = rr.uniform(200, 1900); q = (rr.uniform() + T * rr.uniform(1.4, 2.4) * speed / 2) % 1; x = -400 + q * (W + 800); L = rr.uniform(160, 400)
        d.line([(x - L, y), (x, y)], fill=(255, 255, 255, a), width=int(rr.uniform(4, 10)))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
def flyer(c, T, x, fy, s=1.3, **kw):
    """you, launched sideways (east = right): body leaning back, arms and legs trailing left"""
    r = Rig(x=x, fy=fy, s=s, face=-1, look=(-1, -0.2), mouth="open", mouth_k=1.4, brow=1.0, lean=0.55, tilt=0.4,
            handR=(150, 70 + 25 * math.sin(T * 14)), handL=(235, -150 + 20 * math.sin(T * 13)), footR=(-60, 70 + 20 * math.sin(T * 12)), footL=(-120, 30), kneeR=0.4, kneeL=0.5)
    r.__dict__.update(kw); r.blink = 0; r.draw(c); return r
def countdown(o, n, k=1.0):
    d = ImageDraw.Draw(o); x, y = 930, 420
    d.ellipse([x - 90, y - 90, x + 90, y + 90], fill=NAVY + (240,)); d.arc([x - 80, y - 80, x + 80, y + 80], -90, -90 + 360 * k, fill=RED, width=14)
    d.text((x, y), str(n), font=F(96, True), fill=WHITE, anchor="mm")
def chaos(T, base_x=560, spread=1.0, seed=3):
    """city with everything flying east"""
    im = CITY.copy(); windlines(im, T, 30, 140)
    rr = np.random.default_rng(seed); objs = [(CAR, 1780, 0.9), (TREE, 360, 0.45), (VAN, 1830, 0.8), (CAR2, 1700, 0.6), (BIN, 1650, 0.5), (PIGEON, 300, 0.9), (PIGEON, 470, 0.7), (MUG, 1620, 0.6)]
    for i, (sp, y, sc) in enumerate(objs):
        sp_ = rr.uniform(0.5, 1.0); q = (rr.uniform() + T * sp_) % 1; x = -300 + q * (W + 600)
        paste_rot(im, sp, x, y + 40 * math.sin(T * 3 + i), -(T * 200 * sp_ + i * 50) % 360, sc)
    c = Cv(); flyer(c, T, base_x + 20 * math.sin(T * 4), 1440 + 30 * math.sin(T * 3)); im.alpha_composite(c.out())
    windlines(im, T + 0.5, 18, 200)
    return im

# ---------------- shots ----------------
LOOP0 = w(119) - 0.35
LOOPL = END - LOOP0
def hook_scene(Tm, label_t):
    im = chaos(Tm); o = zoom(im, 1.0, shake=6, T=Tm)
    countdown(o, 5, 1.0)
    kinetic(o, "IF EARTH STOPPED FOR 5 SECONDS", label_t, 230, 52, red=("STOPPED",))
    return finish(o, Tm, bloom=0.3, vig=0.9)
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - LOOP0)
def s_moving(t, d, T):
    if T < w(40) - 0.1:
        im = space3(T, 40, 0); er = 380; planet3(im, 540, 1150, er, T * 3)
        a = T * 0.9; px, py = 540 + er * 0.85 * math.cos(a) * 0.9, 1150 - er * 0.3
        dd = ImageDraw.Draw(im); px = 540 + er * 0.8 * math.sin(T * 1.2)
        dd.ellipse([px - 16, py - 16, px + 16, py + 16], fill=RED); dd.line([(px + 30, py), (px + 140, py)], fill=WHITE, width=8); dd.polygon([(px + 140, py - 18), (px + 140, py + 18), (px + 170, py)], fill=WHITE)
        dd.text((px, py - 50), "YOU", font=F(44, True), fill=WHITE, anchor="mm")
        o = zoom(im, 1.0)
        kspd = clamp((T - w(31)) / 1.6) if T > w(31) else 0
        if kspd > 0:
            dd = ImageDraw.Draw(o); dd.rounded_rectangle([190, 1640, 890, 1800], radius=40, fill=NAVY + (240,)); dd.text((540, 1720), f"UP TO {int(1000 * ease(kspd)):,} MPH", font=F(70, True), fill=WHITE, anchor="mm")
        if T < w(21): kinetic(o, "YOU'RE ALREADY MOVING", T - (w(15) - 0.1), 230, 64, red=("MOVING",))
        else: kinetic(o, "EARTH SPINS FAST", T - w(21), 230, 76, red=("FAST",))
        lut = LUT_NIGHT
    else:
        im = CITY.copy(); c = Cv(); r = Rig(x=540, fy=1700, s=1.4, face=1, look=(0.3, 0.2), mouth="smile", handR=(60, 70)); r.blink = blink(T); r.draw(c)
        hx, hy = r.hand_pos; im.alpha_composite(c.out()); paste_rot(im, MUG, hx + 30, hy - 40, 0, 0.6)
        o = zoom(im, 1.0)
        kinetic(o, "YOU JUST CAN'T FEEL IT", T - (w(40) - 0.1), 230, 64, red=("FEEL",)); lut = LUT_DAY
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=lut, bloom=0.3, vig=0.8)
def hand(c, x, y, s=1.0):
    sk = (240, 196, 160); sd = (222, 176, 140)
    c.rect(x - 150 * s, y - 130 * s, x + 150 * s, y + 160 * s, sk, 90 * s)
    for k, hh in enumerate((230, 270, 260, 220)): c.rect(x - 140 * s + k * 74 * s, y - hh * s - 40 * s, x - 82 * s + k * 74 * s, y - 60 * s, sk, 29 * s)
    c.ell(x - 260 * s, y - 70 * s, x - 110 * s, y + 10 * s, sk)
    for k in range(3): c.line([(x - 104 * s + k * 74 * s, y - 70 * s), (x - 104 * s + k * 74 * s, y - 140 * s)], sd, 5 * s)
def s_stop(t, d, T):
    ts = w(50)
    if T < w(51) - 0.1:
        im = space3(T, 60, 0); spinT = T * 3 if T < ts else ts * 3
        planet3(im, 540, 1150, 380, spinT)
        c = Cv(); hy = lerp(2300, 1530, eout(clamp((T - w(45)) / max(0.3, ts - w(45))))); hand(c, 540, hy, 1.4); im.alpha_composite(c.out())
        o = zoom(im, 1.0, shake=14 * (1 - clamp((T - ts) / 0.5)) if T > ts else 0, T=T)
        kinetic(o, "IF THE GROUND STOPPED...", T - (w(45) - 0.1), 230, 64, red=("STOPPED...",))
        lut = LUT_NIGHT
    else:
        k = clamp((T - (w(51) - 0.1)) / 0.6); im = CITY.copy(); windlines(im, T, int(40 * k), 150)
        x = lerp(540, 600, k)
        if T < w(53):
            c = Cv(); r = Rig(x=540 + 30 * k, fy=1700, s=1.4, face=1, look=(-0.6, 0), mouth="open", brow=1.0, lean=-0.3 * k, handR=(-80, 120), handL=(-120, 100)); r.draw(c); im.alpha_composite(c.out())
        else: im = chaos(T, 540)
        o = zoom(im, 1.0, shake=6, T=T)
        countdown(o, 5, 1 - clamp((T - w(53)) / 2.5) * 0.2)
        if T < w(53): kinetic(o, "...YOU WOULDN'T", T - (w(51) - 0.1), 230, 76, red=("WOULDN'T",))
        elif T < w(56): kinetic(o, "YOU'D FLY EAST", T - w(53), 230, 76, red=("EAST",))
        else: kinetic(o, "CARS, TREES, THE AIR", T - w(56), 230, 66, red=("AIR",))
        lut = LUT_DAY
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=lut, bloom=0.3, vig=0.9)
def s_wind(t, d, T):
    if T < w(81) - 0.1:
        im = I.vgrad((40, 60, 100), (20, 30, 60)); windlines(im, T, 50, 120, 3)
        c = Cv(); items = [("FASTEST WIND\nEVER RECORDED", 253, (150, 190, 240)), ("IF EARTH\nSTOPPED", 1000, (255, 90, 60))]
        for i, (lab, v, col) in enumerate(items):
            k = popk(T, w(71) + i * 0.6, 0.6, 1.2); x = 320 + i * 440; hgt = v / 1000 * 1000 * min(1, k)
            if k: c.rect(x - 140, 1620 - hgt, x + 140, 1620, col, 30)
        im.alpha_composite(c.out()); dd = ImageDraw.Draw(im)
        for i, (lab, v, col) in enumerate(items):
            k = popk(T, w(71) + i * 0.6, 0.6, 1.2); x = 320 + i * 440
            if k > 0.6: dd.multiline_text((x, 1700), lab, font=F(40, True), fill=WHITE, anchor="ma", align="center"); dd.text((x, 1620 - v - 55), f"{v:,} MPH", font=F(56, True), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=(10, 20, 40))
        if T > w(71) + 1.0: k5 = popk(T, w(71) + 1.0); dd.text((320, 1050), "×5", font=F(int(170 * min(1.05, k5)), True), fill=RED, anchor="mm", stroke_width=8, stroke_fill=WHITE)
        o = zoom(im, 1.0, shake=4, T=T)
        kinetic(o, "1,000 MPH WINDS", T - (w(64) - 0.1), 230, 80, red=("1,000",))
    else:
        im = CITY.copy(); k = clamp((T - w(83)) / 2.6) if T > w(83) else 0
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        front = lerp(-500, W + 200, ease(k))
        pts = [(-50, H)] + [(x, 900 + 120 * math.sin(x / 140 + T * 4) - 300 * math.exp(-((x - front) / 260) ** 2)) for x in range(-50, int(front) + 1, 20)] + [(front, H)]
        if front > -40:
            dl.polygon(pts, fill=(40, 110, 190, 255))
            for x in range(-50, int(front), 40): yy = 900 + 120 * math.sin(x / 140 + T * 4) - 300 * math.exp(-((x - front) / 260) ** 2); dl.ellipse([x - 26, yy - 26, x + 26, yy + 26], fill=(230, 245, 255, 255))
        im.alpha_composite(lay); windlines(im, T, 30, 150)
        o = zoom(im, 1.0, shake=8, T=T)
        if T < w(88): kinetic(o, "THE OCEANS KEEP GOING", T - (w(81) - 0.1), 230, 62, red=("OCEANS",))
        else: kinetic(o, "STRAIGHT OVER THE LAND", T - w(88), 230, 62, red=("LAND",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.3, vig=0.9)
def s_mile(t, d, T):
    im = I.vgrad((160, 205, 240), (200, 225, 240)); windlines(im, T, 50, 170, 3.5)
    dd = ImageDraw.Draw(im); q = (T * 1.3) % 1; sx = W + 200 - q * (W + 600)
    dd.rectangle([sx - 8, 1300, sx + 8, 1700], fill=(90, 90, 100)); dd.rounded_rectangle([sx - 120, 1220, sx + 120, 1320], radius=16, fill=(40, 120, 70)); dd.text((sx, 1270), "1 MILE", font=F(48, True), fill=WHITE, anchor="mm")
    c = Cv(); r = flyer(c, T, 520, 1500, 1.4, footR=(-40, 0), footL=(-80, 0), kneeR=0, kneeL=0, mouth="flat" if T > w(101) else "open"); im.alpha_composite(c.out())
    o = zoom(im, 1.0, shake=5, T=T)
    dist = 1.4 * ease(clamp((T - w(92)) / (w(101) - w(92))))
    dd = ImageDraw.Draw(o); dd.rounded_rectangle([190, 1720, 890, 1860], radius=40, fill=NAVY + (240,)); dd.text((540, 1790), f"{dist:.1f} MILES", font=F(76, True), fill=WHITE, anchor="mm")
    countdown(o, max(1, 5 - int(4 * clamp((T - w(92)) / (w(104) - w(92) + 0.3)))), 1 - clamp((T - w(92)) / (w(104) - w(92) + 0.3)))
    if T < w(101): kinetic(o, "OVER A MILE IN 5 SECONDS", T - (w(92) - 0.1), 230, 56, red=("MILE",))
    else: kinetic(o, "WITHOUT MOVING YOUR LEGS", T - w(101), 230, 56, red=("LEGS",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.3, vig=0.8)
def s_pole(t, d, T):
    if T < w(114) - 0.1:
        im = I.vgrad((170, 200, 230), (235, 242, 250)); c = Cv(); c.ell(-300, 1450, 1380, 2300, (250, 252, 255))
        c.rect(700, 900, 740, 1560, (240, 240, 245)); [c.rect(700, 900 + k * 80, 740, 940 + k * 80, (220, 60, 60)) for k in range(8)]; c.circ(720, 890, 34, (250, 210, 60))
        r = Rig(x=420, fy=1640, s=1.3, face=1, look=(-0.2, 0.2), mouth="smile", col=((220, 90, 80), (190, 70, 60)), hat="trilby", handR=(60, 70)); r.blink = blink(T); r.draw(c)
        hx, hy = r.hand_pos; im.alpha_composite(c.out()); paste_rot(im, MUG, hx + 30, hy - 40, 0, 0.6)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for k in range(30): q = ((T * 0.15 + k / 30) % 1); x = (k * 137) % W + 30 * math.sin(T + k); y = q * H; dl.ellipse([x - 6, y - 6, x + 6, y + 6], fill=(255, 255, 255, 220))
        im.alpha_composite(lay)
        dd = ImageDraw.Draw(im); kk = popk(T, w(112))
        if kk: dd.rounded_rectangle([760, 1000, 1040, 1080], radius=20, fill=NAVY); dd.text((900, 1040), "NORTH POLE", font=F(40, True), fill=WHITE, anchor="mm")
        o = zoom(im, 1.0)
        if T < w(111): kinetic(o, "THE SAFEST PLACE?", T - (w(105) - 0.1), 230, 76, red=("SAFEST",))
        else: kinetic(o, "THE NORTH POLE", T - w(111), 230, 80, red=("NORTH",))
    else:
        im = CITY.copy(); windlines(im, T, 50, 170, 3)
        c = Cv(); c.rect(290, 520, 320, 1520, (60, 64, 74)); c.rect(250, 500, 410, 530, (60, 64, 74), 8); im.alpha_composite(c.out())
        c = Cv(); r = Rig(x=305, fy=1570, s=1.2, face=1, look=(-1, 0), mouth="open", brow=1.0, handR=(-48, -225), handL=(48, -225),
                          footR=(30, 10 + 30 * math.sin(T * 14)), footL=(-30, 30 * math.sin(T * 13 + 1)), kneeR=0.3, kneeL=-0.3)
        r.draw(c); hx, hy = r.hand_pos
        lay = c.out().rotate(82 + 6 * math.sin(T * 11), center=(hx, hy), resample=Image.BICUBIC); im.alpha_composite(lay)
        o = zoom(im, 1.0, shake=4, T=T)
        kinetic(o, "EVERYONE ELSE... HOLD ON", T - (w(114) - 0.1), 230, 60, red=("HOLD",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.3, vig=0.8)

SH = [(0, s_hook), (w(15) - .1, s_moving), (w(45) - .1, s_stop), (w(64) - .1, s_wind), (w(92) - .1, s_mile), (w(105) - .1, s_pole), (LOOP0, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/sp_{T:05.2f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.22)
    for t_ in [w(21), w(31), w(40), w(53), w(56), w(71), w(71) + 0.6, w(88), w(101), w(111), w(112)]: place(fx, t_, pop(), 0.28)
    for t_ in [w(72)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.7)
    for t_ in [w(50)]: place(fx, t_, thud(), 0.8)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/v25/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
