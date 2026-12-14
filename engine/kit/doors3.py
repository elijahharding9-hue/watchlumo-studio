"""Doors v3 (new script): full-screen places, the kid DOING something in each.
python3 doors3.py board"""
import sys, math, random
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from bro import W, H, H_, OLC, ME, MUM, text, rrect, label, zoomto, back, ease, bubble
from styles import Art, dark
import pieces as P
from locations import loc, GY, grad, soft_light, clouds, birds, vignette, floor_shadow, skirting, rug
from anim import actor, shadow
from fx import react, sparkles, speedlines, outline_text, motion_lines, dust
from polish import floor_ao, new_layer, composite_chars, finish
from wardrobe import random_casual
from doors import hallway_home, everest, paris, japan, portal_door
from doors2 import safe_zoom, walker, front, backv, CLASSMATES
import side

# ---------------- new sets ----------------
def night_hallway(c, t=0):
    hallway_home(c, t)
    P.door(c, 560, GY, 2.15, "#2e6fe0", "closed")
    A = Art(c, 6, OLC); A.shape(lambda cc: rrect(cc, 430, 465, 690, 545, 16), H_("#ffd23f")); text(c, "JAKE'S ROOM", 560, 520, 34, OLC)
    P.floor_lamp(c, 940, GY, 1.6, on=True)
    c.set_source_rgba(0.06, 0.08, 0.26, 0.5); c.paint()                      # night-time
    soft_light(c, 940, GY - 520, 520, (1, 0.8, 0.45), 0.45)                  # warm lamp glow

def big_wave(c, t=0):
    grad(c, 0, 900, "#4fb3ff", "#d6f2ff"); c.arc(860, 260, 100, 0, 6.3); c.set_source_rgb(*H_("#fff2a8")); c.fill()
    clouds(c, t, 230, 3, seed=5, speed=10)
    grad(c, 800, H, "#2a8fe0", "#145a9e")
    A = Art(c, 8, OLC)
    # a Hawaiian island on the horizon with palm trees
    A.shape(lambda cc: (cc.move_to(620, 805), cc.curve_to(700, 700, 820, 660, 900, 700), cc.curve_to(980, 650, 1060, 700, 1120, 805), cc.close_path()), H_("#3fa35a"))
    A.shape(lambda cc: (cc.move_to(640, 805), cc.curve_to(800, 780, 1000, 780, 1120, 805), cc.close_path()), H_("#f2d99a"))
    for (px, ph) in ((760, 1.0), (840, 1.25), (960, 0.9)):
        A.limb([(px, 760), (px + 14, 760 - 110 * ph)], 9, H_("#8a5a2b"))
        for a in (-2.6, -2.0, -1.2, -0.5):
            A.limb([(px + 14, 760 - 110 * ph), (px + 14 + 60 * math.cos(a), 760 - 110 * ph + 40 * math.sin(a) + 20)], 12, H_("#2f9d4f"))
    sw = 20 * math.sin(t * 1.5)
    # the curling wave wall on the left
    A.shape(lambda cc: (cc.move_to(-50, H), cc.line_to(-50, 500), cc.curve_to(250 + sw, 380, 520 + sw, 520, 560 + sw, 760),
                        cc.curve_to(460 + sw, 640, 320, 700, 330, 900), cc.curve_to(360, 1300, 600, 1500, W + 50, 1550), cc.line_to(W + 50, H), cc.close_path()), H_("#2f9ce8"))
    A.shape(lambda cc: (cc.move_to(-50, 520), cc.curve_to(250 + sw, 400, 520 + sw, 540, 560 + sw, 760), cc.curve_to(500 + sw, 700, 420, 650, 330, 700),
                        cc.curve_to(200, 620, 80, 600, -50, 640), cc.close_path()), H_("#e9f8ff"))
    rnd = random.Random(int(t * 10))
    for i in range(40):     # spray
        x = 300 + rnd.uniform(0, 500); y = 500 + rnd.uniform(0, 400)
        c.arc(x, y, rnd.uniform(4, 12), 0, 6.3); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(6)
    for i in range(6):
        y = 1600 + i * 60; c.move_to(0, y)
        for x in range(0, W + 60, 60): c.line_to(x, y + 10 * math.sin(x / 70 + t * 2 + i))
        c.stroke()

def surfboard(c, x, y, s=1.0, ang=-0.12, col="#ffd23f"):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    A = Art(c, 7, OLC); A.ell(0, 0, 260, 42, H_(col)); A.limb([(-200, 0), (200, 0)], 10, H_("#e23b3b")); c.restore()
    c.set_source_rgba(1, 1, 1, 0.8)
    for i in range(10): c.arc(x - 250 * s + random.Random(i).uniform(-60, 0), y + 30 + random.Random(i + 9).uniform(-20, 20), 10, 0, 6.3); c.fill()

def snow_slope(c, t=0):
    grad(c, 0, H, "#5aa9ff", "#e6f4ff")
    A = Art(c, 7, OLC)
    A.poly([(-100, 900), (200, 380), (380, 600), (560, 260), (820, 640), (1200, 900)], H_("#9aa8c0"))
    A.poly([(560, 260), (650, 420), (600, 400), (560, 480), (510, 400), (470, 440)], H_("#ffffff"))
    c.new_path(); c.set_source_rgb(1, 1, 1); c.move_to(-50, 820); c.line_to(W + 50, 1350); c.line_to(W + 50, H); c.line_to(-50, H); c.fill()
    for i, (x, y) in enumerate(((150, 940), (900, 1330), (420, 1150))): P.tree(c, x, y, 0.9, "pine", "#2f7d4f")
    rnd = random.Random(1)
    for i in range(60):
        x = (rnd.uniform(0, W) - t * 500) % W; y = (rnd.uniform(0, H) + t * 200) % H
        c.arc(x, y, rnd.uniform(3, 7), 0, 6.3); c.set_source_rgba(1, 1, 1, 0.9); c.fill()

