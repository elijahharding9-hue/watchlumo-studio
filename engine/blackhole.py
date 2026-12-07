"""A black hole the size of a coin just appeared in your room. ~37s, dark Look-2 / Bones style (rim-lit heads, glow, timer motif).
Loop ending: the last shot is the hook scene timed so the final frame matches frame 1."""
import math, subprocess, sys, json, random, os
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from look2 import stick, bigface, tagtext, add_light, vignette, grade, dof, HEAD, WHITE, SHIRT, MINT, LOW, RIM
from sx import W, H, FPS, K, P, lerp, ease, eout, grad, D, glow, font, camera, debris, burst, ring_wave, speedlines, cracks, dust, title, make_groups, BOLD
from PIL import ImageFont
JOB = os.environ.get("BHJOB", "/home/claude/bh")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [x[0].lower().strip('.,?!"…:') for x in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.06
END = WORDS[-1][2] + 0.4
CREAM = (240, 225, 200); ORANGE = (255, 150, 60); HOT = (255, 220, 160); NAVY = (14, 18, 38); EARTHB = (50, 110, 200); EARTHG = (70, 160, 90)
SETS = {}
def cached(key, fn, blur=0):
    if key not in SETS: SETS[key] = fn()
    if blur:
        k2 = (key, blur)
        if k2 not in SETS: SETS[k2] = dof(SETS[key], blur)
        return SETS[k2].copy()
    return SETS[key].copy()
# ---------------------------------------------------------------- sets
def room_night():
    im = Image.new("RGBA", (W * K, H * K)); im.paste(grad((18, 20, 44), (30, 24, 40))); d = D(im)
    for x in range(0, W, 150): d.rectangle([P(x), 0, P(x + 75), P(1380)], fill=(22, 24, 48))
    wx0, wy0, wx1, wy1 = 90, 260, 470, 760
    d.rectangle([P(wx0), P(wy0), P(wx1), P(wy1)], fill=(10, 14, 34)); rr = random.Random(4)
    for k in range(40): x, y = rr.uniform(wx0, wx1), rr.uniform(wy0, wy1); d.ellipse([P(x - 2), P(y - 2), P(x + 2), P(y + 2)], fill=(220, 225, 255))
    d.ellipse([P(330), P(320), P(410), P(400)], fill=(240, 235, 210))
    for xx in (wx0, 280, wx1): d.rectangle([P(xx - 8), P(wy0), P(xx + 8), P(wy1)], fill=(40, 36, 60))
    for yy in (wy0, 510, wy1): d.rectangle([P(wx0), P(yy - 8), P(wx1), P(yy + 8)], fill=(40, 36, 60))
    d.rectangle([P(720), P(330), P(960), P(640)], fill=(60, 40, 90)); d.rectangle([P(740), P(350), P(940), P(620)], fill=(110, 60, 140))
    d.ellipse([P(790), P(400), P(890), P(500)], fill=(255, 190, 90))   # poster: a planet
    d.rectangle([0, P(1380), P(W), P(H)], fill=(28, 22, 34)); d.rectangle([0, P(1380), P(W), P(1395)], fill=(50, 40, 60))
    for k in range(7): d.line([(P(k * 180 - 100), P(1395)), (P(k * 180 - 300), P(H))], fill=(36, 30, 44), width=P(3))
    add_light(im, 280, 510, 420, (90, 110, 200), 0.35)
    return im
def bed(im, x, y, s=1.0, a=1.0):
    d = D(im); d.rectangle([P(x - 260 * s), P(y - 140 * s), P(x + 260 * s), P(y)], fill=(70, 50, 80)); d.rectangle([P(x - 280 * s), P(y - 300 * s), P(x - 240 * s), P(y + 30 * s)], fill=(50, 36, 60))
    d.rounded_rectangle([P(x - 240 * s), P(y - 200 * s), P(x + 250 * s), P(y - 130 * s)], radius=P(20 * s), fill=(80, 110, 190)); d.rounded_rectangle([P(x - 230 * s), P(y - 250 * s), P(x - 110 * s), P(y - 195 * s)], radius=P(18 * s), fill=(220, 210, 220))
def desk(im, x, y, s=1.0):
    d = D(im); d.rectangle([P(x - 200 * s), P(y - 230 * s), P(x + 200 * s), P(y - 200 * s)], fill=(90, 66, 50))
    for sg in (-1, 1): d.rectangle([P(x + sg * 180 * s - 12 * s), P(y - 200 * s), P(x + sg * 180 * s + 12 * s), P(y)], fill=(70, 50, 40))
    d.rectangle([P(x - 150 * s), P(y - 380 * s), P(x - 10 * s), P(y - 230 * s)], fill=(30, 34, 50)); d.rectangle([P(x - 140 * s), P(y - 370 * s), P(x - 20 * s), P(y - 245 * s)], fill=(70, 140, 220))
    d.line([(P(x + 120 * s), P(y - 230 * s)), (P(x + 120 * s), P(y - 360 * s)), (P(x + 60 * s), P(y - 400 * s))], fill=(180, 180, 190), width=P(8 * s))
    d.polygon([(P(x + 30 * s), P(y - 380 * s)), (P(x + 90 * s), P(y - 420 * s)), (P(x + 110 * s), P(y - 380 * s))], fill=(240, 200, 90))
def phone(im, x, y, s=1.0, rot=0.0):
    c, sn = math.cos(rot), math.sin(rot); pts = [(-40, -75), (40, -75), (40, 75), (-40, 75)]
    tf = lambda q: (P(x + (q[0] * c - q[1] * sn) * s), P(y + (q[0] * sn + q[1] * c) * s))
    d = D(im); d.polygon([tf(q) for q in pts], fill=(20, 20, 26)); d.polygon([tf((q[0] * 0.82, q[1] * 0.86)) for q in pts], fill=(90, 170, 255))
def blackhole(im, x, y, r, t, a=1.0):
    """glowing accretion disk (tilted, spinning) + photon ring + black core."""
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = D(lay)
    for k in range(10):
        rr = r * (2.6 - k * 0.12); col = (255, int(120 + k * 12), int(40 + k * 10), int(60 + k * 18))
        d.ellipse([P(x - rr), P(y - rr * 0.32), P(x + rr), P(y + rr * 0.32)], outline=col, width=P(max(2, r * 0.12)))
    for k in range(8):   # spinning hot clumps on the disk
        ang = t * 3 + k * math.pi / 4; px, py = x + math.cos(ang) * r * 2.1, y + math.sin(ang) * r * 0.68
        d.ellipse([P(px - r * 0.18), P(py - r * 0.08), P(px + r * 0.18), P(py + r * 0.08)], fill=HOT + (230,))
    glow(im, lambda dd: dd.bitmap((0, 0), lay.split()[3], fill=ORANGE + (255,)), max(6, r * 0.3), 2); im.alpha_composite(lay)
    d = D(im); d.ellipse([P(x - r * 1.15), P(y - r * 1.15), P(x + r * 1.15), P(y + r * 1.15)], outline=HOT + (255,), width=P(max(2, r * 0.12)))
    d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=(0, 0, 0, 255))
    fr = Image.new("RGBA", im.size, (0, 0, 0, 0)); fd = D(fr)   # front half of the disk over the core
    for k in range(4):
        rr = r * (2.6 - k * 0.3); fd.arc([P(x - rr), P(y - rr * 0.32), P(x + rr), P(y + rr * 0.32)], 10, 170, fill=(255, 170 + k * 15, 80, 220), width=P(max(2, r * 0.14)))
    im.alpha_composite(fr)
