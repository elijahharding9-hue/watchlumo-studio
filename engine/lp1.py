"""WatchLumo Short: You're the Last Person on Earth (Part 1). Style B, vertical. Reuses vanished.py's renderer.
python3 lp1.py stills | render A B OUT"""
import math, random, os, sys, json, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vanished as V, ep1, ep1_open as O, ep1_day1 as D, style_hh as S
from ep1 import C, P, INK, figure, who, YOU, street_base, ins_phone, ins_calls, walkers_right, NOANIM, FONTB, mix, shade
W, H, SS = 1920, 1080, 2
JOB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "jobs", "lastperson1")
WORDS = json.load(open(f"{JOB}/words.json"))
WS = [w[0].lower().strip('.,?!…"') for w in WORDS]
def at(phrase, n=0):
    p = phrase.lower().split(); hits = [i for i in range(len(WS)) if WS[i:i + len(p)] == p]
    if len(hits) <= n: raise KeyError(phrase)
    return WORDS[hits[n]][1] - 0.12
# ---------------------------------------------------------------- inserts (keep the subject inside x 660-1260: the vertical window)
def wall(c, col=(226, 214, 190), floor=(150, 110, 80), fy=820):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=col)
    if fy < H: c.d.rectangle([P(0, fy), P(W, H)], fill=floor); c.line([(0, fy), (W, fy)], 5)
def front_door(c, t):
    wall(c, (190, 200, 186), (170, 160, 150), 900)
    c.d.rectangle([P(700, 160), P(1220, 900)], fill=(250, 230, 170))   # warm light from inside
    a = min(1, 0.25 + t * 0.35); dw = 520 * (1 - a * 0.75)   # door swinging open on its own
    c.poly([(700, 160), (700 + dw, 190), (700 + dw, 880), (700, 900)], (120, 50, 40), 6)
    c.ell(700 + dw - 40, 540, 16, 16, (230, 190, 90), 3)
    c.d.rectangle([P(680, 140), P(1240, 160)], fill=(250, 250, 246), outline=INK, width=4 * SS)
    c.d.polygon([P(700, 900), P(1220, 900), P(1500, H), P(500, H)], fill=(255, 230, 160, 60))   # light spilling out
    c.d.rectangle([P(1260, 380), P(1300, 440)], fill=(200, 200, 205), outline=INK, width=3 * SS)
def keys(c, t):
    wall(c, (226, 214, 190), (120, 84, 56), 620)
    c.d.rectangle([P(560, 560), P(1360, 640)], fill=(150, 110, 80), outline=INK, width=6 * SS)   # side table top
    c.d.ellipse([P(720, 500), P(1040, 600)], fill=(230, 230, 236), outline=INK, width=5 * SS)   # bowl
    sw = 10 * math.sin(t * 2.4)   # keyring still swinging a little
    c.d.ellipse([P(860 + sw, 470), P(940 + sw, 550)], outline=(200, 200, 210), width=8 * SS)
    for k, ang in enumerate((-0.5, 0.1, 0.7)):
        x0, y0 = 900 + sw + math.cos(ang + 1.3) * 40, 540
        c.limb([(x0, y0), (x0 + math.cos(ang) * 120, y0 + 40 + math.sin(ang) * 60)], 22, (210, 190, 120) if k != 1 else (190, 190, 200), 4)
    c.d.rounded_rectangle([P(1000, 520), P(1120, 570)], radius=12 * SS, fill=(220, 60, 70), outline=INK, width=4 * SS)   # fob
    c.d.rectangle([P(1180, 180), P(1340, 420)], fill=(120, 170, 210), outline=(150, 110, 80), width=12 * SS)   # photo frame
    c.ell(1260, 270, 34, 34, (250, 245, 239), 3); c.ell(1240, 330, 26, 26, (250, 245, 239), 3)
