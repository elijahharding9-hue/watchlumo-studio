"""Australia Lost A War To Birds (the 1932 Emu War), REBUILT on flyworld (rule 74/84). Outback sets side by side, one camera:
emu stampede + white flag (hook), your wheat farm, the army arrives (3 soldiers, 2 guns, 10,000 bullets), emus scatter,
the ambush (gun jams), the truck chase, the army goes home at sunset, emus still eating your wheat at dusk.
No shooting of birds is shown. python3 emu2.py sheet t.. | test | sfx out.wav | render"""
import sys, math, json, os, random
sys.path.insert(0, "/home/claude/kit")
import flyworld as F
from flyworld import SX, ease, cl, pop, act, POSE, HERO
import emu as EM
import bluemon as BM
import says as S2
from bro import H_, bubble
from fx import outline_text
from wardrobe import random_casual
import cairocffi as cairo

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/emu/words.json"))]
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
IDLE, CHEEKS, SHRUG, HANDS, HIPS = POSE["IDLE"], POSE["CHEEKS"], POSE["SHRUG"], POSE["HANDS_UP"], POSE["HIPS"]
SOLD = [dict(random_casual("man", 71 + k, S2.ME), top=H_("#6b7a3a"), top2=H_("#59662f"), pants=H_("#5a6634")) for k in range(3)]


def grad(c, y0, y1, c0, c1, x0=-60, x1=1140):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *H_(c0)); g.add_color_stop_rgb(1, *H_(c1)); c.set_source(g); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()


def gum(c, x, gy, s):
    A = A_(c, 7, OL); A.poly([(x - 22 * s, gy), (x + 22 * s, gy), (x + 14 * s, gy - 420 * s), (x - 10 * s, gy - 420 * s)], H_("#efe9dd"))
    A.limb([(x, gy - 300 * s), (x + 90 * s, gy - 420 * s)], 16 * s, H_("#efe9dd"))
    for dx, dy, r in ((-90, -470, 110), (40, -520, 130), (140, -440, 100), (-10, -400, 90)): A.ell(x + dx * s, gy + dy * s, r * s, r * .7 * s, H_("#7f9a55"))


def outback(c, t, sky=("#8fd3ff", "#ffe3a8"), ground="#d99a52", seed=1):
    grad(c, 0, 1460, *sky)
    A = A_(c, 6, OL); rnd = random.Random(seed)
    A.poly([(-60, 1460), (-60, 1240), (180, 1150), (420, 1230), (640, 1120), (900, 1210), (1140, 1160), (1140, 1460)], H_("#c0603a"))
    grad(c, 1440, 1920, ground, "#b97a3a")
    for i in range(14):
        x, y = rnd.uniform(-40, 1120), rnd.uniform(1480, 1900); A.ell(x, y, rnd.uniform(14, 40), rnd.uniform(8, 18), H_("#a8743f"))
    for x in range(-40, 1140, 180):
        A.limb([(x, 1470), (x, 1390)], 10, H_("#7a5a3a"))
    c.move_to(-60, 1410); c.line_to(1140, 1410); c.move_to(-60, 1440); c.line_to(1140, 1440); c.set_source_rgba(.3, .25, .2, .6); c.set_line_width(3); c.stroke()


def slouch(c, x, fy, sc, face=None):
    hx, hy = x + (8 if face == "right" else -8 if face == "left" else 0), fy - 692 * sc
    A = A_(c, 6, OL); A.ell(hx, hy + 20 * sc, 125 * sc, 26 * sc, H_("#8a6a3a")); A.shape(lambda q: (q.move_to(hx - 70 * sc, hy + 20 * sc), q.curve_to(hx - 70 * sc, hy - 60 * sc, hx + 70 * sc, hy - 60 * sc, hx + 70 * sc, hy + 20 * sc), q.close_path()), H_("#9a7a45"))
    A.poly([(hx - 70 * sc, hy + 5 * sc), (hx + 70 * sc, hy + 5 * sc), (hx + 70 * sc, hy + 18 * sc), (hx - 70 * sc, hy + 18 * sc)], H_("#5a4a2a"))


