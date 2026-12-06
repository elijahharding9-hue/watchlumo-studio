"""Ep1 Day 1 (after the cold open): one shot per line, everything moves. Imported by ep1.py."""
import math, random
from PIL import ImageDraw
import style_hh as S
from style_hh import C, P, INK, mix, shade, figure
W, H, SS = 1920, 1080, 2
def E(): import ep1; return ep1
def chalk(c, p, k):
    c.d.rectangle([P(p[0] - 0.02 * k, p[1] - 0.09 * k), P(p[0] + 0.02 * k, p[1] + 0.01 * k)], fill=(250, 250, 246), outline=INK, width=2 * SS)
def phone_prop(c, p, k):
    c.d.rounded_rectangle([P(p[0] - 0.04 * k, p[1] - 0.14 * k), P(p[0] + 0.04 * k, p[1] - 0.0 * k)], radius=int(0.015 * k * SS) + 1, fill=(24, 24, 30), outline=INK, width=2 * SS)
# ------------------------------------------------------------ sets
def gym(c):
    ep = E(); ep.room(c, (200, 190, 170), (214, 170, 110), (230, 226, 216), Wd=7, Hc=6, Zb=20, windows="none", plank=True)
    q = ep.quad
    for z in (6, 12, 18):
        for x in (-6.98, 6.98): q(c, [(x, 5.6, z), (x, 5.6, z + 1.5), (x, 4.4, z + 1.5), (x, 4.4, z)], (150, 190, 225), 3)
    p0 = ep.proj(-6.0, 0.01, 19.9); p1 = ep.proj(6.0, 0.01, 19.9)
    c.d.ellipse([P(*ep.proj(-2.5, 0.01, 14)), P(*ep.proj(2.5, 0.01, 8))], outline=(250, 250, 250), width=4 * SS)
    c.line([ep.proj(-7, 0.01, 11), ep.proj(7, 0.01, 11)], 3, (250, 250, 250))
    q(c, [(-1.0, 4.2, 19.9), (1.0, 4.2, 19.9), (1.0, 3.0, 19.9), (-1.0, 3.0, 19.9)], (250, 250, 250), 4)   # backboard
    r = ep.proj(0, 3.05, 19.3); k = S.ppm(19.3); c.d.ellipse([P(r[0] - 0.25 * k, r[1] - 0.05 * k), P(r[0] + 0.25 * k, r[1] + 0.05 * k)], outline=(230, 90, 40), width=4 * SS)
    for j in range(6): c.line([(r[0] - 0.22 * k + j * 0.09 * k, r[1]), (r[0] - 0.15 * k + j * 0.06 * k, r[1] + 0.4 * k)], 1.5, (240, 240, 240))
    for j in range(4): ep.box(c, -6.9, -5.0, j * 0.45, j * 0.45 + 0.45, 3 + j * 0.6, 17, (170, 130, 90))   # bleachers
def ball(c, t):
    ep = E(); X = -2.5 + 0.9 * t; z = 9.0; p = ep.proj(X, 0.25, z); k = S.ppm(z); r = 0.25 * k
    S.shadow(c, X, z, 0.3, 0.3)
    c.ell(p[0], p[1], r, r, (230, 110, 40), 3); a = t * 3.6
    c.line([(p[0] + math.cos(a) * r, p[1] + math.sin(a) * r), (p[0] - math.cos(a) * r, p[1] - math.sin(a) * r)], 2)
    c.d.arc([P(p[0] - r * 0.6, p[1] - r), P(p[0] + r * 0.6, p[1] + r)], math.degrees(a), math.degrees(a) + 180, fill=INK, width=2 * SS)
