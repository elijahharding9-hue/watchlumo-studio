"""For 24 Hours You Can Freeze Time, REBUILT on flyworld (rule 74/84). Same voice/words as freeze.py.
python3 freeze2.py sheet t.. | sfx out.wav | render"""
import sys, math, json, os
sys.path.insert(0, "/home/claude/kit")
import flyworld as F
from flyworld import SX, ease, cl, pop, act, POSE, HERO
import says as S2
import freeze as FZ
from bro import bubble, H_
from fx import outline_text
from wardrobe import random_casual

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/freeze/words.json"))]
END = round(WORDS[-1][2] + .8, 2)
def T(word, n=1):
    k = 0
    for w, a, b in WORDS:
        if "".join(ch for ch in w if ch.isalnum()) == word:
            k += 1
            if k == n: return a
    raise KeyError(word)

FY, SC = 1830, .86; FACE_Y = FY - 760 * SC; BY = FACE_Y - 240
MOM, TEACH = S2.MOM, S2.TEACH; CRUSH = random_casual("mom", 58, S2.ME)
PASS = [random_casual(k, 400 + i, S2.ME) for i, k in enumerate(("man", "mom", "man"))]
IDLE, UP, NERV = POSE["IDLE"], POSE["HANDS_UP"], POSE["NERVOUS"]; SNAP = POSE.get("ONE_UP", POSE["POINT_R"]); PT = POSE["POINT_R"]
PUSH = dict(L=(70, 80, False), R=(70, 80, False)); WALK = POSE.get("WAVE", IDLE)
tStop = T("stops")
def frozen(t): return t < T("You") or t > tStop


def street_frozen(c, t): F.loc(c, "street", t); FZ.drops(c, 70, 4, t)
def street_end(c, t): F.loc(c, "street", t); FZ.drops(c, 60, 9, t); c.set_source_rgba(.1, .12, .3, .25 * cl((t - T("But")) / 1.0)); c.rectangle(0, 0, 1080, 1920); c.fill()
SETS = [street_frozen, "bedroom", "kitchen", "classroom", street_frozen, street_end]


def plane(c, x, y, s):
    A = F.Q.styles.Art(c, 5, (.17, .14, .19)); c.save(); c.translate(x, y); c.rotate(-.2); c.scale(s, s)
    A.poly([(-60, 0), (60, -10), (-20, 30)], H_("#ffffff")); A.poly([(-60, 0), (60, -10), (-10, -25)], H_("#e9eef2")); c.restore()


def actors(c, t, i):
    if i == 0:                                                   # frame 1: the frozen street
        act(c, "man", PASS[0], 860, FY - 60, SC * .85, 0.5, "shocked", WALK, 11, face="left")
        act(c, "mom", PASS[1], 180, FY - 80, SC * .8, 0.5, "happy", IDLE, 12)
        FZ.dog_at(c, 700, 1380, .55)
        act(c, "man", HERO, 470, FY, SC, t, "smug", SNAP, 1)
    elif i == 1:                                                 # bedroom: snap, the world stops
        act(c, "man", HERO, 560, FY, SC, t, "smug", SNAP, 1)
        if T("snap") < t < T("snap") + .5: FZ.burst(c, 700, FY - 820 * SC, cl((t - T("snap")) / .3), 110, "#ffd23f", 10) if hasattr(FZ, "burst") else None
    elif i == 2:                                                 # kitchen: mom mid-shout, dog mid-jump, the last slice
        act(c, "mom", MOM, 820, FY, SC, 7.0, "shocked", PT, 3, face="left")
        bubble(c, 800, BY - 40, "GO TO YOUR R-", 1, 52, (1, 1))
        FZ.dog_at(c, 280, 880, .75); [c.move_to(120 + 40 * k, 1120 + 30 * k) or c.line_to(60 + 40 * k, 1180 + 30 * k) for k in range(3)]; c.set_source_rgba(1, 1, 1, .8); c.set_line_width(8); c.stroke()
        F.Q.P.table(c, 540, FY, 1.3, "#b07a45"); FZ.cake(c, 560, FY - 330, .8, cl((t - T("eat") - .3) / .8))
        if t > T("You", 2) - .3: act(c, "man", HERO, 470, FY + 40, SC, t, "smug", SNAP, 1)
    elif i == 3:                                                 # classroom: slide your desk next to your crush
        act(c, "man", TEACH, 250, FY - 40, SC * .9, 3.0, "smug", PT, 5)
        plane(c, 560, 900, 1.0)
        act(c, "mom", CRUSH, 840, FY, SC * .92, 1.0, "happy", IDLE, 9, face="left"); F.Q.P.desk(c, 840, FY + 30, .9, "#f4ead8", False, False)
        dx = 260 * ease((t - T("slide")) / 1.4)
        act(c, "man", HERO, 380 + dx, FY, SC, t, "happy", PUSH, 1); F.Q.P.desk(c, 480 + dx, FY + 30, .9, "#f4ead8", False, False)
        if t > T("crushs") - .2: FZ.hearts_float(c, 700, 1150, t, 4, 2) if hasattr(FZ, "hearts_float") else None
    elif i == 4:                                                 # walk home: poke a raindrop, best day ever
        act(c, "mom", PASS[1], 880, FY - 70, SC * .82, 2.0, "happy", IDLE, 12, face="left")
        pk = T("poke"); wob = 1 + .3 * math.sin(max(0, t - pk) * 25) * math.exp(-max(0, t - pk) * 3) if t > pk else 1
        c.save(); c.translate(720, FY - 830 * SC); c.scale(2.2 * wob, 2.2 / wob); c.move_to(0, -26); c.curve_to(14, -4, 14, 14, 0, 14); c.curve_to(-14, 14, -14, -4, 0, -26); c.close_path()
        c.set_source_rgba(.6, .82, 1, .95); c.fill_preserve(); c.set_source_rgb(.17, .14, .19); c.set_line_width(1.5); c.stroke(); c.restore()
        best = T("Best")
        act(c, "man", HERO, 520, FY, SC, t, "happy", UP if t > best else PT, 1, bounce=14 if t > best else 0)
    elif i == 5:                                                 # across the street: someone blinks... and walks towards you
        bl = T("blinks"); wk = T("walking")
        u = ease((t - wk) / 2.2); sx, sfy, ss = 820 - 260 * u, 1640 + 260 * u, .62 + .55 * u
        if t > T("Someone", 1) and t < wk: sx -= 40 * (t - T("Someone"))
        FZ.stranger(c, sx, sfy, ss, t, bl < t < bl + .28, glow=u)
        act(c, "man", PASS[0], 160, FY - 60, SC * .8, 1.0, "happy", IDLE, 11)
        act(c, "man", HERO, 330, FY, SC, t, "scared" if t > T("Someone") else "unsure", NERV if t > T("Someone") else IDLE, 1)


