"""Test of a very basic, clean look: flat soft background, ONE clear picture per line, a shadow, one keyword."""
import cairocffi as cairo, numpy as np, cv2, math
import doors3, doors4
from doors3 import W, H, H_, OLC, ME, PJ, SWIM, SKI
from anim import actor, shadow
from styles import Art
from fx import outline_text, react
import pieces as P

def bg(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *H_(top)); g.add_color_stop_rgb(1, *H_(bot)); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
def ground(c, y=1520): c.save(); c.translate(540, y); c.scale(1, 0.16); c.arc(0, 0, 470, 0, 6.3); c.restore(); c.set_source_rgba(0, 0, 0, 0.08); c.fill()
def word(c, s, col="#1d1b33"): outline_text(c, s, 540, 330, 110, col if col != "#1d1b33" else "#ffffff", 12)

def f1(c):      # Every door you open takes you somewhere random
    bg(c, "#efe9ff", "#d9ccff"); ground(c)
    P.door(c, 640, 1520, 2.0, "#7b5cff", "closed"); outline_text(c, "?", 640, 1110, 200, "#ffd23f", 14)
    shadow(c, 330, 1520, 120); actor(c, "kid", ME, 330, 1520, 0.8, [(0, dict(exp="unsure", pose=dict(L=(30, 128, False), R=(30, 128, False))))], 0.4)
    outline_text(c, "EVERY DOOR = RANDOM", 540, 330, 78, "#ffffff", 12)
def f2(c):      # ...you're just trying to go to bed
    bg(c, "#2b3270", "#141a45"); ground(c)
    P.bed(c, 690, 1520, 1.3)
    shadow(c, 330, 1520, 120); actor(c, "kid", PJ, 330, 1520, 0.8, [(0, dict(exp="tired"))], 0.4)
    react(c, 420, 830, "zzz", 0.5, 1.0); word(c, "BEDTIME")
def f3(c):      # ...suddenly you're in Hawaii, on a surfboard
    bg(c, "#bfe9ff", "#7fd0ff")
    c.set_source_rgb(*H_("#2e8fe0")); c.move_to(0, 1450); c.curve_to(300, 1380, 700, 1520, W, 1430); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    doors3.surfboard(c, 540, 1440, 1.0, -0.1)
    actor(c, "kid", SWIM, 540, 1430, 0.8, [(0, dict(exp="happy", pose=dict(L=(78, 95, False), R=(78, 95, False), legs="surf")))], 0.4)
    word(c, "HAWAII")

ims = []
for f in (f1, f2, f3):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); f(c); s.flush()
    ims.append(cv2.resize(np.ndarray((H, W, 4), np.uint8, s.get_data())[:, :, :3].copy(), (360, 640)))
cv2.imwrite("/home/claude/Clean Style Test.png", np.hstack(ims))
