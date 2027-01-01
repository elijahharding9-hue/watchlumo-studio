"""A Space Cloud That Tastes Like Raspberries, REBUILT on flyworld (rule 74/84). Sets side by side, one camera:
raspberry cloud + astronaut you (hook), galaxy map, cockpit (27,000 years, beard grows), light beam crossing the cloud,
the lab (2 scientists, spectrum screen -> raspberry -> poison alarm), poison cloud ask.
python3 rasp2.py sheet t.. | test | sfx out.wav | render"""
import sys, math, json, os, random
sys.path.insert(0, "/home/claude/kit")
import flyworld as F
from flyworld import SX, ease, cl, pop, act, POSE, HERO
import rasp as RS
import says as S2
from bro import H_, bubble
from fx import outline_text
from wardrobe import random_casual
import cairocffi as cairo

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/rasp/words.json"))]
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
IDLE, CHEEKS, HANDS, NERV = POSE["IDLE"], POSE["CHEEKS"], POSE["HANDS_UP"], POSE["NERVOUS"]
ASTRO = dict(HERO, top=H_("#f2f4f7"), top2=H_("#d6dde6"), pants=H_("#e4e8ee"), shoe=H_("#aab3c0"), sole=H_("#7d8794"))
SCI1 = dict(random_casual("man", 41, S2.ME), top=H_("#f4f4f4"), top2=H_("#dfe7ee"), glasses=True)
SCI2 = dict(random_casual("mom", 46, S2.ME), top=H_("#f4f4f4"), top2=H_("#dfe7ee"))
SPOON = dict(L=(20, 10, False), R=(75, 95, False))


def grad(c, y0, y1, c0, c1, x0=-60, x1=1140):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *H_(c0)); g.add_color_stop_rgb(1, *H_(c1)); c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()


def starfield(c, t, n=120, seed=3):
    rnd = random.Random(seed)
    for i in range(n):
        x, y, r = rnd.uniform(-40, 1120), rnd.uniform(0, 1920), rnd.uniform(1.5, 4.5); a = .5 + .5 * math.sin(t * 2 + i)
        c.arc(x, y, r, 0, 6.3); c.set_source_rgba(1, 1, 1, .35 + .6 * a); c.fill()


def rasp_cloud(c, x, y, s, t, toxic=0.0):
    """a nebula that looks like a giant soft raspberry (drupelets = glowing gas knots)."""
    RS.nebula(c, x, y, s * .9, t)
    for row, (n, yy) in enumerate(((3, -260), (4, -130), (5, 0), (4, 130), (3, 250), (2, 350))):
        for i in range(n):
            px = x + (i - (n - 1) / 2) * 150 * s + 10 * math.sin(t + i + row); py = y + yy * s
            RS.blob(c, px, py, 120 * s, (1, .25, .5), .55); RS.blob(c, px - 30 * s, py - 30 * s, 40 * s, (1, .85, .9), .6)
    for a in (-.6, 0, .6):
        RS.blob(c, x + 260 * math.sin(a) * s, y - 390 * s, 90 * s, (.3, .9, .5), .45)
    if toxic > 0:
        rnd = random.Random(8)
        for i in range(7): RS.blob(c, x + rnd.uniform(-300, 300) * s, y + rnd.uniform(-250, 300) * s, rnd.uniform(90, 160) * s, (.45, 1, .25), .5 * toxic)


def spoon(c, x, y, s, scoop="#ff4f8a"):
    A = A_(c, 6, OL); A.limb([(x, y), (x + 150 * s, y - 150 * s)], 14 * s, H_("#c9ced6"))
    A.ell(x + 190 * s, y - 190 * s, 62 * s, 44 * s, H_("#dfe3e8")); A.ell(x + 190 * s, y - 200 * s, 44 * s, 26 * s, H_(scoop))


def astro(c, x, fy, t, exp, pose, face=None, sc=SC):
    act(c, "man", ASTRO, x, fy, sc, t, exp, pose, 3, face=face, shadow_w=False)
    hx, hy, r = x + (6 if face == "right" else 0), fy - 760 * sc - 10 * sc, 150 * sc
    c.arc(hx, hy, r, 0, 6.3); c.set_source_rgba(.75, .9, 1, .16); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(7); c.stroke()
    c.arc(hx + r * .45, hy - r * .5, r * .12, 0, 6.3); c.set_source_rgba(1, 1, 1, .85); c.fill()
    A_(c, 6, OL).poly([(hx - r * .8, hy + r * .62), (hx + r * .8, hy + r * .62), (hx + r * .7, hy + r * .9), (hx - r * .7, hy + r * .9)], H_("#c9ced6"))


