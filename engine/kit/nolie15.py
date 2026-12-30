"""Style test: first ~20 s of the approved 'nobody can lie' story, in the round-head episode style."""
import sys, os, math, json, subprocess
import numpy as np, cv2
import cairocffi as cairo
from rhstyle import *

FPS = 30
END = 20.3
TITLE = "What If NOBODY Could Lie...\nbut YOU Secretly Could?"
HERO = dict(top="#f08a2c", pants="#23284a")


# ---------------------------------------------------------------- hallway (one-point perspective)
VP = (540.0, 300.0); D0 = 4.0
def P(x, y, D): f = D0 / (D0 + D); return VP[0] + (x - VP[0]) * f, VP[1] + (y - VP[1]) * f
def FS(D): return 1.48 * D0 / (D0 + D)
LW, RW, FL, CE = -120.0, 1200.0, 900.0, -220.0
LOCK = ["#e8b33a", "#e87ca0", "#4fb0a5", "#e8883a", "#7a8fe0"]


def quad(c, pts, col, lw=3.0, a=1.0):
    poly(c, pts); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*INK, .55 * a); c.set_line_width(lw); c.stroke()


def hallway(c, t):
    g = cairo.LinearGradient(0, -300, 0, 1200); g.add_color_stop_rgb(0, .96, .93, .86); g.add_color_stop_rgb(1, .9, .86, .78)
    c.set_source(g); c.rectangle(-800, -800, 2700, 2600); c.fill()
    Df = 38.0
    quad(c, [P(LW, CE, 0), P(RW, CE, 0), P(RW, CE, Df), P(LW, CE, Df)], hexc("#f1e8d8"), 0)               # ceiling
    quad(c, [P(LW, FL, 0), P(RW, FL, 0), P(RW, FL, Df), P(LW, FL, Df)], hexc("#efe2c9"), 0)               # floor
    for D in np.arange(0, Df, 1.2):                                                                      # floor tiles
        a, b = P(LW, FL, D), P(RW, FL, D); c.new_path(); c.move_to(*a); c.line_to(*b); c.set_source_rgba(*INK, .07); c.set_line_width(2); c.stroke()
    for x in np.arange(LW, RW + 1, 165):
        a, b = P(x, FL, 0), P(x, FL, Df); c.new_path(); c.move_to(*a); c.line_to(*b); c.set_source_rgba(*INK, .06); c.set_line_width(2); c.stroke()
    quad(c, [P(LW, CE, 0), P(LW, FL, 0), P(LW, FL, Df), P(LW, CE, Df)], hexc("#eadcc4"), 0)               # left wall
    quad(c, [P(RW, CE, 0), P(RW, FL, 0), P(RW, FL, Df), P(RW, CE, Df)], hexc("#e7d8bf"), 0)               # right wall
    fx0, fy0 = P(LW, CE, Df); fx1, fy1 = P(RW, FL, Df)                                                    # far wall + doors
    c.rectangle(fx0, fy0, fx1 - fx0, fy1 - fy0); c.set_source_rgb(*hexc("#e4d3b4")); c.fill()
    dx0, dy0 = P(440, 380, Df); dx1, dy1 = P(640, FL, Df); rr(c, dx0, dy0, dx1, dy1, 3); fs(c, hexc("#b9845a"), 2)
    for D in np.arange(1.0, Df - 2, 3.0):                                                                # ceiling lights + glow
        pts = [P(420, CE, D), P(660, CE, D), P(660, CE, D + 1.3), P(420, CE, D + 1.3)]
        poly(c, pts); c.set_source_rgba(1, .99, .92, 1); c.fill()
        cx, cy = sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4; r = 260 * D0 / (D0 + D)
        gr = cairo.RadialGradient(cx, cy, 0, cx, cy, r); gr.add_color_stop_rgba(0, 1, .97, .85, .35); gr.add_color_stop_rgba(1, 1, .97, .85, 0)
        c.set_source(gr); c.arc(cx, cy, r, 0, 2 * math.pi); c.fill()
        rx, ry = P(540, FL, D + .65); rw_ = 140 * D0 / (D0 + D)                                          # floor reflection
        gr = cairo.RadialGradient(rx, ry, 0, rx, ry, rw_); gr.add_color_stop_rgba(0, 1, 1, .95, .5); gr.add_color_stop_rgba(1, 1, 1, .95, 0)
        c.save(); c.translate(rx, ry); c.scale(1, .35); c.translate(-rx, -ry); c.set_source(gr); c.arc(rx, ry, rw_, 0, 2 * math.pi); c.fill(); c.restore()
    for D in np.arange(2.5, Df - 2, 6.0):                                                                # wooden beams
        quad(c, [P(LW, CE, D), P(RW, CE, D), P(RW, CE + 60, D + .3), P(LW, CE + 60, D + .3)], hexc("#a8703f"), 2)
    k = 0; D = 0.0                                                                                       # lockers on the left
    while D < Df - 1:
        D1 = D + .62; col = hexc(LOCK[k % len(LOCK)])
        quad(c, [P(LW, FL - 20, D), P(LW, 170, D), P(LW, 170, D1), P(LW, FL - 20, D1)], col, 2.5)
        for v in range(4):
            yv = 210 + v * 26; a, b = P(LW, yv, D + .12), P(LW, yv, D1 - .12); c.new_path(); c.move_to(*a); c.line_to(*b); c.set_source_rgba(*INK, .35); c.set_line_width(max(1, 4 * D0 / (D0 + D))); c.stroke()
        hx, hy = P(LW, 520, D1 - .1); c.new_path(); c.arc(hx, hy, max(1.5, 9 * D0 / (D0 + D)), 0, 2 * math.pi); c.set_source_rgba(*INK, .6); c.fill()
        D = D1; k += 1
    quad(c, [P(LW, FL - 20, 0), P(LW, FL, 0), P(LW, FL, Df), P(LW, FL - 20, Df)], hexc("#7d5a3c"), 0)       # skirting
    D = 0.6                                                                                              # windows on the right
    while D < Df - 2:
        D1 = D + 2.2
        pts = [P(RW, 520, D), P(RW, -60, D), P(RW, -60, D1), P(RW, 520, D1)]
        poly(c, pts); ys = [p[1] for p in pts]
        g = cairo.LinearGradient(0, min(ys), 0, max(ys)); g.add_color_stop_rgb(0, .62, .82, .98); g.add_color_stop_rgb(.75, .86, .93, .99); g.add_color_stop_rgb(1, .55, .75, .45)
        c.set_source(g); c.fill_preserve(); c.set_source_rgba(1, 1, 1, 1); c.set_line_width(max(2, 14 * D0 / (D0 + D))); c.stroke()
        mx, my = P(RW, 230, (D + D1) / 2); a, b = P(RW, 230, D), P(RW, 230, D1)
        c.new_path(); c.move_to(*P(RW, 520, (D + D1) / 2)); c.line_to(*P(RW, -60, (D + D1) / 2)); c.set_source_rgba(1, 1, 1, 1); c.set_line_width(max(1.5, 8 * D0 / (D0 + D))); c.stroke()
        fx_, fy_ = P(RW - 40, FL, D + 1.1); fw = 260 * D0 / (D0 + D)                                     # sunlight patch on the floor
        poly(c, [P(RW, FL, D + .2), P(RW, FL, D1 - .2), P(RW - 500, FL, D1 + .6), P(RW - 500, FL, D + 1.0)]); c.set_source_rgba(1, .98, .85, .28); c.fill()
        D = D1 + .5


