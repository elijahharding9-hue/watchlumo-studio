"""Ep1 cold open (0-34s), rebuilt so every line is SHOWN and every shot moves. Imported by ep1.py."""
import math, random
from PIL import Image, ImageDraw
import style_hh as S
from style_hh import C, P, INK, mix, shade, figure
W, H, SS = 1920, 1080, 2
ROWS = [(z, x) for z in (3.2, 4.9, 6.6, 8.2) for x in (-3.4, -1.15, 1.15, 3.4)]
YOU_SEAT, MAYA_SEAT = (3.2, -1.15), (6.6, -1.15)    # you sit two rows behind her
KIDCOL = [(200, 80, 70), (70, 110, 190), (230, 180, 60), (120, 160, 90), (150, 90, 150), (236, 236, 236), (220, 120, 60), (90, 160, 170)]
HAIRCOL = [(30, 28, 34), (110, 72, 44), (70, 46, 30), (150, 96, 50), (40, 30, 26)]
def E(): import ep1; return ep1
def kid_spec(i, t, back=True):
    rr = random.Random(i * 7 + 3); sd = rr.random() * 9
    look = (0.5 * math.sin(t * 0.7 + sd), 0.3 + 0.3 * math.sin(t * 0.5 + sd * 2))   # heads drift: looking around, down at phones
    pose = rr.choice(["arms_down", "phone_down", "head_hand", "arms_down"])
    return dict(top=rr.choice(KIDCOL), hair=rr.choice(["short", "long", "short"]), hcol=rr.choice(HAIRCOL), pose=pose, h=0.7, seed=sd, back=back, look=look, expr="calm")
def class_live(c, t, maya=True, you=True, empty=False, mirror=False, skip_you_fig=False):
    """desks + seated kids drawn per frame so everyone fidgets. mirror=True: reverse angle from the board, kids face camera."""
    ep = E()
    items = []
    for i, (z, x) in enumerate(ROWS):
        zz, xx = (11.4 - z, -x) if mirror else (z, x)
        kid = None
        if not empty:
            if (z, x) == MAYA_SEAT: kid = ep.who(ep.MAYA, back=not mirror, h=0.7, look=(0.2 * math.sin(t), -0.1) if mirror else (0, 0), pose="arms_down")
            elif (z, x) == YOU_SEAT: kid = None if skip_you_fig else ep.who(ep.YOU, back=not mirror, h=0.7, look=(0.0, -0.5) if mirror else (0, 0), expr="worried", pose="phone_down")
            else: kid = kid_spec(i, t, back=not mirror)
        items.append((zz, xx, kid))
    for zz, xx, kid in sorted(items, key=lambda q: -q[0]):
        if mirror: desk_rev(c, xx, zz, kid)
        else: ep.desk(c, xx, zz, kid=kid, phone=True)
def desk_rev(c, x, z, kid):
    """reverse angle: desk is between camera side? no: kid sits on the far side of the desk facing us"""
    ep = E(); box, proj = ep.box, ep.proj
    box(c, x - 0.25, x + 0.25, 0.46, 0.95, z + 0.8, z + 0.85, (60, 90, 150)); box(c, x - 0.25, x + 0.25, 0.42, 0.46, z + 0.45, z + 0.85, (60, 90, 150))
    if kid: figure(c, x, z + 0.6, kid)
    for lx in (-0.55, 0.55):
        for lz in (-0.25, 0.25): c.line([proj(x + lx, 0, z + lz), proj(x + lx, 0.72, z + lz)], max(1.5, S.ppm(z) * 0.04), (90, 90, 96))
    box(c, x - 0.62, x + 0.62, 0.72, 0.77, z - 0.32, z + 0.32, (196, 160, 112))
def back_wall_room(c):
    """the classroom seen from the board: back wall with lockers, posters, door"""
    ep = E(); ep.room(c, (214, 224, 210), (176, 160, 140), (232, 234, 226), Zb=11, windows="none")
    q = ep.quad
    for k in range(9):
        x0 = -4.6 + k * 0.62; q(c, [(x0, 1.9, 10.98), (x0 + 0.56, 1.9, 10.98), (x0 + 0.56, 0.05, 10.98), (x0, 0.05, 10.98)], (70, 110, 170), 3)
    for x0, col in ((1.2, (240, 200, 90)), (2.4, (120, 180, 220)), (3.5, (230, 120, 110))): q(c, [(x0, 2.6, 10.98), (x0 + 0.8, 2.6, 10.98), (x0 + 0.8, 1.6, 10.98), (x0, 1.6, 10.98)], col, 3)
    q(c, [(4.98, 2.2, 7.0), (4.98, 2.2, 8.2), (4.98, 0, 8.2), (4.98, 0, 7.0)], (150, 110, 80), 3)   # door on the right wall
    for z0 in (2.0, 4.6):   # windows on the right wall now
        q(c, [(4.98, 2.6, z0), (4.98, 2.6, z0 + 1.8), (4.98, 0.9, z0 + 1.8), (4.98, 0.9, z0)], (150, 200, 235), 4)
