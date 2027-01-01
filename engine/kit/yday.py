"""You Can Land The Day Before You Took Off (Mon 11 Jan 2027 08:00): Samoa -> American Samoa. Came-True style on wish.py's engine.
python3 yday.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import says as S2
import eclipse as EC
import wish as Wm
from wish import *

WORDS = json.load(open("/home/claude/yday/words.json")); Wm.WORDS = WORDS
def wt_(word, n=1):
    k = 0
    for ww, s, e in WORDS:
        if "".join(ch for ch in ww if ch.isalnum()) == word:
            k += 1
            if k == n: return s
    raise KeyError(word)
person, sign, palm = S2.person, EC.sign, EC.palm
REST, SHR, POINT = S2.REST, S2.SHR, S2.POINT
UPA = dict(L=(118, 160, False), R=(118, 160, False)); ARMS = dict(L=(30, 60, False), R=(30, 60, False)); IDEA = dict(L=(30, 128, False), R=(42, -55, False))


def ocean(c, lt, top="#8fd6ff", bot="#1f86d9", y0=0):
    bg(c, top, bot)
    for i in range(14):
        yy = y0 + 200 + i * 130; xo = (lt * 60 + i * 97) % 240
        for x in range(-240, W + 240, 240):
            c.move_to(x + xo, yy); c.curve_to(x + xo + 40, yy - 18, x + xo + 80, yy - 18, x + xo + 120, yy); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(6); c.stroke()


def island(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.ell(0, 0, 330, 90, H_("#f3d79a")); c.restore(); palm(c, x - 60 * s, y, .8 * s, 0); palm(c, x + 90 * s, y + 10 * s, .65 * s, 0)


def plane(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 8, OLC)
    A.poly([(-40, 0), (60, 0), (-60, 170), (-110, 170)], H_("#d9dfe8")); A.poly([(-200, -10), (-150, -10), (-215, -120), (-250, -120)], H_("#e23b3b"))
    A.shape(lambda q: (q.move_to(-260, -30), q.line_to(170, -40), q.curve_to(260, -35, 260, 35, 170, 30), q.line_to(-260, 25), q.close_path()), H_("#ffffff"))
    for wx in range(-160, 150, 55): A.ell(wx, -8, 14, 14, H_("#7fd4ff"))
    A.poly([(-30, -10), (60, -10), (-40, -140), (-90, -140)], H_("#c9d1dc")); c.restore()


def bcake(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.ell(0, 120, 220, 45, H_("#ffffff")); A.poly([(-180, 110), (180, 110), (180, -40), (-180, -40)], H_("#f7a8c8")); A.ell(0, -40, 180, 40, H_("#ffd1e3"))
    for i, cx in enumerate((-90, 0, 90)):
        A.poly([(cx - 12, -50), (cx + 12, -50), (cx + 12, -150), (cx - 12, -150)], H_("#7fd4ff"))
        fl = 1 + .15 * math.sin(lt * 14 + i); A.ell(cx, -180, 16 * fl, 28 * fl, H_("#ffb020"))
    c.restore()


def present(c, x, y, s, col):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC)
    A.poly([(-90, 0), (90, 0), (90, -150), (-90, -150)], H_(col)); A.poly([(-15, 0), (15, 0), (15, -150), (-15, -150)], H_("#ffd23f"))
    for sx in (-1, 1): A.shape(lambda q, sx=sx: (q.move_to(0, -150), q.curve_to(sx * 60, -230, sx * 100, -160, 0, -150)), H_("#ffd23f"))
    c.restore()


def balloons(c, lt, xs=(150, 930)):
    for i, x in enumerate(xs):
        y = 900 + 30 * math.sin(lt * 2 + i); A = Art(c, 7, OLC)
        c.move_to(x, y + 110); c.curve_to(x - 20, y + 250, x + 20, y + 350, x, y + 480); c.set_source_rgb(*OLC); c.set_line_width(4); c.stroke()
        A.ell(x, y, 85, 105, H_(("#e23b3b", "#3fa7ff", "#2bb55a")[i % 3]))


def dateline(c, x, lt, a=1.0):
    c.set_dash([40, 26], -lt * 120); c.move_to(x, -100); c.line_to(x, H + 100); c.set_source_rgba(1, .95, .3, a); c.set_line_width(14); c.stroke(); c.set_dash([])


def S_hook(c, lt, k):           # You can take off on your birthday, fly for thirty-five minutes... and land the day before your birthday.
    bg(c, "#7fd0ff", "#d8f1ff"); balloons(c, lt, (120, 960))
    sign(c, 290, 1060, .55, "TAKE OFF", "12", "#e23b3b"); sign(c, 790, 1060, .55, "LAND", "11", "#1d63c9")
    plane(c, 540, 700 - 40 * math.sin(lt * 1.5), .75, -.08)
    person(c, "kid", ME, 540, 2000, 1.0, lt, "shocked", ARMS)
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "LAND THE DAY", 0, -60, 105, "#ffffff", 14); outline_text(c, "BEFORE YOU LEFT", 0, 70, 105, "#ffd23f", 18); c.restore()
def S_hook2(c, lt, k):         # ...and land the day before your birthday.
    ocean(c, lt, "#ffd9a8", "#2a8fe0"); island(c, 540, 1550, 2.2, lt)
    e = ease(k); plane(c, 900 - 560 * e, 900 + 480 * e, .7, .18 * (1 - e))
    sign(c, 250, 820, .42 * popk(lt, .2) + .001, "LAND", "11", "#1d63c9")
    return ("THE DAY BEFORE", .1)
def S_samoa(c, lt, k):          # It's real. You're on an island called Samoa.
    ocean(c, lt); island(c, 540, 1250, 1.5, lt)
    person(c, "kid", ME, 470, 1330, .6, lt, "happy", UPA, hop=8)
    return ("SAMOA", .3)
def S_bday(c, lt, k):           # It's your birthday, there's cake, you get your presents.
    bg(c, "#ffe3f0", "#ffb3d1"); balloons(c, lt); ground(c, 1900); bcake(c, 700, 1450, 1.0, lt)
    present(c, 880, 1780, .8, "#3fa7ff"); present(c, 560, 1800, .7, "#2bb55a")
    person(c, "kid", ME, 280, 1960, .95, lt, "happy", UPA, hop=10); confetti(c, W, H, lt, 0)
    return ("BIRTHDAY!", .05)
def S_fly(c, lt, k):            # Then you hop on a tiny plane to American Samoa, just one hundred and twenty kilometres away.
    ocean(c, lt, "#a8e0ff", "#2a8fe0"); island(c, 200, 1500, .8, lt); island(c, 880, 1550, .8, lt)
    e = ease(k); px = 200 + 680 * e; py = 1250 - 330 * math.sin(e * math.pi)
    c.set_dash([18, 18]); c.move_to(200, 1250)
    for i in range(1, 41): t = i / 40; c.line_to(200 + 680 * t, 1250 - 330 * math.sin(t * math.pi))
    c.set_source_rgba(1, 1, 1, .9); c.set_line_width(8); c.stroke(); c.set_dash([])
    plane(c, px, py, .4, -math.cos(e * math.pi) * .35)
    outline_text(c, "SAMOA", 200, 1680, 52, "#ffffff", 8); outline_text(c, "AMERICAN SAMOA", 820, 1730, 48, "#ffffff", 8)
    return ("120 KM AWAY", .3)
def S_line(c, lt, k):           # You cross an invisible line in the ocean...
    ocean(c, lt, "#7fc4f5", "#1b6fc0"); dateline(c, 540, lt, clamp(lt / .4))
    plane(c, 160 + 760 * ease(k), 1000, .85, 0)
    return ("DATE LINE", .3)
def S_land(c, lt, k):           # and when you land, it's yesterday.
    bg(c, "#8fd6ff", "#dff3ff"); ground(c, 1900)
    fl = clamp((lt - .5) / .5); num = "12" if fl < .5 else "11"; c.save(); c.translate(760, 1080); c.scale(1, abs(1 - 2 * fl) + .02); sign(c, 0, 0, .6, "JAN", num, "#e23b3b" if fl < .5 else "#1d63c9"); c.restore()
    person(c, "kid", ME, 300, 1960, .95, lt, "shocked", ARMS)
    return ("YESTERDAY", .6)
def S_second(c, lt, k):         # So you get a second birthday.
    bg(c, "#fff6c4", "#ffd84a"); balloons(c, lt); ground(c, 1900); confetti(c, W, H, lt, 0)
    person(c, "kid", ME, 540, 2000, 1.2, lt, "happy", UPA, hop=18)
    return ("BIRTHDAY #2", .05)
def S_cakes(c, lt, k):          # Second cake. Second presents, if you're lucky.
    bg(c, "#ffe3f0", "#ffb3d1"); ground(c, 1900); bcake(c, 330, 1400, .8, lt); bcake(c, 760, 1400, .8 * popk(lt, .1) + .001, lt)
    present(c, 420, 1830, .8, "#3fa7ff"); present(c, 700, 1830, .8 * popk(lt, 1.0) + .001, "#e23b3b")
    person(c, "kid", ME, 150, 2050, .9, lt, "smug", IDEA)
    return ("SECOND CAKE", .05)
def S_crazy(c, lt, k):          # And here's the crazy part.
    bg(c, "#ffb48c", "#e2534a"); ground(c, 1850)
    person(c, "kid", ME, 540, 2350, 1.6, lt, "shocked", ARMS, shake=3)
    return ("THE CRAZY PART", .05)
def S_2011(c, lt, k):           # In twenty eleven, Samoa jumped over that line,
    ocean(c, lt, "#7fc4f5", "#1b6fc0"); dateline(c, 540, lt)
    e = ease(clamp((lt - .4) / 1.2)); island(c, 760 - 480 * e, 1350, 1.0, lt); outline_text(c, "SAMOA", 760 - 480 * e, 1560, 60, "#ffffff", 8)
    sign(c, 540, 820, .5 * popk(lt, .1) + .001, "YEAR", "2011", "#1d63c9")
    return (None, 0)
def S_skip(c, lt, k):           # and the whole country skipped a day.
    bg(c, "#e4f6ff", "#a9d8ff"); ground(c, 1900)
    for i, (d, x) in enumerate((("29", 200), ("30", 540), ("31", 880))):
        y = 1050 - (140 * ease(clamp((lt - .5) / .4)) if d == "30" else 0); sign(c, x, y, .45, "DEC", d, "#e23b3b")
    e = ease(clamp((lt - .5) / .4)); c.save(); c.translate(540, 1050 - 140 * e); c.rotate(.2 * e); c.restore()
    person(c, "kid", ME, 540, 2100, .95, lt, "unsure", SHR)
    return ("SKIPPED A DAY", .05)
def S_never(c, lt, k):          # December thirtieth just... never happened.
    bg(c, "#2b2a5c", "#1d1b33"); ground(c, 1880, 600); sign(c, 540, 900, .8, "DEC", "30", "#e23b3b"); SN_x(c, 540, 900, 1.5, (lt - .6) / .3)
    person(c, "kid", ME, 540, 2150, 1.05, lt, "shocked", ARMS)
    return ("NEVER HAPPENED", .6)
def SN_x(c, x, y, s, k):
    if k <= 0: return
    q = back(min(1, k)); c.save(); c.translate(x, y); c.scale(s * q, s * q); c.set_line_cap(1)
    for col, wd in (((.1, .08, .2), 46), (H_("#e23b3b"), 30)):
        c.set_source_rgb(*col); c.set_line_width(wd); c.move_to(-90, -90); c.line_to(90, 90); c.move_to(90, -90); c.line_to(-90, 90); c.stroke()
    c.restore()
def S_ask(c, lt, k):            # Which day would you want to live twice?
    bg(c, "#7fd0ff", "#d8f1ff"); balloons(c, lt, (120, 960)); ground(c, 1900)
    sign(c, 300, 1000, .4, "DAY", "?", "#e23b3b"); sign(c, 780, 1000, .4, "AGAIN", "?", "#1d63c9")
    person(c, "kid", ME, 540, 2000, 1.05, lt, "happy", IDEA); react(c, 700, 1180, "idea", clamp(lt / .3), 1.0)
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "WHICH DAY WOULD", 0, -60, 95, "#ffffff", 14); outline_text(c, "YOU LIVE TWICE?", 0, 70, 105, "#ffd23f", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (wt_("and"), S_hook2, "tilt_down", False), (wt_("Its"), S_samoa, "pull", False), (wt_("Its", 2), S_bday, "push", False), (wt_("Then"), S_fly, "pan_r", False),
         (wt_("You", 2), S_line, "push", False), (wt_("and", 3), S_land, "tilt_up", True), (wt_("So"), S_second, "crash", False), (wt_("Second"), S_cakes, "pan_l", False),
         (wt_("And"), S_crazy, "crash", True), (wt_("In"), S_2011, "pull", False), (wt_("and", 4), S_skip, "push", False), (wt_("December"), S_never, "crash", False),
         (wt_("Which"), S_ask, "pull", False)]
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
