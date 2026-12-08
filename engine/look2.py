"""Look 2.0 test: cinematic lighting, rim-lit heads, big/small shot contrast, depth of field, no text clutter."""
import math, random, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sx import W, H, K, P, lerp, grad, D, glow, font
HEAD = (14, 14, 20); WHITE = (255, 255, 255); RIM = (255, 196, 120); SHIRT = (64, 110, 190); MINT = (120, 235, 190); LOW = (255, 95, 90)
def blank(c=(0, 0, 0)): return Image.new("RGBA", (W * K, H * K), c + (255,))
def add_light(im, x, y, r, col, a=1.0):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = D(lay)
    for k in range(14, 0, -1):
        rr = r * k / 14; al = int(255 * a * (1 - k / 14) ** 1.6 * 0.5)
        d.ellipse([P(x - rr), P(y - rr), P(x + rr), P(y + rr)], fill=col + (al,))
    lay = lay.filter(ImageFilter.GaussianBlur(P(r * 0.08)))
    rgb = ImageChops.add(im.convert("RGB"), Image.composite(lay.convert("RGB"), Image.new("RGB", im.size), lay.split()[3]))
    im.paste(rgb.convert("RGBA"))
def shaft(im, pts, col, a=70, blur=40):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); D(lay).polygon([(P(x), P(y)) for x, y in pts], fill=col + (a,))
    lay = lay.filter(ImageFilter.GaussianBlur(P(blur)))
    rgb = ImageChops.add(im.convert("RGB"), Image.composite(lay.convert("RGB"), Image.new("RGB", im.size), lay.split()[3])); im.paste(rgb.convert("RGBA"))
def grade(im, warm=(255, 150, 80), cool=(40, 70, 140), a=0.10):
    g = grad(cool, warm); im.paste(Image.blend(im.convert("RGB"), g.convert("RGB"), a).convert("RGBA"))