def snowboard(c, x, y, ang=0.48):
    c.save(); c.translate(x, y); c.rotate(ang)
    A = Art(c, 7, OLC); A.shape(lambda cc: rrect(cc, -230, -26, 230, 26, 26), H_("#7b5cff")); A.limb([(-160, 0), (160, 0)], 8, H_("#ffd23f")); c.restore()

def eiffel_top(c, t=0):
    grad(c, 0, H, "#ffcf9e", "#fff2dc"); clouds(c, t, 700, 4, seed=3, speed=6); birds(c, t, 3, 600)
    A = Art(c, 7, OLC)
    # Paris far below (tiny roofs)
    rnd = random.Random(5)
    for i in range(30):
        x = rnd.uniform(-40, W); y = rnd.uniform(1450, 1650); w = rnd.uniform(40, 90)
        A.poly([(x, y), (x + w, y), (x + w, y + 60), (x, y + 60)], H_(rnd.choice(["#e8d4b0", "#f3e3c8", "#d9c3a0"])))
        A.poly([(x - 6, y), (x + w / 2, y - 26), (x + w + 6, y)], H_("#6b7a8f"))
    c.set_source_rgba(1, 0.95, 0.85, 0.35); c.rectangle(0, 1400, W, 400); c.fill()
    # the top platform you're sitting on
    A.poly([(100, 1600), (980, 1600), (920, 1700), (160, 1700)], H_("#8a6a4f"))
    for x in range(130, 960, 70): A.limb([(x, 1600), (x, 1460)], 8, H_("#6b4f3a"))
    A.limb([(110, 1460), (970, 1460)], 10, H_("#6b4f3a"))
    A.poly([(330, 1700), (750, 1700), (640, H + 20), (440, H + 20)], H_("#8a6a4f"))
    for i in range(6): A.limb([(350 + i * 20, 1700 + i * 40), (730 - i * 20, 1700 + i * 40)], 6, H_("#6b4f3a"))

def sushi_bar(c, t=0):
    P.wall(c, 0, 0, W, 1500, "panels", "#f2e3c2"); P.floor(c, 0, 1500, W, H, "wood", "#a8743f")
    A = Art(c, 7, OLC)
    A.poly([(560, 300), (1000, 300), (1000, 760), (560, 760)], H_("#ffc3d8"))       # window onto Mt Fuji
    c.save(); c.rectangle(560, 300, 440, 460); c.clip(); c.translate(560, 300); c.scale(440 / W, 460 / 1250); japan(c, t); c.restore()
    A.poly([(560, 300), (1000, 300), (1000, 760), (560, 760)], H_("#ffffff"), ol=True) if False else None
    c.set_source_rgb(*OLC); c.set_line_width(10); c.rectangle(560, 300, 440, 460); c.stroke(); c.move_to(780, 300); c.line_to(780, 760); c.stroke()
    for i, col in enumerate(("#e23b3b", "#ffffff", "#e23b3b")):      # lanterns
        x = 120 + i * 160; A.limb([(x, 0), (x, 200)], 4, OLC); A.ell(x, 280, 60, 80, H_(col)); text(c, "寿" if False else "", x, 290, 40, OLC)
    A.poly([(-20, 1300), (W + 20, 1300), (W + 20, 1380), (-20, 1380)], H_("#b07a45"))   # counter
    A.poly([(-20, 1380), (W + 20, 1380), (W + 20, 1500), (-20, 1500)], H_("#8a5a2b"))
    for i in range(7):      # conveyor plates moving
        x = (i * 180 + t * 120) % (W + 180) - 90
        A.ell(x, 1290, 70, 20, H_(["#e23b3b", "#2b7bd6", "#ffd23f"][i % 3])); A.ell(x, 1270, 40, 16, H_("#ffffff")); A.ell(x, 1262, 36, 10, H_("#ff8a5a"), ol=False)

