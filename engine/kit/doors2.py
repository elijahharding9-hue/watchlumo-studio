"""Doors video, v2: every door = a mini scene from several angles (behind / side walk / front).
python3 doors2.py board | video"""
import sys, math, random, subprocess
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from bro import W, H, FPS, H_, OLC, ME, MUM, text, rrect, label, zoomto, back, ease, bubble
from styles import Art
import pieces as P
from locations import loc, GY, floor_shadow
from anim import actor, shadow
from fx import react, burst, speedlines, sparkles, dust, outline_text, flash, shake_offset
from polish import floor_ao, new_layer, composite_chars, finish
from wardrobe import random_casual
from doors import hallway_home, everest, paris, japan, ocean, rock, portal_door
import side

def safe_zoom(c, z, fx, fy):
    fy = min(fy, H - 960 / z); fy = max(fy, 960 / z); fx = min(max(fx, 540 / z), W - 540 / z); zoomto(c, z, fx, fy)

def walker(L, x, gy, sc, t, mode="walk", exp="happy"):
    def d(cc):
        shadow(cc, x, gy, 120 * sc / 0.82)
        cc.save(); cc.translate(x, gy); cc.scale(sc, sc); cc.translate(-x, -gy)
        side.draw(cc, "kid", ME, x, t * (1.15 if mode == "walk" else 1.0), mode, exp, gy); cc.restore()
    L.append(d)

def front(L, x, fy, sc, t, exp, pose=None, key_t=0.0, **mv):
    L.append(lambda cc: (shadow(cc, x, fy, 150 * sc / 0.95), actor(cc, "kid", ME, x, fy, sc, [(key_t, dict(exp=exp, pose=pose or {}, **mv))], t)))

def backv(L, x, fy, sc, t, pose=None):
    L.append(lambda cc: (shadow(cc, x, fy, 150 * sc / 0.95), actor(cc, "kid", ME, x, fy, sc, [(0, dict(exp="idle", view="back", pose=pose or {}))], t)))

PLACES = [lambda cc, tt: loc(cc, "beach", tt), everest, paris, japan]
CLASSMATES = [random_casual("kid", s, ME) for s in (12, 27, 39)]

# ---- each shot: fn(c, L, t, k) -> (caption, key) ; c is the set context, L the character layer
def s1a(c, L, t, k):
    safe_zoom(c, 1.0 + 0.1 * ease(k), 540, 1250); hallway_home(c, t); floor_ao(c, GY)
    place = PLACES[int(k * 7) % 4]
    portal_door(c, 540, GY + 30, 1.05, place, open_k=ease(min(1, k * 3)), t=t)
    sparkles(c, 540, 1100, t, 6, 260)
    backv(L, 540, 1880, 1.0, t)
    return "EVERY DOOR = A RANDOM PLACE", "RANDOM"

def s2a(c, L, t, k):
    safe_zoom(c, 1.0 + 0.12 * ease(k), 540, 1250); hallway_home(c, t); floor_ao(c, GY)
    portal_door(c, 540, GY + 30, 1.05, lambda cc, tt: loc(cc, "beach", tt), open_k=ease(min(1, k * 1.6)), t=t)
    w = ease(max(0, (k - 0.55) / 0.45)); fy = 1900 - 150 * w; sc = 1.05 - 0.2 * w
    backv(L, 540, fy - 10 * abs(math.sin(t * 9)) * w, sc, t)
    return "YOUR BEDROOM DOOR...", "BEDROOM"

def s2b(c, L, t, k):
    loc(c, "beach", t); portal_door(c, 330, 1700, 0.9, lambda cc, tt: loc(cc, "bedroom", tt), 1.0, t=t, glow=False)
    x = 330 + 520 * k; walker(L, x, 1700, 0.82, t)
    L.append(lambda cc: dust(cc, x - 40, 1700, ((t * 2.3) % 1), 90, seed=int(t * 2.3)))
    return "...A BEACH IN HAWAII", "HAWAII"

