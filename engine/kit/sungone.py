"""What If the Sun Disappeared Right Now? Reuses moonv.py's helpers, camera and captions.
python3 sungone.py still t.. | sheet out.png | sfx out.wav | f0 f1 out.mp4"""
import sys, math, random, subprocess, json
sys.path.insert(0, "/home/claude/kit")
import moonv as M
from moonv import *
OUT = "/home/claude/sungone"; END = 43.76; FPS = 30
BLACK = ((0, "#02030a"), (.55, "#070a1c"), (1, "#101736"))

def sun(c, x, y, r, a=1.0, face=None, rays=0.0, t=0):
    c.save(); c.push_group(); g = cairo.RadialGradient(x, y, r * .9, x, y, r * 2.3); g.add_color_stop_rgba(0, 1, .8, .3, .6); g.add_color_stop_rgba(1, 1, .8, .3, 0); c.set_source(g); c.arc(x, y, r * 2.3, 0, 6.3); c.fill()
    Art(c, 7, OLC).ell(x, y, r, r, H_("#ffc93c")); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
def clock(c, secs, y=700, size=170, col="#ffd23f", k=1.0):
    secs = max(0, secs); tag(c, f"{int(secs // 60)}:{int(secs % 60):02d}", 540, y, size, k, col, "#0e1436")
def cast(c, x, fy, sc, pose, skew=-1.0, flat=.5, a=.28):
    """Sun shadow: the character squashed flat on the ground, pure black, see-through."""
    c.save(); c.push_group()
    def d(k): k.translate(x, fy); k.transform(cairo.Matrix(1, 0, skew, flat * -1, 0, 0)); person(k, "kid", ME, 0, 0, sc, "idle", "front", pose)
    lit(c, d, (0, 0, 0)); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
def street(c, t, mode="sun", snow=0.0, st=0.0):
    """mode: sun (day) | black (black sky, street still lit = the hook) | dark (night, lamps on)"""
    if mode == "sun": sky(c, (0, "#5fb8f5"), (1, "#cdeeff"), y1=1430)
    else: sky(c, *BLACK, y1=1430); stars(c, st, 0)
    dk = mode == "dark"
    def town(k):
        P.house(k, 205, 1440, 1.02, "#e2734a", night=dk, lights=(True, False, True)); P.house(k, 875, 1440, 1.02, "#8b6cff", night=dk, lights=(False, True, True))
        P.bush(k, 470, 1440, .9); P.bush(k, 620, 1440, .9); P.road(k, -150, W + 150, 1430, 1.5)
        if snow > 0:
            A = Art(k, 7, OLC); k.set_source_rgb(.95, .98, 1); k.rectangle(-200, 1430 - 16 * snow, W + 400, 700); k.fill()
            for hx in (205, 875):
                top = 1440 - 408; w2 = 235
                A.shape(lambda q, hx=hx: (q.move_to(hx - w2, top + 6), q.line_to(hx, top - 188), q.line_to(hx + w2, top + 6), q.curve_to(hx + w2 - 40, top - 12, hx + 60, top - 110, hx, top - 130), q.curve_to(hx - 60, top - 110, hx - w2 + 40, top - 12, hx - w2, top + 6)), (.97, .99, 1))
            for bx in (470, 620): A.ell(bx, 1372, 74, 34, (.97, .99, 1))
    if dk: lit(c, town, (.62, .46, .44))
    else: town(c)
    if dk:
        for x, y in ((205 - 107, 1440 - 310), (205 - 107, 1440 - 100), (875 + 107, 1440 - 310), (875 - 107, 1440 - 100)):   # warm windows
            g = cairo.RadialGradient(x, y, 10, x, y, 150); g.add_color_stop_rgba(0, 1, .8, .4, .5); g.add_color_stop_rgba(1, 1, .8, .4, 0); c.set_source(g); c.arc(x, y, 150, 0, 6.3); c.fill()
