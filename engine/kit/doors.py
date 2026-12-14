"""What If Every Door You Opened Took You Somewhere Random? (uses anim + fx + locations + polish)
python3 doors.py board | video"""
import sys, math, random, subprocess
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from bro import W, H, FPS, H_, OLC, ME, MUM, text, rrect, label, zoomto, back, ease, MOVES, whoosh, pop, ding, thud, env, place, write_wav, SR
from styles import Art
import pieces as P
from locations import loc, FG, GY, grad, soft_light, clouds, birds, vignette, floor_shadow, rug, skirting
from anim import actor, shadow
from fx import react, burst, speedlines, sparkles, dust, pop_in, outline_text, flash
from polish import floor_ao, new_layer, composite_chars, finish
from wardrobe import random_casual

# ---------------- new sets ----------------
def hallway_home(c, t=0):
    P.wall(c, 0, 0, W, GY, "stripes", "#f3e3c8", "#ead6b4"); P.floor(c, 0, GY, W, H, "wood"); skirting(c, GY)
    P.picture(c, 200, 620, 1.3, "family"); P.picture(c, 880, 560, 1.1, "landscape"); P.plant(c, 1000, 1540, 1.5)
    rug(c, 540, 1720, 380, 80, "#e23b3b", "#ffd23f"); soft_light(c, 540, 300, 800, (1, 0.96, 0.85), 0.2)

def everest(c, t=0):
    grad(c, 0, 1300, "#5aa9ff", "#e6f4ff")
    A = Art(c, 7, OLC)
    A.poly([(-100, 1300), (250, 520), (420, 760), (600, 300), (900, 820), (1200, 1300)], H_("#9aa8c0"))
    A.poly([(600, 300), (700, 480), (650, 470), (600, 560), (540, 440), (500, 520), (470, 470)], H_("#ffffff"))
    A.poly([(250, 520), (320, 680), (270, 650), (220, 700), (190, 650)], H_("#ffffff"))
    c.set_source_rgb(*H_("#ffffff")); c.move_to(0, 1350); c.curve_to(300, 1250, 700, 1300, W, 1260); c.line_to(W, H); c.line_to(0, H); c.fill()
    A.poly([(860, 1290), (868, 1080), (876, 1290)], H_("#7a7f8c")); A.poly([(868, 1080), (960, 1110), (868, 1140)], H_("#e23b3b"))   # summit flag
    rnd = random.Random(1)
    for i in range(70):    # snow blowing
        x = (rnd.uniform(0, W) + t * 300) % W; y = (rnd.uniform(0, H) + t * 120) % H
        c.arc(x, y, rnd.uniform(3, 8), 0, 6.3); c.set_source_rgba(1, 1, 1, 0.9); c.fill()

def paris(c, t=0):
    grad(c, 0, 1300, "#ffb88a", "#ffe8c4"); clouds(c, t, 260, 3, seed=6)
    A = Art(c, 7, OLC)
    x = 760   # Eiffel tower
    A.poly([(x - 170, 1300), (x - 40, 420), (x + 40, 420), (x + 170, 1300), (x + 100, 1300), (x, 900), (x - 100, 1300)], H_("#8a6a4f"))
    for y, w in ((1000, 130), (760, 80), (560, 50)): A.poly([(x - w, y), (x + w, y), (x + w, y + 24), (x - w, y + 24)], H_("#6b4f3a"))
    A.poly([(x - 10, 420), (x + 10, 420), (x, 300)], H_("#6b4f3a"))
    for i in range(4): A.poly([(i * 140 - 40, 1300), (i * 140 + 100, 1300), (i * 140 + 100, 1080), (i * 140 + 30, 1020), (i * 140 - 40, 1080)], H_(["#f3e3c8", "#e8d4b0", "#f6ead2", "#e0caa2"][i]))
    P.floor(c, 0, 1300, W, H, "tiles", "#d9cdb8")
    A.poly([(0, 1300), (W, 1300), (W, 1330), (0, 1330)], H_("#c0392b"))
    for i in range(6): A.poly([(i * 190, 1150), (i * 190 + 95, 1150), (i * 190 + 95, 1300), (i * 190, 1300)], H_("#c0392b" if i % 2 else "#ffffff"))   # cafe awning stripes

