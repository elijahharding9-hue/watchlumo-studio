"""What if you had to say YES to everything for 24 hours? CAME TRUE look + spring camera (ctcam).
python3 sayyes.py still t.. | match | render [ONLY=a,b]"""
import sys, os, math, json, random
sys.path.insert(0, "/home/claude/kit")
import ctrun as R; sys.modules.setdefault("run", R)
from y3026 import *
import ctcam as CC
from locations import fairy_lights
OUT = "/home/claude/sayyes"; JOB = "/home/claude/watchlumo-studio/jobs/2026-12-28-sayyes"; END = 34.45
os.makedirs(OUT, exist_ok=True)
WORDS = [[w, a, b] for w, a, b in json.load(open(JOB + "/words_raw.json")) if not w.startswith("[")]
def WT(s, n=0): return [w[1] for w in WORDS if w[0].strip('.,?!"').lower() == s][n]
T_YES1, T_GREAT, T_MOM, T_PAN, T_Y2, T_FRIEND, T_Y3 = WT("yes"), WT("first"), WT("mom"), WT("pancakes"), WT("yes", 1), WT("friend"), WT("yes", 2)
T_BRO, T_ROOM, T_Y4, T_STR, T_PARROT, T_Y5 = WT("brother"), WT("room"), WT("yes", 3), WT("stranger"), WT("parrot"), WT("yes", 4)
T_AUNT, T_EVERY, T_HAND, T_LUNCH, T_THREE, T_BIKE, T_HAIR, T_NOT, T_SOME, T_TOMO, T_SAY = (WT("aunt"), WT("every"), WT("hand"), WT("lunch"), WT("three"),
    WT("bike"), WT("haircut"), WT("not"), WT("someone"), WT("tomorrow"), WT("say"))
CHEER = dict(L=(150, 165, False), R=(150, 165, False)); HANDUP = dict(L=(20, 10, False), R=(165, 175, False)); POINTR = dict(L=(20, 10, False), R=(88, 90, False))
PLEAD = dict(L=(35, -83, True), R=(35, -83, True)); OFFER = dict(L=(20, 10, False), R=(80, 60, False)); WAVE = dict(L=(20, 10, False), R=(120, 165, False))
BRO = random_casual("kid", 23, ME); FRIEND = random_casual("kid", 41, ME); STRANGER = guy(14); AUNT = random_casual("mom", 5, MUM) if True else MUM
def cl(x): return max(0.0, min(1.0, x))

# ======================================================== props
def yes_stamp(c, x, y, s, k=1.0, rot=-.12):
    if k <= 0: return
    q = 2.2 - 1.2 * min(1, k) if k < 1 else 1.0
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * q, s * q); c.select_font_face("Poppins", 0, 1); c.set_font_size(110); e = c.text_extents("YES")
    rrect(c, -e[2] / 2 - 26, -78, e[2] / 2 + 26, 62, 18); c.set_source_rgba(.85, .1, .14, .95); c.set_line_width(13); c.stroke(); c.move_to(-e[2] / 2 - e[0], 40); c.show_text("YES"); c.restore()
def clock24(c, x, y, s, secs):
    h, m, ss = int(secs // 3600), int(secs % 3600 // 60), int(secs % 60)
    c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -230, -80, 230, 80, 30); c.set_source_rgb(*H_("#10142e")); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(9); c.stroke()
    text(c, f"{h:02d}:{m:02d}:{ss:02d}", 0, 34, 104, H_("#ff4d4d")); c.restore()
def pancakes(c, x, y, s, n, lt):
    A = Art(c, 7, OLC); A.ell(x, y + 10 * s, 190 * s, 40 * s, (1, 1, 1))
    for i in range(n): A.ell(x + 4 * math.sin(i * 1.7) * s, y - i * 34 * s, 140 * s, 30 * s, H_("#e9a95a"))
    top = y - (n - 1) * 34 * s; A.ell(x, top - 6 * s, 110 * s, 18 * s, H_("#8a4a1a"), ol=False); A.poly([(x - 30 * s, top - 30 * s), (x + 30 * s, top - 30 * s), (x + 30 * s, top + 6 * s), (x - 30 * s, top + 6 * s)], H_("#ffe38a"), smooth=False)
