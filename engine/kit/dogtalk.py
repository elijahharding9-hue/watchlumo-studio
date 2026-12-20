"""Your Dog Can Talk For One Day (see run.py for commands)."""
import sys, json; sys.path.insert(0, "/home/claude/kit")
from y3026 import *
from animals import dog, cat
import run
OUT = "/home/claude/dogtalk"; END = 34.9
D = dict(coat="#c98544", patch="#f7e9d0", collar="#e23b3b", size=1.0); MAIL = dress_as(guy(14), "delivery", "man")

def pup(c, x, y, s, lt, exp="happy", flip=1, talk=False, tilt=0):
    """The dog. talk=True makes him bob as he speaks."""
    b = abs(math.sin(lt * 11)) * 9 if talk else 3 * math.sin(lt * 2.4); shadow(c, x, y, 130 * s); c.save(); c.translate(x, y - b); c.scale(s * flip, s * (1 + .004 * b)); c.rotate(tilt); dog(c, D, (0, 0), "happy" if (talk and math.sin(lt * 22) > -.2) or exp == "happy" else "idle"); c.restore()
def lounge(c, lt, night=False):
    def d(k):
        k.set_source(lin(500, 1640, (0, "#8fd0c0"), (1, "#c4ebdf"))); k.paint(); k.set_source_rgb(*H_("#b98a5e")); k.rectangle(-200, 1600, W + 400, 700); k.fill(); k.set_source_rgb(1, 1, 1); k.rectangle(-200, 1578, W + 400, 24); k.fill()
        win(k, 230, 1010, 270, 290, "night" if night else "day", 1); P.sofa(k, 620, 1650, 1.45, "#e8703a"); P.picture(k, 850, 960, 1.0)
        k.save(); k.translate(540, 1790); k.scale(470, 95); k.new_path(); k.arc(0, 0, 1, 0, 6.3); k.restore(); k.set_source_rgb(*H_("#f4d58a")); k.fill_preserve(); k.set_source_rgb(*OLC); k.set_line_width(8); k.stroke()
    lit(c, d, (.66, .5, .5)) if night else d(c)
def win(c, x, y, w, h, mode, o):
    import longnight as LN
    LN.win(c, x, y, w, h, "dusk" if mode == "day" else mode, o)
    if mode == "day":
        c.save(); c.rectangle(x - w / 2 + 8, y - h / 2 + 8, w - 16, h - 16); c.clip(); c.set_source(lin(y - h / 2, y + h / 2, (0, "#6cc4f5"), (1, "#d6f1ff"))); c.paint(); c.set_source_rgb(1, 1, 1)
        for dx in (0, 34, 70): c.arc(x - 60 + dx, y - 40, 28, 0, 6.3); c.fill()
        c.rectangle(x - 5, y - h / 2, 10, h); c.rectangle(x - w / 2, y - 5, w, 10); c.fill(); c.restore()
        A = Art(c, 8, OLC)
        for sg in (-1, 1): ex = x + sg * (w / 2 + 34); A.poly([(ex, y - h / 2 - 30), (ex - sg * 50, y - h / 2 - 30), (ex - sg * 50, y + h / 2 + 46), (ex, y + h / 2 + 46)], H_("#e85d8a"), smooth=False)
def yard(c, y=1500):
    sky(c, (0, "#7cc4ee"), (1, "#dff1fb"), y1=y); P.house(c, 270, y + 10, 1.0, "#e2734a"); P.house(c, 830, y + 10, .95, "#6fa8dc"); c.rectangle(-200, y, W + 400, 800); c.set_source(lin(y, 1920, (0, "#7cb65c"), (1, "#5d9a45"))); c.fill()
def b_(c, x, y, s, lt, t0, size=72, tail=(0, 1)):
    if lt > t0: bubble(c, x, y, s, min(1, (lt - t0) / .3), size, tail)
def clk(c, s, lt, col="#ffd23f", bg="#141d42"): tag(c, s, 540, 640, 120, lt + .2, col, bg)

# ---------- shots ----------
def S_hook(c, lt, k):                    # Your dog can talk for exactly one day.
    lounge(c, lt); jake(c, 850, 1790, 1.02, lt, "shocked", **SHR); pup(c, 265, 1800, 1.4, lt, talk=True); bubble(c, 640, 985, "Finally.", min(1, lt / .3 + .5), 92, (-1, 1))
def title(c): outline_text(c, "YOUR DOG", 540, 595, 146, "#ffffff", 28); outline_text(c, "CAN TALK", 540, 755, 170, "#ffd23f", 30)
def S_wait(c, lt, k):                    # And he's been waiting years for this.
    lounge(c, lt); A = Art(c, 9, OLC); q = ease(cl(lt / 1.1)); L = 260 + 760 * q; pup(c, 250, 1800, 1.45, lt, exp="idle"); A.poly([(650, 860), (1010, 860), (1010, 860 + L), (650, 860 + L)], H_("#fff8e6"), smooth=False); A.poly([(630, 830), (1030, 830), (1030, 885), (630, 885)], H_("#e0b12a"), smooth=False); text(c, "TO SAY", 830, 965, 66, OLC)
    c.save(); c.rectangle(650, 985, 360, max(0, L - 135)); c.clip()
    for i in range(15): c.set_source_rgb(*H_("#8a8278")); c.rectangle(690, 1010 + i * 54, 280 - (i * 53) % 110, 16); c.fill()
    c.restore()
