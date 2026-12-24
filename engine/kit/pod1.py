"""'1,000,000 Years Later' PART 1: a short film. Narrator (Daniel) + him (Hale). Grown-up look, the camera flies between sets.
python3 pod1.py beats | sheet t1 t2 ... | render   (ONLY=a,b to re-render a range)"""
import sys, os, math, json
sys.path.insert(0, "/home/claude/kit")
import mil as M
from mil import (act, POSE, shadow, glow, punch, karaoke, tag, outline_text, cairo, H_, Art, OLC, P, SD, CC, acting, kf,
                 ease, back, win, rr, col, mix, fill, vgrad, cl, text, random_casual, guy, base, MUMK, OL_, plaza)
import numpy as np, cv2

WORDS = [[x[0], x[1], x[2]] for x in json.load(open("/home/claude/pod/words.json"))]
END = 33.6                                   # the visuals' own clock (old timeline); the film runs on NEW_END via the warp below
NEW_END = 46.0
GY = 1800
WARP = [(0, 0), (2.4, 1.3), (4.6, 2.98), (7.45, 5.25), (9.25, 6.9), (10.7, 7.95), (11.0, 8.3), (13.2, 9.75), (15.5, 10.4), (17.9, 11.0), (18.2, 11.05),
        (20.5, 13.12), (21.0, 13.6), (23.6, 16.2), (25.3, 17.7), (26.35, 19.01), (28.3, 20.35), (29.5, 21.55), (30.4, 22.45), (32.1, 23.75), (34.6, 25.17),
        (36.25, 26.55), (38.25, 28.45), (39.5, 29.38), (41.95, 30.33), (43.9, 31.85), (46.0, 33.6)]
TALK = [(13.2, 13.95), (25.3, 27.5), (28.5, 29.45), (30.4, 31.2), (32.15, 33.1), (34.65, 35.4)]   # his quoted lines: his mouth moves
def talking(t):
    tn = new_of(t); return any(a <= tn < b for a, b in TALK) and int(tn * 9) % 2 == 0
def old_of(tn): return float(np.interp(tn, [a for a, b in WARP], [b for a, b in WARP]))
def new_of(to): return float(np.interp(to, [b for a, b in WARP], [a for a, b in WARP]))

BEATS = [(0.0, "CITY frame 1: a future city at blue hour, '1,000,000 YEARS LATER', PART 1"),
         (1.3, "POV: your eyes open inside a sleep pod (blurry frosted glass, blinking lights)"),
         (5.25, "YOUR BEDROOM: the empty, unmade bed (you're not in your bed)"),
         (6.9, "YOUR HOUSE on a normal street (or in your house)"),
         (7.95, "POD HALL: pshhh, the pod door slides open, cold smoke, you're standing inside"),
         (9.75, "'Where am I?' you look left, right"),
         (11.0, "you step out and look around"),
         (13.2, "the camera flies down the row of pods, people asleep inside; cranes back: a wall of hundreds"),
         (17.7, "you pace, stressed: 'What is this? Where the hell am I?'"),
         (21.55, "flash: you, asleep in your own bed last night"),
         (22.45, "'...and now I'm here'"),
         (23.75, "close-up: 'It must be a dream. It must be.'"),
         (26.55, "you turn to your pod"),
         (28.45, "the pod's screen: SLEPT FOR ... the counter rolls to 1,000,000 YEARS"),
         (30.33, "close-up, shocked: 'one million years?!'"),
         (31.85, "pull back out of the hall's window to the city = frame 1 (loop)")]

# ------------------------------------------------ cast
YOU = M.YOU
YX = 4760                                   # where you end up pacing / the close-ups
POD0 = 4020                                 # your pod
PODS = [3400 + 620 * i for i in range(11)]  # the front row
SLEEP_ST = []
_skins = ["#e2b08e", "#8d5a3e", "#c68863", "#d9a07c", "#6e4a32", "#e8bc98", "#b98060", "#a8714f", "#f0c8a8", "#7a5038", "#d8a888"]
for i, x in enumerate(PODS):
    d = guy(200 + i) if i % 2 else random_casual("mom", 300 + i, MUMK)
    d = base(d, skin=H_(_skins[i % len(_skins)]), glasses=False); d.update(arm_u=150, arm_f=130) if i % 2 else None
    SLEEP_ST.append(("man" if i % 2 else "mom", d))
POSE["STIFF"] = dict(L=(6, 3, False), R=(6, 3, False))

