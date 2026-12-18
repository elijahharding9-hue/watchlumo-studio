"""The Worst Wish You Could Make If Your Enemy Got Double (18 Dec 2026). Came-True style, high-motion camera.
python3 wish.py still t.. | sheet <out> | <f0> <f1> <out.mp4> | sfx <out.wav>"""
import sys, math, random, subprocess, json
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from bro import W, H, H_, OLC, ME, back, ease, bubble, shades, rrect, text
from anim import actor, shadow
from styles import Art, dark
from fx import outline_text, react, sparkles, confetti, burst, hearts_float
from wardrobe import random_casual
import pieces as P

FPS = 30
OUT = "/home/claude/2026-12-18-wish"
KYLE = dict(random_casual("kid", 77, ME), top=H_("#2bb55a"), top2=H_("#239a4b"), hstyle="buzz", hair=H_("#e0a03a"), skin=H_("#f8d2b0"))
WORDS = json.load(open("/home/claude/watchlumo-studio/jobs/2026-12-18-wish/words.json"))

def bg(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *H_(top)); g.add_color_stop_rgb(1, *H_(bot))
    c.rectangle(-300, -300, W + 600, H + 600); c.set_source(g); c.fill()

def ground(c, y, w=470):
    c.save(); c.translate(540, y); c.scale(1, 0.16); c.arc(0, 0, w, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0, 0.08); c.fill()

def kid(c, st, x, fy, sc, lt, keys, seed=0):
    shadow(c, x, fy, 130 * sc); actor(c, "kid", st, x, fy, sc, keys, lt, seed)

def popk(lt, t0=0.0, d=0.35): return back(min(1, (lt - t0) / d)) if lt > t0 else 0.0
def clamp(x): return max(0.0, min(1.0, x))

def floaters(c, lt, col=(1, 1, 1), n=12, seed=5, a=0.3):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(0, W); r = rnd.uniform(14, 44); sp = rnd.uniform(140, 320)
        y = (rnd.uniform(0, H + 200) - lt * sp) % (H + 200) - 100
        c.arc(x + 20 * math.sin(lt * 2 + i), y, r, 0, 6.3); c.set_source_rgba(*col, a); c.fill()

# ---------------- props ----------------
def phone(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC)
    A.shape(lambda q: rrect(q, -55, -100, 55, 100, 18), H_("#2a2d3a"))
    A.shape(lambda q: rrect(q, -44, -84, 44, 84, 10), H_("#6fd3ff"), ol=False)
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(10); c.move_to(-30, -60); c.line_to(10, -80); c.stroke(); c.restore()

def paper(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 6, OLC)
    A.poly([(-80, -105), (80, -105), (80, 105), (-80, 105)], H_("#ffffff"))
    c.set_source_rgb(*H_("#9fb3c8")); c.set_line_width(6)
    for i in range(5): c.move_to(-55, -60 + i * 32); c.line_to(55, -60 + i * 32); c.stroke()
    c.restore()

def paper_mountain(c, x, fy, h, lt):
    rnd = random.Random(3)
    n = int(h / 22)
    for i in range(n):
        w = 260 - i * 2.2
        yy = fy - i * 22
        c.save(); c.translate(x + rnd.uniform(-14, 14) + 3 * math.sin(lt * 3 + i), yy); c.rotate(rnd.uniform(-0.08, 0.08)); A = Art(c, 4, OLC)
        A.poly([(-w / 2, -24), (w / 2, -24), (w / 2, 0), (-w / 2, 0)], H_("#ffffff")); c.restore()

def star(c, x, y, r, lt):
    c.save(); c.translate(x, y); c.rotate(lt * 0.8); A = Art(c, 7, OLC)
    for rr, al in ((r * 2.2, 0.12), (r * 1.6, 0.2)): c.arc(0, 0, rr, 0, 6.3); c.set_source_rgba(1, 0.9, 0.3, al); c.fill()
    pts = [(r * (1 if i % 2 == 0 else 0.45) * math.cos(i * math.pi / 5 - math.pi / 2), r * (1 if i % 2 == 0 else 0.45) * math.sin(i * math.pi / 5 - math.pi / 2)) for i in range(10)]
    A.poly(pts, H_("#ffd23f")); c.restore()

