"""SX: the reusable Stickadox-look engine (LEARNINGS rule 18).
Black round heads + big white oval eyes, orange-hoodie hero, moody navy/purple sets, glow rings,
glowing bubbles, Poppins titles, phrase subtitles, camera moves, soft fx. A video file only writes its shots.
All coordinates are in 1080x1920 design units; everything is drawn at K=2 and the camera crops/zooms."""
import math, random, functools
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W, H, FPS, K = 1080, 1920, 30, 2
BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
HOOD, HEAD, WHITE = (226, 92, 52), (14, 14, 20), (255, 255, 255)
CREAM, GOLD, CYAN, RED = (240, 225, 200), (255, 200, 90), (90, 220, 255), (255, 90, 70)
BLUEH, PURPH, GREYH, COAT = (70, 95, 160), (120, 80, 150), (90, 100, 120), (228, 232, 238)
def P(v): return int(round(v * K))
def lerp(a, b, u): return a + (b - a) * u
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def eout(u): u = max(0.0, min(1.0, u)); return 1 - (1 - u) ** 3
def mix(c1, c2, u): return tuple(int(c1[i] + (c2[i] - c1[i]) * u) for i in range(3))
@functools.lru_cache(maxsize=64)
def font(sz): return ImageFont.truetype(BOLD, max(4, P(sz)))
# ------------------------------------------------------------------ canvases
@functools.lru_cache(maxsize=48)
def _grad(top, bot, mid=None):
    im = Image.new("RGB", (1, 256)); px = im.load()
    for y in range(256):
        u = y / 255
        c = mix(top, mid, u * 2) if mid and u < 0.5 else (mix(mid, bot, u * 2 - 1) if mid else mix(top, bot, u))
        px[0, y] = c
    return im.resize((W * K, H * K), Image.BILINEAR).convert("RGBA")
def grad(top, bot, mid=None): return _grad(top, bot, mid).copy()
def D(im): return ImageDraw.Draw(im)
def glow(im, fn, blur=12, strength=1, box=None):
    """Draw fn on a layer, blur it (cropped to box for speed) and composite glow + crisp layer."""
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); fn(ImageDraw.Draw(lay))
    bb = lay.getbbox()
    if not bb: return
    pad = P(blur * 3); x0, y0, x1, y1 = max(0, bb[0] - pad), max(0, bb[1] - pad), min(im.size[0], bb[2] + pad), min(im.size[1], bb[3] + pad)
    cr = lay.crop((x0, y0, x1, y1)); g = cr.filter(ImageFilter.GaussianBlur(P(blur)))
    for _ in range(strength): im.alpha_composite(g, (x0, y0))
    im.alpha_composite(cr, (x0, y0))
def soft_light(im, x, y, r, col, a=120):
    """Cheap radial glow (light pools, lamps, suns)."""
    lay = Image.new("RGBA", (P(r * 2) // 4 + 2, P(r * 2) // 4 + 2), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    n = 14
    for k in range(n):
        rr = (lay.size[0] / 2) * (1 - k / n); al = int(a * (k + 1) / n / 3)
        d.ellipse([lay.size[0] / 2 - rr, lay.size[1] / 2 - rr, lay.size[0] / 2 + rr, lay.size[1] / 2 + rr], fill=col + (al,))
    lay = lay.filter(ImageFilter.GaussianBlur(lay.size[0] / 16)).resize((P(r * 2), P(r * 2)), Image.BILINEAR)
    im.alpha_composite(lay, (P(x - r), P(y - r)))
def shade(im, col=(0, 0, 0), a=120):
    im.alpha_composite(Image.new("RGBA", im.size, col + (a,)))
# ------------------------------------------------------------------ set pieces
def stars(d, n, seed, t, ymax=0.65, col=(200, 210, 255)):
    rr = random.Random(seed)
    for k in range(n):
        x, y, r = rr.uniform(0, W), rr.uniform(0, H * ymax), rr.uniform(1, 3.2); a = int(110 + 130 * (0.5 + 0.5 * math.sin(t * 2 + k)))
        d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=col + (a,))
def skyline(d, base, seed=2, col=(20, 26, 58), win=(255, 210, 120), hmin=250, hmax=650, wins=0.35, x0=-10, x1=W + 10):
    rr = random.Random(seed); x = x0
    while x < x1:
        bw = rr.randint(70, 150); bh = rr.randint(hmin, hmax); d.rectangle([P(x), P(base - bh), P(x + bw), P(base)], fill=col)
        for wy in range(int(base - bh + 30), int(base - 20), 34):
            for wx in range(int(x + 12), int(x + bw - 14), 24):
                if rr.random() < wins: d.rectangle([P(wx), P(wy), P(wx + 10), P(wy + 14)], fill=win)
        x += bw + rr.randint(4, 20)
def moon(im, x, y, r=60):
    soft_light(im, x, y, r * 3.2, (200, 210, 255), 90); d = D(im); d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=(238, 238, 255))
    d.ellipse([P(x - r * 0.4), P(y - r * 0.3), P(x - r * 0.1), P(y)], fill=(215, 215, 238)); d.ellipse([P(x + r * 0.2), P(y + r * 0.2), P(x + r * 0.5), P(y + r * 0.5)], fill=(215, 215, 238))