# ------------------------------------------------ helpers
def pod_at(c, t, x, fy, s=1.0, open_k=0.0, sleeper=None, lit=1.0, glass_a=.55):
    c.save(); c.translate(x, fy); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, .25); c.save(); c.translate(0, 6); c.scale(330, 40); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    rr(c, -250, -1180, 250, 0, 200); fill(c, mix("#dfe6ee", "#5a6a7a", 1 - lit)); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(5); c.stroke()
    rr(c, -200, -1120, 200, -40, 170); g = cairo.LinearGradient(0, -1120, 0, 0); g.add_color_stop_rgb(0, *mix((.35, .7, .85), (.1, .2, .3), 1 - lit)); g.add_color_stop_rgb(1, *mix((.6, .85, .95), (.15, .25, .35), 1 - lit)); c.set_source(g); c.fill()
    c.restore()
    if sleeper: sleeper()
    c.save(); c.translate(x, fy); c.scale(s, s)
    for k, yy in enumerate((-900, -760, -620)):
        c.set_source_rgba(.4, .95, .9, (.5 + .5 * (math.sin(t * 5 + k + x) > 0)) * lit); c.arc(225, yy, 9, 0, 6.3); c.fill()
    dx = 440 * open_k
    rr(c, -200 + dx, -1120, 200 + dx, -40, 170); c.set_source_rgba(.82, .93, 1, glass_a); c.fill_preserve(); c.set_source_rgba(*OL_, .9); c.set_line_width(4); c.stroke()
    c.set_source_rgba(1, 1, 1, .35)
    for k in range(9): c.new_path(); c.arc(-150 + dx + (k * 47) % 300, -1000 + (k * 131) % 900, 14 + 6 * (k % 3), 0, 6.3); c.fill()
    c.set_source_rgba(1, 1, 1, .45); c.set_line_width(10); c.move_to(-130 + dx, -980); c.line_to(-60 + dx, -1060); c.stroke()
    c.restore()
def mini_pod(c, t, x, fy, s, k, dark):
    """Small pod for the upper tiers, with a sleeping silhouette behind frosted glass."""
    c.save(); c.translate(x, fy); c.scale(s, s)
    rr(c, -250, -1180, 250, 0, 200); fill(c, mix("#c9d2dc", "#2a3440", dark)); c.fill()
    rr(c, -200, -1120, 200, -40, 170); fill(c, mix("#5fb0cc", "#1a3040", dark)); c.fill()
    sk = mix(_skins[k % len(_skins)], "#1a2430", dark * .8); cl_ = mix(["#3e5a7a", "#7a4a5a", "#4a6a4a", "#6a5a3a"][k % 4], "#1a2430", dark * .8)
    c.set_source_rgb(*cl_); rr(c, -110, -760, 110, -60, 60); c.fill(); c.set_source_rgb(*sk); c.save(); c.translate(0, -860); c.scale(80, 92); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()
    c.set_source_rgba(.85, .95, 1, .4); rr(c, -200, -1120, 200, -40, 170); c.fill()
    c.set_source_rgba(.4, .95, .9, (.4 + .6 * (math.sin(t * 4 + k * 1.7) > 0)) * (1 - dark * .6)); c.arc(225, -800, 12, 0, 6.3); c.fill()
    c.restore()
def steam(c, t, x, fy, k=1.0, big=1.0):
    for i in range(18):
        p = ((t * .45 + i / 18) % 1); sx = x - 280 + (i * 97) % 560 + 50 * math.sin(t * 1.3 + i); sy = fy - 60 - 820 * p * big
        c.set_source_rgba(.92, .97, 1, .38 * (1 - p) * k); c.new_path(); c.arc(sx, sy, (70 + 160 * p) * big, 0, 6.3); c.fill()
def floor_fog(c, t, x0, x1, k):
    for i in range(14):
        X = x0 + ((i * 337 + t * 60) % (x1 - x0)); c.set_source_rgba(.9, .96, 1, .18 * k); c.save(); c.translate(X, GY - 30); c.scale(260, 60); c.new_path(); c.arc(0, 0, 1, 0, 6.3); c.restore(); c.fill()

