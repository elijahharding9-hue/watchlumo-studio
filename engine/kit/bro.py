"""What If You Got $1 Every Time Someone Said Your Name? (Bro). Built from the kit.
python3 bro.py sheet | still t.. | video"""
import sys, math, random, subprocess, json
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from styles import Art, hexc, dark, kid, STYLES
from woman import mom, MOM
from man import man, MAN
from wardrobe import random_casual
from moods import mood
import pieces as P

W, H, FPS = 1080, 1920, 30
END = 42.0
H_ = hexc; OLC = H_("#1d1b33")
ME = dict(STYLES["A  Bold cartoon"])
MUM = dict(MOM)
def guy(seed, **k):
    d = random_casual("man", seed, MAN); d.update(k); return d

# ---------- helpers ----------
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def back(x, s=1.7):
    x = max(0.0, min(1.0, x)); x -= 1; return x * x * ((s + 1) * x + s) + 1

def person(c, kind, st, x, fy, sc, exp="idle", view="front", pose=None):
    fn, oy = {"kid": (kid, 850), "mom": (mom, 960), "man": (man, 960)}[kind]
    c.save(); c.translate(x, fy); c.scale(sc, sc); c.translate(-300, -oy); fn(c, st, exp, view, pose); c.restore()

def head_top(kind, x, fy, sc):      # point just above the hair
    return (x, fy - (720 if kind == "kid" else 900) * sc)

def text(c, s, x, y, size, col=(1, 1, 1), anchor="c", bold=True):
    c.select_font_face("Poppins", 0, 1 if bold else 0); c.set_font_size(size)
    e = c.text_extents(s); dx = {"c": -e[2] / 2 - e[0], "l": -e[0], "r": -e[2] - e[0]}[anchor]
    c.move_to(x + dx, y); c.set_source_rgb(*col); c.show_text(s); c.new_path(); return e

def rrect(c, x0, y0, x1, y1, r):
    c.new_sub_path(); c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.close_path()

def fmt(v): return "$" + f"{int(v):,}"

def counter(c, x, y, val, k=1.0, scale=1.0, red=False, plus=None, plus_k=0.0):
    """The motif: a glowing money counter."""
    s = scale * (0.6 + 0.4 * back(k)) if k < 1 else scale
    c.save(); c.translate(x, y); c.scale(s, s)
    t = fmt(val) if not isinstance(val, str) else val
    c.select_font_face("Poppins", 0, 1); c.set_font_size(78); e = c.text_extents(t); w = e[4] + 70
    glow = (1.0, 0.3, 0.3) if red else (0.35, 1.0, 0.45)
    for i, a in ((34, 0.10), (20, 0.16), (10, 0.22)):
        rrect(c, -w / 2 - i, -62 - i, w / 2 + i, 42 + i, 40 + i); c.set_source_rgba(*glow, a); c.fill()
    rrect(c, -w / 2, -62, w / 2, 42, 40); c.set_source_rgb(*H_("#12141f")); c.fill_preserve()
    c.set_source_rgb(*glow); c.set_line_width(6); c.stroke()
    text(c, t, 0, 12, 78, glow)
    if plus and plus_k > 0:
        a = max(0.0, 1 - plus_k); yy = -100 - 120 * plus_k
        c.select_font_face("Poppins", 0, 1); c.set_font_size(70); e = c.text_extents(plus)
        c.move_to(-e[2] / 2, yy); c.text_path(plus); c.set_source_rgba(*OLC, a); c.set_line_width(10); c.stroke_preserve()
        c.set_source_rgba(*glow, a); c.fill()
    c.restore()

def bubble(c, x, y, s, k, size=64, tail=(0, 1), col="#ffffff", tcol="#1d1b33", rot=0):
    """Speech bubble centred at x,y; tail direction (dx,dy)."""
    if k <= 0: return
    sc = back(min(1.0, k / 0.22)) if k < 0.22 else 1.0
    c.save(); c.translate(x, y); c.rotate(math.radians(rot)); c.scale(sc, sc)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(s)
    w, h = e[4] + size * 0.9, size * 1.5
    A = Art(c, 6, OLC)
    A.shape(lambda cc: (rrect(cc, -w / 2, -h / 2, w / 2, h / 2, h * 0.45)), H_(col))
    tx, ty = tail
    A.poly([(-18 + tx * 10, h / 2 - 8), (18 + tx * 10, h / 2 - 8), (tx * 70, h / 2 + 50 * ty)], H_(col), ol=True)
    c.set_source_rgb(*H_(col)); c.rectangle(-22 + tx * 10, h / 2 - 16, 44, 12); c.fill()
    text(c, s, 0, size * 0.36, size, H_(tcol))
    c.restore()

