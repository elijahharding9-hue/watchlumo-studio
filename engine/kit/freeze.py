"""For 24 Hours You Can Freeze Time (Sun 10 Jan 2027 08:00). Came-True style on wish.py's engine.
python3 freeze.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import says as S2
import wish as Wm
from wish import *
import animals as AN

WORDS = json.load(open("/home/claude/freeze/words.json")); Wm.WORDS = WORDS
def wt_(word, n=1):
    k = 0
    for ww, s, e in WORDS:
        if "".join(ch for ch in ww if ch.isalnum()) == word:
            k += 1
            if k == n: return s
    raise KeyError(word)
person, MOM = S2.person, S2.MOM
REST, SHR, POINT = S2.REST, S2.SHR, S2.POINT
UPA = dict(L=(118, 160, False), R=(118, 160, False)); ARMS = dict(L=(30, 60, False), R=(30, 60, False)); SNAP = dict(L=(6, 4, False), R=(42, -55, False))
PUSH = dict(L=(70, 80, False), R=(70, 80, False)); CRUSH = random_casual("kid", 58, ME); MAN = random_casual("man", 44, ME)


def freeze(c, a=1.0):
    c.rectangle(-300, -300, W + 600, H + 600); c.set_source_rgba(.55, .75, 1, .17 * a); c.fill()
    c.arc(965, 165, 58, 0, 6.3); c.set_source_rgba(1, 1, 1, .9 * a); c.fill()
    for bx in (-20, 8): c.rectangle(965 + bx, 135, 14, 60); c.set_source_rgba(.11, .1, .2, a); c.fill()


def drops(c, n, seed, lt, ymax=1700, frozen=True):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(120, ymax)
        if not frozen: y = (y + lt * 1400) % ymax
        c.save(); c.translate(x, y); c.move_to(0, -26); c.curve_to(14, -4, 14, 14, 0, 14); c.curve_to(-14, 14, -14, -4, 0, -26); c.close_path()
        c.set_source_rgba(.6, .82, 1, .9); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(3); c.stroke(); c.restore()


def dog_at(c, x, y, s, exp="happy"):
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(-x, -y); AN.dog(c, S2.DOG, (x, y + 180), exp); c.restore()


def cake(c, x, y, s, bite=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC)
    A.ell(0, 40, 170, 40, H_("#ffffff")); A.poly([(-120, 30), (110, -10), (110, -90), (-120, -50)], H_("#f3c98b"))
    A.poly([(-120, -50), (110, -90), (60, -130), (-150, -85)], H_("#ff7fb0")); A.ell(-10, -120, 22, 22, H_("#e23b3b"))
    if bite > 0: c.arc(110, -50, 50 * bite, 0, 6.3); c.set_source_rgb(*H_("#fff3dc")); c.fill()
    c.restore()


def stranger(c, x, fy, s, lt, eyes_closed=False, glow=0.0):
    c.save(); c.translate(x, fy); c.scale(s, s); A = Art(c, 8, OLC)
    c.arc(0, -430, 250, 0, 6.3); c.set_source_rgba(.6, .8, 1, .12 + .2 * glow); c.fill()
    A.poly([(-150, 0), (150, 0), (120, -330), (-120, -330)], H_("#17162e")); A.ell(0, -440, 135, 150, H_("#17162e")); A.ell(0, -425, 90, 100, H_("#05050d"))
    for ex in (-38, 38):
        if eyes_closed: c.move_to(ex - 20, -440); c.line_to(ex + 20, -440); c.set_source_rgb(.85, .95, 1); c.set_line_width(7); c.stroke()
        else: c.arc(ex, -440, 17, 0, 6.3); c.set_source_rgb(.85, .95, 1); c.fill()
    c.restore()


def street(c, tone="#9fb4cc", bot="#d9e2ec"):
    bg(c, tone, bot); A = Art(c, 7, OLC)
    for x, w, h, col in ((-40, 300, 520, "#c98a6a"), (300, 240, 640, "#8fa6c9"), (580, 280, 480, "#d9b36b"), (880, 260, 600, "#a87fc0")):
        A.poly([(x, 1560), (x + w, 1560), (x + w, 1560 - h), (x, 1560 - h)], H_(col))
        for wy in range(int(1560 - h + 60), 1500, 120): A.poly([(x + 60, wy), (x + 120, wy), (x + 120, wy + 70), (x + 60, wy + 70)], H_("#f4efe0"))
    c.rectangle(-300, 1560, W + 600, 160); c.set_source_rgb(*H_("#8d93a3")); c.fill(); c.rectangle(-300, 1720, W + 600, 400); c.set_source_rgb(*H_("#4b4f5e")); c.fill()
    for x in range(-100, W + 100, 260): c.rectangle(x, 1850, 140, 22); c.set_source_rgb(1, 1, 1); c.fill()


def room(c, wall="#ffe9c9", floor="#c9a77c"):
    P.wall(c, -300, -300, W + 300, 1650, "paint", wall); P.floor(c, -300, 1650, W + 300, H + 300, "wood", floor)


def S_hook(c, lt, k):           # For the next twenty-four hours, you can freeze time.
    street(c); drops(c, 60, 4, lt); dog_at(c, 800, 1150, .75)
    person(c, "kid", ME, 380, 1960, 1.05, lt, "smug", SNAP); freeze(c)
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "YOU CAN", 0, -60, 110, "#ffffff", 14); outline_text(c, "FREEZE TIME", 0, 70, 120, "#7fd4ff", 18); c.restore()
def S_snap(c, lt, k):           # You snap your fingers, and the whole world just stops.
    st = wt_("stops") - wt_("You"); room(c, "#d8f0ff")
    person(c, "kid", ME, 540, 2400, 1.7, lt, "smug", SNAP); burst(c, 760, 1180, clamp((lt - .45) / .3), 130, "#ffd23f", 10)
    if lt > st: freeze(c, clamp((lt - st) / .15))
    return ("SNAP!", .4)
def S_mom(c, lt, k):            # Your mom is frozen mid-shout.
    room(c); P.kitchen_unit(c, 540, 1650, 1.2, "#2bb5a5"); P.fridge(c, 930, 1650, 1.0)
    person(c, "mom", MOM, 680, 1920, 1.05, lt, "shocked", dict(L=(30, 128, False), R=(82, 88, False)), 3)
    bubble(c, 700, 760, "GO TO YOUR R-", 1, 60, (1, 1))
    person(c, "kid", ME, 250, 1920, .9, lt, "happy", dict(L=(6, 4, False), R=(70, 80, False)), hop=6); freeze(c)
    return ("MID-SHOUT", .1)
def S_dog(c, lt, k):            # Your dog is stuck in the air, halfway through a jump.
    room(c, "#fde2e4"); P.sofa(c, 560, 1700, 1.3, "#7b5cff"); dog_at(c, 600, 1020, .85, "happy")
    person(c, "kid", ME, 240, 1950, .9, lt, "happy", POINT); freeze(c)
    return ("MID-AIR", .1)
def S_cake(c, lt, k):           # You eat the last slice of cake, and nobody sees a thing.
    room(c, "#fff3dc"); person(c, "mom", MOM, 900, 1900, .85, lt, "shocked", ARMS, 3)
    P.table(c, 660, 1900, 1.4, "#b07a45"); cake(c, 660, 1560, 1.0, clamp((lt - .6) / .8))
    person(c, "kid", ME, 230, 2050, 1.05, lt, "smug", dict(L=(6, 4, False), R=(42, -55, False))); freeze(c)
    return ("NOBODY SEES", .6)
def S_school(c, lt, k):         # At school, you slide your desk right next to your crush's.
    room(c, "#dff3e4", "#b9a27e"); A = Art(c, 10, OLC); A.poly([(120, 520), (960, 520), (960, 980), (120, 980)], H_("#2f5d46")); outline_text(c, "2 + 2 = ?", 540, 790, 110, "#ffffff", 0)
    person(c, "kid", CRUSH, 820, 1870, .85, lt, "happy", REST, 9); P.desk(c, 820, 1900, .9, "#f4ead8", False, False)
    dx = 200 * ease(clamp(lt / 1.6)); person(c, "kid", ME, 200 + dx, 1950, .9, lt, "happy", PUSH, hop=4); P.desk(c, 380 + dx, 1950, .9, "#f4ead8", False, False)
    hearts_float(c, 620, 1250, lt, 4, 2); freeze(c)
    return ("YOUR CRUSH", .1)
def S_rain(c, lt, k):           # On the walk home, the rain is frozen in the air, so you poke a raindrop.
    street(c); drops(c, 70, 7, lt)
    pk = wt_("poke") - wt_("On"); wob = 1 + .25 * math.sin(max(0, lt - pk) * 25) * math.exp(-max(0, lt - pk) * 3) if lt > pk else 1
    c.save(); c.translate(840, 1500); c.scale(3.0 * wob, 3.0 / wob); c.move_to(0, -26); c.curve_to(14, -4, 14, 14, 0, 14); c.curve_to(-14, 14, -14, -4, 0, -26); c.close_path()
    c.set_source_rgba(.6, .82, 1, .95); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(1); c.stroke(); c.restore()
    person(c, "kid", ME, 470, 1990, 1.05, lt, "happy", POINT); freeze(c)
    return ("FROZEN RAIN", .1)
def S_best(c, lt, k):           # Best day ever.
    street(c); drops(c, 50, 9, lt); person(c, "kid", ME, 540, 2000, 1.2, lt, "happy", UPA, hop=22); confetti(c, W, H, lt, 0); freeze(c)
    return ("BEST DAY EVER", .05)
def S_blink(c, lt, k):          # But then, across the street, someone blinks.
    bl = wt_("blinks") - wt_("But"); street(c, "#6d7f99", "#aab7c8"); drops(c, 40, 12, lt)
    person(c, "man", MAN, 160, 1620, .6, lt, "happy", REST, 2); stranger(c, 760, 1620, .75, lt, bl < lt < bl + .25)
    person(c, "kid", ME, 330, 2100, 1.15, lt, "unsure", REST); freeze(c)
    return (None, 0)
def S_moving(c, lt, k):         # Someone else is still moving.
    street(c, "#5c6c86", "#98a6ba"); drops(c, 40, 13, lt); stranger(c, 840 - 80 * lt, 1640, .8, lt)
    person(c, "kid", ME, 380, 2400, 1.7, lt, "shocked", ARMS, shake=3); freeze(c)
    return ("STILL MOVING", .1)
def S_walk(c, lt, k):           # And they're walking straight towards you.
    street(c, "#4a5874", "#86949f"); drops(c, 40, 14, lt); e = ease(k); stranger(c, 700 - 80 * e, 1700 + 250 * e, .8 + .7 * e, lt, glow=e)
    person(c, "kid", ME, 230, 2150, 1.1, lt, "scared", ARMS, shake=4); freeze(c)
    return (None, 0)
def S_ask(c, lt, k):            # Who do you think it is?
    street(c, "#3f4b66", "#7d8a9c"); drops(c, 40, 15, lt); stranger(c, 640, 2200, 1.75, lt, glow=1)
    person(c, "kid", ME, 200, 2150, 1.1, lt, "scared", ARMS, shake=3); freeze(c)
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 330); c.scale(q, q)
    outline_text(c, "WHO DO YOU", 0, -60, 105, "#ffffff", 14); outline_text(c, "THINK IT IS?", 0, 70, 115, "#7fd4ff", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (wt_("You"), S_snap, "push", False), (wt_("Your"), S_mom, "pan_r", True), (wt_("Your", 2), S_dog, "tilt_up", False),
         (wt_("You", 2), S_cake, "push", False), (wt_("At"), S_school, "pan_l", False), (wt_("On"), S_rain, "pull", False), (wt_("Best"), S_best, "crash", True),
         (wt_("But"), S_blink, "push", False), (wt_("Someone"), S_moving, "crash", False), (wt_("And"), S_walk, "push", False), (wt_("Who"), S_ask, "pull", True)]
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
