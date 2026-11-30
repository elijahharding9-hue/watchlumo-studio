"""5 Seconds: gravity turned off (loop). Usage: python3 grav3.py still T.. | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import thud
import iron3 as I
import spin3 as S
OUT = "/home/claude/v3/grav3"
WD = json.load(open("/home/claude/v26/words.json"))
def w(i): return WD[i][1]
END = WD[-1][2] + 0.03
blink = M.blink
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0
LOOP0 = w(114) - 0.35; LOOPL = END - LOOP0

# ---------------- kitchen ----------------
def build_kitchen():
    im = I.vgrad((236, 226, 206), (220, 206, 184)); c = Cv()
    for y in range(900, 1380, 60):
        for x in range(0, W, 90): c.rect(x + 3, y + 3, x + 87, y + 57, (244, 240, 232), 6)
    c.rect(80, 380, 520, 820, (240, 240, 236), 10); c.rect(100, 400, 500, 800, (150, 200, 240), 6); c.rect(295, 400, 305, 800, (240, 240, 236)); c.rect(100, 595, 500, 605, (240, 240, 236))
    c.rect(0, 1380, W, 1440, (150, 110, 80), 6); c.rect(0, 1440, W, 1760, (190, 150, 110))
    for x in range(40, W, 260): c.rect(x, 1480, x + 220, 1720, (200, 162, 124), 10); c.circ(x + 110, 1600, 10, (120, 90, 60))
    c.rect(780, 560, 1060, 1760, (236, 240, 244), 24); c.rect(790, 1000, 1050, 1010, (200, 204, 210)); c.rect(800, 700, 820, 900, (180, 184, 190), 6); c.rect(800, 1060, 820, 1260, (180, 184, 190), 6)  # fridge
    c.rect(0, 1760, W, H, (160, 120, 90))
    im.alpha_composite(c.out()); return im
KITCHEN = build_kitchen()
def apple(c, x, y, r=34): c.circ(x, y, r, (210, 50, 50)); c.line([(x, y - r), (x + 6, y - r - 18)], (90, 60, 30), 6); c.ell(x + 4, y - r - 18, x + 30, y - r - 4, (80, 160, 70))
def blobs(c, x, y, T, n=7, k=1.0):
    for i in range(n):
        a = i * 2.3 + T * 0.6; rr = 30 + 90 * k * ((i * 37) % 10) / 10
        bx, by = x + math.cos(a) * rr, y - 40 * k - i * 18 * k + math.sin(a * 1.3) * rr * 0.6
        rb = 22 + 10 * math.sin(i * 1.7 + T * 2); c.ell(bx - rb * (1 + 0.15 * math.sin(T * 5 + i)), by - rb, bx + rb * (1 + 0.15 * math.sin(T * 5 + i)), by + rb, (176, 112, 64))
        c.circ(bx - rb * 0.3, by - rb * 0.3, rb * 0.25, (220, 180, 140))
def floater(T, x=470, fy=1890, s=1.3, lift=0.0, **kw):
    r = Rig(x=x, fy=fy - lift, s=s, face=1, look=(0, 0.7), mouth="open", mouth_k=1.2, brow=0.8,
            handR=(130, 60 + 20 * math.sin(T * 2)), handL=(-130, 60 + 20 * math.sin(T * 2 + 1)), footR=(30, 30 + 15 * math.sin(T * 1.5)), footL=(-30, 10 + 15 * math.sin(T * 1.5 + 1)), kneeR=0.25, kneeL=-0.25)
    r.__dict__.update(kw); r.blink = blink(T, 0.6); return r
def kitchen_scene(T, lift=170, drink=1.0, extra=None):
    im = KITCHEN.copy(); c = Cv()
    sh_ = 120 - 30 * (lift / 200); c.ell(470 - sh_, 1880, 470 + sh_, 1910, (120, 86, 62))
    for i, (ax, ay) in enumerate(((620, 900), (690, 760), (300, 1000))): apple(c, ax + 15 * math.sin(T * 1.1 + i), ay + 20 * math.sin(T * 0.9 + i))
    r = floater(T, lift=lift); r.draw(c); hx, hy = r.hand_pos
    c.rect(hx - 40, hy - 90, hx + 40, hy + 10, (240, 240, 245), 12); c.arc([hx + 26, hy - 70, hx + 70, hy - 20], 270, 90, (240, 240, 245), 12)
    blobs(c, hx, hy - 90, T, 7, drink)
    if extra: extra(c, r)
    im.alpha_composite(c.out()); return im, r
def hook_scene(Tm, label_t):
    im, r = kitchen_scene(Tm)
    o = zoom(im, 1.0)
    S.countdown(o, 5, 1.0)
    kinetic(o, "GRAVITY JUST TURNED OFF", label_t, 230, 64, red=("OFF",))
    return finish(o, Tm, bloom=0.25, vig=0.7)
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - LOOP0)

# ---------------- why: straight line vs curve ----------------
def s_why(t, d, T):
    im = space3(T, 30, 0); R = 900; cx, cy = 540, 1250 + R
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(60, 130, 80, 255)); dl.ellipse([cx - R + 30, cy - R + 30, cx + R - 30, cy + R - 30], fill=(40, 100, 60, 255))
    im.alpha_composite(lay)
    k = clamp((T - w(23)) / (w(36) - w(23) + 0.4)) if T > w(23) else 0
    sx = lerp(220, 980, k); top = cy - R
    # straight path (tangent) vs ground
    dd = ImageDraw.Draw(im)
    if T > w(21):
        for x in range(220, 1000, 40): dd.line([(x, top - 60), (x + 22, top - 60)], fill=(255, 255, 255), width=6)
    gy = cy - math.sqrt(max(0, R * R - (sx - cx) ** 2))
    if T > w(30):
        dd.line([(sx, top - 60), (sx, gy)], fill=RED, width=6); dd.text((sx + 20, (top - 60 + gy) / 2), "GAP", font=F(36, True), fill=RED, anchor="lm")
    c = Cv(); r = floater(T, sx, top - 60, 0.8, look=(1, 0.5)); r.draw(c); im.alpha_composite(c.out())
    if T > w(30): ImageDraw.Draw(im).text((540, 1880), "(curve exaggerated)", font=F(34, True), fill=(200, 210, 230), anchor="mm")
    ar = popk(T, w(18) - 0.1)
    if ar and T < w(21):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.arc([cx - R - 80, cy - R - 80, cx + R + 80, cy + R + 80], 250, 290, fill=(255, 255, 255, 220), width=12); im.alpha_composite(lay)
        dd.text((540, top - 220), "SPINNING", font=F(48, True), fill=WHITE, anchor="mm")
    o = zoom(im, 1.0)
    if T < w(16): kinetic(o, "YOU'D START FLOATING", T - (w(9) - 0.1), 230, 66, red=("FLOATING",))
    elif T < w(21): kinetic(o, "BECAUSE EARTH SPINS", T - w(16), 230, 70, red=("SPINS",))
    elif T < w(30): kinetic(o, "YOU GO STRAIGHT", T - w(21), 230, 76, red=("STRAIGHT",))
    else: kinetic(o, "THE GROUND CURVES AWAY", T - w(30), 230, 62, red=("CURVES",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.3, vig=0.8)

# ---------------- kitchen effects ----------------
def s_effects(t, d, T):
    blood = clamp((T - w(49)) / 0.8) if T > w(49) else 0
    def extra(c, r):
        if T > w(56):
            q = clamp((T - w(56)) / 1.0)
            for k in range(6):
                y0 = 780 - ((T * 120 + k * 70) % 380)
                for j in range(9): x = 130 + k * 60; c.line([(x + 12 * math.sin((y0 + j * 12) / 30), y0 + j * 12), (x + 12 * math.sin((y0 + j * 12 + 12) / 30), y0 + j * 12 + 12)], (255, 255, 255, int(200 * q)), 6)
    im, r = kitchen_scene(T, lift=120, drink=1.0, extra=extra)
    if blood > 0:   # red flush + arrows up the body
        hx, hy = r.P(0, 640); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for k in range(3):
            y = r.P(0, 300 + k * 90)[1] - ((T * 120) % 90); x = r.x - 120
            dl.line([(x, y + 60), (x, y)], fill=RED + (int(230 * blood),), width=12); dl.polygon([(x - 22, y), (x + 22, y), (x, y - 30)], fill=RED + (int(230 * blood),))
        im.alpha_composite(lay)
        tint = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dt = ImageDraw.Draw(tint)
        for dx in (-14, 52): cx_ = hx + dx * r.s; cy_ = hy + 24 * r.s; dt.ellipse([cx_ - 16 * r.s, cy_ - 10 * r.s, cx_ + 16 * r.s, cy_ + 10 * r.s], fill=(240, 90, 110, int(220 * blood)))
        im.alpha_composite(tint.filter(ImageFilter.GaussianBlur(3)))
    o = zoom(im, 1.0)
    if T < w(48): kinetic(o, "YOUR DRINK FLOATS OUT", T - (w(37) - 0.1), 230, 64, red=("FLOATS",))
    elif T < w(56): kinetic(o, "BLOOD RUSHES TO YOUR HEAD", T - w(48), 230, 54, red=("HEAD",))
    else: kinetic(o, "THE AIR DRIFTS UP", T - w(56), 230, 72, red=("UP",))
    S.countdown(o, 3, 0.6)
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.25, vig=0.7)

# ---------------- only knee high ----------------
def s_knee(t, d, T):
    im = KITCHEN.copy(); kk = clamp((T - w(79)) / (w(88) - w(79))) if T > w(79) else 0
    s_ = 1.3; floor = 1890; knee_px = 165 * s_; lift = knee_px * ease(kk)
    c = Cv(); c.ell(420 - 110, floor - 10, 420 + 110, floor + 20, (120, 86, 62))
    r = floater(T, 420, floor, s_, lift=lift, look=(0.6, 0.9), mouth="flat" if T > w(88) else "open", brow=-0.4 if T > w(88) else 0.8); r.draw(c)
    c.rect(700, floor - 700, 790, floor, (250, 220, 90), 10)
    for k in range(0, 700, 35): c.line([(700, floor - k), (730 if k % 175 else 760, floor - k)], (90, 70, 20), 5)
    im.alpha_composite(c.out())
    dd = ImageDraw.Draw(im); ky = floor - lift
    for x in range(300, 800, 30): dd.line([(x, floor), (x + 16, floor)], fill=WHITE, width=5)
    dd.line([(560, ky), (840, ky)], fill=RED, width=8)
    if kk > 0.95: dd.rounded_rectangle([820, ky - 50, 1060, ky + 50], radius=20, fill=NAVY); dd.text((940, ky), "≈ 42 CM", font=F(48, True), fill=WHITE, anchor="mm")
    if T > w(88) + 0.3:
        kq = popk(T, w(88) + 0.3); dd.rounded_rectangle([140, 640, 620, 760], radius=40, fill=WHITE); dd.text((380, 700), "...that's it?", font=F(int(52 * min(1, kq)), True), fill=INK, anchor="mm")
    o = zoom(im, 1.0)
    if T < w(72): kinetic(o, "HERE'S THE WEIRD PART", T - (w(67) - 0.1), 230, 62, red=("WEIRD",))
    else: kinetic(o, "ONLY ABOUT KNEE HIGH", T - w(72), 230, 64, red=("KNEE",))
    S.countdown(o, max(1, 5 - int(4 * kk)), 1 - kk)
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.25, vig=0.7)

# ---------------- everything lands ----------------
def s_land(t, d, T):
    tl = w(98); dropk = clamp((T - tl) / 0.25) if T > tl else 0
    im = S.CITY.copy(); lift = 55 * (1 - eout(dropk)) + 6 * math.sin(T * 3) * (1 - dropk)
    c = Cv()
    for i, (x, sc) in enumerate(((180, 1.0), (520, 0.9), (860, 1.0))):
        S.paste_rot  # noqa
    im.alpha_composite(c.out())
    S.paste_rot(im, S.CAR, 345, 1660 - lift, 3 * math.sin(T * 2) * (1 - dropk), 0.6)
    S.paste_rot(im, S.VAN, 735, 1650 - lift, -3 * math.sin(T * 2) * (1 - dropk), 0.55)
    c = Cv()
    for i, (x, col) in enumerate(((150, ((220, 90, 80), (190, 70, 60))), (540, HOODIE), (930, ((80, 160, 110), (60, 130, 90))))):
        r = Rig(x=x, fy=1880 - lift, s=0.8, face=1 if i < 2 else -1, col=col, look=(0, 0.8), mouth="open" if dropk < 1 else "flat",
                handR=(110, -40), handL=(-110, -40)); r.blink = blink(T, i); r.draw(c)
    im.alpha_composite(c.out())
    if dropk > 0:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); u = T - tl
        for x in (150, 260, 540, 820, 930):
            for k in range(5): rr_ = 20 + 120 * clamp(u / 0.8); dl.ellipse([x - 60 + k * 30 - rr_ * 0.5, 1860 - rr_ * 0.3 - k * 6, x - 60 + k * 30 + rr_ * 0.5, 1860 + rr_ * 0.2], fill=(220, 210, 190, int(160 * (1 - clamp(u / 1.2)))))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
        stamp(im, "THUD", T - tl, 540, 1080, size=140)
    o = zoom(im, 1.0, shake=16 * (1 - clamp((T - tl) / 0.6)) if T > tl else 0, T=T)
    if T < w(94): kinetic(o, "GRAVITY SWITCHES BACK ON", T - (w(89) - 0.1), 230, 56, red=("BACK",))
    else: kinetic(o, "EVERYTHING LANDS AT ONCE", T - w(94), 230, 56, red=("ONCE",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.25, vig=0.8)
stamp = M.stamp

# ---------------- grab something heavy ----------------
def s_grab(t, d, T):
    im = KITCHEN.copy(); c = Cv()
    r = Rig(x=650, fy=1800 - 10 * math.sin(T * 2), s=1.3, face=1, look=(-0.6, -0.2), mouth="grin", handR=(95, 60), handL=(80, 150),
            footR=(-60, 60 + 15 * math.sin(T * 2)), footL=(-100, 40), kneeR=0.4, kneeL=0.5, lean=0.1); r.blink = blink(T, 0.3); r.draw(c)
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    kinetic(o, "GRAB SOMETHING HEAVY", T - (w(104) - 0.1), 230, 64, red=("HEAVY",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.25, vig=0.7)

SH = [(0, s_hook), (w(9) - .1, s_why), (w(37) - .1, s_effects), (w(67) - .1, s_knee), (w(89) - .1, s_land), (w(104) - .1, s_grab), (LOOP0, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/gv_{T:05.2f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.22)
    for t_ in [w(16), w(21), w(30), w(48), w(56), w(72), w(94), w(88) + 0.3]: place(fx, t_, pop(), 0.28)
    for t_ in [w(88)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.7)
    for t_ in [w(98)]: place(fx, t_, thud(), 0.9)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/v26/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
