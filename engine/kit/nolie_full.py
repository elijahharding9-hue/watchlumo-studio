"""Full episode: "In this world, nobody can lie" (71 s), round-head style on lit Blender sets.
0-20.4 s = the approved v2 tester (nolie15b); 20.4 s onward = the rest of the story."""
import sys, os, math, subprocess
import numpy as np, cv2
import cairocffi as cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nolie15b as N
from rhstyle import *

FPS = 30
END = 71.7
TITLE = N.TITLE
HERO = N.HERO
MOM = N.MOM
LITTLE = dict(HERO, bph=1.4)
TEACH = dict(top="#b07ad1", outfit="sweater", hair="bun")
KID = dict(top="#8fc8f0", pants="#8fc8f0", outfit="pjs", hair="tuft", bph=1.3)
FF = dict(top="#cfa95f", pants="#cfa95f", outfit="coat", hair="ffhelmet")


# ---------------------------------------------------------------- plates
class NPlate(N.Plate):
    def place(s, x, y, h=1.45, hip=None, z0=0.0):
        px, py, d = s.proj(x, y, z0); _, ty, _ = s.proj(x, y, z0 + h); sc = (py - ty) / 392.0
        if hip is not None:
            hx, hy, _ = s.proj(x, y, z0 + hip); return hx, hy + 118 * sc, sc, d
        return px, py, sc, d


CFG = {"classroom2": dict(tint=(.96, .99, 1.0), light=-1.0), "classroom3": dict(tint=(.96, .99, 1.0), light=-1.0),
       "classteach": dict(tint=(.96, .99, 1.0), light=.8), "hallway": dict(tint=(.94, .98, 1.02), light=1.0),
       "street": dict(tint=(1.0, 1.0, 1.0), light=-.8),
       "night_bldg": dict(tint=(.62, .7, .92), light=.3), "night_net": dict(tint=(.66, .76, 1.0), light=.2),
       "night_ledge": dict(tint=(.76, .86, 1.05), light=.9), "night_down": dict(tint=(.6, .7, .95), light=.2),
       "night_crowd": dict(tint=(.7, .8, 1.02), light=.35)}
PL = {}
def plate(name):
    if name not in PL:
        PL[name] = NPlate(name, **CFG[name]); PL[name].base_tint = PL[name].tint.copy()
        if name == "night_crowd":                                                     # roll off the blown shop windows
            b = PL[name].bg.astype(np.float32); b = np.where(b > 170, 170 + (b - 170) * .35, b) * .9; PL[name].bg = b.clip(0, 255).astype(np.uint8)
    return PL[name]


def actor(pl, x, y, opts, h=1.45, hip=None, z0=0.0, blur=False):
    px, py, sc, d = pl.place(x, y, h, hip, z0)
    o = dict(opts); o.setdefault("light", pl.light)
    if hip is not None: o["seated"] = True
    return dict(d=d, blur=blur, draw=lambda c, tt: person(c, px, py, sc, tt, o))


def layer(d, fn, blur=False): return dict(d=d, blur=blur, draw=fn)
amt = N.amt
def tog(t, on=True): return (1.0 if (t * 7.5) % 2 < 1 else 0.0) if on else 0.0


def flicker(t): return 1 + .07 * math.sin(t * 13.1) + .05 * math.sin(t * 23.7 + 1) + .03 * math.sin(t * 41.3)


def comp(name, t, cam, acts, dof=0.0, ov=None, bg=None):
    pl = plate(name)
    pl.tint = pl.base_tint * (flicker(t) if name.startswith("night") else 1.0)
    return N.comp(pl, t, cam, acts, bg=bg, dof=dof, ov=ov)


# ---------------------------------------------------------------- fire, smoke, embers, net, truck glow
WINS = [(1.1, 10.03, 1.0), (3.3, 10.03, 1.0), (1.1, 13.03, .9), (3.3, 13.03, .9), (3.3, 16.03, .75)]
KX, KY, KZ = -0.15, 11.74, 9.9                       # the kid's spot on the 4th-floor ledge
NX, NY, NZ, NR = -0.15, 10.15, 1.0, .95              # the life net
FFS = [(-.75, 11.05, .25), (.45, 11.1, -.25), (-1.3, 9.85, .7), (1.0, 9.8, -.7)]           # (x, y, turn): everyone faces the net


def ppm(pl, x, y, z):
    _, y0, d = pl.proj(x, y, z); _, y1, _ = pl.proj(x, y, z + 1.0); return abs(y0 - y1), d


def flames(c, pl, t, k=1.0):
    """flame tongues over the burning windows, in plate coordinates. k = fire size 0..1.4"""
    if k <= 0: return
    for wi, (wx, wz, sz) in enumerate(WINS):
        bx, by, _ = pl.proj(wx, 11.85, wz + .05); m, _ = ppm(pl, wx, 11.85, wz)
        g = cairo.RadialGradient(bx, by - .7 * m, 0, bx, by - .7 * m, 2.6 * m * k * sz)
        g.add_color_stop_rgba(0, 1, .55, .15, .45 * min(1, k)); g.add_color_stop_rgba(1, 1, .3, .05, 0)
        c.set_source(g); c.arc(bx, by - .7 * m, 2.6 * m * k * sz, 0, 2 * math.pi); c.fill()
        for layer_i, (col, wk, hk) in enumerate((((.95, .25, .05), 1.0, 1.0), ((1, .55, .1), .72, .78), ((1, .9, .45), .42, .5))):
            for j in range(5):
                ph = wi * 1.7 + j * 2.3 + layer_i * .9
                cx = bx + (j - 2) * .26 * m * sz
                w = (.34 + .1 * math.sin(ph)) * m * wk * sz
                hgt = (1.6 + .5 * math.sin(t * 5.3 + ph) + .3 * math.sin(t * 9.1 + ph * 2)) * m * hk * k * sz
                sway = (.25 * math.sin(t * 4.1 + ph) + .12 * math.sin(t * 7.7 + ph)) * m
                c.new_path(); c.move_to(cx - w, by + .1 * m)
                c.curve_to(cx - w * 1.1, by - hgt * .45, cx + sway - w * .3, by - hgt * .75, cx + sway, by - hgt)
                c.curve_to(cx + sway + w * .3, by - hgt * .75, cx + w * 1.1, by - hgt * .45, cx + w, by + .1 * m); c.close_path()
                c.set_source_rgba(*col, .92); c.fill()