# ---------------------------------------------------------------- inserts
def clock_close(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(214, 224, 210)); cx, cy, r = 960, 540, 400
    c.ell(cx, cy, r + 30, r + 30, (60, 60, 66), 0); c.ell(cx, cy, r, r, (250, 250, 246), 10)
    f = ImageDraw.ImageFont if False else None
    for j in range(60):
        a = j / 60 * 2 * math.pi; L = 0.12 if j % 5 == 0 else 0.05
        c.line([(cx + math.sin(a) * r * (0.95 - L), cy - math.cos(a) * r * (0.95 - L)), (cx + math.sin(a) * r * 0.95, cy - math.cos(a) * r * 0.95)], 9 if j % 5 == 0 else 4)
    mins = 13 + (1 if t > 0.9 else 0); jump = max(0, 1 - (t - 0.9) * 8) if t > 0.9 else 0
    am = (mins - 0.15 * jump) / 60 * 2 * math.pi; ah = (8 + mins / 60) / 12 * 2 * math.pi
    c.line([(cx, cy), (cx + math.sin(ah) * r * 0.5, cy - math.cos(ah) * r * 0.5)], 26); c.line([(cx, cy), (cx + math.sin(am) * r * 0.8, cy - math.cos(am) * r * 0.8)], 16)
    sa = (int(t) + 40) / 60 * 2 * math.pi + min(1, (t % 1) * 10) / 60 * 2 * math.pi   # ticking second hand
    c.line([(cx - math.sin(sa) * r * 0.15, cy + math.cos(sa) * r * 0.15), (cx + math.sin(sa) * r * 0.86, cy - math.cos(sa) * r * 0.86)], 5, (210, 40, 40)); c.ell(cx, cy, 22, 22, (210, 40, 40), 0)
    ft = E().FONTB(56 * SS); c.d.text(P(960, 540 + 190), "TUESDAY", font=ft, fill=(90, 90, 100), anchor="mm")
def board_close(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(214, 224, 210)); c.d.rectangle([P(120, 120), P(1800, 960)], fill=(46, 74, 60), outline=(150, 110, 80), width=24 * SS)
    ft = E().FONTB(170 * SS); word = "CHEMISTRY"; n = min(len(word), int(t * 9) + 1)
    c.d.text(P(260, 330), word[:n], font=ft, fill=(236, 240, 232), anchor="lm")
    tw = c.d.textlength(word[:n], font=ft) / SS
    hx, hy = 260 + tw + 30, 380 + 10 * math.sin(t * 30)
    if n < len(word) or t < 1.4:   # the teacher's hand writing
        c.d.rectangle([P(hx - 8, hy - 40), P(hx + 8, hy)], fill=(250, 250, 246)); c.ell(hx + 20, hy + 20, 46, 40, (250, 220, 190), 6); c.limb([(hx + 40, hy + 40), (hx + 260, hy + 380)], 70, (90, 90, 110), 6)
    fs = E().FONTB(80 * SS)
    if t > 1.1: c.d.text(P(300, 640), "H₂O  +  NaCl  →", font=fs, fill=(236, 240, 232), anchor="lm")
    c.d.rectangle([P(1500, 860), P(1640, 885)], fill=(236, 240, 232))   # chalk on the ledge
