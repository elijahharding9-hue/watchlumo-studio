"""For 24 Hours You're The Size Of An Ant (Thu 14 Jan 2027 08:00). Came-True style on wish.py's engine.
python3 ant.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import says as S2
import wish as Wm
from wish import *
from fx import speedlines

WORDS = json.load(open("/home/claude/ant/words.json")); Wm.WORDS = WORDS
def wt_(word, n=1):
    k = 0
    for ww, s, e in WORDS:
        if "".join(ch for ch in ww if ch.isalnum()) == word:
            k += 1
            if k == n: return s
    raise KeyError(word)
person = S2.person
REST, SHR, POINT = S2.REST, S2.SHR, S2.POINT
UPA = dict(L=(118, 160, False), R=(118, 160, False)); ARMS = dict(L=(30, 60, False), R=(30, 60, False)); HUG = dict(L=(35, -83, True), R=(35, -83, True))


def cat_face(c, x, y, s, lt, blink=False):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 10, OLC); col = H_("#f0a04b"); dk = H_("#c97a2e")
    for sx in (-1, 1): A.poly([(sx * 330, -120), (sx * 420, -520), (sx * 120, -330)], col); A.poly([(sx * 320, -190), (sx * 370, -430), (sx * 180, -320)], H_("#ffc9c9"))
    A.ell(0, 0, 460, 380, col)
    for sx in (-1, 1): A.ell(sx * 90, -200, 40, 110, dk)
    for sx in (-1, 1):
        if blink: c.move_to(sx * 170 - 90, -40); c.line_to(sx * 170 + 90, -40); c.set_source_rgb(*OLC); c.set_line_width(14); c.stroke()
        else: A.ell(sx * 170, -40, 95, 110, H_("#b8f26a")); A.ell(sx * 170 + 10 * math.sin(lt), -40, 22, 90, H_("#111111"))
    A.poly([(-45, 80), (45, 80), (0, 130)], H_("#ff8fa3")); c.move_to(0, 130); c.curve_to(-20, 190, -90, 190, -110, 160); c.move_to(0, 130); c.curve_to(20, 190, 90, 190, 110, 160)
    c.set_source_rgb(*OLC); c.set_line_width(12); c.stroke()
    for sy in (110, 160): c.move_to(-200, sy); c.line_to(-520, sy - 40); c.move_to(200, sy); c.line_to(520, sy - 40)
    c.set_source_rgb(*OLC); c.set_line_width(6); c.stroke(); c.restore()


def paw(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 10, OLC)
    A.ell(0, 0, 300, 230, H_("#f0a04b")); A.ell(0, 40, 140, 110, H_("#ff9fb0"))
    for dx, dy in ((-190, -140), (-65, -200), (65, -200), (190, -140)): A.ell(dx, dy, 60, 60, H_("#ff9fb0"))
    c.restore()


def crumb(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 10, OLC)
    A.poly([(-260, 120), (-300, -40), (-180, -200), (40, -230), (250, -130), (290, 60), (150, 170)], H_("#d9a05b"))
    for hx, hy, r in ((-120, -60, 30), (60, -120, 22), (130, 40, 34), (-40, 80, 20)): A.ell(hx, hy, r, r * .8, H_("#f3d09a"))
    c.restore()


def drop_big(c, x, y, r):
    c.save(); c.translate(x, y); c.scale(1, .82); c.arc(0, 0, r, math.pi, 2 * math.pi); c.line_to(r, 0); c.close_path()
    c.set_source_rgba(.6, .85, 1, .55); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(8); c.stroke()
    c.arc(-r * .45, -r * .55, r * .14, 0, 6.3); c.set_source_rgba(1, 1, 1, .8); c.fill(); c.restore()


def dust(c, lt, n=9, seed=4):
    rnd = random.Random(seed)
    for i in range(n):
        x, y, r = rnd.uniform(0, W), rnd.uniform(1350, 1850), rnd.uniform(60, 140)
        for j in range(10): a = j * .63; c.arc(x + math.cos(a) * r * .5, y + math.sin(a) * r * .35 + 6 * math.sin(lt * 2 + i), r * .45, 0, 6.3); c.set_source_rgba(.62, .6, .66, .55); c.fill()


def vacuum(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 10, OLC)
    A.poly([(-80, -900), (80, -900), (80, -200), (-80, -200)], H_("#8d93a3")); A.poly([(-420, -220), (420, -220), (460, 40), (-460, 40)], H_("#e23b3b"))
    A.poly([(-400, 0), (400, 0), (400, 60), (-400, 60)], H_("#1b1a24"))
    for i in range(8): A.ell(-350 + i * 100, 75, 22, 14, H_("#5b5e78"))
    c.restore()


def floorboards(c, top="#e9d3b0"):
    bg(c, "#f6e6c9", top); c.rectangle(-300, 1500, W + 600, 700); c.set_source_rgb(*H_("#c9a77c")); c.fill()
    for i in range(6): c.move_to(-300, 1560 + i * 80); c.line_to(W + 300, 1560 + i * 80); c.set_source_rgba(0, 0, 0, .15); c.set_line_width(4); c.stroke()


def S_hook(c, lt, k):           # For the next twenty-four hours, you're the size of an ant.
    floorboards(c); cat_face(c, 540, 900, 1.05, lt, 1.1 < lt < 1.25)
    person(c, "kid", ME, 540, 1840, .38, lt, "scared", ARMS, shake=2)
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "YOU'RE THE SIZE", 0, -60, 100, "#ffffff", 14); outline_text(c, "OF AN ANT", 0, 70, 125, "#ffd23f", 18); c.restore()
def S_bed(c, lt, k):            # You wake up, and your bed is a mountain.
    bg(c, "#bfe3ff", "#eaf6ff"); A = Art(c, 10, OLC)
    A.shape(lambda q: (q.move_to(-200, 2100), q.curve_to(100, 900, 300, 800, 480, 1100), q.curve_to(650, 700, 900, 650, 1300, 1200), q.line_to(1300, 2100), q.close_path()), H_("#3fa7ff"))
    A.shape(lambda q: (q.move_to(-200, 2100), q.curve_to(150, 1400, 450, 1300, 700, 1600), q.curve_to(900, 1400, 1100, 1450, 1300, 1700), q.line_to(1300, 2100), q.close_path()), H_("#2b87d9"))
    person(c, "kid", ME, 480, 1110, .3, lt, "shocked", UPA)
    return ("A MOUNTAIN", .2)
def S_climb(c, lt, k):          # You climb down the blanket like a cliff.
    bg(c, "#8fc7ff", "#dff0ff"); A = Art(c, 10, OLC); A.poly([(-300, -300), (560, -300), (600, 2200), (-300, 2200)], H_("#3fa7ff"))
    for i in range(8): c.move_to(-300, -100 + i * 300); c.curve_to(100, 0 + i * 300, 300, -150 + i * 300, 580, -60 + i * 300); c.set_source_rgba(0, 0, 0, .12); c.set_line_width(10); c.stroke()
    person(c, "kid", ME, 420, 1350 + 180 * ease(k), .8, lt, "scared", UPA)
    return ("LIKE A CLIFF", .1)
def S_crumb(c, lt, k):          # A crumb of toast is a whole breakfast.
    floorboards(c); crumb(c, 620, 1480, 1.3); person(c, "kid", ME, 300, 1880, .7, lt, "happy", HUG, hop=8)
    return ("BREAKFAST", .1)
def S_drop(c, lt, k):           # You try to drink from a drop of water, and it swallows your head.
    floorboards(c); sw = wt_("swallows") - wt_("You", 3); e = ease(clamp((lt - sw) / .3))
    person(c, "kid", ME, 540, 2000, 1.05, lt, "shocked" if e > 0 else "happy", ARMS if e > 0 else REST, shake=3 if e > 0 else 0)
    drop_big(c, 760 - 220 * e, 1520 - 150 * e, 260 + 60 * e)
    return ("GULP", .3)
def S_shake(c, lt, k):          # Then the floor shakes. Boom. Boom.
    floorboards(c); b1, b2 = wt_("Boom") - wt_("Then"), wt_("Boom", 2) - wt_("Then")
    for bt in (b1, b2):
        kk = (lt - bt) / .4
        if 0 < kk < 1: c.arc(540, 1700, 200 + 500 * kk, 0, 6.3); c.set_source_rgba(0, 0, 0, .25 * (1 - kk)); c.set_line_width(14); c.stroke()
    paw(c, 540, 700 + 250 * ease(clamp(lt / 1.5)), 1.4)
    person(c, "kid", ME, 540, 1900, .7, lt, "scared", ARMS, shake=6 if lt > b1 else 2)
    return ("BOOM", b1)
def S_cat(c, lt, k):            # It's your cat... and to you, it's a dinosaur.
    bg(c, "#ffd59a", "#ff9f43"); cat_face(c, 540, 950, 1.25, lt); person(c, "kid", ME, 300, 1950, .45, lt, "scared", ARMS, shake=4)
    return ("A DINOSAUR", wt_("dinosaur") - wt_("Its") - .3)
def S_sofa(c, lt, k):           # You run under the sofa and hide in the dust.
    bg(c, "#2b2340", "#4a3d63"); c.rectangle(-300, -300, W + 600, 700); c.set_source_rgb(*H_("#7b5cff")); c.fill()
    for x in (60, 1020): c.rectangle(x - 40, 400, 80, 400); c.set_source_rgb(*H_("#5a3fd1")); c.fill()
    dust(c, lt); person(c, "kid", ME, 300 + 240 * ease(clamp(lt / .8)), 1880, .8, lt, "scared", ARMS)
    return ("HIDE!", .1)
def S_safe(c, lt, k):           # And just when it's safe...
    bg(c, "#2b2340", "#4a3d63"); c.rectangle(-300, -300, W + 600, 700); c.set_source_rgb(*H_("#7b5cff")); c.fill(); dust(c, lt, 7, 9)
    person(c, "kid", ME, 540, 2150, 1.2, lt, "happy", SHR)
    return (None, 0)
def S_vac(c, lt, k):            # you hear it. The vacuum cleaner.
    bg(c, "#f6e6c9", "#e9d3b0"); speedlines(c, W, H, lt, 540, 1300, .35); vacuum(c, 540, 1000 + 250 * ease(k), 1.0 + .5 * ease(k), lt)
    person(c, "kid", ME, 540, 1960, .7, lt, "scared", ARMS, shake=5)
    return ("VACUUM!", .5)
def S_ask(c, lt, k):            # How would you survive?
    floorboards(c); vacuum(c, 540, 1150, 1.4, lt); person(c, "kid", ME, 540, 1960, .7, lt, "scared", ARMS, shake=4)
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "HOW WOULD YOU", 0, -60, 100, "#ffffff", 14); outline_text(c, "SURVIVE?", 0, 75, 135, "#ffd23f", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (wt_("You"), S_bed, "tilt_up", False), (wt_("You", 2), S_climb, "tilt_down", False), (wt_("A"), S_crumb, "push", False),
         (wt_("You", 3), S_drop, "pan_r", False), (wt_("Then"), S_shake, "crash", False), (wt_("Its"), S_cat, "push", True), (wt_("You", 4), S_sofa, "pan_l", False),
         (wt_("And"), S_safe, "pull", False), (wt_("hear") - .15, S_vac, "crash", True), (wt_("How"), S_ask, "push", False)]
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
        while len(tiles) % 6: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(a[2], np.vstack([np.hstack(tiles[r:r + 6]) for r in range(0, len(tiles), 6)])); sys.exit()
    f0, f1, out = int(a[1]), int(a[2]), a[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(Wm.frame(i).tobytes())
    p.stdin.close(); p.wait()