def smoke(c, pl, t, k=1.0):
    if k <= 0: return
    for wi, (wx, wz, sz) in enumerate(WINS[2:]):
        for j in range(7):
            age = (t * .16 + j / 7 + wi * .13) % 1.0
            x = wx + .6 * age + .3 * math.sin(t * .7 + j); z = wz + 1.8 + age * 7.5
            px, py, _ = pl.proj(x, 11.8, z); m, _ = ppm(pl, x, 11.8, z)
            r = (.7 + age * 2.2) * m * sz; a = .55 * (1 - age) * min(1, k)
            c.new_path(); c.arc(px, py, r, 0, 2 * math.pi); c.set_source_rgba(.16, .13, .2, a); c.fill()
            c.new_path(); c.arc(px - r * .25, py - r * .25, r * .55, 0, 2 * math.pi); c.set_source_rgba(.32, .26, .34, a * .55); c.fill()


def embers(c, pl, t, k=1.0):
    if k <= 0: return
    for j in range(26):
        age = (t * .45 + j * .137) % 1.0
        x = 2.2 + 2.8 * math.sin(j * 12.9) + .5 * math.sin(t * 2 + j); z = 10.2 + age * 8
        px, py, _ = pl.proj(x, 11.6, z); m, _ = ppm(pl, x, 11.6, z)
        c.new_path(); c.arc(px, py, max(1.5, .05 * m), 0, 2 * math.pi); c.set_source_rgba(1, .7, .25, (1 - age) * .9 * min(1, k)); c.fill()


def fire_layer(pl, t, k=1.0, sm=1.0):
    _, _, d = pl.proj(2.2, 11.9, 11.0)
    def fn(c, tt): smoke(c, pl, tt, sm); flames(c, pl, tt, k); embers(c, pl, tt, k)
    return layer(d - .6, fn)


def net_layer(pl, t, dip=0.0):
    _, _, d = pl.proj(NX, NY, NZ)
    def fn(c, tt):
        pts = [pl.proj(NX + NR * math.cos(a), NY + NR * math.sin(a), NZ)[:2] for a in np.linspace(0, 2 * math.pi, 48)]
        inner = [pl.proj(NX + NR * .82 * math.cos(a), NY + NR * .82 * math.sin(a), NZ - dip * .5)[:2] for a in np.linspace(0, 2 * math.pi, 48)]
        poly(c, pts); c.set_source_rgba(.08, .07, .12, .85); c.fill()
        poly(c, inner); c.set_source_rgba(.85, .85, .9, .95); c.fill_preserve(); c.set_source_rgba(*INK); c.set_line_width(3); c.stroke()
        cx, cy, _ = pl.proj(NX, NY, NZ - dip)
        c.set_source_rgba(.35, .35, .45, .8); c.set_line_width(2.5)
        for (ix, iy) in inner[::4]: c.new_path(); c.move_to(ix, iy); c.line_to(cx, cy); c.stroke()
        for rk in (.3, .55):
            ring = [pl.proj(NX + NR * rk * math.cos(a), NY + NR * rk * math.sin(a), NZ - dip * (1 - rk))[:2] for a in np.linspace(0, 2 * math.pi, 32)]
            poly(c, ring); c.stroke()
        rw = max(6, ppm(pl, NX, NY, NZ)[0] * .1)
        poly(c, pts); c.set_source_rgba(*INK); c.set_line_width(rw + 5); c.stroke()
        poly(c, pts); c.set_source_rgba(*hexc("#d8261c")); c.set_line_width(rw); c.stroke()
    return layer(d, fn)


def net_front(pl, t, dip=0.0):
    """the near half of the net, redrawn (clipped below its left-right axis) over whoever is lying in it"""
    _, _, d = pl.proj(NX, NY - NR * .7, NZ)
    full = net_layer(pl, t, dip)["draw"]
    def fn(c, tt):
        lx, ly, _ = pl.proj(NX - NR * 1.1, NY, NZ); rx, ry, _ = pl.proj(NX + NR * 1.1, NY, NZ)
        c.save(); poly(c, [(lx - 600, ly), (rx + 600, ry), (rx + 600, ry + 3000), (lx - 600, ly + 3000)]); c.clip(); full(c, tt); c.restore()
    return layer(d, fn)


def truck_glow(pl, t):
    x, y, d = pl.proj(-7.2 + 3.9, 8.2, 2.5); m, _ = ppm(pl, -3.3, 8.2, 2.5)
    on = (t * 2.2) % 1 < .5
    def fn(c, tt):
        r = 3.2 * m; g = cairo.RadialGradient(x, y, 0, x, y, r)
        col = (1, .1, .08) if on else (1, .85, .85)
        g.add_color_stop_rgba(0, *col, .55); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    return layer(d - .3, fn)


def sparks(c, t, n=18):
    for j in range(n):
        age = (t * .35 + j * .173) % 1.0; x = (j * 197.3) % PW + 30 * math.sin(t * 1.7 + j); y = -20 + age * (PH + 40)
        c.new_path(); c.arc(x, y, 2.5 + (j % 3), 0, 2 * math.pi); c.set_source_rgba(1, .72, .3, .85 * (1 - age * .6)); c.fill()