def poly(d, pts, fill, outline=None, w=0): d.polygon([(P(x), P(y)) for x, y in pts], fill=fill, outline=outline, width=P(w) if w else 0)
def rect(d, x0, y0, x1, y1, fill, r=0, outline=None, w=0):
    if r: d.rounded_rectangle([P(x0), P(y0), P(x1), P(y1)], radius=P(r), fill=fill, outline=outline, width=P(w) if w else 0)
    else: d.rectangle([P(x0), P(y0), P(x1), P(y1)], fill=fill, outline=outline, width=P(w) if w else 0)
def circ(d, x, y, r, fill, outline=None, w=0): d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=fill, outline=outline, width=P(w) if w else 0)
def line(d, pts, col, w): d.line([(P(x), P(y)) for x, y in pts], fill=col, width=max(1, P(w)), joint="curve")
def clouds(d, y, seed, col=(70, 70, 120, 200), n=6, s=1.0, t=0, drift=8):
    rr = random.Random(seed)
    for k in range(n):
        cx = (rr.uniform(-100, W + 100) + t * drift * (0.5 + rr.random())) % (W + 400) - 200; cy = y + rr.uniform(-60, 60); w = rr.uniform(160, 300) * s
        for j in range(5): circ(d, cx + (j - 2) * w * 0.28, cy - (40 if j in (1, 2, 3) else 0) * s - (25 if j == 2 else 0) * s, w * 0.24, col)
# ------------------------------------------------------------------ characters
def face(d, cx, cy, r, look=(0, 0), mood="calm", blink=False):
    for sg in (-1, 1):
        ex, ey = cx + sg * r * 0.36, cy - r * 0.05; ew, eh = r * 0.2, r * 0.26
        if mood == "shock": ew, eh = r * 0.23, r * 0.3
        if mood in ("strain", "determined"): eh = r * 0.2
        if blink: d.line([(P(ex - ew), P(ey)), (P(ex + ew), P(ey))], fill=WHITE, width=max(1, P(r * 0.05))); continue
        d.ellipse([P(ex - ew), P(ey - eh), P(ex + ew), P(ey + eh)], fill=WHITE)
        pr = r * (0.075 if mood == "shock" else 0.09); px, py = ex + look[0] * ew * 0.5, ey + look[1] * eh * 0.5
        d.ellipse([P(px - pr), P(py - pr), P(px + pr), P(py + pr)], fill=HEAD)
        by = ey - eh - r * 0.12
        tilt = {"calm": 0, "smile": -0.02, "shock": -0.07, "worried": -0.1, "sad": -0.12, "shout": -0.1, "strain": -0.12, "determined": -0.1, "proud": -0.03}.get(mood, 0) * r
        if mood in ("shout", "strain", "determined"): tilt = -tilt; by += r * 0.03
        d.line([(P(ex - ew), P(by + sg * tilt)), (P(ex + ew), P(by - sg * tilt))], fill=WHITE, width=max(1, P(r * 0.06)))
    my = cy + r * 0.45
    if mood == "shock": d.ellipse([P(cx - r * 0.1), P(my - r * 0.12), P(cx + r * 0.1), P(my + r * 0.14)], fill=WHITE)
    elif mood in ("shout",): d.ellipse([P(cx - r * 0.2), P(my - r * 0.14), P(cx + r * 0.2), P(my + r * 0.26)], fill=WHITE); d.ellipse([P(cx - r * 0.13), P(my - r * 0.06), P(cx + r * 0.13), P(my + r * 0.19)], fill=(150, 30, 40))
    elif mood == "strain": d.rounded_rectangle([P(cx - r * 0.2), P(my - r * 0.05), P(cx + r * 0.2), P(my + r * 0.1)], radius=P(r * 0.04), fill=WHITE)
    elif mood in ("worried", "sad"): d.arc([P(cx - r * 0.18), P(my - r * 0.0), P(cx + r * 0.18), P(my + r * 0.22)], 200, 340, fill=WHITE, width=max(1, P(r * 0.05)))
    elif mood == "determined": d.line([(P(cx - r * 0.15), P(my)), (P(cx + r * 0.15), P(my - r * 0.02))], fill=WHITE, width=max(1, P(r * 0.05)))
    elif mood in ("smile", "proud"): d.chord([P(cx - r * 0.22), P(my - r * 0.18), P(cx + r * 0.22), P(my + r * 0.16)], 0, 180, fill=WHITE)
    else: d.arc([P(cx - r * 0.2), P(my - r * 0.18), P(cx + r * 0.2), P(my + r * 0.08)], 20, 160, fill=WHITE, width=max(1, P(r * 0.05)))
