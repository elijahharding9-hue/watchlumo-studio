"""World-space interiors for Last Person Pt1 (replaces the flat insert cards). Same perspective/outline look as the street."""
import math, random
import numpy as np
import style_hh as S
import ep1
from ep1 import C, P, INK, box, quad, proj, room, LOCK, figure, who, YOU, mix, shade, FONTB
W, H, SS = 1920, 1080, 2
def glow(c, p, r, col, a=50): c.d.ellipse([P(p[0] - r, p[1] - r * 0.8), P(p[0] + r, p[1] + r * 0.8)], fill=col + (a,))
def lamp_pool(c, x, z, col=(255, 230, 170), a=40):   # warm light pool on the floor
    p = proj(x, 0, z); k = S.ppm(z); c.d.ellipse([P(p[0] - 1.6 * k, p[1] - 0.5 * k), P(p[0] + 1.6 * k, p[1] + 0.5 * k)], fill=col + (a,))
def text_at(c, x, y, z, txt, size, col):
    p = proj(x, y, z); c.d.text(P(*p), txt, font=FONTB(max(8, size * S.ppm(z) * SS)), fill=col, anchor="mm")
# ---------------------------------------------------------------- house front (exterior porch), door swings open
def house_front(c, low=False):
    LOCK[0] = (700 if low else 560, 900, 0.7 if low else 1.5, 0.0); ep1.cam(*LOCK[0])
    ep1.sky(c, "day", LOCK[0][0])
    quad(c, [(-30, 0, 1.0), (30, 0, 1.0), (30, 0, 60), (-30, 0, 60)], (110, 150, 90))
    quad(c, [(-0.9, 0.01, 1.0), (0.9, 0.01, 1.0), (0.9, 0.01, 6.0), (-0.9, 0.01, 6.0)], (196, 190, 180))   # path
    quad(c, [(-6, 4.6, 6.0), (6, 4.6, 6.0), (6, 0, 6.0), (-6, 0, 6.0)], (230, 220, 196), 4)   # facade
    c.poly([proj(-6.6, 4.6, 6.0), proj(6.6, 4.6, 6.0), proj(0, 7.4, 6.0)], (150, 70, 60), 4)   # roof
    for x in (-3.6, 3.6):
        quad(c, [(x - 0.9, 3.4, 5.99), (x + 0.9, 3.4, 5.99), (x + 0.9, 1.8, 5.99), (x - 0.9, 1.8, 5.99)], (150, 196, 225), 4)
        c.line([proj(x, 3.4, 5.98), proj(x, 1.8, 5.98)], 3); c.line([proj(x - 0.9, 2.6, 5.98), proj(x + 0.9, 2.6, 5.98)], 3)
    quad(c, [(-0.6, 2.2, 5.98), (0.6, 2.2, 5.98), (0.6, 0, 5.98), (-0.6, 0, 5.98)], (255, 236, 180), 4)   # lit doorway behind the door
    box(c, -1.0, 1.0, 0, 0.18, 5.3, 6.0, (200, 196, 190))   # step
    for x in (-2.0, 2.0):
        for j in range(3): p = proj(x + (j - 1) * 0.35, 0.45, 5.7); k = S.ppm(5.7); c.ell(p[0], p[1], 0.35 * k, 0.3 * k, (80, 140, 70), 2)
    quad(c, [(1.0, 0.95, 5.97), (1.3, 0.95, 5.97), (1.3, 0.75, 5.97), (1.0, 0.75, 5.97)], (60, 60, 66), 2)   # letterbox
def house_door(c, t, open_from=0.3):
    a = min(1.0, max(0.0, (t - open_from) * 0.7)) * 1.2   # radians, hinged on the left, opening inwards
    x1 = -0.6 + 1.2 * math.cos(a); z1 = 5.98 + 1.2 * math.sin(a)
    quad(c, [(-0.6, 2.2, 5.98), (x1, 2.2, z1), (x1, 0, z1), (-0.6, 0, 5.98)], (120, 50, 40), 4)
    kx = -0.6 + 1.05 * math.cos(a); kz = 5.98 + 1.05 * math.sin(a); p = proj(kx, 1.0, kz); c.ell(p[0], p[1], 0.04 * S.ppm(kz), 0.04 * S.ppm(kz), (230, 190, 90), 2)
    p = proj(0, 0.01, 5.9); k = S.ppm(5.9); c.d.polygon([P(*proj(-0.6, 0.01, 5.98)), P(*proj(x1, 0.01, z1)), P(*proj(1.4, 0.01, 3.6)), P(*proj(-1.4, 0.01, 3.6))], fill=(255, 230, 160, int(70 * min(1, a))))