def ff_cast(pl, t, mood="up", talkers=(), blur=False, k_catch=0.0):
    out = []
    for i, (x, y, turn) in enumerate(FFS):
        o = dict(FF, turn=turn, arms="hold", look=(0, -.28), brow={"up": "up", "worry": "worry", "angry": "angry"}[mood],
                 mouth=("talk" if i in talkers else ("open" if mood == "angry" else "flat")), amt=tog(t + i * .3, i in talkers), bph=.4 * i)
        out.append(actor(pl, x, y, o, h=1.8, z0=-.03 * k_catch, blur=blur))
    return out


CROWD_N = [(-2.58, 3.7, dict(top="#7a8fe0", outfit="pjs", hair="curly")), (-.61, 2.35, dict(top="#e87ca0", outfit="dress", hair="bun")),
           (-.95, 4.3, dict(top="#5a9e6f", hair="slick")), (.15, 3.0, dict(top="#c9a3cf", outfit="sweater", hair="bun")),
           (2.03, 4.0, dict(top="#e8b33a", outfit="pjs", hair="spiky")), (1.26, 2.5, dict(top="#4fb0a5", hair="curly")), (2.66, 3.45, dict(top="#d9a07a", outfit="sweater", hair="slick")),
           (-2.44, 2.6, dict(top="#a7d3b0", outfit="pjs", hair="tuft")), (3.75, 2.3, dict(top="#9fb8d8", outfit="sweater", hair="bun"))]
POSES_N = ["cheeks", "idle", "hips", "mouth", "idle", "cheeks", "idle", "mouth", "hips"]


def crowd_n(pl, t, look=(0, -.15), brow="worry", mouth="o", blur=False, skip=(), awkward=False, cheer=False):
    out = []
    for i, (x, y, o) in enumerate(CROWD_N):
        if i in skip: continue
        lk = look
        if awkward: lk = ((.28 if math.sin(t * 2.1 + i * 1.9) > 0 else -.28), 0)
        oo = dict(o, look=lk, brow=brow, mouth=mouth, bph=.37 * i, arms=("up" if cheer and i % 2 == 0 else ("cheeks" if cheer else POSES_N[i])), turn=.25 * math.sin(i * 2.3),
                  sweat=awkward and i % 3 == 0)
        out.append(actor(pl, x, y, oo, h=1.5 + .15 * ((i * 7) % 3) / 2, blur=blur))
    return out


CROWD_B = [(-2.6, 1.7), (-1.5, 1.2), (-.45, 2.1), (1.55, 1.45), (2.7, 2.25), (3.6, 1.3), (.6, 2.9), (-3.4, 2.8), (4.4, 2.6)]
CROWD_BC = ["#7a8fe0", "#e87ca0", "#5a9e6f", "#e8b33a", "#4fb0a5", "#c9a3cf", "#d9a07a", "#a7d3b0", "#9fb8d8"]
CROWD_BH = ["curly", "bun", "slick", "spiky", "curly", "bun", "slick", "spiky", "bun"]
def crowd_b(pl, t):
    return [actor(pl, x, y, dict(top=CROWD_BC[i], back=True, hair=CROWD_BH[i], arms=("cheeks" if i % 4 == 1 else "idle")), h=1.5 + .1 * (i % 3))
            for i, (x, y) in enumerate(CROWD_B)]


def tag(c, txt):                                                                     # small corner tag, e.g. AGE 6
    c.save(); c.select_font_face("Poppins", 0, 1); c.set_font_size(34); e = c.text_extents(txt)
    rr(c, 26, 24, 26 + e[2] + 40, 24 + 58, 16); fs(c, hexc("#fff3c4"), 4)
    c.move_to(46 - e[0], 24 + 41); c.set_source_rgba(*INK); c.show_text(txt); c.restore()


# ---------------------------------------------------------------- shots after 20.4 s
CLASS3 = [(-1.5, 3.35, dict(top="#e8b33a", hair="curly")), (2.0, 3.35, dict(top="#7a8fe0", hair="bun")), (2.2, 1.95, dict(top="#4fb0a5")),
          (-3.0, 1.95, dict(top="#e87ca0", hair="bun")), (3.4, 3.35, dict(top="#5a9e6f", hair="slick")), (-3.0, 3.35, dict(top="#c9a3cf", hair="curly"))]