# arm poses: (upper, lower) angle in degrees measured from straight down, + = outward; per side (left, right)
POSES = {
    "stand": ((14, 6), (14, 6)), "wave": ((14, 6), (150, 170)), "flex": ((92, 175), (92, 175)), "lift": ((132, 176), (132, 176)),
    "push": ((95, 80), (95, 80)), "hug": ((70, 100), (70, 100)), "hold": ((20, -70), (20, -70)), "palms": ((40, 150), (40, 150)),
    "point": ((14, 6), (95, 95)), "cheer": ((150, 165), (150, 165)), "reach": ((120, 125), (120, 125)), "pull": ((60, 30), (60, 30)),
    "shrug": ((50, 120), (50, 120)), "fly": ((165, 178), (40, 30)), "float": ((60, 80), (60, 80)), "hands_hips": ((40, -40), (40, -40)),
    "cup": ((18, -80), (25, -70)), "phone": ((14, 6), (25, -95)), "sit": ((25, -40), (25, -40)),
}
def character(im, x, fy, s, t, mood="calm", look=(0, 0), ring=None, hood=HOOD, pose="stand", legs="stand", ph=0.0, hair=None,
              blinkoff=0.0, arms=None, flip=False, coat=False, lean=0.0, bob=True, suit=False):
    """Front-view actor. fy = feet y. s = scale (1 = ~720 px tall). legs: stand/run/walk/jump/crouch/float/sit/stepback."""
    d = D(im); br = (3 * math.sin(t * 1.8 + ph) if bob else 0) * s; L = ((14, 6), (14, 6))
    ap = arms or POSES.get(pose, L)
    if pose == "run" or legs == "run":
        sw = math.sin(t * 13 + ph); ap = arms or ((40 + 45 * sw, -40 + 30 * sw), (40 - 45 * sw, -40 - 30 * sw))
    if pose == "walk":
        sw = math.sin(t * 7 + ph); ap = ((14 + 18 * sw, 4), (14 - 18 * sw, 4))
    hipy = fy - 300 * s; dx = lean * s
    if legs in ("crouch",): hipy = fy - 200 * s
    if legs == "sit": hipy = fy - 150 * s
    # legs
    def leg(sg, foot, knee=None):
        pts = [(x + dx + sg * 25 * s, hipy)] + ([knee] if knee else []) + [foot]
        line(d, pts, HEAD, 14 * s)
        circ(d, foot[0], foot[1], 0, None)
        d.ellipse([P(foot[0] - 30 * s), P(foot[1] - 12 * s), P(foot[0] + 30 * s), P(foot[1] + 12 * s)], fill=(240, 240, 240))
    if legs in ("stand", "stepback"):
        st = -18 if legs == "stepback" else 0
        for sg in (-1, 1): leg(sg, (x + sg * 40 * s + (st * s if sg == 1 else 0), fy))
    elif legs in ("run", "walk"):
        sp = 13 if legs == "run" else 7; amp = 1.0 if legs == "run" else 0.55
        for sg in (-1, 1):
            a = math.sin(t * sp + ph + (0 if sg < 0 else math.pi)) * amp
            fx = x + dx + sg * 20 * s + a * 110 * s; lift = max(0, math.cos(t * sp + ph + (0 if sg < 0 else math.pi))) * 60 * s * amp
            leg(sg, (fx, fy - lift), (x + dx + sg * 22 * s + a * 70 * s, hipy + 150 * s - lift * 0.5))
    elif legs == "jump":
        for sg in (-1, 1): leg(sg, (x + sg * 55 * s, fy - 40 * s), (x + sg * 70 * s, hipy + 120 * s))
    elif legs == "crouch":
        for sg in (-1, 1): leg(sg, (x + sg * 60 * s, fy), (x + sg * 95 * s, fy - 110 * s))
    elif legs == "float":
        for sg in (-1, 1): leg(sg, (x + sg * (55 + 10 * math.sin(t * 1.3 + sg)) * s, fy - 10 * s), (x + sg * 50 * s, hipy + 140 * s))
    elif legs == "sit":
        for sg in (-1, 1): leg(sg, (x + sg * 50 * s, fy), (x + sg * 60 * s, hipy + 10 * s))
    top = fy - 560 * s + br + (hipy - (fy - 300 * s))
    tx = x + dx
    body = COAT if coat else ((222, 226, 234) if suit else hood)
    d.rounded_rectangle([P(tx - 85 * s), P(top), P(tx + 85 * s), P(hipy + 20 * s)], radius=P(55 * s), fill=body)
    if coat: d.line([(P(tx), P(top + 40 * s)), (P(tx), P(hipy + 18 * s))], fill=(190, 196, 206), width=P(5 * s)); d.polygon([(P(tx - 30 * s), P(top + 5 * s)), (P(tx), P(top + 70 * s)), (P(tx + 30 * s), P(top + 5 * s))], fill=(70, 110, 170))
    else:
        d.rounded_rectangle([P(tx - 87 * s), P(hipy - 25 * s), P(tx + 87 * s), P(hipy + 22 * s)], radius=P(16 * s), fill=tuple(max(0, c - 40) for c in body))
        d.rounded_rectangle([P(tx - 45 * s), P(top + 170 * s), P(tx + 45 * s), P(top + 215 * s)], radius=P(14 * s), fill=tuple(max(0, c - 25) for c in body))
    if suit:
        rect(d, tx - 50 * s, top + 70 * s, tx + 50 * s, top + 160 * s, HOOD, 14 * s)
        for k in range(3): circ(d, tx - 25 * s + k * 25 * s, top + 115 * s, 8 * s, [(90, 220, 255), (255, 200, 90), (120, 230, 140)][k])
        rect(d, tx - 87 * s, hipy - 25 * s, tx + 87 * s, hipy + 22 * s, (170, 176, 190), 16 * s)
        for sg in (-1, 1): rect(d, tx + sg * 95 * s - 22 * s, top + 30 * s, tx + sg * 95 * s + 22 * s, top + 230 * s, (180, 186, 200), 16 * s)
    sh = top + 40 * s
    hands = []
    for k, sg in enumerate((-1, 1)):
        a1, a2 = ap[k]; a1r, a2r = math.radians(a1), math.radians(a2)
        ex, ey = tx + sg * 80 * s + sg * math.sin(a1r) * 125 * s, sh + math.cos(a1r) * 125 * s
        hx, hy = ex + sg * math.sin(a2r) * 115 * s, ey + math.cos(a2r) * 115 * s
        line(d, [(tx + sg * 72 * s, sh), (ex, ey), (hx, hy)], body, 40 * s)
        d.ellipse([P(hx - 21 * s), P(hy - 21 * s), P(hx + 21 * s), P(hy + 21 * s)], fill=HEAD); hands.append((hx, hy))
    hr = 125 * s; hy0 = top - hr * 0.85; hx0 = tx + lean * s * 0.3
    if hair == "bun": circ(d, hx0, hy0 - hr * 1.0, hr * 0.38, HEAD)
    if hair == "pigtails":
        for sg in (-1, 1): circ(d, hx0 + sg * hr * 1.02, hy0 - hr * 0.35, hr * 0.33, HEAD)
    if ring: glow(im, lambda dd: dd.ellipse([P(hx0 - hr - 12 * s), P(hy0 - hr - 12 * s), P(hx0 + hr + 12 * s), P(hy0 + hr + 12 * s)], outline=ring, width=max(2, P(9 * s))), 14 * s)
    d = D(im); d.ellipse([P(hx0 - hr), P(hy0 - hr), P(hx0 + hr), P(hy0 + hr)], fill=HEAD)
    if hair == "spiky":
        for k in range(5): a = math.radians(-150 + k * 30); poly(d, [(hx0 + math.cos(a - 0.25) * hr * 0.95, hy0 + math.sin(a - 0.25) * hr * 0.95), (hx0 + math.cos(a) * hr * 1.25, hy0 + math.sin(a) * hr * 1.25), (hx0 + math.cos(a + 0.25) * hr * 0.95, hy0 + math.sin(a + 0.25) * hr * 0.95)], HEAD)
    if coat:   # glasses for scientists
        for sg in (-1, 1): d.ellipse([P(hx0 + sg * hr * 0.36 - hr * 0.27), P(hy0 - hr * 0.33), P(hx0 + sg * hr * 0.36 + hr * 0.27), P(hy0 + hr * 0.23)], outline=(140, 200, 255), width=max(1, P(hr * 0.04)))
    face(d, hx0, hy0, hr, look, mood, blink=((t + blinkoff) % 3.4) < 0.11 and t > 0.3)
    if suit:   # glass helmet on its own layer so the face stays fully visible
        hrr = hr * 1.28
        rect(d, hx0 - hr * 0.95, hy0 + hr * 0.9, hx0 + hr * 0.95, hy0 + hr * 1.25, (200, 204, 214), hr * 0.15)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(lay)
        g.ellipse([P(hx0 - hrr), P(hy0 - hrr), P(hx0 + hrr), P(hy0 + hrr)], fill=(150, 200, 255, 38), outline=(210, 235, 255, 235), width=max(2, P(7 * s)))
        g.arc([P(hx0 - hrr * 0.8), P(hy0 - hrr * 0.85), P(hx0 + hrr * 0.6), P(hy0 + hrr * 0.6)], 200, 250, fill=(255, 255, 255, 200), width=max(2, P(10 * s)))
        glow_lay(im, lay, 4)
    return {"head": (hx0, hy0, hr), "hands": hands, "hip": (tx, hipy), "top": top}