def living_room(c, t, you=False):
    wall(c, (210, 196, 220), (150, 120, 90), 760)
    c.d.rectangle([P(700, 300), P(1220, 600)], fill=(20, 20, 26), outline=INK, width=10 * SS)   # TV
    fl = 0.8 + 0.2 * math.sin(t * 17) * math.sin(t * 5)
    c.d.rectangle([P(720, 320), P(1200, 580)], fill=mix((60, 120, 200), (255, 255, 255), 0.2 * fl))
    c.d.rectangle([P(720, 520), P(1200, 580)], fill=(200, 40, 40)); c.d.text(P(960, 550), "BREAKING: NO SIGNAL", font=FONTB(30 * SS), fill=(255, 255, 255), anchor="mm")
    c.d.ellipse([P(560, 200), P(1360, 760)], fill=(140, 180, 255, int(30 * fl)))
    c.d.rectangle([P(900, 600), P(1020, 660)], fill=(40, 40, 50)); c.d.rectangle([P(640, 660), P(1280, 760)], fill=(120, 84, 56), outline=INK, width=6 * SS)
    c.d.rounded_rectangle([P(520, 820), P(1400, 1060)], radius=40 * SS, fill=(90, 110, 160), outline=INK, width=8 * SS)   # empty sofa (back to camera)
    c.d.ellipse([P(800, 790), P(980, 870)], fill=(110, 130, 180), outline=INK, width=4 * SS)   # a dent where someone sat
    c.d.rounded_rectangle([P(1180, 700), P(1240, 770)], radius=8 * SS, fill=(240, 240, 236), outline=INK, width=4 * SS)   # mug
    for j in range(3): u = (t * 0.6 + j / 3) % 1; c.ell(1210 + 10 * math.sin(u * 6), 690 - u * 90, 8 + 10 * u, 12 + 10 * u, (255, 255, 255, int(160 * (1 - u))), 0)
def police_front(c, t):
    ep1.gradient(c, (200, 210, 225), (230, 236, 242), 0, 300); c.d.rectangle([P(0, 300), P(W, H)], fill=(170, 176, 190))
    c.d.rectangle([P(600, 160), P(1320, 300)], fill=(30, 50, 110), outline=INK, width=8 * SS); c.d.text(P(960, 232), "POLICE", font=FONTB(110 * SS), fill=(255, 255, 255), anchor="mm")
    c.d.rectangle([P(760, 420), P(1160, 940)], fill=(60, 80, 120), outline=INK, width=8 * SS); c.line([(960, 420), (960, 940)], 6)
    on = int(t * 4) % 2; c.ell(960, 350, 40, 40, (80, 140, 255) if on else (40, 60, 120), 5)
    if on: c.d.ellipse([P(860, 250), P(1060, 450)], fill=(80, 140, 255, 50))
    c.d.rectangle([P(0, 940), P(W, H)], fill=(150, 150, 156))
def front_desk(c, t):
    wall(c, (200, 206, 214), (160, 160, 168), 800)
    c.d.rectangle([P(600, 200), P(1320, 300)], fill=(30, 50, 110)); c.d.text(P(960, 250), "FRONT DESK", font=FONTB(60 * SS), fill=(255, 255, 255), anchor="mm")
    a = 0.4 * math.sin(t * 0.8)   # empty office chair still turning
    c.d.rounded_rectangle([P(890 - 90 * abs(math.cos(a)), 420), P(1030 + 90 * abs(math.cos(a)) - 70, 640)], radius=20 * SS, fill=(40, 40, 50), outline=INK, width=5 * SS)
    c.d.rectangle([P(560, 620), P(1360, 900)], fill=(120, 84, 56), outline=INK, width=8 * SS)   # desk
    c.d.rectangle([P(600, 520), P(800, 640)], fill=(30, 30, 36), outline=INK, width=6 * SS); c.d.rectangle([P(615, 535), P(785, 625)], fill=(80, 160, 200))
    c.ell(1180, 610, 40, 18, (220, 190, 90), 4); c.ell(1180, 595, 10, 10, (220, 190, 90), 3)   # desk bell
    for j in range(4): c.d.rectangle([P(1000 + j * 22, 600 - j * 4), P(1120 + j * 22, 612 - j * 4)], fill=(250, 250, 246), outline=INK, width=2 * SS)