def soldier(c, k, x, t, exp, pose, face=None, fy=FY, sc=SC):
    act(c, "man", SOLD[k], x, fy, sc, t, exp, pose, 71 + k, face=face); slouch(c, x, fy, sc, face)


def whiteflag(c, x, y, t, s=1.0):
    A = A_(c, 6, OL); A.limb([(x, y), (x, y - 360 * s)], 10 * s, H_("#7a5a3a"))
    w = 14 * math.sin(t * 6)
    A.shape(lambda q: (q.move_to(x, y - 360 * s), q.curve_to(x + 80 * s, y - 380 * s + w, x + 140 * s, y - 330 * s - w, x + 190 * s, y - 350 * s + w),
                       q.line_to(x + 190 * s, y - 230 * s + w), q.curve_to(x + 140 * s, y - 210 * s - w, x + 80 * s, y - 260 * s + w, x, y - 240 * s), q.close_path()), H_("#ffffff"))


def gun(c, x, gy, s, t, jam=0.0):
    A = A_(c, 7, OL)
    for dx in (-60, 60): A.limb([(x, gy - 120 * s), (x + dx * s, gy)], 10 * s, H_("#4a4a4a"))
    A.poly([(x - 80 * s, gy - 170 * s), (x + 60 * s, gy - 170 * s), (x + 60 * s, gy - 110 * s), (x - 80 * s, gy - 110 * s)], H_("#5b5e68"))
    A.poly([(x + 60 * s, gy - 152 * s), (x + 220 * s, gy - 152 * s), (x + 220 * s, gy - 130 * s), (x + 60 * s, gy - 130 * s)], H_("#3a3a42"))
    if jam > 0:
        for k in range(4):
            u = (jam * 1.3 + k * .25) % 1; c.arc(x - 20 * s + 20 * k, gy - 190 * s - 200 * u, 20 + 26 * u, 0, 6.3); c.set_source_rgba(.5, .5, .55, .7 * (1 - u)); c.fill()


def herd(c, t, items, run=1.0):
    for x, gy, s, f in sorted(items, key=lambda a: a[1]): EM.emu(c, x, gy, s, t, run, f)


# ---------------------------------------------------------------- sets
def s_hook(c, t): outback(c, t); gum(c, 940, 1460, .9); gum(c, 120, 1440, .7)


def s_farm(c, t, dusk=False):
    outback(c, t, ("#ffb37a", "#ffe0b0") if dusk else ("#9fd8ff", "#fff0c4"), "#c99a2e", 2)
    A = A_(c, 8, OL)
    A.poly([(620, 1440), (1040, 1440), (1040, 1130), (620, 1130)], H_("#f4e6c8")); A.poly([(590, 1140), (1070, 1140), (960, 990), (700, 990)], H_("#9aa3ad"))   # farmhouse
    A.poly([(700, 1440), (790, 1440), (790, 1300), (700, 1300)], H_("#8a5a33")); A.poly([(860, 1260), (980, 1260), (980, 1350), (860, 1350)], H_("#bfe3ff"))
    A.limb([(200, 1440), (170, 900)], 12, H_("#8d93a3")); A.limb([(200, 1440), (240, 900)], 12, H_("#8d93a3")); A.limb([(170, 1100), (235, 1100)], 8, H_("#8d93a3"))  # windmill
    c.save(); c.translate(205, 880); c.rotate(t * 2)
    for k in range(8): c.rotate(math.pi / 4); A.poly([(0, -8), (120, -20), (120, 20), (0, 8)], H_("#e9eef2"))
    c.restore(); A.ell(205, 880, 20, 20, H_("#5b5e78"))
    EM.wheat(c, 1460, t, 55)
    if dusk: c.set_source_rgba(.6, .3, .2, .12); c.rectangle(-60, -60, 1200, 2040); c.fill()


