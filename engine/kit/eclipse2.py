"""The Sun Disappears for 6 Minutes, REBUILT in the locked style (rule 74): one Luxor street + temple square + a lab, one camera
tilting between the people and the sky as the eclipse eats the sun, no hard cuts (a sun-glare wipe after the hook, loop at the end).
Same voice/words as eclipse.py.  python3 eclipse2.py sheet t.. | sfx out.wav | render"""
import sys, math, json, os, random
sys.path.insert(0, "/home/claude/kit")
import flyworld as F
from flyworld import SX, ease, cl, pop, act, POSE, HERO
import eclipse as EC
from bro import H_, bubble
from fx import outline_text
from wardrobe import random_casual
import cairocffi as cairo

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/eclipse/words.json"))]
END = round(WORDS[-1][2] + .8, 2)
def T(word, n=1):
    k = 0
    for w, a, b in WORDS:
        if "".join(ch for ch in w if ch.isalnum()) == word:
            k += 1
            if k == n: return a
    raise KeyError(word)

FY, SC = 1830, .86; FACE_Y = FY - 760 * SC
SUN = (720, 560, 115)
A_ = F.Q.styles.Art
UPP = POSE.get("POINT_UP", POSE["POINT_R"]); IDLE = POSE["IDLE"]; HOLD = dict(L=(35, -83, True), R=(35, -83, True)); HUG = POSE.get("HUG_L", IDLE)
CROWD = [random_casual(k, 300 + i, F.Q.HERO) for i, k in enumerate(("man", "mom", "man", "mom", "man"))]
SCI2 = dict(random_casual("mom", 77, F.Q.HERO), top=H_("#ffffff"), top2=H_("#e3e7ee"))

tBlack = T("black") - .9
def dark(t):
    if t < T("Its"): return 1.0
    if t < T("something"): return 0.0
    if t < T("The"): return .1 + .1 * cl((t - T("something")) / 2.5)
    if t < T("The", 2): return .2 + .2 * cl((t - T("The")) / 1.2)
    if t < T("Then"): return .45 + .17 * cl((t - T("The", 2)) / 5)
    return .62 + .1 * cl((t - T("Then")) / 1.5) + .28 * ease((t - tBlack) / .8)
def cover(t):
    if t < T("Its"): return 2.0
    if t < T("something"): return 0.0
    if t < T("The"): return .25 + .15 * cl((t - T("something")) / 2.8)
    if t < T("The", 2): return .4 + .5 * ease((t - T("The")) / 1.2)
    return .9 + .08 * cl((t - T("The", 2)) / 6) + (2 if t > tBlack + .55 else 0)
def lights(t): return 1.0 if (t < T("Its") or t > T("flick")) else 0.0


def sky(c, t):
    top, bot = EC.skycols(dark(t)); g = cairo.LinearGradient(0, 0, 0, 1500); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.set_source(g); c.rectangle(0, 0, 1080, 1500); c.fill()