def big_head(im, x, y, r, t, mood="calm", look=(0, 0), ring=None, hood=HOOD, hair=None):
    """Close-up: head fills the frame, hoodie shoulders below."""
    d = D(im); br = 4 * math.sin(t * 1.8)
    d.rounded_rectangle([P(x - r * 1.5), P(y + r * 0.85 + br), P(x + r * 1.5), P(y + r * 3.5)], radius=P(r * 0.6), fill=hood)
    d.polygon([(P(x - r * 0.55), P(y + r * 0.9 + br)), (P(x), P(y + r * 1.35 + br)), (P(x + r * 0.55), P(y + r * 0.9 + br))], fill=tuple(max(0, c - 40) for c in hood))
    if hair == "pigtails":
        for sg in (-1, 1): circ(d, x + sg * r * 1.02, y - r * 0.35, r * 0.33, HEAD)
    if ring: glow(im, lambda dd: dd.ellipse([P(x - r - 14), P(y - r - 14), P(x + r + 14), P(y + r + 14)], outline=ring, width=P(12)), 22)
    d = D(im); d.ellipse([P(x - r), P(y - r), P(x + r), P(y + r)], fill=HEAD)
    face(d, x, y, r, look, mood, blink=(t % 3.4) < 0.1 and t > 0.3)