def snowfall(c, t, n=90, seed=5, sp=1.0, a=1.0):
    r = random.Random(seed)
    for i in range(n): x, v, p, q = r.random() * W, r.uniform(120, 300) * sp, r.random() * 2000, r.uniform(4, 11); c.arc(x + 24 * math.sin(t * 1.3 + i), (p + v * t) % 2000 - 40, q, 0, 6.3); c.set_source_rgba(1, 1, 1, a * .9); c.fill()
def thermo(c, x, y, s, lvl):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC); col = H_("#ff5a4f") if lvl > .42 else H_("#4aa8ff")
    rrect(c, -34, -260, 34, 60, 34); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(8); c.stroke(); A.ell(0, 90, 62, 62, col)
    c.rectangle(-15, 60 - 290 * lvl, 30, 290 * lvl + 10); c.set_source_rgb(*col); c.fill()
    for i in range(6): c.rectangle(6 if i % 2 else -2, -220 + i * 46, 26, 6); c.set_source_rgb(*OLC); c.fill()
    c.restore()
def icicles(c, x0, x1, y, L, seed=2, n=9):
    r = random.Random(seed)
    for i in range(n):
        x = x0 + (i + .5) * (x1 - x0) / n; h = L * r.uniform(.45, 1); w = (x1 - x0) / n * .46
        if h < 3: continue
        c.move_to(x - w, y); c.line_to(x + w, y); c.line_to(x, y + h); c.close_path(); c.set_source_rgba(.78, .93, 1, .95); c.fill_preserve(); c.set_source_rgba(.35, .55, .8, .9); c.set_line_width(3); c.stroke()
def frost(c, k):
    if k <= 0: return
    for x0, y0 in ((0, 0), (W, 0), (0, H), (W, H)):
        g = cairo.RadialGradient(x0, y0, 80, x0, y0, 780 * k + 81); g.add_color_stop_rgba(0, .8, .93, 1, .75 * k); g.add_color_stop_rgba(1, .8, .93, 1, 0); c.set_source(g); c.paint()
    r = random.Random(8); c.set_line_cap(1)
    for i in range(34):
        cx, cy = r.choice(((0, 0), (W, 0), (0, H), (W, H))); a = r.uniform(0, 1.57) + {(0, 0): 0, (W, 0): 1.57, (W, H): 3.14, (0, H): 4.71}[(cx, cy)]; L = r.uniform(220, 620) * k
        c.set_source_rgba(1, 1, 1, .55 * k); c.set_line_width(4); ex, ey = cx + L * math.cos(a), cy + L * math.sin(a); c.move_to(cx, cy); c.line_to(ex, ey)
        for q in (.45, .65, .82):
            for sg in (-.8, .8): px, py = cx + (ex - cx) * q, cy + (ey - cy) * q; c.move_to(px, py); c.line_to(px + 70 * k * math.cos(a + sg), py + 70 * k * math.sin(a + sg))
        c.stroke()
def fish(c, x, y, s, col, t, f=1):
    c.save(); c.translate(x, y + 8 * math.sin(t * 2 + x)); c.scale(s * f, s); A = Art(c, 7, OLC); w = 12 * math.sin(t * 8)
    A.poly([(-60, 0), (-125, -46 + w), (-125, 46 + w)], dark(H_(col), .8)); A.ell(0, 0, 82, 50, H_(col)); A.ell(40, -10, 15, 17, (1, 1, 1)); A.ell(44, -8, 7, 9, OLC, ol=False); c.restore()
def orbit(c, cx, cy, R, a=.5, w=7): c.save(); c.translate(cx, cy); c.scale(1, .62); c.arc(0, 0, R, 0, 6.3); c.restore(); c.set_dash([30, 24]); c.set_line_width(w); c.set_source_rgba(1, 1, 1, a); c.stroke(); c.set_dash([])
def opos(cx, cy, R, a): return cx + R * math.cos(a), cy + R * .62 * math.sin(a)
def space(c, a=.4): sky(c, (0, "#04061a"), (1, "#141f56")); stars(c, a, 0)