def hallway_people(c, t, extra=()):
    """background students (depth-sorted). returns list of (D, drawfn)."""
    L = [(3.2, lambda: person(c, *P(60, FL, 3.2), FS(3.2), t, dict(top="#7aa7c7", pants="#3b3f5c", look=(-.25, 0), mouth="smile", hair="curly", arms="idle"))),
         (6.5, lambda: person(c, *P(20, FL, 6.5), FS(6.5), t + 1.3, dict(top="#c5a3d9", look=(.2, 0), mouth="talk", hair="bun"))),
         (6.7, lambda: person(c, *P(250, FL, 6.7), FS(6.7), t + .4, dict(top="#5a9e6f", look=(-.25, 0), mouth="smile"))),
         (12.0, lambda: person(c, *P(900, FL, 12.0), FS(12.0), t + 2.2, dict(top="#e2c35a", look=(-.2, 0), mouth="flat"))),
         (15.0, lambda: person(c, *P(150, FL, 15.0), FS(15.0), t + .9, dict(top="#d47a7a", hair="slick"))),
         (4.6, lambda: person(c, *P(1060, FL, 4.6), FS(4.6), t + 3.1, dict(top="#8a8f9e", outfit="sweater", look=(-.3, 0), mouth="smile", arms="cross"))),
         (20.0, lambda: person(c, *P(700, FL, 20.0), FS(20.0), t + .2, dict(top="#4f7fd1", walk=.8)))]
    L += list(extra); L.sort(key=lambda e: -e[0])
    for _, fn in L: fn()


