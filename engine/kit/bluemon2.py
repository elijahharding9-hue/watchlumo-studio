"""Blue Monday Was Made Up, REBUILT on flyworld (rule 74/84). Sets side by side, one camera:
gloomy street + billboard (hook), TV news studio, kitchen at 4:30pm (cold, dark, empty wallet, dead resolutions),
classroom formula, 2005 travel agency (boss pays the tutor), newsstand, the closed shop + billboard, sunny street ask.
python3 bluemon2.py sheet t.. | test | sfx out.wav | render"""
import sys, math, json, os, random
sys.path.insert(0, "/home/claude/kit")
import flyworld as F
from flyworld import SX, ease, cl, pop, act, POSE, HERO
import bluemon as BM
import says as S2
from bro import H_, bubble
from fx import outline_text
from wardrobe import random_casual
from locations import loc
import cairocffi as cairo

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/bluemon/words.json"))]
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
IDLE, CHEEKS, SHRUG, NERV, HIPS = POSE["IDLE"], POSE["CHEEKS"], POSE["SHRUG"], POSE["NERVOUS"], POSE["HIPS"]
ANCHOR = dict(random_casual("mom", 77, S2.ME), top=H_("#c0392b"), top2=H_("#f4f4f4"))
BOSS = dict(random_casual("man", 63, S2.ME), top=H_("#2d3a5a"), top2=H_("#f4f4f4"), pants=H_("#2d3a5a"))
TUTOR = dict(random_casual("man", 91, S2.ME), top=H_("#8a6a45"), top2=H_("#e9dccb"), glasses=True)
SAD = dict(L=(8, 5, False), R=(8, 5, False))


def grad(c, y0, y1, c0, c1, x0=-60, x1=1140):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *H_(c0)); g.add_color_stop_rgb(1, *H_(c1)); c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()


def tint(c, r, g, b, a): c.set_source_rgba(r, g, b, a); c.rectangle(-60, -60, 1200, 2040); c.fill()


def raincloud(c, x, y, s, t, stop):
    for i in range(16):
        rx = x + (-150 + (i * 41) % 300) * s; ry = y + (40 + (t * 900 + i * 71) % 380) * s
        if ry + 40 * s < stop:
            c.move_to(rx, ry); c.line_to(rx - 8 * s, ry + 40 * s); c.set_source_rgb(*H_("#5aa9ff")); c.set_line_width(7); c.stroke()
    c.save(); c.translate(x, y); c.scale(s, s)
    A_(c, 7, OL).shape(lambda q: (q.move_to(-200, 40), q.curve_to(-260, -40, -160, -120, -90, -70), q.curve_to(-60, -160, 80, -160, 100, -70), q.curve_to(190, -110, 260, 0, 200, 40), q.close_path()), H_("#8d97ad"))
    c.restore()


def snowfall(c, t, n=50, seed=3, x0=-40, x1=1120, y0=0, y1=1920):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(x0, x1); sp = rnd.uniform(120, 260); y = y0 + (rnd.uniform(0, y1 - y0) + t * sp) % (y1 - y0)
        c.arc(x + 14 * math.sin(t * 2 + i), y, rnd.uniform(5, 11), 0, 6.3); c.set_source_rgba(1, 1, 1, .9); c.fill()


def logo(c, x, y, s):
    A = A_(c, 5, OL); c.save(); c.translate(x, y); c.scale(s, s)
    A.ell(-120, 0, 34, 34, H_("#ffd23f")); A.poly([(-90, 10), (-20, -10), (-10, 0), (-80, 24)], H_("#ffffff"))
    outline_text(c, "SUNNY TRAVEL CO.", 60, 14, 34, "#ff8a1f", 5); c.restore()


def billboard(c, x, y, s, top, big, col="#2f5bd1"):
    c.save(); c.translate(x, y); c.scale(s, s); A = A_(c, 9, OL)
    for px in (-250, 250): A.limb([(px, 160), (px, 420)], 22, H_("#5b5e78"))
    A.poly([(-370, -180), (370, -180), (370, 180), (-370, 180)], H_("#fffdf2")); A.poly([(-370, -180), (370, -180), (370, -90), (-370, -90)], H_(col))
    outline_text(c, top, 0, -118, 50, "#ffffff", 6); outline_text(c, big, 0, 30, 76 if len(big) < 14 else 56, "#1d1b33", 0)
    c.restore()


