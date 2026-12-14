"""What If Everything You Ordered Online Arrived 10x Bigger? Built from the kit.
python3 tenx.py sheet | still t.. | video"""
import sys, math, random, subprocess
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from bro import (W, H, FPS, H_, OLC, ME, MUM, person, text, rrect, label, zoomto, bedroom, back, ease, MOVES, counter, bubble, bill,
                 money_rain, shades, whoosh, pop, ding, cash, thud, env, place, write_wav, SR, ticks, guy)
from styles import Art
from man import MAN
from woman import MOM
from wardrobe import dress_as, random_casual
from moods import mood
import pieces as P

END = 38.6
COURIER = dress_as(guy(51, skin=H_("#c98d62")), "delivery", "man")
NEIGH_M = guy(62, moutfit="jumper"); NEIGH_W = random_casual("woman", 71, MOM)

def text_c(c, s, x, y, size, col, ol=12):
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(s)
    c.move_to(x - e[2] / 2 - e[0], y); c.text_path(s); c.set_source_rgb(*OLC); c.set_line_width(ol); c.stroke_preserve()
    c.set_source_rgb(*H_(col)); c.fill(); c.new_path()

# ---------------- props ----------------
def parcel(c, x, gy, w, h, k=1.0, label_txt=None):
    if k <= 0: return
    c.save(); c.translate(x, gy); s = back(min(1, k / 0.3)) if k < 0.3 else 1.0; c.scale(s, s)
    A = Art(c, 7, OLC)
    A.poly([(-w / 2, -h), (w / 2, -h), (w / 2, 0), (-w / 2, 0)], H_("#c9925a"))
    A.poly([(-w / 2, -h), (-w / 2 + w * 0.12, -h - h * 0.12), (w / 2 + w * 0.12, -h - h * 0.12), (w / 2, -h)], H_("#dca86e"))
    A.poly([(w / 2, -h), (w / 2 + w * 0.12, -h - h * 0.12), (w / 2 + w * 0.12, -h * 0.12), (w / 2, 0)], H_("#a8743f"))
    A.poly([(-w * 0.08, -h), (w * 0.08, -h), (w * 0.08, 0), (-w * 0.08, 0)], H_("#e9d4a8"), ol=False)
    if label_txt:
        A.poly([(w * 0.18, -h * 0.55), (w * 0.44, -h * 0.55), (w * 0.44, -h * 0.3), (w * 0.18, -h * 0.3)], H_("#ffffff"))
        text(c, label_txt, w * 0.31, -h * 0.38, w * 0.07, OLC)
    c.restore()

