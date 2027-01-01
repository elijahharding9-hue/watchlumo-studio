"""Your Reflection Stops Copying You, REBUILT on flyworld (rule 74/84). Sets side by side, one camera:
your bathroom (the reflection brushes, stops, watches, won't wave, smiles), the school corridor windows (it follows, too close),
the bathroom at night (the mirror is empty), the dark hallway (someone brushing their teeth).
python3 mirror2.py sheet t.. | test | sfx out.wav | render"""
import sys, math, json, os, random
sys.path.insert(0, "/home/claude/kit")
import flyworld as F
from flyworld import SX, ease, cl, pop, act, POSE, HERO
from bro import H_, bubble
from fx import outline_text
from locations import loc
import cairocffi as cairo

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/mirror/words.json"))]
END = round(WORDS[-1][2] + .8, 2)
def T(word, n=1):
    k = 0
    for w, a, b in WORDS:
        if "".join(ch for ch in w if ch.isalnum()) == word:
            k += 1
            if k == n: return a
    raise KeyError(word)

FY, SC = 1830, .86; FACE_Y = FY - 760 * SC
A_ = F.Q.styles.Art; OL = (.17, .14, .19); P = F.Q.P
IDLE, CHEEKS, NERV = POSE["IDLE"], POSE["CHEEKS"], POSE["NERVOUS"]
BR = dict(L=(8, 5, False), R=(25, 160, True))                 # toothbrush at the mouth
DOWN = dict(L=(8, 5, False), R=(8, 5, False))
WAVE = dict(L=(8, 5, False), R=(160, 120, False))
MX0, MX1, MY0, MY1 = 540, 1010, 500, 1330                     # the mirror glass
RX = 775                                                        # where your reflection stands


def grad(c, y0, y1, c0, c1, x0=-60, x1=1140):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *H_(c0)); g.add_color_stop_rgb(1, *H_(c1)); c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()


def tiles(c, y1, col="#cfeff0", dark=False):
    grad(c, -60, y1, "#1d2238" if dark else col, "#121528" if dark else "#a8dcdf")
    for y in range(0, int(y1), 110):
        for x in range(-40, 1140, 110): c.rectangle(x + 3, y + 3, 104, 104); c.set_source_rgba(1, 1, 1, .04 if dark else .14); c.fill()


def toothbrush(c, x, y, t, on=True, flip=1):
    c.save(); c.translate(x + (7 * math.sin(t * 28) if on else 0), y); c.scale(flip, 1); c.rotate(-1.25); A = A_(c, 5, OL)
    A.poly([(-8, 0), (8, 0), (8, 130), (-8, 130)], H_("#3fa7ff")); A.poly([(-12, -34), (12, -34), (12, 0), (-12, 0)], H_("#ffffff")); c.restore()


def bathroom(c, t, dark=False, inside=None):
    tiles(c, 1500, dark=dark)
    c.set_source_rgb(*H_("#2a2d40" if dark else "#e9e4da")); c.rectangle(-60, 1500, 1200, 500); c.fill()
    A = A_(c, 10, OL)
    A.poly([(MX0 - 30, MY0 - 30), (MX1 + 30, MY0 - 30), (MX1 + 30, MY1 + 30), (MX0 - 30, MY1 + 30)], H_("#8a6a4a" if dark else "#c9a77c"))
    c.save(); c.rectangle(MX0, MY0, MX1 - MX0, MY1 - MY0); c.clip()
    tiles(c, 1500, "#bfe6ee", dark)                                                        # the room, reflected
    c.set_source_rgba(.75, .92, 1, .18 if not dark else .06); c.rectangle(MX0, MY0, MX1 - MX0, MY1 - MY0); c.fill()
    if inside: inside(c)
    for k in range(2):
        c.move_to(MX0 + 70 + k * 60, MY0); c.line_to(MX0 - 70 + k * 60, MY1); c.set_source_rgba(1, 1, 1, .22 if not dark else .08); c.set_line_width(24); c.stroke()
    c.restore()
    A.poly([(500, 1380), (1060, 1380), (1060, 1830), (500, 1830)], H_("#5d6f8a" if dark else "#f4f4f4"))                  # vanity + sink
    A.poly([(480, 1350), (1080, 1350), (1080, 1395), (480, 1395)], H_("#3d4a60" if dark else "#dfe6ea"))
    A.ell(RX + 20, 1372, 130, 22, H_("#c9d6dc" if not dark else "#2a3448")); A.limb([(RX + 170, 1350), (RX + 170, 1310), (RX + 120, 1310)], 14, H_("#b7c3c9"))
    for x in (610, 940): A.ell(x, 1600, 14, 14, H_("#c9a77c"))
    A.poly([(60, 380), (360, 380), (360, 470), (60, 470)], H_("#ffffff" if not dark else "#3a4058"))                   # towel rail + towel
    A.poly([(120, 470), (300, 470), (300, 820), (120, 820)], H_("#ff8fa3" if not dark else "#5a3a48"))


