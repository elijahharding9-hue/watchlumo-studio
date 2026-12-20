"""Everyone Can Read Your Mind, Christmas morning (see run.py for commands)."""
import sys, json; sys.path.insert(0, "/home/claude/kit")
from xmas import *
import run
OUT = "/home/claude/mind"; END = 31.5
def v_(base, **k): d = dict(base); [d.__setitem__(a, H_(b) if isinstance(b, str) and b.startswith("#") else b) for a, b in k.items()]; return d
GRAN = v_(MUM, old=True, leg=370, whair="bun", hair="#d9d9de", skin="#f3cdb0", woutfit="jacket", top="#9b6fc0", top2="#f4ead8", pants="#5a5468", shoe="#4a3a52", sole="#ffffff", glasses=True, cane=False, necklace=False)
def duck(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 7, OLC); Y = H_("#ffd23f")
    A.shape(lambda k: (k.move_to(-95, -10), k.curve_to(-80, 10, -40, -10, -10, -20), k.curve_to(40, -30, 90, 0, 80, 40), k.curve_to(60, 80, -60, 84, -84, 40), k.curve_to(-96, 20, -100, 10, -95, -10)), Y); A.ell(52, -52, 46, 43, Y); A.poly([(90, -62), (134, -50), (90, -34)], H_("#ff8a1f"), smooth=False); A.ell(62, -62, 8, 10, OLC, ol=False); c.set_source_rgb(*OLC); c.set_line_width(6); c.new_path(); c.arc(-8, 22, 30, .3, 2.8); c.stroke(); c.restore()
def sweater(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 8 / max(s, .6), OLC); g = H_("#3a9a5c")
    for sg in (-1, 1): A.poly([(sg * 80, -120), (sg * 215, 40), (sg * 165, 90), (sg * 80, 10)], g, smooth=False); A.poly([(sg * 215, 40), (sg * 165, 90), (sg * 178, 108), (sg * 232, 58)], H_("#f4ead8"), smooth=False)
    A.poly([(-105, -130), (-40, -140), (0, -112), (40, -140), (105, -130), (112, 150), (-112, 150)], g, smooth=False); A.poly([(-112, 130), (112, 130), (112, 168), (-112, 168)], H_("#f4ead8"), smooth=False); duck(c, -6, 20, .78); c.restore()
def mind_(c, s, x, y, lt, t0=0, size=78, col="#1d1b33", pic=None, w=0, h=0, dx=0):
    """Glowing thought cloud over a head (dots lead down)."""
    if lt <= t0: return
    q = back(min(1, (lt - t0) / .28)); c.save(); c.translate(x, y + 6 * math.sin(lt * 2.5)); c.scale(q, q); c.select_font_face("Poppins", 0, 1); c.set_font_size(size); e = c.text_extents(s); w = (w or e[4] + size * 1.3) / 2; h = (h or size * 1.9) / 2
    n = max(6, int(w / 46)); pts = [(-w + 2 * w * (i + .5) / n, sg * h * .62, 62 if sg < 0 else 58) for i in range(n) for sg in (-1, 1)] + [(sg * w, 0, h * .62) for sg in (-1, 1)]
    for grow, cc in ((8, OLC), (0, (1, 1, 1))):
        c.set_source_rgb(*cc)
        for a, b, r in pts: c.new_path(); c.arc(a, b, r * min(1, h / 74) + grow, 0, 6.3); c.fill()
        rrect(c, -w, -h * .95, w, h * .95, 30); c.fill()
        for i, r in enumerate((24, 15)): c.new_path(); c.arc(dx + 6 * i, h + 62 + i * 46, r + grow, 0, 6.3); c.fill()
    if pic: pic(c)
    else: c.set_source_rgb(*H_(col)); c.move_to(-e[2] / 2 - e[0], size * .35); c.show_text(s)
    c.restore()
PJ = dict(ME)
def gift(c, x, y, s, open_=0):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC); A.poly([(-110, -120), (110, -120), (110, 60), (-110, 60)], H_("#3fa7ff"), smooth=False); A.poly([(-18, -120), (18, -120), (18, 60), (-18, 60)], H_("#ffd23f"), smooth=False)
    c.save(); c.translate(0, -120 - 160 * open_); c.rotate(.5 * open_); A.poly([(-126, -40), (126, -40), (126, 0), (-126, 0)], H_("#57b5ff"), smooth=False); A.ell(-32, -62, 34, 22, H_("#ffd23f")); A.ell(32, -62, 34, 22, H_("#ffd23f")); c.restore(); c.restore()