def pillow(c, x, y, s=1.0, rot=0.0, col="#ffffff"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 6, OLC)
    A.shape(lambda q: rrect(q, -110, -60, 110, 60, 40), H_(col)); c.restore()

def sleeping_bag(c, x, y, s=1.0, col="#3fa7ff"):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC)
    A.shape(lambda q: rrect(q, -150, -70, 150, 70, 70), H_(col))
    for xx in (-60, 0, 60): A.ell(xx, 0, 40, 64, dark(H_(col), 0.85), ol=False)
    c.set_source_rgb(*OLC); c.set_line_width(6)
    for xx in (-60, 0, 60): c.arc(xx, 0, 40, -1.4, 1.4); c.stroke()
    c.restore()

def calendar(c, x, y, s, page):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 10, OLC)
    A.poly([(-300, -300), (300, -300), (300, 330), (-300, 330)], H_("#ffffff"))
    A.poly([(-300, -300), (300, -300), (300, -170), (-300, -170)], H_("#e23b3b"))
    days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    p = min(6, int(page))
    outline_text(c, days[p], 0, -205, 80, "#ffffff", 8); outline_text(c, "DAY " + str(p + 1), 0, 120, 170, "#1d1b33", 0)
    fr = page - int(page)
    if fr > 0 and page < 6.9:
        c.save(); c.translate(0, -170); c.scale(1, max(0.02, 1 - fr * 1.4)); A.poly([(-300, 0), (300, 0), (300, 500), (-300, 500)], H_("#f4f4f4")); c.restore()
    c.restore()

def spray(c, x, y, lt, side=1):
    rnd = random.Random(9)
    for i in range(18):
        ph = (lt * 2.2 + rnd.random()) % 1
        a = rnd.uniform(-0.5, 0.5); d = 60 + 380 * ph
        c.arc(x + side * d * math.cos(a), y + d * math.sin(a), 12 * (1 - ph) + 3, 0, 6.3); c.set_source_rgba(0.75, 0.95, 1, 1 - ph); c.fill()

def magic(c, x, y, lt, t0=0.0, n=10, spread=260):
    if lt < t0: return
    burst(c, x, y, min(1, (lt - t0) / 0.6), 240, "#fff3b0", 12, 5); sparkles(c, x, y, lt, n, spread, 1.2, 9)

WISH = dict(L=(25, -150, True), R=(25, -150, True))      # hands together at the chest
UP = dict(L=(118, 160, False), R=(118, 160, False))
HOLD = dict(L=(35, -83, True), R=(35, -83, True))

# ---------------- shots ----------------
def payoff(c, lt, big=True):
    bg(c, "#ffd9b0", "#e88c5a"); ground(c, 2000, 620); floaters(c, lt, (1, 1, 1), 10, 4, 0.25)
    P.door(c, 520, 2000, 3.3, state="open", inside="#ffe7a8")
    import handpos
    for i, x in enumerate((360, 660)):
        kid(c, KYLE, x, 2000, 1.25, lt, [(0, dict(exp="happy", pose=HOLD, hop=20))], seed=i * 3 + 5)
        hp = handpos.hands("kid", KYLE, x, 2000, 1.25, HOLD, "happy")
        if hp["L"]: pillow(c, (hp["L"][0] + hp["R"][0]) / 2, hp["L"][1] + 10 - 15 * abs(math.sin(lt * 3 + i)), 0.95, 0.05 * math.sin(lt * 3 + i))
    kid(c, ME, 850, 2300, 1.25, lt, [(0, dict(exp="shocked", pose=dict(L=(6, 4, False), R=(6, 4, False)), shake=3))], seed=1)

