"""For 24 Hours Your Reflection Stops Copying You (Wed 20 Jan 2027 08:00). Creepy what-if. Came-True style.
python3 mirror.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import says as S2
import wish as Wm
from wish import *

WORDS = json.load(open("/home/claude/mirror/words.json")); Wm.WORDS = WORDS
def wt_(word, n=1):
    k = 0
    for ww, s, e in WORDS:
        if "".join(ch for ch in ww if ch.isalnum()) == word:
            k += 1
            if k == n: return s
    raise KeyError(word)
person = S2.person
REST, SHR, POINT = S2.REST, S2.SHR, S2.POINT
ARMS = dict(L=(30, 60, False), R=(30, 60, False)); BRUSH = dict(L=(6, 4, False), R=(42, -55, False)); WAVE = dict(L=(6, 4, False), R=(118, 160, False))


def bathroom(c, dark=0.0):
    top = "#cfeff0" if dark < .5 else "#1d2238"; bot = "#a8dcdf" if dark < .5 else "#121528"
    bg(c, top, bot)
    for y in range(0, 1600, 120):
        for x in range(0, W, 120): c.rectangle(x + 3, y + 3, 114, 114); c.set_source_rgba(1, 1, 1, .12 if dark < .5 else .04); c.fill()
    c.rectangle(-300, 1650, W + 600, 600); c.set_source_rgb(*H_("#e9e4da" if dark < .5 else "#2a2d40")); c.fill()


def mirror(c, x, y, w, h, draw_inside, dark=0.0):
    A = Art(c, 12, OLC); A.poly([(x - w / 2 - 30, y - h / 2 - 30), (x + w / 2 + 30, y - h / 2 - 30), (x + w / 2 + 30, y + h / 2 + 30), (x - w / 2 - 30, y + h / 2 + 30)], H_("#c9a77c"))
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip()
    c.rectangle(x - w / 2, y - h / 2, w, h); c.set_source_rgb(*H_("#bfe6ee" if dark < .5 else "#262b45")); c.fill()
    if draw_inside: draw_inside()
    for i in range(2): c.move_to(x - w / 2 + 60 + i * 50, y - h / 2); c.line_to(x - w / 2 - 80 + i * 50, y + h / 2); c.set_source_rgba(1, 1, 1, .25); c.set_line_width(22); c.stroke()
    c.restore()


def brush(c, x, y, s, lt, on=True):
    c.save(); c.translate(x + (8 * math.sin(lt * 25) if on else 0), y); c.rotate(-.5); c.scale(s, s); A = Art(c, 5, OLC)
    A.poly([(-10, 0), (10, 0), (10, 160), (-10, 160)], H_("#3fa7ff")); A.poly([(-14, -40), (14, -40), (14, 0), (-14, 0)], H_("#ffffff")); c.restore()


def window(c, x, y, w, h, inside):
    A = Art(c, 10, OLC); A.poly([(x - w / 2 - 20, y - h / 2 - 20), (x + w / 2 + 20, y - h / 2 - 20), (x + w / 2 + 20, y + h / 2 + 20), (x - w / 2 - 20, y + h / 2 + 20)], H_("#ffffff"))
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip(); c.rectangle(x - w / 2, y - h / 2, w, h); c.set_source_rgb(*H_("#8fb4d9")); c.fill(); inside(); c.restore()
    c.move_to(x, y - h / 2); c.line_to(x, y + h / 2); c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.stroke()


def S_hook(c, lt, k):           # For the next twenty-four hours, your reflection stops copying you.
    bathroom(c); mirror(c, 540, 1000, 640, 900, lambda: person(c, "kid", ME, 540, 1800, 1.15, lt, "happy", REST))
    person(c, "kid", ME, 540, 2500, 1.6, lt, "shocked", ARMS, shake=2)
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "YOUR REFLECTION", 0, -60, 100, "#ffffff", 14); outline_text(c, "STOPS COPYING YOU", 0, 60, 90, "#ff5a5a", 16); c.restore()
def S_brush(c, lt, k):          # You're brushing your teeth, and it stops.
    bathroom(c); st = wt_("stops") - wt_("Youre")
    def inside():
        person(c, "kid", ME, 540, 1750, 1.0, lt, "happy", BRUSH); brush(c, 575, 1265, 1.0, lt, lt < st)
    mirror(c, 540, 950, 620, 860, inside)
    person(c, "kid", ME, 300, 2350, 1.3, lt, "happy", BRUSH); brush(c, 345, 1730, 1.2, lt)
    return ("IT STOPS", st)
def S_watch(c, lt, k):          # You keep going. It just... watches.
    bathroom(c); mirror(c, 540, 1000, 700, 1000, lambda: person(c, "kid", ME, 540, 2150, 1.6, lt, "unsure", REST))
    return ("IT WATCHES", wt_("watches") - wt_("You"))
def S_wave(c, lt, k):           # You wave. It doesn't.
    bathroom(c); mirror(c, 700, 950, 520, 820, lambda: person(c, "kid", ME, 700, 1700, .95, lt, "unsure", REST))
    person(c, "kid", ME, 250, 2100, 1.05, lt, "unsure", WAVE)
    return ("YOU WAVE...", .1)
def S_smile(c, lt, k):          # Then it smiles... and you're not smiling.
    bathroom(c, .3); mirror(c, 540, 1050, 820, 1150, lambda: person(c, "kid", ME, 540, 2450, 2.0, lt, "happy", REST))
    return ("IT SMILES", .2)
def S_school(c, lt, k):         # At school, every window you pass, it's there...
    bg(c, "#f4ead8", "#e6d7bb"); c.rectangle(-300, 1650, W + 600, 600); c.set_source_rgb(*H_("#b9a27e")); c.fill()
    off = -200 * lt
    for i in range(3):
        wx = 250 + 420 * i + off
        window(c, wx, 900, 300, 460, lambda wx=wx: person(c, "kid", ME, wx, 1250, .55, lt, "smug", REST))
    person(c, "kid", ME, 540, 2000, 1.0, lt, "unsure", REST)
    return ("EVERY WINDOW", .1)
def S_close(c, lt, k):          # walking a little too close behind you.
    bg(c, "#f4ead8", "#e6d7bb"); c.rectangle(-300, 1650, W + 600, 600); c.set_source_rgb(*H_("#b9a27e")); c.fill()
    e = ease(k); window(c, 540, 900, 820, 900, lambda: person(c, "kid", ME, 560, 1500 + 500 * e, .8 + .8 * e, lt, "smug", REST))
    person(c, "kid", ME, 300, 2100, 1.05, lt, "scared", ARMS, shake=2)
    return ("TOO CLOSE", .1)
def S_night(c, lt, k):          # That night, you check the bathroom mirror one more time...
    bathroom(c, 1); mirror(c, 540, 950, 620, 860, lambda: person(c, "kid", ME, 540, 1750, 1.0, lt, "unsure", REST), 1)
    person(c, "kid", ME, 540, 2450, 1.5, lt, "unsure", REST)
    return ("ONE MORE TIME", .2)
def S_empty(c, lt, k):          # and it's empty.
    bathroom(c, 1); mirror(c, 540, 950, 620, 860, None, 1)
    person(c, "kid", ME, 540, 2450, 1.5, lt, "shocked", ARMS, shake=4)
    return ("EMPTY", .1)
def S_hall(c, lt, k):           # Then, from the hallway, you hear someone brushing their teeth.
    bg(c, "#11121e", "#1d1f33"); A = Art(c, 10, OLC); A.poly([(380, 1700), (700, 1700), (700, 700), (380, 700)], H_("#2a2d40"))
    c.move_to(690, 700); c.line_to(700, 1700); c.line_to(760, 1700); c.line_to(735, 700); c.close_path(); c.set_source_rgba(1, .9, .5, .6); c.fill()
    for i in range(int(lt * 3)):
        rr = random.Random(i); outline_text(c, "brush", rr.uniform(620, 900), rr.uniform(800, 1400), 50, "#fff1a8", 6, rr.uniform(-.3, .3))
    person(c, "kid", ME, 250, 2100, 1.05, lt, "scared", ARMS, shake=3)
    return ("...BRUSH BRUSH", wt_("brushing") - wt_("Then", 2))
def S_ask(c, lt, k):            # What would you do?
    bathroom(c, 1); mirror(c, 540, 950, 620, 860, lambda: person(c, "kid", ME, 540, 1750, 1.0, lt, "happy", BRUSH), 1)
    person(c, "kid", ME, 540, 2450, 1.5, lt, "scared", ARMS, shake=2)
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "WHAT WOULD", 0, -60, 110, "#ffffff", 14); outline_text(c, "YOU DO?", 0, 75, 135, "#ff5a5a", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (wt_("Youre"), S_brush, "push", False), (wt_("You"), S_watch, "pull", False), (wt_("You", 2), S_wave, "pan_r", False),
         (wt_("Then"), S_smile, "crash", True), (wt_("At"), S_school, "pan_l", False), (wt_("walking"), S_close, "push", False), (wt_("That"), S_night, "pull", False),
         (wt_("and", 3), S_empty, "crash", True), (wt_("Then", 2), S_hall, "push", False), (wt_("What"), S_ask, "pull", False)]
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