# ------------------------------------------------------------------ text
def title(im, lines, t, y0=330, pop=0.35):
    """Big Poppins card lines: [(text, size, colour)]. Pops in with glow."""
    if t < 0: return
    a = min(1, t / pop)
    for k, (txt, sz, col) in enumerate(lines):
        y = y0 + sum((lines[j][1] + lines[j + 1][1]) * 0.56 for j in range(k)); sc = 1 + 0.18 * (1 - eout(a))
        tw = ImageDraw.Draw(im).textlength(txt, font=font(sz)) / K
        if tw > 800: sz = sz * 800 / tw
        f = font(sz * sc)
        def fn(dd, txt=txt, y=y, f=f, col=col):
            dd.text((P(540), P(y)), txt, font=f, fill=col + (int(255 * a),), anchor="mm", stroke_width=P(4), stroke_fill=(10, 10, 25, int(255 * a)))
        glow(im, fn, 10)
def pill(im, x, y, txt, sz=46, t=1.0, col=(20, 28, 64), tcol=CREAM, edge=(140, 200, 255)):
    """Small navy label tag."""
    if t <= 0: return
    a = min(1, t / 0.2); d = D(im); f = font(sz * (0.8 + 0.2 * a)); tw = d.textlength(txt, font=f) / K
    rect(d, x - tw / 2 - 30, y - sz * 0.75, x + tw / 2 + 30, y + sz * 0.75, col + (int(225 * a),), sz * 0.75, edge + (int(255 * a),), 4)
    d.text((P(x), P(y)), txt, font=f, fill=tcol + (int(255 * a),), anchor="mm")