def pulled(im, t, hx, hy, items):
    """items: (kind, x0, y0, t0, dur) fly in a curling path into (hx, hy), shrinking + stretching."""
    for kind, x0, y0, t0, dur in items:
        u = max(0.0, min(1.0, (t - t0) / dur)); e = u * u
        if u >= 1: continue
        ang = math.atan2(y0 - hy, x0 - hx) + e * 1.6; dist = math.hypot(x0 - hx, y0 - hy) * (1 - e)
        x, y = hx + math.cos(ang) * dist, hy + math.sin(ang) * dist; s = max(0.05, 1 - e * 0.9)
        if kind == "bed": bed(im, x, y + 150 * s, 0.9 * s)
        elif kind == "desk": desk(im, x, y + 200 * s, 0.9 * s)
        elif kind == "phone": phone(im, x, y, 1.6 * s, t * 6)
        elif kind == "book":
            d = D(im); c, sn = math.cos(t * 5 + x0), math.sin(t * 5 + x0); pts = [(-50, -35), (50, -35), (50, 35), (-50, 35)]
            d.polygon([(P(x + (q[0] * c - q[1] * sn) * s), P(y + (q[0] * sn + q[1] * c) * s)) for q in pts], fill=[(200, 70, 70), (70, 160, 120), (230, 190, 70)][int(x0) % 3])
        elif kind == "pillow": d = D(im); d.rounded_rectangle([P(x - 70 * s), P(y - 35 * s), P(x + 70 * s), P(y + 35 * s)], radius=P(20 * s), fill=(220, 210, 220))
        if u > 0.05:   # motion streak toward the hole
            d = D(im); d.line([(P(x), P(y)), (P(x + (x - hx) * 0.25), P(y + (y - hy) * 0.25))], fill=(255, 200, 140, 90), width=P(6))
