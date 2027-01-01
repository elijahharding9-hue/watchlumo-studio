"""In 1518 A Whole City Couldn't Stop Dancing (Sun 10 Jan 2027 19:00): Strasbourg dancing plague. Came-True style.
python3 dance.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import says as S2
import bluemon as BM
import wish as Wm
from wish import *

WORDS = json.load(open("/home/claude/dance/words.json")); Wm.WORDS = WORDS
def wt_(word, n=1):
    k = 0
    for ww, s, e in WORDS:
        if "".join(ch for ch in ww if ch.isalnum()) == word:
            k += 1
            if k == n: return s
    raise KeyError(word)
person, MOM, sign = S2.person, S2.MOM, BM.sign
REST, SHR, POINT = S2.REST, S2.SHR, S2.POINT
UPA = dict(L=(118, 160, False), R=(118, 160, False)); ARMS = dict(L=(30, 60, False), R=(30, 60, False)); IDEA = dict(L=(30, 128, False), R=(42, -55, False))
TOWN = [random_casual(k, 100 + i, ME) for i, k in enumerate(("man", "mom", "kid", "man", "mom", "man", "kid", "mom"))]


def dpose(lt, i=0):
    ph = int(lt * 4 + i) % 3
    return (UPA, dict(L=(118, 160, False), R=(30, 60, False)), dict(L=(30, 60, False), R=(118, 160, False)))[ph]


def dancer(c, kind, st, x, fy, sc, lt, i=0, exp="shocked"):
    person(c, kind, st, x, fy, sc, lt, exp, dpose(lt, i), i, hop=18, lean=int(10 * math.sin(lt * 5 + i)))


def street(c, top="#ffd59a", bot="#fff0d6"):
    bg(c, top, bot); A = Art(c, 7, OLC)
    for x, w, h in ((-60, 300, 620), (240, 260, 700), (500, 300, 580), (800, 320, 660)):
        A.poly([(x, 1600), (x + w, 1600), (x + w, 1600 - h), (x, 1600 - h)], H_("#f4e6c8")); A.poly([(x - 20, 1600 - h), (x + w + 20, 1600 - h), (x + w / 2, 1600 - h - 220)], H_("#c0503a"))
        for bx in (x + 40, x + w - 40): c.move_to(bx, 1600); c.line_to(bx, 1600 - h); c.set_source_rgb(*H_("#6b4a2b")); c.set_line_width(14); c.stroke()
        c.move_to(x, 1600 - h / 2); c.line_to(x + w, 1600 - h / 2); c.move_to(x + 40, 1600 - h); c.line_to(x + w - 40, 1600 - h / 2); c.stroke()
    c.rectangle(-300, 1600, W + 600, 600); c.set_source_rgb(*H_("#b8a58a")); c.fill()
    for y in range(1640, 2000, 70):
        for x in range((y // 70 % 2) * 60, W, 120): c.rectangle(x, y, 110, 60); c.set_source_rgba(0, 0, 0, .06); c.fill()


def stage(c, lt):
    A = Art(c, 8, OLC); A.poly([(80, 1500), (1000, 1500), (1000, 1380), (80, 1380)], H_("#a8743f"))
    for x in (150, 540, 930): A.poly([(x - 15, 1500), (x + 15, 1500), (x + 15, 1700), (x - 15, 1700)], H_("#8a5a2b"))
    A.ell(220, 1290, 70, 80, H_("#e23b3b")); A.ell(220, 1290, 50, 20, H_("#f4e6c8"))
    c.save(); c.translate(860, 1260); c.rotate(-.4); A.poly([(-10, 0), (10, 0), (25, 150), (-25, 150)], H_("#ffd23f")); c.restore()
    for i in range(3): outline_text(c, "♪", 300 + 240 * i, 1150 - 60 * ((lt * 2 + i) % 1), 80, "#1d1b33", 0)


def S_hook(c, lt, k):           # In fifteen eighteen, a whole city couldn't stop dancing.
    street(c)
    for i, (x, fy, sc) in enumerate(((160, 1700, .6), (400, 1680, .6), (680, 1700, .6), (920, 1690, .6), (280, 1950, .8), (800, 1960, .8))): dancer(c, ("man", "mom", "kid")[i % 3], TOWN[i], x, fy, sc, lt, i)
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "A CITY THAT", 0, -60, 110, "#ffffff", 14); outline_text(c, "COULDN'T STOP", 0, 60, 110, "#ffd23f", 16); outline_text(c, "DANCING", 0, 180, 120, "#ff5a9f", 18); c.restore()
def S_1518(c, lt, k):           # It's summer in Strasbourg.
    street(c, "#9fd8ff", "#fff0d6"); sign(c, 540, 820, .5 * popk(lt, .1) + .001, "YEAR", "1518", "#a8743f", 150)
    return ("STRASBOURG", .1)
def S_walk(c, lt, k):           # You're walking to the market,
    street(c, "#9fd8ff", "#fff0d6"); person(c, "kid", ME, 200 + 200 * ease(k), 1950, .95, lt, "happy", REST)
    return ("THE MARKET", .1)
def S_woman(c, lt, k):          # and a woman in the street starts dancing.
    street(c, "#9fd8ff", "#fff0d6"); dancer(c, "mom", MOM, 680, 1920, 1.0, lt, 0, "tired")
    person(c, "kid", ME, 220, 1980, .9, lt, "shocked", ARMS)
    return (None, 0)
def S_nomusic(c, lt, k):        # No music. No smile.
    street(c, "#c9d6e3", "#eef2f6"); dancer(c, "mom", MOM, 540, 2350, 1.6, lt, 0, "tired")
    return ("NO MUSIC", .05)
def S_cant(c, lt, k):           # She just... can't stop. For days.
    bg(c, "#2b2a5c", "#1d1b33"); stars_ = random.Random(2)
    d = int(1 + 5 * clamp(lt / 2.5)); sign(c, 820, 800, .4, "DAY", str(d), "#1d63c9")
    dancer(c, "mom", MOM, 480, 1950, 1.05, lt, 0, "tired")
    return ("CAN'T STOP", .1)
def S_thirty(c, lt, k):         # By the end of the week, thirty more people have joined her.
    street(c); n = int(2 + 6 * clamp(lt / 2.0))
    for i in range(n): dancer(c, ("man", "mom", "kid")[i % 3], TOWN[i % 8], 120 + (i * 137) % 860, 1700 + 90 * (i % 3), .55 + .05 * (i % 3), lt, i)
    return ("+30 PEOPLE", .2)
def S_400(c, lt, k):            # A month later, it's up to four hundred.
    street(c, "#ffb48c", "#ffe3c2"); rnd = random.Random(5)
    for i in range(26): dancer(c, ("man", "mom", "kid")[i % 3], TOWN[i % 8], rnd.uniform(40, 1040), rnd.uniform(1650, 2000), .32 + .0003 * rnd.uniform(0, 400), lt, i)
    outline_text(c, f"{int(400 * ease(clamp(lt / 1.5)))}", 540, 1150, 220, "#ffffff", 16)
    return ("UP TO 400", .1)
def S_cure(c, lt, k):           # So the city leaders come up with a cure... more dancing.
    bg(c, "#f3e3c8", "#e1c9a0"); ground(c, 1900); person(c, "man", TOWN[0], 540, 1980, 1.1, lt, "smug", IDEA, 3)
    md = wt_("more") - wt_("So"); bubble(c, 560, 900, "MORE DANCING!", popk(lt, md), 70, (0, 1))
    return ("THE CURE", .1)
def S_stage(c, lt, k):          # They build a stage and hire a band.
    street(c); stage(c, lt)
    for i in range(4): dancer(c, ("man", "mom", "kid")[i % 3], TOWN[i], 200 + 230 * i, 1380, .5, lt, i)
    return ("A STAGE + A BAND", .1)
def S_worse(c, lt, k):          # It makes it worse.
    street(c, "#ff9f6b", "#ffd59a"); rnd = random.Random(8)
    for i in range(30): dancer(c, ("man", "mom", "kid")[i % 3], TOWN[i % 8], rnd.uniform(40, 1040), rnd.uniform(1650, 2050), .33, lt, i, "tired")
    return ("WORSE", .05)
def S_fall(c, lt, k):           # Dancers start collapsing in the street.
    street(c, "#c98a6a", "#e6c2a0")
    for i, x in enumerate((220, 540, 860)):
        fy = 1950 + 40 * (i % 2); person(c, ("man", "mom", "kid")[i], TOWN[i], x, fy, .8, lt, "tired", REST, i, lean=18 * (1 if i % 2 else -1))
        react(c, x, fy - 700 * .8, "dizzy", clamp((lt - .2 * i) / .3), .7)
    return ("COLLAPSING", .05)
def S_why(c, lt, k):            # And to this day, nobody knows why it happened.
    bg(c, "#2b2a5c", "#1d1b33"); ground(c, 1880, 600)
    for i in range(7): rr = random.Random(i); outline_text(c, "?", rr.uniform(120, 960), rr.uniform(600, 1400) - 30 * math.sin(lt * 2 + i), rr.uniform(90, 160), "#ffd23f", 10)
    person(c, "kid", ME, 540, 2000, 1.05, lt, "unsure", SHR)
    return ("NOBODY KNOWS", .1)
def S_ask(c, lt, k):            # What do you think caused it?
    street(c); dancer(c, "mom", MOM, 760, 1960, .9, lt, 0, "tired"); person(c, "kid", ME, 280, 1980, .95, lt, "unsure", IDEA); react(c, 360, 1200, "idea", clamp(lt / .3), .8)
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "WHAT DO YOU THINK", 0, -60, 90, "#ffffff", 14); outline_text(c, "CAUSED IT?", 0, 70, 120, "#ffd23f", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (wt_("Its"), S_1518, "pull", False), (wt_("Youre"), S_walk, "pan_r", False), (wt_("and"), S_woman, "push", False),
         (wt_("No"), S_nomusic, "pull", False), (wt_("She"), S_cant, "push", False), (wt_("By"), S_thirty, "pan_l", False), (wt_("A"), S_400, "crash", True),
         (wt_("So"), S_cure, "push", False), (wt_("They"), S_stage, "pan_r", False), (wt_("It"), S_worse, "crash", False), (wt_("Dancers"), S_fall, "pull", False),
         (wt_("And"), S_why, "push", False), (wt_("What"), S_ask, "pull", False)]
END = round(WORDS[-1][2] + .8, 2)
Wm.SHOTS, Wm.END, Wm.S_hook, Wm.S_ask, Wm.title_hook, Wm.title_ask = SHOTS, END, S_hook, S_ask, title_hook, title_ask

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sfx":
        from bro import write_wav; write_wav(a[2], Wm.make_sfx()); sys.exit()
    if a[1] == "sheet":
        tiles = []
        for j, (t0, fn, mv, fl) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END; tt = t0 + (t1 - t0) * .8
            im = cv2.resize(Wm.frame(int(tt * FPS))[:, :, :3], (270, 480)); cv2.putText(im, f"{j+1} {tt:.1f}", (8, 470), cv2.FONT_HERSHEY_SIMPLEX, .7, (0, 0, 255), 2); tiles.append(im)
        while len(tiles) % 7: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(a[2], np.vstack([np.hstack(tiles[r:r + 7]) for r in range(0, len(tiles), 7)])); sys.exit()
    f0, f1, out = int(a[1]), int(a[2]), a[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(Wm.frame(i).tobytes())
    p.stdin.close(); p.wait()