def S_hook(c, lt, k):           # What if every wish you made gave your worst enemy double?
    payoff(c, lt); burst(c, 520, 820, clamp(lt / 0.5), 300, "#fff3b0", 14, 3); sparkles(c, 520, 800, lt, 10, 380, 1.3, 2)
    return (None, 0)

def title_hook(c, lt):
    q = (back(clamp((lt - 0.5) / 0.3)) if lt > 0.5 else 0.001) ; c.save(); c.translate(540, 360); c.scale(q, q); outline_text(c, "ENEMY GETS x2", 0, 0, 118, "#ffd23f", 20); c.restore()

def S_enemy(c, lt, k):          # ...your worst enemy double?
    bg(c, "#ffb48c", "#e2534a"); floaters(c, lt, (1, 1, 1), 12, 8, 0.25)
    kid(c, KYLE, 540, 2350, 1.85, lt, [(0, dict(exp="smug", pose=dict(L=(30, 128, False), R=(30, 128, False)), hop=10))], seed=5)
    for j, x in enumerate((230, 850)):
        q = popk(lt, 0.3 + 0.2 * j) + 0.001; c.save(); c.translate(x, 900); c.scale(q, q); outline_text(c, "x2", 0, 0, 170, "#ffd23f", 18, 0.2 * (j * 2 - 1)); c.restore()
    return ("WORST ENEMY", 0.05)

def S_phone(c, lt, k):          # You wish for a new phone...
    bg(c, "#2b2a5c", "#5b3f9e"); floaters(c, lt, (1, 1, 0.7), 14, 2, 0.2); ground(c, 1820)
    star(c, 800, 560, 90, lt)
    kid(c, ME, 470, 1820, 1.15, lt, [(0, dict(exp="happy", pose=WISH, hop=14))])
    bubble(c, 540, 760, "I wish for a new PHONE", (lt - 0.2) / 0.5, 62, (0, 1))
    return ("WISH", 0.1)

def S_two(c, lt, k):            # ...and Kyle gets two.
    bg(c, "#e4f6ff", "#a9e2ff"); ground(c, 1820, 560)
    kid(c, ME, 300, 1820, 0.95, lt, [(0, dict(exp="unsure", pose=HOLD))])
    import handpos
    hp = handpos.hands("kid", ME, 300, 1820, 0.95, HOLD, "unsure")
    if hp["L"]: phone(c, (hp["L"][0] + hp["R"][0]) / 2, hp["L"][1] - 20, 0.8)
    kid(c, KYLE, 780, 1820, 0.95, lt, [(0, dict(exp="smug", pose=UP, hop=22))], seed=5)
    hk = handpos.hands("kid", KYLE, 780, 1820, 0.95, UP, "smug")
    for j, key in enumerate(("L", "R")):
        if hk[key]: phone(c, hk[key][0], hk[key][1] - 40 - 20 * abs(math.sin(lt * 6 + j)), 0.75 * popk(lt, 0.1 + 0.15 * j) + 0.01, 0.3 * (j * 2 - 1))
    magic(c, 780, 1100, lt, 0.1, 8, 220)
    outline_text(c, "x1", 300, 1000, 110, "#ffffff", 14); outline_text(c, "x2", 780, 860, 130, "#ffd23f", 16) if lt > 0.3 else None
    return ("KYLE GETS 2", 0.1)

def S_clever(c, lt, k):         # So you get clever.
    bg(c, "#fff8c4", "#ffd84a"); ground(c, 1820)
    kid(c, ME, 540, 2050, 1.5, lt, [(0, dict(exp="smug", pose=dict(L=(30, 128, False), R=(42, -55, False)), lean=4))])
    react(c, 760, 700, "idea", popk(lt, 0.15), 1.3)
    return ("CLEVER", 0.1)

