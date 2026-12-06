import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1080, 1920, 30
OUT = os.path.dirname(os.path.abspath(__file__))
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FONT = {}
def F(s):
    if s not in FONT: FONT[s] = ImageFont.truetype(FB, s)
    return FONT[s]
rng = np.random.default_rng(5)

# ---------------- background ----------------
def make_bg():
    y, x = np.mgrid[0:H + 400, 0:W + 200]
    d = np.sqrt(((x - (W + 200) / 2) / W) ** 2 + ((y - (H + 400) * 0.45) / H) ** 2)
    bg = np.stack([8 + 22 * np.exp(-d * 4), 14 + 36 * np.exp(-d * 4), 32 + 66 * np.exp(-d * 3.4)], -1)
    for _ in range(900):
        sx, sy = rng.integers(0, W + 200), rng.integers(0, H + 400)
        b = rng.uniform(50, 235) * (1 if rng.random() > 0.08 else 1.0)
        r = 2 if rng.random() > 0.85 else 1
        bg[max(0, sy - r + 1):sy + r, max(0, sx - r + 1):sx + r] = np.maximum(bg[max(0, sy - r + 1):sy + r, max(0, sx - r + 1):sx + r], b)
    return Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8))
BG = make_bg()
def background(t):
    ox = int(100 + 60 * math.sin(t * 0.05)); oy = int(200 - t * 4) % 400
    return BG.crop((ox, oy, ox + W, oy + H)).copy()

