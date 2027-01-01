"""A Man Sold The Eiffel Tower (Wed 13 Jan 2027 08:00): Victor Lustig, 1925, told with "you" as the scrap dealer. Came-True style.
python3 eiffel.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import says as S2
import bluemon as BM
import wish as Wm
from wish import *

WORDS = json.load(open("/home/claude/eiffel/words.json")); Wm.WORDS = WORDS
def wt_(word, n=1):
    k = 0
    for ww, s, e in WORDS:
        if "".join(ch for ch in ww if ch.isalnum()) == word:
            k += 1
            if k == n: return s
    raise KeyError(word)
person, sign, stamp, money = S2.person, BM.sign, BM.stamp, BM.money
REST, SHR, POINT = S2.REST, S2.SHR, S2.POINT
UPA = dict(L=(118, 160, False), R=(118, 160, False)); ARMS = dict(L=(30, 60, False), R=(30, 60, False)); OFFER = dict(L=(6, 4, False), R=(70, 80, False))
IDEA = dict(L=(30, 128, False), R=(42, -55, False)); HIDE = dict(L=(35, -83, True), R=(35, -83, True))
CON = dict(random_casual("man", 41, ME), top=H_("#1b1a24"), top2=H_("#121118"))
YOU = dict(random_casual("man", 29, ME), top=H_("#7a5a3a"), top2=H_("#654a2f"))


def tower(c, x, gy, s, skycol, rust=0.0):
    c.save(); c.translate(x, gy); c.scale(s, s); A = Art(c, 8, OLC); col = H_("#8a6a4a"); dk = H_("#5e4630")
    pts = [(-300, 0), (-230, -140), (-170, -280), (-120, -420), (-90, -560), (-50, -760), (-25, -930), (-8, -1000), (0, -1060)]
    A.poly(pts + [(-px, py) for px, py in reversed(pts)], col)
    c.save(); c.translate(0, 0); c.scale(1, .9); c.arc(0, 0, 150, math.pi, 2 * math.pi); c.restore(); c.set_source_rgb(*skycol); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(8); c.stroke()
    for y0, y1, w0, w1 in ((-150, -280, 235, 170), (-290, -560, 165, 90), (-570, -930, 88, 25)):
        n = 4 if y0 > -300 else 5
        for i in range(n):
            ya, yb = y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + 1) / n; wa, wb = w0 + (w1 - w0) * i / n, w0 + (w1 - w0) * (i + 1) / n
            c.move_to(-wa, ya); c.line_to(wb, yb); c.move_to(wa, ya); c.line_to(-wb, yb)
        c.set_source_rgb(*dk); c.set_line_width(5); c.stroke()
    for y, w in ((-280, 195), (-560, 110)): A.poly([(-w, y + 18), (w, y + 18), (w, y - 18), (-w, y - 18)], dk)
    if rust > 0:
        rnd = random.Random(4)
        for i in range(int(14 * rust)): ry = rnd.uniform(-900, -100); rw = 250 * (1 + ry / 1060); A.ell(rnd.uniform(-rw * .6, rw * .6), ry, 22, 16, H_("#d9622b"))
    c.restore()


def salesign(c, x, y, s, txt, lt=0.0):
    c.save(); c.translate(x, y); c.rotate(.06 * math.sin(lt * 3)); c.scale(s, s); A = Art(c, 8, OLC)
    c.move_to(-120, -160); c.line_to(0, -260); c.line_to(120, -160); c.set_source_rgb(*OLC); c.set_line_width(6); c.stroke()
    A.poly([(-230, -160), (230, -160), (230, 20), (-230, 20)], H_("#ffffff")); outline_text(c, txt, 0, -40, 78 if len(txt) < 10 else 56, "#e23b3b", 0); c.restore()


def hotel(c, lt):
    P.wall(c, -300, -300, W + 300, 1650, "paint", "#e8d3a8"); P.floor(c, -300, 1650, W + 300, H + 300, "wood", "#8a5a2b")
    A = Art(c, 6, OLC); c.move_to(540, 0); c.line_to(540, 560); c.set_source_rgb(*OLC); c.set_line_width(6); c.stroke()
    A.ell(540, 590, 180, 40, H_("#ffd23f"))
    for i in range(7): A.ell(400 + i * 47, 650, 14, 24, H_("#fff3b0"))


def scrapyard(c):
    bg(c, "#c9d6e3", "#eef2f6"); c.rectangle(-300, 1650, W + 600, 600); c.set_source_rgb(*H_("#a89580")); c.fill(); A = Art(c, 7, OLC)
    A.poly([(-80, 1700), (360, 1700), (240, 1260), (60, 1330)], H_("#8d939e")); A.poly([(700, 1700), (1160, 1700), (1040, 1200), (820, 1300)], H_("#7b818c"))
    for x, y in ((120, 1620), (930, 1600), (260, 1500)): A.ell(x, y, 60, 60, H_("#2d2f38")); A.ell(x, y, 25, 25, H_("#a89580"))
    A.poly([(380, 900), (700, 900), (700, 1040), (380, 1040)], H_("#ffd23f")); outline_text(c, "SCRAP", 540, 995, 80, "#1d1b33", 0)
    c.move_to(420, 1040); c.line_to(420, 1650); c.move_to(660, 1040); c.line_to(660, 1650); c.set_source_rgb(*OLC); c.set_line_width(14); c.stroke()


def envelope(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC)
    A.poly([(-280, -180), (280, -180), (280, 180), (-280, 180)], H_("#f4ead8")); A.poly([(-280, -180), (0, 40), (280, -180)], H_("#e8dcc4")); A.ell(0, 40, 48, 48, H_("#c0392b"))
    c.restore()


def puff(c, x, y, k):
    if k <= 0 or k >= 1.4: return
    rnd = random.Random(3)
    for i in range(12):
        a = rnd.uniform(0, 6.3); d = 220 * k * rnd.uniform(.4, 1); r = 60 + 90 * k
        c.arc(x + math.cos(a) * d, y + math.sin(a) * d * .7, r, 0, 6.3); c.set_source_rgba(.85, .85, .9, max(0, .9 - .6 * k)); c.fill()


SKY = H_("#9fd3ff")
def paris(c, lt, rust=0.0, top="#9fd3ff", bot="#fde7c2"):
    bg(c, top, bot); A = Art(c, 7, OLC)
    for x, w, h, col in ((-40, 280, 360, "#e9d9bd"), (220, 240, 300, "#dcc9a8"), (760, 260, 340, "#e9d9bd"), (980, 240, 280, "#dcc9a8")):
        A.poly([(x, 1760), (x + w, 1760), (x + w, 1760 - h), (x, 1760 - h)], H_(col)); A.poly([(x - 10, 1760 - h), (x + w + 10, 1760 - h), (x + w - 30, 1760 - h - 80), (x + 30, 1760 - h - 80)], H_("#6d7b8f"))
    c.rectangle(-300, 1760, W + 600, 400); c.set_source_rgb(*H_("#c9b48f")); c.fill()


def S_hook(c, lt, k):           # A man once sold the Eiffel Tower... and got away with it.
    paris(c, lt); tower(c, 540, 1770, 1.15, H_("#f6dcb8")); salesign(c, 540, 1130, .95 * popk(lt, .3) + .001, "SOLD!", lt)
    person(c, "man", CON, 860, 2000, .95, lt, "smug", IDEA, 6); money(c, 940, 1560, .6)
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "HE SOLD THE", 0, -60, 105, "#ffffff", 14); outline_text(c, "EIFFEL TOWER", 0, 70, 120, "#ffd23f", 18); c.restore()
def S_1925(c, lt, k):           # It's nineteen twenty-five.
    paris(c, lt, 0, "#e8d8b8", "#f6ecd8"); tower(c, 540, 1770, .9, H_("#f2e6cf")); sign(c, 540, 820, .5 * popk(lt, .1) + .001, "YEAR", "1925", "#7a5a3a", 150)
    return ("PARIS", .1)
def S_yard(c, lt, k):           # You run a scrap metal business in Paris,
    scrapyard(c); person(c, "man", YOU, 540, 2000, 1.05, lt, "happy", SHR, 3)
    return ("THAT'S YOU", .1)
def S_letter(c, lt, k):         # and a letter arrives from the government. Top secret.
    bg(c, "#f3e3c8", "#e1c9a0"); envelope(c, 540, 1050, 1.3 * popk(lt, .1) + .001); stamp(c, 560, 1050, 1.0, "TOP SECRET", (lt - (wt_("Top") - wt_("and", 2))) / .25)
    person(c, "man", YOU, 180, 2100, .9, lt, "shocked", ARMS, 3)
    return ("A LETTER", .05)
def S_hotel(c, lt, k):          # At a fancy hotel, a man in a perfect suit
    hotel(c, lt); person(c, "man", CON, 620, 1950, 1.1, lt, "smug", dict(L=(6, 4, False), R=(42, -55, False)), 6); sparkles(c, 620, 1300, lt, 6, 260, 1, 3)
    return ("FANCY HOTEL", .1)
def S_rust(c, lt, k):           # tells you the tower is rusting, it costs too much,
    hotel(c, lt); A = Art(c, 8, OLC); A.poly([(300, 1700), (320, 700), (780, 700), (800, 1700)], H_("#fffdf2"))
    tower(c, 550, 1600, .8, H_("#fffdf2"), clamp(lt / 1.2)); person(c, "man", CON, 900, 2000, .9, lt, "unsure", POINT, 6)
    return ("RUSTING", .1)
def S_sale(c, lt, k):           # and Paris is selling it for scrap.
    paris(c, lt); tower(c, 540, 1770, 1.15, H_("#f6dcb8"), .6); salesign(c, 540, 1130, .95 * popk(lt, .15) + .001, "FOR SCRAP", lt)
    return (None, 0)
def S_bid(c, lt, k):            # To the highest bidder.
    hotel(c, lt)
    for i, x in enumerate((250, 540, 830)):
        kk = popk(lt, .1 + .15 * i); A = Art(c, 7, OLC); c.save(); c.translate(x, 1300 - 100 * kk); c.rotate(.1 * (i - 1))
        A.poly([(-10, 0), (10, 0), (10, 250), (-10, 250)], H_("#8a5a2b")); A.ell(0, -40, 100 * kk + 1, 100 * kk + 1, H_("#ffffff")); outline_text(c, "$" * (i + 1), 0, -15, 60, "#2bb55a", 0); c.restore()
    return ("HIGHEST BIDDER", .05)
def S_chosen(c, lt, k):         # You're chosen.
    bg(c, "#2b2a5c", "#1d1b33"); c.move_to(440, -50); c.line_to(640, -50); c.line_to(900, 2000); c.line_to(180, 2000); c.close_path(); c.set_source_rgba(1, .95, .6, .28); c.fill()
    person(c, "man", YOU, 540, 2000, 1.15, lt, "happy", UPA, 3, hop=14); confetti(c, W, H, lt, 0)
    return ("YOU'RE CHOSEN!", .05)
def S_pay(c, lt, k):            # You hand over a fortune...
    hotel(c, lt); person(c, "man", YOU, 280, 1980, .95, lt, "happy", OFFER, 3); person(c, "man", CON, 800, 1980, .95, lt, "smug", OFFER, 6)
    e = ease(clamp(lt / .9)); money(c, 420 + 220 * e, 1600, .8); money(c, 360 + 220 * e, 1700, .7)
    return ("A FORTUNE", .05)
def S_bribe(c, lt, k):          # plus a little bribe, because he asks nicely.
    hotel(c, lt); person(c, "man", CON, 540, 2350, 1.6, lt, "smug", IDEA, 6)
    money(c, 830, 1300, .5 * popk(lt, .3) + .001)
    return ("+ A BRIBE", .1)
def S_gone(c, lt, k):           # Then he vanishes.
    hotel(c, lt)
    if lt < .35: person(c, "man", CON, 700, 1980, .95, lt, "smug", REST, 6)
    puff(c, 700, 1500, (lt - .25) / .8); person(c, "man", YOU, 250, 1980, .95, lt, "shocked", ARMS, 3)
    return ("GONE", .4)
def S_shame(c, lt, k):          # And you're too embarrassed to tell anyone.
    bg(c, "#cfd6e0", "#aab4c3"); A = Art(c, 8, OLC); A.poly([(560, 1700), (1000, 1700), (1000, 900), (560, 900)], H_("#2d4a7a")); A.poly([(600, 760), (960, 760), (960, 880), (600, 880)], H_("#ffffff"))
    outline_text(c, "POLICE", 780, 850, 76, "#2d4a7a", 0); ground(c, 1900)
    person(c, "man", YOU, 330 - 120 * ease(k), 1980, 1.0, lt, "sad", HIDE, 3)
    return ("TOO EMBARRASSED", .1)
def S_back(c, lt, k):           # So months later, he comes back...
    hotel(c, lt); e = ease(clamp(lt / 1.0)); person(c, "man", CON, 1200 - 560 * e, 1980, 1.0, lt, "smug", IDEA, 6)
    return ("MONTHS LATER", .05)
def S_again(c, lt, k):          # and tries to sell it again.
    paris(c, lt, 0, "#ffb48c", "#ffe3c2"); tower(c, 540, 1770, 1.15, H_("#ffe3c2"), .6); salesign(c, 540, 1130, .95 * popk(lt, .15) + .001, "FOR SALE AGAIN", lt)
    person(c, "man", CON, 880, 2000, .95, lt, "smug", OFFER, 6)
    return ("AGAIN?!", .3)
def S_ask(c, lt, k):            # Would you have fallen for it?
    paris(c, lt); tower(c, 540, 1770, 1.15, H_("#f6dcb8")); salesign(c, 540, 1130, .95, "SOLD!", lt)
    person(c, "man", YOU, 240, 2000, .95, lt, "unsure", SHR, 3); react(c, 330, 1250, "idea", clamp(lt / .3), .8)
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "WOULD YOU HAVE", 0, -60, 100, "#ffffff", 14); outline_text(c, "FALLEN FOR IT?", 0, 70, 110, "#ffd23f", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (wt_("Its"), S_1925, "pull", False), (wt_("You"), S_yard, "pan_r", False), (wt_("and", 2), S_letter, "push", False),
         (wt_("At"), S_hotel, "pan_l", False), (wt_("tells"), S_rust, "push", False), (wt_("and", 3), S_sale, "tilt_up", False), (wt_("To"), S_bid, "pull", False),
         (wt_("Youre"), S_chosen, "crash", True), (wt_("You", 2), S_pay, "pan_r", False), (wt_("plus"), S_bribe, "push", False), (wt_("Then"), S_gone, "crash", True),
         (wt_("And"), S_shame, "pan_l", False), (wt_("So"), S_back, "push", False), (wt_("and", 4), S_again, "crash", False), (wt_("Would"), S_ask, "pull", False)]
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
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(a[2], np.vstack([np.hstack(tiles[r:r + 8]) for r in range(0, len(tiles), 8)])); sys.exit()
    f0, f1, out = int(a[1]), int(a[2]), a[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(Wm.frame(i).tobytes())
    p.stdin.close(); p.wait()