def bill(c, x, y, ang, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    A = Art(c, 4, OLC); A.shape(lambda cc: rrect(cc, -70, -34, 70, 34, 8), H_("#5fbf6a"))
    A.ell(0, 0, 22, 22, H_("#8fe39a")); text(c, "$", 0, 14, 36, OLC); c.restore()

def money_rain(c, t, n=26, seed=3, speed=520, top=-100):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(-60, W + 60); ph = rnd.uniform(0, 3000); sp = speed * rnd.uniform(0.7, 1.3)
        y = (ph + t * sp) % (H + 300) + top
        bill(c, x + 40 * math.sin(t * 2 + i), y, math.sin(t * 3 + i) * 0.8, rnd.uniform(0.8, 1.2))

def label(c, words, key, k, y=230):
    sc = 0.6 + 0.4 * back(k)
    c.save(); c.translate(W / 2, y); c.scale(sc, sc); c.translate(-W / 2, -y)
    c.select_font_face("Poppins", 0, 1); fs = 76; c.set_font_size(fs)
    parts = words.split(); widths = [c.text_extents(p + " ")[4] for p in parts]; tw = sum(widths)
    if tw > W - 120:
        fs *= (W - 120) / tw; c.set_font_size(fs); widths = [c.text_extents(p + " ")[4] for p in parts]; tw = sum(widths)
    x = W / 2 - tw / 2
    A = Art(c, 6, OLC); A.poly([(x - 30, y - fs * 0.92), (x + tw + 10, y - fs * 0.92), (x + tw + 10, y + fs * 0.4), (x - 30, y + fs * 0.4)], H_("#1f2a5a"))
    for p, w in zip(parts, widths):
        c.set_source_rgb(*(H_("#ff3b3b") if p.strip("?.!,") == key else (1, 1, 1))); c.move_to(x, y); c.show_text(p); x += w
    c.new_path(); c.restore()

def bulb(c, x, y, k):
    if k <= 0: return
    s = back(min(1, k / 0.3)); c.save(); c.translate(x, y); c.scale(s, s)
    for r, a in ((110, 0.12), (80, 0.2)):
        c.arc(0, 0, r, 0, 6.3); c.set_source_rgba(1, 0.92, 0.3, a); c.fill()
    A = Art(c, 6, OLC); A.ell(0, 0, 52, 56, H_("#ffe066")); A.poly([(-24, 46), (24, 46), (22, 84), (-22, 84)], H_("#b9c2cb"))
    c.set_source_rgb(*OLC); c.set_line_width(5)
    for a in range(-150, -20, 32):
        r0, r1 = 72, 100; c.move_to(r0 * math.cos(math.radians(a)), r0 * math.sin(math.radians(a))); c.line_to(r1 * math.cos(math.radians(a)), r1 * math.sin(math.radians(a)))
    c.stroke(); c.restore()

def shades(c, kind, x, fy, sc):
    """Sunglasses on a front-facing kid."""
    hx, hy = x + 4 * sc, fy - (850 - 278) * sc
    c.save(); c.translate(hx, hy); c.scale(sc, sc)
    A = Art(c, 5, OLC)
    for sg in (-1, 1): A.shape(lambda cc, sg=sg: rrect(cc, sg * 33 - 30, -20, sg * 33 + 30, 24, 12), H_("#15161c"))
    A.limb([(-6, -6), (6, -6)], 6, H_("#15161c"))
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(4); c.move_to(-50, -8); c.line_to(-40, -14); c.stroke()
    c.restore()

# ---------- sets ----------
WS = 2.0                      # piece scale for most sets
CH = 0.368 * WS               # character scale that matches it (adult = 85% of a door)

def zoomto(c, z, fx, fy):
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-fx, -fy)

def bedroom(c, cal=None, poster=True):
    P.wall(c, 0, 0, W, 1500, "stripes", "#bfe3ff", "#aed8f8"); P.floor(c, 0, 1500, W, H, "wood")
    P.window(c, 860, 620, 1.5, "day", "#ffb020")
    if poster: c.save(); A = Art(c, 6, OLC); A.poly([(120, 420), (420, 420), (420, 820), (120, 820)], H_("#ff6fb0"))
    if poster: text(c, "GAME", 270, 600, 70, (1, 1, 1)); text(c, "ON", 270, 690, 70, H_("#ffd23f")); c.restore()
    if cal:
        A = Art(c, 6, OLC); A.poly([(390, 360), (700, 360), (700, 700), (390, 700)], H_("#ffffff")); A.poly([(390, 360), (700, 360), (700, 450), (390, 450)], H_("#e23b3b"))
        text(c, "DECEMBER", 545, 425, 44, (1, 1, 1)); text(c, cal, 545, 620, 92, OLC)
    P.bed(c, 170, 1560, 1.6)
    P.plant(c, 1010, 1580, 1.4)

def hallway(c, night=False, door_state="closed"):
    P.wall(c, 0, 0, W, 1480, "paint", "#f3e3c8"); P.floor(c, 0, 1480, W, H, "tiles" if False else "wood", "#b98a5a")
    P.door(c, 540, 1500, 2.15, "#2e6fe0", door_state, inside="#14162a" if night else "#9fd6ff")
    P.picture(c, 150, 700, 1.2, "family"); P.light_switch(c, 860, 980, 1.3)
    A = Art(c, 6, OLC); A.poly([(380, 1490), (700, 1490), (720, 1560), (360, 1560)], H_("#8a5a2b"))   # door mat

def street(c, night=False):
    sky = H_("#16223f") if night else H_("#8fd3ff"); c.set_source_rgb(*sky); c.paint()
    P.house(c, 170, 1300, 1.6, "#e2734a", night=night); P.house(c, 900, 1300, 1.5, "#7b5cff", night=night)
    P.tree(c, 560, 1300, 1.6, "round")
    P.road(c, 0, W, 1300, 1.6)
    P.street_light(c, 980, 1520, 1.6, on=night)

# ---------- shots ----------
def money_at(t):
    keys = [(3.3, 0), (5.2, 0), (5.25, 1), (13.4, 1), (15.9, 340), (17.0, 2870), (19.3, 41200), (21.65, 64800), (22.84, 1000000),
            (23.6, 1180000), (24.64, 1000000000), (42.0, 1006400000)]
    if t < 3.3: return 1000000000 + int(t * 7000003) % 9000000
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t0 <= t < t1:
            k = (t - t0) / (t1 - t0)
            if v0 <= 0: return v1 if k > 0.999 else 0
            return v0 * (v1 / v0) ** k
    return keys[-1][1]

def S_hook(c, t, k):
    bedroom(c)
    money_rain(c, t, 30)
    x, fy, sc = 540, 1830, 1.15
    person(c, "kid", ME, x, fy, sc, "happy", "front", dict(L=(150, 165, False), R=(150, 165, False)))
    for i, (bx, by, s, rot) in enumerate([(200, 1000, "BRO!", -8), (880, 920, "BRO", 6), (170, 1420, "BROOO", -5), (900, 1380, "BRO?!", 7), (540, 1720, "YO BRO", 0)]):
        bubble(c, bx, by, s, (t - 0.25 * i) / 0.8 if t > 0.25 * i else 0, 60, (0.4 if bx < 540 else -0.4, 1), rot=rot)
    hx, hy = head_top("kid", x, fy, sc)
    return dict(counter=(540, 420, money_at(t), 1.3), label=(0.0, "$1 PER NAME", "$1"))

