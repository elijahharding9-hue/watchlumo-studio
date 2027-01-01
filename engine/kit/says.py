"""Everything You Say Comes True for 24 Hours (Fri 8 Jan 2027 19:00). Came-True style on wish.py's engine.
python3 says.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import wish as Wm
from wish import *
import animals as AN

WORDS = json.load(open("/home/claude/says/words.json")); Wm.WORDS = WORDS
def w(i): return WORDS[i][1]
MOM = random_casual("mom", 12, ME); TEACH = random_casual("man", 21, ME); BRO = random_casual("kid", 33, ME)
DOG = dict(coat="#c98a4a", patch="#f4e1c1", size=1.5)
POINT = dict(L=(6, 4, False), R=(82, 88, False)); REST = dict(L=(6, 4, False), R=(6, 4, False)); SHR = dict(L=(30, 128, False), R=(30, 128, False))


def person(c, kind, st, x, fy, sc, lt, exp, pose=REST, seed=0, **kw):
    shadow(c, x, fy, 130 * sc); actor(c, kind, st, x, fy, sc, [(0, dict(exp=exp, pose=pose, **kw))], lt, seed)


def pizza(c, x, y, s, lt, steam=True):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.ell(0, 0, 130, 130, H_("#e9a95a")); A.ell(0, 0, 108, 108, H_("#ffcf4a"), ol=False)
    for (px, py) in ((-45, -40), (40, -50), (0, 20), (-55, 45), (55, 35)): A.ell(px, py, 22, 22, H_("#d8232f"))
    if steam:
        c.set_source_rgba(1, 1, 1, .7); c.set_line_width(10); c.set_line_cap(1)
        for i in (-50, 0, 50):
            c.move_to(i, -150); c.curve_to(i + 25, -190 - 10 * math.sin(lt * 5 + i), i - 25, -230, i, -270); c.stroke()
    c.restore()


def postcard(c, x, y, s):
    c.save(); c.translate(x, y); c.rotate(-.08); c.scale(s, s); A = Art(c, 7, OLC)
    A.poly([(-150, -100), (150, -100), (150, 100), (-150, 100)], H_("#fff6e0"))
    c.rectangle(-140, -90, 280, 110); c.set_source_rgb(*H_("#6fd3ff")); c.fill(); c.rectangle(-140, 20, 280, 30); c.set_source_rgb(*H_("#ffd98a")); c.fill()
    c.set_source_rgb(*H_("#ffd23f")); c.arc(90, -50, 28, 0, 6.3); c.fill()
    A.limb([(-60, 50), (-50, -40)], 12, H_("#7a5638")); A.ell(-50, -50, 60, 22, H_("#35a36a"))
    outline_text(c, "WISH YOU WERE HERE", 0, 85, 24, "#1d1b33", 0); c.restore()


def zipper(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgb(*H_("#2a2d3a")); c.set_line_width(8); c.move_to(-60, 0); c.line_to(60, 0); c.stroke()
    c.set_line_width(5)
    for i in range(-55, 60, 14): c.move_to(i, -10); c.line_to(i, 10); c.stroke()
    c.rectangle(55, -14, 22, 28); c.set_source_rgb(*H_("#9aa0aa")); c.fill(); c.restore()


def tape(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    for r in (-.35, .35):
        c.save(); c.rotate(r); c.rectangle(-95, -22, 190, 44); c.set_source_rgba(.85, .85, .8, .95); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(5); c.stroke(); c.restore()
    c.restore()


def head_of(x, fy, sc): return x, fy - 540 * sc           # approximate mouth height on the came-true kid


def S_hook(c, lt, k):           # For the next twenty-four hours, everything you say comes true.
    bg(c, "#7b5cff", "#3a2f6b"); floaters(c, lt, (1, 1, .8), 14, 2, .22); ground(c, 1880, 560)
    P.bed(c, 640, 1880, 1.5); magic(c, 620, 1250, lt, 0, 12, 320)
    u = ease(clamp(lt / .6)); pizza(c, 640, 700 + 520 * u, 1.1, lt, u > .9)
    person(c, "kid", ME, 250, 1900, 1.05, lt, "shocked", dict(L=(118, 160, False), R=(118, 160, False)))
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "EVERYTHING YOU SAY", 0, -60, 84, "#ffffff", 14); outline_text(c, "COMES TRUE", 0, 60, 120, "#ffd23f", 18); c.restore()
def S_test(c, lt, k):           # You test it.
    bg(c, "#fff8c4", "#ffd84a"); ground(c, 1820)
    person(c, "kid", ME, 540, 2050, 1.5, lt, "smug", dict(L=(30, 128, False), R=(42, -55, False)), lean=4); react(c, 760, 700, "idea", popk(lt, .1), 1.3)
    return ("TEST IT", .05)
def S_pizza(c, lt, k):          # You say, "I wish I had a pizza," and one lands on your bed, still hot.
    bg(c, "#e4f6ff", "#a9e2ff"); ground(c, 1880, 600); P.bed(c, 680, 1880, 1.5)
    d = w(22) - w(14); u = ease(clamp((lt - d) / .45))
    person(c, "kid", ME, 250, 1900, 1.05, lt, "shocked" if lt > d + .4 else "happy", WISH if lt < d else dict(L=(118, 160, False), R=(118, 160, False)))
    if lt < d + .3: bubble(c, 420, 900, "I wish I had a PIZZA", (lt - .1) / .4, 56, (0, 1))
    if lt > d: magic(c, 680, 1300, lt, d, 10, 260); pizza(c, 680, 500 + 800 * u, 1.0, lt, u > .95)
    return ("PIZZA", d + .3)
def S_mom(c, lt, k):            # You tell your mom she deserves a holiday...
    bg(c, "#ffe7c2", "#ffd59a"); ground(c, 1880, 600)
    person(c, "mom", MOM, 700, 1900, 1.05, lt, "happy", REST, 3)
    person(c, "kid", ME, 280, 1900, .95, lt, "happy", POINT)
    bubble(c, 380, 880, "You deserve a HOLIDAY!", (lt - .1) / .4, 54, (0, 1))
    return (None, 0)
def S_gone(c, lt, k):           # and she's gone. Just a postcard on the fridge.
    bg(c, "#ffe7c2", "#ffd59a"); ground(c, 1880, 600); P.fridge(c, 640, 1880, 1.9)
    magic(c, 300, 1400, lt, 0, 12, 240); postcard(c, 640, 1020, 1.2 * popk(lt, .35) + .01)
    return ("GONE", .05)
def S_bro(c, lt, k):            # Your little brother won't stop talking,
    bg(c, "#efe8ff", "#c9b8ff"); ground(c, 1880)
    person(c, "kid", BRO, 540, 1900, .9, lt, "happy", SHR, 7, hop=12)
    for i in range(6):
        q = popk(lt, .1 + .15 * i)
        if q > .02: bubble(c, 250 + (i % 3) * 290, 650 + (i // 3) * 250 + 10 * math.sin(lt * 6 + i), "BLAH", q, 48, (0, 1))
    return ("NON STOP", .1)
def S_mutter(c, lt, k):         # so you mutter, "I wish you'd be quiet"...
    bg(c, "#2b2a5c", "#5b3f9e"); ground(c, 1820)
    person(c, "kid", ME, 540, 2050, 1.5, lt, "unsure", WISH)
    bubble(c, 540, 700, "I wish you'd be quiet...", (lt - .1) / .4, 52, (0, 1))
    return (None, 0)
def S_silent(c, lt, k):         # and he can't make a sound.
    bg(c, "#efe8ff", "#c9b8ff"); ground(c, 1880)
    person(c, "kid", BRO, 540, 2150, 1.45, lt, "shocked", dict(L=(30, 60, False), R=(30, 60, False)), 7, shake=3)
    mx, my = head_of(540, 2150, 1.45); zipper(c, mx, my + 25, 1.6 * popk(lt, .15) + .01)
    return ("SILENT", .1)
def S_teacher(c, lt, k):        # Then your teacher asks why your homework is late.
    bg(c, "#d8f5e3", "#9fe0b8"); ground(c, 1880, 600)
    person(c, "man", TEACH, 720, 1900, 1.0, lt, "smug", dict(L=(6, 4, False), R=(40, 120, False)), 5)
    person(c, "kid", ME, 280, 1900, .95, lt, "scared", REST, shake=1.5)
    bubble(c, 700, 800, "HOMEWORK?", (lt - .15) / .35, 66, (1, 1))
    return ("LATE HOMEWORK", .1)
def S_panic(c, lt, k):          # You panic and say, "The dog ate it."
    bg(c, "#ffb48c", "#e2534a"); ground(c, 1820)
    person(c, "kid", ME, 540, 2050, 1.5, lt, "scared", SHR, shake=3)
    bubble(c, 540, 700, "The DOG ate it!", (lt - w(80) + w(76)) / .3, 70, (0, 1))
    return (None, 0)
def S_dog(c, lt, k):            # And suddenly... you have a dog.
    bg(c, "#d8f5e3", "#9fe0b8"); ground(c, 1880, 600)
    person(c, "kid", ME, 250, 1900, .95, lt, "shocked", dict(L=(118, 160, False), R=(118, 160, False)))
    q = popk(lt, .45); magic(c, 700, 1600, lt, .35, 12, 280)
    if q > .02: c.save(); c.translate(700, 1880); c.scale(q, q); c.translate(-700, -1880); AN.dog(c, DOG, (700, 1880), "happy"); c.restore()
    return ("A DOG?!", .5)
def S_hungry(c, lt, k):         # And he's still hungry.
    bg(c, "#fff8c4", "#ffd84a"); ground(c, 1880, 600)
    AN.dog(c, DOG, (640, 1880), "happy"); rnd = random.Random(4)
    for i in range(7):
        ph = (lt * 1.3 + rnd.random()) % 1; paper(c, 760 + 300 * ph * rnd.uniform(-1, 1), 1500 - 500 * ph, .45, ph * 6)
    person(c, "kid", ME, 230, 1900, .9, lt, "shocked", dict(L=(30, 60, False), R=(30, 60, False)))
    return ("STILL HUNGRY", .1)
def S_stop(c, lt, k):           # So you stop talking. All day. Not one word.
    bg(c, "#2b2a5c", "#1d1b33"); ground(c, 1850)
    person(c, "kid", ME, 540, 2150, 1.45, lt, "unsure", REST)
    mx, my = head_of(540, 2150, 1.45); tape(c, mx, my + 60, 1.1 * popk(lt, .2) + .01)
    P.wall_clock(c, 540, 520, 1.6, int(8 + lt * 3) % 12, int(lt * 180) % 60)
    return ("NOT ONE WORD", .1)
def S_friend(c, lt, k):         # Then your best friend asks, "Are you okay?"
    bg(c, "#e4f6ff", "#a9e2ff"); ground(c, 1880, 600)
    person(c, "kid", KYLE, 740, 1900, 1.0, lt, "unsure", SHR, 5)
    person(c, "kid", ME, 300, 1900, 1.0, lt, "scared", REST, shake=1.5)
    mx, my = head_of(300, 1900, 1.0); tape(c, mx, my + 40, .75)
    bubble(c, 720, 820, "Are you okay?", (lt - w(108) + w(103)) / .3, 60, (1, 1))
    return ("BEST FRIEND", .05)
def S_ask(c, lt, k):            # What do you say?
    bg(c, "#fff8c4", "#ffd84a"); ground(c, 1900)
    for i, tx in enumerate(("...", "I'M FINE", "HELP")):
        q = popk(lt, .1 + .15 * i)
        if q > .02: bubble(c, 200 + i * 340, 1150 - (i % 2) * 120, tx, q, 60, (0, 1))
    person(c, "kid", ME, 540, 1900, 1.15, lt, "scared", SHR)
    mx, my = head_of(540, 1900, 1.15); tape(c, mx, my + 45, .85)
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 360); c.scale(q, q)
    outline_text(c, "WHAT DO", 0, -70, 110, "#ffffff", 14); outline_text(c, "YOU SAY?", 0, 75, 140, "#ffd23f", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (w(11), S_test, "push", False), (w(14), S_pizza, "pan_r", True), (w(30), S_mom, "push", False),
         (w(38), S_gone, "pull", True), (w(47), S_bro, "pan_l", False), (w(53), S_mutter, "push", False), (w(61), S_silent, "crash", True),
         (w(67), S_teacher, "pan_r", False), (w(76), S_panic, "push", True), (w(84), S_dog, "pull", True), (w(90), S_hungry, "pan_l", False),
         (w(94), S_stop, "tilt_up", False), (w(103), S_friend, "push", False), (w(111), S_ask, "pull", False)]
END = round(WORDS[-1][2] + .6, 2)
Wm.SHOTS, Wm.END, Wm.S_hook, Wm.S_ask, Wm.title_hook, Wm.title_ask = SHOTS, END, S_hook, S_ask, title_hook, title_ask

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sfx":
        from bro import write_wav; write_wav(a[2], Wm.make_sfx()); sys.exit()
    if a[1] == "sheet":
        tiles = []
        for j, (t0, fn, mv, fl) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END; tt = t0 + (t1 - t0) * .75
            im = cv2.resize(Wm.frame(int(tt * FPS))[:, :, :3], (270, 480)); cv2.putText(im, f"{j+1} {tt:.1f}", (8, 470), cv2.FONT_HERSHEY_SIMPLEX, .7, (0, 0, 255), 2); tiles.append(im)
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(a[2], np.vstack([np.hstack(tiles[r:r + 8]) for r in range(0, len(tiles), 8)])); sys.exit()
    f0, f1, out = int(a[1]), int(a[2]), a[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(Wm.frame(i).tobytes())
    p.stdin.close(); p.wait()