def japan(c, t=0):
    grad(c, 0, 1250, "#ffc3d8", "#fff0e6")
    A = Art(c, 7, OLC)
    A.poly([(150, 1250), (540, 520), (930, 1250)], H_("#7aa7d9")); A.poly([(540, 520), (640, 700), (590, 680), (540, 740), (490, 680), (440, 700)], H_("#ffffff"))
    A.poly([(0, 1250), (W, 1250), (W, H), (0, H)], H_("#e9d4a8"), ol=False)
    A.poly([(140, 760), (940, 760), (900, 820), (180, 820)], H_("#e23b3b")); A.poly([(200, 860), (880, 860), (880, 890), (200, 890)], H_("#e23b3b"))   # torii gate
    A.poly([(250, 820), (300, 820), (300, 1260), (250, 1260)], H_("#e23b3b")); A.poly([(780, 820), (830, 820), (830, 1260), (780, 1260)], H_("#e23b3b"))
    rnd = random.Random(3)
    for i in range(40):    # cherry blossom petals
        x = (rnd.uniform(0, W) + t * 60) % W; y = (rnd.uniform(0, H) + t * 90) % H
        c.save(); c.translate(x, y); c.rotate(t * 2 + i); c.scale(1, 0.6); c.arc(0, 0, 10, 0, 6.3); c.set_source_rgb(*H_("#ff9fc2")); c.fill(); c.restore()

def ocean(c, t=0):
    grad(c, 0, 900, "#5ab0ff", "#cdeeff"); clouds(c, t, 260, 3, seed=9, speed=6); birds(c, t, 2, 400)
    grad(c, 900, H, "#3d9be0", "#1f5fa8")
    c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(7)
    for i in range(9):
        y = 980 + i * 105; c.move_to(0, y)
        for x in range(0, W + 60, 60): c.line_to(x, y + 12 * math.sin(x / 60 + t * 2 + i))
        c.stroke()

def rock(c, x, gy, s=1.0):
    A = Art(c, 7, OLC); A.ell(x, gy + 10, 230 * s, 70 * s, H_("#7a7f8c")); A.ell(x - 40 * s, gy - 10, 120 * s, 40 * s, H_("#9aa3ad"), ol=False)
    c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(8); c.save(); c.translate(x, gy + 40); c.scale(270 * s, 40 * s); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.stroke()

def portal_door(c, x, gy, s, inside, open_k=1.0, col="#2e6fe0", t=0, glow=True):
    """A door frame standing in the scene; through it you see `inside` (another place)."""
    w, h = 420 * s, 900 * s
    A = Art(c, 8, OLC)
    if glow:
        for r, a in ((1.5, 0.10), (1.25, 0.16)):
            c.save(); c.translate(x, gy - h / 2); c.scale(w * r / 2, h * r / 2 * 0.9); c.arc(0, 0, 1, 0, 6.3); c.set_source_rgba(1, 0.95, 0.6, a); c.fill(); c.restore()
    A.poly([(x - w / 2 - 30 * s, gy - h - 30 * s), (x + w / 2 + 30 * s, gy - h - 30 * s), (x + w / 2 + 30 * s, gy), (x - w / 2 - 30 * s, gy)], H_("#ffffff"))
    c.save(); c.rectangle(x - w / 2, gy - h, w, h); c.clip()
    c.save(); c.translate(x - w / 2, gy - h); c.scale(w / W, h / H); inside(c, t); c.restore()
    c.restore()
    c.set_source_rgb(*OLC); c.set_line_width(8); c.rectangle(x - w / 2, gy - h, w, h); c.stroke()
    if open_k < 1:      # the door panel swinging open (shrinks toward the hinge)
        pw = w * (1 - open_k)
        A.poly([(x - w / 2, gy - h), (x - w / 2 + pw, gy - h + 30 * s * open_k), (x - w / 2 + pw, gy - 30 * s * open_k), (x - w / 2, gy)], H_(col))
        if pw > 60 * s: A.ell(x - w / 2 + pw - 40 * s, gy - h / 2, 14 * s, 14 * s, H_("#ffd23f"))

