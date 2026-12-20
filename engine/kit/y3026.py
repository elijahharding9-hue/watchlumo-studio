"""You Wake Up in the Year 3026. Reuses neversleep.py / longnight.py / moonv.py / sungone.py helpers.
python3 y3026.py still t.. | sheet out.png | sfx out.wav | f0 f1 out.mp4 | thumb out.jpg"""
import sys, math, random, subprocess, json
sys.path.insert(0, "/home/claude/kit")
import neversleep as NS
from neversleep import *
from bro import MUM, MAN, guy
from wardrobe import dress_as
OUT = "/home/claude/y3026"; END = 36.0; FPS = 30
TEAL, SILV, LILA = H_("#35c6b4"), H_("#dfe7f5"), H_("#a58bff")
def fut(d, a, b): return dict(d, top=H_(a) if isinstance(a, str) else a, top2=H_(b) if isinstance(b, str) else b, pants=H_("#e9eef8"), shoe=H_("#35c6b4"), sole=H_("#ffffff"), logo=None)
V_M = fut(guy(62, moutfit="jumper"), TEAL, SILV); V_W = fut(random_casual("woman", 71, MUM), LILA, SILV); V_K = fut(random_casual("kid", 41, ME), SILV, TEAL)
GUARD = dress_as(guy(14), "security", "man"); TEACH = dress_as(random_casual("woman", 5, MUM), "teacher", "woman")
K1 = dress_as(random_casual("kid", 7, ME), "school uniform", "kid"); K2 = dress_as(random_casual("kid", 23, ME), "school uniform", "kid"); K3 = dress_as(random_casual("kid", 34, ME), "school uniform", "kid")

def A_(c, kind, st, x, fy, sc, lt, exp, pose=P0, seed=0, view="front", mul=None, **kw):
    f = lambda k: actor(k, kind, st, x, fy, sc, [(0, dict(exp=exp, pose=pose, view=view, **kw))], lt, seed)
    f(c) if mul is None else lit(c, f, mul)
def bedroom(c, night=False, open_=True):
    """Jake's room: bed left, window, desk with the charger."""
    def d(k):
        k.set_source(lin(400, 1600, (0, "#7f95e6"), (1, "#a5b6f3"))); k.paint(); k.set_source_rgb(*H_("#b98a5e")); k.rectangle(-200, 1560, W + 400, 800); k.fill(); k.set_source_rgb(1, 1, 1); k.rectangle(-200, 1538, W + 400, 24); k.fill(); A = Art(k, 8, OLC)
        k.save(); k.translate(0, 0); win(k, 790, 1010, 270, 270, "night" if night else "dusk", 1); k.restore()
        A.poly([(250, 880), (470, 880), (470, 1150), (250, 1150)], H_("#ffd23f"), smooth=False); outline_text(k, "2026", 360, 985, 66, "#ffffff", 12); A.ell(360, 1080, 34, 34, H_("#e23b3b"))
        P.bed(k, 400, 1720, 1.55, "#7b5cff", "#ffffff", "#3fa7ff", made=open_); P.desk(k, 880, 1720, 1.0, drawers=True, laptop=True)
    lit(c, d, (.62, .46, .46)) if night else d(c)
def asleep(c, lt, night=True):
    """Jake in bed: head on the pillow, blanket over him."""
    def d(k):
        k.save(); k.translate(120, 1462); k.rotate(-math.pi / 2 + .1); person(k, "kid", ME, 0, 572 * .78, .78, "sleep", "front", dict(L=(3, 2, False), R=(3, 2, False))); k.restore(); b = 5 * math.sin(lt * 2); A = Art(k, 8, OLC)
        A.poly([(235, 1440 - b), (715, 1462), (722, 1672), (228, 1672)], H_("#3fa7ff"), smooth=False); A.poly([(235, 1440 - b), (298, 1442 - b), (292, 1672), (228, 1672)], (1, 1, 1), smooth=False)
    lit(c, d, (.72, .6, .6) if night else (1, 1, 1))
def backs(c, lt, dark_=False, y=0, n=4):
    """Museum visitors seen from behind, at the bottom of the picture."""
    for x, kind, st, sc, yy in ((150, "man", V_M, .92, 2330), (420, "kid", V_K, .86, 2180), (690, "mom", V_W, .9, 2320), (950, "kid", K2, .86, 2190))[:n]:
        def f(k, x=x, kind=kind, st=st, sc=sc, yy=yy): k.translate(3 * math.sin(lt * 1.3 + x), 0); person(k, kind, st, x, yy + y, sc, "idle", "back", dict(L=(10, 8, False), R=(10, 8, False)))
        lit(c, f, (.24, .16, .15) if dark_ else (.62, .55, .55))