# ---------------------------------------------------------------- rooms
def room(c, wall, floor_y=760, floor="#c99a6b"):
    g = cairo.LinearGradient(0, -200, 0, floor_y); g.add_color_stop_rgb(0, *shade(hexc(wall), 1.05)); g.add_color_stop_rgb(1, *shade(hexc(wall), .9))
    c.set_source(g); c.rectangle(-600, -600, 2400, floor_y + 600); c.fill()
    g = cairo.LinearGradient(0, floor_y, 0, floor_y + 500); g.add_color_stop_rgb(0, *hexc(floor)); g.add_color_stop_rgb(1, *shade(hexc(floor), .8))
    c.set_source(g); c.rectangle(-600, floor_y, 2400, 900); c.fill()
    c.rectangle(-600, floor_y - 14, 2400, 14); c.set_source_rgb(*shade(hexc(floor), .7)); c.fill()


def window(c, x0, y0, x1, y1):
    rr(c, x0, y0, x1, y1, 6); g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, .6, .8, .98); g.add_color_stop_rgb(.7, .9, .95, 1); g.add_color_stop_rgb(1, .6, .8, .5)
    c.set_source(g); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.stroke()
    c.new_path(); c.move_to((x0 + x1) / 2, y0); c.line_to((x0 + x1) / 2, y1); c.move_to(x0, (y0 + y1) / 2); c.line_to(x1, (y0 + y1) / 2); c.set_line_width(8); c.stroke()
    for k in range(3):
        bx = x0 + (x1 - x0) * (.2 + .3 * k); c.new_path(); c.arc(bx, y1 - 20, 34 + 8 * k, math.pi, 2 * math.pi); c.set_source_rgba(.42, .68, .38, 1); c.fill()


def classroom(c, t):
    room(c, "#cfe2d0", 700, "#c8996a")
    rr(c, 120, 90, 820, 430, 10); fs(c, hexc("#2f5d4a"), 10)                                             # chalkboard
    c.rectangle(110, 425, 720, 18); c.set_source_rgb(*hexc("#a8703f")); c.fill()
    c.select_font_face("Poppins", 0, 1); c.set_font_size(52); c.set_source_rgba(1, 1, 1, .88)
    c.move_to(190, 220); c.show_text("HOMEWORK"); c.move_to(190, 290); c.show_text("DUE TODAY!"); c.set_font_size(36); c.move_to(560, 380); c.show_text("2 + 2 = 4")
    window(c, 900, 90, 1180, 470)
    for x in (-40, 1000):                                                                                # back desks
        rr(c, x, 600, x + 300, 640, 8); fs(c, hexc("#b98653"), 4)


def desk(c, x0, x1, y, h=70):
    rr(c, x0, y, x1, y + h, 10); fs(c, hexc("#c08b56"), 5)
    rr(c, x0 + 20, y + h - 4, x1 - 20, y + h + 180, 4); fs(c, hexc("#9c6b3e"), 5)