def bubble(im, x, y, txt, sz, a=1.0, tail=None, col=(20, 30, 70), edge=(140, 200, 255), tcol=(235, 245, 255), speech=False):
    if a <= 0: return
    a = min(1, a); f = font(sz * (0.6 + 0.4 * a)); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    tw = d.textlength(txt, font=font(sz)) / K; w2, h2 = tw / 2 + 36, sz * 0.85 + 16; sc = 0.6 + 0.4 * a
    d.rounded_rectangle([P(x - w2 * sc), P(y - h2 * sc), P(x + w2 * sc), P(y + h2 * sc)], radius=P(h2 * sc), fill=col + (int(215 * a),), outline=edge + (int(255 * a),), width=P(4))
    if tail:
        if speech: poly(d, [(x - 24, y + h2 * sc - 6), (x + 24, y + h2 * sc - 6), (tail[0], tail[1])], col + (int(215 * a),))
        else:
            for k, rr in enumerate((13, 8)): u = 0.45 + k * 0.3; circ(d, lerp(x, tail[0], u), lerp(y + h2 * sc, tail[1], u), rr, col + (int(215 * a),), edge + (int(255 * a),), 3)
    d.text((P(x), P(y)), txt, font=f, fill=tcol + (int(255 * a),), anchor="mm")
    glow_lay(im, lay, 8)
def glow_lay(im, lay, blur):
    bb = lay.getbbox()
    if not bb: return
    pad = P(blur * 3); x0, y0, x1, y1 = max(0, bb[0] - pad), max(0, bb[1] - pad), min(im.size[0], bb[2] + pad), min(im.size[1], bb[3] + pad)
    cr = lay.crop((x0, y0, x1, y1)); im.alpha_composite(cr.filter(ImageFilter.GaussianBlur(P(blur))), (x0, y0)); im.alpha_composite(cr, (x0, y0))
# ------------------------------------------------------------------ fx
def speedlines(im, t, n=26, col=(255, 255, 255), seed=3, cx=540, cy=960, a=110, inner=380):
    d = D(im); rr = random.Random(seed + int(t * 20))
    for k in range(n):
        ang = rr.uniform(0, 2 * math.pi); r0 = rr.uniform(inner, inner + 250); r1 = r0 + rr.uniform(300, 700)
        line(d, [(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0), (cx + math.cos(ang) * r1, cy + math.sin(ang) * r1)], col + (a,), rr.uniform(3, 8))
def hlines(im, t, n=14, col=(255, 255, 255), seed=4, dirx=-1, a=120, y0=200, y1=1700):
    d = D(im); rr = random.Random(seed)
    for k in range(n):
        y = rr.uniform(y0, y1); L = rr.uniform(150, 420); x = (rr.uniform(0, W) - dirx * t * 2600) % (W + L) - L / 2
        line(d, [(x, y), (x + L, y)], col + (a,), rr.uniform(3, 7))