def s2c(c, L, t, k):
    safe_zoom(c, 1.25 - 0.15 * ease(k), 540, 1240); loc(c, "beach", t)
    portal_door(c, 260, 1600, 0.8, lambda cc, tt: loc(cc, "bedroom", tt), 1.0, t=t, glow=False)
    front(L, 640, 1800, 0.95, t, "happy", dict(L=(150, 165, False), R=(150, 165, False)), key_t=t - k * 1.5, jump=120)
    return "HAWAII!", "HAWAII!"

def bathroom(cc, tt):
    P.wall(cc, 0, 0, W, H, "tiles", "#e9eef2"); P.floor(cc, 0, 1500, W, H, "tiles", "#cfd8e0"); P.bath_toilet(cc, 540, 1500, 1.9); P.mirror(cc, 540, 600, 1.6)

def s3a(c, L, t, k):
    everest(c, t); portal_door(c, 330, 1700, 0.9, bathroom, 1.0, t=t, glow=False)
    x = 330 + 480 * k; walker(L, x, 1700, 0.82, t, exp="unsure")
    return "BATHROOM DOOR...", "BATHROOM"

def s3b(c, L, t, k):
    safe_zoom(c, 2.0 + 0.2 * ease(k), 540, 1150); everest(c, t)
    front(L, 540, 1840, 0.95, t, "scared", dict(L=(60, -110, True), R=(60, -110, True)), shake=7)
    L.append(lambda cc: react(cc, 680, 1060, "sweat", 0.5, 0.9))
    return "TOP OF EVEREST. FREEZING", "EVEREST."

def s4a(c, L, t, k):
    safe_zoom(c, 1.0 + 0.15 * ease(k), 540, 1250); everest(c, t)
    portal_door(c, 540, 1560, 1.0, hallway_home, 1.0, t=t)
    w = ease(k); backv(L, 540, 1880 - 260 * w - 10 * abs(math.sin(t * 9)), 1.0 - 0.25 * w, t)
    return "SAME DOOR TWICE...", "TWICE..."

def s4b(c, L, t, k):
    safe_zoom(c, 1.3, 600, 1300); hallway_home(c, t); floor_ao(c, GY)
    portal_door(c, 280, GY + 30, 0.85, everest, 1.0, t=t, glow=False)
    front(L, 700, 1860, 0.95, t, "smug", dict(R=(95, 90, False), L=(42, -55, False)), lean=-3)
    L.append(lambda cc: outline_text(cc, "x2 = HOME", 720, 1000, 90, "#ffd23f"))
    return "BACK HOME", "HOME"

def cafe_table(c, x, gy, s=1.0):
    P.table(c, x, gy, s, "#ffffff", w=260, h=150, cloth="#ffffff")

def s5a(c, L, t, k):
    paris(c, t); portal_door(c, 300, 1700, 0.9, hallway_home, 1.0, t=t, glow=False)
    x = 300 + 500 * k; walker(L, x, 1700, 0.82, t)
    return "BREAKFAST IN PARIS", "PARIS"

def croissant(cc, x, y, s=1.0):
    cc.save(); cc.translate(x, y); cc.scale(s, s)
    Art(cc, 6, OLC).shape(lambda q: (q.move_to(-90, 20), q.curve_to(-60, -50, 60, -50, 90, 20), q.curve_to(40, 0, -40, 0, -90, 20)), H_("#e8a85a"))
    cc.set_source_rgb(*H_("#b9733a")); cc.set_line_width(5)
    for i in (-40, 0, 40): cc.move_to(i, -30); cc.line_to(i + 10, 8); cc.stroke()
    cc.restore()

def s5b(c, L, t, k):
    safe_zoom(c, 1.45, 540, 1380); paris(c, t)
    front(L, 540, 1760, 0.95, t, "happy", dict(R=(100, 150, False)))
    L.append(lambda cc: cafe_table(cc, 540, 1880, 1.7))
    L.append(lambda cc: croissant(cc, 540 + 200, 1760 - 700, 0.9))
    return "OOH LA LA", "LA"