def s_army(c, t):
    outback(c, t, ("#b8e2ff", "#f6e6c9"), seed=3)
    c.set_source_rgb(*H_("#c48a4a")); c.rectangle(-60, 1520, 1200, 230); c.fill()
    for k, (x, y, top, big, t0) in enumerate(((240, 860, "SOLDIERS", "3", T("Three")), (540, 780, "MACHINE GUNS", "2", T("Two")), (840, 860, "BULLETS", "10,000", T("Ten")))):
        if t > t0 - .05: BM.sign(c, x, y, .4 * min(1, pop(t, t0 - .05)) + .001, top, big, "#6b7a3a", 110 if len(big) > 2 else None)


def s_split(c, t):
    outback(c, t, ("#ffd59a", "#ffe9c4"), seed=4); gum(c, 880, 1450, .8)


def s_ambush(c, t):
    outback(c, t, ("#c9e9ff", "#f6e6c9"), seed=5); gum(c, 100, 1450, .85)
    jam = T("jams") - .1
    gun(c, 430, 1560, 1.0, t, t - jam if t > jam else 0)
    if t > jam: BM.stamp(c, 480, 1130, .6, "JAMMED!", (t - jam) / .25)


def s_chase(c, t):
    outback(c, t, seed=6)
    c.set_source_rgb(*H_("#c48a4a")); c.rectangle(-60, 1560, 1200, 260); c.fill()
    for k in range(8):                                                                    # speed streaks on the road
        x = (1200 - (t * 900 + k * 160) % 1400); c.move_to(x, 1600 + k * 25); c.line_to(x + 120, 1600 + k * 25); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(5); c.stroke()


def s_sunset(c, t):
    grad(c, 0, 1460, "#ff8a5b", "#ffd59a")
    A_(c, 6, OL).ell(760, 1180, 170, 170, H_("#ffcf5a"))
    A = A_(c, 6, OL); A.poly([(-60, 1460), (-60, 1260), (260, 1180), (520, 1260), (760, 1170), (1140, 1240), (1140, 1460)], H_("#a0483a"))
    grad(c, 1440, 1920, "#c98a4a", "#9a6a3a")
    c.set_source_rgb(*H_("#b07a40")); c.rectangle(-60, 1560, 1200, 220); c.fill()


def s_dusk(c, t): s_farm(c, t, True)


SETS = [s_hook, s_farm, s_army, s_split, s_ambush, s_chase, s_sunset, s_dusk]


