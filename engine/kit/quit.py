"""Quitter's Day (Tue 12 Jan 2027 08:00). Came-True style shots, built on wish.py's engine (camera, keywords, flashes, sfx).
python3 quit.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import wish as Wm
from wish import *

WORDS = json.load(open("/home/claude/quit/words.json")); Wm.WORDS = WORDS
def w(i): return WORDS[i][1]
FLEX = dict(L=(95, 172, False), R=(95, 172, False))
POINT = dict(L=(6, 4, False), R=(82, 88, False))
REST = dict(L=(6, 4, False), R=(6, 4, False))
FIST = dict(L=(6, 4, False), R=(118, 165, False))
SLUMP = dict(L=(18, 10, False), R=(18, 10, False))


def month_page(c, x, y, s, circle=12, flip=0.0, top="JAN", tick=False, cross=False, lt=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC)
    A.poly([(-260, -280), (260, -280), (260, 300), (-260, 300)], H_("#ffffff")); A.poly([(-260, -280), (260, -280), (260, -160), (-260, -160)], H_("#e23b3b"))
    outline_text(c, top, 0, -205, 78, "#ffffff", 8)
    for i, d in enumerate("MTWTFSS"): text(c, d, -195 + i * 65, -120, 30, H_("#8a8aa0"))
    for k in range(31):
        col, row = (k + 4) % 7, (k + 4) // 7; cx, cy = -195 + col * 65, -70 + row * 66
        text(c, str(k + 1), cx, cy, 30, H_("#1d1b33"))
        if k + 1 == circle:
            q = back(min(1, lt / .35)); c.set_source_rgb(*H_("#e23b3b")); c.set_line_width(8); c.save(); c.translate(cx, cy - 10); c.scale(q, q * .85); c.arc(0, 0, 38, 0, 6.3); c.restore(); c.stroke()
    if flip > 0:
        c.save(); c.translate(0, -160); c.scale(1, max(.02, 1 - flip)); A.poly([(-260, 0), (260, 0), (260, 460), (-260, 460)], H_("#f4f4f4")); c.restore()
    c.restore()


def bottle(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 8, OLC)
    A.shape(lambda q: rrect(q, -70, -200, 70, 200, 40), H_("#6fd3ff")); A.shape(lambda q: rrect(q, -40, -250, 40, -195, 14), H_("#2a2d3a"))
    c.set_source_rgba(1, 1, 1, .55); c.set_line_width(12); c.move_to(-35, -150); c.line_to(-35, 120); c.stroke()
    outline_text(c, "2L", 0, 40, 60, "#ffffff", 7); c.restore()


def gymbag(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.shape(lambda q: rrect(q, -150, -80, 150, 80, 50), H_("#3fa7ff")); c.set_source_rgb(*OLC); c.set_line_width(14); c.arc(0, -80, 70, math.pi, 2 * math.pi); c.stroke()
    c.set_line_width(6); c.move_to(-120, -20); c.line_to(120, -20); c.stroke(); outline_text(c, "GYM", 0, 40, 50, "#ffffff", 6); c.restore()


def dumbbell(c, x, y, s, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC)
    A.poly([(-90, -12), (90, -12), (90, 12), (-90, 12)], H_("#9aa0aa"))
    for sx in (-1, 1): A.shape(lambda q, sx=sx: rrect(q, sx * 90 - 28, -55, sx * 90 + 28, 55, 12), H_("#2a2d3a"))
    c.restore()


def stamp(c, txt, x, y, k, col="#e23b3b", rot=-.12, size=120):
    if k <= 0: return
    q = 1 + 1.6 * (1 - back(min(1, k), 2.2)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(q, q)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(size); wd = c.text_extents(txt)[2]
    c.set_source_rgb(*H_(col)); c.set_line_width(14); rrect(c, -wd / 2 - 40, -size * .8, wd / 2 + 40, size * .45, 24); c.stroke()
    outline_text(c, txt, 0, 0, size, col, 0); c.restore()


def S_hook(c, lt, k):           # There's one exact day every year when millions of people give up... and it's today.
    bg(c, "#ffcf9a", "#f08a5a"); floaters(c, lt, (1, 1, 1), 10, 3, .22); ground(c, 1880, 560)
    month_page(c, 540, 700, .9, 12, lt=lt - .4)
    P.sofa(c, 540, 1880, 1.5, "#7b5cff"); dumbbell(c, 860, 1860, .9, .3)
    kid(c, ME, 540, 1760, 1.05, lt, [(0, dict(exp="tired", pose=SLUMP))])
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "TODAY", 0, -60, 130, "#ffd23f", 18); outline_text(c, "MILLIONS QUIT", 0, 70, 92, "#ffffff", 14); c.restore()
def S_jan1(c, lt, k):           # On January first, you were unstoppable.
    bg(c, "#2b2a5c", "#5b3f9e"); confetti(c, W, H, lt, 0); ground(c, 1820)
    for i, (x, y) in enumerate(((250, 520), (820, 430), (560, 330))): burst(c, x, y, clamp((lt - .2 * i) / .6), 160, ("#ffd23f", "#ff5a9f", "#6fd3ff")[i], 12, i)
    kid(c, ME, 540, 1820, 1.25, lt, [(0, dict(exp="happy", pose=FLEX, hop=26))])
    return ("JAN 1", .05)
def S_gear(c, lt, k):           # New sneakers. A giant water bottle.
    bg(c, "#e4f6ff", "#a9e2ff"); ground(c, 1820, 560); sparkles(c, 540, 1750, lt, 8, 300, 1.1, 3)
    kid(c, ME, 420, 1820, 1.15, lt, [(0, dict(exp="happy", pose=HOLD, hop=10))])
    bottle(c, 760, 1380 - 30 * abs(math.sin(lt * 4)), 1.5 * popk(lt, .35) + .01, .12)
    return ("NEW ME", .1)
def S_list(c, lt, k):           # You even wrote a list and stuck it on the fridge.
    bg(c, "#fff1d6", "#ffd59a"); ground(c, 1880, 560); P.fridge(c, 640, 1880, 1.9)
    c.save(); paper(c, 640, 980, 1.55 * popk(lt, .2) + .01, -.05); c.restore()
    if lt > .45:
        for i, tx in enumerate(("GYM EVERY DAY", "NO SUGAR", "8H SLEEP")): text(c, tx, 640, 880 + i * 70, 34, H_("#1d1b33"))
    kid(c, ME, 250, 1880, 1.05, lt, [(0, dict(exp="smug", pose=POINT))])
    return ("THE LIST", .1)
def S_day3(c, lt, k):           # By day three, your legs hurt so much you walked down the stairs backwards.
    bg(c, "#efe8ff", "#c9b8ff"); P.stairs(c, 420, 1900, 1.9, steps=8, up="right")
    u = ease(clamp(lt / 2.7)); x, fy = 900 - 430 * u, 1330 + 500 * u
    kid(c, ME, x, fy, 1.0, lt, [(0, dict(exp="tired", pose=dict(L=(30, 60, False), R=(30, 60, False)), shake=4))])
    return ("DAY 3", .05)
def S_day7(c, lt, k):           # By day seven, the gym bag was still in the car... just in case.
    bg(c, "#bfe3ff", "#eaf6ff"); ground(c, 1860, 620); P.car(c, 560, 1860, 2.0, "#e23b3b", facing=-1)
    gymbag(c, 690, 1575, .42)
    kid(c, ME, 190, 1880, 1.0, lt, [(0, dict(exp="unsure", pose=dict(L=(30, 128, False), R=(30, 128, False))))])
    return ("DAY 7", .05)
def S_app(c, lt, k):            # Then a fitness app looked at millions of workouts,
    bg(c, "#1d1b33", "#3a2f6b"); floaters(c, lt, (.6, .8, 1), 14, 6, .2)
    phone(c, 540, 1000, 4.2, 0)
    for i in range(6):
        hb = 80 + 60 * i * ease(clamp((lt - .1 * i) / .5)); c.set_source_rgb(*H_("#ffd23f")); c.rectangle(400 + i * 48, 1250 - hb, 34, hb); c.fill()
    n = int(108 * ease(clamp(lt / 1.2))); outline_text(c, f"{n},000,000", 540, 1560, 84, "#ffffff", 12)
    return ("MILLIONS OF WORKOUTS", .1)
def S_drop(c, lt, k):           # and found the day people quit the most.
    bg(c, "#fff8c4", "#ffd84a"); A = Art(c, 10, OLC)
    u = ease(clamp(lt / .9)); pts = [(140, 700), (300, 720), (460, 700), (560, 760), (660, 1250), (800, 1300), (940, 1290)]
    npt = max(2, int(2 + u * (len(pts) - 2))); c.set_source_rgb(*H_("#e23b3b")); c.set_line_width(22); c.set_line_cap(1); c.move_to(*pts[0])
    for p in pts[1:npt]: c.line_to(*p)
    c.stroke()
    if u > .6: c.arc(660, 1250, 34 * popk(lt, .6), 0, 6.3); c.set_source_rgb(*H_("#e23b3b")); c.fill()
    kid(c, ME, 300, 1900, .95, lt, [(0, dict(exp="shocked"))])
    return ("THE DAY WE QUIT", .15)
def S_tue(c, lt, k):            # The second Tuesday of January.
    bg(c, "#ffd9b0", "#e88c5a"); month_page(c, 540, 1020, 1.5, 12, lt=lt - .25)
    return ("2ND TUESDAY", .05)
def S_named(c, lt, k):          # They even named it Quitter's Day.
    bg(c, "#2b2a5c", "#1d1b33"); ground(c, 1850)
    kid(c, ME, 540, 1850, 1.2, lt, [(0, dict(exp="shocked", pose=SLUMP))])
    stamp(c, "QUITTER'S DAY", 540, 760, (lt - .2) / .3, size=104)
    return (None, 0)
def S_trick(c, lt, k):          # So here's the trick.
    bg(c, "#fff8c4", "#ffd84a"); ground(c, 1820)
    kid(c, ME, 540, 2050, 1.5, lt, [(0, dict(exp="smug", pose=dict(L=(30, 128, False), R=(42, -55, False)), lean=4))])
    react(c, 760, 700, "idea", popk(lt, .1), 1.3)
    return ("THE TRICK", .05)
def S_perfect(c, lt, k):        # You don't have to be perfect.
    bg(c, "#d8f5e3", "#9fe0b8"); ground(c, 1820, 600)
    x = 300 + 120 * lt; kid(c, ME, x, 1820, 1.1, lt, [(0, dict(exp="happy", pose=REST, hop=14))])
    for i in range(3): c.set_source_rgba(0, 0, 0, .12); c.arc(x - 90 - i * 110, 1835, 26, 0, 6.3); c.fill()
    return ("SMALL STEPS", .1)
def S_today(c, lt, k):          # Just don't let it be today.
    bg(c, "#ffcf9a", "#f08a5a"); month_page(c, 540, 860, 1.0, 12, lt=1)
    stamp(c, "NOT TODAY", 540, 860, (lt - .35) / .3, "#2bb55a", -.1, 110)
    kid(c, ME, 540, 1950, 1.05, lt, [(0, dict(exp="happy", pose=FIST, hop=18))])
    return (None, 0)
def S_ask(c, lt, k):            # What's your resolution? Drop it in the comments...
    bg(c, "#e4f6ff", "#a9e2ff"); ground(c, 1900)
    for i in range(5):
        q = popk(lt, .2 + .22 * i); yy = 1500 - i * 150 - 40 * lt
        if q > .02: bubble(c, 250 + (i % 2) * 560, yy, ("GYM", "READ MORE", "NO PHONE", "SAVE $$$", "SLEEP")[i], q, 52, (0, 1))
    kid(c, ME, 540, 1900, 1.15, lt, [(0, dict(exp="happy", pose=POINT))])
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 330); c.scale(q, q)
    outline_text(c, "WHAT'S YOUR", 0, -70, 96, "#ffffff", 14); outline_text(c, "RESOLUTION?", 0, 70, 120, "#ffd23f", 18); c.restore()
def S_next(c, lt, k):           # and we'll check on you next week.
    bg(c, "#ffcf9a", "#f08a5a"); month_page(c, 540, 700, .9, 19 if lt > .55 else 12, flip=clamp((lt - .2) / .3) if lt < .5 else 0, lt=lt - .55)
    P.sofa(c, 540, 1880, 1.5, "#7b5cff"); kid(c, ME, 540, 1760, 1.05, lt, [(0, dict(exp="smug", pose=REST))])
    return ("NEXT WEEK", .1)

SHOTS = [(0.0, S_hook, "crash", False), (w(15), S_jan1, "push", True), (w(21), S_gear, "pan_r", False), (w(27), S_list, "push", False),
         (w(38), S_day3, "tilt_down", True), (w(52), S_day7, "pan_l", True), (w(66), S_app, "push", False), (w(75), S_drop, "pull", True),
         (w(83), S_tue, "push", True), (w(88), S_named, "crash", True), (w(94), S_trick, "tilt_up", False), (w(98), S_perfect, "pan_r", False),
         (w(104), S_today, "push", True), (w(110), S_ask, "pull", False), (w(118), S_next, "push", False)]
END = round(WORDS[-1][2] + .6, 2)
Wm.SHOTS, Wm.END, Wm.S_hook, Wm.S_ask, Wm.title_hook, Wm.title_ask = SHOTS, END, S_hook, S_ask, title_hook, title_ask

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sfx":
        from bro import write_wav; write_wav(a[2], Wm.make_sfx()); sys.exit()
    if a[1] == "sheet":
        tiles = []
        for j, (t0, fn, mv, fl) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END; tt = t0 + (t1 - t0) * .7
            im = cv2.resize(Wm.frame(int(tt * FPS))[:, :, :3], (270, 480)); cv2.putText(im, f"{j+1} {tt:.1f}", (8, 470), cv2.FONT_HERSHEY_SIMPLEX, .7, (0, 0, 255), 2); tiles.append(im)
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(a[2], np.vstack([np.hstack(tiles[r:r + 8]) for r in range(0, len(tiles), 8)])); sys.exit()
    f0, f1, out = int(a[1]), int(a[2]), a[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(Wm.frame(i).tobytes())
    p.stdin.close(); p.wait()