def s6a(c, L, t, k):
    safe_zoom(c, 1.35, 540, 1380); japan(c, t)
    front(L, 540, 1760, 0.95, t, "happy", dict(R=(100, 150, False)))
    def bowl(cc):
        P.table(cc, 540, 1900, 1.6, "#8a5a2b")
        A = Art(cc, 6, OLC); A.ell(540, 1620, 150, 60, H_("#ffffff")); A.ell(540, 1600, 120, 32, H_("#f2d29b"), ol=False)
        hx, hy = 540 + 200, 1760 - 700
        A.limb([(hx - 10, hy), (hx - 120, hy + 330)], 8, H_("#8a5a2b")); A.limb([(hx + 10, hy), (hx - 90, hy + 330)], 8, H_("#8a5a2b"))
        cc.set_source_rgb(*H_("#f2d29b")); cc.set_line_width(7)
        for i in range(3): cc.move_to(hx - 110 + i * 10, hy + 330); cc.curve_to(hx - 100, hy + 400, hx - 80, hy + 450, 560 + i * 12, 1600); cc.stroke()
    L.append(bowl)
    return "LUNCH IN JAPAN", "JAPAN"

def s7a(c, L, t, k):
    loc(c, "bedroom", t)
    P.wardrobe(c, 860, 1560, 1.9, "#d9a27a", open_door=True)
    x = 150 + 620 * ease(k); walker(L, x, 1700, 0.82, t, "run", "shocked")
    L.append(lambda cc: outline_text(cc, "LATE!", 300, 1000, 110, "#e23b3b", 12, -0.12))
    return "LATE FOR SCHOOL?", "LATE"

def s7b(c, L, t, k):
    loc(c, "classroom", t)
    P.wardrobe(c, 880, 1580, 1.6, "#d9a27a", open_door=True)
    for i, (x, st) in enumerate(zip((150, 400, 640), CLASSMATES)):
        L.append(lambda cc, x=x, st=st, i=i: (shadow(cc, x, 1900, 120), actor(cc, "kid", st, x, 1900, 0.75, [(0, dict(exp="shocked", view="back" if i == 1 else "3q"))], t, seed=i)))
    front(L, 860, 1620, 0.8, t, "smug", dict(L=(42, -55, False), R=(42, -55, False)), key_t=t - k * 1.2, jump=40)
    L.append(lambda cc: react(cc, 400, 1270, "!", 0.5))
    return "STRAIGHT INTO CLASS", "CLASS"

def s8a(c, L, t, k):
    loc(c, "kitchen", t); floor_ao(c, GY)
    L.append(lambda cc: (shadow(cc, 300, 1840, 150), actor(cc, "mom", MUM, 300, 1840, 0.9, [(0, dict(exp="happy", pose=dict(R=(95, 90, False))))], t, seed=2)))
    front(L, 660, 1850, 0.85, t, "idle")
    L.append(lambda cc: bubble(cc, 420, 860, "Grab the milk!", 1.0, 54, (-0.3, 1)))
    return "\"GRAB THE MILK\"", "MILK\""

def s9a(c, L, t, k):
    safe_zoom(c, 2.4 + 0.25 * ease(k), 600, 1180); loc(c, "kitchen", t)
    front(L, 600, 1850, 0.95, t, "shocked")
    L.append(lambda cc: react(cc, 600, 1050, "!?", 0.5, 1.0))
    return "THE FRIDGE HAS A DOOR", "DOOR"

def s9b(c, L, t, k):
    safe_zoom(c, 1.5, 820, 1300); loc(c, "kitchen", t); floor_ao(c, GY)
    backv(L, 720, 1880, 0.95, t, dict(R=(70 + 25 * ease(k), 60, False)))
    return "THE FRIDGE HAS A DOOR", "DOOR"

def s10a(c, L, t, k):
    ocean(c, t); rock(c, 540, 1520, 1.25)
    L.append(lambda cc: P.fridge(cc, 360, 1520, 1.3, open_door=True))
    x = 380 + 240 * k; walker(L, x, 1520, 0.7, t, exp="happy")
    return "YOU OPEN IT...", "OPEN"