def actors(c, t, i):
    if i == 0:
        herd(c, t, [(560, 1560, .9, -1), (800, 1590, 1.0, -1), (1000, 1620, 1.05, -1), (650, 1720, 1.25, -1), (900, 1780, 1.3, -1), (470, 1880, 1.45, -1)])
        lost = t > T("lost") - .2
        if lost: whiteflag(c, 370, 1825, t, 1.9)
        soldier(c, 0, 240, t, "sad" if lost else "shocked", dict(L=(8, 5, False), R=(8, 5, False)) if lost else HANDS, face="right")
    elif i == 1:
        act(c, "man", HERO, 250, FY, SC, t, "shocked" if t > T("emus") - .2 else "happy", CHEEKS if t > T("emus") - .2 else HIPS, 3, face="right")
        n = 3 + int(5 * cl((t - T("twenty")) / 1.2))
        pts = [(560, 1600, 1.0), (760, 1640, 1.05), (960, 1610, 1.0), (660, 1760, 1.2), (900, 1800, 1.25), (480, 1700, 1.1), (1040, 1740, 1.15), (800, 1500, .85)][:n]
        for x, gy, s in sorted(pts, key=lambda a: a[1]): EM.emu(c, x, gy, s, t, 0, -1, .5 + .5 * math.sin(t * 6 + x))
        EM.wheat(c, 1800, t, 18, 9)
    elif i == 2:
        tx = -500 + 900 * ease((t - T("So") - .2) / 1.0)
        EM.truck(c, tx, 1700, 1.2)
        if t > T("Three") - .3:
            for k, x in enumerate((260, 540, 820)):
                smug = t > T("This") - .1
                soldier(c, k, x, t, "smug", POSE["HIPS"] if smug else IDLE, None)
    elif i == 3:
        e = ease((t - T("split")) / 2.2) if t > T("split") else 0
        items = []
        for k in range(10):
            a = k * .628 + .3; d = 60 + 700 * e * (1 + (k % 3) * .15); x = 540 + math.cos(a) * d; gy = 1680 + math.sin(a) * d * .3
            items.append((x, gy, 1.0 + .2 * math.sin(a), 1 if math.cos(a) > 0 else -1))
        herd(c, t, items, 1.0 if t > T("split") else 0)
        for k, x in enumerate((150, 930)): soldier(c, k, x, t, "shocked" if t > T("run") else "unsure", CHEEKS if t > T("run") else IDLE, "right" if k == 0 else "left")
    elif i == 4:
        jam = T("jams") - .1
        for k, x in enumerate((250, 620)): soldier(c, k, x, t, "shocked" if t > jam else "smug", SHRUG if t > jam else dict(L=(30, 60, False), R=(30, 60, False), legs="crouch"), "right")
        A = A_(c, 8, OL)
        for bx in (160, 420, 700): A.ell(bx, 1760, 190, 120, H_("#5a8a3a")); A.ell(bx + 60, 1720, 120, 90, H_("#6b9a45"))
        if t > jam:
            for k in range(3): EM.emu(c, 1300 - 900 * cl((t - jam) / 1.0) + 200 * k, 1640 + 30 * k, .95, t, 1.0, -1)
    elif i == 5:
        u = cl((t - T("They") + .2) / 2.8)
        for k in range(3): EM.emu(c, 560 + 420 * u + 120 * k + 40 * math.sin(t * 3 + k), 1660 + 50 * (k % 2), 1.0, t, 1.0, 1)
        EM.truck(c, 280 + 120 * u - 150 * cl((t - T("cant")) / 1.0), 1790, 1.0)
        if t > T("cant"):
            for k in range(3): c.arc(120 - 30 * k, 1720 - 20 * k, 30 + 12 * k, 0, 6.3); c.set_source_rgba(.85, .7, .5, .5); c.fill()
    elif i == 6:
        tx = 620 - 760 * ease((t - T("packs")) / 2.0) if t > T("packs") else 620
        EM.truck(c, tx, 1740, 1.0, -1); whiteflag(c, tx + 200, 1500, t, .7)
    elif i == 7:
        ask = t > T("Who") - .1
        act(c, "man", HERO, 300, FY, SC, t, "sad" if not ask else "unsure", IDLE if not ask else SHRUG, 3, face="right")
        for k, (x, gy, s) in enumerate(((620, 1640, 1.1), (860, 1700, 1.2), (740, 1820, 1.35))):
            EM.emu(c, x, gy, s, t, 0, -1, (.5 + .5 * math.sin(t * 6 + k)) if not ask or k else 0)
        EM.wheat(c, 1820, t, 16, 11)


class ShakeCam(F.Cam):
    def __call__(s, t):
        x, y, z = super().__call__(t)
        t0 = T("jams") - .1
        if 0 < t - t0 < .4: k = 1 - (t - t0) / .4; x += 16 * k * math.sin((t - t0) * 60); y += 16 * k * math.cos((t - t0) * 47)
        return x, y, z