def glass(c, lt, a=1.0):
    for i, (x, w) in enumerate(((120, 70), (230, 26), (780, 100), (920, 34))):
        c.move_to(x + 260, -50); c.line_to(x + 260 + w, -50); c.line_to(x - 240 + w, H + 50); c.line_to(x - 240, H + 50); c.close_path(); c.set_source_rgba(1, 1, 1, .11 * a); c.fill()
def hall(c, warm=False):
    c.set_source(lin(0, 1500, (0, "#232a4d"), (1, "#3c4678"))); c.paint(); c.set_source(lin(1500, 1920, (0, "#565f8f"), (1, "#2c3359"))); c.rectangle(-200, 1500, W + 400, 700); c.fill(); c.set_source_rgba(1, 1, 1, .08); c.rectangle(-200, 1496, W + 400, 10); c.fill()
    for x in (180, 540, 900):
        g = cairo.LinearGradient(0, 0, 0, 1500); g.add_color_stop_rgba(0, 1, .95, .75, .20); g.add_color_stop_rgba(1, 1, .95, .75, 0); c.move_to(x - 30, -20); c.line_to(x + 30, -20); c.line_to(x + 230, 1500); c.line_to(x - 230, 1500); c.close_path(); c.set_source(g); c.fill()
def rope(c, y=1700):
    A = Art(c, 6, OLC)
    for a, b in ((60, 400), (400, 740), (740, 1080)): c.set_line_cap(1); c.move_to(a, y - 190); c.curve_to(a + 90, y - 110, b - 90, y - 110, b, y - 190); c.set_source_rgb(*OLC); c.set_line_width(28); c.stroke_preserve(); c.set_source_rgb(*H_("#d8232f")); c.set_line_width(17); c.stroke()
    for x in (60, 400, 740, 1080): A.limb([(x, y - 200), (x, y)], 18, H_("#ffd23f")); A.ell(x, y - 212, 20, 20, H_("#ffd23f")); A.ell(x, y, 46, 13, H_("#e0b12a"))
def plinth(c, x, y, w=300, h=420, col="#eef1fa"):
    A = Art(c, 9, OLC); A.poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], H_(col), smooth=False); A.poly([(x - w / 2 - 26, y - 34), (x + w / 2 + 26, y - 34), (x + w / 2 + 26, y + 10), (x - w / 2 - 26, y + 10)], (1, 1, 1), smooth=False)
def spot(c, x, y0, y1, w=420, a=.42):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgba(0, 1, .93, .6, a); g.add_color_stop_rgba(1, 1, .93, .6, .04); c.move_to(x - 60, y0); c.line_to(x + 60, y0); c.line_to(x + w, y1); c.line_to(x - w, y1); c.close_path(); c.set_source(g); c.fill()
def charger(c, x, y, s=1.0):
    """Phone plug with a curled cable."""
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(0, 60); c.curve_to(0, 150, 150, 150, 150, 60); c.curve_to(150, -40, 230, -40, 230, 70); c.set_source_rgb(*OLC); c.set_line_width(30); c.stroke_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(16); c.stroke()
    A.poly([(212, 66), (248, 66), (244, 128), (216, 128)], (1, 1, 1), smooth=False); A.poly([(220, 128), (240, 128), (240, 158), (220, 158)], H_("#b9c2d0"), smooth=False)
    for sg in (-1, 1): A.poly([(sg * 26 - 9, -130), (sg * 26 + 9, -130), (sg * 26 + 9, -60), (sg * 26 - 9, -60)], H_("#b9c2d0"), smooth=False)
    A.poly([(-70, -66), (70, -66), (70, 66), (-70, 66)], (1, 1, 1), smooth=False); c.restore()
def sock(c, x, y, s, col, flip=1):
    c.save(); c.translate(x, y); c.scale(s * flip, s); A = Art(c, 8, OLC); A.shape(lambda k: (k.move_to(-46, -190), k.line_to(40, -190), k.curve_to(36, -110, 40, -70, 60, -46), k.curve_to(120, -30, 150, 0, 130, 30), k.curve_to(110, 52, 10, 44, -30, 30), k.curve_to(-60, 0, -44, -90, -46, -190)), H_(col))
    for i in range(2): c.move_to(-44, -160 + i * 30); c.line_to(38, -160 + i * 30); c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.stroke()
    A.ell(98, 12, 20, 15, H_("#f6c9a0")); c.restore()