# ---------- shots ----------
P0 = dict(L=(20, 10, False), R=(20, 10, False))
def S_hook(c, lt, k):                    # The sun just went out. You won't notice for eight minutes.
    street(c, lt, "black"); e = cl(.62 + lt / .9)
    if e < 1: sun(c, 540, 270, 120 * (1 - e) + 1, .9 * (1 - e))
    ghost(c, 540, 270, 120, 1, lt * .15); cast(c, 540, 1580, .9, P0, -.3); jake(c, 540, 1580, .9, lt, "unsure", **P0)
def title(c): outline_text(c, "8 MINUTES", 540, 640, 168, "#ffffff", 20)
def S_beam(c, lt, k):                    # Right now, sunlight that left the sun eight minutes ago
    space(c); ghost(c, 250, 800, 130, 1, lt * .15); x0, y0, x1, y1 = 250, 800, 800, 1400; tail = .12 + .62 * ease(k)
    ux, uy = x1 - x0, y1 - y0; n = math.hypot(ux, uy); nx, ny = -uy / n, ux / n; px, py = x0 + ux * tail, y0 + uy * tail
    c.move_to(px + nx * 100, py + ny * 100); c.line_to(x1 + nx * 130, y1 + ny * 130); c.line_to(x1 - nx * 130, y1 - ny * 130); c.line_to(px - nx * 100, py - ny * 100); c.close_path()
    g = cairo.LinearGradient(px, py, x1, y1); g.add_color_stop_rgba(0, 1, .85, .35, .95); g.add_color_stop_rgba(1, 1, .85, .35, .55); c.set_source(g); c.fill()
    for i in range(9):
        q = ((i / 9 + lt * .35) % 1); q = tail + (1 - tail) * q; o = ((i * 37) % 160) - 80; c.set_source_rgba(1, 1, .85, .9); c.set_line_width(7); c.set_line_cap(1); ax, ay = x0 + ux * q + nx * o, y0 + uy * q + ny * o; c.move_to(ax, ay); c.line_to(ax + ux / n * 46, ay + uy / n * 46); c.stroke()
    earth(c, x1, y1, 165, lt, 23, False)
def S_fine(c, lt, k):                    # is still landing on your street. Everything looks fine.
    street(c, lt, "sun"); sun(c, 850, 745, 85); p = dict(L=(42, -55, False), R=(128, 165, False)); cast(c, 540, 1580, .9, p, .9); jake(c, 540, 1580, .9, lt, "happy", wave=7, **p)
def S_sunset(c, lt, k):                  # Sunsets still work.
    sky(c, (0, "#5b3f9e"), (.45, "#ff7a6b"), (1, "#ffcf6b"), y1=1300); sun(c, 540, 1130 + 40 * k, 190)
    c.rectangle(-100, 1270, W + 200, 900); c.set_source(lin(1270, 1900, (0, "#e8735f"), (.5, "#6a3f94"), (1, "#2f2767"))); c.fill()
    for i in range(12): w = 330 - i * 20 + 30 * math.sin(lt * 3 + i); c.rectangle(540 - w / 2 + 10 * math.sin(lt * 2 + i * 2), 1292 + i * 40, w, 13); c.set_source_rgba(1, .86, .5, .75 - i * .05); c.fill()
def S_shadow(c, lt, k):                  # Shadows still work.
    sky(c, (0, "#5fb8f5"), (1, "#cdeeff"), y1=1100); c.rectangle(-100, 1120, W + 200, 1000); c.set_source_rgb(*H_("#e9d9b4")); c.fill(); sun(c, 230, 720, 85)
    a = 10 * math.sin(lt * 9); p = dict(L=(20, 10, False), R=(140 + a, 170 + a, False)); cast(c, 420, 1400, .9, p, -.85, .68, .42); jake(c, 420, 1400, .9, lt, "happy", **p)