def reflection(c, t, exp, pose, brush=None, scale=SC):
    act(c, "man", HERO, RX, FY, scale, t, exp, pose, 3, face="left", shadow_w=False)
    if brush is not None: toothbrush(c, RX - 18, FY - 760 * scale + 66, t, brush, -1)


# ---------------------------------------------------------------- sets
def phase(t):
    if t < T("Youre") - .1: return "hook"
    if t < T("stops", 2) - .05: return "brush"
    if t < T("You", 2) - .1: return "stare"
    if t < T("smiles") - .1: return "nowave"
    return "smile"


def s_bath(c, t):
    ph = phase(t)
    def inside(c):
        if ph == "hook": reflection(c, t, "happy", WAVE)
        elif ph == "brush": reflection(c, t, "happy", BR, True)
        elif ph == "stare": reflection(c, t, "idle", DOWN)
        elif ph == "nowave": reflection(c, t, "idle", DOWN)
        else: reflection(c, t, "smug", DOWN)
    bathroom(c, t, False, inside)
    if ph == "smile": c.set_source_rgba(.1, .05, .2, .12 * cl((t - T("smiles")) / .6)); c.rectangle(-60, -60, 1200, 2040); c.fill()


def s_corridor(c, t):
    loc(c, "corridor", t)
    t0 = T("At")
    for k, wx in enumerate((200, 540, 880)):
        A = A_(c, 9, OL); A.poly([(wx - 150, 420), (wx + 150, 420), (wx + 150, 940), (wx - 150, 940)], H_("#ffffff"))
        c.save(); c.rectangle(wx - 130, 440, 260, 480); c.clip(); c.set_source_rgb(*H_("#3a5a7a")); c.paint()
        youx = you_x(t)
        rx = youx - (60 if t < T("too") else 20)                                            # the reflection walks where you walk... then closer
        if abs(rx - wx) < 260:
            sc = .5 if t < T("too") - .2 else .5 + .35 * cl((t - T("too") + .2) / .8)
            act(c, "man", HERO, rx, 900 + 260 * sc, sc, t, "smug", DOWN if abs(rx - wx) > 40 else WAVE, 3, face="right", shadow_w=False)
        c.set_source_rgba(1, 1, 1, .12); c.paint(); c.restore()
        c.move_to(wx, 440); c.line_to(wx, 920); c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.stroke()


def you_x(t): return 120 + 760 * cl((t - T("At") + .1) / 4.6)


def s_night(c, t):
    empty = t > T("its", 2) - .15
    def inside(c):
        if not empty: reflection(c, t, "unsure", DOWN)
    bathroom(c, t, True, inside)
    c.save(); g = cairo.RadialGradient(300, 1100, 20, 300, 1100, 700); g.add_color_stop_rgba(0, 1, .95, .8, .18); g.add_color_stop_rgba(1, 1, .95, .8, 0); c.set_source(g); c.paint(); c.restore()


def s_hall(c, t):
    grad(c, -60, 1500, "#11121e", "#1d1f33"); c.set_source_rgb(*H_("#1a1b2a")); c.rectangle(-60, 1500, 1200, 500); c.fill()
    A = A_(c, 10, OL)
    for x in (120, 260): A.poly([(x - 50, 500), (x + 50, 500), (x + 50, 640), (x - 50, 640)], H_("#2a2d40"))               # picture frames in the dark
    A.poly([(620, 1500), (920, 1500), (920, 700), (620, 700)], H_("#2a2d40"))
    op = .25 + .1 * math.sin(t * 3)
    c.move_to(905, 700); c.line_to(920, 1500); c.line_to(1000, 1500); c.line_to(960, 700); c.close_path(); c.set_source_rgba(1, .9, .5, .55); c.fill()   # light under/around the door
    c.move_to(920, 1500); c.line_to(1000, 1500); c.line_to(1140, 1900); c.line_to(880, 1900); c.close_path(); c.set_source_rgba(1, .9, .5, op); c.fill()
    A.ell(650, 1120, 14, 14, H_("#c9a77c"))
    t0 = T("brushing", 2) - .1
    for i in range(int(max(0, t - t0) * 3)):
        rr = random.Random(i); k = cl((t - t0 - i / 3) / .2)
        c.save(); c.translate(rr.uniform(700, 1000), rr.uniform(760, 1300)); c.rotate(rr.uniform(-.3, .3)); c.scale(k, k)
        outline_text(c, "brush", 0, 0, 46, "#fff1a8", 6); c.restore()


SETS = [s_bath, s_corridor, s_night, s_hall]


