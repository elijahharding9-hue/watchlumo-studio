"""The loudest sound ever recorded (Krakatoa 1883), heard 4,800 km away on Rodrigues. ONE PLACE (the island) + a camera that
flies up through the storm to a board-game map of the Indian Ocean, out to the whole planet, and back down to you.
python3 krak.py sheet t1 t2 ... | render"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import qtonight as Q
from qtonight import (cairo, H_, acting, CC, act, POSE, glow, punch, karaoke, tag, outline_text, text, guy, kf, cl,
                      ease, back, rr, poly, mix, _mute, star_icon, np, cv2, HERO)
import hands2
Q.dawn_k = lambda t: 0.0

WORDS = [[w, a, b] for w, a, b in json.load(open("/home/claude/krak/words.json"))]
END = 53.15
GY = 3000; SEA = 3060; SHORE = 1700; HX = 1150; HOUSE = -1700; ISL_L = -7200
YOU = dict(HERO, top=H_("#efe6d4"), top2=H_("#8a5a36"), pants=H_("#4a3a2e"), shoe=H_("#2a2420"), skin=H_("#7a4e34"), hair=H_("#141010"))
CHIEF = dict(HERO, top=H_("#24314f"), top2=H_("#c9a24a"), pants=H_("#1c2238"), shoe=H_("#151515"), skin=H_("#e2b598"), hair=H_("#6a4a30"))
SAILOR = dict(HERO, top=H_("#e9e2d2"), top2=H_("#2a3a6a"), pants=H_("#2a3a6a"), skin=H_("#c99070"))
POSE["EAR"] = dict(L=(20, 10, False), R=(150, 215, False))
POSE["WRITE"] = dict(L=(18, 45, True), R=(24, 62, True))
POSE["SCOPE"] = dict(L=(70, 130, False), R=(60, 120, False))
RNG = np.random.default_rng(41)
def view_box(v, pad=1.1): return v.x - 540 / v.z * pad, v.x + 540 / v.z * pad, v.y - 960 / v.z * pad, v.y + 960 / v.z * pad

# ------------------------------------------------ region A: the island of Rodrigues, a stormy night in 1883
HOOK_K = 0.0
def hook_k(t):
    tt = t % END
    if tt > END - .6: return ease((tt - (END - .6)) / .6)
    return 1 - ease(max(0.0, tt - 1.2) / 1.0)
def daylight(t):
    """0 = storm night; during 'for days...' the sky cycles day and night as the wave keeps passing."""
    if 45.9 < t < 52.2: return .5 - .5 * math.cos((t - 45.9) / 6.3 * 2 * math.pi * 2)
    return 0.0
def sky_col(y, d):
    night = [(-6000, "#0b1430"), (0, "#18284a"), (2000, "#2c4266"), (SEA, "#4a6082")]
    day = [(-6000, "#3a68a8"), (0, "#5b88bc"), (2000, "#8aaecf"), (SEA, "#b9cddd")]
    def at(L):
        if y <= L[0][0]: return H_(L[0][1])
        for (ya, ca), (yb, cb) in zip(L, L[1:]):
            if y < yb: return mix(ca, cb, (y - ya) / (yb - ya))
        return H_(L[-1][1])
    return tuple(a + (b - a) * d for a, b in zip(at(night), at(day)))
def sky(c, v, t):
    x0, x1, y0, y1 = view_box(v); d = daylight(t); yb = min(y1, SEA + 40)
    if yb > y0:
        g = cairo.LinearGradient(x0, y0, x0, yb)
        for k in range(9): yy = y0 + (yb - y0) * k / 8; g.add_color_stop_rgb(k / 8, *sky_col(yy, d))
        c.set_source(g); c.rectangle(x0, y0, x1 - x0, yb - y0); c.fill()
    for i in range(7):                                                                            # storm clouds racing past
        cx = (i * 2300 + t * 16000 / END) % 16000 - 6000; cy = -400 + (i * 530) % 1700; w = 1300 + (i * 313) % 900
        if x0 - w < cx < x1 + w and y0 - 600 < cy < y1 + 600:
            k = .12 + .5 * d; col = (k + .05, k + .07, k + .12)
            for dx, dy, r in ((-.42, .1, .38), (0, -.06, .52), (.44, .08, .4)): c.set_source_rgba(*col, .9); c.save(); c.translate(cx + dx * w, cy + dy * w * .4); c.scale(1, .3); c.arc(0, 0, r * w, 0, 6.3); c.restore(); c.fill()
    mx_, my_ = 4300, 2450                                                                          # a moon rising behind the storm
    if False:
        glow(c, mx_, my_, 1500, "#c8d8ff", .3 * (1 - d)); c.set_source_rgba(.92, .95, 1, .85 * (1 - d)); c.arc(mx_, my_, 150, 0, 6.3); c.fill()
    if d > .3:
        sx_, sy_ = 4200, 600; glow(c, sx_, sy_, 700, "#fff1c8", .5 * d); c.set_source_rgba(1, 1, .9, d); c.arc(sx_, sy_, 110, 0, 6.3); c.fill()
def ring_sky(c, v, t):
    """The pressure wave itself, drawn as a pale arc sweeping in from the east over the sea."""
    x0, x1, y0, y1 = view_box(v)
    phs = []
    tt = t if t < 6 else t - END
    if -3.1 < tt < 4.3: phs.append(((tt + 2.95) / 6.0, 1.0))                                           # the hook (and the loop back into it)
    if 11.6 < t < 13.8: phs.append(((t - 11.6) / 1.8, .9))                                          # the booms arrive
    if 45.9 < t < 52.2:
        for k in range(4):
            a0 = 46.0 + k * 1.55
            if a0 < t < a0 + 1.4: phs.append(((t - a0) / 1.4, .75))                                 # coming back, again and again
    for ph, a in phs:
        if not 0 <= ph <= 1.2: continue
        cx = 5600 - 7600 * ph; R = 5200
        hot = HOOK_K if a >= 1 else (.6 if a > .8 else 0.0)
        glow(c, cx, SEA - 2400, 1600, "#ffd2a0" if hot > .3 else "#bfe8ff", (.25 + .25 * hot) * a)
        for w, al in ((700, .14), (300, .3), (110, .55), (40, .95)):
            col = mix("#d8f4ff", "#ffcf8a", hot)
            c.set_source_rgba(*col, al * a * min(1, 3 * (1.2 - ph))); c.set_line_width(w * (1 + .6 * hot)); c.new_path(); c.arc(cx + R, SEA, R, math.pi * .6, math.pi * 1.4); c.stroke()
def leaves(c, t, v):
    if HOOK_K < .02: return
    x0, x1, y0, y1 = view_box(v); tt = t % END
    for i in range(22):
        ph = (tt * 47 / END + i * .113) % 1; xx = x1 + 200 - ph * (x1 - x0 + 600); yy = y0 + ((i * .618) % 1) * (y1 - y0) * .8 + 200 * math.sin(ph * 7 + i)
        c.save(); c.translate(xx, yy); c.rotate(ph * 12 + i); c.scale(1 / max(v.z, .3) * .9, 1 / max(v.z, .3) * .9)
        c.set_source_rgba(.12, .3, .18, .9 * HOOK_K); c.move_to(-60, 0); c.curve_to(-20, -26, 20, -26, 60, 0); c.curve_to(20, 26, -20, 26, -60, 0); c.fill(); c.restore()
def rain(c, t, v):
    x0, x1, y0, y1 = view_box(v); d = daylight(t)
    if d > .6: return
    if 16.2 < t < 20.05 or 49.95 < t < 52.0: return                                              # (no rain in the window close-ups)
    sl = 60 + 260 * HOOK_K
    c.set_line_cap(1); c.set_source_rgba(.78, .85, .97, .22 * (1 - d)); c.set_line_width(3.5 / max(v.z, .3))
    for i in range(110):
        ph = (t * 101 / END + i * .0617) % 1; xx = x0 + ((i * 0.618) % 1) * (x1 - x0) + (300 + 900 * HOOK_K) * ph; yy = y0 + ph * (y1 - y0)
        c.move_to(xx, yy); c.line_to(xx - sl / max(v.z, .3), yy + 160 / max(v.z, .3)); c.stroke()
def sea_left(c, v, t):
    x0, x1, y0, y1 = view_box(v); d = daylight(t)
    if x0 > ISL_L + 200 or y1 < SEA - 40: return
    g = cairo.LinearGradient(0, SEA, 0, SEA + 2500); g.add_color_stop_rgb(0, *mix("#2a4466", "#3c7fb0", d)); g.add_color_stop_rgb(1, *mix("#101c30", "#1c4a72", d))
    yb = max(SEA + 200, y1 + 200); c.set_source(g); c.move_to(ISL_L, SEA); c.line_to(x0 - 500, SEA); c.line_to(x0 - 500, yb); c.line_to(ISL_L - (yb - SEA) * .9, yb); c.close_path(); c.fill()
def sea(c, v, t):
    x0, x1, y0, y1 = view_box(v); d = daylight(t)
    if y1 < SEA - 40 or x1 < SHORE - 300: return
    col_t = mix("#2a4466", "#3c7fb0", d); col_b = mix("#101c30", "#1c4a72", d)
    g = cairo.LinearGradient(0, SEA, 0, SEA + 2500); g.add_color_stop_rgb(0, *col_t); g.add_color_stop_rgb(1, *col_b)
    def shx(y): return SHORE + (y - SEA) * .9 + 30 * math.sin(y / 120 + t * 20 * (2 * math.pi / END))
    yb = max(SEA + 200, y1 + 200); c.set_source(g); c.move_to(shx(SEA), SEA); c.line_to(x1 + 500, SEA); c.line_to(x1 + 500, yb)
    for yy in np.arange(yb, SEA, -60): c.line_to(shx(yy), yy)
    c.close_path(); c.fill()
    c.set_line_cap(1)
    for i in range(70):                                                                            # whitecaps rolling in
        yy = SEA + 15 + (i * 61) % 2000; xx = SHORE + 300 + (i * 977) % 9000 - (t * 9600 / END + i * 40) % 600
        if x0 - 300 < xx < x1 + 300 and yy < y1 and xx > shx(yy) + 50:
            c.set_source_rgba(.85, .92, 1, (.45 + .2 * d) * (1 - (yy - SEA) / 2200)); c.set_line_width(4 + (yy - SEA) / 300); c.move_to(xx, yy); c.curve_to(xx + 60, yy - 18, xx + 140, yy - 18, xx + 200 + (yy - SEA) * .1, yy); c.stroke()
    for k in range(3):
        c.set_source_rgba(.9, .95, 1, .5 - .12 * k); c.set_line_width(7 - 2 * k); c.move_to(shx(SEA) + 30 * k, SEA)
        for yy in np.arange(SEA, yb, 60): c.line_to(shx(yy) + 30 * k + 14 * math.sin(yy / 60 + t * 25 * (2 * math.pi / END) + k), yy)
        c.stroke()
ROCKS = sorted([(x, GY + d, 12 + d * .07 + RNG.uniform(0, 16)) for x, d in zip(RNG.uniform(-5000, 2800, 900), RNG.uniform(0, 1300, 900))], key=lambda p: p[1])
PALMS = [(-500, 1.0), (300, .9), (-2900, 1.1), (-3700, .85)]
def shore(c, v, t):
    x0, x1, y0, y1 = view_box(v); d = daylight(t)
    if y1 < GY - 1500: return
    c.set_source_rgb(*mix("#34343c", "#6e6a62", d)); c.move_to(ISL_L, SEA)
    c.line_to(ISL_L + 500, GY); c.line_to(SHORE - 500, GY); c.line_to(SHORE, SEA); c.line_to(SHORE + (y1 + 400 - SEA) * .9 + 400, y1 + 400); c.line_to(ISL_L - (y1 + 400 - SEA) * .9 - 400, y1 + 400); c.close_path(); c.fill()
    for x, y, r in ROCKS:
        if x0 - 60 < x < x1 + 60 and y < y1 + 60 and x < SHORE - 40 + (y - SEA) * .9:
            c.set_source_rgb(*mix(mix("#1c1c22", "#3a3a44", (r % 5) / 5), mix("#7a6a54", "#b8a684", (r % 5) / 5), d)); c.save(); c.translate(x, y); c.scale(1, .55); c.arc(0, 0, r, 0, 6.3); c.restore(); c.fill()
    if v.z < .2:                                                                                   # wide shot: water all round, so it reads as a speck of island
        g = cairo.LinearGradient(0, GY + 450, 0, y1); g.add_color_stop_rgb(0, *mix("#2a4466", "#3c7fb0", d)); g.add_color_stop_rgb(1, *mix("#101c30", "#1c4a72", d))
        c.set_source(g); c.move_to(x0 - 300, GY + 450)
        for xx in range(int(x0) - 300, int(x1) + 300, 200): c.line_to(xx, GY + 450 + 60 * math.sin(xx / 500 + t))
        c.line_to(x1 + 300, y1 + 400); c.line_to(x0 - 300, y1 + 400); c.close_path(); c.fill()
        c.set_source_rgba(.85, .92, 1, .35); c.set_line_width(14)
        for i in range(24): xx = x0 + (i * 997) % int(x1 - x0); yy = GY + 700 + (i * 613) % 7000; c.move_to(xx, yy); c.line_to(xx + 500, yy); c.stroke()
    for px, sc in PALMS:                                                                           # palms bending in the storm
        if not (x0 - 1500 < px < x1 + 1500): continue
        bend = (.35 + .1 * math.sin(t * 19 * (2 * math.pi / END) + px) + .25 * HOOK_K) * (1 - .7 * daylight(t)); H = 2100 * sc
        c.set_source_rgb(*mix("#1a1612", "#6a5038", d)); c.set_line_width(70 * sc); c.set_line_cap(1)
        tx, ty = px + H * math.sin(bend), GY - H * math.cos(bend) * .95
        c.move_to(px, GY); c.curve_to(px + 40, GY - H * .5, tx - 200 * bend, ty + 300, tx, ty); c.stroke()
        for k in range(7):
            an = -2.6 + k * .62 + bend * 1.3 + .08 * math.sin(t * 42 * (2 * math.pi / END) + k)
            ex_, ey_ = tx + 900 * sc * math.cos(an), ty + 900 * sc * math.sin(an) + 300 * sc
            c.set_source_rgb(*mix("#0f2418", "#2f6a3a", d)); c.set_line_width(40 * sc); c.move_to(tx, ty); c.curve_to(tx + (ex_ - tx) * .4, ty - 200 * sc, ex_ - (ex_ - tx) * .2, ey_ - 260 * sc, ex_, ey_); c.stroke()
def house(c, v, t):
    """The police station: whitewashed stone, a lit window. Inside, the chief at his desk with the barograph."""
    x0, x1, _, _ = view_box(v)
    if not (x0 - 2200 < HOUSE < x1 + 2200): return
    d = daylight(t); hx = HOUSE
    c.set_source_rgb(*mix("#5c5a58", "#e9e3d6", .2 + .7 * d)); c.rectangle(hx - 1300, GY - 1700, 2600, 1700); c.fill()
    c.set_source_rgb(*mix("#2a1a14", "#8a3a26", .3 + .6 * d)); c.move_to(hx - 1450, GY - 1650); c.line_to(hx, GY - 2400); c.line_to(hx + 1450, GY - 1650); c.close_path(); c.fill()
    c.set_source_rgb(*mix("#201814", "#5a3e2a", d)); c.rectangle(hx + 650, GY - 1050, 420, 1050); c.fill()            # door
    outline_text(c, "POLICE", hx, GY - 1820, 120, "#e8dcc0", 10)
    wx0, wy0, wx1, wy1 = hx - 1050, GY - 1350, hx + 350, GY - 300                                   # a big window: we can see inside
    lamp = .85 + .15 * math.sin(t * 9) * (1 - d)
    c.set_source_rgb(*mix("#3a2a1a", "#c9a46a", lamp * .7)); c.rectangle(wx0, wy0, wx1 - wx0, wy1 - wy0); c.fill()
    glow(c, hx - 700, GY - 900, 900, "#ffcf7a", .45 * lamp * (1 - .6 * d))
    c.save(); c.rectangle(wx0, wy0, wx1 - wx0, wy1 - wy0); c.clip()
    c.set_source_rgb(*H_("#5a3a22")); c.rectangle(wx0, GY - 520, wx1 - wx0, 60); c.fill(); c.rectangle(wx0 + 80, GY - 480, 50, 200); c.rectangle(wx1 - 140, GY - 480, 50, 200); c.fill()   # the desk
    acting.LIGHT = dict(x=hx - 700, shade=.3, rim=(1, .8, .45), rim_a=.6, rim_w=5)
    po = POSE["WRITE"]
    act(c, "man", CHIEF, hx - 420, GY - 80, .78, t, "unsure" if 11.5 < t < 20 else "idle", po, 7, look_at=(hx - 260, GY - 700))
    acting.LIGHT = None
    H = hands2.hw("man", CHIEF, hx - 420, GY - 80, .78, po)
    c.set_source_rgb(*H_("#f2ead6")); c.move_to(hx - 500, GY - 528); c.line_to(hx - 340, GY - 528); c.line_to(hx - 320, GY - 516); c.line_to(hx - 520, GY - 516); c.close_path(); c.fill()   # the open report book
    cy_ = GY - 80 - 705 * .78; c.set_source_rgb(*H_("#1c2440")); rr(c, hx - 420 - 72, cy_ - 128, hx - 420 + 72, cy_ - 72, 18); c.fill()      # police cap
    c.set_source_rgb(.1, .1, .14); c.move_to(hx - 420 - 80, cy_ - 72); c.line_to(hx - 420 + 66, cy_ - 72); c.line_to(hx - 420 + 40, cy_ - 60); c.line_to(hx - 420 - 80, cy_ - 62); c.close_path(); c.fill()
    c.set_source_rgb(*H_("#d9b25a")); c.arc(hx - 420, cy_ - 100, 11, 0, 6.3); c.fill()
    if H:
        rx_, ry_ = H["R"]; wob = 6 * math.sin(t * 14) if 16.2 < t < 20.0 else 0
        c.set_source_rgb(.1, .1, .12); c.set_line_width(6); c.move_to(rx_ + wob, ry_ - 6); c.line_to(rx_ + 14 + wob, ry_ + 30); c.stroke()   # pen
    c.set_source_rgb(*H_("#d9b25a")); c.move_to(hx - 920, GY - 520); c.line_to(hx - 860, GY - 700); c.line_to(hx - 800, GY - 520); c.close_path(); c.fill()   # oil lamp
    glow(c, hx - 860, GY - 640, 180, "#ffe2a0", .8 * lamp); c.set_source_rgba(1, .9, .6, .9); c.arc(hx - 860, GY - 640, 24, 0, 6.3); c.fill()
    barograph(c, hx - 60, GY - 520, t)
    c.restore()
    c.set_source_rgb(*mix("#2a2420", "#e9e3d6", d * .9)); c.set_line_width(40); c.rectangle(wx0, wy0, wx1 - wx0, wy1 - wy0); c.stroke()
SPIKES = [46.0 + k * 1.55 + .7 for k in range(4)] + [12.0, 50.65, 51.55]
def barograph(c, x, y, t):
    """A drum of paper turning slowly; a pen arm draws the air pressure. Every pass of the wave = a spike."""
    c.set_source_rgb(*H_("#3a2c20")); rr(c, x - 230, y - 40, x + 230, y, 10); c.fill()
    c.set_source_rgb(*H_("#efe7d2")); rr(c, x - 150, y - 300, x + 150, y - 40, 30); c.fill()
    c.set_source_rgba(.5, .55, .7, .5); c.set_line_width(2)
    for k in range(5): c.move_to(x - 150, y - 260 + k * 45); c.line_to(x + 150, y - 260 + k * 45); c.stroke()
    def py(tt):
        out = 0
        for s_ in SPIKES:
            if tt > s_ - .1: out += 60 * math.exp(-((tt - s_) / .12) ** 2) * (1 if s_ != 12.0 else 1.5)
        return out
    c.set_source_rgba(.6, .1, .1, .9); c.set_line_width(4); c.move_to(x - 150, y - 160)
    for k in range(60):
        tt = t - (59 - k) * .05; c.line_to(x - 150 + k * 4.4, y - 160 - py(tt))
    c.stroke()
    pyn = py(t); c.set_source_rgb(.25, .25, .28); c.set_line_width(8); c.move_to(x + 220, y - 120); c.line_to(x + 114, y - 160 - pyn); c.stroke()
    c.set_source_rgb(.15, .15, .17); c.arc(x + 114, y - 160 - pyn, 9, 0, 6.3); c.fill()

def you_draw(c, t, v):
    x0, x1, _, _ = view_box(v)
    if not (x0 - 600 < HX < x1 + 600): return
    if t < 1.6 or t > 52.75: ex, po, lk = "shocked", POSE["CHEEKS"], (6000, 2300)
    elif t < 4.7: ex, po, lk = "shocked", POSE["EAR"], (6000, 2300)
    elif t < 7.3: ex, po, lk = "unsure", POSE["HIPS"], None
    elif t < 10.9: ex, po, lk = "unsure", POSE["IDLE"], (6000, 2400)
    elif t < 11.85: ex, po, lk = "unsure", POSE["EAR"], (6000, 2600)
    elif t < 14.1: ex, po, lk = "shocked", POSE["CHEEKS"] if (11.88 < t < 12.3 or 12.44 < t < 12.9) else POSE["EAR"], (6000, 2700)
    elif t < 15.6: ex, po, lk = "shocked", POSE["IDLE"], None
    elif t < 20.0: ex, po, lk = "unsure", POSE["NERVOUS"], (HOUSE, GY - 800)
    elif t < 23.0: ex, po, lk = "unsure", POSE["SCOPE"], (6000, 2800)
    elif t < 48.5: ex, po, lk = "unsure", POSE["IDLE"], (6000, 2500)
    elif t < 49.8: ex, po, lk = "idle", POSE["SHRUG"], (6000, 2600)
    elif t < 52.4: ex, po, lk = "unsure", POSE["HIPS"], (HOUSE, GY - 800)
    else: ex, po, lk = "shocked", POSE["IDLE"], (6000, 2300)
    acting.LIGHT = dict(x=HOUSE, shade=.3, rim=(.75, .85, 1), rim_a=.55, rim_w=5)
    rot = -.08 * HOOK_K
    c.save(); c.translate(HX, GY); c.rotate(rot); c.translate(-HX, -GY)
    act(c, "man", YOU, HX, GY, 1.0, t, ex, po, 2, look_at=lk)
    c.restore()
    acting.LIGHT = None
    if 20.0 < t < 23.0:                                                                            # brass spyglass
        H = hands2.hw("man", YOU, HX, GY, 1.0, POSE["SCOPE"])
        if H:
            ey = GY - 705 - 8; c.set_source_rgb(*H_("#b8862e")); c.set_line_width(34); c.set_line_cap(1)
            c.move_to(HX + 30, ey); c.line_to(HX + 520, ey - 50); c.stroke()
            c.set_source_rgb(*H_("#7a5a1e")); c.set_line_width(44); c.move_to(HX + 440, ey - 42); c.line_to(HX + 530, ey - 51); c.stroke()

def island(c, t, v):
    global HOOK_K
    HOOK_K = hook_k(t)
    sky(c, v, t); ring_sky(c, v, t); sea(c, v, t); sea_left(c, v, t); shore(c, v, t); house(c, v, t); you_draw(c, t, v); rain(c, t, v); leaves(c, t, v)
    if 11.85 < t < 13.4:                                                                           # birds burst out of the palms at the booms
        for i in range(12):
            u = (t - 11.85 - (i % 3) * .15) / 1.4
            if 0 < u < 1:
                bx = -500 + (i * 211) % 900 + 1400 * u; by = GY - 2000 - 900 * u - 200 * math.sin(i)
                c.set_source_rgba(.05, .05, .08, 1); c.set_line_width(14); c.set_line_cap(1); f = 30 * math.sin(t * 30 + i)
                c.move_to(bx - 50, by - f); c.line_to(bx, by); c.line_to(bx + 50, by - f); c.stroke()

# ------------------------------------------------ region B: a board-game map of the Indian Ocean (1 degree = 1000 units)
MX, MY = 200000, 0
def L2(lon, lat): return MX + (lon - 40) * 1000, MY + (20 - lat) * 1000
LAND = {
 "sumatra": [(95.3, 5.6), (97.5, 5.2), (100.3, 2.5), (103.8, -1.0), (106.0, -3.2), (105.8, -5.8), (104.5, -5.9), (102.3, -4.0), (100.4, -1.0), (98.6, 1.7)],
 "java": [(105.2, -6.8), (106.0, -5.9), (108.3, -6.2), (110.4, -6.9), (112.6, -6.9), (114.4, -7.7), (114.6, -8.7), (111.0, -8.2), (108.0, -7.8), (106.4, -7.4)],
 "borneo": [(109.0, 1.5), (110.3, 1.7), (111.6, 2.9), (113.0, 3.2), (115.4, 4.9), (117.0, 7.0), (119.2, 5.2), (118.0, 1.0), (116.5, -1.5), (116.0, -3.6), (114.5, -3.8), (111.0, -3.0), (110.0, -1.2)],
 "malaya": [(98.3, 8.0), (100.3, 6.4), (101.3, 2.8), (103.4, 1.3), (104.2, 1.4), (103.4, 4.0), (102.2, 6.2), (100.9, 8.2), (99.2, 9.6)],
 "india": [(68.0, 21.0), (72.8, 19.0), (74.0, 15.0), (76.5, 8.3), (77.5, 8.1), (80.2, 13.0), (80.3, 15.8), (82.3, 17.0), (87.0, 20.5), (88.0, 21.0)],
 "srilanka": [(79.8, 6.0), (80.0, 9.8), (81.9, 7.5), (81.0, 6.0)],
 "australia": [(113.2, -22.0), (114.0, -26.5), (115.0, -30.0), (115.6, -33.5), (117.9, -35.1), (121.0, -33.9), (121.0, -18.0), (119.0, -19.9), (116.0, -20.6)],
 "madagascar": [(49.3, -12.0), (50.4, -15.4), (49.4, -17.5), (47.2, -25.0), (45.2, -25.5), (43.7, -23.0), (44.0, -20.0), (44.4, -16.2), (47.0, -14.2)],
 "africa": [(39.0, 21.0), (39.0, 12.0), (43.3, 11.8), (51.2, 11.8), (51.0, 10.4), (47.8, 4.0), (42.0, -1.0), (40.2, -3.5), (39.2, -6.0), (39.5, -10.5), (40.6, -15.0), (39.0, -16.5)],
 "arabia": [(39.0, 21.0), (43.0, 13.0), (45.0, 12.8), (52.0, 16.0), (55.0, 17.5), (57.8, 19.6), (59.0, 21.0)],
}
KRAK = L2(105.42, -6.10); RODR = L2(63.42, -19.72)
BATAVIA = (KRAK[0] + 4200, KRAK[1] + 300); SHIP = (KRAK[0] - 3000, KRAK[1] + 2600)                 # board-game spacing (the real ship was 64 km off, the city 160 km)
_E = np.random.default_rng(9); EARS = []
while len(EARS) < 52:
    a_, r_ = _E.uniform(0, 6.283), 6000 + 27000 * math.sqrt(_E.uniform(0, 1)); p_ = (KRAK[0] + r_ * math.cos(a_), KRAK[1] + r_ * math.sin(a_))
    if all(math.hypot(p_[0] - q[0], p_[1] - q[1]) > 3200 for q in EARS) and abs(p_[1] - (RODR[1] + KRAK[1]) / 2 - 4500) > 2500: EARS.append(p_)
EARS.append(RODR)
def board(c, t, v):
    x0, x1, y0, y1 = view_box(v)
    c.save(); c.identity_matrix(); g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgb(0, *H_("#2c74ad")); g.add_color_stop_rgb(1, *H_("#1b5283")); c.set_source(g); c.paint(); c.restore()
    c.set_source_rgba(1, 1, 1, .07); c.set_line_width(max(30, 2 / v.z))
    for lon in range(40, 125, 10): a, _ = L2(lon, 0); c.move_to(a, y0); c.line_to(a, y1); c.stroke()
    for lat in range(20, -40, -10): _, b = L2(0, lat); c.move_to(x0, b); c.line_to(x1, b); c.stroke()
    for name, pts in LAND.items():
        P = [L2(*p) for p in pts]
        c.move_to(*P[0])
        for p in P[1:]: c.line_to(*p)
        c.close_path(); c.set_source_rgb(*H_("#6fa25a")); c.fill_preserve(); c.set_source_rgb(*H_("#e8dcb0")); c.set_line_width(max(60, 3 / v.z)); c.stroke()
    for lon, lat in ((57.55, -20.25), (55.5, -21.1)): x, y = L2(lon, lat); c.set_source_rgb(*H_("#6fa25a")); c.arc(x, y, 300, 0, 6.3); c.fill()
    x, y = RODR; c.set_source_rgb(*H_("#6fa25a")); c.arc(x, y, 300, 0, 6.3); c.fill()
    if 23.6 < t < 27.3 or 38.8 < t < 41.9:                                                         # 4,800 km between you and the volcano
        c.set_source_rgba(1, 1, 1, .85); c.set_line_width(max(90, 3.5 / v.z)); c.set_dash([900, 600]); c.move_to(*RODR); c.line_to(*KRAK); c.stroke(); c.set_dash([])
        mx, my = (RODR[0] + KRAK[0]) / 2, (RODR[1] + KRAK[1]) / 2; zr = 1 / v.z
        c.save(); c.translate(mx + 2000, my + 4500); c.scale(zr, zr); tag(c, 0, 0, "4,800 KM", 1.0, 64, "#ffcf6a"); c.restore()
    wave(c, t, v)
    ears(c, t, v); volcano(c, t, v); ship(c, t, v); city(c, t, v)
    pin(c, RODR, "RODRIGUES · YOU", t, v, 23.7); pin(c, KRAK, "KRAKATOA", t, v, 24.9)
    if 32.0 < t < 38.9: pin(c, (BATAVIA[0], BATAVIA[1] - 1500), "BATAVIA · 160 KM AWAY", t, v, 32.2)
    if 27.0 < t < 32.3: pin(c, (SHIP[0], SHIP[1] - 2300), "SHIP · 64 KM AWAY", t, v, 27.4)
def pin(c, p, lab, t, v, ta):
    if t < ta: return
    k = back(cl((t - ta) / .3)); zr = 1 / v.z
    if k < .01: return
    c.save(); c.translate(p[0], p[1]); c.scale(zr * k, zr * k); glow(c, 0, 0, 90, "#ffe08a", .6)
    c.set_source_rgb(*H_("#e84a3a")); c.arc(0, -70, 34, 0, 6.3); c.fill(); c.move_to(-26, -50); c.line_to(0, 0); c.line_to(26, -50); c.close_path(); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(0, -70, 13, 0, 6.3); c.fill(); tag(c, 0, -150, lab, 1.0, 50, "#ffffff"); c.restore()
def wave_r(t):
    """Wave radius on the map (units) at time t: it reaches Rodrigues (~4,800 km = ~47,000 units on this map) four 'hours' after the blast."""
    D = math.hypot(RODR[0] - KRAK[0], RODR[1] - KRAK[1])
    if t < 23.5: return None
    if t < 25.3: return 0.0
    if t < 27.0: return D * ease((t - 25.3) / .95) if t < 26.25 else D
    if t < 38.8: return None
    return D * .2 + D * 1.3 * ease((t - 38.8) / 3.2)
def wave(c, t, v):
    r = wave_r(t)
    if r is None or r < 10: return
    for w, a in ((5000, .08), (2000, .2), (700, .6)):
        c.set_source_rgba(.9, .97, 1, a); c.set_line_width(w); c.new_path(); c.arc(KRAK[0], KRAK[1], r, 0, 6.3); c.stroke()
def volcano(c, t, v):
    x, y = KRAK; k = 1.0
    c.save(); c.translate(x, y); c.scale(6.0, 6.0)
    c.set_source_rgb(*H_("#5a4436")); c.move_to(-260, 0); c.line_to(-60, -260); c.line_to(60, -260); c.line_to(260, 0); c.close_path(); c.fill()
    erupt = t > 24.9
    if erupt:
        if t < 26.3: glow(c, 0, -300, 900, "#ffb060", .9 * (1 - (t - 25.2) / 1.1))
        for i in range(14):
            ph = (t * .8 + i * .071) % 1; r = 80 + 320 * ph
            c.set_source_rgba(.35 + .2 * ph, .32 + .2 * ph, .32 + .2 * ph, .85 * (1 - ph * .6)); c.arc(-120 + (i * 37) % 240, -300 - 1400 * ph, r, 0, 6.3); c.fill()
        for i in range(10):                                                                        # lava bombs
            ph = (t * 1.3 + i * .1) % 1; bx_ = (i - 4.5) * 90 * ph * 6; by_ = -300 - 900 * ph + 1100 * ph * ph
            c.set_source_rgba(1, .45 + .3 * (1 - ph), .1, 1 - ph); c.arc(bx_, by_, 22, 0, 6.3); c.fill()
        glow(c, 0, -280, 260, "#ff7a2a", .9); c.set_source_rgb(1, .55, .15); c.move_to(-50, -260); c.line_to(0, -380); c.line_to(50, -260); c.close_path(); c.fill()
    c.restore()
def ship(c, t, v):
    x, y = SHIP; x0, x1, _, _ = view_box(v)
    if not (x0 - 9000 < x < x1 + 9000): return
    c.save(); c.translate(x, y); s_ = 1.1; c.scale(s_, s_)
    c.set_source_rgb(*H_("#3a2a20")); c.move_to(-1100, -180); c.line_to(1150, -180); c.line_to(900, 160); c.line_to(-900, 160); c.close_path(); c.fill()
    c.set_source_rgb(*H_("#e8dcc0")); c.rectangle(-1100, -220, 2250, 40); c.fill()
    for mxx, h in ((-450, 1700), (450, 1900)):
        c.set_source_rgb(*H_("#2a2018")); c.rectangle(mxx - 25, -1800 - (h - 1700), 50, h); c.fill()
        c.set_source_rgb(*H_("#efe8d8")); c.move_to(mxx + 30, -1650); c.line_to(mxx + 30, -500); c.line_to(mxx + 650, -620); c.close_path(); c.fill()
    acting.LIGHT = None
    for i, sx in enumerate((-700, -150, 520)):
        act(c, "man", SAILOR, sx, -180, .62, t, "shocked", POSE["CHEEKS"] if 30.9 < t < 32.3 else POSE["IDLE"], 20 + i, look_at=(9000, -1500))
        hy_ = -180 - 705 * .62; c.set_source_rgb(.96, .96, .96); c.save(); c.translate(sx, hy_ - 62); c.scale(1, .45); c.arc(0, 0, 62, 0, 6.3); c.restore(); c.fill()
        c.set_source_rgb(*H_("#2a3a6a")); c.rectangle(sx - 52, hy_ - 56, 104, 12); c.fill()
    if 30.7 < t < 31.9:                                                                            # the wave slams across the deck
        ph = (t - 30.7) / 1.2; wx = 3000 - 5000 * ph
        for w, al in ((260, .2), (90, .5), (30, .9)): c.set_source_rgba(1, .9, .7, al * (1 - ph)); c.set_line_width(w); c.move_to(wx, -2600); c.curve_to(wx - 200, -1600, wx - 200, -600, wx, 300); c.stroke()
    if 29.6 < t < 32.3:                                                                            # ash raining on deck
        for i in range(30):
            ph = (t * .6 + i * .033) % 1; c.set_source_rgba(.3, .3, .32, .8); c.arc(-1100 + (i * 77) % 2200, -2400 + 2300 * ph, 14, 0, 6.3); c.fill()
    c.restore()
def city(c, t, v):
    x, y = BATAVIA; x0, x1, _, _ = view_box(v)
    if not (x0 - 9000 < x < x1 + 9000): return
    c.save(); c.translate(x, y); c.scale(1.0, 1.0)
    for i, (bx, h, col) in enumerate(((-1200, 700, "#e9dfc8"), (-700, 1000, "#d8c8a8"), (-150, 800, "#efe6d2"), (450, 1150, "#dccfb2"), (1000, 750, "#e6dac0"))):
        c.set_source_rgb(*H_(col)); c.rectangle(bx - 220, -h, 440, h); c.fill(); c.set_source_rgb(*H_("#9a3a24")); c.move_to(bx - 260, -h); c.line_to(bx, -h - 250); c.line_to(bx + 260, -h); c.close_path(); c.fill()
        c.set_source_rgba(.2, .2, .25, .6)
        for wy in range(int(-h + 120), -120, 220): c.rectangle(bx - 140, wy, 90, 110); c.rectangle(bx + 50, wy, 90, 110); c.fill()
    c.set_source_rgb(*H_("#7a7f88")); c.save(); c.translate(1700, -500); c.scale(1, 1.0); c.arc(0, 0, 480, math.pi, 2 * math.pi); c.restore(); c.fill(); c.rectangle(1220, -500, 960, 500); c.fill()   # the gasworks tank
    outline_text(c, "GASWORKS", 1700, -260, 120, "#ffffff", 10)
    c.restore()
def ears(c, t, v):
    if not 38.8 < t < 42.2: return
    zr = 1 / v.z
    for i, (x, y) in enumerate(EARS):
        ta = 38.9 + i * .045
        if t < ta: continue
        k = back(cl((t - ta) / .25))
        if k < .01: continue
        c.save(); c.translate(x, y); c.scale(zr * k * .8, zr * k * .8)
        c.set_source_rgb(1, .82, .3); c.arc(0, 0, 34, 0, 6.3); c.fill(); c.set_source_rgb(.15, .1, .05); c.set_line_width(7)
        c.new_path(); c.arc(-4, -4, 16, 3.0, 7.2); c.stroke()
        for rr_ in (48, 64): c.set_source_rgba(1, .9, .5, .6); c.set_line_width(5); c.new_path(); c.arc(0, 0, rr_, -.7, .7); c.stroke()
        c.restore()

# ------------------------------------------------ region C: the whole planet, and the wave going round and round
GX, GYC, GR = 400000, 0, 2600
def globe(c, t, v):
    x0, x1, y0, y1 = view_box(v)
    c.set_source_rgb(*H_("#050814")); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    for i in range(120): sx_ = GX - 6000 + (i * 1373) % 12000; sy_ = GYC - 10000 + (i * 977) % 20000; c.set_source_rgba(1, 1, 1, .5); c.arc(sx_, sy_, 14, 0, 6.3); c.fill()
    glow(c, GX, GYC, GR * 1.25, "#5aa0ff", .35)
    c.set_source_rgb(*H_("#2a6fb0")); c.arc(GX, GYC, GR, 0, 6.3); c.fill()
    c.save(); c.arc(GX, GYC, GR, 0, 6.3); c.clip()
    rot = (t - 41.8) * .25
    for lon0, lat0, w, h in ((.4, .3, 900, 1100), (1.3, -.2, 700, 900), (2.3, .5, 1200, 700), (3.4, -.6, 600, 500), (4.6, .2, 1000, 1300), (5.5, -.4, 500, 700)):
        a = lon0 + rot; xx = GX + GR * math.sin(a) * math.cos(lat0); vis = math.cos(a)
        if vis > -.1:
            c.set_source_rgb(*H_("#6fa25a")); c.save(); c.translate(xx, GYC - GR * math.sin(lat0)); c.scale(max(.05, vis), 1); c.arc(0, 0, w / 2, 0, 6.3); c.restore(); c.fill()
    for lon0, lat0, lab in ((1.75, -.1, "KRAKATOA"), (.95, -.34, "RODRIGUES")):                     # pins riding round with the planet
        a_ = lon0 + rot; vis = math.cos(a_)
        if vis > .15:
            px_, py_ = GX + GR * math.sin(a_) * math.cos(lat0), GYC - GR * math.sin(lat0)
            c.set_source_rgb(*H_("#e84a3a")); c.arc(px_, py_ - 90, 60, 0, 6.3); c.fill(); c.move_to(px_ - 45, py_ - 60); c.line_to(px_, py_); c.line_to(px_ + 45, py_ - 60); c.close_path(); c.fill()
    n = (t - 41.9) / 1.15                                                                         # the wave: one lap every ~1.15 s here
    if 0 < n < 3.6:
        ph = (n % 1) * math.pi * 2; wx = GX + GR * math.sin(ph - math.pi / 2)
        for w, a in ((700, .16), (260, .4), (80, .95)):
            c.set_source_rgba(.95, .98, 1, a); c.set_line_width(w); c.save(); c.translate(wx, GYC); c.scale(max(.04, abs(math.cos(ph - math.pi / 2))), 1); c.new_path(); c.arc(0, 0, GR, 0, 6.3); c.restore(); c.stroke()
    g = cairo.RadialGradient(GX - GR * .4, GYC - GR * .4, GR * .1, GX, GYC, GR); g.add_color_stop_rgba(0, 1, 1, 1, .18); g.add_color_stop_rgba(1, 0, 0, .05, .45); c.set_source(g); c.paint()
    c.restore()

# ------------------------------------------------ camera: island -> up through the storm -> the map -> the planet -> back down to you
F1 = (HX + 330, 2300, .78)
CAMK = [(0, *F1), (4.8, HX + 700, 2450, .5), (6.2, HX + 200, 2300, .62), (7.5, -2900, 1700, .105), (9.7, -2800, 1750, .108), (10.9, HX + 200, 2500, .7),
        (12.0, HX + 650, 2450, .55), (13.9, HX + 700, 2450, .48), (14.6, HX + 30, 2330, 1.6), (15.5, HX + 10, 2320, 1.75),
        (16.3, HOUSE - 320, GY - 820, 1.15), (19.9, HOUSE - 290, GY - 830, 1.28),
        (20.3, HX + 200, 2450, .8), (20.55, HX + 2700, 2900, .9), (22.9, HX + 3500, 2890, .9),
        (23.35, HX + 2600, -2500, .45),
        (23.6, KRAK[0] - 21000, KRAK[1] + 4000, .0125), (24.5, KRAK[0] - 20000, KRAK[1] + 4200, .013), (24.95, KRAK[0], KRAK[1] - 2600, .2), (25.6, KRAK[0], KRAK[1] - 2500, .18),
        (26.1, KRAK[0] - 21000, KRAK[1] + 4500, .0118), (26.9, KRAK[0] - 22000, KRAK[1] + 5000, .0116),
        (28.0, SHIP[0] + 1300, SHIP[1] - 1500, .2), (30.0, SHIP[0] + 700, SHIP[1] - 900, .28), (30.7, SHIP[0] - 120, SHIP[1] - 560, .55), (32.0, SHIP[0] - 120, SHIP[1] - 570, .58),
        (32.45, BATAVIA[0] - 1900, BATAVIA[1] - 1300, .1), (35.8, BATAVIA[0] - 500, BATAVIA[1] - 900, .16), (38.6, BATAVIA[0] + 700, BATAVIA[1] - 700, .2),
        (39.4, KRAK[0] - 22500, KRAK[1] + 3000, .0102), (41.6, KRAK[0] - 23500, KRAK[1] + 4000, .0096),
        (41.85, GX, GYC, .16), (43.0, GX + 500, GYC - 300, .19), (44.2, GX - 400, GYC + 250, .2), (45.4, GX, GYC, .22),
        (45.8, HX + 1500, -1500, .35), (46.6, HX + 600, 2350, .42), (48.4, HX + 300, 2400, .55), (49.7, HX + 150, 2420, .6),
        (50.3, HOUSE - 210, GY - 760, 1.35), (51.9, HOUSE - 200, GY - 765, 1.4), (52.7, HX + 900, 2380, .42), (END, *F1)]
REGION = [(0, "A"), (23.5, "B"), (41.8, "C"), (45.65, "A")]
def region(t):
    r = "A"
    for a, b in REGION:
        if t >= a: r = b
    return r
JUMPS = (23.5, 41.8, 45.65)
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        r = region(t)
        if r == "B" and not 23.5 <= t < 41.8: pass
        if r == "A" and 23.35 <= t < 23.5: x, y, z = HX + 2600, -2500, .45
        if r == "B" and t < 23.6: x, y, z = KRAK[0] - 21000, KRAK[1] + 4000, .0125
        if r == "C" and t < 41.85: x, y, z = GX, GYC, .16
        if r == "A" and 45.65 <= t < 45.8: x, y, z = HX + 1500, -1500, .35
        sh = 9 * hook_k(t) * math.sin((t % END) * 61)
        for T in (11.88, 12.44, 31.41): sh += 22 * max(0, 1 - abs(t - T - .1) / .35) * math.sin(t * 60)
        return CC.View(x + 2 * math.sin(t * .9) + sh, y + 2 * math.sin(t * 1.1), z, 0)
CAM = Cam()

def world(c, t, v):
    r = region(t)
    if r == "A": island(c, t, v)
    elif r == "B": board(c, t, v)
    else: globe(c, t, v)
def S_world(c, lt): v = CAM(lt); world(c, lt, v)

# ------------------------------------------------ UI
def card(c, x0, y0, x1, y1, a=1.0): rr(c, x0, y0, x1, y1, 32); c.set_source_rgba(.04, .06, .15, .84 * a); c.fill()
def clouds_wipe(c, t):
    """Flying up through (and back down out of) the storm clouds between the island, the map and the planet."""
    for T, dur in ((23.5, .45), (41.8, .35), (45.65, .45)):
        d = t - T
        if -dur < d < dur:
            a = 1 - abs(d) / dur; c.set_source_rgba(.85, .88, .92, a); c.paint()
            for i in range(14):
                cx = (i * 211) % 1080; cy = (i * 397 + d * 4000) % 2200 - 140; c.set_source_rgba(1, 1, 1, .8 * a); c.save(); c.translate(cx, cy); c.scale(1, .5); c.arc(0, 0, 260 + (i % 4) * 60, 0, 6.3); c.restore(); c.fill()
def boom_pulse(c, t):
    for T in (11.88, 12.44):
        d = t - T
        if 0 < d < .55:
            for k in range(3):
                r = 1800 + 3000 * (d + k * .06); c.set_source_rgba(1, .95, .85, .55 * (1 - d / .55)); c.set_line_width(28 - 7 * k); c.new_path(); c.arc(1080 + 1800, 900, r, math.pi * .75, math.pi * 1.25); c.stroke()
def spyglass(c, t):
    """First person through the spyglass: empty sea, left to right. No ship."""
    if not 20.5 < t < 22.95: return
    a = ease((t - 20.5) / .25) * (1 - ease((t - 22.75) / .2))
    c.save(); c.rectangle(0, 0, 1080, 1920); c.arc_negative(540, 820, 430, 0, -6.283); c.set_source_rgba(0, 0, 0, a); c.fill(); c.restore()
    c.set_source_rgba(.75, .55, .2, a); c.set_line_width(30); c.new_path(); c.arc(540, 820, 440, 0, 6.3); c.stroke()
    c.set_source_rgba(1, 1, 1, .3 * a); c.set_line_width(3); c.move_to(450, 820); c.line_to(630, 820); c.move_to(540, 730); c.line_to(540, 910); c.stroke()
    fl = max(0.0, 1 - abs(t - 21.55) / .18)
    if fl > 0: c.save(); c.arc(540, 820, 430, 0, 6.3); c.clip(); c.set_source_rgba(.85, .9, 1, .55 * fl * a); c.paint(); c.restore()
    c.set_source_rgba(.55, .38, .12, a); c.move_to(300, 1920); c.line_to(420, 1230); c.line_to(660, 1230); c.line_to(780, 1920); c.close_path(); c.fill()       # the spyglass tube in your hands
    for hx_, hy_ in ((380, 1500), (700, 1500)): c.set_source_rgba(*YOU["skin"], a); c.save(); c.translate(hx_, hy_); c.scale(1, 1.3); c.arc(0, 0, 90, 0, 6.3); c.restore(); c.fill()
def quote(c, t):
    if not 17.85 < t < 20.1: return
    a = ease((t - 17.9) / .2) * (1 - ease((t - 19.9) / .2)); n = int(len(QUOTE) * cl((t - 17.9) / 1.6))
    rr(c, 70, 190, 1010, 440, 24); c.set_source_rgba(.95, .9, .78, .95 * a); c.fill()
    c.select_font_face("Gelasio", 1, 0); c.set_font_size(56); c.set_source_rgba(.15, .12, .3, a)
    e = c.text_extents(QUOTE); c.move_to(540 - e[2] / 2, 300); c.show_text(QUOTE[:n])
    c.select_font_face("Poppins", 0, 1); c.set_font_size(30); c.set_source_rgba(.35, .3, .25, a); c.move_to(130, 395); c.show_text("- James Wallis, chief of police, Rodrigues, Aug 1883")
QUOTE = "\u201clike the distant roar of heavy guns\u201d"
def clock(c, t):
    if not 25.3 < t < 27.05: return
    a = ease((t - 25.3) / .2) * (1 - ease((t - 26.85) / .2)); h = 4 * ease((t - 25.3) / .95)
    card(c, 290, 210, 790, 470, a); text(c, "SOUND TRAVEL TIME", 540, 270, 36, (.8, .9, 1)); outline_text(c, f"{h:.1f} HOURS", 540, 390, 90, "#ffcf6a", 10)
def decibels(c, t):
    if not 34.3 < t < 38.85: return
    a = ease((t - 34.35) / .25) * (1 - ease((t - 38.65) / .2)); card(c, 70, 190, 1010, 560, a)
    k1 = ease((t - 34.5) / .6); k2 = ease((t - 37.0) / .5)
    text(c, "160 KM AWAY", 260, 270, 38, (1, .85, .5), "l") if False else None
    text(c, "BATAVIA GASWORKS, 160 KM AWAY", 120, 280, 40, (1, .85, .5), "l")
    rr(c, 120, 300, 120 + 830 * k1, 380, 18); c.set_source_rgba(.95, .35, .2, a); c.fill(); outline_text(c, "172+ dB", 540, 365, 60, "#ffffff", 8)
    if k2 > 0:
        text(c, "JACKHAMMER", 120, 450, 40, (.8, .9, 1), "l"); rr(c, 120, 470, 120 + 400 * k2, 530, 16); c.set_source_rgba(.5, .7, .95, a); c.fill()
        outline_text(c, "100 dB", 320, 520, 46, "#ffffff", 7)
        jx, jy = 600 + 6 * math.sin(t * 60), 500                                                     # a little jackhammer, rattling
        c.set_source_rgba(.85, .85, .9, a); rr(c, jx - 18, jy - 60, jx + 18, jy + 10, 6); c.fill(); c.rectangle(jx - 50, jy - 66, 100, 14); c.fill(); c.set_source_rgba(.4, .4, .45, a); c.rectangle(jx - 5, jy + 10, 10, 30); c.fill()
    if t > 37.7: tag(c, 540, 1270, "\u2248 4,000\u00d7 THE AIR PRESSURE", cl((t - 37.75) / .2), 54, "#ffcf6a")
def labels(c, t):
    if 6.1 < t < 7.4: tag(c, 540, 330, "27 AUGUST 1883", cl((t - 6.15) / .2), 64, "#ffffff")
    if 7.6 < t < 9.8: tag(c, 540, 330, "RODRIGUES: ABOUT 18 KM LONG", cl((t - 7.65) / .2), 54, "#ffcf6a")
    if 29.7 < t < 32.1:
        tag(c, 540, 290, "\u201cTHE EAR-DRUMS OF OVER HALF", cl((t - 29.75) / .2), 48, "#ffcf6a"); tag(c, 540, 362, "MY CREW HAVE BEEN SHATTERED\u201d", cl((t - 29.85) / .2), 48, "#ffcf6a")
        tag(c, 540, 435, "- the ship's captain, 1883", cl((t - 30.0) / .2), 42, "#ffffff")
    if 39.3 < t < 41.7: tag(c, 540, 330, "HEARD ACROSS 1/13 OF THE EARTH", cl((t - 39.35) / .2), 54, "#ffcf6a")
    if 42.0 < t < 45.4:
        n = 0 if t < 42.0 else min(3, int((t - 41.9) / 1.15) + 1)
        outline_text(c, f"LAP {n}" + (" ... AND MORE" if t > 44.9 else ""), 540, 330, 80, "#ffcf6a", 10)
        text(c, "THE AIR-PRESSURE WAVE", 540, 410, 40, (1, 1, 1))
    if 45.95 < t < 52.2:
        dn = 1 + int((t - 45.9) / 1.575); tag(c, 540, 330, f"DAY {dn}", 1.0, 70, "#ffffff")
    if 48.5 < t < 49.75:
        a = math.sin(math.pi * (t - 48.5) / 1.25); c.save(); c.translate(540, 520); c.set_source_rgba(1, 1, 1, a); c.set_line_width(14); c.set_line_cap(1)
        c.move_to(-90, -40); c.line_to(-40, -40); c.line_to(10, -90); c.line_to(10, 90); c.line_to(-40, 40); c.line_to(-90, 40); c.close_path(); c.fill()
        c.set_source_rgba(.95, .25, .2, a); c.move_to(60, -50); c.line_to(150, 50); c.move_to(150, -50); c.line_to(60, 50); c.stroke(); c.restore()
def U_world(c, t):
    boom_pulse(c, t); spyglass(c, t); quote(c, t); clock(c, t); decibels(c, t); labels(c, t); clouds_wipe(c, t)
def title(c):
    rr(c, 60, 60, 1020, 300, 36); c.set_source_rgba(.04, .06, .15, .82); c.fill()
    outline_text(c, "HEARD 4,800 KM AWAY", 540, 172, 82, "#ffcf6a", 12)
    outline_text(c, "THE LOUDEST SOUND EVER RECORDED", 540, 258, 46, "#ffffff", 8)

# ------------------------------------------------ captions
PHRASES = ["This sound", "was so loud...", "people heard it", "four thousand", "eight hundred", "kilometres away.", "And you're", "one of them.", "It's eighteen", "eighty-three,",
           "on a tiny island", "in the middle", "of the Indian Ocean.", "A stormy night.", "Then you hear it.", "Boom.", "Boom.", "Far out at sea.", "And it's not", "finished with you.",
           "The chief of police", "writes down", "what it sounds like...", "\"the distant roar", "of heavy guns.\"", "You look out", "at the water.", "No ship.", "Nothing out there", "at all.",
           "Because that sound", "left a volcano", "called Krakatoa...", "four hours ago.", "Closer in,", "on a ship", "sixty-four kilometres", "from the volcano,", "sailors' eardrums", "burst.",
           "A city", "one hundred and sixty", "kilometres away", "measured over", "one hundred and seventy", "decibels.", "A jackhammer", "is about one hundred.", "More than", "fifty places heard it.",
           "But it kept going.", "The pressure wave", "rolled around", "the entire planet...", "more than three times.", "For days,", "it keeps sweeping", "back over your island.", "Too quiet", "to hear now.",
           "But instruments", "still twitch", "every time", "it passes...", "because..."]
import re as _re
def _n(ph): return sum(len([p for p in _re.split(r"(?<=[A-Za-z])-(?=[A-Za-z])", w) if _re.sub(r"[^A-Za-z']", "", p)]) for w in ph.split())
def build_caps():
    out, i = [], 0
    for ph in PHRASES: n = _n(ph); out.append((i, i + n - 1)); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAP = build_caps()
def caption(c, t):
    c.save(); r = karaoke(c, t, WORDS, CAP, END, y=1420, maxw=760); c.restore(); return r

TITLE_UNTIL = 2.2
SHOTS = [(0.0, "world", S_world, None), (END - .35, "loop", None, None)]
_base = CC.make_frame(SHOTS, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))
def frame(i):
    t = i / CC.FPS; img = _base(i)
    if t < END - .35:
        a, b = CAM(max(0, t - 1 / 30)), CAM(t); sp = abs(b.x - a.x) * b.z; sv = abs(b.y - a.y) * b.z
        jump = any(abs(t - T) < .2 for T in JUMPS) or 23.3 < t < 23.7
        if sp > 40 and not jump: img = cv2.blur(img, (int(min(16, sp * .15)) | 1, 1))
        if sv > 40 and not jump: img = cv2.blur(img, (1, int(min(9, sv * .08)) | 1))
    img = Q.grade(np.ascontiguousarray(img), 0.0)
    if t < END - .35:
        for T in (11.88, 12.44, 25.3, 31.41, 37.0): img = punch(img, t, T)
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
        cv2.imwrite(os.environ.get("OUT", "/tmp/kr.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "krak", "/home/claude/krak_v.mp4", only)