def S_mom(c, t, k):
    zoomto(c, 1.4, 630, 1200)
    P.wall(c, 0, 0, W, 1520, "stripes", "#f3e3c8", "#ead6b4"); P.floor(c, 0, 1520, W, H, "wood")
    P.stairs(c, 600, 1540, 2.0, steps=8, up="right")
    P.picture(c, 230, 640, 1.1, "landscape")
    kx, kfy, ksc = 880, 1010, 0.5    # kid at the top of the stairs, on the landing
    A = Art(c, 6, OLC); A.poly([(780, kfy - 6), (1400, kfy - 6), (1400, kfy + 40), (780, kfy + 40)], H_("#b07a45"))
    A.poly([(780, kfy + 40), (1400, kfy + 40), (1400, kfy + 70), (780, kfy + 70)], H_("#8a5a2b"))
    person(c, "kid", ME, kx, kfy, ksc, "idle", "front")
    person(c, "mom", MUM, 340, 1800, 0.9, "happy", "front", dict(R=(120, 165, False)))
    bubble(c, 560, 860, "JAKE! DINNER!", (t - 3.55) / 0.8, 58, (-0.9, 1))
    hx, hy = head_top("kid", kx, kfy, ksc)
    plus_k = (t - 5.2) / 0.8 if t >= 5.2 else 0
    return dict(counter=(hx - 210, hy + 60, money_at(t), 0.62), plus=("+$1", plus_k))

def S_thatsit(c, t, k):
    bedroom(c)
    x, fy, sc = 540, 2420, 2.1
    person(c, "kid", ME, x, fy, sc, "unsure", "front", dict(L=(30, 128, False), R=(30, 128, False)))
    st = dict(ME, look=(0, -12))
    return dict(counter=(540, 330, money_at(t), 1.3))

def S_smart(c, t, k):
    if t > 8.75: zoomto(c, 2.4, 520, 1120)
    bedroom(c)
    x, fy, sc = 520, 1700, 1.05
    person(c, "kid", ME, x, fy, sc, "smug", "front", dict(L=(40, -70, True), R=(40, -70, True)))
    P.desk(c, 540, 1800, 1.9, laptop=True)
    bulb(c, 760, 700, (t - 7.84) / 0.6 if t > 7.84 else 0)
    hx, hy = head_top("kid", x, fy, sc)
    return dict(counter=(540, 330, money_at(t), 1.0) if t <= 8.75 else None, hud=(540, 330, money_at(t), 1.0) if t > 8.75 else None)

def hands_paper(c, t, kind="form"):
    """POV: your hands holding a sheet of paper."""
    c.set_source_rgb(*H_("#bfe3ff")); c.paint()
    P.floor(c, 0, 1500, W, H, "wood")
    A = Art(c, 6, OLC)
    c.save(); c.translate(540, 1050); c.rotate(math.radians(-2 + 1.5 * math.sin(t * 1.3)))
    A.poly([(-400, -620), (400, -620), (400, 640), (-400, 640)], H_("#fbf7ee"))
    if kind == "form":
        text(c, "NAME CHANGE", 0, -480, 82, OLC); text(c, "OFFICIAL FORM", 0, -400, 42, H_("#7a7f8c"))
        for yy in (-250, -20, 210):
            c.set_source_rgb(*H_("#c9c3b8")); c.set_line_width(4); c.move_to(-320, yy + 40); c.line_to(320, yy + 40); c.stroke()
        text(c, "OLD NAME", -320, -290, 40, H_("#7a7f8c"), "l"); text(c, "JAKE", -300, -205, 96, H_("#2b4aa8"), "l")
        if t > 11.3:
            c.set_source_rgb(*H_("#e23b3b")); c.set_line_width(12); c.move_to(-320, -230); c.line_to(-300 + 270 * min(1, (t - 11.3) / 0.35), -230); c.stroke()
        text(c, "NEW NAME", -320, -60, 40, H_("#7a7f8c"), "l")
        n = int(max(0, min(3, (t - 12.35) / 0.17))) if t > 12.35 else 0
        if n: text(c, "BRO"[:n], -300, 30 + 0, 130, H_("#2b4aa8"), "l")
        text(c, "SIGNED", -320, 170, 40, H_("#7a7f8c"), "l"); text(c, "Jake", -300, 240, 70, H_("#2b4aa8"), "l", bold=False)
        if t > 12.95:
            ks = back(min(1, (t - 12.95) / 0.2), 2.5) * 1.0; c.save(); c.translate(170, 430); c.rotate(math.radians(-12)); c.scale(2.2 - 1.2 * ks, 2.2 - 1.2 * ks)
            c.set_source_rgb(*H_("#e23b3b")); c.set_line_width(10); rrect(c, -230, -80, 230, 80, 18); c.stroke(); text(c, "APPROVED", 0, 26, 76, H_("#e23b3b")); c.restore()
    else:
        text(c, "OFFICIAL NOTICE", 0, -480, 74, H_("#e23b3b"))
        c.set_source_rgb(*H_("#e23b3b")); c.set_line_width(5); c.move_to(-320, -440); c.line_to(320, -440); c.stroke()
        lines = [("Dear Bro,", 0), ("The money does not", 30.4), ("come from nowhere.", 31.0), ("Every dollar is taken", 32.4), ("from whoever said it.", 33.4)]
        for i, (ln, tt) in enumerate(lines):
            if t >= tt: text(c, ln, -320, -320 + i * 100, 62 if i else 56, OLC, "l")
    c.restore()
    # hands + sleeves at the edges
    for sg in (-1, 1):
        hx = 540 + sg * 430
        A.limb([(540 + sg * 600, 2100), (hx + sg * 10, 1650)], 120, H_("#ff8a1e")); A.ell(hx, 1600, 62, 80, ME["skin"])

def S_form(c, t, k):
    hands_paper(c, t, "form"); return dict()