# ---------------------------------------------------------------- inside the house
def hall_keys(c):
    LOCK[0] = (620, 900, 1.3, 0.0); room(c, (226, 214, 190), (150, 110, 80), (236, 232, 222), Wd=2.6, Zb=7, windows="none", lights=False, plank=True)
    box(c, -1.2, 0.6, 0, 0.82, 2.2, 2.75, (130, 92, 60))   # side table close to camera
    p = proj(-0.3, 0.84, 2.45); k = S.ppm(2.45)
    c.d.ellipse([P(p[0] - 0.25 * k, p[1] - 0.06 * k), P(p[0] + 0.25 * k, p[1] + 0.06 * k)], fill=(230, 230, 236), outline=INK, width=4 * SS)   # bowl
    quad(c, [(-2.59, 2.2, 3.2), (-2.59, 2.2, 4.0), (-2.59, 1.4, 4.0), (-2.59, 1.4, 3.2)], (120, 170, 210), 4)   # family photo on the wall
    quad(c, [(-0.5, 2.1, 6.98), (0.5, 2.1, 6.98), (0.5, 0, 6.98), (-0.5, 0, 6.98)], (120, 50, 40), 4)   # door at the end (we came in)
    quad(c, [(2.59, 2.3, 2.5), (2.59, 2.3, 4.5), (2.59, 0, 4.5), (2.59, 0, 2.5)], (250, 220, 160), 3)   # doorway to the living room, TV light
    c.d.polygon([P(*proj(2.59, 0.01, 2.5)), P(*proj(2.59, 0.01, 4.5)), P(*proj(0.8, 0.01, 4.5)), P(*proj(0.8, 0.01, 2.5))], fill=(140, 180, 255, 40))
def keys_anim(c, t):
    p = proj(-0.3, 0.88, 2.45); k = S.ppm(2.45); sw = 0.03 * k * math.sin(t * 2.4)
    c.d.ellipse([P(p[0] - 0.06 * k + sw, p[1] - 0.06 * k), P(p[0] + 0.06 * k + sw, p[1] + 0.06 * k)], outline=(200, 200, 210), width=max(2, int(0.015 * k * SS)))
    for ang in (-0.4, 0.3): c.limb([(p[0] + sw, p[1]), (p[0] + sw + math.cos(ang) * 0.16 * k, p[1] + math.sin(ang) * 0.06 * k)], 0.025 * k, (210, 190, 120), 2)
    c.d.rounded_rectangle([P(p[0] + 0.08 * k + sw, p[1] - 0.02 * k), P(p[0] + 0.18 * k + sw, p[1] + 0.03 * k)], radius=4 * SS, fill=(220, 60, 70), outline=INK, width=2 * SS)
def lounge(c):
    LOCK[0] = (560, 900, 1.5, 0.0); room(c, (210, 196, 220), (150, 120, 90), (230, 226, 236), Wd=3.0, Zb=7, windows="none", lights=False, plank=True)
    box(c, -1.4, 1.4, 0.5, 1.9, 6.85, 6.98, (20, 20, 26))   # TV on the back wall
    box(c, -1.6, 1.6, 0, 0.5, 6.3, 6.9, (120, 84, 56))
    box(c, -1.8, 1.8, 0, 0.45, 3.4, 4.3, (90, 110, 160)); box(c, -1.8, 1.8, 0.45, 1.0, 4.1, 4.3, (90, 110, 160))   # sofa, back to us
    for x in (-1.9, 1.9): box(c, x - 0.15, x + 0.15, 0, 0.7, 3.4, 4.3, (80, 100, 150))
    box(c, -0.6, 0.6, 0, 0.42, 5.0, 5.6, (130, 92, 60))   # coffee table
    box(c, 2.2, 2.6, 0, 1.5, 6.2, 6.6, (120, 84, 56)); p = proj(2.4, 1.7, 6.4); c.ell(p[0], p[1], 0.25 * S.ppm(6.4), 0.2 * S.ppm(6.4), (255, 230, 170), 3)   # lamp
