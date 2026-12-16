"""Octopus: three hearts (vidIQ script, clean simple look). Usage: octo_anim.py <f0> <f1> <out> | sfx <out.wav> | still t...  | sheet"""
import sys, math, random, subprocess
import numpy as np, cv2, cairocffi as cairo
import doors3
from doors3 import render, W, H, SKI
from bro import H_, OLC
from styles import Art
from anim import actor, shadow
from fx import outline_text, react, speedlines, sparkles
import octo as O

FPS = 30
END = 59.9
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def back(x):
    x = max(0.0, min(1.0, x)); s = 1.70158; x -= 1; return x * x * ((s + 1) * x + s) + 1

def bg(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *H_(top)); g.add_color_stop_rgb(1, *H_(bot)); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
def rays(c, t, a=0.10):
    for i in range(5):
        x = 120 + i * 220 + 30 * math.sin(t * 0.6 + i)
        c.move_to(x - 40, 0); c.line_to(x + 40, 0); c.line_to(x + 160, H); c.line_to(x + 20, H); c.close_path()
        c.set_source_rgba(1, 1, 1, a); c.fill()
def bubbles(c, t, n=18, seed=1, x0=0, x1=W, speed=160):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1); r = rnd.uniform(8, 22); ph = rnd.uniform(0, H)
        y = H - ((t * speed + ph) % (H + 100)) + 50
        x += 14 * math.sin(t * 2 + i)
        c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(4); c.arc(x, y, r, 0, 6.3); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.7); c.arc(x - r * 0.35, y - r * 0.35, r * 0.25, 0, 6.3); c.fill()
def seafloor(c, y=1560, col="#e9cf9a"):
    A = Art(c, 8, OLC)
    A.poly([(-30, y), (300, y - 30), (700, y + 10), (W + 30, y - 25), (W + 30, H + 30), (-30, H + 30)], H_(col), smooth=False)
    for (x, s, cc) in ((90, 1.0, "#8d8a99"), (960, 1.3, "#7d7a8c"), (820, 0.7, "#9a97a6")):
        A.poly([(x - 120 * s, y + 20), (x - 90 * s, y - 70 * s), (x - 10 * s, y - 120 * s), (x + 80 * s, y - 80 * s), (x + 120 * s, y + 20)], H_(cc), smooth=True)
    for x, h in ((230, 170), (700, 130)):     # seaweed
        c.set_source_rgb(*H_("#3fae6a")); c.set_line_width(26); c.set_line_cap(1)
        c.move_to(x, y); c.curve_to(x - 30, y - h * 0.4, x + 30, y - h * 0.7, x, y - h); c.stroke()

def word(c, s, k, y=330, size=118, col="#ffffff"):
    if not s: return
    sc = back(min(1, k / 0.22))
    c.save(); c.translate(540, y); c.scale(sc, sc)
    sz = size if len(s) <= 10 else int(size * 10 / len(s) * 1.05)
    outline_text(c, s, 0, 0, sz, col, 16); c.restore()

def beat(t, rate=1.6, amp=0.12, off=0.0):
    p = (t * rate + off) % 1.0
    return 1 + amp * (math.exp(-((p - 0.1) / 0.06) ** 2) + 0.6 * math.exp(-((p - 0.3) / 0.06) ** 2))

# ---------------------------------------------------------------- shots: fn(c, L, t, k) -> word
def s_hearts(c, L, t, k):
    bg(c, "#bfe9ff", "#2e8fe0"); rays(c, t); bubbles(c, t, 26, 11, speed=700)
    y = 1060 + 420 * (1 - back(min(1, t / 0.45)))
    L.append(lambda cc: O.octo(cc, 540, y, 1.55, t * 2.5, "happy", xray=1.0,
                               beat=(beat(t, 2.4, .25, .3), beat(t, 2.4, .25), beat(t, 2.4, .25, .6)), squash=0.3 * max(0, 1 - t / 0.6)))
    if t < 0.9: L.append(lambda cc: speedlines(cc, W, H, t, 540, 1100, 0.35 * (1 - t / 0.9)))
    return "3 HEARTS"
