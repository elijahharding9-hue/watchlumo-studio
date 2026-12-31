"""Wolf Supermoon pair (Thu 21 Jan TONIGHT / Mon 18 Jan THIS THURSDAY), built on the gold-standard night world (qtonight.py).
Each line of the new script is mapped onto the matching scene of that world (time-warped), meteors swapped for a big rising
Moon, plus new shots: thumb test (low + high), the Moon's oval orbit, a 12-month calendar.
VAR=T (tonight) | VAR=D (don't miss).   python3 wolf.py sheet t t t ... | render"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2
import cairocffi as cairo
import qtonight as Q
import ctcam as CC

VAR = os.environ.get("VAR", "T")
WD = "/home/claude/wolft" if VAR == "T" else "/home/claude/wolfd"
WORDS = [[w, a, b] for w, a, b in json.load(open(f"{WD}/words.json"))]
END = WORDS[-1][2] + .55
FPS = CC.FPS


def T(word, after=-1.0, nth=1):
    n = 0
    for w, a, b in WORDS:
        if a > after and w.strip(".,?!…").lower() == word.lower():
            n += 1
            if n == nth: return a
    raise KeyError(word)


def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def back(u, s=1.7): u = max(0.0, min(1.0, u)) - 1; return 1 + u * u * ((s + 1) * u + s)
def cl(u): return max(0.0, min(1.0, u))


# ------------------------------------------------------------------ segment timeline (new time -> old scene)
tJust, tItll = T("just"), T("it'll"); tYou = T("you", after=T("lamp")); tGrab = T("grab"); tAnd5 = T("and", after=T("outside"))
tNow, tWhile, tCheck, tWhen = T("now"), T("while"), T("check"), T("when", after=T("midnight"))
tIt9 = T("never") - .12; tBut = T("but"); tIts11 = T("it's", after=T("bigger")); tWolf = T("it's", after=T("brighter"))
tAnd13 = T("and", after=T("moon", after=T("wolf"))); tSo = T("so", after=T("year", after=T("again")))
SEG = [(0.0, tJust, "map", 0.0, 2.15), (tJust, tItll, "map", 3.95, 5.35), (tItll, tYou, "roofs", 5.6, 6.1), (tYou, tGrab, "map", 6.1, 7.42),
       (tGrab, tAnd5, "map", 7.45, 8.65), (tAnd5, tNow, "map", 8.65, 9.45), (tNow, tWhile, "map", 18.19, 19.18), (tWhile, tCheck, "thumblow", 6.6, 7.0),
       (tCheck, tWhen, "map", 9.48, 10.38), (tWhen, tIt9, "thumbhigh", 14.0, 14.5), (tIt9, tBut, "map", 21.47, 22.88), (tBut, tIts11, "map", 22.92, 24.16),
       (tIts11, tWolf, "map", 24.16, 26.44), (tWolf, tAnd13, "hill", 2.0, 2.15), (tAnd13, tSo, "map", 34.52, 37.05), (tSo, END, "map", 37.12, 39.53)]


def seg_at(t):
    for s in SEG:
        if s[0] <= t < s[1]: return s
    return SEG[-1]


def told(t):
    t0, t1, kind, a, b = seg_at(t); return a + (b - a) * cl((t - t0) / max(1e-3, t1 - t0))


# ------------------------------------------------------------------ the Moon
MOON = [None]
MARIA = [(-.28, -.18, .26), (.12, -.3, .2), (.25, .05, .3), (-.1, .22, .22), (-.38, .2, .14), (.36, -.12, .12), (.0, .45, .1)]


def draw_moon(c, x, y, r, warm=.6, gk=1.0):
    col_w = (1.0, .74, .42); col_c = (.97, .95, .88); col = tuple(a * warm + b * (1 - warm) for a, b in zip(col_w, col_c))
    Q.glow(c, x, y, r * 3.2, "#ffd9a0" if warm > .4 else "#fff6dc", .35 * gk); Q.glow(c, x, y, r * 1.7, "#ffe6bf", .45 * gk)
    g = cairo.RadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r)
    g.add_color_stop_rgb(0, *[min(1, v * 1.06) for v in col]); g.add_color_stop_rgb(1, *[v * .86 for v in col])
    c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    c.save(); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.clip()
    for (mx, my, mr) in MARIA:
        c.new_path(); c.save(); c.translate(x + mx * r, y + my * r); c.scale(1, .82); c.arc(0, 0, mr * r, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(.55, .42, .32, .22 if warm > .4 else .18); c.fill()
    c.restore()


_stars0 = Q.stars
def _stars(c, v, t, k=1.0):
    _stars0(c, v, t, k * (.7 if MOON[0] else 1.0))
    if MOON[0]: draw_moon(c, *MOON[0])
Q.stars = _stars


def moon_for(t, kind, ot):
    """where the Moon sits (world coords) for the current scene"""
    if kind == "map" and ot < 2.2: rise = ease(t / 4.0); return (3620, 900 - 40 * rise, 172, .75, 1.0)            # frame 1: huge, behind both heads
    if kind == "map" and 3.9 <= ot < 5.4: return (2950, 860, 120, .8, 1.0)                                               # sweeping down toward the town
    if kind == "roofs":
        u = cl((t - tItll) / (tYou - tItll)); lamp = ease((t - T("lamp", after=tItll) + .15) / .35)
        return (2290, 1010 - 230 * ease(u), 128, .8 - .2 * u, 1.0 + 1.1 * lamp)
    if kind == "map" and 6.0 <= ot < 9.5: return (2290, 780, 120, .6, 1.4)
    if kind == "thumblow": return (2230, 905, 88, .75, 1.2)
    if kind == "thumbhigh": return (3600, -1560, 88, .0, .8)
    if kind == "hill": return (3880, 1330, 250, .55, 1.5)
    return None


# ------------------------------------------------------------------ patches on the world
for name in ("meteors", "fireballs", "big_meteor", "trail", "rock", "wish_card", "labels", "next_week", "timer_ring", "gauge", "magnifier", "pointing_hand"):
    setattr(Q, name, lambda *a, **k: None)
Q.flash_k = lambda t: 0.0
Q.pov_sky = lambda c, t, v: None
Q.pov_m1_flash = lambda t: 0.0


def _space_moon(c, t, v):
    ex, ey = Q.earth_pos(t); k = ease((t - 23.3) / .6)
    if k <= 0: return
    px, py = Q.SP; dp = px - ex; rx = dp / .85; cx, cy, ry = ex - .15 * rx, (ey + py) / 2, rx * .5
    c.save(); c.set_dash([22, 18]); c.set_line_width(5); c.set_source_rgba(.75, .85, 1, .55 * k)
    c.new_path(); c.save(); c.translate(cx, cy); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.stroke(); c.set_dash([]); c.restore()
    if t > 24.5:                                                                          # ghost moon at the average distance
        a = ease((t - 24.6) / .4) * .6; c.set_source_rgba(1, 1, 1, a); c.set_line_width(4); c.set_dash([10, 8])
        c.new_path(); c.arc(px + 95, py, 54, 0, 2 * math.pi); c.stroke(); c.set_dash([])
    draw_moon(c, px, py, 58 * (1 + .07 * ease((t - 25.55) / .3)), .0, .9 + .9 * ease((t - 26.0) / .3))
Q.speck = _space_moon

MONTHS12 = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
def _month_i(t):
    if t < 35.6: return 0.0
    return min(11.0, (t - 35.6) / .1)
def _cal_page(c, t, m):
    x, y = Q.CAL; w2, h0, h1 = 170, 200, 190
    Q.poly(c, [(x - w2, y - h0), (x + w2, y - h0), (x + w2, y + h1), (x - w2, y + h1)], "#e8e2d4", 5)
    Q.poly(c, [(x - w2, y - h0), (x + w2, y - h0), (x + w2, y - 130), (x - w2, y - 130)], Q.mix("#8a4a3a", "#3a4a8a", m / 11), 5)
    Q.text(c, MONTHS12[m], x, y - 150, 40, Q.H_("#f4ecdc"))
    for k in range(DAYS[m]):
        cx, cy = x - 140 + (k % 7) * 47, y - 104 + (k // 7) * 58
        c.set_source_rgba(.3, .27, .3, .9); c.select_font_face("Poppins", 0, 1); c.set_font_size(18); c.move_to(cx + 2, cy + 14); c.show_text(str(k + 1))
        if m == 0 and k == 21:
            c.set_source_rgba(.85, .15, .12, .95); c.set_line_width(5); c.save(); c.translate(cx + 18, cy + 22); c.scale(1, .85); c.arc(0, 0, 30, 0, 6.3); c.restore(); c.stroke()
def _calendar(c, t):
    x, y = Q.CAL; mi = _month_i(t); m = int(mi); fl = mi - m if m < 11 else 0
    if fl > 0:
        _cal_page(c, t, m + 1); c.save(); c.translate(x, y - 200); c.scale(1, max(.02, 1 - fl)); c.translate(-x, -(y - 200)); _cal_page(c, t, m); c.restore()
    else: _cal_page(c, t, m)
    c.set_source_rgba(.3, .3, .32, 1); c.arc(x, y - 214, 10, 0, 6.3); c.fill()
Q.month_i = _month_i; Q.cal_page = _cal_page; Q.calendar = _calendar


def _title(c):
    Q.rr(c, 60, 60, 1020, 285, 36); c.set_source_rgba(.04, .06, .15, .55); c.fill()
    top = "TONIGHT" if VAR == "T" else "THIS THURSDAY"
    Q.glow(c, 540, 140, 300, "#ffcf6a", .16); Q.outline_text(c, top, 540, 170, 104 if VAR == "T" else 84, "#ffcf6a", 12)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(52); a, b = "BIGGEST FULL MOON OF ", "2027"
    wa, wb = c.text_extents(a)[4], c.text_extents(b)[4]; x0 = 540 - (wa + wb) / 2
    Q.outline_text(c, a.strip(), x0 + c.text_extents(a.strip())[4] / 2, 250, 52, "#ffffff", 9); Q.outline_text(c, b, x0 + wa + wb / 2, 250, 52, "#ff5a4a", 9)
Q._base = CC.make_frame(Q.SH, Q.CAM, Q.END, lambda c, t: None, _title, "world", Q.TITLE_UNTIL, no_whip=("world",))


# ------------------------------------------------------------------ custom shots
def view_img(t_old, x, y, z):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
    v = CC.View(x + 2 * math.sin(t_old * .9), y + 2 * math.sin(t_old * 1.1), z, 0)
    c.translate(540, 960); c.scale(v.z, v.z); c.translate(-v.x, -v.y); Q.world(c, t_old, v)
    return np.ndarray((CC.H, CC.W, 4), np.uint8, s.get_data()).copy(), v


def thumb(c, x, y, k, skin=(.85, .63, .49)):
    """your thumb at arm's length, tip at (x, y); k = 0 (out of shot, below) .. 1 (covering)"""
    if k <= 0: return
    oy = (1 - ease(k)) * 1700; OL = (.17, .14, .19)
    c.save(); c.translate(x, y + oy); c.set_line_width(7)
    c.set_source_rgb(*Q._mute(Q.HERO["top"], 1, .85)); Q.rr(c, -230, 520, 260, 1400, 60); c.fill_preserve(); c.set_source_rgba(*OL, 1); c.stroke()   # sleeve
    c.set_source_rgb(*skin); Q.rr(c, -210, 260, 230, 640, 120); c.fill_preserve(); c.set_source_rgba(*OL, 1); c.stroke()                           # fist
    for i in range(3): c.set_source_rgba(*OL, .5); c.move_to(60 + i * 50, 300); c.line_to(60 + i * 50, 380); c.stroke()
    c.set_source_rgb(*skin); Q.rr(c, -125, -20, 125, 420, 120); c.fill_preserve(); c.set_source_rgba(*OL, 1); c.stroke()                           # thumb
    c.set_source_rgba(1, .86, .82, .9); Q.rr(c, -72, 10, 72, 140, 55); c.fill(); c.set_source_rgba(*OL, .35); c.set_line_width(4); Q.rr(c, -72, 10, 72, 140, 55); c.stroke()  # nail
    c.set_source_rgba(*OL, .45); c.set_line_width(5)
    for yy in (250, 280): c.move_to(-70, yy); c.curve_to(-20, yy + 12, 20, yy + 12, 70, yy); c.stroke()
    c.restore()