def office(c, t):
    room(c, "#d9d3e8", 740, "#8f7a6c")
    rr(c, 560, 120, 820, 330, 6); fs(c, hexc("#f4efe6"), 8)                                              # framed picture
    c.new_path(); c.move_to(580, 310); c.line_to(660, 200); c.line_to(720, 260); c.line_to(760, 220); c.line_to(800, 310); c.close_path(); c.set_source_rgb(*hexc("#7fb07a")); c.fill()
    c.new_path(); c.arc(760, 175, 22, 0, 2 * math.pi); c.set_source_rgb(*hexc("#f1c24a")); c.fill()
    rr(c, 900, 520, 990, 640, 10); fs(c, hexc("#c86f4a"), 5)                                             # plant
    for k in range(7):
        a = -math.pi / 2 + (k - 3) * .38; c.new_path(); c.save(); c.translate(945 + 60 * math.cos(a), 520 + 70 * math.sin(a)); c.rotate(a + math.pi / 2); c.scale(18, 48); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fs(c, hexc("#4f9a5a"), 4)
    window(c, 60, 110, 380, 470)


def kitchen(c, t):
    room(c, "#f3dcc4", 720, "#d9b38a")
    for x in range(-60, 1200, 210):                                                                      # wall cabinets
        rr(c, x, 40, x + 190, 250, 10); fs(c, hexc("#7fb3a6"), 5); c.new_path(); c.arc(x + 160, 220, 7, 0, 2 * math.pi); c.set_source_rgba(*INK); c.fill()
    rr(c, -60, 480, 1200, 520, 4); fs(c, hexc("#e9e3da"), 5)                                             # counter
    for x in range(-60, 1200, 210):
        rr(c, x, 520, x + 190, 720, 8); fs(c, hexc("#6aa092"), 5)
    window(c, 380, 290, 700, 470)
    rr(c, 860, 120, 1060, 700, 16); fs(c, hexc("#eef1f5"), 6)                                            # fridge
    c.new_path(); c.move_to(860, 360); c.line_to(1060, 360); c.set_source_rgba(*INK); c.set_line_width(5); c.stroke()


def street(c, t):
    g = cairo.LinearGradient(0, -900, 0, 700); g.add_color_stop_rgb(0, .34, .62, .95); g.add_color_stop_rgb(1, .78, .9, .99)
    c.set_source(g); c.rectangle(-800, -1400, 2700, 2300); c.fill()
    for (x, w, h, col) in ((-120, 260, 520, "#e9a77b"), (130, 220, 380, "#d98a8a"), (340, 300, 600, "#f0cf8a"), (640, 240, 430, "#9fb8d8"), (870, 300, 560, "#c9a3cf")):
        rr(c, x, 700 - h, x + w, 760, 6); fs(c, hexc(col), 5)
        for yy in range(int(700 - h + 40), 640, 90):
            for xx in range(int(x + 30), int(x + w - 40), 70):
                rr(c, xx, yy, xx + 40, yy + 56, 4); c.set_source_rgba(.75, .88, .98, 1); c.fill_preserve(); c.set_source_rgba(*INK, .7); c.set_line_width(3); c.stroke()
    c.rectangle(-800, 760, 2700, 400); c.set_source_rgb(*hexc("#c7c2cc")); c.fill()
    c.rectangle(-800, 750, 2700, 16); c.set_source_rgb(*hexc("#9e98a8")); c.fill()
    for x in (300, 780):                                                                                 # billboard poles
        c.rectangle(x - 14, -380, 28, 1140); c.set_source_rgb(*hexc("#6d6a78")); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(4); c.stroke()


