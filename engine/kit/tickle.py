"""Why Can't You Tickle Yourself? Clean + simple nightly look (16 Dec 2026).
python3 tickle.py still t1 t2 ... | sheet <out> | <f0> <f1> <out.mp4> | sfx <out.wav>"""
import sys, math, random, subprocess
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2, cairocffi as cairo
from bro import W, H, H_, OLC, ME, MUM, back, ease, bubble, text
from anim import actor, shadow
from styles import Art, dark
from fx import outline_text, react, sparkles, confetti, burst, speedlines
from wardrobe import random_casual

FPS = 30
END = 48.4
OUT = "/home/claude/2026-12-16-2037"
SKIN = ME["skin"] if not isinstance(ME["skin"], str) else H_(ME["skin"])
FRIEND = random_casual("kid", 23, ME)
SCI = dict(MUM, top=H_("#ffffff"), top2=H_("#e9eef2"))

# ---------------- basics ----------------
def bg(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *H_(top)); g.add_color_stop_rgb(1, *H_(bot))
    c.rectangle(-200, -200, W + 400, H + 400); c.set_source(g); c.fill()

def ground(c, y, w=470):
    c.save(); c.translate(540, y); c.scale(1, 0.16); c.arc(0, 0, w, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0, 0.08); c.fill()

def kid(c, st, x, fy, sc, lt, keys, seed=0):
    shadow(c, x, fy, 130 * sc); actor(c, "kid", st, x, fy, sc, keys, lt, seed)

def popk(lt, t0=0.0, d=0.35):
    return back(min(1, (lt - t0) / d)) if lt > t0 else 0.0

def wiggle_marks(c, x, y, lt, s=1.0, side=1):
    """Little curved 'tickle' marks next to a hand."""
    c.set_source_rgb(*OLC); c.set_line_width(7 * s); c.set_line_cap(1)
    for i in range(3):
        ph = (lt * 3 + i * 0.33) % 1
        r = (30 + 45 * ph) * s; a0 = -0.7 + i * 0.6
        c.save(); c.translate(x, y); c.scale(side, 1)
        c.arc(0, 0, r, a0 - 0.3, a0 + 0.3); c.restore()
        c.set_source_rgba(*OLC, 1 - ph); c.stroke()