# ---------------- textures ----------------
def fbm(w, h, octaves=7, seed=0, base=4):
    r = np.random.default_rng(seed); out = np.zeros((h, w))
    for o in range(octaves):
        s = base * 2 ** o
        g = r.standard_normal((max(2, s // 2), s))
        g = np.concatenate([g, g[:, :1]], 1)  # wrap-ish in u
        im = Image.fromarray(((g - g.min()) / np.ptp(g) * 255).astype(np.uint8)).resize((w + w // s, h), Image.BICUBIC)
        out += np.array(im, float)[:, :w] / 255 / (1.8 ** o)
    return (out - out.min()) / np.ptp(out)

TW, TH = 1024, 512
def tex_earth():
    n = fbm(TW, TH, 7, 11); c = fbm(TW, TH, 6, 12, 6)
    lat = np.linspace(1, -1, TH)[:, None] * np.ones((1, TW))
    thr = np.quantile(n, 0.6); land = n > thr
    ocean = np.array([25, 85, 185]) * (0.85 + 0.3 * n[..., None])
    green = np.array([70, 140, 65]); brown = np.array([170, 140, 90])
    q = np.clip((n - thr) * 4, 0, 1)[..., None]; lc = green * (1 - q) + brown * q
    col = np.where(land[..., None], lc, ocean)
    ice = np.clip((np.abs(lat) - 0.82) * 8, 0, 1)[..., None]
    col = col * (1 - ice) + 240 * ice
    cl = np.clip((c - 0.55) * 3, 0, 0.9)[..., None]
    col = col * (1 - cl) + 245 * cl
    return col
def tex_blue():
    n = fbm(TW, TH, 6, 21, 4); n2 = fbm(TW, TH, 6, 22, 8)
    lat = np.linspace(1, -1, TH)[:, None] * np.ones((1, TW))
    band = np.sin(lat * 14 + n * 5.0) * 0.5 + 0.5
    c1 = np.array([12, 35, 110]); c2 = np.array([40, 110, 215]); c3 = np.array([110, 180, 245])
    col = c1 * (1 - band[..., None]) + c2 * band[..., None]
    hl = np.clip((n2 - 0.62) * 3.5, 0, 1)[..., None]
    return col * (1 - hl) + c3 * hl
TEX = {"earth": tex_earth(), "blue": tex_blue()}

GR = 420  # sprite radius in px
yy, xx = np.mgrid[-GR:GR, -GR:GR] / GR
RR = xx ** 2 + yy ** 2
Z = np.sqrt(np.clip(1 - RR, 0, 1))
LAT = np.arcsin(np.clip(-yy, -1, 1))
LON0 = np.arctan2(xx, np.maximum(Z, 1e-6))
ALPHA = np.clip((1 - np.sqrt(RR)) * GR * 0.9, 0, 1)
def planet(kind, rot, atmo=(120, 180, 255), light=(-0.55, -0.35, 0.76), night=0.06, tint=None):
    tex = TEX[kind]
    u = (((LON0 + rot) / (2 * np.pi)) % 1 * (TW - 1)).astype(int)
    v = ((0.5 - LAT / np.pi) * (TH - 1)).astype(int).clip(0, TH - 1)
    col = tex[v, u]
    L = np.array(light); L = L / np.linalg.norm(L)
    lam = np.clip(xx * L[0] + yy * L[1] + Z * L[2], 0, 1)
    col = col * (night + (1 - night) * lam ** 0.8)[..., None]
    rim = (1 - Z) ** 2.2 * np.clip(lam * 1.5 + 0.15, 0, 1)
    col = col + np.array(atmo) * rim[..., None] * 0.55
    if tint is not None:
        col = col * (1 - tint[3]) + np.array(tint[:3]) * tint[3]
    rgba = np.dstack([np.clip(col, 0, 255), ALPHA * 255]).astype(np.uint8)
    return Image.fromarray(rgba, "RGBA")

def glow_sprite(color, radius, strength=150, blur=40, ring=True):
    s = int(radius * 3); im = Image.new("L", (s, s), 0); d = ImageDraw.Draw(im)
    c = s // 2
    if ring: d.ellipse([c - radius - 10, c - radius - 10, c + radius + 10, c + radius + 10], outline=strength, width=24)
    else: d.ellipse([c - radius, c - radius, c + radius, c + radius], fill=strength)
    im = im.filter(ImageFilter.GaussianBlur(blur))
    col = Image.new("RGBA", (s, s), color + (0,)); col.putalpha(im)
    return col
GLOW_BLUE = glow_sprite((90, 160, 255), GR)
GLOW_EARTH = glow_sprite((120, 180, 255), GR, 120)

def star_sprite():
    R = 420; s = R * 4; c = s // 2
    y, x = np.mgrid[0:s, 0:s]; d = np.sqrt((x - c) ** 2 + (y - c) ** 2) / R
    n = np.array(Image.fromarray((rng.random((64, 64)) * 255).astype(np.uint8)).resize((s, s), Image.BICUBIC), float) / 255
    core = np.clip(1 - d, 0, 1) ** 0.35
    disc = d < 1
    col = np.zeros((s, s, 3))
    col[..., 0] = 255; col[..., 1] = 150 + 90 * core; col[..., 2] = 40 + 120 * core ** 3
    col = col * (0.85 + 0.15 * n[..., None])
    a = np.where(disc, 1.0, 0.0)
    halo = np.exp(-(d - 1).clip(0) * 3.2) * (1 - disc) * 0.85 * np.clip((1.95 - d) / 0.6, 0, 1)
    a = np.clip(a + halo, 0, 1)
    col = np.where(disc[..., None], col, np.array([255, 150, 60]) * np.ones_like(col))
    return Image.fromarray(np.dstack([col, a * 255]).astype(np.uint8), "RGBA")
STAR = star_sprite()

def paste(base, spr, cx, cy, scale):
    w, h = max(1, int(spr.width * scale)), max(1, int(spr.height * scale))
    s = spr.resize((w, h), Image.BILINEAR)
    base.alpha_composite(s, (int(cx - w / 2), int(cy - h / 2)))

# ---------------- UI ----------------
def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def label(img, text, t, y=420, col=(60, 150, 235)):
    if t < 0: return
    k = ease(t / 0.25)
    d = ImageDraw.Draw(img)
    f = F(54); tw = d.textlength(text, font=f)
    w = (tw + 48) * k
    if w < 4: return
    d.rectangle([W / 2 - w / 2, y - 40, W / 2 + w / 2, y + 40], fill=col + (255,))
    if k > 0.6:
        d.text((W / 2, y), text, font=f, fill=(255, 255, 255, int(255 * min(1, (k - 0.6) / 0.4))), anchor="mm")

def ring(img, cx, cy, r, t, col=(255, 220, 90), w=6, dot=True):
    if t < 0: return
    k = ease(t / 0.3); rr = r * (1.6 - 0.6 * k)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=col + (int(255 * k),), width=w)
    if dot: d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=col + (int(255 * k),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(8))); img.alpha_composite(lay)

def caption(img, word, t):
    if not word: return
    k = ease(t / 0.12); sc = 0.85 + 0.15 * k
    f = F(int(92 * sc))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text((W / 2 + 4, 1404), word, font=f, fill=(0, 0, 0, 160), anchor="mm")
    lay = lay.filter(ImageFilter.GaussianBlur(6)); d = ImageDraw.Draw(lay)
    d.text((W / 2, 1400), word, font=f, fill=(255, 255, 255, 255), anchor="mm")
    img.alpha_composite(lay)

def streaks(img, t, angle, n=140, seed=1, speed=1.0, color=(170, 230, 255), length=60, area=None):
    r = np.random.default_rng(seed)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = area or (0, 0, W, H)
    dx, dy = math.cos(angle), math.sin(angle)
    for i in range(n):
        px, py = r.uniform(x0 - 400, x1 + 400), r.uniform(y0 - 400, y1 + 400)
        v = r.uniform(900, 1700) * speed
        L = length * r.uniform(0.6, 1.4) * (0.6 + speed)
        px = (px + dx * v * t - x0 + 400) % (x1 - x0 + 800) + x0 - 400
        py = (py + dy * v * t - y0 + 400) % (y1 - y0 + 800) + y0 - 400
        a = int(r.uniform(120, 255))
        d.line([(px, py), (px - dx * L, py - dy * L)], fill=color + (a,), width=int(r.uniform(2, 5)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4))); img.alpha_composite(lay)

def astronaut(img, cx, cy, s, shake=0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    cx += shake
    wcol = (235, 235, 240, 255); g = (150, 150, 160, 255)
    d.rounded_rectangle([cx - 90 * s, cy - 40 * s, cx + 90 * s, cy + 190 * s], 40 * s, fill=wcol, outline=g, width=int(5 * s))
    for sx in (-1, 1):
        d.rounded_rectangle([cx + sx * 90 * s - 30 * s, cy - 20 * s, cx + sx * 90 * s + 30 * s, cy + 150 * s], 28 * s, fill=wcol, outline=g, width=int(5 * s))
        d.rounded_rectangle([cx + sx * 45 * s - 35 * s, cy + 170 * s, cx + sx * 45 * s + 35 * s, cy + 360 * s], 30 * s, fill=wcol, outline=g, width=int(5 * s))
    d.ellipse([cx - 95 * s, cy - 210 * s, cx + 95 * s, cy - 20 * s], fill=wcol, outline=g, width=int(5 * s))
    d.ellipse([cx - 65 * s, cy - 170 * s, cx + 70 * s, cy - 65 * s], fill=(30, 60, 110, 255))
    d.ellipse([cx - 40 * s, cy - 150 * s, cx - 5 * s, cy - 120 * s], fill=(140, 190, 255, 200))
    img.alpha_composite(lay)

def stink(img, cx, cy, R, t):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(7):
        ang = i / 7 * 2 * math.pi + 0.3
        bx, by = cx + math.cos(ang) * R * 1.05, cy + math.sin(ang) * R * 1.05
        pts = []
        for k in range(14):
            q = k / 13
            off = math.sin(q * 9 + t * 6 + i) * 22
            pts.append((bx + math.cos(ang) * q * 170 - math.sin(ang) * off, by + math.sin(ang) * q * 170 + math.cos(ang) * off))
        a = int(200 * min(1, t / 0.5))
        d.line(pts, fill=(150, 220, 90, a), width=12, joint="curve")
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(5)))
    img.alpha_composite(lay)

# ---------------- script + timing (placeholder pace) ----------------
LINES = [
    ("There's a planet out there that looks just like Earth.", "earth"),
    ("Same deep blue colour, like a giant ocean world.", "blue_intro"),
    ("But that blue isn't water... it's glass.", "glass_reveal"),
    ("It's called HD 189733b, and it's about 64 light-years away.", "distance"),
    ("It's so close to its star that the air there is over a thousand degrees,", "star"),
    ("hot enough to turn rock into tiny drops of glass.", "drops"),
    ("So it literally rains glass.", "rain_down"),
    ("But it doesn't even fall down, because the winds there hit around five thousand miles an hour.", "wind"),
    ("So the glass flies sideways.", "sideways"),
    ("Basically, if you stood there, you'd get blasted by burning glass moving faster than a bullet.", "blasted"),
    ("And just when you think it can't get any worse... scientists found out it smells like rotten eggs.", "stink"),
    ("So yeah. From far away, it looks like Earth.", "pullback"),
    ("Just... don't get any closer.", "closer"),
]
SPOKEN = {"HD": "H D", "189733b": "one eight nine seven three three b", "64": "sixty four"}
WPS = 2.9
def build_timeline():
    t = 0.0; scenes = []; words = []
    for text, sc in LINES:
        ws = text.split()
        syl = [len(SPOKEN.get(w.strip(".,"), w)) + 3 for w in ws]
        dur = sum(syl) / sum(syl) * len(ws) / WPS + 0.45 + text.count("...") * 0.4
        if any(w.strip(".,") in SPOKEN for w in ws): dur += 1.0
        tt = t
        for w, s in zip(ws, syl):
            wd = (dur - 0.45 - text.count("...") * 0.4) * s / sum(syl)
            words.append((tt, w.replace("...", "")))
            tt += wd + (0.4 if "..." in w else 0)
        scenes.append((t, t + dur, sc))
        t += dur
    return scenes, words, t + 0.8
SCENES, WORDS, TOTAL = build_timeline()
if os.path.exists(os.path.join(OUT, "words.json")):
    import json
    _w = json.load(open(os.path.join(OUT, "words.json")))
    WORDS = [(t, w) for li, w, t in _w]
    firsts = {}
    for li, w, t in _w: firsts.setdefault(li, t)
    starts = [0.0] + [max(0, firsts[i] - 0.12) for i in range(1, len(LINES))]
    TOTAL = 47.78 + 1.0
    SCENES = [(starts[i], starts[i + 1] if i + 1 < len(starts) else TOTAL, LINES[i][1]) for i in range(len(LINES))]

def word_at(t):
    cur = None
    for (ts, w) in WORDS:
        if ts <= t: cur = (ts, w)
    if cur and t - cur[0] < 1.2: return cur[1], t - cur[0]
    return None, 0

# ---------------- scenes ----------------
def sc_earth(img, t, d, T):
    z = 0.7 + 0.12 * t / d
    paste(img, GLOW_EARTH, W / 2, 900, z); paste(img, planet("earth", T * 0.12), W / 2, 900, z)

def sc_blue_intro(img, t, d, T):
    paste(img, GLOW_EARTH, 290, 1050, 0.42); paste(img, planet("earth", T * 0.12), 290, 1050, 0.42)
    paste(img, GLOW_BLUE, 780, 800, 0.55); paste(img, planet("blue", T * 0.1), 780, 800, 0.55)
    label(img, "LOOKS LIKE EARTH", t - 0.2)

def sc_glass_reveal(img, t, d, T):
    z = 0.8 + 0.35 * ease(t / d)
    paste(img, GLOW_BLUE, W / 2, 880, z); paste(img, planet("blue", T * 0.1), W / 2, 880, z)
    if t > d * 0.55:
        streaks(img, t, math.pi / 2, 60, 3, 0.4, (200, 240, 255), 30, (200, 500, 880, 1260))
        label(img, "GLASS", t - d * 0.55)

def sc_distance(img, t, d, T):
    paste(img, GLOW_EARTH, 250, 1250, 0.22); paste(img, planet("earth", T * 0.12), 250, 1250, 0.22)
    paste(img, GLOW_BLUE, 830, 620, 0.3); paste(img, planet("blue", T * 0.1), 830, 620, 0.3)
    k = ease((t - 3.6) / 1.0)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = 330, 1180, 750, 690
    for i in range(30):
        q0, q1 = i / 30, (i + 0.5) / 30
        if q1 > k: break
        dd.line([(x0 + (x1 - x0) * q0, y0 + (y1 - y0) * q0), (x0 + (x1 - x0) * q1, y0 + (y1 - y0) * q1)], fill=(255, 255, 255, 220), width=5)
    img.alpha_composite(lay)
    label(img, "HD 189733b", t - 0.1)
    label(img, "64 LIGHT-YEARS", t - 4.0, y=1000, col=(40, 40, 60))

def sc_star(img, t, d, T):
    paste(img, STAR, 360, 900, 0.75 + 0.03 * math.sin(T * 2))
    paste(img, GLOW_BLUE, 830, 880, 0.2)
    paste(img, planet("blue", T * 0.1, light=(-1, 0, 0.35), night=0.03), 830, 880, 0.2)
    label(img, "1,000°C+", t - 2.85, col=(225, 80, 50))

def sc_drops(img, t, d, T):
    z = 1.5
    paste(img, GLOW_BLUE, W / 2, 900, z * 0.8); paste(img, planet("blue", T * 0.1), W / 2, 900, z)
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(lay)
    r = np.random.default_rng(9)
    for i in range(40):
        x, y = r.uniform(200, 880), r.uniform(500, 1250)
        k = ease((t - r.uniform(0, d * 0.6)) / 0.4)
        if k <= 0: continue
        s = r.uniform(8, 18) * k
        dd.ellipse([x - s, y - s * 1.3, x + s, y + s], fill=(255, 190, 110, 230))
        dd.ellipse([x - s * 0.4, y - s * 0.8, x, y - s * 0.3], fill=(255, 255, 230, 255))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(6))); img.alpha_composite(lay)