def radio_close(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(60, 64, 72))
    c.d.rounded_rectangle([P(760, 160), P(1160, 960)], radius=40 * SS, fill=(30, 30, 34), outline=INK, width=8 * SS)
    c.limb([(1080, 160), (1100, 20)], 20, (30, 30, 34), 4)
    c.d.rectangle([P(800, 220), P(1120, 400)], fill=(120, 200, 140) if int(t * 3) % 2 else (90, 160, 110), outline=INK, width=5 * SS)
    c.d.text(P(960, 310), "CH 7", font=FONTB(70 * SS), fill=(20, 40, 20), anchor="mm")
    for j in range(8): c.line([(810, 470 + j * 30), (1110, 470 + j * 30)], 6, (60, 60, 66))
    on = int(t * 5) % 2; c.ell(1100, 760, 26, 26, (255, 60, 50) if on else (100, 30, 30), 4)
    for j in range(10):   # crackle waves
        r = 60 + ((t * 300 + j * 50) % 400); c.d.arc([P(960 - r, 560 - r), P(960 + r, 560 + r)], 300, 360, fill=(220, 220, 230, max(0, 200 - int(r / 2))), width=4 * SS)
def cells(c, t):
    wall(c, (170, 176, 170), (120, 124, 130), 860)
    for k, x in enumerate((640, 960, 1280)):
        c.d.rectangle([P(x - 130, 240), P(x + 130, 860)], fill=(70, 74, 70), outline=INK, width=6 * SS)
        c.d.rectangle([P(x - 110, 700), P(x + 60, 760)], fill=(200, 200, 196), outline=INK, width=4 * SS)   # bench
        a = min(1, 0.6 + 0.08 * k + 0.05 * math.sin(t * 1.5 + k))   # barred doors hanging open
        dx = 260 * (1 - a)
        for j in range(7): xx = x - 130 + j * dx / 6 if dx > 20 else x - 130; c.line([(xx, 240), (xx - 40 * a, 270), (xx - 40 * a, 830), (xx, 860)], 6, (160, 166, 176))
def lobby(c, t):
    wall(c, (236, 222, 190), (240, 236, 228), 780)
    for j in range(8): c.line([(j * 280, 780), (j * 280 - 200, H)], 3, (210, 206, 196))
    for x in (640, 1280): c.d.rectangle([P(x - 40, 80), P(x + 40, 780)], fill=(250, 246, 236), outline=INK, width=5 * SS)
    cx = 960; c.line([(cx, 0), (cx, 160)], 4, (210, 180, 90))   # chandelier
    c.d.ellipse([P(cx - 220, 150), P(cx + 220, 240)], fill=(230, 196, 100), outline=INK, width=5 * SS)
    for j in range(9):
        x = cx - 200 + j * 50; g = 0.7 + 0.3 * math.sin(t * 6 + j); c.ell(x, 260 + (j % 2) * 20, 14, 22, (255, 240, 180), 3)
    c.d.ellipse([P(cx - 400, 60), P(cx + 400, 460)], fill=(255, 230, 160, 40))
    c.d.rectangle([P(760, 600), P(1160, 780)], fill=(120, 84, 56), outline=INK, width=6 * SS); c.d.text(P(960, 690), "RECEPTION", font=FONTB(44 * SS), fill=(230, 196, 100), anchor="mm")
    c.d.rectangle([P(1080, 540), P(1140, 600)], fill=(250, 250, 246), outline=INK, width=3 * SS)
def key_card(c, t):
    wall(c, (120, 84, 56), (120, 84, 56), 2000)
    c.d.rectangle([P(800, 260), P(1120, 860)], fill=(60, 50, 40), outline=INK, width=8 * SS)   # door lock panel
    on = t > 0.6; c.ell(960, 400, 24, 24, (60, 230, 110) if on else (220, 60, 50), 4)
    y = 700 - min(1, t * 1.5) * 180; c.d.rounded_rectangle([P(870, y - 160), P(1050, y + 100)], radius=16 * SS, fill=(230, 196, 100), outline=INK, width=5 * SS)
    c.d.text(P(960, y - 30), "PENTHOUSE", font=FONTB(26 * SS), fill=INK, anchor="mm")
