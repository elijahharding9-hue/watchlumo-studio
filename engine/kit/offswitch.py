"""Your Body Has An Off Switch: sleep paralysis, gentle (see run.py for commands)."""
import sys, json; sys.path.insert(0, "/home/claude/kit")
from y3026 import *
import neversleep as NS_
from reactions import kitchen
import run
OUT = "/home/claude/offswitch"; END = 32.2
SL = ME["top"]
def room_(c, night=True, coat=None, lt=0, spook=False):
    """Bedroom from the foot of the bed."""
    def d(k):
        k.set_source(lin(300, 1500, (0, "#7f95e6"), (1, "#a5b6f3"))); k.paint(); k.set_source_rgb(*H_("#b98a5e")); k.rectangle(-200, 1500, W + 400, 800); k.fill(); k.set_source_rgb(1, 1, 1); k.rectangle(-200, 1478, W + 400, 24); k.fill()
        N.win(k, 210, 1000, 230, 270, "night" if night else "dusk", 1)
        if coat: coat_(k, 905, 1560, 1.0)
    lit(c, d, (.62, .46, .46)) if night else d(c)
def coat_(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 9, OLC); A.limb([(0, 0), (0, -640)], 20, H_("#8a5a2b"))
    for sg in (-1, 1): A.limb([(0, -20), (sg * 70, 10)], 16, H_("#8a5a2b")); A.limb([(0, -590), (sg * 56, -640)], 14, H_("#8a5a2b"))
    A.shape(lambda k: (k.move_to(-40, -560), k.curve_to(-120, -530, -130, -420, -126, -150), k.line_to(126, -150), k.curve_to(130, -420, 120, -530, 40, -560), k.close_path()), H_("#4c7a52")); A.limb([(-104, -500), (-124, -300)], 40, H_("#4c7a52")); A.limb([(104, -500), (124, -300)], 40, H_("#4c7a52")); c.move_to(0, -540); c.line_to(0, -156); c.set_source_rgb(*OLC); c.set_line_width(6); c.stroke(); [A.ell(18, -470 + i * 90, 9, 9, H_("#ffd23f")) for i in range(4)]
    A.shape(lambda k: (k.move_to(-92, -640), k.curve_to(-40, -662, 40, -662, 92, -640), k.curve_to(60, -620, -60, -620, -92, -640)), H_("#3a2f2a")); A.shape(lambda k: (k.move_to(-52, -644), k.curve_to(-50, -720, 50, -720, 52, -644), k.close_path()), H_("#3a2f2a")); c.restore()
def inbed(c, lt, exp, night=True, x=540, y=1560, s=1.35):
    """Jake lying in bed, seen from the foot end: head on the pillow, blanket up to the chin."""
    def d(k):
        A = Art(k, 11, OLC); A.shape(lambda q: rrect(q, x - 370, y - 340, x + 370, y + 90, 60), H_("#b07a45")); A.ell(x, y - 70, 270, 118, (1, 1, 1))
        k.save(); k.rectangle(-300, -300, W + 600, y + 310); k.clip(); person(k, "kid", ME, x, y - 90 + 572 * s, s, exp, "front", P0); k.restore(); b = 8 * math.sin(lt * 2)
        A.shape(lambda q: (q.move_to(x - 370, y + 30), q.curve_to(x - 200, y - 10 - b, x + 200, y - 10 - b, x + 370, y + 30), q.line_to(x + 470, 2100), q.line_to(x - 470, 2100), q.close_path()), H_("#3fa7ff")); A.shape(lambda q: (q.move_to(x - 372, y + 28), q.curve_to(x - 200, y - 12 - b, x + 200, y - 12 - b, x + 372, y + 28), q.line_to(x + 388, y + 104), q.curve_to(x + 200, y + 66 - b, x - 200, y + 66 - b, x - 388, y + 104), q.close_path()), (1, 1, 1))
        k.set_source_rgba(0, 0, 0, .12); k.set_line_width(9)
        for dx in (-160, 30, 190): k.move_to(x + dx, y + 150); k.curve_to(x + dx * 1.1, y + 250, x + dx * 1.2, y + 300, x + dx * 1.25, 2000); k.stroke()
    lit(c, d, (.82, .7, .7) if night else (1, 1, 1))