def globe(c, t, cx=540, cy=1080, r=400):
    c.set_source_rgb(*H_("#0d1330")); c.paint()
    rnd = random.Random(1)
    for i in range(120):
        c.arc(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 4), 0, 6.3); c.set_source_rgba(1, 1, 1, rnd.uniform(0.4, 0.9)); c.fill()
    for rr, a in ((r + 60, 0.08), (r + 30, 0.14)):
        c.arc(cx, cy, rr, 0, 6.3); c.set_source_rgba(0.4, 0.7, 1, a); c.fill()
    A = Art(c, 8, OLC); A.ell(cx, cy, r, r, H_("#2f7de1"))
    c.save(); c.arc(cx, cy, r - 3, 0, 6.3); c.clip()
    off = (t * 120) % (2 * r * 1.6)
    for (lx, ly, w, h) in [(-260, -160, 220, 150), (40, -230, 260, 130), (-120, 60, 170, 230), (200, 80, 190, 170), (-420, 160, 160, 120), (360, -120, 140, 110)]:
        for rep in (-1, 0, 1):
            x = cx + ((lx + off + rep * 2 * r * 1.6) % (2 * r * 1.6)) - r * 1.3
            A.ell(x, cy + ly, w, h * 0.7, H_("#4cc36a"))
    c.restore()
    c.set_source_rgba(1, 1, 1, 0.18); c.arc(cx - r * 0.35, cy - r * 0.4, r * 0.35, 0, 6.3); c.fill()

def S_globe(c, t, k):
    globe(c, t)
    rnd = random.Random(9)
    for i in range(11):
        ang = rnd.uniform(0, 6.28); rr = rnd.uniform(160, 470); tt = 13.6 + i * 0.18
        x, y = 540 + rr * math.cos(ang), 1080 + rr * math.sin(ang) * 1.05
        bubble(c, x, y, rnd.choice(["BRO", "BRO!", "BROOO"]), (t - tt) / 0.6 if t > tt else 0, rnd.choice([66, 76]), (rnd.choice([-0.4, 0.4]), 1))
    return dict(hud=(540, 420, money_at(t), 1.0))

def gym(c, t):
    P.wall(c, 0, 0, W, 1480, "paint", "#3a3f4f"); P.floor(c, 0, 1480, W, H, "wood", "#2a2d36")
    A = Art(c, 6, OLC)
    A.poly([(0, 420), (W, 420), (W, 560), (0, 560)], H_("#e23b3b")); text(c, "IRON GYM", 540, 520, 96, (1, 1, 1))
    for x in (120, 960):       # dumbbell racks
        A.poly([(x - 110, 1180), (x + 110, 1180), (x + 110, 1500), (x - 110, 1500)], H_("#5a5f6a"))
        for j, y in enumerate((1230, 1330, 1430)):
            A.limb([(x - 70, y), (x + 70, y)], 16, H_("#b9c2cb")); A.ell(x - 70, y, 26, 34, H_("#1d1b33")); A.ell(x + 70, y, 26, 34, H_("#1d1b33"))
    A.poly([(330, 1560), (760, 1560), (760, 1600), (330, 1600)], H_("#1d1b33"))  # bench

def S_gym(c, t, k):
    gym(c, t)
    person(c, "man", guy(11, moutfit="tee", top=H_("#ff3b3b")), 330, 1850, 0.92, "happy", "front", dict(L=(70, 150, False), R=(70, 150, False)))
    person(c, "man", guy(23, moutfit="tee", top=H_("#2bb5a5")), 760, 1860, 0.92, "happy", "front", dict(R=(120, 165, False)))
    bubble(c, 300, 760, "BRO!", (t - 15.85) / 0.5, 70, (0.3, 1)); bubble(c, 800, 700, "BROOO", (t - 16.15) / 0.5, 70, (-0.3, 1))
    return dict(hud=(540, 250, money_at(t), 0.8))

def S_chat(c, t, k):
    c.set_source_rgb(*H_("#bfe3ff")); c.paint()
    A = Art(c, 8, OLC)
    c.save(); c.translate(540, 1060); c.rotate(math.radians(3))
    A.shape(lambda cc: rrect(cc, -330, -640, 330, 640, 70), H_("#15161c"))
    c.set_source_rgb(*H_("#f4f5fa")); rrect(c, -300, -560, 300, 600, 40); c.fill()
    A.poly([(-300, -560), (300, -560), (300, -450), (-300, -450)], H_("#2b7bd6"), ol=False); text(c, "THE BOYS (9)", 0, -488, 44, (1, 1, 1))
    msgs = [("bro", -1), ("BRO", 1), ("bro what", -1), ("broooo", 1), ("bro 💀", -1) if False else ("bro fr", -1), ("BRO!!", 1), ("bro??", -1)]
    for i, (m, side) in enumerate(msgs):
        tt = 16.84 + i * 0.13
        if t < tt: continue
        y = -370 + i * 135; x = side * 120
        col = "#2bb5a5" if side > 0 else "#ffffff"; tc = "#ffffff" if side > 0 else "#1d1b33"
        c.save(); c.translate(x, y); sc = back(min(1, (t - tt) / 0.18)); c.scale(sc, sc)
        c.select_font_face("Poppins", 0, 1); c.set_font_size(54); e = c.text_extents(m); w = e[4] + 60
        A2 = Art(c, 4, OLC); A2.shape(lambda cc: rrect(cc, -w / 2, -45, w / 2, 45, 30), H_(col)); text(c, m, 0, 18, 54, H_(tc)); c.restore()
    c.restore()
    for sg in (-1, 1):
        A.limb([(540 + sg * 560, 2100), (540 + sg * 360, 1500)], 120, H_("#ff8a1e")); A.ell(540 + sg * 330, 1440, 66, 86, ME["skin"])
    return dict(hud=(540, 300, money_at(t), 0.8))