# ---------------------------------------------------------------- sets
def s_gloom(c, t):
    loc(c, "street", t); tint(c, .25, .3, .42, .32)
    billboard(c, 700, 600, .8, "TODAY IS THE", "SADDEST DAY")
    logo(c, 800, 705, .62)
    if t > T("up") - .1: BM.stamp(c, 700, 600, .72, "MADE UP", (t - T("up") + .1) / .25)
    snowfall(c, t, 40)


def s_news(c, t):
    grad(c, 0, 1920, "#14224a", "#0a1230")
    A = A_(c, 8, OL)
    for x in (60, 1020): A.poly([(x - 40, 200), (x + 40, 200), (x + 40, 1400), (x - 40, 1400)], H_("#1f3a7a"))
    A.poly([(150, 330), (930, 330), (930, 880), (150, 880)], H_("#2c3350")); A.poly([(175, 355), (905, 355), (905, 855), (175, 855)], H_("#3a6fd8"))
    raincloud(c, 540, 520, .9, t, 760)
    outline_text(c, "BLUE MONDAY", 540, 815, 84, "#ffffff", 10)
    A.poly([(-60, 1300), (1140, 1300), (1140, 1380), (-60, 1380)], H_("#c0392b"))
    tk = "BREAKING: SADDEST DAY OF THE YEAR   *   " * 3; c.select_font_face("Poppins", 0, 1); c.set_font_size(46)
    c.move_to(40 - (t * 180) % 1200, 1356); c.set_source_rgb(1, 1, 1); c.show_text(tk)


def s_kitchen(c, t):
    loc(c, "kitchen", t)
    c.rectangle(358, 372, 150, 272); c.set_source_rgb(*H_("#0d1233")); c.fill()                    # dark outside at 4:30pm
    snowfall(c, t, 18, 7, 360, 506, 372, 644)
    P.wall_clock(c, 200, 300, 1.0, hour=4, minute=30)
    outline_text(c, "4:30 PM", 200, 420, 34, "#1d1b33", 0)
    BM.wallet(c, 560, 1030, .6, t * .8); outline_text(c, "$0", 560, 880, 60, "#e23b3b", 8)
    BM.listpaper(c, 915, 1000, .42, t, T("already") - .2)


def s_class(c, t):
    loc(c, "classroom", t)
    A = A_(c, 8, OL); A.poly([(140, 350), (940, 350), (940, 850), (140, 850)], H_("#fffdf8"))
    outline_text(c, "SAD DAY =", 540, 450, 64, "#1d4fb8", 0)
    outline_text(c, "[W+(D-d)] x T^Q", 540, 590, 62, "#1d1b33", 0); c.move_to(220, 630); c.line_to(860, 630); c.set_source_rgb(*OL); c.set_line_width(7); c.stroke()
    outline_text(c, "M x Na", 540, 740, 74, "#1d1b33", 0)
    if t > T("doesnt") - .15:
        k = cl((t - T("doesnt") + .15) / .2); c.set_source_rgba(.9, .15, .15, k); c.set_line_width(26)
        c.move_to(200, 400); c.line_to(880, 800); c.move_to(880, 400); c.line_to(200, 800); c.stroke()
        BM.stamp(c, 540, 600, .8, "NONSENSE", (t - T("doesnt")) / .25)


