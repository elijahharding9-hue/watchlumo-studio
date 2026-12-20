"""Tomorrow Is The Longest Night Of The Year. Reuses moonv.py + sungone.py helpers.
python3 longnight.py still t.. | sheet out.png | sfx out.wav | f0 f1 out.mp4 | thumb out.jpg"""
import sys, math, random, subprocess, json
sys.path.insert(0, "/home/claude/kit")
import sungone as G
import moonv as M
from sungone import *
from bro import bubble, shades
OUT = "/home/claude/longnight"; END = 39.0; FPS = 30
P0 = dict(L=(20, 10, False), R=(20, 10, False)); UP = dict(L=(150, 168, False), R=(150, 168, False)); HIP = dict(L=(42, -55, False), R=(42, -55, False)); SHR = dict(L=(30, 128, False), R=(30, 128, False))
RED = dict(ME, skin=H_("#f26d5b"))

def win(c, x, y, w, h, mode, openk=1.0):
    A = Art(c, 8, OLC); c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip()
    if mode == "dusk": c.set_source(lin(y - h / 2, y + h / 2, (0, "#3d3a8c"), (.6, "#ff8f6b"), (1, "#ffc873"))); c.paint()
    else:
        c.set_source(lin(y - h / 2, y + h / 2, (0, "#04061a"), (1, "#1b2a66"))); c.paint(); stars(c, .8, 0)
    c.set_source_rgb(*H_("#141a3d")); c.rectangle(x - w / 2, y + h * .34, w, h); c.fill(); c.restore()
    c.set_source_rgb(*OLC); c.set_line_width(34); c.rectangle(x - w / 2, y - h / 2, w, h); c.stroke(); c.set_source_rgb(1, 1, 1); c.set_line_width(20); c.rectangle(x - w / 2, y - h / 2, w, h); c.move_to(x, y - h / 2); c.line_to(x, y + h / 2); c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.stroke()
    A.limb([(x - w / 2 - 60, y - h / 2 - 34), (x + w / 2 + 60, y - h / 2 - 34)], 14, H_("#555a66")); cw = (w / 2 + 34) * (1 - .72 * openk)
    for sg in (-1, 1):
        ex = x + sg * (w / 2 + 34); ix = ex - sg * cw; A.poly([(ex, y - h / 2 - 30), (ix, y - h / 2 - 30), (ix, y + h / 2 + 46), (ex, y + h / 2 + 46)], H_("#e85d8a"), smooth=False)
        c.set_source_rgba(0, 0, 0, .16); c.set_line_width(6)
        for q in (.33, .66): xx = ex + (ix - ex) * q; c.move_to(xx, y - h / 2 - 20); c.line_to(xx, y + h / 2 + 38)
        c.stroke()
def pal(c, x, fy, s, face="bored", t=0):
    """The houseplant, with a face on its pot."""
    c.save(); c.translate(x, fy); c.rotate(.02 * math.sin(t * 1.5)); P.plant(c, 0, 0, 1.75 * s, "#e2734a"); A = Art(c, 5 * s, OLC)
    for sg in (-1, 1):
        ex, ey = sg * 34 * s, -92 * s; A.ell(ex, ey, 21 * s, 21 * s, (1, 1, 1)); A.ell(ex + 7 * s * math.sin(t * .8), ey + 5 * s, 9 * s, 10 * s, OLC, ol=False)
        if face == "bored":
            c.save(); c.rectangle(ex - 26 * s, ey - 26 * s, 52 * s, 27 * s); c.clip(); c.arc(ex, ey, 22 * s, 0, 6.3); c.set_source_rgb(*dark(H_("#e2734a"), .85)); c.fill(); c.restore(); c.set_source_rgb(*OLC); c.set_line_width(6 * s); c.move_to(ex - 23 * s, ey + 1 * s); c.line_to(ex + 23 * s, ey + 1 * s); c.stroke()
    c.set_source_rgb(*OLC); c.set_line_width(6 * s); c.set_line_cap(1); c.move_to(-20 * s, -46 * s); c.line_to(20 * s, -46 * s) if face == "bored" else c.curve_to(-8 * s, -34 * s, 8 * s, -34 * s, 20 * s, -46 * s); c.stroke(); c.restore()