def bow(c, x, y, s, col, flip=1, b=0):
    """Little kneeling person, arms out, bowing."""
    c.save(); c.translate(x, y); c.scale(s * flip, s); c.rotate(b); A = Art(c, 7, OLC); A.shape(lambda k: (k.move_to(-70, 0), k.curve_to(-80, -90, 0, -110, 50, -60), k.curve_to(60, -30, 40, 0, 20, 0), k.close_path()), H_(col)); A.limb([(40, -50), (110, -14)], 20, H_(col)); A.ell(78, -62, 32, 32, H_("#f0c090")); A.ell(116, -10, 13, 11, H_("#f0c090")); c.restore()
def say_odd(c, s, x, y, k, size=66):
    """Speech bubble in a font that has the odd letters."""
    if k <= 0: return
    q = back(min(1, k)); c.save(); c.translate(x, y); c.scale(q, q); c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(size); e = c.text_extents(s); w = e[2] / 2 + 46
    rrect(c, -w, -72, w, 72, 44); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(8); c.stroke(); c.move_to(20, 66); c.line_to(52, 122); c.line_to(78, 66); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill(); c.move_to(20, 72); c.line_to(52, 122); c.line_to(78, 72); c.set_source_rgb(*OLC); c.stroke()
    c.move_to(-e[2] / 2 - e[0], size * .36); c.set_source_rgb(*OLC); c.show_text(s); c.restore()
def rex(c, x, y, s, t=0):
    """T. rex skeleton facing left, feet at (x, y)."""
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC); B = H_("#f6ecd2"); j = 6 * math.sin(t * 2)
    for i in range(9): q = i / 8; A.ell(130 + 330 * q, -430 - 60 * q + 90 * q * q, 26 - 14 * q, 24 - 13 * q, B)                  # tail
    for i in range(7): A.ell(90 - i * 34, -440 - i * 26, 27, 25, B)                                                            # spine + neck
    for i in range(5): c.new_path(); c.arc(60 - i * 36, -400 - i * 16, 88 - abs(i - 2) * 10, .25, 2.2); c.set_source_rgb(*OLC); c.set_line_width(28); c.stroke_preserve(); c.set_source_rgb(*B); c.set_line_width(14); c.stroke()
    for dx in (0, 100): A.limb([(90 + dx * .4, -410), (30 + dx, -240), (110 + dx, -120), (70 + dx, -14)], 30, B); A.ell(52 + dx, -8, 56, 15, B)
    A.limb([(-96, -420), (-140, -360), (-176, -380)], 18, B)
    A.shape(lambda k: (k.move_to(-110, -640), k.curve_to(-160, -740, -330, -710, -400, -640), k.line_to(-404, -590), k.line_to(-130, -570), k.close_path()), B); A.ell(-190, -650, 30, 28, OLC, ol=False)
    A.shape(lambda k: (k.move_to(-128, -560 + j), k.line_to(-380, -552 + j), k.curve_to(-370, -506 + j, -230, -490 + j, -120, -520 + j), k.close_path()), B)
    for i in range(7): xx = -385 + i * 38; A.poly([(xx, -590), (xx + 26, -590), (xx + 12, -556)], (1, 1, 1), smooth=False)
    c.restore()

# ---------- shots ----------
def S_hook(c, lt, k):                    # You go to sleep tonight...  (somebody's already watching)
    bedroom(c, True); asleep(c, lt); react(c, 330, 1270, "zzz", .3 + .08 * math.sin(lt * 2), 1.0); backs(c, lt, True, 120 - 120 * ease(cl(lt / .9 + .55))); glass(c, lt, .6)
def title(c): outline_text(c, "THE YEAR", 540, 480, 130, "#ffffff", 24); outline_text(c, "3026", 540, 680, 270, "#ffd23f", 34)
def S_year(c, lt, k):                    # and wake up in the year 3026.
    bedroom(c, True); asleep(c, lt); q = ease(cl((lt - .15) / 1.45)); y = int(2026 + 1000 * q); tag(c, str(y), 540, 720, 230, 1, "#ffd23f" if y == 3026 else "#ffffff", "#141d42")