def shot(t):
    if t < 20.4: return N.shot(t)
    if t < 21.6:                                                                      # N1 "Then there's me." (hero talks to us)
        pl = plate("hallway"); u = seg(t, 20.4, 21.6); px, py, sc, d = pl.place(.15, 2.3)
        cast = [actor(pl, .15, 2.3, dict(HERO, mouth="talk", amt=amt(t), arms="chest" if t > 21.1 else "idle", turn=.1, look=(0, 0)))]
        cast += [actor(pl, -2.6 + 1.1 * (t - 20.4), 4.6, dict(top="#4fb0a5", turn=.8, walk=.9, hair="bun"), blur=True),
                 actor(pl, 2.4 - 1.0 * (t - 20.4), 5.8, dict(top="#7a8fe0", turn=-.8, walk=.9, hair="curly"), blur=True),
                 actor(pl, -.9, 7.2, dict(top="#e8b33a", back=True, hair="spiky"), blur=True)]
        return comp("hallway", t, (px + 10, py - 250 * sc, lerp(1.75, 1.95, u)), cast, dof=3.5)
    if t < 22.85:                                                                     # N2a "I'm the only person on Earth"
        pl = plate("hallway"); u = seg(t, 21.6, 22.85)
        hero = actor(pl, .15, 2.3, dict(HERO, mouth="talk", amt=amt(t), arms="chest", turn=.05))
        others = [actor(pl, x + .9 * (t - 21.6) * dr, y, dict(top=col, turn=.8 * dr, walk=.9, hair=hr))
                  for (x, y, dr, col, hr) in ((-2.4, 3.6, 1, "#e87ca0", "bun"), (2.0, 4.4, -1, "#5a9e6f", "slick"), (-1.6, 6.0, 1, "#c9a3cf", "curly"),
                                              (1.4, 7.4, -1, "#4fb0a5", None), (-.4, 9.5, 1, "#e8b33a", "tuft"))]
        return comp("hallway", t, (820, lerp(745, 735, u), lerp(1.3, 1.42, u)), [hero] + others)
    if t < 24.15:                                                                     # N2b "who can lie." -> wink
        pl = plate("hallway"); u = seg(t, 22.85, 24.15); px, py, sc, d = pl.place(.15, 2.3); win = t > 23.62
        cast = [actor(pl, .15, 2.3, dict(HERO, mouth="talk" if not win else "smirk", amt=amt(t), arms="chest" if not win else "idle", wink=win, brow="smug" if win else "flat", turn=.15))]
        return comp("hallway", t, (px + 12, py - 330 * sc + 50, lerp(2.5, 2.8, u)), cast, dof=5.0)
    if t < 25.7:                                                                      # N3 flashback: age six, at the same desk
        pl = plate("classroom2"); u = seg(t, 24.15, 25.7); px, py, sc, d = pl.place(.2, 2.72, 1.1, .45)
        cast = [actor(pl, .2, 2.72, dict(LITTLE, arms="desk", mouth="smile", look=(.05, 0)), h=1.1, hip=.45),
                actor(pl, 2.0, 3.35, dict(top="#7a8fe0", hair="bun", arms="desk", look=(-.2, 0)), h=1.1, hip=.45)]
        def ov(c, tt): tag(c, "AGE 6")
        return comp("classroom2", t, (px + 10, py - 230 * sc, lerp(2.0, 2.25, u)), cast, ov=ov)
    if t < 27.7:                                                                      # N4 "I told my teacher a dog ate my homework"
        pl = plate("classroom2"); u = seg(t, 25.7, 27.7)
        cast = [actor(pl, .2, 2.72, dict(LITTLE, arms="desk", mouth="talk", amt=tog(t, 25.95 < t < 27.3), look=(-.1, -.05), brow="up"), h=1.1, hip=.45),
                actor(pl, 1.1, 4.4, dict(TEACH, back=True, arms="hips"), h=1.75)]
        def ov(c, tt):
            tag(c, "AGE 6"); bubble(c, 650, 170, "A dog ate my homework.", cl((tt - 25.95) / .3), 42, (-.2, 1))
        px, py, sc, d = pl.place(.2, 2.72, 1.1, .45)
        return comp("classroom2", t, (lerp(760, 790, u), lerp(py - 260 * sc, py - 270 * sc, u), lerp(1.35, 1.45, u)), cast, ov=ov)
    if t < 29.5:                                                                      # N5 "and the whole class gasped"
        pl = plate("classroom3"); u = seg(t, 27.7, 29.5); gasp = t > 28.62
        cast = [actor(pl, .2, 2.72, dict(LITTLE, arms="desk", mouth="smile" if not gasp else "flat", look=(0, 0), sweat=gasp), h=1.1, hip=.45)]
        for i, (x, y, o) in enumerate(CLASS3):
            lk = (.3 if x < .2 else -.3, .05)
            cast.append(actor(pl, x, y, dict(o, arms="cheeks" if gasp else "desk", mouth="o" if gasp else "flat", brow="up" if gasp else "flat",
                                             look=lk if gasp else (0, 0), bph=.5 * i), h=1.12, hip=.45))
        shake = 10 * math.exp(-max(0, t - 28.62) * 7) * math.sin(max(0, t - 28.62) * 55) if gasp else 0
        def ov(c, tt): tag(c, "AGE 6")
        if gasp:                                                                      # snap closer on two classmates gasping
            v = seg(t, 28.62, 29.5); return comp("classroom3", t, (1300 + shake, 640, lerp(2.6, 2.8, v)), cast, ov=ov, dof=2.0)
        return comp("classroom3", t, (860 + shake, lerp(625, 615, u), lerp(1.5, 1.6, u)), cast, ov=ov)
    if t < 31.0:                                                                      # N6 the teacher: nobody had ever heard a lie
        pl = plate("classteach"); u = seg(t, 29.5, 31.0); px, py, sc, d = pl.place(-.5, 6.55, 1.75)
        drop = cl((t - 29.75) / .5)
        cast = [actor(pl, -.5, 6.55, dict(TEACH, mouth="o", brow="up", look=(0, .05), arms="cheeks" if t > 29.9 else "idle", glasses=True, bph=1.0), h=1.75)]
        def chalk(c, tt):
            if drop >= 1: return
            x0, y0 = px + 88 * sc, py - 142 * sc + drop * drop * 150 * sc
            c.save(); c.translate(x0, y0); c.rotate(drop * 5); rr(c, -16 * sc, -4 * sc, 16 * sc, 4 * sc, 3 * sc); fs(c, (1, 1, 1), 2.5); c.restore()
        cast.append(layer(d - .5, chalk))
        def ov(c, tt): tag(c, "AGE 6")
        return comp("classteach", t, (px, py - 300 * sc, lerp(1.25, 1.42, u)), cast, dof=2.0, ov=ov)
    if t < 32.6:                                                                      # N7 little me, sweating: "a sentence that wasn't true"
        pl = plate("classroom2"); u = seg(t, 31.0, 32.6); px, py, sc, d = pl.place(.2, 2.72, 1.1, .45)
        side = (.25 if math.sin((t - 31) * 5) > 0 else -.25)
        cast = [actor(pl, .2, 2.72, dict(LITTLE, arms="desk", mouth="flat", look=(side, 0), sweat=True, brow="worry"), h=1.1, hip=.45)]
        def ov(c, tt): tag(c, "AGE 6")
        return comp("classroom2", t, (px, py - 300 * sc + 40, lerp(2.2, 2.45, u)), cast, dof=4.0, ov=ov)
    if t < 34.39:                                                                     # N8 back to now: "I've kept it secret ever since." (shh + wink)
        pl = plate("street"); u = seg(t, 32.6, 34.39); px, py, sc, d = pl.place(-.2, 2.7); sh = t > 33.0
        cast = [actor(pl, -.2, 2.7, dict(HERO, arms="shh" if sh else "idle", wink=sh and t > 33.2, mouth="smirk", turn=.2, brow="smug" if sh else "flat"))]
        return comp("street", t, (px + 10, py - 300 * sc + 20, lerp(1.7, 1.85, u)), cast, bg=N.street_bg(12.0), dof=4.0)
    if t < 36.3:                                                                      # N9 night: "Until the night the building across the street"
        pl = plate("night_bldg"); u = seg(t, 34.39, 36.3)
        acts = [fire_layer(pl, t, .22 + .15 * u, .5)]
        return comp("night_bldg", t, (810, lerp(1500, 1080, u), lerp(1.1, 1.04, u)), acts)
    if t < 37.4:                                                                      # N10 "caught fire." the flames burst
        pl = plate("night_bldg"); u = seg(t, 36.3, 37.4); k = .35 + 1.0 * back(cl((t - 36.5) / .35))
        shake = 14 * math.exp(-max(0, t - 36.5) * 6) * math.sin(max(0, t - 36.5) * 50) if t > 36.5 else 0
        return comp("night_bldg", t, (lerp(890, 900, u) + shake, lerp(1010, 980, u) + shake * .5, lerp(1.45, 1.6, u)), [fire_layer(pl, t, k, 1.0)])
    if t < 39.5:                                                                      # N11 "Everyone got out except one little kid"
        pl = plate("night_bldg"); u = seg(t, 37.4, 39.5)
        acts = [fire_layer(pl, t, 1.25, 1.0), truck_glow(pl, t), actor(pl, KX, KY, dict(KID, arms="idle", brow="worry", mouth="o", look=(0, .2)), h=1.05, z0=KZ)]
        acts += crowd_b(pl, t)
        kx, ky, ks, kd = pl.place(KX, KY, 1.05, z0=KZ); v = seg(t, 38.6, 39.5)
        return comp("night_bldg", t, (lerp(810, kx + 40, v), lerp(lerp(1640, 1150, seg(t, 37.4, 38.6)), ky - 60, v), lerp(1.04, 1.9, v)), acts)
    if t < 41.6:                                                                      # N12 "stuck on a fourth-floor window ledge"
        pl = plate("night_ledge"); u = seg(t, 39.5, 41.6); px, py, sc, d = pl.place(KX, KY, 1.05, z0=KZ)
        acts = [fire_layer(pl, t, 1.2, .9), actor(pl, KX, KY, dict(KID, arms="idle", brow="worry", mouth="open", look=(.15, .25), tears=True), h=1.05, z0=KZ)]
        return comp("night_ledge", t, (lerp(px + 150, px + 90, u), py - 210 * sc, lerp(1.6, 1.85, u)), acts)
    if t < 43.4:                                                                      # N13 "The firefighters held out the big net"
        pl = plate("night_net"); u = seg(t, 41.6, 43.4)
        acts = ff_cast(pl, t, "up") + [net_layer(pl, t), fire_layer(pl, t, 1.2, .9), truck_glow(pl, t)]
        return comp("night_net", t, (lerp(800, 790, u), lerp(745, 755, u), lerp(1.55, 1.7, u)), acts, ov=lambda c, tt: sparks(c, tt))
    if t < 44.47:                                                                     # N14 "and yelled, 'Jump!'"
        pl = plate("night_net"); u = seg(t, 43.4, 44.47); px, py, sc, d = pl.place(-1.0, 10.95, 1.8)
        acts = ff_cast(pl, t, "angry", talkers=(0, 1)) + [net_layer(pl, t), fire_layer(pl, t, 1.2, .9)]
        def ov(c, tt): sparks(c, tt); bubble(c, 540, 150, "JUMP!", cl((tt - 43.8) / .2), 70, (0, 1), shout=True)
        return comp("night_net", t, (lerp(780, 790, u), lerp(725, 715, u), lerp(1.85, 2.0, u)), acts, ov=ov)
    if t < 45.75:                                                                     # N15 POV: he looks down. A long way down.
        pl = plate("night_down"); u = seg(t, 44.47, 45.75); nx, ny, nd = pl.proj(NX, NY, NZ)
        def tops(c, tt):                                                              # firefighters seen from straight above: shoulders + helmets
            for (x, y, turn) in FFS:
                hx, hy, d = pl.proj(x, y, 1.75); m = pl.f / d
                c.new_path(); c.save(); c.translate(hx, hy); c.scale(.3 * m, .2 * m); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fs(c, hexc("#cfa95f"), 2.5)
                c.new_path(); c.arc(hx, hy, .2 * m, 0, 2 * math.pi); fs(c, hexc("#d8261c"), 2.5)
                c.new_path(); c.arc(hx, hy, .11 * m, 0, 2 * math.pi); c.set_source_rgba(1, .55, .45, .8); c.fill()
        acts = [net_layer(pl, t), layer(nd - 1.2, tops)]
        def ov(c, tt):                                                               # his own legs and feet on the ledge
            for sd in (-1, 1):
                fx = 540 + sd * 105; fy = 760
                rr(c, fx - 46, fy, fx + 46, PH + 30, 22); fs(c, hexc("#8fc8f0"), 6)
                c.new_path(); c.save(); c.translate(fx, fy - 8); c.scale(58, 46); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); fs(c, hexc("#a9d6f5"), 6)
                c.new_path(); c.arc(fx - 18, fy + 40, 6, 0, 2 * math.pi); c.arc(fx + 16, fy + 90, 6, 0, 2 * math.pi); c.set_source_rgba(1, 1, .8, .9); c.fill()
        return comp("night_down", t, (lerp(810, nx, .4), lerp(600, ny - 60, u), lerp(1.2, 1.35, u), .05 * math.sin(t * 2.4)), acts, ov=ov)
    if t < 46.69:                                                                     # N16 "and asked, 'Is it high?'"
        pl = plate("night_ledge"); u = seg(t, 45.75, 46.69); px, py, sc, d = pl.place(KX, KY, 1.05, z0=KZ)
        tr = 3 * math.sin(t * 40)
        acts = [fire_layer(pl, t, 1.2, .9), actor(pl, KX, KY, dict(KID, arms="idle", brow="worry", mouth="talk", amt=tog(t, 45.85 < t < 46.4), look=(0, .3), tears=True), h=1.05, z0=KZ)]
        def ov(c, tt): bubble(c, 560, 140, "Is it high?", cl((tt - 45.86) / .25), 46, (-.3, 1))
        return comp("night_ledge", t, (px + tr, py - 330 * sc + 55, lerp(3.1, 3.3, u)), acts, dof=4.0, ov=ov)
    if t < 48.85:                                                                     # N17 "And everyone had to answer truthfully."
        pl = plate("night_crowd"); u = seg(t, 46.69, 48.85)
        acts = crowd_n(pl, t, brow="worry", mouth="flat", awkward=True)
        return comp("night_crowd", t, (lerp(760, 900, u), lerp(860, 845, u), lerp(1.95, 2.05, u)), acts)
    if t < 51.2:                                                                      # N18 "Yes." "Really high." "It might hurt."
        pl = plate("night_net"); u = seg(t, 48.85, 51.2)
        talk = (0,) if t < 49.3 else ((1,) if t < 50.25 else (0, 1))
        acts = ff_cast(pl, t, "worry", talkers=talk) + [net_layer(pl, t), fire_layer(pl, t, 1.2, .9)]
        def ov(c, tt):
            sparks(c, tt); bubble(c, 250, 140, "Yes.", cl((tt - 48.89) / .25), 48, (.3, 1))
            bubble(c, 790, 130, "Really high.", cl((tt - 49.37) / .25), 44, (-.3, 1))
            bubble(c, 520, 300, "It might hurt.", cl((tt - 50.33) / .25), 44, (0, 1))
        return comp("night_net", t, (lerp(795, 805, u), lerp(745, 740, u), lerp(1.65, 1.75, u)), acts, ov=ov)
    if t < 52.26:                                                                     # N19 "And he froze."
        pl = plate("night_ledge"); u = seg(t, 51.2, 52.26); px, py, sc, d = pl.place(KX, KY, 1.05, z0=KZ)
        acts = [fire_layer(pl, t, 1.2, .9), actor(pl, KX, KY, dict(KID, arms="idle", brow="worry", mouth="o", look=(0, .3), tears=True, lid=0), h=1.05, z0=KZ)]
        return comp("night_ledge", t, (px + 1.5 * math.sin(t * 50), py - 330 * sc + 10, lerp(4.0, 4.6, u)), acts, dof=6.0)
    if t < 54.0:                                                                      # N20 "So I pushed to the front"
        pl = plate("night_crowd"); u = seg(t, 52.26, 54.0); hy = lerp(2.0, 5.3, u)
        part = cl((t - 52.4) / .8)
        acts = [actor(pl, .9, hy, dict(HERO, walk=1.1, brow="angry", mouth="flat", look=(0, -.1)))]
        for i, (x, y, o) in enumerate(CROWD_N):
            dx = (0.55 * part * (1 if x < .9 else -1)) if abs(x - .9) < 1.2 and y < hy + .4 else 0
            acts.append(actor(pl, x + dx, y, dict(o, look=(.25 if x > .9 else -.25, 0), brow="up", mouth="o", bph=.37 * i), h=1.5 + .15 * ((i * 7) % 3) / 2))
        return comp("night_crowd", t, (lerp(840, 820, u), lerp(720, 700, u), lerp(1.3, 1.45, u)), acts)
    if t < 56.15:                                                                     # N21 "and yelled the only lie I've ever been proud of."
        pl = plate("night_crowd"); u = seg(t, 54.0, 56.15); px, py, sc, d = pl.place(.9, 5.4)
        acts = [actor(pl, .9, 5.4, dict(HERO, brow="angry", mouth="flat", look=(0, -.25), turn=.1))] + crowd_n(pl, t, look=(0, -.2), blur=True)
        return comp("night_crowd", t, (px, py - 270 * sc, lerp(1.9, 2.15, u)), acts, dof=3.0)
    if t < 57.8:                                                                      # N22 "It's just a tiny step!"
        pl = plate("night_crowd"); u = seg(t, 56.15, 57.8); px, py, sc, d = pl.place(.9, 5.4)
        acts = [actor(pl, .9, 5.4, dict(HERO, arms="cup", brow="angry", mouth="talk", amt=max(amt(t), .3 if t < 57.3 else 0), look=(0, -.3)))] + crowd_n(pl, t, look=(0, -.2), blur=True)
        def ov(c, tt): bubble(c, 540, 135, "It's just a tiny step!", cl((tt - 56.22) / .2), 50, (.1, 1), shout=True)
        return comp("night_crowd", t, (px - 20, py - 300 * sc + 30, lerp(2.2, 2.4, u)), acts, dof=3.5, ov=ov)
    if t < 59.4:                                                                      # N23 "I've done it a hundred times!" (he hears it)
        pl = plate("night_ledge"); u = seg(t, 57.8, 59.4); px, py, sc, d = pl.place(KX, KY, 1.05, z0=KZ)
        brave = t > 58.6
        acts = [fire_layer(pl, t, 1.2, .9), actor(pl, KX, KY, dict(KID, arms="idle", brow="up" if not brave else "angry", mouth="o" if not brave else "flat",
                                                                     look=(0, .3), tears=not brave), h=1.05, z0=KZ)]
        def ov(c, tt): bubble(c, 540, 700, "I've done it a hundred times!", cl((tt - 57.85) / .25), 42, (0, 1), shout=True)
        return comp("night_ledge", t, (px, py - 290 * sc + 20, lerp(2.4, 2.65, u)), acts, dof=3.0, ov=ov)
    if t < 60.4:                                                                      # N24 "And he jumped." (crouch, then out and down)
        pl = plate("night_ledge"); u = seg(t, 59.4, 60.4); px, py, sc, d = pl.place(KX, KY, 1.05, z0=KZ)
        f = cl((t - 59.72) / .62); crouch = 59.45 < t <= 59.72
        o = dict(KID, arms="jump" if t > 59.72 else ("hold" if crouch else "idle"), legs="tuck" if t > 59.72 else None,
                 brow="angry", mouth="flat" if t < 59.72 else "open", look=(0, .25))
        kid = actor(pl, KX + .3 * f, KY - 1.6 * f, o, h=(.9 if crouch else 1.05), z0=KZ + .5 * math.sin(min(f, .5) * math.pi) - 6.0 * f * f)
        kx, ky, ks, kd = pl.place(KX + .3 * f, KY - 1.6 * f, 1.05, z0=KZ + .5 * math.sin(min(f, .5) * math.pi) - 6.0 * f * f)
        def lines(c, tt):
            if f <= .15: return
            for j in range(4):
                lx = kx + (j - 1.5) * 34 * ks; c.new_path(); c.move_to(lx, ky - 430 * ks); c.line_to(lx, ky - (640 + 90 * j) * ks)
                c.set_source_rgba(1, 1, 1, .6); c.set_line_width(5 * ks); c.stroke()
        acts = [fire_layer(pl, t, 1.2, .9), kid, layer(kd - .1, lines)]
        return comp("night_ledge", t, (px + 60, lerp(py - 200 * sc, py + 90 * sc, seg(t, 59.8, 60.4)), lerp(1.5, 1.4, u)), acts)
    if t < 61.8:                                                                      # N25 "Straight into the net."
        pl = plate("night_net"); u = seg(t, 60.4, 61.8)
        f = cl((t - 60.4) / .38); land = t > 60.78
        dip = (.55 * math.exp(-(t - 60.78) * 5) * abs(math.cos((t - 60.78) * 11))) if land else 0
        zk = lerp(6.5, NZ - .35 - dip, f * f) if not land else NZ - .35 - dip + .3 * max(0, math.sin((t - 60.78) * 11)) * math.exp(-(t - 60.78) * 5)
        kid = actor(pl, NX, NY, dict(KID, arms="jump" if not land or t < 61.15 else "up", legs="tuck" if not land else None,
                                     mouth="open" if not land else "grin", brow="up", look=(0, 0)), h=1.05, z0=zk)
        acts = ff_cast(pl, t, "up", k_catch=1.0 if land else 0) + [net_layer(pl, t, dip), kid, fire_layer(pl, t, 1.1, .9)]
        if land or zk < NZ + 1.0: acts.append(net_front(pl, t, dip))
        shake = 12 * math.exp(-max(0, t - 60.78) * 7) * math.sin(max(0, t - 60.78) * 60) if land else 0
        return comp("night_net", t, (795 + shake, 735 + shake * .6, lerp(1.75, 1.85, u)), acts, ov=lambda c, tt: sparks(c, tt))
    if t < 63.65:                                                                     # N26 "Afterwards, he came up to me and asked,"
        pl = plate("night_crowd"); u = seg(t, 61.8, 63.65); kx = lerp(2.6, 1.55, seg(t, 61.8, 63.2))
        acts = [actor(pl, .7, 5.3, dict(HERO, turn=.45, look=(.2, .1), mouth="smile")),
                actor(pl, kx, 5.5, dict(KID, blanket="#e8883a", turn=-.6, walk=.9 if t < 63.2 else 0, look=(-.25, -.2), mouth="flat"), h=1.05),
                truck_glow(pl, t)] + crowd_n(pl, t, look=(.1, -.1), brow="up", mouth="smile", blur=True, skip=(3, 4))
        return comp("night_crowd", t, (lerp(690, 680, u), lerp(880, 875, u), lerp(1.62, 1.7, u)), acts, dof=2.0)
    if t < 65.45:                                                                     # N27 "Was it really a tiny step?"
        pl = plate("night_crowd"); u = seg(t, 63.65, 65.45); px, py, sc, d = pl.place(1.55, 5.5, 1.05)
        acts = [actor(pl, 1.55, 5.5, dict(KID, blanket="#e8883a", turn=-.5, look=(-.3, -.3), mouth="talk", amt=tog(t, 63.7 < t < 64.95), brow="up"), h=1.05),
                actor(pl, .7, 5.3, dict(HERO, turn=.45, look=(.2, .1), mouth="smile"), blur=True)]
        def ov(c, tt): bubble(c, 600, 140, "Was it really a tiny step?", cl((tt - 63.71) / .25), 42, (.1, 1))
        return comp("night_crowd", t, (px + 20, py - 300 * sc + 40, lerp(2.6, 2.8, u)), acts, dof=4.0, ov=ov)
    if t < 68.25:                                                                     # N28 "And for the first time in my life, I told the truth."
        pl = plate("night_crowd"); u = seg(t, 65.45, 68.25); px, py, sc, d = pl.place(.7, 5.3)
        acts = [actor(pl, .7, 5.3, dict(HERO, turn=.3, look=(.25, .2), mouth="smile", brow="flat", lid=.15)),
                actor(pl, 1.55, 5.5, dict(KID, blanket="#e8883a", turn=-.5, look=(-.3, -.3)), h=1.05, blur=True)]
        return comp("night_crowd", t, (px + 10, py - 320 * sc + 50, lerp(2.4, 2.75, u)), acts, dof=4.5)
    if t < 69.95:                                                                     # N29 "No. It was terrifying."
        pl = plate("night_crowd"); u = seg(t, 68.25, 69.95); px, py, sc, d = pl.place(.7, 5.3)
        acts = [actor(pl, .7, 5.3, dict(HERO, turn=.3, look=(.25, .2), mouth="talk", amt=amt(t), brow="worry" if t < 69.5 else "flat"))]
        return comp("night_crowd", t, (px + 10, py - 330 * sc + 50, lerp(2.8, 2.95, u)), acts, dof=4.5)
    u = seg(t, 69.95, END)                                                            # N30 "And you did it anyway." -> his face lights up
    pl = plate("night_crowd"); px, py, sc, d = pl.place(1.55, 5.5, 1.05); happy = t > 70.5
    acts = [actor(pl, 1.55, 5.5, dict(KID, blanket="#e8883a", turn=-.45, look=(-.3, -.3), mouth="grin" if happy else "o", brow="up", blush=happy, bph=3.0), h=1.05)]
    return comp("night_crowd", t, (px + 20, py - 300 * sc + 40, lerp(2.8, 3.1, u)), acts, dof=4.5)