# ------------------------------------------------ CITY (frame 1 + the end)
HALLWIN = (1150, 1380)
def city(c, t, v, x0, x1):
    plaza(c, t, v, x0, x1)
    g = cairo.LinearGradient(0, -2600, 0, 1900); g.add_color_stop_rgba(0, .01, .03, .12, .72); g.add_color_stop_rgba(.7, .02, .05, .16, .42); g.add_color_stop_rgba(1, .02, .05, .16, .25)
    c.set_source(g); c.rectangle(x0, -2600, x1 - x0, 4600); c.fill()
    for i, (x, top, w, k) in enumerate(M.TOWERS):                                             # neon edges + lit windows on every tower
        if x + w < x0 or x - w > x1: continue
        c.set_source_rgba(.45, .95, 1, .55); c.set_line_width(4); rr(c, x - w / 2, top, x + w / 2, GY, 40); c.stroke()
        r_ = np.random.default_rng(i)
        for yy in np.arange(top + 60, GY - 120, 46):
            for xx in np.arange(x - w / 2 + 18, x + w / 2 - 18, 26):
                if r_.uniform() < .38: c.set_source_rgba(1, .88, .6, .5 + .4 * r_.uniform()); c.rectangle(xx, yy, 9, 13); c.fill()
        c.set_source_rgba(1, .3, .3, .5 + .5 * (math.sin(t * 3 + i) > 0)); c.arc(x, top - 8, 7, 0, 6.3); c.fill()
    for j in range(9):                                                                        # flying craft with light trails
        sp = (140 + 60 * (j % 3)) * (1 if j % 2 else -1); yy = 150 + 140 * j + 20 * math.sin(t + j)
        X = ((j * 431 + sp * t) % 3800) - 700
        g = cairo.LinearGradient(X - .9 * sp, 0, X, 0); g.add_color_stop_rgba(0, .5, .95, 1, 0); g.add_color_stop_rgba(1, .7, .98, 1, .8)
        c.set_source(g); c.set_line_width(5); c.move_to(X - .9 * sp, yy); c.line_to(X, yy); c.stroke()
        c.set_source_rgb(1, 1, 1); rr(c, X - 22, yy - 9, X + 22, yy + 9, 9); c.fill()
    hx, hy = HALLWIN                                                                        # the pod hall: a big dome-topped building, one huge window
    c.save(); c.new_path(); c.translate(hx, 1800); c.scale(1, .9); c.arc(0, 0, 720, math.pi, 2 * math.pi); c.restore(); fill(c, "#1e2838"); c.fill()
    c.set_source_rgba(.4, .95, .95, .7); c.set_line_width(6); c.new_path(); c.save(); c.translate(hx, 1800); c.scale(1, .9); c.arc(0, 0, 720, math.pi, 2 * math.pi); c.restore(); c.stroke()
    glow(c, hx, hy, 520, "#5fe0e8", .45)
    c.save(); c.new_path(); c.arc(hx, hy, 230, 0, 6.3); c.clip(); vgrad(c, hx - 230, hy - 230, hx + 230, hy + 230, [(0, "#1d5a6e"), (1, "#0e2a38")])
    for k in range(-3, 4):                                                                  # rows of tiny pods seen through it
        for r in range(3): c.set_source_rgba(.6, .95, 1, .8); rr(c, hx + k * 62 - 18, hy - 150 + r * 110, hx + k * 62 + 18, hy - 70 + r * 110, 14); c.fill()
    c.restore(); c.set_source_rgba(.75, .95, 1, .9); c.set_line_width(10); c.new_path(); c.arc(hx, hy, 230, 0, 6.3); c.stroke()
    text(c, "SLEEP HALL 7", hx, hy + 300, 44, (.6, .95, 1))