def sushi(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    A = Art(c, 6, OLC); A.ell(0, 0, 60, 30, H_("#ffffff")); A.ell(0, -18, 56, 20, H_("#ff8a5a")); A.limb([(-30, -18), (30, -18)], 6, H_("#ffd0b0")); c.restore()

def bathroom_door_morning(c, t=0):
    hallway_home(c, t)
    soft_light(c, 200, 300, 700, (1, 0.95, 0.7), 0.35)
    P.door(c, 560, GY, 2.15, "#2bb5a5", "ajar")
    A = Art(c, 5, OLC); A.poly([(500, 640), (620, 640), (620, 690), (500, 690)], H_("#ffffff")); text(c, "BATHROOM", 560, 676, 22, OLC)

def evening_bedroom_door(c, t=0):
    hallway_home(c, t)
    c.set_source_rgba(0.95, 0.5, 0.2, 0.18); c.paint()
    P.door(c, 600, GY, 2.15, "#2e6fe0", "closed")

# ---------------- shots ----------------
PJ = dict(ME, top=H_("#7fb3ff"), top2=H_("#7fb3ff"), pants=H_("#7fb3ff"), shoe=H_("#e9eef2"), sole=H_("#c9d1d9"))
def d1(c, L, t, k):       # every door... just trying to go to bed
    safe_zoom(c, 1.1, 560, 1250); night_hallway(c, t)
    # yawn-stretch: both arms up, eyes shut, in pyjamas, slippers shuffling
    L.append(lambda cc: (shadow(cc, 360, 1880, 150), actor(cc, "kid", PJ, 360, 1880, 0.95, [(0, dict(exp="tired", view="3q", pose=dict(L=(160, 170, False), R=(160, 170, False))))], t)))
    L.append(lambda cc: react(cc, 470, 1100, "zzz", 0.5, 0.9))
    return "JUST TRYING TO GO TO BED", "BED"

def d2a(c, L, t, k):      # you open your bedroom door...
    safe_zoom(c, 1.15, 560, 1250); night_hallway(c, t)
    backv(L, 560, 1880, 1.0, t, dict(R=(70, 60, False)))
    return "YOU OPEN YOUR BEDROOM DOOR...", "DOOR..."

def d2b(c, L, t, k):      # suddenly Hawaii: surfing a massive wave
    big_wave(c, t)
    bx, by = 560 + 30 * math.sin(t * 2), 1260 + 30 * math.sin(t * 2.6)
    L.append(lambda cc: surfboard(cc, bx, by, 1.05))
    L.append(lambda cc: actor(cc, "kid", ME, bx, by - 20, 0.85, [(0, dict(exp="happy", pose=dict(L=(100, 120, False), R=(100, 120, False)), legs="crouch"))], t))
    return "SURFING IN HAWAII", "HAWAII"

def d3a(c, L, t, k):      # next morning, the bathroom door
    safe_zoom(c, 1.15, 560, 1250); bathroom_door_morning(c, t)
    backv(L, 560, 1880, 1.0, t, dict(R=(70, 60, False)))
    L.append(lambda cc: outline_text(cc, "NEXT MORNING", 540, 760, 80, "#ffd23f"))
    return "THE BATHROOM DOOR...", "BATHROOM"

def d3b(c, L, t, k):      # flying down Everest on a snowboard
    snow_slope(c, t)
    x, y = 520, 1180
    speedlines(c, W, H, t, x, y - 200, 0.2)
    L.append(lambda cc: snowboard(cc, x, y + 10))
    L.append(lambda cc: (cc.save(), cc.translate(x, y), cc.rotate(0.35), cc.translate(-x, -y),
                         actor(cc, "kid", ME, x, y, 0.85, [(0, dict(exp="shocked", pose=dict(L=(110, 150, False), R=(110, 150, False)), legs="crouch"))], t), cc.restore()))
    def spray(cc):
        rnd = random.Random(int(t * 12))
        for i in range(40):
            px = x - 260 - rnd.uniform(0, 300); py = y - 60 - rnd.uniform(-120, 220) * 0.6
            cc.arc(px, py, rnd.uniform(6, 16), 0, 6.3); cc.set_source_rgba(1, 1, 1, 0.95); cc.fill()
    L.append(spray)
    return "SNOWBOARDING DOWN EVEREST", "EVEREST"

def d4(c, L, t, k):       # the trick: same door twice
    safe_zoom(c, 1.2, 560, 1250); hallway_home(c, t); floor_ao(c, GY)
    P.door(c, 560, GY, 2.15, "#2bb5a5", "closed")
    front(L, 300, 1880, 0.95, t, "smug", dict(R=(95, 90, False), L=(42, -55, False)), lean=-3)
    L.append(lambda cc: react(cc, 300, 1080, "idea", 0.5, 1.1))
    L.append(lambda cc: outline_text(cc, "x2 = HOME", 600, 760, 110, "#ffd23f"))
    return "THE TRICK", "TRICK"

def d5(c, L, t, k):       # breakfast at the top of the Eiffel Tower
    eiffel_top(c, t)
    L.append(lambda cc: actor(cc, "kid", ME, 540, 1600, 0.95, [(0, dict(exp="happy", pose=dict(R=(100, 150, False))))], t))
    from doors2 import croissant
    L.append(lambda cc: croissant(cc, 540 + 195, 1600 - 680, 0.85))
    L.append(lambda cc: (Art(cc, 6, OLC).shape(lambda q: (q.move_to(330, 1610), q.line_to(310, 1560), q.line_to(390, 1560), q.line_to(370, 1610), q.close_path()), H_("#ffffff")),))
    return "BREAKFAST ON THE EIFFEL TOWER", "EIFFEL"

def d6(c, L, t, k):       # sushi for lunch in Japan
    sushi_bar(c, t)
    L.append(lambda cc: actor(cc, "kid", ME, 540, 1640, 0.95, [(0, dict(exp="happy", pose=dict(R=(100, 150, False))))], t))
    L.append(lambda cc: (Art(cc, 7, OLC).poly([(-20, 1300), (W + 20, 1300), (W + 20, 1380), (-20, 1380)], H_("#b07a45")),))
    def chop(cc):
        hx, hy = 540 + 195, 1640 - 690
        A = Art(cc, 5, OLC); A.limb([(hx - 6, hy + 10), (hx - 110, hy - 140)], 8, H_("#8a5a2b")); A.limb([(hx + 10, hy + 10), (hx - 90, hy - 150)], 8, H_("#8a5a2b"))
        sushi(cc, hx - 105, hy - 160, 0.7)
    L.append(chop)
    return "SUSHI IN JAPAN", "JAPAN"

def d7(c, L, t, k):       # wardrobe -> slide straight into your seat as the bell rings
    loc(c, "classroom", t)
    P.wardrobe(c, 950, 1560, 1.5, "#d9a27a", open_door=True)
    for i, (x, st) in enumerate(zip((140, 380), CLASSMATES)):
        L.append(lambda cc, x=x, st=st, i=i: (shadow(cc, x, 1900, 120), actor(cc, "kid", st, x, 1900, 0.75, [(0, dict(exp="shocked", view="3q"))], t, seed=i)))
    x = 700
    L.append(lambda cc: (cc.save(), cc.translate(x, 1800), cc.rotate(-0.12), cc.translate(-x, -1800),
                         actor(cc, "kid", ME, x, 1800, 0.85, [(0, dict(exp="smug", pose=dict(L=(150, 165, False), R=(95, 90, False)), legs="kick"))], t), cc.restore()))
    L.append(lambda cc: motion_lines(cc, x + 120, 1500, 300, t, 1))
    L.append(lambda cc: dust(cc, x + 60, 1810, 0.4, 160))
    def bell(cc):
        A = Art(cc, 6, OLC); A.ell(760, 1040, 70, 70, H_("#ffd23f")); A.ell(760, 1040, 20, 20, OLC)
        outline_text(cc, "RIIING!", 760, 1160, 70, "#e23b3b", 10, -0.1)
    L.append(bell)
    return "SLIDE INTO YOUR SEAT", "SEAT"

def d8(c, L, t, k):       # one thing you forgot to tell anyone
    safe_zoom(c, 2.4, 540, 1180); hallway_home(c, t)
    front(L, 540, 1840, 0.95, t, "scared")
    L.append(lambda cc: react(cc, 680, 1060, "sweat", 0.5, 0.9))
    return "ONE THING YOU FORGOT...", "FORGOT..."

def d9(c, L, t, k):       # mom opens your bedroom door
    safe_zoom(c, 1.15, 600, 1250); evening_bedroom_door(c, t)
    L.append(lambda cc: (shadow(cc, 600, 1880, 150), actor(cc, "mom", MUM, 600, 1880, 1.0, [(0, dict(exp="happy", view="back", pose=dict(R=(70, 60, False))))], t)))
    L.append(lambda cc: bubble(cc, 820, 900, "Dinner's ready!", 1.0, 50, (-0.5, 1)))
    return "MOM OPENS YOUR DOOR", "MOM"

def d10(c, L, t, k):      # mom surfing in Hawaii, screaming your name
    big_wave(c, t)
    bx, by = 560 + 40 * math.sin(t * 2.4), 1300 + 40 * math.sin(t * 3)
    L.append(lambda cc: surfboard(cc, bx, by, 1.1, -0.2, "#ff6fb0"))
    L.append(lambda cc: actor(cc, "mom", MUM, bx, by - 20, 0.85, [(0, dict(exp="scared", pose=dict(L=(130, 175, False), R=(130, 175, False)), shake=4))], t))
    L.append(lambda cc: outline_text(cc, "JAAAKE!!!", 540, 620, 130, "#ffd23f", 14, -0.08))
    return "MOM'S IN HAWAII", "HAWAII"

def d11(c, L, t, k):      # so which door would YOU open first?
    hallway_home(c, t)
    from doors import portal_door
    from doors2 import space
    for i, (x, inside, col) in enumerate(((200, lambda cc, tt: big_wave(cc, tt), "#2e6fe0"), (540, paris, "#e23b3b"), (880, snow_slope, "#2bb5a5"))):
        portal_door(c, x, 1600, 0.62, inside, 1.0, col, t); text(c, "ABC"[i], x, 1700, 90, OLC)
    def card(cc):
        Art(cc, 10, OLC).shape(lambda q: rrect(q, 90, 700, 990, 1000, 60), H_("#1f2a5a"))
        outline_text(cc, "SO WHICH DOOR WOULD", 540, 800, 60, "#ffffff", 8); outline_text(cc, "YOU OPEN FIRST?", 540, 900, 84, "#ffd23f", 10)
    L.append(card)
    return None, None


def mystery_door(c, x, gy, s=1.0, t=0.0):
    """A plain door with a big glowing ? on it."""
    P.door(c, x, gy, s, "#7b5cff", "closed")
    for r, a in ((260, 0.10), (170, 0.18)):
        c.arc(x, gy - 230 * s, r * s / 2.15, 0, 6.3); c.set_source_rgba(1, 0.9, 0.4, a * (0.8 + 0.2 * math.sin(t * 4))); c.fill()
    outline_text(c, "?", x, gy - 230 * s, 200 * s / 2.15, "#ffd23f", 14)

def d0(c, L, t, k):       # "Every door you open takes you somewhere random"
    safe_zoom(c, 1.1, 560, 1250); hallway_home(c, t); floor_ao(c, GY)
    mystery_door(c, 600, GY, 2.15, t)
    L.append(lambda cc: (shadow(cc, 250, 1880, 150), actor(cc, "kid", ME, 250, 1880, 0.95, [(0, dict(exp="unsure", view="3q", pose=dict(L=(30, 128, False), R=(30, 128, False))))], t)))
    L.append(lambda cc: react(cc, 330, 1110, "?", 0.5, 0.9))
    return "EVERY DOOR = SOMEWHERE RANDOM", "RANDOM"

def night_stairs(c, t=0):
    P.wall(c, 0, 0, W, H, "stripes", "#f3e3c8", "#ead6b4")
    P.picture(c, 300, 700, 1.2, "family")
    P.stairs(c, -60, 1880, 2.2, steps=4, up="right", rail=False, run=1.9)
    A = Art(c, 7, OLC)
    top = 1880 - 4 * 46 * 2.2
    A.poly([(-60 + 4 * 54 * 2.2 * 1.9, top), (W + 20, top), (W + 20, top + 40), (-60 + 4 * 54 * 2.2 * 1.9, top + 40)], H_("#b07a45"))   # landing
    P.door(c, 930, top, 1.55, "#2e6fe0", "closed")
    A.shape(lambda cc: rrect(cc, 840, top - 720, 1020, top - 660, 12), H_("#ffd23f")); text(c, "JAKE'S ROOM", 930, top - 680, 26, OLC)
    P.floor(c, 0, 1880, W, H + 40, "wood")
    c.set_source_rgba(0.06, 0.08, 0.26, 0.5); c.paint()
    soft_light(c, 930, top - 600, 500, (1, 0.8, 0.45), 0.35)
    return top

def d1(c, L, t, k):       # "...the first time it happens, you're just trying to go to bed"
    night_stairs(c, t)
    sw, sh = 54 * 2.2 * 1.9, 46 * 2.2
    st_i = 2                                  # standing on tread 3, both feet on it (animated: steps up one tread at a time)
    x = -60 + st_i * sw + sw * 0.5; gy = 1880 - (st_i + 1) * sh
    def w(cc):
        sc = 1.0; shadow(cc, x, gy, 120)
        cc.save(); cc.translate(x, gy); cc.scale(sc, sc); cc.translate(-x, -gy)
        side.draw(cc, "kid", PJ, x, t * 0.7, "walk", "tired", gy); cc.restore()
    L.append(w)
    L.append(lambda cc: react(cc, x + 90, gy - 900, "zzz", 0.5, 0.9))
    L.append(("fg", lambda cc: P.banister(cc, -60, 1880, 2.2, 4, "right", spindle="#9aa0c4", wood="#4f3a32", run=1.9)))   # rail IN FRONT of him
    return "JUST TRYING TO GO TO BED", "BED"


def d2a_v2(c, L, t, k):   # "You open your bedroom door..."
    safe_zoom(c, 1.15, 560, 1250)
    hallway_home(c, t)
    A = Art(c, 6, OLC); A.shape(lambda cc: rrect(cc, 430, 465, 690, 545, 16), H_("#ffd23f")); text(c, "JAKE'S ROOM", 560, 520, 34, OLC)
    c.set_source_rgba(0.06, 0.08, 0.26, 0.5); c.paint()                    # night
    # door opening a crack: bright sunshine bursts out of it
    def sun(cc, tt):
        g = cairo.RadialGradient(W / 2, H / 2, 50, W / 2, H / 2, 1200); g.add_color_stop_rgb(0, 1, 1, 0.9); g.add_color_stop_rgb(1, 1, 0.85, 0.45)
        cc.rectangle(0, 0, W, H); cc.set_source(g); cc.fill()
    portal_door(c, 560, GY, 1.0, sun, open_k=0.35, col="#2e6fe0", t=t, glow=False)
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    c.move_to(350, GY); c.line_to(770, GY); c.line_to(980, H); c.line_to(140, H); c.close_path()   # light spilling onto the floor
    c.set_source_rgba(0.45, 0.38, 0.18, 0.55); c.fill(); c.restore()
    soft_light(c, 600, 1050, 650, (1, 0.9, 0.6), 0.5)
    backv(L, 640, 1880, 1.0, t, dict(R=(60, 50, False)))
    L[-1] = (lambda f: (lambda cc: (shadow(cc, 740, 1640, 130), actor(cc, "kid", PJ, 740, 1640, 0.88, [(0, dict(exp="idle", view="back", pose=dict(L=(112, 112, False), R=(8, 6, False))))], t))))(None)
    return "YOU OPEN YOUR BEDROOM DOOR...", "DOOR..."


def _ski_torso(ctx, A, st, cx, bt, tl, hipy, g):
    hood = st["top"]
    for k in (0.35, 0.62):   # puffy jacket quilting
        y = bt + tl * k; ctx.set_source_rgb(*dark(hood, 0.78)); ctx.set_line_width(5)
        ctx.move_to(cx - 62, y); ctx.curve_to(cx - 20, y + 10, cx + 20, y + 10, cx + 62, y); ctx.stroke()
    A.poly([(cx - 70, bt + tl * 0.44), (cx + 70, bt + tl * 0.44), (cx + 70, bt + tl * 0.53), (cx - 70, bt + tl * 0.53)], H_("#ffffff"), ol=False)   # white chest stripe
    ctx.set_source_rgb(*st["olc"]); ctx.set_line_width(5); ctx.move_to(cx, bt + 6); ctx.line_to(cx, hipy + 4); ctx.stroke()          # zip
    A.ell(cx, bt + 30, 7, 10, H_("#c9d1d9"))
    A.poly([(cx - 44, bt - 6), (cx + 44, bt - 6), (cx + 40, bt + 22), (cx - 40, bt + 22)], dark(hood, 0.85), smooth=True)          # high collar
def _ski_head(ctx, A, st, hx, hy, hr):
    A.poly([(hx - hr * 1.02, hy - hr * 0.30), (hx - hr * 0.9, hy - hr * 0.95), (hx, hy - hr * 1.18), (hx + hr * 0.9, hy - hr * 0.95), (hx + hr * 1.02, hy - hr * 0.30)], H_("#1f6fd1"), smooth=True)   # beanie
    A.poly([(hx - hr * 1.06, hy - hr * 0.42), (hx + hr * 1.06, hy - hr * 0.42), (hx + hr * 1.06, hy - hr * 0.22), (hx - hr * 1.06, hy - hr * 0.22)], H_("#ffffff"), smooth=True)                                       # beanie cuff
    A.ell(hx, hy - hr * 1.22, hr * 0.2, hr * 0.2, H_("#e23b3b"))                                                                     # bobble
    for sgn in (-1, 1):   # goggles pushed up on the forehead (face stays clear)
        A.ell(hx + sgn * hr * 0.34, hy - hr * 0.62, hr * 0.32, hr * 0.2, H_("#ffb12e"))
        A.ell(hx + sgn * hr * 0.30, hy - hr * 0.66, hr * 0.12, hr * 0.06, H_("#fff3c4"), ol=False)
    A.limb([(hx - hr * 0.04, hy - hr * 0.62), (hx + hr * 0.04, hy - hr * 0.62)], 8, H_("#333844"))
SKI = dict(ME, top=H_("#e8432f"), top2=H_("#c7321f"), outfit="jumper", pants=H_("#24324f"), shoe=H_("#3a3f4b"), sole=H_("#1f232b"), gloves=H_("#24324f"), over_torso=_ski_torso, over_head=_ski_head)
SWIM = dict(ME, top=ME["skin"], top2=ME["skin"], outfit="bare", shorts=H_("#ff8a1e"), barefoot=True)
def d2b_v2(c, L, t, k):   # "...suddenly you're in Hawaii, standing on a surfboard, riding a massive wave"
    big_wave(c, t)
    bx, by = 600 + 30 * math.sin(t * 2), 1250 + 30 * math.sin(t * 2.6)
    tilt = 0.08 * math.sin(t * 2.2)
    L.append(lambda cc: surfboard(cc, bx, by + 6, 1.1, -0.12 + tilt))
    L.append(lambda cc: (cc.save(), cc.translate(bx, by), cc.rotate(tilt), cc.translate(-bx, -by),
                         actor(cc, "kid", SWIM, bx, by, 0.9, [(0, dict(exp="happy", pose=dict(L=(78, 95, False), R=(78, 95, False), legs="surf")))], t), cc.restore()))
    def spray(cc):
        rnd = random.Random(int(t * 12))
        for i in range(36):
            px = bx - 280 - rnd.uniform(0, 260); py = by + rnd.uniform(-160, 40)
            cc.arc(px, py, rnd.uniform(6, 15), 0, 6.3); cc.set_source_rgba(1, 1, 1, 0.95); cc.fill()
    L.append(spray)
    return "SURFING IN HAWAII", "HAWAII"


def d3a_v2(c, L, t, k):   # "So the next morning, you try the bathroom door..."
    safe_zoom(c, 1.15, 560, 1250)
    hallway_home(c, t)
    soft_light(c, 150, 250, 800, (1, 0.95, 0.7), 0.45)                    # morning sun
    A = Art(c, 6, OLC); A.shape(lambda cc: rrect(cc, 430, 465, 690, 545, 16), H_("#7fd3ff")); text(c, "BATHROOM", 560, 520, 34, OLC)
    def icy(cc, tt):
        from locations import grad
        grad(cc, 0, 0 + H, "#7fbfff", "#e6f4ff")
    portal_door(c, 560, GY, 1.0, icy, open_k=0.3, col="#2bb5a5", t=t, glow=False)
    soft_light(c, 660, 1050, 500, (0.7, 0.85, 1.0), 0.55)                 # cold blue glow
    rnd = random.Random(int(t * 6))
    for i in range(26):    # snowflakes blowing out of the gap
        ph = (t * 0.8 + i / 26) % 1
        x = 500 + 600 * ph + 40 * math.sin(i * 2 + t * 3); y = 700 + rnd.uniform(0, 700) + 60 * math.sin(i)
        c.arc(x, y, 9 + (i % 3) * 5, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.95 * (1 - ph * 0.7)); c.fill_preserve(); c.set_source_rgba(0.5, 0.7, 0.9, 0.6 * (1 - ph)); c.set_line_width(2); c.stroke()
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    c.move_to(350, GY); c.line_to(770, GY); c.line_to(980, H); c.line_to(140, H); c.close_path(); c.set_source_rgba(0.15, 0.22, 0.3, 0.5); c.fill(); c.restore()
    def kid_(cc):
        shadow(cc, 740, 1640, 130)
        actor(cc, "kid", PJ, 740, 1640, 0.88, [(0, dict(exp="idle", view="back", pose=dict(L=(112, 112, False), R=(8, 6, False))))], t)
    L.append(kid_)
    return "THE NEXT MORNING...", "MORNING..."


def beach_hut(c, x, gy, s=1.0, open_k=0.0, t=0.0):
    """Little wooden beach toilet hut with a BATHROOM sign; open_k cracks the door (snow blows out)."""
    A = Art(c, 8, OLC)
    c.save(); c.translate(x, gy); c.scale(s, s)
    A.poly([(-220, -720), (220, -720), (220, 0), (-220, 0)], H_("#d9a26a"))
    for i in range(1, 6): A.limb([(-220 + i * 73, -720), (-220 + i * 73, 0)], 4, H_("#b07a45"))
    A.poly([(-270, -720), (0, -880), (270, -720)], H_("#2bb5a5"))
    A.shape(lambda cc: rrect(cc, -130, -690, 130, -620, 14), H_("#7fd3ff")); text(c, "BATHROOM", 0, -642, 34, OLC)
    from locations import grad
    c.save(); c.rectangle(-140, -580, 280, 580); c.clip(); grad(c, -580, 0, "#7fbfff", "#e6f4ff"); c.restore()
    pw = 280 * (1 - open_k)
    A.poly([(-140, -580), (-140 + pw, -580 + 20 * open_k), (-140 + pw, -20 * open_k), (-140, 0)], H_("#c0392b"))
    c.set_source_rgb(*OLC); c.set_line_width(7); c.rectangle(-140, -580, 280, 580); c.stroke()
    c.restore()
    if open_k > 0:
        soft_light(c, x + s * 80, gy - s * 300, 420 * s, (0.7, 0.85, 1.0), 0.5)

def d3a_v3(c, L, t, k):   # "So the next morning, you try the bathroom door..." (still in Hawaii!)
    loc(c, "beach", t)
    soft_light(c, 200, 300, 800, (1, 0.9, 0.7), 0.35)
    beach_hut(c, 640, 1560, 1.0, open_k=0.35, t=t)
    def kid_(cc):
        shadow(cc, 360, 1840, 140)
        actor(cc, "kid", SWIM, 330, 1840, 0.95, [(0, dict(exp="unsure", view="front", pose=dict(L=(30, 128, False), R=(30, 128, False))))], t)
    L.append(kid_)
    L.append(lambda cc: react(cc, 330, 1050, "?", 0.5))
    return "THE NEXT MORNING...", "MORNING..."


def d3b_v2(c, L, t, k):   # "...flying down Mount Everest on a snowboard, with snow spraying everywhere"
    snow_slope(c, t)
    A0 = Art(c, 6, OLC)
    for (mx, my, mw) in ((200, 1560, 260), (760, 1700, 320), (400, 1880, 300)):      # snow drifts
        A0.ell(mx + 20, my + 20, mw, 50, H_("#dceaf7"), ol=False); A0.ell(mx, my, mw, 50, H_("#ffffff"), ol=False)
    for (px, py, ps) in ((90, 1760, 1.0), (980, 1900, 1.2)): P.tree(c, px, py, ps, "pine", "#2f7d4f")
    A0.limb([(880, 1500), (880, 1330)], 7, H_("#7a7f8c")); A0.poly([(880, 1330), (960, 1355), (880, 1380)], H_("#e23b3b"))
    x, y = 560, 1230
    speedlines(c, W, H, t, x, y - 250, 0.16)
    ang = 0.36
    # carved track in the snow behind him
    c.set_source_rgba(0.55, 0.7, 0.88, 0.7); c.set_line_width(26); c.set_line_cap(1)
    c.move_to(-60, 900); c.curve_to(150, 960, 330, 1120, x - 120, y + 30); c.stroke()
    L.append(lambda cc: (cc.save(), cc.translate(x, y), cc.rotate(ang * 0.6), cc.translate(-x, -y), snowboard(cc, x, y + 8, 0.0), cc.restore()))
    L.append(lambda cc: (cc.save(), cc.translate(x, y), cc.rotate(ang * 0.6), cc.translate(-x, -y),
                         actor(cc, "kid", SKI, x, y, 0.9, [(0, dict(exp="happy", pose=dict(L=(78, 95, False), R=(78, 95, False), legs="surf")))], t), cc.restore()))
    def spray(cc):
        rnd = random.Random(int(t * 12))
        for i in range(55):
            px = x - 200 - rnd.uniform(0, 360); py = y - rnd.uniform(0, 300)
            cc.arc(px, py, rnd.uniform(10, 24), 0, 6.3); cc.set_source_rgb(*H_("#eaf5ff")); cc.fill_preserve()
            cc.set_source_rgb(*H_("#8fb8e0")); cc.set_line_width(3); cc.stroke()
    L.append(spray)
    return "SNOWBOARDING DOWN EVEREST", "EVEREST"

BOARD = [
    ("1", d1, "Every door you open takes you somewhere random... and the first time, you're just trying to go to bed."),
    ("2a", d2a, "You open your bedroom door..."),
    ("2b", d2b, "...and suddenly you're in Hawaii, standing on a surfboard, riding a massive wave."),
    ("3a", d3a, "So the next morning, you try the bathroom door..."),
    ("3b", d3b, "...and you're flying down Mount Everest on a snowboard, with snow spraying everywhere."),
    ("4", d4, "Then you work out the trick. Open the same door twice, and you're right back home."),
    ("5", d5, "After that, life gets amazing. You eat breakfast at the top of the Eiffel Tower..."),
    ("6", d6, "...and by lunch, you're having sushi in Japan."),
    ("7", d7, "Even school's easy now. You open your wardrobe... and slide straight into your seat, just as the bell rings."),
    ("8", d8, "But there's one thing you forgot to tell anyone."),
    ("9", d9, "That evening, your mom comes to call you for dinner... and opens your bedroom door."),
    ("10", d10, "Now she's in Hawaii... on a surfboard... screaming your name."),
    ("11", d11, "So which door would YOU open first?"),
]

def render(fn, t, k):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); L = []
    c.save(); cap = fn(c, L, t, k); m = c.get_matrix(); c.restore(); s.flush()
    img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    ls, lc = new_layer(); lc.set_matrix(m)
    for d in L:
        if not isinstance(d, tuple): d(lc)
    img = composite_chars(img, ls)
    fg = [d[1] for d in L if isinstance(d, tuple)]
    if fg:
        s3 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4); c3 = cairo.Context(s3); c3.set_matrix(m)
        for d in fg: d(c3)
        s3.flush()
    return finish(img), cap

