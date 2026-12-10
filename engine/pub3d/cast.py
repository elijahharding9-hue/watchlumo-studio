"""2D cartoon cast drawn per frame (reference look): chunky heads, thick ink, flat 2-tone shading, varied builds, real poses."""
import math
from PIL import Image, ImageDraw, ImageChops
INK = (22, 16, 16)
def lerp(a, b, u): return a + (b - a) * u
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def shade(c, k=0.82): return tuple(int(v * k) for v in c)
ALF = dict(h=1.62, head=(150, 140), body=(250, 330), leg=300, coat=(122, 74, 40), shirt=(235, 226, 205), tie=None, scarf=(180, 40, 36), vest=None,
           hat="cap", hatc=(72, 92, 140), tache="walrus", tachec=(96, 56, 28), hair=None, skin=(252, 212, 176), brows=(70, 40, 20), apron=False)
PERCY = dict(h=1.98, head=(118, 150), body=(180, 400), leg=430, coat=(36, 88, 60), shirt=(240, 236, 222), tie=(30, 28, 36), scarf=None, vest=(176, 48, 40),
             hat="top", hatc=(30, 26, 30), tache="handlebar", tachec=(60, 40, 30), hair=None, skin=(250, 220, 190), brows=(60, 40, 30), apron=False)
SCI1 = dict(h=1.82, head=(130, 140), body=(230, 380), leg=360, coat=(240, 244, 248), sleeve=(240, 244, 248), shirt=(120, 170, 220), tie=(40, 60, 110), scarf=None, vest=None,
            hat=None, hatc=None, tache=None, tachec=None, hair="short", hairc=(50, 34, 26), glasses=True, skin=(240, 196, 160), brows=(50, 34, 26), apron=False)
SCI2 = dict(h=1.70, head=(130, 138), body=(220, 360), leg=330, coat=(240, 244, 248), sleeve=(240, 244, 248), shirt=(200, 90, 120), tie=None, scarf=None, vest=None,
            hat=None, hatc=None, tache=None, tachec=None, hair="bun", hairc=(150, 70, 40), glasses=False, skin=(170, 112, 80), brows=(60, 30, 20), apron=False)
BERT = dict(h=1.76, head=(140, 140), body=(320, 360), leg=300, coat=(236, 230, 214), shirt=(236, 230, 214), tie=None, scarf=None, vest=(70, 44, 30),
            hat=None, hatc=None, tache=None, tachec=None, hair="bald", hairc=(60, 40, 28), skin=(246, 196, 160), brows=(60, 40, 28), apron=True)