def burger(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.arc(0, -40, 150, math.pi, 2 * math.pi); c.close_path(); fs(c, hexc("#e9a246"), 7)
    for k in range(9):
        c.new_path(); c.save(); c.translate(-100 + k * 25, -110 + abs(k - 4) * 12); c.scale(6, 3.5); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(1, .96, .85); c.fill()
    c.new_path(); c.move_to(-165, -30)
    for k in range(12): c.line_to(-165 + k * 30, -30 + (14 if k % 2 else 0))
    c.line_to(165, -30); c.line_to(165, -45); c.line_to(-165, -45); c.close_path(); fs(c, hexc("#6cc04a"), 6)
    poly(c, [(-150, -30), (150, -30), (110, 10), (60, -10), (0, 14), (-60, -10), (-150, -10)]); fs(c, hexc("#f6c832"), 6)
    rr(c, -160, -10, 160, 40, 22); fs(c, hexc("#7b4326"), 7)
    rr(c, -150, 40, 150, 92, 24); fs(c, hexc("#e9a246"), 7)
    c.restore()


def billboard(c, t, words):
    rr(c, 90, -420, 990, -40, 14); fs(c, (1, 1, 1), 10)
    rr(c, 115, -395, 965, -65, 8); g = cairo.LinearGradient(0, -395, 0, -65); g.add_color_stop_rgb(0, 1, .86, .3); g.add_color_stop_rgb(1, 1, .72, .2); c.set_source(g); c.fill()
    burger(c, 290, -200, .78)
    c.select_font_face("Poppins", 0, 1); lines = [("OUR BURGERS", 64), ("ARE OKAY,", 64), ("I GUESS.", 70)]
    y = -300
    for (txt, sz), (k) in zip(lines, words):
        if k > 0:
            c.save(); c.set_font_size(sz); e = c.text_extents(txt); q = back(min(1, k / .3)); c.translate(700, y); c.scale(q, q)
            c.move_to(-e[2] / 2 - e[0], 0); c.text_path(txt); c.set_source_rgb(*hexc("#c8241c")); c.fill_preserve(); c.set_source_rgba(1, 1, 1, 1); c.set_line_width(3); c.stroke(); c.restore()
        y += 95


def stopwatch(c, x, y, k, txt="0:10"):
    if k <= 0: return
    q = back(min(1, k / .3)); c.save(); c.translate(x, y); c.scale(q, q)
    rr(c, -16, -112, 16, -84, 6); fs(c, hexc("#e8e8f0"), 5)
    c.new_path(); c.arc(0, 0, 90, 0, 2 * math.pi); fs(c, (1, 1, 1), 8)
    c.new_path(); c.arc(0, 0, 74, 0, 2 * math.pi); c.set_source_rgba(*hexc("#c8241c"), .12); c.fill()
    c.select_font_face("Poppins", 0, 1); c.set_font_size(54); e = c.text_extents(txt); c.move_to(-e[2] / 2 - e[0], 20); c.set_source_rgba(*INK); c.show_text(txt)
    c.restore()


# ---------------------------------------------------------------- shots
def render_panel(t, bgfn, charfn, cx, cy, z, rot=0.0, blur=0.0):
    sb = cairo.ImageSurface(cairo.FORMAT_ARGB32, PW, PH); cb = cairo.Context(sb)
    cb.translate(PW / 2, PH / 2); cb.rotate(rot); cb.scale(z, z); cb.translate(-cx, -cy); bgfn(cb, t)
    bg = np.ndarray((PH, PW, 4), np.uint8, sb.get_data()).copy()
    if blur > 0: bg = cv2.GaussianBlur(bg, (0, 0), blur)
    sc = cairo.ImageSurface(cairo.FORMAT_ARGB32, PW, PH); cc = cairo.Context(sc)
    cc.translate(PW / 2, PH / 2); cc.rotate(rot); cc.scale(z, z); cc.translate(-cx, -cy); charfn(cc, t)
    fg = np.ndarray((PH, PW, 4), np.uint8, sc.get_data())
    a = fg[:, :, 3:4].astype(np.float32) / 255
    out = (fg[:, :, :3].astype(np.float32) + bg[:, :, :3].astype(np.float32) * (1 - a)).astype(np.uint8)   # premultiplied over
    return out


def overlay_panel(t, fn):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, PW, PH); c = cairo.Context(s); fn(c, t)
    return np.ndarray((PH, PW, 4), np.uint8, s.get_data()).copy()