def s_agency(c, t):
    P.wall(c, -60, -60, 1140, 1560, "paint", "#d5ecea"); P.floor(c, -60, 1560, 1140, 1980, "wood", "#b9a27e")
    BM.beachposter(c, 150, 620, .6); BM.beachposter(c, 930, 560, .5)
    A = A_(c, 8, OL)
    A.poly([(230, 400), (700, 400), (700, 760), (230, 760)], H_("#ffffff"))                          # wall calendar + sales chart
    outline_text(c, "2005", 465, 470, 58, "#e23b3b", 0); outline_text(c, "BOOKINGS", 465, 540, 40, "#1d1b33", 0)
    pts = [(270, 590), (360, 610), (450, 650), (540, 690), (650, 735)]
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_source_rgb(*H_("#e23b3b")); c.set_line_width(10); c.stroke()
    A.poly([(650, 735), (620, 700), (675, 705)], H_("#e23b3b"))
    P.desk(c, 820, 1660, 1.0, laptop=False)
    P.plant(c, 60, 1660, 1.1)


def s_stand(c, t):
    loc(c, "street", t); tint(c, .25, .3, .42, .2)
    A = A_(c, 9, OL)
    A.poly([(300, 1000), (780, 1000), (780, 1700), (300, 1700)], H_("#2e7d5b")); A.poly([(270, 950), (810, 950), (810, 1030), (270, 1030)], H_("#e23b3b"))
    outline_text(c, "NEWS", 540, 1010, 54, "#ffffff", 6)
    for k in range(3): BM.paper_news(c, 400 + k * 140, 1500 - k * 10, .28, -.08 + k * .08)
    t0 = T("sent")
    for k in range(6):                                                                      # papers flying everywhere
        u = ((t - t0) * .5 + k / 6) % 1 if t > t0 else -1
        if u >= 0: BM.paper_news(c, -200 + 1400 * u, 400 + 120 * k + 60 * math.sin(u * 6 + k), .32, math.sin(u * 8 + k) * .5)
    if t > T("newspapers") - .2: BM.paper_news(c, 540, 820, .8 * min(1, pop(t, T("newspapers") - .2)) + .01, -.05)


def s_closed(c, t):
    grad(c, 0, 1920, "#8d97ad", "#c4c9d4"); P.road(c, -60, 1140, 1500, 1.0)
    P.shop_front(c, 330, 1500, 1.15, name="SUNNY TRAVEL", col="#8a8f9c", awning=("#7a7f8a", "#a9adb6"))
    A = A_(c, 8, OL)
    for k, (y, r) in enumerate(((1090, .12), (1230, -.1), (1360, .08))):                           # boarded up
        c.save(); c.translate(330, y); c.rotate(r); A.poly([(-260, -28), (260, -28), (260, 28), (-260, 28)], H_("#a97844")); c.restore()
    A.poly([(230, 1160), (430, 1160), (430, 1250), (230, 1250)], H_("#fffdf2")); outline_text(c, "CLOSED", 330, 1224, 50, "#e23b3b", 0)
    for k in range(5): c.move_to(80, 820); c.line_to(80 + 60 * math.cos(k * .4), 820 + 60 * math.sin(k * .4)); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(2); c.stroke()
    billboard(c, 800, 640, .62, "STILL HERE:", "BLUE MONDAY", "#2f5bd1")
    snowfall(c, t, 30, 11)


def s_sunny(c, t):
    loc(c, "street", t)
    c.save(); g = cairo.RadialGradient(880, 250, 20, 880, 250, 600); g.add_color_stop_rgba(0, 1, .95, .6, .6); g.add_color_stop_rgba(1, 1, .95, .6, 0); c.set_source(g); c.paint(); c.restore()
    A_(c, 7, OL).ell(880, 250, 110, 110, H_("#ffd23f"))


SETS = [s_gloom, s_news, s_kitchen, s_class, s_agency, s_stand, s_closed, s_sunny]