def draw(spec, pose, px_h, ss=2):
    """Return (RGBA image, anchor_x, anchor_y) with the feet centre at the anchor. Units: 1000 = full height."""
    U = 1000; k = px_h * ss / U; Wc, Hc = int(1300 * k), int(1300 * k)
    im = Image.new("RGBA", (Wc, Hc)); d = ImageDraw.Draw(im); ox, oy = Wc / 2, Hc - 40 * k
    def P(x, y): return (ox + x * k, oy + y * k)
    def ell(cx, cy, rx, ry, **kw): d.ellipse([P(cx - rx, cy - ry), P(cx + rx, cy + ry)], **kw)
    def lw(v): return max(1, int(v * k))
    hx, hr = spec["head"]; bw, bh = spec["body"]; leg = spec["leg"]; lean = pose.get("lean", 0); bob = pose.get("bob", 0)
    hip = -leg + bob; top = hip - bh; cx = lean * 0.3
    # legs + boots
    for sx in (-1, 1):
        fx = sx * bw * 0.16 + pose.get("step", 0) * sx * 20
        d.line([P(sx * bw * 0.16 + cx * 0.5, hip - 10), P(fx, -18)], fill=INK, width=lw(13)); ell(fx + sx * 14, -12, 40, 22, fill=INK)
    # arms behind? (arms drawn after torso so actions read)
    def limb(pts, col):   # sleeve tube: ink outline + coloured fill, rounded joints and ends
        for w, c in ((34, INK), (22, col)):
            d.line([P(*q) for q in pts], fill=c, width=lw(w), joint="curve")
            for q in (pts[0], pts[1]): ell(q[0], q[1], w / 2 - 0.5, w / 2 - 0.5, fill=c)
    def hand(x, y, sx, ang=0):
        ell(x, y, 26, 24, fill=spec["skin"], outline=INK, width=lw(5)); ell(x - sx * 20, y - 10, 11, 9, fill=spec["skin"], outline=INK, width=lw(4))
    def arm(sx, a_sh, a_el, item=None):
        shx, shy = cx + sx * (bw / 2 - 30), top + 70; sleeve = spec.get("sleeve", spec["coat"]); L1, L2 = 150 * bh / 360 + 30, 140 * bh / 360 + 30
        if isinstance(a_sh, str):   # IK: a_el is the hand target (x, y) in units relative to the head-top frame
            tx, ty = a_el; tx = cx + tx; ty = top + ty; dx, dy = (tx - shx) * sx, ty - shy; D = min(math.hypot(dx, dy), L1 + L2 - 1)
            base = math.atan2(dx, dy); c1 = math.acos(max(-1, min(1, (L1 * L1 + D * D - L2 * L2) / (2 * L1 * D))))
            a1 = base + c1; ex, ey = shx + sx * math.sin(a1) * L1, shy + math.cos(a1) * L1
            hx2, hy2 = shx + sx * math.sin(base) * D, shy + math.cos(base) * D
            limb([(shx, shy), (ex, ey), (hx2, hy2)], sleeve)
            if item == "pint": pint(hx2, hy2, pose.get("tilt", 0) * sx)
            if item: props(item, hx2, hy2, sx)
            hand(hx2, hy2, sx); return
        a1 = math.radians(a_sh); ex, ey = shx + sx * math.sin(a1) * L1, shy + math.cos(a1) * L1
        a2 = math.radians(a_sh + a_el); hx2, hy2 = ex + sx * math.sin(a2) * L2, ey + math.cos(a2) * L2
        limb([(shx, shy), (ex, ey), (hx2, hy2)], sleeve)
        if item == "pint": pint(hx2, hy2, pose.get("tilt", 0) * sx)
        if item == "rag": ell(hx2, hy2 + 10, 34, 22, fill=(240, 240, 235), outline=INK, width=lw(5))
        if item: props(item, hx2, hy2, sx)
        hand(hx2, hy2, sx)
    def props(item, x, y, sx):
        if item == "clip":   # clipboard held in front
            d.rounded_rectangle([P(x - 60, y - 150), P(x + 60, y + 10)], radius=lw(8), fill=(150, 100, 60), outline=INK, width=lw(5))
            d.rectangle([P(x - 46, y - 130), P(x + 46, y - 4)], fill=(250, 250, 245))
            for k in range(4): d.line([P(x - 36, y - 110 + k * 26), P(x + 30, y - 110 + k * 26)], fill=(120, 140, 180), width=lw(4))
        if item == "tube":   # glowing test tube
            d.rounded_rectangle([P(x - 14, y - 130), P(x + 14, y + 6)], radius=lw(14), fill=(140, 255, 200), outline=INK, width=lw(5))
    def pint(x, y, tilt):
        a = math.radians(tilt); c, s = math.cos(a), math.sin(a)
        def R(px, py): return P(x + px * c - py * s, y + px * s + py * c)
        d.polygon([R(-30, -120), R(30, -120), R(26, 10), R(-26, 10)], fill=(226, 140, 30), outline=INK, width=lw(5))
        d.polygon([R(-31, -120), R(31, -120), R(31, -100), R(-31, -100)], fill=(250, 245, 230), outline=INK, width=lw(4))
        d.line([R(-14, -90), R(-12, -10)], fill=(255, 210, 120), width=lw(7))
    # torso
    body = [P(cx - bw / 2, top + 30), P(cx + bw / 2, hip + 20)]
    d.rounded_rectangle(body, radius=lw(46), fill=spec["coat"])
    d.rounded_rectangle([P(cx + bw * 0.18, top + 40), P(cx + bw / 2 - 8, hip + 10)], radius=lw(36), fill=shade(spec["coat"]))
    d.polygon([P(cx - bw * 0.2, top + 32), P(cx + bw * 0.2, top + 32), P(cx, top + 150)], fill=spec["shirt"])
    if spec["vest"]: d.polygon([P(cx - bw * 0.22, top + 90), P(cx, top + 150), P(cx + bw * 0.22, top + 90), P(cx + bw * 0.22, hip - 10), P(cx - bw * 0.22, hip - 10)], fill=spec["vest"], outline=INK, width=lw(4))
    if spec["apron"]: d.rounded_rectangle([P(cx - bw * 0.36, top + 170), P(cx + bw * 0.36, hip + 120)], radius=lw(14), fill=(250, 248, 240), outline=INK, width=lw(5))
    if spec["tie"]: d.polygon([P(cx - 14, top + 34), P(cx + 14, top + 34), P(cx + 20, top + 150), P(cx, top + 178), P(cx - 20, top + 150)], fill=spec["tie"], outline=INK, width=lw(4))
    if spec["scarf"]: d.polygon([P(cx - 60, top + 30), P(cx + 60, top + 30), P(cx + 18, top + 110), P(cx + 40, top + 160), P(cx, top + 165), P(cx - 18, top + 110)], fill=spec["scarf"], outline=INK, width=lw(4))
    for j in range(3):
        if not spec["apron"] and not spec.get("hoodie"): ell(cx + (bw * 0.12 if spec["vest"] else 0), top + 190 + j * 55, 9, 9, fill=(225, 190, 90), outline=INK, width=lw(3))
    d.rounded_rectangle(body, radius=lw(46), outline=INK, width=lw(8))
    if spec.get("hoodie"):   # hood + strings
        d.line([P(cx - 34, top + 40), P(cx - 40, top + 170)], fill=(230, 230, 235), width=lw(8)); d.line([P(cx + 34, top + 40), P(cx + 40, top + 170)], fill=(230, 230, 235), width=lw(8))
        d.rounded_rectangle([P(cx - bw * 0.3, hip - 130), P(cx + bw * 0.3, hip - 40)], radius=lw(20), outline=INK, width=lw(5))
    for sx, (a_sh, a_el, item) in ((-1, pose.get("L", (10, -14, None))), (1, pose.get("R", (10, -14, None)))):
        if not (sx == 1 and pose.get("arm_front")): arm(sx, a_sh, a_el, item)
    # head
    look = pose.get("look", 0); hy = top - hr * 0.86 + pose.get("nod", 0); hxc = cx + look * 10
    rx, ry = hx, hr
    for sx in (-1, 1): ell(hxc + sx * rx * 0.98 - look * 6, hy + 14, 24, 34, fill=spec["skin"], outline=INK, width=lw(6))
    ell(hxc, hy, rx, ry, fill=spec["skin"])
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse([P(hxc - rx, hy - ry), P(hxc + rx, hy + ry)], fill=255)
    m2 = Image.new("L", im.size, 0); ImageDraw.Draw(m2).ellipse([P(hxc - rx + rx * 1.25, hy - ry * 1.4), P(hxc + rx * 2.6, hy + ry * 1.4)], fill=255)
    im.paste(Image.new("RGBA", im.size, shade(spec["skin"], 0.88) + (255,)), (0, 0), ImageChops.multiply(m, m2)); d = ImageDraw.Draw(im)
    ell(hxc, hy, rx, ry, outline=INK, width=lw(8))
    if spec.get("hair") == "bald":
        for sx in (-1, 1): d.chord([P(hxc + sx * rx * 0.55 - 40, hy - 60), P(hxc + sx * rx * 0.55 + 40 + sx * 30, hy + 70)], 90 if sx < 0 else -90, 270 if sx < 0 else 90, fill=spec["hairc"])
        d.arc([P(hxc - 40, hy - ry * 0.85), P(hxc + 40, hy - ry * 0.55)], 200, 340, fill=shade(spec["skin"], 0.75), width=lw(5))
    if spec.get("hair") in ("short", "bun"):
        hc = spec["hairc"]; d.chord([P(hxc - rx * 1.02, hy - ry * 1.04), P(hxc + rx * 1.02, hy + ry * 0.25)], 180, 360, fill=hc, outline=INK, width=lw(7))
        if spec["hair"] == "bun": ell(hxc + 10, hy - ry * 1.08, rx * 0.42, ry * 0.32, fill=hc, outline=INK, width=lw(7))
    fx = hxc + look * rx * 0.28; ey = hy - ry * 0.08; eyes = pose.get("eyes", "dot"); mood = pose.get("mood", "flat"); brow = pose.get("brow", 0)
    for sx in (-1, 1):
        ex = fx + sx * rx * 0.36
        if eyes == "blink": d.line([P(ex - 16, ey), P(ex + 16, ey)], fill=INK, width=lw(7))
        elif eyes == "wide": ell(ex, ey, 26, 30, fill=(255, 255, 255), outline=INK, width=lw(5)); ell(ex + look * 6, ey, 10, 10, fill=INK)
        else: ell(ex, ey, 13, 17, fill=INK); ell(ex + 4, ey - 6, 4, 4, fill=(255, 255, 255))
        by = ey - 44 - (14 if eyes == "wide" else 0); tilt = brow * sx * 12
        d.line([P(ex - 24, by - tilt), P(ex + 24, by + tilt)], fill=spec["brows"], width=lw(11))
    if spec.get("glasses"):
        for sx in (-1, 1): ell(fx + sx * rx * 0.36, ey, 34, 30, outline=INK, width=lw(7))
        d.line([P(fx - rx * 0.36 + 34, ey), P(fx + rx * 0.36 - 34, ey)], fill=INK, width=lw(6))
    ell(fx + 2, hy + ry * 0.2, 16, 22, fill=shade(spec["skin"], 0.85), outline=INK, width=lw(5))
    my = hy + ry * 0.55
    if mood == "o": ell(fx, my, 16, 22, fill=(90, 20, 20), outline=INK, width=lw(5))
    elif mood == "smile": d.arc([P(fx - 40, my - 30), P(fx + 40, my + 16)], 20, 160, fill=INK, width=lw(6))
    elif mood == "frown": d.arc([P(fx - 34, my - 4), P(fx + 34, my + 30)], 200, 340, fill=INK, width=lw(6))
    else: d.line([P(fx - 22, my), P(fx + 22, my)], fill=INK, width=lw(6))
    t = spec["tache"]
    if t == "walrus": d.chord([P(fx - 74, hy + ry * 0.22), P(fx + 74, hy + ry * 0.62)], 180, 360, fill=spec["tachec"], outline=INK, width=lw(5))
    if t == "handlebar":
        for sx in (-1, 1): d.chord([P(fx + (0 if sx > 0 else -70), hy + ry * 0.26), P(fx + (70 if sx > 0 else 0), hy + ry * 0.5)], 180, 360, fill=spec["tachec"], outline=INK, width=lw(4)); d.arc([P(fx + sx * 60 - 20, hy + ry * 0.2), P(fx + sx * 60 + 20, hy + ry * 0.42)], 0 if sx > 0 else 90, 180 if sx > 0 else 270, fill=INK, width=lw(5))
    # hats
    if spec["hat"] == "cap":
        d.chord([P(hxc - rx * 1.02, hy - ry * 1.12), P(hxc + rx * 1.02, hy - ry * 0.05)], 180, 360, fill=spec["hatc"], outline=INK, width=lw(7))
        for j in range(-2, 3): d.line([P(hxc + j * rx * 0.3, hy - ry * 0.98 + abs(j) * 14), P(hxc + j * rx * 0.33, hy - ry * 0.6)], fill=(225, 215, 185), width=lw(5))
        d.rounded_rectangle([P(hxc - rx * 0.45 + look * 30, hy - ry * 0.66), P(hxc + rx * 1.1 + look * 30, hy - ry * 0.5)], radius=lw(16), fill=shade(spec["hatc"]), outline=INK, width=lw(6))
    if spec["hat"] == "beanie":
        d.chord([P(hxc - rx * 1.04, hy - ry * 1.18), P(hxc + rx * 1.04, hy + ry * 0.2)], 180, 360, fill=spec["hatc"], outline=INK, width=lw(7))
        d.rounded_rectangle([P(hxc - rx * 1.06, hy - ry * 0.5), P(hxc + rx * 1.06, hy - ry * 0.28)], radius=lw(18), fill=tuple(min(255, c + 14) for c in spec["hatc"]), outline=INK, width=lw(6))
    if spec["hat"] == "top":
        d.rounded_rectangle([P(hxc - rx * 0.78, hy - ry * 2.05), P(hxc + rx * 0.78, hy - ry * 0.74)], radius=lw(8), fill=spec["hatc"], outline=INK, width=lw(7))
        d.rectangle([P(hxc - rx * 0.78 + 6, hy - ry * 0.98), P(hxc + rx * 0.78 - 6, hy - ry * 0.84)], fill=(150, 36, 36))
        d.rounded_rectangle([P(hxc - rx * 1.18, hy - ry * 0.8), P(hxc + rx * 1.18, hy - ry * 0.66)], radius=lw(14), fill=spec["hatc"], outline=INK, width=lw(6))
    if pose.get("arm_front"): a_sh, a_el, item = pose["R"]; arm(1, a_sh, a_el, item)
    im = im.resize((Wc // ss, Hc // ss), Image.LANCZOS)
    return im, ox / ss, oy / ss