def big_bed(c, t):
    wall(c, (60, 50, 70), (90, 70, 60), 700)
    c.d.rectangle([P(560, 200), P(1360, 620)], fill=(200, 170, 90), outline=INK, width=8 * SS)   # gold headboard
    for j in range(5): c.d.rectangle([P(600 + j * 150, 240), P(700 + j * 150, 580)], fill=(220, 190, 110), outline=INK, width=3 * SS)
    c.d.rectangle([P(500, 560), P(1420, 900)], fill=(250, 250, 252), outline=INK, width=8 * SS)
    c.d.rectangle([P(500, 700), P(1420, 900)], fill=(150, 30, 50), outline=INK, width=6 * SS)
    for x in (680, 1240): c.d.rounded_rectangle([P(x - 120, 520), P(x + 120, 640)], radius=40 * SS, fill=(255, 255, 255), outline=INK, width=5 * SS)
    j = max(0, math.sin(min(1, t / 0.7) * math.pi)) * 140   # you flop onto it, bouncing
    c.d.rounded_rectangle([P(800, 640 - j), P(1120, 720 - j)], radius=30 * SS, fill=(38, 156, 158), outline=INK, width=5 * SS)
    S.face(c, 960, 590 - j, 70, 6, (0, -0.4), "happy", "short", (30, 28, 34))
    c.d.text(P(960, 980), "$12,000 / NIGHT", font=FONTB(70 * SS), fill=(255, 226, 70), anchor="mm")
def wake(c, t):
    wall(c, (240, 220, 190), (250, 250, 252), 900)
    c.d.rectangle([P(0, 0), P(W, 900)], fill=(250, 230, 190)); c.d.polygon([P(1300, 0), P(1600, 0), P(1100, 900), P(800, 900)], fill=(255, 245, 210))   # morning light
    c.d.rounded_rectangle([P(660, 560), P(1260, 760)], radius=60 * SS, fill=(255, 255, 255), outline=INK, width=6 * SS)
    op = t > 0.9
    S.face(c, 960, 560, 170, 8, (0, -0.6), "calm", "short", (30, 28, 34), blink=not op)
    c.d.rectangle([P(500, 760), P(1420, H)], fill=(150, 30, 50), outline=INK, width=6 * SS)
def checkout(c, t):
    wall(c, (230, 232, 226), (210, 210, 204), 760)
    c.d.rectangle([P(560, 520), P(1360, 760)], fill=(200, 204, 210), outline=INK, width=6 * SS)
    for j in range(12): x = 600 + ((j * 70 + t * 120) % 720); c.line([(x, 540), (x, 600)], 3, (90, 90, 96))   # belt still moving
    c.d.rectangle([P(1180, 380), P(1340, 520)], fill=(30, 30, 36), outline=INK, width=5 * SS); c.d.text(P(1260, 450), "£0.00", font=FONTB(40 * SS), fill=(80, 255, 140), anchor="mm")
    c.d.rectangle([P(760, 80), P(1160, 180)], fill=(220, 60, 50)); c.d.text(P(960, 130), "TILL 4", font=FONTB(60 * SS), fill=(255, 255, 255), anchor="mm")
    c.d.rounded_rectangle([P(640, 450), P(760, 560)], radius=14 * SS, fill=(240, 200, 80), outline=INK, width=4 * SS)
def arms_full(c, t):
    ep1.supermarket(c) if False else None
def ice_cream(c, t):
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(200, 230, 245))
    for j in range(5): c.d.rectangle([P(0, 150 + j * 190), P(W, 160 + j * 190)], fill=(170, 200, 220))   # freezer shelves
    c.d.rounded_rectangle([P(720, 380), P(1200, 860)], radius=30 * SS, fill=(250, 240, 220), outline=INK, width=8 * SS)
    c.d.text(P(960, 470), "TRIPLE", font=FONTB(70 * SS), fill=(140, 70, 40), anchor="mm"); c.d.text(P(960, 560), "CHOC", font=FONTB(90 * SS), fill=(140, 70, 40), anchor="mm")
    for j, col in enumerate(((120, 70, 40), (250, 200, 210), (250, 240, 200))): c.ell(860 + j * 100, 330, 90, 70, col, 5)
    a = math.sin(t * 6) * 0.3; sx, sy = 1080, 260   # spoon digging in
    c.limb([(sx, sy), (sx + 220 * math.cos(-0.9 + a), sy - 220 * math.sin(-0.9 + a))], 26, (200, 200, 210), 5)
    c.d.text(P(960, 980), "7:02 AM", font=FONTB(70 * SS), fill=(40, 60, 90), anchor="mm")
