"""What If Everything You Said Came True? Clean + simple nightly look.
python3 say.py still t1 t2 ... | sheet | <f0> <f1> <out.mp4> | sfx <out.wav>"""
import sys, math, random, subprocess
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from bro import W, H, H_, OLC, ME, MUM, back, ease, bubble, shades, rrect, text
from anim import actor, shadow
from styles import Art, dark
from fx import outline_text, react, sparkles, confetti, burst
from wardrobe import random_casual
import pieces as P

FPS = 30
END = 39.6
PJ = dict(ME, top=H_("#7fb3ff"), top2=H_("#7fb3ff"), pants=H_("#7fb3ff"), shoe=H_("#e9eef2"), sole=H_("#c9d1d9"))
FRIEND = random_casual("kid", 23, ME)
KID2 = random_casual("kid", 41, ME); KID3 = random_casual("kid", 7, ME)

# ---------------- basics ----------------
def bg(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *H_(top)); g.add_color_stop_rgb(1, *H_(bot))
    c.rectangle(-200, -200, W + 400, H + 400); c.set_source(g); c.fill()

def ground(c, y, w=470):
    c.save(); c.translate(540, y); c.scale(1, 0.16); c.arc(0, 0, w, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0, 0.08); c.fill()

def head(x, fy, sc): return (x + 4 * sc, fy - 572 * sc)

def kid(c, st, x, fy, sc, lt, keys, seed=0):
    shadow(c, x, fy, 130 * sc); actor(c, "kid", st, x, fy, sc, keys, lt, seed)

# ---------------- props ----------------
def pizza(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC)
    A.ell(0, 0, 200, 120, H_("#d98a3a")); A.ell(0, -4, 172, 100, H_("#ffd23f"), ol=False)
    for (px, py) in ((-90, -30), (40, -55), (100, 20), (-20, 40), (-110, 40), (70, 70)):
        A.ell(px, py, 30, 19, H_("#e23b3b"))
    c.restore()

def bowl(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC)
    A.shape(lambda cc: (cc.move_to(-160, -40), cc.curve_to(-150, 110, 150, 110, 160, -40), cc.close_path()), H_("#3fa7ff"))
    A.ell(0, -40, 160, 40, H_("#ffffff"))
    for i in range(9): A.ell(-110 + i * 28, -44 + 10 * math.sin(i * 2.1), 15, 10, H_("#e8a85a"))
    c.restore()

def cake(c, x, y, s=1.0, bite=False):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 6, OLC)
    A.poly([(-110, 0), (110, 0), (110, -110), (-110, -150)], H_("#fff3d6"))
    A.poly([(-110, -150), (110, -110), (110, -95), (-110, -130)], H_("#ff8fc4"), ol=False)
    A.poly([(-110, -60), (110, -45), (110, -35), (-110, -50)], H_("#ff8fc4"), ol=False)
    A.ell(60, -128, 18, 18, H_("#e23b3b"))
    if bite: c.arc(-110, -100, 48, 0, 6.3); c.set_source_rgb(1, 1, 1); c.set_operator(cairo.OPERATOR_CLEAR); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
    c.restore()

def paper(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 6, OLC)
    A.poly([(-120, -160), (120, -160), (120, 160), (-120, 160)], H_("#ffffff"))
    text(c, "TEST", 0, -100, 52, OLC)
    for i in range(5):
        c.set_source_rgb(*H_("#b9c2cb")); c.rectangle(-90, -50 + i * 40, 180 - (i % 2) * 50, 9); c.fill()
    c.restore()

