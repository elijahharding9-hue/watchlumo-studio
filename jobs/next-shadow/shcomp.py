"""'The Shadow Rule' - warm golden-hour story. Motion Detected v2 look (low-poly plates + 2D cast), one shot per phrase, every line literal."""
import json, math, os, subprocess, sys
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageEnhance
sys.path.insert(0, "/home/claude/v3d")
from cast import draw, ease, lerp, INK
OW, OH, FPS = 1080, 1920, 30; PL = "/home/claude/v3d/sh"; G = "/usr/share/fonts/truetype/google-fonts/"
def F(sz, w="ExtraBold"): return ImageFont.truetype(f"{G}Poppins-{w}.ttf", sz)
WORDS = json.load(open("/home/claude/sh/words.json")); WS = [w[0].lower().strip('.,?!"…:') for w in WORDS]
def at(ph, n=0):
    p = ph.split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]; return WORDS[hits[n]][1] - 0.06
END = WORDS[-1][2] + 3.0
YELLOW = (255, 214, 0); RED = (230, 40, 40)
def load(n, b=1.0, warm=None):
    im = Image.open(f"{PL}/{n}.png").convert("RGB")
    if b != 1.0: im = ImageEnhance.Brightness(im).enhance(b)
    if warm: im = ImageChops.multiply(im, Image.new("RGB", im.size, warm))
    return im
P = {"town": load("town", 1.05), "kitchen": ImageEnhance.Contrast(load("kitchen", 1.55, (255, 236, 205))).enhance(1.15), "lake": load("lake_day"),
     "dock": load("dock_sunset"), "docklow": load("dock_low") if os.path.exists(f"{PL}/dock_low.png") else load("dock_sunset")}
def base_spec(**k):
    d = dict(tie=None, scarf=None, vest=None, apron=False, tache=None, tachec=None, hat=None, hatc=None, hair=None, hairc=None, glasses=False, brows=(60, 40, 28)); d.update(k); return d
KID = base_spec(h=1.5, head=(150, 150), body=(230, 300), leg=250, coat=(205, 60, 50), sleeve=(205, 60, 50), shirt=(205, 60, 50), hoodie=True, hair="short", hairc=(92, 56, 30), skin=(240, 196, 160), brows=(80, 50, 30))
DAD = base_spec(h=1.88, head=(150, 150), body=(320, 400), leg=380, coat=(62, 104, 74), sleeve=(62, 104, 74), shirt=(236, 230, 214), hair="short", hairc=(60, 40, 28), tache="walrus", tachec=(84, 54, 30), skin=(236, 188, 150), hat="cap", hatc=(40, 60, 110))
GRAN = base_spec(h=1.6, head=(140, 140), body=(270, 330), leg=280, coat=(150, 100, 170), sleeve=(150, 100, 170), shirt=(240, 236, 230), hair="bun", hairc=(205, 205, 210), glasses=True, skin=(245, 210, 185), brows=(170, 170, 175))
JAKE = base_spec(h=1.5, head=(145, 145), body=(220, 300), leg=250, coat=(50, 100, 190), sleeve=(50, 100, 190), shirt=(50, 100, 190), hoodie=True, hat="cap", hatc=(240, 240, 240), skin=(170, 112, 80), brows=(40, 26, 18))
SPECS = {"kid": KID, "dad": DAD, "gran": GRAN, "jake": JAKE}
DOWN = (10, -14, None)
# ---------------------------------------------------------------- figure helpers
@lru_cache(maxsize=256)
def _fig(who, pose_items, px):
    pose = dict(pose_items); im, ax, ay = draw(SPECS[who], pose, px, ss=2 if px < 1400 else 1); return im, ax, ay
def fig(who, pose, px):
    pose = {k: (round(v, 1) if isinstance(v, float) else v) for k, v in pose.items()}
    return _fig(who, tuple(sorted(pose.items())), int(px * SPECS[who]["h"] / 1.8))
def sil(im, col=(28, 16, 22)): s = Image.new("RGBA", im.size, col + (255,)); s.putalpha(im.getchannel("A")); return s
def put(base, who, pose, x, footy, px, shadow=None, silhouette=False, sit=False):
    """shadow = (dx, len, opacity): drawn on the ground. None = no shadow (the point of the story)."""
    im, ax, ay = fig(who, pose, px)
    if sit:   # crop at the hips, dangle legs down
        k = im.size[1] / 1300 * (1300 / 1000) * 1.0; leg = SPECS[who]["leg"] * px * SPECS[who]["h"] / 1.8 / 1000
        hipy = int(ay - leg + 10); im = im.crop((0, 0, im.size[0], hipy + 30)).copy(); d = ImageDraw.Draw(im)
        w = max(3, int(px / 60)); col = (50, 54, 70)
        for sx in (-1, 1):
            d.line([(ax + sx * px * 0.05, hipy), (ax + sx * px * 0.06 + px * 0.02, hipy + 20)], fill=col, width=w * 3)
        ay = hipy + 20
    if shadow:
        dx, ln, op = shadow; a = im.getchannel("A"); h = max(2, int(im.size[1] * ln)); sh = a.resize((im.size[0], h)).transpose(Image.FLIP_TOP_BOTTOM)
        layer = Image.new("RGBA", base.size); blk = Image.new("RGBA", sh.size, (30, 18, 20, 255)); blk.putalpha(sh.point(lambda v: int(v * op)))
        top = int(footy); shear = dx
        blk = blk.transform((blk.size[0] + abs(int(shear * h)), h), Image.AFFINE, (1, -shear if shear > 0 else -shear, (0 if shear > 0 else shear * h), 0, 1, 0), Image.BICUBIC)
        layer.alpha_composite(blk, (int(x - ax - (0 if shear > 0 else abs(shear) * h)), top - int(h * (1 - (ay / im.size[1])) * 0.0) - 4))
        base.alpha_composite(layer.filter(ImageFilter.GaussianBlur(3)))
    if silhouette: im = sil(im)
    base.alpha_composite(im, (int(x - ax), int(footy - ay)))
