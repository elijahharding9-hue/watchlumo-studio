"""Every Door: shots 4b-11, rebuilt to the owner's rules (full-screen places, Jake DOING something, props in his hands)."""
import math, random
from doors3 import *          # sets, outfits, render
from doors3 import _ski_head  # noqa
from doors import portal_door, hallway_home, japan
from doors2 import croissant
from styles import Art, dark
from fx import react, sparkles, speedlines, outline_text, motion_lines, dust
from bro import bubble, text, rrect
from handpos import hands
import pieces as P

MOMST = MUM

def snow_puffs(c, x0, x1, y, n=24, seed=3):
    rnd = random.Random(seed); A = Art(c, 5, OLC)
    for i in range(n):
        px = rnd.uniform(x0, x1); py = y + rnd.uniform(-40, 30); r = rnd.uniform(18, 40)
        A.ell(px, py, r, r * 0.8, H_("#ffffff"))

# 4b ---------------------------------------------------------------------------------------------
def d4b(c, L, t, k):      # "...and you're right back home."
    loc(c, "bedroom", t)
    portal_door(c, 800, GY + 10, 0.85, lambda cc, tt: snow_slope(cc, tt), open_k=0.15, col="#2e6fe0", t=t, glow=False)
    snow_puffs(c, 620, 1000, GY + 40, 26)
    x, fy = 340, 1840
    def kid_(cc):
        shadow(cc, x, fy, 140)
        cc.save(); cc.translate(x, fy); cc.rotate(-0.08); cc.translate(-x, -fy)
        actor(cc, "kid", SKI, x, fy, 0.95, [(0, dict(exp="happy", pose=dict(L=(112, 140, False), R=(112, 140, False))))], t)
        cc.restore()
    L.append(kid_)
    L.append(lambda cc: sparkles(cc, x, 1150, t, 8, 260, 1.0, seed=4))
    return "RIGHT BACK HOME!", "HOME!"

# 5 ----------------------------------------------------------------------------------------------
def eiffel_view(c, t):
    grad(c, 0, H, "#79bfff", "#ffe7c4"); clouds(c, t, 600, 4, seed=3, speed=6); birds(c, t, 3, 500)
    A = Art(c, 6, OLC)
    c.set_source_rgba(0.85, 0.8, 0.75, 0.6); c.rectangle(0, 1150, W, 400); c.fill()        # haze over the city
    rnd = random.Random(5)
    for i in range(46):        # Paris rooftops far below
        x = rnd.uniform(-40, W); y = rnd.uniform(1170, 1380); w = rnd.uniform(40, 80)
        A.poly([(x, y), (x + w, y), (x + w, y + 50), (x, y + 50)], H_(rnd.choice(["#efe0c4", "#f6ead6", "#e3cfaa"])))
        A.poly([(x - 5, y), (x + w + 5, y), (x + w - 6, y - 18), (x + 6, y - 18)], H_("#7d8aa0"))
    c.set_source_rgb(*H_("#5aa0e0")); c.set_line_width(28); c.move_to(-20, 1300); c.curve_to(300, 1240, 700, 1360, W + 20, 1270); c.stroke()   # the Seine
    # the top of the tower rising behind you: bronze lattice + antenna
    bro_ = H_("#8a6440")
    A.poly([(330, 1420), (750, 1420), (600, 560), (480, 560)], bro_)
    for i in range(7):
        y0 = 1420 - i * 123; y1 = y0 - 123
        wa = 210 - (210 - 60) * (i / 7); wb = 210 - (210 - 60) * ((i + 1) / 7)
        A.limb([(540 - wa, y0), (540 + wb, y1)], 6, dark(bro_, 0.7)); A.limb([(540 + wa, y0), (540 - wb, y1)], 6, dark(bro_, 0.7))
    A.poly([(470, 560), (610, 560), (590, 500), (490, 500)], dark(bro_, 0.85))
    A.limb([(540, 500), (540, 330)], 12, H_("#6b4f3a")); A.ell(540, 330, 14, 14, H_("#e23b3b"))
    # viewing deck: railing + floor
    A.poly([(-20, 1520), (W + 20, 1520), (W + 20, H + 20), (-20, H + 20)], H_("#7a6550"))
    for x in range(-20, W + 40, 90): A.limb([(x, 1520), (x - 60, H)], 4, H_("#6a5644"))
    A.limb([(-20, 1360), (W + 20, 1360)], 14, H_("#5d4632"))
    for x in range(20, W, 60): A.limb([(x, 1360), (x, 1520)], 7, H_("#5d4632"))