def atmosphere_bg(img, T, dark=0.0):
    tex = TEX["blue"]
    sl = tex[150:350, :, :]
    im = Image.fromarray(np.clip(sl * (0.75 - dark), 0, 255).astype(np.uint8)).resize((W * 2, H), Image.BILINEAR)
    ox = int(T * 120) % W
    img.paste(im.crop((ox, 0, ox + W, H)).convert("RGBA"), (0, 0))

def sc_rain_down(img, t, d, T):
    atmosphere_bg(img, T * 0.2)
    streaks(img, t, math.pi / 2, 160, 4, 0.8, (190, 235, 255), 50)

def sc_wind(img, t, d, T):
    atmosphere_bg(img, T)
    ang = math.pi / 2 - (math.pi / 2 - 0.12) * ease((t - 0.6) / 1.6)
    streaks(img, t, ang, 170, 5, 0.8 + 1.2 * ease((t - 0.6) / 1.6), (190, 235, 255), 60)
    label(img, "5,000 MPH", t - d * 0.55, col=(225, 80, 50))

def sc_sideways(img, t, d, T):
    atmosphere_bg(img, T * 3)
    streaks(img, t, 0.08, 220, 6, 2.2, (200, 240, 255), 90)
    label(img, "SIDEWAYS", t - 0.3)