def window_night(c, t):
    """from the hotel window: the city lit up, then every light dies block by block"""
    ep1.gradient(c, (14, 18, 40), (40, 46, 90), 0, H); rr = random.Random(4)
    for k in range(70):
        x = rr.uniform(300, 1620); w = rr.uniform(60, 160); h = rr.uniform(200, 760); dist = abs(x - 960) / 660
        c.d.rectangle([P(x, H - h), P(x + w, H)], fill=(22, 24, 44))
        off_t = 1.2 + dist * 1.4   # lights die from the middle outwards
        for wy in range(int(H - h + 20), H - 20, 36):
            for wx in range(int(x + 10), int(x + w - 10), 26):
                if rr.random() < 0.6 and t < off_t: c.d.rectangle([P(wx, wy), P(wx + 12, wy + 16)], fill=(255, 220, 140))
    c.d.rectangle([P(0, 0), P(W, H)], outline=(60, 50, 40), width=60 * SS)   # window frame
    c.line([(960, 0), (960, H)], 30, (60, 50, 40))
def phone_ringing(c, t, who_="Mom"):
    """a phone face-up on the pavement, buzzing, nobody picking up"""
    c.d.rectangle([0, 0, W * SS, H * SS], fill=(176, 172, 166))
    for j in range(8): c.line([(0, j * 150), (W, j * 150 + 40)], 4, (150, 146, 140))
    for j in range(10): c.line([(j * 220, 0), (j * 220 - 60, H)], 4, (150, 146, 140))
    bz = 6 * math.sin(t * 70) if (t % 1.2) < 0.7 else 0
    x0, y0 = 760 + bz, 160
    c.d.rounded_rectangle([P(x0, y0), P(x0 + 400, y0 + 760)], radius=50 * SS, fill=(24, 24, 30), outline=INK, width=8 * SS)
    c.d.rounded_rectangle([P(x0 + 24, y0 + 40), P(x0 + 376, y0 + 720)], radius=26 * SS, fill=(40, 60, 90))
    c.d.text(P(x0 + 200, y0 + 150), "Incoming call", font=FONTB(36 * SS), fill=(200, 210, 230), anchor="mm")
    c.d.text(P(x0 + 200, y0 + 240), who_, font=FONTB(80 * SS), fill=(255, 255, 255), anchor="mm")
    for cx, col in ((x0 + 100, (230, 60, 50)), (x0 + 300, (60, 200, 100))): c.ell(cx, y0 + 600, 50, 50, col, 4)
    if bz:
        for r in (80, 140, 200): c.d.arc([P(x0 + 200 - r * 2.4, y0 + 380 - r * 2.4), P(x0 + 200 + r * 2.4, y0 + 380 + r * 2.4)], 200, 340, fill=(255, 255, 255, 120), width=5 * SS)
    c.d.line([P(x0 + 60, y0 + 300), P(x0 + 330, y0 + 520)], fill=(255, 255, 255, 60), width=3 * SS)   # cracked screen
import lp1_sets as Z
def B(fn, *a, **k):   # base builder: reset the room camera lock, build on a fresh canvas
    def f():
        ep1.LOCK[0] = None; c = C(); fn(c, *a, **k); return c
    return f
