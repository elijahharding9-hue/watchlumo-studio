"""LONG: What If You Were Stuck in a Christmas Time Loop? python3 loopfilm.py sheet|still t..|sfx out|f0 f1 out"""
from loopsets import *
import json, subprocess, random
O = "/home/claude/loop"; FPS = 30
WA = json.load(open("/home/claude/loopa/words.json")); WB = json.load(open("/home/claude/loopb/words.json")); GAP = 132.3
a_ = lambda i: max(0, WA[i][1] - .05); b_ = lambda i: GAP + WB[i][1] - .05
END = GAP + 192.53 + 2.6
wh = lambda lt, i, t0f, j: lt > (t0f(i) - j)                      # helper (unused words ok)
S = []                                                             # (start, fn, move)
def sh(t, move="push"):
    def deco(f): S.append((t, f, move)); return f
    return deco
def W_(t): return lambda T: T                                      # noqa
def at(f, i, t0): return f(i) - t0                                 # local time at which word i lands
J = lambda c, x, e, ps=P0, lt=0, **k: p(c, "J", x, e, ps, lt=lt, **k)

# ============ DAY 50 HOOK ============
@sh(0, "push")
def s(c, lt, k): bedr(c, lt, "tired"); tg(c, "CHRISTMAS DAY #50", lt - 1.6, size=104, col="#ffffff", bgc="#d8232f")
@sh(a_(7), "pull")
def s(c, lt, k): living(c, lt, True); P.table(c, 1330, 1800, 1.35, w=260, h=170); radio(c, 1330, 1545, 1.1); notes(c, 1400, 1330, lt, 7); J(c, 800, "tired", lt=lt)
@sh(a_(10), "push")
def s(c, lt, k): kitchen(c, lt); p(c, "D", 1330, "happy", LF, lt=lt); J(c, 520, "tired", HIP, lt=lt)
@sh(a_(19), "push")
def s(c, lt, k): wallf(c, "#ffe3b0", "#ffd08f", "#c98f5e", y=1780); pan(c, 900, 1560, 2.6, lt)
@sh(a_(24), "pull")
def s(c, lt, k):                                                   # fifty calendar pages, all the 25th
    c.set_source(lin(840, 1920, (0, "#2b1f52"), (1, "#5a3f8c"))); c.rectangle(-200, 600, 2400, 1400); c.fill(); n = int(50 * cl((lt + .25) / 1.0)); A = Art(c, 6, OLC)
    for i in range(n): x, y = 150 + (i % 10) * 180, 900 + (i // 10) * 200; A.poly([(x - 70, y), (x + 70, y), (x + 70, y + 160), (x - 70, y + 160)], (1, 1, 1), smooth=False); A.poly([(x - 70, y), (x + 70, y), (x + 70, y + 42), (x - 70, y + 42)], H_("#e23b3b"), smooth=False); text(c, "25", x, y + 132, 78, OLC)
@sh(a_(26), "push")
def s(c, lt, k): hall(c, lt); J(c, 1000, "smug" if lt > 1 else "unsure", RU if lt > 1 else P0, lt=lt, fy=2180, sc=1.6); react(c, 1120, 1010, "idea", .3 + .1 * math.sin(lt * 2), 1.5) if lt > 1 else None
# ============ DAY 1 ============
@sh(a_(36), "hold")
def s(c, lt, k):
    c.set_source_rgb(.05, .04, .10); c.paint(); n = max(1, int(50 - 49 * ease(cl(lt / 1.5)))); text(c, f"DAY {n}", 960, 1460, 300, H_("#ffd23f") if n == 1 else (1, 1, 1))
    for i in (0, 1): A = Art(c, 8, OLC); A.poly([(150 + i * 90 - 20 * math.sin(lt * 9), 1380), (230 + i * 90, 1310), (230 + i * 90, 1450)], H_("#8a93c8"), smooth=False) if n > 1 else None
@sh(a_(40), "push")
def s(c, lt, k): living(c, lt, True); p(c, "M", 1250, "happy", HIP, lt=lt); p(c, "D", 1560, "happy", lt=lt); J(c, 880, "happy", HOLD, lt=lt); box(c, 880, 1600, 1.0, "#35a36a", "#ffffff", ease(cl((lt - 1.2) / .5)))
@sh(a_(46), "pull")
def s(c, lt, k): dining(c, lt); [p(c, w, x, "happy", lt=lt, fy=1940) for w, x in (("M", 330), ("U", 620), ("D", 1580))]; J(c, 1290, "happy", lt=lt, fy=1920); tabl(c)
@sh(a_(49), "push")
def s(c, lt, k): living(c, lt, False, True, False, True); J(c, 980, "sleep" if lt > .7 else "tired", lt=lt, fy=1830, legs="sit"); glow(c, 1500, 1700, 900, (.4, .7, 1), .3 + .08 * math.sin(lt * 9)); react(c, 1120, 1180, "zzz", .3 + .08 * math.sin(lt * 2), 1.3) if lt > .7 else None
@sh(a_(55), "push")
def s(c, lt, k): bedr(c, lt, "unsure" if lt > .6 else "idle", clks=1.25); notes(c, 1600, 1860, lt, 5) if lt > 2 else None
@sh(a_(66), "push")
def s(c, lt, k): bedr(c, lt, "happy", smoke_=True); smoke(c, 1250, 1900, lt, 8, 1.2, .35); bubble(c, 470, 1010, "Leftovers?", min(1, max(0, lt - 1.4) / .3), 78, (1, 1)) if lt > 1.4 else None
@sh(a_(74), "pan_l")
def s(c, lt, k): hall(c, lt); q = ease(cl(lt / 1.6)); i = 4 - 3 * q; J(c, 700 + i * 84 + 42, "happy", lt=lt, fy=1800 - i * 71, hop=10); rail(c)
@sh(a_(78), "crash")
def s(c, lt, k): living(c, lt, True); J(c, 1000, "happy" if lt < .5 else "shocked", P0 if lt < .5 else SHR, lt=lt); tg(c, "WRAPPED AGAIN?!", lt - 1.0, size=100, col="#ffffff", bgc="#d8232f")
# ============ THE RULE ============
@sh(a_(85), "push")
def s(c, lt, k):
    c.set_source(lin(840, 1920, (0, "#141a45"), (1, "#3a2a6b"))); c.rectangle(-200, 600, 2400, 1400); c.fill(); clock_(c, 960, 1440, 2.5); a = lt * 2.2; c.set_line_cap(1); c.new_path(); c.arc(960, 1420, 455, a, a + 4.9); c.set_source_rgb(*H_("#ffd23f")); c.set_line_width(26); c.stroke(); an = a + 4.9; x, y = 960 + 455 * math.cos(an), 1420 + 455 * math.sin(an); c.save(); c.translate(x, y); c.rotate(an + math.pi / 2); c.move_to(52, 0); c.line_to(-30, -46); c.line_to(-30, 46); c.close_path(); c.fill(); c.restore(); tg(c, "THE RULE", lt - .1, y=905, size=84) if lt < .85 else None
@sh(a_(98), "push")
def s(c, lt, k): dining(c, lt); tabl(c, 0); f = lt > .45; turkey(c, 960, 1590, 1.5 * (back(cl((lt - .45) / .25)) if f else 1), 1 if f else 0); sparkles(c, 960, 1480, lt, 10, 380, 1.4, 3) if f else None
@sh(a_(102), "push")
def s(c, lt, k): f = lt > .75; living(c, lt, f, not f, f); J(c, 1060, "shocked", SHR, lt=lt); sparkles(c, 400, 1700, lt, 10, 360, 1.4, 5) if f else None
@sh(a_(107), "pull")
def s(c, lt, k):
    kitchen(c, lt, False, False); f = lt > .7
    if not f: [plate_(c, 500 + (i % 2) * 8, 1290 - i * 24, .9, 0) for i in range(6)]; [glass(c, 760 + i * 60, 1290, .8, .3 * (i % 2)) for i in range(3)]; plate_(c, 1300, 1800, 1.0, 0, True)
    else: sparkles(c, 900, 1280, lt, 14, 600, 1.4, 2)
@sh(a_(112), "push")
def s(c, lt, k):
    living(c, lt, True); me = lt > 1.8
    for w, x in (("M", 420), ("D", 720), ("U", 1330), ("C", 1600)): p(c, w, x, "happy", lt=lt)
    if me: grey(c, .5); 
    J(c, 1020, "happy" if not me else "scared", lt=lt, sc=1.05); tg(c, "ONLY YOU", lt - 1.9, size=130)
@sh(a_(118), "push")
def s(c, lt, k):
    outside(c, lt); P.house(c, 1480, 1610, 1.5, "#c9705a", roof="#ffffff"); P.tree(c, 250, 1620, 1.6, "pine"); snow(c, lt); A = Art(c, 8, OLC); dig = lt > 1.5; J(c, 820, "smug", RF if not dig else LF, lt=lt); y = 1480 if not dig else 1480 + 330 * ease(cl((lt - 1.5) / .5)); x = 980 if not dig else 600
    c.save(); c.rectangle(0, 800, 1920, 995); c.clip(); spoon(c, x, y, 1.1); c.restore(); A.ell(600, 1800, 130, 30, H_("#8a6a4a")); A.ell(600, 1790, 70 if lt > 2 else 20, 22, H_("#a9855c")) 
def spoon(c, x, y, s, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); A = Art(c, 8, OLC); A.limb([(0, -20), (0, 130)], 18, H_("#c9d2de")); A.ell(0, -62, 38, 54, H_("#dfe6ee")); c.restore()
@sh(a_(130), "crash")
def s(c, lt, k):
    wallf(c, "#2bb5a5", "#1f9788", y=1990); A = Art(c, 12, OLC); A.poly([(260, 1180), (1660, 1180), (1760, 1760), (160, 1760)], H_("#e9d3a4"), smooth=False); A.poly([(160, 1760), (1760, 1760), (1760, 1990), (160, 1990)], H_("#35c6b4"), smooth=False); A.limb([(820, 1870), (1100, 1870)], 30, H_("#dfe6ee"))
    for x in (640, 960, 1280): A.limb([(x, 1190), (x - (960 - x) * .06, 1750)], 10, H_("#b98a5e"))
    spoon(c, 470, 1430, 1.7); spoon(c, 800, 1430, 1.7); spoon(c, 1120, 1430, 1.7); spoon(c, 1440, 1430, 1.7); sparkles(c, 1120, 1430, lt, 10, 160, 1.5, 2); tg(c, "IT'S BACK", lt - .4, size=120)
@sh(a_(137), "push")
def s(c, lt, k): v = cl(lt / 3.6); m = int(60 * 4 * v); bedr(c, lt, "shocked" if int(lt * 1.2) % 3 else "tired", f"{1 + m // 60}:{m % 60:02d}", blink=False); tg(c, "STAY AWAKE", lt - .3, size=104, col="#ffffff", bgc="#3a3f8c")
@sh(a_(150), "push")
def s(c, lt, k): c.set_source_rgb(.06, .05, .13); c.paint(); glow(c, 960, 1400, 900, (1, .2, .25), .5); clock_(c, 960, 1420, 4.1, "6:02" if lt < 1.05 else "6:03")
@sh(a_(156), "crash")
def s(c, lt, k): c.set_source(lin(840, 1920, (0, "#1b1f4a"), (1, "#3a2f5c"))); c.rectangle(-200, 600, 2400, 1400); c.fill(); lit(c, lambda q: J(q, 960, "shocked", lt=.3, fy=3030, sc=3.0), (.85, .72, .82)); glow(c, 1700, 1500, 800, (1, .2, .25), .35)
@sh(a_(160), "push")
def s(c, lt, k): bedr(c, lt, "shocked", "6:04", smoke_=lt > .9); tg(c, "BACON.", lt - 1.05, size=140, col="#ffffff", bgc="#8a3a2a")
def mom5(c, lt, laugh, bub): kitchen(c, lt, False, False); p(c, "M", 1260, "happy" if laugh else "idle", HIP if laugh else P0, lt=lt, hop=6 if laugh else 0); J(c, 700, "scared", TALK, lt=lt); bubble(c, 1240, 950, "Too much chocolate!", 1, 70, (.3, 1)) if bub else None
@sh(a_(166), "push")
def s(c, lt, k): mom5(c, lt, lt > 1.6, lt > 2.6)
@sh(a_(181), "hold")
def s(c, lt, k):
    g = lambda q: (q.save(), q.translate(0, 0), mom5(q, lt, True, False), bubble(q, 1120, 960, "Too much chocolate!", 1, 50, (1.2, 1)), q.restore()); split(c, g, g); tag(c, "DAY 5", 480, 1830, 90, 1, "#1d1b33", "#ffd23f"); tag(c, "DAY 6", 1440, 1830, 90, lt - .5, "#1d1b33", "#ffd23f")
# ============ FERAL ============
@sh(a_(191), "crash")
def s(c, lt, k): hall(c, lt); J(c, 560, "smug", HIP, lt=lt, fy=1860, sc=1.2); shades(c, "kid", 560 + 4 * math.sin((lt + 1) * .9), 1860, 1.2) if lt > 1.3 else None; rail(c); tg(c, "NO MORE RULES", lt - 1.3, x=1150, size=110, col="#ffffff", bgc="#d8232f")
def eat(c, lt, full): living(c, lt, True); J(c, 960, "happy", HOLD, lt=lt, hop=5); tin(c, 960, 1600, 1.0, full)
@sh(a_(199), "push")
def s(c, lt, k): eat(c, lt, 1 - cl(lt / 1.9)); [Art(c, 5, OLC).ell(960 + 230 * math.sin(i * 2.3 + lt * 3), 1380 + 60 * math.cos(i * 1.7 + lt * 5), 20, 14, H_(("#e23b3b", "#ffd23f", "#3fa7ff")[i % 3])) for i in range(6)]
@sh(a_(208), "crash")
def s(c, lt, k): living(c, lt, True); J(c, 560, "shocked" if lt < .9 else "smug", SHR if lt < .9 else RF, lt=lt); tin(c, 1260, 1660, 2.1, 1); sparkles(c, 1260, 1500, lt, 12, 420, 1.5, 3); tg(c, "FULL AGAIN", lt - .6, size=120)
@sh(a_(218), "push")
def s(c, lt, k):
    from say import cake; dining(c, lt); J(c, 960, "happy", lt=lt, fy=1860, sc=1.15); tabl(c, 0, "#7b5cff"); cake(c, 960, 1590, 2.0); tg(c, "BREAKFAST", lt - .5, size=110)
@sh(a_(223), "hold")
def s(c, lt, k):
    hall(c, lt, True); q = cl(lt / 1.5); i = 5 - 6.6 * q; x, y = 700 + i * 84, 1800 - max(0, i) * 71; c.save(); c.translate(x, y - 40); c.rotate(-.70 if i > 0 else 0); Art(c, 10, OLC).shape(lambda q_: rrect(q_, -210, -40, 210, 40, 30), H_("#dfe9ff")); c.restore(); J(c, x, "happy", UP, lt=lt, fy=y - 20, sc=.95, legs="sit"); [(c.move_to(x + 260 + j * 50, y - 260 - j * 60), c.line_to(x + 400 + j * 50, y - 380 - j * 60), c.set_source_rgba(1, 1, 1, .8), c.set_line_width(9), c.stroke()) for j in range(3)] if i > 0 else None; rail(c)
@sh(a_(231), "push")
def s(c, lt, k):
    living(c, lt, True); n = 1 + min(6, int(lt / .3)); col = ("#3a9a5c", "#e23b3b", "#3fa7ff", "#ffd23f", "#8f6bff", "#ff8fc4", "#35a36a"); J(c, 960, "happy", OUT_, lt=lt); A = Art(c, 10, OLC)
    for i in range(n): w = 92 + i * 30; A.shape(lambda q: rrect(q, 960 - w, 1335 - i * 6, 960 + w, 1545 + i * 9, 60), H_(col[i])); [A.limb([(960 + sg * (w - 20), 1400), (960 + sg * (w + 110), 1420 - i * 4)], 60 + i * 13, H_(col[i])) for sg in (-1, 1)]
    actorhead(c, lt)
def actorhead(c, lt): c.save(); c.rectangle(700, 840, 520, 500); c.clip(); J(c, 960, "happy", P0, lt=lt); c.restore()
@sh(a_(242), "push")
def s(c, lt, k): dining(c, lt); sad = lt > 2.1; p(c, "U", 1280, "happy" if lt < 1.2 else ("shocked" if not sad else "sad"), lt=lt, fy=1940); J(c, 640, "smug", TALK, lt=lt, fy=1920); tabl(c); bubble(c, 640, 960, "...a snowman with a six pack!", min(1, max(0, lt - .4) / .3), 62, (-.2, 1)) if .4 < lt < 2.1 else None
@sh(a_(255), "push")
def s(c, lt, k): bedr(c, lt, "happy" if lt < 4.0 else "sad", "11:42", blink=False); MI.mind_(c, "I have to tell Max!", 900, 1000, lt, 1.2, 84, dx=-20) if lt < 4.0 else None
@sh(a_(273), "push")
def s(c, lt, k): bedr(c, lt, "sad", "11:43", blink=False)
@sh(a_(276), "crash")
def s(c, lt, k): living(c, lt, True); J(c, 960, "happy", UP, lt=lt, jump=70); r = random.Random(3); [(c.save(), c.translate(r.random() * 1920, 840 + (r.random() * 1080 + lt * 420) % 1080), c.rotate(r.random() * 6 + lt * 4), c.rectangle(-14, -8, 28, 16), c.set_source_rgb(*H_(r.choice(("#ffd23f", "#7fd3ff", "#7be08a", "#ff8fc4")))), c.fill(), c.restore()) for _ in range(60)]; tg(c, "BEST WEEK EVER", lt - .75, size=116, col="#ffffff", bgc="#2f8f4f")
# ============ THE BOX ============
@sh(a_(284), "push")
def s(c, lt, k): wallf(c, "#a8434b", "#c9656a", y=1720); glow(c, 960, 1500, 700); lbox(c, 960, 1790, 3.6 + .05 * math.sin(lt * 2))
@sh(a_(294), "push")
def s(c, lt, k): wallf(c, "#a8434b", "#c9656a", y=1720); lbox(c, 560, 1810, 3.0, .8); u = back(cl((lt + .1) / .35)); socks(c, 1280, 1760 - 60 * u, 2.1 * max(.2, u)); sparkles(c, 1280, 1500, lt, 8, 380, 1.5, 3)
@sh(a_(298), "hold")
def s(c, lt, k): living(c, lt, True, little=False); i = int(lt / .42) % 4; J(c, 960, "shocked" if i % 2 == 0 else "happy", (SHR, UP, HIP, OUT_)[i], lt=lt, fy=2010, sc=1.35); socks(c, 500, 1500, 1.1); tag(c, f"DAY {9 + int(lt / .42)}", 1500, 1300, 110, 1, "#1d1b33", "#ffd23f")
@sh(a_(306), "push")
def s(c, lt, k):
    c.set_source(lin(840, 1920, (0, "#3a1020"), (1, "#8a1f35"))); c.rectangle(-200, 600, 2400, 1400); c.fill(); spot(c, 960, 800, 1850, 560, .5); J(c, 960, "smug", RF, lt=lt); A = Art(c, 9, OLC); x, y = 1150, 1300; A.poly([(x - 60, y), (x + 60, y), (x + 60, y + 40), (x - 60, y + 40)], H_("#7a4a2a"), smooth=False); A.limb([(x, y), (x, y - 60)], 26, H_("#ffd23f")); A.shape(lambda q: (q.move_to(x - 70, y - 200), q.line_to(x + 70, y - 200), q.curve_to(x + 66, y - 90, x + 30, y - 50, x, y - 50), q.curve_to(x - 30, y - 50, x - 66, y - 90, x - 70, y - 200)), H_("#ffd23f")); tg(c, "BEST FAKE SURPRISE", lt - .9, size=100)
# ============ RUN AWAY ============
@sh(a_(313), "push")
def s(c, lt, k): hall(c, lt); J(c, 560, "angry", LF, lt=lt); A = Art(c, 9, OLC); A.shape(lambda q: rrect(q, 630, 1590, 830, 1800, 40), H_("#3fa7ff")); A.ell(730, 1590, 60, 24, H_("#2b7fd0")); rail(c)
@sh(a_(326), "pan_r")
def s(c, lt, k): outside(c, lt, True, 1560); [P.tree(c, (x - lt * 160) % 2300 - 150, 1590, 1.6, "pine", "#2a5a5c") for x in (100, 620, 1250, 1900)]; J(c, 900, "tired", lt=lt, hop=9); snow(c, lt, 110); tg(c, f"{min(9, 1 + int(lt * 5.5))} HOURS", lt, size=110, col="#ffffff", bgc="#3a3f8c")
@sh(a_(331), "push")
def s(c, lt, k):
    outside(c, lt, True, 1600); A = Art(c, 10, OLC); A.poly([(560, 1000), (1360, 1000), (1360, 1060), (560, 1060)], H_("#e23b3b"), smooth=False); [A.limb([(x, 1060), (x, 1720)], 24, H_("#8a8f99")) for x in (600, 1320)]; A.poly([(630, 1070), (1290, 1070), (1290, 1600), (630, 1600)], (.75, .88, 1), smooth=False); P.bench(c, 960, 1740, 2.2); J(c, 900, "sleep", lt=lt, fy=1800, legs="sit"); react(c, 1060, 1140, "zzz", .3 + .08 * math.sin(lt * 2), 1.3); snow(c, lt, 110); glow(c, 960, 1250, 600, (1, .9, .6), .35)
@sh(a_(341), "crash")
def s(c, lt, k): bedr(c, lt, "shocked" if lt < 1.6 else "angry", smoke_=True); tg(c, "BACON. AGAIN.", lt - 1.85, size=120, col="#ffffff", bgc="#8a3a2a")
# ============ PLEASURE LEAKS ============
@sh(a_(348), "push")
def s(c, lt, k): living(c, lt, True); tin(c, 1400, 1730, 1.6, .8); J(c, 780, "happy" if lt < .7 else "unsure", RF, lt=lt); Art(c, 6, OLC).ell(960, 1395, 26, 19, H_("#e23b3b")); react(c, 780, 1010, "?", .3 + .1 * math.sin(lt * 2), 1.2) if lt > 1.2 else None
@sh(a_(356), "push")
def s(c, lt, k): living(c, lt, True); grey(c, .28); J(c, 960, "tired", lt=lt, fy=2280, sc=1.75)
@sh(a_(362), "pull")
def s(c, lt, k): living(c, lt, True); P.table(c, 1330, 1800, 1.35, w=260, h=170); radio(c, 1330, 1545, 1.1 + .04 * abs(math.sin(lt * 8))); notes(c, 1400, 1330, lt, 9); J(c, 760, "happy" if lt < 1 else "angry", HIP, lt=lt)
@sh(a_(376), "crash")
def s(c, lt, k): bedr(c, lt, "scared", "2:17", blink=False); notes(c, 700, 1300, lt, 8); notes(c, 1000, 1200, lt + .6, 6); tg(c, "IT ISN'T EVEN ON", lt - .9, size=96, col="#ffffff", bgc="#3a3f8c")
@sh(a_(384), "push")
def s(c, lt, k):
    bodybg = OF.bodybg; bodybg(c); OF.brain(c, 560, 1440, 1.75, lt, "happy" if lt < 2.3 else "oops"); bubble(c, 1260, 1150, "I know this place!", min(1, max(0, lt - .5) / .3), 88, (-1.2, 1)) if lt > .5 else None
    if lt > 2.3: tag(c, "DEJA VU", 1280, 1430, 170, lt - 2.3, "#1d1b33", "#ffd23f")
    if lt > 3.3: tag(c, "THIS PART'S REAL", 1280, 1640, 78, lt - 3.3, "#ffffff", "#2f8f4f")
@sh(a_(403), "push")
def s(c, lt, k): dining(c, lt); J(c, 960, "tired", lt=lt, fy=1860, sc=1.15); tabl(c, 0); plate_(c, 960, 1600, .01); bacon(c, 960, 1600, 1.3); smoke(c, 960, 1580, lt, 7, 1.0); tg(c, "DEJA VU. EVERY BREAKFAST.", lt - 1.3, size=88)
# ============ TIME ============
@sh(b_(0), "pull")
def s(c, lt, k): living(c, lt, True); J(c, 1000, "unsure" if lt < 2.7 else "happy", lt=lt, fy=1830, legs="sit"); tg(c, "YOU'VE GOT TIME", lt - 2.8, size=116, col="#ffffff", bgc="#2f8f4f")
def potato(c, x, y, s): MI.potato(c, x, y, s)
def juggle(c, lt, n, ok, spud=False):
    J(c, 960, "happy" if ok else "shocked", dict(L=(95 + 14 * math.sin(lt * 12), 100, False), R=(95 + 14 * math.cos(lt * 12), 100, False)), lt=lt)
    for i in range(n):
        z = (lt * 1.15 + i / n) % 1; x = 960 + 190 * math.cos(z * 2 * math.pi); y = 1260 - (330 if n < 5 else 360) * max(0, math.sin(z * math.pi)) if ok else min(1790, 1200 + 900 * ((lt + i * .22) % 1) ** 2)
        potato(c, x, y, .62) if spud else RE.ball(c, x if ok else 720 + i * 230, y, 44, lt * 5 + i)
@sh(b_(14), "push")
def s(c, lt, k): living(c, lt, True, sofa=False); ok = lt > 2.2; juggle(c, lt, 3, ok); tg(c, "TERRIBLE" if not ok else "OKAY", lt - 1.1 if not ok else lt - 2.75, size=116, col="#ffffff", bgc="#d8232f" if not ok else "#e8703a")
@sh(b_(23), "push")
def s(c, lt, k): kitchen(c, lt, True, False); juggle(c, lt, 5, True, True); tg(c, "WITH POTATOES", lt - .8, size=116, col="#ffffff", bgc="#2f8f4f")
@sh(b_(30), "push")
def s(c, lt, k):
    living(c, lt, True); [p(c, w, x, "idle", lt=lt) for w, x in (("M", 380), ("D", 660), ("U", 1360), ("C", 1620))]; grey(c, .4); [react(c, x, 1020, "?", .3 + .1 * math.sin(lt * 2 + x), 1.0) for x in (380, 660, 1360, 1620)] if lt < 1.7 else None; J(c, 1010, "smug", HIP, lt=lt, sc=1.08)
    if lt > 2.4: tg(c, "LEVEL UP", lt - 2.4, size=130)
@sh(b_(43), "push")
def s(c, lt, k): living(c, lt, True); J(c, 1000, "happy", HOLD, lt=lt, fy=1830, legs="sit"); A = Art(c, 10, OLC); y = 1560; A.poly([(1000, y), (820, y - 40), (820, y - 230), (1000, y - 190)], H_("#2b7fd0"), smooth=False); A.poly([(1000, y), (1180, y - 40), (1180, y - 230), (1000, y - 190)], H_("#3fa7ff"), smooth=False)
@sh(b_(52), "push")
def s(c, lt, k): dining(c, lt); p(c, "D", 1380, "idle" if lt < 1.1 else "shocked", P0 if lt < 1.1 else SHR, lt=lt, fy=1940); J(c, 560, "smug", lt=lt, fy=1920); tabl(c, 0); chess(c, 960, 1610, 1.35); tg(c, "CHECKMATE", lt - 1.0, size=124); react(c, 1380, 960, "?", .3 + .1 * math.sin(lt * 2), 1.2) if lt > 2 else None
# ============ DAY 30: FIX IT ============
@sh(b_(67), "push")
def s(c, lt, k): bedr(c, lt, "unsure" if lt < 1.9 else "happy", day=False); react(c, 820, 1000, "idea", .3 + .1 * math.sin(lt * 2), 1.7) if lt > 1.9 else None
WRONG = (("BACON", lambda c, x, y: bacon(c, x, y, .62)), ("GLASS", lambda c, x, y: glass(c, x, y + 46, .72, .5)), ("PLATE", lambda c, x, y: plate_(c, x, y + 6, .62, 0, True)), ("CANDLE", lambda c, x, y: candle(c, x, y + 60, .6, .5)), ("COUSIN", lambda c, x, y: (c.save(), c.rectangle(x - 100, y - 70, 200, 150), c.clip(), p(c, "C", x, "shocked", lt=.3, fy=y + 330, sc=.58), c.restore())))
def board(c, lt, ticks=False):
    wallf(c, "#7f95e6", "#a5b6f3", "#b98a5e", y=1850); A = Art(c, 12, OLC); A.poly([(700, 870), (1840, 870), (1840, 1800), (700, 1800)], H_("#fff8e6"), smooth=False); text(c, "WHAT GOES WRONG" if not ticks else "FIXED", 1270, 985, 88, H_("#d8232f") if not ticks else H_("#2f8f4f"))
    for i, (s_, f) in enumerate(WRONG):
        t0 = .2 + i * .42 if not ticks else -1
        if lt < t0: continue
        y = 1090 + i * 148; f(c, 860, y); text(c, s_, 1230, y + 28, 84, OLC); c.set_line_width(20); c.set_line_cap(1)
        if ticks and lt > .08 + i * .16: c.move_to(1620, y); c.line_to(1660, y + 40); c.line_to(1740, y - 50); c.set_source_rgb(*H_("#35a36a")); c.stroke()
        elif not ticks: c.move_to(1630, y - 40); c.line_to(1720, y + 40); c.move_to(1720, y - 40); c.line_to(1630, y + 40); c.set_source_rgb(*H_("#e23b3b")); c.stroke()
    J(c, 360, "angry" if not ticks else "smug", RU if not ticks else HIP, lt=lt, fy=1860, sc=1.1)
@sh(b_(76), "push")
def s(c, lt, k): board(c, lt)
@sh(b_(87), "push")
def s(c, lt, k): board(c, lt, True)
def save_bacon(c, lt): kitchen(c, lt, False); J(c, 780, "happy", RF, lt=lt); p(c, "D", 1420, "shocked", SHR, lt=lt); sparkles(c, 1070, 1240, lt, 8, 200, 1.4, 2)
def save_glass(c, lt): dining(c, lt); tabl(c, 0); q = ease(cl((lt - .3) / .4)); glass(c, 1060 - 330 * q, 1620, 1.5); hound(c, 1500 - 90 * ease(cl((lt - .7) / .5)), 1600, 1.25, lt, -1); J(c, 560, "smug", RF, lt=lt, fy=1900)
def save_plate(c, lt): kitchen(c, lt, False, False); plate_(c, 1130, 1395 if lt > .45 else 1395 - 380 * (1 - (lt / .45) ** 2), .95); J(c, 940, "happy", RF, lt=lt); speed(c, 1130, 1150)
def save_candle(c, lt): dining(c, lt); candle(c, 1150, 1480, 1.35, .3 * (1 - cl(lt / .3)), lt); J(c, 940, "happy", RF, lt=lt, fy=1830); glow(c, 1150, 1230, 360, (1, .7, .3), .5)
def save_cousin(c, lt): living(c, lt, True); q = cl(lt / .5); c.save(); c.translate(1230, 1560 - 120 * (1 - q)); c.rotate(-.9 + .25 * q); p(c, "C", 0, "shocked", OUT_, lt=lt, fy=300, sc=.85); c.restore(); J(c, 900, "angry" if lt < .5 else "happy", dict(L=(20, 10, False), R=(85, 85, False)), lt=lt); speed(c, 1300, 1100)
def speed(c, x, y): [(c.move_to(x - 70 + j * 46, y - 200), c.line_to(x - 70 + j * 46, y - 70 + 20 * (j % 2)), c.set_source_rgba(1, 1, 1, .8), c.set_line_width(9), c.set_line_cap(1), c.stroke()) for j in range(4)]
@sh(b_(94), "push")
def s(c, lt, k): save_bacon(c, lt); tg(c, "SAVED", lt - 1.2, size=120, col="#ffffff", bgc="#2f8f4f")
@sh(b_(101), "push")
def s(c, lt, k): save_glass(c, lt); tg(c, "SAVED", lt - 1.0, size=120, col="#ffffff", bgc="#2f8f4f")
@sh(b_(111), "crash")
def s(c, lt, k): save_plate(c, lt)
@sh(b_(115), "crash")
def s(c, lt, k): save_candle(c, lt)
@sh(b_(119), "crash")
def s(c, lt, k): save_cousin(c, lt)
def family(c, lt, e="happy", food=1): dining(c, lt); [p(c, w, x, e, lt=lt, fy=1940) for w, x in (("M", 300), ("U", 590), ("D", 1620))]; p(c, "C", 1380, e, lt=lt, fy=1920); tabl(c, food)
@sh(b_(123), "push")
def s(c, lt, k): family(c, lt); glow(c, 960, 1500, 600); sparkles(c, 960, 1480, lt, 10, 380, 1.4, 3); tg(c, "ON TIME", lt - .8, size=116)
@sh(b_(129), "pull")
def s(c, lt, k): family(c, lt); J(c, 840, "happy", UP, lt=lt, fy=1880) if False else None; [QS.Art(c, 1, OLC) for _ in ()]; DG_heart(c, 700 + 60 * math.sin(lt * 2), 1050, 1.0); DG_heart(c, 1250 + 60 * math.cos(lt * 2), 1000, 1.3)
def DG_heart(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); c.move_to(0, 30); c.curve_to(-60, -15, -35, -55, 0, -25); c.curve_to(35, -55, 60, -15, 0, 30); c.close_path(); c.set_source_rgb(1, .30, .42); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(6); c.stroke(); c.restore()
def game(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC); A.poly([(-230, -70), (230, -70), (290, 50), (-290, 50)], H_("#bfe6c9"), smooth=False); [A.ell(-180 + i * 62, -30 + 34 * math.sin(i * 1.3), 22, 10, H_(("#ffd23f", "#ff5a4f", "#3fa7ff")[i % 3])) for i in range(7)]; A.poly([(-20, -60), (20, -60), (12, -110), (-12, -110)], H_("#e23b3b"), smooth=False); c.restore()
@sh(b_(133), "push")
def s(c, lt, k): dining(c, lt); p(c, "C", 1330, "happy", UP, lt=lt, fy=1920, hop=8); J(c, 600, "smug", HIP, lt=lt, fy=1920); tabl(c, 0); game(c, 960, 1610, 1.3); tag(c, "WINNER", 1330, 960, 88, lt - .8, "#1d1b33", "#ffd23f")
@sh(b_(142), "pull")
def s(c, lt, k): living(c, lt, True); [p(c, w, x, "happy", lt=lt) for w, x in (("M", 560), ("D", 780), ("U", 1300), ("C", 1520))]; J(c, 1030, "happy", UP, lt=lt); glow(c, 1000, 1350, 1000, (1, .85, .45), .5); tg(c, "PERFECT", lt - .4, size=170, col="#ffffff", bgc="#2f8f4f")
@sh(b_(146), "push")
def s(c, lt, k): bedr(c, lt, "happy", "10:30", blink=False); sparkles(c, 820, 1300, lt, 8, 380, 1.4, 3)
@sh(b_(155), "hold")
def s(c, lt, k): c.set_source_rgb(.05, .02, .05); c.paint(); glow(c, 960, 1400, 900, (1, .15, .2), .55); clock_(c, 960, 1420, 4.1, "6:04"); smoke(c, 500, 1920, lt, 9, 2.0, .5) if lt > .9 else None; smoke(c, 1450, 1920, lt, 9, 2.0, .5) if lt > .9 else None
@sh(b_(159), "push")
def s(c, lt, k): bedr(c, lt, "sad", smoke_=True)
@sh(b_(167), "hold")
def s(c, lt, k):
    t = lt - 1.1
    if t < 0: hall(c, lt); J(c, 560, "angry", HIP, lt=lt, fy=1860, sc=1.2); rail(c); return
    i = int(t / .55); f = (save_bacon, save_plate, save_candle, save_glass, save_cousin)[i % 5]; f(c, .5 + (t % .55))
@sh(b_(182), "hold")
def s(c, lt, k): i = int(lt / .28); f = (save_bacon, save_plate, save_candle, save_glass, save_cousin)[i % 5]; f(c, .55); grey(c, .25 + .3 * cl(lt))
@sh(b_(186), "push")
def s(c, lt, k): living(c, lt, True); grey(c, .45); J(c, 960, "tired", lt=lt, fy=2280, sc=1.75); tg(c, "NOTHING.", lt - .85, size=130, col="#ffffff", bgc="#4a5070")
@sh(b_(190), "hold")
def s(c, lt, k):                                                   # enjoyment graph
    c.set_source(lin(840, 1920, (0, "#fff1c9"), (1, "#ffe0a0"))); c.rectangle(-200, 600, 2400, 1400); c.fill(); c.set_line_cap(1); c.set_source_rgb(*OLC); c.set_line_width(14); c.move_to(320, 1040); c.line_to(320, 1700); c.line_to(1660, 1700); c.stroke(); text(c, "HOW GOOD IT FEELS", 850, 1150, 50, OLC); text(c, "HOW MANY TIMES", 1440, 1770, 50, OLC); q = cl((lt - 1.0) / 2.8); c.set_source_rgb(*H_("#e23b3b")); c.set_line_width(24); c.new_path(); f = lambda z: (340 + 1260 * z, 1300 + 350 * (1 - math.exp(-3.2 * z)))
    for i in range(61):
        if i / 60 <= q: c.line_to(*f(i / 60))
    c.stroke(); x, y = f(q); e = "happy" if q < .25 else ("unsure" if q < .6 else "tired"); c.save(); c.rectangle(x - 160, y - 420, 320, 410); c.clip(); J(c, x, e, lt=lt, fy=y + 290, sc=.92); c.restore()
    tag(c, "THIS PART'S REAL", 1130, 930, 84, lt - .15, "#ffffff", "#2f8f4f") if lt < 4.1 else tag(c, "HEDONIC DECLINE", 1130, 930, 118, lt - 4.95, "#1d1b33", "#ffd23f")
@sh(b_(210), "push")
def s(c, lt, k): living(c, lt, True); grey(c, .3); [p(c, w, x, "happy", lt=lt) for w, x in (("M", 560), ("D", 780), ("U", 1300), ("C", 1520))]; J(c, 1030, "tired", lt=lt, sc=1.05)
# ============ DAY 40 ============
@sh(b_(214), "push")
def s(c, lt, k): bedr(c, lt, "idle", "6:04") if lt < 2.2 else None; (hall(c, lt), J(c, 560, "idle", lt=lt, hop=6, fy=1850), rail(c)) if lt >= 2.2 else None
@sh(b_(222), "push")
def s(c, lt, k): living(c, lt, True); sn = lt > 1.35; p(c, "U", 1380, "unsure" if not sn else "shocked", P0 if not sn else SHR, lt=lt); J(c, 700, "idle", TALK if lt < 1.3 else P0, lt=lt); bubble(c, 700, 960, "Bless you.", 1, 88, (0, 1)) if lt > .25 else None; bubble(c, 1610, 990, "ACHOO!", min(1, (lt - 1.35) / .2), 92, (-1.4, 1)) if sn else None
@sh(b_(229), "push")
def s(c, lt, k): family(c, lt, "idle"); J(c, 900, "tired", RF, lt=lt, fy=1890); tabl(c, 0); A = Art(c, 8, OLC); A.poly([(1070, 1400), (1130, 1400), (1140, 1500), (1060, 1500)], (1, 1, 1), smooth=False); A.ell(1100, 1398, 32, 18, H_("#b9c2d0")); text(c, "S", 1100, 1472, 52, OLC)
@sh(b_(236), "push")
def s(c, lt, k):
    OF.bodybg(c); OF.brain(c, 480, 1440, 1.6, lt); n = int(66 * ease(cl((lt - 1.3) / 1.4))); tag(c, f"{n} DAYS", 1230, 1250, 210, 1 if lt > 1.2 else 0, "#1d1b33", "#ffd23f"); tag(c, "TO BUILD A HABIT, ON AVERAGE", 1230, 1500, 66, lt - 2.2, "#ffffff", "#2f8f4f")
    if lt > 3.7: tag(c, "YOU: DAY 40", 1230, 1690, 92, lt - 3.7, "#ffffff", "#d8232f")
@sh(b_(251), "push")
def s(c, lt, k): hall(c, lt); grey(c, .25); J(c, 560, "scared", lt=lt, fy=2180, sc=1.6); tg(c, "IT FEELS NORMAL", lt - 1.9, x=1180, size=96, col="#ffffff", bgc="#3a3f8c")
@sh(b_(261), "pull")
def s(c, lt, k): living(c, lt, True, dark_=True); lit(c, lambda q: J(q, 1000, "sad", lt=lt, fy=1830, legs="sit"), (.8, .72, .75)); MI.mind_(c, "DEC 26?", 1010, 1000, lt, .5, 130, dx=0)
def cloudy(c, lt, f):                                              # inside his imagination
    f(c); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(1)
    for i in range(26):
        a = i / 26 * 2 * math.pi; c.new_path(); c.arc(960 + 1010 * math.cos(a), 1380 + 590 * math.sin(a), 170 + 12 * math.sin(lt * 2 + i), 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
@sh(b_(271), "push")
def s(c, lt, k):
    def f(q):
        dining(q, lt); tabl(q, 0, "#8fa3ea")
        if lt < .85: turkey(q, 960, 1600, 1.25); tag(q, "COLD", 960, 1230, 90, 1, "#ffffff", "#3fa7ff")
        else: A = Art(q, 9, OLC); P_ = 960; A.poly([(P_ - 110, 1440), (P_ + 110, 1440), (P_ + 90, 1600), (P_ - 90, 1600)], H_("#3fa7ff"), smooth=False); A.ell(P_, 1400, 76, 70, H_("#b9c2d0")); [A.ell(P_ + sg * 28, 1396, 14, 4, OLC, ol=False) for sg in (-1, 1)]; tag(q, "LOW BATTERY", 960, 1230, 76, 1, "#ffffff", "#d8232f")
    cloudy(c, lt, f)
@sh(b_(276), "push")
def s(c, lt, k): cloudy(c, lt, lambda q: (living(q, lt, False, False, False), J(q, 1000, "happy", lt=lt, fy=1830, legs="sit")))
@sh(b_(283), "push")
def s(c, lt, k): living(c, lt, True, dark_=True); lit(c, lambda q: J(q, 960, "sad", lt=lt, fy=2280, sc=1.75), (.82, .74, .77)); tg(c, "THE MOST BORING DAY", lt - .8, size=96, col="#ffffff", bgc="#4a5070") if lt < 2.6 else None
# ============ DAY 50 ============
def stairsit(c, lt, e, ps=P0): hall(c, lt); J(c, 700 + 3 * 84 + 42, e, ps, lt=lt, fy=1800 - 2.1 * 71, legs="sit", sc=1.0)
@sh(b_(301), "push")
def s(c, lt, k): stairsit(c, lt, "sad"); 
@sh(b_(315), "push")
def s(c, lt, k):
    stairsit(c, lt, "idle" if lt > 1.2 else "sad"); [(c.new_path(), c.arc(1000, 1090, 130 + 60 * ((lt * .8 + i / 3) % 1) * 4, -.5 + math.pi, .5 + math.pi), c.set_source_rgba(1, 1, 1, .7 * (1 - (lt * .8 + i / 3) % 1)), c.set_line_width(10), c.stroke()) for i in range(3)] if lt > 1.2 else None
@sh(b_(323), "push")
def s(c, lt, k):
    kitchen(c, lt, True, False); p(c, "M", 1130, "tired", LF if lt < 1 else P0, lt=lt); clock_(c, 480, 1265, .55, "6:10"); turkey(c, 800, 1280, .6); A = Art(c, 40, OLC)
    if lt > 1: lbl = tag(c, "UP SINCE 5 AM", 960, 930, 104, lt - 2.4, "#ffffff", "#e8703a")
@sh(b_(340), "pull")
def s(c, lt, k): split(c, lambda q: (kitchen(q, lt, True, False), p(q, "M", 960, "tired", lt=lt), tag(q, f"DAY {min(50, 1 + int(lt * 24))}", 960, 1840, 100, 1)), lambda q: (bedr(q, lt, "sleep", "5:00", blink=False, x=960, clks=.01), react(q, 1150, 1230, "zzz", .3 + .08 * math.sin(lt * 2), 1.2)))
@sh(b_(349), "push")
def s(c, lt, k): dining(c, lt); [p(c, w, x, "happy", lt=lt, fy=1940) for w, x in (("M", 300), ("U", 590), ("D", 1650))]; glow(c, 1290, 1350, 480, (1, 1, 1), .35); A = Art(c, 10, OLC); [A.poly([(x, 1290), (x + 34, 1290), (x + 34, 1700), (x, 1700)], H_("#8a5a3a"), smooth=False) for x in (1170, 1376)]; [A.poly([(1160, y), (1420, y), (1420, y + 46), (1160, y + 46)], H_("#b07a45"), smooth=False) for y in (1270, 1370, 1470)]; tabl(c, 1); tag(c, "GRANDMA", 1290, 1740, 76, lt - 1.4, "#ffffff", "#7b4fa0")
@sh(b_(363), "push")
def s(c, lt, k): living(c, lt, True, little=False); J(c, 1180, "unsure", lt=lt); glow(c, 620, 1750, 380, (1, .95, .7), .6); lbox(c, 620, 1850, .9); arrow(c, 860, 1500, 720, 1660, cl((lt - .8) / .3), 22)
@sh(b_(371), "push")
def s(c, lt, k): wallf(c, "#a8434b", "#c9656a", y=1720); glow(c, 960, 1500, 700); lbox(c, 900, 1800, 3.4); tg(c, "OPENED x49", lt - .8, size=110)
@sh(b_(377), "crash")
def s(c, lt, k):
    wallf(c, "#a8434b", "#c9656a", y=2100); A = Art(c, 14, OLC); c.save(); c.translate(960, 1400); c.rotate(-.05); c.set_line_cap(1); c.move_to(-560, 0); c.curve_to(-700, -120, -860, -60, -1100, -180); c.set_source_rgb(*OLC); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.stroke(); A.poly([(-640, 0), (-430, -250), (640, -250), (640, 250), (-430, 250)], H_("#fff8e6"), smooth=False); A.ell(-500, 0, 34, 34, H_("#c9656a"))
    r = cl((lt - 1.5) / .35); text(c, "Love,", 90, -30, 150, tuple(list(OLC))) if r > 0 else text(c, "?", 100, 60, 220, H_("#c9b98a")); text(c, "Grandma", 100, 140, 170, H_("#d8232f")) if lt > 1.9 else None; c.restore()
@sh(b_(385), "push")
def s(c, lt, k): living(c, lt, True, little=False); J(c, 960, "unsure" if lt < 2.2 else "sad", HOLD, lt=lt, fy=2100, sc=1.45); lbox(c, 960, 1780, 1.5)
# ============ THE CALL ============
def jphone(c, lt, e): living(c, lt, True); J(c, 960, e, dict(L=(20, 10, False), R=(120, 12, False)), lt=lt, fy=1830, legs="sit")
@sh(b_(400), "push")
def s(c, lt, k):
    living(c, lt, True); J(c, 780, "idle", RF, lt=lt); phone(c, 1010, 1370, .5, "CALL", "Grandma"); notes(c, 1100, 1150, lt, 0)
    if lt < 1.5: tg(c, "NOT A TEXT", lt - .7, size=104, col="#ffffff", bgc="#d8232f")
    else: tg(c, "A CALL", lt - 1.6, size=120, col="#ffffff", bgc="#2f8f4f")
def granroom(c, lt, e="happy", ps=None): wallf(c, "#d9a7c7", "#f0cfe0", "#a9774c"); P.armchair(c, 960, 1800, 2.3, "#7b4fa0"); P.floor_lamp(c, 560, 1790, 1.9); p(c, "G", 960, e, ps or dict(L=(20, 10, False), R=(128, 165, False)), lt=lt, fy=1840, sc=.98)
def gcat(c, x, y, s, t): from_cat(c, dict(coat="#9aa0aa", eyes="#ffd23f"), x, y, s, t)
def from_cat(c, st, x, y, s, t):
    from animals import cat; c.save(); c.translate(x, y); c.scale(-s, s); cat(c, st, (0, 3 * math.sin(t * 2))); c.restore()
@sh(b_(409), "hold")
def s(c, lt, k):
    split(c, lambda q: (living(q, lt, True), J(q, 960, "happy" if lt > 2.8 else "idle", dict(L=(20, 10, False), R=(128, 165, False)), lt=lt), phone(q, 1149, 1205, .2, "", "")), lambda q: (granroom(q, lt), phone(q, 1180, 1075, .22, "", ""))); m = int(40 * cl(lt / 2.4)); tag(c, f"{m} MIN", 480, 1830, 92, 1, "#1d1b33", "#ffd23f")
    if lt > 1.5: MI.mind_(c, "", 1260, 1000, lt, 1.5, 90, w=440, h=230, dx=20, pic=lambda q: from_cat(q, dict(coat="#9aa0aa", eyes="#ffd23f"), 20, 105, .9, lt))
@sh(b_(426), "push")
def s(c, lt, k): granroom(c, lt, "happy" if lt > .9 else "idle"); phone(c, 1180, 1075, .22, "", ""); bubble(c, 980, 940, "You've made my whole Christmas.", min(1, max(0, lt - 1.75) / .3), 80, (0, 1)) if lt > 1.75 else None; DG_heart(c, 1500, 1300 - 40 * math.sin(lt * 2), 1.6) if lt > 2 else None
# ============ MOM ============
@sh(b_(436), "push")
def s(c, lt, k): kitchen(c, lt, True, False); p(c, "M", 1200, "tired", P0, lt=lt); turkey(c, 820, 1280, .6); J(c, 620, "idle" if lt < 1.4 else "happy", lt=lt); bubble(c, 640, 960, "Thank you, Mom.", min(1, (lt - 1.5) / .3), 88, (0, 1)) if lt > 1.5 else None
@sh(b_(448), "push")
def s(c, lt, k): kitchen(c, lt, True, False); p(c, "M", 960, "shocked" if lt < 1.0 else ("idle" if lt < 2.6 else "happy"), P0, lt=lt, fy=2330, sc=1.75)
@sh(b_(462), "push")
def s(c, lt, k): kitchen(c, lt, True, False); p(c, "M", 1080, "happy", dict(L=(70, 40, False), R=(20, 10, False)), lt=lt); J(c, 880, "happy", dict(L=(20, 10, False), R=(60, 30, False)), lt=lt); glow(c, 980, 1350, 800, (1, .85, .5), .4); DG_heart(c, 980, 1010 - 20 * math.sin(lt * 3), 1.6); tg(c, "THAT'S NEW", lt - 1.7, size=110, x=440) if lt > 1.7 else None
@sh(b_(467), "push")
def s(c, lt, k): dining(c, lt); p(c, "D", 1300, "unsure" if lt < 1.8 else "happy", lt=lt, fy=1940); J(c, 640, "happy", RF, lt=lt, fy=1920); tabl(c, 0); bacon(c, 820, 1500, .8); bacon(c, 960, 1610, 1.2); smoke(c, 960, 1590, lt, 6, .8); bubble(c, 640, 960, "It's great!", min(1, max(0, lt - 1.9) / .3), 92, (0, 1)) if 1.9 < lt < 4.0 else None
# ============ THE MESS ============
@sh(b_(485), "push")
def s(c, lt, k): family(c, lt, "shocked", 0); q = ease(cl((lt - .55) / .3)); glass(c, 960, 1620, 1.6, 1.5 * q, q < .5); Art(c, 6, OLC).ell(1130, 1625, 150 * q + 1, 22 * q + 1, H_("#ff9f4a")) if q > .4 else None; hound(c, 700, 1600, 1.1, lt)
@sh(b_(489), "crash")
def s(c, lt, k): kitchen(c, lt, True, False); br = lt > .55; plate_(c, 1150, 1760 if br else 1200 + 550 * (lt / .55) ** 2, 1.2, 0, br); p(c, "C", 1380, "shocked", SHR, lt=lt); J(c, 800, "shocked" if lt < .9 else "happy", SHR if lt < .9 else HIP, lt=lt)
@sh(b_(492), "hold")
def s(c, lt, k): dining(c, lt); p(c, "U", 560, "angry", TALK, lt=lt, fy=1940, shake=4); p(c, "C", 1380, "angry", TALK, lt=lt, fy=1920, shake=4); p(c, "D", 960, "shocked", SHR, lt=lt, fy=1900); tabl(c, 0); c.save(); c.translate(960, 1480 - 120 * cl(lt)); c.rotate(.5 * cl(lt)); game(c, 0, 0, 1.2); c.restore(); [react(c, x, 980, "anger", .3 + .1 * math.sin(lt * 4), 1.1) for x in (560, 1380)]
@sh(b_(499), "push")
def s(c, lt, k): family(c, lt, "idle" if lt < 3.1 else "happy"); tabl(c, 0); f = lt > 3.1; dining(c, lt); p(c, "U", 1280, "happy", TALK, lt=lt, fy=1940, hop=6 if f else 0); J(c, 640, "idle" if not f else "happy", lt=lt, fy=1920, hop=9 if f else 0); p(c, "C", 330, "happy" if f else "idle", lt=lt, fy=1920); tabl(c, 0); bubble(c, 1200, 950, "What do you call a snowman with a six pack?" if lt < 2.3 else "An ABDOMINAL snowman!", 1, 54 if lt < 2.3 else 78, (.2, 1))
@sh(b_(513), "pull")
def s(c, lt, k): living(c, lt, False, True, True); [p(c, w, x, "happy", lt=lt) for w, x in (("M", 560), ("D", 780), ("U", 1320), ("C", 1560))]; J(c, 1040, "happy", UP, lt=lt); hound(c, 1760, 1820, .9, lt, -1); tg(c, "BEST ONE YET", lt - 1.3, size=120, col="#ffffff", bgc="#2f8f4f")
@sh(b_(521), "push")
def s(c, lt, k): bedr(c, lt, "happy" if lt < 2.6 else "sleep", " ", blink=False)
# ============ THE 26TH ============
@sh(b_(535), "hold")
def s(c, lt, k): bedr(c, lt, "idle", "7:31", False, False, False); z = 1 - ease(cl((lt - .25) / .7)); c.set_source_rgb(0, 0, 0); c.rectangle(-200, 800, 2400, 580 * z + 1); c.fill(); c.rectangle(-200, 1960 - 580 * z, 2400, 800); c.fill()
@sh(b_(539), "push")
def s(c, lt, k): bedr(c, lt, "unsure" if lt < 1.6 else "shocked", "7:31", False, False, False)
@sh(b_(545), "push")
def s(c, lt, k): bodyd(c); phone(c, 960, 1390, 1.55, "DEC 26", "Saturday"); sparkles(c, 960, 1300, lt, 12, 520, 1.6, 3) if lt > .9 else None
def bodyd(c): c.set_source(lin(840, 1920, (0, "#ffd98a"), (1, "#ffb46b"))); c.rectangle(-200, 600, 2400, 1400); c.fill(); glow(c, 960, 1380, 900, (1, 1, .85), .7)
@sh(b_(552), "pan_l")
def s(c, lt, k): hall(c, lt); i = 4 - 3.5 * cl(lt / 1.2); J(c, 700 + i * 84 + 42, "happy", UP, lt=lt, fy=1800 - i * 71, hop=22); rail(c)
@sh(b_(555), "pull")
def s(c, lt, k): living(c, lt, False, True, False); J(c, 1040, "happy", UP if lt < 2 else HIP, lt=lt, hop=10); plate_(c, 1480, 1780, 1.0, 0, True)
@sh(b_(565), "push")
def s(c, lt, k): wallf(c, "#a8434b", "#c9656a", y=1760); glow(c, 960, 1450, 800, (1, .9, .6), .5); tin(c, 960, 1760, 2.9, 0); A = Art(c, 10, OLC); A.poly([(880, 1480), (915, 1505), (880, 1530)], H_("#e23b3b"), smooth=False); A.poly([(1060, 1480), (1025, 1505), (1060, 1530)], H_("#e23b3b"), smooth=False); A.ell(970, 1505, 66, 46, H_("#e23b3b")); sparkles(c, 970, 1480, lt, 8, 220, 1.4, 3); tg(c, "ONE LEFT", lt - .7, size=120)
@sh(b_(572), "push")
def s(c, lt, k): living(c, lt, False, True, False); J(c, 960, "happy", HOLD, lt=lt, fy=2060, sc=1.4); tin(c, 960, 1760, 1.2, 0)
@sh(b_(582), "push")
def s(c, lt, k): living(c, lt, False, True, False); J(c, 960, "idle" if lt < 1.1 else "happy", lt=lt, fy=2280, sc=1.75); glow(c, 960, 1300, 900, (1, .85, .5), .45 * cl((lt - 1) / .5)); sparkles(c, 960, 1200, lt, 12, 620, 1.6, 3) if lt > 1.2 else None
@sh(b_(590), "push")
def s(c, lt, k):
    wallf(c, "#8a5a3a", "#8a5a3a", "#8a5a3a"); c.rectangle(-200, 600, 2400, 1500); c.set_source(lin(840, 1920, (0, "#9a6a46"), (1, "#7a4c30"))); c.fill(); A = Art(c, 16, OLC); [A.limb([(x, 600), (x, 1330)], 190, ME["pants"]) for x in (780, 1140)]; [sock(c, x - 20, 1640, 2.25, "#ff8a1f", f) for x, f in ((800, -1), (1120, 1))]; [A.poly([(x - 60, y), (x - 10, y - 34), (x + 56, y - 10), (x + 24, y + 28)], H_(cc), smooth=True) for x, y, cc in ((280, 1750, "#35a36a"), (1650, 1700, "#8f6bff"), (1480, 1850, "#e23b3b"))]; sparkles(c, 960, 1600, lt, 10, 560, 1.5, 3) if lt > 1.3 else None
@sh(b_(600), "pull")
def s(c, lt, k): living(c, lt, False, True, False); J(c, 960, "unsure" if lt < 2.6 else "happy", SHR if lt < 2.6 else HIP, lt=lt); tg(c, "IF YOU HAD TO LIVE YESTERDAY AGAIN...", lt - .7, size=74, col="#ffffff", bgc="#3a3f8c"); tag(c, "WHAT WOULD YOU CHANGE?", 960, 1080, 92, lt - 2.5, "#1d1b33", "#ffd23f")

S.sort(key=lambda z: z[0]); T0 = [z[0] for z in S]
DAYS = [(0, 50), (a_(36), 1), (a_(55), 2), (a_(118), 3), (a_(130), 4), (a_(160), 5), (a_(181), 0), (a_(191), 6), (a_(208), 7), (a_(218), 8), (a_(223), 9), (a_(231), 10), (a_(242), 11), (a_(276), 12), (a_(298), 0), (a_(306), 15), (a_(313), 16), (a_(341), 17), (a_(348), 20), (a_(376), 22), (a_(403), 23), (b_(14), 24), (b_(23), 26), (b_(43), 27), (b_(52), 29), (b_(67), 30), (b_(155), 31), (b_(182), 32), (b_(214), 40), (b_(301), 50), (b_(340), 0), (b_(349), 50), (b_(535), -1)]
SOCK = dict(ME, shoe=H_("#ff8a1f"), sole=H_("#ff8a1f"))
def day_at(t):
    d = 0
    for t0, v in DAYS:
        if t >= t0: d = v; tt = t - t0
    return d, tt
HIDE = {T0.index(a_(36)), T0.index(a_(24)), T0.index(a_(85))}
def frame(i):
    t = i / FPS; j = max(n for n, z in enumerate(T0) if z <= t + 1e-6); t0, fn, mv = S[j]; t1 = T0[j + 1] if j + 1 < len(T0) else END; d, tt = day_at(t)
    def over(c):
        [tag(c, s_, x, y, size, k, col, bg) for s_, x, y, size, k, col, bg in OVL]
        if d > 0 and j not in HIDE: s = f"DAY {d}"; q = 1 + .18 * math.exp(-tt * 7); c.save(); c.translate(1740, 1855); c.scale(q, q); tag(c, s, 0, 0, 58, 1, "#ffffff", "#c0392b"); c.restore()
    import loopsets as LS; LS.JB = SOCK if t >= b_(400) else ME; OVL.clear()
    return WD.render(fn, t - t0, (t - t0) / (t1 - t0), mv, over)
def sfx(out):
    from bro import whoosh, pop, ding, thud, place, SR, write_wav
    np.random.seed(7); buf = np.zeros(int((END + 2) * SR)); w, pp, dd, th = whoosh(.35), pop(), ding(1320, .8), thud()
    for t0, v in DAYS[1:]: place(buf, t0 - .1, w, .10)
    def bells(t, n=8, v=.10, sp=.24):                              # our own little tune
        for i, f in enumerate((784, 988, 1175, 988, 880, 1047, 784, 587)[:n]): x = np.arange(int(.9 * SR)) / SR; y = (np.sin(2 * np.pi * f * x) + .4 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-9 * x)) * np.exp(-4.5 * x); place(buf, t + i * sp, y, v)
    for t in (a_(7) + .1, a_(62), a_(160) + .1, a_(341) + .1, a_(365), a_(376) + .3, b_(155) + .2): bells(t)
    for t in (a_(59), a_(91), a_(154), a_(341), b_(155)): [place(buf, t + .16 * i, ding(1760, .25), .16) for i in range(3)]
    for t in (a_(12), a_(71), a_(130) + .4, a_(175), a_(199) + .3, a_(211), a_(247), a_(268), a_(294), a_(310), a_(391), b_(19), b_(29), b_(56), b_(74), b_(100), b_(110), b_(128), b_(138), b_(243), b_(250), b_(403), b_(434), b_(446), b_(466), b_(476), b_(520), b_(570)): place(buf, t, pp, .24)
    for i in range(5): place(buf, b_(76) + .2 + i * .42, pp, .22); place(buf, b_(87) + .08 + i * .16, pp, .18)
    for t in (a_(165), a_(275), b_(158), b_(189), b_(488), b_(491), b_(498)): place(buf, t, th, .42)
    for t in (a_(84), a_(212), b_(144), b_(184 + 5), b_(384), b_(465), b_(551), b_(589), b_(599)): place(buf, t, dd, .2)
    write_wav(out, buf[:int(END * SR)])
if __name__ == "__main__":
    a = sys.argv
    if a[1] == "n": print(len(S), END); [print(round(t, 1), end=" ") for t in T0]
    elif a[1] == "sfx": sfx(a[2])
    elif a[1] == "sheet":
        t = []
        for j in range(len(S)):
            t1 = T0[j + 1] if j + 1 < len(S) else END; tt = T0[j] + (t1 - T0[j]) * .72; im = cv2.resize(frame(int(tt * FPS))[:, :, :3], (480, 270), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{j} {tt:.1f}s", (8, 262), 0, .6, (0, 0, 0), 4); cv2.putText(im, f"{j} {tt:.1f}s", (8, 262), 0, .6, (255, 255, 255), 2); t.append(im)
        while len(t) % 32: t.append(np.zeros_like(t[0]))
        for n in range(0, len(t), 32): cv2.imwrite(f"{O}/rev_{n // 32}.png", np.vstack([np.hstack(t[n + r:n + r + 4]) for r in range(0, 32, 4)]))
    elif a[1] == "still": cv2.imwrite(O + "/stills.png", np.vstack([np.hstack([cv2.resize(frame(int(float(x) * FPS))[:, :, :3], (640, 360), interpolation=cv2.INTER_AREA) for x in a[2:][i:i + 3]]) for i in range(0, len(a) - 2, 3)]))
    else:
        f0, f1 = int(a[1]), int(a[2]); pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "1920x1080", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", a[3]], stdin=subprocess.PIPE)
        for i in range(f0, f1): pr.stdin.write(frame(i).tobytes())
        pr.stdin.close(); pr.wait()
