"""Richer, reusable locations for WatchLumo videos (step 3 of the visual upgrade).
Every location fills 1080x1920, floor/ground line about y=1500, sized for characters at sc ~0.95
(adult ~85% of a door). Layers: back (sky/wall) -> mid (furniture) -> details -> soft light -> optional foreground.
loc(c, name, t=0) draws one; FG(c, name, t) draws its foreground layer (after characters)."""
import math, random
import cairocffi as cairo
from styles import Art, hexc, dark
import pieces as P
from bro import H_, OLC, rrect, text

W, H = 1080, 1920
GY = 1500

def grad(c, y0, y1, top, bot, x0=0, x1=W):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *H_(top)); g.add_color_stop_rgb(1, *H_(bot))
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(g); c.fill()

def soft_light(c, x, y, r, col=(1, 0.95, 0.8), a=0.25):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()

def vignette(c, a=0.22):
    g = cairo.RadialGradient(W / 2, H * 0.55, H * 0.35, W / 2, H * 0.55, H * 0.85)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.05, 0.04, 0.12, a)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()

def floor_shadow(c, x, y, w, a=0.18):
    c.save(); c.translate(x, y); c.scale(w, 22); c.arc(0, 0, 1, 0, 6.3); c.set_source_rgba(0, 0, 0, a); c.fill(); c.restore()

def skirting(c, y, col="#ffffff"):
    A = Art(c, 5, OLC); A.poly([(-10, y - 34), (W + 10, y - 34), (W + 10, y), (-10, y)], H_(col))

def rug(c, x, y, w, h, col="#7b5cff", col2="#ffd23f"):
    A = Art(c, 5, OLC); A.ell(x, y, w, h, H_(col)); A.ell(x, y, w * 0.72, h * 0.66, H_(col2), ol=False); A.ell(x, y, w * 0.45, h * 0.4, H_(col), ol=False)

