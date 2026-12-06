"""Style 3.1: Lost in the Amazon, Part 1 (comments decide). Usage: python3 amz1.py still T.. | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import inset, thud
OUT = "/home/claude/v3/amz1"
WD = json.load(open("/home/claude/v20/words.json"))
def w(i): return WD[i][1]
blink = M.blink
END = 26.92
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0
def vgrad(a, b, h=H):
    k = np.linspace(0, 1, h)[:, None]; arr = (np.array(a) * (1 - k) + np.array(b) * k)[:, None, :] * np.ones((1, W, 1)); return Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
def leaf(c, x, y, L, ang, col, wd=0.32):
    ca, sa = math.cos(ang), math.sin(ang); pts = []
    for k in range(13):
        q = k / 12; r = math.sin(q * math.pi) * L * wd; pts.append((x + ca * q * L - sa * r, y + sa * q * L + ca * r))
    for k in range(12, -1, -1):
        q = k / 12; r = math.sin(q * math.pi) * L * wd; pts.append((x + ca * q * L + sa * r, y + sa * q * L - ca * r))
    c.poly(pts, col); c.line([(x, y), (x + ca * L * 0.9, y + sa * L * 0.9)], shade(col, 0.75), max(2, L * 0.03))
def frond(c, x, y, L, ang, col, n=7):
    for k in range(n):
        a = ang + (k - n / 2) * 0.28; leaf(c, x, y, L * (0.8 + 0.2 * math.sin(k)), a, shade(col, 0.9 + 0.04 * k))

# ---------------- jungle set ----------------
def build_jungle():
    im = vgrad((150, 196, 150), (60, 110, 70)); rr = np.random.default_rng(4)
    c = Cv()
    for k in range(9):  # far trunks
        x = rr.uniform(0, W); c.rect(x - 26, 0, x + 26, 1500, (90, 130, 96))
    im.alpha_composite(c.out().filter(ImageFilter.GaussianBlur(6)))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(4): x = 120 + k * 260; d.polygon([(x, 0), (x + 90, 0), (x + 300, 1700), (x + 180, 1700)], fill=(255, 250, 210, 40))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30)))
    c = Cv()
    for x in (60, 1000): c.rect(x - 60, 0, x + 60, 1700, (70, 54, 40)); c.line([(x - 30, 200), (x - 20, 1700)], (60, 46, 34), 10)
    c.line([(60, 400), (300, 560), (520, 500)], (60, 90, 50), 14); c.line([(1000, 300), (820, 460)], (60, 90, 50), 12)   # vines
    for x, y, L, a in ((0, 300, 330, 0.3), (1080, 260, 330, 2.8), (0, 900, 300, -0.1), (1080, 980, 300, 3.3)): frond(c, x, y, L, a, (40, 110, 56))
    c.rect(0, 1600, W, H, (74, 58, 40))
    for k in range(40): x = rr.uniform(0, W); y = rr.uniform(1620, H); c.ell(x - 20, y - 6, x + 20, y + 6, (96, 74, 46))
    im.alpha_composite(c.out()); return im
JUNGLE = build_jungle()
def fg_leaves(c, T, sway=1.0):
    for x, y, L, a in ((-40, 1900, 420, -1.0), (1120, 1900, 420, 4.1), (-40, 1500, 300, -0.4), (1120, 1450, 320, 3.5)):
        frond(c, x, y, L, a + 0.03 * math.sin(T * 1.5 + x) * sway, (30, 86, 44), 6)
def you(T, x=540, fy=1760, s=1.4, **kw):
    r = Rig(x=x, fy=fy, s=s, face=1, barefoot=True, col=HOODIE, mouth="frown", brow=0.6, look=(math.sin(T * 1.7), 0.0)); r.__dict__.update(kw); r.blink = blink(T); return r
def qmarks(im, T, t0, pts):
    d = ImageDraw.Draw(im)
    for k, (x, y, sz) in enumerate(pts):
        kk = popk(T, t0 + k * 0.15)
        if kk: d.text((x, y + 6 * math.sin(T * 3 + k)), "?", font=F(int(sz * min(1.05, kk)), True), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(20, 40, 24))

def s_wake(t, d, T):
    out = JUNGLE.copy(); c = Cv()
    r = you(T); k = clamp(t / 0.6); r.squash = lerp(0.92, 1.0, eout(k)); r.draw(c)
    fg_leaves(c, T); out.alpha_composite(c.out())
    qmarks(out, T, w(10), ((300, 620, 120), (790, 600, 140)))
    o = zoom(out, keyed(t, [(0, 1.25), (d, 1.12)]), 540, 1150)
    if T < w(9): kinetic(o, "YOU WAKE UP IN THE AMAZON", T + 0.6, 230, 60, red=("AMAZON",))
    else: kinetic(o, "NO IDEA HOW YOU GOT HERE", T - w(9), 230, 60, red=("HOW",))
    return finish(o, T)
def phone_dead(im_, d_, x, y, r):
    d2 = ImageDraw.Draw(im_); d2.rounded_rectangle([x - r * 0.38, y - r * 0.68, x + r * 0.38, y + r * 0.68], radius=int(r * 0.12), fill=(30, 30, 36))
    d2.rounded_rectangle([x - r * 0.32, y - r * 0.58, x + r * 0.32, y + r * 0.58], radius=int(r * 0.08), fill=(12, 12, 16))
    d2.rounded_rectangle([x - r * 0.2, y - r * 0.1, x + r * 0.16, y + r * 0.12], radius=6, outline=RED, width=int(r * 0.04)); d2.rectangle([x + r * 0.16, y - r * 0.04, x + r * 0.22, y + r * 0.06], fill=RED)
    d2.rectangle([x - r * 0.16, y - r * 0.06, x - r * 0.12, y + r * 0.08], fill=RED)
def shoe_gone(im_, d_, x, y, r):
    d2 = ImageDraw.Draw(im_); u = r / 100
    d2.polygon([(x - 62 * u, y + 20 * u), (x - 58 * u, y - 30 * u), (x - 20 * u, y - 34 * u), (x + 10 * u, y - 6 * u), (x + 60 * u, y + 2 * u), (x + 66 * u, y + 20 * u)], fill=(240, 240, 244))
    d2.rounded_rectangle([x - 66 * u, y + 16 * u, x + 70 * u, y + 34 * u], radius=int(8 * u), fill=(200, 60, 60))
    for k in range(3): d2.line([(x - 40 * u + k * 14 * u, y - 24 * u + k * 6 * u), (x - 28 * u + k * 14 * u, y - 30 * u + k * 6 * u)], fill=(120, 120, 130), width=int(4 * u))
    for sg in (-1, 1): d2.line([(x - 50 * u, y - 46 * u * sg), (x + 50 * u, y + 46 * u * sg)], fill=RED, width=int(10 * u))
def s_items(t, d, T):
    out = JUNGLE.copy(); c = Cv(); r = you(T, look=(0, 0.8) if T > w(21) else (0.5, 0.5)); r.draw(c); fg_leaves(c, T); out.alpha_composite(c.out())
    o = zoom(out, keyed(t, [(0, 1.05), (d, 1.1)]), 540, 1250)
    inset(o, 230, 520, 160, popk(T, w(19) - 0.1), phone_dead, bg=(40, 50, 70))
    inset(o, 850, 520, 160, popk(T, w(22) - 0.1), shoe_gone, bg=(40, 50, 70))
    if T < w(21): kinetic(o, "PHONE: DEAD", T - (w(18) - 0.1), 230, 80, red=("DEAD",))
    else: kinetic(o, "SHOES: GONE", T - w(21), 230, 80, red=("GONE",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)
def s_rustle(t, d, T):
    tb = w(27); out = JUNGLE.copy()
    sh = (0.5 + 0.5 * math.sin(T * 30)) * (1 if tb < T < tb + 1.4 else 0)
    c = Cv()
    # dark thicket behind
    c.ell(560, 640, 1140, 1300, (22, 54, 30)); c.ell(700, 520, 1160, 1000, (26, 62, 34))
    for k in range(10):
        a = -math.pi + k * 0.38; frond(c, 860 + 280 * math.cos(a) * 0.9 + 20 * sh * (k % 2 * 2 - 1), 900 + 320 * math.sin(a) * 0.9 + 120, 220, a, (34, 84, 44), 4)
    for k in range(5): frond(c, 860 + 25 * sh * (k % 2 * 2 - 1), 1200, 300, -1.0 - k * 0.3, (40, 96, 50), 4)
    out.alpha_composite(c.out())
    if T > w(29):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); a = int(255 * clamp((T - w(29)) / 0.3)); bl = 1 if (T % 2.4) < 0.1 else 0
        for ex in (850, 930): dl.ellipse([ex - 22, 820 - 14 + 12 * bl, ex + 22, 820 + 14 - 12 * bl], fill=(255, 210, 60, a))
        out.alpha_composite(lay.filter(ImageFilter.GaussianBlur(5))); out.alpha_composite(lay)
    c = Cv(); scared = T > w(29)
    r = you(T, x=380, look=(1, -0.2) if scared else (math.sin(T * 1.7), 0), mouth="open" if scared else "frown", brow=1.0 if scared else 0.6,
            handR=(70, 150) if scared else (22, 236), handL=(-70, 150) if scared else (-22, 236)); r.draw(c)
    fg_leaves(c, T, 1 + 3 * sh); out.alpha_composite(c.out())
    o = zoom(out, keyed(t, [(0, 1.0), (d, 1.12)]), 700, 1100, shake=8 * sh, T=T)
    kinetic(o, "SOMETHING JUST MOVED", T - (w(25) - 0.1), 230, 70, red=("MOVED",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.3, vig=1.2)

# ---------------- fork ----------------
def build_fork():
    im = vgrad((170, 210, 220), (110, 160, 110)); c = Cv()
    c.poly([(0, 980), (0, 640), (320, 560), (520, 900)], (64, 124, 74))       # west hill (left)
    c.poly([(300, 1000), (700, 760), (1080, 900), (1080, 1000)], (78, 140, 86))
    c.rect(0, 990, W, H, (86, 150, 84))
    c.poly([(330, 1010), (750, 1000), (820, 1040), (260, 1050)], (90, 170, 210))   # river ahead (north)
    for k in range(5): c.line([(360 + k * 85, 1024), (410 + k * 85, 1022)], (200, 235, 250), 6)
    c.poly([(470, H), (620, H), (575, 1260), (525, 1260)], (150, 120, 80))      # trunk
    c.poly([(525, 1262), (575, 1262), (560, 1040), (535, 1040)], (150, 120, 80)) # north branch
    c.poly([(525, 1300), (560, 1262), (180, 930), (150, 945)], (150, 120, 80))   # west branch up the hill
    for x, y, L, a in ((-40, 1560, 330, -0.5), (1120, 1560, 330, 3.6)): frond(c, x, y, L, a, (40, 100, 52), 6)
    im.alpha_composite(c.out()); return im
FORK = build_fork()
def sign(d, x, y, txt, col, dirn):
    d.rectangle([x - 8, y, x + 8, y + 170], fill=(110, 80, 50))
    if dirn == "left": pts = [(x + 150, y - 40), (x - 110, y - 40), (x - 150, y), (x - 110, y + 40), (x + 150, y + 40)]; tx = x + 10
    else: pts = [(x - 120, y - 40), (x + 120, y - 40), (x + 120, y + 40), (x - 120, y + 40)]; tx = x
    d.polygon(pts, fill=col); d.text((tx, y), txt, font=F(50, True), fill=WHITE, anchor="mm")
    if dirn == "up": d.polygon([(x - 40, y - 44), (x + 40, y - 44), (x, y - 90)], fill=col)
def smoke(im, x, y, T, k=1.0):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(10):
        q = ((T * 0.25 + i / 10) % 1); r = 30 + 90 * q; a = int(150 * (1 - q) * k)
        d.ellipse([x + 60 * q * math.sin(i) + 40 * q - r, y - 520 * q - r, x + 60 * q * math.sin(i) + 40 * q + r, y - 520 * q + r], fill=(200, 200, 205, a))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))
def s_fork(t, d, T):
    out = FORK.copy(); smoke(out, 220, 760, T, popk(T, w(47) - 0.1) and 1.0)
    d_ = ImageDraw.Draw(out)
    if T > w(55):  # someone near the smoke
        a = int(255 * clamp((T - w(55)) / 0.4)); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.ellipse([296, 700, 336, 740], fill=(20, 20, 26, a)); dl.rounded_rectangle([292, 738, 340, 820], radius=14, fill=(20, 20, 26, a)); out.alpha_composite(lay)
    c = Cv(); r = you(T, x=880, fy=1900, s=1.0, face=-1, look=(1, -0.6) if T < w(43) else (1, -0.2)); r.draw(c); out.alpha_composite(c.out())
    d_ = ImageDraw.Draw(out)
    kn = popk(T, w(37) - 0.1); kw_ = popk(T, w(45) - 0.1)
    if kn: sign(d_, 640, 1180 - 40 * (1 - min(1, kn)), "NORTH", (40, 110, 190), "up")
    if kw_: sign(d_, 300, 1260 - 40 * (1 - min(1, kw_)), "WEST", (200, 100, 40), "left")
    o = zoom(out, keyed(t, [(0, 1.0), (d, 1.08)]), 540, 1100)
    if T > w(55): qmarks(o, T, w(55), ((380, 620, 90),))
    if T < w(43): kinetic(o, "NORTH: RUNNING WATER", T - (w(35) - 0.1), 230, 64, red=("WATER",))
    elif T < w(52): kinetic(o, "WEST: SMOKE", T - w(43), 230, 80, red=("SMOKE",))
    else: kinetic(o, "SOMEONE'S OUT THERE", T - w(52), 230, 66, red=("SOMEONE'S",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)

# ---------------- choice ----------------
def card(o, x, y, wd, ht, k, col, letter, title, T, art):
    if k <= 0: return
    s_ = min(1.05, k); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = x - wd / 2 * s_, y - ht / 2 * s_, x + wd / 2 * s_, y + ht / 2 * s_
    dl.rounded_rectangle([x0 + 10, y0 + 14, x1 + 10, y1 + 14], radius=40, fill=(0, 0, 0, 90)); lay = lay.filter(ImageFilter.GaussianBlur(10)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle([x0, y0, x1, y1], radius=int(40 * s_), fill=col + (255,)); dl.rounded_rectangle([x0 + 14, y0 + 14, x1 - 14, y1 - 14], radius=int(30 * s_), outline=(255, 255, 255, 200), width=6)
    o.alpha_composite(lay); art(o, x, y - 40 * s_, s_)
    dd = ImageDraw.Draw(o); dd.text((x, y0 + 110 * s_), letter, font=F(int(150 * s_), True), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=shade(col, 0.6))
    dd.text((x, y1 - 90 * s_), title, font=F(int(56 * s_), True), fill=WHITE, anchor="mm")
def art_water(o, x, y, s):
    d = ImageDraw.Draw(o)
    for k in range(3):
        yy = y + (k - 1) * 70 * s; d.line([(x - 140 * s + 280 * s * q / 20, yy + 18 * s * math.sin(q * 0.9 + k)) for q in range(21)], fill=WHITE, width=int(16 * s))
def art_smoke(o, x, y, s):
    d = ImageDraw.Draw(o)
    for k, (dx, dy, r) in enumerate(((0, -40, 34), (24, -100, 40), (-6, -168, 46))): d.ellipse([x + dx * s - r * s, y + dy * s - r * s, x + dx * s + r * s, y + dy * s + r * s], fill=(225, 225, 232))
    d.line([(x - 90 * s, y + 130 * s), (x + 90 * s, y + 80 * s)], fill=(110, 70, 40), width=int(26 * s)); d.line([(x - 90 * s, y + 80 * s), (x + 90 * s, y + 130 * s)], fill=(96, 60, 34), width=int(26 * s))
    d.polygon([(x - 60 * s, y + 100 * s), (x - 30 * s, y + 10 * s), (x, y - 20 * s), (x + 34 * s, y + 20 * s), (x + 60 * s, y + 100 * s)], fill=(255, 150, 40))
    d.polygon([(x - 30 * s, y + 100 * s), (x, y + 30 * s), (x + 30 * s, y + 100 * s)], fill=(255, 225, 90))
def s_choice(t, d, T):
    out = FORK.copy(); smoke(out, 220, 760, T); out = out.filter(ImageFilter.GaussianBlur(10))
    lay = Image.new("RGBA", (W, H), (10, 16, 30, 120)); out.alpha_composite(lay)
    o = zoom(out, 1.05, 540, 1000)
    ka, kb = popk(T, w(64) - 0.1), popk(T, w(69) - 0.1)
    hl = 1 if T > w(75) else 0
    card(o, 280, 1040, 440, 760, ka * (1 + 0.03 * hl * math.sin(T * 6)), (40, 110, 190), "A", "WATER", T, art_water)
    card(o, 800, 1040, 440, 760, kb * (1 + 0.03 * hl * math.sin(T * 6 + 1.5)), (200, 100, 40), "B", "SMOKE", T, art_smoke)
    if T < w(75): kinetic(o, "WHICH WAY?", T - (w(63) - 0.1), 230, 90, red=("WAY?",))
    else:
        kinetic(o, "COMMENT A OR B", T - w(75), 230, 84, red=("A", "B"))
        kp = popk(T, w(80))
        if kp:
            d_ = ImageDraw.Draw(o); y = 1600 + 14 * math.sin(T * 5)
            d_.rounded_rectangle([540 - 380 * min(1, kp), y - 60, 540 + 380 * min(1, kp), y + 60], radius=60, fill=RED)
            if kp > 0.6: d_.text((540, y), "YOU DECIDE PART 2", font=F(62, True), fill=WHITE, anchor="mm")
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)

SH = [(0, s_wake), (w(18) - .1, s_items), (w(25) - .1, s_rustle), (w(35) - .1, s_fork), (w(63) - .1, s_choice)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/az_{T:.2f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:]: place(fx, a - 0.16, whoosh(), 0.22)
    for t_ in [w(9), w(19), w(22), w(37), w(45), w(64), w(69), w(80)]: place(fx, t_, pop(), 0.28)
    for t_ in [w(75)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.8)
    for t_ in [w(27), w(55)]: place(fx, t_, thud(), 0.6)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/v20/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
