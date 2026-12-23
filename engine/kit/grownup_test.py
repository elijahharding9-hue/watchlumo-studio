"""Style test: current 'kid cartoon' look vs a grown-up version of the same scene.
python3 grownup_test.py  -> /home/claude/grownup_test.png"""
import sys, math
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cv2
from y3026 import *
import styles
import acting
import pieces as P
from readaloud import FY, room, KIDS, MUMK
from bro import guy
from acting import act, POSE
from depth import glow

W, H = 1080, 1920
OL_BASE_INIT = styles.Art.__init__


def frame(grown):
    if grown:   # thinner, softer outlines everywhere
        def init(s, ctx, ol, olc):
            OL_BASE_INIT(s, ctx, ol * .45, (0.17, 0.14, 0.19))
        styles.Art.__init__ = init
        styles.NOSE = True; acting.LIGHT = dict(x=1100, shade=.24, rim=(1, .84, .58), rim_a=.42, rim_w=4)
    else:
        styles.Art.__init__ = OL_BASE_INIT; styles.NOSE = False; acting.LIGHT = None
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    c.translate(540, 960); c.translate(-540, -1250)
    if grown:
        wall_t, wall_b, floor = "#e3c9a8", "#c9a882", "#7d5a40"
        sofa, curt, lampc, pot = "#5f6b78", "#8a5a4a", "#f2d39a", "#9a6a4f"
    else:
        wall_t, wall_b, floor = "#ffd9a8", "#ffc58a", "#b98a5e"
        sofa, curt, lampc, pot = "#e85d8a", "#3fa7ff", "#ffd23f", "#e2734a"
    room(c, -400, 1500, wall_t, wall_b, floor)
    if grown:   # warm pool of lamp light on the wall + soft shadow at the floor line
        glow(c, 900, 1300, 620, "#ffd79a", .5)
        c.set_source(lin(1640, 1800, (0, (0, 0, 0, 0)), (1, (0, 0, 0, .18)))) if False else None
    P.window(c, 300, 1100, 1.1, "night", curt)
    P.picture(c, 640, 1060, 1.0, "landscape")
    P.sofa(c, 560, 1800, 1.25, sofa)
    P.floor_lamp(c, 900, 1800, 1.1, True, lampc)
    P.plant(c, 120, 1800, 1.0, pot)
    if grown:
        hero = guy(3, moutfit="hoodie", top=H_("#c4622d"), top2=H_("#e9dccb"), hair=H_("#3a2618"), hstyle="short",
                   beard=None, stubble=False, glasses=False, pants=H_("#2f3b52"), shoe=H_("#e8e6e1"), skin=H_("#e0a984"), eye=.13, hsq=1.1)
        mom = dict(MUMK, top=H_("#8a4f6a"), pants=H_("#33343f"), whair="curly", hair=H_("#2a1f1a"), shoe=H_("#5a4a44"), eye=.14, hsq=1.1)
        man = guy(1, top=H_("#56664a"), top2=H_("#e8e2d6"), pants=H_("#3a3f4a"), shoe=H_("#6b4a2e"), eye=.13, hsq=1.1)
        act(c, "mom", mom, 250, 1900, .95, .4, "shocked", POSE["CHEEKS"], 2)
        act(c, "man", man, 830, 1900, .95, .4, "shocked", POSE["IDLE"], 3, face="left")
        act(c, "man", hero, 540, 1930, 1.0, .4, "unsure", POSE["NERVOUS"], 1)
    else:
        mom = dict(MUMK, top=H_("#e85d8a"), whair="curly", hair=H_("#2a1f1a"))
        man = guy(1)
        act(c, "mom", mom, 250, 1900, .95, .4, "shocked", POSE["CHEEKS"], 2)
        act(c, "man", man, 830, 1900, .95, .4, "shocked", POSE["IDLE"], 3, face="left")
        act(c, "kid", ME, 540, 1930, 1.18, .4, "unsure", POSE["NERVOUS"], 1)
    img = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3].copy()
    if grown:
        img = cinematic(img)
    return img


def cinematic(img):
    """Muted, filmic grade: less saturation, gentle S-curve, cool shadows / warm highlights, vignette."""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV); hsv[:, :, 1] = (hsv[:, :, 1] * .86).astype(np.uint8); img = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    x = np.arange(256, dtype=np.float32) / 255; s = x + .10 * np.sin(2 * math.pi * (x - .5)) * -.5 * 0 + .08 * (x - .5) * (1 - abs(2 * x - 1))
    lum = np.clip(s * 255, 0, 255)
    b = np.clip(lum + 10 * (1 - x) - 6 * x, 0, 255); g = np.clip(lum + 2 * (1 - x), 0, 255); r = np.clip(lum - 4 * (1 - x) + 8 * x, 0, 255)
    for ch, L in enumerate((b, g, r)): img[:, :, ch] = cv2.LUT(img[:, :, ch], L.astype(np.uint8))
    h, w = img.shape[:2]; yy, xx = np.mgrid[0:h // 4, 0:w // 4].astype(np.float32)
    d = np.hypot((xx - w / 8) / (w / 8), (yy - h / 8) / (h / 8)); v = np.clip(1 - .38 * np.clip(d - .5, 0, 1) ** 1.6, 0, 1)
    v = cv2.resize(v, (w, h)).astype(np.float32)
    return (img.astype(np.float32) * v[:, :, None]).astype(np.uint8)


a, b = frame(False), frame(True)
sheet = np.full((H // 2 + 70, W + 30, 3), 245, np.uint8)
sheet[60:60 + H // 2, 10:10 + W // 2] = cv2.resize(a, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
sheet[60:60 + H // 2, 20 + W // 2:20 + W] = cv2.resize(b, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
for txt, x in (("NOW", 10 + W // 4), ("GROWN-UP", 20 + W // 2 + W // 4)):
    (tw, th), _ = cv2.getTextSize(txt, cv2.FONT_HERSHEY_DUPLEX, 1.2, 2); cv2.putText(sheet, txt, (x - tw // 2, 45), cv2.FONT_HERSHEY_DUPLEX, 1.2, (40, 30, 30), 2, cv2.LINE_AA)
cv2.imwrite("/home/claude/grownup_test.png", sheet)
print("ok")
