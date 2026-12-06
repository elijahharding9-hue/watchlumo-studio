"""Proper YouTube thumbnail for the long Last Person video: dramatic sky, perspective empty city, sticker-outlined character, huge text."""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("JDIR", "/home/claude/jul")
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageChops
import juliane as J
from juliane import Pen, head, person, glow
W, H = 2560, 1440; SS = J.SS
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
INK = (20, 18, 18)
def grad(w, h, stops):
    im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        u = y / (h - 1)
        for k in range(len(stops) - 1):
            (u0, c0), (u1, c1) = stops[k], stops[k + 1]
            if u0 <= u <= u1: v = (u - u0) / (u1 - u0); d.line([(0, y), (w, y)], fill=tuple(int(c0[i] + (c1[i] - c0[i]) * v) for i in range(3))); break
    return im
# ---------- background: sunset sky + perspective empty city
bgim = grad(W, H, [(0, (40, 20, 70)), (0.35, (170, 50, 60)), (0.6, (255, 140, 60)), (0.68, (255, 200, 120)), (1, (60, 40, 50))])
d = ImageDraw.Draw(bgim, "RGBA"); VPX, VPY = 1000, 880
d.ellipse([VPX - 170, VPY - 260, VPX + 170, VPY + 80], fill=(255, 230, 170))   # setting sun at the end of the street
for k in range(5): r = 200 + k * 120; d.ellipse([VPX - r, VPY - 90 - r * 0.8, VPX + r, VPY - 90 + r * 0.8], fill=(255, 200, 120, 26))
rr = random.Random(4)
def side(sign):
    xs = [VPX + sign * t for t in (60, 140, 260, 430, 680, 1050, 1600)]
    for k in range(len(xs) - 1):
        xa, xb = xs[k], xs[k + 1]; ta, tb = abs(xa - VPX), abs(xb - VPX)
        top_a = VPY - ta * rr.uniform(1.3, 2.4); top_b = VPY - tb * (1.3 + (top_a - VPY) / -ta - 1.3 if ta else 1.8)
        bot_a = VPY + ta * 0.45; bot_b = VPY + tb * 0.45
        col = rr.choice([(55, 40, 60), (70, 50, 70), (45, 35, 55), (80, 55, 65)])
        d.polygon([(xa, top_a), (xb, top_b), (xb, bot_b), (xa, bot_a)], fill=col, outline=INK)
        for j in range(1, 6):
            for i in range(1, 4):
                fx0, fx1 = xa + (xb - xa) * (i / 4 - 0.07), xa + (xb - xa) * (i / 4 + 0.07)
                ya = top_a + (bot_a - top_a) * j / 7; yb = top_b + (bot_b - top_b) * j / 7
                hh = (bot_a - top_a) * 0.05
                d.polygon([(fx0, ya + (yb - ya) * (i / 4 - 0.07)), (fx1, ya + (yb - ya) * (i / 4 + 0.07)), (fx1, ya + (yb - ya) * (i / 4 + 0.07) + hh), (fx0, ya + (yb - ya) * (i / 4 - 0.07) + hh)], fill=(25, 20, 35))
side(-1); side(1)
d.polygon([(VPX - 40, VPY), (VPX + 40, VPY), (W + 400, H), (-400, H)], fill=(70, 60, 70))
for k in range(8):
    u0, u1 = k / 8, k / 8 + 0.05; a, b = u0 ** 2, u1 ** 2
    d.polygon([(VPX - 4 - a * 30, VPY + a * (H - VPY)), (VPX + 4 + a * 30, VPY + a * (H - VPY)), (VPX + 4 + b * 30, VPY + b * (H - VPY)), (VPX - 4 - b * 30, VPY + b * (H - VPY))], fill=(230, 210, 170))