def S_little(c, lt, k):         # You wish for a little homework...
    bg(c, "#efe8ff", "#c9b8ff"); ground(c, 1820)
    kid(c, ME, 540, 1820, 1.15, lt, [(0, dict(exp="happy", pose=HOLD, hop=10))])
    import handpos
    hp = handpos.hands("kid", ME, 540, 1820, 1.15, HOLD, "happy")
    if hp["L"]: paper(c, (hp["L"][0] + hp["R"][0]) / 2, hp["L"][1] + 20, 0.9 * popk(lt, 0.2) + 0.01, -0.05)
    outline_text(c, "1 PAGE", 820, 800, 90, "#ffffff", 12) if lt > 0.5 else None
    return ("A LITTLE HOMEWORK", 0.1)

def S_mountain(c, lt, k):       # ...and Kyle gets a mountain of it.
    bg(c, "#e6f2ff", "#b3d4ff"); ground(c, 1840, 560)
    h = 1150 * ease(clamp(lt / 1.4))
    paper_mountain(c, 640, 1840, h, lt)
    kid(c, KYLE, 280, 1840, 1.0, lt, [(0, dict(exp="shocked", pose=UP, shake=8))], seed=5)
    rnd = random.Random(2)
    for i in range(8):                                      # sheets raining down
        ph = (lt * 0.9 + rnd.random()) % 1
        paper(c, rnd.uniform(100, 980), -150 + ph * 1900, 0.45, lt * 2 + i)
    return ("A MOUNTAIN", 0.1)

def S_cold(c, lt, k):           # You wish for a tiny cold...
    bg(c, "#e9f8e9", "#b5e6be"); ground(c, 1820)
    x, fy, sc = 540, 2120, 1.6
    kid(c, ME, x, fy, sc, lt, [(0, dict(exp="smug", pose=dict(L=(30, 128, False), R=(30, 128, False))))])
    hx, hy = x + 4 * sc, fy - 572 * sc
    outline_text(c, "sniff", hx + 260, hy + 40, 70, "#ffffff", 10) if (lt % 1.2) < 0.6 else None
    return ("A TINY COLD", 0.1)

def S_sneeze(c, lt, k):         # ...and Kyle sneezes for a whole week.
    bg(c, "#e4f6ff", "#8fd0ff"); ground(c, 1840)
    ph = (lt % 0.9) / 0.9
    exp = "shocked" if ph < 0.55 else "angry"
    kid(c, KYLE, 360, 1840, 1.05, lt, [(0, dict(exp=exp, pose=dict(L=(25, -150, True), R=(30, 128, False)), lean=-8 if ph > 0.55 else 4, shake=14 if ph > 0.55 else 0))], seed=5)
    if ph > 0.55:
        spray(c, 470, 1180, lt, 1); outline_text(c, "ACHOO!", 360, 760, 120, "#ffffff", 16, -0.1)
    calendar(c, 740, 680, 0.42, min(6.0, lt * 2.6))
    return ("A WHOLE WEEK", 0.1)

def S_perfect(c, lt, k):        # Life is perfect.
    bg(c, "#fff8c4", "#ffd84a"); ground(c, 1800)
    x, fy, sc = 540, 1800, 1.12
    kid(c, ME, x, fy, sc, lt, [(0, dict(exp="smug", pose=dict(L=(42, -55, False), R=(42, -55, False)), hop=10))])
    shades(c, "kid", x, fy, sc); sparkles(c, 540, 1000, lt, 9, 400, 1.3, 7)
    return ("PERFECT", 0.1)

def S_tired(c, lt, k):          # But then you get tired of fighting,
    bg(c, "#dfe4ea", "#a9b3bf"); ground(c, 1820)
    kid(c, ME, 330, 1820, 1.0, lt, [(0, dict(exp="tired", pose=dict(L=(6, 4, False), R=(6, 4, False)), lean=-4))])
    kid(c, KYLE, 770, 1820, 1.0, lt, [(0, dict(exp="angry", pose=dict(L=(30, 128, False), R=(30, 128, False)), hop=16))], seed=5)
    react(c, 770, 760, "anger", popk(lt, 0.2), 1.0); react(c, 330, 800, "sweat", popk(lt, 0.4), 0.9)
    return ("TIRED", 0.1)