if __name__ == "__main__":
    tiles = []
    for i, (num, fn, line) in enumerate(BOARD):
        img, cap = render(fn, 1.0 + i * 0.29, 0.6)
        if cap and cap[0]:
            s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4); label(cairo.Context(s2), cap[0], cap[1], 1.0); s2.flush()
        im = cv2.resize(img[:, :, :3], (300, 533))
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 300, 100); cc = cairo.Context(s); cc.set_source_rgb(0.11, 0.1, 0.2); cc.paint()
        cc.select_font_face("Poppins", 0, 1); cc.set_font_size(26); cc.set_source_rgb(1, 0.82, 0.25); cc.move_to(10, 34); cc.show_text(num)
        cc.select_font_face("Poppins", 0, 0); cc.set_font_size(14); cc.set_source_rgb(1, 1, 1)
        words, ln, y = line.split(), "", 26
        for w_ in words:
            if cc.text_extents(ln + w_ + " ")[4] > 235: cc.move_to(58, y); cc.show_text(ln); ln, y = "", y + 19
            ln += w_ + " "
        cc.move_to(58, y); cc.show_text(ln); s.flush()
        tiles.append(np.vstack([im, np.ndarray((100, 300, 4), np.uint8, buffer=s.get_data())[:, :, :3].copy()]))
    while len(tiles) % 7: tiles.append(np.zeros_like(tiles[0]))
    cv2.imwrite("/home/claude/Doors New Storyboard.png", np.vstack([np.hstack(tiles[r * 7:(r + 1) * 7]) for r in range(len(tiles) // 7)]))


def ski_cabin(c, x, gy, s=1.0):
    """Small log cabin on the mountain: snow on the roof, warm window, wooden door, wreath-free."""
    A = Art(c, 8, OLC)
    c.save(); c.translate(x, gy); c.scale(s, s)
    A.poly([(-250, -640), (250, -640), (250, 0), (-250, 0)], H_("#9a5b32"))                     # log wall
    for i in range(1, 8):
        y = -i * 80; A.limb([(-250, y), (250, y)], 5, H_("#6e3e20"))
        for ex in (-250, 250): A.ell(ex, y + 40, 22, 34, H_("#c88a5a"))                        # log ends
    A.poly([(-320, -620), (0, -860), (320, -620), (290, -600), (0, -820), (-290, -600)], H_("#5a3420"))   # roof edge
    A.poly([(-330, -630), (-120, -800), (0, -880), (120, -800), (330, -630), (300, -598), (220, -640), (140, -606), (60, -650), (-40, -610), (-140, -655), (-230, -612), (-300, -598)], H_("#ffffff"), smooth=True)   # snow on roof
    A.poly([(-140, -520), (140, -520), (140, 0), (-140, 0)], H_("#7a3b1e"))                       # door
    for dy in (-470, -260): A.shape(lambda cc, dy=dy: rrect(cc, -100, dy, 100, dy + 170, 12), H_("#8e4a26"))
    A.ell(100, -260, 16, 16, H_("#ffd23f"))                                                      # handle
    A.shape(lambda cc: rrect(cc, 150, -470, 215, -330, 8), H_("#ffcf6a"))                         # warm window
    A.limb([(182, -470), (182, -330)], 5, OLC); A.limb([(150, -400), (215, -400)], 5, OLC)
    A.poly([(-260, 0), (260, 0), (240, -40), (-240, -40)], H_("#ffffff"), smooth=True)            # snow at the base
    c.restore()
    soft_light(c, x + 182 * s, gy - 400 * s, 160 * s, (1, 0.8, 0.4), 0.45)


def d4_v2(c, L, t, k):   # "Then you work out the trick. Open the same door twice, and you're right back home."
    snow_slope(c, t)
    A0 = Art(c, 6, OLC)
    for (mx, my, mw) in ((260, 1880, 360), (860, 1820, 300)):
        A0.ell(mx + 20, my + 20, mw, 50, H_("#dceaf7"), ol=False); A0.ell(mx, my, mw, 50, H_("#ffffff"), ol=False)
    P.tree(c, 90, 1500, 0.9, "pine", "#2f7d4f")
    ski_cabin(c, 720, 1660, 0.92)                              # a log cabin door on the mountain
    outline_text(c, "x2", 720, 700, 170, "#ffd23f")
    def kid_(cc):
        shadow(cc, 320, 1860, 140)
        actor(cc, "kid", SKI, 320, 1860, 0.95, [(0, dict(exp="smug", view="front", pose=dict(L=None, R=(150, 175, False))))], t)
    L.append(kid_)
    L.append(lambda cc: react(cc, 320, 1080, "idea", 0.5))
    return "OPEN IT TWICE = HOME", "HOME"