def S_stadium(c, t, k):
    c.set_source_rgb(*H_("#1a2a55")); c.paint()
    for x in (150, 930):       # floodlights
        c.set_source_rgba(1, 1, 0.85, 0.25); c.move_to(x - 60, 100); c.line_to(x + 60, 100); c.line_to(x + 400 * (1 if x < 500 else -1), 1100); c.line_to(x - 200 * (1 if x < 500 else -1), 1100); c.fill()
        A = Art(c, 5, OLC); A.poly([(x - 70, 60), (x + 70, 60), (x + 70, 130), (x - 70, 130)], H_("#fffbe0"))
    rnd = random.Random(4)
    cols = ["#e23b3b", "#2b7bd6", "#ffd23f", "#2bb5a5", "#ff6fb0", "#ffffff", "#7b5cff", "#ff8a1e"]
    skins = ["#f6d6bd", "#e7b48a", "#c98d62", "#8d5a3b", "#5e3a26"]
    A = Art(c, 4, OLC)
    for row in range(9):
        y = 520 + row * 120; rh = 1 + row * 0.06
        A.poly([(0, y + 40), (W, y + 40), (W, y + 120), (0, y + 120)], H_("#2a3142"), ol=False)
        for i in range(12):
            x = (i + 0.5 * (row % 2)) * 96 - 20; bob = 14 * abs(math.sin(t * 9 + i * 1.7 + row))
            A.ell(x, y + 80 - bob, 40 * rh, 44 * rh, H_(rnd.choice(cols)))
            A.ell(x, y + 18 - bob, 28 * rh, 30 * rh, H_(rnd.choice(skins)))
            if (i + row) % 3 == 0: A.limb([(x + 30, y + 60 - bob), (x + 46, y - 20 - bob)], 14, H_(rnd.choice(skins)))
    A.poly([(0, 1640), (W, 1640), (W, H), (0, H)], H_("#3fa35a"))
    c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.arc(540, 1900, 180, math.pi, 2 * math.pi); c.stroke()
    for i, (bx, by, rot) in enumerate([(260, 640, -8), (800, 760, 7), (480, 1060, -4), (220, 1300, 6), (860, 1250, -6)]):
        bubble(c, bx, by, "BROOOO!", (t - 17.9 - i * 0.16) / 0.5, 66, (0, 1), rot=rot)
    return dict(hud=(540, 300, money_at(t), 0.85))

def S_tenk(c, t, k):
    bedroom(c, poster=False)
    money_rain(c, t, 44, seed=7, speed=900)
    x, fy, sc = 540, 2250, 1.85
    person(c, "kid", ME, x, fy, sc, "shocked" if t < 20.4 else "happy", "front", dict(L=(130, 175, False), R=(130, 175, False)))
    return dict(counter=(540, 470, money_at(t), 1.3), label=(19.4, "$10,000 A SECOND", "$10,000"))

def S_lunch(c, t, k):
    zoomto(c, 1.4, 560, 1230)
    P.wall(c, 0, 0, W, 1480, "tiles" if False else "paint", "#d8f3e6"); P.floor(c, 0, 1480, W, H, "wood", "#c9a77c")
    P.kitchen_unit(c, 300, 1490, 1.7, width=560); P.fridge(c, 900, 1500, 1.8)
    P.wall_clock(c, 560, 420, 1.6, 12, 0)
    x, fy, sc = 520, 1880, 1.0
    person(c, "kid", ME, x, fy, sc, "happy", "front", dict(R=(100, 150, False)))
    A = Art(c, 6, OLC)   # sandwich in his raised hand
    hx, hy = x + 195 * sc, fy - 700 * sc
    A.poly([(hx - 60, hy), (hx + 60, hy - 20), (hx + 60, hy + 30), (hx - 60, hy + 40)], H_("#f2d29b")); A.limb([(hx - 58, hy + 18), (hx + 58, hy + 4)], 10, H_("#5fbf6a"))
    plus_k = (t - 22.84) / 0.8 if t >= 22.84 else 0
    return dict(counter=(520, 820, money_at(t), 1.0), label=(22.84, "MILLIONAIRE", "MILLIONAIRE"))

def S_friday(c, t, k):
    bedroom(c, cal="FRIDAY", poster=False)
    rnd = random.Random(2)
    for i in range(60):   # pile of cash
        bill(c, rnd.uniform(80, 1000), 1640 + rnd.uniform(-60, 200), rnd.uniform(-0.5, 0.5), 1.1)
    x, fy, sc = 560, 1900, 1.08
    person(c, "kid", ME, x, fy, sc, "happy", "front", dict(L=(42, -55, False), R=(42, -55, False)))
    shades(c, "kid", x, fy, sc)
    plus_k = (t - 24.64) / 0.8 if t >= 24.64 else 0
    return dict(counter=(560, 830, money_at(t), 0.95), label=(24.64, "BILLIONAIRE", "BILLIONAIRE"))