def crop(img, cx, cy, s, t=0.0, shake=0.0):
    W, H = img.size; w = W * s; h = w * OH / OW
    if h > H: h = H; w = h * OW / OH
    cx += shake * math.sin(t * 31); cy += shake * math.cos(t * 23)
    cx = min(max(cx, w / 2), W - w / 2); cy = min(max(cy, h / 2), H - h / 2)
    return img.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((OW, OH), Image.LANCZOS)
def cam(img, u, a, b, t=0, shake=0): e = ease(u); return crop(img.convert("RGB"), *(lerp(p, q, e) for p, q in zip(a, b)), t=t, shake=shake)
def ring(o, x, y, r, t):   # red attention circle
    d = ImageDraw.Draw(o); k = min(1, t / 0.3); d.arc([x - r, y - r * 0.5, x + r, y + r * 0.5], -90, -90 + 360 * k, fill=RED, width=12)
def stamp(o, text, y=360, col=RED, t=1.0, size=96):
    d = ImageDraw.Draw(o); sc = 1 + 0.6 * max(0, 1 - t / 0.18); f = F(int(size * sc)); w = d.textlength(text, font=f)
    d.rounded_rectangle([540 - w / 2 - 34, y - size * sc * 0.7, 540 + w / 2 + 34, y + size * sc * 0.7], radius=20, fill=col, outline=(0, 0, 0), width=6)
    d.text((540, y), text, font=f, fill=(255, 255, 255), anchor="mm")
def ring_b(b, x, y, r, t):
    if t <= 0: return
    d = ImageDraw.Draw(b); k = min(1, t / 0.3); d.arc([x - r, y - r * 0.45, x + r, y + r * 0.45], -90, -90 + 360 * k, fill=RED + (255,), width=max(4, int(r / 14)))
def shade_patch(b, t):
    lay = Image.new("RGBA", b.size); ImageDraw.Draw(lay).polygon([(0, 1440), (1080, 1400), (1080, 1760), (0, 1800)], fill=(30, 30, 60, 120)); b.alpha_composite(lay.filter(ImageFilter.GaussianBlur(20)))
def sunflare(o, t):
    gl = Image.new("RGB", o.size); g = ImageDraw.Draw(gl); k = 0.85 + 0.15 * math.sin(t * 3)
    g.ellipse([780, -120, 1160, 260], fill=(int(255 * k), int(200 * k), 110)); [g.ellipse([900 - 120 * j, 140 + 120 * j, 960 - 110 * j, 200 + 110 * j], fill=(120, 80, 30)) for j in range(1, 4)]
    o.paste(ImageChops.screen(o, gl.filter(ImageFilter.GaussianBlur(30))))
def tag(o, text):
    d = ImageDraw.Draw(o); f = F(46); w = d.textlength(text, font=f); d.rounded_rectangle([60, 70, 60 + w + 50, 150], radius=16, fill=(0, 0, 0)); d.text((85, 110), text, font=f, fill=YELLOW, anchor="lm")
def sepia(o):
    g = o.convert("L"); return Image.blend(o, ImageChops.multiply(Image.merge("RGB", (g, g, g)), Image.new("RGB", o.size, (255, 220, 170))), 0.75)
def blur_bg(name, cx, cy, s, r=14): return crop(P[name], cx, cy, s).filter(ImageFilter.GaussianBlur(r)).convert("RGBA")
def closeup(bgname, who, pose, t, bgc=(540, 900, 0.5), zoom=(1.0, 1.08), u=0.0, x=540, footy=None, dark=0.0):
    base = blur_bg(bgname, *bgc)
    if dark: base = Image.blend(base, Image.new("RGBA", base.size, (0, 0, 0, 255)), dark)
    im, ax, ay = fig(who, pose, 2700); sp = SPECS[who]; fy = footy or 200 + (sp["leg"] + sp["body"][1] + 1.86 * sp["head"][1]) * 2700 * sp["h"] / 1.8 / 1000
    base.alpha_composite(im, (int(x - ax), int(fy - ay)))
    z = lerp(*zoom, ease(u)); return crop(base.convert("RGB"), 540, 820, 1 / z, t)