def S_same(c, lt, k):                    # Same bed. Same room.
    bedroom(c, False, False); jake(c, 590, 1800, 1.0, lt, "happy", **UP)
def S_stare(c, lt, k):                   # But people are staring at you through the glass.   (what Jake sees)
    hall(c); n = cl(lt / .5); V = ((190, "man", V_M, 1.22, 2260, 2), (900, "mom", V_W, 1.2, 2230, 5), (545, "kid", V_K, 1.35, 2440, 8))
    for x, kind, st, sc, yy, sd in V: A_(c, kind, st, x, yy + 60 * (1 - ease(n)), sc, lt, "shocked" if kind != "kid" else "idle", dict(L=(118, 160, False), R=(118, 160, False)) if kind == "kid" else P0, sd)
    glass(c, lt, 1.6)
def S_museum(c, lt, k):                  # Your bedroom... is in a museum.
    hall(c); s = .62; c.save(); c.rectangle(140, 830, 800, 620); c.clip(); c.translate(540, 1450); c.scale(s, s); c.translate(-560, -1800); bedroom(c, False, False); actor(c, "kid", ME, 620, 1760, 1.0, [(0, dict(exp="shocked", pose=SHR))], lt, 1); c.restore()
    c.save(); c.rectangle(140, 830, 800, 620); c.clip(); glass(c, lt, 1.3); c.restore(); c.rectangle(140, 830, 800, 620); c.set_source_rgb(*OLC); c.set_line_width(40); c.stroke_preserve(); c.set_source_rgb(*H_("#e0b12a")); c.set_line_width(24); c.stroke()
    rope(c, 1700); backs(c, lt, False, 150, 4)
    if lt > .75: tag(c, "MUSEUM", 540, 690, 130, lt - .75, "#1d1b33", "#ffd23f")
def S_charger(c, lt, k):                 # Your phone charger has its own stand.
    hall(c); spot(c, 540, 560, 1440, 330); plinth(c, 540, 1420, 420, 520); charger(c, 440, 1260, 1.0 ); c.move_to(250, 1385); c.line_to(250, 980); c.curve_to(250, 760, 830, 760, 830, 980); c.line_to(830, 1385); c.close_path(); c.set_source_rgba(.8, .93, 1, .16); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .75); c.set_line_width(9); c.stroke()
    sparkles(c, 540, 1150, lt, 8, 300, 1.2, 3); rope(c, 1890)
def S_pray(c, lt, k):                    # The picture next to it shows people praying to it.
    hall(c); A = Art(c, 10, OLC); A.poly([(130, 720), (950, 720), (950, 1540), (130, 1540)], H_("#e0b12a"), smooth=False); A.poly([(175, 765), (905, 765), (905, 1495), (175, 1495)], H_("#f2dfb4"), smooth=False); c.save(); c.rectangle(175, 765, 730, 730); c.clip()
    c.save(); c.translate(540, 1010); c.rotate(lt * .12)
    for i in range(14): c.rotate(math.pi / 7); c.move_to(0, 0); c.line_to(-60, -700); c.line_to(60, -700); c.close_path(); c.set_source_rgba(1, .72, .2, .35); c.fill()
    c.restore(); c.rectangle(175, 1330, 730, 200); c.set_source_rgb(*H_("#c98f4e")); c.fill(); charger(c, 500, 1040, .95); b = .10 * math.sin(lt * 3.2)
    for x, col, f in ((300, "#e23b3b", 1), (395, "#3fa7ff", 1), (790, "#35a36a", -1), (700, "#8f6bff", -1)): bow(c, x, 1440, 1.0, col, f, b)
    c.restore()
def S_socks(c, lt, k):                   # Your old socks have a security guard.
    hall(c); spot(c, 350, 560, 1440, 300); plinth(c, 340, 1420, 360, 520); sock(c, 270, 1340, .95, "#8fae5d"); sock(c, 400, 1340, .95, "#8fae5d")
    for i in range(3):
        c.new_path()
        for j in range(20): c.line_to(230 + i * 110 + 14 * math.sin(j * .5 + lt * 4), 1120 - j * 8)
        c.set_source_rgba(.65, .85, .35, .8); c.set_line_width(10); c.set_line_cap(1); c.stroke()
    A_(c, "man", GUARD, 800, 1800, 1.0, lt, "idle", HIP, 3)