def s_brains(c, L, t, k):
    bg(c, "#d9c9ff", "#6a4fd6"); bubbles(c, t, 8, 2)
    g = min(1, k * 2.5)
    def f(cc):
        O.octo(cc, 540, 900, 1.15, t, "happy", glow_arms=g)
        r = 70 * g; gx, gy = 540, 900 - 170 * 1.15
        gr = cairo.RadialGradient(gx, gy, 0, gx, gy, r * 2); gr.add_color_stop_rgba(0, 1, .95, .5, .9 * g); gr.add_color_stop_rgba(1, 1, .9, .3, 0)
        cc.set_source(gr); cc.arc(gx, gy, r * 2, 0, 6.3); cc.fill()
        Art(cc, 8, OLC).ell(gx, gy, 55 * g + 1, 40 * g + 1, H_("#ffd23f"))
    L.append(f)
    return "9 BRAINS"
def s_blue(c, L, t, k):
    bg(c, "#e6f6ff", "#86cfff")
    def f(cc):
        A = Art(cc, 10, OLC)
        y0 = 650 + 380 * ease(k * 1.6)
        cc.save(); cc.translate(540, y0); cc.scale(1.7, 1.7); cc.translate(-540, -y0)
        A.poly([(540, y0 - 230), (420, y0 + 20), (440, y0 + 120), (540, y0 + 170), (640, y0 + 120), (660, y0 + 20)], H_("#2f6bff"), smooth=True)
        cc.restore()
        cc.save(); cc.translate(470, y0 + 60); cc.scale(36, 80); cc.arc(0, 0, 1, 0, 6.3); cc.restore(); cc.set_source_rgba(1, 1, 1, .5); cc.fill()
        if k > 0.55:
            q = (k - 0.55) / 0.45
            for i in range(7):
                a = i / 7 * 6.28; r = 230 * ease(q)
                A.ell(540 + r * math.cos(a), 1260 + 0.3 * r * math.sin(a), 22 * (1 - q * .5), 16 * (1 - q * .5), H_("#2f6bff"))
    L.append(f)
    return "BLUE BLOOD"
def s_scifi(c, L, t, k):
    bg(c, "#2a1b5e", "#0b0a2a")
    rnd = random.Random(5)
    for i in range(60):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H); c.set_source_rgba(1, 1, 1, .4 + .4 * math.sin(t * 3 + i)); c.arc(x, y, rnd.uniform(2, 5), 0, 6.3); c.fill()
    def f(cc):
        A = Art(cc, 10, OLC)
        y = 1000 + 30 * math.sin(t * 2)
        cc.set_source_rgba(.6, 1, .7, .25); cc.move_to(470, y + 60); cc.line_to(610, y + 60); cc.line_to(760, 1700); cc.line_to(320, 1700); cc.close_path(); cc.fill()
        O.octo(cc, 540, y - 120, 0.75, t, "happy", look=(0.6, 0))
        A.ell(540, y - 120, 260, 220, H_("#bfefff"), ol=True) if False else None
        cc.save(); cc.translate(540, y - 150); cc.scale(240, 210); cc.arc(0, 0, 1, math.pi, 2 * math.pi); cc.restore(); cc.set_source_rgba(.75, .95, 1, .3); cc.fill()
        A.ell(540, y + 20, 400, 90, H_("#9aa3b8")); A.ell(540, y, 260, 50, H_("#c6ccd9"))
        for i in range(5): A.ell(330 + i * 105, y + 40, 18, 12, H_("#ffd23f") if int(t * 6 + i) % 2 else H_("#ff7a59"))
    L.append(f)
    return "SCI-FI?"
