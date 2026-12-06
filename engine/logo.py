from eng import F, NAVY, RED, WHITE
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, math
S = 1600   # draw 2x then downsample to 800
def bg(c1, c2):
    yy, xx = np.mgrid[0:S, 0:S]; g = np.clip(1 - np.sqrt(((xx - S * 0.45) / S) ** 2 + ((yy - S * 0.4) / S) ** 2) * 1.3, 0, 1)[..., None]
    return Image.fromarray((np.array(c2) * (1 - g) + np.array(c1) * g).astype(np.uint8)).convert("RGBA")
def ring(im, cx, cy, rx, ry, col, wdt, ang, front):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=col, width=wdt)
    lay = lay.rotate(ang, center=(cx, cy), resample=Image.BICUBIC)
    m = Image.new("L", im.size, 0); dm = ImageDraw.Draw(m)
    if front: dm.rectangle([0, cy, S, S], fill=255)
    else: dm.rectangle([0, 0, S, cy], fill=255)
    m = m.rotate(ang, center=(cx, cy)); im.paste(lay, (0, 0), Image.composite(lay.split()[3], Image.new("L", im.size, 0), m))
def planet(d, x, y, r, c1, c2):
    for k in range(int(r), 0, -3):
        q = k / r; col = tuple(int(c1[i] * q + c2[i] * (1 - q)) for i in range(3)); d.ellipse([x - k - (r - k) * 0.3, y - k - (r - k) * 0.3, x + k - (r - k) * 0.3, y + k - (r - k) * 0.3], fill=col)
def text(im, x, y, s, size, col, stroke=0, sc=(0, 0, 0)):
    ImageDraw.Draw(im).text((x, y), s, font=F(size, True), fill=col, anchor="mm", stroke_width=stroke, stroke_fill=sc)
def stars(im, n=120, seed=2):
    d = ImageDraw.Draw(im); rr = np.random.default_rng(seed)
    for i in range(n): x, y, s = rr.uniform(0, S), rr.uniform(0, S), rr.uniform(2, 6); d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 255, 255, int(rr.uniform(80, 220))))
outs = []
# A: big white L, orange planet with ring as the "dot"
im = bg((40, 50, 110), (10, 12, 34)); stars(im)
text(im, 720, 860, "L", 1150, WHITE)
d = ImageDraw.Draw(im); ring(im, 1080, 1060, 330, 90, (255, 200, 140, 255), 34, 18, False); planet(ImageDraw.Draw(im), 1080, 1060, 190, (255, 150, 60), (190, 60, 30)); ring(im, 1080, 1060, 330, 90, (255, 200, 140, 255), 34, 18, True)
outs.append(im)
# B: WL monogram with ring through it, red accent
im = bg((30, 40, 90), (8, 10, 28)); stars(im, 90, 4)
ring(im, 800, 830, 720, 180, (235, 72, 72, 255), 60, -12, False)
text(im, 800, 805, "WL", 840, WHITE)
ring(im, 800, 830, 720, 180, (235, 72, 72, 255), 60, -12, True)
outs.append(im)
# C: red background, navy L with white planet ring
im = bg((240, 80, 70), (170, 30, 40))
text(im, 760, 840, "L", 1150, (14, 20, 50))
ring(im, 1060, 1070, 320, 86, (255, 255, 255, 255), 32, 18, False); planet(ImageDraw.Draw(im), 1060, 1070, 180, (255, 255, 255), (200, 205, 220)); ring(im, 1060, 1070, 320, 86, (255, 255, 255, 255), 32, 18, True)
outs.append(im)
names = []
for i, o in enumerate(outs):
    o = o.convert("RGB").resize((800, 800), Image.LANCZOS); n = f"/home/claude/v3/brand/WatchLumo_Logo_{'ABC'[i]}.png"; o.save(n); names.append(n)
pv = Image.new("RGB", (3 * 420 + 20, 470), (255, 255, 255)); dp = ImageDraw.Draw(pv)
for i, n in enumerate(names):
    p = Image.open(n).resize((400, 400)); m = Image.new("L", (400, 400), 0); ImageDraw.Draw(m).ellipse([0, 0, 400, 400], fill=255)
    pv.paste(p, (20 + i * 420, 10), m); dp.text((220 + i * 420, 440), "ABC"[i], font=F(36, True), fill=(20, 20, 30), anchor="mm")
    sm = p.resize((60, 60)); m2 = Image.new("L", (60, 60), 0); ImageDraw.Draw(m2).ellipse([0, 0, 60, 60], fill=255); pv.paste(sm, (20 + i * 420, 405), m2)
pv.save("/tmp/logo_prev.png"); print("ok")