def sc_blasted(img, t, d, T):
    atmosphere_bg(img, T * 3, 0.15)
    sh = int(6 * math.sin(T * 60)) if t > d * 0.35 else 0
    astronaut(img, 450, 950, 1.1, sh)
    streaks(img, t, 0.06, 200, 7, 2.4, (255, 190, 120), 110)
    label(img, "FASTER THAN A BULLET", t - d * 0.72, col=(225, 80, 50))

def sc_stink(img, t, d, T):
    paste(img, GLOW_BLUE, W / 2, 880, 0.85)
    tint = (120, 200, 80, 0.18 * ease((t - d * 0.72) / 0.6))
    paste(img, planet("blue", T * 0.1, tint=tint), W / 2, 880, 0.85)
    if t > d * 0.72:
        stink(img, W / 2, 880, 360, t - d * 0.72)
        label(img, "ROTTEN EGGS", t - d * 0.72, col=(90, 150, 50))

def sc_pullback(img, t, d, T):
    z = 0.85 - 0.6 * ease(t / d)
    paste(img, GLOW_BLUE, W / 2, 880, z); paste(img, planet("blue", T * 0.1), W / 2, 880, z)
    if t > d * 0.7: label(img, "LOOKS LIKE EARTH", t - d * 0.7)

def sc_closer(img, t, d, T):
    z = 0.25 + 0.06 * ease(t / d)
    paste(img, GLOW_BLUE, W / 2, 880, z); paste(img, planet("blue", T * 0.1), W / 2, 880, z)
    ring(img, W / 2, 880, 170, t - 0.8, (235, 70, 60), dot=False)