def cafeteria(c):
    ep = E(); ep.room(c, (236, 226, 200), (200, 200, 196), (240, 238, 232), Wd=6, Zb=16)
    rr = random.Random(2)
    for z in (4.0, 7.0, 10.0, 13.0):
        for x in (-3.2, 0.0, 3.2):
            ep.box(c, x - 1.1, x + 1.1, 0.0, 0.74, z - 0.5, z + 0.5, (230, 232, 236))
            for j in range(2):
                tx = x - 0.5 + j * 1.0; p = ep.proj(tx, 0.76, z - 0.1); k = S.ppm(z)
                c.d.rectangle([P(p[0] - 0.22 * k, p[1] - 0.06 * k), P(p[0] + 0.22 * k, p[1] + 0.04 * k)], fill=rr.choice([(200, 90, 80), (90, 140, 200), (240, 200, 90)]), outline=INK, width=2 * SS)
                c.ell(p[0] - 0.06 * k, p[1] - 0.02 * k, 0.07 * k, 0.03 * k, (250, 240, 210), 1)
    ep.box(c, -5.9, -3.8, 0, 0.95, 1.5, 15.5, (180, 186, 194))   # serving counter
    ep.box(c, -5.6, -4.6, 1.3, 1.9, 9.6, 10.2, (220, 220, 226))   # microwave on the counter