# ------------------------------------------------ BEDROOM (now, and last night)
BR = -2400
def bedroom(c, t, night=False):
    x0, x1 = BR - 900, BR + 900
    vgrad(c, x0, 300, x1, GY, [(0, "#e9dcc8" if not night else "#2a3048"), (1, "#d8c8b0" if not night else "#1e2236")])
    vgrad(c, x0, GY, x1, 2700, [(0, "#9a7a5a" if not night else "#3a3040"), (1, "#7a5a40" if not night else "#2a2230")])
    wx = BR + 380; c.set_source_rgb(*((.75, .88, .98) if not night else (.08, .1, .22))); rr(c, wx - 200, 700, wx + 200, 1200, 10); c.fill()
    c.set_source_rgba(1, 1, 1, .9); c.set_line_width(14); c.rectangle(wx - 200, 700, 400, 500); c.stroke(); c.move_to(wx, 700); c.line_to(wx, 1200); c.move_to(wx - 200, 950); c.line_to(wx + 200, 950); c.stroke()
    if night:
        c.set_source_rgb(1, .97, .85); c.arc(wx + 90, 800, 34, 0, 6.3); c.fill()
    else: glow(c, wx, 950, 600, "#fff4d6", .35)
    bx0, bx1, top = BR - 620, BR + 60, GY - 300                                                  # the bed
    rr(c, bx0 - 30, top - 260, bx0 + 20, GY, 12); fill(c, "#8a5a3a" if not night else "#3a2a30"); c.fill()   # headboard
    rr(c, bx0, top, bx1, GY - 90, 16); fill(c, "#f4f0e8" if not night else "#8a90a8"); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.set_line_width(4); c.stroke()
    c.set_source_rgb(*col("#8a5a3a" if not night else "#3a2a30")); c.rectangle(bx0, GY - 90, bx1 - bx0, 30); c.fill(); c.rectangle(bx0, GY - 60, 24, 60); c.rectangle(bx1 - 24, GY - 60, 24, 60); c.fill()
    rr(c, bx0 + 30, top - 70, bx0 + 230, top + 10, 36); fill(c, "#ffffff" if not night else "#b8bcd0"); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()   # pillow
    if night:                                                                                    # you, asleep: head on the pillow, duvet up to your chin
        c.save(); c.rectangle(bx0 + 20, top - 260, 236, 330); c.clip(); c.translate(bx0 - 77, top - 45); c.rotate(-math.pi / 2)
        act(c, "man", YOU, 0, 760, .72, t, "sleep", POSE["STIFF"], 2, shadow_w=False); c.restore()
        c.set_source_rgb(.35, .42, .62); c.move_to(bx0 + 230, top - 40); c.curve_to(bx0 + 400, top - 90, bx1 - 80, top - 60, bx1, top - 20); c.line_to(bx1, GY - 95); c.line_to(bx0 + 230, GY - 95); c.close_path(); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()
    else:                                                                                        # duvet thrown back: nobody in it
        c.set_source_rgb(.45, .54, .72); c.move_to(bx0 + 420, top + 4); c.line_to(bx1, top + 4); c.line_to(bx1, GY - 95); c.line_to(bx0 + 330, GY - 95); c.close_path(); c.fill_preserve(); c.set_source_rgba(*OL_, 1); c.stroke()
        c.set_source_rgb(.55, .64, .82); c.move_to(bx0 + 420, top + 4); c.line_to(bx0 + 520, top + 4); c.line_to(bx0 + 440, GY - 95); c.line_to(bx0 + 330, GY - 95); c.close_path(); c.fill()
        c.set_source_rgba(.8, .78, .72, .6); c.set_line_width(4)
        for k in range(3): c.move_to(bx0 + 60 + k * 90, top + 30); c.curve_to(bx0 + 120 + k * 90, top + 60, bx0 + 160 + k * 90, top + 20, bx0 + 230 + k * 90, top + 50); c.stroke()
    P.picture(c, BR - 300, 900, 1.0, "landscape")
def house_street(c, t, x0, x1):
    vgrad(c, x0, -2600, x1, GY, [(0, "#7fb0dc"), (.8, "#d8e8f0"), (1, "#e8f0f0")])
    for i, (x, cc) in enumerate(((-5900, "#c98a6a"), (-5450, "#9aa8b8"), (-5000, "#e2734a"), (-4550, "#b8a888"), (-4100, "#8aa898"))):
        if x0 - 500 < x < x1 + 500: P.house(c, x, GY - 20, 1.0 if i != 2 else 1.12, col=cc, storeys=2)
    for x in (-5680, -5230, -4320):
        if x0 - 300 < x < x1 + 300: P.tree(c, x, GY - 20, 1.0, "round", "#4a9a62")
    vgrad(c, x0, GY - 20, x1, 2700, [(0, "#c9c3b8"), (1, "#8a847a")])
    c.set_source_rgba(1, 1, 1, .7); c.set_line_width(10); c.set_dash([60, 50]); c.move_to(x0, 2300); c.line_to(x1, 2300); c.stroke(); c.set_dash([])

# ------------------------------------------------ POD HALL
TIERS = [(GY - 1300, .78, .35), (GY - 2320, .78, .55), (GY - 3340, .78, .7), (GY - 4360, .78, .82)]
def hall(c, t, v, x0, x1, y0, y1):
    vgrad(c, x0, y0 - 10, x1, GY, [(0, "#050a14"), (.6, "#0c1828"), (1, "#14283a")])
    for (ty, s, dark) in TIERS:                                                               # tiers of pods up the wall
        if ty > y1 + 50 or ty - 1180 * s < y0 - 50: continue
        c.set_source_rgba(.3, .5, .6, .5 * (1 - dark)); c.rectangle(x0, ty + 4, x1 - x0, 14); c.fill()
        for i, x in enumerate(range(3100 + (int(ty) % 3) * 90, 12000, 480)):
            if x0 - 300 < x < x1 + 300: mini_pod(c, t, x, ty, s, i + int(ty), dark)
        c.set_source_rgba(.4, .95, .95, .45 * (1 - dark)); c.rectangle(x0, ty + 18, x1 - x0, 4); c.fill()
    for X in range(3000, 12000, 900):                                                         # ceiling light strips
        if x0 - 400 < X < x1 + 400: glow(c, X, y0 + 60, 400, "#5fe0e8", .12)
    vgrad(c, x0, GY - 10, x1, 2800, [(0, "#1a3040"), (1, "#0a141e")])
    c.set_source_rgba(.4, .95, .95, .5 + .15 * math.sin(t * 2)); c.rectangle(x0, GY - 14, x1 - x0, 6); c.fill()
    for i, x in enumerate(PODS):
        if not (x0 - 400 < x < x1 + 400): continue
        if x == POD0: continue
        kind, st = SLEEP_ST[i]
        pod_at(c, t, x, GY, 1.0, 0.0, sleeper=lambda kind=kind, st=st, x=x, i=i: act(c, kind, st, x, GY - 50, .88, t, "sleep", POSE["STIFF"], 90 + i, shadow_w=False))
    # your pod
    ok = ease((t - 8.3) / .6) if t < 26 else 1.0
    inside = 7.9 < t < 11.25
    pod_at(c, t, POD0, GY, 1.0, ok, sleeper=(lambda: you_in_pod(c, t)) if inside else None, glass_a=.55)
    if 8.2 < t < 13.5: steam(c, t, POD0, GY, ease((t - 8.25) / .3) * (1 - ease((t - 12.5) / 1.0)), 1.2)
    floor_fog(c, t, x0, x1, .6 + .4 * win(t, 8.3, 14.0, .5))
    console(c, t)