def building(c, x0, x1, top, col, win_col, t, sign=None, awn=None):
    A = A_(c, 7, (.17, .14, .19)); A.poly([(x0, 1520), (x1, 1520), (x1, top), (x0, top)], H_(col))
    A.poly([(x0 - 12, top), (x1 + 12, top), (x1 + 12, top + 26), (x0 - 12, top + 26)], H_("#c9a06a"))
    lit = lights(t)
    for wy in range(int(top) + 70, 1250, 150):
        for wx in range(int(x0) + 40, int(x1) - 70, 110):
            on = lit and ((wx // 110 + wy // 150) % 3 != 0)
            A.poly([(wx, wy), (wx + 60, wy), (wx + 60, wy + 90), (wx, wy + 90)], H_("#ffd66b") if on else H_(win_col))
            A.poly([(wx - 6, wy + 90), (wx + 66, wy + 90), (wx + 66, wy + 100), (wx - 6, wy + 100)], H_("#b98a52"))
    if awn:
        for k in range(6): A.poly([(x0 + k * (x1 - x0) / 6, 1290), (x0 + (k + 1) * (x1 - x0) / 6, 1290), (x0 + (k + 1) * (x1 - x0) / 6 + 12, 1360), (x0 + k * (x1 - x0) / 6 + 12, 1360)], H_(awn if k % 2 else "#f4ead8"))
    if sign:
        A.poly([(x0 + 30, 1200), (x1 - 30, 1200), (x1 - 30, 1270), (x0 + 30, 1270)], H_("#2d4a7a")); outline_text(c, sign, (x0 + x1) / 2, 1252, 44, "#ffffff", 0)


def lamp(c, x, t):
    A = A_(c, 7, (.17, .14, .19)); A.limb([(x, 1640), (x, 980), (x + 70, 940), (x + 130, 955)], 18, H_("#2d2f45"))
    on = lights(t); A.poly([(x + 100, 960), (x + 170, 960), (x + 155, 995), (x + 115, 995)], H_("#ffd66b") if on else H_("#6b6e85"))


def lamp_glow(c, x, t):
    if lights(t) <= 0: return
    g = cairo.RadialGradient(x + 135, 990, 10, x + 135, 990, 330); g.add_color_stop_rgba(0, 1, .88, .5, .8); g.add_color_stop_rgba(1, 1, .88, .5, 0)
    c.set_source(g); c.arc(x + 135, 990, 330, 0, 6.3); c.fill()
    c.move_to(x + 110, 995); c.line_to(x + 160, 995); c.line_to(x + 300, 1700); c.line_to(x - 30, 1700); c.close_path(); c.set_source_rgba(1, .9, .55, .2); c.fill()


def pavement(c, col="#d9b98a"):
    c.set_source_rgb(*H_(col)); c.rectangle(0, 1520, 1080, 400); c.fill()
    for y in range(1560, 1920, 70):
        for x in range((y // 70 % 2) * 70, 1080, 140): c.rectangle(x, y, 130, 60); c.set_source_rgba(0, 0, 0, .05); c.fill()


def thermo(c, x, y, lvl):
    A = A_(c, 6, (.17, .14, .19)); A.poly([(x - 24, y - 170), (x + 24, y - 170), (x + 24, y + 60), (x - 24, y + 60)], H_("#ffffff")); A.ell(x, y + 90, 42, 42, H_("#e23b3b"))
    c.rectangle(x - 10, y + 60 - 220 * lvl, 20, 220 * lvl + 20); c.set_source_rgb(*H_("#e23b3b")); c.fill()


def street(c, t):                                           # set 0: a Luxor street, the sun over the rooftops
    sky(c, t)
    building(c, -40, 330, 760, "#e6c28a", "#8a6a4a", t, awn="#2bb5a5"); building(c, 330, 640, 880, "#dcb27a", "#7a5a3a", t, sign="CAFE", awn="#e2734a")
    building(c, 640, 1120, 820, "#ecca95", "#8a6a4a", t, sign="PHARMACY")
    thermo(c, 880, 1110, .8 - .45 * ease((t - T("It") - .1) / .8) if t > T("Its") else .8)
    pavement(c); lamp(c, 120, t)
    EC.palm(c, 1010, 1540, .9, .0)


def temple(c, t):                                           # set 1: the temple square, palms, tourists
    sky(c, t); A = A_(c, 8, (.17, .14, .19))
    A.poly([(0, 1520), (1080, 1520), (1080, 1180), (0, 1180)], H_("#d8b27c"))
    for x in (110, 330, 550, 770, 990):
        A.poly([(x - 70, 1520), (x + 70, 1520), (x + 62, 700), (x - 62, 700)], H_("#e4c08a"))
        A.shape(lambda q, x=x: (q.move_to(x - 62, 700), q.curve_to(x - 130, 620, x - 90, 560, x, 580), q.curve_to(x + 90, 560, x + 130, 620, x + 62, 700), q.close_path()), H_("#d4ac74"))
        for k in range(4): c.move_to(x - 50, 820 + k * 160); c.line_to(x + 50, 820 + k * 160); c.set_source_rgba(.5, .35, .2, .35); c.set_line_width(5); c.stroke()
    A.poly([(0, 560), (1080, 560), (1080, 610), (0, 610)], H_("#c9a06a"))
    pavement(c, "#e0c090"); EC.palm(c, 790, 1560, 1.35, .0); lamp(c, 60, t)


def lab(c, t):                                              # set 2: two scientists, the map of the path
    F.Q.P.wall(c, -50, -50, 1130, 1520, "paint", "#dfe8f2"); F.Q.P.floor(c, -50, 1520, 1130, 1970, "tiles", "#c9d3de")
    A = A_(c, 9, (.17, .14, .19)); A.poly([(120, 520), (960, 520), (960, 1060), (120, 1060)], H_("#1d1b33"))
    c.save(); c.rectangle(140, 540, 800, 500); c.clip(); c.set_source_rgb(.1, .2, .4); c.paint()
    c.move_to(120, 900); c.curve_to(400, 700, 650, 760, 980, 640); c.set_source_rgba(1, .85, .3, .9); c.set_line_width(40); c.stroke()
    outline_text(c, "LONGEST ON LAND", 540, 620, 50, "#ffffff", 6)
    if t > T("twenty", 1) - .2: outline_text(c, "NEXT: 2114", 540, 1000, 86 * F.back(cl((t - T("twenty") + .2) / .3)) + 1, "#ffd23f", 8)
    c.restore(); F.Q.P.desk(c, 300, 1830, 1.1, "#f4ead8", False, True)


SETS = [street, temple, lab]


def night_over(c, t, a_mul=1.0):
    d = dark(t)
    if d > .02: c.set_source_rgba(.05, .06, .2, .55 * d * a_mul); c.rectangle(-40, 560, 1160, 1400); c.fill()


def actors(c, t, i):
    d = dark(t); up = d > .3 or t < T("Its") or (T("look") < t < T("The", 2))
    if i == 0:
        for k, (x, fy, sc) in enumerate(((230, 1690, .62), (820, 1700, .6), (960, 1720, .64))):
            act(c, ("man", "mom", "man")[k], CROWD[k], x, fy, sc, t, "shocked" if up else "happy", UPP if up and k != 1 else IDLE, 10 + k, face="left" if k else "right")
        gl = T("glasses") - .2; cold = T("It") < t < T("The", 3)
        pose = HOLD if gl - .5 < t < gl + .4 else (HUG if cold else (UPP if up else IDLE))
        act(c, "man", HERO, 520, FY, SC, t, "scared" if cold else ("shocked" if up else "happy"), pose, 1)
        if t > gl: EC.glasses(c, 520, FACE_Y - 18 - 180 * (1 - ease((t - gl) / .35)), .62)
        night_over(c, t); lamp_glow(c, 120, t)
        c.save(); c.rectangle(0, 0, 1080, 1500); c.clip()
        EC.stars(c, t, cl((d - .85) / .15), 70, 3, ymax=900)
        cv = cover(t); x, y, r = SUN
        if cv >= 2: EC.corona(c, x, y, r, t, 1.0 if t < T("Its") else cl((t - tBlack - .55) / .35))
        else: EC.sun(c, x, y, r, cv, d)
        c.restore()
    elif i == 1:
        for k, (x, fy, sc) in enumerate(((250, 1720, .66), (470, 1700, .6), (930, 1730, .68))):
            act(c, ("mom", "man", "mom")[k], CROWD[k + 2], x, fy, sc, t, "shocked" if up else "happy", UPP if up else IDLE, 20 + k, face="left" if k == 2 else "right")
        tb = T("birds")
        for k in range(5):
            p = cl((t - tb + .3) / 1.8 - k * .07); sx, sy = -100 - 80 * k, 520 + 60 * k
            EC.bird(c, sx + (780 - sx) * p, sy + (930 - sy) * p - 120 * math.sin(p * 3.1), 1.0, math.sin(t * 14 + k) if p < 1 else 0)
        night_over(c, t); lamp_glow(c, 60, t)
        c.save(); c.rectangle(0, 0, 1080, 600); c.clip(); EC.stars(c, t, cl((d - .85) / .15), 60, 5, ymax=600); c.restore()
    elif i == 2:
        act(c, "man", EC.SCI, 820, FY, SC, t, "smug", POSE["POINT_L"] if "POINT_L" in POSE else IDLE, 4, face="left")
        act(c, "mom", SCI2, 560, FY + 20, SC, t, "happy", IDLE, 5, face="left")


fx, fy = 520, FACE_Y + 40
sx, sy, _ = SUN
CAMK = [(0, SX(0, 560), 1000, 1.03), (1.6, SX(0, 560), 1000, 1.07), (2.5, SX(0, 700), sy + 60, 1.5), (4.35, SX(0, sx), sy + 20, 1.75),
        (T("Its"), SX(0, 560), 1150, 1.0), (T("and") - .05, SX(0, 540), 1150, 1.04),
        (T("and") + .35, SX(1, 540), 1150, 1.0), (T("at") - .05, SX(1, 560), 1150, 1.06), (T("at") + .4, SX(1, 560), 900, 1.15), (T("You") - .1, SX(1, 560), 880, 1.18),
        (T("You") + .3, SX(0, fx), fy, 2.2), (T("and", 2) - .1, SX(0, fx), fy, 2.3),
        (T("and", 2) + .4, SX(0, sx), sy + 20, 1.9), (T("The") - .05, SX(0, sx), sy + 10, 2.0), (T("The") + .4, SX(0, sx), sy, 2.6), (T("The", 2) - .05, SX(0, sx), sy, 2.7),
        (T("The", 2) + .45, SX(0, 560), 1100, 1.0), (T("It") - .05, SX(0, 560), 1100, 1.04), (T("It") + .3, SX(0, 700), 1150, 1.55), (T("The", 3) - .05, SX(0, 700), 1150, 1.6),
        (T("The", 3) + .4, SX(1, 760), 820, 1.35), (T("Then") - .05, SX(1, 760), 820, 1.42), (T("Then") + .4, SX(1, 560), 1100, 1.0), (T("Stars") - .05, SX(1, 560), 1100, 1.05),
        (T("Stars") + .45, SX(1, 560), 560, 1.35), (T("Street") - .05, SX(1, 560), 540, 1.42),
        (T("Street") + .3, SX(0, 260), 1120, 1.35), (T("And") - .05, SX(0, 260), 1120, 1.4), (T("And") + .5, SX(0, sx), sy + 30, 1.9), (T("Scientists") - .05, SX(0, sx), sy, 2.3),
        (T("Scientists") + .45, SX(2, 560), 1100, 1.05), (T("twenty") - .3, SX(2, 540), 860, 1.45), (T("So") - .05, SX(2, 540), 860, 1.55),
        (T("So") + .55, SX(0, 560), 1000, 1.03), (END, SX(0, 560), 1000, 1.05)]
CAM = F.Cam(CAMK)


def labels(c, t):
    def tag(txt, t0, t1, y=330, size=64, col="#ffd23f"):
        if t0 < t < t1: F.Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("6 MIN 23 SEC", 2.3, T("Its") - .2); tag("2 AUGUST 2027", T("Its") + .1, T("and") + .2, col="#ffffff"); tag("LUXOR, EGYPT", T("and") + .4, T("You") - .1)
    tag("ECLIPSE GLASSES ON", T("eclipse") - .1, T("and", 2) - .1, col="#ffffff"); tag("A BITE?!", T("something") + .2, T("The") - .1)
    tag("COLDER", T("It") + .1, T("The", 3) - .1, col="#ffffff"); tag("STARS AT LUNCH", T("Stars") + .2, T("Street") - .1, col="#ffffff")
    tag("NOT UNTIL 2114", T("until") - .1, T("So") - .1)
    if t > T("So"):
        q = F.back(cl((t - T("So")) / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
        outline_text(c, "WHERE WOULD", 0, -60, 100, "#ffffff", 14); outline_text(c, "YOU WATCH IT?", 0, 70, 110, "#ffd23f", 18); c.restore()
    g = cl(1 - abs(t - (T("Its") - .05)) / .3)                               # sun-glare wipe from the hook into the day
    if g > 0: c.set_source_rgba(1, .98, .9, g); c.rectangle(0, 0, 1080, 1920); c.fill()


def title(c, t):
    q = F.back(min(1, t / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "THE SUN", 0, -60, 110, "#ffffff", 14); outline_text(c, "DISAPPEARS", 0, 70, 120, "#ffd23f", 18); outline_text(c, "FOR 6 MINUTES", 0, 185, 76, "#ffffff", 12); c.restore()


FILM = F.Film(SETS, actors, CAM, WORDS, END, labels, title)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet": FILM.sheet(a[2:], os.environ.get("OUT", "/tmp/eclipse2.png")); print("ok")
    elif a[1] == "sfx":
        from bro import write_wav
        write_wav(a[2], F.sfx(WORDS, END, CAM, pops=[T("glasses"), T("flick")], dings=[T("something") + .2, T("where") + .3, T("twenty") - .2], thuds=[tBlack + .5]))
    elif a[1] == "render": FILM.render("eclipse2", "/home/claude/eclipse2_v.mp4")