def s_hide(c, L, t, k):
    bg(c, "#6fc3ff", "#1f5fa8"); rays(c, t, .08); bubbles(c, t, 10, 3)
    seafloor(c)
    camo = 1.0 - 0.9 * ease((k - 0.45) * 3)
    def f(cc):
        rock = (0.48, 0.45, 0.52)
        col = tuple(o * (1 - camo) + r * camo for o, r in zip(O.ORANGE, rock))
        O.octo(cc, 560, 1330, 0.85, t * 0.4, "happy", camo=camo * 0.9, col=col, look=(-0.6, 0.3), arm_spread=1.15)
    L.append(f)
    if k > 0.6: L.append(lambda cc: react(cc, 760, 1000, "!", (k - 0.6) / 0.4 * 0.6, 1.1))
    return "HIDING"
def s_swim(c, L, t, k):
    bg(c, "#8fd6ff", "#2c79c9"); rays(c, t); bubbles(c, t, 22, 4, speed=520)
    y = 1250 - 500 * ease(k)
    L.append(lambda cc: speedlines(cc, W, H, t, 540, 1100, 0.3))
    L.append(lambda cc: O.octo(cc, 540, y, 1.0, t * 3, "happy", squash=0.5 * (0.5 + 0.5 * math.sin(t * 9)), arm_spread=0.45))
    return "SWIM!"
def s_stop(c, L, t, k):
    bg(c, "#ffd9d9", "#ff8a8a")
    stopped = k > 0.38
    def f(cc):
        O.octo(cc, 540, 1280, 2.1, t, "shocked" if stopped else "happy", xray=1.0,
               beat=(beat(t, off=.3), 1.0 if stopped else beat(t), beat(t, off=.6)), stop_mid=stopped)
        A = Art(cc, 0, OLC)
        cc.set_source_rgb(*OLC); cc.set_line_width(16); cc.set_line_cap(1); cc.set_line_join(1)
        cc.move_to(110, 560)
        for i in range(60):
            x = 110 + i * 14.5; p = (i / 6.0 - t * 2) % 1.0
            yy = 560 - (140 if (not stopped and abs(p - .5) < .08) else 0)
            if stopped and x > 110 + 860 * ((k - 0.38) / 0.62) * 0 + 500: yy = 560
            cc.line_to(x, yy)
        cc.stroke()
    L.append(f)
    return "STOPS" if stopped else ""
def s_how(c, L, t, k):
    bg(c, "#fff6e6", "#ffd9a8")
    def f(cc):
        O.octo(cc, 540, 1250, 2.0, t, "happy", xray=1.0, beat=(beat(t, off=.3), beat(t), beat(t, off=.6)))
        for (x, y, n) in ((540 - 62 * 2 - 150, 1250 - 105 * 2 - 30, "1"), (540, 1250 - 170 * 2 - 170, "2"), (540 + 62 * 2 + 150, 1250 - 105 * 2 - 30, "3")):
            q = back(min(1, max(0, (k - (int(n) - 1) * 0.2) / 0.2)))
            if q > 0: cc.save(); cc.translate(x, y); cc.scale(q, q); outline_text(cc, n, 0, 0, 120, "#ffd23f", 14); cc.restore()
    L.append(f)
    return "HOW IT WORKS"
def s_gills(c, L, t, k):
    bg(c, "#d6f3ff", "#7fd0ff")
    def f(cc):
        O.octo(cc, 540, 1500, 3.0, t, "happy", xray=1.0, beat=(beat(t, 2.2, .2, .3), beat(t), beat(t, 2.2, .2, .6)))
        for side in (-1, 1):   # oxygen bubbles flowing into the gills
            for i in range(3):
                p = (t * 0.6 + i / 3) % 1.0
                x = 540 + side * (620 - 330 * p); y = 1120 - 80 * math.sin(p * 3)
                cc.set_source_rgba(1, 1, 1, .92); cc.arc(x, y, 44, 0, 6.3); cc.fill()
                cc.set_source_rgb(*OLC); cc.set_line_width(6); cc.arc(x, y, 44, 0, 6.3); cc.stroke()
                outline_text(cc, "O2", x, y + 2, 44, "#2f6bff", 4)
    L.append(f)
    return "GILL HEARTS"
