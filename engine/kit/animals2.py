"""For 24 Hours You Can Understand Animals, REBUILT on flyworld (rule 74/84). Sets side by side, one camera:
park (hook), bedroom morning (dog), kitchen (goldfish), street (pigeons), classroom (hamster), bedroom at night (cat).
python3 animals2.py sheet t.. | test | sfx out.wav | render"""
import sys, math, json, os, random
sys.path.insert(0, "/home/claude/kit")
import flyworld as F
from flyworld import SX, ease, cl, pop, act, POSE, HERO
import animals24 as A24
import animals as AN
import freeze as FZ
from bro import H_, bubble
from fx import outline_text
from locations import loc
import cairocffi as cairo

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/animals24/words.json"))]
END = round(WORDS[-1][2] + .8, 2)
def T(word, n=1):
    k = 0
    for w, a, b in WORDS:
        if "".join(ch for ch in w if ch.isalnum()) == word:
            k += 1
            if k == n: return a
    raise KeyError(word)

FY, SC = 1830, .86; FACE_Y = FY - 760 * SC
A_ = F.Q.styles.Art; OL = (.17, .14, .19)
IDLE, CHEEKS, HIPS, SHRUG, NERV = POSE["IDLE"], POSE["CHEEKS"], POSE["HIPS"], POSE["SHRUG"], POSE["NERVOUS"]
CATST = dict(coat="#f0a04b", size=1.5)


def cat_at(c, x, gy, s, exp="idle"):
    c.save(); c.translate(x, gy); c.scale(s, s); c.translate(-x, -gy); AN.cat(c, CATST, (x, gy), exp); c.restore()


def bub(c, t, t0, x, y, txt, size=54, tail=(0, 1), t1=99, col="#ffffff"):
    if t0 < t < t1: bubble(c, x, y, txt, (t - t0), size, tail, col)


def clock(c, x, y, s, txt, col="#ff4d4d"):
    A = A_(c, 7, OL); A.poly([(x - 120 * s, y - 60 * s), (x + 120 * s, y - 60 * s), (x + 120 * s, y + 60 * s), (x - 120 * s, y + 60 * s)], H_("#22243a"))
    c.select_font_face("DejaVu Sans Mono", 0, 1); c.set_font_size(80 * s); e = c.text_extents(txt)
    c.move_to(x - e[2] / 2 - e[0], y + 28 * s); c.set_source_rgb(*H_(col)); c.show_text(txt)


# ---------------------------------------------------------------- sets
def s_park(c, t): loc(c, "park", t)


def s_bed_am(c, t):
    loc(c, "bedroom", t); clock(c, 800, 1205, .65, "7:00")


def s_kitchen(c, t):
    loc(c, "kitchen", t)
    A = A_(c, 7, OL); A.ell(250, 1070, 90, 26, H_("#ffffff")); A.ell(250, 1062, 70, 16, H_("#f3d09a"))          # your cereal
    A24.bowl(c, 700, 940, .72, t * 2)


def s_street(c, t):
    loc(c, "street", t)
    for x, y in ((120, 1880), (990, 1860)): A_(c, 5, OL).ell(x, y, 16, 10, H_("#e5c38a"))            # crumbs on the road


def s_class(c, t):
    loc(c, "classroom", t)
    A = A_(c, 8, OL)
    A.poly([(640, 1250), (1040, 1250), (1040, 1290), (640, 1290)], H_("#b98a5a")); A.limb([(680, 1290), (680, 1520)], 18, H_("#8a5a33")); A.limb([(1000, 1290), (1000, 1520)], 18, H_("#8a5a33"))
    for x in range(680, 1010, 36): A.limb([(x, 1000), (x, 1250)], 5, H_("#9aa3b5"))                   # the hamster cage
    A.limb([(680, 1000), (1000, 1000)], 8, H_("#9aa3b5")); A.limb([(680, 1250), (1000, 1250)], 8, H_("#9aa3b5"))
    A.ell(760, 1190, 60, 60, H_("#ffd23f")); A.ell(760, 1190, 44, 44, H_("#f4f4f4"))                 # wheel
    A24.hamster(c, 900, 1170, .55, t * 2)


def s_bed_pm(c, t):
    loc(c, "bedroom", t)
    A_(c, 6, OL).ell(880, 560, 60, 60, H_("#fff6c8"))                                                  # moon in the window
    clock(c, 800, 1205, .65, "11:59")