def tv_anim(c, t):
    fl = 0.8 + 0.2 * math.sin(t * 17) * math.sin(t * 5)
    quad(c, [(-1.3, 1.85, 6.84), (1.3, 1.85, 6.84), (1.3, 0.55, 6.84), (-1.3, 0.55, 6.84)], mix((60, 120, 200), (255, 255, 255), 0.25 * fl), 2)
    quad(c, [(-1.3, 0.85, 6.83), (1.3, 0.85, 6.83), (1.3, 0.55, 6.83), (-1.3, 0.55, 6.83)], (200, 40, 40), 0)
    text_at(c, 0, 0.7, 6.82, "BREAKING: NO SIGNAL", 0.14, (255, 255, 255))
    p = proj(0, 1.2, 6.8); glow(c, p, 3.2 * S.ppm(6.8), (140, 180, 255), int(30 * fl))
    m = proj(0.3, 0.44, 5.3); k = S.ppm(5.3)   # mug on the coffee table, still steaming
    c.d.rounded_rectangle([P(m[0] - 0.06 * k, m[1] - 0.12 * k), P(m[0] + 0.06 * k, m[1])], radius=3 * SS, fill=(240, 240, 236), outline=INK, width=2 * SS)
    for j in range(3): u = (t * 0.6 + j / 3) % 1; c.ell(m[0] + math.sin(u * 6) * 0.03 * k, m[1] - 0.15 * k - u * 0.35 * k, 0.02 * k * (1 + u), 0.03 * k * (1 + u), (255, 255, 255, int(170 * (1 - u))), 0)
# ---------------------------------------------------------------- police station
def police_out(c):
    LOCK[0] = (760, 900, 0.6, 0.0); ep1.cam(*LOCK[0]); ep1.sky(c, "day", 760)
    quad(c, [(-30, 0, 1.0), (30, 0, 1.0), (30, 0, 60), (-30, 0, 60)], (170, 176, 190))
    quad(c, [(-7, 7.5, 9.0), (7, 7.5, 9.0), (7, 0, 9.0), (-7, 0, 9.0)], (196, 200, 210), 4)
    for j in range(4): box(c, -2.5 - j * 0.0, 2.5, 0, 0.2 * (4 - j), 7.4 + j * 0.4, 9.0, (210, 210, 214))   # steps
    quad(c, [(-3.0, 6.6, 8.98), (3.0, 6.6, 8.98), (3.0, 5.4, 8.98), (-3.0, 5.4, 8.98)], (30, 50, 110), 4); text_at(c, 0, 6.0, 8.95, "POLICE", 0.9, (255, 255, 255))
    quad(c, [(-1.3, 3.0, 8.97), (1.3, 3.0, 8.97), (1.3, 0.8, 8.97), (-1.3, 0.8, 8.97)], (60, 80, 120), 4); c.line([proj(0, 3.0, 8.96), proj(0, 0.8, 8.96)], 4)
    for x in (-5.0, -3.5, 3.5, 5.0): quad(c, [(x - 0.5, 4.6, 8.98), (x + 0.5, 4.6, 8.98), (x + 0.5, 3.2, 8.98), (x - 0.5, 3.2, 8.98)], (150, 190, 220), 3)
def police_lamp(c, t):
    on = int(t * 4) % 2; p = proj(0, 3.5, 8.95); k = S.ppm(8.95); c.ell(p[0], p[1], 0.3 * k, 0.3 * k, (80, 140, 255) if on else (40, 60, 120), 3)
    if on: glow(c, p, 1.3 * k, (80, 140, 255), 60)
def desk_room(c):
    LOCK[0] = (560, 900, 1.5, 0.0); room(c, (200, 206, 214), (160, 160, 168), (226, 228, 232), Wd=3.0, Zb=8, windows="none")
    quad(c, [(-1.5, 2.9, 7.98), (1.5, 2.9, 7.98), (1.5, 2.4, 7.98), (-1.5, 2.4, 7.98)], (30, 50, 110), 3); text_at(c, 0, 2.65, 7.95, "FRONT DESK", 0.28, (255, 255, 255))
    box(c, -2.0, 2.0, 0, 1.05, 5.0, 5.6, (120, 84, 56))   # counter
    box(c, -1.4, -0.6, 1.05, 1.6, 5.3, 5.45, (30, 30, 36)); quad(c, [(-1.35, 1.55, 5.29), (-0.65, 1.55, 5.29), (-0.65, 1.1, 5.29), (-1.35, 1.1, 5.29)], (80, 160, 200))   # monitor
    box(c, 0.9, 1.2, 1.05, 1.5, 5.1, 5.25, (30, 30, 34))   # radio on the counter
    p = proj(1.6, 1.1, 5.1); k = S.ppm(5.1); c.ell(p[0], p[1], 0.08 * k, 0.03 * k, (220, 190, 90), 2)   # bell
    for x in (-2.95, 2.95): quad(c, [(x, 2.0, 2.0), (x, 2.0, 3.4), (x, 0.9, 3.4), (x, 0.9, 2.0)], (240, 240, 230), 2)   # notice boards
    quad(c, [(-2.95, 1.9, 2.1), (-2.95, 1.9, 2.6), (-2.95, 1.2, 2.6), (-2.95, 1.2, 2.1)], (255, 255, 255), 1)