def s_body(c, L, t, k):
    bg(c, "#ffe3ea", "#ff9fb4")
    def f(cc):
        O.octo(cc, 540, 900, 1.4, t * 1.6, "happy", xray=1.0, beat=(beat(t, off=.3), beat(t, 1.8, .2), beat(t, off=.6)), arm_spread=1.1)
        for i in range(8):
            a = (-1.45 + i * 0.414) * 1.1
            for j in range(3):
                p = (t * 1.2 + j / 3) % 1.0
                x = 540 + math.sin(a) * (200 + 380 * p); y = 900 + 190 + math.cos(a) * (150 + 300 * p)
                cc.set_source_rgba(1, .2, .3, .85 * (1 - p)); cc.arc(x, y, 14, 0, 6.3); cc.fill()
    L.append(f)
    return "BODY HEART"
def battery(cc, x, y, lvl, col):
    A = Art(cc, 8, OLC)
    A.shape(lambda q: (q.rectangle(x - 90, y - 160, 180, 320)), H_("#ffffff"))
    A.shape(lambda q: q.rectangle(x - 35, y - 190, 70, 30), H_("#ffffff"))
    h = 300 * lvl
    A.shape(lambda q: q.rectangle(x - 78, y + 150 - h, 156, h), H_(col), ol=False)
def s_tired(c, L, t, k):
    bg(c, "#9fdcff", "#3a86d1"); bubbles(c, t, 14, 6, speed=420)
    L.append(lambda cc: O.octo(cc, 420, 1050 + 40 * math.sin(t * 6), 1.0, t * 3, "tired", squash=0.4 * (0.5 + 0.5 * math.sin(t * 9)), arm_spread=0.5))
    L.append(lambda cc: react(cc, 560, 700, "sweat", 0.5, 1.2))
    lvl = max(0.08, 0.9 - k * 1.1)
    L.append(lambda cc: battery(cc, 880, 1000, lvl, "#ff3b3b" if lvl < 0.35 else "#ffb02e"))
    return "SO TIRING"
def s_crawl(c, L, t, k):
    bg(c, "#7cc8ff", "#2565b3"); rays(c, t, .07); bubbles(c, t, 8, 7)
    seafloor(c)
    x = 180 + 520 * k
    L.append(lambda cc: O.octo(cc, x, 1290, 0.8, t * 2.2, "happy", arm_spread=1.25, look=(1, 0.2)))
    L.append(lambda cc: battery(cc, 900, 600, 0.95, "#3bd16f"))
    L.append(lambda cc: (O.heart(cc, 900, 260, 48 * beat(t), "#ff3b5c", 6)))
    return "CRAWL"
def vial(cc, x, y, col, lab):
    A = Art(cc, 9, OLC)
    A.shape(lambda q: (q.rectangle(x - 95, y - 330, 190, 480)), H_("#f2f6ff"))
    A.shape(lambda q: (q.rectangle(x - 95, y - 120, 190, 270)), H_(col))
    A.ell(x, y + 150, 95, 40, H_(col))
    A.shape(lambda q: q.rectangle(x - 115, y - 380, 230, 60), H_("#9aa3b8"))
    outline_text(cc, lab, x, y + 300, 74, "#ffffff", 12)
def s_iron(c, L, t, k):
    bg(c, "#fff1e6", "#ffcfae")
    L.append(lambda cc: vial(cc, 300, 1050, "#e0273f", "IRON"))
    L.append(lambda cc: vial(cc, 780, 1050, "#2f6bff", "COPPER") if k > 0.25 else None)
    if k > 0.6:
        def x(cc):
            cc.set_source_rgb(*H_("#e0273f")); cc.set_line_width(26); cc.set_line_cap(1)
            q = ease((k - .6) / .3)
            cc.move_to(170, 760); cc.line_to(170 + 260 * q, 760 + 520 * q); cc.stroke()
        L.append(x)
    outline_text(c, "US", 300, 560, 80, "#1d1b33", 0) if False else None
    return "NOT IRON"
