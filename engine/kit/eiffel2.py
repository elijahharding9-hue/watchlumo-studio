"""A Man Sold The Eiffel Tower, REBUILT on flyworld (rule 74/84): Paris street with the tower, your scrapyard, your office,
the Hotel de Crillon suite, the police station. One camera flying between them. Same voice/words as eiffel.py.
python3 eiffel2.py sheet t.. | sfx out.wav | render"""
import sys, math, json, os, random
sys.path.insert(0, "/home/claude/kit")
import flyworld as F
from flyworld import SX, ease, cl, pop, act, POSE, HERO
import eiffel as EF
from bro import bubble, H_
from fx import outline_text
from wardrobe import random_casual
import cairocffi as cairo

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/eiffel/words.json"))]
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
CON, YOU = EF.CON, EF.YOU
DEAL = [dict(random_casual("man", 700 + i, EF.ME), top=H_(c), top2=H_("#e9dccb")) for i, c in enumerate(("#5a4a3a", "#3a4a5a"))]
IDLE, SHRUG, PT = POSE["IDLE"], POSE["SHRUG"], POSE["POINT_R"]; UP = POSE["HANDS_UP"]; ONE = POSE.get("ONE_UP", PT); NERV = POSE["NERVOUS"]
OFFER = dict(L=(20, 10, False), R=(70, 80, False)); HIDE = dict(L=(35, -83, True), R=(35, -83, True))


def haussmann(c, x0, x1, top):
    A = A_(c, 7, OL); A.poly([(x0, 1560), (x1, 1560), (x1, top), (x0, top)], H_("#efe3c8"))
    A.poly([(x0 - 15, top), (x1 + 15, top), (x1 - 30, top - 130), (x0 + 30, top - 130)], H_("#6d7b8f"))
    for wy in range(int(top) + 60, 1400, 170):
        for wx in range(int(x0) + 40, int(x1) - 60, 120):
            A.poly([(wx, wy), (wx + 70, wy), (wx + 70, wy + 110), (wx, wy + 110)], H_("#8aa0b8")); A.limb([(wx - 10, wy + 110), (wx + 80, wy + 110)], 8, H_("#2d2f45"))
    A.poly([(x0, 1400), (x1, 1400), (x1 + 20, 1460), (x0 - 20, 1460)], H_("#c0392b"))


def paris(c, t):
    g = cairo.LinearGradient(0, 0, 0, 1560); g.add_color_stop_rgb(0, *H_("#9fd3ff")); g.add_color_stop_rgb(1, *H_("#fde7c2")); c.set_source(g); c.rectangle(0, 0, 1080, 1560); c.fill()
    EF.tower(c, 540, 1500, 1.05, H_("#f6dcb8"), .0)
    haussmann(c, -40, 250, 700); haussmann(c, 830, 1120, 760)
    c.set_source_rgb(*H_("#c9b48f")); c.rectangle(0, 1560, 1080, 400); c.fill()
    A = A_(c, 7, OL); A.limb([(300, 1620), (300, 1080)], 14, H_("#2d2f45")); A.ell(300, 1060, 34, 40, H_("#ffd66b"))
    for x in (140, 930): A.ell(x, 1640, 60, 16, H_("#ffffff")); A.limb([(x, 1640), (x, 1700)], 8, H_("#2d2f45"))
    txt = "SOLD!" if t < T("and") else ("FOR SALE AGAIN" if t > T("and", 4) else None)
    if txt: EF.salesign(c, 540, 1060, .9 * (1 if t < 3.6 else pop(t, T("and", 4) + .3)) + .001, txt, t)


def scrapyard(c, t):
    EF.scrapyard(c); A = A_(c, 8, OL)
    A.poly([(760, 1660), (1040, 1660), (1040, 1380), (760, 1380)], H_("#8a6a4a")); A.poly([(740, 1380), (1060, 1380), (900, 1280)], H_("#5e4630"))
    A.poly([(820, 1480), (900, 1480), (900, 1560), (820, 1560)], H_("#ffd66b")); outline_text(c, "OFFICE", 900, 1440, 36, "#ffffff", 5)


