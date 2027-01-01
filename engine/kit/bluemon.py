"""Blue Monday was made up to sell holidays (Mon 18 Jan 2027 19:00). Came-True style on wish.py's engine.
python3 bluemon.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import says as S2
import sayno as SN
import wish as Wm
from wish import *

WORDS = json.load(open("/home/claude/bluemon/words.json")); Wm.WORDS = WORDS
def wt_(word, n=1):
    k = 0
    for ww, s, e in WORDS:
        if "".join(ch for ch in ww if ch.isalnum()) == word:
            k += 1
            if k == n: return s
    raise KeyError(word)
person, xmark, money = S2.person, SN.xmark, SN.money
REST, SHR, POINT = S2.REST, S2.SHR, S2.POINT
UPA = dict(L=(118, 160, False), R=(118, 160, False)); HUG = dict(L=(35, -83, True), R=(35, -83, True)); OFFER = dict(L=(6, 4, False), R=(70, 80, False))
SUIT = dict(random_casual("man", 41, ME), top=H_("#1b1a24"), top2=H_("#121118")); TUTOR = dict(random_casual("man", 52, ME), top=H_("#8a6a4a"), top2=H_("#74583c"))


def sign(c, x, y, s, top, big, col="#e23b3b", bigsize=None):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 10, OLC)
    A.poly([(-300, -300), (300, -300), (300, 330), (-300, 330)], H_("#ffffff")); A.poly([(-300, -300), (300, -300), (300, -170), (-300, -170)], H_(col))
    outline_text(c, top, 0, -205, 80, "#ffffff", 8); outline_text(c, big, 0, 130, bigsize or (240 if len(big) < 3 else 120), "#1d1b33", 0); c.restore()


def stamp(c, x, y, s, txt, k, col="#e23b3b"):
    if k <= 0: return
    q = 1 + 1.5 * (1 - min(1, k)); c.save(); c.translate(x, y); c.rotate(-.18); c.scale(s * q, s * q)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(120); wd = c.text_extents(txt)[2] + 80
    c.rectangle(-wd / 2, -95, wd, 150); c.set_source_rgba(*H_(col), min(1, k)); c.set_line_width(16); c.stroke()
    outline_text(c, txt, 0, 20, 120, col, 0); c.restore()


def cloud(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC)
    for i in range(14):
        rx = -150 + (i * 37) % 300; ry = (60 + (lt * 900 + i * 71) % 400)
        c.move_to(rx, ry); c.line_to(rx - 10, ry + 40); c.set_source_rgb(*H_("#5aa9ff")); c.set_line_width(8); c.stroke()
    A.shape(lambda q: (q.move_to(-200, 40), q.curve_to(-260, -40, -160, -120, -90, -70), q.curve_to(-60, -160, 80, -160, 100, -70), q.curve_to(190, -110, 260, 0, 200, 40), q.close_path()), H_("#8d97ad"))
    c.restore()


def snow(c, lt, n=60, seed=3):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(0, W); sp = rnd.uniform(120, 260); y = (rnd.uniform(0, H) + lt * sp) % H
        c.arc(x + 20 * math.sin(lt * 2 + i), y, rnd.uniform(6, 13), 0, 6.3); c.set_source_rgba(1, 1, 1, .9); c.fill()


def wallet(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.poly([(-200, -20), (200, -20), (190, 140), (-190, 140)], H_("#8a5a2b")); A.poly([(-200, -20), (200, -20), (230, -150), (-230, -150)], H_("#a8743f"))
    A.poly([(-150, -20), (150, -20), (150, 60), (-150, 60)], H_("#5e3c1c"))
    my = -200 - 160 * (lt % 1.6); mx = 60 * math.sin(lt * 5); fl = abs(math.sin(lt * 18))
    for sx in (-1, 1): A.ell(mx + sx * 40 * (0.4 + .6 * fl), my, 40 * (0.4 + .6 * fl), 28, H_("#c9c3b8"))
    A.ell(mx, my, 10, 26, H_("#6e6658")); c.restore()


def listpaper(c, x, y, s, lt, t0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(.05); A = Art(c, 8, OLC)
    A.poly([(-230, -300), (230, -300), (230, 300), (-230, 300)], H_("#fffdf2")); outline_text(c, "2027 GOALS", 0, -210, 64, "#e23b3b", 0)
    for i, it in enumerate(("GYM", "NO SUGAR", "READ")):
        yy = -90 + i * 120; outline_text(c, it, 0, yy + 20, 62, "#1d1b33", 0)
        k = clamp((lt - t0 - i * .25) / .2)
        if k > 0: c.move_to(-170, yy); c.line_to(-170 + 340 * k, yy); c.set_source_rgb(*H_("#e23b3b")); c.set_line_width(14); c.stroke()
    c.restore()


def board(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 12, OLC)
    A.poly([(-430, -260), (430, -260), (430, 260), (-430, 260)], H_("#2f5d46"))
    outline_text(c, "[W+(D-d)] x T^Q", 0, -50, 84, "#ffffff", 0); c.move_to(-360, 10); c.line_to(360, 10); c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.stroke()
    outline_text(c, "M x Na", 0, 120, 84, "#ffffff", 0); c.restore()


def paper_news(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 8, OLC)
    A.poly([(-330, -220), (330, -220), (330, 220), (-330, 220)], H_("#f4f1e8")); outline_text(c, "THE DAILY NEWS", 0, -150, 50, "#1d1b33", 0)
    c.move_to(-300, -120); c.line_to(300, -120); c.set_source_rgb(*OLC); c.set_line_width(5); c.stroke()
    outline_text(c, "SADDEST DAY", 0, -30, 92, "#1d1b33", 0); outline_text(c, "OF THE YEAR!", 0, 70, 80, "#e23b3b", 0)
    for i in range(3): c.rectangle(-290, 120 + i * 30, 580, 12); c.set_source_rgb(.75, .73, .68); c.fill()
    c.restore()


def beachposter(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.poly([(-200, -260), (200, -260), (200, 260), (-200, 260)], H_("#7fd4ff")); A.poly([(-200, 120), (200, 120), (200, 260), (-200, 260)], H_("#ffd98a"))
    A.ell(90, -140, 60, 60, H_("#ffd23f")); outline_text(c, "BOOK NOW!", 0, 40, 64, "#e23b3b", 6); c.restore()


def office(c):
    P.wall(c, -300, -300, W + 300, 1650, "paint", "#e9eef7"); P.floor(c, -300, 1650, W + 300, H + 300, "wood", "#b9a27e")


def S_hook(c, lt, k):           # Today is the saddest day of the year, and a travel company made it up.
    bg(c, "#8fa8d8", "#4d6aa8"); cloud(c, 540, 900, 1.2, lt); ground(c, 1900)
    person(c, "kid", ME, 540, 1960, 1.05, lt, "sad", REST); stamp(c, 540, 650, 1.0, "MADE UP", (lt - wt_("made")) / .25)
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "SADDEST DAY", 0, -60, 105, "#ffffff", 14); outline_text(c, "OF THE YEAR?", 0, 70, 115, "#7fd4ff", 18); c.restore()
def S_name(c, lt, k):           # It's called Blue Monday. And it sounds real.
    bg(c, "#cfe0ff", "#9dbcf2"); ground(c, 1900); sign(c, 700, 1100, .85 * popk(lt, .1) + .001, "JAN 18", "BLUE MONDAY", "#2d6ad8", 64)
    person(c, "kid", ME, 250, 1960, .95, lt, "unsure", SHR)
    return ("BLUE MONDAY", .1)
def S_cold(c, lt, k):           # It's freezing,
    bg(c, "#b9d4f0", "#e8f2fb"); snow(c, lt); ground(c, 1900)
    person(c, "kid", ME, 540, 2350, 1.6, lt, "scared", HUG, shake=3)
    return ("FREEZING", .05)
def S_dark(c, lt, k):           # it's dark by dinner,
    P.wall(c, -300, -300, W + 300, 1650, "paint", "#5b5478"); P.floor(c, -300, 1650, W + 300, H + 300, "wood", "#7a6448")
    P.window(c, 700, 760, 1.2, "night"); P.wall_clock(c, 240, 560, 1.0, 5, 0)
    P.table(c, 540, 1900, 1.4, "#b07a45"); person(c, "kid", ME, 300, 2050, 1.0, lt, "tired", REST)
    return ("DARK BY 5PM", .05)
def S_money(c, lt, k):          # your Christmas money's gone,
    bg(c, "#e9f7e4", "#bfe6b3"); ground(c, 1900); wallet(c, 700, 1300, 1.1, lt)
    person(c, "kid", ME, 280, 1960, .95, lt, "sad", SHR)
    return ("MONEY GONE", .05)
def S_goal(c, lt, k):           # and your New Year's resolution is already dead.
    bg(c, "#fff1d6", "#ffd59a"); ground(c, 1900); listpaper(c, 700, 1150, 1.0, lt, .3)
    person(c, "kid", ME, 250, 1960, .95, lt, "tired", REST)
    return (None, 0)
def S_formula(c, lt, k):        # There's even a math formula that proves it.
    office(c); board(c, 540, 900, 1.1); person(c, "kid", ME, 540, 2150, 1.1, lt, "shocked", SHR)
    return ("A FORMULA?", .1)
def S_except(c, lt, k):         # Except... it doesn't.
    office(c); board(c, 540, 900, 1.1); xmark(c, 540, 900, 2.2, (lt - .3) / .3)
    person(c, "kid", ME, 540, 2150, 1.1, lt, "smug", dict(L=(30, 128, False), R=(42, -55, False)))
    return (None, 0)
def S_2005(c, lt, k):           # Back in two thousand and five, a travel company wanted more people booking trips.
    office(c); beachposter(c, 300, 900, 1.0); sign(c, 800, 860, .55 * popk(lt, .1) + .001, "YEAR", "2005", "#1d63c9", 170)
    person(c, "man", SUIT, 560, 1950, 1.05, lt, "smug", OFFER, 6)
    return ("A TRAVEL COMPANY", .3)
def S_paid(c, lt, k):           # So it paid a university tutor to put his name on a sad-day formula,
    office(c); person(c, "man", TUTOR, 760, 1950, .95, lt, "happy", OFFER, 7); person(c, "man", SUIT, 300, 1950, .95, lt, "smug", OFFER, 6)
    money(c, 540, 1300 - 40 * abs(math.sin(lt * 3)), .8)
    return ("PAID A TUTOR", .1)
def S_news(c, lt, k):           # sent it to the news, and newspapers everywhere printed it.
    bg(c, "#ffe08a", "#ff9f43"); burst(c, 540, 1000, 1, 600, "#fff3b0", 16)
    e = ease(clamp(lt / 1.0)); paper_news(c, 540, 1000, .25 + 1.15 * e, (1 - e) * 6.3 * 2)
    for i in range(int(lt * 3)):
        rr = random.Random(i); paper_news(c, rr.uniform(150, 930), rr.uniform(1350, 1800), .45, rr.uniform(-.4, .4))
    return (None, 0)
def S_closed(c, lt, k):         # The company shut down years ago.
    bg(c, "#cfd6e0", "#aab4c3"); A = Art(c, 8, OLC); A.poly([(120, 1700), (960, 1700), (960, 700), (120, 700)], H_("#9aa3b5"))
    A.poly([(300, 1700), (780, 1700), (780, 1150), (300, 1150)], H_("#5e6678"))
    for i in range(3): c.save(); c.translate(540, 1300 + i * 140); c.rotate((-1) ** i * .12); A.poly([(-300, -30), (300, -30), (300, 30), (-300, 30)], H_("#b07a45")); c.restore()
    sign(c, 540, 900, .5, "SKY TRAVEL", "CLOSED", "#555a66", 110)
    tx = -200 + (lt * 500) % 1500; c.save(); c.translate(tx, 1780); c.rotate(lt * 6); A.ell(0, 0, 70, 70, H_("#c8a46a")); c.restore()
    return ("SHUT DOWN", .05)
def S_still(c, lt, k):          # But its fake sad day is still here.
    bg(c, "#cfe0ff", "#9dbcf2"); ground(c, 1900); phone(c, 740, 1200, 2.4, .06)
    c.save(); c.translate(740, 1200); c.rotate(.06); c.scale(1.5, 1.5); outline_text(c, "TODAY:", 0, -60, 40, "#ffffff", 5); outline_text(c, "BLUE", 0, 10, 52, "#7fd4ff", 5); outline_text(c, "MONDAY", 0, 70, 40, "#7fd4ff", 5); c.restore()
    person(c, "kid", ME, 280, 1960, .95, lt, "unsure", SHR)
    return ("STILL HERE", .1)
def S_ask(c, lt, k):            # So what made you smile today?
    bg(c, "#fff8c4", "#ffd84a"); sparkles(c, 540, 1150, lt, 12, 420, 1.3, 6); ground(c, 1900)
    person(c, "kid", ME, 540, 2000, 1.25, lt, "happy", UPA, hop=14)
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 330); c.scale(q, q)
    outline_text(c, "WHAT MADE YOU", 0, -60, 100, "#ffffff", 14); outline_text(c, "SMILE TODAY?", 0, 70, 115, "#ffb020", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (wt_("Its"), S_name, "pan_r", False), (wt_("Its", 2), S_cold, "push", False), (wt_("its"), S_dark, "pan_l", False),
         (wt_("your"), S_money, "tilt_up", False), (wt_("and", 2), S_goal, "push", False), (wt_("Theres"), S_formula, "pull", False), (wt_("Except"), S_except, "crash", True),
         (wt_("Back"), S_2005, "pan_r", False), (wt_("So"), S_paid, "push", False), (wt_("sent"), S_news, "crash", True), (wt_("The"), S_closed, "pan_l", False),
         (wt_("But"), S_still, "push", False), (wt_("So", 2), S_ask, "pull", True)]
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
