"""Style 3.1: TrES-2b, the planet darker than coal. Usage: python3 tres3.py still T.. | partN | mix"""
from eng import *
import meteor3 as M
import kelt3 as KL
OUT = "/home/claude/v3/tres3"
WD = json.load(open("/home/claude/v18/words.json"))
def w(i): return WD[i][1]
popk = KL.popk
_G = {}
def bandplanet(im, x, y, r, T, base=(16, 14, 18), hi=(34, 28, 30), ember=0.0, rimdir=None, glowcol=None):
    r = int(r)
    if r not in _G: yy, xx = np.mgrid[-r:r, -r:r].astype(np.float32); _G[r] = (yy, xx)
    yy, xx = _G[r]; d = np.sqrt(xx ** 2 + yy ** 2) / r; inside = d <= 1
    lat = yy / r; lon = xx / np.sqrt(np.clip(r * r - yy ** 2, 1, None))
    band = 0.5 + 0.5 * np.sin(lat * 12 + 1.4 * np.sin(lon * 3 + T * 0.6) + T * 0.2)
    rgb = np.stack([base[i] + (hi[i] - base[i]) * band for i in range(3)], -1)
    if ember: e = np.clip(d - 0.55, 0, 1) / 0.45; rgb[..., 0] += 120 * ember * e; rgb[..., 1] += 18 * ember * e
    spr = Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).convert("RGBA"); spr.putalpha(Image.fromarray((inside * 255).astype(np.uint8)))
    if glowcol: glow(im, x, y, r * 2.6, glowcol, 110)
    if ember: glow(im, x, y, r * 2.3, (200, 50, 30), int(90 * ember))
    im.alpha_composite(spr, (int(x - r), int(y - r)))
    if rimdir is not None:
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); a0 = math.degrees(math.atan2(rimdir[1], rimdir[0]))
        ImageDraw.Draw(lay).arc([x - r, y - r, x + r, y + r], a0 - 60, a0 + 60, fill=(230, 236, 255, 230), width=max(3, int(r * 0.025)))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(max(1, r * 0.01))))
def coal(c, x, y, s):
    pts = [(x - 120 * s, y + 40 * s), (x - 90 * s, y - 60 * s), (x - 10 * s, y - 100 * s), (x + 100 * s, y - 70 * s), (x + 130 * s, y + 20 * s), (x + 40 * s, y + 80 * s)]
    c.poly(pts, (52, 52, 58)); c.poly([pts[1], pts[2], (x + 10 * s, y - 20 * s)], (96, 96, 106)); c.poly([pts[2], pts[3], (x + 10 * s, y - 20 * s)], (76, 76, 84))
def rocket(c, x, y, s, T):
    c.rect(x - 160 * s, y - 50 * s, x + 120 * s, y + 50 * s, (236, 236, 242), 50 * s); c.poly([(x + 110 * s, y - 50 * s), (x + 200 * s, y), (x + 110 * s, y + 50 * s)], (220, 70, 70))
    c.poly([(x - 150 * s, y - 40 * s), (x - 200 * s, y - 100 * s), (x - 110 * s, y - 40 * s)], (220, 70, 70)); c.poly([(x - 150 * s, y + 40 * s), (x - 200 * s, y + 100 * s), (x - 110 * s, y + 40 * s)], (220, 70, 70))
    c.circ(x + 30 * s, y, 36 * s, (120, 180, 220)); c.circ(x + 30 * s, y + 4 * s, 26 * s, INK); c.circ(x + 38 * s, y - 2 * s, 6 * s, WHITE); c.circ(x + 50 * s, y - 2 * s, 6 * s, WHITE)
    fl = 40 + 20 * math.sin(T * 30); c.poly([(x - 160 * s, y - 26 * s), (x - (160 + fl * 2) * s, y), (x - 160 * s, y + 26 * s)], (255, 180, 70))