def actors(c, t, i):
    if i == 0:
        ph = phase(t)
        if ph == "hook":
            act(c, "man", HERO, 280, FY, SC, t, "shocked", CHEEKS, 3, face="right")
        elif ph in ("brush", "stare"):
            act(c, "man", HERO, 280, FY, SC, t, "happy" if ph == "brush" else "unsure", BR, 3, face="right")
            toothbrush(c, 298, FY - 760 * SC + 66, t, True)
        elif ph == "nowave":
            act(c, "man", HERO, 280, FY, SC, t, "unsure" if t < T("It", 2) else "scared", WAVE if t < T("Then") - .2 else NERV, 3, face="right")
        else:
            act(c, "man", HERO, 280, FY, SC, t, "scared", NERV, 3, face="right")
    elif i == 1:
        x = you_x(t); ph = t * 12
        look = t > T("too") - .1
        pose = dict(L=(25 + 25 * math.sin(ph), 60, False), R=(25 - 25 * math.sin(ph), 60, False), legs="walk", walkph=ph) if not look else NERV
        act(c, "man", HERO, x, FY, SC, t, "scared" if look else "unsure", pose, 3, face="left" if look else "right")
    elif i == 2:
        empty = t > T("its", 2) - .15
        act(c, "man", HERO, 280, FY, SC, t, "shocked" if empty else "unsure", CHEEKS if empty else DOWN, 3, face="right")
        c.set_source_rgba(.02, .03, .12, .3); c.rectangle(-60, -60, 1200, 2040); c.fill()
    elif i == 3:
        act(c, "man", HERO, 300, FY, SC, t, "scared", NERV, 3, face="right")
        c.set_source_rgba(.02, .03, .12, .25); c.rectangle(-60, -60, 1200, 2040); c.fill()


CAMK = [(0, SX(0, 540), 1100, 1.05), (.9, SX(0, 540), 1100, 1.08), (1.3, SX(0, 540), 1160, 1.3), (T("Youre") - .05, SX(0, 540), 1160, 1.32),
        (T("Youre") + .3, SX(0, 520), 1170, 1.5), (T("stops", 2) - .05, SX(0, 520), 1170, 1.52), (T("stops", 2) + .3, SX(0, 770), 1150, 2.0), (T("You") - .05, SX(0, 770), 1150, 2.02),
        (T("You") + .3, SX(0, 310), 1150, 1.9), (T("It") - .05, SX(0, 310), 1150, 1.92), (T("It") + .3, SX(0, 770), 1150, 2.1), (T("You", 2) - .05, SX(0, 770), 1150, 2.12),
        (T("You", 2) + .3, SX(0, 540), 1160, 1.3), (T("Then") - .05, SX(0, 540), 1160, 1.33), (T("Then") + .35, SX(0, 770), 1160, 2.3), (T("and", 2) - .05, SX(0, 770), 1160, 2.32),
        (T("and", 2) + .3, SX(0, 290), 1160, 2.2), (T("At") - .05, SX(0, 290), 1160, 2.22)]
for tt in (T("At") + .35, T("every") + .1, T("pass") + .1, T("walking") + .1):
    CAMK.append((tt, SX(1, max(330, min(750, you_x(tt)))), 1100, 1.35))
CAMK += [(T("too") + .2, SX(1, max(330, min(750, you_x(T("too"))))), 1000, 1.6), (T("That") - .05, SX(1, max(330, min(750, you_x(T("That"))))), 1000, 1.62),
         (T("That") + .35, SX(2, 540), 1150, 1.1), (T("and", 3) - .05, SX(2, 560), 1150, 1.15), (T("and", 3) + .3, SX(2, 770), 1000, 1.7), (T("Then", 2) - .05, SX(2, 770), 1000, 1.72),
         (T("Then", 2) + .35, SX(3, 540), 1150, 1.05), (T("brushing", 2) - .05, SX(3, 560), 1150, 1.1), (T("brushing", 2) + .3, SX(3, 760), 1100, 1.5), (T("What") - .05, SX(3, 760), 1100, 1.52),
         (T("What") + .35, SX(3, 540), 1150, 1.05), (END, SX(3, 540), 1150, 1.08)]
CAM = F.Cam(CAMK)


def labels(c, t):
    def tag(txt, t0, t1, y=330, size=64, col="#ffd23f"):
        if t0 < t < t1: F.Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("IT STOPS", T("stops", 2) - .05, T("You") - .1, col="#ff6b6b"); tag("EMPTY", T("empty") - .05, T("Then", 2) - .1, col="#ff6b6b")
    if t > T("What"):
        q = F.back(cl((t - T("What")) / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
        outline_text(c, "WHAT WOULD", 0, -60, 105, "#ffffff", 14); outline_text(c, "YOU DO?", 0, 70, 125, "#ff5a5a", 18); c.restore()


def title(c, t):
    q = F.back(min(1, t / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "YOUR REFLECTION", 0, -60, 100, "#ffffff", 14); outline_text(c, "STOPS COPYING YOU", 0, 60, 90, "#ff5a5a", 16); c.restore()


FILM = F.Film(SETS, actors, CAM, WORDS, END, labels, title)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet": FILM.sheet(a[2:], os.environ.get("OUT", "/tmp/mirror2.png")); print("ok")
    elif a[1] == "test":
        for i in range(0, int(END * 30), 3): FILM.frame(i)
        print("all frames ok")
    elif a[1] == "sfx":
        from bro import write_wav
        write_wav(a[2], F.sfx(WORDS, END, CAM, pops=[T("stops", 2), T("smiles")], dings=[T("What")], thuds=[T("empty"), T("brushing", 2)]))
    elif a[1] == "render": FILM.render("mirror2", "/home/claude/mirror2_v.mp4")