def custom(t, kind, ot):
    if kind == "roofs":
        u = cl((t - tItll) / (tYou - tItll)); img, v = view_img(ot, 2020 + 60 * u, 1300 - 40 * u, 1.18 + .14 * ease(u)); return img
    if kind == "hill":
        u = cl((t - tWolf) / (tAnd13 - tWolf)); img, v = view_img(ot, 3700, 1310 - 30 * u, 1.05 + .12 * ease(u)); return img
    if kind in ("thumblow", "thumbhigh"):
        if kind == "thumblow":
            u = cl((t - tWhile) / (tCheck - tWhile)); img, v = view_img(ot, 2140, 1290, 1.25 + .05 * u); k = cl((t - T("hold", after=tWhile)) / .5)
            k = k if t < T("hides", after=tWhile) else 1.0
        else:
            u = cl((t - tWhen) / (tIt9 - tWhen)); img, v = view_img(ot, 3600, -1500, 1.0 + .04 * u); k = cl((t - T("thumb", after=tWhen)) / .45)
        m = MOON[0]; sx, sy = (m[0] - v.x) * v.z + 540, (m[1] - v.y) * v.z + 960
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        if kind == "thumbhigh": Q.pov_grass(c, ot)
        thumb(c, sx, sy - 120, k); s.flush(); return img
    raise KeyError(kind)