def office(c, t):
    F.Q.P.wall(c, -50, -50, 1130, 1560, "paint", "#d9c4a0"); F.Q.P.floor(c, -50, 1560, 1130, 1970, "wood", "#8a5a2b")
    F.Q.P.window(c, 800, 900, 1.1); F.Q.P.bookshelf(c, 200, 1560, 1.2)
    A = A_(c, 8, OL); A.poly([(300, 1500), (980, 1500), (980, 1560), (300, 1560)], H_("#6b4a2b")); A.limb([(340, 1560), (340, 1760)], 20, H_("#5e3f24")); A.limb([(940, 1560), (940, 1760)], 20, H_("#5e3f24"))
    yl = 1480 - 700 * (1 - ease((t - T("and", 2) - .1) / .5))
    EF.envelope(c, 640, yl, .55)
    if t > T("Top") - .1: EF.stamp(c, 650, yl, .5, "TOP SECRET", (t - T("Top") + .1) / .25)


def hotel(c, t):
    F.Q.P.wall(c, -50, -50, 1130, 1560, "paint", "#e8d3a8"); F.Q.P.floor(c, -50, 1560, 1130, 1970, "wood", "#7a4a2a")
    A = A_(c, 8, OL)
    for x in (120, 960):
        A.poly([(x - 110, 520), (x + 110, 520), (x + 110, 1300), (x - 110, 1300)], H_("#bfe3ff"))
        for sx in (-1, 1): A.shape(lambda q, x=x, sx=sx: (q.move_to(x + sx * 130, 480), q.curve_to(x + sx * 60, 800, x + sx * 180, 1100, x + sx * 110, 1330), q.line_to(x + sx * 170, 1330), q.line_to(x + sx * 170, 480), q.close_path()), H_("#8a1f2e"))
    for x, y in ((400, 700), (680, 700)): A.poly([(x - 90, y - 110), (x + 90, y - 110), (x + 90, y + 110), (x - 90, y + 110)], H_("#c9a04a")); A.poly([(x - 70, y - 90), (x + 70, y - 90), (x + 70, y + 90), (x - 70, y + 90)], H_("#5a7a5a"))
    A.poly([(150, 1700), (930, 1700), (980, 1830), (100, 1830)], H_("#a8323c"))
    c.move_to(540, 0); c.line_to(540, 330); c.set_source_rgb(*OL); c.set_line_width(6); c.stroke(); A.ell(540, 360, 160, 36, H_("#ffd23f"))
    for k in range(7): A.ell(420 + 40 * k, 415, 12, 22, H_("#fff3b0"))
    A.poly([(430, 1560), (470, 1560), (500, 1000), (400, 1000)], H_("#6b4a2b")); A.poly([(330, 880), (610, 880), (610, 1240), (330, 1240)], H_("#fffdf2"))
    EF.tower(c, 470, 1200, .3, H_("#fffdf2"), cl((t - T("rusting") + .4) / 1.0) if t > T("At") else 0)
    if t > T("and", 3) - .1: EF.stamp(c, 470, 1060, .55, "FOR SCRAP", (t - T("and", 3) + .1) / .25)


def police(c, t):
    g = cairo.LinearGradient(0, 0, 0, 1560); g.add_color_stop_rgb(0, *H_("#aab6c8")); g.add_color_stop_rgb(1, *H_("#d8dde6")); c.set_source(g); c.rectangle(0, 0, 1080, 1560); c.fill()
    A = A_(c, 8, OL); A.poly([(380, 1560), (1100, 1560), (1100, 600), (380, 600)], H_("#8d939e"))
    A.poly([(600, 1560), (860, 1560), (860, 1180), (600, 1180)], H_("#2d4a7a")); A.poly([(560, 1020), (900, 1020), (900, 1120), (560, 1120)], H_("#ffffff")); outline_text(c, "POLICE", 730, 1095, 70, "#2d4a7a", 0)
    A.ell(730, 960, 40, 40, H_("#5fa8ff")); haussmann(c, -40, 360, 760)
    c.set_source_rgb(*H_("#b5aa98")); c.rectangle(0, 1560, 1080, 400); c.fill()