# ---------------------------------------------------------------- props drawn 2D
def mug(d, x, y, s=1.0, steam_t=None):
    d.rounded_rectangle([x - 40 * s, y - 70 * s, x + 36 * s, y + 10 * s], radius=int(10 * s), fill=(240, 240, 235), outline=INK, width=max(2, int(6 * s)))
    d.arc([x + 18 * s, y - 56 * s, x + 64 * s, y - 10 * s], 270, 90, fill=INK, width=max(2, int(8 * s))); d.ellipse([x - 34 * s, y - 78 * s, x + 30 * s, y - 62 * s], fill=(110, 70, 40))
    if steam_t is not None:
        for k in range(3):
            pts = [(x - 20 * s + k * 20 * s + 10 * s * math.sin(steam_t * 3 + j * 0.6 + k), y - 90 * s - j * 14 * s) for j in range(10)]
            d.line(pts, fill=(255, 255, 255), width=max(2, int(6 * s)), joint="curve")
def dog(base, x, footy, px, t, whine=False, look=1):
    d = ImageDraw.Draw(base); s = px / 300; c = (214, 160, 80); dk = (170, 115, 50); b = 4 * math.sin(t * 9) if whine else 0
    for lx in (-90, -50, 60, 95): d.rounded_rectangle([x + lx * s - 14 * s, footy - 110 * s, x + lx * s + 14 * s, footy], radius=int(10 * s), fill=dk, outline=INK, width=max(2, int(5 * s)))
    d.line([(x - 120 * s, footy - 170 * s), (x - 170 * s, footy - 230 * s + 20 * s * math.sin(t * 12))], fill=c, width=int(22 * s))
    d.ellipse([x - 140 * s, footy - 220 * s, x + 130 * s, footy - 100 * s], fill=c, outline=INK, width=max(2, int(6 * s)))
    hx = x + 150 * s * look; hy = footy - 250 * s + b
    d.ellipse([hx - 80 * s, hy - 70 * s, hx + 80 * s, hy + 70 * s], fill=c, outline=INK, width=max(2, int(6 * s)))
    d.ellipse([hx + look * 40 * s - 40 * s, hy + 10 * s, hx + look * 40 * s + 50 * s, hy + 60 * s], fill=(240, 210, 160), outline=INK, width=max(2, int(5 * s)))
    d.ellipse([hx + look * 70 * s - 14 * s, hy + 10 * s, hx + look * 70 * s + 14 * s, hy + 30 * s], fill=INK)
    for ex in (-25, 25): d.ellipse([hx + ex * s + look * 10 * s - 9 * s, hy - 25 * s, hx + ex * s + look * 10 * s + 9 * s, hy - 5 * s], fill=INK)
    for ex in (-1, 1): d.ellipse([hx + ex * 70 * s - 26 * s, hy - 60 * s, hx + ex * 70 * s + 26 * s, hy + 40 * s], fill=dk, outline=INK, width=max(2, int(5 * s)))
    if whine:
        for k in range(2): d.arc([hx + look * (120 + k * 40) * s - 30 * s, hy - 40 * s - k * 30 * s, hx + look * (120 + k * 40) * s + 30 * s, hy + 20 * s - k * 30 * s], -50, 50 if look > 0 else 230, fill=(255, 255, 255), width=int(6 * s))
def truck(base, x, y, s, t, kid_in=True):
    im = Image.new("RGBA", (int(900 * s), int(520 * s))); d = ImageDraw.Draw(im); W = lambda v: max(2, int(v * s)); S = lambda *p: [v * s for v in p]
    d.rounded_rectangle(S(20, 230, 880, 420), radius=W(30), fill=(200, 50, 40), outline=INK, width=W(8))
    d.polygon([tuple(S(470, 230)), tuple(S(520, 90)), tuple(S(760, 90)), tuple(S(840, 230))], fill=(200, 50, 40), outline=INK, width=W(8))
    win = [tuple(S(540, 220)), tuple(S(565, 110)), tuple(S(745, 110)), tuple(S(805, 220))]; d.polygon(win, fill=(190, 225, 240))
    if kid_in:
        kim, kax, kay = fig("kid", dict(mood="smile", eyes="dot", L=DOWN, R=DOWN), 330 * s); m = Image.new("L", im.size); ImageDraw.Draw(m).polygon(win, fill=255)
        lay = Image.new("RGBA", im.size); lay.alpha_composite(kim, (int(660 * s - kax), int(118 * s - (kay - 829 * 330 * s * 1.5 / 1.8 / 1000)))); im.paste(lay, (0, 0), ImageChops.multiply(lay.getchannel("A"), m)); d = ImageDraw.Draw(im)
    d.polygon(win, outline=INK, width=W(6))
    d.rectangle(S(860, 300, 890, 340), fill=(255, 230, 120))
    for wx in (180, 700):
        d.ellipse(S(wx - 80, 340, wx + 80, 500), fill=(30, 30, 34), outline=INK, width=W(6)); d.ellipse(S(wx - 36, 384, wx + 36, 456), fill=(180, 180, 185))
        a = t * 14; d.line([tuple(S(wx + 30 * math.cos(a), 420 + 30 * math.sin(a))), tuple(S(wx - 30 * math.cos(a), 420 - 30 * math.sin(a)))], fill=(60, 60, 60), width=W(6))
    base.alpha_composite(im, (int(x), int(y)))