def timer(im, n, y=230, sz=110, red=False): tagtext(im, 540, y, f"00:{n:02d}", sz, LOW if red else MINT)
def earth(im, x, y, r, t, collapse=0.0, glowc=0.0):
    d = D(im); d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=EARTHB)
    rr = random.Random(7)
    for k in range(7):
        a = k * 0.9 + t * 0.2; cx, cy = x + math.cos(a) * r * 0.5, y + math.sin(a * 1.3) * r * 0.45; w = r * rr.uniform(0.22, 0.4)
        if math.hypot(cx - x, cy - y) + w < r: d.ellipse([P(cx - w), P(cy - w * 0.7), P(cx + w), P(cy + w * 0.7)], fill=EARTHG)
    if collapse > 0:
        for k in range(10):
            a = k * math.pi / 5 + 0.3; d.line([(P(x + math.cos(a) * r), P(y + math.sin(a) * r)), (P(x + math.cos(a) * r * (1 - collapse)), P(y + math.sin(a) * r * (1 - collapse)))], fill=(255, 140, 60), width=P(6))
    if glowc > 0: add_light(im, x, y, r * (0.4 + glowc), (255, 170, 80), min(1, glowc * 1.4))
    glow(im, lambda dd: dd.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], outline=(120, 190, 255, 200), width=P(6)), 12, 1)
def space():
    im = Image.new("RGBA", (W * K, H * K)); im.paste(grad((4, 6, 18), (10, 8, 26))); d = D(im); rr = random.Random(9)
    for k in range(160): x, y = rr.uniform(0, W), rr.uniform(0, H); r = rr.uniform(1, 3); d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=(220, 225, 255, rr.randint(90, 255)))
    return im
# ---------------------------------------------------------------- shots  (each: f(im, t))
HX, HY = 560, 980
def hook_room(im, t, label=True):
    im.paste(cached("room", room_night)); add_light(im, HX, HY, 520, ORANGE, 0.55)
    bed(im, 300 - 30 * math.sin(t * 1.3), 1420 + 0); desk(im, 860 + 20 * math.sin(t * 1.1), 1390)
    items = [("book", 140 + (k * 200) % 900, 1250 - (k % 3) * 300, (k * 0.37) % 1.8, 1.9) for k in range(6)] + [("pillow", 250, 1200, 0.4, 2.2), ("phone", 880, 1080, 0.2, 2.0)]
    tt = t % 2.2; pulled(im, tt, HX, HY, items)
    blackhole(im, HX, HY, 52, t)
    stick(im, 860, 1700, 2.6, "shock", (-1, -0.3), rim=ORANGE)
    timer(im, 0, 640, 80)
    if label: title(im, [("COIN-SIZED", 96, CREAM), ("BLACK HOLE", 120, ORANGE)], 1.0, 260)
