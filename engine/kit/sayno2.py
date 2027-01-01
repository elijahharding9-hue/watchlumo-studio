"""Say NO to Everything for 24 Hours, REBUILT in the locked style (rule 74): detailed sets side by side, one camera flying
between them, push-ins on every punchline, grown-up cast, film grade. Same voice/words as sayno.py.
python3 sayno2.py sheet t.. | sfx out.wav | render"""
import sys, math, json, os
sys.path.insert(0, "/home/claude/kit")
import flyworld as F
from flyworld import SX, ease, cl, pop, act, POSE, HERO
import says as S2
import sayno as SN
import animals as AN
from bro import bubble, H_
from fx import outline_text
from wardrobe import random_casual
import cairocffi as cairo

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/sayno/words.json"))]
END = round(WORDS[-1][2] + .8, 2)
def T(word, n=1):
    k = 0
    for w, a, b in WORDS:
        if "".join(ch for ch in w if ch.isalnum()) == word:
            k += 1
            if k == n: return a
    raise KeyError(word)

MOM, TEACH, FRIEND, SUIT = S2.MOM, S2.TEACH, F.Q.MATE, SN.SUIT
CRUSH = random_casual("mom", 58, S2.ME)
FY, SC = 1830, .86
HOLD = dict(L=(35, -83, True), R=(35, -83, True)); OFFER = dict(L=(20, 10, False), R=(70, 80, False)); IDLE = POSE["IDLE"]
UP = POSE["HANDS_UP"]; SHRUG = POSE["SHRUG"]; NERV = POSE["NERVOUS"]; PT = POSE["POINT_R"]


def hand_of(x, sc=SC): return x + 165 * sc, FY - 640 * sc           # where an OFFER hand ends up (checked on stills)
def face(x, sc=SC): return x, FY - 760 * sc
FACE_Y = FY - 760 * SC; BY = FACE_Y - 240