def notebook(c, t, pov=False, crossed=3):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(196, 160, 112))
    c.poly([(330, 80), (1590, 60), (1640, 1100), (290, 1100)], (252, 250, 240), 6)
    for j in range(15): c.line([(330, 170 + j * 62), (1600, 150 + j * 62)], 2, (170, 200, 230))
    c.line([(470, 70), (480, 1100)], 3, (230, 120, 120))
    ft = E().FONTB(74 * SS)
    lines = ["\"hey\"", "\"hi, I'm the guy two rows back\"", "\"do you wanna maybe...\"", "SAY IT WHEN THE BELL RINGS"]
    shown = len(lines) if pov else min(len(lines), 1 + int(t / 0.55))
    for j, s_ in enumerate(lines[:shown]):
        y = 230 + j * 150; col = (40, 40, 140) if j < 3 else (200, 40, 40)
        c.d.text(P(520, y), s_, font=ft, fill=col, anchor="lm")
        if j < 3 and (pov or t > 0.45 + j * 0.55):
            tw = c.d.textlength(s_, font=ft) / SS; u = 1.0 if pov else min(1, (t - 0.45 - j * 0.55) * 4)
            c.line([(510, y + 4), (510 + (tw + 20) * u, y - 8)], 8, (40, 40, 140))
    if not pov:   # pen moving
        j = min(shown - 1, 3); px, py = 560 + (t * 900) % 900, 230 + j * 150
        c.limb([(px, py), (px + 140, py + 260)], 18, (40, 40, 50), 4); c.ell(px + 170, py + 300, 70, 60, (250, 220, 190), 6)
    else:   # your two hands resting either side, pen tapping
        tap = 12 * abs(math.sin(t * 6))
        c.ell(300, 1010, 130, 110, (250, 220, 190), 8); c.ell(1620, 1000 - tap, 130, 110, (250, 220, 190), 8)
        c.limb([(1560, 960 - tap), (1420, 760 - tap)], 18, (40, 40, 50), 4)
        for sx in (0, 1920): c.ell(sx, 1180, 260, 200, (38, 156, 158), 8)   # hoodie sleeves
def bell_close(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(214, 224, 210)); c.d.rectangle([P(0, 980), P(W, H)], fill=(196, 206, 196))
    cx, cy = 960 + 4 * math.sin(t * 40) * max(0, 0), 520
    c.d.rectangle([P(cx - 40, cy - 330), P(cx + 40, cy - 200)], fill=(120, 120, 128), outline=INK, width=6 * SS)
    c.d.pieslice([P(cx - 300, cy - 300), P(cx + 300, cy + 300)], 180, 360, fill=(210, 60, 50), outline=INK, width=8 * SS)
    c.d.rectangle([P(cx - 300, cy - 6), P(cx + 300, cy + 20)], fill=(170, 40, 34), outline=INK, width=6 * SS); c.ell(cx, cy - 40, 50, 50, (200, 200, 206), 6)
    rr = random.Random(int(t * 3))
    for k in range(5): x = 300 + k * 330; c.line([(x, 980), (x, 1080)], 3, (160, 170, 160))
def overhead_phones(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(176, 160, 140))
    for j in range(13): c.line([(j * 160, 0), (j * 160 - 40, H)], 2, (160, 146, 128))
    rr = random.Random(11)
    for row in range(3):
        for col in range(4):
            x, y = 210 + col * 450, 170 + row * 340
            c.d.rounded_rectangle([P(x, y), P(x + 360, y + 220)], radius=14 * SS, fill=(196, 160, 112), outline=INK, width=5 * SS)
            buzz = 5 * math.sin(t * 60 + row * 3 + col) if ((t * 1.3 + row * 0.4 + col * 0.7) % 1.6) < 0.35 else 0
            px, py = x + 120 + rr.uniform(-30, 60) + buzz, y + 50 + rr.uniform(-10, 30)
            c.d.ellipse([P(px - 80, py - 60), P(px + 160, py + 200)], fill=(150, 210, 255, 50))
            c.d.rounded_rectangle([P(px, py), P(px + 80, py + 140)], radius=10 * SS, fill=(24, 24, 30), outline=INK, width=3 * SS)
            c.d.rectangle([P(px + 8, py + 10), P(px + 72, py + 130)], fill=(170, 220, 255))
            if buzz or ((t + col) % 2.2) < 1.2: c.d.rounded_rectangle([P(px + 10, py + 24), P(px + 70, py + 50)], radius=4 * SS, fill=(255, 255, 255))
            c.d.rectangle([P(x + 230, y + 120), P(x + 330, y + 150)], fill=(250, 250, 240), outline=INK, width=2 * SS)   # pencil case / notes