def s_hook(im, t): hook_room(im, t)
def s_tiny(im, t):   # it may look tiny: macro, coin beside the hole, same size
    im.paste(cached("room", room_night, 16)); d = D(im)
    d.rectangle([0, P(1150), P(W), P(H)], fill=(40, 30, 44)); add_light(im, 700, 1000, 420, ORANGE, 0.5)
    d = D(im); d.ellipse([P(220), P(840), P(460), P(1080)], fill=(200, 160, 70)); d.ellipse([P(245), P(865), P(435), P(1055)], outline=(240, 200, 100), width=P(8))
    d.text((P(340), P(960)), "1", font=font(90), fill=(240, 200, 100), anchor="mm")
    blackhole(im, 720, 960, 110, t)
    tagtext(im, 540, 1360, "SAME SIZE", 80, CREAM); title(im, [("IT MAY LOOK TINY…", 84, CREAM)], t, 330)
def s_weighs(im, t):   # balance: the hole vs the whole Earth, perfectly level
    im.paste(cached("space", space)); d = D(im); tilt = 0.25 * math.exp(-t * 3) * math.cos(t * 9)
    d.polygon([(P(540), P(1100)), (P(470), P(1500)), (P(610), P(1500))], fill=(80, 80, 110)); bx = 380
    lx, ly = 540 - bx * math.cos(tilt), 1100 - bx * math.sin(tilt); rx, ry = 540 + bx * math.cos(tilt), 1100 + bx * math.sin(tilt)
    d.line([(P(lx), P(ly)), (P(rx), P(ry))], fill=(160, 160, 190), width=P(14))
    for px, py in ((lx, ly), (rx, ry)): d.line([(P(px), P(py)), (P(px), P(py + 160))], fill=(160, 160, 190), width=P(5)); d.chord([P(px - 120), P(py + 120), P(px + 120), P(py + 220)], 0, 180, fill=(110, 110, 140))
    blackhole(im, lx, ly + 90, 26, t); earth(im, rx, ry - 20, 130, t)
    title(im, [("WEIGHS AS MUCH AS", 72, CREAM), ("THE ENTIRE EARTH", 96, ORANGE)], t, 300)
def one_sec(kind, x0, y0, lab):
    def f(im, t):
        im.paste(cached("room", room_night)); add_light(im, HX, HY, 600, ORANGE, 0.6)
        pulled(im, t, HX, HY, [(kind, x0, y0, 0.15, 1.6)] + [("book", 150 + k * 230, 1300 - k * 120, 0.1 * k, 1.2) for k in range(3)])
        blackhole(im, HX, HY, 40, t); speedlines(im, t, 18, (255, 200, 150), cx=HX, cy=HY, a=90)
        timer(im, 1); tagtext(im, 540, 1600, lab, 100, CREAM)
    f.__name__ = "one_sec"; return f