def S_out(c, lt, k):                     # Then the clock runs out.
    on = lt < 1.26; street(c, lt, "sun" if on else "dark")
    if on: sun(c, 540, 270, 85); cast(c, 540, 1580, .9, P0, -.3)
    (jake if on else njake)(c, 540, 1580, .9, lt, "unsure" if on else "shocked", **P0); clock(c, 3 - lt / 1.26 * 3 + (.99 if on else 0), 700, 190, "#ffd23f" if on else "#ff5a4f")
def S_part(c, lt, k):                    # And here's the part nobody expects.   (torch in the dark)
    sky(c, *BLACK); stars(c, .55, 6 * lt); g = cairo.RadialGradient(540, 1250, 60, 540, 1250, 620); g.add_color_stop_rgba(0, 1, .85, .5, .5); g.add_color_stop_rgba(1, 1, .85, .5, 0); c.set_source(g); c.paint()
    lit(c, lambda q: jake(q, 540, 2060, 1.45, lt, "unsure", L=(42, -55, False), R=(42, -55, False)), (.82, .9, .98))
def S_orbit(c, lt, k):                   # Earth keeps orbiting.
    space(c); orbit(c, 540, 1130, 390); ghost(c, 540, 1130, 100, 1, lt * .15); x, y = opos(540, 1130, 390, 2.5 - lt * 1.5); earth(c, x, y, 92, lt, 23, False); tag(c, "STILL ORBITING", 540, 1600, 84, lt - .1, "#ffd23f", "#0e1436")
def S_gravity(c, lt, k):                 # Gravity travels at the same speed as light.
    space(c, .3); e = .04 + .92 * k
    for i, (y, s, col) in enumerate(((860, "LIGHT", "#ffd23f"), (1300, "GRAVITY", "#8f7bff"))):
        x = 130 + 620 * e; c.set_line_cap(1); c.set_line_width(26); c.set_source_rgba(1, 1, 1, .12); c.move_to(130, y); c.line_to(780, y); c.stroke()
        g = cairo.LinearGradient(130, 0, x, 0); g.add_color_stop_rgba(0, *H_(col), .1); g.add_color_stop_rgba(1, *H_(col), 1); c.set_source(g); c.move_to(130, y); c.line_to(x, y); c.stroke()
        if i:
            c.set_line_width(12); c.set_source_rgb(*H_(col))
            for j in range(3): c.arc(x - 50 - j * 34, y, 62 - j * 8, -.9, .9); c.stroke()
        Art(c, 7, OLC).ell(x, y, 36, 36, H_(col)); earth(c, 900, y, 98, lt, 23, False); outline_text(c, s, 330, y - 110, 78, col, 14)
def S_held(c, lt, k):                    # So for eight minutes, we're still held in place.
    space(c); orbit(c, 230, 1130, 620, .35); ghost(c, 230, 1130, 130, 1, lt * .15); a = .34 - lt * .13; x, y = opos(230, 1130, 560, a)
    for j in range(9):
        q = (j + (1 - (lt * 1.2) % 1)) / 9; Art(c, 5, OLC).ell(230 + (x - 230) * (.26 + .5 * q), 1130 + (y - 1130) * (.26 + .5 * q), 17, 17, H_("#8f7bff"))
    earth(c, x, y, 165, lt, 23, False, "happy")