def brain(c, x, y, s, lt, mood="happy", arms=None):
    c.save(); c.translate(x, y + 6 * math.sin(lt * 2.6)); c.scale(s, s); A = Art(c, 10, OLC); pk = H_("#ff9fb8"); dk = H_("#d9657f")
    for sg in (-1, 1): A.limb([(sg * 46, 120), (sg * 50, 215)], 22, pk); A.ell(sg * 60, 220, 34, 18, H_("#e23b3b"))
    L = arms or ((-190, 60), (190, 60))
    for (ax, ay), sg in zip(L, (-1, 1)): A.limb([(sg * 130, 20), (ax, ay)], 22, pk); A.ell(ax, ay, 22, 22, (1, 1, 1))
    for dx, dy, r in ((-90, -50, 82), (90, -50, 82), (0, -84, 90), (-112, 40, 74), (112, 40, 74), (0, 70, 92)): c.new_path(); c.arc(dx, dy, r + 10, 0, 6.3); c.set_source_rgb(*OLC); c.fill()
    for dx, dy, r in ((-90, -50, 82), (90, -50, 82), (0, -84, 90), (-112, 40, 74), (112, 40, 74), (0, 70, 92), (0, 0, 110)): c.new_path(); c.arc(dx, dy, r, 0, 6.3); c.set_source_rgb(*pk); c.fill()
    c.set_source_rgb(*dk); c.set_line_width(9); c.set_line_cap(1)
    for pts in (((0, -168), (14, -130), (-12, -100), (0, -66)), ((-150, -60), (-110, -40), (-120, -90), (-70, -96)), ((150, -60), (110, -40), (120, -90), (70, -96)), ((-168, 60), (-130, 40), (-130, 90), (-96, 84)), ((168, 60), (130, 40), (130, 90), (96, 84))): c.move_to(*pts[0]); c.curve_to(*pts[1], *pts[2], *pts[3]); c.stroke()
    for sg in (-1, 1):
        if mood == "sleep": c.new_path(); c.arc(sg * 46, -4, 24, .2, 2.94); c.set_source_rgb(*OLC); c.set_line_width(9); c.stroke()
        else: A.ell(sg * 46, -6, 30, 35, (1, 1, 1)); A.ell(sg * 46 + 5 * math.sin(lt * 1.7), -2, 13, 16, OLC, ol=False)
    c.set_source_rgb(*OLC); c.set_line_width(9); c.new_path(); c.arc(0, 44, 26, .3, math.pi - .3) if mood != "oops" else c.arc(0, 62, 15, 0, 6.3); c.stroke(); c.restore()
def switch(c, x, y, s, on, k=1):
    """Big wall switch. on 0..1."""
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 12, OLC); A.shape(lambda q: rrect(q, -150, -235, 150, 235, 34), H_("#eef1fa")); A.poly([(-72, -140), (72, -140), (72, 140), (-72, 140)], H_("#c9d2e0"), smooth=False); t = -1 + 2 * (1 - on); col = H_("#35c65a") if on > .5 else H_("#e23b3b"); A.poly([(-58, 4 + 8 * t), (58, 4 + 8 * t), (66, 116 * t), (-66, 116 * t)], col, smooth=False); text(c, "ON", 0, -162, 58, H_("#35a36a") if on > .5 else H_("#a9b2c4")); text(c, "OFF", 0, 210, 58, H_("#e23b3b") if on <= .5 else H_("#a9b2c4")); c.restore()
def bodybg(c): c.set_source(lin(0, H, (0, "#2b1f52"), (1, "#5a3f8c"))); c.paint()