# abandoned car + tiny ISS glint
cp = Pen(bgim, 2); J.SS = 1
cp.poly([(560, 1180), (620, 1110), (800, 1110), (900, 1170), (920, 1230), (540, 1230)], (180, 40, 40), 6)
cp.circle(620, 1240, 40, fill=(40, 40, 45), w=5); cp.circle(850, 1240, 40, fill=(40, 40, 45), w=5)
cp.poly([(640, 1125), (790, 1125), (860, 1170), (610, 1170)], (120, 160, 190), 4)
J.SS = SS
bgim = bgim.filter(ImageFilter.GaussianBlur(5))
d = ImageDraw.Draw(bgim, "RGBA")
for k in range(70): x, y = rr.uniform(0, W), rr.uniform(0, 420); r = rr.uniform(2, 5); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 200))
# ---------- character on its own layer (sticker outline + shadow)
ch = Image.new("RGBA", (W * SS // 2, H * SS // 2), (0, 0, 0, 0)); J.SS = 1
p = Pen(ch, 7); p.d = ImageDraw.Draw(ch)
HX, HY, HR = 1880, 640, 340
p.poly([(1640, 960), (2120, 960), (2420, 1500), (1340, 1500)], (60, 110, 200), 9)
p.poly([(1700, 960), (2060, 960), (1990, 1060), (1770, 1060)], (45, 90, 170), 7)
for sg in (-1, 1):
    sx = HX + sg * 250; p.line([(sx, 1040), (HX + sg * 520, 820), (HX + sg * 380, 520)], 26)
    p.circle(HX + sg * 370, 520, 70, w=10)
head(p, HX, HY, HR, "shock", (-0.7, -0.5), False, "curly")
J.SS = SS
ch = ch.resize((W, H), Image.LANCZOS) if ch.size != (W, H) else ch
a = ch.split()[3]
outline = a.filter(ImageFilter.MaxFilter(31))
shadow = outline.filter(ImageFilter.GaussianBlur(30))
img = bgim.convert("RGBA")
img.paste((0, 0, 0, 255), (25, 25), shadow.point(lambda v: int(v * 0.55)))
img.paste((255, 255, 255, 255), (0, 0), outline)
img.alpha_composite(ch)
# ---------- text (Anton, heavy stroke, drop shadow)
def big(txt, x, y, size, fill, stroke=18, anchor="lm", rot=0):
    f = ImageFont.truetype(ANTON, size); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
    dd.text((x + 14, y + 16), txt, font=f, fill=(0, 0, 0, 200), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, 200))
    dd.text((x, y), txt, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=INK)
    if rot: lay = lay.rotate(rot, center=(x, y), resample=Image.BICUBIC)
    img.alpha_composite(lay)
big("8 BILLION", 90, 300, 300, (255, 255, 255), rot=4)
big("GONE.", 90, 640, 400, (255, 220, 40), 22, rot=4)
# red circle + arrow on the lone empty street
ip = Pen(img, 3); J.SS = 1; glow(ip, 1330, 150, 110, (255, 245, 200), 200); J.SS = 1
import lastlong as LL
LL.SS = 1; LL.iss(ip, 1330, 150, 0.2, 0); J.SS = SS
dd = ImageDraw.Draw(img); dd.ellipse([1330 - 140, 150 - 100, 1330 + 140, 150 + 100], outline=(230, 30, 30), width=14)
# ---------- grade: contrast, saturation, vignette, sharpen
out = img.convert("RGB"); out = ImageEnhance.Contrast(out).enhance(1.12); out = ImageEnhance.Color(out).enhance(1.25)
vg = Image.new("L", (W, H), 0); ImageDraw.Draw(vg).ellipse([-600, -400, W + 600, H + 400], fill=255); vg = vg.filter(ImageFilter.GaussianBlur(220))
out = Image.composite(out, Image.new("RGB", (W, H), (0, 0, 0)), vg)
out = out.resize((1280, 720), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
out.save("/home/claude/thumb/lastperson_thumb.jpg", quality=93); out.resize((320, 180), Image.LANCZOS).save("/home/claude/thumb/small.png")
print("ok")