def s_copper(c, L, t, k):
    bg(c, "#ffe9d6", "#e68a4e")
    def f(cc):
        A = Art(cc, 10, OLC)
        x = 260 + 560 * ease(k)
        A.ell(x, 1000, 170, 170, H_("#c8743c"))
        cc.set_source_rgba(1, 1, 1, .35); cc.arc(x - 60, 940, 45, 0, 6.3); cc.fill()
        outline_text(cc, "Cu", x, 1005, 120, "#ffd9b0", 12)
        bx, by = x + 40, 760 + 12 * math.sin(t * 4)
        cc.set_source_rgba(1, 1, 1, .9); cc.arc(bx, by, 80, 0, 6.3); cc.fill()
        cc.set_source_rgb(*OLC); cc.set_line_width(8); cc.arc(bx, by, 80, 0, 6.3); cc.stroke()
        outline_text(cc, "O2", bx, by + 4, 70, "#2f6bff", 6)
    L.append(f)
    return "COPPER"
def s_deep(c, L, t, k):
    bg(c, "#123a6b", "#030b1e")
    rnd = random.Random(9)
    for i in range(30):   # ice flakes
        x = (rnd.uniform(0, W) + t * 30) % W; y = (rnd.uniform(0, H) + t * 60) % H
        c.set_source_rgba(.85, .95, 1, .7); c.set_line_width(4)
        for a in range(3):
            ang = a * 1.047; c.move_to(x - 14 * math.cos(ang), y - 14 * math.sin(ang)); c.line_to(x + 14 * math.cos(ang), y + 14 * math.sin(ang)); c.stroke()
    def f(cc):
        g = cairo.RadialGradient(540, 1050, 0, 540, 1050, 520); g.add_color_stop_rgba(0, .4, .7, 1, .35); g.add_color_stop_rgba(1, .4, .7, 1, 0)
        cc.set_source(g); cc.arc(540, 1050, 520, 0, 6.3); cc.fill()
        O.octo(cc, 540, 1050, 1.05, t, "happy")
        A = Art(cc, 8, OLC)   # thermometer
        A.shape(lambda q: q.rectangle(900, 560, 60, 380), H_("#ffffff")); A.ell(930, 960, 55, 55, H_("#5bc8ff"))
        A.shape(lambda q: q.rectangle(912, 880, 36, 70), H_("#5bc8ff"), ol=False)
        outline_text(cc, "-1°C", 930, 500, 64, "#bfefff", 10)
    L.append(f)
    return "FREEZING"
def s_alien(c, L, t, k):
    bg(c, "#1b1442", "#3a2a8a")
    rnd = random.Random(2)
    for i in range(50):
        c.set_source_rgba(1, 1, 1, .6); c.arc(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(2, 4), 0, 6.3); c.fill()
    def f(cc):
        A = Art(cc, 10, OLC)
        A.ell(540, 1750, 640, 560, H_("#2f8de0"))
        for (x, y, rx, ry) in ((380, 1350, 150, 70), (700, 1420, 120, 60), (520, 1560, 200, 80)):
            A.ell(x, y, rx, ry, H_("#3fbf6a"), ol=False)
        O.octo(cc, 540, 900, 0.95, t, "happy", look=(0, -0.3))
        for sx in (-1, 1):   # antennae
            cc.set_source_rgb(*OLC); cc.set_line_width(10); cc.move_to(540 + sx * 60, 900 - 270); cc.line_to(540 + sx * 110, 900 - 420); cc.stroke()
            A.ell(540 + sx * 110, 900 - 430, 26, 26, H_("#7dff8a"))
    L.append(f)
    return "ALIEN?"