def pancakes(t):
    o = blur_bg("kitchen", 600, 1000, 0.35, 8); d = ImageDraw.Draw(o)
    d.ellipse([140, 1250, 940, 1520], fill=(250, 250, 248), outline=INK, width=8)
    for k in range(5): d.ellipse([260, 1300 - k * 70, 820, 1430 - k * 70], fill=(226, 160, 70), outline=INK, width=7)
    d.rounded_rectangle([470, 970, 610, 1050], radius=16, fill=(250, 240, 200), outline=INK, width=6)
    drip = min(1, t / 1.2); d.line([(560, 1030), (560, 1030 + 260 * drip)], fill=(140, 70, 20), width=24)
    for k in range(6): d.line([(330 + k * 70, 1080), (330 + k * 70, 1080 + 80 * drip + 30 * math.sin(k))], fill=(150, 80, 25), width=14)
    return o.convert("RGB")
def hands(t):
    o = blur_bg("dock", 540, 900, 0.55, 18); d = ImageDraw.Draw(o); sk1, sk2 = (236, 188, 150), (240, 196, 160)
    d.rounded_rectangle([-100, 1000, 560, 1220], radius=110, fill=(62, 104, 74), outline=INK, width=10)
    d.rounded_rectangle([520, 1080, 1200, 1260], radius=90, fill=(205, 60, 50), outline=INK, width=10)
    d.ellipse([430, 920, 700, 1200], fill=sk1, outline=INK, width=10); d.ellipse([470, 1040, 720, 1280], fill=sk2, outline=INK, width=10)
    for k in range(4): d.line([(520 + k * 40, 960), (520 + k * 40, 1050)], fill=(200, 150, 115), width=8)
    gl = Image.new("RGBA", o.size); ImageDraw.Draw(gl).ellipse([300, 700, 900, 1400], fill=(255, 170, 80, 70)); o.alpha_composite(gl.filter(ImageFilter.GaussianBlur(80)))
    return o.convert("RGB")
def clock(o, x, y, r, hh, mm):
    d = ImageDraw.Draw(o); d.ellipse([x - r, y - r, x + r, y + r], fill=(250, 248, 240), outline=INK, width=10)
    for k in range(12): a = k * math.pi / 6; d.line([(x + 0.8 * r * math.sin(a), y - 0.8 * r * math.cos(a)), (x + 0.92 * r * math.sin(a), y - 0.92 * r * math.cos(a))], fill=INK, width=6)
    for ang, L, w in ((hh / 12 * 2 * math.pi + mm / 720 * 2 * math.pi, 0.5, 14), (mm / 60 * 2 * math.pi, 0.78, 9)): d.line([(x, y), (x + L * r * math.sin(ang), y - L * r * math.cos(ang))], fill=INK, width=w)
def notes(o, x, y, t):
    d = ImageDraw.Draw(o); f = F(80)
    for k in range(3):
        ph = (t * 0.8 + k / 3) % 1; d.text((x + k * 60 + 40 * math.sin(ph * 6), y - ph * 300), "♪", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 90), fill=(255, 255, 255, int(255 * (1 - ph))), stroke_width=4, stroke_fill=(0, 0, 0))
def heart_pulse(o, t):
    k = 0.5 + 0.5 * math.sin(t * 9); v = Image.new("L", o.size, 0); ImageDraw.Draw(v).rectangle([0, 0, OW, OH], fill=int(120 * k)); m = Image.new("L", o.size, 0)
    ImageDraw.Draw(m).ellipse([-200, 100, OW + 200, OH - 100], fill=255); m = ImageChops.invert(m.filter(ImageFilter.GaussianBlur(160)))
    o.paste(Image.new("RGB", o.size, (120, 0, 0)), (0, 0), ImageChops.multiply(v, m))
# ---------------------------------------------------------------- scene builders (return RGBA base in plate coords)
TOWN_SH = (-1.3, 0.5, 0.5); KIT_SH = (-1.4, 0.4, 0.55)
def town(t, people, walk=0.0, pre=None):
    b = P["town"].convert("RGBA")
    if pre: pre(b, t)
    for who, pose, x, fy, px, shd in people: put(b, who, pose, x + walk * t, fy, px, shadow=TOWN_SH if shd else None)
    return b
def kitchen(t, people, extra=None):
    b = P["kitchen"].convert("RGBA")
    if extra: extra(b, t)
    for who, pose, x, fy, px, shd in people: put(b, who, pose, x, fy, px, shadow=KIT_SH if shd else None)
    return b
def table_mug(b, t, steam=True): mug(ImageDraw.Draw(b), 620, 985, 0.42, t if steam else None)
def bob(t, a=6): return a * math.sin(t * 2.2)
def walkp(t, extra=None):
    p = dict(step=math.sin(t * 9) * 1.2, bob=abs(math.sin(t * 9)) * -14, L=(10 + 25 * math.sin(t * 9), -20, None), R=(10 - 25 * math.sin(t * 9), -20, None), mood="flat")
    if extra: p.update(extra)
    return p
def sunset_wide(t, u, a, b, people):
    base = P["dock"].convert("RGBA")
    for who, x, fy, px in people: put(base, who, dict(L=DOWN, R=DOWN), x, fy, px, silhouette=True, sit=True)
    return cam(base, u, a, b, t)