def backpacks(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(214, 224, 210)); c.d.rectangle([P(0, 620), P(W, H)], fill=(176, 160, 140))
    rr = random.Random(5)
    for k in range(9):   # a row of backpacks leaning on desk legs, receding
        s = 1.0 - k * 0.09; x = 120 + k * 230 - t * 60; y = 900 - k * 34
        col = rr.choice([(200, 70, 60), (60, 110, 170), (230, 180, 60), (90, 140, 90), (150, 90, 150), (40, 40, 50)])
        c.line([(x + 30 * s, 300), (x + 30 * s, y)], 10 * s, (90, 90, 96)); c.line([(x + 230 * s, 300), (x + 230 * s, y - 20)], 10 * s, (90, 90, 96))
        c.d.rounded_rectangle([P(x, y - 300 * s), P(x + 200 * s, y)], radius=int(60 * s * SS), fill=col, outline=INK, width=int(6 * SS))
        c.d.rounded_rectangle([P(x + 30 * s, y - 130 * s), P(x + 170 * s, y - 20 * s)], radius=int(30 * s * SS), fill=shade(col, 0.82), outline=INK, width=int(5 * SS))
        c.d.arc([P(x + 60 * s, y - 360 * s), P(x + 140 * s, y - 270 * s)], 180, 360, fill=INK, width=int(8 * SS))
        c.line([(x + 50 * s, y - 72 * s), (x + 150 * s, y - 72 * s)], 4, (220, 220, 220))
    c.d.rectangle([P(0, 0), P(W, 300)], fill=(196, 160, 112)); c.line([(0, 300), (W, 300)], 6)   # desk tops above
def chairs_low(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(214, 224, 210)); c.d.rectangle([P(0, 560), P(W, H)], fill=(176, 160, 140))
    for k in range(10):   # empty chairs in a line toward the window, low angle
        s = 1.25 - k * 0.1; x = 1700 - k * 190 + t * 70; y = 1000 - k * 48
        if s <= 0.2: continue
        col = (60, 90, 150)
        c.d.rectangle([P(x - 110 * s, y - 330 * s), P(x + 110 * s, y - 180 * s)], fill=col, outline=INK, width=int(6 * SS))
        c.d.polygon([P(x - 130 * s, y - 170 * s), P(x + 130 * s, y - 170 * s), P(x + 110 * s, y - 130 * s), P(x - 110 * s, y - 130 * s)], fill=shade(col, 1.15), outline=INK, width=int(5 * SS))
        for lx in (-100, 100): c.line([(x + lx * s, y - 130 * s), (x + lx * s * 1.1, y)], 10 * s, (90, 90, 96))
        c.line([(x - 90 * s, y - 180 * s), (x - 90 * s, y - 130 * s)], 8 * s, (90, 90, 96)); c.line([(x + 90 * s, y - 180 * s), (x + 90 * s, y - 130 * s)], 8 * s, (90, 90, 96))
    for k in range(4):   # dust in the window light
        x = (300 + k * 410 + t * 40) % W; y = 200 + 80 * math.sin(t + k); c.ell(x, y, 4, 4, (255, 250, 220), 0)
def face_close(c, t, who_, expr="worried", blink_at=None, look=(0.3, -0.2), bg=(214, 224, 210), hand=None):
    """big head-and-shoulders of a character, built from the rig's face() so it matches the world look"""
    c.d.rectangle([0, 0, W * SS, H * SS], fill=bg)
    for k in range(3): c.d.rectangle([P(140 + k * 420, 260), P(420 + k * 420, 560)], fill=shade(bg, 0.94))   # soft room shapes behind
    top = who_["top"]; cx, cy = 960, 470 + 6 * math.sin(t * 2.2)
    c.d.chord([P(cx - 520, cy + 300), P(cx + 520, cy + 1100)], 180, 360, fill=top, outline=INK, width=10 * SS)
    if who_.get("hood"): c.d.chord([P(cx - 330, cy + 220), P(cx + 330, cy + 520)], 180, 360, fill=shade(top, 0.85), outline=INK, width=8 * SS)
    if who_.get("scarf"): c.d.rounded_rectangle([P(cx - 260, cy + 250), P(cx + 260, cy + 360)], radius=40 * SS, fill=who_["scarf"], outline=INK, width=8 * SS)
    c.d.rectangle([P(cx - 70, cy + 200), P(cx + 70, cy + 300)], fill=(250, 245, 239), outline=INK, width=8 * SS)
    bl = blink_at is not None and blink_at[0] <= t <= blink_at[1]
    if hand == "wave":
        a = 0.35 * math.sin(t * 9); hx, hy = cx + 470 + 60 * a, cy + 60
        c.limb([(cx + 380, cy + 700), (hx, hy + 120)], 120, who_["top"], 8); c.ell(hx, hy, 85, 95, (250, 245, 239), 8)
    S.face(c, cx, cy, 300, 9, look, expr, who_.get("hair", "short"), who_.get("hcol", (30, 28, 34)), blink=bl or ((t % 3.1) < 0.1 and blink_at is None))
    if hand == "head": c.limb([(cx + 520, cy + 760), (cx + 360, cy + 40)], 120, who_["top"], 8); c.ell(cx + 330 + 10 * math.sin(t * 8), cy - 60, 90, 100, (250, 245, 239), 8)
def earth_street(c, t): pass