def SH():
    sh = []
    def add(phrase, base, anim=NOANIM, cam=(1.0, 1.05, 0, 0, 0, 0), n=0, lab=None):
        sh.append(dict(p=phrase, n=n, base=base, anim=anim, cam=cam, lab=lab))
    def STD(**k):
        def f(): ep1.LOCK[0] = None; return street_base(k.pop("tod", "day"), **k)
        return f
    CLOSE = lambda X, Zc, **k: (lambda c, t: figure(c, X, Zc, who(YOU, **{kk: (v(t) if callable(v) else v) for kk, v in k.items()})))
    REACH = ((-0.30, 0.98), (-0.31, 0.76), (0.30, 1.25), (0.32, 1.5), None)
    # ---- hook
    add("you're the last person", STD(bus=False), lambda c, t: (V.litter_blow(c, t), figure(c, -6.25, 2.7, who(YOU, expr="shock", look=(0.7 * math.sin(t * 2), 0)))), (1.3, 1.15, -150, -120, 40, 40), lab=("LAST PERSON ON EARTH", True))
    add("and you've got no", STD(bus=False, camh=1.3), CLOSE(-5.8, 1.35, expr="worried", look=lambda t: (0.6 * math.sin(t * 2.4), 0)), (1.0, 1.08, 0, 0, -60, -60))
    add("one second the street's", STD(bus=False), lambda c, t: (V.crowd(c, t), figure(c, -6.25, 2.7, who(YOU, expr="calm", look=(0.2, 0)))), (1.05, 1.2, -70, -70, 40, 40))
    add("you blink", STD(bus=False, camh=1.3), lambda c, t: (V.crowd(c, t + 2.6), figure(c, -5.8, 1.4, who(YOU, expr="calm", blink=0.15 < t < 0.55))), (1.0, 1.05, 0, 0, -60, -60))
    add("and they're just gone", STD(bus=False), lambda c, t: (V.crowd(c, t + 3.6, vanish=3.6), figure(c, -6.25, 2.7, who(YOU, expr="shock", look=(0.6 * math.sin(t * 3), 0)))), (1.25, 1.1, -70, -50, 40, 40))
    add("but all their stuff", STD(bus=False, camh=11.0, hy=380, camx=0.0), lambda c, t: (V.litter_blow(c, t), S.birds(c), figure(c, -6.4, 22, who(YOU))), (1.15, 1.0, 0, 0, 0, 0))
    add("cars in the road", STD(camx=0.0, bus=False, camh=0.5, hy=560), lambda c, t: D.exhaust_cars(c, t), (1.35, 1.5, -200, -150, -130, -130))
    add("a bus with its", STD(), V.bus_exhaust, (1.1, 1.3, 330, 330, 40, 50))
    add("doors wide open", C, V.bus_doors, (1.05, 1.15, 640, 600, 0, 0))
    add("phones on the pavement", C, lambda c, t: phone_ringing(c, t, "Dad"), (1.0, 1.08, 0, 0, 0, 0))
    add("still ringing", C, lambda c, t: phone_ringing(c, t, "Babe"), (1.25, 1.35, 0, 0, 0, 0))
    add("with nobody to answer", STD(bus=False, camh=0.5, hy=560), lambda c, t: V.litter_blow(c, t), (1.5, 1.35, 0, 0, -120, -120))
    add("so you call your", STD(bus=False), lambda c, t: figure(c, -6.25 + 0.3 * math.sin(t * 1.6), 3.0, who(YOU, pose="phone_up", expr="worried", look=(0.3 * math.sin(t), 0))), (1.15, 1.2, -60, -60, 60, 60))
    add("forty times", C, lambda c, t: ins_calls(c, t + 0.3), (1.0, 1.06, 0, 0, 0, 0))
    add("but no response", STD(bus=False, camh=1.3), CLOSE(-5.8, 1.35, pose="phone_up", expr="cry", look=(0, 0.2)), (1.05, 1.12, 0, 0, -60, -60))
    # ---- day 1
    add("so you run all", STD(camx=0.0, bus=False, camh=0.45, hy=560), walkers_right([(YOU, -3.6, 5.0)], speed=4.0), (1.35, 1.35, -700, 600, -100, -100), lab=("DAY 1", False))
    add("the front door's unlocked", B(Z.house_front), lambda c, t: (Z.house_door(c, t), figure(c, 0.0, 4.0, who(YOU, back=True, arms=REACH))), (1.1, 1.3, 0, 0, 20, 30))
    add("her keys are on", B(Z.hall_keys), lambda c, t: (figure(c, 1.05, 3.3, who(YOU, expr="worried", look=(-0.8, 0.6))), Z.keys_anim(c, t)), (1.0, 1.06, 95, 95, 0, 30))
    add("the tv's still on", B(Z.lounge), lambda c, t: (Z.tv_anim(c, t), figure(c, 1.0, 4.9, who(YOU, expr="worried", look=(-0.7, 0)))), (1.05, 1.2, 0, 60, 0, 0))
    add("but she's not there", B(Z.lounge), lambda c, t: (Z.tv_anim(c, t), figure(c, 0.0, 1.5, who(YOU, expr="cry", look=(0.4 * math.sin(t * 1.5), 0.1)))), (1.0, 1.08, 0, 0, -40, -40))
    add("so you panic and", STD(camx=0.0, bus=False), walkers_right([(YOU, -3.6, 5.0)], speed=4.4), (1.0, 1.0, -460, 100, 60, 60))
    add("to the police station", B(Z.police_out), lambda c, t: (Z.police_lamp(c, t), figure(c, 0.3, 6.0 + 0.8 * t, who(YOU, pose="walk", back=True))), (1.05, 1.2, 0, 0, -60, -40))
    add("the streets are empty", STD(bus=False, camh=14.0, hy=380, camx=0.0, tod="evening", lit=0.3), lambda c, t: figure(c, -6.4, 20 - 1.0 * t, who(YOU, pose="walk")), (1.1, 1.25, 0, 0, 0, 0))
    add("with a silence", STD(tod="evening", lit=0.3, bus=False), lambda c, t: figure(c, -6.4, 4.0, who(YOU, back=True)), (1.1, 1.25, -40, -40, 0, -40))
    add("and as you thought", B(Z.desk_room), lambda c, t: (Z.desk_anim(c, t), figure(c, 0.0, 3.2, who(YOU, back=True))), (1.0, 1.15, 0, 0, 0, 0))
    add("nobody's at the front", B(Z.desk_room), lambda c, t: Z.desk_anim(c, t), (1.2, 1.4, 0, 20, 30, 30))
    add("radios crackling", B(Z.desk_room), lambda c, t: Z.desk_anim(c, t), (2.3, 2.6, 190, 190, 30, 30))
    add("every cell door", B(Z.cell_block), lambda c, t: figure(c, 0.0, 4.5 + 0.7 * t, who(YOU, pose="walk", back=True)), (1.0, 1.15, 0, 0, 0, 0))
    add("just empty", B(Z.cell_block), lambda c, t: figure(c, 0.0, 1.5, who(YOU, expr="worried", look=(0.6 * math.sin(t * 1.4), 0))), (1.0, 1.06, 0, 0, -40, -40))
    add("by night you're", STD(tod="night", lit=0.55, bus=False), lambda c, t: (D.lamps_on(c, 9), figure(c, -6.3, 3.6, who(YOU, pose="walk", expr="worried"))), (1.1, 1.2, -40, -40, 20, 20))
    add("so you stay in", B(Z.lobby_room), lambda c, t: (Z.chandelier(c, t), figure(c, 0.0, 4.0 + 1.2 * t, who(YOU, pose="walk", back=True))), (1.0, 1.15, 0, 0, -60, -40))
    add("it's just you now", B(Z.lobby_room), lambda c, t: (Z.chandelier(c, t), figure(c, 0.0, 1.5, who(YOU, expr="happy", look=(0.5 * math.sin(t * 1.2), -0.3)))), (1.0, 1.08, 0, 0, -40, -40))
    add("so who cares", B(Z.lobby_room), lambda c, t: (Z.chandelier(c, t), figure(c, 0.0, 3.0, who(YOU, pose="shrug", expr="happy"))), (1.1, 1.0, 0, 0, 0, 0))
    add("this bed costs", B(Z.suite), lambda c, t: Z.you_in_bed(c, t, bounce=max(0.0, math.sin(min(1, t / 0.8) * math.pi)) * 0.4), (1.5, 1.75, 0, 0, 75, 75), lab=("$12,000 A NIGHT", True))
    # ---- day 2
    add("you wake up and", B(Z.suite, morning=True), lambda c, t: Z.you_in_bed(c, t, eyes_open=t > 1.0), (1.9, 1.7, 0, 0, 40, 40), lab=("DAY 2", False))
    add("then it all hits", B(Z.suite, morning=True), lambda c, t: figure(c, 0.0, 1.6, who(YOU, expr="worried", look=(0, 0.5))), (1.0, 1.08, 0, 0, -40, -40))
    add("so you go to the supermarket", B(ep1.supermarket), lambda c, t: figure(c, 1.0, 6.0 - 0.8 * t, who(YOU, pose="walk", expr="calm")), (1.1, 1.2, 70, 70, 40, 40))
    add("nobody to pay", B(Z.checkout_lane), lambda c, t: (figure(c, 0.3, 5.3, who(YOU, expr="calm", look=(0.3, 0.4))), Z.belt(c, t)), (1.15, 1.3, 170, 170, 120, 120))
    add("so you just take", B(ep1.supermarket), lambda c, t: figure(c, 1.0, 3.8, who(YOU, pose="shrug", expr="happy", look=(0.3 * math.sin(t * 2), 0))), (1.3, 1.4, 70, 70, 60, 60))
    add("ice cream for breakfast", B(ep1.supermarket), lambda c, t: figure(c, 0.0, 2.6, who(YOU, expr="happy", pose="point", prop=Z.tub, look=(0.4, 0.3))), (1.1, 1.25, 0, 40, 0, 20), lab=("7:02 AM", False))
    add("who's gonna stop you", B(ep1.supermarket), lambda c, t: figure(c, 0.0, 1.6, who(YOU, expr="happy", pose="point", prop=Z.tub, look=(-0.3, 0))), (1.0, 1.08, 0, 0, -40, -40))
    add("but that night", C, lambda c, t: window_night(c, 0), (1.0, 1.06, 0, 0, 0, 0))
    add("every light in the", C, window_night, (1.06, 1.12, 0, 0, 0, 0))
    return sh