def d5n(c, L, t, k):      # "After that, life gets amazing. You eat breakfast at the top of the Eiffel Tower..."
    eiffel_view(c, t)
    x, fy = 540, 1830
    P.chair(c, x, fy, 1.4, "#e23b3b")
    pose = dict(R=(100, 150, False))
    hp = hands("kid", ME, x, fy, 0.95, dict(pose, legs="sit"))
    L.append(lambda cc: actor(cc, "kid", ME, x, fy, 0.95, [(0, dict(exp="happy", pose=dict(pose, legs="sit")))], t))
    L.append(lambda cc: croissant(cc, hp["R"][0] + 10, hp["R"][1] - 40, 0.75))
    def table_fg(cc):
        P.table(cc, x, 1920, 1.55, "#ffffff", w=420, h=200, cloth="#ffffff")
        A = Art(cc, 6, OLC)
        A.ell(x - 150, 1575, 90, 22, H_("#ffffff")); croissant(cc, x - 150, 1560, 0.55)      # breakfast plate
        A.poly([(x + 120, 1470), (x + 180, 1470), (x + 172, 1580), (x + 128, 1580)], H_("#ffb12e"))   # orange juice
        A.ell(x + 150, 1470, 30, 8, H_("#ffd36a"))
    L.append(("fg", table_fg))
    return "BREAKFAST ON THE EIFFEL TOWER", "EIFFEL"

# 6 ----------------------------------------------------------------------------------------------
def d6n(c, L, t, k):      # "...and by lunch, you're having sushi in Japan."
    sushi_bar(c, t)
    x, fy = 520, 1560
    pose = dict(R=(100, 150, False))
    hp = hands("kid", ME, x, fy, 0.95, dict(pose, legs="sit"))
    L.append(lambda cc: actor(cc, "kid", ME, x, fy, 0.95, [(0, dict(exp="happy", pose=dict(pose, legs="sit")))], t))
    def chop(cc):
        hx, hy = hp["R"]
        A = Art(cc, 4, OLC)
        A.limb([(hx - 6, hy), (hx + 70, hy - 170)], 9, H_("#c98a4a")); A.limb([(hx + 10, hy + 4), (hx + 96, hy - 160)], 9, H_("#c98a4a"))
        sushi(cc, hx + 86, hy - 182, 0.75)
    L.append(chop)
    def counter(cc):
        A = Art(cc, 7, OLC)
        A.poly([(-20, 1300), (W + 20, 1300), (W + 20, 1380), (-20, 1380)], H_("#b07a45"))
        A.poly([(-20, 1380), (W + 20, 1380), (W + 20, 1640), (-20, 1640)], H_("#8a5a2b"))
        for i in range(7):
            px = (i * 180 + t * 120) % (W + 180) - 90
            if abs(px - x) < 90: continue
            A.ell(px, 1290, 70, 20, H_(["#e23b3b", "#2b7bd6", "#ffd23f"][i % 3])); A.ell(px, 1270, 40, 16, H_("#ffffff")); A.ell(px, 1262, 36, 10, H_("#ff8a5a"), ol=False)
        A.ell(x, 1300, 100, 24, H_("#2b2b3a")); sushi(cc, x - 40, 1285, 0.5); sushi(cc, x + 40, 1285, 0.5)    # his own plate
    L.append(("fg", counter))
    return "SUSHI IN JAPAN", "JAPAN"