def S_help(c, lt, k):                    # You ask someone for help... and you don't understand a word.
    hall(c); rope(c, 1890); jake(c, 290, 1780, 1.0, lt, "unsure" if lt < 1.15 else "shocked", **(dict(L=(42, -55, False), R=(95 + 12 * math.sin(lt * 7), 80, False)) if lt < 1.15 else SHR)); A_(c, "mom", V_W, 800, 1790, .98, lt, "happy", dict(L=(42, -55, False), R=(128, 165, False)) if lt > 1.15 else P0, 5)
    if lt < 1.15: bubble(c, 330, 900, "Help?", min(1, lt / .3), 84, (0, 1))
    else: say_odd(c, "ɑ jə ɹiəl?", 720, 880, (lt - 1.15) / .3, 92)
    if lt > 1.7: react(c, 290, 1010, "?", .3 + .1 * math.sin(lt * 2), 1.0)
def S_english(c, lt, k):                 # Not a foreign language. It's English.
    hall(c); rope(c, 1890); jake(c, 290, 1780, 1.0, lt, "shocked" if lt > 1.5 else "unsure", **SHR); A_(c, "mom", V_W, 800, 1790, .98, lt, "happy", HIP, 5); say_odd(c, "ɑ jə ɹiəl?", 720, 900, 1, 92)
    if lt > 1.55: tag(c, "ENGLISH", 540, 690, 140, lt - 1.55, "#1d1b33", "#ffd23f")
def S_real(c, lt, k): S_old(c, -9, 0); tag(c, "THIS PART IS REAL", 540, 960, 100, lt + .15, "#ffffff", "#2f8f4f")
def S_old(c, lt, k):                     # This is English from a thousand years ago. You probably can't read it.
    c.set_source(lin(0, H, (0, "#3a2716"), (1, "#23160c"))); c.paint(); A = Art(c, 9, OLC); r = random.Random(5); pts = [(95 + r.uniform(-9, 9), 610 + i * 80) for i in range(12)] + [(985 + r.uniform(-9, 9), 1490 - i * 80) for i in range(12)]; A.poly(pts, H_("#ecd9ac"), smooth=False)
    for i in range(16): x, y = r.uniform(130, 950), r.uniform(640, 1460); c.arc(x, y, r.uniform(14, 60), 0, 6.3); c.set_source_rgba(.6, .42, .18, .07); c.fill()
    L = (("HWÆT!", 200, "#a0281c", 800), ("We Gardena", 150, "#3a2412", 1010), ("in geardagum", 136, "#3a2412", 1230)); c.select_font_face("FreeSerif", 0, 1)     # one short line, huge
    for i, (s, size, col, y) in enumerate(L):
        q = cl((lt - .16 * i + .25) / .25); c.set_font_size(size); e = c.text_extents(s)
        if i == 2 and lt > 1.0: h = ease(cl((lt - 1.0) / .35)); c.rectangle(540 - e[2] / 2 - 18, y - 112, (e[2] + 36) * h, 158); c.set_source_rgba(1, .80, .15, .85); c.fill()      # highlighter
        c.move_to(540 - e[2] / 2 - e[0], y); c.set_source_rgba(*H_(col), q); c.show_text(s)
    if lt > 1.35: tag(c, "= IN THE OLD DAYS", 540, 1400, 74, lt - 1.35, "#ffffff", "#2f8f4f")
    tag(c, "BEOWULF, AROUND THE YEAR 1000", 540, 1585, 46, lt - .5, "#ffffff", "#6b4a2e")
def S_trip(c, lt, k):                    # Then a school trip walks in.
    hall(c); rope(c, 1890); x0 = 900 * (1 - ease(cl(lt / 1.1)))
    for i, (dx, kind, st, sc, sd) in enumerate(((190, "mom", TEACH, .98, 2), (455, "kid", K1, .86, 4), (680, "kid", K2, .84, 6), (905, "kid", K3, .86, 9))): A_(c, kind, st, dx + x0, 1790, sc, lt, "happy", dict(L=(20, 10, False), R=(140, 170, False)) if i == 0 else P0, sd, hop=9 if lt < 1.15 else 0)
    tag(c, "SCHOOL TRIP", 540, 720, 112, lt - .3, "#ffffff", "#1f2a5a")
def S_yawn(c, lt, k):                    # A kid looks right at you... yawns...
    hall(c); y = lt > 1.45; A_(c, "kid", K2, 540, 2230, 1.7, lt, "tired" if y else "idle", P0, 6); glass(c, lt, 1.6)
