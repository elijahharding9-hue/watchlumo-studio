"""This 35-Minute Flight Lands The Day Before It Takes Off, REBUILT on flyworld (rule 74/84): airport board -> Samoa beach party ->
airstrip -> over the ocean across the date line -> arrivals -> party #2 -> map room. Same voice/words as yday.py.
python3 yday2.py sheet t.. | sfx out.wav | render"""
import sys, math, json, os, random
sys.path.insert(0, "/home/claude/kit")
import flyworld as F
from flyworld import SX, ease, cl, pop, act, POSE, HERO
import says as S2
import yday as YD
import sayno as SN
from bro import bubble, H_
from fx import outline_text
from wardrobe import random_casual
import cairocffi as cairo

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/yday/words.json"))]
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
FRIENDS = [random_casual(k, 600 + i, S2.ME) for i, k in enumerate(("mom", "man", "mom", "man"))]
IDLE, UP, SHRUG, PT = POSE["IDLE"], POSE["HANDS_UP"], POSE["SHRUG"], POSE["POINT_R"]; CHEER = POSE.get("CHEER", UP)


def board(c, x, y, w, h, rows, hi=None, t=0):
    A = A_(c, 9, OL); A.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], H_("#1d1b33"))
    for k, (txt, col) in enumerate(rows):
        yy = y + 70 + k * 80
        if hi is not None and k == hi and int(t * 3) % 2 == 0: c.set_source_rgba(1, .85, .2, .25); c.rectangle(x + 10, yy - 52, w - 20, 70); c.fill()
        c.select_font_face("monospace", 0, 1); c.set_font_size(40); c.set_source_rgb(*H_(col)); c.move_to(x + 30, yy); c.show_text(txt); c.new_path()


def terminal(c, t, rows, hi=None):
    F.Q.P.wall(c, -50, -50, 1130, 1560, "paint", "#dfe6ee"); F.Q.P.floor(c, -50, 1560, 1130, 1970, "tiles", "#c9d0da")
    A = A_(c, 8, OL); A.poly([(60, 1000), (1020, 1000), (1020, 1460), (60, 1460)], H_("#8fd0ff"))
    c.save(); c.rectangle(60, 1000, 960, 460); c.clip(); c.set_source_rgb(*H_("#9aa3b5")); c.rectangle(60, 1380, 960, 80); c.fill()
    YD.plane(c, 700 + 30 * math.sin(t * .5), 1330, .45, 0); c.restore()
    for k in range(5): A.limb([(60 + 240 * k, 1000), (60 + 240 * k, 1460)], 10, H_("#5b6478"))
    board(c, 80, 470, 920, 460, rows, hi, t)
    for k in range(4): A.poly([(120 + 230 * k, 1640), (300 + 230 * k, 1640), (300 + 230 * k, 1700), (120 + 230 * k, 1700)], H_("#2a6fd6"))


def departures(c, t): terminal(c, t, [("DEPARTURES", "#ffffff"), ("APIA > PAGO PAGO", "#ffd23f"), ("DEP  TUE 12  10:00", "#7fd4ff"), ("ARR  MON 11  10:35", "#ff6b6b"), ("FLIGHT TIME 35 MIN", "#ffffff")], 3 if t > T("and") else 2)
def arrivals(c, t): terminal(c, t, [("ARRIVALS", "#ffffff"), ("PAGO PAGO", "#ffd23f"), ("TODAY: MON 11 JAN", "#ff6b6b"), ("(YESTERDAY)", "#7fd4ff"), ("WELCOME!", "#ffffff")], 2)
def party(c, t): F.loc(c, "beach", t); YD.balloons(c, t, (120, 960))
def airstrip(c, t):
    g = cairo.LinearGradient(0, 0, 0, 1500); g.add_color_stop_rgb(0, *H_("#7fd0ff")); g.add_color_stop_rgb(1, *H_("#e6f6ff")); c.set_source(g); c.rectangle(0, 0, 1080, 1500); c.fill()
    c.set_source_rgb(*H_("#7cc26a")); c.rectangle(0, 1450, 1080, 500); c.fill(); c.set_source_rgb(*H_("#6b6e85")); c.rectangle(0, 1560, 1080, 160); c.fill()
    for x in range(0, 1080, 160): c.rectangle(x + 30, 1630, 90, 18); c.set_source_rgb(1, 1, 1); c.fill()
    YD.palm(c, 120, 1470, 1.0, 0); YD.palm(c, 980, 1480, 1.2, 0)