# ---------- shots ----------
def S_hook(c, lt, k): cosy(c, lt); jake(c, 700, 1880, 1.02, lt, "happy", **HIP); mind_(c, "PANCAKES.", 690, 925, lt + .5, 0, 80)
def title(c): outline_text(c, "EVERYONE CAN", 540, 580, 122, "#ffffff", 26); outline_text(c, "READ YOUR MIND", 540, 722, 112, "#ffd23f", 26)
def S_pops(c, lt, k):                    # And everything you think pops up above your head.
    cosy(c, lt); jake(c, 640, 1800, 1.1, lt, "idle" if lt < 1.2 else "shocked", **(P0 if lt < 1.2 else SHR)); L = (("my nose is itchy", .1), ("did I flush?", .95), ("wait. can you SEE this?", 1.7)); i = max(j for j, (s, t0) in enumerate(L) if lt >= t0 or j == 0); mind_(c, L[i][0], 560, 850, lt, L[i][1] - .02, (76, 84, 64)[i], dx=70)
def S_gift(c, lt, k):                    # You open Grandma's present. It's a sweater.
    cosy(c, lt, False); o = lt > 1.35; A_(c, "mom", GRAN, 240, 1800, .98, lt, "happy", HIP, 5); jake(c, 720, 1800, 1.08, lt, "happy" if not o else "shocked", L=(35, -83, True), R=(35, -83, True)); 
    if not o: gift(c, 720, 1530, .95, ease(cl((lt - .8) / .4)))
    else: sweater(c, 720, 1500, 1.05 * back(cl((lt - 1.35) / .25))); tag(c, "A SWEATER", 540, 690, 124, lt - 1.4, "#1d1b33", "#ffd23f")
def S_love(c, lt, k):                    # You say, "I love it!"
    cosy(c, lt, False); A_(c, "mom", GRAN, 240, 1800, .98, lt, "happy", HIP, 5); jake(c, 720, 1800, 1.08, lt, "happy", L=(35, -83, True), R=(35, -83, True)); sweater(c, 720, 1500, 1.05); bubble(c, 640, 900, "I love it!", min(1, max(0, lt - .5) / .3), 108, (.8, 1)) if lt > .5 else None
def S_itchy(c, lt, k):                   # Your head says... "It's itchy. And there's a duck on it."
    cosy(c, lt, False); A_(c, "mom", GRAN, 200, 1800, .98, lt, "happy" if lt < 1.3 else "unsure", P0, 5); jake(c, 720, 1800, 1.08, lt, "happy" if lt < 1.4 else "scared", L=(35, -83, True), R=(35, -83, True)); sweater(c, 720, 1500, 1.05)
    if lt < 2.15: mind_(c, "It's itchy.", 670, 850, lt, 1.2, 96, "#d8232f", dx=40)
    else: mind_(c, "", 650, 830, lt, 2.15, 90, w=640, h=230, dx=60, pic=lambda q: (text(q, "there's a", -110, 0, 80, OLC), text(q, "DUCK on it", -110, 80, 80, H_("#d8232f")), duck(q, 215, 10, .95)))
def S_saw(c, lt, k):                     # Grandma saw that.
    cosy(c, lt, False); A_(c, "mom", GRAN, 540, 2280, 1.75, lt, "angry", HIP, 5)
def S_nothing(c, lt, k):                 # You try to think of nothing...
    cosy(c, lt); d = lt > 4.1; jake(c, 640, 1800, 1.1, lt, "smug" if lt < 2.1 else ("scared" if not d else "shocked"), **(dict(L=(150, 120, False), R=(150, 120, False)) if not d else SHR))
    if 2.2 < lt < 3.15: mind_(c, "Think of nothing.", 560, 850, lt, 2.2, 82, dx=70)
    elif 3.15 < lt < 4.1: mind_(c, "THINK OF NOTHING!", 560, 850, lt, 3.15, 74, "#d8232f", dx=70)
    elif d: mind_(c, "", 600, 830, lt, 4.1, 90, w=330, h=260, pic=lambda q: duck(q, 0, 20, 1.35))
def potato(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC); A.ell(0, 0, 86, 60, H_("#e8b45a")); [A.ell(a, b, 7, 5, H_("#b98238"), ol=False) for a, b in ((-40, -10), (10, -28), (34, 14), (-12, 24))]; c.restore()
def dinner(c, lt):
    cosy(c, lt, False); A = Art(c, 10, OLC)
def table_(c):
    A = Art(c, 10, OLC); A.poly([(40, 1560), (1040, 1560), (1110, 1650), (-30, 1650)], H_("#d8232f"), smooth=False); A.poly([(-30, 1650), (1110, 1650), (1110, 2100), (-30, 2100)], H_("#b51d28"), smooth=False)
def S_potato(c, lt, k):                  # Someone ate the last potato.
    dinner(c, lt); A_(c, "mom", GRAN, 230, 1900, 1.0, lt, "unsure", P0, 5); A_(c, "man", v_(guy(62)), 560, 1940, .98, lt, "unsure", P0, 3); jake(c, 870, 1940, 1.02, lt, "happy", **P0); table_(c); A = Art(c, 8, OLC); A.ell(540, 1610, 250, 46, (1, 1, 1)); A.ell(540, 1600, 180, 28, H_("#e9eef5")); [A.ell(440 + i * 66, 1598 + (i % 2) * 8, 9, 6, H_("#e8b45a")) for i in range(4)]; tag(c, "WHO DID IT?", 540, 690, 122, lt - .6, "#1d1b33", "#ffd23f")