def snack(c, kind, x, y, s=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 6, OLC)
    if kind == "crisps": A.poly([(-46, -130), (46, -130), (54, 0), (-54, 0)], H_("#e23b3b")); A.ell(0, -66, 32, 26, H_("#ffd23f")); c.set_source_rgb(1, 1, 1); c.rectangle(-46, -126, 92, 12); c.fill()
    elif kind == "can": A.poly([(-28, -104), (28, -104), (30, 0), (-30, 0)], H_("#3fa7ff")); A.ell(0, -104, 28, 8, H_("#dfe6ee")); c.set_source_rgb(1, 1, 1); c.rectangle(-28, -66, 57, 20); c.fill()
    elif kind == "popcorn":
        for i in range(9): A.ell(-48 + (i % 5) * 24, -124 - (i // 5) * 22, 19, 17, H_("#fff3d0"))
        A.poly([(-62, -118), (62, -118), (44, 0), (-44, 0)], (1, 1, 1))
        for q in (-36, 0, 36): c.set_source_rgb(*H_("#e23b3b")); c.move_to(q - 9, -114); c.line_to(q + 9, -114); c.line_to(q * .75 + 7, -4); c.line_to(q * .75 - 7, -4); c.close_path(); c.fill()
    elif kind == "donut": A.ell(0, -40, 46, 40, H_("#ff8fc4")); A.ell(0, -40, 15, 13, H_("#8a5a2b"))
    elif kind == "flat": A.poly([(-60, -26), (50, -34), (64, 0), (-54, 0)], H_("#e23b3b")); A.ell(4, -16, 20, 9, H_("#ffd23f"), ol=False)
    c.restore()
def room(c, t, mode="night", food=1, openk=1.0, plant="idle", tint=True):
    def d(k):
        k.set_source(lin(500, 1640, (0, "#6f86d6"), (1, "#8fa3ea"))); k.paint(); k.set_source_rgb(*H_("#b98a5e")); k.rectangle(-200, 1600, W + 400, 700); k.fill(); k.set_source_rgb(1, 1, 1); k.rectangle(-200, 1578, W + 400, 24); k.fill()
        k.set_source_rgba(0, 0, 0, .12); k.set_line_width(4)
        for y in (1680, 1760, 1850): k.move_to(-200, y); k.line_to(W + 200, y)
        k.stroke(); win(k, 262, 1010, 300, 320, mode, openk); P.sofa(k, 590, 1660, 1.45, "#3aa899"); pal(k, 955, 1668, .95, plant, t)
        P.table(k, 200, 1800, 1.1, w=330, h=150)
        if food == 1:
            for a in (("popcorn", 90, 1634, 1.05), ("crisps", 196, 1634, 1), ("can", 282, 1634, 1), ("donut", 345, 1634, .8)): snack(k, *a)
        elif food == 0: snack(k, "flat", 130, 1634, 1.1, -.03); snack(k, "can", 330, 1612, .9, 1.45); snack(k, "flat", 270, 1800, .9, .1)
    if tint and mode == "night": lit(c, d, (.58, .42, .42)); g = cairo.RadialGradient(760, 900, 60, 760, 1100, 800); g.add_color_stop_rgba(0, 1, .8, .45, .30); g.add_color_stop_rgba(1, 1, .8, .45, 0); c.set_source(g); c.paint()
    else: d(c)
def hour(c, s, lt, col="#ffd23f", bgc="#141d42"): tag(c, s, 600, 690, 150, lt + .25, col, bgc)
def J(c, x, fy, sc, lt, exp, pose=P0, night=True, **kw):
    if night: lit(c, lambda k: jake(k, x, fy, sc, lt, exp, **pose, **kw), (.93, .88, .87))
    else: jake(c, x, fy, sc, lt, exp, **pose, **kw)

# ---------- shots ----------
def S_hook(c, lt, k): room(c, lt, "night", 0, plant="bored"); J(c, 590, 1760, 1.05, lt, "shocked", SHR)
def title(c): outline_text(c, "LONGEST NIGHT", 540, 570, 112, "#ffffff", 24); outline_text(c, "TOMORROW", 540, 722, 146, "#ffd23f", 26)
def S_awake(c, lt, k): room(c, lt, "dusk", 1); J(c, 590, 1760, 1.05, lt, "happy", UP, False, jump=70)
def S_five(c, lt, k):                    # Five p.m. It's already getting dark. You've got snacks. This is easy.
    room(c, lt, "dusk", 1); J(c, 590, 1760, 1.05, lt, "smug" if lt > 3.7 else "happy", HIP, False); hour(c, "5 PM", lt, "#ffffff", "#e8703a")
    if lt > 3.7: shades(c, "kid", 590, 1760, 1.05)
def S_nine(c, lt, k): room(c, lt, "night", 0); J(c, 590, 1760, 1.05, lt, "unsure", SHR); hour(c, "9 PM", lt)
def S_mid(c, lt, k):                     # Midnight. You're only halfway.
    room(c, lt, "night", 0); J(c, 590, 1760, 1.05, lt, "shocked" if lt > .6 else "tired", SHR if lt > .6 else P0); hour(c, "12 AM", lt)
    if lt > .5:
        q = .5 * ease(cl((lt - .5) / .7)); rrect(c, 150, 828, 930, 900, 36); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(9); c.stroke(); rrect(c, 162, 840, 162 + max(48, 756 * q), 888, 24); c.set_source_rgb(*H_("#ffb020")); c.fill(); outline_text(c, "50%", 780, 864, 50, "#ffd23f", 12)
def S_three(c, lt, k):                   # Three a.m. You're telling your life story to a houseplant.
    room(c, lt, "night", 0, plant="bored"); J(c, 480, 1760, 1.05, lt, "happy", dict(L=(42, -55, False), R=(95 + 14 * math.sin(lt * 5), 80, False))); hour(c, "3 AM", lt)
    if lt > .9: bubble(c, 560, 900, "...so when I was six...", min(1, (lt - .9) / .35), 54, (0, 1))
def S_bored(c, lt, k):                   # And the houseplant looks bored.
    lit(c, lambda q: (q.set_source(lin(500, 1640, (0, "#6f86d6"), (1, "#8fa3ea"))), q.paint(), q.set_source_rgb(*H_("#b98a5e")), q.rectangle(-200, 1640, W + 400, 700), q.fill()), (.58, .42, .42)); pal(c, 540, 1720, 3.0, "bored", lt)
def S_six(c, lt, k):                     # Six a.m. Surely it's morning now. Nope. Still dark.
    o = ease(cl((lt - 2.3) / .25)); no = lt > 2.35; mul = (.58, .42, .42)
    def d(q):
        q.set_source(lin(500, 1640, (0, "#6f86d6"), (1, "#8fa3ea"))); q.paint(); q.set_source_rgb(*H_("#b98a5e")); q.rectangle(-200, 1640, W + 400, 700); q.fill(); q.set_source_rgb(1, 1, 1); q.rectangle(-200, 1620, W + 400, 24); q.fill(); win(q, 540, 1130, 620, 500, "night", o)
    lit(c, d, mul); J(c, 540, 1960, 1.15, lt if not no else lt - 2.35, "shocked" if no else "happy", SHR if no else UP, hop=0 if no else 8); hour(c, "6 AM", lt, "#ff5a4f" if no else "#ffd23f")
def S_pole(c, lt, k):                    # near the North Pole? The sun isn't coming up at all.
    sky(c, (0, "#050818"), (1, "#1c3a78"), y1=1500); stars(c, .7, 0)
    for j, col in enumerate(((.3, 1, .65), (.45, .7, 1))):
        for i in range(50):
            x = -40 + i * 24; y = 760 + j * 110 + 60 * math.sin(i * .2 + lt * .8 + j) ; g = cairo.LinearGradient(0, y - 190, 0, y + 60); g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(.75, *col, .20); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.rectangle(x, y - 190, 25, 250); c.fill()
    c.move_to(-100, 1570); c.curve_to(300, 1510, 800, 1530, W + 100, 1580); c.line_to(W + 100, H + 100); c.line_to(-100, H + 100); c.close_path(); c.set_source(lin(1520, 1900, (0, "#dbe8ff"), (1, "#8fa8dc"))); c.fill()
    A = Art(c, 8, OLC); A.poly([(185, 1150), (225, 1150), (225, 1660), (185, 1660)], (1, 1, 1))
    for i in range(6): c.move_to(185, 1230 + i * 80); c.line_to(225, 1190 + i * 80); c.line_to(225, 1228 + i * 80); c.line_to(185, 1268 + i * 80); c.close_path(); c.set_source_rgb(*H_("#e23b3b")); c.fill()
    A.ell(205, 1120, 44, 44, H_("#ffd23f")); njake(c, 500, 1740, 1.0, lt, "unsure", mul=(1, .86, .8), **SHR); snowfall(c, lt, 45, 4, .7, .9)
    if lt > 1.5:                          # asleep under the ground
        sun(c, 850, 1740, 92, .9 * cl((lt - 1.5) / .3)); c.set_source_rgb(*OLC); c.set_line_width(8); c.set_line_cap(1)
        for sg in (-1, 1): c.new_sub_path(); c.arc(850 + sg * 32, 1728, 15, .2, 2.94)
        c.stroke(); react(c, 930, 1610, "zzz", .3 + .08 * math.sin(lt * 2), .85)
def S_globe(c, lt, k):                  # But in Australia...  (top of the world -> bottom)
    space(c, .5); cx, cy, R = 540, 1150, 400; A = Art(c, 9, OLC); earth(c, cx, cy, R, 1.2, 0, False)
    c.save(); c.arc(cx, cy, R - 5, 0, 6.3); c.clip()
    A.shape(lambda q: (q.move_to(600, 1370), q.curve_to(640, 1330, 690, 1350, 705, 1325), q.curve_to(735, 1340, 770, 1330, 790, 1385), q.curve_to(780, 1440, 730, 1450, 700, 1430), q.curve_to(660, 1425, 620, 1440, 600, 1370)), H_("#ffd23f"))
    g = cairo.LinearGradient(0, cy - R, 0, cy + 60); g.add_color_stop_rgba(0, .01, .01, .10, .86); g.add_color_stop_rgba(.6, .01, .01, .10, .6); g.add_color_stop_rgba(1, .01, .01, .10, 0); c.set_source(g); c.paint(); c.restore()
    e = ease(cl((lt - .12) / .55)); a = -1.45 + 2.0 * e; n = 26
    for i in range(n):
        q = i / n
        if q > e: break
        b = -1.45 + 2.0 * q; c.arc(cx + (R + 52) * math.cos(b), cy + (R + 52) * math.sin(b), 9, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
    px, py = cx + (R + 52) * math.cos(a), cy + (R + 52) * math.sin(a); A.ell(px, py, 34, 34, H_("#ff7a1a"))
    if lt > .5: tag(c, "AUSTRALIA", 560, 1640, 92, lt - .5, "#1d1b33", "#ffd23f")
def S_aus(c, lt, k):                     # But in Australia, it's the shortest night of the year. Still at the beach at 8 p.m., sunburnt.
    lt += 1.13
    sky(c, (0, "#ff9f5a"), (.6, "#ffd58a"), (1, "#ffe9b5"), y1=1250); sun(c, 830, 1010, 120); waves(c, 1190, lt, "#2fa8c9", 10, 300, 60); c.set_source_rgb(*H_("#f3d08a")); c.move_to(-100, 1370)
    x = -100
    while x <= W + 100: c.line_to(x, 1370 + 12 * math.sin(x / 80 + lt)); x += 16
    c.line_to(W + 100, H + 100); c.line_to(-100, H + 100); c.close_path(); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.stroke()
    A = Art(c, 8, OLC); A.limb([(250, 1700), (205, 1060)], 18, (1, 1, 1)); 
    def dome(rx, col, ol=True): A.shape(lambda q: (q.move_to(205 - rx, 1090), q.curve_to(205 - rx, 830, 205 + rx, 830, 205 + rx, 1090), q.curve_to(205 + rx * .5, 1060, 205 - rx * .5, 1060, 205 - rx, 1090)), col, ol=ol)
    dome(250, H_("#e23b3b")); dome(150, (1, 1, 1)); dome(52, H_("#e23b3b"))
    burnt = lt > 4.65; st = RED if burnt else ME; shadow(c, 600, 1740, 130); actor(c, "kid", st, 600, 1740, 1.0, [(0, dict(exp="happy", pose=dict(L=(42, -55, False), R=(128, 165, False)))), (4.65, dict(exp="unsure", pose=SHR))], lt, 1)
    if not burnt: shades(c, "kid", 600, 1740, 1.0)
    if lt > 3.6: hour(c, "8 PM", lt - 3.75, "#ffffff", "#e8703a")
def S_noon(c, lt, k):                    # go outside at noon and look down. Your shadow will be the longest noon shadow of the whole year.
    sky(c, (0, "#7cc4ee"), (1, "#dff1fb"), y1=1080); sun(c, 150, 900, 80); c.rectangle(-100, 1060, W + 200, 1100); c.set_source(lin(1060, 1900, (0, "#b9d9a0"), (1, "#8fbf78"))); c.fill()
    g = .35 + .75 * ease(cl((lt - 2.7) / 1.6)); p = P0; cast(c, 420, 1400, .78, p, -1.35 * g - .1, .95 * g, .45); jake(c, 420, 1400, .78, lt, "unsure" if lt < 2.7 else "happy", **(p if lt < 2.7 else HIP)); tag(c, "12 NOON", 600, 690, 130, lt - .9, "#ffffff", "#2f8f4f")
def S_ask(c, lt, k):                     # So... could you stay awake all night?
    room(c, lt, "night", 0, plant="bored"); J(c, 590, 1760, 1.05, lt, "sleep" if lt > 1.15 else "tired", P0); 
    if lt > 1.2: react(c, 735, 1010, "zzz", .3 + .08 * math.sin(lt * 2), 1.1)
    outline_text(c, "COULD YOU?", 540, 690, 130, "#ffd23f", 26) if lt > .65 else None

SHOTS = [(0, S_hook, "push"), (2.42, S_awake, "pull"), (4.36, S_five, "push"), (8.86, S_nine, "pan_l"), (10.94, S_mid, "push"), (13.07, S_three, "pan_r"), (16.19, S_bored, "push"), (17.89, S_six, "pull"),
         (21.77, S_pole, "push"), (24.91, S_globe, "hold"), (26.04, S_aus, "pull"), (30.50, S_noon, "pan_l"), (36.66, S_ask, "push")]
WORDS = json.load(open(OUT + "/words.json"))
for w in WORDS: w[0] = w[0].replace("peeyem", "p.m.").replace("ayem", "a.m.")
CAP = [(8, 10), (11, 15), (16, 17), (18, 21), (22, 24), (25, 27), (28, 29), (30, 33), (34, 34), (35, 37), (38, 39), (40, 43), (44, 47), (48, 50), (51, 52), (53, 54), (55, 58), (59, 59), (60, 61),
       (62, 65), (66, 69), (70, 72), (73, 76), (77, 79), (80, 83), (84, 86), (87, 91), (92, 95), (96, 97), (98, 101), (102, 104), (105, 106), (107, 109), (110, 112), (113, 116), (117, 121), (122, 123)]
SKIP = {16, 28, 34, 38, 53}              # the clock card already says it
def caption(c, t):
    """Same dark box behind every caption (vidIQ note: readable at a glance on any background)."""
    for i, (a, b) in enumerate(CAP):
        t0 = WORDS[a][1] - .04; t1 = WORDS[CAP[i + 1][0]][1] - .04 if i + 1 < len(CAP) else END
        if not t0 <= t < t1: continue
        if a in SKIP: return
        s = " ".join(w[0] for w in WORDS[a:b + 1] if w[0]); s = s.replace('"', "") if s.count('"') == 1 else s; s = s if s.endswith("p.m.") else s.rstrip(".,")
        c.select_font_face("Poppins", 0, 1); c.set_font_size(84); size = min(84, 84 * 850 / c.text_extents(s)[2]); c.set_font_size(size); e = c.text_extents(s); q = .9 + .1 * ease(cl((t - t0) / .1))
        c.save(); c.translate(540, 440); c.scale(q, q); rrect(c, -e[2] / 2 - 38, -72, e[2] / 2 + 38, 72, 34); c.set_source_rgba(.03, .03, .10, .78); c.fill(); c.set_source_rgb(1, 1, 1); c.move_to(-e[2] / 2 - e[0], size * .35); c.show_text(s); c.restore(); return
M.WORDS, M.CAP, M.SHOTS, M.END, M.title, M.caption = WORDS, CAP, SHOTS, END, title, caption
frame = M.frame
def make_sfx():
    from bro import whoosh, pop, ding, thud, place, SR
    np.random.seed(7); buf = np.zeros(int((END + 1) * SR))
    for t0, *_ in SHOTS[1:]: place(buf, t0 - .12, whoosh(.35), .10)
    for tb in (4.4, 8.08, 8.9, 10.98, 13.1, 13.97, 17.93, 28.66, 31.4): place(buf, tb, pop(), .28)
    for tb in (11.54, 20.24): place(buf, tb, thud(), .5)
    place(buf, 29.56, ding(1320, .6), .22); place(buf, 33.4, ding(1760, .8), .2)
    return buf[:int(END * SR)]
if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sfx": from bro import write_wav; write_wav(a[2], make_sfx()); sys.exit()
    if a[1] == "sheet":
        tiles = []
        for j, (t0, *_) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END
            for tt in ((0 if j == 0 else t0 + .4), t0 + (t1 - t0) * .9): im = cv2.resize(frame(int(tt * FPS))[:, :, :3], (324, 576), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{j+1} {tt:.1f}s", (8, 566), 0, .7, (0, 0, 255), 2); tiles.append(im)
        R = [np.hstack(tiles[r:r + 8]) for r in range(0, len(tiles), 8)]; cv2.imwrite(a[2].replace(".png", "_0.png"), np.vstack(R[:2])); cv2.imwrite(a[2].replace(".png", "_1.png"), R[2]); sys.exit()
    if a[1] == "thumb": cv2.imwrite(a[2], frame(0)[:, :, :3], [cv2.IMWRITE_JPEG_QUALITY, 93]); sys.exit()
    if a[1] == "still":
        for x in a[2:]: cv2.imwrite(f"{OUT}/st_{x}.png", cv2.resize(frame(int(float(x) * FPS))[:, :, :3], (540, 960)))
        sys.exit()
    f0, f1, out = int(a[1]), int(a[2]), a[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