def parrot(c, x, y, s, lt, flap=0.0, flip=1):
    c.save(); c.translate(x, y); c.scale(s * flip, s); A = Art(c, 7, OLC); w = math.sin(lt * 30) * flap
    A.poly([(-30, 40), (30, 40), (10, 190), (-10, 190)], H_("#2a6fd6"), smooth=False)                         # tail
    A.ell(0, 0, 70, 90, H_("#2fbf55")); A.ell(0, -90, 58, 56, H_("#e23b3b"))                                    # body, head
    A.poly([(-20, -40 - 60 * w), (-110, -10 - 120 * w), (-60, 50)], H_("#27a347"), smooth=False)               # wing
    A.poly([(40, -100), (88, -80), (44, -62)], H_("#ffd23f"), smooth=False); A.ell(18, -104, 15, 15, (1, 1, 1)); A.ell(22, -104, 7, 7, OLC, ol=False)
    for sg in (-1, 1): A.limb([(sg * 20, 80), (sg * 24, 110)], 8, H_("#ffb43f"))
    c.restore()
def plate(A, x, y, s, rot=0.0):
    A.ell(x, y, 100 * s, 22 * s, (1, 1, 1)); A.ell(x, y - 2 * s, 66 * s, 13 * s, H_("#dfe6ef"), ol=False)
def dish_tower(c, x, base, s, n, lt, wob=1.0):
    A = Art(c, 6, OLC)
    for i in range(n): plate(A, x + wob * 26 * math.sin(lt * 3 + i * .35) * (i / max(1, n)) ** 1.6, base - i * 26 * s, s)
    rr = random.Random(3)
    for i in range(6): A.ell(x + rr.uniform(-60, 60) * s, base - rr.uniform(0, n * 26) * s, 10 * s, 6 * s, H_("#c77a3a"), ol=False)
def party(c, x, y, s, k, col):
    if k <= 0: return
    q = back(min(1, k / .25), 1.7) * s; c.save(); c.translate(x, y); c.scale(q, q); A = Art(c, 8, OLC)
    rrect(c, -150, -190, 150, 190, 26); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*OLC); c.set_line_width(8); c.stroke()
    A.poly([(-110, 60), (110, 60), (110, 130), (-110, 130)], H_(col), smooth=False); A.poly([(-90, 0), (90, 0), (90, 60), (-90, 60)], H_("#ffb3d1"), smooth=False)
    for i in range(3): A.poly([(-48 + i * 44, -60), (-40 + i * 44, -60), (-40 + i * 44, 0), (-48 + i * 44, 0)], H_("#3fa7ff"), smooth=False); A.ell(-44 + i * 44, -74, 9, 15, H_("#ffb43f"))
    text(c, "PARTY!", 0, -120, 56, H_(col)); c.restore()
def bike(c, x, y, s):
    A = Art(c, 9, OLC)
    for dx in (-150, 150): c.arc(x + dx * s, y, 95 * s, 0, 6.3); c.set_source_rgb(*OLC); c.set_line_width(16 * s); c.stroke(); c.arc(x + dx * s, y, 12 * s, 0, 6.3); c.fill()
    A.limb([(x - 150 * s, y), (x - 20 * s, y - 120 * s), (x + 80 * s, y - 120 * s), (x + 150 * s, y)], 18 * s, H_("#e23b3b")); A.limb([(x - 20 * s, y - 120 * s), (x + 10 * s, y)], 18 * s, H_("#e23b3b"))
    A.limb([(x + 80 * s, y - 120 * s), (x + 60 * s, y - 190 * s), (x + 120 * s, y - 200 * s)], 14 * s, H_("#555a66")); A.ell(x - 40 * s, y - 150 * s, 50 * s, 18 * s, OLC, ol=False)
def bowlcut(c, x, fy, sc, k=1.0):
    """the haircut you did NOT want (sits on the kid's head)"""
    if k <= 0: return
    hx, hy = x, fy - 640 * sc; A = Art(c, 8 * sc, OLC); r = 178 * sc
    A.shape(lambda q: (q.move_to(hx - r, hy + 30 * sc), q.curve_to(hx - r, hy - 1.25 * r, hx + r, hy - 1.25 * r, hx + r, hy + 30 * sc), q.line_to(hx - r, hy + 30 * sc), q.close_path()), H_("#6b3e22"))
    c.set_source_rgba(0, 0, 0, .25); c.set_line_width(5 * sc)
    for i in range(9): xx = hx - r * .85 + i * r * .21; c.move_to(xx, hy + 26 * sc); c.line_to(xx, hy + 2 * sc); c.stroke()