def microwave(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(200, 204, 210)); c.d.rectangle([P(0, 860), P(W, H)], fill=(180, 186, 194))
    c.d.rounded_rectangle([P(260, 180), P(1660, 880)], radius=30 * SS, fill=(230, 230, 234), outline=INK, width=8 * SS)
    c.d.rounded_rectangle([P(330, 250), P(1260, 810)], radius=20 * SS, fill=(255, 200, 110), outline=INK, width=6 * SS)
    c.d.ellipse([P(470, 600), P(1120, 760)], fill=(236, 236, 240), outline=INK, width=5 * SS)   # turntable plate
    a = t * 1.6; cx, cy = 795, 640   # lunch box spinning
    pts = [(cx + math.cos(a + j * math.pi / 2) * 190, cy + math.sin(a + j * math.pi / 2) * 50 - 80) for j in range(4)]
    bot = [(x, y + 100) for x, y in pts]
    vis = sorted(range(4), key=lambda j: -pts[j][1])
    c.poly([pts[0], pts[1], pts[2], pts[3]], (90, 160, 210), 5)
    for j in range(4):
        j2 = (j + 1) % 4
        if pts[j][1] + pts[j2][1] > 2 * (cy - 80): c.poly([pts[j], pts[j2], bot[j2], bot[j]], (60, 120, 170), 5)
    for k_ in range(3):   # steam
        y = 520 - ((t * 60 + k_ * 50) % 150); c.ell(cx - 60 + k_ * 60, y, 22, 30, (255, 255, 255), 0)
    c.d.rectangle([P(1320, 270), P(1600, 380)], fill=(30, 40, 30), outline=INK, width=5 * SS)
    sec = max(0, 47 - int(t)); c.d.text(P(1460, 325), f"0:{sec:02d}", font=E().FONTB(80 * SS), fill=(120, 255, 140), anchor="mm")
    for j in range(9): c.ell(1400 + (j % 3) * 100, 470 + (j // 3) * 100, 32, 32, (210, 210, 216), 4)
    c.d.ellipse([P(330, 250), P(1260, 810)], fill=(255, 220, 150, 40))
def office(c):
    ep = E(); ep.room(c, (190, 200, 186), (150, 110, 80), (230, 232, 226), Wd=3.2, Zb=6.5, windows="none", plank=True)
    ep.quad(c, [(-1.6, 2.6, 6.48), (1.6, 2.6, 6.48), (1.6, 1.2, 6.48), (-1.6, 1.2, 6.48)], (150, 200, 235), 4)
    for x in (-2.9, 2.2): ep.box(c, x, x + 0.7, 0, 2.2, 5.2, 6.4, (120, 84, 56))
    ep.box(c, -1.3, 1.3, 0, 0.78, 3.6, 4.6, (120, 84, 56))
    p = ep.proj(0, 0.8, 3.6); k = S.ppm(3.6)
    c.d.rectangle([P(p[0] - 0.35 * k, p[1] - 0.14 * k), P(p[0] + 0.35 * k, p[1])], fill=(210, 180, 90), outline=INK, width=3 * SS)
    c.d.text(P(p[0], p[1] - 0.07 * k), "PRINCIPAL", font=E().FONTB(0.08 * k * SS), fill=INK, anchor="mm")
    for j in range(5): q = ep.proj(-0.9 + j * 0.08, 0.8 + j * 0.02, 4.0); c.d.rectangle([P(q[0] - 0.2 * k, q[1] - 0.03 * k), P(q[0] + 0.2 * k, q[1])], fill=(250, 250, 246), outline=INK, width=2 * SS)
def office_anim(c, t):
    ep = E(); m = ep.proj(0.8, 0.8, 4.0); k = S.ppm(4.0)
    c.d.rounded_rectangle([P(m[0] - 0.09 * k, m[1] - 0.22 * k), P(m[0] + 0.09 * k, m[1])], radius=6 * SS, fill=(230, 80, 70), outline=INK, width=3 * SS)
    for j in range(3):   # coffee still steaming
        u = (t * 0.6 + j / 3) % 1; c.ell(m[0] + math.sin(u * 6 + j) * 0.04 * k, m[1] - 0.25 * k - u * 0.45 * k, 0.03 * k * (1 + u), 0.05 * k * (1 + u), (255, 255, 255, int(200 * (1 - u))), 0)
    a = 0.5 * math.sin(t * 0.9)   # the empty chair still turning slowly
    ch = ep.proj(0, 0.5, 5.0); kc = S.ppm(5.0); w_ = 0.5 * kc * abs(math.cos(a)) + 0.12 * kc
    c.d.rounded_rectangle([P(ch[0] - w_, ch[1] - 0.6 * kc), P(ch[0] + w_, ch[1] + 0.1 * kc)], radius=8 * SS, fill=(40, 40, 50), outline=INK, width=3 * SS)
def exhaust_cars(c, t):
    """three abandoned cars close up, idling: they shake and puff exhaust"""
    for X, Z, col, front in ((-2.3, 6.5, (190, 60, 50), False), (2.4, 11.0, (225, 225, 230), True), (-2.4, 16.0, (70, 110, 180), False)):
        jx = 0.012 * math.sin(t * 40 + Z)
        S.car(c, X + jx, Z, col, front)
        if not front:
            for j in range(4):
                u = (t * 0.9 + j / 4) % 1; p = S.proj(X + 0.7 + u * 0.8, 0.35 + u * 0.4, Z - 2.1); k = S.ppm(Z - 2.1)
                c.d.ellipse([P(p[0] - (0.1 + 0.3 * u) * k, p[1] - (0.08 + 0.2 * u) * k), P(p[0] + (0.1 + 0.3 * u) * k, p[1] + (0.08 + 0.2 * u) * k)], fill=(225, 225, 230, int(170 * (1 - u))))
def lamps_on(c, t, delay=0.0):
    """streetlights flicker on, far ones first"""
    for Z in [z for z in range(9, 170, 18)][::-1]:
        for sg in (-1, 1):
            X = sg * 5.6; arm = S.proj(X - math.copysign(1.3, X), 6.2, Z); k = S.ppm(Z); r = max(2.5, k * 0.28)
            t_on = delay + (170 - Z) / 170 * 1.6 + (0.1 if sg > 0 else 0)
            on = t > t_on and not (t_on < t < t_on + 0.25 and int(t * 30) % 2)
            if on:
                c.ell(arm[0], arm[1] + r * 0.4, r, r * 0.55, (255, 238, 186), 0)
                c.d.ellipse([P(arm[0] - r * 4, arm[1] - r * 2), P(arm[0] + r * 4, arm[1] + r * 4)], fill=(255, 220, 150, 40))
                g = S.proj(X - math.copysign(1.3, X), 0, Z); c.d.ellipse([P(g[0] - r * 6, g[1] - r * 1.5), P(g[0] + r * 6, g[1] + r * 1.5)], fill=(255, 220, 150, 30))
def shop_signs(c, t):
    gr = E().gradient; gr(c, (50, 60, 120), (230, 150, 140), 0, 300)
    c.d.rectangle([P(0, 300), P(W, H)], fill=(120, 80, 70))
    signs = [("PIZZA", (255, 90, 70), 160, 0.2), ("OPEN", (90, 230, 255), 760, 0.8), ("24/7", (255, 220, 80), 1340, 1.3)]
    for txt, col, x, ton in signs:
        c.d.rectangle([P(x, 470), P(x + 460, 980)], fill=(40, 46, 60), outline=INK, width=6 * SS)
        c.d.rectangle([P(x + 30, 560), P(x + 430, 940)], fill=(70, 90, 120))
        on = t > ton and not (ton < t < ton + 0.3 and int(t * 25) % 2)
        if on: c.d.rounded_rectangle([P(x - 20, 320), P(x + 480, 450)], radius=30 * SS, fill=mix(col, (255, 255, 255), 0.0) + (60,))
        c.d.text(P(x + 230, 385), txt, font=E().FONTB(110 * SS), fill=col if on else (70, 70, 80), anchor="mm")
        if on: c.d.rectangle([P(x + 30, 560), P(x + 430, 940)], fill=(255, 230, 170, 90))
    c.d.rectangle([P(0, 980), P(W, H)], fill=(150, 146, 140))
def traffic_close(c, t):
    E().gradient(c, (60, 80, 152), (255, 200, 150), 0, 700); c.d.rectangle([P(0, 700), P(W, H)], fill=(80, 80, 88))
    for j in range(6): c.d.rectangle([P(j * 340, 760), P(j * 340 + 180, 780)], fill=(230, 230, 220))
    S.car.__call__ if False else None
    c.d.rounded_rectangle([P(140, 640), P(980, 900)], radius=60 * SS, fill=(70, 110, 180), outline=INK, width=8 * SS)   # car waiting forever
    c.d.rounded_rectangle([P(260, 520), P(820, 680)], radius=50 * SS, fill=(130, 170, 210), outline=INK, width=7 * SS)
    for x in (300, 820): c.ell(x, 910, 75, 75, (40, 40, 44), 7)
    c.limb([(1380, H), (1380, 430)], 34, (40, 44, 52), 6)
    c.d.rounded_rectangle([P(1260, 60), P(1500, 520)], radius=30 * SS, fill=(40, 44, 52), outline=INK, width=8 * SS)
    ph = (t / 1.4) % 3; cur = 0 if ph < 1 else (2 if ph < 2.7 else 1)
    for j, col in enumerate(((235, 60, 50), (250, 190, 50), (60, 220, 110))):
        on = j == cur; cy = 150 + j * 140
        c.ell(1380, cy, 55, 55, col if on else shade(col, 0.3), 5)
        if on: c.d.ellipse([P(1380 - 150, cy - 150), P(1380 + 150, cy + 150)], fill=col + (60,))
def beds(c, t, eyes_open=True):
    """both of you in two beds in the furniture store: blanket first, then the head on the pillow so faces always show"""
    ep = E()
    for x, z, who_ in ((2.4, 6.5, ep.MAYA), (-2.4, 3.8, ep.YOU)):
        breathe = 0.02 * math.sin(t * 1.8 + x)
        ep.box(c, x - 0.9, x + 0.9, 0.62, 0.7 + breathe, z - 0.95, z + 0.45, mix(who_["top"], (255, 255, 255), 0.4))
        k = S.ppm(z + 0.75); p = ep.proj(x, 0.82, z + 0.75); hr = 0.2 * k
        c.ell(p[0], p[1] + hr * 0.5, hr * 1.6, hr * 0.6, (250, 250, 252), 2)   # pillow
        S.face(c, p[0], p[1] - hr * 0.1, hr, max(1, S.lw(z) * 0.8), (0, -0.8), "calm", who_.get("hair", "short"), who_.get("hcol", (30, 28, 34)), blink=not eyes_open or ((t + x) % 3.3) < 0.12)
def price_tag(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(40, 40, 52)); c.d.rectangle([P(0, 700), P(W, H)], fill=(244, 244, 248))
    c.d.rectangle([P(0, 640), P(W, 700)], fill=(120, 84, 56))
    a = 0.12 * math.sin(t * 2.2); ox, oy = 960, 560
    c.line([(ox - 300, 660), (ox, oy)], 4, (200, 200, 200))
    pts = [(-200, -20), (200, -20), (230, 220), (-170, 230)]
    rot = lambda x, y: (ox + x * math.cos(a) - y * math.sin(a), oy + 40 + x * math.sin(a) + y * math.cos(a))
    c.poly([rot(*q) for q in pts], (255, 236, 120), 6)
    tx, ty = rot(20, 110); c.d.text(P(tx, ty), "$1,299", font=E().FONTB(110 * SS), fill=INK, anchor="mm")
    hx, hy = rot(-150, 10); c.ell(hx, hy, 16, 16, (40, 40, 52), 3)