CUTS = N.CUTS + [20.4, 21.6, 22.85, 24.15, 25.7, 27.7, 28.62, 29.5, 31.0, 32.6, 34.39, 36.3, 37.4, 39.5, 41.6, 43.4, 44.47, 45.75, 46.69, 48.85,
                 51.2, 52.26, 54.0, 56.15, 57.8, 59.4, 60.4, 61.8, 63.65, 65.45, 68.25, 69.95]


def sepia(pan, k):
    g = cv2.cvtColor(pan, cv2.COLOR_BGR2GRAY).astype(np.float32)
    sep = np.dstack([g * .78, g * .93, np.minimum(255, g * 1.1)])
    return (pan.astype(np.float32) * (1 - k) + sep * k).clip(0, 255).astype(np.uint8)


def frame(fi):
    t = fi / FPS
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); furniture(c, TITLE)
    out = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
    pan = shot(t)
    night = t >= 34.39
    pan = panel_fx_fast(np.ascontiguousarray(pan), .14 if night else .10, .34 if night else .28)
    pan = cv2.convertScaleAbs(pan, alpha=1.1, beta=-12 if not night else -8)
    hsv = cv2.cvtColor(pan, cv2.COLOR_BGR2HSV); hsv[:, :, 1] = cv2.convertScaleAbs(hsv[:, :, 1], alpha=1.28 if not night else 1.15); pan = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    if 24.15 <= t < 32.6: pan = sepia(pan, .42)                                       # flashback look
    for tc in (24.15, 32.6):                                                          # white flash in and out of the flashback
        k = 1 - abs(t - tc) / .14
        if k > 0: pan = cv2.addWeighted(pan, 1 - .85 * k, np.full_like(pan, 255), .85 * k, 0)
    if 36.45 < t < 36.75:                                                             # the fire flash
        k = 1 - abs(t - 36.55) / .2
        if k > 0: pan = cv2.addWeighted(pan, 1 - .5 * k, np.full_like(pan, (60, 160, 255)), .5 * k, 0)
    pan = N.wipe(pan, t)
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
        ts = [float(x) for x in a[2:]]; ims = [cv2.resize(frame(int(round(x * FPS)))[PY - 20:PY + PH + 20, :, :3], (540, 450), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, f"{x:.2f}", (8, 34), 0, 1.0, (0, 0, 255), 2)
        while len(ims) % 4: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/nf.png"), np.vstack([np.hstack(ims[i:i + 4]) for i in range(0, len(ims), 4)]))
    elif a[1] == "big":
        cv2.imwrite(os.environ.get("OUT", "/tmp/nfbig.png"), frame(int(round(float(a[2]) * FPS)))[:, :, :3])
    elif a[1] == "render":
        import multiprocessing as mp
        f0 = int(round(float(a[2]) * FPS)) if len(a) > 2 else 0; f1 = int(round(float(a[3]) * FPS)) if len(a) > 3 else int(round(END * FPS))
        n = max(2, (f1 - f0) // 150); d = "/tmp/nfsegs"; os.makedirs(d, exist_ok=True)
        jobs = [(f0 + k * (f1 - f0) // n, f0 + (k + 1) * (f1 - f0) // n, f"{d}/s{f0:05d}_{k:02d}.mp4") for k in range(n)]
        with mp.get_context("fork").Pool(2) as pool: pool.map(_work, jobs)
        print("ok", len(jobs))