def plate(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = F.Q.styles.Art(c, 7, (.17, .14, .19)); A.ell(0, 30, 120, 30, H_("#ffffff"))
    for bx, by in ((-40, -20), (10, -40), (50, -10)): A.limb([(bx, 20), (bx, -5)], 18, H_("#7cbf4a")); A.ell(bx, by - 20, 38, 34, H_("#35a36a"))
    c.restore()


def phone(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); A = F.Q.styles.Art(c, 7, (.17, .14, .19))
    A.poly([(-70, -125), (70, -125), (70, 125), (-70, 125)], H_("#1d1b33")); A.poly([(-58, -108), (58, -108), (58, 108), (-58, 108)], H_("#e23b3b"))
    secs = max(0, 86400 - int(t * 7)); outline_text(c, "SAY NO", 0, -30, 34, "#ffffff", 4); outline_text(c, f"{secs // 3600:02d}:{secs // 60 % 60:02d}:{secs % 60:02d}", 0, 30, 28, "#ffffff", 4)
    c.restore()


def no_bub(c, x, y, t, t0, txt="NO.", size=70, side=(0, 1)):
    if t > t0: bubble(c, x, y, txt, (t - t0) / .22, size, side)


def tint(c, col=(.08, .08, .22), a=.35): c.set_source_rgba(*col, a); c.rectangle(0, 0, 1080, 1920); c.fill()


def lunch(c, t): F.loc(c, "corridor", t)
def evening(c, t): F.loc(c, "kitchen", t); tint(c)
SETS = [lunch, "bedroom", "kitchen", "classroom", "street", "street", "park", "corridor", evening]


def actors(c, t, i):
    if i == 0:                                                           # frame 1: the climax, everything turned down
        c.save(); c.translate(230, 1500); c.scale(.55, .55); c.translate(-230, -1500); AN.dog(c, S2.DOG, (230, 1830), "sad"); c.restore(); SN.xmark(c, 230, 1560, .7, 1)
        S2.pizza(c, 860, 1350, .7, t, False); SN.xmark(c, 860, 1350, .7, 1); SN.money(c, 860, 1700, .8); SN.xmark(c, 860, 1700, .6, 1)
        act(c, "man", HERO, 520, FY, SC, t, "smug", SHRUG, 1); no_bub(c, 520, 860, t, -1, "NO.", 90)
    elif i == 1:                                                         # bedroom: the rule starts
        easy = T("At")
        if t < easy:
            act(c, "man", HERO, 560, FY, SC, t, "shocked", HOLD, 1); phone(c, 560, FY - 470 * SC, .9, t)
        else: act(c, "man", HERO, 560, FY, SC, t, "smug", SHRUG, 1)
    elif i == 2:                                                         # kitchen: broccoli
        no = T("No")
        act(c, "mom", MOM, 760, FY, SC, t, "happy" if t < no else "shocked", OFFER, 3); hx, hy = hand_of(760); plate(c, hx, hy, .8)
        act(c, "man", HERO, 320, FY, SC, t, "smug", IDLE, 1)
        if t > T("Mom"): bubble(c, 720, 800, "Broccoli?", cl((t - T("Mom") - .2) / .25), 56, (1, 1))
        no_bub(c, 330, BY, t, no)
    elif i == 3:                                                         # classroom: homework... wait
        no, wait = T("No", 2), T("wait")
        act(c, "man", TEACH, 760, FY, SC, t, "smug", PT, 5, face="left")
        act(c, "man", HERO, 320, FY, SC, t, "scared" if t > wait else "smug", NERV if t > wait else IDLE, 1)
        if t > T("teacher"): bubble(c, 740, 800, "Homework?", cl((t - T("teacher")) / .25), 56, (1, 1))
        no_bub(c, 330, BY, t, no, "No..." if t < wait else "No... WAIT", 56)
    elif i == 4:                                                         # street: tickets
        hold, says = T("holds"), T("says")
        act(c, "man", FRIEND, 740, FY, SC, t, "happy", UP if t > hold else IDLE, 7, bounce=8 if t > hold else 0)
        if t > hold: SN.tickets(c, 740, FY - 900 * SC - 20 * abs(math.sin(t * 4)), .8 * pop(t, hold))
        act(c, "man", HERO, 320, FY, SC, t, "shocked" if t > says else "happy", IDLE, 1)
        no_bub(c, 330, BY, t, T("no", 2), "NO!", 90)
    elif i == 5:                                                         # street further on: free car
        F.Q.P.car(c, 620, FY, 1.6, "#e23b3b", facing=-1); SN.bow(c, 640, FY - 330, 1.0)
        act(c, "man", SUIT, 930, FY, SC, t, "happy", OFFER, 6, face="left")
        act(c, "man", HERO, 200, FY, SC, t, "unsure", SHRUG, 1)
        if t > T("asks", 3): bubble(c, 880, 820, "Free car?", cl((t - T("asks", 3)) / .25), 56, (1, 1))
        no_bub(c, 220, BY, t, T("No", 3))
    elif i == 6:                                                         # park: your crush
        no = T("No", 4)
        act(c, "mom", CRUSH, 760, FY, SC, t, "happy" if t < no else "sad", IDLE, 9, face="left")
        if t < no: S2.hearts_float(c, 760, 1150, t, 5, 4) if hasattr(S2, "hearts_float") else None
        act(c, "man", HERO, 320, FY, SC, t, "happy" if t < no else "shocked", IDLE, 1)
        if t > T("crush"): bubble(c, 740, 800, "Hang out?", cl((t - T("crush") - .2) / .25), 56, (1, 1))
        no_bub(c, 330, BY, t, no, "NO!", 80)
    elif i == 7:                                                         # lunch: puppy, pizza, a million dollars
        t1, t2, t3 = T("puppy"), T("pizza"), T("million")
        c.save(); c.translate(230, 1500); c.scale(.55, .55); c.translate(-230, -1500); AN.dog(c, S2.DOG, (230, 1830), "happy" if t < t1 + .4 else "sad"); c.restore()
        SN.xmark(c, 230, 1560, .7, (t - t1 - .25) / .25)
        S2.pizza(c, 560, 1380, .7, t, True); SN.xmark(c, 560, 1380, .7, (t - t2 - .25) / .25)
        SN.money(c, 860, 1640, .9); SN.xmark(c, 860, 1640, .7, (t - t3 - .3) / .25)
        act(c, "man", HERO, 560, FY + 40, SC * .95, t, "sad", IDLE, 1)
    elif i == 8:                                                         # evening kitchen: the last question
        q = T("Do")
        act(c, "mom", MOM, 760, FY, SC, t, "smug", IDLE, 3, face="left")
        act(c, "man", HERO, 320, FY, SC, t, "scared" if t > T("And") else "happy", NERV if t > T("And") else UP, 1)
        if t > q - .1: bubble(c, 720, 800, "Want to stop saying no?", cl((t - q + .1) / .3), 48, (1, 1))
        no_bub(c, 330, BY, t, T("say", 2) + .25, "N...", 90)


fx0, fy0 = face(320); fy0 += 20
CAMK = [(0, SX(0, 560), 1250, 1.12), (1.2, SX(0, 560), 1250, 1.16),
        (1.5, SX(1, 560), 1250, 1.2), (3.6, SX(1, 560), FY - 470 * SC, 2.0),                            # push into the phone
        (3.95, SX(1, 560), 1150, 1.02), (5.0, SX(1, 540), 1150, 1.06),                                   # pull back: easy
        (5.35, SX(2, 560), 1180, 1.08), (6.35, SX(2, 580), 1180, 1.14), (6.7, SX(2, fx0), fy0 + 40, 2.1), (6.95, SX(2, fx0), fy0 + 40, 2.15),
        (7.3, SX(3, 560), 1160, 1.05), (8.55, SX(3, 540), 1160, 1.12), (8.9, SX(3, fx0), fy0 + 40, 2.2), (9.9, SX(3, fx0), fy0 + 40, 2.35),
        (10.3, SX(4, 560), 1170, 1.02), (11.3, SX(4, 600), 1170, 1.08), (11.8, SX(4, 740), FY - 900 * SC, 1.7), (13.6, SX(4, 740), FY - 880 * SC, 1.8),
        (14.0, SX(4, fx0), fy0 + 40, 2.3), (15.35, SX(4, fx0), fy0 + 40, 2.45),
        (15.9, SX(5, 560), 1180, 1.0), (17.75, SX(5, 600), 1180, 1.08), (18.05, SX(5, 210), fy0 + 40, 2.0), (18.45, SX(5, 210), fy0 + 40, 2.05),
        (18.9, SX(6, 560), 1170, 1.02), (20.2, SX(6, 600), 1170, 1.1), (20.55, SX(6, 760), FACE_Y + 60, 2.0), (21.0, SX(6, 760), FACE_Y + 60, 2.05),
        (21.4, SX(7, 560), 1180, 1.02), (22.3, SX(7, 540), 1200, 1.06), (22.7, SX(7, 240), 1500, 1.6), (23.05, SX(7, 250), 1500, 1.65),
        (23.35, SX(7, 560), 1400, 1.6), (23.8, SX(7, 560), 1400, 1.65), (24.1, SX(7, 860), 1600, 1.6), (24.6, SX(7, 860), 1600, 1.65), (25.0, SX(7, 560), 1180, 1.05),
        (25.45, SX(8, 560), 1170, 1.04), (26.2, SX(8, 580), 1170, 1.1), (26.6, SX(8, 740), 1150, 1.5), (27.5, SX(8, 740), 1150, 1.55),
        (28.0, SX(8, fx0), fy0 + 40, 2.4), (END, SX(8, fx0), fy0 + 40, 2.55)]
CAM = F.Cam(CAMK)


def labels(c, t):
    def tag(txt, t0, t1, y=330, size=64, col="#ffd23f"):
        if t0 < t < t1: F.Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("24 HOURS", 1.6, T("At") - .1); tag("EASY", T("At"), T("Mom") - .1, col="#ffffff")
    tag("THE BIGGEST GAME", T("biggest") - .1, T("and")); tag("FREE CAR", T("free") - .1, T("No", 3) - .1, col="#ffffff")
    tag("BY LUNCH...", T("By"), T("puppy") - .1, col="#ffffff")


def title(c, t):
    q = F.back(min(1, t / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "SAY NO TO", 0, -60, 110, "#ffffff", 14); outline_text(c, "EVERYTHING", 0, 70, 120, "#ffd23f", 18); c.restore()


FILM = F.Film(SETS, actors, CAM, WORDS, END, labels, title)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet": FILM.sheet(a[2:], os.environ.get("OUT", "/tmp/sayno2.png")); print("ok")
    elif a[1] == "sfx":
        from bro import write_wav
        pops = [T(w, n) for w, n in (("Mom", 1), ("No", 1), ("teacher", 1), ("No", 2), ("holds", 1), ("no", 2), ("asks", 3), ("No", 3), ("crush", 1), ("No", 4), ("Do", 1))]
        write_wav(a[2], F.sfx(WORDS, END, CAM, pops=pops, dings=[T("puppy") + .3, T("pizza") + .3, T("million") + .35], thuds=[T("wait")]))
    elif a[1] == "render": FILM.render("sayno2", "/home/claude/sayno2_v.mp4")