def you_in_pod(c, t):
    ex = "sleep" if t < 8.55 else ("tired" if t < 9.3 else ("unsure" if (9.75 <= t < 9.95 and not talking(t)) else "shocked"))
    if new_of(t) >= 13.2 and any(a <= new_of(t) < b for a, b in TALK): ex = "shocked" if talking(t) else "unsure"
    lk = (POD0 - 400, 1050) if 9.9 < t < 10.4 else ((POD0 + 400, 1050) if 10.4 <= t < 11.0 else (POD0, 1200))
    acting.LIGHT = dict(x=POD0 + 600, shade=.25, rim=(.5, 1, .97), rim_a=.5, rim_w=6)
    act(c, "man", YOU, POD0, GY - 40, .95, t, ex, POSE["STIFF"] if t < 9.7 else POSE["NERVOUS"], 2, look_at=lk, shadow_w=False)
    acting.LIGHT = None
PANEL = (POD0, GY - 1270)
def console(c, t):
    px, py = PANEL
    c.set_source_rgb(.2, .26, .32); c.rectangle(px - 60, py + 70, 120, 40); c.fill()
    rr(c, px - 150, py - 85, px + 150, py + 85, 16); fill(c, "#0c1620"); c.fill_preserve(); c.set_source_rgba(.4, .95, .95, .9); c.set_line_width(4); c.stroke()
    c.select_font_face("Poppins", 0, 1)
    if t < 28.5:
        c.set_font_size(26); c.set_source_rgba(.5, .95, .95, .8); e = c.text_extents("SLEEPING"); c.move_to(px - e[2] / 2, py - 20); c.show_text("SLEEPING" if t < 8.3 else "AWAKE")
        c.set_font_size(20); c.set_source_rgba(.5, .95, .95, .5); e = c.text_extents("POD 2041"); c.move_to(px - e[2] / 2, py + 30); c.show_text("POD 2041")
    else:
        u = ease((t - 28.6) / 1.35); val = int(round(1_000_000 * u)); s = f"{val:,}"
        c.set_font_size(26); c.set_source_rgba(.6, .95, 1, 1); e = c.text_extents("SLEPT FOR"); c.move_to(px - e[2] / 2, py - 40); c.show_text("SLEPT FOR")
        c.set_font_size(58); c.set_source_rgba(1, .85, .4, 1); e = c.text_extents(s); c.move_to(px - e[2] / 2, py + 22); c.show_text(s)
        c.set_font_size(30); c.set_source_rgba(.6, .95, 1, 1); e = c.text_extents("YEARS"); c.move_to(px - e[2] / 2, py + 64); c.show_text("YEARS")
        if t > 29.95: glow(c, px, py, 170, "#ffd36a", .3 * (.6 + .4 * math.sin(t * 9)))
