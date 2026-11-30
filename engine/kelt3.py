"""Style 3.1: KELT-9b, the planet hotter than most stars. Short, loop ending. Usage: python3 kelt3.py still T.. | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import thud
OUT = "/home/claude/v3/kelt3"
WD = json.load(open("/home/claude/v17/words.json"))
def w(i): return WD[i][1]
def popk(T, t0, dur=0.4, s=1.6): return back((T - t0) / dur, s) if T > t0 else 0.0

_YY = {}
def hotplanet(im, x, y, r, T, lit=None):
    """red-hot banded gas giant with silver metal streaks. lit=(dx,dy) light direction for a day/night terminator."""
    r = int(r); key = r
    if key not in _YY:
        yy, xx = np.mgrid[-r:r, -r:r].astype(np.float32); _YY[key] = (yy, xx)
    yy, xx = _YY[key]; d = np.sqrt(xx ** 2 + yy ** 2) / r; inside = d <= 1.0
    lat = yy / r; lon = xx / np.sqrt(np.clip(r * r - yy ** 2, 1, None))
    band = 0.5 + 0.5 * np.sin(lat * 14 + 1.6 * np.sin(lon * 3 + T * 0.8) + T * 0.3)
    heat = np.clip(1 - d ** 2, 0, 1)
    R = 200 + 55 * heat; G = 50 + 120 * heat * (0.6 + 0.4 * band); B = 20 + 60 * heat * band
    if lit is not None:
        lx, ly = lit; shade_ = np.clip(0.15 + 0.85 * (xx * lx + yy * ly) / r * 1.4 + 0.5, 0.12, 1.0)
        R, G, B = R * shade_, G * shade_, B * shade_
    rgb = np.stack([R, G, B], -1).clip(0, 255).astype(np.uint8)
    a = (inside * 255).astype(np.uint8)
    spr = Image.fromarray(rgb).convert("RGBA"); spr.putalpha(Image.fromarray(a))
    lay = Image.new("RGBA", spr.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for k in range(7):
        ph = T * (0.5 + 0.1 * k) + k * 1.3; cy = r + math.sin(k * 2.1) * r * 0.7; ww = r * (1.6 + 0.2 * math.sin(k))
        dl.arc([r - ww / 2 + math.sin(ph) * r * 0.4, cy - r * 0.18, r + ww / 2 + math.sin(ph) * r * 0.4, cy + r * 0.18], 190 + 40 * math.sin(ph), 330 + 30 * math.cos(ph), fill=(225, 232, 245, 200), width=max(3, int(r * 0.02)))
    lay = lay.filter(ImageFilter.GaussianBlur(max(1, r * 0.006))); ma = Image.fromarray(a); lay.putalpha(ImageChops.multiply(lay.split()[3], ma)); spr.alpha_composite(lay)
    glow(im, x, y, r * 2.8, (255, 110, 60), 150)
    im.alpha_composite(spr, (int(x - r), int(y - r)))
    rim = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(rim).ellipse([x - r * 1.03, y - r * 1.03, x + r * 1.03, y + r * 1.03], outline=(255, 170, 110, 180), width=max(3, int(r * 0.04)))
    im.alpha_composite(rim.filter(ImageFilter.GaussianBlur(max(2, r * 0.03))))
def bluestar(im, x, y, r, T):
    glow(im, x, y, r * 4.5, (150, 190, 255), 120); glow(im, x, y, r * 2.2, (210, 230, 255), 200)
    d = ImageDraw.Draw(im); d.ellipse([x - r, y - r, x + r, y + r], fill=(240, 246, 255))
def thermo(c, x, y, h, k, top="4,300°C"):
    c.rect(x - 40, y - h, x + 40, y, (240, 240, 245), 40); c.circ(x, y + 40, 80, (240, 240, 245))
    c.rect(x - 22, y - (h - 30) * k, x + 22, y + 10, RED, 22); c.circ(x, y + 40, 60, RED)
    for i in range(6): c.line([(x + 50, y - (h - 30) * i / 5), (x + 80, y - (h - 30) * i / 5)], (240, 240, 245), 6)
def s_hook(t, d, T):
    im = space3(T, t * 10, 0); hotplanet(im, 540, 1060, 430, T)
    o = zoom(im, 1.0 + 0.04 * t, 540, 1060)
    if 0 <= T - w(10) < 0.4: o = Image.blend(o.convert("RGB"), Image.new("RGB", (W, H), (230, 236, 250)), 0.35 * (1 - (T - w(10)) / 0.4)).convert("RGBA")
    kinetic(o, "A SKY FULL OF METAL", max(T, 0.5), 230, 76, red=("METAL",))
    return finish(o, T, lut=LUT_NIGHT, bloom=0.55, vig=0.8)
def s_name(t, d, T):
    im = space3(T, 40 + t * 15, 0); bluestar(im, 140, 560, 120, T); hotplanet(im, 640, 1150, 300, T, lit=(-0.7, -0.5))
    c = Cv(); k = clamp((T - w(22)) / 1.6) if T > w(22) else 0; thermo(c, 900, 1500, 560, 0.1 + 0.9 * ease(k)); im.alpha_composite(c.out())
    dd = ImageDraw.Draw(im)
    if k > 0.05: dd.text((900, 1720), f"{int(4300 * ease(k)):,}°C", font=F(76, True), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=(12, 12, 22))
    o = zoom(im, 1.0)
    if T < w(20): kinetic(o, "KELT-9b", T - w(13), 230, 100, red=("KELT-9b",))
    else: kinetic(o, "OVER 4,000°C", T - w(20), 230, 90, red=("4,000°C",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.55, vig=0.8)
def s_stars(t, d, T):
    im = space3(T, 80, 0); c = Cv()
    items = [("SUN", 5500, (255, 220, 120)), ("MOST STARS", 3000, (255, 120, 80)), ("KELT-9b", 4300, (255, 90, 50))]
    for i, (lab, temp, col) in enumerate(items):
        k = popk(T, w(25) + i * 0.25, 0.5, 1.2); x = 230 + i * 310; hgt = temp / 5500 * 900 * min(1, k)
        if k: c.rect(x - 100, 1600 - hgt, x + 100, 1600, col, 24)
    im.alpha_composite(c.out()); dd = ImageDraw.Draw(im)
    for i, (lab, temp, col) in enumerate(items):
        k = popk(T, w(25) + i * 0.25, 0.5, 1.2); x = 230 + i * 310
        if k > 0.6: dd.text((x, 1660), lab, font=F(44, True), fill=WHITE, anchor="mm"); dd.text((x, 1600 - temp / 5500 * 900 - 50), f"{temp:,}°C", font=F(46, True), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=(12, 12, 22))
    if T > w(29): dd.text((540, 1780), "(most stars are small red dwarfs)", font=F(34, True), fill=(200, 205, 220), anchor="mm")
    o = zoom(im, 1.0)
    kinetic(o, "HOTTER THAN MOST STARS", T - w(25), 230, 62, red=("HOTTER",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5, vig=0.8)
def s_metal(t, d, T):
    im = space3(T, 120, 0); hotplanet(im, 540, 1750, 700, T)
    tg = w(43); melt = clamp((T - w(37)) / 1.2) if T > w(37) else 0; gas = clamp((T - tg) / 1.0) if T > tg else 0
    c = Cv()
    for i, (lab, x) in enumerate((("IRON", 330), ("TITANIUM", 750))):
        col = mix((150, 150, 160), (255, 140, 60), melt); hh = 120 * (1 - gas)
        if hh > 2: c.poly([(x - 150, 1000), (x + 150, 1000), (x + 120, 1000 - hh), (x - 120, 1000 - hh)], col)
    im.alpha_composite(c.out()); dd = ImageDraw.Draw(im)
    if melt > 0.3: glow(im, 540, 960, 600, (255, 140, 60), int(120 * melt * (1 - gas)))
    for i, (lab, x) in enumerate((("IRON", 330), ("TITANIUM", 750))):
        if gas < 0.6: dd.text((x, 1060), lab, font=F(50, True), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=(12, 12, 22))
        if gas > 0:
            rr = np.random.default_rng(i)
            for k in range(40):
                q = ((T * 0.25 + rr.uniform()) % 1) * gas; px = x + rr.uniform(-150, 150) + math.sin(T * 2 + k) * 40 * q; py = 1000 - q * 760; s_ = rr.uniform(4, 10)
                dd.ellipse([px - s_, py - s_, px + s_, py + s_], fill=(235, 240, 255, int(230 * (1 - q * 0.6))))
    o = zoom(im, 1.0)
    if T < w(40): kinetic(o, "IRON AND TITANIUM...", T - w(30), 230, 64, red=("IRON", "TITANIUM..."))
    else: kinetic(o, "...TURN INTO GAS", T - w(40), 230, 74, red=("GAS",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.55, vig=0.8)
def s_locked(t, d, T):
    im = space3(T, 160, 0); bluestar(im, 120, 900, 150, T)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).polygon([(200, 820), (200, 980), (620, 1260), (620, 640)], fill=(200, 220, 255, 60)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(30)))
    hotplanet(im, 640, 950, 280, T, lit=(-1, 0))
    dd = ImageDraw.Draw(im)
    if T > w(55): dd.text((640, 1300), "DAY SIDE  |  NIGHT SIDE", font=F(40, True), fill=WHITE, anchor="mm")
    if T > w(61):
        k = popk(T, w(61)); dd.rounded_rectangle([540 - 330 * k, 1480 - 80 * k, 540 + 330 * k, 1480 + 80 * k], radius=30, fill=NAVY + (255,))
        if k > 0.8: dd.text((540, 1480), "1 YEAR = 36 HOURS", font=F(64, True), fill=WHITE, anchor="mm")
    o = zoom(im, 1.0 + 0.03 * t, 540, 1000)
    if T < w(61): kinetic(o, "IT NEVER COOLS DOWN", T - w(49), 230, 66, red=("NEVER",))
    else: kinetic(o, "A YEAR LASTS 36 HOURS", T - w(61), 230, 62, red=("36",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5, vig=0.8)
def build_heat():
    a = np.linspace(0, 1, H)[:, None]; arr = (np.array([255, 214, 120]) * (1 - a) + np.array([250, 160, 90]) * a)[:, None, :] * np.ones((1, W, 1)); im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    glow(im, 820, 360, 500, (255, 250, 220), 200); d = ImageDraw.Draw(im); d.ellipse([740, 280, 900, 440], fill=(255, 250, 225))
    c = Cv(); c.rect(0, 1500, W, H, (150, 190, 100))
    for x, h in ((0, 500), (240, 380), (560, 460), (820, 420)): c.rect(x, 1500 - h, x + 220, 1500, (230, 190, 160)); [c.rect(x + 30 + j * 70, 1500 - h + 50, x + 70 + j * 70, 1500 - h + 110, (170, 200, 230)) for j in range(3)]
    im.alpha_composite(c.out()); return im
HEAT = build_heat()
def s_end(t, d, T):
    tb, tj = w(76), w(77)
    if T > END - 0.55:
        im = space3(T, 0, 0); hotplanet(im, 540, 1060, 430 * (0.8 + 0.2 * clamp((T - (END - 0.55)) / 0.55)), T)
        o = zoom(im, 1.0); o = Image.blend(o.convert("RGB"), Image.new("RGB", (W, H), (255, 255, 255)), 0.6 * (1 - clamp((T - (END - 0.55)) / 0.2))).convert("RGBA")
        return finish(o, T, lut=LUT_NIGHT, bloom=0.55, vig=0.8)
    out = HEAT.copy(); c = Cv()
    r = Rig(x=540, fy=1700, s=1.4, face=1, mouth="open" if T > tb else "frown", brow=0.9, look=(0, -0.6), handR=(110, 20 + 25 * math.sin(T * 16)), handshapeR="grip")
    r.blink = M.blink(T); r.draw(c); hx, hy = r.hand_pos
    a = math.sin(T * 16) * 0.3; c.poly([(hx, hy), (hx + math.cos(-1.2 + a) * 170, hy + math.sin(-1.2 + a) * 170), (hx + math.cos(-0.5 + a) * 170, hy + math.sin(-0.5 + a) * 170)], (230, 80, 80))
    out.alpha_composite(c.out()); dd = ImageDraw.Draw(out)
    for k in range(4):
        q = ((T * 0.9 + k / 4) % 1); hx2, hy2 = r.P((-120 if k % 2 else 120) + (k // 2) * 14, 690)
        dd.ellipse([hx2 - 10, hy2 + q * 120 - 16, hx2 + 10, hy2 + q * 120 + 16], fill=(120, 200, 255, int(255 * (1 - q))))
    o = zoom(out, keyed(t, [(0, 1.15), (d, 1.3)]), 540, 1150)
    if T < tb: kinetic(o, "NEXT TIME YOU MOAN...", T - w(69), 230, 64, red=("MOAN...",))
    elif T < tj: kinetic(o, "\"IT'S BOILING!\"", T - tb, 230, 84, red=("BOILING!\"",))
    else: kinetic(o, "JUST REMEMBER...", T - tj, 230, 80, red=("REMEMBER...",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T)

SH = [(0, s_hook), (w(11) - .1, s_name), (w(25) - .1, s_stars), (w(30) - .1, s_metal), (w(49) - .1, s_locked), (w(69) - .1, s_end)]
END = WD[-1][2] + 0.75
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/kt_{T:.1f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:]: place(fx, a - 0.16, whoosh(), 0.22)
    place(fx, END - 0.6, whoosh(0.4), 0.3)
    for t_ in [0.0, w(13), w(20), w(25), w(30), w(40), w(49), w(61), w(69), w(76), w(77)]: place(fx, t_, pop(), 0.28)
    for t_ in [w(10), w(24), w(68)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.8)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/v17/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
