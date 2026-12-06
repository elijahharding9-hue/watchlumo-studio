"""Style test (6 Dec 2026): richer illustrated look for long 'Day 1 to Day 365' videos (owner liked Hardy Humans' visuals).
Our own character (white round head, black hair, TEAL hoodie, white trainers) - NOT Hardy Humans' yellow-coat mascot.
Clean thick outlines, cel shading (light + shadow side), warm sunset grade, perspective street, depth haze, crowds."""
import math, random, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W, H, SS = 1920, 1080, 2
INK = (28, 24, 30)
HERE = os.path.dirname(os.path.abspath(__file__))
def P(x, y): return (x * SS, y * SS)
class C:
    def __init__(s): s.im = Image.new("RGB", (W * SS, H * SS)); s.d = ImageDraw.Draw(s.im, "RGBA")
    def poly(s, pts, fill, w=5, out=INK):
        s.d.polygon([P(*q) for q in pts], fill=fill)
        if w: s.d.line([P(*q) for q in pts + [pts[0]]], fill=out, width=int(w * SS), joint="curve")
    def rect(s, x0, y0, x1, y1, fill, w=5): s.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, w)
    def ell(s, x, y, rx, ry, fill, w=5): s.d.ellipse([P(x - rx, y - ry), P(x + rx, y + ry)], fill=fill, outline=INK if w else None, width=int(w * SS))
    def line(s, pts, w, col=INK): s.d.line([P(*q) for q in pts], fill=col, width=int(w * SS), joint="curve")
def mix(a, b, u): return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))
def shade(c, k=0.72): return tuple(int(v * k) for v in c)
def sky(c):
    top, mid, bot = (70, 90, 160), (238, 140, 110), (255, 205, 140)
    for y in range(0, 620):
        u = y / 620; col = mix(top, mid, u / 0.6) if u < 0.6 else mix(mid, bot, (u - 0.6) / 0.4)
        c.d.line([P(0, y), P(W, y)], fill=col, width=SS + 1)
    for k in range(8):   # sun glow at the vanishing point
        r = 420 - k * 48; c.d.ellipse([P(960 - r, 560 - r), P(960 + r, 560 + r)], fill=(255, 230, 170, 18))
    c.ell(960, 560, 70, 70, (255, 244, 205), 0)
    for k, (cx, cy, s) in enumerate(((420, 180, 1.3), (1500, 140, 1.0), (1180, 300, 0.7))):
        for dx, dy, r in ((-90, 10, 55), (-30, -15, 70), (45, -5, 60), (100, 15, 45)): c.ell(cx + dx * s, cy + dy * s, r * s, r * s * 0.75, (255, 215, 200), 0)
VP = (960, 600)
def building(c, side, near, far, top_near, col, seed):
    """a facade between depth fractions far..near on one side of the street (perspective to VP)"""
    rr = random.Random(seed)
    def at(u, y):   # u: 0 = vanishing point, 1 = frame edge
        x_edge = -40 if side < 0 else W + 40
        return (VP[0] + (x_edge - VP[0]) * u, VP[1] + (y - VP[1]) * u)
    gy = 1080 + 260   # ground line at the frame edge
    a, b = at(far, top_near), at(near, top_near); g1, g2 = at(far, gy), at(near, gy)
    c.poly([a, b, g2, g1], col, 5)
    # windows grid
    for i in range(1, 6):
        u0 = far + (near - far) * (i - 0.75) / 6; u1 = far + (near - far) * (i - 0.25) / 6
        for j in range(5):
            y0 = top_near + 120 + j * 150; y1 = y0 + 90
            if y1 > 1000: continue
            q = [at(u0, y0), at(u1, y0), at(u1, y1), at(u0, y1)]
            lit = rr.random() < 0.35
            c.poly(q, (255, 214, 130) if lit else (70, 80, 110), 3)
    # fire escape + awning on near buildings
    if near > 0.8:
        for j in range(3):
            y = top_near + 280 + j * 150; c.line([at(far + 0.05, y), at(near - 0.05, y)], 6, (40, 40, 48))