SETS = [paris, scrapyard, office, hotel, police]


def actors(c, t, i):
    if i == 0:
        if t < 3.6: act(c, "man", CON, 820, FY, SC, t, "smug", ONE, 6); EF.money(c, 900, 1400, .55)
        if t > T("and", 4): act(c, "man", CON, 820, FY, SC, t, "smug", OFFER, 6, face="left")
        if t > T("Would") - .2: act(c, "man", YOU, 250, FY, SC, t, "unsure", SHRUG, 3)
    elif i == 1: act(c, "man", YOU, 480, FY, SC, t, "happy", SHRUG, 3)
    elif i == 2: act(c, "man", YOU, 330, FY, SC, t, "shocked" if t > T("Top") else "happy", IDLE, 3)
    elif i == 3:
        if T("tells") + .3 < t < T("To") - .05: EF.puff(c, 0, 0, -1); return
        gone = T("vanishes") - .1; back_t = T("So") - .2
        con_here = (t < gone) or (t > back_t)
        cx = 780 + (400 * (1 - ease((t - back_t - .3) / .9)) if t > back_t else 0)
        if con_here: act(c, "man", CON, cx, FY, SC, t, "smug", ONE if T("plus") < t < gone else (OFFER if t < T("plus") else IDLE), 6, face="left")
        if t > back_t: A = A_(c, 7, OL); A.poly([(cx - 190, FY - 330), (cx - 60, FY - 330), (cx - 60, FY - 190), (cx - 190, FY - 190)], H_("#6b4a2b"))
        EF.puff(c, 780, FY - 350, (t - gone) / .8)
        bid = T("To")
        if bid < t < T("You", 2):
            for k, x in enumerate((560, 980)): act(c, "man", DEAL[k], x, FY - 60, SC * .8, t, "happy", UP, 20 + k, face="left" if k else "right")
        chosen = T("Youre")
        if t < T("Then", 1) + 3 and t < back_t:
            act(c, "man", YOU, 165, FY, SC, t, "happy" if t < T("Then") else "shocked", UP if chosen < t < T("You", 2) else (OFFER if T("You", 2) < t < T("plus") else IDLE), 3, face="right")
        if T("You", 2) < t < T("plus") + .5:
            e = ease((t - T("You", 2)) / .9); EF.money(c, 380 + 300 * e, 1450, .7); EF.money(c, 330 + 300 * e, 1560, .6)
        if T("little") + .02 < t < gone: EF.money(c, 930, 1280, .35 * max(.05, pop(t, T("little"))))
    elif i == 4:
        u = ease((t - T("And")) / 1.8); act(c, "man", YOU, 520 - 330 * u, FY, SC, t, "sad", HIDE, 3)


def spot(c, t):
    if T("Youre") < t < T("You", 2):
        k = cl((t - T("Youre")) / .25); c.set_source_rgba(0, 0, 0, .35 * k); c.rectangle(0, 0, 1080, 1920); c.fill()