def desk_anim(c, t):
    a = 0.6 * math.sin(t * 0.8); x0 = 0.0
    box(c, x0 - 0.3 * abs(math.cos(a)) - 0.05, x0 + 0.3 * abs(math.cos(a)) + 0.05, 0.5, 1.4, 6.2, 6.35, (40, 40, 50))   # empty chair still turning behind the counter
    on = int(t * 5) % 2; p = proj(1.05, 1.45, 5.09); k = S.ppm(5.09); c.ell(p[0], p[1], 0.03 * k, 0.03 * k, (255, 60, 50) if on else (100, 30, 30), 1)
    for j in range(6):
        r = (0.1 + ((t * 0.6 + j * 0.15) % 0.9)) * k; c.d.arc([P(p[0] - r, p[1] - r), P(p[0] + r, p[1] + r)], 290, 360, fill=(80, 80, 96, max(0, 220 - int(r / k * 240))), width=3 * SS)
def cell_block(c):
    LOCK[0] = (540, 900, 1.5, 0.0); room(c, (170, 176, 170), (120, 124, 130), (200, 204, 200), Wd=1.4, Zb=14, windows="none")
    for z0 in np.arange(1.6, 13, 2.4):
        for sx in (-1, 1):
            x = sx * 1.39
            quad(c, [(x, 2.4, z0), (x, 2.4, z0 + 2.2), (x, 0, z0 + 2.2), (x, 0, z0)], (70, 74, 70), 2)   # cell (dark)
            for j in range(3): b = z0 + 0.2 + j * 0.35; c.line([proj(x, 2.4, b), proj(x, 0, b)], max(1, S.ppm(b) * 0.03), (160, 166, 176))   # fixed bars
            ox = x - sx * 1.0   # barred door swung open into the corridor
            for j in range(4): q = 0.15 + j * 0.25; c.line([proj(x - sx * q, 2.3, z0 + 1.25), proj(x - sx * q, 0.05, z0 + 1.25)], max(1, S.ppm(z0 + 1.2) * 0.03), (180, 186, 196))
            c.line([proj(x, 2.3, z0 + 1.25), proj(ox, 2.3, z0 + 1.25)], max(1, S.ppm(z0 + 1.2) * 0.03), (180, 186, 196))
    for z in np.arange(2.5, 14, 2.5):
        p = proj(0, 3.19, z); c.ell(p[0], p[1], 0.2 * S.ppm(z), 0.08 * S.ppm(z), (250, 250, 220), 1); lamp_pool(c, 0, z, (255, 250, 220), 30)
# ---------------------------------------------------------------- hotel
def lobby_room(c):
    LOCK[0] = (600, 900, 1.5, 0.0); room(c, (236, 222, 190), (240, 236, 228), (246, 240, 226), Wd=4.0, Hc=5.0, Zb=12, windows="none", lights=False)
    for z in np.arange(2.0, 12, 1.4): c.line([proj(-4, 0.01, z), proj(4, 0.01, z)], 1, (210, 200, 186))
    for x in (-2.6, 2.6):
        for z in (4.0, 8.0): box(c, x - 0.3, x + 0.3, 0, 5.0, z - 0.3, z + 0.3, (250, 246, 236))   # columns
    box(c, -1.8, 1.8, 0, 1.1, 10.4, 11.0, (120, 84, 56)); text_at(c, 0, 0.6, 10.38, "RECEPTION", 0.35, (230, 196, 100))
    quad(c, [(-1.5, 0.01, 3.0), (1.5, 0.01, 3.0), (1.5, 0.01, 10.3), (-1.5, 0.01, 10.3)], (150, 30, 50))   # red carpet
def chandelier(c, t):
    for z in (5.5, 9.5):
        p = proj(0, 4.2, z); k = S.ppm(z); c.line([proj(0, 5.0, z), p], 2, (210, 180, 90))
        c.d.ellipse([P(p[0] - 0.8 * k, p[1] - 0.12 * k), P(p[0] + 0.8 * k, p[1] + 0.12 * k)], fill=(230, 196, 100), outline=INK, width=3 * SS)
        for j in range(7): x = p[0] - 0.7 * k + j * 0.233 * k; g = 0.7 + 0.3 * math.sin(t * 6 + j); c.ell(x, p[1] + 0.2 * k, 0.05 * k, 0.08 * k, mix((255, 230, 150), (255, 255, 230), g), 1)
        glow(c, p, 2.2 * k, (255, 230, 160), 35); lamp_pool(c, 0, z, (255, 230, 160), 35)