SHOTS = []
for s in SH():
    try: s["t"] = 0.0 if not SHOTS else at(s["p"], s["n"])
    except KeyError: print("MISSING", s["p"]); continue
    SHOTS.append(s)
SHOTS.sort(key=lambda s: s["t"])
END = WORDS[-1][2] + 2.4
V.SHOTS[:] = SHOTS; V.END = END; V._B.clear()   # drive vanished.py's renderer with these shots
_frame = V.frame
def frame(T):
    im = _frame(min(T, END - 0.01))
    if T > WORDS[-1][2] + 0.6:   # black + PART 2 card
        u = min(1, (T - WORDS[-1][2] - 0.6) / 0.4); im = Image.blend(im, Image.new("RGB", im.size), u)
        if u > 0.6:
            d = ImageDraw.Draw(im); d.text((540, 900), "PART 2", font=FONTB(150), fill=(255, 226, 70), anchor="mm"); d.text((540, 1060), "follow so you don't miss it", font=FONTB(54), fill=(255, 255, 255), anchor="mm")
    return im
if __name__ == "__main__":
    OW, OH, FPS = V.OW, V.OH, V.FPS
    if sys.argv[1] == "stills":
        tiles = []
        for i, s in enumerate(SHOTS):
            nxt = SHOTS[i + 1]["t"] if i + 1 < len(SHOTS) else END
            for f in (0.25, 0.85):
                T = s["t"] + (nxt - s["t"]) * f; im = frame(T).resize((180, 320)); ImageDraw.Draw(im).text((3, 3), f"{T:.1f} {s['p'][:14]}", fill=(255, 0, 0)); tiles.append(im)
        cols = 12; rows = (len(tiles) + cols - 1) // cols; out = Image.new("RGB", (180 * cols, 320 * rows))
        for k, tl in enumerate(tiles): out.paste(tl, (180 * (k % cols), 320 * (k // cols)))
        out.save("/home/claude/lp1_sheet.png"); print(len(SHOTS), "shots", round(END, 1))
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for fr in range(int(round(a * FPS)), int(round(min(b, END) * FPS))): pr.stdin.write(frame(fr / FPS).tobytes())
        pr.stdin.close(); pr.wait(); print("ok", out)