def bubble2(c, x, y, s, k, size=64, tail=(0, 1)):
    if k > 0: bubble(c, x, y, s, min(1, k), size, tail)

# ======================================================== sets (full frame, drawn wider than the screen so the camera can move)
def walls(c, top, bot, floor="#b98a5e", fy=1600):
    c.set_source(lin(0, fy, (0, top), (1, bot))); c.rectangle(-600, -600, W + 1200, fy + 600); c.fill()
    c.set_source_rgb(*H_(floor)); c.rectangle(-600, fy, W + 1200, 1200); c.fill(); c.set_source_rgb(1, 1, 1); c.rectangle(-600, fy - 14, W + 1200, 18); c.fill()
    c.set_source_rgba(0, 0, 0, .08)
    for i in range(-4, 10): c.move_to(i * 160, fy + 4); c.line_to(i * 220 - 260, 2600); c.set_line_width(5); c.stroke()
def set_bed(c, lt): bedroom(c, False, True)
def set_kitchen(c, lt):
    walls(c, "#ffe7c2", "#ffd59a", "#c98f5e"); P.window(c, 330, 900, 1.15); P.kitchen_unit(c, 300, 1620, 1.5, "#2bb5a5", width=620); P.fridge(c, 960, 1620, 1.6)
    P.wall_clock(c, 800, 700, 1.2, 8, 5); A = Art(c, 7, OLC)
    for i, col in enumerate(("#e23b3b", "#3fa7ff", "#ffd23f")): A.ell(120 + i * 60, 1150, 26, 26, H_(col))
def set_hall(c, lt):
    walls(c, "#b7d3ff", "#9cc0f2", "#a0784f"); P.door(c, 760, 1620, 1.7, state="open", inside="#cfeaff"); P.picture(c, 280, 860, 1.3); P.plant(c, 120, 1620, 1.4)
    c.save(); c.rectangle(660, 1160, 210, 450); c.clip(); sky(c, (0, "#8fd0ff"), (1, "#dff1fb")); P.tree(c, 760, 1620, .8); c.restore()
def set_street(c, lt):
    sky(c, (0, "#7cc4ee"), (1, "#dff1fb"), y1=1500); P.shop_front(c, 300, 1500, 1.5, "PETS", "#2bb5a5"); P.shop_front(c, 980, 1500, 1.5, "CAFE", "#e2734a")
    c.set_source_rgb(*H_("#d6d0c4")); c.rectangle(-600, 1500, W + 1200, 600); c.fill(); P.tree(c, -120, 1520, 1.4); P.street_light(c, 650, 1520, 1.3)
def set_dining(c, lt):
    walls(c, "#c8e6c9", "#a5d6a7", "#8a5a3a"); P.window(c, 300, 820, 1.1); P.picture(c, 820, 760, 1.2); fairy_lights(c, -100, W + 100, 560, lt)
    P.table(c, 540, 1680, 2.2, "#b07a45", cloth="#d8232f")
def set_race(c, lt):
    sky(c, (0, "#7cc4ee"), (1, "#dff1fb"), y1=1450); P.tree(c, 80, 1460, 1.3); P.tree(c, 1000, 1460, 1.2, "round", "#2f9150")
    c.set_source(lin(1450, H, (0, "#8acb6a"), (1, "#63a44b"))); c.rectangle(-600, 1450, W + 1200, 900); c.fill()
    c.set_source_rgb(*H_("#c9744a")); c.rectangle(-600, 1640, W + 1200, 260); c.fill(); c.set_source_rgb(1, 1, 1)
    for i in range(16): c.rectangle(-500 + i * 140, 1760, 70, 14); c.fill()
    A = Art(c, 8, OLC); A.limb([(150, 1650), (150, 950)], 18, H_("#ffffff")); A.limb([(930, 1650), (930, 950)], 18, H_("#ffffff"))
    A.poly([(150, 960), (930, 960), (930, 1080), (150, 1080)], H_("#e23b3b"), smooth=False); text(c, "BIKE RACE", 540, 1045, 84, (1, 1, 1))
def set_salon(c, lt):
    walls(c, "#ffd6e7", "#ffc2d9", "#e9e2da"); P.mirror(c, 540, 900, 2.6, w=170, h=170); P.plant(c, 960, 1600, 1.2)
    c.set_source_rgb(*H_("#1c1830"))
    for i in range(10): c.rectangle(-600 + i * 240, 1600, 120, 120); c.rectangle(-480 + i * 240, 1720, 120, 120)
    c.fill()