def you_out(c, t):
    """You, out of the pod: stepping out, looking round, pacing, close-ups, turning to the pod."""
    acting.LIGHT = dict(x=4900, shade=.25, rim=(.5, 1, .97), rim_a=.5, rim_w=6)
    tk = any(a <= new_of(t) < b for a, b in TALK); mo = ("shocked" if talking(t) else "unsure")
    if 11.25 <= t < 12.3:                                                                        # step out (side view)
        x = POD0 + 260 * ease((t - 11.25) / 1.0); SD.draw(c, "man", dict(YOU), x, (t - 11.25) * 1.3, "walk", "shocked", GY)
    elif 12.3 <= t < 17.7:
        x = POD0 + 260; lk = (x - 500, 1000) if t < 12.75 else ((x + 600, 900) if t < 15.5 else (x + 300, 400))
        act(c, "man", YOU, x, GY, 1.0, t, "shocked", POSE["NERVOUS"] if t < 14 else POSE["CHEEKS"], 2, look_at=lk)
    elif 17.7 <= t < 23.75:
        segs = [(17.7, 18.9, POD0 + 260, YX + 120), (18.9, 20.35, None, None), (20.35, 21.55, YX + 120, YX - 150), (22.45, 23.75, YX - 150, YX)]
        drawn = False
        for a, b, xa, xb in segs:
            if a <= t < b:
                if xa is None: act(c, "man", YOU, YX + 120, GY, 1.0, t, mo if tk else "shocked", POSE["HANDS_UP"], 2, look_at=(YX + 120, 700))
                else:
                    x = xa + (xb - xa) * ease((t - a) / (b - a)); c.save()
                    if xb < xa: c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0)
                    SD.draw(c, "man", dict(YOU), x, (t - a) * 1.4, "walk", mo if tk else "scared", GY); c.restore()
                drawn = True
        if not drawn and not (21.55 <= t < 22.45): act(c, "man", YOU, YX, GY, 1.0, t, "scared", POSE["NERVOUS"], 2)
    elif 23.75 <= t < 26.55:
        eyes = mo if tk else ("sleep" if t < 24.6 else ("scared" if t < 25.2 else "unsure"))
        sway = .05 * math.sin((t - 23.75) * 7) * (t < 24.7)
        c.save(); c.translate(YX, GY); c.rotate(sway); c.translate(-YX, -GY)
        act(c, "man", YOU, YX, GY, 1.0, t, eyes, POSE["CHEEKS"], 2, look_at=(YX, 1500) if t < 25.2 else (YX + 200, 900)); c.restore()
    elif 26.55 <= t < 30.33:
        act(c, "man", YOU, YX, GY, 1.0, t, "unsure" if t < 28.4 else "scared", POSE["NERVOUS"], 2, face="left", look_at=PANEL)
    elif 30.33 <= t < 31.85:
        act(c, "man", YOU, YX, GY, 1.0, t, "shocked", POSE["CHEEKS"], 2, look_at=(YX, 1100))
    acting.LIGHT = None

# ------------------------------------------------ camera
FACE = (YX, GY - 852 + 210)
F1 = (1150, 760, .56)
CAMK = [(0, *F1), (1.27, 1150, 740, .6),
        (1.3, 4700, 1250, .95), (5.2, 4700, 1240, 1.0),                                          # POV inside the pod
        (5.25, BR - 200, 1420, 1.0), (6.85, BR - 240, 1440, 1.12),                               # your bedroom
        (6.9, -5000, 1470, .95), (7.9, -5000, 1500, 1.05),                                       # your house
        (7.95, POD0, 1180, 1.12), (9.7, POD0, 1160, 1.18), (10.75, POD0, 1130, 1.26),            # the pod opens; where am I?
        (11.05, POD0 + 150, 1230, 1.0), (13.0, POD0 + 300, 1250, .98),                           # step out, look around
        (13.6, 5800, 1250, .9), (15.4, 8300, 1250, .9),                                          # down the row
        (16.2, 7200, -500, .36), (17.6, 6900, -600, .35),                                        # crane back: the wall of pods
        (17.7, YX, 1240, 1.0), (21.5, YX, 1230, 1.06),                                           # pacing
        (21.55, BR - 300, 1480, 1.25), (22.4, BR - 330, 1490, 1.35),                             # flash: asleep in your own bed
        (22.45, YX, 1240, 1.06), (23.7, YX, 1240, 1.12),
        (23.75, FACE[0], FACE[1] + 60, 2.0), (26.5, FACE[0], FACE[1] + 40, 2.25),                # it must be a dream
        (26.55, YX - 260, 1120, .9), (28.4, YX - 320, 1060, .98),                                # you turn to your pod
        (28.45, PANEL[0], PANEL[1], 3.0), (30.3, PANEL[0], PANEL[1], 3.35),                      # the screen
        (30.33, FACE[0], FACE[1] + 70, 2.0), (31.8, FACE[0], FACE[1] + 80, 2.3),                 # one million years?!
        (31.85, HALLWIN[0], HALLWIN[1], 3.4), (33.15, *F1), (END, *F1)]                          # out through the window: frame 1
JUMPS = (1.3, 5.25, 6.9, 7.95, 13.6, 17.7, 21.55, 22.45, 23.75, 26.55, 28.45, 30.33, 31.85)
class Cam:
    def __call__(s, t):
        x = kf([(a, b) for a, b, _, _ in CAMK], t); y = kf([(a, b) for a, _, b, _ in CAMK], t); z = kf([(a, b) for a, _, _, b in CAMK], t)
        return CC.View(x + 2 * math.sin(t * .9), y + 2 * math.sin(t * 1.1), max(.3, z), 0)