def fridge_door(c, x, gy, s, open_k):
    P.fridge(c, x, gy, s, open_door=open_k > 0.5)

# ---------------- shots (times filled from the voice later) ----------------
KID = ME
def kid(c, x, fy, sc, exp, t, pose=None, **mv):
    shadow(c, x, fy, 150 * sc / 0.95)
    actor(c, "kid", KID, x, fy, sc, [(0, dict(exp=exp, pose=pose or {}, **mv))], t)

SHOTS = []   # (line_no, t0, t1, fn, move, caption)

def b1(c, t, k, L):     # Every door you open... takes you somewhere random
    hallway_home(c, t); floor_ao(c, GY)
    spin = lambda cc, tt: [beach_inside(cc, tt)]
    portal_door(c, 540, GY + 30, 1.05, lambda cc, tt: ([beachish(cc, tt)]), open_k=min(1, 0.3 + k), t=t)
    for i in range(6): sparkles(c, 540, 1100, t, 6, 260, 1.0, seed=i)
    L.append(lambda cc: kid(cc, 820, 1840, 0.95, "shocked", t, dict(L=(130, 175, False), R=(130, 175, False)), jump=60))
    return dict(label="ANY DOOR = A RANDOM PLACE", key="RANDOM")

def beachish(c, t): loc(c, "beach", t)
def beach_inside(c, t): loc(c, "beach", t)
def home_inside(c, t): hallway_home(c, t)

def b2(c, t, k, L):     # bedroom door? a beach in Hawaii
    loc(c, "beach", t)
    portal_door(c, 260, 1600, 0.8, lambda cc, tt: loc(cc, "bedroom", tt), 1.0, t=t, glow=False)
    L.append(lambda cc: kid(cc, 640, 1800, 0.95, "happy", t, dict(L=(150, 165, False), R=(150, 165, False)), hop=30))
    return dict(label="BEDROOM DOOR = HAWAII", key="HAWAII")

def b3(c, t, k, L):     # bathroom door? top of Everest. Freezing.
    everest(c, t)
    portal_door(c, 260, 1560, 0.8, lambda cc, tt: (P.wall(cc, 0, 0, W, H, "tiles", "#e9eef2"), P.bath_toilet(cc, 540, 1700, 2.0)), 1.0, t=t, glow=False)
    L.append(lambda cc: kid(cc, 660, 1780, 0.95, "scared", t, dict(L=(60, -110, True), R=(60, -110, True)), shake=6))
    L.append(lambda cc: react(cc, 760, 1050, "sweat", 0.5, 0.9))
    return dict(label="BATHROOM DOOR = EVEREST", key="EVEREST")

def b4(c, t, k, L):     # open the same door twice and you're back home
    hallway_home(c, t); floor_ao(c, GY)
    portal_door(c, 380, GY + 30, 1.0, lambda cc, tt: everest(cc, tt), 1.0, t=t)
    L.append(lambda cc: kid(cc, 780, 1840, 0.95, "smug", t, dict(R=(95, 90, False), L=(42, -55, False)), lean=-3))
    L.append(lambda cc: outline_text(cc, "x2 = HOME", 780, 900, 90, "#ffd23f"))
    return dict(label="SAME DOOR TWICE = HOME", key="HOME")