def S_photo(c, lt, k):                   # Your head shows a photo.
    dinner(c, lt); A_(c, "mom", GRAN, 230, 1900, 1.0, lt, "angry" if lt > .8 else "unsure", P0, 5); A_(c, "man", v_(guy(62)), 560, 1940, .98, lt, "angry" if lt > .8 else "unsure", P0, 3); jake(c, 870, 1940, 1.02, lt, "scared", **P0); table_(c); Art(c, 8, OLC).ell(540, 1610, 250, 46, (1, 1, 1))
    def ph(q):
        q.save(); rrect(q, -215, -195, 215, 195, 12); q.set_source_rgb(*H_("#ffe9b8")); q.fill_preserve(); q.clip(); actor(q, "kid", ME, 0, 520, .92, [(0, dict(exp="smug", pose=P0))], lt, 1); potato(q, 8, 92, 1.05); q.restore(); rrect(q, -215, -195, 215, 195, 12); q.set_source_rgb(*OLC); q.set_line_width(9); q.stroke()
    mind_(c, "", 730, 785, lt, .25, 90, w=530, h=470, dx=130, pic=lambda q: (q.scale(.86, .86), ph(q)))
def S_run(c, lt, k):                     # You run to your room. Safe.
    s = lt > 1.1; bedroom(c, False, True); x = 760 - 260 * 0; q = ease(cl(lt / .9)); jake(c, 1250 - 660 * q, 1800, 1.05, lt, "scared" if not s else "happy", hop=16 if lt < .9 else 0, **(dict(L=(60, 60, False), R=(60, 60, False)) if not s else HIP)); tag(c, "SAFE", 540, 690, 150, lt - 1.1, "#ffffff", "#2f8f4f")
def S_walks(c, lt, k):                   # Then Grandma walks in.
    bedroom(c, False, True); q = ease(cl((lt - .3) / .8)); jake(c, 780, 1800, 1.05, lt, "happy" if lt < .7 else "shocked", **(HIP if lt < .7 else SHR)); A_(c, "mom", GRAN, -220 + 500 * q, 1820, .98, lt, "idle", P0, 5, hop=8 if lt < 1.1 else 0)
def S_above(c, lt, k, n=0):              # something above her head too. "I hate the duck as well. It was on sale."
    bedroom(c, False, True); jake(c, 800, 1800, 1.05, lt, "shocked" if n < 2 else "happy", **(SHR if n < 2 else HIP)); A_(c, "mom", GRAN, 290, 1820, .98, lt, "idle" if n == 0 else "smug" if n == 2 else "sad", P0, 5)
    if n == 0: mind_(c, "...", 360, 790, lt, .25, 130, dx=-50)
    elif n == 1: mind_(c, "", 480, 800, lt, -.5 if lt > .3 else 0, 90, w=700, h=230, dx=-160, pic=lambda q: (text(q, "I hate the", -110, 0, 82, OLC), text(q, "duck as well", -110, 82, 82, H_("#d8232f")), duck(q, 245, 10, .9)))
    else: mind_(c, "It was on sale.", 490, 820, lt, 0, 92, "#2f8f4f", dx=-170)
def S_hate(c, lt, k): S_above(c, lt, k, 1)
def S_sale(c, lt, k): S_above(c, lt, k, 2)
def S_ask(c, lt, k):                     # what would your head say right now?
    cosy(c, lt); jake(c, 660, 1890, 1.02, lt, "unsure", **SHR); mind_(c, "?", 660, 925, lt, .3, 130, w=230, h=190); outline_text(c, "WHAT WOULD", 540, 580, 108, "#ffffff", 24); outline_text(c, "YOURS SAY?", 540, 712, 122, "#ffd23f", 26)

SHOTS = [(0, S_hook, "push"), (1.22, S_pops, "pull"), (3.79, S_gift, "push"), (6.11, S_love, "pull"), (7.72, S_itchy, "push"), (11.13, S_saw, "push"), (12.22, S_nothing, "pull"), (16.85, S_potato, "push"), (18.50, S_photo, "pull"), (20.01, S_run, "push"), (21.82, S_walks, "pull"), (23.34, S_above, "push"), (25.95, S_hate, "hold"), (27.37, S_sale, "push"), (28.28, S_ask, "pull")]
WORDS = json.load(open(OUT + "/words.json")); CAP = run.caps(WORDS, 3); SKIP = set()
FX = dict(pop=(1.3, 2.15, 2.9, 5.2, 6.65, 8.95, 9.9, 14.45, 15.4, 18.8, 23.6, 26.0, 27.4, 28.6), thud=(11.2, 16.35, 22.5), ding=(6.75, 21.15))
frame = M.frame; run.setup(globals())
if __name__ == "__main__": run.go(globals())