def shot(t):
    """returns (bgr panel, overlay bgra or None)"""
    if t < 2.2:                                                                                          # S1 wide: walking down the hallway
        u = seg(t, 0, 2.2); D = lerp(3.6, 2.2, t / 2.2); hx, hy = P(540, FL, D)
        def ch(c, tt): hallway_people(c, tt, [(D, lambda: person(c, hx, hy, FS(D), tt, dict(HERO, walk=.9, look=(.05, 0), mouth="smile")))])
        return render_panel(t, hallway, ch, 540, lerp(480, 455, u), lerp(1.0, 1.1, u)), None
    if t < 3.35:                                                                                         # S2 push-in: the smirk
        u = seg(t, 2.2, 3.35); D = 2.2; hx, hy = P(540, FL, D); s = FS(D)
        def ch(c, tt): person(c, hx, hy, s, tt, dict(HERO, look=(.12 - .12 * u, 0), lid=.45, brow="smug", mouth="smirk", arms="idle"))
        return render_panel(t, hallway, ch, hx + 10, hy - 330 * s + 40, lerp(1.55, 1.85, u), blur=4.0), None
    if t < 7.3:                                                                                          # S3 classroom: the truth comes out
        u = seg(t, 3.35, 7.3); trap = t > 5.95
        def ch(c, tt):
            person(c, 560, 720, 1.25, tt, dict(top="#5a9e6f", seated=True, look=(-.18, 0), hair="slick", lid=0 if not trap else 0,
                                                brow="worry" if trap else "flat", mouth=("talk" if 5.45 < tt < 5.95 else ("open" if trap else "smile")), arms="mouth" if trap else "desk"))
            desk(c, 330, 790, 600)
            person(c, 130, 1060, 2.05, tt, dict(top="#b07ad1", outfit="sweater", back=True, hair="bun"))   # teacher, back to camera (foreground)
        def ov(c, tt):
            bubble(c, 330, 150, "Did you do your homework?", cl((tt - 3.55) / .3) * (1 - cl((tt - 5.35) / .12)), 40, (-1, 1))
            bubble(c, 760, 140, "No. I was gaming all night.", cl((tt - 5.45) / .3), 40, (-.6, 1))
        return render_panel(t, classroom, ch, lerp(560, 600, u), lerp(470, 440, u), lerp(1.0, 1.08, u), blur=1.2), overlay_panel(t, ov)
    if t < 11.95:                                                                                        # S4 street: the honest billboard
        u = seg(t, 7.3, 9.2); v = seg(t, 9.2, 11.95)
        def ch(c, tt):
            billboard(c, tt, [cl((tt - 9.32) / .25), cl((tt - 10.04) / .25), cl((tt - 11.25) / .25)])
            person(c, 560, 900, 1.05, tt, dict(HERO, look=(0, -.18), mouth="flat" if tt < 11.3 else "o", brow="up", arms="shrug" if tt > 11.4 else "idle"))
        return render_panel(t, street, ch, 540, lerp(680, -10, u) - 30 * v, lerp(1.15, .98, u) + .05 * v, rot=lerp(.05, 0, u)), None
    if t < 14.15:                                                                                        # S5 office: ten-second interview
        u = seg(t, 11.95, 14.15)
        def ch(c, tt):
            person(c, 470, 1130, 1.85, tt, dict(outfit="suit", pants="#1b1a24", glasses=True, look=(.15, 0), mouth="talk" if (tt < 12.85 or 13.45 < tt < 14.0) else "flat",
                                               brow="flat", arms="desk" if tt < 13.4 else "point"))
            desk(c, 120, 820, 640, 80)
            person(c, 960, 1180, 1.9, tt, dict(HERO, back=True))
        def ov(c, tt):
            bubble(c, 300, 120, "Why do you want this job?", cl((tt - 12.0) / .25) * (1 - cl((tt - 12.85) / .1)), 40, (1, 1))
            bubble(c, 760, 330, "Money.", cl((tt - 12.9) / .25) * (1 - cl((tt - 13.45) / .1)), 46, (.4, 1))
            bubble(c, 330, 120, "Fair. You're hired.", cl((tt - 13.45) / .25), 42, (1, 1))
            stopwatch(c, 960, 130, cl((tt - 13.1) / .3))
        return render_panel(t, office, ch, lerp(560, 590, u), lerp(470, 450, u), lerp(1.0, 1.07, u), blur=1.5), overlay_panel(t, ov)
    if t < 18.15:                                                                                        # S6a kitchen: the haircut question
        u = seg(t, 14.15, 18.15); said = t > 16.75
        def ch(c, tt):
            person(c, 320, 1010, 1.5, tt, dict(top="#e27aa0", outfit="dress", hair="helmet", look=(.2, 0), mouth=("talk" if 14.5 < tt < 16.3 else ("smile" if not said else "flat")),
                                               brow="up" if not said else "flat", lid=.0 if not said else .3, arms="hips" if tt < 16.4 else "idle"))
            person(c, 800, 1030, 1.45, tt + .5, dict(HERO, look=(-.22, 0), mouth="talk" if 16.75 < tt < 17.95 else "flat", brow="flat"))
        def ov(c, tt):
            bubble(c, 330, 110, "Do you like my new haircut?", cl((tt - 14.5) / .3) * (1 - cl((tt - 16.5) / .12)), 40, (-.3, 1))
            bubble(c, 760, 120, "It looks like a helmet.", cl((tt - 16.75) / .3), 40, (.2, 1))
        return render_panel(t, kitchen, ch, lerp(560, 560, u), lerp(470, 455, u), lerp(1.0, 1.06, u), blur=1.4), overlay_panel(t, ov)
    u = seg(t, 18.15, END)                                                                               # S6b close-up: she just nods... she knew
    nod = math.sin(cl((t - 18.45) / .9) * math.pi * 2) * 10
    def ch(c, tt):
        person(c, 540, 1060 + nod, 1.55, tt, dict(top="#e27aa0", outfit="dress", hair="helmet", look=(0, .05), mouth="flat", brow="flat", lid=.42, arms="idle"))
    return render_panel(t, kitchen, ch, 540, lerp(520, 500, u), lerp(1.25, 1.4, u), blur=3.5), None