CAMK = [(0, SX(0, 540), 1080, 1.05), (2.0, SX(0, 540), 1060, 1.1), (T("and") + .3, SX(0, 820), FACE_Y + 60, 1.8), (T("Its") - .05, SX(0, 820), FACE_Y + 60, 1.85),
        (T("Its") + .4, SX(0, 540), 1060, 1.0), (T("You") - .05, SX(0, 540), 1060, 1.04),
        (T("You") + .35, SX(1, 560), 1150, 1.02), (T("and", 2) - .3, SX(1, 500), FACE_Y + 100, 1.5), (T("and", 2) - .05, SX(1, 500), FACE_Y + 100, 1.52),
        (T("and", 2) + .3, SX(2, 560), 1300, 1.2), (T("Top") - .1, SX(2, 600), 1350, 1.3), (T("Top") + .2, SX(2, 640), 1450, 1.8), (T("At") - .05, SX(2, 640), 1450, 1.85),
        (T("At") + .35, SX(3, 560), 1150, 1.02), (T("man", 2) + .2, SX(3, 760), FACE_Y + 60, 1.7), (T("tells") - .05, SX(3, 760), FACE_Y + 60, 1.75),
        (T("tells") + .35, SX(3, 470), 1060, 2.2), (T("and", 3) + .2, SX(3, 470), 1050, 2.35), (T("To") - .05, SX(3, 470), 1050, 2.4),
        (T("To") + .35, SX(3, 560), 1200, 1.02), (T("Youre") - .05, SX(3, 560), 1200, 1.05), (T("Youre") + .25, SX(3, 190), FACE_Y + 60, 1.8), (T("You", 2) - .05, SX(3, 190), FACE_Y + 60, 1.85),
        (T("You", 2) + .3, SX(3, 520), 1350, 1.2), (T("plus") - .05, SX(3, 540), 1350, 1.25), (T("plus") + .3, SX(3, 800), FACE_Y + 60, 1.9), (T("Then") - .05, SX(3, 800), FACE_Y + 60, 1.95),
        (T("Then") + .3, SX(3, 560), 1200, 1.03), (T("And") - .05, SX(3, 560), 1200, 1.05),
        (T("And") + .35, SX(4, 560), 1150, 1.02), (T("So") - .05, SX(4, 500), 1150, 1.06),
        (T("So") + .35, SX(3, 600), 1200, 1.05), (T("and", 4) - .05, SX(3, 650), 1250, 1.12),
        (T("and", 4) + .55, SX(0, 540), 1060, 1.02), (T("Would") - .05, SX(0, 540), 1060, 1.05), (T("Would") + .3, SX(0, 540), 1120, 1.15), (END, SX(0, 540), 1120, 1.18)]
CAM = F.Cam(CAMK)


def labels(c, t):
    spot(c, t)
    if T("Its") < t < T("and", 4) + .5: c.set_source_rgba(.55, .4, .2, .16); c.rectangle(0, 0, 1080, 1920); c.fill()    # 1925: warm old-photo tint
    def tag(txt, t0, t1, y=330, size=64, col="#ffd23f"):
        if t0 < t < t1: F.Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("PARIS, 1925", T("Its") + .1, T("You") - .1, col="#ffffff"); tag("THAT'S YOU", T("You") + .3, T("and", 2) - .1)
    tag("FANCY HOTEL", T("At") + .2, T("man", 2) - .1, col="#ffffff"); tag("RUSTING...", T("rusting") - .1, T("and", 3) - .1, col="#ff6b6b")
    tag("HIGHEST BIDDER", T("highest") - .1, T("Youre") - .1); tag("YOU'RE CHOSEN!", T("Youre"), T("You", 2) - .1, col="#ffd23f")
    tag("+ A BRIBE", T("bribe") - .1, T("Then") - .1); tag("GONE", T("vanishes"), T("And") - .1, col="#ffffff")
    tag("TOO EMBARRASSED", T("embarrassed") - .1, T("So") - .1, col="#ffffff"); tag("MONTHS LATER", T("months") - .1, T("and", 4) - .1)
    if t > T("Would"):
        q = F.back(cl((t - T("Would")) / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
        outline_text(c, "WOULD YOU HAVE", 0, -60, 100, "#ffffff", 14); outline_text(c, "FALLEN FOR IT?", 0, 70, 110, "#ffd23f", 18); c.restore()


def title(c, t):
    q = F.back(min(1, t / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "HE SOLD THE", 0, -60, 105, "#ffffff", 14); outline_text(c, "EIFFEL TOWER", 0, 70, 120, "#ffd23f", 18); c.restore()


FILM = F.Film(SETS, actors, CAM, WORDS, END, labels, title)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet": FILM.sheet(a[2:], os.environ.get("OUT", "/tmp/eiffel2.png")); print("ok")
    elif a[1] == "sfx":
        from bro import write_wav
        write_wav(a[2], F.sfx(WORDS, END, CAM, pops=[T("and", 2) + .5, T("Top"), T("and", 3), T("little")], dings=[T("Youre")], thuds=[T("vanishes")]))
    elif a[1] == "render": FILM.render("eiffel2", "/home/claude/eiffel2_v.mp4")