def S_eight(c, lt, k):                   # 8 am. fake ball throw
    lounge(c, lt); A = Art(c, 8, OLC); g = lt > 2.9; jake(c, 840, 1790, 1.02, lt, "happy" if lt < .85 else ("unsure" if not g else "shocked"), L=(42, -55, False) if not g else (20, 10, False), R=(42, -55, False) if not g else (95, 100, False)); 
    if g: ball_(c, 1000, 1325, 42, lt)
    pup(c, 265, 1800, 1.4, lt, exp="idle", talk=.85 < lt < 4.6); clk(c, "8 AM", lt, "#ffffff", "#e8703a")
    s, t0, z = ("We need to talk.", .82, 74) if lt < 1.5 else (("The fake ball throw.", 1.5, 70) if lt < 2.9 else (("I know.", 2.9, 88) if lt < 3.52 else ("I've ALWAYS known.", 3.52, 74))); b_(c, 470, 900, s, lt, t0, z, (0, 1))
from reactions import ball as ball_
def S_ten(c, lt, k):                     # 10 am. told the whole street what you sing in the shower
    yard(c)
    for x, st, kind, sd in ((610, V_W, "mom", 3), (790, V_M, "man", 5), (965, K3, "kid", 7)): A_(c, kind, st, x, 1740, .84 if kind != "kid" else .8, lt, "happy" if lt > 1.5 else "idle", P0, sd, hop=7 if lt > 1.5 else 0)
    pup(c, 205, 1830, 1.2, lt, exp="idle", talk=True); clk(c, "10 AM", lt, "#ffffff", "#e8703a"); b_(c, 420, 890, "In the shower he sings...", lt, .65, 60, (-1, 1)) if lt < 1.75 else b_(c, 430, 890, "LA LA LAAAA!", lt, 1.75, 90, (-1, 1))
def S_noon(c, lt, k):                    # Noon. Sorry to the mailman.
    yard(c); no = lt > 2.0; A_(c, "man", MAIL, 840, 1790, 1.0, lt, "happy" if not no else "shocked", P0 if not no else SHR, 4); pup(c, 260, 1810, 1.35, lt, exp="idle", talk=True); clk(c, "12 PM", lt, "#ffffff", "#e8703a"); b_(c, 430, 900, "I'm sorry.", lt, .7, 90, (0, 1)) if not no else b_(c, 450, 900, "Actually... no.", lt, 2.0, 84, (0, 1))
def S_three(c, lt, k):                   # 3 pm. barks at nothing
    c.set_source(lin(500, 1640, (0, "#8fd0c0"), (1, "#c4ebdf"))); c.paint(); c.set_source_rgb(*H_("#b98a5e")); c.rectangle(-200, 1600, W + 400, 700); c.fill(); c.set_source_rgb(1, 1, 1); c.rectangle(-200, 1578, W + 400, 24); c.fill()
    jake(c, 215, 1790, 1.02, lt, "unsure", **SHR); pup(c, 640, 1810, 1.35, lt, exp="idle", talk=True); clk(c, "3 PM", lt, "#ffffff", "#e8703a"); b_(c, 820, 1120, "WOOF!", lt, .15, 84, (-.6, 1)); react(c, 260, 1010, "?", .3 + .1 * math.sin(lt * 2), 1.0) if lt > .8 else None
def S_isnt(c, lt, k):                    # He says... it isn't nothing.
    c.set_source_rgb(*H_("#14163a")); c.paint(); g = cairo.RadialGradient(480, 1300, 80, 480, 1300, 760); g.add_color_stop_rgba(0, .45, .5, .9, .55); g.add_color_stop_rgba(1, .45, .5, .9, 0); c.set_source(g); c.paint(); lit(c, lambda q: pup(q, 320, 1810, 1.75, lt, exp="idle", talk=lt > .6), (.95, .8, .78)); lit(c, lambda q: jake(q, 925, 1800, .85, lt, "scared", **SHR), (.9, .75, .72)); b_(c, 540, 900, "It isn't nothing.", lt, .65, 92, (0, 1))
def S_gets(c, lt, k):                    # And he gets more than you think.
    lounge(c, lt); pup(c, 480, 1800, 2.0, lt, exp="idle"); tag(c, "THIS PART'S REAL", 540, 690, 106, lt, "#ffffff", "#2f8f4f")