# ---------------------------------------------------------------- shot list
def S(ph, f, n=0): return (ph, n, f)
SH = [
 S("in my town", lambda T, t, u: (lambda o: (stamp(o, "NO SHADOW", 330, t=t), o)[1])(cam(town(t, pre=lambda b, t: ring_b(b, 660, 1590, 150, t - 0.3), people=[("kid", dict(L=DOWN, R=DOWN, bob=bob(t), mood="flat"), 260, 1500, 430, True), ("gran", dict(L=DOWN, R=DOWN, mood="flat"), 820, 1640, 500, True), ("dad", dict(L=DOWN, R=DOWN, bob=bob(t + 1), look=-0.3), 560, 1560, 560, False)]), u, (540, 1220, 0.72), (560, 1300, 0.6), t))),
 S("it means you've", lambda T, t, u: (lambda o: (stamp(o, "1 DAY LEFT", 360, t=t), o)[1])(cam(town(t, [("dad", dict(L=DOWN, R=DOWN, bob=bob(t), look=-0.3), 560, 1560, 560, False)]), u, (560, 1450, 0.42), (560, 1300, 0.5), t))),
 S("and there's one rule", lambda T, t, u: (lambda o: (stamp(o, "ONE RULE", 360, YELLOW and (20, 20, 20), t), o)[1])(closeup("town", "kid", dict(mood="flat", brow=1, L=DOWN, R=("ik", (230.0, -230.0), None)), t, (300, 1100, 0.4), (1.0, 1.1), u))),
 S("if you see someone", lambda T, t, u: cam(town(t, [("gran", dict(L=DOWN, R=("ik", (40.0, 150.0), "mug"), mood="smile"), 720, 1500, 560, False), ("kid", dict(L=DOWN, R=DOWN, look=0.6), 330, 1720, 640, True)]), u, (460, 1300, 0.7), (640, 1300, 0.55), t)),
 S("you never ever", lambda T, t, u: (lambda o: (stamp(o, "NEVER TELL THEM", 1500, t=t - 0.3) if t > 0.3 else None, o)[1])(closeup("town", "kid", dict(mood="frown", brow=-1, eyes="wide", L=DOWN, R=DOWN), t, (700, 1100, 0.4), (1.15, 1.0), u))),
 S("last summer", lambda T, t, u: (lambda o: (tag(o, "LAST SUMMER"), o)[1])(sepia(cam(town(t, [("jake", walkp(t), 100, 1560, 520, True)], walk=220), u, (300, 1250, 0.62), (520, 1250, 0.62), t)))),
 S("saw his grandma", lambda T, t, u: (lambda o: (tag(o, "LAST SUMMER"), o)[1])(sepia(cam(kitchen(t, [("gran", dict(L=DOWN, R=("ik", (60.0, 170.0), "mug"), mood="smile", bob=bob(t, 3)), 160, 1180, 470, False), ("jake", dict(L=DOWN, R=DOWN, eyes="wide", mood="o", look=-0.6), 860, 1420, 520, True)], table_mug), u, (500, 1180, 0.75), (300, 1150, 0.55), t)))),
 S("he panicked", lambda T, t, u: sepia(closeup("kitchen", "jake", dict(mood="o", eyes="wide", brow=1, look=-0.3, L=("ik", (-160.0, -60.0), None), R=("ik", (160.0, -60.0), None)), t, (400, 1100, 0.5), (1.0, 1.15), u))),
 S("and told her", lambda T, t, u: sepia(cam(kitchen(t, [("gran", dict(L=DOWN, R=("ik", (60.0, 170.0), "mug"), mood="flat", look=0.6), 200, 1180, 470, False), ("jake", dict(L=DOWN, R=(95, -5, None), mood="o", eyes="wide", look=-0.6), 640, 1300, 500, True)], table_mug), u, (420, 1150, 0.55), (420, 1120, 0.48), t, 3))),
 S("she didn't scream", lambda T, t, u: sepia(closeup("kitchen", "gran", dict(mood="flat", L=DOWN, R=DOWN), t, (300, 1000, 0.5), (1.12, 1.0), u))),
 S("she just smiled", lambda T, t, u: sepia(closeup("kitchen", "gran", dict(mood="smile", L=DOWN, R=("ik", (200.0, lerp(60, 200, ease(u))), "mug")), t, (300, 1000, 0.5), (1.0, 1.05), u))),
 S("thank you for telling", lambda T, t, u: sepia(closeup("kitchen", "gran", dict(mood="smile", eyes="blink" if 0.5 < t < 0.65 else "dot", look=0.2, L=DOWN, R=DOWN), t, (300, 1000, 0.5), (1.05, 1.25), u))),
 S("by lunch", lambda T, t, u: (lambda o: (clock(o, 540, 900, 260, 12, int(lerp(40, 60, ease(u)) % 60)), tag(o, "LAST SUMMER"), o)[2])(sepia(blur_bg("kitchen", 700, 700, 0.5, 10).convert("RGB")))),
 S("her chair was empty", lambda T, t, u: sepia(cam(kitchen(t, [], table_mug), u, (520, 1050, 0.45), (560, 1020, 0.36), t))),
 S("no ambulance", lambda T, t, u: sepia(cam(P["town"], u, (300, 1100, 0.5), (800, 1100, 0.5), t))),
 S("no goodbye", lambda T, t, u: sepia(cam(kitchen(t, [("jake", dict(L=DOWN, R=DOWN, mood="frown", brow=1, look=-0.4), 880, 1400, 520, True)]), u, (780, 1150, 0.5), (820, 1100, 0.42), t))),
 S("just her coffee", lambda T, t, u: (lambda o: (stamp(o, "STILL WARM", 1500, YELLOW and (190, 90, 20), t - 1.2) if t > 1.2 else None, o)[1])(sepia(cam(kitchen(t, [], table_mug), u, (620, 960, 0.2), (620, 950, 0.14), t)))),
 S("this morning", lambda T, t, u: (lambda o: (tag(o, "THIS MORNING"), o)[1])(cam(kitchen(t, [("kid", walkp(t, dict(look=-0.5)), lerp(1080, 900, ease(u)), 1500, 560, False)]), u, (700, 1200, 0.7), (620, 1180, 0.62), t))),
 S("and my dad was", lambda T, t, u: cam(kitchen(t, [("dad", dict(L=DOWN, R=DOWN, bob=bob(t), look=0.3, mood="smile"), 140, 1150, 520, False)], table_mug), u, (400, 1100, 0.7), (250, 1050, 0.5), t)),
 S("but nothing on the", lambda T, t, u: (cam(kitchen(t, extra=lambda b, t: (table_mug(b, t), ring_b(b, 250, 1170, 110, t - 0.3)), people=[("dad", dict(L=DOWN, R=DOWN, bob=bob(t), look=0.3, mood="smile"), 140, 1150, 520, False)]), u, (200, 900, 0.45), (230, 1080, 0.36), t))),
 S("no shadow", lambda T, t, u: (lambda o: (stamp(o, "NO SHADOW", 380, t=t), o)[1])(cam(kitchen(t, [("dad", dict(L=DOWN, R=DOWN, look=0.3, mood="smile"), 140, 1150, 520, False)], table_mug), u, (200, 1000, 0.38), (190, 1060, 0.3), t, 4))),
 S("my chest went tight", lambda T, t, u: (lambda o: (heart_pulse(o, t), o)[1])(closeup("kitchen", "kid", dict(mood="o", eyes="wide", brow=1, look=-0.3, L=DOWN, R=DOWN), t, (700, 1100, 0.5), (1.0, 1.2), u))),
 S("he was just making", lambda T, t, u: cam(kitchen(t, [("dad", dict(L=DOWN, R=("ik", (130.0, 120.0), "pan"), look=0.5, mood="smile", bob=bob(t, 4)), 640, 1080, 470, False)]), u, (560, 980, 0.5), (700, 980, 0.42), t)),
 S("humming like any", lambda T, t, u: (lambda o: (notes(o, 700, 700, t), o)[1])(closeup("kitchen", "dad", dict(mood="smile", eyes="blink", look=0.4, L=DOWN, R=DOWN, nod=6 * math.sin(t * 5)), t, (800, 900, 0.4), (1.1, 1.0), u))),
 S("i wanted to tell", lambda T, t, u: closeup("kitchen", "kid", dict(mood="o", brow=1, look=-0.5, L=DOWN, R=DOWN), t, (300, 1000, 0.5), (1.0, 1.1), u)),
 S("but i didn't want", lambda T, t, u: closeup("kitchen", "kid", dict(mood="frown", brow=1, look=0.0, eyes="dot", L=DOWN, R=DOWN), t, (300, 1000, 0.5), (1.2, 1.35), u, dark=0.25)),
 S("so i just smiled", lambda T, t, u: closeup("kitchen", "kid", dict(mood="smile", brow=1, look=-0.3, L=DOWN, R=DOWN), t, (600, 1000, 0.5), (1.0, 1.06), u)),
 S("and gave him a", lambda T, t, u: cam(kitchen(t, [("dad", dict(L=("ik", (-40.0, 140.0), None), R=("ik", (60.0, 140.0), None), mood="smile", eyes="blink", look=0.4), 520, 1300, 620, False), ("kid", dict(L=("ik", (-190.0, 60.0), None), R=("ik", (190.0, 60.0), None), mood="smile", eyes="blink", look=-0.6), 560, 1340, 560, False)]), u, (560, 1120, 0.5), (560, 1080, 0.42), t)),
 S("but after that hug", lambda T, t, u: closeup("kitchen", "dad", dict(mood="smile" if u < 0.4 else "flat", look=0.2, L=DOWN, R=DOWN), t, (200, 900, 0.4), (1.0, 1.1), u)),
 S("like something in", lambda T, t, u: closeup("kitchen", "dad", dict(mood="flat", look=0.6, nod=20, L=DOWN, R=DOWN), t, (200, 900, 0.4), (1.25, 1.4), u, dark=0.2)),
 S("dad didn't go", lambda T, t, u: (lambda o: (clock(o, 210, 420, 130, 9, 15), o)[1])(cam(kitchen(t, [("dad", dict(L=("ik", (-80.0, 140.0), None), R=("ik", (80.0, 140.0), None), mood="flat", look=0.4), 900, 1260, 560, False)]), u, (700, 1100, 0.6), (780, 1100, 0.5), t))),
 S("he kept staring", lambda T, t, u: closeup("kitchen", "dad", dict(mood="flat", look=0.5, nod=30, eyes="dot", L=DOWN, R=DOWN), t, (500, 1300, 0.4), (1.1, 1.2), u)),
 S("by my feet", lambda T, t, u: cam(kitchen(t, [("kid", dict(L=DOWN, R=DOWN, look=0.3), 600, 1450, 620, False)]), u, (600, 1500, 0.4), (600, 1420, 0.32), t)),
 S("and biscuit our", lambda T, t, u: (lambda b: (dog(b, 560, 1480, 260, t, look=1), cam(b, u, (560, 1280, 0.5), (540, 1300, 0.42), t))[1])(P["kitchen"].convert("RGBA").copy())),
 S("wouldn't stop whining", lambda T, t, u: (lambda b: (put(b, "kid", dict(L=DOWN, R=DOWN, look=-0.3, mood="frown", brow=1), 820, 1520, 640, False), dog(b, 420, 1520, 300, t, True, 1), cam(b, u, (560, 1200, 0.62), (640, 1250, 0.55), t, 2))[2])(P["kitchen"].convert("RGBA").copy())),
 S("so i asked dad", lambda T, t, u: cam(kitchen(t, [("dad", dict(L=DOWN, R=DOWN, mood="flat", look=0.4), 360, 1280, 600, False), ("kid", dict(L=DOWN, R=(110, -40, None), mood="smile", look=-0.5), 720, 1330, 540, False)]), u, (540, 1120, 0.55), (540, 1060, 0.5), t)),
 S("we got pancakes", lambda T, t, u: crop(pancakes(t), 540, 1100, lerp(0.95, 0.8, ease(u)), t)),
 S("we went fishing", lambda T, t, u: cam((lambda b: (put(b, "dad", dict(L=DOWN, R=("ik", (120.0, 90.0), "rod"), mood="smile", look=0.4), 640, 1220, 420), put(b, "kid", dict(L=DOWN, R=("ik", (120.0, 90.0), "rod"), mood="smile", look=0.4), 330, 1260, 330), b)[2])(P["lake"].convert("RGBA").copy()), u, (520, 1000, 0.7), (480, 1050, 0.6), t)),
 S("he even let me", lambda T, t, u: (lambda b: (truck(b, lerp(-700, 380, ease(u)), 1100, 1.1, t), cam(b, u, (500, 1250, 0.8), (720, 1250, 0.8), t, 2))[1])(P["town"].convert("RGBA").copy())),
 S("and he never lets", lambda T, t, u: closeup("town", "kid", dict(mood="smile", eyes="blink" if t % 1.5 < 0.15 else "dot", brow=-1, L=("ik", (-150.0, 80.0), None), R=("ik", (150.0, 80.0), None)), t, (500, 900, 0.5), (1.0, 1.1), u)),
 S("and every time the", lambda T, t, u: (lambda o: (sunflare(o, t), o)[1])(cam(town(t, [("dad", walkp(t, dict(look=0.4)), 120, 1500, 560, False), ("kid", walkp(t + 0.3, dict(look=0.4)), -60, 1540, 470, False)], walk=200), u, (400, 1200, 0.75), (600, 1150, 0.68), t))),
 S("he made us walk", lambda T, t, u: (lambda b: cam(b, u, (520, 1250, 0.6), (700, 1250, 0.55), t))(town(t, pre=shade_patch, people=[("dad", walkp(t, dict(look=0.5, L=("ik", (180.0, 140.0), None))), 300, 1580, 600, False), ("kid", walkp(t + 0.3, dict(look=-0.3)), 520, 1620, 500, False)], walk=180))),
 S("at sunset", lambda T, t, u: sunset_wide(t, u, (540, 960, 1.0), (540, 1050, 0.6), [("dad", 515, 1015, 170), ("kid", 585, 1015, 135)])),
 S("and dad said", lambda T, t, u: closeup("dock", "dad", dict(mood="flat", look=0.4, L=DOWN, R=DOWN), t, (540, 800, 0.5), (1.0, 1.1), u)),
 S("i said saw", lambda T, t, u: closeup("dock", "kid", dict(mood="o", brow=1, look=-0.4, L=DOWN, R=DOWN), t, (500, 800, 0.5), (1.1, 1.0), u)),
 S("he pointed at", lambda T, t, u: cam((lambda b: (put(b, "dad", dict(L=DOWN, R=("ik", (230.0, 300.0), None), mood="flat", look=0.6), 400, 1560, 620, sit=True), put(b, "kid", dict(L=DOWN, R=DOWN, mood="o", look=-0.5), 690, 1580, 540, sit=True), b)[2])(P["docklow"].convert("RGBA").copy()), u, (540, 1250, 0.85), (580, 1350, 0.65), t)),
 S("my shadow was", lambda T, t, u: (lambda o: (stamp(o, "NO SHADOW", 360, t=t - 0.6) if t > 0.6 else None, o)[1])(cam((lambda b: (put(b, "kid", dict(L=DOWN, R=DOWN, mood="o", eyes="wide", look=-0.5), 690, 1580, 540, sit=True), ring_b(b, 560, 1640, 120, t - 0.2), b)[2])(P["docklow"].convert("RGBA").copy()), u, (620, 1450, 0.5), (620, 1500, 0.42), t, 3))),
 S("he wasn't the one", lambda T, t, u: closeup("dock", "kid", dict(mood="frown", eyes="wide", brow=1, look=0.0, L=DOWN, R=DOWN), t, (500, 800, 0.5), (1.0, 1.25), u)),
 S("we both were", lambda T, t, u: sunset_wide(t, u, (540, 1000, 0.6), (540, 1000, 0.8), [("dad", 515, 1015, 170), ("kid", 585, 1015, 135)])),
 S("he held my hand", lambda T, t, u: crop(hands(t), 540, 1100, lerp(0.9, 0.75, ease(u)), t)),
 S("i'm not letting", lambda T, t, u: sunset_wide(t, u, (540, 1050, 0.5), (540, 960, 1.0), [("dad", 515, 1015, 170), ("kid", 585, 1015, 135)])),
]
STARTS = [(0.0 if i == 0 else at(p, n), f) for i, (p, n, f) in enumerate(SH)]
for i in range(1, len(STARTS)): assert STARTS[i][0] > STARTS[i - 1][0], SH[i][0]
OUTRO = WORDS[-1][2] + 0.5
GROUPS = []; _g = []
for _k, _w in enumerate(WORDS):
    _g.append(_k)
    if len(_g) == 3 or _w[0][-1] in ".,?!\"" or _w[0].endswith("..."): GROUPS.append(_g); _g = []
