"""A Sugar Cube Of This Star Weighs A Billion Tons (Fri 15 Jan 2027 08:00): neutron star what-if. Came-True style.
python3 neutron.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import says as S2
import eclipse as EC
import wish as Wm
from wish import *
from fx import speedlines

WORDS = json.load(open("/home/claude/neutron/words.json")); Wm.WORDS = WORDS
def wt_(word, n=1):
    k = 0
    for ww, s, e in WORDS:
        if "".join(ch for ch in ww if ch.isalnum()) == word:
            k += 1
            if k == n: return s
    raise KeyError(word)
person, stars, SCI = S2.person, EC.stars, EC.SCI
REST, SHR, POINT = S2.REST, S2.SHR, S2.POINT
UPA = dict(L=(118, 160, False), R=(118, 160, False)); ARMS = dict(L=(30, 60, False), R=(30, 60, False)); OFFER = dict(L=(6, 4, False), R=(70, 80, False))


def space(c, lt): bg(c, "#04051a", "#1a1442"); stars(c, lt, 1, 90, 21, ymax=1900)


def glow(c, x, y, r, col=(.6, .8, 1), a=.7):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); c.arc(x, y, r, 0, 6.3); c.set_source(g); c.fill()


def nstar(c, x, y, r, lt):
    an = lt * 2.2
    for s in (1, -1):
        c.save(); c.translate(x, y); c.rotate(an + (0 if s > 0 else math.pi)); c.move_to(0, 0); c.line_to(-r * .5, -r * 6); c.line_to(r * .5, -r * 6); c.close_path()
        g = cairo.LinearGradient(0, 0, 0, -r * 6); g.add_color_stop_rgba(0, .7, .85, 1, .8); g.add_color_stop_rgba(1, .7, .85, 1, 0); c.set_source(g); c.fill(); c.restore()
    glow(c, x, y, r * 3.2); A = Art(c, 8, OLC); A.ell(x, y, r, r, H_("#e8f4ff")); c.arc(x - r * .3, y - r * .3, r * .35, 0, 6.3); c.set_source_rgba(1, 1, 1, .8); c.fill()


def cube(c, x, y, s, lt):
    glow(c, x, y, 220 * s, (.6, .85, 1), .8); c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC)
    A.poly([(-80, -40), (0, -85), (80, -40), (0, 5)], H_("#ffffff")); A.poly([(-80, -40), (0, 5), (0, 95), (-80, 50)], H_("#bfe3ff")); A.poly([(80, -40), (0, 5), (0, 95), (80, 50)], H_("#8ecbff"))
    for i in range(4): a = lt * 3 + i * 1.57; c.arc(math.cos(a) * 120, math.sin(a) * 60, 6, 0, 6.3); c.set_source_rgba(.8, .95, 1, .9); c.fill()
    c.restore()


def bathscale(c, x, y, s, crack):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC)
    A.poly([(-260, -40), (260, -40), (240, 80), (-240, 80)], H_("#e9eef2")); A.poly([(-180, -25), (180, -25), (180, 40), (-180, 40)], H_("#1d1b33"))
    outline_text(c, "1,000,000,000 T", 0, 25, 44, "#ff5a5a", 0)
    if crack > 0:
        c.set_source_rgb(*OLC); c.set_line_width(6); rnd = random.Random(2)
        for i in range(int(6 * crack)): x0 = rnd.uniform(-220, 220); c.move_to(x0, -40); c.line_to(x0 + rnd.uniform(-40, 40), 10); c.line_to(x0 + rnd.uniform(-60, 60), 80)
        c.stroke()
    c.restore()


def skyline(c, y, col="#2a2f5a"):
    A = Art(c, 6, OLC)
    for x, w, h in ((-20, 120, 260), (100, 90, 380), (190, 130, 300), (320, 80, 450), (400, 140, 330), (540, 100, 520), (640, 130, 280), (770, 90, 400), (860, 140, 310), (1000, 110, 360)):
        A.poly([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], H_(col))


def layers(c, off):
    bands = (("#1d1b33", 3000), ("#c9a77c", 180), ("#7a5330", 420), ("#8d939e", 700), ("#6d727c", 900), ("#8d939e", 900))
    y = -off - 3000
    for col, h in bands:
        c.rectangle(-300, y, W + 600, h); c.set_source_rgb(*H_(col)); c.fill(); y += h


def S_hook(c, lt, k):           # A sugar cube of this star weighs a billion tons.
    space(c, lt); bathscale(c, 540, 1500, 1.5, clamp((lt - .8) / .8)); cube(c, 540, 1350 + 8 * math.sin(lt * 20) * (lt > .8), 1.2, lt)
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "THIS SUGAR CUBE", 0, -60, 95, "#ffffff", 14); outline_text(c, "WEIGHS 1 BILLION TONS", 0, 60, 80, "#7fd4ff", 14); c.restore()
def S_star(c, lt, k):           # It's called a neutron star.
    space(c, lt); nstar(c, 540, 1050, 110, lt)
    return ("NEUTRON STAR", .1)
def S_crush(c, lt, k):          # A dead star, crushed so hard
    space(c, lt); e = ease(clamp(lt / 1.2)); r = 420 - 330 * e
    glow(c, 540, 1050, r * 1.8, (1, .5, .3), .6); A = Art(c, 8, OLC); A.ell(540, 1050, r, r, mix_col(e))
    if e > .2: speedlines(c, W, H, lt, 540, 1050, .3 * e)
    return ("CRUSHED", .1)
def mix_col(e): a, b = H_("#ff6a3d"), H_("#e8f4ff"); return tuple(a[i] + (b[i] - a[i]) * e for i in range(3))
def S_city(c, lt, k):           # that more than our whole sun fits inside a ball the size of a city.
    bg(c, "#0b1030", "#3a2f6e"); stars(c, lt, 1, 50, 4, ymax=1000); skyline(c, 1700); c.rectangle(-300, 1700, W + 600, 500); c.set_source_rgb(*H_("#1a1d3a")); c.fill()
    nstar(c, 540, 1250, 170, lt); outline_text(c, "= MORE THAN 1 SUN", 540, 1000, 60, "#ffd23f", 8)
    return ("CITY-SIZED", .1)
def S_offer(c, lt, k):          # Now imagine someone hands you one sugar cube of it...
    bg(c, "#e4f6ff", "#a9d8ff"); ground(c, 1900, 600)
    person(c, "man", SCI, 330, 1900, 1.0, lt, "smug", OFFER, 4); cube(c, 500, 1250, .6, lt)
    person(c, "kid", ME, 800, 1900, .9, lt, "unsure", SHR)
    return ("ONE SUGAR CUBE", .2)
def S_squish(c, lt, k):         # and it somehow stays squished.
    space(c, lt); cube(c, 540, 1050, 2.2, lt)
    for i in range(6):
        a = i * 1.047 + lt; d = 420 - 60 * math.sin(lt * 6)
        c.move_to(540 + math.cos(a) * d, 1050 + math.sin(a) * d); c.line_to(540 + math.cos(a) * (d - 90), 1050 + math.sin(a) * (d - 90)); c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.stroke()
    return ("STILL SQUISHED", .1)
def S_hold(c, lt, k):           # You can't hold it.
    bg(c, "#ffb48c", "#e2534a"); ground(c, 1850)
    person(c, "kid", ME, 540, 2350, 1.6, lt, "shocked", dict(L=(6, 4, False), R=(70, 80, False)), shake=4); cube(c, 800, 1400, .9, lt)
    return ("TOO HEAVY", .05)
def S_rip(c, lt, k):            # It rips straight through your hand.
    bg(c, "#ffb48c", "#e2534a"); ground(c, 1850); e = ease(clamp(lt / .5))
    person(c, "kid", ME, 540, 2350, 1.6, lt, "scared", ARMS, shake=6); cube(c, 800, 1400 + 800 * e, .9, lt); speedlines(c, W, H, lt, 800, 1900, .25)
    return (None, 0)
def S_floor(c, lt, k):          # It punches through the floor, the ground, the rock...
    fl, gr, ro = (wt_(w) - wt_("It", 2) for w in ("floor", "ground", "rock"))
    off = -1010 + 300 * ease(clamp((lt - gr + .3) / .4)) + 480 * ease(clamp((lt - ro + .3) / .4)) + 60 * lt
    layers(c, off); c.move_to(540, -100); c.line_to(540, 1100); c.set_source_rgb(.05, .05, .1); c.set_line_width(40); c.stroke()
    cube(c, 540, 1100, .9, lt); speedlines(c, W, H, lt, 540, 1100, .3)
    lab = "FLOOR" if lt < gr else "GROUND" if lt < ro else "ROCK"
    return (lab, 0)
def S_fall(c, lt, k):           # and keeps falling, all the way down to the center of the Earth.
    space(c, lt); A = Art(c, 9, OLC)
    for r, col in ((440, "#3fa7ff"), (420, "#b5824a"), (330, "#ff7a2e"), (200, "#ffb020"), (100, "#fff1a8")): A.ell(540, 1100, r, r, H_(col))
    e = ease(clamp(lt / 2.2)); c.move_to(540, 660); c.line_to(540, 660 + 440 * e); c.set_source_rgb(.05, .05, .1); c.set_line_width(14); c.stroke(); cube(c, 540, 660 + 440 * e, .35, lt)
    return ("TO THE CENTER", .1)
def S_stay(c, lt, k):           # And that's where it stays. Forever.
    space(c, lt); A = Art(c, 9, OLC)
    for r, col in ((440, "#3fa7ff"), (420, "#b5824a"), (330, "#ff7a2e"), (200, "#ffb020"), (100, "#fff1a8")): A.ell(540, 1100, r, r, H_(col))
    cube(c, 540, 1100, .35 + .05 * math.sin(lt * 4), lt)
    return ("FOREVER", wt_("Forever") - wt_("And"))
def S_ask(c, lt, k):            # Would you dare to touch it?
    space(c, lt); cube(c, 700, 1250, 1.1, lt); person(c, "kid", ME, 330, 2000, 1.05, lt, "unsure", dict(L=(6, 4, False), R=(70, 80, False)))
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "WOULD YOU DARE", 0, -60, 100, "#ffffff", 14); outline_text(c, "TO TOUCH IT?", 0, 70, 115, "#7fd4ff", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (wt_("Its"), S_star, "push", True), (wt_("A", 2), S_crush, "pull", False), (wt_("that"), S_city, "tilt_up", False),
         (wt_("Now"), S_offer, "pan_r", False), (wt_("and"), S_squish, "push", False), (wt_("You"), S_hold, "crash", False), (wt_("It"), S_rip, "tilt_down", True),
         (wt_("It", 2), S_floor, "push", False), (wt_("and", 2), S_fall, "pull", False), (wt_("And"), S_stay, "push", False), (wt_("Would"), S_ask, "pan_l", False)]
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