def s_us(c, L, t, k):
    bg(c, "#0f2f5c", "#030b1e")
    for i in range(20):
        x = (i * 97 + t * 40) % W; y = (i * 173 + t * 50) % H
        c.set_source_rgba(.85, .95, 1, .5); c.arc(x, y, 6, 0, 6.3); c.fill()
    sh = 6 * math.sin(t * 40)
    L.append(lambda cc: actor(cc, "kid", SKI, 300 + sh, 1650, 0.9, [(0, dict(exp="scared", pose=dict(L=(40, 150, False), R=(40, 150, False))))], t))
    def ice(cc):
        cc.set_source_rgba(.75, .9, 1, .35); cc.rectangle(0, 0, W, H); cc.fill()
    L.append(ice)
    L.append(lambda cc: react(cc, 300, 820, "!", 0.5, 1.0))
    L.append(lambda cc: O.octo(cc, 790, 1150, 0.75, t, "happy", look=(-0.8, 0)))
    return "WE CAN'T"
def s_q(c, L, t, k):
    bg(c, "#ffe9a8", "#ffb84d")
    L.append(lambda cc: O.octo(cc, 540, 1150, 1.1, t, "happy", look=(0.5, -0.6)))
    L.append(lambda cc: react(cc, 760, 700, "?", 0.5, 1.3))
    return "YOUR PICK?"
def s_ab(c, L, t, k):
    bg(c, "#ffe3ea", "#ff9fb4")
    c.set_source_rgb(*H_("#bfe9ff")); c.rectangle(W / 2, 0, W / 2, H); c.fill()
    c.set_source_rgb(*OLC); c.set_line_width(12); c.move_to(W / 2, 0); c.line_to(W / 2, H); c.stroke()
    def f(cc):
        for i, x in enumerate((200, 340, 270)):
            O.heart(cc, x, 1050 - (i == 2) * 170, 70 * beat(t, off=i * .3), "#ff3b5c", 8)
        rock = (0.48, 0.45, 0.52); m = 0.5 + 0.5 * math.sin(t * 2.2)
        col = tuple(o * (1 - m) + r * m for o, r in zip(O.ORANGE, rock))
        O.octo(cc, 810, 1100, 0.6, t, "happy", camo=m, col=col)
        outline_text(cc, "3 HEARTS", 270, 1500, 80, "#ff3b5c", 12)
        outline_text(cc, "CAMO", 810, 1500, 90, "#3a86d1", 12)
    L.append(f)
    return "A or B?"
def s_comment(c, L, t, k):
    bg(c, "#e9e4ff", "#9d8cff")
    def f(cc):
        A = Art(cc, 10, OLC)
        q = back(min(1, k / 0.3))
        cc.save(); cc.translate(540, 900); cc.scale(q, q)
        A.shape(lambda z: (z.rectangle(-420, -200, 840, 380)), H_("#ffffff"))
        A.poly([(-260, 170), (-160, 170), (-300, 300)], H_("#ffffff"))
        outline_text(cc, "3 HEARTS", 0, -70, 110, "#ff3b5c", 12)
        outline_text(cc, "or CAMO?", 0, 80, 110, "#3a86d1", 12)
        cc.restore()
        O.octo(cc, 760, 1480, 0.6, t, "happy", look=(-0.6, -0.6))
    L.append(f)
    return "COMMENT!"

# (start, fn, camera move, flash)
SHOTS = [(0.0, s_hearts, "crash", False), (1.95, s_brains, "pull", False), (3.0, s_blue, "push", False),
         (5.1, s_scifi, "pan_r", True), (8.05, s_hide, "pull", False), (11.9, s_swim, "tilt_up", False),
         (15.9, s_stop, "push", True), (19.1, s_how, "pull", False), (21.0, s_gills, "pan_l", False),
         (26.2, s_body, "push", False), (28.9, s_tired, "pan_r", False), (31.3, s_crawl, "pull", False),
         (36.6, s_iron, "push", False), (39.7, s_copper, "pan_l", False), (41.9, s_deep, "pull", False),
         (47.0, s_alien, "push", True), (49.2, s_us, "pan_r", False), (52.7, s_q, "push", False),
         (55.6, s_ab, "pull", False), (57.8, s_comment, "push", False)]