# ---------- shots ----------
def S_hook(c, lt, k): room_(c, True, True); inbed(c, lt, "shocked" if lt > .8 else "unsure")
def title(c): outline_text(c, "YOUR BODY HAS", 540, 600, 112, "#ffffff", 26); outline_text(c, "AN OFF SWITCH", 540, 735, 122, "#ffd23f", 28)
def S_cant(c, lt, k):                    # But you can't move. At all.
    room_(c, True, True); inbed(c, lt, "scared" if lt > .5 else "shocked", s=1.35); tag(c, "CAN'T MOVE" if lt < 1.15 else "AT ALL.", 540, 690, 136 if lt < 1.15 else 170, lt - .25 if lt < 1.15 else lt - 1.15, "#ffffff", "#d8232f")
    if False: [arrow(c, 540 + sg * 330, 1760, 540 + sg * (400 + 14 * math.sin(lt * 22)), 1760, .0, 1) for sg in (-1, 1)]
def S_worry(c, lt, k): room_(c, True, True); inbed(c, lt, "unsure"); tag(c, "DON'T WORRY", 540, 690, 124, lt, "#ffffff", "#2f8f4f")
def S_switch(c, lt, k):                  # Your body's just forgotten to turn itself back on.
    bodybg(c); switch(c, 360, 1230, 1.25, 0); lit(c, lambda q: actor(q, "kid", ME, 800, 1760, 1.0, [(0, dict(exp="unsure" if lt > .6 else "sleep", pose=P0))], 0, 1), (.72, .66, .66)); tag(c, "STILL OFF", 540, 690, 136, lt - .9, "#ffffff", "#d8232f")
def S_brain(c, lt, k):                   # Every night when you dream, your brain switches your muscles off.
    bodybg(c); f = cl((lt - 1.85) / .12); switch(c, 800, 1270, 1.1, 1 - f); brain(c, 330, 1330, 1.15, lt, arms=((-180, 70), (290, -60 + 100 * f))); 
    if lt < 1.5: react(c, 360, 900, "zzz", .3 + .08 * math.sin(lt * 2), 1.2); tag(c, "DREAMING...", 540, 690, 124, lt - .3, "#ffffff", "#7b5cff")
    else: tag(c, "MUSCLES: ON" if f < .5 else "MUSCLES: OFF", 540, 690, 116, lt - 1.4 if f < .5 else lt - 1.9, "#ffffff", "#2f8f4f" if f < .5 else "#d8232f")
def S_act(c, lt, k):                     # Otherwise you'd act it all out.
    bedroom(c, True, True); lit(c, lambda q: actor(q, "kid", ME, 560, 1780, 1.08, [(0, dict(exp="sleep", pose=dict(L=(95, 80 + 10 * math.sin(lt * 9), False), R=(95 + 30 * math.sin(lt * 9), 130, False)), hop=14))], lt, 1), (.9, .8, .8)); react(c, 760, 1010, "zzz", .3 + .08 * math.sin(lt * 2), 1.1); tag(c, "SLEEP-FIGHTING", 540, 690, 104, lt - .6, "#1d1b33", "#ffd23f")