def actors(c, t, i):
    if i == 0:
        act(c, "man", HERO, 250, FY, SC, t, "sad", SAD, 3)
        raincloud(c, 250, 900, .75, t, FY - 760 * SC - 110)
    elif i == 1:
        act(c, "mom", ANCHOR, 540, FY - 40, SC, t, "happy" if t < T("sounds") else "smug", POSE["POINT_L"] if t > T("Blue") else IDLE, 77)
        A = A_(c, 9, OL); A.poly([(120, 1420), (960, 1420), (1010, 1920), (70, 1920)], H_("#2c3e6e")); A.poly([(120, 1420), (960, 1420), (960, 1470), (120, 1470)], H_("#dfe6f2"))
        outline_text(c, "NEWS 24", 540, 1660, 70, "#ffffff", 8)
    elif i == 2:
        sh = 6 * math.sin(t * 40) if t < T("its") + .3 else 0
        ex = "scared" if t < T("your") else "sad"
        act(c, "man", HERO, 470 + sh, FY, SC, t, ex, NERV if t < T("your") else SAD, 3, face="left" if t < T("your") else "right")
        if t < T("its") + .4:
            for k in range(3):
                u = ((t * 1.3) + k / 3) % 1; c.arc(430 - 60 * u, FACE_Y + 40 - 30 * u, 14 + 20 * u, 0, 6.3); c.set_source_rgba(1, 1, 1, .6 * (1 - u)); c.fill()
        tint(c, .1, .15, .35, .18)
    elif i == 3:
        act(c, "man", HERO, 920, FY, SC, t, "unsure" if t < T("doesnt") else "smug", POSE["POINT_L"] if t < T("doesnt") else SHRUG, 3, face="left")
    elif i == 4:
        paid = T("paid")
        bx = 450 if t < T("So") else 600
        act(c, "man", BOSS, bx, FY, SC, t, "angry" if t < T("So") else "smug", POSE["POINT_L"] if t < T("So") else dict(L=(20, 10, False), R=(75, 85, False)), 63, face="left" if t < T("So") else "right")
        if t > T("So") - .2:
            act(c, "man", TUTOR, 930, FY, SC, t, "happy", dict(L=(75, 85, False), R=(20, 10, False)) if t < T("name") else POSE["POINT_L"], 91, face="left")
            e = ease((t - paid) / .6)
            ex, ey = 700 + 110 * e, 1290
            if t < T("put"): A_(c, 6, OL).poly([(ex - 55, ey - 35), (ex + 55, ey - 35), (ex + 55, ey + 35), (ex - 55, ey + 35)], H_("#5fbf5a")); outline_text(c, "$", ex, ey + 16, 46, "#ffffff", 0)
            if t > T("put") - .2:                                                          # the formula he puts his name on
                A = A_(c, 7, OL); px, py = 800, 1455; A.poly([(px - 100, py - 68), (px + 100, py - 68), (px + 100, py + 68), (px - 100, py + 68)], H_("#fffdf2"))
                outline_text(c, "SAD DAY", px, py - 30, 30, "#1d4fb8", 0); outline_text(c, "FORMULA", px, py + 6, 30, "#1d4fb8", 0)
                k = cl((t - T("name") + .1) / .7); c.move_to(px - 75, py + 42)
                for j in range(int(16 * k)): c.line_to(px - 73 + j * 9, py + 42 + (7 if j % 2 else -6))
                c.set_source_rgb(*H_("#1d1b33")); c.set_line_width(4); c.stroke()
    elif i == 5:
        act(c, "man", HERO, 955, FY, SC, t, "shocked", POSE["POINT_L"], 3, face="left")
    elif i == 6:
        act(c, "man", HERO, 720, FY, SC, t, "sad" if t < T("But") else "unsure", SAD if t < T("But") else POSE["POINT_UP"], 3, face="left" if t < T("But") else None)
    elif i == 7:
        act(c, "man", HERO, 540, FY, SC, t, "happy", POSE["WAVE"], 3)