def s_metre(im, t):   # you, gripping the bedpost, being stretched toward the hole
    im.paste(cached("room", room_night)); add_light(im, 330, 1000, 600, ORANGE, 0.6); d = D(im)
    d.rectangle([P(880), P(700), P(930), P(1700)], fill=(50, 36, 60))   # bedpost to cling to
    blackhole(im, 300, 1000, 40, t)
    st = 1 + 0.25 * (0.5 + 0.5 * math.sin(t * 6)); hx, hy = 860, 1080
    d = D(im); d.line([(P(hx - 40), P(hy)), (P(hx - 40 - 300 * st), P(hy - 20))], fill=SHIRT, width=P(70))
    for k in (-1, 1): d.line([(P(hx - 40 - 300 * st), P(hy + k * 18)), (P(hx - 40 - 470 * st), P(hy + k * 50))], fill=HEAD, width=P(14))
    d.line([(P(hx - 40), P(hy - 20)), (P(905), P(hy - 120))], fill=HEAD, width=P(14)); d.line([(P(hx - 40), P(hy + 20)), (P(905), P(hy + 60))], fill=HEAD, width=P(14))
    bigface(im, hx - 20, hy - 10, 60, "shock", (-1, 0), rim=ORANGE)
    d = D(im); d.line([(P(340), P(1260)), (P(860), P(1260))], fill=CREAM, width=P(5))
    for xx in (340, 860): d.line([(P(xx), P(1235)), (P(xx), P(1285))], fill=CREAM, width=P(5))
    tagtext(im, 600, 1340, "1 METRE", 80, CREAM)
def s_forty(im, t):   # 40 trillion x gravity: face close-up, rolling counter
    im.paste(cached("room", room_night, 18)); add_light(im, 540, 1100, 700, ORANGE, 0.55)
    bigface(im, 540, 1200, 280 + 12 * math.sin(t * 30), "shock", (0, 0), rim=ORANGE)
    n = int(40e12 * eout(min(1, t / 1.8))); tagtext(im, 540, 560, f"{n:,}x".replace(",", ","), 70, ORANGE); tagtext(im, 540, 680, "GRAVITY", 90, CREAM)
def s_five(im, t):   # five seconds: the floor caves in
    im.paste(cached("room", room_night)); add_light(im, HX, 1380, 600, ORANGE, 0.7); d = D(im)
    k = eout(min(1, t / 1.4)); d.polygon([(P(HX - 380 * k), P(1385)), (P(HX + 380 * k), P(1385)), (P(HX + 120 * k), P(1385 + 500 * k)), (P(HX - 120 * k), P(1385 + 500 * k))], fill=(6, 4, 10))
    cracks(im, HX, 1385, min(1, t * 2), 9, 520, col=(255, 150, 60), w=6)
    blackhole(im, HX, 1385 + 260 * k, 40, t); debris(im, t, HX, 1385, 20, 5, (70, 55, 70), 700, 600, 2600)
    timer(im, 5, red=True); title(im, [("THE FLOOR CAVES IN", 80, CREAM)], t, 560)
def s_drops(im, t):   # cutaway: house on the surface, the glowing dot falling down through Earth's layers
    im.paste(grad((10, 12, 30), (10, 8, 20))); d = D(im); top = 520
    d.rectangle([0, P(top), P(W), P(H)], fill=(80, 60, 50)); d.rectangle([0, P(top + 300), P(W), P(H)], fill=(110, 60, 40)); d.rectangle([0, P(top + 800), P(W), P(H)], fill=(170, 80, 40))
    d.rectangle([P(420), P(top - 200), P(660), P(top)], fill=(60, 50, 80)); d.polygon([(P(400), P(top - 200)), (P(540), P(top - 320)), (P(680), P(top - 200))], fill=(90, 60, 70))
    for lab, yy in (("CRUST", top + 150), ("MANTLE", top + 550), ("CORE", top + 1050)): d.text((P(120), P(yy)), lab, font=font(40), fill=(255, 230, 200, 160), anchor="lm")
    y = lerp(top, 1700, ease(t / 1.9)); d.line([(P(540), P(top)), (P(540), P(y))], fill=(255, 170, 80), width=P(10))
    glow(im, lambda dd: dd.line([(P(540), P(top)), (P(540), P(y))], fill=(255, 140, 60, 255), width=P(16)), 14, 2); blackhole(im, 540, y, 22, t)
    title(im, [("STRAIGHT INTO", 80, CREAM), ("THE PLANET", 100, ORANGE)], t, 260)
