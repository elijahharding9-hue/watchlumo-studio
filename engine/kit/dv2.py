"""Dry Valleys v2: a new composition for every phrase (hard cuts), characters big, every line shown literally.
python3 dv2.py sheet | render"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import dryv as D
import sl
from sl import Shot, mv, keys, ez, stamp, x_mark, qmark, card, vignette, speedlines
from qtonight import (cairo, H_, acting, act, POSE, glow, tag, outline_text, text, cl, ease, back, rr, mix, star_icon, np, cv2, HERO, kf)
import qtonight as Q

END = D.END; GY = D.GY; HX = D.HX; SX = D.SX; SCX = D.SCX
View = Q.CC.View
D.GAPS = []                                                                                    # no glacier 'pillars' behind every shot
YOU = D.YOU
R = np.random.default_rng(7)
def C_(col): return H_(col) if isinstance(col, str) else col

def W_(cam, body):
    """World shot: body(c, lt, t, v) with the view matching the camera."""
    def f(c, lt, t): v = View(*cam(lt)); body(c, lt, t, v)
    return f
def valley(c, v, t, virga=False):
    D.sky(c, v, t); D.far_layers(c, v, t)
    if virga: D.virga(c, t, v)
    D.ground(c, v, t)

def you(c, t, x, fy, sc, exp, pose, rot=0.0, look=None, umb=False, view="front", goggles=True):
    """You, with the goggles pushed up on your forehead so your eyes always read."""
    acting.LIGHT = dict(x=x - 700, shade=.26, rim=(1, .96, .9), rim_a=.55, rim_w=5)
    c.save()
    if rot: c.translate(x, fy); c.rotate(rot); c.translate(-x, -fy)
    act(c, "man", YOU, x, fy, sc, t, exp, pose, 1, look_at=look, shadow_w=not rot, view=view)
    if goggles and view == "front": D.goggles(c, x, fy - 92 * sc, sc * .92)
    if view == "front": lips(c, x, fy, t, sc)
    if umb: D.umbrella(c, x, fy, sc, pose)
    if umb and pose is POSE["UMB_FEEL"]:
        Hh = D.hands2.hw("man", YOU, x, fy, sc, pose)
        if Hh:
            hx, hy = Hh["L"]; ph = (t * 1.3) % 1
            if ph < .6: c.set_source_rgba(.62, .72, .88, .95); c.save(); c.translate(hx, hy - 420 + 300 * ph); c.scale(1, 1.5); c.arc(0, 0, 14, 0, 6.3); c.restore(); c.fill()
            else: w = (ph - .6) / .4; c.set_source_rgba(1, 1, 1, .85 * (1 - w)); c.arc(hx, hy - 240, 26 + 60 * w, 0, 6.3); c.fill()
    c.restore(); acting.LIGHT = None

def walk(pose, ph): return dict(pose, legs="walk", walkph=ph)
POSE["POINT_DL"] = dict(L=(58, 52, False), R=(20, 10, False))
POSE["CARRY"] = dict(L=(20, 10, False), R=(14, 40, True))
def lips(c, x, fy, t, sc=1.0):
    """Dry, cracked lips: a closed mouth with red split lines, no teeth."""
    if not 31.8 < t < 33.5: return
    k = ease((t - 31.9) / .5); cy = fy - 705 * sc + 2 * sc
    c.set_source_rgba(.9, .72, .68, .95 * k); c.save(); c.translate(x, cy); c.scale(1, .3); c.arc(0, 0, 32 * sc, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(.45, .25, .22, k); c.set_line_width(2.5 * sc); c.move_to(x - 28 * sc, cy); c.line_to(x + 28 * sc, cy); c.stroke()
    c.set_source_rgba(1, 1, 1, .95 * k); c.set_line_width(1.6 * sc)
    for dx in (-14, 6, 18): c.move_to(x + dx * sc, cy - 8 * sc); c.line_to(x + (dx + 2) * sc, cy - 2 * sc); c.stroke()
def title(c):
    rr(c, 70, 60, 1010, 245, 34); c.set_source_rgba(.04, .06, .15, .82); c.fill()
    outline_text(c, "2 MILLION YEARS WITHOUT RAIN?", 540, 148, 56, "#ffcf6a", 10)
    outline_text(c, "IN A PLACE SURROUNDED BY ICE", 540, 212, 38, "#ffffff", 7)
def umbrella2(c, x, fy, sc, pose):
    """A shorter umbrella, so it stays in frame in the close hook."""
    Hh = D.hands2.hw("man", YOU, x, fy, sc, pose)
    if not Hh: return
    hx, hy = Hh["R"]; top = hy - 250 * sc
    c.set_source_rgb(.2, .2, .25); c.set_line_width(11 * sc); c.move_to(hx, hy + 70 * sc); c.line_to(hx, top); c.stroke()
    c.new_path(); c.arc(hx - 26 * sc, hy + 70 * sc, 26 * sc, 0, math.pi); c.stroke()
    R_ = 330 * sc; c.move_to(hx - R_, top + 60 * sc)
    for i in range(6): xa = hx - R_ + (i + .5) * R_ / 3; c.curve_to(xa - R_ / 8, top + 20 * sc, xa + R_ / 8, top + 20 * sc, hx - R_ + (i + 1) * R_ / 3, top + 60 * sc)
    c.curve_to(hx + R_ * .9, top - 150 * sc, hx + R_ * .3, top - 220 * sc, hx, top - 230 * sc); c.curve_to(hx - R_ * .3, top - 220 * sc, hx - R_ * .9, top - 150 * sc, hx - R_, top + 60 * sc)
    c.close_path(); c.set_source_rgb(*H_("#2b58c8")); c.fill_preserve(); c.set_source_rgba(.1, .1, .2, 1); c.set_line_width(5 * sc); c.stroke()
    c.set_source_rgba(1, 1, 1, .28); c.set_line_width(4 * sc)
    for f in (-.66, 0, .66): c.move_to(hx, top - 230 * sc); c.line_to(hx + f * R_, top + 40 * sc); c.stroke()
    return hx, top - 230 * sc

# ------------------------------------------------ seals: a dried one (whole, not gory) and a living young one
def seal(c, x, y, sc, t, alive=False, hump=0.0, flip=False, frost=0.0):
    c.save(); c.translate(x, y); c.scale(-sc if flip else sc, sc)
    c.set_source_rgba(0, 0, 0, .22); c.save(); c.translate(40, 8); c.scale(1, .12); c.arc(0, 0, 680, 0, 6.3); c.restore(); c.fill()
    L = 50 * hump; OL = (.17, .14, .19)
    top, bot, mz = (("#8e9aa7", "#4d5866", "#b9c2cc") if alive else ("#9c8f7e", "#5c5248", "#c2b5a0"))
    def body_path():
        c.move_to(-440, -290 - L * .6)
        c.curve_to(-250, -380 - L, 140, -360 - L * 1.2, 400, -190 - L * .5); c.curve_to(520, -120, 580, -70, 585, -30)
        c.curve_to(600, 0, 560, 6, 500, 6); c.line_to(-420, 6); c.curve_to(-520, 0, -540, -60, -520, -120); c.close_path()
    def fan(x0, y0, ang):                                                                          # a hind flipper: a fan with finger ridges
        c.save(); c.translate(x0, y0); c.rotate(ang)
        c.move_to(0, -22); c.curve_to(50, -40, 110, -44, 140, -26); c.curve_to(150, -6, 146, 14, 136, 26); c.curve_to(96, 26, 50, 22, 0, 18); c.close_path()
        c.set_source_rgb(*H_(bot)); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(5); c.stroke()
        c.set_line_width(3)
        for k in range(3): c.move_to(30, -6 + k * 8); c.line_to(130, -24 + k * 22); c.stroke()
        c.restore()
    fan(540, -40, -.12); fan(540, -18, .1)
    body_path(); g = cairo.LinearGradient(0, -340, 0, 0); g.add_color_stop_rgb(0, *H_(top)); g.add_color_stop_rgb(1, *H_(bot)); c.set_source(g); c.fill_preserve()
    c.set_source_rgb(*OL); c.set_line_width(6); c.stroke()
    c.save(); body_path(); c.clip(); c.set_source_rgba(1, 1, 1, .14); c.save(); c.translate(60, -10); c.scale(1, .2); c.arc(0, 0, 480, 0, 6.3); c.restore(); c.fill()
    if not alive:
        c.set_source_rgba(.95, .9, .8, .32)
        for dx, dy, r in ((-150, -270, 48), (90, -270, 36), (290, -160, 40), (-20, -170, 30)): c.save(); c.translate(dx, dy); c.scale(1.4, .7); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgba(.28, .24, .2, .6); c.set_line_width(4)
        for dx in (-330, -270, -210, 30, 110, 200): c.move_to(dx, -300 + (dx > 0) * 30); c.curve_to(dx + 12, -220, dx - 10, -130, dx + 4, -50); c.stroke()   # dry wrinkles
    else:
        c.set_source_rgba(.22, .27, .34, .5)
        for dx, dy in ((-80, -260), (110, -230), (260, -160), (-230, -220), (20, -150)): c.arc(dx, dy, 15, 0, 6.3); c.fill()                         # spots
    c.restore()
    c.set_source_rgb(*H_(bot)); c.move_to(-260, -40); c.curve_to(-190, 50, -80, 70, -40, 30); c.curve_to(-80, -6, -170, -30, -260, -40); c.fill_preserve()   # front flipper
    c.set_source_rgb(*OL); c.set_line_width(4); c.stroke()
    hy = -210 - L * .7                                                                             # head: round, raised a little, with a muzzle
    c.save(); c.translate(-560, hy); c.scale(1.12, 1); c.arc(0, 0, 140, 0, 6.3); c.restore()
    g = cairo.LinearGradient(0, hy - 140, 0, hy + 140); g.add_color_stop_rgb(0, *H_(top)); g.add_color_stop_rgb(1, *H_(bot)); c.set_source(g); c.fill_preserve()
    c.set_source_rgb(*OL); c.set_line_width(6); c.stroke()
    c.save(); c.translate(-690, hy + 40); c.scale(1.25, 1); c.arc(0, 0, 62, 0, 6.3); c.restore(); c.set_source_rgb(*H_(mz)); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(5); c.stroke()
    c.set_source_rgb(*OL); c.save(); c.translate(-755, hy + 22); c.scale(1.3, 1); c.arc(0, 0, 16, 0, 6.3); c.restore(); c.fill()    # nose
    c.set_line_width(3); c.move_to(-735, hy + 50); c.curve_to(-715, hy + 66, -690, hy + 66, -670, hy + 54); c.stroke()            # mouth line
    c.set_line_width(2.6)
    for k in range(4): c.move_to(-700, hy + 34 + k * 9); c.line_to(-800, hy + 10 + k * 22); c.stroke()                               # whiskers
    if alive:
        c.set_source_rgb(.06, .06, .08); c.save(); c.translate(-585, hy - 30); c.scale(1, 1.15); c.arc(0, 0, 30, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgb(1, 1, 1); c.arc(-595, hy - 44, 10, 0, 6.3); c.fill()
    else:
        c.set_source_rgba(.25, .2, .16, .45); c.arc(-585, hy - 28, 36, 0, 6.3); c.fill()                                                   # sunken, closed eye
        c.set_source_rgb(*OL); c.set_line_width(5); c.move_to(-612, hy - 28); c.curve_to(-598, hy - 16, -572, hy - 16, -558, hy - 30); c.stroke()
    if frost > 0:
        c.set_source_rgba(.92, .97, 1, .85 * frost)
        for i in range(30): xx = -640 + (i * 47) % 1200; c.arc(xx, -60 - 260 * max(0, 1 - abs(xx + 100) / 700) * (.6 + .4 * math.sin(i)), 7 + i % 3 * 3, 0, 6.3); c.fill()
    c.restore()

# ------------------------------------------------ S1 / S35: the hook (rain vanishing in mid-air above you)
F1 = (HX + 150, GY - 905, 1.5)
STEAM_Y = 640                                                                                      # screen line where the rain dies
def hook_rain(c, t):
    """Screen space: a black cloud across the top, heavy rain pouring down... and flashing into steam above you."""
    tt = t % END
    for dx, dy, r, k in ((-80, 60, 330, .2), (300, 20, 380, .24), (700, 70, 340, .22), (1040, 30, 320, .2), (480, 150, 300, .28), (140, 170, 260, .26), (880, 170, 280, .27)):
        c.set_source_rgb(k, k + .02, k + .06); c.save(); c.translate(dx, dy); c.scale(1, .55); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
    c.set_line_cap(1)
    g = cairo.LinearGradient(0, 150, 0, STEAM_Y); g.add_color_stop_rgba(0, .3, .35, .48, .65); g.add_color_stop_rgba(1, .45, .52, .66, .4); c.set_source(g); c.rectangle(0, 150, 1080, STEAM_Y - 150); c.fill()
    for i in range(190):
        ph = (tt * 2.4 + i * .0731) % 1; x = (i * 97.3) % 1180 - 50; y0 = 120 + ph * (STEAM_Y - 120)
        c.set_source_rgba(.62, .74, .95, .9); c.set_line_width(6); c.move_to(x, y0 - 90); c.line_to(x - 8, y0); c.stroke()
    c.set_source_rgba(.96, .97, 1, .85); c.move_to(-40, STEAM_Y + 40)                              # a band of steam where the rain dies
    for x in range(-40, 1140, 30): c.line_to(x, STEAM_Y - 10 - 26 * abs(math.sin(x / 70 + tt * 3)) - 14 * math.sin(x / 23 - tt * 5))
    c.line_to(1140, STEAM_Y + 40); c.close_path(); c.fill()
    for i in range(22):                                                                          # big clouds of it billowing up
        ph = (tt * 1.1 + i * .0455) % 1; x = (i * 53.3) % 1140 - 30 + 30 * math.sin(i)
        r = 50 + 120 * ph; c.set_source_rgba(1, 1, 1, .7 * (1 - ph) ** 1.3); c.arc(x + 40 * ph * math.sin(i * 2), STEAM_Y - 20 - 230 * ph, r, 0, 6.3); c.fill()
def ice_walls(c, v):
    yh = 960 + (GY - v.y) * v.z
    for sd in (-1, 1):
        x0 = 0 if sd < 0 else 1080; w = 190
        c.set_source_rgb(*H_("#eef5fc")); c.move_to(x0, yh - 760); c.line_to(x0 - sd * w, yh - 700); c.line_to(x0 - sd * (w - 30), yh - 120); c.line_to(x0 - sd * (w + 20), yh + 10); c.line_to(x0, yh + 10); c.close_path(); c.fill()
        c.set_source_rgba(.5, .68, .88, .5); c.set_line_width(5)
        for k in range(4): c.move_to(x0, yh - 600 + k * 150); c.line_to(x0 - sd * (w - 10), yh - 580 + k * 150); c.stroke()
def hook_body(c, lt, t, v):
    D.sky(c, v, t); D.far_layers(c, v, t)
    D.ground(c, v, t); D.grit(c, t if t > 1 else 0.5, v)
    po = POSE["UMB"]
    you(c, t, HX, GY, 1.0, "shocked", po, look=(HX + 150, GY - 2500), goggles=True)
    umbrella2(c, HX, GY, 1.0, po)
    c.save(); c.identity_matrix(); hook_rain(c, t); c.restore()
hook_cam = mv(F1, (HX + 150, GY - 915, 1.57), 1.93)

# ------------------------------------------------ S2: two million years without rain (time-lapse sky + counter)
def silhouette(c, y0, col="#4a3a32", glacier=False):
    c.set_source_rgb(*C_(col)); c.move_to(-200, 1920); c.line_to(-200, y0)
    pts = [(-200, y0), (40, y0 - 260), (180, y0 - 120), (330, y0 - 330), (470, y0 - 150), (600, y0 - 220), (760, y0 - 90), (900, y0 - 300), (1060, y0 - 140), (1280, y0 - 260), (1400, y0)]
    for p in pts: c.line_to(*p)
    c.line_to(1400, 1920); c.close_path(); c.fill()
    if glacier:
        for gx, gy, w in ((470, y0 - 150, 90), (1060, y0 - 140, 80)):
            c.set_source_rgb(.93, .96, 1); c.move_to(gx - w, gy); c.line_to(gx + w, gy); c.line_to(gx + w * .6, gy + 150); c.line_to(gx - w * .6, gy + 150); c.close_path(); c.fill()
def s2(c, lt, t):
    p = (lt * 1.6) % 1; day = math.sin(math.pi * p) ** .6
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, *mix("#081226", "#4f8ccc", day)); g.add_color_stop_rgb(1, *mix("#1a2a48", "#c4dcf0", day)); c.set_source(g); c.rectangle(-200, -200, 1500, 2300); c.fill()
    for i in range(70): c.set_source_rgba(1, 1, 1, .8 * (1 - day)); c.arc((i * 211) % 1300 - 100, (i * 97) % 1150, 2 + i % 3, 0, 6.3); c.fill()
    sx = -150 + 1400 * p; sy = 1250 - 900 * math.sin(math.pi * p)
    glow(c, sx, sy, 260, "#fff2c8", .6 * day); c.set_source_rgba(1, 1, .9, day); c.arc(sx, sy, 70, 0, 6.3); c.fill()
    mx_ = -150 + 1400 * ((p + .5) % 1); my_ = 1250 - 900 * math.sin(math.pi * ((p + .5) % 1)); c.set_source_rgba(.95, .95, 1, 1 - day); c.arc(mx_, my_, 50, 0, 6.3); c.fill()
    for i in range(5):                                                                             # sun trails: days streaking past
        q = (p - i * .04) % 1; c.set_source_rgba(1, .95, .7, .15 * day); c.arc(-150 + 1400 * q, 1250 - 900 * math.sin(math.pi * q), 60, 0, 6.3); c.fill()
    silhouette(c, 1420, mix("#2a2220", "#6c574a", day))
    c.set_source_rgb(*mix("#2b2018", "#9a7658", day)); c.rectangle(-200, 1560, 1500, 400); c.fill()
    for i in range(40): c.set_source_rgba(.2, .14, .1, .5); c.save(); c.translate((i * 157) % 1300 - 100, 1600 + (i * 61) % 330); c.scale(1, .45); c.arc(0, 0, 10 + i % 5 * 6, 0, 6.3); c.restore(); c.fill()
def s2_ui(c, lt, t):
    k_ = cl(lt / 1.3); n = int(2_000_000 * (1 - (1 - k_) ** 3))
    k = back(cl(lt / .25)); c.save(); c.translate(540, 860); c.scale(k, k)
    card(c, -440, -170, 440, 170); text(c, "YEARS WITHOUT RAIN", 0, -95, 48, (.75, .88, 1)); outline_text(c, ("≈ " if n >= 2_000_000 else "") + f"{n:,}", 0, 40, 130, "#ffcf6a", 12); c.restore()

# ------------------------------------------------ S3: the Sahara (not here)
def camel(c, x, y, s, ph):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgb(*H_("#5a3418"))
    c.save(); c.scale(1, .55); c.arc(0, -300, 150, 0, 6.3); c.restore(); c.fill()
    c.save(); c.translate(-10, -250); c.scale(1, .8); c.arc(0, 0, 80, math.pi, 0); c.restore(); c.fill()                    # hump
    c.set_line_width(36); c.set_line_cap(1); c.move_to(120, -180); c.curve_to(190, -220, 200, -300, 220, -360); c.stroke()
    c.save(); c.translate(250, -370); c.scale(1.4, .8); c.arc(0, 0, 36, 0, 6.3); c.restore(); c.fill()
    c.set_line_width(22)
    for k, lx in enumerate((-110, -60, 70, 120)):
        sw = 30 * math.sin(ph * 6.28 + k * math.pi); c.move_to(lx, -150); c.line_to(lx + sw, 0); c.stroke()
    c.restore()
def s3(c, lt, t):
    g = cairo.LinearGradient(0, 0, 0, 1100); g.add_color_stop_rgb(0, *H_("#f1c46e")); g.add_color_stop_rgb(1, *H_("#fbe6b2")); c.set_source(g); c.rectangle(-300, -200, 1800, 2300); c.fill()
    glow(c, 860, 430, 420, "#fff4c0", .9); c.set_source_rgb(1, .98, .85); c.arc(860, 430, 110, 0, 6.3); c.fill()
    for k, (y0, col, a, f) in enumerate(((1060, "#e9b062", 90, 260), (1200, "#e0994c", 130, 330), (1380, "#cf8238", 160, 420), (1600, "#bb6c2a", 190, 520))):
        c.set_source_rgb(*H_(col)); c.move_to(-300, 2000)
        for x in range(-300, 1600, 30): c.line_to(x, y0 - a * math.sin((x + k * 170) / f) - a * .35 * math.sin((x + 40 * k) / (f * .37)))
        c.line_to(1600, 2000); c.close_path(); c.fill()
        c.set_source_rgba(.55, .25, .05, .18); c.move_to(-300, 2000)                                 # the shaded side of each dune
        for x in range(-300, 1600, 30): c.line_to(x, y0 - a * math.sin((x + k * 170) / f) - a * .35 * math.sin((x + 40 * k) / (f * .37)) + 30 + 26 * math.cos((x + k * 170) / f) * a / 90)
        c.line_to(1600, 2000); c.close_path(); c.fill()
        if k == 0: camel(c, 200 + 120 * lt, y0 - 90 * math.sin((200 + 120 * lt) / f) + 5, .45, lt * 1.4)
    for i in range(7):                                                                             # heat shimmer
        yy = 1000 + i * 40; c.set_source_rgba(1, .95, .8, .25); c.set_line_width(4); c.move_to(-100, yy)
        for x in range(-100, 1300, 40): c.line_to(x, yy + 8 * math.sin(x / 50 + lt * 9 + i))
        c.stroke()
def s3_ui(c, lt, t):
    tag(c, 540, 300, "THE SAHARA", cl(lt / .2), 58, "#ffcf6a")
    x_mark(c, 540, 860, 300, cl((lt - .5) / .3), 60)

# ------------------------------------------------ S4: Antarctica from above, crash zoom onto the Dry Valleys
ANT = [(0, 20), (30, 21), (60, 23), (90, 24), (120, 24), (140, 23.5), (155, 21.5), (160, 20), (165, 15), (170, 12), (180, 12), (190, 12), (200, 13), (210, 14), (230, 16),
       (250, 17), (270, 17), (280, 17), (285, 20), (290, 23), (295, 26), (302, 27.5), (303, 25), (300, 20), (298, 16), (300, 13), (315, 12), (325, 13.5), (335, 17), (350, 19), (360, 20)]
MC = (540, 860); MS = 17
def mp(lon, r): a = math.radians(lon); return MC[0] + r * MS * math.sin(a), MC[1] - r * MS * math.cos(a)
DVP = mp(162, 13.2)
def s4(c, lt, t):
    g = cairo.RadialGradient(*MC, 100, *MC, 1400); g.add_color_stop_rgb(0, *H_("#1f5fa0")); g.add_color_stop_rgb(1, *H_("#0b2a52")); c.set_source(g); c.rectangle(-500, -500, 2100, 2900); c.fill()
    c.set_source_rgba(1, 1, 1, .1); c.set_line_width(3)
    for r in (10, 20, 30, 40): c.arc(*MC, r * MS, 0, 6.3); c.stroke()
    for k in range(12): a = k * math.pi / 6; c.move_to(*MC); c.line_to(MC[0] + 800 * math.sin(a), MC[1] - 800 * math.cos(a)); c.stroke()
    for i in range(30): a = i * .7; rr_ = (21 + (i % 5)) * MS; c.set_source_rgba(1, 1, 1, .7); c.arc(MC[0] + rr_ * math.sin(a), MC[1] - rr_ * math.cos(a) + 10 * (i % 3), 6 + i % 4 * 3, 0, 6.3); c.fill()   # sea ice
    c.move_to(*mp(*ANT[0]))
    for lon, r in ANT[1:]: c.line_to(*mp(lon, r))
    c.close_path(); c.set_source_rgb(*H_("#f4f8fc")); c.fill_preserve(); c.set_source_rgb(*H_("#9cc3e6")); c.set_line_width(6); c.stroke()
    g = cairo.RadialGradient(*MC, 30, *MC, 420); g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(1, .7, .82, .95, .45); c.set_source(g)
    c.move_to(*mp(*ANT[0]))
    for lon, r in ANT[1:]: c.line_to(*mp(lon, r))
    c.close_path(); c.fill()
    for lon0, lon1, r0, r1 in ((168, 205, 12, 13.5), (300, 328, 12, 13.5)):                       # ice shelves
        c.move_to(*mp(lon0, r0))
        for k in range(9): c.line_to(*mp(lon0 + (lon1 - lon0) * k / 8, r1 + .4 * math.sin(k)))
        c.line_to(*mp(lon1, r0 - 1.5)); c.line_to(*mp(lon0, r0 - 1.5)); c.close_path(); c.set_source_rgb(*H_("#dbe9f6")); c.fill()
    c.set_source_rgba(.5, .4, .35, .5); c.set_line_width(10)                                      # the Transantarctic Mountains
    c.move_to(*mp(300, 9))
    for k in range(12): c.line_to(*mp(300 - 140 * k / 11 + 3 * math.sin(k * 2), 9 + 4.5 * k / 11))
    c.stroke()
    if lt < .55: outline_text(c, "ANTARCTICA", MC[0] - 20, MC[1] - 40, 74, "#ffffff", 9)
    x, y = DVP; c.set_source_rgb(*H_("#9a7658")); c.save(); c.translate(x, y); c.rotate(.5); c.scale(1, .5); c.arc(0, 0, 26, 0, 6.3); c.restore(); c.fill()
    k = back(cl((lt - .25) / .25)); c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgb(.92, .2, .15); c.move_to(0, 0); c.curve_to(-30, -40, -34, -60, -34, -74); c.arc(0, -74, 34, math.pi, 0); c.curve_to(34, -60, 30, -40, 0, 0); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(0, -74, 13, 0, 6.3); c.fill(); c.restore()
    if lt > .35: outline_text(c, "DRY VALLEYS", x + 10, y + 70, 30, "#ffcf6a", 5)
s4_cam = keys([(0, 540, 900, .95), (.55, 560, 960, 1.1), (1.07, DVP[0], DVP[1] + 10, 3.2)])

# ------------------------------------------------ S5: you're standing in it (drop in, look around)
def s5_body(c, lt, t, v):
    valley(c, v, t)
    drop = 1 - ease(cl(lt / .22)); fy = GY - 700 * drop
    if .2 < lt < .7:                                                                               # dust puff on landing
        w = (lt - .2) / .5
        for i in range(10): c.set_source_rgba(.7, .58, .45, .6 * (1 - w)); c.arc(HX + (i - 4.5) * 90 * (1 + w), GY - 20 - 60 * w * (1 + i % 3), 40 + 70 * w, 0, 6.3); c.fill()
    look = (HX + 3000, GY - 300) if math.sin((lt - .5) * 4) > 0 else (HX - 3000, GY - 300)
    you(c, t, HX, fy, 1.0, "shocked" if lt < .7 else "unsure", POSE["HANDS_UP"] if lt < .5 else POSE["NERVOUS"], look=look if lt > .6 else None)
s5_cam = mv((HX, GY - 470, 1.22), (HX, GY - 440, 1.3), 1.26)

# ------------------------------------------------ S6: almost no snow (looking down at your boots)
_P = [(R.uniform(-200, 1300), R.uniform(-200, 2300), R.uniform(6, 26), R.uniform(0, 1)) for _ in range(700)]
_HEX = [(x + R.uniform(-40, 40), y + R.uniform(-40, 40)) for y in range(-300, 2400, 230) for x in range(-300 + (115 if (y // 230) % 2 else 0), 1500, 230)]
def topdown_ground(c, col0="#a5815f", col1="#8a6a4e"):
    g = cairo.LinearGradient(0, -300, 0, 2400); g.add_color_stop_rgb(0, *H_(col0)); g.add_color_stop_rgb(1, *H_(col1)); c.set_source(g); c.rectangle(-400, -400, 2000, 3000); c.fill()
    c.set_source_rgba(.3, .2, .14, .45); c.set_line_width(7)
    pts = _HEX
    for i, (x, y) in enumerate(pts):
        for j in range(i + 1, min(i + 14, len(pts))):
            x2, y2 = pts[j]
            if 150 < math.hypot(x2 - x, y2 - y) < 290 and y2 >= y - 5: c.move_to(x, y); c.line_to(x2, y2)
    c.stroke()
    for x, y, r, s in _P: c.set_source_rgb(*mix("#4e3e34", "#c0a080", s)); c.save(); c.translate(x, y); c.scale(1, .8); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
def boots_top(c, x, y, s=1.0):
    """Your two boots seen from above (toes pointing up the screen), trouser legs and parka hem at the bottom edge."""
    for sd in (-1, 1):
        c.save(); c.translate(x + sd * 150 * s, y); c.rotate(sd * .1)
        c.set_source_rgb(*YOU["pants"]); rr(c, -95 * s, 60 * s, 95 * s, 520 * s, 40 * s); c.fill()
        c.set_source_rgb(*H_("#2a2420")); c.move_to(-88 * s, 120 * s); c.curve_to(-100 * s, -120 * s, -70 * s, -230 * s, 0, -240 * s); c.curve_to(70 * s, -230 * s, 100 * s, -120 * s, 88 * s, 120 * s); c.close_path(); c.fill()   # sole edge
        c.set_source_rgb(*H_("#6b4a33")); c.move_to(-74 * s, 110 * s); c.curve_to(-86 * s, -100 * s, -60 * s, -210 * s, 0, -218 * s); c.curve_to(60 * s, -210 * s, 86 * s, -100 * s, 74 * s, 110 * s); c.close_path(); c.fill()
        c.set_source_rgb(*H_("#8a6447")); c.save(); c.translate(0, -150 * s); c.scale(1, .7); c.arc(0, 0, 58 * s, 0, 6.3); c.restore(); c.fill()   # toe cap
        c.set_source_rgb(.95, .9, .8); c.set_line_width(7 * s)
        for k in range(4): yy = -60 * s + k * 38 * s; c.move_to(-34 * s, yy); c.line_to(34 * s, yy + 14 * s); c.move_to(34 * s, yy); c.line_to(-34 * s, yy + 14 * s)
        c.stroke(); c.restore()
    c.set_source_rgb(*YOU["top"]); c.move_to(x - 520 * s, y + 520 * s); c.curve_to(x - 300 * s, y + 380 * s, x + 300 * s, y + 380 * s, x + 520 * s, y + 520 * s); c.line_to(x + 520 * s, y + 900 * s); c.line_to(x - 520 * s, y + 900 * s); c.close_path(); c.fill()
def s6(c, lt, t):
    topdown_ground(c)
    sx, sy = 760, 760                                                                              # the only snow in sight
    c.set_source_rgb(.97, .98, 1)
    for dx, dy, r in ((-30, 0, 46), (20, -8, 40), (40, 18, 30), (-10, 22, 28)): c.arc(sx + dx, sy + dy, r, 0, 6.3); c.fill()
    c.set_source_rgba(.6, .75, .9, .5); c.arc(sx + 10, sy + 20, 30, 0, 3.14); c.fill()
    boots_top(c, 520, 1560, 1.0)
def s6_ui(c, lt, t):
    k = cl((lt - .35) / .25)
    if k > 0:
        c.set_source_rgba(1, .82, .25, k); c.set_line_width(10); c.set_line_cap(1); c.move_to(560, 520); c.curve_to(640, 560, 690, 620, 712, 680); c.stroke()
        c.move_to(712, 690); c.line_to(680, 650); c.line_to(735, 655); c.close_path(); c.fill()
        tag(c, 420, 480, "THAT'S ALL OF IT", k, 50, "#ffffff")
s6_cam = mv((540, 820, 1.08), (540, 990, 1.0), 1.49)

# ------------------------------------------------ S7: just bare brown rock (wide, walking, big boulders in front)
def bigrock(c, x, y, h, col="#5e4a3e"):
    c.set_source_rgba(0, 0, 0, .2); c.save(); c.translate(x, y + 8); c.scale(1, .15); c.arc(0, 0, h * 1.05, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgb(*C_(col)); c.move_to(x - h * .95, y); c.line_to(x - h * .75, y - h * .5); c.line_to(x - h * .2, y - h * .85); c.line_to(x + h * .45, y - h * .7); c.line_to(x + h * .95, y - h * .1); c.line_to(x + h, y); c.close_path(); c.fill()
    c.set_source_rgba(1, .92, .8, .2); c.move_to(x - h * .75, y - h * .5); c.line_to(x - h * .2, y - h * .85); c.line_to(x - h * .25, y - h * .25); c.close_path(); c.fill()
    c.set_source_rgba(0, 0, 0, .15); c.move_to(x + h * .45, y - h * .7); c.line_to(x + h * .95, y - h * .1); c.line_to(x + h * .2, y - h * .1); c.close_path(); c.fill()
def s7_body(c, lt, t, v):
    valley(c, v, t)
    for bx, by, h in ((HX - 1100, GY + 260, 160), (HX + 700, GY + 200, 120), (HX - 200, GY + 420, 240), (HX + 1200, GY + 500, 300), (HX - 900, GY + 700, 420), (HX + 400, GY + 820, 520), (HX - 1500, GY + 1100, 700), (HX + 1500, GY + 1150, 760)):
        bigrock(c, bx, by, h)
s7_cam = mv((HX - 500, GY - 120, .72, 2), (HX + 500, GY - 80, .82, -1), 1.63)

# ------------------------------------------------ S8 / S29: Mars
def mars(c, lt, morph=1.0, rover=True, earth=False):
    g = cairo.LinearGradient(0, 0, 0, 1200); g.add_color_stop_rgb(0, *H_("#5d93cf" if earth else "#b97a4e")); g.add_color_stop_rgb(1, *H_("#d6e6f4" if earth else "#ecc195")); c.set_source(g); c.rectangle(-400, -400, 2000, 1700); c.fill()
    if not earth:
        glow(c, 260, 420, 160, "#cfe4ff", .55); c.set_source_rgb(.97, .96, .92); c.arc(260, 420, 34, 0, 6.3); c.fill()           # small, far sun with a bluish halo
        c.set_source_rgb(.9, .8, .7); c.arc(860, 300, 14, 0, 6.3); c.fill()                                                     # a moon (Phobos)
    c.set_source_rgb(*H_("#7a6252" if earth else "#8e4a2c")); c.move_to(-400, 1180)
    for x, y in ((-100, 1180), (-40, 1040), (260, 1030), (320, 1180), (520, 1180), (600, 1080), (900, 1070), (960, 1180), (1500, 1180)): c.line_to(x, y)
    c.line_to(1500, 1300); c.line_to(-400, 1300); c.close_path(); c.fill()
    g = cairo.LinearGradient(0, 1150, 0, 1950)
    g.add_color_stop_rgb(0, *mix("#b99878", "#c4663a", morph)); g.add_color_stop_rgb(1, *mix("#6e523e", "#7a3218", morph)); c.set_source(g); c.rectangle(-400, 1150, 2000, 900); c.fill()
    for x, y, r, s in _P[:260]:
        yy = 1170 + (y % 800) ** 1.0; rr_ = r * (.3 + (yy - 1150) / 700)
        c.set_source_rgb(*mix(mix("#4e3e34", "#a88a6e", s), mix("#5a2210", "#c0603a", s), morph)); c.save(); c.translate(x, yy); c.scale(1, .5); c.arc(0, 0, rr_, 0, 6.3); c.restore(); c.fill()
    if rover:
        c.save(); c.translate(1050, 1230); c.scale(.3, .3); D.rover(c, 0, 0, 0); c.restore()
        c.set_source_rgba(.4, .15, .05, .35); c.set_line_width(10)
        for d in (-30, 30): c.move_to(1000 + d, 1240); c.curve_to(800 + d, 1300, 650 + d * 2, 1500, 420 + d * 4, 1950); c.stroke()
def s8(c, lt, t):
    mars(c, lt, morph=ez(lt / .45))
    you(c, t, 470, 1780, 1.0, "shocked", POSE["CHEEKS"] if lt > .3 else POSE["IDLE"], look=None)
s8_cam = mv((540, 1000, 1.0), (520, 1040, 1.1), 1.42)

# ------------------------------------------------ S9: over your shoulder, something lying up ahead
def s9_body(c, lt, t, v):
    valley(c, v, t)
    bigrock(c, HX + 820, GY + 60, 110); bigrock(c, HX + 430, GY + 75, 70)
    c.set_source_rgba(.42, .4, .4, .85); c.save(); c.translate(HX + 620, GY + 52); c.scale(1, .32); c.arc(0, 0, 150, 0, 6.3); c.restore(); c.fill()   # just a grey lump
    for k in range(5):
        c.set_source_rgba(1, .95, .85, .18); c.set_line_width(10); c.move_to(HX + 380, GY + 10 - k * 18)
        for xx in range(HX + 380, HX + 880, 30): c.line_to(xx, GY + 10 - k * 18 + 6 * math.sin(xx / 30 + lt * 8 + k))
        c.stroke()
    qmark(c, HX + 640, GY - 190, 170, cl((lt - .5) / .3), "#ffcf6a")
    you(c, t, HX - 40, GY + 470 - 60 * lt, 1.25 - .05 * lt, "idle", walk(POSE["IDLE"], lt * 1.4), view="back")
s9_cam = mv((HX + 200, GY - 180, .95), (HX + 300, GY - 80, 1.15), 2.37)

# ------------------------------------------------ S10: hold out your hand (POV looking up)
def s10(c, lt, t):
    g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgb(0, *H_("#5d93cf")); g.add_color_stop_rgb(1, *H_("#c4dcf0")); c.set_source(g); c.rectangle(-200, -200, 1500, 2400); c.fill()
    for dx, dy, r, k in ((-260, 330, 230, .5), (0, 280, 300, .55), (260, 330, 230, .5), (-120, 380, 200, .45), (140, 380, 210, .46)): c.set_source_rgb(k, k + .03, k + .08); c.save(); c.translate(540 + dx, dy); c.scale(1, .55); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgb(*H_("#6c574a")); c.move_to(-200, 2000); c.line_to(-200, 1250); c.line_to(80, 1380); c.line_to(160, 1560); c.line_to(260, 1700); c.line_to(300, 2000); c.close_path(); c.fill()
    c.move_to(1300, 2000); c.line_to(1300, 1150); c.line_to(1000, 1300); c.line_to(930, 1500); c.line_to(840, 1680); c.line_to(820, 2000); c.close_path(); c.fill()
    D.pov_palm(c, max(t, 14.76))
s10_cam = mv((540, 960, 1.0), (540, 960, 1.04), 1.86)

# ------------------------------------------------ S11 / S12: a snowflake lands... and vanishes straight into vapour
def flake(c, x, y, s, rot, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.set_source_rgba(1, 1, 1, a); c.set_line_width(9 * s); c.set_line_cap(1)
    for d in range(6):
        an = d * math.pi / 3; ca, sa = math.cos(an), math.sin(an); c.move_to(0, 0); c.line_to(60 * s * ca, 60 * s * sa)
        for f in (.45, .72):
            px, py = 60 * s * f * ca, 60 * s * f * sa
            for sd in (-1, 1): b = an + sd * .7; c.move_to(px, py); c.line_to(px + 22 * s * math.cos(b), py + 22 * s * math.sin(b))
    c.stroke(); c.set_source_rgba(.4, .6, .85, .7 * a); c.set_line_width(3 * s); c.arc(0, 0, 64 * s, 0, 6.3); c.stroke(); c.restore()
def closeground(c, yh=1050):
    g = cairo.LinearGradient(0, 0, 0, yh); g.add_color_stop_rgb(0, *H_("#7fb0e0")); g.add_color_stop_rgb(1, *H_("#dbe8f3")); c.set_source(g); c.rectangle(-300, -300, 1700, yh + 300); c.fill()
    silhouette(c, yh, "#8d6c53")
    g = cairo.LinearGradient(0, yh, 0, 2000); g.add_color_stop_rgb(0, *H_("#a5815f")); g.add_color_stop_rgb(1, *H_("#6e523e")); c.set_source(g); c.rectangle(-300, yh, 1700, 2600); c.fill()
def s11(c, lt, t):
    closeground(c, 560)
    for bx, by, h in ((80, 1750, 380), (1020, 1800, 440)): bigrock(c, bx, by, h, "#4f3f35")
    c.set_source_rgb(*H_("#5a483c")); c.move_to(220, 1500); c.line_to(300, 1220); c.line_to(780, 1200); c.line_to(880, 1500); c.close_path(); c.fill()   # a flat-topped rock
    c.set_source_rgba(1, .92, .8, .15); c.move_to(300, 1220); c.line_to(780, 1200); c.line_to(740, 1260); c.line_to(330, 1270); c.close_path(); c.fill()
    for j, (x0, t0, s, yl) in enumerate(((330, -.3, .7, 1215), (720, .2, .65, 1205), (160, .5, .75, 1560), (900, -.1, .6, 1600), (450, .7, .55, 1210), (620, .9, .7, 1208))):
        k = cl((lt - t0) / 1.2)
        if k > 0: flake(c, x0 + (40 * math.sin(k * 7 + j) if k < 1 else 40 * math.sin(7 + j)), 100 + (yl - 100) * k, s, lt * (k < 1) + j)
    k = cl(lt / 1.5); fx, fy = 540 + 30 * math.sin(k * 5) * (1 - k), -80 + (1190 + 80) * ease(k)
    flake(c, fx, fy, .9, lt * .8 * (1 - k))
s11_cam = mv((540, 900, 1.15), (540, 1130, 1.25), 1.96)
def s12(c, lt, t):
    g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgb(0, *H_("#6e5a4c")); g.add_color_stop_rgb(1, *H_("#3e3028")); c.set_source(g); c.rectangle(-300, -300, 1700, 2600); c.fill()
    for x, y, r, s in _P[:160]: c.set_source_rgba(*mix("#2a2018", "#8a7060", s), .7); c.arc(x, y * .9, r * 2.5, 0, 6.3); c.fill()
    glow(c, 540, 1050, 380, "#cfe6ff", .25)
    v = cl((lt - .35) / 1.1)
    flake(c, 540, 1050, 2.6 * (1 - .25 * v), lt * .3, 1 - v)
    for i in range(16):                                                                            # straight to vapour
        ph = cl((lt - .35 - i * .05) / 1.2)
        if 0 < ph < 1: c.set_source_rgba(1, 1, 1, .55 * (1 - ph)); c.arc(540 + 140 * math.sin(i * 2.3) * (1 + ph), 1050 - 520 * ph - i * 8, 30 + 90 * ph, 0, 6.3); c.fill()
def s12_ui(c, lt, t):
    k = cl(lt / .25); card(c, 90, 230, 990, 560, k)
    if k <= 0: return
    flake(c, 230, 400, .9, 0, k); text(c, "ICE", 230, 520, 40, (1, 1, 1))
    c.set_source_rgba(1, 1, 1, k); c.set_line_width(8); c.move_to(330, 400); c.line_to(440, 400); c.stroke(); c.move_to(640, 400); c.line_to(750, 400); c.stroke()
    c.move_to(750, 400); c.line_to(725, 380); c.line_to(725, 420); c.close_path(); c.fill()
    c.set_source_rgba(.5, .75, 1, k); c.move_to(540, 330); c.curve_to(500, 390, 490, 430, 540, 450); c.curve_to(590, 430, 580, 390, 540, 330); c.fill()   # the water drop it never becomes
    text(c, "WATER", 540, 520, 40, (.6, .8, 1)); x_mark(c, 540, 400, 70, cl((lt - .5) / .3), 18)
    for dx, dy, r in ((-40, 10, 40), (10, -10, 50), (55, 12, 36)): c.set_source_rgba(1, 1, 1, .9 * k); c.arc(850 + dx, 400 + dy, r, 0, 6.3); c.fill()
    text(c, "VAPOUR", 850, 520, 40, (1, 1, 1))
s12_cam = mv((540, 1000, 1.0), (540, 1020, 1.14), 1.8)

# ------------------------------------------------ S13 / S16: cross-section, ice sheet / mountains / valley
GB = 1260
def ice_top(x): return 640 + 330 * (max(0, x) / 560) ** 1.5
MT = [(500, GB), (540, 900), (600, 700), (650, 820), (700, 620), (760, 790), (800, 760), (850, 960), (900, GB)]
def xsec(c, lt, t, shift=0.0, arrows=0.0, warm=False):
    g = cairo.LinearGradient(0, 0, 0, GB); g.add_color_stop_rgb(0, *H_("#1f4f8a")); g.add_color_stop_rgb(1, *H_("#7fa9d6")); c.set_source(g); c.rectangle(-500, -500, 2200, GB + 500); c.fill()
    c.set_source_rgb(*H_("#4a3a32")); c.rectangle(-500, GB, 2200, 1200); c.fill()
    c.set_source_rgba(1, 1, 1, .06)
    for k in range(8): c.rectangle(-500, GB + 50 + k * 90, 2200, 26); c.fill()
    xe = 570 - shift
    c.move_to(-500, GB); c.line_to(-500, 600)
    for x in range(-100, int(xe) + 1, 20): c.line_to(x, ice_top(x + shift))
    c.line_to(xe + 30, ice_top(xe + shift) + 90); c.line_to(xe + 20, GB); c.close_path()
    g = cairo.LinearGradient(0, 600, 0, GB); g.add_color_stop_rgb(0, *H_("#ffffff")); g.add_color_stop_rgb(1, *H_("#d6e8f8")); c.set_source(g); c.fill_preserve()
    c.set_source_rgb(*H_("#2a5d9a")); c.set_line_width(8); c.stroke()
    c.set_source_rgba(.45, .62, .82, .45); c.set_line_width(4)
    for k in range(4):
        y0 = 800 + k * 110; c.move_to(-500, y0)
        for x in range(-500, int(xe), 30): c.line_to(x, max(ice_top(x + shift) + 30, y0) + 8 * math.sin(x / 60 + k))
        c.stroke()
    c.move_to(*MT[0])
    for p_ in MT[1:]: c.line_to(*p_)
    c.close_path(); c.set_source_rgb(*H_("#7a6252")); c.fill()
    c.set_source_rgba(0, 0, 0, .18); c.move_to(700, 620); c.line_to(760, 790); c.line_to(800, 760); c.line_to(850, 960); c.line_to(900, GB); c.line_to(720, GB); c.close_path(); c.fill()
    for (x0, y0) in MT[1:-1]:
        if y0 < 760: c.set_source_rgb(.96, .97, 1); c.move_to(x0 - 30, y0 + 50); c.line_to(x0, y0); c.line_to(x0 + 30, y0 + 46); c.close_path(); c.fill()
    c.set_source_rgb(*H_("#a5815f")); c.rectangle(890, GB - 22, 900, 22); c.fill()
    for i in range(9): bigrock(c, 930 + i * 55, GB - 20, 9 + (i % 3) * 4)
    if arrows > 0:
        c.set_line_cap(1)
        for i in range(10):
            ph = (lt * .9 + i / 10) % 1; x = 520 + 480 * ph; y = 640 + 600 * ph ** 1.25 - 40 * math.sin(ph * 3.14)
            col = mix("#9fd8ff", "#ff9a4a", ph) if warm else H_("#e8f6ff")
            c.save(); c.translate(x, y); c.rotate(.8 + .15 * ph); c.set_source_rgba(*col, arrows * math.sin(math.pi * ph))
            c.move_to(-34, -26); c.line_to(8, 0); c.line_to(-34, 26); c.line_to(-22, 0); c.close_path(); c.fill(); c.restore()
def s13(c, lt, t):
    sh = 180 * (1 - ease(cl(lt / .88)))
    xsec(c, lt, t, shift=sh)
    if lt > .88:
        a = cl((lt - .88) / .12); c.set_source_rgba(.95, .2, .15, a); c.set_line_width(14); c.set_line_cap(1); c.move_to(530, 760); c.line_to(530, 1000); c.stroke()
        stamp(c, 300, 560, "BLOCKED", cl((lt - .9) / .25), 60, (.92, .2, .15))
    for k in range(3):
        ph = cl(lt / .88); ax = 120 + 50 * k + 300 * ph
        c.set_source_rgba(1, .82, .25, 1 - cl((lt - .9) / .2)); c.move_to(ax, 880 + k * 110); c.line_to(ax - 80, 840 + k * 110); c.line_to(ax - 80, 920 + k * 110); c.close_path(); c.fill()
    tag(c, 250, 1180, "ICE SHEET", 1.0, 52, "#9fd8ff")
    tag(c, 700, 520, "MOUNTAINS", 1.0, 48, "#ffffff")
    tag(c, 880, 1180, "DRY VALLEY", 1.0, 40, "#ffcf6a")
    act(c, "man", YOU, 1010, GB - 22, .1, t, "unsure", POSE["IDLE"], 1)
s13_cam = mv((560, 960, 1.0), (580, 960, 1.05), 1.95)
def s16(c, lt, t):
    xsec(c, lt, t, arrows=1.0, warm=True)
    tag(c, 470, 560, "COLD", 1.0, 52, "#9fd8ff"); tag(c, 800, 1190, "WARMER + DRIER", 1.0, 42, "#ff9a4a")
    act(c, "man", YOU, 1010, GB - 22, .1, t, "shocked", POSE["BRACE"], 1)
s16_cam = mv((620, 920, 1.08), (660, 960, 1.16), 1.73)

# ------------------------------------------------ S14: the freezing air pours off the ice sheet, down the mountains
def s14(c, lt, t):
    g = cairo.LinearGradient(0, -700, 0, 600); g.add_color_stop_rgb(0, *H_("#3f78b8")); g.add_color_stop_rgb(1, *H_("#c4dcf0")); c.set_source(g); c.rectangle(-300, -900, 1700, 1700); c.fill()
    c.set_source_rgb(*H_("#f4f8fc")); c.move_to(-300, 300); c.line_to(-300, -60)                  # the ice sheet on top
    for x in range(-300, 1400, 50): c.line_to(x, -60 + 30 * math.sin(x / 160))
    c.line_to(1400, 300); c.close_path(); c.fill()
    c.set_source_rgb(*H_("#7a6252")); c.move_to(-300, 2100)                                        # the mountain wall, right in front of you
    for x, y in ((-300, 260), (60, 180), (220, 330), (420, 200), (600, 360), (760, 220), (980, 320), (1400, 240)): c.line_to(x, y)
    c.line_to(1400, 2100); c.close_path(); c.fill()
    c.set_source_rgba(.2, .15, .14, .3); c.set_line_width(26)
    for k in range(3):
        c.move_to(-300, 700 + k * 330)
        for x in range(-300, 1400, 60): c.line_to(x, 700 + k * 330 + 30 * math.sin(x / 110 + k))
        c.stroke()
    c.set_source_rgb(.93, .96, 1); c.move_to(420, 200); c.line_to(600, 220); c.line_to(560, 620); c.line_to(520, 760); c.line_to(470, 600); c.close_path(); c.fill()   # a glacier tongue spilling through
    g = cairo.LinearGradient(0, 1500, 0, 2100); g.add_color_stop_rgb(0, *H_("#a5815f")); g.add_color_stop_rgb(1, *H_("#7e5f46")); c.set_source(g); c.rectangle(-300, 1600, 1700, 600); c.fill()
    c.set_line_cap(1)
    for i in range(18):                                                                            # rivers of freezing air pouring over the rim and down the face
        ph = (lt * .75 + i * .0611) % 1; x0 = -200 + (i * 83) % 1400; y = 150 + ph * 1650
        c.set_source_rgba(.92, .97, 1, .6 * math.sin(math.pi * ph)); c.set_line_width(16 + (i % 3) * 8)
        c.move_to(x0 - 40, y - 380); c.curve_to(x0, y - 250, x0 + 30 * math.sin(i), y - 120, x0 + 60 * ph, y); c.stroke()
    for i in range(30):
        ph = (lt * 1.4 + i * .033) % 1; c.set_source_rgba(.45, .35, .28, .7); c.arc(-100 + 1300 * ph, 1700 + (i * 41) % 300 - 80 * math.sin(ph * 6), 8 + i % 3 * 3, 0, 6.3); c.fill()
def s14_ui(c, lt, t):
    if lt > 1.55: tag(c, 540, 300, "THE ICE SHEET", cl((lt - 1.6) / .2), 58, "#9fd8ff")
s14_cam = mv((540, 260, 1.0), (540, 1000, 1.0), 2.2)

# ------------------------------------------------ S15: 320 km/h
def s15_body(c, lt, t, v):
    valley(c, v, t)
    D.wind(c, t, v)
    rot = -.17 + .05 * math.sin(lt * 9); sx = 30 * math.sin(lt * 6.5)
    you(c, t, HX + sx, GY, 1.0, "shocked", POSE["BRACE"], rot=rot, look=(-3000, GY - 400))
def s15_ui(c, lt, t):
    speedlines(c, t, .8)
    a = 1.0; n = int(round(320 * ease(cl((t - 24.6) / .6))))
    card(c, 120, 100, 960, 540, a); text(c, "WIND: UP TO", 540, 165, 44, (.85, .95, 1)); outline_text(c, f"{n} KM/H", 540, 275, 106, "#ffffff", 12)
    if n >= 320: text(c, "FASTER THAN A", 540, 425, 44, (1, .82, .4)); text(c, "CATEGORY 5 HURRICANE", 540, 487, 44, (1, .82, .4))
s15_cam = mv((HX - 40, GY - 640, 1.75, -5), (HX - 20, GY - 660, 1.9, -8), 2.47)

# ------------------------------------------------ S17: dries out any water, ice... or snow
def wind_sweep(c, lt, a=1.0, y0=900, y1=1700):
    c.set_line_cap(1)
    for i in range(16):
        ph = (lt * .8 + i * .0625) % 1; yy = y0 + (i * 71) % (y1 - y0); xa = -400 + 2200 * ph; L = 500 + (i % 4) * 180
        c.set_source_rgba(1, .85, .6, .45 * a * math.sin(math.pi * ph)); c.set_line_width(12 + (i % 3) * 6)
        c.move_to(xa - L, yy - 30); c.curve_to(xa - L * .5, yy - 10, xa - L * .2, yy + 8 * math.sin(i), xa, yy); c.stroke()
def vapour(c, x, y, ph, n=10, sp=120, a=.6):
    for i in range(n):
        q = cl(ph * 1.3 - i * .03)
        if 0 < q < 1: c.set_source_rgba(1, 1, 1, a * (1 - q)); c.arc(x + sp * math.sin(i * 2.1) + 260 * q, y - 380 * q - i * 6, 26 + 70 * q, 0, 6.3); c.fill()
def s17a(c, lt, t):
    closeground(c, 820)
    for bx, by, h in ((-80, 1780, 300), (1280, 1830, 360)): bigrock(c, bx, by, h, "#4f3f35")
    kw = cl((lt - (29.58 - 28.65)) / .7); ki = cl((lt - (30.22 - 28.65)) / .5)
    s = 1 - ease(kw)                                                                                # the puddle shrinks to nothing
    if s > .01: c.set_source_rgba(.55, .78, 1, .9); c.save(); c.translate(330, 1350); c.scale(s, s * .3); c.arc(0, 0, 230, 0, 6.3); c.restore(); c.fill()
    if s > .01: c.set_source_rgba(1, 1, 1, .5); c.save(); c.translate(280, 1320); c.scale(s, s * .2); c.arc(0, 0, 90, 0, 6.3); c.restore(); c.fill()
    vapour(c, 330, 1330, kw)
    si = 1 - ease(ki)                                                                               # the block of ice sublimates away
    if si > .01:
        c.save(); c.translate(820, 1420); c.scale(si, si)
        c.set_source_rgb(*H_("#cfe6fb")); c.move_to(-150, 0); c.line_to(-120, -230); c.line_to(40, -280); c.line_to(150, -170); c.line_to(140, 0); c.close_path(); c.fill_preserve()
        c.set_source_rgb(*H_("#7fb0e0")); c.set_line_width(6); c.stroke()
        c.set_source_rgba(1, 1, 1, .7); c.move_to(-100, -200); c.line_to(20, -250); c.line_to(-40, -120); c.close_path(); c.fill(); c.restore()
    vapour(c, 820, 1250, ki)
    wind_sweep(c, lt)
s17a_cam = mv((420, 1050, 1.0), (640, 1060, 1.03), 1.91)
def s17b(c, lt, t):
    g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgb(0, *H_("#a5866c")); g.add_color_stop_rgb(1, *H_("#6e5644")); c.set_source(g); c.rectangle(-300, -300, 1700, 2600); c.fill()
    for x, y, r, s_ in _P[:180]: c.set_source_rgba(*mix("#5a4434", "#c0a080", s_), .75); c.arc(x, y * .9, r * 2.2, 0, 6.3); c.fill()
    k = cl((lt - .1) / .95); s = 1 - ease(k)
    if s > .01:
        c.save(); c.translate(540, 1080); c.scale(1.35 * s, 1.35 * s); c.set_source_rgb(.97, .98, 1)
        for dx, dy, r in ((-160, 30, 170), (40, -30, 210), (220, 40, 150), (-30, 80, 140), (100, 60, 120)): c.save(); c.translate(dx, dy); c.scale(1, .55); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgba(.55, .7, .88, .4); c.save(); c.translate(30, 120); c.scale(1, .2); c.arc(0, 0, 300, 0, 6.3); c.restore(); c.fill()
        for i in range(30): c.set_source_rgba(1, 1, 1, .9); c.arc(-260 + (i * 37) % 520, -60 + (i * 53) % 200, 5, 0, 6.3); c.fill()
        c.restore()
    vapour(c, 540, 1000, k, n=18, sp=220, a=.75)
    wind_sweep(c, lt, 1.0, 700, 1500)
s17b_cam = mv((540, 1040, 1.15), (560, 1020, 1.3), 1.21)

# ------------------------------------------------ S18 / S19 / S27: close-ups
def cu_body(exp, pose, look=None, marks=0.0):
    def f(c, lt, t, v):
        valley(c, v, t)
        you(c, t, HX, GY, 1.0, exp(lt) if callable(exp) else exp, pose, look=look(lt) if callable(look) else look)
    return f
s18_cam = mv((HX, GY - 690, 3.3), (HX, GY - 680, 3.7), 1.69)
s19_cam = keys([(0, HX + 160, GY - 360, .95, -9), (.22, HX + 100, GY - 520, 1.45, -6), (.87, HX + 90, GY - 540, 1.6, -5)])
def s19_ui(c, lt, t):
    k = back(cl((lt - .25) / .2))
    if k > 0: c.save(); c.translate(900, 520); c.scale(k, k); outline_text(c, "!", 0, 0, 220, "#ffcf6a", 18); c.restore()
s27_cam = mv((HX, GY - 520, 1.25, 2), (HX, GY - 560, 1.42, -2), 1.52)
def s27_ui(c, lt, t):
    for k, (x, y, s, ta) in enumerate(((250, 520, 140, .1), (850, 470, 170, .35), (560, 330, 120, .65))): qmark(c, x, y, s, cl((lt - ta) / .25), "#ffcf6a")

# ------------------------------------------------ S20 / S22 / S24: the seal
def s20_body(c, lt, t, v):
    valley(c, v, t)
    seal(c, SX, GY + 70, 1.0, t)
s20_cam = keys([(0, SX - 40, GY - 260, .45, -4), (.22, SX - 40, GY - 160, .66, 0), (1.27, SX - 50, GY - 150, .72, 1)])
def seal_body(extra=None, n=1):
    def f(c, lt, t, v):
        valley(c, v, t)
        if extra: extra(c, lt, t, v)
        seal(c, SX, GY + 70, 1.0, t)
        D.grit(c, 2.0, v) if False else None
    return f
def s20_ui(c, lt, t):
    pass
s22_cam = mv((SX - 560, GY - 160, 1.9), (SX - 590, GY - 160, 2.2), 1.56)
def s22_ui(c, lt, t):
    k = back(cl((lt - .35) / .25))
    if k <= 0: return
    c.save(); c.translate(780, 520); c.rotate(.06); c.scale(k, k)
    rr(c, -210, -190, 210, 190, 24); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(.15, .15, .2); c.set_line_width(6); c.stroke()
    rr(c, -210, -190, 210, -90, 24); c.set_source_rgb(.85, .2, .18); c.fill()
    for dx in (-120, 120): c.set_source_rgb(.3, .3, .35); c.arc(dx, -190, 14, 0, 6.3); c.fill()
    text(c, "LAST WEEK?", 0, -132, 44, (1, 1, 1)); outline_text(c, "?", 0, 70, 160, "#e03a2e", 0) if False else text(c, "7", 0, 60, 170, (.15, .15, .2))
    c.restore()
def s23_body(c, lt, t, v):
    valley(c, v, t)
    seal(c, SX - 330, GY + 60, .55, t)
    you(c, t, SX + 330, GY + 200, 1.0, "unsure", POSE["POINT_DL"], look=None)
s23_cam = mv((SX + 60, GY - 330, 1.05), (SX + 60, GY - 300, .92), 1.04)
def seal_top(c, x, y, s, rot):
    """A dried seal seen from above: fat oval body, round head with whiskers, front flippers, two little splayed rear flippers."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); OL = (.17, .14, .19)
    c.set_source_rgba(0, 0, 0, .25); c.save(); c.translate(16, 16); c.scale(1, .5); c.arc(0, 0, 300, 0, 6.3); c.restore(); c.fill()
    for sd in (-1, 1):                                                                               # rear flippers, splayed
        c.save(); c.translate(290, sd * 26); c.rotate(sd * .28); c.set_source_rgb(*H_("#5c5248")); c.save(); c.scale(1, .45); c.arc(70, 0, 80, 0, 6.3); c.restore(); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(5); c.stroke(); c.restore()
    for sd in (-1, 1):                                                                               # front flippers
        c.save(); c.translate(-140, sd * 105); c.rotate(sd * .7); c.set_source_rgb(*H_("#5c5248")); c.save(); c.scale(1, .4); c.arc(0, 0, 60, 0, 6.3); c.restore(); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(5); c.stroke(); c.restore()
    c.set_source_rgb(*H_("#9c8f7e")); c.save(); c.scale(1, .36); c.arc(0, 0, 320, 0, 6.3); c.restore(); c.fill_preserve(); c.set_source_rgb(*OL); c.set_line_width(6); c.stroke()
    c.set_source_rgb(*H_("#8a7d6c")); c.arc(-320, 0, 88, 0, 6.3); c.fill_preserve(); c.set_source_rgb(*OL); c.stroke()
    c.set_source_rgb(*H_("#c2b5a0")); c.save(); c.translate(-395, 0); c.scale(.7, 1); c.arc(0, 0, 48, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgb(*OL); c.arc(-428, 0, 11, 0, 6.3); c.fill(); c.set_line_width(2.5)
    for sd in (-1, 1):
        for k in range(3): c.move_to(-395, sd * (14 + k * 10)); c.line_to(-470, sd * (40 + k * 22)); c.stroke()
    c.set_source_rgba(.95, .9, .8, .32)
    for dx, dy, r in ((-60, -60, 50), (80, 40, 40), (160, -50, 36)): c.save(); c.translate(dx, dy); c.scale(1.4, .7); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
    c.restore()
def s24a(c, lt, t):
    topdown_ground(c)
    for x, y, s, r in ((300, 520, .55, .4), (780, 820, .48, -1.2), (420, 1180, .62, 2.6), (880, 1420, .45, 1.0), (200, 1640, .5, -.5), (650, 300, .4, 3.4), (980, 300, .35, 1.9)): seal_top(c, x, y, s, r)
def s24a_body(c, lt, t, v):
    valley(c, v, t)
    for x, y, s, f in ((SX + 1500, GY + 40, .25, True), (SX - 1300, GY + 90, .33, False), (SX + 650, GY + 170, .5, True), (SX - 380, GY + 520, .95, False)): seal(c, x, y, s, t, flip=f)
s24a_cam = mv((SX - 300, GY - 300, .52), (SX + 300, GY - 250, .64), 1.6)
s24b_cam = mv((SX - 420, GY - 120, 1.6), (SX - 440, GY - 110, 1.75), 1.66)
def s24b_ui(c, lt, t):
    stamp(c, 540, 470, "≈ 2,000 YEARS OLD", cl(lt / .3), 72, (.85, .15, .12))
    if lt > .45: tag(c, 540, 700, "CARBON-DATED", cl((lt - .5) / .2), 52, "#9fd8ff")

# ------------------------------------------------ S25: night, too cold (aurora, frost, −60°C)
def s25_body(c, lt, t, v):
    valley(c, v, t)
    seal(c, SX, GY + 70, .9, t, frost=1.0)
    glow(c, SX - 200, GY - 150, 600, "#bfe6ff", .35)
    c.save(); c.identity_matrix()
    c.set_source_rgba(.02, .05, .16, .32); c.paint()
    yh = 960 + (GY - v.y) * v.z
    for i in range(90):
        x, y = (i * 211) % 1080, (i * 137) % max(200, int(yh - 300)); tw = .5 + .5 * math.sin(lt * 4 + i)
        c.set_source_rgba(1, 1, 1, .6 * tw); c.arc(x, y, 1.5 + i % 3, 0, 6.3); c.fill()
    for k in range(3):                                                                             # aurora australis
        c.set_line_cap(1); c.set_line_width(90 - 20 * k); c.set_source_rgba(.3, 1, .6, .16)
        c.move_to(-100, 300 + k * 60)
        for x in range(-100, 1200, 60): c.line_to(x, 300 + k * 60 + 80 * math.sin(x / 200 + lt * 1.2 + k) + 40 * math.sin(x / 90 - lt))
        c.stroke()
    for i in range(40):
        tw = max(0, math.sin(lt * 6 + i * 1.7)); c.set_source_rgba(.85, .95, 1, .9 * tw); star_icon(c, (i * 173) % 1080, yh + 40 + (i * 89) % 700, 6 + i % 3 * 3, .9)
    c.restore()
s25_cam = mv((SX - 260, GY - 380, .85), (SX + 60, GY - 360, .92), 1.44)
def s25_ui(c, lt, t):
    tag(c, 540, 300, "WINTERS DOWN TO −60°C", cl(lt / .2), 58, "#9fd8ff")
    k = 1 - ease(cl(lt / .8))                                                                       # thermometer dropping
    rr(c, 900, 420, 980, 820, 40); c.set_source_rgba(1, 1, 1, .9); c.fill(); c.set_source_rgb(.3, .6, .95); c.arc(940, 780, 48, 0, 6.3); c.fill(); rr(c, 925, 780 - 320 * (.15 + .7 * k), 955, 790, 15); c.fill()

# ------------------------------------------------ S26: too dry to rot (microbes frozen still)
def s26(c, lt, t):
    c.set_source_rgb(*H_("#3a3028")); c.paint()
    for x, y, r, s in _P[:220]: c.set_source_rgba(*mix("#2a2018", "#6a5848", s), .8); c.arc(x, y * .9, r * 3, 0, 6.3); c.fill()
    c.save(); c.arc(540, 980, 430, 0, 6.3); c.clip()
    c.set_source_rgb(*H_("#d9cbb4")); c.paint()
    c.set_source_rgba(.45, .35, .25, .5); c.set_line_width(6)
    for i in range(18): x, y = 160 + (i * 97) % 760, 600 + (i * 173) % 760; c.move_to(x, y); c.line_to(x + 80 * math.sin(i), y + 60); c.line_to(x + 140, y + 30 * math.cos(i)); c.stroke()   # dry cracked skin
    for i, (mx, my) in enumerate(((380, 860), (650, 820), (520, 1080), (720, 1150), (350, 1180))):
        c.save(); c.translate(mx, my); c.rotate(i * .8)
        c.set_source_rgba(.7, .88, 1, .55); rr(c, -80, -60, 80, 60, 16); c.fill_preserve(); c.set_source_rgba(.4, .6, .85, .9); c.set_line_width(4); c.stroke()   # an ice cube...
        c.set_source_rgb(*H_("#6fbf5a")); rr(c, -45, -20, 45, 20, 20); c.fill_preserve(); c.set_source_rgb(.15, .3, .12); c.set_line_width(4); c.stroke()      # ...with a frozen microbe inside
        c.set_source_rgb(.1, .1, .1); c.arc(-15, -4, 5, 0, 6.3); c.fill(); c.arc(12, -4, 5, 0, 6.3); c.fill()
        c.set_line_width(3); c.move_to(-10, 9); c.line_to(10, 9); c.stroke(); c.restore()
    c.restore()
    c.set_source_rgb(.15, .15, .2); c.set_line_width(40); c.arc(540, 980, 450, 0, 6.3); c.stroke()
    c.set_source_rgb(.55, .58, .62); c.set_line_width(14); c.arc(540, 980, 430, 0, 6.3); c.stroke()
def s26_ui(c, lt, t):
    stamp(c, 540, 1000, "NO ROT", cl((lt - .62) / .3), 130, (.92, .2, .15))
    tag(c, 540, 330, "TOO COLD + DRY FOR GERMS", cl(lt / .2), 50, "#9fd8ff")
s26_cam = mv((540, 980, 1.0), (540, 980, 1.12), 1.21)

# ------------------------------------------------ S28: they crawl this far inland (a young seal heading away from the sea)
def s28(c, lt, t):
    g = cairo.LinearGradient(0, 0, 0, 1000); g.add_color_stop_rgb(0, *H_("#5d93cf")); g.add_color_stop_rgb(1, *H_("#d6e6f4")); c.set_source(g); c.rectangle(-300, -300, 4200, 1400); c.fill()
    for ox in (-500, 500, 1500, 2500): c.save(); c.translate(ox, 0); silhouette(c, 1000, "#7a6252"); c.restore()
    c.set_source_rgb(*H_("#2d6fae")); c.rectangle(3000, 990, 1400, 1900); c.fill()
    for i in range(9): c.set_source_rgb(.95, .97, 1); c.save(); c.translate(3100 + (i * 170) % 900, 1060 + (i * 97) % 700); c.scale(1, .3); c.arc(0, 0, 60 + (i % 3) * 30, 0, 6.3); c.restore(); c.fill()
    g = cairo.LinearGradient(0, 990, 0, 1950); g.add_color_stop_rgb(0, *H_("#a5815f")); g.add_color_stop_rgb(1, *H_("#6e523e")); c.set_source(g)
    c.move_to(-300, 990); c.line_to(2950, 990); c.curve_to(3050, 1300, 2920, 1600, 3060, 1990); c.line_to(3100, 2800); c.line_to(-300, 2800); c.close_path(); c.fill()
    for x, y, r, s_ in _P:
        for ox in (0, 1500):
            if x + ox < 2850: c.set_source_rgb(*mix("#4e3e34", "#a88a6e", s_)); c.save(); c.translate(x + ox, 1010 + (y % 940)); c.scale(1, .5); c.arc(0, 0, r * .8, 0, 6.3); c.restore(); c.fill()
    sx = 760 - 120 * ez(lt / 1.35)
    c.set_source_rgba(.25, .17, .12, .85); c.set_line_width(36); c.set_dash([70, 44]); c.move_to(sx + 450, 1250)
    for xx in range(int(sx) + 450, 3000, 80): c.line_to(xx, 1250 + 40 * math.sin(xx / 300))
    c.stroke(); c.set_dash([])
    seal(c, sx, 1250, .72, t, alive=True, hump=abs(math.sin(lt * 7)))
def s28_ui(c, lt, t):
    tag(c, 540, 290, "MOST ARE YOUNG SEALS,", cl(lt / .2), 56, "#ffcf6a"); tag(c, 540, 372, "UNDER A YEAR OLD", cl((lt - .08) / .2), 56, "#ffcf6a")
s28_cam = keys([(0, 2650, 1100, .95), (.75, 900, 1120, 1.0), (1.35, 470, 1130, 1.05)])

# ------------------------------------------------ S29: so much like Mars (split screen)
def s29(c, lt, t):
    c.save(); c.rectangle(-500, -500, 1040 + 500 - 40, 3000); c.clip()
    c.translate(-140 + 20 * lt, 0); mars(c, lt, morph=0.0, rover=False, earth=True)
    you(c, t, 400, 1780, .82, "idle", POSE["HIPS"]); c.restore()
    c.save(); c.move_to(540 + 60, -500); c.line_to(2000, -500); c.line_to(2000, 3000); c.line_to(540 - 60, 3000); c.close_path(); c.clip()
    c.translate(300 - 40 * lt, 0); mars(c, lt, morph=1.0, rover=True); c.restore()
    c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.move_to(600, -500); c.line_to(480, 3000); c.stroke()
def s29_ui(c, lt, t):
    tag(c, 280, 300, "ANTARCTICA", cl(lt / .2), 52, "#ffffff"); tag(c, 820, 300, "MARS", cl((lt - .25) / .2), 52, "#ff9a6a")
s29_cam = mv((540, 960, 1.0), (540, 960, 1.04), 1.5)

# ------------------------------------------------ S30 / S31: the scientists, the rover scooping soil
def s30_body(c, lt, t, v):
    valley(c, v, t)
    D.rover(c, SCX + 420, GY + 20, t)
    acting.LIGHT = dict(x=SCX - 1500, shade=.26, rim=(1, .96, .9), rim_a=.5, rim_w=5)
    x1, f1 = SCX - 330, GY + 200
    DP = dict(L=(22, 40, True), R=(22, 40, True)); act(c, "man", D.SCI1, x1, f1, 1.0, t, "happy", DP, 3, look_at=(x1 + 100, f1))
    Hh = D.hands2.hw("man", D.SCI1, x1, f1, 1.0, DP)
    if Hh:                                                                                          # a hand drill going into the ground
        dx = (Hh["L"][0] + Hh["R"][0]) / 2; dy = (Hh["L"][1] + Hh["R"][1]) / 2; jit = 4 * math.sin(lt * 60)
        c.set_source_rgb(*H_("#f2b630")); rr(c, dx - 60 + jit, dy - 40, dx + 60 + jit, dy + 70, 14); c.fill()
        c.set_source_rgb(.55, .56, .6); c.rectangle(dx - 10 + jit, dy + 70, 20, f1 - dy - 70); c.fill()
        for i in range(8): ph = (lt * 2 + i * .125) % 1; c.set_source_rgba(.6, .48, .36, .8 * (1 - ph)); c.arc(dx + (i - 4) * 30 * ph * 2, f1 - 10 - 120 * ph, 14 + 20 * ph, 0, 6.3); c.fill()
    x2, f2 = SCX + 180, GY + 140
    act(c, "man", D.SCI2, x2, f2, .95, t, "happy", POSE["ONE_UP"], 4, look_at=(x2 + 200, f2 - 900))
    Hh = D.hands2.hw("man", D.SCI2, x2, f2, .95, POSE["ONE_UP"])
    if Hh:                                                                                          # holding up a sample bag
        hx, hy = Hh["R"]; c.set_source_rgba(.85, .92, 1, .75); rr(c, hx - 60, hy - 10, hx + 60, hy + 150, 14); c.fill_preserve(); c.set_source_rgb(.3, .4, .5); c.set_line_width(4); c.stroke()
        c.set_source_rgb(.55, .4, .28); rr(c, hx - 50, hy + 80, hx + 50, hy + 140, 10); c.fill()
    acting.LIGHT = None
s30_cam = mv((SCX - 80, GY - 470, .9), (SCX + 20, GY - 490, 1.0), .96)
def s31(c, lt, t):
    closeground(c, 700)
    for x, y, r, s_ in _P[:200]: c.set_source_rgb(*mix("#4e3e34", "#a88a6e", s_)); c.save(); c.translate(x, 720 + (y % 1200)); c.scale(1, .5); c.arc(0, 0, r * 1.2, 0, 6.3); c.restore(); c.fill()
    c.save(); c.translate(-80, 1120); c.scale(1.4, 1.4)                                            # the rover's wheel and arm, from the left
    c.set_source_rgb(.18, .18, .22); c.arc(0, 0, 150, 0, 6.3); c.fill(); c.set_source_rgb(.55, .56, .6); c.arc(0, 0, 60, 0, 6.3); c.fill()
    c.set_source_rgb(*H_("#eef0f2")); rr(c, -200, -420, 160, -220, 20); c.fill()
    sw = .5 + .5 * math.sin(lt * 4.2); ax, ay = 140, -320; ex_, ey_ = 330, -90 + 70 * sw
    c.set_source_rgb(.4, .4, .45); c.set_line_width(22); c.set_line_cap(1); c.move_to(ax, ay); c.line_to(250, -300 + 40 * sw); c.line_to(ex_, ey_); c.stroke()
    c.set_source_rgb(.55, .56, .6); c.move_to(ex_ - 50, ey_); c.line_to(ex_ + 40, ey_); c.line_to(ex_ + 20, ey_ + 60); c.line_to(ex_ - 60, ey_ + 50); c.close_path(); c.fill()
    c.set_source_rgb(.45, .32, .24); c.save(); c.translate(ex_ - 10, ey_ + 30); c.scale(1, .5); c.arc(0, 0, 40, 0, 6.3); c.restore(); c.fill()
    c.restore()
    c.set_source_rgb(*H_("#cfd4da")); rr(c, 420, 1240, 760, 1330, 14); c.fill()                     # sample tray
    c.set_source_rgb(.45, .32, .24); c.save(); c.translate(590, 1250); c.scale(1, .3); c.arc(0, 0, 130, 0, 6.3); c.restore(); c.fill()
    mx, my = 620 + 40 * math.sin(lt * 2), 1120                                                      # a gloved hand holding a magnifier over the soil
    c.set_source_rgb(*D.SCI1["top"]); c.move_to(1200, 1500); c.line_to(1200, 1800); c.line_to(860, 1300); c.line_to(940, 1240); c.close_path(); c.fill()
    c.set_source_rgb(.2, .2, .25); c.set_line_width(36); c.set_line_cap(1); c.move_to(mx + 110, my + 110); c.line_to(900, 1270); c.stroke()
    c.set_source_rgb(*H_("#3a3a3a")); c.save(); c.translate(910, 1270); c.scale(1.1, 1); c.arc(0, 0, 70, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(.8, .95, 1, .35); c.arc(mx, my, 150, 0, 6.3); c.fill(); c.set_source_rgb(.15, .15, .2); c.set_line_width(20); c.arc(mx, my, 150, 0, 6.3); c.stroke()
    qmark(c, mx, my + 30, 120, cl((lt - .5) / .3), "#ff9a6a")
s31_cam = mv((540, 1080, 1.0), (560, 1100, 1.1), 1.67)
def s31_ui(c, lt, t):
    tag(c, 540, 300, "TRAINING FOR MARS", cl(lt / .2), 64, "#ff9a6a")

# ------------------------------------------------ S32: the last time it might have rained (old film)
def s32_body(c, lt, t, v):
    valley(c, v, t)
    c.save(); c.identity_matrix()
    for dx, dy, r in ((-200, 120, 420), (260, 60, 480), (700, 150, 420), (1100, 80, 380), (480, 200, 360)):
        c.set_source_rgb(.36, .38, .44); c.save(); c.translate(dx, dy); c.scale(1, .5); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
    c.set_line_cap(1)
    for i in range(110):
        ph = (lt * 2.6 + i * .0731) % 1; x = (i * 97) % 1200 - 60 - 120 * ph; y = 260 + ph * 1700
        c.set_source_rgba(.75, .82, .95, .7); c.set_line_width(5); c.move_to(x, y); c.line_to(x - 26, y + 90); c.stroke()
    yh = 960 + (GY - v.y) * v.z
    for i in range(22):
        ph = (lt * 3 + i * .13) % 1; c.set_source_rgba(.85, .9, 1, .7 * (1 - ph)); c.save(); c.translate((i * 151) % 1080, yh + 80 + (i * 67) % 700); c.scale(1, .3); c.arc(0, 0, 10 + 50 * ph, 0, 6.3); c.restore(); c.set_line_width(4); c.stroke()
    c.set_source_rgba(.45, .32, .15, .32); c.paint()                                                 # old film tint
    c.restore()
s32_cam = mv((HX + 400, GY - 900, .52), (HX + 450, GY - 720, .56), 1.65)
def s32_ui(c, lt, t):
    tag(c, 540, 300, "≈ 2 MILLION YEARS AGO", cl(lt / .2), 58, "#ffcf6a")
    for i in range(6): c.set_source_rgba(0, 0, 0, .25); c.rectangle((i * 389 + int(lt * 30) * 97) % 1080, 0, 3, 1920); c.fill()   # film scratches
    vignette(c, .6)

# ------------------------------------------------ S33: our species didn't even exist (timeline)
TLX = 300; TL_Y0, TL_Y1 = 430, 1290
def s33(c, lt, t):
    g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgb(0, *H_("#16213d")); g.add_color_stop_rgb(1, *H_("#2c3e66")); c.set_source(g); c.rectangle(-300, -300, 1700, 2600); c.fill()
    for i in range(80): c.set_source_rgba(1, 1, 1, .5 + .4 * math.sin(lt * 3 + i)); c.arc((i * 211) % 1200 - 60, (i * 137) % 1500, 1.5 + i % 3, 0, 6.3); c.fill()
    c.save(); c.translate(0, 300); silhouette(c, 1500, "#1e2a48"); c.restore()
    c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.set_line_cap(1); c.move_to(TLX, TL_Y0); c.line_to(TLX, TL_Y1); c.stroke()
    for k in range(11): y = TL_Y0 + (TL_Y1 - TL_Y0) * k / 10; c.set_line_width(6); c.move_to(TLX - 24, y); c.line_to(TLX + 24, y); c.stroke()
    for dx, dy, r in ((-60, 0, 62), (10, -28, 80), (80, 0, 58)): c.set_source_rgb(.6, .65, .75); c.arc(TLX + dx, TL_Y0 - 120 + dy, r, 0, 6.3); c.fill()
    c.set_source_rgba(.6, .8, 1, .9); c.set_line_width(6)
    for k in range(6): ph = (lt * 2 + k * .17) % 1; c.move_to(TLX - 80 + k * 32, TL_Y0 - 60 + 40 * ph); c.line_to(TLX - 92 + k * 32, TL_Y0 - 20 + 40 * ph); c.stroke()
    outline_text(c, "LAST RAIN HERE?", TLX + 400, TL_Y0 - 120, 54, "#9fd8ff", 7); outline_text(c, "≈ 2,000,000 YEARS AGO", TLX + 400, TL_Y0 - 55, 44, "#ffffff", 6)
    hy = TL_Y1 - (TL_Y1 - TL_Y0) * .15
    ky = TL_Y0 + (TL_Y1 - TL_Y0) * ez(lt / 1.0)                                                  # a marker racing down the years
    c.set_source_rgb(1, .82, .25); c.arc(TLX, min(ky, TL_Y1), 26, 0, 6.3); c.fill()
    c.set_source_rgba(1, .82, .25, .5); c.set_line_width(14); c.move_to(TLX, TL_Y0); c.line_to(TLX, min(ky, TL_Y1)); c.stroke()
    outline_text(c, "NO HUMANS", TLX + 300, (TL_Y0 + hy) / 2, 60, "#ff7a6a", 8) if lt > .35 else None
    k = cl((lt - .75) / .3)
    if k > 0:
        act(c, "man", dict(HERO, top=H_("#c8a070"), pants=H_("#6a4a30")), TLX + 110, hy + 90, .2 * back(k), t, "happy", POSE["WAVE"], 2)
        outline_text(c, "FIRST HUMANS LIKE US", TLX + 420, hy - 60, 46, "#ffcf6a", 7); outline_text(c, "≈ 300,000 YEARS AGO", TLX + 420, hy, 42, "#ffffff", 6)
    outline_text(c, "TODAY", TLX + 170, TL_Y1 + 20, 46, "#ffffff", 6)
s33_cam = mv((540, 880, .95), (560, 900, 1.04), 1.77)

# ------------------------------------------------ S34: so don't bother waiting (days flying past, cobwebs)
def s34_body(c, lt, t, v):
    valley(c, v, t)
    you(c, t, HX, GY, 1.0, "tired", POSE["UMB"], look=(HX + 200, GY - 1500), umb=True)
    k = ez(lt / 1.4)
    if k > 0:                                                                                     # a cobweb growing on the umbrella
        Hh = D.hands2.hw("man", YOU, HX, GY, 1.0, POSE["UMB"])
        if Hh:
            hx, hy = Hh["R"]; cx, cy = hx + 200, hy - 640
            c.set_source_rgba(1, 1, 1, .75 * k); c.set_line_width(2.5)
            for a in range(7): an = 1.2 + a * .25; c.move_to(cx, cy); c.line_to(cx + 220 * k * math.cos(an), cy + 220 * k * math.sin(an)); c.stroke()
            for r in (60, 120, 180):
                if r < 220 * k: c.arc(cx, cy, r, 1.2, 2.7); c.stroke()
    c.save(); c.identity_matrix(); p = (lt * 2.4) % 1; c.set_source_rgba(.02, .05, .16, .3 * max(0, math.sin(math.pi * p * 2)) ** 2); c.paint(); c.restore()
s34_cam = mv((HX + 100, GY - 760, .9), (HX + 100, GY - 780, 1.02), 1.46)
def s34_ui(c, lt, t):
    n = int(ease(cl(lt / 1.4)) * 9999); tag(c, 540, 300, f"DAY {n:,} OF WAITING", 1.0, 54, "#ffffff")


# ------------------------------------------------ NEW HOOK v3 (27 Dec): low and wide. Storm and snow on the ice on both sides, sun and dry ground in the valley.
B0, B1 = 300, 780                                                                                   # the sharp edges of the clear air over the valley
def aerial(c, lt, t):
    tt = t % END
    g = cairo.LinearGradient(0, 0, 0, 1000); g.add_color_stop_rgb(0, *H_("#080c18")); g.add_color_stop_rgb(1, *H_("#26304a")); c.set_source(g); c.rectangle(-400, -600, 1900, 1700); c.fill()   # black storm everywhere...
    g = cairo.LinearGradient(0, 0, 0, 1000); g.add_color_stop_rgb(0, *H_("#4f8fd6")); g.add_color_stop_rgb(1, *H_("#cfe5f7")); c.set_source(g); c.rectangle(B0, -600, B1 - B0, 1700); c.fill()   # ...except a clear column over the valley
    glow(c, 540, 380, 300, "#fff2c0", .9); c.set_source_rgb(1, .97, .82); c.arc(540, 380, 66, 0, 6.3); c.fill()
    for k in range(5):
        a0 = math.pi / 2 + (k - 2) * .07; c.set_source_rgba(1, .93, .6, .1)
        c.move_to(540, 380); c.line_to(540 + 2000 * math.cos(a0 - .02), 380 + 2000 * math.sin(a0 - .02)); c.line_to(540 + 2000 * math.cos(a0 + .02), 380 + 2000 * math.sin(a0 + .02)); c.close_path(); c.fill()
    for sd in (-1, 1):
        c.save(); c.rectangle(540 + sd * 245 if sd > 0 else -400, -600, 1000 if sd > 0 else 1000 - 245 + 140, 1500) if False else None
        for i in range(16):                                                                         # billowing storm clouds, boiling right up to the edge
            cx_ = 540 + sd * (280 + (i * 61) % 420) + 25 * math.sin(tt * 2.2 + i); cy_ = -60 + (i * 53) % 640; r = 110 + (i * 41) % 110
            k = .14 + .05 * ((i * 7) % 4) / 3
            c.set_source_rgb(k, k + .02, k + .08); c.arc(cx_, cy_, r, 0, 6.3); c.fill()
            c.set_source_rgba(1, 1, 1, .06); c.arc(cx_ - r * .25, cy_ - r * .3, r * .6, 0, 6.3); c.fill()
        c.restore()
    HZ_ = 1010
    c.set_source_rgb(*H_("#8d6c53")); c.move_to(B0, HZ_)                                             # far end of the valley
    for x, y in ((380, 950), (450, 980), (520, 930), (600, 975), (680, 940), (B1, HZ_)): c.line_to(x, y)
    c.close_path(); c.fill()
    g = cairo.LinearGradient(0, HZ_, 0, 1920); g.add_color_stop_rgb(0, *H_("#c8925e")); g.add_color_stop_rgb(1, *H_("#e8b27a")); c.set_source(g); c.rectangle(-400, HZ_, 1900, 1200); c.fill()   # sunlit, bone-dry floor
    c.set_source_rgba(.45, .28, .15, .5)
    for k in range(18):                                                                             # cracked ground, in perspective
        y = HZ_ + 30 + 900 * (k / 18) ** 1.5; u = (y - HZ_) / 900; c.set_line_width(1.5 + 4 * u)
        for j in range(int(4 + 8 * u)):
            x = -100 + 1300 * ((j * .618 + k * .37) % 1); c.move_to(x, y); c.line_to(x + 60 * u * math.sin(j + k), y + 40 * u); c.line_to(x + 120 * u * math.cos(j * 2), y + 14 * u); c.stroke()
    for i, (x, y, r, s_) in enumerate(_P[:260]):
        yy = HZ_ + 20 + (y % 900); u = (yy - HZ_) / 900
        c.set_source_rgb(*mix("#6a4a32", "#f0c890", s_)); c.save(); c.translate(x, yy); c.scale(1, .5); c.arc(0, 0, r * (.2 + u) * .7, 0, 6.3); c.restore(); c.fill()
    for sd in (-1, 1):                                                                              # the canyon walls, receding to the far end, topped with bright ice
        nt, ft, fb, nb = (540 + sd * 560, 590), (540 + sd * 150, 935), (540 + sd * 150, HZ_), (540 + sd * 560, 1780)
        c.move_to(*nt); c.line_to(*ft); c.line_to(*fb); c.line_to(*nb); c.line_to(540 + sd * 700, 1780); c.line_to(540 + sd * 700, 590); c.close_path()
        g = cairo.LinearGradient(540 + sd * 150, 0, 540 + sd * 560, 0); g.add_color_stop_rgb(0, *H_("#b08460")); g.add_color_stop_rgb(1, *H_("#5a4030")); c.set_source(g); c.fill()
        c.set_source_rgba(0, 0, 0, .2); c.set_line_width(5)
        for k in range(1, 6):                                                                       # rock ledges, converging on the far end
            f = k / 6; c.move_to(nt[0], nt[1] + (nb[1] - nt[1]) * f); c.line_to(ft[0], ft[1] + (fb[1] - ft[1]) * f); c.stroke()
        c.set_source_rgba(1, .9, .7, .15); c.set_line_width(3)
        for k in range(1, 6): f = k / 6 + .04; c.move_to(nt[0], nt[1] + (nb[1] - nt[1]) * f); c.line_to(ft[0], ft[1] + (fb[1] - ft[1]) * f); c.stroke()
        c.set_source_rgb(1, 1, 1); c.move_to(540 + sd * 700, 400); c.line_to(540 + sd * 560, 430); c.line_to(540 + sd * 150, 880); c.line_to(540 + sd * 150, 935); c.line_to(540 + sd * 560, 590); c.line_to(540 + sd * 700, 590); c.close_path(); c.fill()   # thick ice cap
        for k in range(6):                                                                          # ice spilling over the rim in tongues
            f = (k + .5) / 6; x0 = 540 + sd * (560 - 410 * f); y0 = 590 + (935 - 590) * f; L = 90 * (1 - f) + 20
            c.move_to(x0 - 26 * (1 - f) - 6, y0 - 4); c.curve_to(x0 - 20 * (1 - f), y0 + L * .6, x0 + 10 * sd, y0 + L, x0 + 4 * sd, y0 + L); c.curve_to(x0 + 22 * (1 - f), y0 + L * .5, x0 + 26 * (1 - f) + 6, y0, x0 + 26 * (1 - f) + 6, y0 - 4); c.close_path(); c.fill()
        c.set_source_rgb(*H_("#9cc6ee")); c.move_to(540 + sd * 560, 560); c.line_to(540 + sd * 150, 925); c.line_to(540 + sd * 150, 935); c.line_to(540 + sd * 560, 590); c.close_path(); c.fill()   # its blue ice face
        c.set_source_rgba(.45, .65, .92, .8); c.set_line_width(4)
        for k in range(4): x0 = 540 + sd * (520 - 90 * k); c.move_to(x0, 520 + 40 * k); c.line_to(x0 - sd * 30, 560 + 40 * k); c.stroke()
    c.set_line_cap(1)
    for sd in (-1, 1):                                                                              # big snowflakes driving down on both sides... stopping dead at the edge
        edge = B0 if sd < 0 else B1
        for i in range(110):
            ph = (tt * 1.1 + i * .0091) % 1; x0 = edge + sd * (30 + (i * 53) % 520); y = -60 + 1000 * ph; x = x0 - sd * 260 * ph
            if (x - edge) * sd < 0:
                c.set_source_rgba(1, 1, 1, .5); c.arc(edge, y, 10, 0, 6.3); c.fill(); continue
            r = 4 + (i % 4) * 2.5; c.set_source_rgba(1, 1, 1, .9); c.set_line_width(r); c.move_to(x + sd * 70, y - 85); c.line_to(x, y); c.stroke()
        c.set_source_rgba(1, 1, 1, .25); c.set_line_width(6); c.move_to(edge, -100); c.line_to(edge, 620); c.stroke()          # the edge of the storm
    for i in range(24):                                                                             # dust blowing across the floor
        ph = (tt * 1.2 + i * .042) % 1; x = -100 + 1300 * ph; y = 1300 + (i * 71) % 600
        c.set_source_rgba(.85, .62, .4, .45 * math.sin(math.pi * ph)); c.save(); c.translate(x, y); c.scale(2.2, .6); c.arc(0, 0, 14 + i % 3 * 6, 0, 6.3); c.restore(); c.fill()
    acting.LIGHT = dict(x=300, shade=.22, rim=(1, .95, .8), rim_a=.6, rim_w=5)
    you(c, t, 540, 1720, .78, "shocked", POSE["UMB_FEEL"], look=(540, 100))
    acting.LIGHT = None
    D.umbrella(c, 540, 1720, .78, POSE["UMB_FEEL"])
AER0 = (540, 960, 1.0); AER1 = (540, 1080, 1.28)
aerial_cam = mv(AER0, AER1, 1.93)

# ------------------------------------------------ the shot list
def S(t0, draw, cam, ui=None, name="", shake=None): return Shot(t0, draw, cam, ui, name, shake=shake)
SHOTS = [
    S(0.00, aerial, aerial_cam, name="hook"),
    S(1.93, s2, mv((540, 960, 1.0), (540, 930, 1.07), 2.14), s2_ui, "years"),
    S(4.07, s3, mv((470, 960, 1.04), (620, 960, 1.08), 1.34), s3_ui, "sahara"),
    S(5.41, s4, s4_cam, None, "antarctica"),
    S(6.48, W_(s5_cam, s5_body), s5_cam, None, "standing", shake=lambda lt: 14 * max(0, 1 - abs(lt - .25) / .15)),
    S(7.74, s6, s6_cam, s6_ui, "nosnow"),
    S(9.23, W_(s7_cam, s7_body), s7_cam, None, "rock"),
    S(10.86, s8, s8_cam, None, "mars"),
    S(12.28, W_(s9_cam, s9_body), s9_cam, None, "ahead"),
    S(14.65, s10, s10_cam, None, "hand"),
    S(16.51, s11, s11_cam, None, "flake"),
    S(18.47, s12, s12_cam, s12_ui, "vapour"),
    S(20.27, s13, s13_cam, None, "xsec", shake=lambda lt: 10 * max(0, 1 - abs(lt - .9) / .12)),
    S(22.22, s14, s14_cam, s14_ui, "pours"),
    S(24.45, W_(s15_cam, s15_body), s15_cam, s15_ui, "gale", shake=7),
    S(26.92, s16, s16_cam, lambda c, lt, t: D.thermo(c, max(t, 27.0)), "warms"),
    S(28.65, s17a, s17a_cam, None, "water_ice"),
    S(30.56, s17b, s17b_cam, None, "snow"),
    S(31.77, W_(s18_cam, cu_body("sad", POSE["IDLE"])), s18_cam, None, "lips"),
    S(33.46, W_(s19_cam, cu_body(lambda lt: "unsure" if lt < .25 else "shocked", POSE["CHEEKS"], look=lambda lt: None if lt < .15 else (HX + 3000, GY - 300))), s19_cam, s19_ui, "see"),
    S(34.33, W_(s20_cam, s20_body), s20_cam, s20_ui, "seal"),
    S(35.60, lambda c, lt, t: s21(c, lt, t), mv((820, 960, 1.0), (560, 960, 1.0), 1.17), lambda c, lt, t: s21_ui(c, lt, t), "map"),
    S(36.77, W_(s22_cam, seal_body()), s22_cam, s22_ui, "lastweek"),
    S(38.33, W_(s23_cam, s23_body), s23_cam, lambda c, lt, t: D.tags(c, t), "guess"),
    S(39.37, s24a, mv((540, 1100, 1.25), (540, 900, .98), 1.6), None, "seals"),
    S(40.97, W_(s24b_cam, seal_body()), s24b_cam, s24b_ui, "2000"),
    S(42.63, W_(s25_cam, s25_body), s25_cam, s25_ui, "cold"),
    S(44.07, s26, s26_cam, s26_ui, "norot"),
    S(45.28, W_(s27_cam, cu_body("unsure", POSE["SHRUG"])), s27_cam, s27_ui, "nobody"),
    S(46.80, s28, s28_cam, s28_ui, "inland"),
    S(48.15, s29, s29_cam, s29_ui, "likemars"),
    S(49.65, W_(s30_cam, s30_body), s30_cam, None, "scientists"),
    S(50.61, s31, s31_cam, s31_ui, "searching"),
    S(52.28, W_(s32_cam, s32_body), s32_cam, s32_ui, "lastrain"),
    S(53.93, s33, s33_cam, None, "species"),
    S(55.70, W_(s34_cam, s34_body), s34_cam, s34_ui, "waiting"),
]

# ------------------------------------------------ S21: dozens of km from the sea (map from above)
def s21(c, lt, t):
    topdown_ground(c, "#a58262", "#8f6d50")
    c.set_source_rgb(*H_("#2d6fae")); c.move_to(980, -400)
    for y in range(-400, 2400, 80): c.line_to(980 - 60 * math.sin(y / 230), y)
    c.line_to(1700, 2400); c.line_to(1700, -400); c.close_path(); c.fill()
    for i in range(18): c.set_source_rgb(.95, .97, 1); c.save(); c.translate(1080 + (i * 97) % 560, (i * 211) % 1900); c.rotate(i); c.scale(1, .6); c.arc(0, 0, 30 + (i % 3) * 18, 0, 6.3); c.restore(); c.fill()
    k = ez(lt / .9); x1 = 1100 - (1100 - 330) * k
    c.set_source_rgba(.95, .82, .3, 1); c.set_line_width(12); c.set_dash([36, 24]); c.move_to(1100, 980)
    for i in range(1, 21):
        u = i / 20
        if u > k: break
        c.line_to(1100 - 770 * u, 980 + 60 * math.sin(u * 7))
    c.stroke(); c.set_dash([])
    c.save(); c.translate(300, 1040); c.scale(.3, .3); seal(c, 0, 0, 1.0, t); c.restore()
    c.set_source_rgb(.92, .2, .15); c.move_to(300, 920); c.curve_to(270, 880, 266, 860, 266, 846); c.arc(300, 846, 34, math.pi, 0); c.curve_to(334, 860, 330, 880, 300, 920); c.fill(); c.set_source_rgb(1, 1, 1); c.arc(300, 846, 13, 0, 6.3); c.fill()
def s21_ui(c, lt, t):
    km = int(66 * ez(lt / .9)); tag(c, 540, 300, (f"UP TO {km} KM FROM THE SEA" if km >= 66 else f"{km} KM"), 1.0, 56, "#ffcf6a")
    outline_text(c, "SEA", 820 - 0 * lt, 760, 72, "#9fd8ff", 9)

_bc = mv((540, 920, .9), AER0, .44)
SHOTS.append(S(57.16, aerial, _bc, name="because"))
PUNCH = (4.62, 6.7, 21.15, 34.4, 41.0, 44.75)
frame = sl.make(SHOTS, END, title, D.caption, 1.93, PUNCH, cap_hide=((57.16, END),))

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet":
        ts = [float(x) for x in a[2:]] or [round(s.t0 + .55, 2) for s in SHOTS]
        sl.sheet(frame, ts, os.environ.get("OUT", "/tmp/dv2.png"))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        Q.CC.render(frame, END, "dv2", "/home/claude/dv2_v.mp4", only)