# ---------------------------------------------------------------- sets
def s_hook(c, t):
    grad(c, 0, 1920, "#05061c", "#1c1446"); starfield(c, t); rasp_cloud(c, 600, 760, 1.0, t)


def s_galaxy(c, t):
    grad(c, 0, 1920, "#03040f", "#120f2e"); starfield(c, t, 90, 5)
    RS.galaxy(c, 540, 960, 2.1, t)
    RS.pin(c, 575, 935, cl((t - T("Sagittarius") + .1) / .3)); RS.pin(c, 880, 1110, cl((t - T("our") + .1) / .3))
    if t > T("our"): outline_text(c, "US", 880, 1150, 40, "#ffffff", 6)


def s_cockpit(c, t):
    grad(c, 0, 1920, "#3a3f55", "#262a3c")
    A = A_(c, 9, OL); A.poly([(120, 260), (960, 260), (960, 980), (120, 980)], H_("#0a0b1e"))
    rnd = random.Random(4)
    for i in range(40):                                                                   # light-speed star streaks
        a = rnd.uniform(0, 6.28); d0 = (rnd.uniform(0, 1) + t * 1.5) % 1
        x0, y0 = 540 + math.cos(a) * 380 * d0, 620 + math.sin(a) * 330 * d0; x1, y1 = 540 + math.cos(a) * 380 * min(1, d0 + .25), 620 + math.sin(a) * 330 * min(1, d0 + .25)
        c.move_to(x0, y0); c.line_to(x1, y1); c.set_source_rgba(.8, .9, 1, .8 * d0); c.set_line_width(4 + 4 * d0); c.stroke()
    c.rectangle(120, 260, 840, 720); c.set_source_rgb(*OL); c.set_line_width(14); c.stroke()
    for x in (60, 1020): A.ell(x, 1200, 30, 30, H_("#ff4d4d" if int(t * 3) % 2 else "#7a2a2a"))


def dashboard(c, t):
    A = A_(c, 9, OL); A.poly([(-60, 1500), (1140, 1500), (1140, 1920), (-60, 1920)], H_("#4a5068"))
    A.poly([(300, 1540), (780, 1540), (780, 1700), (300, 1700)], H_("#0d0f1a"))
    u = cl((t - T("twenty") + .1) / (T("years") - T("twenty") + .6)); yrs = int(27000 * ease(u))
    outline_text(c, "YEARS FLOWN", 540, 1585, 30, "#8fd3ff", 0); outline_text(c, f"{yrs:,}", 540, 1670, 74, "#5fffa0", 0)
    for k, x in enumerate((110, 190, 890, 970)): A.ell(x, 1620, 28, 28, H_(("#ffd23f", "#5fd3a0", "#ff8fa3", "#7fb2ff")[k]))


def s_beam(c, t):
    grad(c, 0, 1920, "#05061c", "#1c1446"); starfield(c, t, 120, 9)
    RS.nebula(c, 540, 960, 1.5, t)
    for k in range(9): RS.blob(c, 120 + k * 105, 960 + 60 * math.sin(k), 130, (1, .25, .5), .4)
    u = cl((t - T("takes") + .2) / (T("it", 1) - T("takes") + 2.2)) if t > T("takes") - .2 else 0
    bx = 80 + 920 * u
    c.move_to(80, 960); c.line_to(bx, 960); c.set_source_rgba(1, 1, .85, .8); c.set_line_width(8); c.stroke()
    RS.blob(c, bx, 960, 60, (1, 1, .8), 1.0); A_(c, 4, OL).ell(bx, 960, 14, 14, H_("#ffffff"))