CAM = Cam()
def vbox(v): return v.x - 560 / v.z, v.x + 560 / v.z, v.y - 990 / v.z, v.y + 990 / v.z

def world(c, t, v):
    x0, x1, y0, y1 = vbox(v)
    if t < 1.3 or t >= 31.85: city(c, t, v, x0, x1); return
    if 5.25 <= t < 6.9: bedroom(c, t); return
    if 21.55 <= t < 22.45: bedroom(c, t, night=True); return
    if 6.9 <= t < 7.95: house_street(c, t, x0, x1); return
    hall(c, t, v, x0, x1, y0, y1)
    if t >= 11.25: you_out(c, t)
def S_world(c, lt):
    v = CAM(lt); world(c, lt, v)
    if 1.3 <= lt < 5.25:                                                                         # inside the pod: frosted glass, your eyelids
        M.pod_rim(c, lt, fog=.35 + .4 * (1 - ease((lt - 3.0) / 1.5)), door=0.0)
        c.save(); c.identity_matrix()
        sw = ((lt - 1.3) * .35) % 1                                                               # a light sweeping past outside
        g = cairo.LinearGradient(1080 * sw - 300, 0, 1080 * sw + 300, 0); g.add_color_stop_rgba(0, .4, .9, 1, 0); g.add_color_stop_rgba(.5, .4, .9, 1, .22); g.add_color_stop_rgba(1, .4, .9, 1, 0)
        c.set_source(g); c.rectangle(60, 120, 960, 1680); c.fill()
        for k in range(7):                                                                        # condensation running down the glass
            x = 140 + k * 128 + 20 * math.sin(k * 3.1); y = 200 + ((lt - 1.3) * (90 + 25 * k) + k * 170) % 1500
            c.set_source_rgba(1, 1, 1, .55); c.set_line_width(5); c.move_to(x, y - 120); c.line_to(x + 3, y); c.stroke(); c.new_path(); c.arc(x + 3, y + 6, 9, 0, 6.3); c.fill()
        o = ease((lt - 1.35) / .7) * .55 if lt < 2.55 else (max(0, 1 - (lt - 2.55) / .1) * .55 if lt < 2.65 else min(1, ease((lt - 2.75) / .5)))
        if o < 1:
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.new_path(); c.save(); c.translate(540, 960); c.scale(760, 1150 * max(.001, o)); c.arc(0, 0, 1, 0, 6.3); c.restore()
            c.rectangle(0, 0, 1080, 1920); c.set_source_rgb(0, 0, 0); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        c.restore()

# ------------------------------------------------ UI
def title(c, a=1.0):
    if a <= 0: return
    c.push_group()
    g = cairo.LinearGradient(0, 330, 0, 820); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(.25, 0, 0, 0, .5); g.add_color_stop_rgba(.75, 0, 0, 0, .5); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.rectangle(0, 330, 1080, 490); c.fill()
    outline_text(c, "1,000,000 YEARS", 540, 560, 104, "#ffcf6a", 14)
    c.select_font_face("Poppins", 0, 1); c.set_font_size(78); s = "L A T E R"; e = c.text_extents(s); c.set_source_rgb(1, 1, 1); c.move_to(540 - e[2] / 2 - e[0], 680); c.show_text(s)
    c.pop_group_to_source(); c.paint_with_alpha(a)
    tag(c, 540, 790, "PART 1", a, 44, "#7fe0ff")
def labels(c, t):
    pass
def U_post(c, t):
    labels(c, t)
    if t > NEW_END - .8: title(c, ease((t - (NEW_END - .8)) / .4))

# ------------------------------------------------ captions (narrator: navy box; him: teal box)
PHR = [("You've just woken up.", 0), ("But this morning", 0), ("feels different.", 0), ("You're not in your bed...", 0), ("or in your house.", 0),
       ('"Where am I?"', 1), ("you ask.", 0), ("But nothing.", 0), ("Just silence.", 0), ("So you step out", 0), ("and look around...", 0), ("and all you see", 0),
       ("is loads of other pods,", 0), ("filled with other humans.", 0), ('"What is this?', 1), ('Where the hell am I?"', 1), ("you say.", 0),
       ('"I fell asleep in my bed...', 1), ("and now I'm here.\"", 1), ('"It must be a dream,"', 1), ("you tell yourself.", 0), ('"It must be."', 1),
       ("Then you look at your pod...", 0), ("and it says:", 0), ("slept for one million years.", 0)]
def build_caps():
    out, i = [], 0
    for ph, q in PHR:
        n = len(ph.split()); out.append((i, i + n - 1, "him" if q else "narr")); i += n
    assert i == len(WORDS), (i, len(WORDS)); return out
