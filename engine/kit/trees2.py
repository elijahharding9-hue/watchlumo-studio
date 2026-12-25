"""7x More Trees Than Stars, ONE PLACE + REAL SCALE (LEARNINGS 69/70). One forest clearing at night; giant pines tower over you.
python3 trees2.py sheet t1 t2 ... | render"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import qtonight as Q
from qtonight import (cairo, H_, acting, CC, act, POSE, glow, punch, karaoke, tag, outline_text, text, guy, kf, cl,
                      ease, back, rr, poly, mix, _mute, star_icon, np, cv2, HERO, MATE, NEIGH, MUMK)
from wardrobe import dress_as, random_casual
import hands2
Q.dawn_k = lambda t: 0.0

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/trees2/words.json"))]
END = 56.6
GY = 3000; HX = 0; HFY = GY
POSE["POINT_UP"] = dict(L=(20, 10, False), R=(140, 172, False))
POSE["AIM_STAR"] = dict(L=(20, 10, False), R=(134, 137, False))
POSE["SHRUG2"] = dict(L=(28, 105, False), R=(28, 105, False))
POSE["HIP_PALM"] = dict(L=POSE["HIPS"]["L"], R=(30, 100, False))
RES = guy(52, moutfit="jacket", top=_mute("#4f7a4a"), top2=H_("#e9dccb"), pants=H_("#4a4436"), hair=H_("#3a2e26"), hstyle="short", beard=None, glasses=True, skin=H_("#e0ac88"), shoe=H_("#4a3a2a"), eye=.13, hsq=1.1)
def _base(d, **k): d = dict(d); d.update(k); return d
EX = dict(MUMK, top=_mute("#7a4a8a"), top2=H_("#e9dccb"), woutfit="jacket", pants=H_("#2e2e3a"), whair="ponytail", hair=H_("#2a1a14"), skin=H_("#e6b894"), shoe=H_("#3a2f2a"), eye=.14, hsq=1.1)
SCI = dress_as(guy(44, skin=H_("#c68863"), hair=H_("#2a2422"), hstyle="short", beard="tache", glasses=True), "doctor", "man"); SCI.update(eye=.13, hsq=1.08)
SCI2 = dress_as(_base(random_casual("mom", 45, MUMK), skin=H_("#6b4430"), whair="ponytail", glasses=False), "doctor", "mom")
RANG2 = guy(71, moutfit="jacket", top=_mute("#6a5a3a"), pants=H_("#3a3a30"), hair=H_("#1a1410"), hstyle="short", skin=H_("#8a5a3c"), eye=.13, hsq=1.1)
RANG3 = guy(83, moutfit="jacket", top=_mute("#3a5a6a"), pants=H_("#30343a"), hair=H_("#b0a090"), hstyle="short", skin=H_("#f0c8a8"), eye=.13, hsq=1.1)
WORKER = dress_as(guy(61, skin=H_("#b07a58"), hair=H_("#2a2422"), hstyle="short", glasses=False), "builder", "man"); WORKER.update(eye=.13, hsq=1.1)

# ------------------------------------------------ the one place: a clearing ringed by giant pines
RNG = np.random.default_rng(7)
GIANTS = [dict(x=-3300, H=4300, k="yours"), dict(x=-2500, H=4700, k="yours"), dict(x=-1500, H=4500, k="ranger"), dict(x=1500, H=4600, k=""),
          dict(x=2300, H=4400, k="friend"), dict(x=3100, H=4200, k="ex"), dict(x=3900, H=4500, k="teacher"), dict(x=4800, H=4700, k=""), dict(x=5700, H=4600, k="cut"),
          dict(x=6600, H=4400, k="")]
for i, g in enumerate(GIANTS): g["i"] = i; g["W"] = g["H"] * .15
MIDT = sorted([dict(x=x, y=GY - RNG.uniform(120, 260), H=RNG.uniform(900, 1900)) for x in np.arange(-7000, 8000, 150) + RNG.uniform(-50, 50, len(np.arange(-7000, 8000, 150)))], key=lambda d: d["y"])
for i, m in enumerate(MIDT): m["i"] = i; m["W"] = m["H"] * .2
FARR = [dict(x=x, H=RNG.uniform(240, 480)) for x in np.arange(-9000, 9000, 70)]
GOLD = [(-750, 1900), (-500, 2150), (-250, 2400), (0, 2650), (250, 2400), (500, 2150), (750, 1900)]
STARPOS = (500, 250)
RANGER_X = -1880; WORK_X = 5280
RP = dict(L=(-20, -95, True), R=(64, 70, False)); RH = hands2.hw("man", RES, RANGER_X, GY, 1.0, RP, "right")
WP = dict(L=(-25, -80, True), R=(38, 88, False)); WH = hands2.hw("man", WORKER, WORK_X, GY, 1.0, WP, "right")
GIANTS[2]["x"] = RH["R"][0] + 95                                                            # the ranger's hand rests on that trunk

def far_ridge_y(x): return GY - 420 + 70 * math.sin(x / 900) + 40 * math.sin(x / 370 + 1)

# ------------------------------------------------ time logic
def k_half(i, t):
    """Half the trees vanish at 'almost half' (50.4-52), the rest at 'the trees are' (54.0), all spring back at 54.8."""
    if t < 50.3 or t > 55.6: return 1.0
    grow = back(cl((t - 54.8 - (i % 6) * .06) / .35))
    if t >= 54.8: return grow
    if i % 2 == 0: return 1 - ease((t - 50.4 - (i % 7) * .18) / .3)
    return 1 - ease((t - 54.0 - (i % 5) * .06) / .25)
def lit_wave(x, t):
    """'Look around... every tree you can see is roughly your share': a gold wave rolls out from you."""
    if not 35.6 < t < 38.8: return 0.0
    d = abs(x - HX) / 7000; return max(0, min(1, (t - 35.75 - d * 1.3) / .25)) * (1 - ease((t - 38.2) / .5))
def fall_of(g, t):
    if g["k"] == "cut": return cl((t - 43.55) / 1.1)
    if g["k"] == "yours": return cl((t - (47.05 if g["x"] > -2900 else 47.35)) / .9)
    return 0.0

# ------------------------------------------------ drawing helpers
def giant(c, x, y, H, W, col, lit=0.0, alpha=1.0, fall=0.0, fdir=1, bare=False, sway=0.0, grow=1.0, tiers=5):
    """A real-size pine: trunk visible to a third of its height, five jagged tiers. fall rotates about the base; grow scales from the base."""
    if alpha <= .005 or grow <= .01: return
    c.save(); c.translate(x, y)
    if fall > 0: c.rotate(fdir * ease(fall) * 1.5)
    if grow != 1: c.scale(grow, grow)
    if alpha < 1: c.push_group()
    tw = max(110, W * .2)
    c.set_source_rgb(*mix("#2a1e18", col, .25)); c.move_to(-tw / 2, 0); c.line_to(-tw * .32, -H * .9); c.line_to(tw * .32, -H * .9); c.line_to(tw / 2, 0); c.close_path(); c.fill()
    if bare:
        c.set_source_rgb(*mix("#5a4c44", col, .2)); c.set_line_cap(1)
        for k in range(9):
            hh = H * (.38 + .07 * k); d = 1 if k % 2 else -1; L = W * (.75 - .06 * k)
            c.set_line_width(max(16, tw * .28 * (1 - k * .08))); c.move_to(0, -hh); c.line_to(d * L, -hh - L * .5); c.stroke()
            c.set_line_width(max(9, tw * .14)); c.move_to(d * L * .6, -hh - L * .3); c.line_to(d * L * .8, -hh - L * .75); c.stroke()
    else:
        cc = mix(col, "#ffcf6a", lit * .7) if lit else col
        for i in range(tiers):
            st = .75 / tiers; y0, y1, w = -H * (.25 + st * i), -H * (.25 + st * (i + 1.45)) - (H * .06 if i == tiers - 1 else 0), W * (1 - .85 / tiers * i)
            sw = sway * (i + 1) / 5
            c.move_to(-w + sw * .3, y0)
            for j in range(1, 6): c.line_to(-w + sw * .3 + 2 * w * j / 6 - 0, y0 + (H * .018 if j % 2 else 0))
            c.line_to(w + sw * .3, y0); c.line_to(sw, y1); c.close_path()
            c.set_source_rgb(*cc); c.fill_preserve(); c.set_source_rgba(.06, .07, .1, .55); c.set_line_width(max(4, H * .002)); c.stroke()
            c.set_source_rgba(.75, .85, 1, .14 + .1 * lit); c.move_to(sw, y1); c.line_to(w * .92 + sw * .3, y0); c.line_to(w * .5 + sw * .3, y0); c.close_path(); c.fill()   # moonlit edge
    if alpha < 1: c.pop_group_to_source(); c.paint_with_alpha(alpha)
    c.restore()
    if lit > 0 and fall == 0: glow(c, x, y - H * .55 * grow, H * .45 * grow, "#ffd27a", .35 * lit * alpha)
def stump(c, x, y, w, a=1.0):
    if a <= 0: return
    c.set_source_rgba(*H_("#4a3528"), a); c.rectangle(x - w / 2, y - w * .7, w, w * .7); c.fill()
    c.set_source_rgba(*H_("#c8a070"), a); c.save(); c.translate(x, y - w * .7); c.scale(1, .3); c.arc(0, 0, w / 2, 0, 6.3); c.restore(); c.fill()
def view_box(v, pad=1.1): return v.x - 540 / v.z * pad, v.x + 540 / v.z * pad, v.y - 960 / v.z * pad, v.y + 960 / v.z * pad

STARS = np.column_stack([RNG.uniform(-9000, 9500, 15000), RNG.uniform(-9500, GY - 300, 15000), RNG.uniform(1.3, 3.2, 15000), RNG.uniform(0, 6.3, 15000)])
CITY11 = [(-4700 + i * 120 + (i * 37) % 60, 1350 + (i * 113) % 700) for i in range(11)]
_mw = np.linspace(0, 1, 2200); MW = np.column_stack([-7000 + 15000 * _mw + RNG.normal(0, 260, 2200), 2600 - 11500 * _mw + RNG.normal(0, 700, 2200), RNG.uniform(.6, 1.6, 2200)])
def star_k(t):
    if 12.55 < t < 15.6: return .07 + .93 * (1 - ease((t - 12.6) / .4)) * 0 + (.93 * ease((t - 15.15) / .45) if t > 15.15 else 0)
    if 15.6 <= t < 17.8: return .07 + .93 * ease((t - 15.15) / 2.3)
    return 1.0
def sky(c, v, t):
    x0, x1, y0, y1 = view_box(v); yb = min(y1, GY + 60)
    if yb > y0:
        g = cairo.LinearGradient(x0, y0, x0, yb)
        stops = [(-9000, "#04050d"), (-3500, "#0a1030"), (500, "#16214e"), (GY - 400, "#34457e")]
        for k in range(8):
            yy = y0 + (yb - y0) * k / 7; col = H_(stops[-1][1])
            for (ya, ca), (yb2, cb) in zip(stops, stops[1:]):
                if yy < yb2: col = mix(ca, cb, max(0, (yy - ya) / (yb2 - ya))); break
            if yy < stops[0][0]: col = H_(stops[0][1])
            g.add_color_stop_rgb(k / 7, *col)
        c.set_source(g); c.rectangle(x0, y0, x1 - x0, yb - y0); c.fill()
    # Milky Way: our galaxy, edge-on, a pale band across the whole sky
    mk = .55 + .45 * ease((t - 18.4) / .8) * (1 - ease((t - 23.4) / .6))
    c.save(); c.set_line_cap(1)
    for w, a in ((2600, .05), (1500, .07), (700, .08)):
        c.set_source_rgba(.75, .78, 1, a * mk); c.set_line_width(w); c.move_to(-7000, 2600); c.line_to(8000, -8900); c.stroke()
    c.restore()
    zr = 1 / v.z; sk = star_k(t)
    sel = MW[(MW[:, 0] > x0) & (MW[:, 0] < x1) & (MW[:, 1] > y0) & (MW[:, 1] < y1)]
    for x, y, r in sel: c.set_source_rgba(.92, .94, 1, .45 * mk * sk); c.new_path(); c.arc(x, y, r * zr, 0, 6.3); c.fill()
    sel = STARS[(STARS[:, 0] > x0) & (STARS[:, 0] < x1) & (STARS[:, 1] > y0) & (STARS[:, 1] < y1)]
    for x, y, r, ph in sel:
        a = sk * (.55 + .45 * math.sin(t * 2.3 + ph)) * (1 - .9 * max(0, min(1, (-2600 - x) / 1800)))   # city glow washes out its side
        if a > .03: c.set_source_rgba(1, 1, .96, a); c.new_path(); c.arc(x, y, r * zr, 0, 6.3); c.fill()
    if 12.6 < t < 17.0:                                                                       # the dozen-or-so you CAN see by the city
        n = 0 if t < 13.2 else min(11, 1 + int((t - 13.2) / .13))
        for i, (sx, sy) in enumerate(CITY11[:n]): glow(c, sx, sy, 34 * zr, "#ffffff", .5); c.set_source_rgba(1, 1, .95, 1); c.arc(sx, sy, 4.5 * zr, 0, 6.3); c.fill()
def far_land(c, v, t):
    x0, x1, y0, y1 = view_box(v)
    if y1 < GY - 900: return
    glow(c, -4300, GY - 560, 2400, "#ff9a50", .85); glow(c, -4300, GY - 470, 1000, "#ffc070", .8)      # the city's glow on the horizon
    c.set_source_rgb(*H_("#26305a")); c.move_to(x0, GY - 520)
    for xx in range(int(x0) - 200, int(x1) + 300, 200): c.line_to(xx, GY - 640 + 90 * math.sin(xx / 1500))
    c.line_to(x1 + 300, GY); c.line_to(x0 - 300, GY); c.close_path(); c.fill()
    for bx, bw, bh in ((-4900, 90, 120), (-4760, 70, 190), (-4640, 110, 150), (-4500, 60, 230), (-4400, 120, 170), (-4250, 80, 260), (-4130, 100, 140), (-3980, 70, 200), (-3860, 110, 120)):
        by = far_ridge_y(bx) - 10; c.set_source_rgb(.16, .14, .22); c.rectangle(bx, by - bh, bw, bh); c.fill()
        for r in range(int(bh / 40)):
            if (r + bx) % 3: c.set_source_rgba(1, .8, .45, .8); c.rectangle(bx + 12, by - bh + 14 + r * 40, 14, 16); c.fill()
    c.set_source_rgb(*H_("#1b2440")); c.move_to(x0 - 300, GY)
    for xx in range(int(x0) - 300, int(x1) + 300, 120): c.line_to(xx, far_ridge_y(xx))
    c.line_to(x1 + 300, GY); c.close_path(); c.fill()
    for i, f in enumerate(FARR):
        if x0 - 100 < f["x"] < x1 + 100 and not (-5000 < f["x"] < -3700):
            if 44.6 < t < 46.6 and i % 9 == 0 and t > 44.8 + (i % 13) * .1: continue          # fifteen billion a year: far trees blink out
            if 49.2 < t < 54.8 and -2600 < f["x"] < 2600 and t > 49.25 + (f["x"] + 2600) / 5200 * .9: continue   # farms replace them
            giant(c, f["x"], far_ridge_y(f["x"]) + 20, f["H"], f["H"] * .18, H_("#1a2338"))
def mid_trees(c, v, t):
    x0, x1, y0, y1 = view_box(v)
    for m in MIDT:
        if not (x0 - 500 < m["x"] < x1 + 500) or -5800 < m["x"] < -3050: continue
        if 49.2 < t < 54.8 and -2700 < m["x"] < 2700 and t > 49.25 + (m["x"] + 2700) / 5400 * .9: continue   # cleared for farms
        a = k_half(m["i"] + 1, t); lw = lit_wave(m["x"], t); f = 0.0
        if 1000 < m["x"] < 5200 and m["i"] % 3 == 0 and 44.2 < t < 54.8:                   # 'fifteen billion trees a year': they fall all over
            tf = 44.3 + ((m["i"] * 37) % 100) / 100 * 1.9; f = cl((t - tf) / .45)
            if f > 0: a = min(a, 1 - ease((t - tf - .45) / .25)); stump(c, m["x"], m["y"], 70, 1.0)
        if a < .6: stump(c, m["x"], m["y"], 70, 1 - a)
        giant(c, m["x"], m["y"], m["H"], m["W"], H_("#1f3836"), lit=lw * .8, grow=a if t > 54.8 else 1.0, alpha=a if t < 54.8 else 1.0, fall=f, fdir=1 if m["i"] % 2 else -1, tiers=3 if f > 0 else 5)
def gold_trees(c, t):
    """Frame 1: a star has just landed and burst into seven glowing trees right behind you."""
    tt = t - END if t > END - 1.5 else t
    if not (-1.2 < tt < 6.0): return
    t0 = -1.2
    u = (tt - t0) / .38
    if u < 0: return
    if 0 <= u < 1:
        sx, sy = 700 * (1 - u), GY - 160 - 1300 - 2600 * (1 - u)
        g = cairo.LinearGradient(sx, sy, sx + 300, sy - 900); g.add_color_stop_rgba(0, 1, 1, .95, 1); g.add_color_stop_rgba(1, .7, .8, 1, 0)
        c.set_source(g); c.set_line_width(26); c.set_line_cap(1); c.move_to(sx, sy); c.line_to(sx + 300, sy - 900); c.stroke(); glow(c, sx, sy, 180, "#ffffff", .9)
        return
    k = tt - t0 - .38
    fade = 1 - ease((tt - 5.5) / .5) if tt > 0 else 1.0
    if k < .9: c.set_source_rgba(1, .95, .8, .8 * (1 - k / .9)); c.set_line_width(30); c.set_line_cap(1); c.move_to(20, GY - 1600); c.line_to(720, GY - 4100); c.stroke()
    ga = .85 * (1 - ease((k - .3) / 1.6))
    if ga > 0: glow(c, 0, GY - 900, 1300, "#ffe2a0", ga * fade * .85); glow(c, 0, GY - 500, 500, "#fffaf0", ga * fade)
    if k < 1.4: c.set_source_rgba(1, .97, .85, .75 * (1 - k / 1.4)); c.set_line_width(26 * (1 - k / 1.4) + 6); c.save(); c.translate(0, GY - 150); c.scale(1, .3); c.arc(0, 0, 300 + 2200 * k, 0, 6.3); c.restore(); c.stroke()
    for j, (x, H) in enumerate(GOLD):
        g = back(cl((k - abs(j - 3) * .05) / .3))
        if g <= 0: continue
        giant(c, x, GY - 160 + abs(j - 3) * 12, H, H * .085, H_("#c9a243"), lit=max(.4, 1 - k / 2.5) * fade, grow=g, alpha=fade, tiers=3)
        if 4.1 < tt < 5.45:
            nk = back(cl((tt - 4.12 - j * .06) / .2))
            if nk > .01: c.save(); c.translate(x, GY - 160 - H * g - 130); c.scale(nk * 2.2, nk * 2.2); text(c, str(j + 1), 0, 0, 44, (1, .92, .6)); c.restore()
HOOKM = [(-.3, -900, -200), (.15, 600, 100), (.6, -300, -350), (1.05, 1000, 300), (1.5, -1100, 200), (1.95, 300, -250), (2.4, 800, 450), (2.85, -600, 50), (3.3, 100, 350),
         (54.9 - END, -700, 0), (55.2 - END, 900, 200)]
def hook_meteors(c, t):
    tt = t - END if t > END - 1.5 else t
    for t0, x, y in HOOKM:
        u = (tt - t0) / .35
        if 0 <= u < 1:
            sx, sy = x + 500 * u, y + 900 * u; c.set_line_cap(1)
            g = cairo.LinearGradient(sx, sy, sx - 260, sy - 470); g.add_color_stop_rgba(0, 1, 1, .95, .95 * (1 - u * .4)); g.add_color_stop_rgba(1, .7, .8, 1, 0)
            c.set_source(g); c.set_line_width(14); c.move_to(sx, sy); c.line_to(sx - 260, sy - 470); c.stroke(); glow(c, sx, sy, 70, "#ffffff", .8 * (1 - u))
def far_bursts(c, t):
    """More stars keep landing out in the forest, each as seven trees."""
    return
    for t0, bx in ((0.25, 1650), (0.8, -1500), (1.35, 2300), (1.9, -2100), (2.45, 1400), (3.0, -1800)):
        u = (t - t0) / .32
        by = GY - 250
        if 0 <= u < 1:
            sx, sy = bx + 400 * (1 - u), by - 1200 - 1800 * (1 - u); c.set_source_rgba(1, 1, .95, .9); c.set_line_width(12); c.set_line_cap(1); c.move_to(sx, sy); c.line_to(sx + 160, sy - 520); c.stroke(); glow(c, sx, sy, 90, "#ffffff", .8)
        elif u >= 1:
            k = t - t0 - .32
            if k < .4: glow(c, bx, by - 300, 600 * (1 - k / .4) + 100, "#ffe2a0", .7 * (1 - k / .4))
            for j in range(7):
                g = back(cl((k - j * .03) / .22))
                if g > 0: giant(c, bx + (j - 3) * 120, by + abs(j - 3) * 8, 1100 * g, 130, H_("#2f5a42"), lit=max(0, 1 - k / .8) * .9)
def ground(c, v, t):
    x0, x1, y0, y1 = view_box(v)
    if y1 < GY - 100: return
    c.set_source_rgb(*H_("#1e3028")); c.rectangle(x0 - 100, GY - 40, x1 - x0 + 200, max(10, y1 - GY + 140)); c.fill()
    c.save(); c.translate(HX, GY + 20); c.scale(1, .12); c.arc(0, 0, 1500, 0, 6.3); c.restore(); c.set_source_rgba(.45, .6, .5, .22); c.fill()   # moonlit clearing
    c.set_source_rgba(.55, .7, .55, .35); c.set_line_width(5)
    for i in range(160):
        gx = -4000 + i * 60 + (i * 29) % 37; gy = GY + (i * 53) % 260 - 10
        if not (x0 < gx < x1): continue
        for d in (-12, 0, 13): c.move_to(gx, gy); c.line_to(gx + d + 5 * math.sin(t * 1.3 + i), gy - 46); c.stroke()
def giants(c, v, t):
    x0, x1, y0, y1 = view_box(v)
    for g in GIANTS:
        if not (x0 - g["W"] - 200 < g["x"] < x1 + g["W"] + 200 or (g["k"] == "cut" and t > 43.5)): continue
        a = k_half(g["i"], t); lw = lit_wave(g["x"], t)
        if g["k"] == "yours" and 46.3 < t < 48.8: lw = max(lw, .7)
        for kd, ta in (("friend", 39.3), ("ex", 40.25), ("teacher", 41.2)):
            if g["k"] == kd and ta < t < 42.6: lw = max(lw, .8 * cl((t - ta) / .25) * (1 - ease((t - 42.3) / .3)))
        f = fall_of(g, t)
        tw = max(110, g["W"] * .2)
        if a < .7 or f > 0: stump(c, g["x"], GY + 20, tw * 1.1, max(1 - a, 1.0 if f > 0 else 0))
        if g["k"] == "cut":
            continue                                                                          # drawn with the worker
        drop = 160 * ease((f - .8) / .2) if f > 0 else 0
        giant(c, g["x"], GY + 20 - (tw * .77 if f > 0 else 0), g["H"], g["W"], H_("#7a7470") if g["k"] == "ex" else H_("#22403a"), lit=lw, fall=f, fdir=-1, bare=(g["k"] == "ex"), tiers=3 if f > 0 else 5,
              sway=10 * math.sin(t * .9 + g["i"]), grow=a if t > 54.8 else 1.0, alpha=a if t < 54.8 else 1.0)
        if f > .95 and t < 48.6:
            for j in range(16): u = (t - (47.95 if g["x"] > -2900 else 48.25)) / .6
            if 0 < u < 1:
                for j in range(16): c.set_source_rgba(.75, .8, .6, 1 - u); c.arc(g["x"] - 400 - j * 160, GY - 60 - 300 * u * (1 + j % 3) + 400 * u * u, 18, 0, 6.3); c.fill()

def hero(c, t):
    acting.LIGHT = dict(x=HX + 600, shade=.3, rim=(.62, .76, 1), rim_a=.5, rim_w=5)
    tt = t - END if t > END - .8 else t
    if tt < 3.72: act(c, "man", HERO, HX, HFY, 1.0, tt, "shocked", POSE["POINT_UP"], 1, look_at=(0, -800))
    elif t > 55.0: act(c, "man", HERO, HX, HFY, 1.0, t, "shocked", POSE["AIM_STAR"], 1, look_at=(700, -1500))
    elif t < 5.42: act(c, "man", HERO, HX, HFY, 1.0, t, "shocked", POSE["AIM_STAR"], 1, look_at=STARPOS)
    elif t < 9.7: act(c, "man", HERO, HX, HFY, 1.0, t, "unsure", POSE["IDLE"] if t < 7.6 else POSE["SHRUG2"], 1, look_at=(200, 1300))
    elif t < 10.84: act(c, "man", HERO, HX, HFY, 1.0, t, "unsure" if t < 10.2 else "idle", POSE["NERVOUS"] if t < 10.2 else POSE["FIST_PUMP"], 1)
    elif t < 23.5: act(c, "man", HERO, HX, HFY, 1.0, t, "shocked" if t > 15.5 else "unsure", POSE["IDLE"] if t < 16.6 else POSE["POINT_UP"], 1, look_at=(300, -2000))
    elif t < 27.9: act(c, "man", HERO, HX, HFY, 1.0, t, "unsure", POSE["HIP_PALM"] if t < 25.2 else POSE["SHRUG2"], 1, look_at=(300, 2000))
    elif t < 33.1: act(c, "man", HERO, HX, HFY, 1.0, t, "idle", POSE["POCKET"], 1, look_at=(-1500, 2200))
    elif t < 35.5: act(c, "man", HERO, HX, HFY, 1.0, t, "shocked", POSE["CHEEKS"] if t < 34.25 else POSE["HANDS_UP"], 1)
    elif t < 38.7: act(c, "man", HERO, HX, HFY, 1.0, t, "shocked", POSE["HANDS_UP"] if t < 36.5 else (POSE["POINT_L"] if t < 37.6 else POSE["POINT_R"]), 1, look_at=(-3000, 1200) if t < 37.6 else (3000, 1200))
    elif t < 46.7: act(c, "man", HERO, HX, HFY, 1.0, t, "unsure", POSE["POCKET"], 1, look_at=(3000, 2000))
    elif t < 49.6: act(c, "man", HERO, HX, HFY, 1.0, t, "shocked", POSE["CHEEKS"], 1, look_at=(-2500, 1800))
    elif t < 54.74: act(c, "man", HERO, HX, HFY, 1.0, t, "sad", POSE["NERVOUS"] if t < 51.5 else POSE["IDLE"], 1, look_at=(1500, 2500) if t < 51.5 else None)
    else: act(c, "man", HERO, HX, HFY, 1.0, t, "shocked", POSE["HANDS_UP"], 1, look_at=(0, 1000))
    acting.LIGHT = None
def ranger(c, t):
    if not 28.9 < t < 31.6: return
    acting.LIGHT = dict(x=RANGER_X + 300, shade=.25, rim=(.7, .85, 1), rim_a=.4, rim_w=4)
    act(c, "man", RES, RANGER_X, GY, 1.0, t, "idle", RP, 52, face="right")
    acting.LIGHT = None
    hx, hy = RH["R"]; pulse = max([max(0, 1 - abs(t - (29.4 + k * .3)) / .14) for k in range(6)])
    if pulse > 0: glow(c, hx, hy, 90, "#ffd27a", .7 * pulse)
    c.save(); c.translate(RH["L"][0] + 10, RH["L"][1] - 70); c.rotate(-.12); poly(c, [(-60, -80), (60, -80), (60, 80), (-60, 80)], "#d9c7a0", 4)
    c.set_source_rgb(.55, .55, .6); c.rectangle(-22, -92, 44, 20); c.fill(); c.set_source_rgba(.2, .2, .25, 1); c.set_line_width(5)
    n = int(cl((t - 29.3) / 1.6) * 5)
    for k in range(n): c.move_to(-35 + k * 14, -30); c.line_to(-35 + k * 14, 30); c.stroke()
    if n >= 5: c.move_to(-45, 25); c.line_to(30, -25); c.stroke()
    c.restore()
    hx0, hy0 = RANGER_X + 28, GY - 735                                                        # headlamp beam
    g = cairo.RadialGradient(hx0, hy0, 10, hx0 + 260, hy0 + 120, 420); g.add_color_stop_rgba(0, 1, .95, .8, .45); g.add_color_stop_rgba(1, 1, .95, .8, 0)
    c.set_source(g); c.move_to(hx0, hy0); c.line_to(hx0 + 520, hy0 - 120); c.line_to(hx0 + 520, hy0 + 360); c.close_path(); c.fill()
def worker(c, t):
    g = GIANTS[8]
    if not 42.3 < t < 46.8:
        if t <= 42.3 or t > 55.6: giant(c, g["x"], GY + 20, g["H"], g["W"], H_("#22403a"), sway=10 * math.sin(t * .9 + 8), lit=max(lit_wave(g["x"], t), .55 * cl((t - 41.9) / .4) if 41.5 < t <= 42.3 else 0), alpha=k_half(8, t) if t < 54.8 else 1.0, grow=k_half(8, t) if t > 54.8 else 1.0)
        else: stump(c, g["x"], GY + 20, 140, 1.0)
        if not 42.3 < t < 46.8: return
    (lx, ly), (hx, hy) = WH["L"], WH["R"]; ang = math.atan2(hy - ly, hx - lx)
    jit = 3 * math.sin(t * 70) if t < 43.6 else 0
    bx_, by_ = hx + math.cos(ang) * 175, hy + math.sin(ang) * 175 + jit
    tw = max(110, g["W"] * .2); TX = bx_ + tw * .3; CUT = by_; f = cl((t - 43.55) / 1.1); a = ease(f) * 1.5
    g["x"] = TX
    c.set_source_rgb(*H_("#3a2a20")); c.rectangle(TX - tw / 2, CUT, tw, GY + 20 - CUT); c.fill()
    drop = (GY + 20 - CUT) * ease((f - .75) / .25)
    c.save(); c.translate(TX + tw / 2, CUT + drop); c.rotate(a); c.translate(-tw / 2, 0)
    giant(c, 0, 0, g["H"] - (GY - CUT), g["W"], H_("#22403a"), lit=.55, tiers=4)
    c.restore()
    acting.LIGHT = dict(x=WORK_X + 400, shade=.25, rim=(1, .82, .5), rim_a=.4, rim_w=4)
    act(c, "man", WORKER, WORK_X, GY, 1.0, t, "idle", WP, 61, face="right")
    acting.LIGHT = None
    c.save(); c.translate(hx, hy + jit); c.rotate(ang)
    span = (hx - lx) / math.cos(ang)
    poly(c, [(-span - 20, -30), (10, -30), (10, 30), (-span - 20, 30)], "#e8732a", 4)
    c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(8); c.move_to(-span + 10, -34); c.line_to(-20, -34); c.stroke()
    poly(c, [(10, -14), (180, -11), (180, 11), (10, 14)], "#9aa2aa", 3); c.restore()
    if 42.65 < t < 43.65:
        for i in range(24):
            u = ((t * 4 + i * .042) % 1); d = 1 if i % 3 else -1
            c.set_source_rgba(.95, .8, .55, 1 - u); c.arc(TX + d * (40 + 170 * u), CUT + 80 * u * u - 60 * u * ((i % 5) / 4), 6 + 3 * (i % 2), 0, 6.3); c.fill()
    if 44.55 < t < 45.4:
        u = (t - 44.55) / .85
        for j in range(18): c.set_source_rgba(.75, .8, .6, 1 - u); c.arc(TX + 300 + j * 210, GY - 60 - 400 * u * (1 + j % 3) + 600 * u * u, 22, 0, 6.3); c.fill()
def satellite(c, t):
    if not 27.6 < t < 30.2: return
    for dx, dy, sp in ((0, 0, 1.0), (-900, 500, .8), (700, -600, 1.15)): _sat(c, t, dx, dy, sp)
def _sat(c, t, dx, dy, sp):
    u = (t - 27.6) / 2.6 * sp; sx, sy = -1400 + 3300 * u + dx, -1500 - 300 * u + dy
    glow(c, sx, sy, 90, "#cfe0ff", .5)
    for d in (-1, 1):
        px0 = sx + (40 if d > 0 else -190); c.set_source_rgb(.2, .35, .75); c.rectangle(px0, sy - 32, 150, 64); c.fill()
        c.set_source_rgba(.75, .88, 1, .9); c.set_line_width(4)
        for k in range(1, 5): c.move_to(px0 + k * 30, sy - 32); c.line_to(px0 + k * 30, sy + 32); c.stroke()
        c.move_to(px0, sy); c.line_to(px0 + 150, sy); c.stroke()
    c.set_source_rgb(.85, .7, .3); c.rectangle(sx - 40, sy - 40, 80, 80); c.fill(); c.set_source_rgb(.9, .9, .95); c.arc(sx, sy - 52, 18, math.pi, 2 * math.pi); c.fill()
    for T in (28.4 + dx / 3000, 28.75 + dx / 3000, 29.1 + dx / 3000):
        k = 1 - abs(t - T) / .15
        if k > 0: glow(c, sx, sy, 160, "#ffffff", .8 * k)
def ring_star(c, t, v):
    if not 3.8 < t < 5.45: return
    x, y = STARPOS; k = back(cl((t - 3.85) / .2)); zr = 1 / v.z
    glow(c, x, y, 70 * zr, "#ffffff", .9); c.set_source_rgba(1, 1, 1, 1); c.arc(x, y, 8 * zr, 0, 6.3); c.fill()
    c.set_source_rgba(1, .82, .35, .95); c.set_line_width(5 * zr); c.arc(x, y, (48 + 6 * math.sin(t * 6)) * k * zr, 0, 6.3); c.stroke()
    if k > .01: c.set_source_rgba(1, .82, .35, .5 * k); c.set_line_width(3 * zr); c.arc(x, y, (80 + 10 * math.sin(t * 6)) * k * zr, 0, 6.3); c.stroke()   # a second pulse ring
def tree_tags(c, t, v):
    zr = 1 / v.z
    for kd, lab, ta in (("friend", "FRIEND", 39.3), ("ex", "EX", 40.25), ("teacher", "TEACHER", 41.2)):
        g = dict([g for g in GIANTS if g["k"] == kd][0]); g["x"] -= 250
        k = back(cl((t - ta) / .22)) * (1 - ease((t - {"friend": 40.15, "ex": 41.1, "teacher": 42.35}[kd]) / .15))
        if k > .01: c.save(); c.translate(g["x"], GY - 1150); c.scale(k * zr, k * zr); tag(c, 0, 0, lab, 1.0, 64, "#ffffff"); c.restore()
    if 19.0 < t < 21.0:
        k = back(cl((t - 19.1) / .25)) * (1 - ease((t - 20.8) / .2))
        if k > .01: c.save(); c.translate(1400, -3300); c.rotate(-.65); c.scale(k * zr, k * zr); tag(c, 0, 0, "OUR GALAXY", 1.0, 60, "#ffcf6a"); c.restore()

# ------------------------------------------------ everything the script says, inside the clearing
_CR = np.random.default_rng(99)
CROWD_FAR = [(x, far_ridge_y(x) + 6, _CR.uniform(0, 1)) for x in np.arange(-2600, 2600, 26)]
CROWD_MID = [(x, GY - 170 + _CR.uniform(-20, 20), _CR.uniform(0, 1)) for x in np.arange(-1700, 1700, 70) if abs(x) > 260]
CROWD_NEAR = [(-1150, MATE, "man", 21), (-620, EX, "mom", 7), (620, NEIGH, "man", 40), (1100, SCI2, "mom", 46)]
def person_sil(c, x, y, h, k, warm=.6):
    """A tiny distant person: head + body, lit warm from the front."""
    col = mix("#141a2c", "#e8b070", warm * .28)
    c.set_source_rgb(*col); c.arc(x, y - h * .86, h * .1, 0, 6.3); c.fill()
    c.move_to(x - h * .16, y - h * .72); c.line_to(x + h * .16, y - h * .72); c.line_to(x + h * .11, y - h * .3); c.line_to(x + h * .08, y); c.line_to(x - h * .08, y); c.line_to(x - h * .11, y - h * .3); c.close_path(); c.fill()
def crowd(c, t):
    """'...between everyone alive': people fill the clearing, the forest edge and the far hills."""
    if not 7.2 < t < 9.0: return
    fo = 1 - ease((t - 8.55) / .3)
    if fo < 1: c.push_group()
    for x, y, ph in CROWD_FAR:
        k = cl((t - 7.4 - ph * .6) / .15)
        if k > 0: person_sil(c, x, y, 95 * k, ph)
    for x, y, ph in CROWD_MID:
        k = cl((t - 7.5 - ph * .5) / .15)
        if k > 0: person_sil(c, x, y, 330 * k, ph, .9)
    acting.LIGHT = dict(x=HX, shade=.3, rim=(.62, .76, 1), rim_a=.4, rim_w=4)
    for i, (x, st, kind, sd) in enumerate(CROWD_NEAR):
        if t > 7.45 + i * .08: act(c, kind, st, x, GY, 1.0, t, "unsure" if i % 2 else "idle", POSE["IDLE"] if i % 2 else POSE["POCKET"], sd, look_at=(HX, 2200), face="right" if x < 0 else "left")
    acting.LIGHT = None
    if fo < 1: c.pop_group_to_source(); c.paint_with_alpha(max(0, fo))
def streetlight(c, t):
    """'Out here, with no streetlights': a lamp by the path switches off and the stars come out."""
    if not 14.9 < t < 18.4: return
    lx = -380; on = 1 - ease((t - 16.05) / .12) + .25 * max(0, math.sin((t - 15.9) * 60)) * (15.9 < t < 16.05)
    c.set_source_rgb(.18, .2, .24); c.rectangle(lx - 14, GY - 1250, 28, 1270); c.fill()
    c.set_line_width(14); c.set_source_rgb(.18, .2, .24); c.move_to(lx, GY - 1240); c.line_to(lx + 150, GY - 1270); c.stroke()
    poly(c, [(lx + 110, GY - 1290), (lx + 230, GY - 1290), (lx + 210, GY - 1250), (lx + 130, GY - 1250)], "#2a2e36", 3)
    if on > 0:
        g = cairo.LinearGradient(0, GY - 1250, 0, GY); g.add_color_stop_rgba(0, 1, .85, .5, .45 * on); g.add_color_stop_rgba(1, 1, .85, .5, .05 * on)
        c.set_source(g); c.move_to(lx + 130, GY - 1250); c.line_to(lx + 210, GY - 1250); c.line_to(lx + 520, GY); c.line_to(lx - 180, GY); c.close_path(); c.fill()
        glow(c, lx + 170, GY - 1255, 260, "#ffd58a", .8 * on)
SKYN = [(80, -300), (330, -520), (-180, -620), (520, -180), (-60, -40)]
def sky_count(c, t, v):
    """'count the stars': you count them one by one."""
    if not 11.3 < t < 12.75: return
    zr = 1 / v.z
    for i, (x, y) in enumerate(SKYN):
        k = back(cl((t - 11.45 - i * .2) / .15))
        if k > .01:
            glow(c, x, y, 40 * zr, "#ffffff", .7); c.set_source_rgba(1, .82, .35, .9); c.set_line_width(4 * zr); c.arc(x, y, 30 * zr * k, 0, 6.3); c.stroke()
            c.save(); c.translate(x + 50 * zr, y - 40 * zr); c.scale(k * zr, k * zr); outline_text(c, str(i + 1), 0, 0, 40, "#ffcf6a", 6); c.restore()
STN = 950
def station(c, t):
    """'scientists thought it was a tie': two scientists at a camp table with a balance scale; it slams down on 'three trillion'."""
    if not 24.6 < t < 33.6: return
    glow(c, STN, GY - 500, 700, "#ffd9a0", .28)
    poly(c, [(STN - 200, GY - 430), (STN + 200, GY - 430), (STN + 200, GY - 395), (STN - 200, GY - 395)], "#e8ecef", 4)
    for lx in (STN - 180, STN + 160): poly(c, [(lx, GY - 395), (lx + 20, GY - 395), (lx + 20, GY), (lx, GY)], "#9aa2aa", 3)
    poly(c, [(STN + 120, GY - 520), (STN + 190, GY - 520), (STN + 190, GY - 430), (STN + 120, GY - 430)], "#f4efe4", 3)          # little calendar
    poly(c, [(STN + 120, GY - 520), (STN + 190, GY - 520), (STN + 190, GY - 500), (STN + 120, GY - 500)], "#c0503a", 3)
    text(c, "2015" if t > 25.7 else "2014", STN + 155, GY - 455, 22, (.2, .18, .22))
    tl = 0.0 if t < 32.0 else -.42 * back(cl((t - 32.26) / .35))
    bx, by = STN - 30, GY - 640; ex, ey = 150 * math.cos(tl), 150 * math.sin(tl)
    c.set_source_rgb(.45, .48, .54); c.rectangle(bx - 6, by, 12, 210); c.fill(); c.set_line_width(10); c.set_line_cap(1)
    c.set_source_rgb(.55, .58, .64); c.move_to(bx - ex, by - ey); c.line_to(bx + ex, by + ey); c.stroke()
    for sgn in (-1, 1):
        px, py = bx + sgn * ex, by + sgn * ey; c.set_line_width(3); c.move_to(px, py); c.line_to(px - 45, py + 80); c.move_to(px, py); c.line_to(px + 45, py + 80); c.stroke()
        poly(c, [(px - 60, py + 80), (px + 60, py + 80), (px + 48, py + 92), (px - 48, py + 92)], "#9aa2aa", 3)
        if sgn < 0:
            for k in range(3 if t < 31.5 else 6): giant(c, px - 40 + k * (40 if t < 31.5 else 16), py + 80, 70, 16, H_("#2f6a48"), tiers=3)
        else:
            for k in range(3): star_icon(c, px - 32 + k * 32, py + 66, 13, 1.0)
    acting.LIGHT = dict(x=STN, shade=.22, rim=(1, .85, .6), rim_a=.4, rim_w=4)
    shocked = t > 32.3
    act(c, "mom", SCI2, STN - 330, GY, .95, t, "shocked" if shocked else "unsure", POSE["CHEEKS"] if shocked else (POSE["SHRUG2"] if t > 27.0 else POSE["NERVOUS"]), 46, face="right")
    act(c, "man", SCI, STN + 330, GY, 1.0, t, "shocked" if shocked else "idle", POSE["HANDS_UP"] if shocked else (POSE["SHRUG2"] if t > 27.0 else POSE["POINT_L"]), 45, face="left")
    acting.LIGHT = None
RANG_EXTRA = [(-3080, RANG2, 3, .9), (-2480, RANG3, 5, .72)]
def more_rangers(c, t):
    """'...and people counting by hand': rangers all through the forest."""
    if not 28.9 < t < 31.6: return
    for x, st, sd, sc in RANG_EXTRA:
        acting.LIGHT = dict(x=x + 300, shade=.25, rim=(.7, .85, 1), rim_a=.4, rim_w=4)
        act(c, "man", st, x, GY - 60, sc, t, "idle", RP, sd, face="right")
        acting.LIGHT = None
        hx0, hy0 = x + 28 * sc, GY - 60 - 735 * sc
        g = cairo.RadialGradient(hx0, hy0, 10, hx0 + 220, hy0 + 100, 360); g.add_color_stop_rgba(0, 1, .95, .8, .4); g.add_color_stop_rgba(1, 1, .95, .8, 0)
        c.set_source(g); c.move_to(hx0, hy0); c.line_to(hx0 + 440, hy0 - 100); c.line_to(hx0 + 440, hy0 + 300); c.close_path(); c.fill()
def people_of_yours(c, t):
    """'One for every friend, every ex and every teacher': the actual people, each by their tree."""
    if not 38.6 < t < 42.7: return
    acting.LIGHT = dict(x=3100, shade=.28, rim=(.62, .76, 1), rim_a=.45, rim_w=4)
    gx = {g["k"]: g["x"] for g in GIANTS}
    act(c, "man", MATE, gx["friend"] - 250, GY + 10, 1.0, t, "happy", POSE["WAVE_L"], 2)
    act(c, "mom", EX, gx["ex"] - 250, GY + 10, 1.0, t, "unsure", POSE["CROSS_LOW"] if "CROSS_LOW" in POSE else POSE["HIPS"], 7)
    act(c, "man", NEIGH, gx["teacher"] - 250, GY + 10, 1.0, t, "idle", POSE["POINT_UP"], 40)
    acting.LIGHT = None
FALL15 = None
def farmland(c, t, v):
    """'Since farming began': the far hills turn from forest into fields, with a farmhouse and a tractor."""
    if not 49.2 < t < 54.7: return
    x0, x1, _, _ = view_box(v)
    cols = ("#6a6a3a", "#5a6a3a", "#7a6a40", "#4f5f38", "#8a7a48")
    for i, xx in enumerate(range(-2600, 2600, 260)):
        k = cl((t - 49.25 - (xx + 2600) / 5200 * .9) / .25)
        if k <= 0: continue
        y0 = far_ridge_y(xx) + 8; y1 = far_ridge_y(xx + 260) + 8
        c.set_source_rgba(*mix(cols[i % 5], "#1b2440", .25), k); c.move_to(xx, y0); c.line_to(xx + 260, y1); c.line_to(xx + 260, y1 + 160); c.line_to(xx, y0 + 160); c.close_path(); c.fill()
        c.set_source_rgba(.85, .78, .55, .3 * k); c.set_line_width(4); c.move_to(xx + 130, (y0 + y1) / 2); c.line_to(xx + 130, (y0 + y1) / 2 + 150); c.stroke()
    for i, xx in enumerate(range(-2700, 2700, 300)):                                      # near fields where the forest stood
        k = cl((t - 49.25 - (xx + 2700) / 5400 * .9) / .25)
        if k <= 0: continue
        c.set_source_rgba(*mix(cols[(i * 2) % 5], "#1e3028", .15), k); c.rectangle(xx, GY - 330, 302, 300); c.fill()
        c.set_source_rgba(.12, .1, .08, .35 * k); c.set_line_width(5)
        for j in range(1, 6): c.move_to(xx, GY - 330 + j * 50); c.line_to(xx + 300, GY - 330 + j * 50); c.stroke()
        c.set_source_rgba(.75, .6, .4, .6 * k); c.set_line_width(8); c.move_to(xx, GY - 335); c.line_to(xx, GY - 30); c.stroke()
    k = cl((t - 49.8) / .3)
    if k > 0:
        bx_ = 500; poly(c, [(bx_, GY - 330), (bx_ + 420, GY - 330), (bx_ + 420, GY - 560), (bx_, GY - 560)], "#a8442e", 5)
        poly(c, [(bx_ - 30, GY - 560), (bx_ + 210, GY - 720), (bx_ + 450, GY - 560)], "#5a2e22", 5); poly(c, [(bx_ + 160, GY - 330), (bx_ + 260, GY - 330), (bx_ + 260, GY - 470), (bx_ + 160, GY - 470)], "#e9e2d0", 4)
        tx = -1500 + 900 * cl((t - 49.9) / 4.0); ty = GY - 340
        poly(c, [(tx, ty - 30), (tx + 200, ty - 30), (tx + 200, ty - 130), (tx + 60, ty - 130), (tx + 50, ty - 190), (tx + 140, ty - 190), (tx + 150, ty - 130)], "#c0402a", 4)
        c.set_source_rgb(.12, .12, .14); c.arc(tx + 40, ty - 25, 45, 0, 6.3); c.fill(); c.arc(tx + 170, ty - 18, 28, 0, 6.3); c.fill()
        fx, fy = 700, far_ridge_y(700) + 10
        poly(c, [(fx, fy), (fx + 130, fy), (fx + 130, fy - 80), (fx, fy - 80)], "#a8442e", 3); poly(c, [(fx - 12, fy - 80), (fx + 65, fy - 135), (fx + 142, fy - 80)], "#5a2e22", 3)
        tx = -900 + 160 * cl((t - 49.8) / 4.5); ty = far_ridge_y(tx) + 8
        poly(c, [(tx, ty - 12), (tx + 70, ty - 12), (tx + 70, ty - 50), (tx + 20, ty - 50)], "#c0402a", 3)
        c.set_source_rgb(.12, .12, .14); c.arc(tx + 14, ty - 10, 14, 0, 6.3); c.fill(); c.arc(tx + 58, ty - 8, 9, 0, 6.3); c.fill()

# ------------------------------------------------ camera: one continuous flight around the clearing
F1 = (60, 2310, .42)
CAMK = [(0, *F1), (2.0, 20, 2460, .66), (3.6, -30, 2440, .78), (4.1, 200, 2150, .4), (5.3, 230, 2180, .43),
        (6.3, 0, 2050, .32), (8.4, 20, 2080, .36), (9.2, 0, 2560, 1.0), (9.6, 20, 2540, 1.08), (10.1, 10, 2330, 1.75), (10.8, 30, 2300, 1.85),
        (12.3, 100, -400, .55), (13.1, -4200, 2050, .5), (15.0, -4380, 2080, .57),
        (15.55, 100, 2000, .62), (18.3, 220, 1900, .7), (19.2, 900, -2700, .45), (23.4, 1180, -2900, .56),
        (24.3, -60, 2580, .98), (25.0, -40, 2570, 1.02), (25.7, STN, 2480, .92), (27.8, STN + 40, 2470, .98), (28.5, 300, -1300, .6), (29.0, 540, -1380, .66),
        (29.9, RANGER_X - 620, 2420, .62), (30.4, RANGER_X - 650, 2410, .66), (31.3, STN, 2480, .9), (33.0, STN + 30, 2470, .96),
        (33.8, -60, 2580, .98), (35.5, 60, 2520, 1.1), (36.6, 0, 2000, .3), (38.6, 0, 2060, .36),
        (39.4, 2150, 2350, .62), (40.2, 2950, 2350, .62), (41.1, 3750, 2350, .62), (42.4, 3850, 2360, .64),
        (43.1, 5550, 2200, .55), (44.65, 5900, 2000, .42), (45.3, 3000, 1500, .3), (46.7, 2800, 1560, .34),
        (47.3, -3900, 1900, .29), (48.4, -4000, 1930, .31), (49.0, 0, 2320, 1.55), (49.9, 0, 1900, .3), (51.2, 0, 1960, .34),
        (51.9, 0, 2500, .95), (52.4, 0, 2480, 1.0), (53.2, 300, -1500, .45), (53.85, 0, 2000, .33), (54.6, 10, 2020, .34), (55.2, 20, 2060, .36), (55.9, *F1), (END, *F1)]
JUMPS = ()
def shake(t):
    k = 0.0
    for T, a in ((44.5, 10), (47.95, 7), (48.25, 7), (0.0, 0)):
        if 0 < t - T < .5: k = max(k, a * (1 - (t - T) / .5))
    return k
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        k = shake(t); return CC.View(x + 2 * math.sin(t * .9) + k * math.sin(t * 61), y + 2 * math.sin(t * 1.1) + k * math.cos(t * 53), max(.25, z), 0)
CAM = Cam()

def world(c, t, v):
    sky(c, v, t); hook_meteors(c, t); satellite(c, t); ring_star(c, t, v); sky_count(c, t, v)
    far_land(c, v, t); mid_trees(c, v, t); farmland(c, t, v); gold_trees(c, t)
    ground(c, v, t); giants(c, v, t); worker(c, t); ranger(c, t); more_rangers(c, t); station(c, t); people_of_yours(c, t); streetlight(c, t); crowd(c, t)
    x0, x1, _, _ = view_box(v)
    if x0 < HX + 600 and x1 > HX - 600: hero(c, t); guess_card(c, t); question(c, t)
    tree_tags(c, t, v)
def S_world(c, lt): v = CAM(lt); world(c, lt, v)

# ------------------------------------------------ UI
def question(c, t):
    if not 8.8 < t < 9.75: return
    k = back(cl((t - 8.85) / .2))
    if k > .01: c.save(); c.translate(HX + 300, HFY - 760); c.scale(k, k); outline_text(c, "?", 0, 0, 170, "#ff6a5a", 14); c.restore()
def guess_card(c, t):
    show = (9.75 < t < 10.84) or (33.3 < t < 35.5)
    if not show: return
    x, y = HX + 10, HFY - 990; k = back(cl((t - (9.75 if t < 20 else 33.3)) / .25))
    if k < .01: return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.set_source_rgba(0, 0, 0, .3); rr(c, -150, -66, 166, 82, 22); c.fill()
    rr(c, -160, -78, 156, 70, 22); c.set_source_rgb(.97, .95, .9); c.fill_preserve(); c.set_source_rgba(.17, .14, .19, 1); c.set_line_width(5); c.stroke()
    c.move_to(-18, 70); c.line_to(0, 104); c.line_to(20, 70); c.close_path(); c.set_source_rgb(.97, .95, .9); c.fill()
    if t > 34.3:
        text(c, "REAL ANSWER:", 0, -20, 32, (.25, .2, .25)); kk = max(.01, back(cl((t - 34.3) / .2))); c.save(); c.translate(0, 50); c.scale(kk, kk); text(c, "300+", 0, 0, 64, (.15, .55, .3)); c.restore(); c.restore(); return
    text(c, "MY GUESS:", 0, -20, 36, (.25, .2, .25)); text(c, "10" if t < 20 else "10", 0, 50, 64, (.15, .35, .6))
    lk = back(cl((t - 10.25) / .2)) if t < 20 else 1.0
    if lk > 0:
        lk = max(.01, lk); c.save(); c.translate(150, -70); c.scale(lk, lk); c.set_source_rgb(.95, .75, .25); rr(c, -34, -10, 34, 44, 8); c.fill()
        c.set_source_rgba(.4, .28, .08, 1); c.set_line_width(9); c.new_path(); c.arc(0, -10, 22, math.pi, 2 * math.pi); c.stroke(); c.arc(0, 16, 7, 0, 6.3); c.fill(); c.restore()
    if t > 33.6:
        xk = ease((t - 33.6) / .15); c.set_source_rgba(.9, .15, .12, xk); c.set_line_width(11); c.set_line_cap(1)
        c.move_to(-58, 4); c.line_to(58, 70); c.move_to(58, 4); c.line_to(-58, 70); c.stroke()
    c.restore()
def equation(c, t):
    if not 6.2 < t < 9.75: return
    a = ease((t - 6.25) / .2) * (1 - ease((t - 9.55) / .2))
    rr(c, 90, 180, 990, 330, 36); c.set_source_rgba(.04, .06, .15, .85 * a); c.fill()
    parts = [("ALL TREES", 6.1, "#ffcf6a"), ("÷ ALL PEOPLE", 7.68, "#ffffff"), ("= ?", 9.3, "#ff6a5a")]
    xs = (255, 610, 900)
    for (s, ta, col), x in zip(parts, xs):
        k = back(cl((t - ta) / .2))
        if k > .01: c.save(); c.translate(x, 268); c.scale(k, k); outline_text(c, s, 0, 0, 50, col, 7); c.restore()
def counter(c, t):
    s = None
    if 13.2 < t < 15.0: s = f"{0 if t < 13.2 else min(11, 1 + int((t - 13.2) / .13))}"
    elif 15.0 <= t < 18.3: n = int(11 + 2489 * ease((t - 15.7) / 2.0)); s = f"{n:,}"
    elif 21.15 < t < 23.5: n = int(400e9 * ease((t - 21.25) / 1.1)); s = f"{n:,}"
    elif 31.4 < t < 33.1: n = int(3e12 * ease((t - 31.45) / .8)); s = f"{n:,}"
    elif 44.8 < t < 46.8: n = int(15e9 * ease((t - 44.9) / .6)); s = f"{n:,}"
    elif 36.3 < t < 38.6: n = int(300 * ease((t - 36.35) / 1.6)); s = f"{n}" + ("+" if n >= 300 else "")
    if s is None: return
    lab = "STARS YOU CAN SEE" if t < 18.5 else ("STARS IN OUR GALAXY" if t < 24 else ("TREES ON EARTH" if t < 34 else ("YOUR SHARE" if t < 39 else "TREES CUT EVERY YEAR")))
    y = 300; rr(c, 110, y - 120, 970, y + 90, 36); c.set_source_rgba(.04, .06, .15, .88); c.fill()
    text(c, lab, 540, y - 58, 46, (1, 1, 1)); outline_text(c, s, 540, y + 50, 104 if len(s) < 8 else (84 if len(s) < 14 else 64), "#ffcf6a", 11)
def scale_card(c, t):
    if not ((25.3 < t < 27.85) or (31.45 < t < 33.1)): return
    a = ease((t - (25.3 if t < 30 else 31.45)) / .2)
    y0 = 430 if t > 30 else 200
    rr(c, 240, y0, 840, y0 + 300, 36); c.set_source_rgba(.04, .06, .15, .85 * a); c.fill()
    tl = 0.0 if t < 30 else -.4 * back(cl((t - 32.26) / .35))
    bx, by = 540, y0 + 130; ex, ey = 210 * math.cos(tl), 210 * math.sin(tl)
    c.set_source_rgba(.75, .78, .85, a); c.rectangle(bx - 7, by, 14, 130); c.fill()
    c.set_line_width(12); c.set_line_cap(1); c.move_to(bx - ex, by - ey); c.line_to(bx + ex, by + ey); c.stroke()
    for sgn in (-1, 1):
        px, py = bx + sgn * ex, by + sgn * ey; c.set_source_rgba(.75, .78, .85, a); c.set_line_width(4); c.move_to(px, py); c.line_to(px - 50, py + 60); c.move_to(px, py); c.line_to(px + 50, py + 60); c.stroke()
        c.move_to(px - 70, py + 60); c.line_to(px + 70, py + 60); c.set_line_width(8); c.stroke()
        if sgn < 0:
            for k in range(3): Q_pine_icon(c, px - 40 + k * 40, py + 56)
        else:
            for k in range(3): star_icon(c, px - 40 + k * 40, py + 36, 16, 1.0)
    if t < 30: text(c, "A TIE?", 540, y0 + 56, 48, (1, 1, 1))
    else: text(c, "TREES WIN" if t > 32.3 else "...", 540, y0 + 56, 48, (1, .85, .4))
def Q_pine_icon(c, x, y):
    c.set_source_rgb(.3, .65, .45); c.move_to(x - 16, y); c.line_to(x + 16, y); c.line_to(x, y - 44); c.close_path(); c.fill()
def labels(c, t):
    if 47.0 < t < 49.1: tag(c, 540, 330, "2 OF YOURS" if t < 47.85 else "EVERY YEAR", 1.0, 66, "#ffcf6a")
    if 51.4 < t < 52.5: tag(c, 540, 600, "ALMOST HALF GONE", cl((t - 51.45) / .2), 62, "#ffcf6a")
def tree_bar(c, t):
    if not 49.4 < t < 52.5: return
    k = ease((t - 49.4) / .25); u = 1 - .46 * ease((t - 50.4) / 1.6)
    rr(c, 110, 380, 970, 540, 36); c.set_source_rgba(.04, .06, .15, .88 * k); c.fill()
    text(c, "TREES ON EARTH", 540, 435, 46, (1, 1, 1))
    rr(c, 150, 460, 930, 510, 25); c.set_source_rgba(.2, .22, .3, k); c.fill()
    rr(c, 150, 460, 150 + 780 * u, 510, 25); c.set_source_rgba(.35, .75, .45, k); c.fill()
    text(c, f"{int(round(u * 100))}%", 150 + 780 * u - 60, 500, 40, (1, 1, 1))
_G = np.random.default_rng(4)
GARMS = [(th, a, _G.normal(0, 9)) for a in (0, math.pi) for th in np.linspace(.3, 4.6 * math.pi / 2.2, 140)]
def galaxy_inset(c, t):
    """'Up to four hundred billion stars': our galaxy from outside, and where we are in it."""
    if not 20.9 < t < 23.45: return
    a = ease((t - 21.0) / .3) * (1 - ease((t - 23.2) / .25)); cx, cy, R = 540, 820, 270
    c.save(); c.arc(cx, cy, R, 0, 6.3); c.clip(); c.set_source_rgba(.02, .02, .06, .92 * a); c.paint()
    glow(c, cx, cy, 180, "#9aa8ff", .35 * a)
    for th, ar, jit in GARMS:
        r = 14 + 26 * th; px, py = cx + r * math.cos(th + ar) + jit, cy + r * math.sin(th + ar) * .6 + jit * .6
        c.set_source_rgba(.85, .9, 1, .55 * a); c.arc(px, py, 3.2, 0, 6.3); c.fill()
    glow(c, cx, cy, 70, "#ffe2b0", .9 * a); c.restore()
    c.set_source_rgba(1, 1, 1, .6 * a); c.set_line_width(4); c.arc(cx, cy, R, 0, 6.3); c.stroke()
    yx, yy = cx + 150, cy + 40; c.set_source_rgba(1, .82, .35, a); c.set_line_width(5); c.arc(yx, yy, 22 + 4 * math.sin(t * 6), 0, 6.3); c.stroke()
    tag(c, yx - 10, yy + 70, "YOU ARE HERE", a, 40, "#ffcf6a")
def year_flip(c, t):
    if not 47.85 < t < 48.8: return
    k = ease((t - 47.85) / .12); yr = "2027" if t < 48.3 else "2028"
    rr(c, 400, 1580, 680, 1700, 24); c.set_source_rgba(.97, .95, .9, k); c.fill(); text(c, yr, 540, 1665, 64, (.2, .18, .22))
def U_world(c, t):
    equation(c, t); counter(c, t); labels(c, t); tree_bar(c, t); galaxy_inset(c, t); year_flip(c, t)
def title(c):
    rr(c, 60, 60, 1020, 300, 36); c.set_source_rgba(.04, .06, .15, .6); c.fill()
    c.select_font_face("Poppins", 0, 1); c.set_font_size(98); w1 = c.text_extents("7x ")[4]; w2 = c.text_extents("MORE TREES")[4]; x0 = 540 - (w1 + w2) / 2
    outline_text(c, "7x", x0 + c.text_extents("7x")[4] / 2, 172, 98, "#ff5a4a", 12); outline_text(c, "MORE TREES", x0 + w1 + w2 / 2, 172, 98, "#ffcf6a", 12)
    outline_text(c, "ON EARTH THAN STARS IN OUR GALAXY", 540, 258, 44, "#ffffff", 8)

# ------------------------------------------------ captions
PHRASES = ["There are more trees", "on Earth than stars", "in our entire galaxy.", "At least", "seven times more.", "Now, if every tree", "was shared out", "between everyone alive...",
           "how many", "would you get?", "Guess.", "Lock it in.", "Now look up", "and count the stars.", "Near a city,", "you'd struggle", "to reach twelve.", "Out here,",
           "with no streetlights,", "it's about", "twenty-five hundred.", "And that pale band", "across the sky", "is our galaxy.", "Up to", "four hundred billion stars.",
           "So how do", "trees win?", "Until twenty fifteen,", "scientists thought", "it was a tie.", "Then satellites", "and people", "counting by hand", "found the real number.",
           "About three trillion.", "Shared out,", "that's over", "three hundred each.", "Look around.", "Every tree", "you can see", "is roughly", "your share.", "One for every friend,",
           "every ex", "and every teacher", "you've ever had.", "And someone's", "chopping it down.", "We cut down", "about fifteen billion", "trees a year.", "That's two of yours.",
           "Every single year.", "Since farming began,", "Earth has lost", "almost half its trees.", "The stars", "aren't going anywhere.", "The trees are.", "But for now,", "it's still true..."]
import re as _re
def _n(ph): return sum(len([p for p in _re.split(r"(?<=[A-Za-z])-(?=[A-Za-z])", w) if _re.sub(r"[^A-Za-z']", "", p)]) for w in ph.split())
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = _n(ph); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def caption(c, t):
    c.save(); r = karaoke(c, t, WORDS, CAP, END, y=1420, maxw=740); c.restore(); return r

TITLE_UNTIL = 2.0
SH = [(0.0, "world", S_world, None), (END - .35, "loop", None, None)]
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z; sv = abs(b.y - a.y) * b.z
        if sp > 40: img = cv2.blur(img, (int(min(16, sp * .15)) | 1, 1))
        if sv > 40: img = cv2.blur(img, (1, int(min(9, sv * .08)) | 1))
    img = Q.grade(np.ascontiguousarray(img), 0.0)
    if t < END - .35:
        for T in (4.12, 10.2, 32.26, 44.5): img = punch(img, t, T)
    img = np.ascontiguousarray(img)
    if t < END - .35:
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        U_world(c, t)
        if t >= TITLE_UNTIL: caption(c, t)
        s.flush()
    return img

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * CC.FPS))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/tr2.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "trees2", "/home/claude/trees2_v.mp4", only)