def s_earthin(im, t):   # space: the whole Earth starts falling in, glowing core
    im.paste(cached("space", space)); k = min(1, t / 2.0)
    earth(im, 540, 1000, 380 - 60 * k, t, collapse=0.3 + 0.5 * k, glowc=0.5 + 0.6 * k)
    blackhole(im, 540, 1000, 18, t); speedlines(im, t, 22, (255, 200, 150), cx=540, cy=1000, a=70, inner=420)
    title(im, [("THE WHOLE EARTH", 86, CREAM), ("FALLS IN", 110, ORANGE)], t, 300)
def s_rock(im, t):   # rock crashing in, heating white-hot
    im.paste(grad((40, 10, 6), (10, 4, 6))); add_light(im, 540, 1000, 700, (255, 120 + int(100 * min(1, t / 2)), 60), 1.0)
    rr = random.Random(int(t * 20))
    for k in range(40):
        a = rr.uniform(0, 2 * math.pi); r0 = rr.uniform(250, 900); x, y = 540 + math.cos(a) * r0, 1000 + math.sin(a) * r0
        col = (255, int(lerp(120, 240, 1 - r0 / 900)), 80); D(im).line([(P(x), P(y)), (P(540 + math.cos(a) * r0 * 0.7), P(1000 + math.sin(a) * r0 * 0.7))], fill=col + (220,), width=P(rr.uniform(8, 22)))
    blackhole(im, 540, 1000, 30, t); tagtext(im, 540, 1600, "HOTTER… HOTTER…", 70, HOT)
def s_explode(im, t):   # explodes
    im.paste(cached("space", space)); k = eout(min(1, t / 0.9))
    if t < 0.12: im.alpha_composite(Image.new("RGBA", im.size, (255, 240, 220, 255))); return
    rr = random.Random(5)
    for j in range(36):
        a = rr.uniform(0, 2 * math.pi); dist = k * rr.uniform(200, 900); x, y = 540 + math.cos(a) * dist, 1000 + math.sin(a) * dist; s = rr.uniform(20, 60)
        D(im).polygon([(P(x + math.cos(a + q) * s), P(y + math.sin(a + q) * s)) for q in (0, 2.1, 4.2)], fill=[EARTHB, EARTHG, (150, 100, 70), (255, 150, 60)][j % 4])
    burst(im, 540, 1000, t, 700, (255, 200, 120)); ring_wave(im, 540, 1000, t, 900, (255, 220, 180), 12, 0.9, 1.0)
    tagtext(im, 540, 400, "BOOM", 170, ORANGE)
def s_crazy(im, t):   # and here's the crazy part: the hole alone, debris drifting outward
    im.paste(cached("space", space)); rr = random.Random(11)
    for j in range(30):
        a = rr.uniform(0, 2 * math.pi); dist = 300 + rr.uniform(0, 500) + t * 120; x, y = 540 + math.cos(a) * dist, 1000 + math.sin(a) * dist
        D(im).ellipse([P(x - 14), P(y - 14), P(x + 14), P(y + 14)], fill=[(150, 100, 70), EARTHG, EARTHB][j % 3])
    blackhole(im, 540, 1000, 30, t); title(im, [("THE CRAZY PART…", 92, CREAM)], t, 400)
def s_scientists(im, t):   # two scientists at a glowing monitor
    im.paste(Image.new("RGBA", im.size, (14, 18, 34, 255))); d = D(im)
    d.rectangle([P(220), P(380), P(860), P(760)], fill=(30, 34, 50)); d.rectangle([P(245), P(405), P(835), P(735)], fill=(6, 8, 20))
    earth(im, 540, 570, 130, t, collapse=0.4, glowc=0.6); blackhole(im, 540, 570, 10, t)
    d = D(im); d.rectangle([0, P(1500), P(W), P(H)], fill=(24, 26, 40)); d.rectangle([P(150), P(1300), P(930), P(1340)], fill=(60, 60, 80))
    stick(im, 330, 1700, 3.0, "shock", (0.6, -0.8), rim=(140, 200, 255)); stick(im, 760, 1700, 3.0, "worried", (-0.6, -0.8), rim=(140, 200, 255))
    title(im, [("SCIENTISTS THINK…", 80, CREAM)], t, 250)