# 7 ----------------------------------------------------------------------------------------------
BX, BY = 930, 980
def d7n(c, L, t, k):      # "Even school's easy now. You open your wardrobe... and slide straight into your seat, just as the bell rings."
    loc(c, "classroom", t)
    P.wardrobe(c, 960, 1640, 1.3, "#d9a27a", open_door=True)
    from doors2 import CLASSMATES
    for i, (bx, st) in enumerate(zip((150, 330), CLASSMATES)):
        L.append(lambda cc, bx=bx, st=st, i=i: actor(cc, "kid", st, bx, 1640, 0.62, [(0, dict(exp="unsure", pose=dict(legs="sit")))], t, seed=i))
        L.append(lambda cc, bx=bx: P.table(cc, bx, 1660, 0.8, "#e0c49a", w=300, h=170))
        L.append(lambda cc, bx=bx: react(cc, bx + 40, 1120, "!", 0.5, 0.8))
    x, fy = 600, 1860
    P.chair(c, x, fy, 1.35, "#2b7bd6")
    def slide(cc):
        A = Art(cc, 0, OLC)
        for i, yy in enumerate((1330, 1400, 1470, 1540)):
            cc.set_source_rgba(1, 1, 1, 0.9); cc.set_line_width(14 - i * 2); cc.set_line_cap(1)
            cc.move_to(x + 170, yy); cc.line_to(x + 330 - i * 20, yy); cc.stroke()
            cc.set_source_rgb(*OLC); cc.set_line_width(3); cc.move_to(x + 170, yy + 9 - i); cc.line_to(x + 330 - i * 20, yy + 9 - i); cc.stroke()
        dust(cc, x + 200, 1820, 0.4, 160)
    L.append(slide)
    L.append(lambda cc: actor(cc, "kid", ME, x, fy, 0.95, [(0, dict(exp="smug", pose=dict(legs="sit")))], t))
    L.append(("fg", lambda cc: P.table(cc, x, 1920, 1.4, "#e0c49a", w=380, h=190)))
    def bell(cc):
        A = Art(cc, 6, OLC); A.ell(BX, BY, 66, 66, H_("#ffd23f")); A.ell(BX, BY, 20, 20, OLC)
        for a in (-0.6, 0, 0.6):
            A.limb([(BX + 95 * math.sin(a + 3.3), BY + 95 * math.cos(a + 3.3)), (BX + 130 * math.sin(a + 3.3), BY + 130 * math.cos(a + 3.3))], 6, OLC)
        outline_text(cc, "RIIING!", BX - 230, BY + 20, 70, "#e23b3b", 10, -0.1)
    L.append(bell)
    return "SLIDE INTO YOUR SEAT", "SEAT"

# 8 ----------------------------------------------------------------------------------------------
def d8n(c, L, t, k):      # "But there's one thing you forgot to tell anyone."
    loc(c, "bedroom", t)
    c.set_source_rgba(0.95, 0.5, 0.2, 0.2); c.paint()          # evening light
    x, fy = 380, 2250
    L.append(lambda cc: actor(cc, "kid", ME, x, fy, 1.45, [(0, dict(exp="unsure", pose=dict(L=(30, 128, False), R=(30, 128, False))))], t))
    L.append(lambda cc: react(cc, x + 190, 980, "sweat", 0.5, 1.2))
    def thought(cc):
        A = Art(cc, 7, OLC)
        for (tx, ty, r) in ((620, 1060, 22), (680, 980, 34)): A.ell(tx, ty, r, r, H_("#ffffff"))
        A.ell(820, 720, 230, 190, H_("#ffffff"))
        P.door(cc, 820, 880, 0.75, "#2e6fe0", "ajar", inside="#3fa7ff")         # his bedroom door...
        for i in range(9):                                                      # ...with the ocean leaking out
            rr = random.Random(i); A.ell(840 + rr.uniform(-30, 70), 870 - rr.uniform(0, 260), rr.uniform(10, 20), rr.uniform(10, 20), H_("#7fd3ff"))
        outline_text(cc, "!", 960, 600, 120, "#e23b3b", 10)
    L.append(thought)
    return "ONE THING YOU FORGOT...", "FORGOT..."

# 9 ----------------------------------------------------------------------------------------------
def _reach(kind, st, x, fy, sc, target, view):
    best = None
    for a1 in range(30, 121, 10):
        for a2 in range(30, 151, 10):
            hp = hands(kind, st, x, fy, sc, dict(R=(a1, a2, False)), view=view)["R"]
            if hp is None: continue
            d = (hp[0] - target[0]) ** 2 + (hp[1] - target[1]) ** 2
            if best is None or d < best[0]: best = (d, a1, a2)
    return best[1], best[2]

DOOR9 = (680, 0.85, 0.28)       # x, scale, open
def d9n(c, L, t, k):      # "That evening, your mom comes to call you for dinner... and opens your bedroom door."
    hallway_home(c, t)
    c.set_source_rgba(0.95, 0.5, 0.2, 0.16); c.paint()
    dx, ds, ok = DOOR9
    portal_door(c, dx, GY + 10, ds, lambda cc, tt: big_wave(cc, tt), open_k=ok, col="#2e6fe0", t=t, glow=False)
    w = 420 * ds; pw = w * (1 - ok); handle = (dx - w / 2 + pw - 40 * ds, GY + 10 - 900 * ds / 2)
    A = Art(c, 5, OLC)
    rnd = random.Random(2)
    for i in range(22):       # sea water splashing out of the gap onto the floor
        px = dx + w / 2 - rnd.uniform(0, w - pw) - 10; py = GY + 10 - rnd.uniform(0, 500)
        A.ell(px + rnd.uniform(0, 60), py, rnd.uniform(8, 18), rnd.uniform(10, 22), H_("#7fd3ff"))
    A.ell(dx + 120, GY + 60, 210, 40, H_("#7fd3ff"))
    mx, mfy = 470, 1900
    a1, a2 = _reach("mom", MOMST, mx, mfy, 1.0, handle, "back")
    L.append(lambda cc: (shadow(cc, mx, mfy, 150), actor(cc, "mom", MOMST, mx, mfy, 1.0, [(0, dict(exp="happy", view="back", pose=dict(R=(a1, a2, False))))], t)))
    L.append(lambda cc: bubble(cc, 290, 720, "Dinner's ready!", 1.0, 52, (0.4, 1)))
    return "MOM OPENS YOUR DOOR", "MOM"