def street(c):
    c.poly([(VP[0] - 40, VP[1]), (VP[0] + 40, VP[1]), (W + 700, H + 40), (-700, H + 40)], (120, 110, 120), 0)
    c.poly([(VP[0] - 10, VP[1]), (VP[0] - 40, VP[1]), (-700, H + 40), (-200, H + 40)], (170, 155, 150), 0)
    c.poly([(VP[0] + 10, VP[1]), (VP[0] + 40, VP[1]), (W + 700, H + 40), (W + 200, H + 40)], (170, 155, 150), 0)
    for k in range(9):   # dashed centre line
        u0 = (k / 9) ** 2; u1 = ((k + 0.45) / 9) ** 2
        y0 = VP[1] + (H + 40 - VP[1]) * u0; y1 = VP[1] + (H + 40 - VP[1]) * u1
        c.poly([(VP[0] - 3 - 18 * u0, y0), (VP[0] + 3 + 18 * u0, y0), (VP[0] + 3 + 18 * u1, y1), (VP[0] - 3 - 18 * u1, y1)], (250, 240, 210), 0)
def taxi(c, x, y, s, col=(246, 196, 50)):
    c.poly([(x - 150 * s, y - 50 * s), (x + 150 * s, y - 50 * s), (x + 165 * s, y + 30 * s), (x - 165 * s, y + 30 * s)], col, 5)
    c.poly([(x - 90 * s, y - 50 * s), (x - 60 * s, y - 110 * s), (x + 70 * s, y - 110 * s), (x + 100 * s, y - 50 * s)], col, 5)
    c.poly([(x - 75 * s, y - 55 * s), (x - 52 * s, y - 100 * s), (x + 62 * s, y - 100 * s), (x + 85 * s, y - 55 * s)], (150, 200, 230), 4)
    c.poly([(x - 150 * s, y - 5 * s), (x + 160 * s, y - 5 * s), (x + 165 * s, y + 30 * s), (x - 165 * s, y + 30 * s)], shade(col), 0)
    for wx in (-95, 95): c.ell(x + wx * s, y + 32 * s, 32 * s, 32 * s, (40, 40, 45), 5)
def walker(c, x, y, s, shirt, hair, t=0.3):
    """small crowd figure staring at a phone with a red no-signal icon"""
    c.poly([(x - 28 * s, y - 150 * s), (x + 28 * s, y - 150 * s), (x + 34 * s, y - 60 * s), (x - 34 * s, y - 60 * s)], shirt, 4)
    c.poly([(x + 2 * s, y - 150 * s), (x + 28 * s, y - 150 * s), (x + 34 * s, y - 60 * s), (x + 6 * s, y - 60 * s)], shade(shirt), 0)
    for sg in (-1, 1): c.line([(x + sg * 14 * s, y - 60 * s), (x + sg * 20 * s, y)], 9 * s ** 0.5, (50, 55, 80))
    c.ell(x, y - 185 * s, 34 * s, 34 * s, (250, 246, 240), 4)
    c.poly([(x - 34 * s, y - 190 * s), (x - 28 * s, y - 214 * s), (x + 28 * s, y - 214 * s), (x + 34 * s, y - 190 * s)], hair, 0)
    c.rect(x + 20 * s, y - 140 * s, x + 44 * s, y - 100 * s, (30, 30, 40), 3)
    c.ell(x + 32 * s, y - 165 * s, 9 * s, 9 * s, (230, 60, 50), 0)