def set_living(c, lt):
    walls(c, "#d9a1a1", "#c98a8a", "#8a5a3a"); P.window(c, 820, 860, 1.1); P.floor_lamp(c, 120, 1610, 1.4); P.sofa(c, 540, 1630, 2.0, "#3a6fd6")
    fairy_lights(c, -100, W + 100, 560, lt)

# ======================================================== shots (word-matched)
def jk(c, x, fy, sc, lt, exp, pose=P0, **kw): jake(c, x, fy, sc, lt, exp, **pose, **kw)
def S_hook(c, lt):           # For the next twenty-four hours, you have to say yes to everything.
    set_bed(c, lt); jk(c, 540, 1850, 1.15, lt, "shocked" if lt < 2.3 else "unsure", P0 if lt < 2.3 else SHR)
    yes_stamp(c, 548, 1850 - 690 * 1.15, .75, 1.0)
def U_hook(c, lt): clock24(c, 540, 330, .9, 24 * 3600 - max(0, lt - .7) * 1)
def title(c): outline_text(c, "SAY YES TO", 540, 560, 132, "#ffffff", 26); outline_text(c, "EVERYTHING", 540, 720, 142, "#ffd23f", 28)
def S_great(c, lt):          # At first it's great.
    set_bed(c, lt); jk(c, 540, 1850, 1.15, lt, "happy", CHEER, hop=60); sparkles(c, 540, 1000, lt, 9, 420, 1.3, 4)
def S_mom(c, lt):            # Mom asks if you want pancakes. Yes.
    set_kitchen(c, lt); n = 3 + int(cl((lt - (T_PAN - T_MOM)) / 1.2) * 6)
    A_(c, "mom", MUM, 300, 1880, 1.02, lt, "happy", OFFER, 2); pancakes(c, 560, 1420, .9, n, lt)
    jk(c, 820, 1880, 1.0, lt, "happy" if lt > T_Y2 - T_MOM - .1 else "idle", CHEER if lt > T_Y2 - T_MOM - .1 else P0)
    bubble2(c, 800, 1880 - 830, "YES!", (lt - (T_Y2 - T_MOM - .05)) / .25, 80, (0, 1))
def U_mom(c, lt): pass
def S_friend(c, lt):         # Your friend asks if you want to come over. Yes.
    set_hall(c, lt); A_(c, "kid", FRIEND, 760, 1900, .95, lt, "happy", WAVE, 4, wave=12)
    jk(c, 300, 1890, 1.05, lt, "happy" if lt > T_Y3 - 8.3 - .1 else "idle", CHEER if lt > T_Y3 - 8.3 - .1 else P0)
    bubble2(c, 320, 1890 - 850, "YES!", (lt - (T_Y3 - 8.3 - .05)) / .25, 80, (0, 1))
def U_friend(c, lt): pass
def S_bro(c, lt):            # Then your little brother asks if he can have your room... Yes.
    set_bed(c, lt); y4 = lt - (T_Y4 - 11.1)
    if y4 < .3: A_(c, "kid", BRO, 740, 1880, .82, lt, "sad", PLEAD, 7)
    else: A_(c, "kid", BRO, 760, 1880, .82, lt, "happy", CHEER, 7, jump=120)
    jk(c, 380, 1880, 1.05, lt, "sad" if y4 > 0 else "unsure", P0 if y4 > 0 else SHR)
    bubble2(c, 390, 1880 - 830, "...yes", (y4 + .05) / .25, 72, (0, 1))
def U_bro(c, lt): pass
def S_parrot(c, lt):         # A stranger asks you to hold his parrot. Yes.
    set_street(c, lt); A_(c, "man", STRANGER, 780, 1900, 1.0, lt, "smug", OFFER, 5)
    y5 = lt - (T_Y5 - 15.2); f = ease(cl(y5 / .35))
    jk(c, 360, 1890, 1.05, lt, "shocked" if y5 > .3 else "unsure", P0)
    px, py = 940 + (360 - 940) * f, 1220 + (1890 - 1.05 * 720 - 115 - 1220) * f - 260 * math.sin(math.pi * f)
    parrot(c, px, py, .9, lt, 1.0 if 0 < y5 < .4 else .2, -1 if f > 0 else 1)
    bubble2(c, 600, 1890 - 860, "...yes?", (y5 + .05) / .25, 66, (-.6, 1))