# 10 ---------------------------------------------------------------------------------------------
def d10n(c, L, t, k):     # "Now she's in Hawaii... on a surfboard... screaming your name."
    big_wave(c, t)
    portal_door(c, 880, 1180, 0.36, lambda cc, tt: (hallway_home(cc, tt), cc.set_source_rgba(0.95, 0.5, 0.2, 0.16), cc.paint()), open_k=0.0, col="#2e6fe0", t=t, glow=False)
    bx, by = 470, 1420
    L.append(lambda cc: surfboard(cc, bx, by, 1.1, -0.12, "#ff6fb0"))
    L.append(lambda cc: actor(cc, "mom", MOMST, bx, by - 20, 0.85, [(0, dict(exp="shocked", pose=dict(L=(78, 95, False), R=(78, 95, False)), shake=4))], t))
    def spray(cc):
        rnd = random.Random(int(t * 12)); A = Art(cc, 4, OLC)
        for i in range(30):
            A.ell(bx - 300 - rnd.uniform(0, 240), by - rnd.uniform(-20, 200), rnd.uniform(10, 22), rnd.uniform(10, 22), H_("#eaf8ff"))
    L.append(spray)
    L.append(lambda cc: outline_text(cc, "JAAAKE!!!", 540, 420, 140, "#ffd23f", 14, -0.06))
    return "MOM'S IN HAWAII", "HAWAII"

# 11 ---------------------------------------------------------------------------------------------
def d11n(c, L, t, k):     # "So which door would YOU open first?"
    hallway_home(c, t)
    for x, inside, col in ((200, lambda cc, tt: big_wave(cc, tt), "#2e6fe0"), (540, lambda cc, tt: snow_slope(cc, tt), "#2bb5a5"), (880, lambda cc, tt: japan(cc, tt), "#e23b3b")):
        portal_door(c, x, 1640, 0.66, inside, 1.0, col, t)
    def card(cc):
        Art(cc, 10, OLC).shape(lambda q: rrect(q, 80, 560, 1000, 880, 60), H_("#1f2a5a"))
        outline_text(cc, "SO WHICH DOOR WOULD", 540, 670, 62, "#ffffff", 8); outline_text(cc, "YOU OPEN FIRST?", 540, 790, 92, "#ffd23f", 10)
    L.append(card)
    for x, s in ((200, "HAWAII"), (540, "EVEREST"), (880, "JAPAN")):
        L.append(lambda cc, x=x, s=s: outline_text(cc, s, x, 1730, 54, "#ffffff", 8))
    return None, None

# extra shots so every line is shown ---------------------------------------------------------------
def d4c(c, L, t, k):      # "After that, life gets amazing."
    hallway_home(c, t)
    for x, inside in ((200, lambda cc, tt: big_wave(cc, tt)), (880, lambda cc, tt: japan(cc, tt))):
        portal_door(c, x, 1600, 0.6, inside, 0.8, "#2e6fe0", t)
    x, fy = 540, 1860
    L.append(lambda cc: (shadow(cc, x, fy, 150), actor(cc, "kid", ME, x, fy, 1.0, [(0, dict(exp="happy", pose=dict(L=(112, 140, False), R=(112, 140, False))))], t)))
    from fx import confetti
    L.append(lambda cc: confetti(cc, W, H, t, 0.0))
    return "LIFE GETS AMAZING", "AMAZING"

def d6b(c, L, t, k):      # "Even school's easy now."
    loc(c, "bedroom", t)
    x, fy = 400, 1870
    a1, a2 = _reach("kid", ME, x, fy, 1.0, (680, 1330), "front")
    L.append(lambda cc: (shadow(cc, x, fy, 150), actor(cc, "kid", ME, x, fy, 1.0, [(0, dict(exp="smug", pose=dict(R=(a1, a2, False))))], t)))
    def clock(cc):
        A = Art(cc, 7, OLC)
        P.drawers(cc, 825, 1640, 1.0, n=2, w=300, h=260)
        A.shape(lambda q: rrect(q, 690, 1230, 960, 1360, 26), H_("#2b2b3a"))
        outline_text(cc, "8:59", 825, 1300, 90, "#ff4d4d", 6)
        A.poly([(720, 1360), (930, 1360), (930, 1380), (720, 1380)], H_("#555a66"))
        pass
    L.append(clock)
    return "SCHOOL'S EASY NOW", "EASY"