def s10b(c, L, t, k):
    ocean(c, t)
    c.save(); s = 1.0 - 0.6 * ease(k); c.translate(540, 1300); c.scale(s, s); c.translate(-540, -1300)
    rock(c, 540, 1500, 1.0); P.fridge(c, 400, 1500, 1.0, open_door=True)
    c.restore()
    L.append(lambda cc: (cc.save(), cc.translate(540, 1300), cc.scale(s, s), cc.translate(-540, -1300), actor(cc, "kid", ME, 590, 1500, 0.6, [(0, dict(exp="shocked"))], t), cc.restore()))
    return "A TINY ROCK IN THE OCEAN", "OCEAN"

def s11a(c, L, t, k):
    ocean(c, t); rock(c, 540, 1500, 1.15)
    shut = k > 0.35
    L.append(lambda cc: P.fridge(cc, 300, 1500, 1.3, open_door=not shut))
    front(L, 650, 1500, 0.75, t, "scared", dict(L=(100, 155, False), R=(100, 155, False)), key_t=t - (k - 0.35) * 2.0 if shut else t, shake=5 if shut else 0)
    if shut: L.append(lambda cc: outline_text(cc, "SLAM!", 300, 1020, 120, "#ffd23f", 12, -0.15))
    return "THE DOOR JUST CLOSED", "CLOSED"

def s11b(c, L, t, k):
    safe_zoom(c, 1.4, 470, 1300); ocean(c, t); rock(c, 540, 1500, 1.15)
    L.append(lambda cc: P.fridge(cc, 360, 1500, 1.3, open_door=False))
    backv(L, 640, 1500, 0.75, t)
    L.append(lambda cc: react(cc, 640, 870, "?", 0.5, 1.0))
    return "...", "..."

def s12(c, L, t, k):
    hallway_home(c, t)
    for i, (x, inside, col) in enumerate(((200, lambda cc, tt: loc(cc, "beach", tt), "#2e6fe0"), (540, paris, "#e23b3b"), (880, everest, "#2bb5a5"))):
        portal_door(c, x, 1600, 0.62, inside, 1.0, col, t); text(c, "ABC"[i], x, 1700, 90, OLC)
    def card(cc):
        Art(cc, 10, OLC).shape(lambda q: rrect(q, 90, 700, 990, 1000, 60), H_("#1f2a5a"))
        outline_text(cc, "WHICH DOOR WOULD", 540, 800, 64, "#ffffff", 8); outline_text(cc, "YOU OPEN FIRST?", 540, 900, 84, "#ffd23f", 10)
    L.append(card)
    return None, None


def space(cc, tt):
    from locations import grad
    grad(cc, 0, H, "#0b0f2a", "#241a4a"); rnd = random.Random(2)
    for i in range(150): cc.arc(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(2, 6), 0, 6.3); cc.set_source_rgba(1, 1, 1, rnd.uniform(0.5, 1)); cc.fill()
    A = Art(cc, 10, OLC); A.ell(700, 800, 300, 300, H_("#ff8a1e")); A.ell(620, 720, 80, 50, H_("#ffb04a"), ol=False)
    cc.save(); cc.translate(700, 800); cc.scale(1, 0.25); cc.set_line_width(40); cc.set_source_rgb(*H_("#ffd23f")); cc.arc(0, 0, 480, 0, 6.3); cc.stroke(); cc.restore()

def s1b(c, L, t, k):
    safe_zoom(c, 1.15, 540, 1300)
    c.set_source_rgb(*H_("#8fd3ff")); c.paint(); P.house(c, 540, 1300, 1.8, "#7b5cff"); P.road(c, 0, W, 1300, 1.6)
    P.car(c, 540, 1700, 2.6, "#e23b3b")
    portal_door(c, 470, 1640, 0.3, japan, 1.0, col="#e23b3b", t=t)
    front(L, 860, 1880, 0.95, t, "shocked", dict(L=(130, 175, False), R=(130, 175, False)), key_t=t - k * 1.0, jump=80)
    return "CAR DOOR? JAPAN", "JAPAN"