def S_nice(c, lt, k):           # so you make one nice wish.
    bg(c, "#ffe9f5", "#ff9ad0"); floaters(c, lt, (1, 1, 1), 14, 6, 0.3); ground(c, 1820)
    kid(c, ME, 540, 1820, 1.15, lt, [(0, dict(exp="happy", pose=WISH, hop=8))])
    star(c, 540, 560, 100, lt); hearts_float(c, 540, 1200, lt, 6, 4)
    return ("ONE NICE WISH", 0.1)

def S_friend(c, lt, k):         # "I wish Kyle was my best friend."
    bg(c, "#2b2a5c", "#5b3f9e"); floaters(c, lt, (1, 1, 0.7), 14, 2, 0.2); ground(c, 1820)
    kid(c, ME, 540, 1820, 1.15, lt, [(0, dict(exp="happy", pose=WISH))])
    bubble(c, 540, 700, "I wish Kyle was my", min(1, lt / 0.35), 60, (0, 1)); bubble(c, 540, 840, "BEST FRIEND", min(1, lt / 0.35), 80, (0, 1))
    star(c, 880, 420, 70, lt); magic(c, 540, 1200, lt, 1.2, 10, 330)
    return (None, 0)

def S_door(c, lt, k):           # And now there are two Kyles at your door...
    bg(c, "#ffd9b0", "#e88c5a"); ground(c, 1840, 560)
    st = "closed" if lt < 0.35 else "open"
    P.door(c, 540, 1840, 2.5, state=st, inside="#ffe7a8")
    if lt < 0.35: outline_text(c, "DING DONG!", 540, 760, 110, "#ffffff", 14, -0.06)
    else:
        for i, x in enumerate((420, 660)):
            kid(c, KYLE, x, 1840, 0.95 * popk(lt, 0.35 + 0.12 * i) + 0.01, lt, [(0, dict(exp="happy", pose=dict(L=(118, 160, False), R=(30, 128, False)), wave=1))], seed=i + 5)
        magic(c, 540, 1300, lt, 0.35, 10, 330)
    return ("TWO KYLES", 0.4)

def S_sleepover(c, lt, k):      # ...and they both want a sleepover.
    payoff(c, lt)
    bubble(c, 520, 640, "SLEEPOVER!", min(1, lt / 0.3), 100, (0, 1))
    return (None, 0)

def S_ask(c, lt, k):            # So what would YOU wish for first?
    payoff(c, lt); return (None, 0)

def title_ask(c, lt):
    q = back(min(1, lt / 0.3)); c.save(); c.translate(540, 360); c.scale(q, q)
    outline_text(c, "WHAT WOULD YOU", 0, -70, 96, "#ffffff", 14); outline_text(c, "WISH FOR?", 0, 75, 140, "#ffd23f", 18); c.restore()

def wt(word, n=1):
    """start time of the n-th occurrence of a word in words.json"""
    seen = 0
    for w, s, e in WORDS:
        if "".join(ch for ch in w if ch.isalnum()) == "".join(ch for ch in word if ch.isalnum()):
            seen += 1
            if seen == n: return s
    raise KeyError(word)

SHOTS = [
    (0.0, S_hook, "crash", False), (wt("worst"), S_enemy, "push", True), (wt("You"), S_phone, "pan_r", False), (wt("and"), S_two, "push", True),
    (wt("So"), S_clever, "tilt_up", False), (wt("You", 2), S_little, "pan_l", False), (wt("and", 2), S_mountain, "pull", True),
    (wt("You", 3), S_cold, "push", False), (wt("and", 3), S_sneeze, "pan_r", True), (wt("Life"), S_perfect, "tilt_down", False),
    (wt("But"), S_tired, "pull", False), (wt("so"), S_nice, "push", False), (wt("I"), S_friend, "pan_l", False),
    (wt("And"), S_door, "push", True), (wt("and", 4), S_sleepover, "crash", False), (wt("So", 2), S_ask, "pull", False),
]
END = round(WORDS[-1][2] + 0.5, 2)