def debris(im, t, x, y, n=18, seed=5, col=(120, 90, 70), spread=600, up=900, g=2600, size=(10, 28)):
    d = D(im); rr = random.Random(seed)
    for k in range(n):
        vx = rr.uniform(-spread, spread); vy = -rr.uniform(up * 0.4, up); s = rr.uniform(*size); rot = rr.uniform(0, 6) + t * rr.uniform(-8, 8)
        px, py = x + vx * t, y + vy * t + 0.5 * g * t * t
        pts = [(px + math.cos(rot + j * 2.1) * s, py + math.sin(rot + j * 2.1) * s * 0.8) for j in range(3)]
        poly(d, pts, col)
def dust(im, t, x, y, n=10, seed=6, col=(200, 190, 210), r=60, spread=300):
    d = D(im); rr = random.Random(seed)
    for k in range(n):
        vx = rr.uniform(-spread, spread); u = eout(t / 1.2); a = int(150 * max(0, 1 - t / 1.4))
        circ(d, x + vx * u, y - rr.uniform(0, 80) * u, r * (0.5 + u) * rr.uniform(0.7, 1.3), col + (a,))
def cracks(im, x, y, t, n=7, L=380, seed=8, col=(10, 10, 16), w=7):
    d = D(im); rr = random.Random(seed); u = eout(t / 0.35)
    for k in range(n):
        a = rr.uniform(-math.pi, 0) if rr.random() < 0.3 else rr.uniform(-0.4, math.pi + 0.4); pts = [(x, y)]; px, py = x, y
        for j in range(5):
            a += rr.uniform(-0.6, 0.6); ln = L / 5 * rr.uniform(0.6, 1.3) * u; px += math.cos(a) * ln; py += math.sin(a) * ln * 0.45; pts.append((px, py))
        line(d, pts, col, w * (1 - 0.1 * k / n))
def burst(im, x, y, t, r=200, col=(255, 220, 140), n=12, seed=9):
    if t < 0 or t > 0.6: return
    u = eout(t / 0.45); a = int(255 * (1 - t / 0.6)); rr = random.Random(seed)
    def fn(dd):
        for k in range(n):
            ang = k / n * 2 * math.pi + rr.uniform(-0.2, 0.2); r0 = r * 0.3 * u; r1 = r * (0.6 + 0.6 * rr.random()) * u
            dd.line([(P(x + math.cos(ang) * r0), P(y + math.sin(ang) * r0)), (P(x + math.cos(ang) * r1), P(y + math.sin(ang) * r1))], fill=col + (a,), width=P(10))
    glow(im, fn, 10)
def ring_wave(im, x, y, t, r=300, col=(255, 255, 255), w=10, dur=0.7, sy=0.35):
    if t < 0 or t > dur: return
    u = eout(t / dur); a = int(220 * (1 - t / dur)); d = D(im)
    d.ellipse([P(x - r * u), P(y - r * u * sy), P(x + r * u), P(y + r * u * sy)], outline=col + (a,), width=max(1, P(w)))
def sparkles(im, t, x, y, n=8, r=200, col=(255, 230, 150), seed=10):
    rr = random.Random(seed)
    def fn(dd):
        for k in range(n):
            ang = rr.uniform(0, 2 * math.pi); rad = r * rr.uniform(0.5, 1.1); s = 10 + 8 * math.sin(t * 6 + k)
            px, py = x + math.cos(ang) * rad, y + math.sin(ang) * rad
            dd.polygon([(P(px), P(py - s * 1.6)), (P(px + s * 0.4), P(py)), (P(px), P(py + s * 1.6)), (P(px - s * 0.4), P(py))], fill=col + (230,))
            dd.polygon([(P(px - s * 1.6), P(py)), (P(px), P(py + s * 0.4)), (P(px + s * 1.6), P(py)), (P(px), P(py - s * 0.4))], fill=col + (230,))
    glow(im, fn, 8)
def rain(im, t, n=70, seed=11, col=(170, 190, 255), a=120, slant=0.25, speed=2400):
    d = D(im); rr = random.Random(seed)
    for k in range(n):
        x0 = rr.uniform(-200, W + 200); L = rr.uniform(40, 90); y = (rr.uniform(0, H) + t * speed) % (H + 200) - 100; x = x0 + slant * y
        line(d, [(x, y), (x + slant * L, y + L)], col + (a,), 3)