def s_noswallow(im, t):   # it wouldn't swallow the Earth... it would blow it apart first
    im.paste(cached("space", space)); boom = t + SH["noswallow"] >= at("blow it apart")
    if not boom:
        earth(im, 540, 1000, 300, t, collapse=0.5, glowc=0.8); blackhole(im, 540, 1000, 14, t)
        D(im).line([(P(300), P(700)), (P(780), P(1300))], fill=LOW, width=P(26)); D(im).line([(P(780), P(700)), (P(300), P(1300))], fill=LOW, width=P(26))
        title(im, [("NOT SWALLOWED", 96, CREAM)], t, 330)
    else:
        u = t + SH["noswallow"] - at("blow it apart"); k = eout(min(1, u / 0.8)); rr = random.Random(5)
        for j in range(40):
            a = rr.uniform(0, 2 * math.pi); dist = 100 + k * rr.uniform(150, 850); x, y = 540 + math.cos(a) * dist, 1000 + math.sin(a) * dist; s = rr.uniform(20, 55)
            D(im).polygon([(P(x + math.cos(a + q) * s), P(y + math.sin(a + q) * s)) for q in (0, 2.1, 4.2)], fill=[EARTHB, EARTHG, (150, 100, 70), (255, 150, 60)][j % 4])
        burst(im, 540, 1000, u, 600, (255, 200, 120)); blackhole(im, 540, 1000, 14, t)
        title(im, [("BLOWN APART", 110, ORANGE)], u, 330)
def s_grab(im, t):   # what would you grab first? you, choosing
    im.paste(cached("room", room_night, 10)); add_light(im, 540, 1000, 600, ORANGE, 0.4); d = D(im)
    opts = [("PHONE", 250, 900), ("PET", 830, 900), ("CONSOLE", 250, 1300), ("MOM", 830, 1300)]
    for k, (lab, x, y) in enumerate(opts):
        a = min(1, max(0, (t - k * 0.18) / 0.25)); d.rounded_rectangle([P(x - 170), P(y - 110), P(x + 170), P(y + 110)], radius=P(30), fill=(20, 24, 50, int(220 * a)), outline=(255, 170, 90, int(255 * a)), width=P(5))
        d.text((P(x), P(y)), lab, font=font(56), fill=CREAM + (int(255 * a),), anchor="mm")
    bigface(im, 540, 1560, 150, "worried", (0, -0.8), rim=ORANGE)
    title(im, [("WHAT WOULD", 96, CREAM), ("YOU GRAB?", 110, ORANGE)], t, 330)
def s_loop(im, t): hook_room(im, t - (END - SH["loop"]))
S = [("a black hole", s_hook, "push", 0.06, (560, 980)), ("it may look", s_tiny, "pull", 0.08, (540, 960)), ("but it weighs", s_weighs, "push", 0.08, (540, 1000)),
     ("one second", one_sec("bed", 280, 1450, "YOUR BED"), "crash", 0.08, (560, 980)), ("your desk", one_sec("desk", 880, 1450, "YOUR DESK"), "push", 0.06, (560, 980)),
     ("your phone", one_sec("phone", 900, 600, "YOUR PHONE"), "pan_r", 0.04, (540, 980)),
     ("you're a metre", s_metre, "pan_l", 0.04, (560, 1000)), ("and it's pulling", s_forty, "crash", 0.1, (540, 1100)),
     ("five seconds", s_five, "tilt_down", 0.04, (560, 1200)), ("and it drops", s_drops, "push", 0.06, (540, 1100)), ("now the whole", s_earthin, "pull", 0.1, (540, 1000)),
     ("rock crashing", s_rock, "push", 0.12, (540, 1000)), ("and explodes", s_explode, "crash", 0.08, (540, 1000)), ("and here's the", s_crazy, "pull", 0.08, (540, 1000)),
     ("scientists think", s_scientists, "pan_r", 0.04, (540, 1000)), ("wouldn't even swallow", s_noswallow, "push", 0.06, (540, 1000)),
     ("so what would", s_grab, "pull", 0.06, (540, 1100)), ("because a black", s_loop, "pull", 0.06, (560, 980))]