def s_hook(t, d, T):
    im = space3(T, t * 10, 0); KL.bluestar(im, 980, 360, 60, T)
    bandplanet(im, 540, 1000, 420, T, rimdir=(0.6, -0.8), glowcol=(60, 80, 140))
    c = Cv(); kc = min(1, popk(T, 0.6)); coal(c, 230, 1640, 1.1 * kc); im.alpha_composite(c.out())
    if kc > 0.8: ImageDraw.Draw(im).text((230, 1780), "COAL", font=F(44, True), fill=WHITE, anchor="mm")
    o = zoom(im, 1.0 + 0.03 * t, 540, 1000)
    kinetic(o, "DARKER THAN COAL", max(T, 0.5), 230, 84, red=("COAL",))
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5, vig=0.8)
def s_size(t, d, T):
    im = space3(T, 40 + t * 10, 0); tl = w(18)
    bandplanet(im, 290, 1000, 230, T, base=(200, 140, 90), hi=(240, 200, 150)); bandplanet(im, 790, 1000, 230, T, rimdir=(-1, 0))
    dd = ImageDraw.Draw(im); dd.text((290, 1290), "JUPITER", font=F(48, True), fill=WHITE, anchor="mm"); dd.text((790, 1290), "TrES-2b", font=F(48, True), fill=WHITE, anchor="mm")
    if T > tl:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for k in range(5):
            q = ((T - tl) * 0.8 + k / 5) % 1; yy = 820 + k * 80; x0 = lerp(1100, 1020, q)
            dl.line([(1100, yy - 200 * (1 - q)), (x0, yy)], fill=(255, 245, 200, 200), width=8)
        im.alpha_composite(lay)
        k = popk(T, w(21)); dd = ImageDraw.Draw(im)
        if k: dd.rounded_rectangle([640 - 170 * k, 1420 - 70 * k, 940 + 0 * k, 1420 + 70 * k], radius=24, fill=NAVY + (255,)); dd.text((790, 1420), "REFLECTS <1%", font=F(int(44 * min(1, k)), True), fill=WHITE, anchor="mm")
    o = zoom(im, 1.0)
    if T < w(11): kinetic(o, "TrES-2b", T - w(6), 230, 100, red=("TrES-2b",))
    elif T < w(16): kinetic(o, "AS BIG AS JUPITER", T - w(11), 230, 70, red=("JUPITER",))
    else: kinetic(o, "BUT IT REFLECTS LESS THAN 1%", T - w(16), 230, 48, red=("1%",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.45, vig=0.8)
def s_paint(t, d, T):
    im = KL.navy() if hasattr(KL, "navy") else space3(T, 80, 0)
    c = Cv(); k = popk(T, w(29))
    c.rect(150, 760, 500, 1180, (200, 200, 210), 30); c.rect(150, 760, 500, 820, (170, 170, 180), 20); c.rect(170, 830, 480, 1160, (40, 40, 44), 20)
    c.line([(160, 760), (325, 620), (490, 760)], (120, 120, 130), 10)
    c.rect(150, 1300, 500, 1480, (34, 34, 38), 16)
    im.alpha_composite(c.out()); bandplanet(im, 780, 1100, 230 * min(1, k) + 1, T); dd = ImageDraw.Draw(im)
    dd.text((325, 1540), "BLACK PAINT", font=F(44, True), fill=WHITE, anchor="mm"); dd.text((780, 1400), "TrES-2b", font=F(44, True), fill=WHITE, anchor="mm")
    if T > w(30) + 0.5: k2 = popk(T, w(30) + 0.5); dd.text((560, 1720), "DARKER", font=F(int(90 * min(1.05, k2)), True), fill=RED, anchor="mm", stroke_width=8, stroke_fill=(12, 12, 22))
    o = zoom(im, 1.0)
    kinetic(o, "DARKER THAN BLACK PAINT", T - w(29), 230, 58, red=("BLACK", "PAINT"))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.4, vig=0.8)