def S_fly(c, lt, k):                     # Then the sun's pull stops... and we fly off in a straight line.
    space(c); cut = 1.40; cx, cy, R = 400, 1250, 330; orbit(c, cx, cy, R, .5 if lt < cut else .28); ghost(c, cx, cy, 95, 1, lt * .15); a1 = .12; w = .75
    a = a1 + (cut - min(lt, cut)) * w; x, y = opos(cx, cy, R, a); tx, ty = R * math.sin(a1), -R * .62 * math.cos(a1); n = math.hypot(tx, ty); tx, ty = tx / n, ty / n
    if lt < cut:
        for j in range(7): q = (j + .5) / 7; Art(c, 5, OLC).ell(cx + (x - cx) * (.3 + .45 * q), cy + (y - cy) * (.3 + .45 * q), 13, 13, H_("#8f7bff"))
    else:
        f = lt - cut; d = 95 * f + 70 * max(0, f - .6) ** 2
        for j in range(7):
            q = (j + .5) / 7; c.arc(cx + (x - cx) * (.3 + .45 * q) + (j - 3) * 34 * f, cy + (y - cy) * (.3 + .45 * q) + 240 * f * f + (j % 3) * 22 * f, 13, 0, 6.3); c.set_source_rgba(*H_("#8f7bff"), cl(1 - f * 1.1)); c.fill()
        x2, y2 = x + tx * d, y + ty * d; arrow(c, x, y, x + tx * (d + 190), y + ty * (d + 190), .95, 14); x, y = x2, y2
    earth(c, x, y, 100, lt, 23, False, None if lt < cut else "dizzy")
def S_day(c, lt, k):                     # Day one, the sky is black but the ground still holds its heat.
    street(c, lt, "dark", 0, .75); c.set_line_cap(1)
    hk = cl((lt - 1.6) / .5)
    for i in range(7):
        x = 110 + i * 145; ph = (lt * .5 + i * .31) % 1; c.new_path(); c.set_source_rgba(1, .5, .25, .85 * hk * math.sin(ph * 3.14)); c.set_line_width(13)
        for j in range(24): yy = 1660 - ph * 150 - j * 5.4; c.line_to(x + 16 * math.sin(j * .42 + lt * 3), yy)
        c.stroke()
    njake(c, 540, 1580, .9, lt, "unsure", L=(30, 128, False), R=(30, 128, False)); tag(c, "DAY ONE", 540, 690, 128, lt + .3, "#ffd23f", "#0e1436")
def S_week(c, lt, k):                    # Week one, most of the planet drops below freezing.
    street(c, lt, "dark", 1.0); lit(c, lambda q: jake(q, 430, 1600, .9, lt, "scared", L=(35, -83, True), R=(35, -83, True), shake=5), (1.0, .84, .78)); snowfall(c, lt); thermo(c, 800, 1480, 1.15, .92 - .68 * ease(cl(lt / 2.1))); tag(c, "WEEK ONE", 540, 690, 128, lt + .3, "#ffffff", "#1f4fa0")
def S_month(c, lt, k):                   # Month one, the oceans start freezing from the top down.
    sky(c, *BLACK, y1=980); c.save(); c.rectangle(-100, -100, W + 200, 1036); c.clip(); stars(c, .7, 0); c.restore(); c.rectangle(-100, 960, W + 200, 1200); c.set_source(lin(960, 1920, (0, "#2a6fc2"), (1, "#0a1f4d"))); c.fill()
    d = 50 + 210 * ease(cl(lt / 2.7)); A = Art(c, 8, OLC); pts = [(-60, 930), (W + 60, 930)] + [(W + 60 - i * 120, 960 + d + (26 if i % 2 else -18)) for i in range(11)]
    A.poly(pts, H_("#d3efff")); c.set_source_rgb(1, 1, 1); c.rectangle(-100, 934, W + 200, 30); c.fill()
    c.set_source_rgba(.45, .7, .9, .7); c.set_line_width(5)
    for x in (180, 520, 860): c.move_to(x, 964); c.line_to(x + 30, 964 + d * .35); c.line_to(x - 10, 964 + d * .65); c.stroke()
    fish(c, 280 + 50 * lt, 1450, 1.1, "#ff8a3c", lt); fish(c, 820 - 40 * lt, 1610, .85, "#ffd23f", lt, -1); arrow(c, 900, 960 + d + 60, 900, 960 + d + 150, .95, 18, (1, 1, 1)); tag(c, "MONTH ONE", 540, 690, 122, lt + .3, "#ffffff", "#1f4fa0")