# ------------------------------------------------------------------ labels + captions (new time)
def labels(c, t):
    def tag(txt, t0, t1, y=330, size=62, col="#ffcf6a"):
        if t0 < t < t1: Q.tag(c, 540, y, txt, cl((t - t0) / .2) * (1 - cl((t - t1 + .15) / .15)), size, col)
    tag("LOOK EAST", T("look") - .05, tItll, 420, 66, "#ffffff")
    tag("NO TELESCOPE", T("telescope") - .25, tGrab, 330, 64, "#ffffff")
    tag("LOW + HUGE", T("low", after=tWhile) - .1, T("hold", after=tWhile), 330, 64)
    tag("THUMB TEST", T("hold", after=tWhile), tCheck, 330, 64)
    tag("MIDNIGHT", T("tiny") - .3, T("covers") - .1, 330, 64, "#ffffff")
    tag("SAME SIZE!", T("covers") - .1, tIt9, 330, 66)
    tag("MOON ILLUSION", T("brain") - .1, tBut, 330, 64)
    tag("27,000 KM CLOSER", T("twenty", after=tIts11) - .05, T("so", after=tIts11), 300, 62)
    tag("7% BIGGER", T("seven", after=T("around")) - .05, T("fifteen"), 300, 66)
    tag("15% BRIGHTER", T("fifteen") - .05, tWolf, 300, 66, "#ffffff")
    tag("WOLF MOON", T("wolf") - .05, (T("thursday", after=T("wolf")) if VAR == "D" else tAnd13), 330, 76)
    if VAR == "D": tag("THU 21 + FRI 22 JAN", T("thursday", after=T("wolf")) - .05, tAnd13, 330, 60)
    tag("NOT AGAIN IN 2027", T("close", after=tAnd13) - .1, tSo, 300, 60, "#ffffff")