# ---------------- props ----------------
def hand(c, x, y, s=1.0, rot=0.0, t=0.0, wig=0.0, flip=1, point=False):
    """Big cartoon hand, palm facing us, fingers up. wig = finger wiggle amount."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * flip, s); A = Art(c, 8, OLC)
    A.limb([(0, 120), (0, 330)], 120, H_("#ff8a1e"))                         # sleeve
    fx = (-78, -27, 24, 74); L = (150, 175, 165, 125)
    for i in range(4):
        if point and i != 1: L2 = 60
        else: L2 = L[i]
        a = wig * 0.22 * math.sin(t * 14 + i * 1.7)
        ex = fx[i] + math.sin(a) * L2; ey = -60 - math.cos(a) * L2
        A.limb([(fx[i], -40), (ex, ey)], 52, SKIN)
    A.limb([(-90, 50), (-170, -40 + 10 * wig * math.sin(t * 12))], 54, SKIN)  # thumb
    A.ell(0, 20, 118, 120, SKIN)
    c.set_source_rgba(*dark(SKIN, 0.8)); c.set_line_width(5)
    c.move_to(-60, 0); c.curve_to(-20, 40, 30, 40, 60, 10); c.stroke()
    c.restore()

def brain(c, x, y, s=1.0, t=0.0, exp="happy", cereb=0.0, hat=False):
    """Side-view cartoon brain with a face. Cerebellum = lower-back lobe (viewer right)."""
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC)
    br = 1 + 0.02 * math.sin(t * 3)
    c.scale(br, br)
    # cerebellum + stem (behind)
    A.limb([(40, 150), (60, 300)], 70, H_("#f2a0b4"))
    cc = H_("#ff9a3c") if cereb > 0 else H_("#f7a8bf")
    if cereb > 0:
        for rr, al in ((210, 0.18 * cereb), (160, 0.3 * cereb)):
            c.arc(170, 170, rr, 0, 6.3); c.set_source_rgba(1, 0.85, 0.2, al); c.fill()
    A.ell(170, 165, 125, 85, cc)
    c.set_source_rgb(*dark(cc, 0.7)); c.set_line_width(6)
    for i in range(3): c.move_to(70, 140 + i * 26); c.curve_to(140, 125 + i * 30, 210, 125 + i * 30, 280, 150 + i * 22); c.stroke()
    # main brain
    A.ell(0, 0, 300, 220, H_("#ffb3c7"))
    c.set_source_rgb(*dark(H_("#ffb3c7"), 0.72)); c.set_line_width(8); c.set_line_cap(1)
    for (x0, y0, x1, y1, x2, y2) in ((-220, -60, -150, -140, -60, -90), (-40, -170, 20, -90, 110, -150), (130, -60, 200, -120, 250, -20),
                                     (-250, 60, -170, 20, -120, 90), (60, 40, 150, 0, 220, 70), (-60, 140, 0, 100, 80, 160)):
        c.move_to(x0, y0); c.curve_to(x1, y1, x1, y1, x2, y2); c.stroke()
    # face
    if exp:
        for sg in (-1, 1):
            A.ell(-40 + sg * 70, -10, 30, 36, H_("#ffffff")); A.ell(-40 + sg * 70 + 6, -4, 15, 18, OLC, ol=False)
        c.set_source_rgb(*OLC); c.set_line_width(8)
        if exp == "smug":
            c.move_to(-110, 70); c.curve_to(-60, 100, 0, 100, 40, 55); c.stroke()
            for sg in (-1, 1): c.move_to(-40 + sg * 70 - 34, -62 - (8 if sg > 0 else 0)); c.line_to(-40 + sg * 70 + 34, -54); c.stroke()
        else:
            c.move_to(-100, 60); c.curve_to(-60, 100, -20, 100, 20, 60); c.stroke()
    if hat:
        A.poly([(-200, -190), (120, -230), (125, -200), (-195, -160)], H_("#2a2840"))
        A.poly([(-150, -195), (80, -225), (60, -430), (-150, -400)], H_("#2a2840"))
        A.poly([(-147, -225), (77, -255), (74, -280), (-148, -250)], H_("#e23b3b"), ol=False)
    c.restore()

def magnifier(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 10, OLC)
    A.limb([(150, 150), (300, 300)], 60, H_("#8a5a2b"))
    c.arc(0, 0, 210, 0, 6.3); c.set_source_rgba(0.8, 0.93, 1, 0.35); c.fill()
    c.arc(0, 0, 210, 0, 6.3); c.set_source_rgb(*H_("#4a4f5a")); c.set_line_width(36); c.stroke_preserve()
    c.set_source_rgb(*OLC); c.set_line_width(6); c.stroke()
    c.arc(-80, -90, 50, 3.4, 4.6); c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(16); c.stroke()
    c.restore()

def tick(c, x, y, s, k, col="#2bbf5a"):
    if k <= 0: return
    c.save(); c.translate(x, y); sc = s * back(min(1, k)); c.scale(sc, sc)
    A = Art(c, 8, OLC); A.ell(0, 0, 110, 110, H_(col))
    c.set_source_rgb(1, 1, 1); c.set_line_width(28); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(-50, 0); c.line_to(-12, 40); c.line_to(55, -40); c.stroke(); c.restore()

def cross(c, x, y, s, k):
    if k <= 0: return
    c.save(); c.translate(x, y); sc = s * back(min(1, k)); c.scale(sc, sc)
    for col, w in ((OLC, 70), (H_("#e23b3b"), 48)):
        c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(1)
        c.move_to(-170, -170); c.line_to(170, 170); c.move_to(170, -170); c.line_to(-170, 170); c.stroke()
    c.restore()

def crystal_ball(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.poly([(-120, 110), (120, 110), (90, 40), (-90, 40)], H_("#8a5a2b"))
    for rr, al in ((230, 0.15), (190, 0.2)): c.arc(0, -120, rr, 0, 6.3); c.set_source_rgba(0.75, 0.6, 1, al); c.fill()
    A.ell(0, -120, 170, 170, H_("#b89bff"))
    c.arc(-60, -190, 40, 0, 6.3); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
    c.restore()
    hand(c, x + 10 * s, y - 120 * s, 0.42 * s, 0, lt, 1.0)

def slider(c, x, y, s, k):
    """Vertical FEELING slider, knob goes from top (k=0) to bottom (k=1)."""
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.poly([(-150, -470), (150, -470), (150, 470), (-150, 470)], H_("#ffffff"))
    A.poly([(-22, -380), (22, -380), (22, 380), (-22, 380)], H_("#d5dbe3"), ol=False)
    ky = -330 + 660 * ease(k)
    fillc = H_("#ff4f7a")
    c.rectangle(-22, ky, 44, 380 - ky); c.set_source_rgb(*fillc); c.fill()
    A.poly([(-110, ky - 50), (110, ky - 50), (110, ky + 50), (-110, ky + 50)], H_("#ffd23f"))
    for i in range(7):
        c.set_source_rgb(*OLC); c.rectangle(60, -330 + i * 110 - 3, 40, 6); c.fill()
    c.restore()

def robot(c, x, fy, s, lt, arm=0.0, feather=False):
    c.save(); c.translate(x, fy); c.scale(s, s); A = Art(c, 8, OLC)
    for sg in (-1, 1): A.poly([(sg * 40 - 35, -220), (sg * 40 + 35, -220), (sg * 40 + 35, 0), (sg * 40 - 35, 0)], H_("#8a95a8"))
    A.poly([(-150, -560), (150, -560), (150, -220), (-150, -220)], H_("#b9c6d8"))
    A.ell(0, -390, 60, 60, H_("#4fd1ff"))
    A.limb([(0, -560), (0, -620)], 20, H_("#8a95a8"))
    A.poly([(-120, -880), (120, -880), (120, -620), (-120, -620)], H_("#b9c6d8"))
    A.ell(0, -910, 22, 22, H_("#e23b3b"))
    blink = (lt % 2.4) < 0.1
    for sg in (-1, 1): A.ell(sg * 52, -760, 30, 6 if blink else 30, H_("#4fd1ff"))
    A.poly([(-50, -680), (50, -680), (50, -665), (-50, -665)], OLC, ol=False)
    # arm reaching left
    ax = -150; ay = -480; ang = math.radians(200 + 20 * arm + 8 * math.sin(lt * 8) * arm)
    ex, ey = ax + 260 * math.cos(ang), ay + 260 * math.sin(ang) * -0.4
    A.limb([(ax, ay), (ex, ey)], 46, H_("#8a95a8"))
    A.limb([(150, -480), (230, -300)], 46, H_("#8a95a8"))
    if feather:
        c.save(); c.translate(ex, ey); c.rotate(-0.6 + 0.5 * math.sin(lt * 14))
        A.shape(lambda q: (q.move_to(0, 0), q.curve_to(-60, -60, -40, -200, 0, -260), q.curve_to(40, -200, 60, -60, 0, 0)), H_("#ffffff"))
        c.set_source_rgb(*OLC); c.set_line_width(5); c.move_to(0, 20); c.line_to(0, -240); c.stroke(); c.restore()
    c.restore()

def stopwatch(c, x, y, s, frac, label):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 10, OLC)
    A.poly([(-40, -330), (40, -330), (40, -270), (-40, -270)], H_("#8a95a8"))
    A.ell(0, -350, 70, 30, H_("#e23b3b"))
    A.ell(0, 0, 290, 290, H_("#e23b3b")); A.ell(0, 0, 245, 245, H_("#ffffff"))
    if frac > 0:
        c.move_to(0, 0); c.arc(0, 0, 235, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); c.close_path()
        c.set_source_rgba(1, 0.8, 0.2, 0.7); c.fill()
    for i in range(12):
        a = i * math.pi / 6; c.set_source_rgb(*OLC); c.set_line_width(8)
        c.move_to(215 * math.cos(a), 215 * math.sin(a)); c.line_to(240 * math.cos(a), 240 * math.sin(a)); c.stroke()
    a = -math.pi / 2 + 2 * math.pi * frac
    c.set_line_width(14); c.set_line_cap(1); c.move_to(0, 0); c.line_to(180 * math.cos(a), 180 * math.sin(a)); c.stroke()
    A.ell(0, 0, 22, 22, OLC, ol=False)
    c.restore()
    if label: outline_text(c, label, x, y + 380 * s, int(150 * s), "#ffd23f", 14)

def joystick(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC)
    A.poly([(-120, 0), (120, 0), (100, -60), (-100, -60)], H_("#3a3f8f"))
    a = 0.35 * math.sin(lt * 5)
    A.limb([(0, -60), (math.sin(a) * 180, -60 - math.cos(a) * 180)], 22, H_("#8a95a8"))
    A.ell(math.sin(a) * 190, -60 - math.cos(a) * 190, 42, 42, H_("#e23b3b"))
    c.restore()

def jack_box(c, x, y, s, k, lt):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    up = ease(min(1, k / 0.4)) if k > 0 else 0
    if up > 0:
        # spring + popping face
        c.set_source_rgb(*OLC); c.set_line_width(10)
        for i in range(8):
            yy = -200 - i * 40 * up; c.move_to(-50, yy); c.line_to(50, yy - 20 * up); c.stroke()
        hy = -230 - 330 * up + 12 * math.sin(lt * 10)
        A.ell(0, hy, 110, 110, H_("#ffd23f"))
        for sg in (-1, 1): A.ell(sg * 38, hy - 15, 16, 20, OLC, ol=False)
        c.set_source_rgb(*OLC); c.set_line_width(8); c.move_to(-50, hy + 30); c.curve_to(-20, hy + 70, 20, hy + 70, 50, hy + 30); c.stroke()
        A.poly([(-110, hy - 80), (0, hy - 220), (110, hy - 80)], H_("#e23b3b"))
    A.poly([(-200, -200), (200, -200), (200, 160), (-200, 160)], H_("#3fa7ff"))
    A.poly([(-30, -200), (30, -200), (30, 160), (-30, 160)], H_("#ffd23f"), ol=False)
    lid = -1.9 * up
    c.save(); c.translate(-200, -200); c.rotate(lid); A.poly([(0, 0), (400, 0), (400, -40), (0, -40)], H_("#3fa7ff")); c.restore()
    c.restore()

def skin_patch(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.ell(0, 0, 330, 210, SKIN)
    rnd = random.Random(4)
    for i in range(26):
        px, py = rnd.uniform(-260, 260), rnd.uniform(-150, 150)
        if (px / 300) ** 2 + (py / 190) ** 2 < 0.85:
            c.arc(px, py, 6, 0, 6.3); c.set_source_rgba(*dark(SKIN, 0.75), 1); c.fill()
    c.restore()

# ---------------- shots: f(c, lt, k) -> (keyword, show-at) ----------------
TICK_POSE = dict(L=(25, -150, True), R=(25, -150, True))

def feather(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-0.5 + 0.6 * math.sin(lt * 14)); A = Art(c, 7, OLC)
    A.shape(lambda q: (q.move_to(0, 0), q.curve_to(-60, -60, -40, -200, 0, -260), q.curve_to(40, -200, 60, -60, 0, 0)), H_("#ffffff"))
    c.set_source_rgb(*OLC); c.set_line_width(5); c.move_to(0, 20); c.line_to(0, -240); c.stroke(); c.restore()

def hook_img(c, lt, big=True):
    # LEFT: someone else tickles you -> you crack up.  RIGHT: you tickle yourself -> nothing.
    c.save(); c.rectangle(0, 0, 540, H); c.clip()
    bg(c, "#fff1a8", "#ffb84a")
    kid(c, ME, 270, 1980, 1.12, lt, [(0, dict(exp="happy", pose=dict(L=(118, 160, False), R=(118, 160, False)), hop=22, shake=9))], seed=1)
    feather(c, 450, 1700 + 25 * math.sin(lt * 7), 0.85, lt)
    for i, (hx, hy) in enumerate(((120, 820), (420, 980))):
        outline_text(c, "HA!", hx, hy + 12 * math.sin(lt * 9 + i), 110, "#ffffff", 12, 0.2 * (1 - 2 * i))
    c.restore()
    c.save(); c.rectangle(540, 0, 540, H); c.clip()
    bg(c, "#dfe4ea", "#a9b3bf")
    kid(c, ME, 810, 1980, 1.12, lt, [(0, dict(exp="tired", pose=TICK_POSE, shake=3))], seed=3)
    for sg in (-1, 1): wiggle_marks(c, 810 + sg * 190, 1420, lt, 1.2, sg)
    c.restore()
    c.set_source_rgb(*OLC); c.rectangle(533, 0, 14, H); c.fill()

def S_hook(c, lt, k):                     # Why can't you tickle yourself?
    hook_img(c, lt)
    return (None, 0)

def title_hook(c, lt):
    outline_text(c, "WHY CAN'T YOU", 540, 300, 96, "#ffffff", 14)
    outline_text(c, "TICKLE YOURSELF?", 540, 430, 108, "#ffd23f", 16)

def title_ask(c, lt):
    q = back(min(1, lt / 0.3)); c.save(); c.translate(540, 360); c.scale(q, q)
    outline_text(c, "WHICH ONE MADE", 0, -70, 96, "#ffffff", 14); outline_text(c, "YOU LAUGH?", 0, 70, 130, "#ffd23f", 16); c.restore()

def S_tried(c, lt, k):                    # You've probably tried.
    bg(c, "#e4f6ff", "#a9e2ff"); ground(c, 1800)
    kid(c, ME, 540, 2000, 1.5, lt, [(0, dict(exp="unsure", pose=TICK_POSE, hop=12))])
    for sg in (-1, 1): wiggle_marks(c, 540 + sg * 270, 1250, lt, 1.3, sg)
    react(c, 820, 860, "?", min(0.8, lt / 1.3) if lt > 0.4 else 0, 0.8)
    return ("YOU'VE TRIED", 0.1)

def S_fingers(c, lt, k):                  # Same fingers,
    bg(c, "#fff3dc", "#ffcf96")
    hand(c, 540, 1250, 2.1 * popk(lt, 0, 0.3) + 0.01, 0.0, lt, 1.0)
    return ("SAME FINGERS", 0.1)

def S_spot(c, lt, k):                     # same spot...
    bg(c, "#efe8ff", "#c9b8ff"); ground(c, 1900)
    x, fy, sc = 540, 2150, 1.55
    kid(c, ME, x, fy, sc, lt, [(0, dict(exp="unsure", pose=dict(L=(25, -150, True), R=(6, 4, False))))])
    import handpos
    hp = handpos.hands("kid", ME, x, fy, sc, dict(L=(25, -150, True), R=(6, 4, False)), "unsure")
    tx, ty = hp["L"] if hp["L"] else (330, 1500)
    for i in range(3):
        r = (40 + i * 45) * popk(lt, 0.1 * i, 0.3)
        if r > 0: c.arc(tx, ty, r, 0, 6.3); c.set_source_rgb(*H_("#e23b3b")); c.set_line_width(12); c.stroke()
    return ("SAME SPOT", 0.1)

def S_nothing(c, lt, k):                  # ...and nothing.
    bg(c, "#dfe4ea", "#b6bfca")
    kid(c, ME, 540, 2700, 2.4, lt, [(0, dict(exp="tired", pose=TICK_POSE))])
    return ("NOTHING", 0.3)

def S_skin(c, lt, k):                     # But your skin isn't the problem.
    bg(c, "#fff4e2", "#ffd7a3")
    skin_patch(c, 540, 1150, 1.2)
    mx = 300 + 300 * ease(min(1, lt / 1.2))
    magnifier(c, mx, 1080, 1.1)
    tick(c, 820, 1550, 1.0, (lt - 1.2) / 0.35)
    return ("NOT YOUR SKIN", 0.1)

def S_trick(c, lt, k):                    # Your brain is playing a trick on you.
    bg(c, "#3a3f8f", "#151a45")
    brain(c, 540, 1150, 1.25 * popk(lt, 0, 0.35) + 0.01, lt, "smug", hat=True)
    sparkles(c, 540, 1050, lt, 10, 430, 1.3, 6)
    return ("BRAIN TRICK", 0.1)

def S_move(c, lt, k):                     # Every time you move,
    bg(c, "#e9f8e9", "#b5e6be"); ground(c, 1800)
    sw = 1 if (lt % 0.8) < 0.4 else 0
    p1 = dict(L=(150, 168, False), R=(30, 128, False)); p2 = dict(L=(118, 160, False), R=(42, -55, False))
    kid(c, ME, 540, 1800, 1.1, lt, [(0, dict(exp="happy", pose=p1, hop=20)), (0.4, dict(exp="happy", pose=p2, hop=20)),
                                     (0.8, dict(exp="happy", pose=p1, hop=20)), (1.2, dict(exp="happy", pose=p2, hop=20))])
    return ("EVERY MOVE", 0.1)

def S_cereb(c, lt, k):                    # a part at the back of your brain called the cerebellum
    bg(c, "#ffeef6", "#ffc4dd")
    brain(c, 500, 1080, 1.18, lt, None, cereb=min(1, max(0, (lt - 1.84) / 0.4)))
    if False:
        a = popk(lt, 0.6, 0.3); c.save(); c.translate(860, 1600); c.scale(a, a); A = Art(c, 8, OLC)
        A.poly([(0, 0), (80, 0), (80, 120), (150, 120), (40, 230), (-70, 120), (0, 120)], H_("#ffd23f")); c.restore()
    return ("CEREBELLUM", 1.84)

def S_predict(c, lt, k):                  # predicts exactly what that move will feel like.
    bg(c, "#2b2a5c", "#5b3f9e")
    brain(c, 540, 760, 0.85, lt, "happy")
    crystal_ball(c, 540, 1500, 1.15 * popk(lt, 0.1, 0.35) + 0.01, lt)
    sparkles(c, 540, 1380, lt, 8, 260, 1.1, 2)
    return ("PREDICTS", 0.1)

def S_before(c, lt, k):                   # So before your fingers even touch your ribs,
    bg(c, "#e6f2ff", "#b3d4ff"); ground(c, 1850)
    kk = 0.45 + 0.5 * ease(min(1, lt / 2.0))
    pose = dict(L=(6 + 19 * kk, 4 - 154 * kk, kk > 0.5), R=(6, 4, False))
    kid(c, ME, 540, 2080, 1.45, lt, [(0, dict(exp="unsure", pose=pose))])

    return ("BEFORE IT TOUCHES", 0.1)

def S_knows(c, lt, k):                    # your brain already knows...
    bg(c, "#fff8c4", "#ffd84a")
    brain(c, 540, 1250, 1.15, lt, "smug")
    bubble(c, 540, 650, "I KNEW IT", min(1, lt / 0.35) if lt > 0.15 else 0, 92, (0, 1))
    return ("ALREADY KNOWS", 0.1)

def S_down(c, lt, k):                     # and it turns the feeling down.
    bg(c, "#e0e7ff", "#a9b6ff")
    slider(c, 540, 1180, 1.05, min(1, max(0, (lt - 0.3) / 1.2)))
    outline_text(c, "FEELING", 540, 1760, 90, "#ffffff", 12)
    return ("TURNED DOWN", 0.1)

def lab_set(c):
    bg(c, "#e6fbff", "#a8e6f0"); ground(c, 1820, 560)

def S_lab(c, lt, k):                      # Scientists in London tested this with a robot.
    lab_set(c)
    shadow(c, 280, 1820, 140)
    actor(c, "mom", SCI, 280, 1820, 1.0, [(0, dict(exp="happy", pose=dict(L=(30, 128, False), R=(42, -55, False))))], lt, 4)
    if 0.3 < lt < 0.9: burst(c, 780, 1350, (lt - 0.3) / 0.6, 300, "#ffd23f")
    robot(c, 780, 1820, 0.9 * popk(lt, 0.3, 0.35) + 0.001, lt) if lt > 0.3 else None
    return ("ROBOT TEST", 0.1)

def S_stick(c, lt, k):                    # People moved a stick, and the robot tickled them.
    lab_set(c)
    kid(c, ME, 300, 1820, 0.95, lt, [(0, dict(exp="happy", pose=dict(L=(42, -55, False), R=(35, -83, True))))])
    joystick(c, 300, 1640, 0.6, lt)
    robot(c, 860, 1820, 0.8, lt, arm=1.0 if lt > 1.8 else 0.0, feather=lt > 1.8)
    return ("ROBOT TICKLE", 1.8)

def S_instant(c, lt, k):                  # When the robot copied them instantly, nothing.
    bg(c, "#dfe4ea", "#b6bfca"); ground(c, 1820)
    kid(c, ME, 330, 1820, 1.05, lt, [(0, dict(exp="tired", pose=dict(L=(42, -55, False), R=(42, -55, False))))])
    robot(c, 860, 1820, 0.8, lt, arm=1.0, feather=True)
    stopwatch(c, 840, 700, 0.42, 0.0, "0.0s")
    return ("INSTANT", 0.1)

def S_delay(c, lt, k):                    # But when they added a tiny delay, just a fifth of a second...
    bg(c, "#fff1e0", "#ffc48a")
    f = 0.2 * ease(min(1, max(0, (lt - 0.8) / 2.0)))
    stopwatch(c, 540, 1050, 1.15 * popk(lt, 0, 0.3) + 0.01, f, f"{f:.1f}s" if lt > 0.8 else "")
    return ("TINY DELAY", 0.1)

def S_tickles(c, lt, k):                  # it started to tickle.
    bg(c, "#fff8c4", "#ffb84a"); ground(c, 1820)
    kid(c, ME, 430, 1820, 1.1, lt, [(0, dict(exp="happy", pose=dict(L=(118, 160, False), R=(118, 160, False)), hop=26, shake=8))])
    robot(c, 870, 1820, 0.6, lt, arm=1.0, feather=True)
    for i, (hx, hy) in enumerate(((220, 820), (820, 700), (860, 1000))):
        if lt > 0.15 + 0.2 * i: outline_text(c, "HA!", hx, hy + 10 * math.sin(lt * 9 + i), 110, "#ffffff", 12, 0.15 * (i - 1))
    return ("IT TICKLES!", 0.0)

def S_touch(c, lt, k):                    # So a tickle isn't really about touch.
    bg(c, "#e4f6ff", "#a9e2ff")
    hand(c, 540, 1180, 1.8, 0.0, lt, 0.3)
    cross(c, 540, 1050, 1.3, (lt - 1.0) / 0.3)
    return ("NOT TOUCH", 0.1)

def S_surprise(c, lt, k):                 # It's about surprise.
    bg(c, "#ffe9f5", "#ff9ad0"); ground(c, 1820, 520)
    jack_box(c, 640, 1700, 1.05, lt, lt)
    kid(c, ME, 230, 1820, 0.9, lt, [(0, dict(exp="shocked", pose=dict(L=(118, 160, False), R=(118, 160, False)), jump=50))])
    if lt > 0.1: confetti(c, W, H, lt, 0.1, 50)
    return ("SURPRISE!", 0.15)

def S_try(c, lt, k):                      # Try it right now. Tickle your own palm...
    bg(c, "#e9f8e9", "#a8e0b6")
    hand(c, 470, 1350, 1.9, 0.0, lt, 0.0)                                     # open palm (POV)
    dx = 30 * math.sin(lt * 12)
    hand(c, 760 + dx, 1050 + 20 * math.sin(lt * 9), 0.95, -2.3, lt, 0.6, point=True)   # tickling finger from the right
    wiggle_marks(c, 520, 1250, lt, 1.0, 1)
    return ("TRY IT NOW", 0.1)

def S_else(c, lt, k):                     # then get someone else to do it.
    bg(c, "#fff3dc", "#ffcf96"); ground(c, 1820, 560)
    kid(c, ME, 360, 1820, 1.0, lt, [(0, dict(exp="happy", pose=dict(L=(30, 128, False), R=(30, 128, False)), hop=18, shake=5))])
    kid(c, FRIEND, 700, 1820, 0.96, lt, [(0, dict(exp="smug", pose=dict(L=(80, 75 + 10 * math.sin(lt * 14), False), R=(6, 4, False))))], seed=2)
    wiggle_marks(c, 520, 1300, lt, 1.1, 1)
    return ("SOMEONE ELSE", 0.1)

def S_ask(c, lt, k):                      # Which one made you laugh?
    hook_img(c, lt)
    return (None, 0)

# (start, fn, camera move, flash)
SHOTS = [
    (0.00, S_hook, "crash", False), (1.88, S_tried, "pan_r", False), (3.36, S_fingers, "pull", False),
    (4.52, S_spot, "push", False), (5.60, S_nothing, "tilt_down", False), (6.72, S_skin, "pan_l", False),
    (8.76, S_trick, "push", True), (11.04, S_move, "pan_r", False), (12.24, S_cereb, "pull", False),
    (14.96, S_predict, "tilt_up", False), (17.84, S_before, "push", False), (20.40, S_knows, "pan_l", False),
    (22.20, S_down, "pull", False), (24.52, S_lab, "pan_r", False), (27.28, S_stick, "push", False),
    (30.00, S_instant, "tilt_down", False), (32.92, S_delay, "pull", False), (36.64, S_tickles, "crash", True),
    (38.36, S_touch, "pan_l", False), (40.84, S_surprise, "push", True), (42.53, S_try, "tilt_up", False),
    (45.04, S_else, "pan_r", False), (46.68, S_ask, "pull", False),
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
    elif move == "crash": z = 1.0 + 0.16 * (k ** 0.5)
    elif move == "pan_r": z = 1.07; dx = 35 - 70 * e
    elif move == "pan_l": z = 1.07; dx = -35 + 70 * e
    elif move == "tilt_up": z = 1.07; dy = -60 + 120 * e
    elif move == "tilt_down": z = 1.07; dy = 60 - 120 * e
    mx, my = W * (z - 1) / 2, H * (z - 1) / 2
    dx = max(-mx, min(mx, dx)); dy = max(-my, min(my, dy))
    M = np.float32([[z, 0, -mx + dx], [0, z, -my + dy]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def keyword(c, s, k):
    sc = 0.5 + 0.5 * back(min(1, k)); c.save(); c.translate(540, 300); c.scale(sc, sc)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(120); wid = c.text_extents(s)[2]
    size = min(120, int(120 * 900 / max(1, wid)))
    outline_text(c, s, 0, 0, size, "#ffffff", 20); c.restore()

def frame(i):
    t = i / FPS
    idx, (t0, fn, move, flash), k, lt = shot_at(t)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    if idx == 0: lt += 0.6                       # frame 1 already mid-action (no blink, no pop)
    kw = fn(c, lt, k); s.flush()
    img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    img = np.ascontiguousarray(camera(img, move, k))
    if kw and kw[0] and lt >= kw[1]:
        s2 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4)
        keyword(cairo.Context(s2), kw[0], (lt - kw[1]) / 0.25); s2.flush()
    if fn in (S_hook, S_ask):
        s3 = cairo.ImageSurface.create_for_data(memoryview(img).cast("B"), cairo.FORMAT_ARGB32, W, H, W * 4)
        (title_hook if fn is S_hook else title_ask)(cairo.Context(s3), lt); s3.flush()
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
    for tb in (14.08, 20.55, 26.56, 29.08, 8.0, 39.4): place(buf, tb, pop(), 0.3)
    place(buf, 41.0, thud(), 0.35); place(buf, 37.0, ding(1320, 0.6), 0.25)
    return buf[:int(END * SR)]

if __name__ == "__main__":
    if sys.argv[1] == "sfx":
        from bro import write_wav; write_wav(sys.argv[2], make_sfx()); sys.exit()
    if sys.argv[1] == "sheet":
        out = sys.argv[2]; tiles = []
        for j, (t0, fn, mv, fl) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END
            for tt in (t0 + 0.02 if j == 0 else t0 + 0.3, t0 + (t1 - t0) * 0.8):
                im = cv2.resize(frame(int(tt * FPS))[:, :, :3], (270, 480))
                cv2.putText(im, f"{j+1} {tt:.1f}s", (8, 470), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                tiles.append(im)
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        rows = [np.hstack(tiles[r:r + 8]) for r in range(0, len(tiles), 8)]
        cv2.imwrite(out, np.vstack(rows)); sys.exit()
    if sys.argv[1] == "still":
        for a in sys.argv[2:]: cv2.imwrite(f"{OUT}/st_{a}.png", cv2.resize(frame(int(float(a) * FPS))[:, :, :3], (540, 960)))
        sys.exit()
    f0, f1, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