def burger(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    A = Art(c, 7, OLC)
    A.shape(lambda cc: (cc.move_to(-200, 40), cc.curve_to(-200, 80, 200, 80, 200, 40), cc.close_path()), H_("#e0a04a"))
    A.poly([(-210, 20), (210, 20), (200, 44), (-200, 44)], H_("#6b3a1f"), smooth=True)
    A.poly([(-220, 0), (-150, 24), (-60, 2), (40, 26), (130, 2), (220, 22), (210, 28), (-210, 28)], H_("#5fbf6a"))
    A.poly([(-200, -14), (200, -14), (210, 4), (-210, 4)], H_("#ffd23f"))
    A.shape(lambda cc: (cc.move_to(-205, -14), cc.curve_to(-200, -150, 200, -150, 205, -14), cc.close_path()), H_("#e8a85a"))
    for i in range(7): A.ell(-130 + i * 42, -70 - 26 * math.sin(i), 8, 5, H_("#fff3d6"), ol=False)
    c.restore()

def pallet(c, x, gy, w):
    A = Art(c, 6, OLC)
    for yy in (0, -50):
        A.poly([(x - w / 2, gy - 22 + yy), (x + w / 2, gy - 22 + yy), (x + w / 2, gy + yy), (x - w / 2, gy + yy)], H_("#b07a45"))
    for xx in (-w / 2 + 20, -20, w / 2 - 60):
        A.poly([(x + xx, gy - 50), (x + xx + 40, gy - 50), (x + xx + 40, gy - 22), (x + xx, gy - 22)], H_("#8a5a2b"))

def lambo(c, x, gy, s=1.0, col="#ffc21a"):
    c.save(); c.translate(x, gy); c.scale(s, s)
    A = Art(c, 7, OLC)
    A.poly([(-330, -40), (-300, -95), (-120, -120), (-20, -190), (150, -190), (300, -110), (340, -70), (345, -30), (-330, -20)], H_(col))
    A.poly([(-40, -170), (130, -172), (250, -112), (-120, -112)], H_("#24324a"))
    A.poly([(-100, -80), (60, -80), (40, -40), (-90, -40)], H_("#e0a800"), ol=False)
    A.ell(320, -70, 20, 12, H_("#fff6cc"))
    for wx in (-210, 200):
        A.ell(wx, -10, 62, 62, H_("#1d1b33")); A.ell(wx, -10, 30, 30, H_("#b9c2cb"))
    c.restore()

def toycar(c, x, y, s=1.0): lambo(c, x, y, s * 0.18)

def hoop(c, x, y, rx, ry, k=1.0):
    c.save(); c.translate(x, y)
    for lw, col in ((34, OLC), (22, H_("#ffd23f")), (6, H_("#fff3b0"))):
        c.set_line_width(lw); c.set_source_rgb(*col); c.save(); c.scale(rx, ry); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.stroke()
    c.restore()

def dollhouse(c, x, gy, s=1.0):
    c.save(); c.translate(x, gy); c.scale(s, s)
    A = Art(c, 8, OLC)
    A.poly([(-260, -440), (260, -440), (260, 0), (-260, 0)], H_("#ff8fc4"))
    A.poly([(-300, -440), (0, -660), (300, -440)], H_("#b04cff"))
    for (wx, wy) in ((-140, -320), (140, -320), (140, -130)):
        A.poly([(wx - 60, wy - 60), (wx + 60, wy - 60), (wx + 60, wy + 60), (wx - 60, wy + 60)], H_("#bfe9ff"))
    A.poly([(-200, -190), (-80, -190), (-80, 0), (-200, 0)], H_("#ffd23f")); A.ell(-100, -95, 10, 10, OLC)
    for i in range(6): A.ell(-240 + i * 96, -440, 30, 20, H_("#ffffff"))
    c.restore()

def van(c, x, gy, s=1.0, open_=0.0):
    c.save(); c.translate(x, gy); c.scale(s, s)
    A = Art(c, 7, OLC)
    A.poly([(-380, -360), (150, -360), (150, -40), (-380, -40)], H_("#f4f5fa"))
    A.poly([(150, -260), (300, -260), (370, -150), (380, -40), (150, -40)], H_("#2b7bd6"))
    A.poly([(170, -240), (290, -240), (340, -160), (170, -160)], H_("#9fd6ff"))
    text(c, "QUICKSHIP", -115, -190, 70, H_("#2b7bd6"))
    for wx in (-250, 240): A.ell(wx, -30, 58, 58, H_("#1d1b33")); A.ell(wx, -30, 26, 26, H_("#b9c2cb"))
    if open_ > 0:
        A.poly([(-380, -360), (-380 - 150 * open_, -380), (-380 - 150 * open_, -30), (-380, -40)], H_("#d9dde3"))
    c.restore()

def hamster(c, x, gy, s=1.0, t=0.0, chew=0.0, peek=1.0):
    """Big round cute hamster, sitting. ~900px wide at s=1."""
    c.save(); c.translate(x, gy); c.scale(s, s)
    A = Art(c, 9, OLC)
    br = 1 + 0.02 * math.sin(t * 4)
    A.ell(0, -330, 460 * br, 340 * br, H_("#e9a65f"))
    A.ell(0, -260, 300, 240, H_("#fbe3c4"), ol=False)
    for sx in (-1, 1):
        A.ell(sx * 300, -620, 80, 80, H_("#e9a65f")); A.ell(sx * 300, -620, 44, 44, H_("#ff9fb8"), ol=False)
        A.ell(sx * 150, -470, 34, 40, OLC, ol=False); A.ell(sx * 150 + 10, -484, 12, 12, (1, 1, 1), ol=False)
        A.ell(sx * 300, -360, 70, 46, H_("#ffb3c6"), ol=False)                     # cheeks
        A.ell(sx * 180, -40, 90, 50, H_("#f6c08a"))                                 # feet
        A.ell(sx * 120, -230, 60, 70, H_("#f6c08a"))                                # paws
    A.ell(0, -380, 30, 22, H_("#ff6f91"))
    m = 20 + 30 * abs(math.sin(chew * 14))
    A.shape(lambda cc: (cc.move_to(-50, -330), cc.curve_to(-40, -330 + m, 40, -330 + m, 50, -330), cc.close_path()), H_("#7a2a2a"))
    A.poly([(-24, -334), (24, -334), (20, -296), (-20, -296)], H_("#ffffff"))      # big front teeth
    c.restore()

def phone_ui(c, t, lines, tap=None):
    c.set_source_rgb(*H_("#bfe3ff")); c.paint()
    A = Art(c, 8, OLC)
    c.save(); c.translate(540, 1020); c.rotate(math.radians(-3))
    A.shape(lambda cc: rrect(cc, -330, -640, 330, 640, 70), H_("#15161c"))
    c.set_source_rgb(*H_("#ffffff")); rrect(c, -300, -560, 300, 600, 40); c.fill()
    A.poly([(-300, -560), (300, -560), (300, -440), (-300, -440)], H_("#ff8a1e"), ol=False); text(c, "QUICKSHIP", 0, -480, 52, (1, 1, 1))
    for i, (ln, tt) in enumerate(lines):
        if t >= tt: text(c, ln, -260, -340 + i * 110, 52, OLC, "l")
    if tap:
        tx, ty, tt0 = tap
        A.shape(lambda cc: rrect(cc, -220, 330, 220, 470, 40), H_("#2fbf71")); text(c, "BUY NOW", 0, 425, 62, (1, 1, 1))
        if t >= tt0:
            k = min(1, (t - tt0) / 0.3); c.arc(0, 400, 60 + 160 * k, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.6 * (1 - k)); c.fill()
    c.restore()
    A.limb([(980, 2100), (720, 1560)], 120, H_("#ff8a1e")); A.ell(700, 1500, 66, 86, ME["skin"])

def order_shot(c, t, name, price, draw_item, t0):
    phone_ui(c, t, [], tap=(0, 0, t0 + 0.55))
    c.save(); c.translate(540, 1020); c.rotate(math.radians(-3))
    A = Art(c, 5, OLC); A.poly([(-220, -400), (220, -400), (220, -40), (-220, -40)], H_("#f4f5fa"))
    c.save(); c.translate(0, -220); draw_item(c); c.restore()
    text(c, name, 0, 60, 64, OLC); text(c, price, 0, 150, 58, H_("#2fbf71"))
    text(c, "QTY: 1   SIZE: NORMAL", 0, 240, 34, H_("#7a7f8c"))
    c.restore()

def ring(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for lw, col in ((16, OLC), (10, H_("#ffd23f"))):
        c.set_line_width(lw); c.set_source_rgb(*col); c.arc(0, 0, 40, 0, 6.3); c.stroke()
    A = Art(c, 4, OLC); A.poly([(-16, -40), (16, -40), (0, -70)], H_("#bfe9ff")); c.restore()

def bus(c, x, gy, s=1.0):
    c.save(); c.translate(x, gy); c.scale(s, s)
    A = Art(c, 7, OLC)
    A.poly([(-420, -420), (420, -420), (420, -40), (-420, -40)], H_("#ffc21a"))
    for i in range(6): A.poly([(-380 + i * 130, -380), (-280 + i * 130, -380), (-280 + i * 130, -260), (-380 + i * 130, -260)], H_("#9fd6ff"))
    text(c, "SCHOOL BUS", 0, -150, 70, OLC)
    for wx in (-280, 280): A.ell(wx, -30, 60, 60, H_("#1d1b33")); A.ell(wx, -30, 26, 26, H_("#b9c2cb"))
    c.restore()

def drive(c, night=False):
    c.set_source_rgb(*H_("#8fd3ff")); c.paint()
    for (x, y, r) in ((160, 300, 70), (240, 280, 90), (840, 380, 80)):
        c.arc(x, y, r, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
    P.house(c, 540, 1320, 2.0, "#e2734a", storeys=2, width=440)
    A = Art(c, 6, OLC); A.poly([(0, 1320), (W, 1320), (W, H), (0, H)], H_("#5fbf6a"), ol=False)
    A.poly([(330, 1320), (750, 1320), (980, H), (100, H)], H_("#b9b4aa"))

# ---------------- shots ----------------
def S_hook(c, t, k):
    drive(c)
    grow = 0.85 + 0.15 * ease(min(1, t / 1.2))
    parcel(c, 600, 1820, 760 * grow, 700 * grow, 1.0, "10x")
    person(c, "kid", ME, 170, 1880, 0.95, "shocked", "front", dict(L=(130, 175, False), R=(130, 175, False)))
    return dict(label=(0.0, "EVERYTHING ARRIVES 10x BIGGER", "10x"))

def S_burger(c, t, k):
    if t < 5.2:
        order_shot(c, t, "BURGER", "$4.99", lambda cc: burger(cc, 0, 30, 0.45), 4.2); return dict(label=(4.2, "YOU ORDER A BURGER", "BURGER"))
    drive(c)
    pallet(c, 640, 1880, 760)
    burger(c, 640, 1760 - 50, 1.6)
    person(c, "man", COURIER, 120, 1900, 0.85, "shocked", "front")
    person(c, "kid", ME, 980, 1910, 0.8, "happy", "front", dict(L=(150, 165, False), R=(150, 165, False)))
    return dict(label=(5.2, "IT COMES ON A PALLET", "PALLET"))

def S_month(c, t, k):
    P.wall(c, 0, 0, W, 1460, "paint", "#d8f3e6"); P.floor(c, 0, 1460, W, H, "wood")
    P.wall_clock(c, 860, 380, 1.4, 6 + int(t * 9) % 12, 0)
    burger(c, 470, 1520, 1.9)
    day = max(1, min(30, 1 + int((t - 6.7) / 1.4 * 29)))
    for i in range(int(day / 4)):      # bite marks
        bx = 470 + 380 - i * 60; c.arc(bx, 1420 + 30 * (i % 2), 70, 0, 6.3); c.set_source_rgb(*H_("#d8f3e6")); c.fill()
    c.save(); c.translate(780, 640); A = Art(c, 6, OLC); A.poly([(-120, -140), (120, -140), (120, 140), (-120, 140)], H_("#ffffff"))
    A.poly([(-120, -140), (120, -140), (120, -70), (-120, -70)], H_("#e23b3b")); day = 1 + int((t - 6.7) / 1.4 * 29); text(c, f"DAY {min(30, max(1, day))}", 0, 60, 70, OLC); c.restore()
    person(c, "kid", ME, 860, 1920, 0.9, "happy", "front", dict(L=(100, 150, False)))
    return dict(label=(6.88, "YOU EAT FOR A MONTH", "MONTH"))

def S_smart(c, t, k):
    bedroom(c, poster=True)
    zoomto(c, 2.2, 520, 1180)
    person(c, "kid", ME, 520, 1840, 1.0, "smug", "front", dict(L=(35, -83, True), R=(35, -83, True, "phone_text")))
    return dict(label=(8.24, "THEN YOU GET SMART", "SMART"))

def S_order(c, t, k):
    phone_ui(c, t, [("TOY CAR", 9.84), ("1:24 scale", 10.0), ("$9.99", 10.16)], tap=(0, 0, 10.7))
    c.save(); c.translate(560, 760); toycar(c, 0, 0, 2.2); c.restore()
    return {}

def S_lambo(c, t, k):
    drive(c)
    lambo(c, 560, 1700, 1.45)
    for i in range(5):
        ph = (t * 1.2 + i * 0.2) % 1; x = 200 + i * 170
        c.save(); c.translate(x, 1350 - 60 * (i % 2)); c.scale(0.5 + ph, 0.5 + ph); c.set_source_rgba(1, 0.95, 0.4, 1 - ph)
        for a in range(4): c.move_to(0, 0); c.line_to(math.cos(a * 1.57) * 40, math.sin(a * 1.57) * 40); c.line_to(math.cos(a * 1.57 + 0.3) * 10, math.sin(a * 1.57 + 0.3) * 10)
        c.fill(); c.restore()
    parcel(c, 150, 1880, 180, 120, 1.0)
    person(c, "kid", ME, 960, 1910, 0.8, "shocked" if t < 13.0 else "happy", "front", dict(L=(150, 165, False), R=(150, 165, False)))
    return dict(label=(12.64, "REAL LAMBORGHINI", "LAMBORGHINI"))

def S_hoop(c, t, k):
    if t < 16.0:
        order_shot(c, t, "TINY GOLD RING", "$15", lambda cc: ring(cc, 0, 20, 1.3), 14.8); return dict(label=(14.8, "A TINY GOLD RING?", "RING?"))
    drive(c)
    zoomto(c, 1.25, 540, 1500)
    sway = 30 * math.sin(t * 9)
    person(c, "kid", ME, 540 + sway * 0.3, 1900, 1.05, "happy", "front", dict(L=(70, 150, False), R=(70, 150, False)))
    hoop(c, 540 + sway, 1460, 330, 70)
    return dict(label=(16.4, "GOLD HULA HOOP", "GOLD"))

def S_sell(c, t, k):
    drive(c)
    zoomto(c, 1.2, 540, 1500)
    BUYER = guy(88, hstyle="slick", moutfit="shirt", top=H_("#2a3142"), top2=H_("#ffffff"), pants=H_("#2a3142"))
    person(c, "man", BUYER, 260, 1900, 0.95, "happy", "front", dict(R=(80, 70, False)))
    hoop(c, 260, 1400, 260, 60)
    person(c, "kid", ME, 800, 1900, 0.95, "happy", "front", dict(L=(150, 165, False), R=(150, 165, False)))
    if t > 18.5: money_rain(c, t, 24, seed=4, speed=600)
    return dict(counter=(540, 1180, 50000, 1.0) if t > 18.5 else None, label=(17.6, "YOU SELL IT", "SELL") if t < 18.5 else (18.5, "FOR $50,000", "$50,000"))

def S_doll(c, t, k):
    if t < 20.72:
        order_shot(c, t, "DOLLHOUSE", "$29", lambda cc: dollhouse(cc, 0, 120, 0.3), 19.8); return dict(label=(19.8, "A DOLLHOUSE?", "DOLLHOUSE?"))
    c.set_source_rgb(*H_("#8fd3ff")); c.paint()
    zoomto(c, 1.45, 700, 1300)
    A = Art(c, 6, OLC); A.poly([(-400, 1500), (W + 400, 1500), (W + 400, H + 400), (-400, H + 400)], H_("#5fbf6a"), ol=False)
    dollhouse(c, 540, 1700, 1.55)
    # you, waving from the top window
    c.save(); c.rectangle(540 + 140 * 1.55 - 60 * 1.55, 1700 - 380 * 1.55, 120 * 1.55, 120 * 1.55); c.clip()
    person(c, "kid", ME, 540 + 140 * 1.55, 1700 - 160 * 1.55, 0.36, "happy", "front", dict(R=(120, 165, False))); c.restore()
    return dict(label=(20.72, "YOU LIVE IN IT NOW", "LIVE"))

def S_mom(c, t, k):
    drive(c)
    zoomto(c, 1.5, 540, 1350)
    person(c, "mom", MUM, 540, 1900, 1.0, "angry", "front", dict(L=(42, -55, False), R=(42, -55, False)))
    return dict(label=(22.28, "MOM'S FURIOUS", "FURIOUS"))

def S_neigh(c, t, k):
    drive(c)
    zoomto(c, 1.45, 420, 1500)
    lambo(c, 760, 1880, 1.1)
    P.fence(c, 0, 520, 1700, 2.0)
    person(c, "man", NEIGH_M, 160, 1820, 0.75, "angry", "3q")
    person(c, "mom", NEIGH_W, 380, 1820, 0.72, "sad", "3q")
    return dict(label=(23.76, "JEALOUS", "JEALOUS"))

def S_care(c, t, k):
    drive(c)
    lambo(c, 540, 1880, 1.4)
    person(c, "kid", ME, 520, 1690, 0.85, "smug", "front", dict(L=(42, -55, False), R=(42, -55, False), legs="sit"))
    shades(c, "kid", 520, 1690, 0.85)
    return dict(label=(25.33, "YOU DON'T CARE", "CARE"))

def S_van(c, t, k):
    c.set_source_rgb(*H_("#8fd3ff")); c.paint()
    P.house(c, 220, 1300, 1.5, "#2bb5a5"); P.house(c, 880, 1300, 1.5, "#ffb020"); P.road(c, 0, W, 1300, 1.6)
    vx = -500 + 880 * ease(min(1, (t - 26.3) / 1.4))
    van(c, vx, 1640, 1.2)
    person(c, "kid", ME, 900, 1900, 0.85, "unsure" if t < 27.9 else "scared", "3q")
    return dict(label=(27.2, "DELIVERY VAN", "VAN"))

def S_history(c, t, k):
    phone_ui(c, t, [("ORDERED LAST NIGHT:", 28.9), ("1x Pet Hamster", 29.9), ("ARRIVING NOW", 30.5)])
    return dict(label=(29.9, "WAIT...", "WAIT..."))

def S_reveal(c, t, k):
    c.set_source_rgb(*H_("#8fd3ff")); c.paint()
    zoomto(c, 1.3, 540, 1180)
    P.road(c, 0, W, 1300, 1.6)
    van(c, 760, 1900, 1.5, open_=min(1, (t - 31.0) / 0.4))
    # a giant hamster squeezing out of the back of the van
    pk = ease(min(1, max(0, (t - 31.1) / 0.6)))
    if pk > 0: hamster(c, 400 - 40 * pk, 1950, 0.7 + 0.4 * pk, t)
    return dict(label=(31.24, "A PET HAMSTER", "HAMSTER"))

def S_bus(c, t, k):
    if t < 34.2:    # wide street shot: the hamster parked next to a real bus, same size
        sc = 0.55
        c.set_source_rgb(*H_("#8fd3ff")); c.paint()
        A = Art(c, 6, OLC); A.poly([(0, 1750 - 600 * sc), (W, 1750 - 600 * sc), (W, H), (0, H)], H_("#9a958c"), ol=False)
        c.save(); c.translate(540, 1750); c.scale(sc, sc); c.translate(-540, -1920)
        P.house(c, -300, 1320, 2.0, "#7b5cff"); P.house(c, 540, 1320, 2.0, "#e2734a"); P.house(c, 1380, 1320, 2.0, "#2bb5a5")
        A2 = Art(c, 6, OLC); A2.poly([(-1000, 1320), (2100, 1320), (2100, 2000), (-1000, 2000)], H_("#9a958c"), ol=False)
        bus(c, 994, 1800, 1.0); hamster(c, 85, 1800, 0.95, t)
        c.restore()
        return dict(label=(32.8, "SIZE OF A BUS", "BUS"))
    drive(c)
    eat = (t - 34.3)
    lam_k = max(0, min(1, eat / 0.9))
    hamster(c, 420, 1960, 1.15, t, chew=max(0, eat))
    if t >= 34.2 and lam_k < 1:      # the hamster munches your Lamborghini like a snack
        c.save(); c.translate(420 + 60, 1960 - 300 * 1.15); c.rotate(-0.3); c.scale(1 - lam_k * 0.7, 1); lambo(c, 0, 0, 0.42); c.restore()
    if t >= 34.2: person(c, "kid", ME, 930, 1900, 0.7, "shocked", "front", dict(L=(130, 175, False), R=(130, 175, False)))
    return dict(label=(32.8, "SIZE OF A BUS", "BUS") if t < 34.6 else (34.64, "AND HUNGRY", "HUNGRY"))

def S_ask(c, t, k):
    drive(c)
    parcel(c, 540, 1700, 640, 560, 1.0, "10x")
    def post(c2):
        s = 1 + 0.05 * math.sin(t * 6)
        c2.save(); c2.translate(540, 860); c2.scale(s, s)
        A = Art(c2, 10, OLC); A.shape(lambda cc: rrect(cc, -460, -190, 460, 190, 60), H_("#1f2a5a")); c2.restore()
        text_c(c2, "WHAT WOULD YOU", 540, 830, 70, "#ffffff"); text_c(c2, "ORDER FIRST?", 540, 930, 96, "#ffd23f")
        c2.save(); c2.translate(880, 1780 + 25 * math.sin(t * 7))
        A2 = Art(c2, 8, OLC); A2.poly([(-50, -100), (50, -100), (50, 0), (110, 0), (0, 110), (-110, 0), (-50, 0)], H_("#ffd23f")); c2.restore()
    return dict(post=post)


def S_online(c, t, k):
    # "Everything you order online..." : scrolling a shop full of stuff on your phone
    c.set_source_rgb(*H_("#bfe3ff")); c.paint()
    A = Art(c, 8, OLC)
    c.save(); c.translate(540, 1020); c.rotate(math.radians(-3))
    A.shape(lambda cc: rrect(cc, -330, -640, 330, 640, 70), H_("#15161c"))
    c.set_source_rgb(1, 1, 1); rrect(c, -300, -560, 300, 600, 40); c.fill()
    c.save(); rrect(c, -300, -440, 300, 600, 30); c.clip()
    scroll = (t * 260) % 560
    items = [(lambda cc: burger(cc, 0, 10, 0.28)), (lambda cc: toycar(cc, 0, 20, 1.2)), (lambda cc: ring(cc, 0, 0, 1.0)),
             (lambda cc: dollhouse(cc, 0, 90, 0.2)), (lambda cc: hamster(cc, 0, 80, 0.14)), (lambda cc: parcel(cc, 0, 60, 120, 100))]
    for i in range(12):
        col, row = i % 2, i // 2
        x, y = -140 + col * 280, -340 + row * 280 - scroll
        A2 = Art(c, 4, OLC); A2.shape(lambda cc, x=x, y=y: rrect(cc, x - 120, y - 120, x + 120, y + 120, 20), H_("#f4f5fa"))
        c.save(); c.translate(x, y); items[i % len(items)](c); c.restore()
    c.restore()
    A.poly([(-300, -560), (300, -560), (300, -440), (-300, -440)], H_("#ff8a1e"), ol=False); text(c, "QUICKSHIP", 0, -480, 52, (1, 1, 1))
    c.restore()
    A.limb([(980, 2100), (720, 1560)], 120, H_("#ff8a1e")); A.ell(700, 1500 - 30 * math.sin(t * 6), 66, 86, ME["skin"])
    return dict(label=(0.0, "EVERYTHING YOU ORDER ONLINE", "ONLINE"))

def S_arrive(c, t, k):
    # "...arrives ten times bigger": a normal box next to YOUR box
    drive(c)
    parcel(c, 230, 1820, 150, 120, 1.0, None)
    text_c(c, "NORMAL", 230, 1630, 52, "#ffffff", 8)
    grow = min(1, (t - 1.9) / 0.5)
    parcel(c, 700, 1830, 620 * (0.3 + 0.7 * grow), 620 * (0.3 + 0.7 * grow), 1.0, "10x")
    if grow >= 1: text_c(c, "YOURS", 700, 1110, 70, "#ffd23f", 10)
    return dict(label=(1.9, "ARRIVES 10x BIGGER", "10x"))

def S_twodays(c, t, k):
    c.set_source_rgb(*H_("#fff3e0")); c.paint()
    c.save(); c.translate(540, 900); A = Art(c, 7, OLC)
    A.poly([(-220, -240), (220, -240), (220, 240), (-220, 240)], H_("#ffffff")); A.poly([(-220, -240), (220, -240), (220, -110), (-220, -110)], H_("#e23b3b"))
    d = 1 + int(min(1, (t - 11.36) / 0.7) * 2); text(c, "DAY", 0, -150, 64, (1, 1, 1)); text(c, str(d), 0, 150, 240, OLC); c.restore()
    text_c(c, "2 DAYS LATER...", 540, 1450, 90, "#ffd23f")
    return {}

def S_realize(c, t, k):
    drive(c)
    zoomto(c, 2.4, 900, 1250)
    person(c, "kid", ME, 900, 1900, 0.85, "shocked", "front")
    return dict(label=(28.72, "WHAT DID YOU ORDER LAST NIGHT?", "LAST"))

SHOTS = [
    (0.00, 1.88, S_online, "tilt_down"), (1.88, 3.98, S_arrive, "push"), (3.98, 6.70, S_burger, "pan_r"), (6.70, 8.22, S_month, "pull"), (8.22, 9.82, S_smart, "crash"),
    (9.82, 11.32, S_order, "tilt_down"), (11.32, 12.60, S_twodays, "crash"), (12.60, 14.60, S_lambo, "push"), (14.60, 17.56, S_hoop, "dutch"), (17.56, 19.66, S_sell, "pull"),
    (19.66, 21.98, S_doll, "tilt_up"), (21.98, 23.72, S_mom, "push"), (23.72, 25.30, S_neigh, "pan_l"), (25.30, 26.30, S_care, "slow"),
    (26.30, 28.70, S_van, "pan_r"), (28.70, 29.86, S_realize, "crash"), (29.86, 30.96, S_history, "push"), (30.96, 32.44, S_reveal, "crash"), (32.44, 35.44, S_bus, "pull"),
    (35.44, END, S_ask, "slow"),
]

def frame_at(t):
    for (t0, t1, fn, move) in SHOTS:
        if t0 <= t < t1: break
    k = (t - t0) / (t1 - t0)
    s0, s1, x0, x1, y0, y1, r0, r1 = MOVES[move]; e = k ** 2.5 if move == "crash" else ease(k)
    s, dx, dy, rot = s0 + (s1 - s0) * e, x0 + (x1 - x0) * e, y0 + (y1 - y0) * e, r0 + (r1 - r0) * e
    if fn is S_bus and 34.3 <= t < 35.0: dx += 12 * math.sin(t * 80)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.set_source_rgb(0, 0, 0); c.paint()
    c.save(); c.translate(W / 2 + dx, H / 2 + dy); c.rotate(math.radians(rot)); c.scale(s, s); c.translate(-W / 2, -H / 2)
    ex = fn(c, t, k) or {}
    if ex.get("counter"):
        cx, cy, v, sc = ex["counter"]; counter(c, cx, cy, v, 1.0, sc)
    c.restore(); surf.flush()
    img = np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data()).copy()
    s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4); c2 = cairo.Context(s2)
    if ex.get("post"): ex["post"](c2)
    if ex.get("label") and t >= ex["label"][0]:
        lt, w_, kw = ex["label"]; label(c2, w_, kw, (t - lt) / 0.25 if lt > 0 else 1.0)
    s2.flush()
    return img

def chomp():
    out = np.zeros(int(1.0 * SR))
    for i in range(5):
        n = int(0.1 * SR); x = np.random.randn(n) * env(n, 0.002, 0.03)
        j = int(i * 0.18 * SR); out[j:j + n] += x * 0.7
    return out
def honk():
    n = int(0.5 * SR); tt = np.arange(n) / SR
    return (np.sign(np.sin(2 * np.pi * 330 * tt)) + np.sign(np.sin(2 * np.pi * 415 * tt))) * 0.15 * np.minimum(1, tt / 0.01) * np.exp(-np.maximum(0, tt - 0.35) * 20)
def make_fx():
    np.random.seed(9); fx = np.zeros(int((END + 1) * SR))
    for (t0, *_r) in SHOTS[1:]: place(fx, t0 - 0.15, whoosh(), 0.10)
    place(fx, 0.0, thud(), 0.6); place(fx, 0.1, pop(), 0.3)
    place(fx, 5.88, thud(), 0.5); place(fx, 6.9, chomp(), 0.4)
    place(fx, 10.7, pop(), 0.4); place(fx, 10.8, ding(1760, 0.5), 0.35)
    place(fx, 12.9, ding(1568, 0.9), 0.4); place(fx, 16.4, ding(2093, 0.7), 0.35)
    place(fx, 18.5, cash(), 0.55); place(fx, 20.0, pop(), 0.3); place(fx, 22.3, thud() * 0.5, 0.35)
    place(fx, 27.2, honk(), 0.4); place(fx, 29.9, ding(660, 0.8), 0.35)
    place(fx, 31.1, thud(), 0.7); place(fx, 34.3, chomp(), 0.6)
    place(fx, 35.5, pop(), 0.35)
    return fx[:int(END * SR)]

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "sheet"
    if mode == "sheet":
        ts = sys.argv[2:] and list(map(float, sys.argv[2:])) or [x for (t0, t1, *_r) in SHOTS for x in (t0 + 0.4 * (t1 - t0), t1 - 0.1)]
        tiles = []
        for t in ts:
            f = cv2.resize(frame_at(t)[:, :, :3], (216, 384)); cv2.putText(f, f"{t:.1f}", (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2); tiles.append(f)
        while len(tiles) % 7: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite("/home/claude/tenx_sheet.png", np.vstack([np.hstack(tiles[i:i + 7]) for i in range(0, len(tiles), 7)]))
    elif mode == "still":
        for t in map(float, sys.argv[2:]): cv2.imwrite(f"/tmp/x_{t:.2f}.png", cv2.resize(frame_at(t)[:, :, :3], (540, 960)))
    elif mode == "video":
        write_wav("/home/claude/tenx_fx.wav", make_fx())
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "/home/claude/tenx_video.mp4"], stdin=subprocess.PIPE)
        for f in range(int(END * FPS)): p.stdin.write(frame_at(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print("frames done")