SEYE = (820, 1640 - 440 * .62)
CAMK = [(0, SX(0, 560), 1100, 1.05), (1.3, SX(0, 560), 1100, 1.08), (3.1, SX(0, 500), FACE_Y + 40, 1.6),
        (T("You") + .3, SX(1, 620), FY - 760 * SC, 1.9), (tStop - .05, SX(1, 620), FY - 760 * SC, 2.0), (tStop + .4, SX(1, 560), 1150, 1.02), (T("Your") - .05, SX(1, 560), 1150, 1.05),
        (T("Your") + .3, SX(2, 720), 1150, 1.15), (7.2, SX(2, 800), 1250, 1.75), (T("Your", 2) - .05, SX(2, 805), 1250, 1.8),
        (T("Your", 2) + .35, SX(2, 300), 1000, 1.5), (T("You", 2) - .05, SX(2, 300), 1000, 1.55),
        (T("You", 2) + .35, SX(2, 520), 1300, 1.25), (T("nobody") - .1, SX(2, 520), 1300, 1.3), (T("nobody") + .25, SX(2, 470), FACE_Y + 80, 1.9), (T("At") - .05, SX(2, 470), FACE_Y + 80, 1.95),
        (T("At") + .35, SX(3, 560), 1150, 1.02), (T("slide") + .2, SX(3, 560), 1150, 1.06), (T("crushs") - .3, SX(3, 680), 1250, 1.5), (T("On") - .05, SX(3, 680), 1250, 1.55),
        (T("On") + .35, SX(4, 560), 1100, 1.0), (T("poke") - .6, SX(4, 600), 1150, 1.15), (T("poke") - .1, SX(4, 680), FY - 800 * SC, 2.2), (T("Best") - .05, SX(4, 680), FY - 800 * SC, 2.3),
        (T("Best") + .35, SX(4, 560), 1100, 1.0), (T("But") - .05, SX(4, 560), 1100, 1.04),
        (T("But") + .4, SX(5, 560), 1120, 1.02), (T("blinks") - .45, SX(5, 680), 1250, 1.2), (T("blinks") - .05, SX(5, SEYE[0]), SEYE[1] + 40, 2.5), (T("Someone") - .05, SX(5, SEYE[0]), SEYE[1] + 40, 2.55),
        (T("Someone") + .35, SX(5, 580), 1150, 1.08), (T("walking") - .05, SX(5, 580), 1150, 1.1), (T("Who") - .05, SX(5, 520), 1300, 1.3),
        (T("Who") + .3, SX(5, 360), FACE_Y + 80, 1.7), (END, SX(5, 360), FACE_Y + 80, 1.78)]
CAM = F.Cam(CAMK)


def labels(c, t):
    if frozen(t): FZ.freeze(c, cl((t - tStop) / .15) if t > tStop else 1.0)
    def tag(txt, t0, t1, y=330, size=64, col="#7fd4ff"):
        if t0 < t < t1: F.Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("SNAP!", T("snap"), tStop - .1, col="#ffd23f"); tag("MID-AIR", T("air") - .2, T("You", 2) - .1, col="#ffffff")
    tag("NOBODY SEES", T("nobody"), T("At") - .1); tag("FROZEN RAIN", T("rain") - .1, T("poke") - .1, col="#ffffff"); tag("BEST DAY EVER", T("Best"), T("But") - .1, col="#ffd23f")
    tag("STILL MOVING", T("Someone") + .1, T("And") - .1, col="#ff6b6b")
    if t > T("Who"):
        q = F.back(cl((t - T("Who")) / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
        outline_text(c, "WHO DO YOU", 0, -60, 105, "#ffffff", 14); outline_text(c, "THINK IT IS?", 0, 70, 115, "#7fd4ff", 18); c.restore()


def title(c, t):
    q = F.back(min(1, t / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "YOU CAN", 0, -60, 110, "#ffffff", 14); outline_text(c, "FREEZE TIME", 0, 70, 120, "#7fd4ff", 18); c.restore()


FILM = F.Film(SETS, actors, CAM, WORDS, END, labels, title)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet": FILM.sheet(a[2:], os.environ.get("OUT", "/tmp/freeze2.png")); print("ok")
    elif a[1] == "sfx":
        from bro import write_wav
        write_wav(a[2], F.sfx(WORDS, END, CAM, pops=[T("snap"), T("poke"), T("blinks")], dings=[tStop, T("Best")], thuds=[T("Someone")]))
    elif a[1] == "render": FILM.render("freeze2", "/home/claude/freeze2_v.mp4")