SC = {k[3:]: v for k, v in globals().items() if k.startswith("sc_")}

def frame(T):
    img = background(T).convert("RGBA")
    for (a, b, name) in SCENES:
        if a <= T < b or (name == SCENES[-1][2] and T >= a):
            SC[name](img, T - a, b - a, T)
            break
    w, wt = word_at(T)
    caption(img, w, wt)
    # pop-in zoom on scene change
    for (a, b, name) in SCENES:
        if 0 <= T - a < 0.2:
            k = 1 + 0.04 * (1 - (T - a) / 0.2) ** 2
            cw, ch = W / k, H / k
            img = img.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
    return img.convert("RGB")

def render(name, t0, t1):
    tmp = os.path.join(OUT, f"{name}_tmp.mp4"); fin = os.path.join(OUT, f"{name}.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(round(t0 * FPS), round(t1 * FPS)):
        p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, fin)
    else: sys.exit("ffmpeg failed")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode == "preview":
        os.makedirs(os.path.join(OUT, "prev"), exist_ok=True)
        for i, (a, b, name) in enumerate(SCENES):
            frame(a + (b - a) * 0.75).resize((270, 480)).save(os.path.join(OUT, "prev", f"s{i:02d}.jpg"))
        print("TOTAL", TOTAL); sys.exit()
    if mode == "times":
        for s in SCENES: print(s)
        print(TOTAL); sys.exit()
    parts = []
    step = 8.0; t = 0.0; i = 0
    while t < TOTAL:
        nm = f"part{i}"; parts.append(nm)
        if mode in ("all", nm): render(nm, t, min(TOTAL, t + step))
        t += step; i += 1
    with open(os.path.join(OUT, "concat.txt"), "w") as f:
        for nm in parts: f.write(f"file '{nm}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    print("done", TOTAL)