def beard(c, hx, hy, sc, fy, grow=1.0, t=0.0):
    if grow <= 0: return
    top = hy + 62 * sc; tip = top + (fy - 85 * sc - top) * grow
    sw = 8 * math.sin(t * 3) * sc
    col = H_("#8a4a22")
    def sh(cc):
        cc.move_to(hx - 92 * sc, top - 20 * sc)
        cc.curve_to(hx - 130 * sc, top + (tip - top) * 0.5, hx - 40 * sc + sw, tip - 40 * sc, hx + sw, tip)
        cc.curve_to(hx + 40 * sc + sw, tip - 40 * sc, hx + 130 * sc, top + (tip - top) * 0.5, hx + 92 * sc, top - 20 * sc)
        cc.curve_to(hx + 50 * sc, top + 30 * sc, hx - 50 * sc, top + 30 * sc, hx - 92 * sc, top - 20 * sc); cc.close_path()
    Art(c, 7, OLC).shape(sh, col)
    c.set_source_rgb(*dark(col, 0.75)); c.set_line_width(5 * sc)
    for i in range(4):
        xx = hx + (-45 + i * 30) * sc
        c.move_to(xx, top + 60 * sc); c.curve_to(xx - 15 * sc, top + (tip - top) * 0.4, xx + 15 * sc + sw, top + (tip - top) * 0.7, xx + sw * 0.5, tip - 60 * sc); c.stroke()