def U_parrot(c, lt): pass
def S_aunt(c, lt):           # Your aunt asks who wants to wash every single dish from Christmas dinner...
    set_dining(c, lt); n = 6 + int(34 * ease(cl((lt - (T_EVERY - 18.68) + .2) / 1.4)))
    dish_tower(c, 600, 1480, 1.15, n, lt, 1.0); A_(c, "mom", AUNT, 230, 1900, 1.0, lt, "smug", POINTR, 9)
def S_hand(c, lt):           # ...and your hand goes up on its own.
    set_dining(c, lt); dish_tower(c, 900, 1480, 1.15, 40, lt, 1.0); up = lt - (T_HAND - 22.5) > -.15
    jk(c, 480, 1880, 1.1, lt, "scared" if up else "unsure", HANDUP if up else P0, shake=1.5 if up else 0)
def S_party(c, lt):          # By lunch, you've agreed to three birthday parties,
    walls(c, "#ffe082", "#ffd54f", "#b98a5e"); fairy_lights(c, -100, W + 100, 520, lt)
    jk(c, 540, 1900, 1.0, lt, "tired", P0); A = Art(c, 7, OLC); A.poly([(540 - 62, 1900 - 655), (540 + 62, 1900 - 655), (540, 1900 - 860)], H_("#ff5a9f"), smooth=False); A.ell(540, 1900 - 865, 18, 18, H_("#ffd23f")); P.wall_clock(c, 860, 760, 1.3, 12, 0)
def U_party(c, lt):
    b = T_THREE - 24.5
    for i, (x, y, col) in enumerate(((210, 900, "#e23b3b"), (540, 760, "#3fa7ff"), (870, 900, "#35a36a"))): party(c, x, y, .78, lt - b - i * .22, col)
def S_bike(c, lt):           # a bike race,
    set_race(c, lt); x = 540 + 40 * math.sin(lt * 8); bike(c, x, 1720, 1.15)
    jk(c, x - 10, 1650, .95, lt, "scared", dict(L=(70, 60, False), R=(70, 60, False)), shake=2.0)
    A = Art(c, 7, OLC); hy = 1650 - 668 * .95; A.shape(lambda q: (q.move_to(x - 160, hy), q.curve_to(x - 160, hy - 210, x + 150, hy - 210, x + 150, hy), q.close_path()), H_("#3fa7ff")); A.limb([(x - 170, hy), (x + 160, hy)], 16, H_("#2a6fd6"))
    c.set_source_rgba(1, 1, 1, .7); c.set_line_width(10); c.set_line_cap(1)
    for i in range(6): yy = 1200 + i * 90; q = (lt * 4 + i * .3) % 1; c.move_to(60 + 300 * q, yy); c.line_to(220 + 300 * q, yy); c.stroke()
def S_hair(c, lt):           # and a haircut you did NOT want.
    set_salon(c, lt); k = cl((lt - (T_NOT - 28.2) + .5) / .2)
    jk(c, 540, 1900, 1.1, lt, "shocked" if k > 0 else "unsure", P0); bowlcut(c, 540, 1900, 1.1, k)
    if k <= 0:
        A = Art(c, 6, OLC); sx = 740 + 30 * math.sin(lt * 20)
        A.limb([(sx, 1000), (sx + 80, 1080)], 16, H_("#c0c4cc")); A.limb([(sx + 80, 1000), (sx, 1080)], 16, H_("#c0c4cc"))
def S_ask(c, lt):            # Then someone asks, "Do you want to do this again tomorrow?"
    set_living(c, lt); jk(c, 540, 1720, 1.0, lt, "tired", P0); parrot(c, 560, 1720 - 1.0 * 690, .5, lt)
def U_ask(c, lt): bubble2(c, 540, 600, "AGAIN TOMORROW?", (lt - (T_SOME - 30.4 + .5)) / .25, 64, (0, 1))
def S_say(c, lt):            # And you say...
    set_living(c, lt); jk(c, 540, 1720, 1.0, lt, "shocked", P0); parrot(c, 560, 1720 - 690, .5, lt)
def U_none(c, lt): pass