def _phrases():
    out, cur = [], []
    for i, (w, a, b) in enumerate(WORDS):
        cur.append(i)
        nxt = WORDS[i + 1][0] if i + 1 < len(WORDS) else ""
        if w[-1] in ".,?!…" or len(cur) >= 3 or (len(cur) == 2 and len(nxt) > 8):
            out.append((cur[0], cur[-1])); cur = []
    if cur: out.append((cur[0], cur[-1]))
    return out
CAP = _phrases()


def frame(i):
    t = i / FPS; s0 = seg_at(t); kind = s0[2]; ot = told(t)
    MOON[0] = moon_for(t, kind, ot)
    if kind == "map":
        img = Q._base(ot * FPS)
        near = min(abs(t - s[0]) for s in SEG[1:])
        if near < .08: img = Q.zoom_blur(np.ascontiguousarray(img), 1 - near / .08)
    else:
        img = custom(t, kind, ot)
        near = abs(t - s0[0])
        if near < .08: img = Q.zoom_blur(np.ascontiguousarray(img), 1 - near / .08)
    img = Q.grade(np.ascontiguousarray(img), ot)
    for T0 in (T("lamp", after=tItll), T("covers"), tIts11 + .05):
        img = Q.punch(img, t, T0)
    img = np.ascontiguousarray(img)
    s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
    if kind == "map": Q.U_world(c, ot)
    labels(c, t)
    if t >= 1.9 * (tJust / 2.15) or kind != "map" or ot >= Q.TITLE_UNTIL:
        c.save(); c.translate(-40, 0); Q.karaoke(c, t, WORDS, CAP, END, y=1400, maxw=740); c.restore()
    s.flush()
    return img


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "segs":
        for s in SEG: print(f"{s[0]:6.2f}-{s[1]:6.2f} {s[2]:9s} old {s[3]:.2f}-{s[4]:.2f}")
    elif a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * FPS))[:, :, :3], (270, 480), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .8, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .8, (255, 255, 255), 2)
        while len(ims) % 8: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/wolf.png"), np.vstack([np.hstack(ims[i:i + 8]) for i in range(0, len(ims), 8)]))
        print("ok")
    elif a[1] == "render":
        CC.render(frame, END, "wolf" + VAR, f"/home/claude/wolf{VAR}_v.mp4", None)
