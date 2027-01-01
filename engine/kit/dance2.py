"""In 1518 A Whole City Couldn't Stop Dancing, REBUILT on flyworld (rule 74/84): a detailed Strasbourg street + market square +
town hall, one camera flying between them, the crowd growing shot by shot. Same voice/words as dance.py.
python3 dance2.py sheet t.. | sfx out.wav | render"""
import sys, math, json, os, random
sys.path.insert(0, "/home/claude/kit")
import flyworld as F
from flyworld import SX, ease, cl, pop, act, POSE, HERO
import says as S2
import eclipse as EC
from bro import bubble, H_
from fx import outline_text
from wardrobe import random_casual
import cairocffi as cairo

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/dance/words.json"))]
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
WOMAN = random_casual("mom", 12, S2.ME)
CROWD = [random_casual(("man", "mom")[i % 2], 500 + i, S2.ME) for i in range(14)]
LEAD = dict(random_casual("man", 88, S2.ME), top=H_("#7a2a3a"), top2=H_("#5a1e2a"))
IDLE, UP, NERV, SHRUG = POSE["IDLE"], POSE["HANDS_UP"], POSE["NERVOUS"], POSE["SHRUG"]; PT = POSE["POINT_R"]
DP = (UP, dict(L=(118, 160, False), R=(30, 60, False)), dict(L=(30, 60, False), R=(118, 160, False)))
def dpose(t, i): return DP[int(t * 4 + i) % 3]
def dancer(c, st, x, fy, sc, t, i, exp="tired", kind=None):
    act(c, kind or ("mom" if st in (WOMAN,) or i % 2 else "man"), st, x, fy, sc, t, exp, dpose(t, i), i, bounce=16)


def house(c, x, w, h, wall, roof, t, night=0.0):
    A = A_(c, 7, OL); top = 1600 - h
    A.poly([(x, 1600), (x + w, 1600), (x + w, top), (x, top)], H_(wall))
    A.poly([(x - 24, top), (x + w + 24, top), (x + w / 2, top - 240)], H_(roof))
    for bx in (x + 30, x + w - 30, x + w / 2): A.limb([(bx, 1600), (bx, top)], 12, H_("#5e3f24"))
    A.limb([(x, top + h * .45), (x + w, top + h * .45)], 12, H_("#5e3f24")); A.limb([(x + 30, top), (x + w / 2, top + h * .45)], 10, H_("#5e3f24"))
    for wy in (top + 70, top + h * .55):
        for wx in (x + 55, x + w - 125):
            A.poly([(wx, wy), (wx + 70, wy), (wx + 70, wy + 90), (wx, wy + 90)], H_("#ffd66b") if night > .5 else H_("#7a8fa8"))
            A.limb([(wx + 35, wy), (wx + 35, wy + 90)], 5, H_("#5e3f24"))
    A.poly([(x + w / 2 - 50, 1600), (x + w / 2 + 50, 1600), (x + w / 2 + 50, 1460), (x + w / 2 - 50, 1460)], H_("#6b4a2b"))