def S_year(c, lt, k):                    # Year one, it's cold enough to freeze your breath mid-air.
    sky(c, (0, "#030512"), (1, "#17305f")); stars(c, .6, 0); lit(c, lambda q: jake(q, 400, 2080, 1.4, lt, "scared", L=(35, -83, True), R=(35, -83, True), shake=4), (1.05, .86, .8))
    fz = cl((lt - 1.45) / .5); r = random.Random(6); e = ease(cl((lt - .7) / .9))
    for i in range(16):
        q = i / 15; x = 570 + 370 * q * e * (.8 + .2 * r.random()); y = 1345 - 220 * q * e + r.uniform(-110, 110) * q * e; R = (26 + 34 * q + 34 * r.random()) * e
        if e <= 0: continue
        fall = max(0, lt - 2.1 - .04 * i); y += 520 * fall * fall
        if fz < .5: c.arc(x, y, R * (1 - fz), 0, 6.3); c.set_source_rgba(.9, .96, 1, .42); c.fill()
        else:
            s = R * .75 * back(cl((fz - .5) / .5)); c.save(); c.translate(x, y); c.rotate(i + lt * .4); c.set_line_cap(1); c.set_line_width(7); c.set_source_rgb(.85, .96, 1)
            for m in range(6):
                c.rotate(math.pi / 3); c.move_to(0, 0); c.line_to(s, 0); c.move_to(s * .6, 0); c.line_to(s * .85, s * .25); c.move_to(s * .6, 0); c.line_to(s * .85, -s * .25)
            c.stroke(); c.restore()
    frost(c, .35 * k); tag(c, "YEAR ONE", 540, 690, 128, lt + .3, "#ffffff", "#1f4fa0")
def S_lamp(c, lt, k):                    # We don't die from the dark. We die from the cold.
    sky(c, (0, "#010207"), (1, "#060a1c")); c.rectangle(-100, 1600, W + 200, 600); c.set_source_rgb(*H_("#d6e6f5")); c.paint_with_alpha(0); c.set_source(lin(1600, 1900, (0, "#33456b"), (1, "#0c1430"))); c.rectangle(-100, 1600, W + 200, 600); c.fill()
    cold = ease(cl((lt - 1.35) / .8)); w = (1 - .25 * cold, .78 + .1 * cold, .38 + .57 * cold)
    g = cairo.LinearGradient(0, 800, 0, 1640); g.add_color_stop_rgba(0, *w, .75); g.add_color_stop_rgba(1, *w, .1); c.move_to(452, 790); c.line_to(628, 790); c.line_to(860, 1640); c.line_to(220, 1640); c.close_path(); c.set_source(g); c.fill()
    c.save(); c.translate(540, 1645); c.scale(1, .14); g = cairo.RadialGradient(0, 0, 20, 0, 0, 340); g.add_color_stop_rgba(0, *w, .9); g.add_color_stop_rgba(1, *w, 0); c.set_source(g); c.arc(0, 0, 340, 0, 6.3); c.fill(); c.restore()
    A = Art(c, 8, OLC); A.limb([(820, 1700), (820, 720), (760, 640), (560, 640)], 30, H_("#56617f")); A.poly([(470, 690), (610, 690), (670, 780), (410, 780)], H_("#56617f")); A.poly([(430, 780), (650, 780), (640, 806), (440, 806)], w)
    if cold > 0: icicles(c, 415, 665, 806, 130 * cold); icicles(c, 590, 750, 656, 80 * cold, 5, 5); A.poly([(470, 690), (610, 690), (640, 730), (440, 730)], (.95, .98, 1)); snowfall(c, lt, 40, 9, .8, cold)
    frost(c, .75 * cold)
def S_ask(c, lt, k):                     # So... eight minutes. What would you do with yours?
    street(c, lt, "black"); ghost(c, 540, 270, 120, 1, lt * .15); cast(c, 540, 1580, .9, P0, -.3); jake(c, 540, 1580, .9, lt, "unsure", **P0); clock(c, 480 - max(0, lt - .5), 690, 190, "#ffffff", 1)