def test_desk(c, t):
    A = A_(c, 8, OL)
    A.poly([(120, 1560), (560, 1560), (600, 1620), (80, 1620)], H_("#c9a070")); A.limb([(120, 1620), (120, 1830)], 18, H_("#8a5a33")); A.limb([(560, 1620), (560, 1830)], 18, H_("#8a5a33"))
    A.poly([(170, 1380), (500, 1380), (520, 1575), (150, 1575)], H_("#fffdf2"))
    outline_text(c, "TEST", 335, 1425, 34, "#1d1b33", 0)
    for k in range(3):
        y = 1465 + k * 36; c.move_to(190, y); c.line_to(440, y); c.set_source_rgba(.2, .2, .3, .4); c.set_line_width(4); c.stroke()
    if t > T("wrong") - .15:
        k = cl((t - T("wrong") + .15) / .25)
        for j in range(3):
            y = 1465 + j * 36; c.set_source_rgba(.9, .15, .15, k); c.set_line_width(7)
            c.move_to(455, y - 14); c.line_to(485, y + 10); c.move_to(485, y - 14); c.line_to(455, y + 10); c.stroke()
        outline_text(c, "0/3", 450, 1430, 42, "#e02424", 0)



SETS = [s_park, s_bed_am, s_kitchen, s_street, s_class, s_bed_pm]


def night(c, k=1.0):
    c.set_source_rgba(.03, .05, .22, .55 * k); c.rectangle(-60, -60, 1200, 2040); c.fill()
    g = cairo.RadialGradient(800, 1205, 20, 800, 1205, 300); g.add_color_stop_rgba(0, 1, .35, .3, .25); g.add_color_stop_rgba(1, 1, .35, .3, 0); c.set_source(g); c.paint()


def actors(c, t, i):
    if i == 0:
        act(c, "man", HERO, 460, FY, SC, t, "shocked", CHEEKS, 3)
        FZ.dog_at(c, 180, FY - 180 * .55 + 80, .55)
        cat_at(c, 690, FY, .75)
        A24.pigeon(c, 995, 1700, .6, t * 2, -1)
        bub(c, t, .05, 220, 1250, "HEY!", 56, (0, 1), 1.2); bub(c, t, .3, 930, 1470, "COO?!", 48, (0, 1), 1.2); bub(c, t, .55, 700, 1130, "FOOD?", 50, (0, 1), 1.2)
        bub(c, t, T("understand"), 380, 900, "SQUIRREL!", 38, (1, 1)); bub(c, t, T("animals") - .1, 650, 820, "PET ME!", 38, (-1, 1))
    elif i == 1:
        woke = t > T("wakes") + .2
        act(c, "man", HERO, 560, FY, SC, t, ("shocked" if t > T("says") else "tired") if woke else "sleep", POSE["CHEER"] if T("up") < t < T("says") else (CHEEKS if t > T("Finally") + .3 else IDLE), 3, face="left" if woke else None)
        hop = abs(math.sin(t * 7)) * 60 if t < T("says") else 0
        FZ.dog_at(c, 250, 1290 - 180 * .6 + 80 - hop, .6)
        bub(c, t, T("Finally") - .05, 300, 900, "FINALLY.", 60, (0, 1), T("Ive") - .05)
        bub(c, t, T("Ive") - .05, 330, 880, "8 HOURS I WAITED!", 48, (0, 1), T("hours") + .3)
    elif i == 2:
        act(c, "man", HERO, 250, FY, SC, t, "unsure" if t < T("complaining") else "shocked", POSE["POINT_R"] if t > T("goldfish") else IDLE, 3, face="right")
        bub(c, t, T("complaining") - .1, 760, 690, "I STARE AT", 44, (0, 1), T("view") + .3)
        bub(c, t, T("view") + .3, 720, 700, "A FRIDGE. ALL DAY.", 44, (0, 1))
    elif i == 3:
        away = t > T("your", 2) - .2
        act(c, "man", HERO, 250, FY, SC, t, "smug" if away else "unsure", POSE["FIST_PUMP"] if away else POSE["POINT_R"], 3, face="right")
        sx, sy = (395, 1060) if away else (390, 1390)
        A24.sandwich(c, sx, sy, .45)
        for k, (x, f) in enumerate(((640, 1), (900, -1))):
            A24.pigeon(c, x, 1700 - (abs(math.sin(t * 9 + k)) * 25 if t > T("arguing") else 0), .85, t * 2 + k, f)
        bub(c, t, T("arguing") - .05, 600, 1420, "MINE!", 56, (0, 1), T("who") - .05); bub(c, t, T("who") - .05, 800, 1340, "I SAW IT FIRST!", 40, (1, 1), T("your", 2) + .25)
    elif i == 4:
        wr = t > T("wrong") - .15
        act(c, "man", HERO, 330, FY + 60, SC, t, "shocked" if wr else ("happy" if t > T("answers") else "unsure"), SHRUG if wr else POSE["POINT_R"], 3, face="right")
        test_desk(c, t)
        bub(c, t, T("whispers") - .05, 880, 900, "psst... A, C, B", 42, (0, 1), T("but") - .05)
        bub(c, t, T("but"), 880, 900, "...or was it D?", 42, (0, 1))
    elif i == 5:
        t0 = T("jumps"); u = cl((t - t0 + .1) / .55)
        if t > T("cat") - .4:
            x = 900 + (280 - 900) * u; gy = FY + (1300 - FY) * u - math.sin(u * math.pi) * 420
            cat_at(c, x, gy, .7)
        scared = t > T("stares")
        act(c, "man", HERO, 560, FY, SC, t, "scared" if scared else "tired", NERV if scared else IDLE, 3, face="left")
        bub(c, t, T("We") - .05, 330, 860, "WE NEED TO TALK...", 46, (0, 1), T("what") - .05)
        bub(c, t, T("what") - .05, 360, 840, "ABOUT MIDNIGHT.", 50, (0, 1), T("midnight") + .35)
        night(c)