def s_lab(c, t):
    alarm = t > T("Except") - .1
    grad(c, 0, 1500, "#cfd9e3", "#b7c4d1"); grad(c, 1500, 1920, "#9aa6b2", "#808b97")
    A = A_(c, 8, OL)
    A.poly([(190, 420), (890, 420), (890, 900), (190, 900)], H_("#2c3350")); A.poly([(215, 445), (865, 445), (865, 875), (215, 875)], H_("#0d0f1a"))
    if t < T("Thats") - .05:                                                              # spectrum with the ethyl formate line
        for k in range(26):
            x = 250 + k * 23; h = 40 + 180 * abs(math.sin(k * 1.7)); hot = k == 13 and t > T("ethyl") - .1
            c.rectangle(x, 800 - h, 12, h); c.set_source_rgb(*H_("#ffd23f" if hot else "#5fd3a0")); c.fill()
        if t > T("ethyl") - .1: outline_text(c, "ETHYL FORMATE", 540, 520, 54, "#ffd23f", 0)
    elif not alarm:
        RS.raspberry(c, 360, 660, 1.6); outline_text(c, "=", 540, 690, 90, "#ffffff", 0)
        for k, (dx, dy) in enumerate(((0, 0), (70, -40), (140, 0), (70, 50), (210, -40))):  # a little molecule
            A.ell(640 + dx, 650 + dy, 30, 30, H_(("#ff5a5a", "#f4f4f4", "#5a7dff", "#f4f4f4", "#ff5a5a")[k]))
        outline_text(c, "RASPBERRY FLAVOUR", 540, 530, 44, "#ff8fb0", 0)
    else:
        RS.bottle(c, 390, 660, .95)
        outline_text(c, "PROPYL", 680, 620, 62, "#ff4d4d", 0); outline_text(c, "CYANIDE", 680, 700, 62, "#ff4d4d", 0)
    for y in (1080,):                                                                     # desk, keyboard, a telescope poster
        A.poly([(-60, y + 300), (1140, y + 300), (1140, y + 340), (-60, y + 340)], H_("#7a8696"))
    A.poly([(930, 980), (1060, 980), (1060, 1160), (930, 1160)], H_("#fffdf2")); A.ell(995, 1060, 40, 30, H_("#c9ced6")); A.limb([(995, 1090), (995, 1140)], 8, H_("#7a8696"))
    A.poly([(20, 980), (150, 980), (150, 1160), (20, 1160)], H_("#fffdf2")); RS.blob(c, 85, 1070, 50, (1, .3, .6), .9)
    lamp = 1 if (alarm and int(t * 4) % 2) else 0
    A.ell(540, 340, 50, 34, H_("#ff3b3b" if lamp else "#8a3030"))
    if lamp: RS.blob(c, 540, 340, 260, (1, .2, .2), .45)


def s_ask(c, t):
    grad(c, 0, 1920, "#05061c", "#1c1446"); starfield(c, t, 120, 13); rasp_cloud(c, 620, 760, 1.0, t, toxic=1.0)


SETS = [s_hook, s_galaxy, s_cockpit, s_beam, s_lab, s_ask]


def actors(c, t, i):
    bob = 18 * math.sin(t * 1.6)
    if i == 0:
        astro(c, 330, 1760 + bob, t, "happy", SPOON, face="right")
        spoon(c, 420, 1250 + bob, 1.0)
    elif i == 2:
        fy = FY - 60
        act(c, "man", ASTRO, 540, fy, SC, t, "shocked" if t > T("light") - .2 else ("tired" if t > T("thousand") else "happy"), dict(L=(30, 60, False), R=(30, 60, False), legs="sit"), 3)
        L = 260 * ease((t - T("twenty")) / (T("years") - T("twenty") + .5))                   # 27,000 years of beard
        if L > 4:
            hx, hy = 540, 1174
            A_(c, 6, OL).shape(lambda q: (q.move_to(hx - 64, hy - 10), q.curve_to(hx - 70, hy + L * .5, hx - 30, hy + L * .9, hx, hy + L + 10),
                                          q.curve_to(hx + 30, hy + L * .9, hx + 70, hy + L * .5, hx + 64, hy - 10), q.curve_to(hx + 30, hy + 30, hx - 30, hy + 30, hx - 64, hy - 10)), H_("#c9c3ba"))
            for dx in (-30, 0, 30):
                c.move_to(hx + dx, hy + 40); c.curve_to(hx + dx * 1.1, hy + L * .4, hx + dx * .6, hy + L * .7, hx + dx * .3, hy + L * .9); c.set_source_rgba(.45, .4, .35, .6); c.set_line_width(4); c.stroke()
        dashboard(c, t)
    elif i == 4:
        alarm = t > T("Except") - .1
        happy = T("Thats") < t < T("Except")
        act(c, "man", SCI1, 130, FY, SC, t, "shocked" if alarm else ("happy" if happy else "unsure"), HANDS if alarm else POSE["POINT_R"], 41, face="right")
        act(c, "mom", SCI2, 950, FY, SC, t, "scared" if alarm else ("happy" if happy else "unsure"), CHEEKS if alarm else (POSE["HEART"] if t > T("Sounds") else IDLE), 46, face="left")
        if T("Sounds") < t < T("Except") - .1: bubble(c, 880, 880, "YUM!", (t - T("Sounds")), 56, (0, 1))
        if alarm and int(t * 4) % 2: c.set_source_rgba(1, .1, .1, .16); c.rectangle(-60, -60, 1200, 2040); c.fill()
    elif i == 5:
        astro(c, 330, 1760 + bob, t, "unsure", SPOON, face="right")
        spoon(c, 420, 1250 + bob, 1.0, "#7dff5a")