def S_house(c, t, k):
    c.set_source_rgb(*H_("#8fd3ff")); c.paint()
    for (x, y, r) in ((180, 300, 70), (260, 280, 90), (820, 380, 80), (900, 360, 60)):
        c.arc(x, y, r, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
    P.house(c, 540, 1380, 1.55, "#f4ead8", roof="#2a3142", door_col="#e23b3b", storeys=3, width=560)
    P.bush(c, 120, 1400, 1.6); P.bush(c, 960, 1400, 1.6)
    A = Art(c, 6, OLC); A.poly([(0, 1380), (W, 1380), (W, H), (0, H)], H_("#5fbf6a"), ol=False); A.poly([(430, 1380), (650, 1380), (760, H), (320, H)], H_("#d9c8a5"))
    # big red bow on the front
    pass
    person(c, "mom", MUM, 330, 1860, 0.85, "shocked", "front", dict(L=(130, 175, False), R=(130, 175, False)))
    person(c, "kid", ME, 760, 1880, 0.78, "happy", "front", dict(R=(120, 165, False)))
    return dict(counter=(540, 300, money_at(t), 0.8))

def jet(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    A = Art(c, 6, OLC)
    A.poly([(-60, -10), (40, -10), (-40, -130), (-90, -130)], H_("#d9dde3"))            # far wing
    A.shape(lambda cc: (cc.move_to(-300, -30), cc.curve_to(-120, -70, 200, -60, 290, -10), cc.curve_to(300, 20, 260, 40, 200, 40), cc.line_to(-300, 30), cc.close_path()), H_("#ffffff"))
    A.poly([(-300, -30), (-250, -30), (-200, -150), (-260, -150)], H_("#e23b3b"))        # tail fin
    text(c, "BRO", -235, -80, 40, (1, 1, 1))
    for i in range(6): A.ell(-150 + i * 60, -16, 12, 14, H_("#2b7bd6"))
    A.poly([(-40, 10), (60, 10), (-30, 140), (-90, 140)], H_("#c8ccd3"))                 # near wing
    c.restore()

def S_jet(c, t, k):
    c.set_source_rgb(*H_("#7fc8ff")); c.paint()
    for (x, y, r) in ((150, 600, 90), (250, 570, 120), (800, 1400, 110), (920, 1380, 80), (500, 1700, 100), (620, 1690, 130)):
        cx = (x + 300 * k) % (W + 200) - 100; c.arc(cx, y, r, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
    jx = -250 + 1550 * k; jet(c, jx, 1020 - 120 * k, 1.5)
    c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(14)
    for d in (-30, 10): c.move_to(jx - 1000, 1060 - 120 * k + 120 + d); c.line_to(jx - 430, 1020 - 120 * k + d); c.stroke()
    return dict(hud=(540, 380, money_at(t), 0.85))

def S_letter(c, t, k):
    zoomto(c, 1.25, 660, 1150)
    hallway(c)
    A = Art(c, 6, OLC)
    # letterbox in the door + falling letter
    A.poly([(470, 1000), (610, 1000), (610, 1030), (470, 1030)], H_("#f2c94c"))
    ft = (t - 29.0) / 0.55
    if ft > 0:
        y = 1015 + 520 * min(1, ft) ** 2; ang = 0.3 * math.sin(min(1, ft) * 6)
        c.save(); c.translate(540, y); c.rotate(ang); A.poly([(-90, -55), (90, -55), (90, 55), (-90, 55)], H_("#ffffff"))
        A.poly([(-90, -55), (0, 5), (90, -55)], H_("#ffffff")); A.ell(0, 5, 14, 14, H_("#e23b3b")); c.restore()
    person(c, "kid", ME, 880, 1900, 0.85, "unsure" if t < 29.6 else "scared", "3q")
    return dict(counter=(560, 640, money_at(t), 0.7), mood="sunset")

def S_notice(c, t, k):
    hands_paper(c, t, "notice"); return dict(mood="sunset")

def S_taken(c, t, k):
    street(c)
    g1 = guy(31, moutfit="jacket", top=H_("#8a5a2b"))
    person(c, "man", g1, 320, 1880, 0.9, "happy" if t < 33.2 else "angry", "front", dict(R=(100, -137, False, "phone_ear")))
    person(c, "man", guy(44), 800, 1870, 0.85, "idle" if t < 33.9 else "shocked", "front")
    bubble(c, 330, 880, "...yeah BRO", (t - 32.4) / 0.5, 56, (0.2, 1))
    # his dollar flies out of his pocket to the right (towards you)
    ft = (t - 32.9) / 1.1
    if 0 < ft < 1.2: bill(c, 360 + 900 * ft, 1560 - 120 * math.sin(min(1, ft) * 3.1), ft * 8, 1.4)
    hx, hy = head_top("man", 320, 1880, 0.9)
    return dict(counter=(hx, hy - 80, "-$1", 0.7, True) if t > 32.9 else None)

def S_news(c, t, k):
    P.wall(c, 0, 0, W, H, "paint", "#2a2438")
    A = Art(c, 10, OLC)
    A.shape(lambda cc: rrect(cc, 100, 420, 980, 1180, 24), H_("#111118"))
    c.save(); rrect(c, 130, 450, 950, 1150, 12); c.clip()
    c.set_source_rgb(*H_("#1d2f6f")); c.paint()
    A2 = Art(c, 5, OLC)
    A2.poly([(70, 930), (1010, 930), (1010, 1030), (70, 1030)], H_("#e23b3b")); text(c, "BREAKING NEWS", 560, 1000, 54, (1, 1, 1))
    A2.poly([(70, 1030), (1010, 1030), (1010, 1150), (70, 1150)], H_("#ffffff"))
    tick = "8 BILLION PEOPLE ASK: WHO IS BRO?   8 BILLION PEOPLE ASK: WHO IS BRO?"
    text(c, tick, 1010 - (t - 34.75) * 420, 1110, 54, OLC, "l")
    person(c, "mom", random_casual("woman", 5, MOM), 300, 930, 0.42, "idle", "front")
    A2.poly([(480, 500), (920, 500), (920, 880), (480, 880)], H_("#0d1330"))
    text(c, "WHO IS", 700, 640, 80, (1, 1, 1)); text(c, "BRO?", 700, 790, 130, H_("#ff3b3b"))
    c.restore()
    # you on the sofa, back view, in front of the TV
    P.sofa(c, 540, 1960, 2.0, "#e85d8a")
    person(c, "kid", ME, 540, 2150, 1.0, "scared", "back")
    return dict(mood="cosy")

def S_mob(c, t, k):
    street(c, night=True)
    rnd = random.Random(8)
    rows = [(1520, 0.62, 9), (1700, 0.78, 7), (1900, 0.95, 5)]
    for ri, (fy, sc, n) in enumerate(rows):
        for i in range(n):
            x = (i + 0.5) * W / n + rnd.uniform(-30, 30) + 20 * math.sin(t * 2 + i)
            st = guy(100 + ri * 10 + i)
            person(c, "man", st, x, fy + 6 * math.sin(t * 6 + i), sc, "angry", "front",
                   dict(R=(150, 165, False)) if (i + ri) % 2 else None)
            if (i + ri) % 2:   # signs and phone lights
                hx, hy = x + 150 * sc, fy - 1010 * sc
                A = Art(c, 5, OLC); A.limb([(hx, hy + 60 * sc), (hx, hy - 120 * sc)], 10, H_("#8a5a2b"))
                A.poly([(hx - 130 * sc, hy - 260 * sc), (hx + 130 * sc, hy - 260 * sc), (hx + 130 * sc, hy - 110 * sc), (hx - 130 * sc, hy - 110 * sc)], H_("#ffffff"))
                text(c, "WHO IS", hx, hy - 200 * sc, 40 * sc, OLC); text(c, "BRO?", hx, hy - 130 * sc, 56 * sc, H_("#e23b3b"))
    return dict(mood="night", lights=[(980, 1520 - 1.6 * 400, 220)], label=(36.6, "8 BILLION ANGRY PEOPLE", "ANGRY"))

def S_bell(c, t, k):
    hallway(c, night=True)
    c.set_source_rgba(1, 0.95, 0.7, 0.55); c.rectangle(340, 1490, 400, 18); c.fill()     # light under the door
    def post(c2):
        rr = (t - 38.72)
        for i in range(2):
            kk = (rr - i * 0.35)
            if 0 < kk < 0.9:
                c2.save(); c2.translate(540 + (i * 2 - 1) * 250, 560 - i * 40); c2.rotate(math.radians(-8 + 16 * i)); s = back(min(1, kk / 0.2))
                c2.scale(s, s); c2.select_font_face("Poppins", 0, 1); c2.set_font_size(130); w_ = "DING" if i == 0 else "DONG"; e = c2.text_extents(w_)
                c2.move_to(-e[2] / 2, 40); c2.text_path(w_); c2.set_source_rgb(*OLC); c2.set_line_width(14); c2.stroke_preserve(); c2.set_source_rgb(*H_("#ffd23f")); c2.fill(); c2.restore()
    person(c, "kid", ME, 800, 1860, 0.85, "scared", "front", dict(L=(60, 140, True), R=(60, 140, True)))
    return dict(mood="night", lights=[(540, 1490, 260), (800, 1300, 300)], post=post)

def S_door(c, t, k):
    # outside, at night, through the open door: him + the crowd behind
    c.set_source_rgb(*H_("#16223f")); c.paint()
    rnd = random.Random(12)
    for i in range(10):
        x = 60 + i * 110 + rnd.uniform(-20, 20)
        person(c, "man", guy(200 + i), x, 1350, 0.5, "angry", "front")
    for i in range(6):
        x = 100 + i * 180 + rnd.uniform(-30, 30)
        person(c, "man", guy(300 + i), x, 1500, 0.66, "angry", "front")
    big = guy(77, moutfit="hoodie", top=H_("#22232b"), hstyle="buzz", beard="full")
    person(c, "man", big, 540, 2350, 1.85, "angry", "front", dict(L=(20, -60, True), R=(20, -60, True)))
    # door frame around the shot (you are inside looking out)
    A = Art(c, 8, OLC)
    A.poly([(0, 0), (130, 0), (130, H), (0, H)], H_("#f3e3c8")); A.poly([(950, 0), (W, 0), (W, H), (950, H)], H_("#f3e3c8"))
    A.poly([(130, 0), (170, 0), (170, H), (130, H)], H_("#ffffff")); A.poly([(910, 0), (950, 0), (950, H), (910, H)], H_("#ffffff"))
    A.poly([(950, 0), (1060, 40), (1060, H), (950, H)], H_("#2e6fe0"))
    bubble(c, 540, 470, "YO... BRO?", (t - 40.0) / 0.6, 90, (0, 1))
    return dict(mood="night", lights=[(540, 300, 380), (540, 1150, 520)])

#   t0,    t1,   scene,     move
SHOTS = [
    (0.00, 3.30, S_hook, "push"), (3.30, 6.05, S_mom, "tilt_up"), (6.05, 7.15, S_thatsit, "crash"),
    (7.15, 10.38, S_smart, "pan_r"), (10.38, 13.42, S_form, "push"), (13.42, 15.75, S_globe, "pull"),
    (15.75, 16.82, S_gym, "crash"), (16.82, 17.82, S_chat, "tilt_down"), (17.82, 19.28, S_stadium, "dutch"),
    (19.28, 21.62, S_tenk, "push"), (21.62, 23.50, S_lunch, "pan_r"), (23.50, 25.55, S_friday, "pull"),
    (25.55, 27.08, S_house, "tilt_up"), (27.08, 28.50, S_jet, "pan_r"), (28.50, 30.20, S_letter, "push"),
    (30.20, 32.30, S_notice, "slow"), (32.30, 34.78, S_taken, "pan_l"), (34.78, 36.50, S_news, "push"),
    (36.50, 38.45, S_mob, "pull"), (38.45, 39.85, S_bell, "crash"), (39.85, END, S_door, "slow"),
]
MOVES = {"push": (1.0, 1.10, 0, 0, 0, 0, 0, 0), "pull": (1.12, 1.0, 0, 0, 0, 0, 0, 0),
         "pan_r": (1.08, 1.08, 40, -40, 0, 0, 0, 0), "pan_l": (1.08, 1.08, -40, 40, 0, 0, 0, 0),
         "tilt_up": (1.08, 1.08, 0, 0, -50, 50, 0, 0), "tilt_down": (1.08, 1.08, 0, 0, 50, -50, 0, 0),
         "dutch": (1.06, 1.12, 0, 0, 0, 0, -2, 3), "crash": (1.0, 1.22, 0, 0, 0, 0, 0, 0), "slow": (1.0, 1.06, 0, 0, 0, 0, 0, 0)}

def frame_at(t):
    for (t0, t1, fn, move) in SHOTS:
        if t0 <= t < t1: break
    k = (t - t0) / (t1 - t0)
    s0, s1, x0, x1, y0, y1, r0, r1 = MOVES[move]; e = k ** 2.5 if move == "crash" else ease(k)
    s, dx, dy, rot = s0 + (s1 - s0) * e, x0 + (x1 - x0) * e, y0 + (y1 - y0) * e, r0 + (r1 - r0) * e
    if fn in (S_form,) and 12.95 <= t < 13.3: dx += 14 * math.sin(t * 90) * (13.3 - t) / 0.35        # stamp thud
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.set_source_rgb(0, 0, 0); c.paint()
    c.save(); c.translate(W / 2 + dx, H / 2 + dy); c.rotate(math.radians(rot)); c.scale(s, s); c.translate(-W / 2, -H / 2)
    ex = fn(c, t, k) or {}
    # counters attached to the scene (move with the camera)
    if ex.get("counter"):
        cx, cy, v, sc, *red = ex["counter"]; pl = ex.get("plus")
        counter(c, cx, cy, v, 1.0, sc, bool(red and red[0]), pl[0] if pl else None, pl[1] if pl else 0)
    c.restore()
    surf.flush()
    img = np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data()).copy()
    if ex.get("mood"):
        img = mood(img, ex["mood"], ex.get("lights", ()))
        if img.shape[2] == 3: img = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
        img = np.ascontiguousarray(img)
    # screen-space HUD + labels
    s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4); c2 = cairo.Context(s2)
    if ex.get("hud"):
        x, y, v, sc = ex["hud"]; counter(c2, x, y, v, 1.0, sc)
    if ex.get("post"): ex["post"](c2)
    if ex.get("label") and t >= ex["label"][0]:
        lt, w_, kw = ex["label"]; label(c2, w_, kw, (t - lt) / 0.25 if lt > 0 else 1.0)
    s2.flush()
    return img

# ---------- sound ----------
SR = 48000
def env(n, a=0.005, r=0.2):
    tt = np.arange(n) / SR; return np.minimum(1, tt / a) * np.exp(-tt / r)
def whoosh(d=0.4):
    n = int(d * SR); x = np.random.randn(n); k = np.sin(np.pi * np.arange(n) / n)
    y = cv2.GaussianBlur(x.reshape(1, -1).astype(np.float32), (0, 0), 6).ravel() * 4
    return y * k
def pop():
    n = int(0.12 * SR); tt = np.arange(n) / SR; f = 900 * np.exp(-tt * 30) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.03)