if _g: GROUPS.append(_g)
GOF = {k: g for g in GROUPS for k in g}
KEY = {"shadow", "disappears", "one", "day", "rule", "never", "tell", "grandma", "panicked", "told", "smiled", "lunch", "empty", "ambulance", "goodbye", "coffee", "warm", "dad",
       "sunlight", "nothing", "floor", "tight", "eggs", "tell", "hug", "quiet", "changed", "work", "feet", "biscuit", "whining", "me", "pancakes", "fishing", "truck", "drive", "sun", "shade",
       "sunset", "dock", "too", "gone", "leaving", "both", "hand", "alone"}
def caption(o, T):
    if T > WORDS[-1][2] + 0.4: return
    i = max([k for k, w in enumerate(WORDS) if w[1] <= T + 0.02] or [0]); grp = [WORDS[k] for k in GOF[i]]; d = ImageDraw.Draw(o); f = F(84)
    txt = [w[0].upper().strip('".?,!') for w in grp]; ws = [d.textlength(x + " ", font=f) for x in txt]; x = OW / 2 - (sum(ws) - d.textlength(" ", font=f)) / 2
    for w, wd in zip(txt, ws):
        c = YELLOW if w.lower().strip('"') in KEY else (255, 255, 255)
        d.text((x, 1230), w, font=f, fill=c, anchor="lm", stroke_width=9, stroke_fill=(0, 0, 0)); x += wd