CAMK = [(0, SX(0, 540), 1000, 1.0), (.9, SX(0, 540), 1020, 1.05), (1.35, SX(0, 500), FACE_Y + 20, 1.75), (T("Your") - .05, SX(0, 500), FACE_Y + 20, 1.8),
        (T("Your") + .35, SX(1, 470), 1250, 1.1), (T("says") - .05, SX(1, 470), 1250, 1.14), (T("Finally") + .2, SX(1, 290), 1050, 1.8), (T("Ive") - .05, SX(1, 290), 1050, 1.85),
        (T("Ive") + .3, SX(1, 470), 1180, 1.12), (T("At") - .05, SX(1, 520), FACE_Y + 60, 1.7),
        (T("At") + .35, SX(2, 480), 1200, 1.1), (T("goldfish") - .05, SX(2, 500), 1200, 1.14), (T("complaining") + .2, SX(2, 700), 870, 2.1), (T("Outside") - .05, SX(2, 700), 880, 2.15),
        (T("Outside") + .35, SX(3, 560), 1400, 1.1), (T("arguing") - .05, SX(3, 600), 1420, 1.16), (T("arguing") + .35, SX(3, 770), 1500, 1.7), (T("your", 2) - .2, SX(3, 770), 1500, 1.75),
        (T("your", 2) + .3, SX(3, 380), 1300, 1.5), (T("At", 2) - .05, SX(3, 380), 1300, 1.52),
        (T("At", 2) + .35, SX(4, 560), 1250, 1.05), (T("whispers") - .1, SX(4, 600), 1200, 1.12), (T("whispers") + .3, SX(4, 860), 1060, 2.0), (T("but") - .05, SX(4, 860), 1060, 2.05),
        (T("but") + .3, SX(4, 335), 1480, 2.2), (T("Then") - .05, SX(4, 335), 1480, 2.25),
        (T("Then") + .4, SX(5, 560), 1250, 1.05), (T("jumps") - .05, SX(5, 560), 1250, 1.08), (T("stares") - .05, SX(5, 380), 1150, 1.4), (T("stares") + .35, SX(5, 320), 1000, 2.4),
        (T("We") - .05, SX(5, 320), 1000, 2.45), (T("We") + .3, SX(5, 480), 1080, 1.4), (T("midnight") + .1, SX(5, 480), 1080, 1.45), (T("midnight") + .45, SX(5, 560), FACE_Y + 60, 1.9),
        (T("Which") + .05, SX(5, 560), FACE_Y + 60, 1.95), (T("Which") + .45, SX(5, 540), 1100, 1.0), (END, SX(5, 540), 1100, 1.04)]
CAM = F.Cam(CAMK)


def labels(c, t):
    def tag(txt, t0, t1, y=330, size=64, col="#ffd23f"):
        if t0 < t < t1: F.Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("ALL WRONG", T("wrong") - .1, T("Then") - .1, y=1650, col="#ff6b6b"); tag("MIDNIGHT?!", T("midnight"), T("Which") - .1, col="#ff6b6b")
    if t > T("Which"):
        q = F.back(cl((t - T("Which")) / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
        outline_text(c, "WHICH ANIMAL", 0, -60, 100, "#ffffff", 14); outline_text(c, "WOULD YOU ASK?", 0, 70, 110, "#ffd23f", 18); c.restore()


def title(c, t):
    q = F.back(min(1, t / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "YOU CAN HEAR", 0, -60, 105, "#ffffff", 14); outline_text(c, "ANIMALS TALK", 0, 70, 120, "#ffd23f", 18); c.restore()


FILM = F.Film(SETS, actors, CAM, WORDS, END, labels, title)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet": FILM.sheet(a[2:], os.environ.get("OUT", "/tmp/animals2.png")); print("ok")
    elif a[1] == "test":
        for i in range(0, int(END * 30), 3): FILM.frame(i)
        print("all frames ok")
    elif a[1] == "sfx":
        from bro import write_wav
        write_wav(a[2], F.sfx(WORDS, END, CAM, pops=[.05, .3, .55, T("Finally"), T("Ive"), T("complaining"), T("arguing"), T("who"), T("whispers"), T("We"), T("what")],
                              dings=[T("Which")], thuds=[T("wrong"), T("jumps") + .45]))
    elif a[1] == "render": FILM.render("animals2", "/home/claude/animals2_v.mp4")