def ding(f=1320, d=0.9):
    n = int(d * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * f * 2.01 * tt)) * env(n, 0.003, 0.3) * 0.7
def cash():      # "ka-ching": two bright dings + a rattle
    a = ding(2093, 0.6) * 0.8; b = ding(2637, 0.9) * 0.8; out = np.zeros(int(1.0 * SR))
    out[:len(a)] += a; out[int(0.09 * SR):int(0.09 * SR) + len(b)] += b
    r = np.random.randn(int(0.25 * SR)) * env(int(0.25 * SR), 0.002, 0.06) * 0.4; out[:len(r)] += r
    return out
def thud():
    n = int(0.6 * SR); tt = np.arange(n) / SR; f = 70 * np.exp(-tt * 4) + 35
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.25 * np.random.randn(n) * np.exp(-tt * 30)) * env(n, 0.002, 0.16) * 1.3
def doorbell():
    out = np.zeros(int(1.4 * SR)); a = ding(784, 0.9); b = ding(622, 1.0)
    out[:len(a)] += a; out[int(0.38 * SR):int(0.38 * SR) + len(b)] += b; return out
def ticks(d, rate):
    out = np.zeros(int(d * SR)); p = pop() * 0.5
    for i in range(int(d * rate)):
        j = int(i / rate * SR); out[j:j + len(p)] += p[:len(out) - j]
    return out