def ocean(c, t): YD.ocean(c, t, "#8fd6ff", "#1f86d9", 300)
def maproom(c, t):
    F.Q.P.wall(c, -50, -50, 1130, 1560, "paint", "#f0e4cc"); F.Q.P.floor(c, -50, 1560, 1130, 1970, "wood", "#b9a27e")
    A = A_(c, 9, OL); A.poly([(80, 420), (1000, 420), (1000, 1000), (80, 1000)], H_("#5fb4e8"))
    c.save(); c.rectangle(80, 420, 920, 580); c.clip()
    for bx, by, r in ((180, 600, 90), (860, 560, 110), (940, 820, 70)): A.ell(bx, by, r, r * .7, H_("#8fcf6a"))
    YD.dateline(c, 540, t, 1.0); e = ease((t - T("In") - .6) / 1.6); sx = 640 - 220 * e
    A.ell(sx, 760, 46, 30, H_("#f3d79a")); outline_text(c, "SAMOA", sx, 840, 40, "#ffffff", 6); A.ell(470, 720, 34, 22, H_("#f3d79a")); outline_text(c, "AMERICAN SAMOA", 430, 680, 30, "#ffffff", 5)
    c.restore()
SETS = [departures, "beach", party, airstrip, ocean, arrivals, party, maproom]


def cal(c, x, y, s, top, big, col="#e23b3b"): YD.sign(c, x, y, s, top, big, col)


def actors(c, t, i):
    if i == 0: act(c, "man", HERO, 300, FY, SC, t, "shocked", PT, 1)
    elif i == 1:
        YD.palm(c, 860, 1560, 1.3, 0); act(c, "man", HERO, 420, FY, SC, t, "happy", UP, 1, bounce=10)
    elif i in (2, 6):
        base = T("So") if i == 6 else T("Its", 2)
        for k, x in enumerate((150, 930)): act(c, ("mom", "man")[k], FRIENDS[k + (2 if i == 6 else 0)], x, FY, SC * .85, t, "happy", CHEER, 50 + k, bounce=10, face="left" if k else "right")
        F.Q.P.table(c, 620, FY, 1.3, "#ffffff"); YD.bcake(c, 620, FY - 380, .75, t)
        if i == 6 and t > T("Second") - .2: YD.bcake(c, 860, FY - 380, .55 * pop(t, T("Second") - .2) + .001, t)
        YD.present(c, 460, FY + 20, .7, "#3fa7ff"); YD.present(c, 780, FY + 30, .6 if i == 2 or t > T("Second", 2) else .001, "#e23b3b")
        crazy = T("And") if i == 6 else 99
        act(c, "man", HERO, 330, FY, SC, t, "shocked" if crazy < t < T("Which") else "happy", (UP if t < crazy else (SHRUG if t < T("Which") else POSE.get("ONE_UP", IDLE))), 1, bounce=12 if t < crazy else 0)
        if t > T("Which") and i == 6: cal(c, 860, 900, .35, "DAY", "?", "#1d63c9")
        if t > base + .1 and t < base + 1.6: F.Q.confetti(c, 1080, 1920, t, base) if hasattr(F.Q, "confetti") else None
    elif i == 3:
        e = ease((t - T("hop")) / .6); YD.plane(c, 620, 1460, 1.0, 0)
        A = A_(c, 6, OL); A.limb([(470, 1540), (430, 1640)], 14, H_("#9aa3b5"))
        act(c, "man", HERO, 250 + 160 * e, FY - 90 * e, SC * (1 - .25 * e), t, "happy", IDLE, 1)
    elif i == 4:
        cross = T("line") - .3; u = cl((t - T("Then") - .8) / 6.5)
        YD.dateline(c, 540, t, cl((t - T("You", 2) + .3) / .4))
        YD.plane(c, 80 + 900 * u, 900 - 60 * math.sin(u * 3.1), .7, 0)
        if t > T("just"): outline_text(c, "120 KM", 540, 1250, 90 * pop(t, T("just")) + 1, "#ffffff", 10)
    elif i == 5:
        fl = cl((t - T("yesterday") + .3) / .5); num = "12" if fl < .5 else "11"
        c.save(); c.translate(820, 1180); c.scale(1, abs(1 - 2 * fl) + .02); cal(c, 0, 0, .45, "JAN", num, "#e23b3b" if fl < .5 else "#1d63c9"); c.restore()
        act(c, "man", HERO, 330, FY, SC, t, "shocked", PT, 1)
    elif i == 7:
        for k, (d, x) in enumerate((("29", 330), ("30", 540), ("31", 750))):
            y = 1300 - (170 * ease((t - T("skipped")) / .4) if d == "30" else 0); cal(c, x, y, .3, "DEC", d, "#e23b3b")
        if t > T("never") - .2: SN.xmark(c, 540, 1300 - 170, 1.1, (t - T("never") + .2) / .3)