SH = [(0.0, "hook", S_hook, U_hook), (T_GREAT - .15, "great", S_great, None), (5.60, "mom", S_mom, U_mom), (8.30, "friend", S_friend, U_friend),
      (11.10, "bro", S_bro, U_bro), (15.20, "parrot", S_parrot, U_parrot), (18.68, "aunt", S_aunt, None), (22.50, "hand", S_hand, None),
      (24.50, "party", S_party, U_party), (27.45, "bike", S_bike, None), (28.30, "hair", S_hair, None), (30.40, "ask", S_ask, U_ask),
      (33.25, "say", S_say, None), (END - 0.35, "loop", None, None)]
CUES = [
    (0.0, dict(x=540, y=1150, z=1.0, cut=True)), (0.05, dict(x=540, y=1100, z=1.12, k=1.1)), (T_YES1 - .2, dict(x=545, y=1080, z=1.55, rot=-3, k=6)),   # crash on the YES
    (T_GREAT - .15, dict(x=540, y=1300, z=1.0, rot=0, cut=True)), (T_GREAT - .1, dict(x=540, y=1250, z=1.12, rot=2, k=2)),
    (5.60, dict(x=330, y=1250, z=1.45, cut=True)), (5.65, dict(x=420, y=1220, z=1.3, k=2)), (T_PAN - .2, dict(x=520, y=1100, z=1.6, rot=-2, k=4)),   # mom, then the stack
    (T_Y2 - .25, dict(x=720, y=1250, z=1.35, rot=0, k=5)),
    (8.30, dict(x=760, y=1250, z=1.45, cut=True)), (8.35, dict(x=620, y=1280, z=1.2, k=2)), (T_Y3 - .25, dict(x=340, y=1250, z=1.4, rot=2, k=5)),
    (11.10, dict(x=740, y=1420, z=1.6, cut=True)), (11.15, dict(x=580, y=1350, z=1.25, k=2)), (T_Y4 - .2, dict(x=420, y=1300, z=1.45, rot=-2, k=4)), (T_Y4 + .4, dict(x=600, y=1300, z=1.15, rot=0, k=4)),
    (15.20, dict(x=780, y=1250, z=1.45, cut=True)), (15.25, dict(x=640, y=1250, z=1.15, k=2)), (T_Y5 - .1, dict(x=420, y=1220, z=1.4, rot=-3, k=4)),
    (18.68, dict(x=300, y=1250, z=1.4, cut=True)), (18.72, dict(x=420, y=1300, z=1.2, k=2)), (T_EVERY - .2, dict(x=600, y=1300, z=1.0, rot=0, k=1.6)),
    (T_EVERY + .4, dict(x=600, y=800, z=1.3, k=1.4)),                                                                  # tilt up the dish tower
    (22.50, dict(x=480, y=1250, z=1.6, cut=True)), (T_HAND - .1, dict(x=500, y=1000, z=1.35, rot=3, k=7)),              # hand shoots up
    (24.50, dict(x=540, y=1200, z=1.3, cut=True)), (24.55, dict(x=540, y=1100, z=1.05, k=1.5)),
    (27.45, dict(x=540, y=1300, z=1.35, rot=-4, cut=True)), (27.5, dict(x=540, y=1350, z=1.2, rot=4, k=3)),
    (28.30, dict(x=540, y=1350, z=1.2, cut=True)), (T_NOT - .3, dict(x=540, y=1200, z=1.75, rot=-2, k=7)),               # crash on the haircut
    (30.40, dict(x=540, y=1250, z=1.0, cut=True)), (30.45, dict(x=540, y=1150, z=1.15, k=1.2)),
    (33.25, dict(x=540, y=1150, z=1.3, cut=True)), (33.3, dict(x=540, y=1050, z=1.9, k=3)),                               # push in: he opens his mouth...
]
CAM = CC.SpringCam(CUES, END)
CAP = R.caps(WORDS, 0); SKIP = set(); N.WORDS, N.CAP, N.SKIP, N.END = WORDS, CAP, SKIP, END
frame = CC.make_frame(SH, CAM, END, N.caption, title, "hook", 1.7)

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "still": CC.stills(frame, a[2:], "/tmp/sy.png")
    elif a[1] == "match": CC.word_match(SH, CAP, WORDS)
    elif a[1] == "render":
        only = None
        if os.environ.get("ONLY"): x0, x1 = os.environ["ONLY"].split(","); only = [(float(x0), float(x1))]
        CC.render(frame, END, "sayyes", "/home/claude/sayyes_v.mp4", only)