def place(buf, t, s, g):
    i = int(t * SR); j = min(len(buf), i + len(s)); buf[i:j] += s[:j - i] * g

def make_fx():
    np.random.seed(5); fx = np.zeros(int((END + 1) * SR))
    for (t0, *_r) in SHOTS[1:]: place(fx, t0 - 0.15, whoosh(), 0.10)
    place(fx, 0.0, ticks(3.2, 14), 0.25); place(fx, 0.05, cash(), 0.5)
    for i in range(5): place(fx, 0.25 * i, pop(), 0.3)
    place(fx, 3.6, pop(), 0.3); place(fx, 5.2, ding(1568), 0.5)
    place(fx, 7.84, ding(1760, 0.6), 0.35); place(fx, 8.6, whoosh(), 0.10)
    place(fx, 11.3, whoosh(0.3), 0.10); place(fx, 12.95, thud(), 0.8)
    place(fx, 13.6, ticks(2.1, 10), 0.3)
    for i in range(7): place(fx, 16.84 + i * 0.13, pop(), 0.28)
    place(fx, 15.85, pop(), 0.3); place(fx, 16.15, pop(), 0.3)
    place(fx, 19.3, ticks(2.3, 24), 0.25)
    place(fx, 22.84, cash(), 0.55); place(fx, 24.64, cash(), 0.6)
    place(fx, 27.1, whoosh(1.3), 0.18)
    place(fx, 29.5, thud() * 0.5, 0.4)
    place(fx, 32.9, ding(330, 0.6), 0.4)
    place(fx, 38.72, doorbell(), 0.6)
    return fx[:int(END * SR)]

def write_wav(path, x):
    import wave; x = np.clip(x, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "sheet"
    if mode == "sheet":
        ts = sys.argv[2:] and list(map(float, sys.argv[2:])) or [x for (t0, t1, *_r) in SHOTS for x in (t0 + 0.4 * (t1 - t0), t1 - 0.12)]
        tiles = []
        for t in ts:
            f = cv2.resize(frame_at(t)[:, :, :3], (216, 384)); cv2.putText(f, f"{t:.1f}", (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2); tiles.append(f)
        while len(tiles) % 7: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite("/home/claude/bro_sheet.png", np.vstack([np.hstack(tiles[i:i + 7]) for i in range(0, len(tiles), 7)]))
    elif mode == "still":
        for t in map(float, sys.argv[2:]): cv2.imwrite(f"/tmp/b_{t:.2f}.png", cv2.resize(frame_at(t)[:, :, :3], (540, 960)))
    elif mode == "video":
        write_wav("/home/claude/bro_fx.wav", make_fx())
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "/home/claude/bro_video.mp4"], stdin=subprocess.PIPE)
        for f in range(int(END * FPS)): p.stdin.write(frame_at(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print("frames done")