CAMK = [(0, SX(0, 540), 1000, 1.0), (.9, SX(0, 540), 1010, 1.04), (1.3, SX(0, 360), FACE_Y + 60, 1.6), (T("and") - .05, SX(0, 360), FACE_Y + 60, 1.65),
        (T("and") + .3, SX(0, 500), 1120, 1.15), (T("Youre") - .05, SX(0, 500), 1120, 1.18),
        (T("Youre") + .35, SX(1, 540), 1100, 1.05), (T("twenty") - .05, SX(1, 540), 1100, 1.08), (T("emus") + .2, SX(1, 720), 1440, 1.6), (T("So") - .05, SX(1, 720), 1440, 1.63),
        (T("So") + .35, SX(2, 540), 1150, 1.05), (T("Three") - .05, SX(2, 540), 1150, 1.08), (T("Three") + .25, SX(2, 540), 1000, 1.05), (T("This") - .05, SX(2, 540), 1010, 1.1),
        (T("This") + .25, SX(2, 540), FACE_Y + 40, 1.85), (T("But") - .05, SX(2, 540), FACE_Y + 40, 1.88),
        (T("But") + .35, SX(3, 540), 1250, 1.35), (T("split") - .05, SX(3, 540), 1250, 1.38), (T("direction") + .2, SX(3, 540), 1100, 1.0), (T("The") - .05, SX(3, 540), 1100, 1.02),
        (T("The") + .35, SX(4, 540), 1250, 1.1), (T("gun") - .05, SX(4, 520), 1300, 1.15), (T("gun") + .25, SX(4, 480), 1380, 1.7), (T("They") - .05, SX(4, 480), 1380, 1.72),
        (T("They") + .35, SX(5, 520), 1350, 1.15), (T("cant") - .05, SX(5, 580), 1350, 1.2), (T("After") - .05, SX(5, 640), 1350, 1.25),
        (T("After") + .35, SX(6, 560), 1200, 1.05), (T("home") + .3, SX(6, 380), 1250, 1.25), (T("And") - .05, SX(6, 380), 1250, 1.27),
        (T("And") + .35, SX(7, 580), 1380, 1.35), (T("Who") - .05, SX(7, 580), 1380, 1.38), (T("Who") + .35, SX(7, 540), 1100, 1.05), (END, SX(7, 540), 1100, 1.08)]
CAM = ShakeCam(CAMK)


def labels(c, t):
    def tag(txt, t0, t1, y=330, size=64, col="#ffd23f"):
        if t0 < t < t1: F.Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("20,000 EMUS", T("twenty") - .05, T("So") - .1); tag("EVERY DIRECTION", T("every") - .1, T("The") - .1)
    tag("CAN'T KEEP UP", T("cant") - .05, T("After") - .1, col="#ff6b6b"); tag("STILL EATING", T("still") - .1, T("Who") - .1)
    if t > T("Who"):
        q = F.back(cl((t - T("Who")) / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
        outline_text(c, "WHO WOULD YOU", 0, -60, 100, "#ffffff", 14); outline_text(c, "HAVE BET ON?", 0, 70, 115, "#ffd23f", 18); c.restore()


def title(c, t):
    q = F.back(min(1, t / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "AUSTRALIA LOST", 0, -60, 105, "#ffffff", 14); outline_text(c, "A WAR TO BIRDS", 0, 70, 115, "#ffd23f", 18); c.restore()


FILM = F.Film(SETS, actors, CAM, WORDS, END, labels, title)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet": FILM.sheet(a[2:], os.environ.get("OUT", "/tmp/emu2.png")); print("ok")
    elif a[1] == "test":
        for i in range(0, int(END * 30), 3): FILM.frame(i)
        print("all frames ok")
    elif a[1] == "sfx":
        from bro import write_wav
        write_wav(a[2], F.sfx(WORDS, END, CAM, pops=[T("twenty"), T("Three"), T("Two"), T("Ten"), T("every")], dings=[T("Who")], thuds=[T("lost"), T("jams"), T("cant")]))
    elif a[1] == "render": FILM.render("emu2", "/home/claude/emu2_v.mp4")