CAMK = [(0, SX(0, 540), 960, 1.0), (.9, SX(0, 540), 980, 1.04), (1.35, SX(0, 420), 1170, 1.7), (T("Its") - .05, SX(0, 430), 1160, 1.75),
        (T("Its") + .35, SX(1, 540), 960, 1.0), (T("near") - .05, SX(1, 540), 960, 1.05), (T("middle") + .3, SX(1, 570), 930, 1.9), (T("To") - .05, SX(1, 570), 930, 1.95),
        (T("To") + .35, SX(2, 540), 1150, 1.1), (T("twenty") - .05, SX(2, 540), 1150, 1.13), (T("years") + .2, SX(2, 540), 1330, 1.8), (T("at") - .05, SX(2, 540), 1330, 1.82),
        (T("light") + .25, SX(2, 540), 760, 1.3), (T("Its", 2) - .05, SX(2, 540), 760, 1.33),
        (T("Its", 2) + .35, SX(3, 340), 960, 1.6), (T("takes") - .05, SX(3, 340), 960, 1.6), (T("it", 1) + .3, SX(3, 760), 960, 1.6), (T("And") - .05, SX(3, 760), 960, 1.62),
        (T("And") + .35, SX(4, 540), 1150, 1.05), (T("found") - .05, SX(4, 540), 1150, 1.08), (T("found") + .3, SX(4, 540), 600, 1.7), (T("Sounds") - .05, SX(4, 540), 600, 1.72),
        (T("Sounds") + .3, SX(4, 770), FACE_Y + 60, 1.75), (T("Except") - .05, SX(4, 770), FACE_Y + 60, 1.8), (T("Except") + .3, SX(4, 540), 1150, 1.05), (T("Propyl") - .05, SX(4, 540), 1150, 1.1),
        (T("Propyl") + .3, SX(4, 540), 600, 1.7), (T("Would") - .05, SX(4, 540), 600, 1.72),
        (T("Would") + .4, SX(5, 440), 1150, 1.45), (END, SX(5, 450), 1150, 1.5)]
CAM = F.Cam(CAMK)


def labels(c, t):
    def tag(txt, t0, t1, y=330, size=64, col="#ffd23f"):
        if t0 < t < t1: F.Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("SAGITTARIUS B2", T("Sagittarius") - .05, T("To") - .1, col="#ff8fb0"); tag("AT LIGHT SPEED", T("speed") - .1, T("Its", 2) - .1)
    tag("150 YEARS TO CROSS", T("hundred") - .1, T("And") - .1); tag("DEADLY POISON", T("deadly") - .05, T("Would") - .1, col="#ff4d4d")
    if t > T("Would"):
        q = F.back(cl((t - T("Would")) / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
        outline_text(c, "WOULD YOU STILL", 0, -60, 100, "#ffffff", 14); outline_text(c, "TAKE A BITE?", 0, 70, 120, "#ffd23f", 18); c.restore()


def title(c, t):
    q = F.back(min(1, t / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "THIS SPACE CLOUD", 0, -60, 96, "#ffffff", 14); outline_text(c, "TASTES LIKE RASPBERRY", 0, 70, 76, "#ff8fb0", 14); c.restore()


FILM = F.Film(SETS, actors, CAM, WORDS, END, labels, title)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet": FILM.sheet(a[2:], os.environ.get("OUT", "/tmp/rasp2.png")); print("ok")
    elif a[1] == "test":
        for i in range(0, int(END * 30), 3): FILM.frame(i)
        print("all frames ok")
    elif a[1] == "sfx":
        from bro import write_wav
        write_wav(a[2], F.sfx(WORDS, END, CAM, pops=[T("Sagittarius"), T("our"), T("hundred"), T("Sounds")], dings=[T("ethyl"), T("Would")], thuds=[T("Except"), T("deadly")]))
    elif a[1] == "render": FILM.render("rasp2", "/home/claude/rasp2_v.mp4")