def outro(T, t0):
    o = Image.blend(crop(P["dock"], 540, 960, 1.0), Image.new("RGB", (OW, OH), (0, 0, 0)), 0.55); d = ImageDraw.Draw(o)
    d.text((540, 760), "WOULD YOU", font=F(110), fill=(255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0)); d.text((540, 890), "HAVE TOLD HIM?", font=F(100), fill=YELLOW, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
    d.rounded_rectangle([290, 1020, 790, 1100], radius=40, fill=YELLOW); d.text((540, 1060), "COMMENT YES OR NO", font=F(40), fill=(0, 0, 0), anchor="mm"); d.text((540, 1180), "@watchlumo", font=F(40, "Bold"), fill=(255, 255, 255), anchor="mm")
    return o
def frame(T):
    if T >= OUTRO: return outro(T, OUTRO)
    i = max(k for k, (s0, _) in enumerate(STARTS) if s0 <= T); s0, f = STARTS[i]; s1 = STARTS[i + 1][0] if i + 1 < len(STARTS) else OUTRO; t = T - s0
    o = f(T, t, t / max(0.1, s1 - s0)).convert("RGB")
    if t < 0.1 and i > 0: o = Image.blend(o, Image.new("RGB", o.size, (255, 240, 220)), (1 - t / 0.1) * 0.5)
    caption(o, T); return o
if __name__ == "__main__":
    if sys.argv[1] == "board":
        tiles = []
        for i, (s0, f) in enumerate(STARTS):
            s1 = STARTS[i + 1][0] if i + 1 < len(STARTS) else OUTRO; T = s0 + (s1 - s0) * 0.6
            tl = frame(T).resize((180, 320)); ImageDraw.Draw(tl).text((4, 4), f"{i} {T:.1f}", fill=(255, 255, 0)); tiles.append(tl)
        tiles.append(frame(END - 1).resize((180, 320)))
        cols = 9; rows = (len(tiles) + cols - 1) // cols; sh = Image.new("RGB", (180 * cols, 320 * rows))
        for k, tl in enumerate(tiles): sh.paste(tl, (180 * (k % cols), 320 * (k // cols)))
        sh.save(sys.argv[2]); print("ok", END, len(STARTS))
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out + "_tmp.mp4"], stdin=subprocess.PIPE)
        for k in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): p.stdin.write(frame(k / FPS).tobytes())
        p.stdin.close(); p.wait(); os.rename(out + "_tmp.mp4", out); print("ok", out)