def vignette(im, a=150):
    @functools.lru_cache(maxsize=4)
    def _v(a):
        v = Image.new("L", (108, 192), 0); d = ImageDraw.Draw(v)
        for k in range(30): d.ellipse([-30 + k * 1.6, -40 + k * 2.6, 138 - k * 1.6, 232 - k * 2.6], fill=int(k / 30 * 255))
        v = v.filter(ImageFilter.GaussianBlur(10)).resize((W * K, H * K), Image.BILINEAR)
        lay = Image.new("RGBA", (W * K, H * K), (5, 5, 15, a)); lay.putalpha(Image.eval(v, lambda p: int(a * (1 - p / 255)))); return lay
    im.alpha_composite(_VIG.setdefault(a, _v(a)))
_VIG = {}
# ------------------------------------------------------------------ camera
def camera(im, u, move="push", amt=0.08, pt=(540, 960), shake=0.0, T=0.0, dutch=0.0):
    """Crop the 2x canvas to the 1080x1920 output. u = 0..1 progress through the shot."""
    e = ease(u); z0 = 1.04
    if move == "push": z = z0 + amt * e; cx, cy = pt
    elif move == "pull": z = z0 + amt * (1 - e); cx, cy = pt
    elif move == "crash": z = z0 + amt * eout(min(1, u * 3)); cx, cy = pt
    elif move in ("pan_l", "pan_r"): z = z0 + amt + 0.06; sg = -1 if move == "pan_l" else 1; cx, cy = pt[0] + sg * lerp(-1, 1, e) * 80, pt[1]
    elif move in ("tilt_up", "tilt_down"): z = z0 + amt + 0.06; sg = -1 if move == "tilt_up" else 1; cx, cy = pt[0], pt[1] + sg * lerp(-1, 1, e) * 120
    elif move == "drift": z = z0 + amt * 0.5 + amt * 0.5 * e; cx, cy = pt[0] + 30 * math.sin(u * 2), pt[1]
    else: z = z0; cx, cy = pt
    if shake: cx += shake * math.sin(T * 61) * 1.0; cy += shake * math.cos(T * 47)
    cw, ch = W / z, H / z; cx = min(max(cx, cw / 2), W - cw / 2); cy = min(max(cy, ch / 2), H - ch / 2, 150 + ch / 2)
    if dutch:
        im = im.rotate(dutch * (0.5 + 0.5 * e), resample=Image.BILINEAR, center=(P(cx), P(cy)))
        cw, ch = cw / 1.08, ch / 1.08
    box = (P(cx - cw / 2), P(cy - ch / 2), P(cx + cw / 2), P(cy + ch / 2))
    return im.resize((W, H), Image.BILINEAR, box=box, reducing_gap=2.0)
def zoom_through(o, u, pt=(540, 960), out=True):
    """Fast dive into a point over the last/first part of a shot. u = 0..1 local progress of the transition."""
    if u <= 0: return o
    z = 1 + 5 * (u ** 2) if out else 1 + 5 * ((1 - u) ** 2)
    cw, ch = W / z, H / z; cx = min(max(pt[0], cw / 2), W - cw / 2); cy = min(max(pt[1], ch / 2), H - ch / 2)
    return o.resize((W, H), Image.BILINEAR, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))
# ------------------------------------------------------------------ subtitles
def make_groups(words, n=4):
    G = []; cur = []
    for i, x in enumerate(words):
        cur.append(i)
        if len(cur) >= n or x[0][-1:] in '.,?!"' or x[0].endswith("..."): G.append(cur); cur = []
    if cur: G.append(cur)
    return G
def subtitle(o, T, words, groups, y=1470, cut=None):
    g = next((g for g in groups if words[g[0]][1] - 0.08 <= T <= words[g[-1]][2] + 0.25), None)
    if not g: return
    if cut is not None and words[g[-1]][2] < cut + 0.05 and T >= cut: return
    d = ImageDraw.Draw(o); f = ImageFont.truetype(BOLD, 60)
    parts = [(words[i][0].replace("...", "…").strip('"'), words[i][1] - 0.08 <= T) for i in g]
    full = " ".join(p for p, _ in parts); tw = d.textlength(full, font=f); x = W / 2 - tw / 2
    for k, (p, on) in enumerate(parts):
        if on: d.text((x, y), p, font=f, fill=(255, 255, 255) if k < len(parts) - 1 or True else GOLD, anchor="lm", stroke_width=7, stroke_fill=(8, 8, 20))
        x += d.textlength(p + " ", font=f)