CAMK = [(0, SX(0, 540), 1000, 1.0), (.9, SX(0, 540), 1010, 1.04), (1.3, SX(0, 340), FACE_Y + 10, 1.65), (T("and") - .05, SX(0, 340), FACE_Y + 10, 1.7),
        (T("and") + .35, SX(0, 700), 640, 1.55), (T("Its") - .05, SX(0, 700), 640, 1.6),
        (T("Its") + .35, SX(1, 540), 1000, 1.05), (T("Blue") - .05, SX(1, 540), 1000, 1.08), (T("Blue") + .3, SX(1, 540), 600, 1.6), (T("And") - .05, SX(1, 540), 600, 1.62),
        (T("And") + .3, SX(1, 540), FACE_Y + 20, 1.8), (T("Its", 2) - .05, SX(1, 540), FACE_Y + 20, 1.83),
        (T("Its", 2) + .35, SX(2, 440), 960, 1.25), (T("its") - .05, SX(2, 440), 960, 1.28), (T("its") + .3, SX(2, 270), 560, 1.8), (T("your") - .05, SX(2, 270), 560, 1.82),
        (T("your") + .3, SX(2, 560), 1080, 1.8), (T("your", 2) - .05, SX(2, 560), 1080, 1.82), (T("your", 2) + .3, SX(2, 860), 1040, 1.8), (T("Theres") - .05, SX(2, 860), 1040, 1.83),
        (T("Theres") + .35, SX(3, 560), 1000, 1.02), (T("formula") - .05, SX(3, 560), 1000, 1.05), (T("formula") + .3, SX(3, 520), 600, 1.7), (T("doesnt") + .2, SX(3, 520), 600, 1.72),
        (T("doesnt") + .5, SX(3, 640), 960, 1.15), (T("Back") - .05, SX(3, 640), 960, 1.17),
        (T("Back") + .35, SX(4, 540), 1000, 1.0), (T("wanted") - .05, SX(4, 540), 1000, 1.04), (T("wanted") + .3, SX(4, 440), 600, 1.9), (T("So") - .05, SX(4, 440), 600, 1.92),
        (T("So") + .35, SX(4, 760), FACE_Y + 100, 1.45), (T("put") - .15, SX(4, 760), FACE_Y + 100, 1.48), (T("put") + .2, SX(4, 760), 1330, 1.7), (T("sent") - .05, SX(4, 760), 1330, 1.72),
        (T("sent") + .35, SX(5, 540), 1100, 1.05), (T("newspapers") - .05, SX(5, 540), 1100, 1.1), (T("newspapers") + .3, SX(5, 540), 860, 1.6), (T("The") - .05, SX(5, 540), 860, 1.63),
        (T("The") + .35, SX(6, 420), 1150, 1.2), (T("But") - .05, SX(6, 420), 1150, 1.25), (T("But") + .35, SX(6, 780), 700, 1.5), (T("So", 2) - .05, SX(6, 780), 700, 1.53),
        (T("So", 2) + .4, SX(7, 540), 1100, 1.1), (END, SX(7, 540), 1080, 1.14)]
CAM = F.Cam(CAMK)


def labels(c, t):
    def tag(txt, t0, t1, y=330, size=64, col="#ffd23f"):
        if t0 < t < t1: F.Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("FREEZING", T("freezing") - .05, T("its") - .05, col="#8fd3ff"); tag("MONEY: GONE", T("gone") - .2, T("your", 2) - .05)
    tag("SHUT DOWN", T("shut") - .05, T("But") - .1, y=1650, col="#ff6b6b")
    if t > T("So", 2):
        q = F.back(cl((t - T("So", 2)) / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
        outline_text(c, "WHAT MADE YOU", 0, -60, 100, "#ffffff", 14); outline_text(c, "SMILE TODAY?", 0, 70, 120, "#ffd23f", 18); c.restore()


def title(c, t):
    q = F.back(min(1, t / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "BLUE MONDAY", 0, -60, 105, "#8fd3ff", 14); outline_text(c, "WAS MADE UP", 0, 70, 120, "#ffd23f", 18); c.restore()


FILM = F.Film(SETS, actors, CAM, WORDS, END, labels, title)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet": FILM.sheet(a[2:], os.environ.get("OUT", "/tmp/bluemon2.png")); print("ok")
    elif a[1] == "test":
        for i in range(0, int(END * 30), 3): FILM.frame(i)
        print("all frames ok")
    elif a[1] == "sfx":
        from bro import write_wav
        write_wav(a[2], F.sfx(WORDS, END, CAM, pops=[T("Blue"), T("freezing"), T("gone"), T("paid"), T("newspapers")], dings=[T("So", 2)], thuds=[T("up"), T("doesnt"), T("shut")]))
    elif a[1] == "render": FILM.render("bluemon2", "/home/claude/bluemon2_v.mp4")