def shot_at(t):
    for i in range(len(SHOTS) - 1, -1, -1):
        if t >= SHOTS[i][0]:
            t1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            return i, SHOTS[i], (t - SHOTS[i][0]) / (t1 - SHOTS[i][0]), t - SHOTS[i][0]

def camera(img, move, k):
    e = ease(k); z, dx, dy = 1.0, 0.0, 0.0
    if move == "crash": z = 1.22 - 0.12 * ease(min(1, k * 3)) + 0.04 * math.sin(k * 20) * (1 - k)
    elif move == "push": z = 1.0 + 0.1 * e
    elif move == "pull": z = 1.1 - 0.1 * e
    elif move == "pan_r": z = 1.08; dx = -40 + 80 * e
    elif move == "pan_l": z = 1.08; dx = 40 - 80 * e
    elif move == "tilt_up": z = 1.08; dy = 70 - 140 * e
    mx, my = W * (z - 1) / 2, H * (z - 1) / 2
    dx = max(-mx, min(mx, dx)); dy = max(-my, min(my, dy))
    M = np.float32([[z, 0, -mx + dx], [0, z, -my + dy]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def frame(i):
    t = i / FPS
    idx, (t0, fn, move, flash), k, lt = shot_at(t)
    box = {}
    def wrap(c, L, tt, kk):
        box["w"] = fn(c, L, tt, kk); return None, None
    img, _ = render(wrap, t, k)
    img = np.ascontiguousarray(camera(np.ascontiguousarray(img), move, k))
    if flash and lt < 0.18:
        a = 1 - lt / 0.18; img = np.ascontiguousarray(cv2.addWeighted(img, 1 - a * .8, np.full_like(img, 255), a * .8, 0))
    s = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4)
    word(cairo.Context(s), box.get("w"), 1.0 if idx == 0 else lt); s.flush()
    return img

def make_sfx():
    from bro import whoosh, pop, ding, thud, place, SR
    np.random.seed(3); buf = np.zeros(int((END + 1) * SR))
    for t0, *_ in SHOTS[1:]: place(buf, t0 - .12, whoosh(.35), .10)
    for t0, *_ in SHOTS: place(buf, t0 + .03, pop(), .2)
    for i in range(int(1.9 / .6)): place(buf, .05 + i * .6, thud(), .18)          # heartbeats on frame 1
    place(buf, 4.1, ding(1320, .5), .25)                                         # BLUE
    place(buf, 10.0, ding(1760, .5), .25)                                        # reveal from camo
    place(buf, 12.0, whoosh(1.2), .14)                                           # swim
    place(buf, 17.6, ding(220, 1.0), .35)                                        # heart stops (flat tone)
    for j, tt in enumerate((19.6, 20.0, 20.4)): place(buf, tt, pop(), .3)        # 1 2 3
    place(buf, 37.0, ding(1500, .4), .2); place(buf, 39.3, thud(), .3)          # vials, cross
    place(buf, 47.0, ding(2093, .6), .25)                                        # alien
    place(buf, 55.7, pop(), .3); place(buf, 57.9, ding(1568, .7), .3)
    return buf[:int(END * SR)]

if __name__ == "__main__":
    if sys.argv[1] == "sfx":
        from bro import write_wav; write_wav(sys.argv[2], make_sfx()); sys.exit()
    if sys.argv[1] == "sheet":
        ims = []
        for (t0, *_), nxt in zip(SHOTS, [s[0] for s in SHOTS[1:]] + [END]):
            tt = t0 + 0.6 * (nxt - t0); im = cv2.resize(frame(int(tt * FPS))[:, :, :3], (270, 480))
            cv2.putText(im, f"{tt:.1f}", (6, 470), 0, .7, (0, 0, 255), 2); ims.append(im)
        while len(ims) % 5: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite("/home/claude/octo/sheet.png", np.vstack([np.hstack(ims[i:i + 5]) for i in range(0, len(ims), 5)])); sys.exit()
    f0, f1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