def s_heat(t, d, T):
    im = space3(T, 120, 0); sx = 130; glow(im, sx, 900, 900, (255, 200, 140), 140); dd = ImageDraw.Draw(im); dd.ellipse([sx - 300, 600, sx + 300, 1200], fill=(255, 236, 190))
    clouds = 1 - (ease((T - w(52)) / 1.0) if T > w(52) else 0)
    bandplanet(im, 720, 900, 250, T, ember=0.3, rimdir=(-1, 0))
    if clouds > 0.02:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for k in range(5): yy = 760 + k * 60; dl.ellipse([560 + k * 20, yy - 20, 880 - k * 10, yy + 20], fill=(250, 250, 255, int(200 * clouds)))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6)))
    if T > w(59):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for k in range(6):
            q = ((T - w(59)) * 1.2 + k / 6) % 1; yy = 760 + k * 50; x = lerp(430, 700, q)
            dl.line([(x - 120, yy), (x, yy)], fill=(255, 245, 200, int(230 * (1 - q))), width=8)
        im.alpha_composite(lay)
    c = Cv(); kk = clamp((T - w(45)) / 1.0) if T > w(45) else 0
    if T > w(42): KL.thermo(c, 930, 1600, 380, 0.1 + 0.6 * ease(kk))
    im.alpha_composite(c.out()); dd = ImageDraw.Draw(im)
    if kk > 0.05: dd.text((760, 1700), f"{int(1000 * ease(kk)):,}°C", font=F(64, True), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=(12, 12, 22))
    o = zoom(im, 1.0)
    if T < w(48): kinetic(o, "SO CLOSE TO ITS STAR", T - w(34), 230, 64, red=("CLOSE",))
    elif T < w(54): kinetic(o, "TOO HOT FOR BRIGHT CLOUDS", T - w(48), 230, 52, red=("CLOUDS",))
    else: kinetic(o, "ITS SKY SWALLOWS LIGHT", T - w(54), 230, 58, red=("SWALLOWS",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5, vig=0.8)
def s_mystery(t, d, T):
    im = space3(T, 160, 0); bandplanet(im, 540, 1050, 340, T, rimdir=(0.6, -0.8)); dd = ImageDraw.Draw(im)
    for k, (x, y) in enumerate(((200, 650), (880, 760), (170, 1500), (900, 1460), (540, 560))):
        kk = popk(T, w(63) + k * 0.2)
        if kk: dd.text((x, y), "?", font=F(int(130 * min(1.05, kk)), True), fill=WHITE + (230,), anchor="mm", stroke_width=6, stroke_fill=(12, 12, 22))
    o = zoom(im, 1.0 + 0.04 * t, 540, 1050)
    kinetic(o, "NOBODY KNOWS WHAT'S IN ITS SKY", T - w(62), 230, 46, red=("NOBODY",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.45, vig=0.8)
def s_fly(t, d, T):
    te = w(84); ember = ease((T - te) / 0.8) * 0.9 if T > te else 0.0; tf = w(91)
    im = space3(T, 200 + t * 30, 0); KL.bluestar(im, 980, 360, 60, T)
    bandplanet(im, 540, 1000, 420, T, ember=ember * (1 - ease((T - tf) / 0.5)) if T > tf else ember, rimdir=(0.6, -0.8), glowcol=(60, 80, 140))
    if T < tf:
        c = Cv(); x = lerp(-250, 1350, clamp(t / 5.5)); rocket(c, x, 1500 + 30 * math.sin(T * 2), 1.0, T); im.alpha_composite(c.out())
    o = zoom(im, keyed(t, [(0, 1.15), (tf - (T - t), 1.05), (d, 1.0)]), 540, 1000)
    if T < te: kinetic(o, "YOU'D BARELY SEE IT", T - w(76), 230, 66, red=("BARELY",))
    elif T < tf: kinetic(o, "JUST A FAINT RED GLOW", T - te, 230, 64, red=("RED", "GLOW"))
    else: kinetic(o, "DARKER THAN COAL", T - tf + 1.0, 230, 84, red=("COAL",))
    if t < 0.25: o = whip(o, 1 - t / 0.25, -1)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.5, vig=0.8)

SH = [(0, s_hook), (w(6) - .1, s_size), (w(29) - .1, s_paint), (w(34) - .1, s_heat), (w(62) - .1, s_mystery), (w(71) - .1, s_fly)]
END = WD[-1][2] + 0.6
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/tr_{T:.1f}.png")
        sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:]: place(fx, a - 0.16, whoosh(), 0.22)
    for t_ in [0.0, w(6), w(11), w(16), w(29), w(34), w(48), w(54), w(62), w(76), w(84), w(91)]: place(fx, t_, pop(), 0.28)
    for t_ in [w(21), w(30) + 0.5, w(85)]: place(fx, t_, ding(1320, 1.0, 0.45), 0.8)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "/home/claude/v18/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