def vignette(im, a=170):
    m = Image.new("L", (W // 4, H // 4), 0); d = ImageDraw.Draw(m); d.ellipse([-W // 10, -H // 12, W // 4 + W // 10, H // 4 + H // 12], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(40)).resize(im.size); dark = Image.new("RGBA", im.size, (0, 0, 0, a)); im.paste(Image.composite(im, Image.alpha_composite(im, dark), m))
def grain(im, a=10):
    n = Image.effect_noise((W * K // 2, H * K // 2), 40).resize(im.size).convert("RGB"); im.paste(Image.blend(im.convert("RGB"), n, a / 255).convert("RGBA"))
def tagtext(im, x, y, txt, sz, col=MINT):
    f = font(sz); glow(im, lambda dd: dd.text((P(x), P(y)), txt, font=f, fill=col + (255,), anchor="mm"), 18, 2); D(im).text((P(x), P(y)), txt, font=f, fill=col, anchor="mm")
# ---------------- characters: thin stick body, small shirt, rim-lit head
def stick(im, x, fy, s, mood="calm", look=(0, 0), rim=RIM, sit=False, walk=0.0):
    d = D(im); hr = 34 * s; hip = fy - (60 if sit else 150) * s; sh = hip - 95 * s; hy = sh - hr - 4 * s
    if sit:
        for sg in (-1, 1): d.line([(P(x + sg * 8 * s), P(hip)), (P(x + sg * 8 * s + 70 * s), P(hip + 6 * s)), (P(x + sg * 8 * s + 72 * s), P(fy))], fill=HEAD, width=P(5 * s), joint="curve")
    else:
        for sg in (-1, 1): d.line([(P(x + sg * 8 * s), P(hip)), (P(x + sg * 8 * s + sg * walk * 30 * s), P(fy))], fill=HEAD, width=P(5 * s))
    d.rounded_rectangle([P(x - 24 * s), P(sh), P(x + 24 * s), P(hip)], radius=P(10 * s), fill=SHIRT)
    for sg in (-1, 1): d.line([(P(x + sg * 22 * s), P(sh + 8 * s)), (P(x + sg * 34 * s), P(sh + 70 * s))], fill=HEAD, width=P(5 * s))
    glow(im, lambda dd: dd.ellipse([P(x - hr - 3 * s), P(hy - hr - 3 * s), P(x + hr + 3 * s), P(hy + hr + 3 * s)], outline=rim + (220,), width=P(3 * s)), 6, 1)
    d = D(im); d.ellipse([P(x - hr), P(hy - hr), P(x + hr), P(hy + hr)], fill=HEAD)
    eyes(d, x, hy, hr, mood, look); return (x, hy, hr)
def eyes(d, x, y, r, mood="calm", look=(0, 0)):
    ew = r * (0.2 if mood == "shock" else 0.17)
    for sg in (-1, 1):
        ex, ey = x + sg * r * 0.32, y - r * 0.05; d.ellipse([P(ex - ew), P(ey - ew), P(ex + ew), P(ey + ew)], fill=WHITE)
        pr = ew * (0.42 if mood == "shock" else 0.55); px, py = ex + look[0] * ew * 0.45, ey + look[1] * ew * 0.45; d.ellipse([P(px - pr), P(py - pr), P(px + pr), P(py + pr)], fill=HEAD)
        by = ey - ew - r * 0.12; d.arc([P(ex - ew * 1.1), P(by - ew * 0.6), P(ex + ew * 1.1), P(by + ew * 0.9)], 200, 340, fill=WHITE, width=max(1, P(r * 0.05)))
    my = y + r * 0.45
    if mood == "shock": d.ellipse([P(x - r * 0.07), P(my - r * 0.1), P(x + r * 0.07), P(my + r * 0.1)], fill=WHITE)
    elif mood == "smile": d.arc([P(x - r * 0.16), P(my - r * 0.16), P(x + r * 0.16), P(my + r * 0.08)], 20, 160, fill=WHITE, width=max(1, P(r * 0.05)))
    elif mood == "worried": d.line([(P(x - r * 0.14), P(my)), (P(x - r * 0.04), P(my - r * 0.05)), (P(x + r * 0.05), P(my + r * 0.02)), (P(x + r * 0.14), P(my - r * 0.03))], fill=WHITE, width=max(1, P(r * 0.05)), joint="curve")
    else: d.line([(P(x - r * 0.1), P(my)), (P(x + r * 0.1), P(my))], fill=WHITE, width=max(1, P(r * 0.05)))
def bigface(im, x, y, r, mood, look=(0, 0), rim=RIM):
    d = D(im); d.chord([P(x - r * 1.15), P(y + r * 0.75), P(x + r * 1.15), P(y + r * 2.9)], 180, 360, fill=SHIRT)
    glow(im, lambda dd: dd.ellipse([P(x - r - 8), P(y - r - 8), P(x + r + 8), P(y + r + 8)], outline=rim + (235,), width=P(7)), 14, 2)
    d = D(im); d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=HEAD); eyes(d, x, y, r, mood, look)
# ---------------- sets
def bedroom_sunset():
    im = blank((44, 30, 30)); d = D(im)
    for x in range(0, W, 140): d.rectangle([P(x), 0, P(x + 70), P(1400)], fill=(48, 33, 33))
    wx0, wy0, wx1, wy1 = 330, 300, 900, 980
    sky = grad((70, 50, 110), (255, 150, 80), (235, 110, 90)); im.alpha_composite(sky.crop((P(wx0), P(wy0), P(wx1), P(wy1))), (P(wx0), P(wy0))); d = D(im)
    d.ellipse([P(560), P(760), P(760), P(960)], fill=(255, 220, 150))
    rr = random.Random(3); x = wx0
    while x < wx1:
        w = rr.uniform(40, 90); h = rr.uniform(80, 260); d.rectangle([P(x), P(wy1 - h), P(x + w), P(wy1)], fill=(40, 30, 50))
        for k in range(int(h / 40)):
            if rr.random() < 0.4: d.rectangle([P(x + 10), P(wy1 - h + 15 + k * 40), P(x + 20), P(wy1 - h + 27 + k * 40)], fill=(255, 210, 140))
        x += w + 4
    for xx in (wx0, 615, wx1): d.rectangle([P(xx - 10), P(wy0), P(xx + 10), P(wy1)], fill=(30, 20, 22))
    for yy in (wy0, 640, wy1): d.rectangle([P(wx0), P(yy - 10), P(wx1), P(yy + 10)], fill=(30, 20, 22))
    d.rectangle([0, P(1400), P(W), P(H)], fill=(34, 24, 24))
    shaft(im, [(wx0, wy1), (wx1, wy1), (1080, 1900), (60, 1900)], (255, 170, 100), 90, 30)
    add_light(im, 615, 860, 700, (255, 140, 70), 0.9)
    d = D(im); d.rectangle([P(140), P(1260), P(560), P(1400)], fill=(26, 18, 20)); d.rectangle([P(140), P(1150), P(170), P(1400)], fill=(26, 18, 20))
    d.rounded_rectangle([P(180), P(1220), P(300), P(1270)], radius=P(20), fill=(220, 200, 200)); d.rounded_rectangle([P(250), P(1235), P(560), P(1290)], radius=P(14), fill=(80, 100, 150))
    return im
def street_dusk():
    im = Image.new("RGBA", (W * K, H * K)); im.paste(grad((40, 36, 80), (240, 140, 100), (150, 90, 120))); d = D(im)
    rr = random.Random(9); x = -30
    while x < W + 40:
        w = rr.uniform(190, 260); top = rr.uniform(320, 600); col = rr.choice([(58, 40, 44), (66, 46, 48), (50, 36, 42)])
        d.rectangle([P(x), P(top), P(x + w), P(1320)], fill=col); d.polygon([(P(x - 6), P(top)), (P(x + w / 2), P(top - 90)), (P(x + w + 6), P(top))], fill=col)
        for r in range(int((1250 - top) / 120)):
            for c in range(2):
                lit = rr.random() < 0.55; wx = x + 35 + c * (w / 2); wy = top + 50 + r * 120
                d.rectangle([P(wx), P(wy), P(wx + 50), P(wy + 70)], fill=(255, 214, 150) if lit else (40, 30, 36))
                if lit: add_light(im, wx + 25, wy + 35, 90, (255, 170, 90), 0.35); d = D(im)
        x += w + 8
    d.rectangle([0, P(1320), P(W), P(H)], fill=(30, 26, 32)); d.rectangle([0, P(1320), P(W), P(1345)], fill=(70, 60, 70))
    for k in range(6): d.rectangle([P(60 + k * 190), P(1600), P(150 + k * 190), P(1615)], fill=(200, 190, 160))
    d.rectangle([P(870), P(900), P(880), P(1320)], fill=(20, 18, 24)); add_light(im, 875, 900, 260, (255, 200, 120), 0.9)
    return im
def dof(im, r=10): return im.filter(ImageFilter.GaussianBlur(P(r)))
# ---------------- the three test frames
def frame_wide():   # tiny you sitting up in bed in a huge sunset room; glowing day tag above your head
    im = bedroom_sunset(); x, y, r = stick(im, 330, 1300, 1.0, "shock", (0.6, -0.4), sit=True)
    tagtext(im, x, y - r - 50, "THURSDAY", 44, LOW); grade(im); vignette(im); grain(im); return im
def frame_close():  # big rim-lit face, background melted to bokeh
    im = dof(bedroom_sunset(), 14); add_light(im, 540, 900, 500, (255, 150, 80), 0.6)
    bigface(im, 540, 1180, 300, "shock", (0, -0.3)); tagtext(im, 540, 640, "THURSDAY", 120, LOW)
    f = font(70); D(im).text((P(540), P(520)), "FRIDAY", font=f, fill=(200, 200, 210, 150), anchor="mm"); D(im).line([(P(400), P(520)), (P(680), P(520))], fill=LOW, width=P(8))
    grade(im); vignette(im); grain(im); return im
def frame_street():  # tiny figure on a big dusk street; days-left tag
    im = street_dusk(); x, y, r = stick(im, 460, 1500, 1.15, "worried", (1, 0), walk=0.6)
    tagtext(im, x, y - r - 50, "5,839", 48, MINT); stick(im, 760, 1470, 0.9, "calm", (-1, 0)); stick(im, 180, 1450, 0.8, "calm", (1, 0))
    grade(im); vignette(im); grain(im); return im
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); tiles = []
    for n, fn in (("1_wide", frame_wide), ("2_close", frame_close), ("3_street", frame_street)):
        o = fn().convert("RGB").resize((W, H), Image.LANCZOS); o.save(f"{out}/look2_{n}.png"); tiles.append(o.resize((360, 640)))
    s = Image.new("RGB", (1080, 640)); [s.paste(t, (360 * i, 0)) for i, t in enumerate(tiles)]; s.save(f"{out}/look2_sheet.png")
