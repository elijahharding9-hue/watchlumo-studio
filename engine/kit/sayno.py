"""Say NO to Everything for 24 Hours (Sat 9 Jan 2027 08:00), sequel to the 12K Say YES. Came-True style on wish.py's engine.
python3 sayno.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import says as S2
import wish as Wm
from wish import *
import animals as AN

WORDS = json.load(open("/home/claude/sayno/words.json")); Wm.WORDS = WORDS
def wt_(word, n=1):
    k = 0
    for ww, s, e in WORDS:
        if "".join(ch for ch in ww if ch.isalnum()) == word:
            k += 1
            if k == n: return s
    raise KeyError(word)
person, pizza = S2.person, S2.pizza
MOM, TEACH = S2.MOM, S2.TEACH; SUIT = dict(random_casual("man", 41, ME), top=H_("#1b1a24"), top2=H_("#121118")); CRUSH = random_casual("kid", 58, ME)
REST, SHR, POINT = S2.REST, S2.SHR, S2.POINT; UPA = dict(L=(118, 160, False), R=(118, 160, False)); OFFER = dict(L=(6, 4, False), R=(70, 80, False))


def xmark(c, x, y, s, k):
    if k <= 0: return
    q = back(min(1, k)); c.save(); c.translate(x, y); c.scale(s * q, s * q); c.set_line_cap(1)
    for col, wd in (((.1, .08, .2), 46), (H_("#e23b3b"), 30)):
        c.set_source_rgb(*col); c.set_line_width(wd); c.move_to(-90, -90); c.line_to(90, 90); c.move_to(90, -90); c.line_to(-90, 90); c.stroke()
    c.restore()


def tickets(c, x, y, s):
    for i, r in enumerate((-.15, .12)):
        c.save(); c.translate(x + i * 40, y + i * 14); c.rotate(r); c.scale(s, s); A = Art(c, 6, OLC)
        A.poly([(-110, -55), (110, -55), (110, 55), (-110, 55)], H_("#ffd23f")); c.set_source_rgb(*OLC); c.set_dash([10, 8]); c.set_line_width(4); c.move_to(60, -50); c.line_to(60, 50); c.stroke(); c.set_dash([])
        outline_text(c, "VIP", -20, 15, 50, "#e23b3b", 0); c.restore()


def money(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC)
    A.ell(0, 20, 110, 100, H_("#c9a04a")); A.poly([(-40, -90), (40, -90), (25, -55), (-25, -55)], H_("#b08a3a")); outline_text(c, "$", 0, 55, 110, "#2bb55a", 8); c.restore()


def bow(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC)
    for sx in (-1, 1): A.shape(lambda q, sx=sx: (q.move_to(0, 0), q.curve_to(sx * 80, -90, sx * 150, -10, sx * 20, 20), q.close_path()), H_("#ff5a9f"))
    A.ell(0, 5, 26, 26, H_("#ff5a9f")); c.restore()


def no_bubble(c, x, y, lt, t0, txt="NO.", size=80, side=(0, 1)):
    bubble(c, x, y, txt, (lt - t0) / .25, size, side)


def S_hook(c, lt, k):           # For the next twenty-four hours, you have to say no to everything.
    bg(c, "#ffb48c", "#e2534a"); floaters(c, lt, (1, 1, 1), 12, 8, .22); ground(c, 1900, 560)
    for i, (x, y, fn) in enumerate(((220, 900, "pizza"), (860, 880, "money"), (540, 650, "tickets"))):
        if fn == "pizza": pizza(c, x, y, .8, lt, False)
        elif fn == "money": money(c, x, y, .9)
        else: tickets(c, x, y, .8)
        xmark(c, x, y, .9, (lt - .2 - .2 * i) / .3)
    person(c, "kid", ME, 540, 1900, 1.15, lt, "smug", SHR)
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "SAY NO TO", 0, -60, 110, "#ffffff", 14); outline_text(c, "EVERYTHING", 0, 70, 120, "#ffd23f", 18); c.restore()
def S_easy(c, lt, k):           # At first it's easy.
    bg(c, "#fff8c4", "#ffd84a"); ground(c, 1820)
    person(c, "kid", ME, 540, 2050, 1.5, lt, "smug", dict(L=(30, 128, False), R=(42, -55, False)), lean=4)
    return ("EASY", .05)
def S_broc(c, lt, k):           # Mom asks if you want broccoli. No.
    bg(c, "#d8f5e3", "#9fe0b8"); ground(c, 1880, 600)
    person(c, "mom", MOM, 730, 1900, 1.05, lt, "happy", OFFER, 3)
    c.save(); c.translate(900, 1250); A = Art(c, 7, OLC); A.ell(0, 30, 120, 30, H_("#ffffff"))
    for (bx, by) in ((-40, -20), (10, -40), (50, -10)): A.limb([(bx, 20), (bx, -5)], 18, H_("#7cbf4a")); A.ell(bx, by - 20, 38, 34, H_("#35a36a"))
    c.restore()
    person(c, "kid", ME, 280, 1900, .95, lt, "happy", SHR)
    d = wt_("No") - wt_("Mom"); no_bubble(c, 300, 900, lt, d)
    return ("BROCCOLI", .1)
def S_home(c, lt, k):           # Your teacher asks if you did your homework. No... wait.
    bg(c, "#e4f6ff", "#a9e2ff"); ground(c, 1880, 600)
    person(c, "man", TEACH, 730, 1900, 1.0, lt, "smug", dict(L=(6, 4, False), R=(40, 120, False)), 5)
    d = wt_("No", 2) - wt_("Your"); wait = wt_("wait") - wt_("Your")
    person(c, "kid", ME, 280, 1900, .95, lt, "scared" if lt > wait else "happy", SHR, shake=2 if lt > wait else 0)
    bubble(c, 700, 820, "HOMEWORK?", (lt - .1) / .3, 64, (1, 1))
    no_bubble(c, 320, 920, lt, d, "No... WAIT", 64)
    return (None, 0)
def S_tix(c, lt, k):            # Then your best friend holds up two tickets to the biggest game of the year...
    bg(c, "#2b2a5c", "#5b3f9e"); ground(c, 1880, 600); sparkles(c, 740, 1050, lt, 10, 260, 1.2, 4)
    person(c, "kid", KYLE, 740, 1900, 1.0, lt, "happy", UPA, 5, hop=14); tickets(c, 740, 1000 - 20 * abs(math.sin(lt * 4)), 1.0)
    person(c, "kid", ME, 280, 1900, .95, lt, "happy", REST)
    return ("BIG GAME", .1)
def S_mouth(c, lt, k):          # and your mouth says no.
    bg(c, "#ffb48c", "#e2534a"); ground(c, 1820)
    person(c, "kid", ME, 540, 2050, 1.5, lt, "shocked", dict(L=(30, 60, False), R=(30, 60, False)), shake=3)
    no_bubble(c, 540, 700, lt, .2, "NO!", 120)
    return (None, 0)
def S_car(c, lt, k):            # A man in a suit asks if you want a free car. No.
    bg(c, "#bfe3ff", "#eaf6ff"); ground(c, 1880, 640); P.car(c, 620, 1880, 1.9, "#e23b3b", facing=-1); bow(c, 640, 1500, 1.1)
    person(c, "man", SUIT, 900, 1900, .95, lt, "happy", OFFER, 6)
    person(c, "kid", ME, 200, 1900, .9, lt, "unsure", SHR)
    d = wt_("No", 3) - wt_("A"); no_bubble(c, 250, 950, lt, d)
    return ("FREE CAR", .1)
def S_crush(c, lt, k):          # Your crush asks if you want to hang out. No!
    bg(c, "#ffd6e7", "#ffc2d9"); ground(c, 1880, 600)
    d = wt_("No", 4) - wt_("Your", 2)
    person(c, "kid", CRUSH, 740, 1900, 1.0, lt, "happy" if lt < d else "sad", SHR, 9)
    if lt < d: hearts_float(c, 740, 1100, lt, 5, 4)
    person(c, "kid", ME, 280, 1900, .95, lt, "happy" if lt < d else "shocked", REST, shake=3 if lt > d else 0)
    no_bubble(c, 320, 920, lt, d, "NO!", 90)
    return ("YOUR CRUSH", .1)
def S_lunch(c, lt, k):          # By lunch, you've turned down a puppy, a pizza, and a million dollars.
    bg(c, "#fff1d6", "#ffd59a"); ground(c, 1900, 620)
    t1, t2, t3 = (wt_(x) - wt_("By") for x in ("puppy", "pizza", "million"))
    c.save(); c.translate(230, 1150); c.scale(.55, .55); c.translate(-230, -1150); AN.dog(c, S2.DOG, (230, 1330), "happy"); c.restore(); xmark(c, 230, 1050, .9, (lt - t1 - .2) / .3)
    pizza(c, 540, 1000, .8, lt, False); xmark(c, 540, 1000, .9, (lt - t2 - .2) / .3)
    money(c, 850, 1020, 1.0); xmark(c, 850, 1020, .9, (lt - t3 - .3) / .3)
    person(c, "kid", ME, 540, 1950, .95, lt, "sad", REST)
    return ("BY LUNCH", .05)
def S_stop(c, lt, k):           # Then someone asks, "Do you want to stop saying no?"
    bg(c, "#2b2a5c", "#1d1b33"); ground(c, 1880, 600)
    person(c, "mom", MOM, 740, 1900, 1.0, lt, "smug", REST, 3)
    person(c, "kid", ME, 280, 1900, .95, lt, "happy", UPA, hop=10)
    bubble(c, 700, 820, "Want to stop saying no?", (lt - .3) / .35, 52, (1, 1))
    return (None, 0)
def S_ask(c, lt, k):            # And you say...
    bg(c, "#ffb48c", "#e2534a"); ground(c, 1900)
    person(c, "kid", ME, 540, 2050, 1.5, lt, "scared", dict(L=(30, 60, False), R=(30, 60, False)), shake=4)
    bubble(c, 540, 1000, "N...", (lt - .3) / .3, 110, (0, 1))
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 360); c.scale(q, q)
    outline_text(c, "AND YOU", 0, -70, 110, "#ffffff", 14); outline_text(c, "SAY...?", 0, 75, 140, "#ffd23f", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (wt_("At"), S_easy, "push", False), (wt_("Mom"), S_broc, "pan_r", False), (wt_("Your"), S_home, "push", True),
         (wt_("Then"), S_tix, "pan_l", False), (wt_("and"), S_mouth, "crash", True), (wt_("A"), S_car, "pan_r", False), (wt_("Your", 2), S_crush, "push", True),
         (wt_("By"), S_lunch, "pull", False), (wt_("Then", 2), S_stop, "push", False), (wt_("And"), S_ask, "crash", True)]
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