def b5(c, t, k, L):     # breakfast in Paris
    paris(c, t)
    P.table(c, 540, 1760, 1.6, "#ffffff", cloth="#ffffff")
    L.append(lambda cc: kid(cc, 540, 1720, 0.9, "happy", t, dict(R=(100, 150, False))))
    A = Art(c, 6, OLC)
    L.append(lambda cc: (Art(cc, 6, OLC).shape(lambda q: (q.move_to(620, 1530), q.curve_to(680, 1470, 760, 1480, 800, 1530), q.curve_to(740, 1560, 680, 1560, 620, 1530)), H_("#e8a85a"))))
    return dict(label="BREAKFAST IN PARIS", key="PARIS")

def b6(c, t, k, L):     # lunch in Japan
    japan(c, t)
    P.table(c, 540, 1780, 1.5, "#8a5a2b")
    L.append(lambda cc: kid(cc, 540, 1740, 0.9, "happy", t, dict(L=(150, 165, False), R=(150, 165, False))))
    L.append(lambda cc: (Art(cc, 6, OLC).ell(560, 1560, 120, 50, H_("#ffffff")), Art(cc, 6, OLC).ell(560, 1545, 95, 26, H_("#f2d29b"), ol=False)))
    return dict(label="LUNCH IN JAPAN", key="JAPAN")

def b7(c, t, k, L):     # late for school? wardrobe -> class
    loc(c, "classroom", t)
    portal_door(c, 860, 1560, 0.62, lambda cc, tt: loc(cc, "bedroom", tt), 1.0, col="#d9a27a", t=t)
    L.append(lambda cc: kid(cc, 560, 1840, 0.95, "smug", t, dict(L=(42, -55, False), R=(42, -55, False))))
    L.append(lambda cc: react(cc, 560, 1100, "!", 0.5))
    return dict(label="WARDROBE = STRAIGHT TO CLASS", key="CLASS")

def b8(c, t, k, L):     # mom asks you to grab the milk
    loc(c, "kitchen", t); floor_ao(c, GY)
    L.append(lambda cc: (shadow(cc, 300, 1840, 150), actor(cc, "mom", MUM, 300, 1840, 0.9, [(0, dict(exp="happy", pose=dict(R=(95, 90, False))))], t, seed=2)))
    L.append(lambda cc: kid(cc, 640, 1850, 0.85, "idle", t))
    from bro import bubble
    L.append(lambda cc: bubble(cc, 420, 860, "Grab the milk!", 1.0, 54, (-0.3, 1)))
    return dict(label="\"GRAB THE MILK\"", key="MILK\"")

def b9(c, t, k, L):     # the fridge has a door
    zoomto(c, 1.45, 760, 1240)
    loc(c, "kitchen", t); floor_ao(c, GY)
    L.append(lambda cc: kid(cc, 560, 1850, 0.95, "shocked", t, dict(R=(95, 90, False))))
    L.append(lambda cc: react(cc, 560, 1080, "!?", 0.5, 1.1))
    return dict(label="THE FRIDGE HAS A DOOR", key="DOOR")

def b10(c, t, k, L):    # standing on a tiny rock in the ocean
    ocean(c, t); rock(c, 540, 1500, 1.0)
    L.append(lambda cc: kid(cc, 540, 1500, 0.75, "shocked", t, dict(R=(100, 150, False))))
    L.append(lambda cc: (Art(cc, 5, OLC).poly([(668, 920), (720, 920), (720, 1010), (668, 1010)], H_("#ffffff")), text(cc, "MILK", 694, 975, 18, OLC)))
    return dict(label="A TINY ROCK IN THE OCEAN", key="OCEAN")

def b11(c, t, k, L):    # the fridge door closed behind you
    ocean(c, t); rock(c, 540, 1500, 1.15)
    sh = max(0.0, min(1.0, k * 2))
    L.append(lambda cc: (cc.save(), cc.translate(300, 1500), cc.scale(1 - 0.0 * sh, 1), P.fridge(cc, 0, 0, 1.3, open_door=sh < 0.6), cc.restore()))
    L.append(lambda cc: kid(cc, 640, 1500, 0.75, "scared", t, dict(L=(100, 155, False), R=(100, 155, False)), shake=5))
    L.append(lambda cc: outline_text(cc, "SLAM!", 300, 1000, 110, "#ffd23f", 12, -0.15))
    return dict(label="THE DOOR JUST CLOSED", key="CLOSED")