def shot_at(t):
    for i in range(len(SHOTS) - 1, -1, -1):
        if t >= SHOTS[i][0]:
            t1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            return i, SHOTS[i], (t - SHOTS[i][0]) / max(0.01, t1 - SHOTS[i][0]), t - SHOTS[i][0]
    return 0, SHOTS[0], 0, 0

MOVES = ["push", "pan_r", "tilt_up", "pull", "pan_l", "tilt_down", "push", "crash"]
def camera(img, move, k, lt, idx=0):
    """Calm Came-True camera: one gentle move per shot, no jump cuts, no tilt."""
    e = ease(k); z, dx, dy = 1.0, 0.0, 0.0
    if move == "push": z = 1.0 + 0.06 * e
    elif move == "pull": z = 1.06 - 0.06 * e
    elif move == "crash": z = 1.0 + 0.08 * e
    elif move == "pan_r": z = 1.05; dx = 25 - 50 * e
    elif move == "pan_l": z = 1.05; dx = -25 + 50 * e
    elif move == "tilt_up": z = 1.05; dy = -40 + 80 * e
    elif move == "tilt_down": z = 1.05; dy = 40 - 80 * e
    mx, my = W * (z - 1) / 2, H * (z - 1) / 2
    M = np.float32([[z, 0, -mx + dx], [0, z, -my + dy]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def keyword(c, s, k):
    sc = 0.5 + 0.5 * back(min(1, k)); c.save(); c.translate(540, 330); c.scale(sc, sc)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(120); wid = c.text_extents(s)[2]
    outline_text(c, s, 0, 0, min(120, int(120 * 900 / max(1, wid))), "#ffffff", 20); c.restore()

def frame(i):
    t = i / FPS
    idx, (t0, fn, move, flash), k, lt = shot_at(t)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    if idx == 0: lt += 0.05
    kw = fn(c, lt, k); s.flush()
    img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    img = np.ascontiguousarray(camera(img, move, k, lt, idx))
    s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4); c2 = cairo.Context(s2)
    if kw and kw[0] and lt >= kw[1]: keyword(c2, kw[0], (lt - kw[1]) / 0.25)
    if fn is S_hook: title_hook(c2, lt)
    if fn is S_ask: title_ask(c2, lt)
    s2.flush()
    if flash and lt < 0.2:
        a = 1 - lt / 0.2; img = cv2.addWeighted(img, 1 - a * 0.85, np.full_like(img, 255), a * 0.85, 0)
    return img

def make_sfx():
    from bro import whoosh, pop, ding, thud, place, SR
    np.random.seed(7); buf = np.zeros(int((END + 1) * SR))
    for t0, fn, mv, fl in SHOTS[1:]: place(buf, t0 - 0.12, whoosh(0.35), 0.10)
    for t0, fn, mv, fl in SHOTS:
        if fl: place(buf, t0, ding(1760, 0.7), 0.3)
        else: place(buf, t0 + 0.05, pop(), 0.2)
    return buf[:int(END * SR)]

if __name__ == "__main__":
    if sys.argv[1] == "sfx":
        from bro import write_wav; write_wav(sys.argv[2], make_sfx()); sys.exit()
    if sys.argv[1] == "sheet":
        out = sys.argv[2]; tiles = []
        for j, (t0, fn, mv, fl) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END
            for tt in (t0 if j == 0 else t0 + 0.3, t0 + (t1 - t0) * 0.8):
                im = cv2.resize(frame(int(tt * FPS))[:, :, :3], (270, 480))
                cv2.putText(im, f"{j+1} {tt:.1f}s", (8, 470), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2); tiles.append(im)
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(out, np.vstack([np.hstack(tiles[r:r + 8]) for r in range(0, len(tiles), 8)])); sys.exit()
    f0, f1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
