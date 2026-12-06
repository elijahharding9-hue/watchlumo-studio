"""Space Is Scary: rogue planets (loop). Usage: python3 rogue3.py still T.. | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import thud
import iron3 as I
OUT = "/home/claude/v3/rogue3"
WD = json.load(open("/home/claude/v23/words.json"))
def w(i): return WD[i][1]
END = 32.88
blink = M.blink
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0

# ---------------- pieces ----------------
_RG = {}
def rogue(im, x, y, r, rim=0.35, light=(1.0, -0.3)):
    """pitch-black planet: faint icy texture, thin starlit rim on one side"""
    r = int(r)
    if r not in _RG:
        yy, xx = np.mgrid[-r:r, -r:r].astype(np.float32); d = np.sqrt(xx ** 2 + yy ** 2) / r
        tex = 0.5 + 0.5 * np.sin(xx / r * 9 + 2 * np.sin(yy / r * 5)) * np.sin(yy / r * 7)
        _RG[r] = (xx, yy, d, tex)
    xx, yy, d, tex = _RG[r]; inside = d <= 1
    lx, ly = light; ndl = np.clip((xx * lx + yy * ly) / r, 0, 1); rimk = np.clip((d - 0.82) / 0.18, 0, 1) * ndl
    R = 10 + 6 * tex + 120 * rim * rimk; G = 12 + 8 * tex + 150 * rim * rimk; B = 20 + 12 * tex + 200 * rim * rimk
    spr = Image.fromarray(np.stack([R, G, B], -1).clip(0, 255).astype(np.uint8)).convert("RGBA"); spr.putalpha(Image.fromarray((inside * 255).astype(np.uint8)))
    im.alpha_composite(spr, (int(x - r), int(y - r)))
def lumo(T, x, fy, s, **kw):
    r = I.astro(T, x, fy, s, look=(1, 0.1), mouth="smile"); r.__dict__.update(kw); return r
def torch(c0, r, ang=-0.15, L=900, a=70):
    """torch in front hand with a soft beam"""
    hx, hy = r.hand_pos; s = r.s; ca, sa = math.cos(ang), math.sin(ang)
    lay = Cv(); spread = 0.22
    lay.poly([(hx + ca * 40 * s, hy + sa * 40 * s), (hx + math.cos(ang - spread) * L, hy + math.sin(ang - spread) * L), (hx + math.cos(ang + spread) * L, hy + math.sin(ang + spread) * L)], (255, 240, 180, 110))
    lay.poly([(hx + ca * 40 * s, hy + sa * 40 * s), (hx + math.cos(ang - spread * 0.45) * L * 0.8, hy + math.sin(ang - spread * 0.45) * L * 0.8), (hx + math.cos(ang + spread * 0.45) * L * 0.8, hy + math.sin(ang + spread * 0.45) * L * 0.8)], (255, 250, 220, 120))
    c0.im.alpha_composite(lay.im.filter(ImageFilter.GaussianBlur(14)))
    c0.line([(hx - ca * 10 * s, hy - sa * 10 * s), (hx + ca * 46 * s, hy + sa * 46 * s)], (60, 62, 72), 22 * s); c0.circ(hx + ca * 46 * s, hy + sa * 46 * s, 13 * s, (255, 245, 200))
def drift_pose(r, T):
    r.bob = 20 * math.sin(T * 1.3); r.tilt = 0.15 * math.sin(T * 0.9)
    r.footR = (30, 30 + 12 * math.sin(T * 1.1)); r.footL = (-30, 10 + 12 * math.sin(T * 1.1 + 1)); r.kneeR = 0.25; r.kneeL = -0.2

# ---------------- hook / loop ----------------
LOOPL = END - (w(112) - 0.05)
def hook_scene(Tm, label, label_t):
    lp = math.sin(math.pi * Tm / END)
    im = space3(Tm, 30 + 70 * lp, 0)
    rogue(im, 300, 760, 560 + 60 * lp, rim=0.8, light=(0.9, 0.4))
    c = Cv(); r = lumo(Tm, 440, 1620, 1.25, handR=(150, 40), look=(1, 0.2)); drift_pose(r, Tm - END if Tm > END / 2 else Tm)
    if Tm > END - 0.4 or Tm < 0.2: r.blink = 0
    r.draw(c); I.helmet(c, r, glare=(170, 200, 255)); torch(c, r, -0.12); im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    kinetic(o, label, label_t, 230, 70, red=("NO", "SUN"))
    return finish(o, Tm, lut=LUT_NIGHT, bloom=0.35, vig=0.9)
def s_hook(t, d, T): return hook_scene(T % END, "A PLANET WITH NO SUN", T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, "A PLANET WITH NO SUN", T - (w(112) - 0.05))

# ---------------- kicked out ----------------
def s_kick(t, d, T):
    im = space3(T, 60, 0); cx, cy = 540, 1120
    sun3(im, cx, cy, 70, T)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for rr in (170, 300, 430): dl.ellipse([cx - rr, cy - rr * 0.45, cx + rr, cy + rr * 0.45], outline=(255, 255, 255, 50), width=3)
    im.alpha_composite(lay)
    a1 = T * 1.1; I.jupiter(im, cx + 300 * math.cos(a1), cy + 135 * math.sin(a1), 60, T)
    planet3(im, cx + 170 * math.cos(T * 1.8 + 2), cy + 76 * math.sin(T * 1.8 + 2), 26, T)
    tk = w(21); k = clamp((T - tk) / 1.6) if T > tk else 0
    a2 = T * 0.7 + 4
    px, py = cx + 430 * math.cos(a2), cy + 193 * math.sin(a2)
    if k > 0:
        ex, ey = cx + 430 * math.cos(tk * 0.7 + 4), cy + 193 * math.sin(tk * 0.7 + 4)
        px, py = lerp(ex, 1400, eout(k)), lerp(ey, -300, eout(k) ** 1.4)
        tr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dt = ImageDraw.Draw(tr)
        pts = [(lerp(ex, 1400, eout(q * k)), lerp(ey, -300, eout(q * k) ** 1.4)) for q in np.linspace(0, 1, 20)]
        dt.line(pts, fill=(200, 220, 255, 140), width=10); im.alpha_composite(tr.filter(ImageFilter.GaussianBlur(4)))
    rogue(im, px, py, 46, rim=0.9, light=(-1, 0.2))
    dd = ImageDraw.Draw(im)
    if k > 0.05: dd.text((px - 20, py + 80), "BYE", font=F(46, True), fill=(200, 220, 255), anchor="mm")
    o = zoom(im, 1.0)
    if T < w(18): kinetic(o, "A ROGUE PLANET", T - (w(13) - 0.1), 230, 80, red=("ROGUE",))
    elif T < w(31): kinetic(o, "KICKED OUT OF ITS SYSTEM", T - w(18), 230, 58, red=("KICKED",))
    else: kinetic(o, "NOW IT JUST WANDERS", T - w(31), 230, 66, red=("WANDERS",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.8)

# ---------------- trillions ----------------
def build_galaxy():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); rr = np.random.default_rng(8)
    for i in range(5000):
        arm = i % 2; t_ = rr.uniform(0.2, 3.2); ang = t_ * 1.6 + arm * math.pi + rr.normal(0, 0.25)
        rad = 60 + t_ * 130 + rr.normal(0, 25); x = 540 + rad * math.cos(ang); y = 1120 + rad * math.sin(ang) * 0.62
        s_ = rr.uniform(1, 3); col = [(255, 255, 255), (190, 210, 255), (255, 220, 190)][i % 3]
        d.ellipse([x - s_, y - s_, x + s_, y + s_], fill=col + (int(rr.uniform(120, 255)),))
    glow(im, 540, 1120, 300, (255, 230, 190), 200)
    return im
GAL = build_galaxy()
RRD = np.random.default_rng(5); DARKS = [(540 + RRD.normal(0, 330), 1120 + RRD.normal(0, 210), RRD.uniform(0, 1)) for _ in range(260)]
def s_trill(t, d, T):
    im = space3(T, 90, 0); g = GAL.rotate(T * 3, center=(540, 1120)); im.alpha_composite(g)
    fill = clamp((T - w(45)) / 1.4) if T > w(45) else 0
    dd = ImageDraw.Draw(im)
    for x, y, q in DARKS:
        if q < fill: dd.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(8, 10, 18), outline=(110, 140, 200), width=2)
    o = zoom(im, 1.0)
    k20 = popk(T, w(52) - 0.1)
    if k20:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle([140, 1560, 940, 1860], radius=40, fill=NAVY + (235,)); o.alpha_composite(lay)
        dl = ImageDraw.Draw(o); glow(o, 260, 1710, 120, (255, 230, 160), 200); dl.ellipse([235, 1685, 285, 1735], fill=(255, 245, 210))
        dl.text((380, 1710), "=", font=F(90, True), fill=WHITE, anchor="mm")
        n = int(20 * min(1, k20 * 1.2))
        for i in range(n):
            gx, gy = 470 + (i % 10) * 44, 1650 + (i // 10) * 70; dl.ellipse([gx - 19, gy - 19, gx + 19, gy + 19], fill=(10, 12, 20), outline=(150, 180, 240), width=5)
        dl.text((680, 1820), "20 ROGUE PLANETS PER STAR", font=F(36, True), fill=(200, 210, 235), anchor="mm")
    if T < w(40): kinetic(o, "IT'S NOT ALONE", T - (w(36) - 0.1), 230, 80, red=("NOT",))
    elif T < w(51): kinetic(o, "MAYBE TRILLIONS", T - w(40), 230, 80, red=("TRILLIONS",))
    else: kinetic(o, "20 FOR EVERY STAR", T - w(51), 230, 76, red=("20",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.8)

# ---------------- never see it coming ----------------
def s_dark(t, d, T):
    im = space3(T, 120 + t * 8, 0)
    loom = 600 + 40 * t
    rogue(im, 200, 900, loom, rim=0.2 + 0.15 * clamp((T - w(66)) / 0.6), light=(1, 0.2))
    c = Cv(); r = lumo(T, 520, 1700, 1.2, handR=(150, 40), look=(1, 0.0), mouth="smile"); drift_pose(r, T); r.draw(c); I.helmet(c, r, glare=(170, 200, 255)); torch(c, r, -0.05, 700); im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    if T < w(62): kinetic(o, "YOU'D NEVER SEE ONE COMING", T - (w(56) - 0.1), 230, 54, red=("NEVER",))
    else: kinetic(o, "THEY'RE PITCH BLACK", T - w(62), 230, 72, red=("BLACK",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.3, vig=1.1)

# ---------------- flicker ----------------
def lightcurve(o, T, k, x0=140, y0=1560, wd=800, ht=260, spike_at=0.5):
    d = ImageDraw.Draw(o); d.rounded_rectangle([x0 - 30, y0 - 30, x0 + wd + 30, y0 + ht + 30], radius=30, fill=NAVY + (235,))
    pts = []
    for i in range(101):
        q = i / 100
        if q > k: break
        b = math.exp(-((q - spike_at) / 0.05) ** 2); pts.append((x0 + q * wd, y0 + ht - 40 - b * (ht - 70) + 3 * math.sin(i * 1.7)))
    if len(pts) > 1: d.line(pts, fill=(255, 220, 120), width=7)
    d.text((x0, y0 - 2), "BRIGHTNESS", font=F(30, True), fill=(170, 180, 210), anchor="lt")
def s_flick(t, d, T):
    im = space3(T, 150, 0); sx, sy = 540, 900
    ts, te = w(78) - 0.3, w(90) + 0.4; k = clamp((T - (w(68) - 0.1)) / (te - (w(68) - 0.1)))
    px = lerp(-250, 1330, k); over = math.exp(-((px - sx) / 110) ** 2)
    glow(im, sx, sy, 260 + 300 * over, (255, 230, 170), int(150 + 100 * over)); glow(im, sx, sy, 120 + 200 * over, (255, 250, 230), 230)
    d_ = ImageDraw.Draw(im); rs = 40 + 30 * over; d_.ellipse([sx - rs, sy - rs, sx + rs, sy + rs], fill=(255, 250, 235))
    if over > 0.2:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for j in range(3): rr_ = 150 + j * 70 + 40 * over; dl.ellipse([sx - rr_, sy - rr_, sx + rr_, sy + rr_], outline=(255, 240, 200, int(140 * over)), width=6)
        im.alpha_composite(lay)
    rogue(im, px, sy + 190, 130, rim=0.35, light=(0.2, -1))
    o = zoom(im, 1.0)
    lightcurve(o, T, k)
    if T < w(83): kinetic(o, "IT DRIFTS IN FRONT OF A STAR", T - (w(68) - 0.1), 230, 52, red=("STAR",))
    else: kinetic(o, "THE STAR FLICKERS BRIGHTER", T - w(83), 230, 54, red=("BRIGHTER",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5, vig=0.8)

# ---------------- NASA control room ----------------
def build_ctrl():
    im = I.vgrad((26, 34, 60), (14, 18, 34)); c = Cv()
    c.rect(120, 420, 960, 1000, (40, 46, 70), 24); c.rect(140, 440, 940, 980, (10, 16, 30), 16)   # wall screen
    for x in range(0, W, 180): c.rect(x + 10, 1060, x + 170, 1110, (34, 40, 62), 8)
    c.rect(0, 1500, W, H, (30, 34, 50)); c.rect(560, 1300, 1080, 1360, (70, 76, 96), 10); c.rect(600, 1360, 640, 1520, (50, 54, 70)); c.rect(1000, 1360, 1040, 1520, (50, 54, 70))
    c.rect(700, 1160, 900, 1300, (40, 44, 60), 10); c.rect(712, 1172, 888, 1288, (30, 120, 160), 6)   # desk monitor
    im.alpha_composite(c.out()); return im
CTRL = build_ctrl()
def s_nasa(t, d, T):
    im = CTRL.copy()
    k = clamp(t / 1.2); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); pts = []
    for i in range(101):
        q = i / 100
        if q > k: break
        b = math.exp(-((q - 0.6) / 0.05) ** 2); pts.append((170 + q * 740, 900 - b * 360 + 4 * math.sin(i * 1.9)))
    if len(pts) > 1: dl.line(pts, fill=(255, 220, 120, 255), width=8)
    dl.text((170, 470), "ROMAN TELESCOPE · LIVE", font=F(34, True), fill=(140, 200, 255, 255), anchor="lt")
    if k > 0.65:
        dl.ellipse([170 + 0.6 * 740 - 50, 540 - 50 + 40, 170 + 0.6 * 740 + 50, 540 + 50 + 40], outline=RED + (255,), width=8)
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(3))); im.alpha_composite(lay)
    c = Cv()
    a = Rig(x=300, fy=1760, s=1.15, face=1, outfit="labcoat", glasses=True, hair="puff", look=(0.6, -1), mouth="open" if k > 0.65 else "smile",
            handR=(120, -150) if k > 0.65 else (22, 236), handshapeR="point"); a.blink = blink(T); a.draw(c)
    b = Rig(x=820, fy=1760, s=1.1, face=-1, look=(1, -0.6), mouth="grin" if k > 0.75 else "flat", col=((70, 90, 140), (56, 72, 116)), handR=(80, 90), handL=(40, 120)); b.blink = blink(T, 1.7); b.draw(c)
    hx, hy = b.P(0, 640); c.arc([hx - 80 * b.s, hy - 90 * b.s, hx + 80 * b.s, hy + 40 * b.s], 180, 360, (60, 60, 70), 10 * b.s); c.circ(hx - 78 * b.s, hy - 10 * b.s, 16 * b.s, (60, 60, 70))
    im.alpha_composite(c.out())
    o = zoom(im, 1.0)
    if T < w(95): kinetic(o, "NASA'S ROMAN TELESCOPE", T - (w(91) - 0.1), 230, 60, red=("ROMAN",))
    else: kinetic(o, "IS GOING TO HUNT THEM", T - w(95), 230, 62, red=("HUNT",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.8)

# ---------------- back garden ----------------
def build_garden():
    im = I.vgrad((10, 14, 36), (34, 40, 80)); im.alpha_composite(I.vgrad((0, 0, 0), (0, 0, 0)).point(lambda v: 0))
    st = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(st); rr = np.random.default_rng(2)
    for i in range(260): x, y, s_ = rr.uniform(0, W), rr.uniform(0, 1300), rr.uniform(1, 3.2); d.ellipse([x - s_, y - s_, x + s_, y + s_], fill=(255, 255, 255, int(rr.uniform(120, 255))))
    im.alpha_composite(st); c = Cv()
    c.poly([(560, 1250), (820, 1060), (1080, 1250)], (20, 22, 34)); c.rect(600, 1250, 1080, 1620, (24, 26, 40)); c.rect(700, 1320, 820, 1430, (255, 210, 120), 6)
    for x in range(-20, 620, 70): c.rect(x, 1380, x + 56, 1640, (40, 36, 46), 8)
    c.rect(0, 1600, W, H, (20, 40, 30))
    im.alpha_composite(c.out()); return im
GARDEN = build_garden()
def s_garden(t, d, T):
    im = GARDEN.copy(); c = Cv()
    r = Rig(x=380, fy=1820, s=1.25, face=1, col=I.SUIT, look=(0.3, -1), mouth="smile", handR=(110, -170) if T > w(110) else (22, 236), handshapeR="point"); r.blink = blink(T, 0.5); r.draw(c)
    hl = Cv(); I._helmet(hl, r, (170, 200, 255))   # helmet held at his side under the arm
    im.alpha_composite(c.out())
    pan = ease(clamp((T - w(111)) / 1.2)) if T > w(111) else 0
    o = zoom(im, 1.0)
    if pan > 0:
        o = o.crop((0, int(-500 * pan) if False else 0, W, H))
    if T < w(111): kinetic(o, "NEXT TIME YOU LOOK UP", T - (w(101) - 0.1), 230, 66, red=("UP",))
    else: kinetic(o, "REMEMBER...", T - w(111), 230, 80, red=())
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.35, vig=1.0)

SH = [(0, s_hook), (w(13) - .1, s_kick), (w(36) - .1, s_trill), (w(56) - .1, s_dark), (w(68) - .1, s_flick), (w(91) - .1, s_nasa), (w(101) - .1, s_garden), (w(112) - .05, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/rg_{T:05.2f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.22)
    for t_ in [w(18), w(31), w(40), w(51), w(62), w(83), w(95), w(111)]: place(fx, t_, pop(), 0.28)
    for t_ in [w(52), w(89)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.7)
    for t_ in [w(21)]: place(fx, t_, thud(), 0.5)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/v23/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