def S_dino(c, lt, k):                    # and goes to see the dinosaurs.
    hall(c); spot(c, 620, 500, 1560, 430, .3); rex(c, 600, 1600, 1.12, lt)
    for x, st, sd in ((250, K1, 4), (520, K2, 6), (830, K3, 9)): A_(c, "kid", st, x, 1890, .62, lt, "idle", UP, sd, "back", hop=14)
def S_ask(c, lt, k):                     # So... what's the first thing in your room right now they'd put behind glass?
    bedroom(c, False, False); jake(c, 590, 1800, 1.0, lt, "unsure", **SHR); glass(c, lt, 1.2); backs(c, lt, False, 120)
    if lt > .9: outline_text(c, "WHAT WOULD", 540, 620, 104, "#ffffff", 24); outline_text(c, "IT BE?", 540, 745, 132, "#ffd23f", 26)

SHOTS = [(0, S_hook, "push"), (1.28, S_year, "push"), (3.64, S_same, "pull"), (5.16, S_stare, "push"), (7.73, S_museum, "pull"), (9.73, S_charger, "push"), (11.85, S_pray, "pull"), (14.33, S_socks, "pan_r"), (16.24, S_help, "push"), (19.29, S_english, "pull"),
         (21.82, S_real, "hold"), (22.77, S_old, "push"), (26.17, S_trip, "pull"), (27.90, S_yawn, "push"), (30.25, S_dino, "pull"), (31.99, S_ask, "push")]
WORDS = json.load(open(OUT + "/words.json")); WORDS[11][0] = "3026"; WORDS[12][0] = WORDS[13][0] = ""
CAP = [(5, 7), (8, 13), (14, 15), (16, 17), (18, 19), (20, 23), (24, 26), (27, 28), (29, 32), (33, 35), (36, 39), (40, 44), (45, 49), (50, 52), (53, 56), (57, 59), (60, 61), (62, 65), (66, 67), (68, 71), (72, 73), (74, 76), (77, 79), (80, 84), (85, 89), (90, 92), (93, 95), (96, 98), (99, 101), (102, 102), (103, 105), (106, 108), (109, 110), (111, 113), (114, 118), (119, 120), (121, 122)]
SKIP = {74}
N.WORDS, N.CAP, N.SKIP, N.END = WORDS, CAP, SKIP, END
M.WORDS, M.CAP, M.SHOTS, M.END, M.title, M.caption = WORDS, CAP, SHOTS, END, title, N.caption
frame = M.frame
def make_sfx():
    from bro import whoosh, pop, ding, thud, place, SR
    np.random.seed(7); buf = np.zeros(int((END + 1) * SR))
    for t0, *_ in SHOTS[1:]: place(buf, t0 - .12, whoosh(.35), .10)
    for tb in (8.5, 16.3, 17.4, 26.5, 32.9): place(buf, tb, pop(), .28)
    for tb in (2.9, 20.85, 21.8): place(buf, tb, ding(1320, .8), .22)
    for tb in (5.2, 15.4): place(buf, tb, thud(), .45)
    return buf[:int(END * SR)]
if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sfx": from bro import write_wav; write_wav(a[2], make_sfx()); sys.exit()
    if a[1] == "sheet":
        tiles = []
        for j, (t0, *_) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END
            for tt in ((0 if j == 0 else t0 + .4), t0 + (t1 - t0) * .9): im = cv2.resize(frame(int(tt * FPS))[:, :, :3], (297, 528), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{j+1} {tt:.1f}s", (8, 518), 0, .7, (0, 0, 255), 2); tiles.append(im)
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        R = [np.hstack(tiles[r:r + 8]) for r in range(0, len(tiles), 8)]
        for n in range(0, len(R), 2): cv2.imwrite(a[2].replace(".png", f"_{n//2}.png"), np.vstack(R[n:n + 2]))
        sys.exit()
    if a[1] == "thumb": cv2.imwrite(a[2], frame(12)[:, :, :3], [cv2.IMWRITE_JPEG_QUALITY, 93]); sys.exit()
    if a[1] == "still":
        for x in a[2:]: cv2.imwrite(f"{OUT}/st_{x}.png", cv2.resize(frame(int(float(x) * FPS))[:, :, :3], (540, 960)))
        sys.exit()
    f0, f1, out = int(a[1]), int(a[2]), a[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
