"""Style 3.1 epic POV: You jumped into Jupiter (loop). Usage: python3 jup3.py still T.. | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import thud
import iron3 as I
OUT = "/home/claude/v3/jup3"
WD = json.load(open("/home/claude/v22/words.json"))
def w(i): return WD[i][1]
END = 34.80
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0
astro, helmet = I.astro, I.helmet

# ---------------- Jupiter cloud strip (tileable vertically) ----------------
SH_ = 3000
def build_strip():
    yy, xx = np.mgrid[0:SH_, 0:W].astype(np.float32)
    P = 2 * np.pi / SH_
    turb = 40 * np.sin(xx / 140 + 3 * np.sin(yy * P * 7)) + 25 * np.sin(xx / 60 + yy * P * 23)
    v = 0.5 + 0.35 * np.sin((yy + turb) * P * 9) + 0.15 * np.sin((yy + turb * 0.5) * P * 21)
    cols = np.array([[236, 222, 194], [214, 170, 118], [168, 110, 72], [226, 190, 140]], np.float32)
    idx = np.clip(v, 0, 0.999) * 3; i0 = idx.astype(int); f = (idx - i0)[..., None]
    rgb = cols[i0] * (1 - f) + cols[np.minimum(i0 + 1, 3)] * f
    rgb *= (0.9 + 0.1 * np.sin(xx / 37 + yy * P * 41))[..., None]
    im = Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).convert("RGBA")
    # great red spot
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    cx, cy = 820, 900
    for k in range(9):
        rx, ry = 300 - k * 30, 150 - k * 15; col = mix((200, 90, 60), (240, 150, 110), k / 8)
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col + (255,))
    for k in range(6): d.arc([cx - 280 + k * 40, cy - 135 + k * 20, cx + 280 - k * 40, cy + 135 - k * 20], 20 + k * 30, 200 + k * 30, fill=(255, 210, 170, 200), width=8)
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
    return im
STRIP = build_strip()
def jup_sky(T, speed=300.0, dark=0.0):
    im = I.scroll(STRIP, T * speed)
    if dark > 0: im.alpha_composite(Image.new("RGBA", (W, H), (40, 20, 30, int(255 * dark))))
    return im
def speedlines(im, T, n=26, col=(255, 250, 240), a=150):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); rr = np.random.default_rng(31)
    for i in range(n):
        x = rr.uniform(0, W); q = (rr.uniform() + T * rr.uniform(1.2, 2.0)) % 1; y = H + 200 - q * (H + 600); L = rr.uniform(150, 350)
        d.line([(x, y), (x, y + L)], fill=col + (a,), width=int(rr.uniform(3, 7)))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
def skydiver(T, x=540, fy=1500, s=1.25, **kw):
    r = astro(T, x, fy, s, mouth="open", mouth_k=1.2, look=(0, 0.6), brow=0.6); r.__dict__.update(kw)
    r.handR = (150 + 12 * math.sin(T * 6), -110); r.handL = (-150, -110 + 12 * math.sin(T * 6 + 1))
    r.footR = (70, 40 + 10 * math.sin(T * 5)); r.footL = (-70, 40 + 10 * math.sin(T * 5 + 2)); r.kneeR = 0.4; r.kneeL = -0.4
    return r

# ---------------- shots ----------------
LOOPL = END - w(106) + 0.05
def hook_scene(Tm, label_t):
    im = jup_sky(Tm); speedlines(im, Tm)
    c = Cv(); r = skydiver(Tm, 540, 1560, 1.3); r.draw(c); helmet(c, r, glare=(255, 240, 220)); im.alpha_composite(c.out())
    o = zoom(im, 1.08, 540, 1100, shake=3, T=Tm)
    kinetic(o, "YOU JUST JUMPED INTO JUPITER", label_t, 230, 58, red=("JUPITER",))
    return finish(o, Tm, bloom=0.35, vig=1.0)
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - (w(106) - 0.05))
def s_noground(t, d, T):
    dark = 0.15 + 0.55 * clamp(t / d)
    im = jup_sky(T, 380, dark); speedlines(im, T, 30, (255, 240, 220), 120)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)   # dotted "ground?" line rising past
    gy = lerp(1900, -200, clamp((T - w(13)) / 1.6)) if T > w(13) else 2100
    for x in range(0, W, 60): dl.line([(x, gy), (x + 34, gy)], fill=(255, 255, 255, 230), width=8)
    if -100 < gy < H: dl.rounded_rectangle([700, gy - 110, 1040, gy - 30], radius=30, fill=NAVY + (255,)); dl.text((870, gy - 70), "GROUND?", font=F(52, True), fill=WHITE, anchor="mm")
    im.alpha_composite(lay)
    c = Cv(); r = skydiver(T, 480, 1500, 1.15, look=(1, 0.6) if gy < 1500 else (0, 0.8)); r.draw(c); helmet(c, r, glare=(255, 230, 200)); im.alpha_composite(c.out())
    o = zoom(im, 1.0 + 0.02 * t, 540, 1100, shake=3, T=T)
    if T < w(16): kinetic(o, "THERE'S NO GROUND", T - (w(11) - 0.1), 230, 76, red=("NO",))
    else: kinetic(o, "JUST GAS... GETTING THICKER", T - w(16), 230, 56, red=("THICKER",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.35, vig=1.1)
def probe(c, x, y, s, T, broke=0.0):
    sq = 1 - 0.45 * broke
    # parachute
    if broke < 0.5:
        c.d.chord([(x - 150 * s) * K, (y - 420 * s) * K, (x + 150 * s) * K, (y - 220 * s) * K], 180, 360, fill=(240, 120, 60))
        for k in range(-2, 3): c.line([(x + k * 60 * s, y - 320 * s), (x, y - 70 * s)], (230, 230, 235), 3 * s)
    c.poly([(x - 90 * s, y - 60 * s * sq), (x + 90 * s, y - 60 * s * sq), (x + 60 * s, y + 40 * s * sq), (x - 60 * s, y + 40 * s * sq)], (150, 150, 160) if broke < 0.5 else (90, 80, 80))
    c.d.chord([(x - 95 * s) * K, (y + 10 * s * sq) * K, (x + 95 * s) * K, (y + 110 * s * sq) * K], 0, 180, fill=(120, 80, 50))
    c.rect(x - 30 * s, y - 40 * s * sq, x + 30 * s, y - 10 * s * sq, (60, 140, 220) if broke < 0.5 else (60, 60, 70), 6 * s)
def s_probe(t, d, T):
    tk = w(43); broke = clamp((T - tk) / 0.3) if T > tk else 0
    im = jup_sky(T, 300, 0.55); speedlines(im, T, 20, (255, 230, 200), 100)
    c = Cv(); r = skydiver(T, 330, 1700, 1.0, look=(1, -0.5) if T > w(27) else (0, 0.6)); r.draw(c); helmet(c, r, glare=(255, 230, 200))
    pk = popk(T, w(27) - 0.1); py = lerp(-300, 1100, eout(pk)) if pk else -400
    probe(c, 790 + 8 * math.sin(T * 3), py + 60 * broke * (T - tk), 1.3, T, broke)
    im.alpha_composite(c.out())
    if broke > 0:
        I.sparks(im, [(790 + 60 * math.cos(k), py + 30 * math.sin(k * 2)) for k in range(8)], T, 6)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for k in range(8):
            q = ((T * 0.8 + k / 8) % 1); dl.ellipse([790 - 40 - 50 * q + 30 * math.sin(k), py - 100 - 260 * q - 40, 790 + 40 + 50 * q + 30 * math.sin(k), py - 100 - 260 * q + 40], fill=(70, 60, 60, int(160 * (1 - q))))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))
    dd = ImageDraw.Draw(im)
    if T > w(34):   # 58 minute timer
        mins = int(58 * ease(clamp((T - w(34)) / (tk - w(34))))); col = RED if T > tk else WHITE
        dd.rounded_rectangle([600, 1500, 980, 1620], radius=24, fill=NAVY + (240,)); dd.text((790, 1560), f"00:{mins:02d}:00", font=F(72, True), fill=col, anchor="mm")
    o = zoom(im, 1.0, 540, 1100, shake=12 * (1 - clamp((T - tk) / 0.6)) if T > tk else 0, T=T)
    if T < w(33): kinetic(o, "NASA'S PROBE, 1995", T - (w(23) - 0.1), 230, 72, red=("1995",))
    elif T < tk: kinetic(o, "IT LASTED 58 MINUTES", T - w(33), 230, 64, red=("58",))
    else: kinetic(o, "CRUSHED AND COOKED", T - tk, 230, 72, red=("CRUSHED",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.4, vig=1.1)
METAL = None
def metal_surface(im, y, T):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if y < H:
        for k in range(int(max(0, y)), H, 6):
            q = (k - y) / max(1, H - y); g = int(lerp(230, 110, q) + 15 * math.sin(k * 0.08 + T * 3)); d.rectangle([0, k, W, k + 6], fill=(g, g + 4, g + 14, 255))
        for k in range(14):
            ry = y + 30 + k * 40; ph = T * 2 + k; d.arc([100 + 30 * math.sin(ph), ry, 980 + 30 * math.sin(ph), ry + 30], 10, 170, fill=(255, 255, 255, 120), width=5)
    im.alpha_composite(lay)
def s_ocean(t, d, T):
    ts = w(53)
    if T < ts:
        im = jup_sky(T, 300, 0.75); sy = lerp(H + 50, 1500, ease(clamp((T - w(45)) / (ts - w(45)))))
        metal_surface(im, sy, T)
        c = Cv(); r = skydiver(T, 540, 1300, 1.05, look=(0, 1)); r.draw(c); helmet(c, r, glare=(220, 230, 255)); im.alpha_composite(c.out())
        o = zoom(im, 1.0, 540, 1100, shake=3, T=T)
        kinetic(o, "THE GAS TURNS INTO...", T - (w(45) - 0.1), 230, 70, red=())
    else:
        im = vgrad3((180, 186, 200), (60, 64, 80)); u = T - ts
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); rr = np.random.default_rng(41)
        for k in range(40):
            x = rr.uniform(0, W); q = (rr.uniform() + T * rr.uniform(0.2, 0.5)) % 1; y = H - q * (H + 100); s_ = rr.uniform(6, 22)
            dl.ellipse([x + 15 * math.sin(T * 2 + k) - s_, y - s_, x + 15 * math.sin(T * 2 + k) + s_, y + s_], outline=(240, 245, 255, 200), width=4)
        for k in range(6): x = 100 + k * 190; dl.polygon([(x, 0), (x + 70, 0), (x + 220, H), (x + 140, H)], fill=(255, 255, 255, 22))
        im.alpha_composite(lay)
        c = Cv(); r = astro(T, 540, 1500 + 80 * ease(clamp(u / 4)), 1.2, look=(0.4, -0.6), mouth="open", brow=0.6, handR=(140, -40 + 20 * math.sin(T * 2)), handL=(-140, -40 + 20 * math.sin(T * 2 + 1)))
        r.footR = (40, 30); r.footL = (-40, 50); r.draw(c); helmet(c, r, glare=(240, 245, 255)); im.alpha_composite(c.out())
        if u < 0.6:
            sp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sp)
            for k in range(16): a = k / 16 * 2 * math.pi; L = 300 * u / 0.6; ds.ellipse([540 + math.cos(a) * L - 16, 900 + math.sin(a) * L * 0.6 - 16, 540 + math.cos(a) * L + 16, 900 + math.sin(a) * L * 0.6 + 16], fill=(235, 240, 250, int(255 * (1 - u / 0.6))))
            im.alpha_composite(sp)
        o = zoom(im, 1.0 + 0.02 * u, 540, 1100)
        if T < w(61): kinetic(o, "AN OCEAN OF LIQUID METAL", T - ts, 230, 58, red=("METAL",))
        else: kinetic(o, "BIGGEST OCEAN IN THE SOLAR SYSTEM", T - w(61), 230, 46, red=("BIGGEST",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.4, vig=1.0)
def vgrad3(a, b): return I.vgrad(a, b)
def s_heat(t, d, T):
    im = I.vgrad((60, 16, 10), (20, 6, 10)); I.embers(im, T, 60, 5)
    c = Cv(); items = [("SUN'S SURFACE", 5500, (255, 210, 110)), ("JUPITER'S CENTRE", 20000, (255, 80, 40))]
    for i, (lab, temp, col) in enumerate(items):
        k = popk(T, w(73) + i * 0.6, 0.6, 1.2); x = 320 + i * 440; hgt = temp / 20000 * 1050 * min(1, k)
        if k: c.rect(x - 140, 1620 - hgt, x + 140, 1620, col, 30)
    im.alpha_composite(c.out()); dd = ImageDraw.Draw(im)
    for i, (lab, temp, col) in enumerate(items):
        k = popk(T, w(73) + i * 0.6, 0.6, 1.2); x = 320 + i * 440
        if k > 0.6: dd.text((x, 1690), lab, font=F(44, True), fill=WHITE, anchor="mm"); dd.text((x, 1620 - temp / 20000 * 1050 - 55), f"{temp:,}°C", font=F(56, True), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=(30, 8, 8))
    if T > w(76):
        k3 = popk(T, w(76)); dd.text((320, 1060), "×3", font=F(int(160 * min(1.05, k3)), True), fill=RED, anchor="mm", stroke_width=8, stroke_fill=WHITE)
        glow(im, 760, 560, 600, (255, 90, 40), int(60 + 40 * math.sin(T * 8)))
    o = zoom(im, 1.0, 540, 1100, shake=4 if T > w(76) else 0, T=T)
    if T < w(76): kinetic(o, "20,000°C", T - (w(68) - 0.1), 230, 110, red=("20,000°C",))
    else: kinetic(o, "3× HOTTER THAN THE SUN", T - w(76), 230, 64, red=("3×",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.6, vig=1.0)
def s_crush(t, d, T):
    im = I.vgrad((30, 10, 40), (8, 4, 14)); glow(im, 540, 1100, 900, (120, 60, 160), 120)
    sq = 1 - 0.55 * ease(clamp((T - w(92)) / 1.2)) if T > w(92) else 1.0
    c = Cv(); r = astro(T, 540, 1600, 1.3, look=(0, 0), mouth="open", mouth_k=1.4, brow=1.0, handR=(120, 120), handL=(-120, 120)); r.squash = sq
    r.draw(c); helmet(c, r, glare=(200, 160, 255)); im.alpha_composite(c.out())
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); p = 0.5 + 0.5 * math.sin(T * 8)
    top = 1600 - 714 * 1.3 * sq
    for x, y, dx, dy in ((540, top - 200 - 30 * p, 0, 1), (540, 1690 + 30 * p, 0, -1), (120 - 30 * p, 1250, 1, 0), (960 + 30 * p, 1250, -1, 0)):
        dl.line([(x - dx * 120, y - dy * 120), (x, y)], fill=RED + (255,), width=26)
        dl.polygon([(x + dx * 50, y + dy * 50), (x - dy * 45, y + dx * 45), (x + dy * 45, y - dx * 45)], fill=RED + (255,))
    im.alpha_composite(lay)
    dd = ImageDraw.Draw(im); n = int(100_000_000 * ease(clamp((T - w(89)) / 1.4))) if T > w(89) else 0
    if n: dd.rounded_rectangle([170, 1790, 910, 1880], radius=30, fill=NAVY + (240,)); dd.text((540, 1835), f"{n:,} ATMOSPHERES", font=F(52, True), fill=WHITE, anchor="mm")
    o = zoom(im, 1.0, 540, 1150, shake=8 * (1 - sq) + 2, T=T)
    kinetic(o, "CRUSHING YOU", T - (w(85) - 0.1), 230, 80, red=("CRUSHING",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, bloom=0.4, vig=1.1)
def s_end(t, d, T):
    im = space3(T, t * 10, 0); jr = lerp(900, 330, ease(clamp(t / 2.4)))
    I.jupiter(im, 540, 1180, jr, T * 0.3)
    dd = ImageDraw.Draw(im)
    if T > w(101):
        k = popk(T, w(101)); bx, by = 540 + jr * 0.3, 1180 - jr * 0.5
        kk = max(0.3, min(1, k))
        if k: dd.rounded_rectangle([bx - 20, by - 50 - 100 * kk, bx - 20 + 240 * kk, by - 50], radius=int(30 * kk), fill=WHITE); dd.polygon([(bx + 10, by - 60), (bx + 50, by - 60), (bx, by - 10)], fill=WHITE)
        if k > 0.6: dd.text((bx + 100, by - 100), "help...", font=F(48, True), fill=INK, anchor="mm")
    o = zoom(im, 1.0, 540, 1100)
    if T < w(100): kinetic(o, "YOU'RE NOT LANDING", T - (w(95) - 0.1), 230, 76, red=("NOT",))
    else: kinetic(o, "NOBODY'S COMING", T - w(100), 230, 80, red=("NOBODY'S",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.45, vig=0.9)

SH = [(0, s_hook), (w(11) - .1, s_noground), (w(23) - .1, s_probe), (w(45) - .1, s_ocean), (w(68) - .1, s_heat), (w(85) - .1, s_crush), (w(95) - .1, s_end), (w(106) - .05, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/jp_{T:05.2f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.22)
    for t_ in [w(16), w(27), w(33), w(61), w(73), w(73) + 0.6, w(100), w(101)]: place(fx, t_, pop(), 0.28)
    for t_ in [w(76)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.7)
    for t_ in [w(43), w(53), w(92)]: place(fx, t_, thud(), 0.6)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/v22/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