def cobbles(c, night=0.0):
    c.set_source_rgb(*F.Q.mix("#b8a58a", "#4a4458", night)); c.rectangle(0, 1600, 1080, 400); c.fill()
    for y in range(1630, 1960, 60):
        for x in range((y // 60 % 2) * 55, 1080, 110):
            c.save(); c.translate(x + 50, y + 22); c.scale(1, .45); c.arc(0, 0, 46, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0, .07); c.fill()


def stall(c, x, col):
    A = A_(c, 7, OL); A.poly([(x - 150, 1620), (x + 150, 1620), (x + 150, 1500), (x - 150, 1500)], H_("#a8743f"))
    for k in range(5): A.poly([(x - 170 + 68 * k, 1300), (x - 102 + 68 * k, 1300), (x - 102 + 68 * k, 1370), (x - 170 + 68 * k, 1370)], H_(col if k % 2 else "#f4ead8"))
    for k, fc in enumerate(("#e23b3b", "#ffb020", "#7cbf4a", "#e23b3b", "#ffb020")): A.ell(x - 110 + 55 * k, 1485, 24, 20, H_(fc))
    A.limb([(x - 150, 1620), (x - 150, 1300)], 10, H_("#6b4a2b")); A.limb([(x + 150, 1620), (x + 150, 1300)], 10, H_("#6b4a2b"))


def town(c, t, night=0.0, stalls=True, church=False):
    top, bot = ("#9fd8ff", "#fff0d6") if night < .5 else ("#1d2150", "#3a3566")
    F.loc  # noqa
    g = cairo.LinearGradient(0, 0, 0, 1600); g.add_color_stop_rgb(0, *H_(top)); g.add_color_stop_rgb(1, *H_(bot)); c.set_source(g); c.rectangle(0, 0, 1080, 1600); c.fill()
    if night > .5: EC.stars(c, t, 1.0, 60, 7, ymax=700); c.set_source_rgb(1, .97, .85); c.arc(850, 260, 60, 0, 6.3); c.fill()
    if church:
        A = A_(c, 8, OL); A.poly([(460, 1600), (640, 1600), (640, 560), (460, 560)], H_("#c9b48f")); A.poly([(440, 560), (660, 560), (550, 260)], H_("#5a5f72"))
        A.ell(550, 700, 60, 60, H_("#f4ead8")); A.limb([(550, 700), (550, 660)], 6, H_("#1d1b33")); A.limb([(550, 700), (580, 700)], 6, H_("#1d1b33"))
    for x, w, h, wall, roof in ((-60, 330, 760, "#f4e6c8", "#c0503a"), (250, 250, 880, "#efe0bd", "#9c3f2e"), (720, 300, 800, "#f4e6c8", "#c0503a"), (990, 260, 700, "#efe0bd", "#9c3f2e")):
        if church and 400 < x < 700: continue
        house(c, x, w, h, wall, roof, t, night)
    cobbles(c, night)
    if stalls: stall(c, 180, "#2bb5a5"); stall(c, 900, "#e2734a")


def hall(c, t):
    F.Q.P.wall(c, -50, -50, 1130, 1600, "paint", "#e8d3a8"); F.Q.P.floor(c, -50, 1600, 1130, 1970, "wood", "#8a5a2b")
    A = A_(c, 8, OL)
    for x in (200, 880): A.poly([(x - 90, 700), (x + 90, 700), (x + 90, 1300), (x - 90, 1300)], H_("#7a8fa8")); A.limb([(x, 700), (x, 1300)], 8, H_("#5e3f24"))
    A.poly([(330, 1400), (750, 1400), (750, 1480), (330, 1480)], H_("#a8743f")); A.poly([(440, 480), (640, 480), (640, 700), (440, 700)], H_("#c0503a"))
    outline_text(c, "TOWN COUNCIL", 540, 450, 50, "#1d1b33", 0)


def stage(c, t):
    A = A_(c, 8, OL); A.poly([(120, 1560), (960, 1560), (960, 1440), (120, 1440)], H_("#a8743f"))
    for x in (160, 540, 920): A.poly([(x - 15, 1560), (x + 15, 1560), (x + 15, 1700), (x - 15, 1700)], H_("#8a5a2b"))
    A.ell(250, 1360, 70, 80, H_("#e23b3b")); A.ell(250, 1360, 50, 20, H_("#f4e6c8"))
    c.save(); c.translate(830, 1300); c.rotate(-.4); A.poly([(-10, 0), (10, 0), (28, 160), (-28, 160)], H_("#ffd23f")); c.restore()
    for k in range(3): u = (t * 1.5 + k / 3) % 1; c.set_source_rgba(.1, .08, .15, 1 - u); c.select_font_face("Poppins", 0, 1); c.set_font_size(70); c.move_to(380 + 150 * k, 1250 - 200 * u); c.show_text("♪"); c.new_path()


def square(c, t): town(c, t, 0, stalls=False, church=True)
def square_stage(c, t): town(c, t, 0, stalls=False, church=True); stage(c, t)
def square_dusk(c, t): town(c, t, 0, stalls=False, church=True); c.set_source_rgba(.5, .2, .1, .25); c.rectangle(0, 0, 1080, 1920); c.fill()
def street_night(c, t): town(c, t, 1.0)
def square_night(c, t): town(c, t, 1.0, stalls=False, church=True)
SETS = [square, lambda c, t: town(c, t), street_night, square, hall, square_stage, square_dusk, square_night]


def crowd(c, t, n, seed, y0=1700, y1=1950, exp="tired", sc0=.55):
    rnd = random.Random(seed)
    pts = sorted(((rnd.uniform(60, 1020), rnd.uniform(y0, y1)) for _ in range(n)), key=lambda p: p[1])
    for k, (x, y) in enumerate(pts): dancer(c, CROWD[k % len(CROWD)], x, y, sc0 + .35 * (y - y0) / max(1, y1 - y0), t, k, exp)


def actors(c, t, i):
    if i == 0: crowd(c, t, 9, 3, exp="tired")
    elif i == 1:
        tw = T("and")
        if t > tw: dancer(c, WOMAN, 700, FY, SC, t, 0, "tired", "mom")
        else: act(c, "mom", WOMAN, 700, FY, SC, t, "happy", IDLE, 3, face="left")
        act(c, "man", HERO, 200 + (180 * ease((t - T("Youre")) / 1.0) if t < tw else 180), FY, SC, t, "shocked" if t > tw else "happy", IDLE, 1)
        if t > T("What"): act(c, "man", HERO, 380, FY, SC, t, "unsure", SHRUG, 1)
    elif i == 2:
        d = 1 + int(5 * cl((t - T("For")) / 1.2)) if t > T("For") else 1; F.Q.tag(c, 820, 600, f"DAY {d}", 1, 70, "#ffd23f")
        dancer(c, WOMAN, 520, FY, SC, t, 0, "tired", "mom")
    elif i == 3:
        tb, ta = T("By"), T("A")
        n = 2 + int(6 * cl((t - tb) / 2.0)) if t < ta else 8 + int(20 * cl((t - ta) / 1.5))
        crowd(c, t, n, 5, 1660 if t > ta else 1700, 1950, "tired", .42 if t > ta else .55)
    elif i == 4:
        act(c, "man", LEAD, 540, FY - 120, SC * 1.05, t, "smug", POSE.get("ONE_UP", PT), 4)
        for k, x in enumerate((200, 880)): act(c, "man", CROWD[k * 2], x, FY, SC * .9, t, "unsure", IDLE, 6 + k, face="left" if k else "right")
        md = T("more", 2)
        if t > md - .15: bubble(c, 560, FACE_Y - 330, "MORE DANCING!", cl((t - md + .15) / .25), 66, (0, 1))
    elif i == 5:
        for k, x in enumerate((330, 700)): act(c, "man", CROWD[k + 3], x, 1440, SC * .62, t, "happy", IDLE, 30 + k)
        crowd(c, t, 10, 8, 1700, 1950, "tired", .5)
    elif i == 6:
        crowd(c, t, 12, 11, 1680, 1950, "tired", .45)
        for k, x in enumerate((260, 560, 860)):
            fall = ease((t - T("collapsing") - .25 * k) / .5)
            c.save(); c.translate(x, FY); c.rotate(fall * (1.35 if k % 2 else -1.35)); c.translate(-x, -FY)
            act(c, "man" if k != 1 else "mom", CROWD[k + 6], x, FY, SC * .9, t, "tired", IDLE, 40 + k, shadow_w=False); c.restore()
    elif i == 7:
        for k in range(7):
            rr = random.Random(k); outline_text(c, "?", rr.uniform(120, 960), rr.uniform(700, 1400) - 30 * math.sin(t * 2 + k), rr.uniform(90, 160) * pop(t, T("nobody") + .1 * k), "#ffd23f", 10)
        act(c, "man", HERO, 540, FY, SC, t, "unsure", SHRUG, 1)


CAMK = [(0, SX(0, 560), 1200, 1.05), (1.3, SX(0, 560), 1200, 1.1), (2.0, SX(0, 560), 1350, 1.5), (T("Its") - .05, SX(0, 600), 1350, 1.55),
        (T("Its") + .35, SX(1, 560), 1000, 1.0), (T("Youre") - .05, SX(1, 560), 1050, 1.02), (T("Youre") + .3, SX(1, 420), 1250, 1.2), (T("and") - .05, SX(1, 460), 1250, 1.22),
        (T("and") + .3, SX(1, 680), 1300, 1.45), (T("No") - .05, SX(1, 690), 1300, 1.5), (T("No") + .25, SX(1, 700), FY - 650 * SC, 2.2), (T("She") - .05, SX(1, 700), FY - 650 * SC, 2.3),
        (T("She") + .4, SX(2, 560), 1250, 1.15), (T("For") - .05, SX(2, 560), 1250, 1.2), (T("For") + .3, SX(2, 600), 1100, 1.05), (T("By") - .05, SX(2, 600), 1100, 1.08),
        (T("By") + .4, SX(3, 560), 1350, 1.35), (T("A") - .05, SX(3, 560), 1300, 1.25), (T("A") + .4, SX(3, 560), 1150, 1.0), (T("So") - .05, SX(3, 540), 1150, 1.03),
        (T("So") + .4, SX(4, 560), 1250, 1.15), (T("more", 2) - .3, SX(4, 560), 1250, 1.2), (T("more", 2) + .1, SX(4, 560), FY - 900 * SC, 1.8), (T("They") - .05, SX(4, 560), FY - 900 * SC, 1.85),
        (T("They") + .4, SX(5, 560), 1200, 1.05), (T("It") - .05, SX(5, 560), 1250, 1.15), (T("It") + .3, SX(5, 560), 1500, 1.5), (T("Dancers") - .05, SX(5, 540), 1500, 1.55),
        (T("Dancers") + .4, SX(6, 560), 1300, 1.2), (T("And") - .05, SX(6, 560), 1350, 1.3),
        (T("And") + .45, SX(7, 560), 1150, 1.02), (T("What") - .05, SX(7, 560), 1150, 1.08), (T("What") + .55, SX(1, 540), 1200, 1.1), (END, SX(1, 540), 1200, 1.14)]
CAM = F.Cam(CAMK)


def labels(c, t):
    def tag(txt, t0, t1, y=330, size=64, col="#ffd23f"):
        if t0 < t < t1: F.Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("STRASBOURG, 1518", T("Its") + .1, T("Youre") - .1, col="#ffffff"); tag("NO MUSIC", T("No") + .05, T("She") - .1, col="#ffffff")
    tag("+30 PEOPLE", T("thirty") - .1, T("A") - .1); tag("UP TO 400", T("four") - .1, T("So") - .1, col="#ff6b6b")
    tag("A STAGE + A BAND", T("stage") - .1, T("It") - .1, col="#ffffff"); tag("NOBODY KNOWS WHY", T("nobody") - .1, T("What") - .1)
    if t > T("What"):
        q = F.back(cl((t - T("What")) / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
        outline_text(c, "WHAT DO YOU THINK", 0, -60, 90, "#ffffff", 14); outline_text(c, "CAUSED IT?", 0, 70, 120, "#ffd23f", 18); c.restore()


def title(c, t):
    q = F.back(min(1, t / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "A CITY THAT", 0, -60, 110, "#ffffff", 14); outline_text(c, "COULDN'T STOP", 0, 60, 110, "#ffd23f", 16); outline_text(c, "DANCING", 0, 180, 120, "#ff5a9f", 18); c.restore()


FILM = F.Film(SETS, actors, CAM, WORDS, END, labels, title)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet": FILM.sheet(a[2:], os.environ.get("OUT", "/tmp/dance2.png")); print("ok")
    elif a[1] == "sfx":
        from bro import write_wav
        write_wav(a[2], F.sfx(WORDS, END, CAM, pops=[T("and"), T("more", 2), T("stage")], dings=[T("four")], thuds=[T("collapsing") + .3, T("collapsing") + .55, T("collapsing") + .8]))
    elif a[1] == "render": FILM.render("dance2", "/home/claude/dance2_v.mp4")