def hero(c, x, y, s):
    """our character: white round head, black hair, TEAL hoodie, shocked, holding a phone with NO INTERNET"""
    TEAL = (40, 160, 160)
    c.poly([(x - 230 * s, y + 420 * s), (x - 200 * s, y + 40 * s), (x + 200 * s, y + 40 * s), (x + 230 * s, y + 420 * s)], TEAL, 7)
    c.poly([(x + 20 * s, y + 40 * s), (x + 200 * s, y + 40 * s), (x + 230 * s, y + 420 * s), (x + 40 * s, y + 420 * s)], shade(TEAL, 0.78), 0)   # cel shadow (sun is behind-left)
    c.poly([(x - 90 * s, y + 40 * s), (x + 90 * s, y + 40 * s), (x + 60 * s, y + 120 * s), (x - 60 * s, y + 120 * s)], shade(TEAL, 0.6), 5)   # hood collar
    for sg in (-1, 1): c.line([(x + sg * 40 * s, y + 120 * s), (x + sg * 50 * s, y + 230 * s)], 6, (235, 235, 235))   # drawstrings
    # arm + phone held up
    c.line([(x - 180 * s, y + 160 * s), (x - 260 * s, y + 300 * s), (x - 150 * s, y + 250 * s)], 70 * s, INK); c.line([(x - 180 * s, y + 160 * s), (x - 260 * s, y + 300 * s), (x - 150 * s, y + 250 * s)], 56 * s, TEAL)
    c.d.rounded_rectangle([P(x - 210 * s, y + 70 * s), P(x - 60 * s, y + 320 * s)], radius=22 * s * SS, fill=(30, 30, 40), outline=INK, width=6 * SS)
    c.d.rounded_rectangle([P(x - 196 * s, y + 88 * s), P(x - 74 * s, y + 302 * s)], radius=14 * s * SS, fill=(245, 245, 250))
    # wifi icon with a slash
    cx, cy = x - 135 * s, y + 175 * s
    for k, r in enumerate((60, 40, 20)): c.d.arc([P(cx - r * s, cy - r * s), P(cx + r * s, cy + r * s)], 220, 320, fill=(150, 150, 160), width=int(8 * s * SS))
    c.ell(cx, cy + 4 * s, 7 * s, 7 * s, (150, 150, 160), 0); c.line([(cx - 55 * s, cy - 55 * s), (cx + 50 * s, cy + 25 * s)], 10 * s, (225, 50, 45))
    f = ImageFont.truetype(os.path.join(HERE, "fonts", "pm.woff"), int(15 * s * SS)); c.d.text(P(cx, cy + 75 * s), "NO INTERNET", font=f, fill=(225, 50, 45), anchor="mm")
    c.ell(x - 40 * s, y + 120 * s, 30 * s, 42 * s, (250, 246, 240), 5)   # hand gripping the side
    # head with rim light from the sunset behind
    c.ell(x, y - 120 * s, 175 * s, 170 * s, (252, 249, 244), 8)
    c.d.arc([P(x - 168 * s, y - 283 * s), P(x + 168 * s, y + 43 * s)], 200, 300, fill=(255, 215, 150), width=int(14 * s * SS))
    c.d.chord([P(x - 40 * s, y - 280 * s), P(x + 180 * s, y + 40 * s)], 300, 60, fill=(232, 226, 222))   # cel shadow on the right cheek
    hp = [(x + math.cos(math.radians(a)) * 178 * s, y - 120 * s + math.sin(math.radians(a)) * 174 * s) for a in range(172, 369, 8)]
    hp += [(x + 150 * s, y - 175 * s), (x + 95 * s, y - 215 * s), (x + 60 * s, y - 190 * s), (x + 10 * s, y - 225 * s), (x - 40 * s, y - 195 * s), (x - 95 * s, y - 228 * s), (x - 150 * s, y - 175 * s)]
    c.poly(hp, (30, 28, 34), 6)
    for sg in (-1, 1):   # shocked eyes, brows up, looking at the phone
        ex = x + sg * 62 * s - 10 * s; c.ell(ex, y - 110 * s, 30 * s, 36 * s, (255, 255, 255), 5); c.ell(ex - 10 * s, y - 100 * s, 12 * s, 12 * s, INK, 0)
        c.line([(ex - 32 * s, y - 175 * s - sg * 6 * s), (ex + 28 * s, y - 182 * s + sg * 6 * s)], 9 * s)
    c.ell(x - 10 * s, y - 10 * s, 26 * s, 34 * s, (90, 30, 40), 6)
    c.d.polygon([P(x + 150 * s, y - 150 * s), P(x + 165 * s, y - 115 * s), P(x + 135 * s, y - 115 * s)], fill=(140, 200, 245))   # sweat drop