def S_89(c, lt, k):                      # average dog responds to eighty-nine words
    sky(c, (0, "#ffe9b8"), (1, "#ffd27f")); pup(c, 480, 1830, 1.75, lt, exp="happy"); n = int(89 * ease(cl((lt - .3) / 2.3))); words = (("walk", 190, 1010), ("treat", 880, 1030), ("ball", 540, 960), ("sit", 200, 1180), ("dinner", 870, 1190), ("no", 540, 1110), ("park", 170, 1340))
    for i, (w, x, y) in enumerate(words): b_(c, x, y + 8 * math.sin(lt * 2 + i), w, lt, .25 + i * .28, 60, (0, 0)) if False else (tag(c, w, x, y + 8 * math.sin(lt * 2 + i), 58, lt - .25 - i * .28, "#1d1b33", "#ffffff"))
    tag(c, f"{n} WORDS", 540, 700, 150, 1, "#1d1b33", "#ffd23f")
def S_1159(c, lt, k):                    # 11:59 pm. One minute left.
    lounge(c, lt, True); lit(c, lambda q: jake(q, 840, 1790, 1.02, lt, "sad", **P0), (.92, .84, .82)); lit(c, lambda q: pup(q, 265, 1800, 1.4, lt, exp="idle"), (.92, .84, .82)); clk(c, "11:59 PM", lt); 
    if lt > 1.5: tag(c, "1 MINUTE LEFT", 540, 830, 74, lt - 1.5, "#ffffff", "#d8232f")
def heart(c, x, y, s, a=1):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(0, 30); c.curve_to(-60, -15, -35, -55, 0, -25); c.curve_to(35, -55, 60, -15, 0, 30); c.close_path(); c.set_source_rgba(1, .30, .42, a); c.fill_preserve(); c.set_source_rgba(*OLC, a); c.set_line_width(6); c.stroke(); c.restore()
def S_back(c, lt, k):                    # "You always come back. That's my favorite part."
    lounge(c, lt, True); g = cairo.RadialGradient(540, 1400, 80, 540, 1400, 800); g.add_color_stop_rgba(0, 1, .8, .45, .4); g.add_color_stop_rgba(1, 1, .8, .45, 0); c.set_source(g); c.paint(); f = lt > 2.55; jake(c, 840, 1790, 1.1, lt, "sad" if not f else "happy", **(P0 if not f else dict(L=(95, 60, False), R=(20, 10, False)))); pup(c, 290, 1800, 1.5, lt, exp="happy" if f else "idle", talk=lt > 1.15)
    b_(c, 500, 830, "You always come back.", lt, 1.18, 78, (0, 1)) if not f else b_(c, 500, 830, "That's my favorite part.", lt, 2.55, 74, (0, 1))
    if f:
        for i in range(5): z = ((lt - 2.55) * .6 + i * .2) % 1; heart(c, 600 + 60 * math.sin(i * 2.1 + z * 3), 1330 - 330 * z, .7 + .2 * (i % 2), 1 - z)
def S_ask(c, lt, k):                     # what's the first thing your pet would say?
    lounge(c, lt); pup(c, 225, 1800, 1.3, lt, exp="happy"); c.save(); c.translate(840, 1800); c.scale(-1.5, 1.5); cat(c, dict(coat="#f2913a", stripes=True), (0, 3 * math.sin(lt * 2))); c.restore(); bubble(c, 270, 1090, "...?", 1 if lt > .2 else lt / .2, 84, (.4, 1)); b_(c, 800, 1190, "...?", lt, .4, 84, (-.5, 1)); outline_text(c, "WHAT WOULD", 540, 640, 116, "#ffffff", 24); outline_text(c, "YOUR PET SAY?", 540, 785, 120, "#ffd23f", 26)

SHOTS = [(0, S_hook, "push"), (2.58, S_wait, "pull"), (4.80, S_eight, "push"), (9.57, S_ten, "pull"), (12.73, S_noon, "push"), (16.26, S_three, "pan_l"), (18.68, S_isnt, "push"), (20.46, S_gets, "pull"), (22.08, S_89, "push"), (25.82, S_1159, "pull"), (28.27, S_back, "push"), (31.82, S_ask, "pull")]
WORDS = json.load(open(OUT + "/words.json"))
for w in WORDS: w[0] = w[0].replace("peeyem", "p.m").replace("ayem", "a.m")
for i, a in ((15, "8"), (31, "10"), (56, "3"), (85, "89"), (86, ""), (88, "11:59"), (89, ""), (90, "")): WORDS[i][0] = a
CAP = run.caps(WORDS, 3); SKIP = {15, 31, 44, 56, 88, 92}
FX = dict(pop=(2.0, 4.9, 5.66, 6.3, 7.7, 8.35, 9.65, 10.25, 11.35, 12.8, 13.45, 14.75, 16.35, 19.35, 29.45, 30.85), thud=(19.4, 27.35), ding=(20.6, 24.9))
frame = M.frame; run.setup(globals())
if __name__ == "__main__": run.go(globals())