def b12(c, t, k, L):    # which door would YOU open first?
    hallway_home(c, t)
    for i, (x, inside, col) in enumerate(((200, lambda cc, tt: loc(cc, "beach", tt), "#2e6fe0"), (540, lambda cc, tt: paris(cc, tt), "#e23b3b"), (880, lambda cc, tt: everest(cc, tt), "#2bb5a5"))):
        portal_door(c, x, 1600, 0.62, inside, 1.0, col, t)
        text(c, "ABC"[i], x, 1700, 90, OLC)
    def card(cc):
        Art(cc, 10, OLC).shape(lambda q: rrect(q, 90, 700, 990, 1000, 60), H_("#1f2a5a"))
        outline_text(cc, "WHICH DOOR WOULD", 540, 800, 64, "#ffffff", 8); outline_text(cc, "YOU OPEN FIRST?", 540, 900, 84, "#ffd23f", 10)
    L.append(card)
    return dict()

BOARD = [
    (b1, "Every door you open... takes you somewhere random."),
    (b2, "Your bedroom door? A beach in Hawaii."),
    (b3, "The bathroom door? The top of Mount Everest. Freezing."),
    (b4, "Open the same door twice... and you're back home."),
    (b5, "So you use it. Breakfast in Paris."),
    (b6, "Lunch in Japan."),
    (b7, "Late for school? Open your wardrobe... straight into class."),
    (b8, "Then your mom asks you to grab the milk."),
    (b9, "The fridge has a door."),
    (b10, "You open it... you're on a tiny rock in the middle of the ocean."),
    (b11, "And the fridge door just closed behind you."),
    (b12, "Which door would YOU open first?"),
]

def render(fn, t, k=0.6, lbl=True):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.save(); layer = []
    ex = fn(c, t, k, layer) or {}
    m = c.get_matrix(); c.restore(); s.flush()
    img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    ls, lc = new_layer(); lc.set_matrix(m)
    for d in layer: d(lc)
    img = finish(composite_chars(img, ls))
    if lbl and ex.get("label"):
        s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4); c2 = cairo.Context(s2)
        label(c2, ex["label"], ex["key"], 1.0); s2.flush()
    return img

if __name__ == "__main__":
    if sys.argv[1] == "board":
        tiles = []
        for i, (fn, line) in enumerate(BOARD):
            img = cv2.resize(render(fn, 1.0 + i * 0.37)[:, :, :3], (360, 640))
            band = np.full((110, 360, 3), (51, 27, 29), np.uint8)
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 360, 110); cc = cairo.Context(s); cc.set_source_rgb(0.11, 0.1, 0.2); cc.paint()
            cc.select_font_face("Poppins", 0, 1); cc.set_font_size(30); cc.set_source_rgb(1, 0.82, 0.25); cc.move_to(12, 38); cc.show_text(str(i + 1))
            cc.select_font_face("Poppins", 0, 0); cc.set_font_size(17); cc.set_source_rgb(1, 1, 1)
            words, ln, y = line.split(), "", 34
            for w_ in words:
                if cc.text_extents(ln + w_ + " ")[4] > 300: cc.move_to(50, y); cc.show_text(ln); ln, y = "", y + 24
                ln += w_ + " "
            cc.move_to(50, y); cc.show_text(ln); s.flush()
            band = np.ndarray((110, 360, 4), np.uint8, buffer=s.get_data())[:, :, :3].copy()
            tiles.append(np.vstack([img, band]))
        rows = [np.hstack(tiles[r * 4:(r + 1) * 4]) for r in range(3)]
        cv2.imwrite("/home/claude/Doors Storyboard.png", np.vstack(rows))