SHOTS = [(0.0 if i == 0 else at(s[0]),) + s[1:] for i, s in enumerate(S)]
for i in range(1, len(SHOTS)): assert SHOTS[i][0] > SHOTS[i - 1][0], (i, S[i][0])
SH = {s[1].__name__[2:]: SHOTS[i][0] for i, s in enumerate(S)}
SHAKE = {"one_sec": 6, "s_forty": 10, "s_five": 14, "s_explode": 18, "s_noswallow": 8}
GROUPS = make_groups(WORDS, 4); SUBF = ImageFont.truetype(BOLD, 60)
def subtitle(o, T):
    g = next((g for g in GROUPS if WORDS[g[0]][1] - 0.08 <= T <= WORDS[g[-1]][2] + 0.25), None)
    if not g: return
    d = ImageDraw.Draw(o); parts = [(WORDS[i][0].replace("...", "…"), WORDS[i][1] - 0.08 <= T) for i in g]
    full = " ".join(p for p, _ in parts); x = W / 2 - d.textlength(full, font=SUBF) / 2
    for k, (p, on) in enumerate(parts):
        if on: d.text((x, 1820), p, font=SUBF, fill=(255, 226, 90) if k == max(j for j, (_, o2) in enumerate(parts) if o2) else (255, 255, 255), anchor="lm", stroke_width=7, stroke_fill=(8, 8, 20))
        x += d.textlength(p + " ", font=SUBF)
def frame(T):
    i = max(j for j, s in enumerate(SHOTS) if s[0] <= T); st = SHOTS[i]; nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    t = T - st[0]; u = t / max(0.1, nxt - st[0])
    im = Image.new("RGBA", (W * K, H * K), (0, 0, 0, 255)); st[1](im, t)
    vignette(im, 130)
    sk = SHAKE.get(st[1].__name__, 0); sh = sk * math.exp(-t * 2.5) if sk else 0
    if st[1] is s_noswallow and T >= at("blow it apart"): sh = 14 * math.exp(-(T - at("blow it apart")) * 3)
    mv = st[2]; amt = st[3]
    if i == len(SHOTS) - 1: mv, amt, u = "push", 0.06, 0.0   # loop: static at frame-1 framing
    o = camera(im, u, mv, amt, st[4], sh, T).convert("RGB")
    if t < 0.08 and 0 < i: o = Image.blend(Image.new("RGB", (W, H), (255, 240, 220)), o, 0.5 + t / 0.08 * 0.5)
    subtitle(o, T); return o
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            for f in (0.3, 0.85):
                T = s[0] + (nxt - s[0]) * f; tl = frame(T).resize((216, 384)); ImageDraw.Draw(tl).text((6, 6), f"{i} {T:.1f}", fill=(255, 255, 0)); tiles.append(tl)
        cols = 8; rows = (len(tiles) + cols - 1) // cols
        sh = Image.new("RGB", (216 * cols, 384 * rows)); [sh.paste(tl, (216 * (k % cols), 384 * (k // cols))) for k, tl in enumerate(tiles)]; sh.save(f"{JOB}/review.png"); print(len(SHOTS), END)
    elif sys.argv[1] == "one": frame(float(sys.argv[2])).save(sys.argv[3])
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
