"""Australia Went To War With Emus... And Lost (Tue 19 Jan 2027 08:00). Absurd true history, no shooting on screen. Came-True style.
python3 emu.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import says as S2
import bluemon as BM
import wish as Wm
from wish import *
from fx import speedlines

WORDS = json.load(open("/home/claude/emu/words.json")); Wm.WORDS = WORDS
def wt_(word, n=1):
    k = 0
    for ww, s, e in WORDS:
        if "".join(ch for ch in ww if ch.isalnum()) == word:
            k += 1
            if k == n: return s
    raise KeyError(word)
person, stamp, sign = S2.person, BM.stamp, BM.sign
REST, SHR, POINT = S2.REST, S2.SHR, S2.POINT
UPA = dict(L=(118, 160, False), R=(118, 160, False)); ARMS = dict(L=(30, 60, False), R=(30, 60, False)); IDEA = dict(L=(30, 128, False), R=(42, -55, False))
SOLD = dict(random_casual("man", 71, ME), top=H_("#6b7a3a"), top2=H_("#59662f"))
FARM = dict(random_casual("man", 29, ME), top=H_("#4a7fb5"), top2=H_("#3d6a98"))


def emu(c, x, gy, s, lt, run=0.0, face=1, peck=0.0):
    c.save(); c.translate(x, gy); c.scale(s * face, s); A = Art(c, 7, OLC); ph = lt * 14 + x * .01
    for i, sg in enumerate((1, -1)):
        sw = run * 40 * math.sin(ph + i * math.pi); A.limb([(-15 + i * 30, -190), (-10 + i * 30 + sw, -95), (i * 30 + sw * 1.5, 0)], 12, H_("#8a7a6a"))
    A.ell(0, -250, 120, 85, H_("#6e5a48"))
    for j in range(6): a = 2.4 + j * .25; c.move_to(-100 + 20 * j, -220); c.line_to(-130 + 18 * j, -170 + 8 * math.sin(ph + j)); c.set_source_rgb(*H_("#574535")); c.set_line_width(8); c.stroke()
    hx, hy = 110, -420 + 180 * peck
    A.limb([(80, -290), (100, -360), (hx, hy)], 22, H_("#7d8fa0")); A.ell(hx + 10, hy - 10, 34, 28, H_("#6e5a48")); A.poly([(hx + 35, hy - 12), (hx + 75, hy - 2), (hx + 35, hy + 6)], H_("#3d3a36"))
    A.ell(hx + 14, hy - 18, 8, 8, H_("#ffb020")); c.restore()


def wheat(c, y0, lt, n=40, seed=3):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(-40, W + 40); y = rnd.uniform(y0, H); h = rnd.uniform(90, 160); sw = 8 * math.sin(lt * 2 + i)
        c.move_to(x, y); c.line_to(x + sw, y - h); c.set_source_rgb(*H_("#c99a2e")); c.set_line_width(6); c.stroke(); c.save(); c.translate(x + sw, y - h); c.scale(1, 2.2); c.arc(0, 0, 14, 0, 6.3); c.restore(); c.set_source_rgb(*H_("#e8b93f")); c.fill()


def outback(c, top="#8fd3ff", bot="#ffe3a8", ground_col="#d9a35a"):
    bg(c, top, bot); c.rectangle(-300, 1500, W + 600, 700); c.set_source_rgb(*H_(ground_col)); c.fill()


def truck(c, x, gy, s, face=1):
    c.save(); c.translate(x, gy); c.scale(s * face, s); A = Art(c, 8, OLC)
    A.poly([(-300, -80), (80, -80), (80, -200), (-300, -200)], H_("#7a6a3a")); A.poly([(80, -80), (260, -80), (260, -180), (200, -300), (80, -300)], H_("#6b7a3a"))
    A.poly([(110, -200), (190, -200), (210, -270), (110, -270)], H_("#bfe3ff"))
    for wx in (-200, 170): A.ell(wx, -50, 60, 60, H_("#1d1b33")); A.ell(wx, -50, 24, 24, H_("#8d93a3"))
    c.restore()


def S_hook(c, lt, k):           # In nineteen thirty-two, Australia went to war with birds... and lost.
    outback(c)
    for i, (x, gy, sc) in enumerate(((160, 1560, .8), (420, 1600, .9), (700, 1580, .85), (930, 1620, .95), (300, 1750, 1.0), (620, 1790, 1.05), (880, 1820, 1.0))): emu(c, x, gy, sc, lt, 1.0, -1)
    person(c, "man", SOLD, 180, 2050, .8, lt, "shocked", UPA, 3, shake=3)
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "AUSTRALIA LOST", 0, -60, 105, "#ffffff", 14); outline_text(c, "A WAR TO BIRDS", 0, 70, 115, "#ffd23f", 18); c.restore()
def S_farm(c, lt, k):           # You're a wheat farmer, and twenty thousand emus are eating your crops.
    outback(c, "#9fd8ff", "#fff0c4", "#c99a2e"); wheat(c, 1450, lt, 50)
    for i, x in enumerate((420, 650, 880)): emu(c, x, 1640 + 30 * i, .8, lt, 0, -1, .5 + .5 * math.sin(lt * 6 + i))
    person(c, "man", FARM, 180, 2000, .9, lt, "shocked", ARMS, 3)
    return ("20,000 EMUS", .3)
def S_army(c, lt, k):           # So the army shows up.
    outback(c); e = ease(clamp(lt / 1.0)); truck(c, -300 + 760 * e, 1800, 1.2)
    return ("THE ARMY", .2)
def S_count(c, lt, k):          # Three soldiers. Two machine guns. Ten thousand bullets.
    outback(c, "#b8e2ff", "#f6e6c9")
    for i, x in enumerate((260, 540, 820)): person(c, "man", SOLD, x, 2000, .8, lt, "smug", REST, 3 + i)
    t2, t3 = wt_("Two") - wt_("Three"), wt_("Ten") - wt_("Three")
    sign(c, 250, 900, .42 * popk(lt, .05) + .001, "SOLDIERS", "3", "#6b7a3a"); sign(c, 540, 820, .42 * popk(lt, t2) + .001, "GUNS", "2", "#6b7a3a")
    sign(c, 830, 900, .42 * popk(lt, t3) + .001, "BULLETS", "10,000", "#6b7a3a", 110)
    return (None, 0)
def S_easy(c, lt, k):           # This should be easy.
    outback(c); person(c, "man", SOLD, 540, 2350, 1.6, lt, "smug", IDEA, 3)
    return ("EASY...", .05)
def S_split(c, lt, k):          # But the emus split into tiny groups and run in every direction.
    outback(c, "#ffd59a", "#ffe9c4"); e = ease(clamp(lt / 1.4))
    for i in range(8):
        a = i * .785 + .3; d = 80 + 520 * e; x = 540 + math.cos(a) * d; gy = 1700 + math.sin(a) * d * .35
        emu(c, x, gy, .6, lt, 1.0, 1 if math.cos(a) > 0 else -1)
    return ("EVERY DIRECTION", .2)
def S_jam(c, lt, k):            # The soldiers try an ambush... and a gun jams.
    outback(c, "#c9e9ff", "#f6e6c9"); A = Art(c, 8, OLC)
    for i in range(2): person(c, "man", SOLD, 300 + 200 * i, 1950, .8, lt, "smug" if lt < 1.2 else "shocked", REST, 3 + i)
    for bx in (180, 420, 640): A.ell(bx, 1720, 160, 110, H_("#5a8a3a"))
    jm = wt_("jams") - wt_("The"); stamp(c, 540, 1000, .8, "JAMMED!", (lt - jm) / .25)
    for i in range(3): emu(c, 1200 - 700 * clamp((lt - jm) / 1.2) + 200 * i, 1600, .6, lt, 1.0, -1)
    return ("AMBUSH", .1)
def S_truck(c, lt, k):          # They chase them with a truck... and the truck can't keep up.
    outback(c); speedlines(c, W, H, lt, 1200, 1500, .25); e = lt
    for i in range(3): emu(c, 760 + 110 * i + 60 * math.sin(lt * 2 + i), 1700 + 40 * (i % 2), .7, lt, 1.0, 1)
    truck(c, 250 - 90 * clamp(lt / 3), 1850, 1.0)
    return ("CAN'T KEEP UP", wt_("cant") - wt_("They") - .2)
def S_home(c, lt, k):           # After about a week, the army packs up and goes home.
    bg(c, "#ff9f6b", "#ffd59a"); c.rectangle(-300, 1500, W + 600, 700); c.set_source_rgb(*H_("#c98a4a")); c.fill()
    truck(c, 540 - 700 * ease(clamp(lt / 2.6)), 1800, 1.0, -1); A = Art(c, 6, OLC); fx = 540 - 700 * ease(clamp(lt / 2.6)) + 250
    c.move_to(fx, 1600); c.line_to(fx, 1380); c.set_source_rgb(*OLC); c.set_line_width(8); c.stroke(); A.poly([(fx, 1380), (fx + 120, 1400), (fx, 1460)], H_("#ffffff"))
    return ("GAME OVER", .1)
def S_still(c, lt, k):          # And the emus are still eating your wheat.
    outback(c, "#9fd8ff", "#fff0c4", "#c99a2e"); wheat(c, 1450, lt, 50)
    for i, x in enumerate((330, 560, 800)): emu(c, x, 1640 + 30 * i, .8, lt, 0, -1 if i else 1, .5 + .5 * math.sin(lt * 6 + i))
    person(c, "man", FARM, 150, 2050, .85, lt, "sad", REST, 3)
    return ("STILL EATING", .1)
def S_ask(c, lt, k):            # Who would you have bet on?
    outback(c); emu(c, 760, 1800, 1.2, lt, 0, -1); person(c, "man", SOLD, 280, 2000, 1.0, lt, "unsure", SHR, 3)
    outline_text(c, "VS", 540, 1350, 140, "#ffd23f", 14)
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "WHO WOULD YOU", 0, -60, 100, "#ffffff", 14); outline_text(c, "HAVE BET ON?", 0, 70, 115, "#ffd23f", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (wt_("Youre"), S_farm, "pan_r", False), (wt_("So"), S_army, "push", False), (wt_("Three"), S_count, "pull", False),
         (wt_("This"), S_easy, "push", False), (wt_("But"), S_split, "crash", True), (wt_("The"), S_jam, "pan_l", False), (wt_("They"), S_truck, "pan_r", False),
         (wt_("After"), S_home, "pull", False), (wt_("And"), S_still, "push", False), (wt_("Who"), S_ask, "crash", False)]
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