def sign(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.limb([(0, 0), (0, 330)], 22, H_("#8a8f99"))
    A.poly([(0, -150), (150, 0), (0, 150), (-150, 0)], H_("#ffc21a"))
    outline_text(c, "!", 0, 0, 170, "#1d1b33", 0); c.restore()

def horse(c, x, y, s=1.0, t=0.0, look=0.0):
    """Front-view horse from the chest up; (x, y) = bottom of the chest."""
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    br = 1 + 0.012 * math.sin(t * 2.4)
    body, light, mane = H_("#a8653a"), H_("#e2b68a"), H_("#4a2a16")
    A.ell(0, -40, 330 * br, 200, body)
    A.poly([(-140, -120), (140, -120), (120, -380), (-120, -380)], body, smooth=False)
    A.poly([(-130, -200), (130, -200), (0, -40)], H_("#ffffff"))                       # napkin bib
    A.poly([(-34, -200), (34, -200), (0, -170)], H_("#e23b3b"), ol=False)
    for sg in (-1, 1): A.poly([(sg * 80, -620), (sg * 150, -800), (sg * 165, -610)], body)   # ears
    for sg in (-1, 1): A.poly([(sg * 110, -650), (sg * 145, -755), (sg * 150, -640)], H_("#e89a8a"), ol=False)
    A.ell(0, -520, 165, 210, body)                                                     # head
    A.ell(0, -300, 130, 105, light)                                                    # muzzle
    for sg in (-1, 1): A.ell(sg * 48, -300, 18, 26, dark(light, 0.45), ol=False)       # nostrils
    c.set_source_rgb(*OLC); c.set_line_width(7); c.move_to(-50, -230); c.curve_to(-20, -222, 20, -222, 50, -230); c.stroke()
    A.shape(lambda cc: (cc.move_to(-70, -720), cc.curve_to(-40, -620, 40, -620, 70, -720), cc.curve_to(30, -760, -30, -760, -70, -720)), mane)  # forelock
    for sg in (-1, 1):                                                                 # big staring eyes
        A.ell(sg * 82, -540, 50, 58, H_("#ffffff"))
        A.ell(sg * 82 + look * 10, -528, 27, 31, H_("#1d1b33"), ol=False); A.ell(sg * 82 + look * 10 - 9, -542, 9, 9, H_("#ffffff"), ol=False)
    c.restore()

def plate(c, x, y, s=1.0):
    A = Art(c, 5, OLC); A.ell(x, y, 110 * s, 34 * s, H_("#ffffff")); A.ell(x, y - 2 * s, 70 * s, 20 * s, H_("#eef1f6"), ol=False)

def chalkboard(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.poly([(-330, -170), (330, -170), (330, 170), (-330, 170)], H_("#b07a45")); A.poly([(-300, -145), (300, -145), (300, 145), (-300, 145)], H_("#2f6b4f"))
    text(c, "2 + 2 = ?", 0, 20, 80, H_("#ffffff")); c.restore()

def moon(c, x, y, r):
    for rr, a in ((r * 1.8, 0.08), (r * 1.4, 0.12)): c.arc(x, y, rr, 0, 6.3); c.set_source_rgba(1, 1, 0.8, a); c.fill()
    Art(c, 6, OLC).ell(x, y, r, r, H_("#fff3b0"))

def magic(c, x, y, lt, t0, n=10, spread=260):
    if lt < t0: return
    k = min(1, (lt - t0) / 0.6)
    burst(c, x, y, k, 220, "#fff3b0", 12, 5)
    sparkles(c, x, y, lt, n, spread, 1.2, 9)

# ---------------- shots: f(c, lt, k) -> (keyword, local time) ----------------
def hook_img(c, lt):
    bg(c, "#ffd9b0", "#e88c5a")
    horse(c, 600, 2150, 1.6, lt, 0.0)
    kid(c, ME, 190, 1880, 0.66, lt, [(0, dict(exp="shocked", pose=dict(L=(118, 160, False), R=(118, 160, False))))], seed=3)
    sparkles(c, 600, 700, lt, 8, 380, 1.3, 3)

def S_hook(c, lt, k):                      # What if everything you said came true?
    hook_img(c, lt)
    return ("IT CAME TRUE", 0.0)

def S_notice(c, lt, k):                    # At first, you don't even notice.
    bg(c, "#e4f6ff", "#a9e2ff"); ground(c, 1800)
    kid(c, ME, 540, 1800, 1.08, lt, [(0, dict(exp="happy", pose=dict(L=(30, 128, False), R=(30, 128, False)), hop=10))])
    react(c, 760, 920, "?", min(0.8, lt / 1.4) if lt > 0.3 else 0, 0.8)
    return ("NO IDEA", 0.2)

def S_yawn(c, lt, k):                      # You yawn and say, "I could sleep for a year"
    bg(c, "#3a3f8f", "#151a45"); moon(c, 860, 560, 80); ground(c, 1800)
    P.bed(c, 720, 1800, 1.35)
    kid(c, ME, 330, 1800, 0.98, lt, [(0, dict(exp="tired", pose=dict(L=(160, 172, False), R=(160, 172, False))))])
    bubble(c, 560, 760, "I could sleep for a YEAR", (lt - 1.25) / 0.6, 62, (-1, 1))
    if lt < 1.25: react(c, 470, 1020, "zzz", min(0.84, lt / 1.2), 0.9)
    return ("YAWN", 0.15)

def _bubble_text(c, s, x, y, k, size=56, tail=(0, 1)):
    bubble(c, x, y, s, k, size, tail)

def S_beard(c, lt, k):                     # ...and you wake up with a beard down to your knees.
    bg(c, "#fff3dc", "#ffcf96"); ground(c, 1820)
    P.bed(c, 790, 1820, 1.2, made=False)
    x, fy, sc = 360, 1820, 1.1
    kid(c, ME, x, fy, sc, lt, [(0, dict(exp="shocked", pose=dict(L=(118, 160, False), R=(118, 160, False)), jump=60))])
    hx, hy = head(x, fy, sc)
    beard(c, hx, hy, sc, fy, ease(min(1, 0.35 + lt / 1.2)), lt)
    react(c, hx + 210, hy - 230, "!", min(0.8, lt / 1.0), 1.0)
    return ("BEARD!", 0.25)

def S_careful(c, lt, k):                   # So you start being careful.
    bg(c, "#e9f8e9", "#b5e6be"); ground(c, 1800)
    sign(c, 800, 1300, 0.95 * back(min(1, lt / 0.35)) if lt > 0 else 0.01)
    kid(c, ME, 380, 1800, 1.05, lt, [(0, dict(exp="unsure", pose=dict(L=(30, 128, False), R=(30, 128, False)), lean=-3))])
    react(c, 470, 950, "sweat", min(0.8, lt / 1.2), 0.9)
    return ("CAREFUL", 0.3)

def breakfast_set(c):
    bg(c, "#fff4e2", "#ffd7a3"); ground(c, 1830, 520)

def S_breakfast(c, lt, k):                 # At breakfast, you say, "I wish this was pizza"
    breakfast_set(c)
    kid(c, ME, 540, 1660, 1.0, lt, [(0, dict(exp="unsure", pose=dict(L=(42, -55, False), R=(42, -55, False))))])
    P.table(c, 540, 1830, 2.3, w=330, cloth="#ff8fc4")
    bowl(c, 540, 1410, 1.0)
    bubble(c, 540, 700, "I wish this was PIZZA", (lt - 1.2) / 0.5, 70, (0, 1)) if False else bubble(c, 540, 700, "I wish this was PIZZA", (lt - 1.2) / 0.5, 70, (0, 1))
    return ("BREAKFAST", 0.2)

def S_pizza(c, lt, k):                     # ...and your cereal turns into a pizza.
    breakfast_set(c)
    kid(c, ME, 540, 1660, 1.0, lt, [(0, dict(exp="happy", pose=dict(L=(150, 168, False), R=(150, 168, False)), jump=70))])
    P.table(c, 540, 1830, 2.3, w=330, cloth="#ff8fc4")
    pizza(c, 540, 1405, 1.05 * back(min(1, lt / 0.4)) if lt > 0 else 0.01)
    magic(c, 540, 1460, lt, 0.0, 12, 330) if lt > 0.12 else None
    return ("PIZZA", 0.15)

def school_set(c):
    bg(c, "#e6f2ff", "#b3d4ff"); ground(c, 1810, 560)
    chalkboard(c, 540, 640, 1.2)

def S_school(c, lt, k):                    # Then at school, you tell your friend,
    school_set(c)
    kid(c, ME, 330, 1810, 0.98, lt, [(0, dict(exp="smug", pose=dict(L=(30, 128, False), R=(30, 128, False)), hop=8))])
    kid(c, FRIEND, 760, 1810, 0.94, lt, [(0, dict(exp="happy", pose=dict(L=(42, -55, False), R=(42, -55, False))))], seed=2)
    return ("SCHOOL", 0.15)

def S_test(c, lt, k):                      # "This test is a piece of cake"
    bg(c, "#efe8ff", "#c9b8ff")
    pose = dict(L=(35, -83, True), R=(35, -83, True))
    kid(c, ME, 540, 2160, 1.5, lt, [(0, dict(exp="smug", pose=pose))])
    import handpos
    hp = handpos.hands("kid", ME, 540, 2160, 1.5, pose, "smug")
    if hp["L"]: paper(c, (hp["L"][0] + hp["R"][0]) / 2, hp["L"][1] + 60, 1.25, -0.05)
    bubble(c, 540, 620, "This test is a piece of CAKE", min(1, lt / 0.35) if lt > 0.05 else 0, 58, (-1, 1))
    return ("TEST", 0.0)

def test_cake(c, x, y, s, bite):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 6, OLC)
    A.poly([(-110, 0), (110, 0), (110, -110), (-110, -150)], H_("#fff3d6"))
    A.poly([(-110, -150), (110, -110), (110, -95), (-110, -130)], H_("#ff8fc4"), ol=False)
    text(c, "TEST", 0, -40, 46, H_("#7a7f8c"))
    for i in range(bite):
        A.ell(-110 + i * 34, -146 + i * 7, 26, 26, H_("#ffd6e8"), ol=False)
    c.restore()

def S_class(c, lt, k):                     # ...and suddenly the whole class is eating their tests.
    bg(c, "#ffeef6", "#ffc4dd"); ground(c, 1760, 520)
    import handpos
    pose = dict(L=(35, -83, True), R=(35, -83, True))
    for i, (x, st, sd) in enumerate(((200, KID2, 1), (540, ME, 2), (880, KID3, 3))):
        kid(c, st, x, 1760, 0.95, lt, [(0, dict(exp="happy", pose=pose, hop=10 if i != 1 else 6))], seed=sd)
        hp = handpos.hands("kid", st, x, 1760, 0.95, pose, "happy")
        bite = min(3, int(max(0, lt - 0.5 - 0.3 * i) / 0.6))
        if hp["L"]: test_cake(c, (hp["L"][0] + hp["R"][0]) / 2, hp["L"][1] + 40, 1.2, bite)
        if bite:
            for j in range(4):
                ph = (lt * 1.6 + j * 0.25 + i * 0.1) % 1
                c.arc(x - 60 + j * 40, 1340 + 300 * ph, 8, 0, 6.3); c.set_source_rgba(*H_("#e8a85a"), 1 - ph); c.fill()
    return ("EATING TESTS", 0.15)

def S_perfect(c, lt, k):                   # Life is perfect.
    bg(c, "#fff8c4", "#ffd84a"); ground(c, 1800)
    x, fy, sc = 540, 1800, 1.12
    kid(c, ME, x, fy, sc, lt, [(0, dict(exp="smug", pose=dict(L=(42, -55, False), R=(42, -55, False))))])
    shades(c, "kid", x, fy, sc)
    sparkles(c, 540, 1000, lt, 9, 400, 1.3, 7)
    return ("PERFECT", 0.2)

def evening_set(c):
    bg(c, "#ffb48c", "#8a5cff"); moon(c, 950, 560, 50); ground(c, 1820, 560)

def S_mom(c, lt, k):                       # But that evening, Mom asks how hungry you are
    evening_set(c)
    shadow(c, 300, 1820, 140); actor(c, "mom", MUM, 300, 1820, 0.98, [(0, dict(exp="happy", pose=dict(L=(42, -55, False), R=(42, -55, False))))], lt, 4)
    kid(c, ME, 790, 1820, 0.9, lt, [(0, dict(exp="happy"))], seed=1)
    bubble(c, 500, 760, "How hungry are you?", (lt - 1.1) / 0.5, 70, (-1, 1))
    return ("EVENING", 0.15)

def S_think(c, lt, k):                     # ...and without thinking, you say,
    evening_set(c)
    x, fy, sc = 540, 2350, 1.75             # close-up
    kid(c, ME, x, fy, sc, lt, [(0, dict(exp="happy", pose=dict(L=(42, -55, False), R=(42, -55, False)), lean=4))])
    return ("WITHOUT THINKING", 0.1)

def S_say(c, lt, k):                       # "I'm so hungry I could eat a horse."
    evening_set(c)
    kid(c, ME, 540, 1820, 1.1, lt, [(0, dict(exp="happy", pose=dict(L=(130, 175, False), R=(130, 175, False)), hop=12))])
    bubble(c, 540, 780, "I could eat a HORSE!", min(1, lt / 0.4), 78, (0, 1))
    return ("HORSE", 1.4)

def dinner_set(c, lt):
    bg(c, "#ffd9b0", "#e88c5a"); ground(c, 1840, 560)

def S_table(c, lt, k):                     # And now there's a horse at the dinner table...
    dinner_set(c, lt)
    horse(c, 500, 1480, 0.72 * (back(min(1, lt / 0.45)) if lt > 0 else 0.01), lt, 0.6)
    P.table(c, 500, 1760, 2.4, w=360, cloth="#ffffff")
    plate(c, 500, 1370, 1.0)
    kid(c, ME, 860, 1900, 0.92, lt, [(0, dict(exp="shocked", pose=dict(L=(118, 160, False), R=(118, 160, False))))], seed=2)
    if lt > 0.1: sparkles(c, 500, 760, lt, 10, 380, 1.3, 4)
    return ("DINNER GUEST", 0.25)

def S_stare(c, lt, k):                     # ...and it's staring at you.
    dinner_set(c, lt)
    horse(c, 540, 2150, 1.7, lt, 0.0)
    return (None, 0)

def S_ask(c, lt, k):                       # So what would YOU say first?
    hook_img(c, lt)
    q = back(min(1, lt / 0.3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "WHAT WOULD YOU", 0, -70, 96, "#ffffff", 14); outline_text(c, "SAY FIRST?", 0, 70, 130, "#ffd23f", 16); c.restore()
    return (None, 0)

# (start, fn, camera move, flash)
SHOTS = [
    (0.00, S_hook, "push", False), (2.59, S_notice, "pan_r", False), (4.65, S_yawn, "pull", False),
    (7.98, S_beard, "push", True), (10.97, S_careful, "tilt_up", False), (12.65, S_breakfast, "pan_l", False),
    (15.62, S_pizza, "push", True), (18.06, S_school, "pull", False), (19.92, S_test, "pan_r", False),
    (21.75, S_class, "push", True), (24.99, S_perfect, "tilt_down", False), (26.67, S_mom, "pull", False),
    (29.22, S_think, "push", False), (30.90, S_say, "pan_l", False), (33.49, S_table, "pull", True),
    (35.76, S_stare, "crash", False), (37.52, S_ask, "pull", False),
]

def shot_at(t):
    for i in range(len(SHOTS) - 1, -1, -1):
        if t >= SHOTS[i][0]:
            t1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
            return i, SHOTS[i], (t - SHOTS[i][0]) / (t1 - SHOTS[i][0]), t - SHOTS[i][0]
    return 0, SHOTS[0], 0, 0

def camera(img, move, k):
    e = ease(k); z, dx, dy = 1.0, 0.0, 0.0
    if move == "push": z = 1.0 + 0.09 * e
    elif move == "pull": z = 1.09 - 0.09 * e
    elif move == "crash": z = 1.0 + 0.22 * (k ** 0.5)
    elif move == "pan_r": z = 1.07; dx = 35 - 70 * e
    elif move == "pan_l": z = 1.07; dx = -35 + 70 * e
    elif move == "tilt_up": z = 1.07; dy = -60 + 120 * e
    elif move == "tilt_down": z = 1.07; dy = 60 - 120 * e
    mx, my = W * (z - 1) / 2, H * (z - 1) / 2
    dx = max(-mx, min(mx, dx)); dy = max(-my, min(my, dy))
    M = np.float32([[z, 0, -mx + dx], [0, z, -my + dy]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def keyword(c, s, k):
    sc = 0.5 + 0.5 * back(min(1, k)); c.save(); c.translate(540, 330); c.scale(sc, sc)
    size = 120 if len(s) <= 10 else max(78, int(1100 / len(s) * 1.45))
    outline_text(c, s, 0, 0, size, "#ffffff", 14); c.restore()

def frame(i):
    t = i / FPS
    idx, (t0, fn, move, flash), k, lt = shot_at(t)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    kw = fn(c, lt, k); s.flush()
    img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    img = np.ascontiguousarray(camera(img, move, k))
    if kw and kw[0] and lt >= kw[1]:
        s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4)
        keyword(cairo.Context(s2), kw[0], 1.0 if idx == 0 else (lt - kw[1]) / 0.25); s2.flush()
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
    for tb in (4.65 + 1.25, 12.65 + 1.2, 19.95, 26.67 + 1.1, 30.92): place(buf, tb, pop(), 0.3)   # speech bubbles
    place(buf, 33.52, thud(), 0.45); place(buf, 35.8, thud(), 0.3)
    return buf[:int(END * SR)]

if __name__ == "__main__":
    if sys.argv[1] == "sfx":
        from bro import write_wav; write_wav(sys.argv[2], make_sfx()); sys.exit()
    if sys.argv[1] == "sheet":
        out = sys.argv[2]; tiles = []
        for j, (t0, fn, mv, fl) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END
            for tt in (t0 + 0.02 if j == 0 else t0 + 0.25, t0 + (t1 - t0) * 0.75):
                im = cv2.resize(frame(int(tt * FPS))[:, :, :3], (270, 480))
                cv2.putText(im, f"{j+1} {tt:.1f}s", (8, 470), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                tiles.append(im)
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        rows = [np.hstack(tiles[r:r + 8]) for r in range(0, len(tiles), 8)]
        cv2.imwrite(out, np.vstack(rows)); sys.exit()
    if sys.argv[1] == "still":
        for a in sys.argv[2:]: cv2.imwrite(f"/home/claude/2026-12-15-2037/st_{a}.png", cv2.resize(frame(int(float(a) * FPS))[:, :, :3], (540, 960)))
        sys.exit()
    f0, f1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