def grade(im):
    im = im.resize((W, H), Image.LANCZOS)
    v = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(v)
    for k in range(40): dv.ellipse([-300 + k * 12, -200 + k * 8, W + 300 - k * 12, H + 200 - k * 8], fill=int(k * 6.3))
    dark = Image.new("RGB", (W, H), (40, 20, 40)); im = Image.composite(im, dark, v.filter(ImageFilter.GaussianBlur(60)).point(lambda p: min(255, p + 90)))
    warm = Image.new("RGB", (W, H), (255, 170, 90)); im = Image.blend(im, warm, 0.07)
    return im
def title(im, txt1, txt2):
    d = ImageDraw.Draw(im); f = ImageFont.truetype(os.path.join(HERE, "fonts", "pm.woff"), 60)
    w1 = d.textlength(txt1 + " ", font=f); w2 = d.textlength(txt2, font=f)
    d.rounded_rectangle([60, 50, 120 + w1 + w2, 140], radius=20, fill=(20, 20, 30))
    d.text((90, 95), txt1, font=f, fill=(255, 226, 70), anchor="lm"); d.text((90 + w1, 95), txt2, font=f, fill=(255, 255, 255), anchor="lm")
def scene():
    c = C(); sky(c)
    for k, (bx, bh) in enumerate(((840, 330), (880, 420), (920, 360), (1000, 400), (1040, 300), (1080, 380))):   # distant skyline in haze
        c.rect(bx - 22, VP[1] - bh * 0.5, bx + 22, VP[1] + 5, (200, 150, 160), 0)
    street(c)
    for k, (near, far, top, col) in enumerate(((1.0, 0.62, -420, (190, 110, 80)), (0.62, 0.38, -160, (150, 90, 90)), (0.38, 0.22, 60, (170, 130, 110)), (0.22, 0.1, 200, (150, 120, 130)))):
        building(c, -1, near, far, top, col, k); building(c, 1, near, far, top + 40, mix(col, (110, 100, 140), 0.3), k + 10)
    d = c.d
    for k in range(6):   # haze toward the sun
        r = 300 - k * 40; d.ellipse([P(VP[0] - r * 2, VP[1] - r), P(VP[0] + r * 2, VP[1] + r)], fill=(255, 210, 160, 22))
    for k, u in enumerate((0.95, 0.7, 0.5, 0.36)):
        for side in (-1, 1):
            if side < 0 and u > 0.6: continue
            x = VP[0] + side * 700 * u; y = VP[1] + 480 * u
            c.line([(x, y), (x, y - 520 * u)], 10 * u + 3, (50, 55, 65)); c.line([(x, y - 520 * u), (x - side * 60 * u, y - 540 * u)], 8 * u + 3, (50, 55, 65))
            c.ell(x - side * 60 * u, y - 528 * u, 18 * u + 4, 12 * u + 3, (255, 236, 180), 3)
            if k % 2 == 0: c.ell(x + side * 90 * u, y - 260 * u, 110 * u, 95 * u, (90, 140, 80), 5); c.ell(x + side * 60 * u, y - 330 * u, 80 * u, 70 * u, (110, 160, 90), 5); c.line([(x + side * 90 * u, y), (x + side * 90 * u, y - 200 * u)], 14 * u + 3, (110, 76, 50))
    taxi(c, 1250, 820, 0.55); taxi(c, 640, 760, 0.38, (230, 230, 235)); taxi(c, 1100, 700, 0.25)
    rr = random.Random(3)
    for k in range(14):
        u = rr.uniform(0.25, 0.75); side = rr.choice((-1, 1)); x = VP[0] + side * rr.uniform(160, 520) * u; y = VP[1] + 520 * u
        walker(c, x, y, u * 1.15, rr.choice([(200, 80, 70), (70, 110, 190), (230, 180, 60), (120, 160, 90), (150, 90, 150)]), rr.choice([(30, 28, 34), (120, 80, 50), (230, 200, 120)]))
    hero(c, 470, 640, 1.25)
    im = grade(c.im)
    title(im, "DAY 1", "NO SIGNAL")
    return im
if __name__ == "__main__":
    out = os.environ.get("OUT", "/home/claude/style_hh.png"); scene().save(out); print(out)