CAMK = [(0, SX(0, 560), 1100, 1.05), (1.4, SX(0, 560), 1100, 1.08), (2.1, SX(0, 540), 730, 1.18), (T("and") - .05, SX(0, 540), 730, 1.22),
        (T("and") + .3, SX(0, 430), 770, 1.4), (T("Its") - .05, SX(0, 430), 770, 1.45),
        (T("Its") + .35, SX(1, 560), 1150, 1.0), (T("Youre") + .2, SX(1, 540), 1200, 1.08), (T("Its", 2) - .05, SX(1, 520), 1250, 1.15),
        (T("Its", 2) + .35, SX(2, 560), 1150, 1.02), (T("cake") - .2, SX(2, 600), 1350, 1.45), (T("presents") - .1, SX(2, 600), 1450, 1.5), (T("Then") - .05, SX(2, 560), 1250, 1.2),
        (T("Then") + .35, SX(3, 560), 1150, 1.0), (T("hop") + .2, SX(3, 520), 1350, 1.3), (T("American") - .05, SX(3, 600), 1350, 1.4),
        (T("American") + .4, SX(4, 560), 1000, 1.0), (T("You", 2) - .05, SX(4, 560), 1000, 1.05), (T("line") - .3, SX(4, 540), 950, 1.35), (T("and", 3) - .05, SX(4, 540), 950, 1.4),
        (T("and", 3) + .35, SX(5, 560), 1100, 1.02), (T("yesterday") - .4, SX(5, 700), 1150, 1.5), (T("So") - .05, SX(5, 720), 1150, 1.55),
        (T("So") + .35, SX(6, 560), 1150, 1.0), (T("Second") - .05, SX(6, 560), 1150, 1.05), (T("Second") + .25, SX(6, 760), 1400, 1.45), (T("Second", 2) + .2, SX(6, 700), 1550, 1.5),
        (T("And") - .05, SX(6, 600), 1450, 1.45), (T("And") + .3, SX(6, 330), FACE_Y + 60, 2.1), (T("In") - .05, SX(6, 330), FACE_Y + 60, 2.15),
        (T("In") + .4, SX(7, 560), 800, 1.35), (T("and", 4) - .05, SX(7, 560), 780, 1.4), (T("and", 4) + .3, SX(7, 540), 1250, 1.3), (T("December") + .3, SX(7, 540), 1180, 2.0), (T("Which") - .05, SX(7, 540), 1180, 2.05),
        (T("Which") + .4, SX(6, 560), 1150, 1.03), (END, SX(6, 560), 1150, 1.07)]
CAM = F.Cam(CAMK)


def labels(c, t):
    def tag(txt, t0, t1, y=330, size=64, col="#ffd23f"):
        if t0 < t < t1: F.Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("SAMOA", T("Youre") + .3, T("Its", 2) - .1, col="#ffffff"); tag("BIRTHDAY!", T("Its", 2) + .2, T("Then") - .1)
    tag("DATE LINE", T("line") - .4, T("and", 3) - .1, col="#ffffff"); tag("YESTERDAY", T("yesterday"), T("So") - .1, col="#7fd4ff")
    tag("BIRTHDAY #2", T("second") - .1, T("Second") - .1); tag("2011", T("twenty", 2) - .1, T("and", 4) - .1, col="#ffffff"); tag("NEVER HAPPENED", T("never") - .1, T("Which") - .1, col="#ff6b6b")
    if t > T("Which"):
        q = F.back(cl((t - T("Which")) / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
        outline_text(c, "WHICH DAY WOULD", 0, -60, 95, "#ffffff", 14); outline_text(c, "YOU LIVE TWICE?", 0, 70, 105, "#ffd23f", 18); c.restore()


def title(c, t):
    q = F.back(min(1, t / .3)); c.save(); c.translate(540, 240); c.scale(q, q)
    outline_text(c, "LAND THE DAY", 0, -50, 100, "#ffffff", 14); outline_text(c, "BEFORE YOU LEFT", 0, 70, 100, "#ffd23f", 18); c.restore()


FILM = F.Film(SETS, actors, CAM, WORDS, END, labels, title)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet": FILM.sheet(a[2:], os.environ.get("OUT", "/tmp/yday2.png")); print("ok")
    elif a[1] == "sfx":
        from bro import write_wav
        write_wav(a[2], F.sfx(WORDS, END, CAM, pops=[T("cake"), T("presents"), T("Second"), T("Second", 2)], dings=[T("line"), T("yesterday"), T("never")], thuds=[T("skipped")]))
    elif a[1] == "render": FILM.render("yday2", "/home/claude/yday2_v.mp4")