def suite(c, morning=False):
    LOCK[0] = (520, 900, 1.6, 0.0); room(c, (60, 50, 70) if not morning else (236, 214, 190), (90, 70, 60), (50, 44, 56) if not morning else (240, 230, 214), Wd=3.2, Zb=7, windows="none", lights=False, plank=True)
    quad(c, [(-3.19, 2.6, 2.0), (-3.19, 2.6, 5.5), (-3.19, 0.8, 5.5), (-3.19, 0.8, 2.0)], (250, 230, 190) if morning else (20, 26, 60), 4)   # big window
    if not morning:
        rr = random.Random(2)
        for k in range(60): z = rr.uniform(2.1, 5.4); y = rr.uniform(0.85, 2.0); p = proj(-3.18, y, z); c.d.rectangle([P(p[0] - 2, p[1] - 2), P(p[0] + 2, p[1] + 2)], fill=(255, 220, 140))
    else: c.d.polygon([P(*proj(-3.19, 2.6, 2.0)), P(*proj(-3.19, 2.6, 5.5)), P(*proj(0.5, 0, 6.5)), P(*proj(0.5, 0, 3.0))], fill=(255, 240, 200, 60))
    box(c, -2.0, 2.0, 0, 2.2, 6.6, 6.9, (200, 170, 90))   # gold headboard
    box(c, -2.0, 2.0, 0, 0.55, 4.0, 6.6, (250, 250, 252)); box(c, -2.0, 2.0, 0.55, 0.62, 4.0, 5.6, (150, 30, 50))   # giant bed + red throw
    for x in (-1.0, 1.0): box(c, x - 0.7, x + 0.7, 0.55, 0.8, 6.0, 6.5, (255, 255, 255))
    for x in (-2.6, 2.6): box(c, x - 0.3, x + 0.3, 0, 0.6, 6.0, 6.6, (120, 84, 56)); p = proj(x, 0.9, 6.3); c.ell(p[0], p[1], 0.22 * S.ppm(6.3), 0.18 * S.ppm(6.3), (255, 230, 170), 2)
def you_in_bed(c, t, eyes_open=True, bounce=0.0):
    k = S.ppm(6.2); j = bounce
    p = proj(0, 0.95 + j, 6.15); hr = 0.26 * k
    box(c, -0.7, 0.7, 0.6, 0.78 + j, 4.6, 6.0, mix((38, 156, 158), (255, 255, 255), 0.3))   # body under the duvet
    S.face(c, p[0], p[1], hr, max(1, S.lw(6) * 0.9), (0, -0.4), "happy" if bounce else "calm", "short", (30, 28, 34), blink=not eyes_open)
def checkout_lane(c):
    LOCK[0] = (560, 900, 1.5, 0.0); ep1.supermarket(c)
    box(c, -0.5, 2.0, 0, 0.9, 3.5, 4.3, (200, 204, 210)); box(c, 1.4, 1.9, 0.9, 1.5, 3.6, 4.0, (30, 30, 36))   # checkout + till
    quad(c, [(-0.3, 2.9, 3.7), (1.3, 2.9, 3.7), (1.3, 2.5, 3.7), (-0.3, 2.5, 3.7)], (220, 60, 50), 2); text_at(c, 0.5, 2.7, 3.68, "TILL 4", 0.22, (255, 255, 255))
def belt(c, t):
    for j in range(9):
        x = -0.4 + ((j * 0.2 + t * 0.4) % 1.75); c.line([proj(x, 0.91, 3.55), proj(x, 0.91, 4.25)], 2, (90, 90, 96))
    p = proj(1.65, 1.25, 3.59); c.d.text(P(*p), "0.00", font=FONTB(0.12 * S.ppm(3.6) * SS), fill=(80, 255, 140), anchor="mm")
def tub(c, p, k):   # ice cream tub in your hand, spoon in it
    c.d.rounded_rectangle([P(p[0] - 0.1 * k, p[1] - 0.2 * k), P(p[0] + 0.1 * k, p[1])], radius=int(0.02 * k * SS) + 1, fill=(250, 240, 220), outline=INK, width=3 * SS)
    c.ell(p[0], p[1] - 0.2 * k, 0.1 * k, 0.03 * k, (120, 70, 40), 2); c.limb([(p[0] + 0.02 * k, p[1] - 0.2 * k), (p[0] + 0.08 * k, p[1] - 0.34 * k)], 0.02 * k, (200, 200, 210), 2)
