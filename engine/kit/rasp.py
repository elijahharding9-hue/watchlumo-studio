"""There's A Cloud In Space That Might Taste Like Raspberries (Sun 17 Jan 2027 08:00): Sagittarius B2. Came-True style.
python3 rasp.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import says as S2
import eclipse as EC
import wish as Wm
from wish import *
from fx import speedlines

WORDS = json.load(open("/home/claude/rasp/words.json")); Wm.WORDS = WORDS
def wt_(word, n=1):
    k = 0
    for ww, s, e in WORDS:
        if "".join(ch for ch in ww if ch.isalnum()) == word:
            k += 1
            if k == n: return s
    raise KeyError(word)
person, stars, SCI, sign = S2.person, EC.stars, EC.SCI, EC.sign
REST, SHR, POINT = S2.REST, S2.SHR, S2.POINT
UPA = dict(L=(118, 160, False), R=(118, 160, False)); ARMS = dict(L=(30, 60, False), R=(30, 60, False)); IDEA = dict(L=(30, 128, False), R=(42, -55, False))


def space(c, lt, top="#04051a", bot="#1a1442"): bg(c, top, bot); stars(c, lt, 1, 90, 31, ymax=1900)


def blob(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.arc(x, y, r, 0, 6.3); c.set_source(g); c.fill()


def nebula(c, x, y, s, lt, a=1.0):
    rnd = random.Random(7)
    for i in range(14):
        dx, dy, r = rnd.uniform(-380, 380) * s, rnd.uniform(-300, 300) * s, rnd.uniform(200, 380) * s
        col = ((1, .35, .6), (.7, .35, 1), (1, .5, .4))[i % 3]
        blob(c, x + dx + 15 * math.sin(lt * .6 + i), y + dy, r, col, .35 * a)


def galaxy(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.rotate(lt * .08); c.scale(s, s * .55)
    for arm in range(2):
        for i in range(160):
            t = i / 160 * 3.2; r = 40 + t * 120; a = t * 1.6 + arm * math.pi
            c.arc(math.cos(a) * r, math.sin(a) * r, 10 - 2 * t, 0, 6.3); c.set_source_rgba(.8, .85, 1, .55); c.fill()
    c.restore(); blob(c, x, y, 160 * s, (1, .9, .6), .9)


def pin(c, x, y, k):
    if k <= 0: return
    q = back(min(1, k)); c.save(); c.translate(x, y); c.scale(q, q); A = Art(c, 7, OLC)
    A.shape(lambda p: (p.move_to(0, 0), p.curve_to(-60, -70, -60, -130, 0, -130), p.curve_to(60, -130, 60, -70, 0, 0)), H_("#e23b3b")); A.ell(0, -90, 20, 20, H_("#ffffff")); c.restore()


def rocket(c, x, y, s, rot, lt):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 8, OLC)
    fl = 1 + .2 * math.sin(lt * 30); A.poly([(-40, 150), (40, 150), (0, 150 + 160 * fl)], H_("#ffb020"))
    for sx in (-1, 1): A.poly([(sx * 60, 60), (sx * 130, 170), (sx * 60, 150)], H_("#e23b3b"))
    A.shape(lambda p: (p.move_to(-65, 150), p.line_to(-65, -60), p.curve_to(-65, -160, 0, -230, 0, -230), p.curve_to(0, -230, 65, -160, 65, -60), p.line_to(65, 150), p.close_path()), H_("#ffffff"))
    A.ell(0, -40, 38, 38, H_("#7fd4ff")); c.restore()


def raspberry(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 5, OLC)
    for row, (n, yy) in enumerate(((3, -60), (4, -20), (4, 20), (3, 60), (2, 95))):
        for i in range(n): A.ell((i - (n - 1) / 2) * 40, yy, 24, 24, H_("#e0245e"))
    for a in (-.7, 0, .7): A.poly([(0, -90), (60 * math.sin(a) - 15, -130), (60 * math.sin(a) + 15, -130)], H_("#2bb55a"))
    c.restore()


def bottle(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.poly([(-110, 200), (110, 200), (110, -40), (40, -120), (40, -200), (-40, -200), (-40, -120), (-110, -40)], H_("#2f9e5e"))
    A.ell(0, 60, 65, 60, H_("#ffffff")); A.ell(-25, 50, 16, 18, H_("#1d1b33")); A.ell(25, 50, 16, 18, H_("#1d1b33"))
    for dx in (-24, 0, 24): c.rectangle(dx - 6, 105, 12, 24); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()


def helmet(c, x, fy, sc):
    hx, hy, r = x, fy - 590 * sc, 190 * sc
    c.arc(hx, hy, r, 0, 6.3); c.set_source_rgba(.75, .9, 1, .25); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(7); c.stroke()
    c.arc(hx - r * .45, hy - r * .45, r * .13, 0, 6.3); c.set_source_rgba(1, 1, 1, .8); c.fill()


def S_hook(c, lt, k):           # There's a cloud in space that might taste like raspberries.
    space(c, lt); nebula(c, 540, 1000, 1.0, lt); raspberry(c, 540, 1050, 2.2 + .08 * math.sin(lt * 5))
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "A SPACE CLOUD", 0, -60, 105, "#ffffff", 14); outline_text(c, "THAT TASTES LIKE", 0, 50, 80, "#ffffff", 12); outline_text(c, "RASPBERRIES?", 0, 160, 120, "#ff5a9f", 18); c.restore()
def S_where(c, lt, k):          # It's called Sagittarius B2, near the middle of our galaxy.
    space(c, lt); galaxy(c, 540, 1050, 1.6, lt); pin(c, 600, 1020, (lt - .6) / .3)
    return ("SAGITTARIUS B2", .1)
def S_fly(c, lt, k):            # To get there, you'd fly for twenty-seven thousand years... at the speed of light.
    space(c, lt); speedlines(c, W, H, lt, 540, 700, .35); rocket(c, 540, 1250, 1.3, 0, lt)
    yrs = int(27000 * ease(clamp(lt / 2.6))); outline_text(c, f"{yrs:,} YEARS", 540, 1750, 90, "#ffd23f", 10)
    return ("AT LIGHT SPEED", wt_("speed") - wt_("To") - .3)
def S_big(c, lt, k):            # It's so big, a beam of light takes about a hundred and fifty years to cross it.
    space(c, lt); nebula(c, 540, 1050, 1.2, lt); e = clamp(lt / 3.0)
    c.move_to(60, 1050); c.line_to(60 + 960 * e, 1050); c.set_source_rgb(1, .95, .5); c.set_line_width(12); c.stroke(); blob(c, 60 + 960 * e, 1050, 60, (1, .95, .6), .9)
    outline_text(c, f"{int(150 * e)} YEARS", 540, 1350, 80, "#ffffff", 10)
    return ("150 LIGHT-YEARS WIDE", .1)
def S_found(c, lt, k):          # And inside, scientists found ethyl formate.
    bg(c, "#e4f6ff", "#a9d8ff"); ground(c, 1900, 600); A = Art(c, 9, OLC)
    A.poly([(140, 700), (940, 700), (940, 1100), (140, 1100)], H_("#1d1b33")); nebula(c, 540, 900, .35, lt)
    person(c, "man", SCI, 760, 1920, .95, lt, "shocked", ARMS, 4); outline_text(c, "ETHYL FORMATE", 360, 1250, 60, "#1d63c9", 8)
    return ("FOUND IT", .1)
def S_flavor(c, lt, k):         # That's the same stuff that gives raspberries their flavor.
    bg(c, "#ffd6e7", "#ffb3d1"); ground(c, 1900)
    for i, (x, y) in enumerate(((300, 900), (560, 820), (800, 940), (420, 1150), (700, 1180))): raspberry(c, x, y, 1.1 * popk(lt, .1 * i) + .01)
    person(c, "kid", ME, 540, 2050, 1.0, lt, "happy", UPA, hop=8)
    return ("RASPBERRY FLAVOR", .1)
def S_yum(c, lt, k):            # Sounds delicious, right?
    space(c, lt); nebula(c, 540, 700, .9, lt); person(c, "kid", ME, 540, 2350, 1.6, lt, "smug", IDEA); helmet(c, 540, 2350, 1.6)
    return ("DELICIOUS?", .05)
def S_except(c, lt, k):         # Except they also found something else in there.
    space(c, lt, "#12041a", "#2a0f2e"); nebula(c, 540, 1000, 1.0, lt, .7)
    person(c, "kid", ME, 540, 2100, 1.05, lt, "unsure", SHR); helmet(c, 540, 2100, 1.05)
    return ("SOMETHING ELSE...", .3)
def S_poison(c, lt, k):         # Propyl cyanide... a deadly poison.
    bg(c, "#1a0a14", "#3a0f1f"); blob(c, 540, 1000, 500, (.2, 1, .4), .25); bottle(c, 540, 1050, 1.6 * popk(lt, .1) + .01)
    person(c, "kid", ME, 200, 2050, .9, lt, "scared", ARMS, shake=4)
    return ("DEADLY POISON", .6)
def S_ask(c, lt, k):            # Would you still take a bite?
    space(c, lt); nebula(c, 540, 1000, 1.0, lt); raspberry(c, 700, 1150, 1.6); bottle(c, 860, 1500, .6)
    person(c, "kid", ME, 330, 2050, 1.0, lt, "unsure", IDEA); helmet(c, 330, 2050, 1.0)
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "WOULD YOU STILL", 0, -60, 100, "#ffffff", 14); outline_text(c, "TAKE A BITE?", 0, 70, 115, "#ff5a9f", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (wt_("Its"), S_where, "push", False), (wt_("To"), S_fly, "tilt_up", False), (wt_("Its", 2), S_big, "pan_r", False),
         (wt_("And"), S_found, "push", False), (wt_("Thats"), S_flavor, "pan_l", True), (wt_("Sounds"), S_yum, "push", False), (wt_("Except"), S_except, "pull", False),
         (wt_("Propyl"), S_poison, "crash", True), (wt_("Would"), S_ask, "pull", False)]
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
        while len(tiles) % 5: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(a[2], np.vstack([np.hstack(tiles[r:r + 5]) for r in range(0, len(tiles), 5)])); sys.exit()
    f0, f1, out = int(a[1]), int(a[2]), a[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(Wm.frame(i).tobytes())
    p.stdin.close(); p.wait()