def poster(c, x, y, w, h, col, title, sub="", tcol="#ffffff", rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    A = Art(c, 5, OLC); A.poly([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], H_(col))
    text(c, title, 0, -h * 0.05, w * 0.2, H_(tcol))
    if sub: text(c, sub, 0, h * 0.25, w * 0.13, H_("#ffd23f"))
    A.ell(0, -h / 2 + 8, 8, 8, H_("#e23b3b")); c.restore()

def fairy_lights(c, x0, x1, y, t, sag=60):
    c.set_source_rgb(*OLC); c.set_line_width(3); c.move_to(x0, y); c.curve_to(x0 + (x1 - x0) * 0.3, y + sag, x0 + (x1 - x0) * 0.7, y + sag, x1, y); c.stroke()
    cols = ["#ffd23f", "#ff6fb0", "#7fd3ff", "#8fe39a"]
    for i in range(12):
        u = (i + 0.5) / 12; bx = x0 + (x1 - x0) * u; by = y + sag * 4 * u * (1 - u) * 0.75 + 12
        tw = 0.6 + 0.4 * math.sin(t * 3 + i * 1.7)
        c.arc(bx, by, 22, 0, 6.3); c.set_source_rgba(*H_(cols[i % 4]), 0.25 * tw); c.fill()
        c.arc(bx, by, 9, 0, 6.3); c.set_source_rgb(*H_(cols[i % 4])); c.fill()

def clouds(c, t, y=300, n=4, seed=1, speed=12):
    rnd = random.Random(seed)
    for i in range(n):
        x = (rnd.uniform(0, W) + t * speed * rnd.uniform(0.6, 1.4)) % (W + 400) - 200; yy = y + rnd.uniform(-120, 160); s = rnd.uniform(0.7, 1.3)
        for dx, dy, r in ((0, 0, 70), (70, -30, 85), (150, 0, 70), (75, 20, 80)):
            c.arc(x + dx * s, yy + dy * s, r * s, 0, 6.3)
        c.set_source_rgb(1, 1, 1); c.fill()

def birds(c, t, n=3, y=420):
    c.set_source_rgb(*OLC); c.set_line_width(5); c.set_line_cap(1)
    for i in range(n):
        x = (200 + i * 160 + t * 60) % (W + 200) - 100; yy = y + i * 40 + 10 * math.sin(t * 3 + i); f = 14 * math.sin(t * 9 + i)
        c.move_to(x - 26, yy - f); c.curve_to(x - 14, yy - 10, x - 6, yy - 6, x, yy); c.curve_to(x + 6, yy - 6, x + 14, yy - 10, x + 26, yy - f); c.stroke()

def books(c, x, y, w, seed=3):
    rnd = random.Random(seed); A = Art(c, 4, OLC); xx = x
    cols = ["#e23b3b", "#2b7bd6", "#ffd23f", "#2bb5a5", "#7b5cff", "#ff8a1e"]
    while xx < x + w - 20:
        bw = rnd.uniform(18, 30); bh = rnd.uniform(70, 100)
        A.poly([(xx, y - bh), (xx + bw, y - bh), (xx + bw, y), (xx, y)], H_(rnd.choice(cols))); xx += bw + 2

# ------------------------------------------------------------------ locations
def bedroom2(c, t=0):
    P.wall(c, 0, 0, W, GY, "stripes", "#bfe3ff", "#aed8f8"); P.floor(c, 0, GY, W, H, "wood")
    skirting(c, GY)
    P.window(c, 820, 620, 1.5, "day", "#ffb020")
    soft_light(c, 820, 700, 700, (1, 0.97, 0.85), 0.28)
    fairy_lights(c, 40, 620, 330, t)
    poster(c, 220, 640, 230, 300, "#ff6fb0", "GAME", "ON", rot=-0.04); poster(c, 470, 560, 170, 220, "#2bb5a5", "GOAL!", rot=0.05)
    A = Art(c, 5, OLC); A.poly([(80, 880), (420, 880), (420, 905), (80, 905)], H_("#b07a45")); books(c, 95, 880, 300)
    rug(c, 560, 1700, 360, 90)
    floor_shadow(c, 240, GY + 50, 280); P.bed(c, 200, 1560, 1.6)
    floor_shadow(c, 920, GY + 40, 160); P.drawers(c, 920, 1540, 1.5, lamp=True)
    A.poly([(600, 1580), (700, 1560), (740, 1600), (640, 1620)], H_("#e23b3b")); A.poly([(620, 1600), (720, 1590), (730, 1625), (610, 1630)], H_("#2b7bd6"))   # clothes pile
    vignette(c, 0.18)

def kitchen2(c, t=0):
    P.wall(c, 0, 0, W, GY, "paint", "#fff3d6")
    P.wall(c, 0, 880, W, 1180, "tiles", "#e9eef2")
    P.floor(c, 0, GY, W, H, "tiles", "#d9d2c3")
    P.window(c, 540, 520, 1.3, "day", "#2bb5a5")
    soft_light(c, 540, 600, 650, (1, 0.97, 0.85), 0.3)
    P.wall_clock(c, 200, 300, 1.3, 8, 15)
    A = Art(c, 5, OLC)
    A.poly([(780, 380), (1020, 380), (1020, 400), (780, 400)], H_("#b07a45"))
    for i, col in enumerate(("#e23b3b", "#2b7bd6", "#ffd23f")):     # hanging pans
        x = 820 + i * 80; A.limb([(x, 400), (x, 450)], 5, OLC); A.ell(x, 490, 34, 40, H_("#3a3f4f")); A.ell(x, 490, 22, 26, H_(col), ol=False)
    floor_shadow(c, 420, GY + 20, 420); P.kitchen_unit(c, 420, 1500, 1.7, width=600)
    floor_shadow(c, 930, GY + 20, 150); P.fridge(c, 930, 1500, 1.8)
    for (mx, my, col) in ((890, 1000, "#e23b3b"), (960, 1060, "#ffd23f"), (900, 1120, "#2bb5a5")): A.ell(mx, my, 16, 16, H_(col))
    A.poly([(870, 1150), (960, 1150), (960, 1260), (870, 1260)], H_("#ffffff"))      # drawing on the fridge
    A.ell(330, 1080, 70, 26, H_("#f4f5fa")); A.ell(300, 1050, 22, 22, H_("#e23b3b")); A.ell(340, 1045, 22, 22, H_("#ffd23f")); A.ell(370, 1055, 22, 22, H_("#8fe39a"))
    vignette(c, 0.16)

def classroom(c, t=0):
    P.wall(c, 0, 0, W, GY, "paint", "#e8f0d8"); P.floor(c, 0, GY, W, H, "tiles", "#c9d1c3"); skirting(c, GY, "#8fae7a")
    A = Art(c, 7, OLC)
    A.poly([(120, 330), (960, 330), (960, 860), (120, 860)], H_("#ffffff")); A.poly([(100, 860), (980, 860), (980, 890), (100, 890)], H_("#b9c2cb"))
    text(c, "WHAT IF...?", 540, 500, 110, H_("#2b7bd6")); text(c, "2 + 2 = 4", 380, 660, 64, H_("#e23b3b")); text(c, "HOMEWORK: p.42", 600, 790, 54, OLC)
    for i, col in enumerate(("#e23b3b", "#2b7bd6", "#2bb5a5")): A.limb([(800 + i * 40, 880), (830 + i * 40, 880)], 10, H_(col))
    P.wall_clock(c, 980, 220, 1.1, 10, 50)
    poster(c, 60, 1080, 100, 140, "#ffd23f", "ABC", tcol="#1d1b33"); poster(c, 1020, 1080, 100, 140, "#7b5cff", "123")
    for row, (yy, s_) in enumerate(((1560, 1.15), (1760, 1.4))):
        for col_ in range(3 if row == 0 else 2):
            x = 200 + col_ * 340 if row == 0 else 260 + col_ * 560
            floor_shadow(c, x, yy + 10, 150 * s_)
            P.chair(c, x, yy + 10, s_ * 0.9, "#2b7bd6"); P.table(c, x, yy, s_ * 0.7, "#e9d4a8", w=280, h=140)
            A2 = Art(c, 4, OLC); A2.poly([(x - 50 * s_, yy - 100 * s_), (x + 30 * s_, yy - 100 * s_), (x + 30 * s_, yy - 96 * s_), (x - 50 * s_, yy - 96 * s_)], H_("#ffffff"))
    vignette(c, 0.16)

def corridor(c, t=0):
    P.wall(c, 0, 0, W, GY, "paint", "#f3ead2"); P.floor(c, 0, GY, W, H, "tiles", "#cfc8b8")
    A = Art(c, 6, OLC)
    for i in range(3): P.ceiling_light(c, 180 + i * 360, 0, 1.2)
    cols = ["#2b7bd6", "#e23b3b", "#2b7bd6", "#2b7bd6", "#ffd23f", "#2b7bd6"]
    for i in range(6):                                                # lockers
        x = 40 + i * 120; A.poly([(x, 760), (x + 112, 760), (x + 112, GY), (x, GY)], H_(cols[i]))
        for v in range(4): A.limb([(x + 30, 800 + v * 14), (x + 82, 800 + v * 14)], 4, dark(H_(cols[i]), 0.7))
        A.poly([(x + 86, 1080), (x + 96, 1080), (x + 96, 1150), (x + 86, 1150)], H_("#b9c2cb"))
        text(c, str(101 + i), x + 56, 960, 34, (1, 1, 1))
    A.poly([(780, 560), (1060, 560), (1060, 820), (780, 820)], H_("#c98d4a"))     # noticeboard
    for (px, py, col, rot) in ((830, 620, "#ffffff", -0.1), (930, 640, "#ffd23f", 0.08), (860, 740, "#7fd3ff", 0.05), (990, 740, "#ff6fb0", -0.06)):
        c.save(); c.translate(px, py); c.rotate(rot); A.poly([(-40, -50), (40, -50), (40, 50), (-40, 50)], H_(col)); c.restore()
    P.door(c, 920, GY, 1.9, "#2bb5a5")
    A.poly([(-10, GY - 40), (W + 10, GY - 40), (W + 10, GY), (-10, GY)], H_("#8a8475"))
    soft_light(c, 540, 300, 900, (1, 1, 0.95), 0.18); vignette(c, 0.2)

def park(c, t=0):
    grad(c, 0, 1250, "#6ec3ff", "#d8f1ff")
    c.arc(880, 300, 110, 0, 6.3); c.set_source_rgb(*H_("#fff2a8")); c.fill(); soft_light(c, 880, 300, 400, (1, 0.95, 0.6), 0.35)
    clouds(c, t, 330, 4); birds(c, t)
    A = Art(c, 0, OLC)
    c.set_source_rgb(*H_("#8fd48a")); c.move_to(0, 1150); c.curve_to(300, 950, 600, 1050, W, 1000); c.line_to(W, 1300); c.line_to(0, 1300); c.fill()   # far hills
    c.set_source_rgb(*H_("#6cc070")); c.move_to(0, 1260); c.curve_to(350, 1120, 700, 1260, W, 1150); c.line_to(W, H); c.line_to(0, H); c.fill()
    for x, s_ in ((120, 1.4), (930, 1.7), (680, 1.0)): P.tree(c, x, 1300 if s_ < 1.2 else 1380, s_, "round")
    A2 = Art(c, 6, OLC); A2.ell(800, 1430, 240, 60, H_("#5ab7ff")); A2.ell(760, 1420, 100, 16, H_("#bfe9ff"), ol=False)       # pond
    c.set_source_rgb(*H_("#e8d9b4")); c.move_to(380, 1300); c.curve_to(300, 1500, 650, 1600, 560, H); c.line_to(860, H); c.curve_to(900, 1600, 560, 1500, 520, 1300); c.fill()  # path
    floor_shadow(c, 220, 1640, 160); P.bench(c, 220, 1640, 1.7)
    P.bush(c, 70, 1560, 1.4, flowers="#ff6fb0"); P.bush(c, 1010, 1600, 1.5, flowers="#ffd23f")
    kx = 300 + 30 * math.sin(t * 1.5); ky = 620 + 20 * math.sin(t * 2)                           # kite
    c.set_source_rgb(*OLC); c.set_line_width(2); c.move_to(kx, ky + 60); c.curve_to(kx - 40, ky + 400, kx + 60, ky + 700, kx - 20, 1100); c.stroke()
    A2.poly([(kx, ky - 70), (kx + 55, ky), (kx, ky + 70), (kx - 55, ky)], H_("#e23b3b")); A2.poly([(kx, ky - 70), (kx + 55, ky), (kx, ky)], H_("#ffd23f"), ol=False)

def high_street(c, t=0):
    grad(c, 0, 900, "#7fc8ff", "#cdeeff"); clouds(c, t, 250, 3, seed=4)
    names = [("CAFE", "#e2734a", ("#2bb5a5", "#ffffff")), ("TOYS", "#7b5cff", ("#ffd23f", "#e23b3b")), ("PIZZA", "#e23b3b", ("#e23b3b", "#ffffff"))]
    for i, (nm, col, aw) in enumerate(names): P.shop_front(c, 180 + i * 360, 1300, 1.25, nm, col, aw)
    P.road(c, 0, W, 1300, 1.6)
    for x in (60, 1020): P.street_light(c, x, 1420, 1.5)
    P.wheelie_bin(c, 960, 1440, 1.2); P.bench(c, 520, 1420, 1.3)
    A = Art(c, 4, OLC)
    for i in range(9):          # bunting
        x = 30 + i * 120; A.poly([(x, 160), (x + 100, 160), (x + 50, 230)], H_(["#e23b3b", "#ffd23f", "#2b7bd6"][i % 3]))
    c.set_source_rgb(*OLC); c.set_line_width(4); c.move_to(0, 160); c.line_to(W, 160); c.stroke()

def supermarket(c, t=0):
    P.wall(c, 0, 0, W, GY, "paint", "#f4f5fa"); P.floor(c, 0, GY, W, H, "tiles", "#e3e1da")
    A = Art(c, 6, OLC)
    A.poly([(0, 120), (W, 120), (W, 230), (0, 230)], H_("#2bb5a5")); text(c, "FRESHMART", 540, 205, 80, (1, 1, 1))
    for i in range(3): P.ceiling_light(c, 180 + i * 360, 230, 1.0)
    rnd = random.Random(7); cols = ["#e23b3b", "#ffd23f", "#2b7bd6", "#2bb5a5", "#ff8a1e", "#7b5cff", "#ff6fb0"]
    for side, x0 in ((-1, 0), (1, 620)):        # two shelf units
        A.poly([(x0, 520), (x0 + 460, 520), (x0 + 460, GY), (x0, GY)], H_("#d9dde3"))
        for sh in range(5):
            y = 640 + sh * 200
            A.poly([(x0, y), (x0 + 460, y), (x0 + 460, y + 18), (x0, y + 18)], H_("#9aa3ad"))
            xx = x0 + 14
            while xx < x0 + 440:
                bw = rnd.uniform(50, 80); bh = rnd.uniform(90, 150); col = rnd.choice(cols)
                A.poly([(xx, y - bh), (xx + bw, y - bh), (xx + bw, y), (xx, y)], H_(col)); A.ell(xx + bw / 2, y - bh * 0.55, bw * 0.28, bh * 0.16, H_("#ffffff"), ol=False)
                xx += bw + 6
            A.poly([(x0 + 180, y + 18), (x0 + 270, y + 18), (x0 + 270, y + 58), (x0 + 180, y + 58)], H_("#ffd23f")); text(c, f"£{rnd.randint(1, 4)}.99".replace("£", "$"), x0 + 225, y + 50, 30, OLC)
    A.poly([(470, 330), (610, 330), (610, 430), (470, 430)], H_("#ffd23f")); text(c, "AISLE 7", 540, 395, 36, OLC)
    floor_shadow(c, 900, GY + 120, 140)
    A.poly([(800, 1420), (1010, 1420), (980, 1560), (830, 1560)], H_("#b9c2cb"), smooth=False)       # trolley
    for i in range(5): A.limb([(815 + i * 40, 1430), (840 + i * 32, 1550)], 4, H_("#7a7f8c"))
    A.ell(850, 1600, 24, 24, OLC); A.ell(980, 1600, 24, 24, OLC)
    soft_light(c, 540, 300, 900, (1, 1, 0.95), 0.18); vignette(c, 0.16)

def beach(c, t=0):
    grad(c, 0, 1000, "#4fb3ff", "#bfe9ff")
    c.arc(820, 320, 120, 0, 6.3); c.set_source_rgb(*H_("#fff2a8")); c.fill(); soft_light(c, 820, 320, 500, (1, 0.95, 0.6), 0.35)
    clouds(c, t, 300, 3, seed=2, speed=8)
    grad(c, 1000, 1350, "#2b8fe0", "#4fc3e8")
    c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(8)
    for i in range(4):
        y = 1080 + i * 70; c.move_to(0, y)
        for x in range(0, W + 60, 60): c.line_to(x, y + 10 * math.sin(x / 50 + t * 2 + i))
        c.stroke()
    c.set_source_rgb(*H_("#f2d99a")); c.move_to(0, 1350); c.curve_to(300, 1320, 700, 1380, W, 1330); c.line_to(W, H); c.line_to(0, H); c.fill()
    c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(10); c.move_to(0, 1352)
    for x in range(0, W + 40, 40): c.line_to(x, 1352 + 8 * math.sin(x / 40 + t * 3))
    c.stroke()
    A = Art(c, 6, OLC)
    A.limb([(150, 1650), (190, 1000)], 14, H_("#b07a45"))      # palm-ish umbrella
    c.save(); c.translate(190, 1000); A.shape(lambda cc: (cc.move_to(-260, 80), cc.curve_to(-200, -120, 200, -120, 260, 80), cc.close_path()), H_("#e23b3b"))
    for i in range(3): A.shape(lambda cc, i=i: (cc.move_to(-160 + i * 160, 80), cc.curve_to(-140 + i * 160, -40, -100 + i * 160, -60, -80 + i * 160, 80), cc.close_path()), H_("#ffffff"))
    c.restore()
    floor_shadow(c, 380, 1720, 200); A.poly([(220, 1680), (560, 1650), (590, 1760), (240, 1790)], H_("#2bb5a5")); A.poly([(300, 1676), (360, 1671), (390, 1778), (330, 1784)], H_("#ffd23f"), ol=False)
    A.poly([(820, 1640), (900, 1640), (890, 1730), (830, 1730)], H_("#ff6fb0")); A.limb([(825, 1640), (860, 1590), (895, 1640)], 5, OLC)   # bucket
    c.save(); c.translate(960, 1560); A.ell(0, 0, 60, 34, H_("#ffffff")); A.poly([(-60, 0), (60, 0), (40, 60), (-40, 60)], H_("#ffd23f")); c.restore()

LOCS = dict(bedroom=bedroom2, kitchen=kitchen2, classroom=classroom, corridor=corridor, park=park, street=high_street, supermarket=supermarket, beach=beach)

def loc(c, name, t=0): LOCS[name](c, t)

# foreground layers (drawn after characters, for depth)
def FG(c, name, t=0):
    A = Art(c, 7, OLC)
    if name == "bedroom": P.plant(c, 1040, 1980, 2.2)
    elif name == "classroom": A.poly([(-20, 1820), (420, 1800), (440, H + 20), (-20, H + 20)], H_("#e9d4a8"))
    elif name == "park": P.bush(c, 1000, 2000, 2.4, flowers="#ff6fb0")
    elif name == "supermarket": pass
    elif name == "beach": A.ell(80, 1960, 160, 90, H_("#e8c97f"))