def frame(fi):
    t = fi / FPS
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); furniture(c, TITLE)
    out = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
    pan, ov = shot(t)
    pan = panel_fx_fast(np.ascontiguousarray(pan), .08, .32)
    pan = cv2.convertScaleAbs(pan, alpha=1.08, beta=-10)
    hsv = cv2.cvtColor(pan, cv2.COLOR_BGR2HSV); hsv[:, :, 1] = cv2.convertScaleAbs(hsv[:, :, 1], alpha=1.18); pan = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    if ov is not None:
        a = ov[:, :, 3:4].astype(np.float32) / 255
        pan = (ov[:, :, :3].astype(np.float32) + pan.astype(np.float32) * (1 - a)).astype(np.uint8)
    out[PY:PY + PH, :, :3] = pan; out[:, :, 3] = 255
    return out


def _work(args):
    i0, i1, path = args
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for i in range(i0, i1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet":
        ts = [float(x) for x in a[2:]]; ims = [cv2.resize(frame(int(round(x * FPS)))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, f"{x:.2f}", (8, 30), 0, .9, (0, 0, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/nl.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "big":
        cv2.imwrite(os.environ.get("OUT", "/tmp/nlbig.png"), frame(int(round(float(a[2]) * FPS)))[:, :, :3])
    elif a[1] == "render":
        import multiprocessing as mp
        nf = int(round(END * FPS)); n = 6; d = "/tmp/nlsegs"; os.makedirs(d, exist_ok=True)
        jobs = [(k * nf // n, (k + 1) * nf // n, f"{d}/s{k}.mp4") for k in range(n)]
        with mp.get_context("fork").Pool(2) as pool: pool.map(_work, jobs)
        open(d + "/l.txt", "w").writelines(f"file '{j[2]}'\n" for j in jobs)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", d + "/l.txt", "-c", "copy", "/home/claude/nolie/v_noaudio.mp4"], check=True); print("ok")