CAPS = build_caps()
def cap_y(t):
    if 23.75 <= t < 26.55 or 30.33 <= t < 31.85: return 1560
    if 28.45 <= t < 30.33: return 1560
    return 1400
def caption(c, t):
    to = old_of(t)
    for k, (a, b, sp) in enumerate(CAPS):
        t0 = WORDS[a][1] - .04; nxt = WORDS[CAPS[k + 1][0]][1] - .04 if k + 1 < len(CAPS) else NEW_END - .5
        t1 = min(nxt, WORDS[b][2] + .6)
        if t0 <= t < t1:
            box = (.03, .03, .10, .93) if sp == "narr" else (.02, .22, .24, .95)
            c.save(); c.translate(-40, 0); karaoke(c, t, WORDS, [(a, b)], t1, y=cap_y(to), maxw=740, box=box); c.restore()

SH = [(0.0, "world", S_world, None), (END - .35, "loop", None, None)]
TITLE_UNTIL = 1.25
_base = CC.make_frame(SH, CAM, END, lambda c, t: None, title, "world", TITLE_UNTIL, no_whip=("world",))

_VIG = {}
def grade(img, t):
    bgr = img[:, :, :3].copy(); h, w = bgr.shape[:2]
    if (h, w) not in _VIG:
        yy, xx = np.mgrid[0:h // 4, 0:w // 4].astype(np.float32); d = np.hypot((xx - w / 8) / (w / 8), (yy - h / 8) / (h / 8))
        _VIG[(h, w)] = cv2.resize(np.clip(1 - .3 * np.clip(d - .5, 0, 1) ** 1.6, 0, 1), (w, h)).astype(np.float32)[:, :, None]
    if 1.3 <= t < 3.8:                                                                            # just woken: blurry
        k = int(1 + 40 * (1 - ease((t - 1.3) / 2.5))) | 1; bgr = cv2.GaussianBlur(bgr, (k, k), 0)
    if 21.55 <= t < 22.45:                                                                         # memory flash
        g_ = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY); bgr = cv2.addWeighted(bgr, .35, cv2.cvtColor(g_, cv2.COLOR_GRAY2BGR), .65, 12)
    out = img.copy(); out[:, :, :3] = (bgr.astype(np.float32) * _VIG[(h, w)]).astype(np.uint8); return out
def zoom_blur(img, k):
    acc = img.astype(np.float32); h, w = img.shape[:2]
    for s in (1.03, 1.06, 1.1):
        z = 1 + (s - 1) * k * 2; M_ = np.float32([[z, 0, (1 - z) * w / 2], [0, z, (1 - z) * h / 2]]); acc += cv2.warpAffine(img, M_, (w, h), borderMode=cv2.BORDER_REFLECT)
    return (acc / 4).astype(np.uint8)
def frame(i):
    tn = i / CC.FPS; t = old_of(tn); img = _base(t * CC.FPS)
    if tn < NEW_END - .35:
        near = min(abs(t - j) for j in JUMPS)
        if near < .1: img = zoom_blur(img, 1 - near / .1)
        else:
            a, b = CAM(max(0, old_of(max(0, tn - 1 / 30)))), CAM(t); sp = abs(b.x - a.x) * b.z; sv = abs(b.y - a.y) * b.z
            if sp > 25: img = cv2.blur(img, (int(min(90, sp * .6)) | 1, 1))
            if sv > 25: img = cv2.blur(img, (1, int(min(90, sv * .6)) | 1))
    img = grade(np.ascontiguousarray(img), t if tn < NEW_END - .35 else 0.0)
    if tn < NEW_END - .35:
        for T in (8.32, 30.35): img = punch(img, t, T, amt=.09 if T > 30 else .06)
    img = np.ascontiguousarray(img)
    if tn < NEW_END - .35:
        s = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, CC.W, CC.H); c = cairo.Context(s)
        U_post(c, tn)
        if t >= TITLE_UNTIL: caption(c, tn)
        s.flush()
    return img

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "beats":
        for (t0, d), (t1, _) in zip(BEATS, BEATS[1:] + [(END, "")]): print(f"{new_of(t0):5.2f}-{new_of(t1):5.2f} ({new_of(t1) - new_of(t0):3.1f}s) {d}")
    elif a[1] == "sheet":
        ts = a[2:]; ims = [cv2.resize(frame(int(float(x) * CC.FPS))[:, :, :3], (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for im, x in zip(ims, ts): cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (0, 0, 0), 5); cv2.putText(im, x, (8, 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2)
        while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.environ.get("OUT", "/tmp/ps.png"), np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, NEW_END, "pod1", "/home/claude/pod1_v.mp4", only)