def dragon(c, x, y, s, t):
    c.save(); c.translate(x, y + 5 * math.sin(t * 3)); c.scale(s, s); A = Art(c, 9, OLC); g, l = H_("#4cb96a"), H_("#d6f0a8")
    A.shape(lambda k: (k.move_to(90, -40), k.curve_to(220, -20, 280, -90, 250, -190), k.curve_to(230, -110, 160, -110, 80, -130), k.close_path()), g); A.poly([(250, -190), (290, -230), (262, -150)], H_("#ff8a1f"), smooth=False)
    for sg in (-1, 1): A.poly([(sg * 80, -260), (sg * 250, -400 - 26 * math.sin(t * 8)), (sg * 220, -280), (sg * 170, -230), (sg * 80, -190)], H_("#2f8f57"), smooth=False)
    for sg in (-1, 1): A.ell(sg * 66, -14, 54, 26, g)
    A.ell(0, -150, 140, 150, g); A.ell(0, -130, 88, 110, l, ol=False)
    for sg in (-1, 1): A.limb([(sg * 110, -190), (sg * 160, -130)], 34, g); A.poly([(sg * 50, -470), (sg * 80, -540), (sg * 92, -450)], H_("#f4ead8"), smooth=False)
    A.ell(0, -380, 124, 104, g); A.ell(0, -342, 92, 56, l)
    for sg in (-1, 1): A.ell(sg * 46, -410, 28, 32, (1, 1, 1)); A.ell(sg * 46 - 6, -406, 12, 15, OLC, ol=False); A.ell(sg * 24, -364, 7, 6, OLC, ol=False)
    c.set_source_rgb(*OLC); c.set_line_width(8); c.new_path(); c.arc(0, -338, 30, .3, math.pi - .3); c.stroke(); c.restore()
def S_dragon(c, lt, k):                  # You'd be fighting a dragon... in your kitchen.
    kitchen(c); dragon(c, 800, 1800, 1.25, lt); a = -.4 + .5 * math.sin(lt * 7); jake(c, 270, 1790, 1.0, lt, "angry", L=(42, -55, False), R=(118, 130, False)); A = Art(c, 9, OLC); c.save(); c.translate(455, 1190); c.rotate(a); A.limb([(0, 30), (0, -70)], 20, H_("#22232b")); A.ell(0, -140, 82, 82, H_("#4a4f5a")); A.ell(0, -140, 58, 58, H_("#2c2f3a"), ol=False); c.restore()
    if lt < 1.5: tag(c, "VS DRAGON", 540, 690, 130, lt - .5, "#ffffff", "#d8232f")
    if lt > 1.55: tag(c, "IN YOUR KITCHEN", 540, 690, 104, lt - 1.55, "#1d1b33", "#ffd23f")
def S_first(c, lt, k):                   # But sometimes your brain wakes up first.
    room_(c, True); tag(c, "BODY: ASLEEP" if lt < 1.2 else "BRAIN: AWAKE", 540, 620, 116, lt - .15 if lt < 1.2 else lt - 1.2, "#ffffff", "#3a3f8c" if lt < 1.2 else "#2f8f4f"); inbed(c, lt, "sleep", y=1600); react(c, 830, 1300, "zzz", .3 + .08 * math.sin(lt * 2), 1.0); w = lt > 1.2; brain(c, 540, 1010, .85, lt, "sleep" if not w else "happy", arms=((-190, 60), (190, 60)) if not w else ((-210, -150), (210, -150))); bubble(c, 800, 790, "Morning!", min(1, max(0, lt - 1.4) / .3), 78, (-1, 1)) if lt > 1.4 else None
def S_name(c, lt, k): room_(c, True, True); inbed(c, lt, "unsure"); tag(c, "SLEEP PARALYSIS", 540, 720, 108, lt - .35, "#1d1b33", "#ffd23f")
PP = [("kid", random_casual("kid", s, ME)) for s in (7, 23, 34, 41, 52, 63, 74, 85, 96)]
def S_ten(c, lt, k):                     # About one in ten people get it.
    sky(c, (0, "#ffe9b8"), (1, "#ffd27f")); h = lt > .75; pos = [(120 + i * 210, 1400 if j == 0 else 1830) for j in range(2) for i in range(5)]
    for n, (x, y) in enumerate(pos):
        me = n == 7; st = ME if me else PP[n if n < 7 else n - 1][1]; f = lambda q: actor(q, "kid", st, x, y - (10 if me and h else 0), .60 * (1.08 if me and h else 1), [(0, dict(exp="shocked" if me and h else "happy", pose=SHR if me and h else P0))], lt, n)
        f(c) if not h or me else lit(c, f, (.62, .6, .6))
    tag(c, "1 IN 10", 540, 720, 170, lt - .3, "#1d1b33", "#ffd23f")