def s1c(c, L, t, k):
    loc(c, "kitchen", t); floor_ao(c, GY)
    portal_door(c, 420, 1500, 0.4, space, 1.0, col="#2bb5a5", t=t)
    front(L, 760, 1860, 0.95, t, "shocked", dict(L=(95, 90, False)))
    L.append(lambda cc: react(cc, 760, 1100, "!", 0.5))
    return "CUPBOARD? SPACE", "SPACE"

BOARD = [("1a", s1a, "Behind him: hallway door opens, flicking between places"), ("1b", s1b, "Front: car door opens onto Japan, he jumps back"), ("1c", s1c, "Front: kitchen cupboard opens onto SPACE"),
         ("2a", s2a, "Behind: bedroom door opens onto a beach"), ("2b", s2b, "Side: he walks out onto the sand"), ("2c", s2c, "Front: jumps for joy in Hawaii"),
         ("3a", s3a, "Side: walks out of the bathroom into snow"), ("3b", s3b, "Close-up: shivering, freezing"),
         ("4a", s4a, "Behind: walks back through the door"), ("4b", s4b, "Front: back home, smug, x2 = HOME"),
         ("5a", s5a, "Side: walks out of a door in Paris"), ("5b", s5b, "Front: croissant, Eiffel Tower behind"),
         ("6", s6a, "Front: slurping noodles in Japan"),
         ("7a", s7a, "Side: RUNS into his wardrobe, late"), ("7b", s7b, "Front: bursts out of a wardrobe in class"),
         ("8", s8a, "Wide: Mom says grab the milk"),
         ("9a", s9a, "Close-up: he realises the fridge has a door"), ("9b", s9b, "Behind: reaches for the fridge"),
         ("10a", s10a, "Side: steps out of the fridge onto a rock"), ("10b", s10b, "Camera pulls way back: tiny rock, huge sea"),
         ("11a", s11a, "Front: SLAM! fridge shuts behind him"), ("11b", s11b, "Behind: he stares at the closed fridge"),
         ("12", s12, "Which door would YOU open first?")]

def render(fn, t, k, lbl=True, shake=(0, 0)):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); L = []
    c.save(); c.translate(*shake)
    cap = fn(c, L, t, k)
    m = c.get_matrix(); c.restore(); s.flush()
    img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    ls, lc = new_layer(); lc.set_matrix(m)
    for d in L: d(lc)
    img = finish(composite_chars(img, ls))
    return img, cap

if __name__ == "__main__":
    if sys.argv[1] == "board":
        tiles = []
        for i, (num, fn, desc) in enumerate(BOARD):
            img, cap = render(fn, 1.0 + i * 0.31, 0.6)
            if cap and cap[0]:
                s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4); label(cairo.Context(s2), cap[0], cap[1], 1.0); s2.flush()
            im = cv2.resize(img[:, :, :3], (300, 533))
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 300, 80); cc = cairo.Context(s); cc.set_source_rgb(0.11, 0.1, 0.2); cc.paint()
            cc.select_font_face("Poppins", 0, 1); cc.set_font_size(26); cc.set_source_rgb(1, 0.82, 0.25); cc.move_to(10, 34); cc.show_text(num)
            cc.select_font_face("Poppins", 0, 0); cc.set_font_size(15); cc.set_source_rgb(1, 1, 1)
            words, ln, y = desc.split(), "", 30
            for w_ in words:
                if cc.text_extents(ln + w_ + " ")[4] > 225: cc.move_to(66, y); cc.show_text(ln); ln, y = "", y + 22
                ln += w_ + " "
            cc.move_to(66, y); cc.show_text(ln); s.flush()
            tiles.append(np.vstack([im, np.ndarray((80, 300, 4), np.uint8, buffer=s.get_data())[:, :, :3].copy()]))
        while len(tiles) % 7: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite("/home/claude/Doors Shots.png", np.vstack([np.hstack(tiles[r * 7:(r + 1) * 7]) for r in range(len(tiles) // 7)]))
