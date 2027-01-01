"""The Sun Disappears for 6 Minutes (Sat 9 Jan 2027 19:00): total solar eclipse of 2 Aug 2027, told to "you" in Luxor.
Came-True style on wish.py's engine.  python3 eclipse.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import says as S2
import wish as Wm
from wish import *

WORDS = json.load(open("/home/claude/eclipse/words.json")); Wm.WORDS = WORDS
def wt_(word, n=1):
    k = 0
    for ww, s, e in WORDS:
        if "".join(ch for ch in ww if ch.isalnum()) == word:
            k += 1
            if k == n: return s
    raise KeyError(word)
person = S2.person
REST, SHR = S2.REST, S2.SHR
UPA = dict(L=(118, 160, False), R=(118, 160, False)); ARMS = dict(L=(30, 60, False), R=(30, 60, False)); HUG = dict(L=(35, -83, True), R=(35, -83, True))
SCI = dict(random_casual("man", 63, ME), top=H_("#ffffff"), top2=H_("#e3e7ee"))


def mix(a, b, t): return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
DAY = (H_("#6ec3ff"), H_("#ffe3a0")); SILV = (H_("#8796ad"), H_("#c9d0d9")); NIGHT = (H_("#060920"), H_("#2a2250"))
def skycols(d):
    d = clamp(d)
    if d < .5: t = d / .5; return mix(DAY[0], SILV[0], t), mix(DAY[1], SILV[1], t)
    t = (d - .5) / .5; return mix(SILV[0], NIGHT[0], t), mix(SILV[1], NIGHT[1], t)
def sky(c, d):
    top, bot = skycols(d); g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.rectangle(-300, -300, W + 600, H + 600); c.set_source(g); c.fill()
def skyat(d, y): top, bot = skycols(d); return mix(top, bot, clamp(y / H))
def night(col, d): return mix(H_(col), H_("#1d2150"), .68 * clamp(d))


def stars(c, lt, a=1.0, n=70, seed=3, ymax=1350, t0=-9):
    rnd = random.Random(seed)
    for i in range(n):
        x, y, r, tp = rnd.uniform(20, W - 20), rnd.uniform(40, ymax), rnd.uniform(2.5, 6), rnd.uniform(0, .6)
        k = clamp((lt - t0 - tp) / .2) * a
        if k <= 0: continue
        c.arc(x, y, r * (.75 + .25 * math.sin(lt * 5 + i)), 0, 6.3); c.set_source_rgba(1, 1, .95, k); c.fill()


def sun(c, x, y, r, cover, d):
    cover = clamp(cover)
    g = cairo.RadialGradient(x, y, r * .9, x, y, r * 2.3); g.add_color_stop_rgba(0, 1, .9, .4, .45 * (1 - cover)); g.add_color_stop_rgba(1, 1, .9, .4, 0)
    c.arc(x, y, r * 2.3, 0, 6.3); c.set_source(g); c.fill()
    A = Art(c, 8, OLC); A.ell(x, y, r, r, H_("#ffd23f"))
    if cover > 0:
        ang = -.55; dd = (1 - cover) * 2.05 * r; mx, my = x + dd * math.cos(ang), y + dd * math.sin(ang)
        c.save(); c.arc(x, y, r - 4, 0, 6.3); c.clip(); c.arc(mx, my, r * 1.02, 0, 6.3); c.set_source_rgb(*skyat(d, y)); c.fill(); c.restore()


def corona(c, x, y, r, lt, a=1.0):
    if a <= 0: return
    g = cairo.RadialGradient(x, y, r, x, y, r * 3.4); g.add_color_stop_rgba(0, .9, .95, 1, .6 * a); g.add_color_stop_rgba(1, .9, .95, 1, 0)
    c.arc(x, y, r * 3.4, 0, 6.3); c.set_source(g); c.fill()
    rnd = random.Random(11)
    for i in range(16):
        an = i * 2 * math.pi / 16 + .2 * math.sin(i * 1.7) + lt * .04; L = r * (1.7 + 1.1 * rnd.random()); wd = r * (.22 + .12 * rnd.random())
        ca, sa, pa, pb = math.cos(an), math.sin(an), math.cos(an + 1.57), math.sin(an + 1.57)
        c.move_to(x + ca * r * .95 + pa * wd, y + sa * r * .95 + pb * wd); c.line_to(x + ca * L, y + sa * L); c.line_to(x + ca * r * .95 - pa * wd, y + sa * r * .95 - pb * wd)
        c.close_path(); c.set_source_rgba(1, 1, 1, .28 * a); c.fill()
    c.arc(x, y, r * 1.05, 0, 6.3); c.set_source_rgba(1, 1, 1, .95 * a); c.set_line_width(max(6, r * .07)); c.stroke()
    for an in (.6, 2.5, 4.4):
        c.arc(x + math.cos(an) * r * 1.03, y + math.sin(an) * r * 1.03, r * .09, 0, 6.3); c.set_source_rgba(1, .35, .55, a); c.fill()
    c.arc(x, y, r, 0, 6.3); c.set_source_rgb(.03, .03, .07); c.fill()


def palm(c, x, gy, s, d):
    c.save(); c.translate(x, gy); c.scale(s, s); A = Art(c, 7, OLC)
    A.limb([(0, 0), (-15, -200), (10, -420)], 34, night("#a8743f", d))
    for an in (-2.7, -2.2, -1.6, -1.0, -.45):
        A.shape(lambda q, an=an: (q.move_to(10, -420), q.curve_to(10 + 120 * math.cos(an - .3), -420 + 120 * math.sin(an - .3), 10 + 210 * math.cos(an), -420 + 210 * math.sin(an) + 60,
                                                          10 + 230 * math.cos(an), -420 + 230 * math.sin(an) + 110), q.curve_to(10 + 150 * math.cos(an), -420 + 150 * math.sin(an) + 40, 10 + 60 * math.cos(an), -420 + 60 * math.sin(an) + 20, 10, -420)),
                night("#3fae5a", d))
    c.restore()


def town(c, d, gy, lit=0.0):
    A = Art(c, 7, OLC)
    c.rectangle(-300, gy, W + 600, H); c.set_source_rgb(*night("#e9c98f", d)); c.fill()
    for i, (x, w, h, col) in enumerate(((-40, 260, 380, "#e3b679"), (210, 220, 520, "#d9a867"), (420, 280, 300, "#eac08a"), (690, 230, 460, "#d6a464"), (910, 260, 340, "#e3b679"))):
        A.poly([(x, gy), (x + w, gy), (x + w, gy - h), (x, gy - h)], night(col, d))
        for wy in range(int(gy - h + 60), int(gy - 60), 110):
            for wx in (x + 50, x + w - 100):
                on = lit > 0 and ((wx * 7 + wy) % 5) / 5 < lit
                A.poly([(wx, wy), (wx + 50, wy), (wx + 50, wy + 60), (wx, wy + 60)], H_("#ffd66b") if on else night("#7a5a3a", d))
    palm(c, 120, gy + 10, .9, d); palm(c, 960, gy + 10, 1.05, d)


def glasses(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 6, OLC)
    A.poly([(-150, -45), (150, -45), (150, 40), (20, 40), (0, 20), (-20, 40), (-150, 40)], H_("#ffe14d"))
    for ex in (-78, 78): A.ell(ex, 0, 58, 32, H_("#15151f"))
    c.set_source_rgba(1, 1, 1, .35); c.arc(-95, -10, 10, 0, 6.3); c.fill(); c.arc(61, -10, 10, 0, 6.3); c.fill(); c.restore()


def sign(c, x, y, s, top, big, col="#e23b3b"):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 10, OLC)
    A.poly([(-300, -300), (300, -300), (300, 330), (-300, 330)], H_("#ffffff")); A.poly([(-300, -300), (300, -300), (300, -170), (-300, -170)], H_(col))
    outline_text(c, top, 0, -205, 80, "#ffffff", 8); outline_text(c, big, 0, 140, 240 if len(big) < 3 else 190, "#1d1b33", 0); c.restore()


def thermo(c, x, y, s, lvl):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.poly([(-40, -300), (40, -300), (40, 120), (-40, 120)], H_("#ffffff")); A.ell(0, 160, 75, 75, H_("#e23b3b"))
    c.rectangle(-18, 120 - 400 * lvl, 36, 400 * lvl + 40); c.set_source_rgb(*H_("#e23b3b")); c.fill()
    for i in range(5): c.move_to(40, -260 + i * 90); c.line_to(0, -260 + i * 90); c.set_source_rgb(*OLC); c.set_line_width(5); c.stroke()
    c.restore()


def bird(c, x, y, s, fl):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgb(.1, .08, .15); c.set_line_width(12)
    wy = -40 * fl; c.move_to(-70, wy); c.curve_to(-40, wy - 10, -15, -10, 0, 8); c.curve_to(15, -10, 40, wy - 10, 70, wy); c.stroke(); c.restore()


def lamp(c, x, gy, s, on):
    c.save(); c.translate(x, gy); c.scale(s, s); A = Art(c, 7, OLC)
    if on > 0:
        g = cairo.RadialGradient(-150, -690, 20, -150, -690, 420); g.add_color_stop_rgba(0, 1, .88, .45, .75 * on); g.add_color_stop_rgba(1, 1, .88, .45, 0)
        c.arc(-150, -690, 420, 0, 6.3); c.set_source(g); c.fill()
        c.move_to(-200, -660); c.line_to(-100, -660); c.line_to(20, 0); c.line_to(-320, 0); c.close_path(); c.set_source_rgba(1, .9, .5, .22 * on); c.fill()
    A.limb([(0, 0), (0, -720), (-60, -760), (-150, -740)], 26, H_("#2d2f45"))
    A.poly([(-210, -700), (-90, -700), (-120, -650), (-180, -650)], H_("#ffd66b") if on > .5 else H_("#5b5e78")); c.restore()


def clockphone(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    A.poly([(-150, -270), (150, -270), (150, 270), (-150, 270)], H_("#1d1b33")); A.poly([(-125, -235), (125, -235), (125, 235), (-125, 235)], H_("#9ad7ff"))
    outline_text(c, "1:07", 0, -10, 110, "#ffffff", 10); outline_text(c, "PM", 0, 90, 60, "#ffd23f", 8); c.restore()


def face_y(fy, sc): return fy - 560 * sc            # eye line on the came-true kid (checked on the sheet)


def S_hook(c, lt, k):           # This summer, the sun is going to disappear for six whole minutes.
    sky(c, 1); stars(c, lt); corona(c, 540, 860, 150, lt); town(c, 1, 1720, 1)
    person(c, "kid", ME, 540, 1960, 1.0, lt, "shocked", ARMS)
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "THE SUN", 0, -60, 110, "#ffffff", 14); outline_text(c, "DISAPPEARS", 0, 70, 120, "#ffd23f", 18); outline_text(c, "FOR 6 MINUTES", 0, 185, 76, "#ffffff", 12); c.restore()
def S_aug(c, lt, k):            # It's August second, and you're standing in Luxor, in Egypt, at lunchtime.
    sky(c, 0); sun(c, 820, 600, 100, 0, 0); town(c, 0, 1700)
    sign(c, 760, 1180, .5 * popk(lt, .15) + .001, "AUG", "2")
    person(c, "kid", ME, 300, 1960, .95, lt, "happy", SHR)
    return ("LUXOR, EGYPT", .1)
def S_glasses(c, lt, k):        # You put on your eclipse glasses and look up...
    sky(c, .05); sun(c, 880, 360, 70, 0, .05)
    fy, sc = 3050, 2.5; person(c, "kid", ME, 540, fy, sc, lt, "happy", REST)
    e = ease(clamp(lt / .45)); glasses(c, 540, face_y(fy, sc) - 260 * (1 - e), .95 * sc / 1.9)
    return (None, 0)
def S_bite(c, lt, k):           # ...and something has taken a bite out of the sun.
    d = .12 + .1 * k; sky(c, d); sun(c, 540, 860, 240, .22 + .2 * ease(k), d)
    fy, sc = 2080, .95; person(c, "kid", ME, 540, fy, sc, lt, "shocked", ARMS); glasses(c, 540, face_y(fy, sc), .95 * sc / 1.9)
    return ("A BITE?!", .2)
def S_bigger(c, lt, k):         # The bite gets bigger.
    d = .25 + .2 * k; sky(c, d); sun(c, 540, 980, 280, .55 + .38 * ease(k), d)
    return ("BIGGER", .05)
def S_silver(c, lt, k):         # The light turns silver.
    d = .48 + .06 * k; sky(c, d); sun(c, 820, 640, 95, .82, d); town(c, d * .8, 1700)
    person(c, "kid", ME, 540, 1960, 1.0, lt, "unsure", SHR)
    return ("SILVER", .05)
def S_cold(c, lt, k):           # It gets colder.
    d = .58; sky(c, d); thermo(c, 850, 1080, 1.0, .75 - .45 * ease(k))
    person(c, "kid", ME, 430, 2350, 1.55, lt, "scared", HUG, shake=3)
    return ("COLDER", .05)
def S_birds(c, lt, k):          # The birds go quiet, because they think it's night.
    d = .66; sky(c, d); town(c, d * .85, 1760); palm(c, 830, 1770, 1.45, d * .85)
    for i in range(5):
        p = clamp(lt / 1.8 - i * .08); sx, sy = -120 - 90 * i, 700 + 70 * i
        bird(c, sx + (800 - sx) * p, sy + (1080 - sy) * p - 120 * math.sin(p * 3.1), 1.35, math.sin(lt * 14 + i))
    person(c, "kid", ME, 280, 2010, .85, lt, "unsure", REST)
    return ("SO QUIET", .3)
def S_black(c, lt, k):          # Then, in one second, the whole sky goes black.
    d = .72 + .28 * clamp((lt - .35) / .25); sky(c, d); stars(c, lt, 1, 40, 5, t0=.6)
    if d < 1: sun(c, 540, 820, 190, .97, d)
    else: corona(c, 540, 820, 190, lt, clamp((lt - .6) / .3))
    town(c, d, 1720)
    person(c, "kid", ME, 540, 1970, 1.05, lt, "shocked", ARMS, shake=4 if lt > .5 else 0)
    return ("BLACK", .6)
def S_stars(c, lt, k):          # Stars come out in the middle of the day.
    sky(c, 1); stars(c, lt, 1, 110, 8, ymax=1500, t0=0); clockphone(c, 760, 1290, 1.05 * popk(lt, .2) + .001, lt)
    person(c, "kid", ME, 300, 1990, .95, lt, "shocked", ARMS)
    return ("STARS AT LUNCH", .1)
def S_lamp(c, lt, k):           # Street lights flick on.
    on = 1.0 if lt > .35 else 0.0; sky(c, 1); stars(c, lt, 1, 60, 9, ymax=1100); town(c, 1, 1760, on * .8)
    lamp(c, 760, 1790, 1.6, on); person(c, "kid", ME, 330, 1990, .9, lt, "shocked" if on else "unsure", REST)
    return (None, 0)
def S_corona(c, lt, k):         # And where the sun was, there's a black circle with white fire around it.
    sky(c, 1); stars(c, lt, 1, 70, 12); corona(c, 540, 820, 250, lt)
    person(c, "kid", ME, 540, 2150, 1.15, lt, "happy", UPA, hop=8)
    return (None, 0)
def S_sci(c, lt, k):            # Scientists say nobody on land will see one this long again until twenty one fourteen.
    bg(c, "#e4f6ff", "#a9d8ff"); ground(c, 1890, 600); sign(c, 330, 1080, .62, "NEXT ONE", "2114", "#1d63c9")
    person(c, "man", SCI, 760, 1900, 1.0, lt, "smug", dict(L=(82, 88, False), R=(6, 4, False)), 4)
    return ("NOT UNTIL 2114", .15)
def S_ask(c, lt, k):            # So where would you watch it?
    sky(c, 1); stars(c, lt); corona(c, 540, 860, 150, lt); town(c, 1, 1720, 1)
    person(c, "kid", ME, 540, 1960, 1.0, lt, "happy", UPA, hop=10)
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "WHERE WOULD", 0, -60, 100, "#ffffff", 14); outline_text(c, "YOU WATCH IT?", 0, 70, 110, "#ffd23f", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (wt_("Its"), S_aug, "pan_r", False), (wt_("You"), S_glasses, "push", False), (wt_("something") - .1, S_bite, "tilt_up", True),
         (wt_("The"), S_bigger, "push", False), (wt_("The", 2), S_silver, "pan_l", False), (wt_("It"), S_cold, "crash", False), (wt_("The", 3), S_birds, "pan_r", False),
         (wt_("Then"), S_black, "push", False), (wt_("Stars"), S_stars, "tilt_down", False), (wt_("Street"), S_lamp, "pull", False), (wt_("And"), S_corona, "crash", True),
         (wt_("Scientists"), S_sci, "pan_l", False), (wt_("So"), S_ask, "push", False)]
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