def S_who(c, lt, k):                     # you might see someone in the corner.
    s = lt > 2.0; room_(c, True, False); lit(c, lambda q: coat_(q, 905, 1545, 1.0), (.30, .2, .2)); inbed(c, lt, "unsure" if not s else "scared", x=430); react(c, 720, 930, "?", .3 + .1 * math.sin(lt * 2), 1.3) if s else None
    if s: tag(c, "WHO'S THAT?", 480, 650, 112, lt - 2.2, "#ffffff", "#3a3f8c")
def S_coat(c, lt, k):                    # It's your coat. It's always your coat.
    room_(c, False, False); coat_(c, 905, 1545, 1.0); inbed(c, lt, "happy" if lt > 1.0 else "idle", False, x=430); tag(c, "YOUR COAT", 540, 690, 140, lt - .2, "#1d1b33", "#ffd23f") if lt < 1.0 else tag(c, "ALWAYS YOUR COAT", 540, 680, 92, lt - 1.0, "#1d1b33", "#ffd23f")
def S_hurt(c, lt, k):                    # It can't hurt you. It lasts a few seconds, maybe a few minutes.
    room_(c, True, True); inbed(c, lt, "idle"); 
    if lt < .95: tag(c, "IT CAN'T HURT YOU", 540, 690, 100, lt - .1, "#ffffff", "#2f8f4f")
    else: v = int(90 * ease(cl((lt - .95) / 1.9))); tag(c, f"{v // 60}:{v % 60:02d}", 540, 680, 160, 1, "#ffd23f", "#141d42"); tag(c, "SECONDS TO MINUTES", 540, 860, 70, lt - 1.4, "#ffffff", "#1f7fd0")
def S_click(c, lt, k):                   # Then... click. You're back.
    f = cl((lt - .48) / .08); 
    if lt < .9: bodybg(c); switch(c, 540, 1230, 1.5, f); tag(c, "CLICK", 540, 690, 170, lt - .5, "#ffffff", "#2f8f4f")
    else: bedroom(c, False, True); jake(c, 560, 1790, 1.08, lt - .9, "happy", jump=80, **UP); tag(c, "YOU'RE BACK!", 540, 690, 124, lt - .9, "#ffffff", "#2f8f4f")
def S_ask(c, lt, k): room_(c, False, True); inbed(c, lt, "unsure", False); outline_text(c, "HAS IT HAPPENED", 540, 610, 104, "#ffffff", 24); outline_text(c, "TO YOU?", 540, 755, 160, "#ffd23f", 28)

SHOTS = [(0, S_hook, "push"), (2.07, S_cant, "push"), (4.06, S_worry, "pull"), (4.79, S_switch, "push"), (7.15, S_brain, "pull"), (10.22, S_act, "push"), (11.69, S_dragon, "pull"), (13.99, S_first, "push"), (16.42, S_name, "pull"), (18.05, S_ten, "push"), (19.88, S_who, "push"), (23.37, S_coat, "pull"), (25.37, S_hurt, "push"), (28.58, S_click, "hold"), (29.98, S_ask, "pull")]
WORDS = json.load(open(OUT + "/words.json")); CAP = run.caps(WORDS, 3); SKIP = {a for a, b in CAP}      # owner's note: no word-for-word captions here, only the big key-word cards
FX = dict(pop=(2.4, 4.15, 5.75, 8.7, 10.85, 13.3, 15.45, 16.8, 18.4, 23.6, 24.4, 26.35, 26.9), thud=(9.05, 22.0, 29.1), ding=(25.5, 29.5))
frame = M.frame; run.setup(globals())
if __name__ == "__main__": run.go(globals())