def d6c(c, L, t, k):      # "You open your wardrobe..."
    loc(c, "bedroom", t)
    from locations import loc as _l
    portal_door(c, 680, GY + 10, 0.9, lambda cc, tt: _l(cc, "classroom", tt), open_k=0.35, col="#d9a27a", t=t, glow=True)
    A = Art(c, 7, OLC); A.poly([(470, 680), (890, 680), (900, 640), (460, 640)], H_("#b07a45"))      # wardrobe top
    mx, mfy = 330, 1880
    w = 420 * 0.9; pw = w * 0.65; handle = (680 - w / 2 + pw - 36, GY + 10 - 405); mx = 420
    a1, a2 = _reach("kid", ME, mx, mfy, 0.95, handle, "back")
    L.append(lambda cc: (shadow(cc, mx, mfy, 140), actor(cc, "kid", ME, mx, mfy, 0.95, [(0, dict(exp="happy", view="back", pose=dict(R=(a1, a2, False))))], t)))
    L.append(lambda cc: outline_text(cc, "WARDROBE", 680, 600, 64, "#ffffff", 8))
    return None, None

def d8b(c, L, t, k):      # "That evening, your mom comes to call you for dinner..."
    loc(c, "kitchen", t)
    c.set_source_rgba(0.95, 0.5, 0.2, 0.18); c.paint()
    mx, mfy = 540, 1900
    pose = dict(R=(70, 80, False))
    hp = hands("mom", MOMST, mx, mfy, 1.0, pose)
    L.append(lambda cc: (shadow(cc, mx, mfy, 150), actor(cc, "mom", MOMST, mx, mfy, 1.0, [(0, dict(exp="happy", pose=pose))], t)))
    def plate(cc):
        hx, hy = hp["R"]; A = Art(cc, 6, OLC)
        A.ell(hx + 30, hy - 10, 110, 26, H_("#ffffff")); A.ell(hx + 30, hy - 26, 70, 26, H_("#e8a03a"))
        for i in range(3): A.limb([(hx + 6 + i * 22, hy - 70), (hx + 14 + i * 22, hy - 120)], 5, H_("#ffffff"))   # steam
    L.append(plate)
    L.append(lambda cc: bubble(cc, 300, 760, "JAKE! DINNER!", 1.0, 56, (0.5, 1)))
    return "THAT EVENING...", "EVENING..."

SHEET = [("4b", d4b, "...and you're right back home."),
         ("4c", d4c, "After that, life gets amazing."),
         ("5", d5n, "After that, life gets amazing. You eat breakfast at the top of the Eiffel Tower..."),
         ("6", d6n, "...and by lunch, you're having sushi in Japan."),
         ("6b", d6b, "Even school's easy now."),
         ("6c", d6c, "You open your wardrobe..."),
         ("7", d7n, "Even school's easy now. You open your wardrobe... and slide straight into your seat, just as the bell rings."),
         ("8", d8n, "But there's one thing you forgot to tell anyone."),
         ("8b", d8b, "That evening, your mom comes to call you for dinner..."),
         ("9", d9n, "That evening, your mom comes to call you for dinner... and opens your bedroom door."),
         ("10", d10n, "Now she's in Hawaii... on a surfboard... screaming your name."),
         ("11", d11n, "So which door would YOU open first?")]

def still(fn):
    import cairocffi as cairo
    from bro import label
    img, cap = render(fn, 1.3, 0.6)
    if cap and cap[0]:
        s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, 1080, 1920, 4320); label(cairo.Context(s2), cap[0], cap[1], 1.0); s2.flush()
    return img[:, :, :3].copy()

if __name__ == "__main__":
    import sys, cv2, numpy as np
    names = sys.argv[1:] or [s[0] for s in SHEET]
    ims = []
    for n, fn, _ in SHEET:
        if n not in names: continue
        im = cv2.resize(still(fn), (360, 640)); cv2.putText(im, n, (12, 630), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 255), 3); ims.append(im)
    while len(ims) % 4: ims.append(np.zeros_like(ims[0]))
    rows = [np.hstack(ims[i:i + 4]) for i in range(0, len(ims), 4)]
    cv2.imwrite("/tmp/sheet.png", np.vstack(rows))