SHOTS = [(0, S_hook, "push"), (2.76, S_beam, "pull"), (5.72, S_fine, "push"), (8.36, S_sunset, "pull"), (9.57, S_shadow, "push"), (10.67, S_out, "hold"), (12.26, S_part, "push"), (14.31, S_orbit, "pull"),
         (15.57, S_gravity, "push"), (18.13, S_held, "pan_l"), (21.07, S_fly, "pull"), (25.46, S_day, "push"), (29.16, S_week, "pull"), (32.13, S_month, "push"), (35.19, S_year, "pull"), (38.39, S_lamp, "push"), (41.14, S_ask, "pull")]
WORDS = json.load(open(OUT + "/words.json"))
CAP = [(11, 12), (13, 15), (16, 17), (18, 20), (21, 23), (24, 26), (27, 29), (30, 32), (33, 35), (36, 38), (39, 40), (41, 44), (45, 46), (47, 49), (50, 51), (52, 55), (56, 57), (58, 61), (62, 64), (65, 66),
       (67, 69), (70, 71), (72, 75), (76, 79), (80, 80), (82, 85), (86, 88), (89, 92), (93, 93), (95, 98), (99, 101), (102, 102), (104, 105), (106, 107), (108, 111), (112, 112), (114, 116), (117, 118), (119, 121),
       (123, 125), (126, 128), (129, 130), (131, 133), (134, 134), (135, 136), (137, 139), (140, 142)]
SKIP = {80, 93, 102, 112}                # "Day one," etc: the big card says it, so no caption
WORDS[121][0] = "mid-air."
_cap = M.caption
def caption(c, t):
    for i, (a, b) in enumerate(CAP):
        t1 = WORDS[CAP[i + 1][0]][1] - .04 if i + 1 < len(CAP) else END
        if WORDS[a][1] - .04 <= t < t1 and a in SKIP: return
    _cap(c, t)
M.WORDS, M.CAP, M.SHOTS, M.END, M.title, M.caption = WORDS, CAP, SHOTS, END, title, caption
frame = M.frame
def make_sfx():
    from bro import whoosh, pop, ding, thud, place, SR
    np.random.seed(7); buf = np.zeros(int((END + 1) * SR))
    for t0, *_ in SHOTS[1:]: place(buf, t0 - .12, whoosh(.35), .10)
    for tb in (14.45, 25.5, 29.2, 32.17, 35.23, 41.7): place(buf, tb, pop(), .28)
    for tb in (.05, 11.93, 22.47): place(buf, tb, thud(), .5)
    place(buf, 37.0, ding(1760, .7), .2)
    return buf[:int(END * SR)]
if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sfx": from bro import write_wav; write_wav(a[2], make_sfx()); sys.exit()
    if a[1] == "sheet":
        tiles = []
        for j, (t0, *_) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END
            for tt in ((0 if j == 0 else t0 + .4), t0 + (t1 - t0) * .88): im = cv2.resize(frame(int(tt * FPS))[:, :, :3], (270, 480), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{j+1} {tt:.1f}s", (8, 470), 0, .7, (0, 0, 255), 2); tiles.append(im)
        while len(tiles) % 9: tiles.append(np.zeros_like(tiles[0]))
        R = [np.hstack(tiles[r:r + 9]) for r in range(0, len(tiles), 9)]
        for n in range(0, len(R), 2): cv2.imwrite(a[2].replace(".png", f"_{n//2}.png"), np.vstack(R[n:n + 2]))
        sys.exit()
    if a[1] == "still":
        for x in a[2:]: cv2.imwrite(f"{OUT}/st_{x}.png", cv2.resize(frame(int(float(x) * FPS))[:, :, :3], (540, 960)))
        sys.exit()
    f0, f1, out = int(a[1]), int(a[2]), a[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
