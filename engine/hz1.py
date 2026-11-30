"""HORROR test #1: the smart speaker says goodnight to two people (loop). Dark flat 2D, slow camera, no flashy effects.
Usage: python3 hz1.py still T.. | sheet | partN | mix"""
from eng import *
from shots import *
from shots import _hand
import meteor3 as M
from touch3 import thud
import iron3 as I
import eng as _E
_ik0 = _E.ik
def _ik_down(sx, sy, tx, ty, l1, l2, bend=1):
    a = _ik0(sx, sy, tx, ty, l1, l2, 1); b = _ik0(sx, sy, tx, ty, l1, l2, -1)
    return a if a[0][1] >= b[0][1] else b
_E.ik = _ik_down
OUT = "/home/claude/v3/hz1"; JOB = "/home/claude/hz1"
WD = json.load(open(f"{JOB}/words.json"))
def w(i): return WD[i][1]
END = 48.30
blink = M.blink; vgrad = I.vgrad
DARK = grade_lut((4, 6, 14), (210, 225, 255), 1.1)
BLUE = (70, 160, 255); TEE = ((74, 78, 94), (56, 60, 74)); BED = (40, 48, 78); SHEET = (64, 74, 110)
def lbl(o, T, items, size=76, y=230):
    cur = None
    for t0, tx, rd in items:
        if T >= t0 - 0.1: cur = (t0, tx, rd)
    if cur: kinetic(o, cur[1], T - (cur[0] - 0.1), y, size if len(cur[1]) < 20 else int(size * 0.8), red=tuple(cur[2]) if isinstance(cur[2], (list, tuple)) else (cur[2],), box=False, col=(235, 238, 248))
def fin(o, T): return finish(o, T, lut=DARK, bloom=0.45, vig=1.25)
def dust(c, T, n=26, seed=4):
    rr = np.random.default_rng(seed)
    for i in range(n):
        x = (rr.uniform(0, W) + T * rr.uniform(4, 14)) % W; y = (rr.uniform(0, H) - T * rr.uniform(6, 18)) % H
        c.circ(x, y, rr.uniform(2, 5), (180, 200, 255, int(rr.uniform(30, 90))))

# ---------------- sets ----------------
def speaker(c, x, y, s=1.0, on=0.0):
    c.rect(x - 90 * s, y - 150 * s, x + 90 * s, y + 120 * s, (30, 32, 42), 40 * s)
    for i in range(6): c.line([(x - 70 * s, y - 60 * s + i * 30 * s), (x + 70 * s, y - 60 * s + i * 30 * s)], (40, 42, 54), 6 * s)
    c.ell(x - 90 * s, y - 175 * s, x + 90 * s, y - 125 * s, (44, 46, 58))
    if on > 0: c.arc([x - 86 * s, y - 172 * s, x + 86 * s, y - 128 * s], 0, 360, BLUE + (int(255 * on),), 10 * s)
def speaker_glow(im, x, y, s, on):
    if on > 0: glow(im, x, y - 150 * s, 380 * s, BLUE, int(170 * on))
def room(T, on=0.0, door_dark=True, figure=0.0):
    im = vgrad((12, 16, 32), (22, 26, 46)); c = Cv()
    c.rect(0, 1500, W, H, (16, 18, 30))
    c.rect(620, 420, 960, 900, (30, 40, 70), 10); c.rect(640, 440, 940, 880, (60, 80, 130)); c.rect(785, 440, 795, 880, (30, 40, 70)); c.rect(640, 655, 940, 665, (30, 40, 70))   # window
    c.circ(860, 540, 40, (210, 220, 245))
    c.rect(60, 560, 400, 1500, (20, 22, 36), 6); c.rect(90, 590, 370, 1500, (4, 4, 8) if door_dark else (30, 32, 46))   # open door to the hallway
    c.circ(350, 1060, 12, (90, 96, 120))
    if figure > 0:   # someone standing in the dark hallway
        a = int(255 * figure); c.circ(230, 880, 70, (34, 36, 54, a)); c.rect(170, 950, 290, 1300, (34, 36, 54, a), 30); c.arc([160, 810, 300, 950], 200, 300, (90, 110, 160, a), 5)
        for dx in (-22, 22): c.ell(230 + dx - 12, 860, 230 + dx + 12, 892, (235, 240, 255, a))
    c.rect(420, 1180, 1100, 1460, BED, 30); c.rect(420, 1080, 520, 1460, (34, 40, 66), 20); c.rect(470, 1160, 1100, 1260, SHEET, 30)   # bed
    c.rect(880, 1260, 1060, 1500, (36, 30, 40), 10); speaker(c, 970, 1180, 0.55, on)   # nightstand + speaker
    dust(c, T); im.alpha_composite(c.out()); speaker_glow(im, 970, 1180, 0.55, on)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).polygon([(640, 440), (940, 440), (700, 1500), (200, 1500)], fill=(120, 150, 220, 26)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(20)))   # moonlight beam
    return im
def sam(x, fy, s, **kw):
    r = Rig(x=x, fy=fy, s=s, face=1, col=TEE, outfit="hoodie", look=(1, 0), mouth="flat"); r.__dict__.update(kw); return r
def bubble(o, T, t0, text, x=540, y=760, size=64):
    if T < t0: return
    k = min(1.0, back((T - t0) / 0.35, 1.3)); d = ImageDraw.Draw(o); f = F(int(size * k) + 1, True); tw = d.textlength(text, font=f)
    d.rounded_rectangle([x - tw / 2 - 40, y - 60 * k, x + tw / 2 + 40, y + 60 * k], radius=40, fill=(20, 40, 80, 230), outline=BLUE + (255,), width=5)
    d.text((x, y), text, font=f, fill=(220, 236, 255), anchor="mm")
def clock(c, x, y, txt, s=1.0):
    c.rect(x - 300 * s, y - 130 * s, x + 300 * s, y + 130 * s, (14, 14, 18), 30 * s); c.text(x, y, txt, int(170 * s), (255, 60, 60), heavy=True)
def phone_ui(c, x, y, s, T, rows, scroll=0.0, hi=-1):
    c.rect(x - 230 * s, y - 440 * s, x + 230 * s, y + 440 * s, (14, 14, 20), 50 * s); c.rect(x - 210 * s, y - 410 * s, x + 210 * s, y + 410 * s, (232, 236, 244), 30 * s)
    c.text(x, y - 350 * s, "Voice history", int(40 * s), (30, 30, 40), heavy=True)
    for i, (tm, tx) in enumerate(rows):
        yy = y - 260 * s + i * 120 * s - scroll * s
        if y - 300 * s < yy < y + 380 * s:
            c.rect(x - 190 * s, yy - 50 * s, x + 190 * s, yy + 50 * s, (255, 220, 220) if i == hi else (250, 250, 252), 18 * s)
            c.text(x - 170 * s, yy - 18 * s, tm, int(26 * s), (200, 50, 50), anchor="lm", heavy=True); c.text(x - 170 * s, yy + 18 * s, tx, int(28 * s), (30, 30, 40), anchor="lm")

# ---------------- hook / loop ----------------
LOOPL = END - (w(124) - 0.1)
def hook_scene(Tm, label_t):
    im = room(Tm, on=0.9 + 0.1 * math.sin(Tm * 3), figure=1.0); c = Cv()
    sleeper(c, Tm, 600, 1180, eyes=0.0, s=1.0)
    im.alpha_composite(c.out())
    from shots import _crop
    o = _crop(im, 1.32 + 0.06 * math.sin(math.pi * Tm / END), 470, 1040)
    kinetic(o, "I LIVE ALONE...", label_t, 230, 92, red=("ALONE...",), box=False, col=(235, 238, 248))
    return fin(o, Tm)
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - (w(124) - 0.1))

def sleeper(c, T, x=780, y=1180, eyes=0.0, s=1.0, look=(0, -1)):
    c.circ(x, y, 80 * s, INK); c.rect(x - 60 * s, y + 40 * s, x + 340 * s, y + 120 * s, SHEET, 40 * s)   # head on pillow, blanket
    c.ell(x - 130 * s, y + 20 * s, x + 60 * s, y + 100 * s, (90, 100, 140))   # pillow
    c.circ(x, y, 80 * s, INK)
    for dx in (-26, 26):
        eh = 22 * s * eyes + 2; c.ell(x + dx * s - 15 * s, y - 10 * s - eh / 2, x + dx * s + 15 * s, y - 10 * s + eh / 2, (235, 240, 255))
        if eyes > 0.5: c.circ(x + dx * s + look[0] * 5 * s, y - 10 * s + look[1] * 4 * s, 7 * s, INK)
# ---------------- shots ----------------
def s_two(t, d, T):   # the speaker says goodnight... twice
    im = vgrad((8, 10, 22), (16, 20, 38)); on = 1.0; c = Cv(); c.rect(0, 1450, W, H, (36, 30, 40)); speaker(c, 540, 1250, 2.2, on); dust(c, T); im.alpha_composite(c.out()); speaker_glow(im, 540, 1250, 2.2, on)
    o = cam(im, t, d, "pull", (540, 1000))
    bubble(o, T, w(10) - 0.1, "Goodnight.", 540, 560); bubble(o, T, w(12), "Goodnight.", 540, 740)
    lbl(o, T, [(w(10), "GOODNIGHT TO TWO PEOPLE", "TWO")], 72)
    return fin(o, T)
def s_weeks(t, d, T):   # three weeks ago: calendar
    im = vgrad((10, 12, 24), (18, 22, 40)); c = Cv(); c.rect(240, 520, 840, 1400, (210, 214, 224), 20); c.rect(240, 520, 840, 660, (150, 40, 40), 20)
    for i in range(35):
        x = 290 + (i % 7) * 75; y = 720 + (i // 7) * 120; c.rect(x, y, x + 60, y + 90, (236, 238, 244), 8)
        if i < int(clamp(t / d) * 21) + 1: c.line([(x + 8, y + 10), (x + 52, y + 80)], (190, 40, 40), 7); c.line([(x + 52, y + 10), (x + 8, y + 80)], (190, 40, 40), 7)
    dust(c, T); im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_up", (540, 960)); lbl(o, T, [(w(16), "THREE WEEKS AGO", "THREE")], 80)
    return fin(o, T)
def s_clock(t, d, T):   # 3:12 AM
    im = vgrad((6, 6, 12), (12, 12, 22)); c = Cv(); clock(c, 540, 960, "3:12", 1.3); c.text(540, 1180, "AM", 60, (200, 50, 50), heavy=True); im.alpha_composite(c.out()); glow(im, 540, 960, 500, (255, 40, 40), 60)
    o = cam(im, t, d, "push", (540, 960)); return fin(o, T)
def s_wake(t, d, T):   # close-up: you wake up, blue light on your face
    im = vgrad((8, 10, 22), (14, 18, 34)); c = Cv(); k = clamp((T - w(26)) / 0.6)
    sleeper(c, T, 520, 1100, eyes=k, s=4.0, look=(1, -0.2)); im.alpha_composite(c.out()); glow(im, 1100, 1000, 700, BLUE, 120)
    o = cam(im, t, d, "push", (560, 1060), 0.6); lbl(o, T, [(w(24), "THE BLUE LIGHT", "BLUE")], 78)
    return fin(o, T)
def s_gn1(t, d, T):   # "Goodnight, Sam." That's me.
    im = room(T, on=1.0); c = Cv(); sleeper(c, T, 600, 1180, eyes=1.0, s=1.0, look=(1, -0.3)); im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (800, 1150), 0.9); bubble(o, T, w(29) - 0.1, "Goodnight, Sam.", 760, 900, 60)
    lbl(o, T, [(w(31), "THAT'S ME", "ME")], 80)
    return fin(o, T)
def s_gn2(t, d, T):   # "Goodnight." to nobody: the empty doorway
    im = room(T, on=1.0); c = Cv(); sleeper(c, T, 600, 1180, eyes=1.0, s=1.0, look=(-1, -0.5)); im.alpha_composite(c.out())
    o = cam(im, t, d, "pan_l", (400, 1050)); bubble(o, T, w(34) - 0.1, "Goodnight.", 560, 820, 60)
    lbl(o, T, [(w(35), "TO NOBODY", "NOBODY")], 84)
    return fin(o, T)
ROWS = [("3:11 AM", '"Is he asleep yet?"')] * 21
def s_history(t, d, T):   # POV: you open the voice history
    im = vgrad((8, 10, 22), (14, 18, 34)); c = Cv(); c.rect(0, 1400, W, H, SHEET)
    phone_ui(c, 540, 900, 1.25, T, ROWS[:5]); pov_hands(c, T, col=TEE[0], spread=0.75, lift=-60, grip=True)
    im.alpha_composite(c.out()); glow(im, 540, 900, 600, (200, 220, 255), 70)
    o = cam(im, t, d, "push", (540, 900)); lbl(o, T, [(w(39), "VOICE HISTORY", "HISTORY")], 80)
    return fin(o, T)
def s_list(t, d, T):   # every single night, 3:11 AM
    im = vgrad((8, 10, 22), (14, 18, 34)); c = Cv(); phone_ui(c, 540, 1120, 1.5, T, ROWS, scroll=lerp(0, 1100, ease(clamp(t / d)))); im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_up", (540, 1000)); lbl(o, T, [(w(43), "EVERY NIGHT", "EVERY"), (w(47), "3:11 AM", "3:11"), (w(55), "IS HE ASLEEP YET?", "ASLEEP")], 80)
    return fin(o, T)
def wave(c, T, y=1250, played=0.0, amp=1.0):
    for i in range(40):
        x = 160 + i * 19; h = (30 + 90 * abs(math.sin(i * 1.7 + 0.3) * math.sin(i * 0.4))) * amp
        c.rect(x, y - h, x + 10, y + h, (230, 70, 70) if i / 40 < played else (90, 96, 120), 5)
def s_press(t, d, T):   # POV: you press play
    im = vgrad((8, 10, 22), (14, 18, 34)); c = Cv(); c.rect(140, 500, 940, 1500, (232, 236, 244), 40)
    c.text(540, 640, '3:11 AM', 50, (200, 50, 50), heavy=True); c.text(540, 730, '"Is he asleep yet?"', 46, (30, 30, 40))
    k = clamp((T - w(61)) / 3.0); wave(c, T, 1000, k, 0.9); c.circ(540, 1300, 80, (40, 44, 60)); c.poly([(515, 1260), (515, 1340), (580, 1300)], (240, 240, 250))
    push = clamp((T - w(60)) / 0.3); _hand(c, 600 + 60 * (1 - push), 1420 + 80 * (1 - push), -math.pi * 0.6, 1.4, 1)
    c.rect(560 + 60 * (1 - push), 1520 + 80 * (1 - push), 900, H + 50, TEE[0], 60)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (540, 1100), 0.7); lbl(o, T, [(w(60), "I PRESS PLAY", "PLAY")], 80)
    return fin(o, T)
def s_myvoice(t, d, T):   # close-up: it's MY voice
    im = vgrad((8, 10, 22), (14, 18, 34)); c = Cv()
    r = Rig(x=540, fy=1250 + 640 * 4.2, s=4.2, face=1, col=TEE, look=(0, 0.4), mouth="open", mouth_k=0.8, brow=1.0); r.handR = (40, 236); r.handL = (-40, 236); r.blink = 0; r.draw(c)
    im.alpha_composite(c.out()); glow(im, 540, 1800, 700, (200, 220, 255), 90)
    o = cam(im, t, d, "push", (540, 1150), 0.6); lbl(o, T, [(w(66), "IT'S MY VOICE", "MY"), (w(69), "WHISPERING", "WHISPERING")], 82)
    return fin(o, T)
def s_awake(t, d, T):   # last night at 3:11 I was wide awake, scrolling
    im = room(T, on=0.0); c = Cv()
    r = sam(640, 1400, 0.75, look=(0.6, 0.6), mouth="flat", handR=(130, 110), handL=(90, 120), handshapeR="grip"); r.sit = True; r.footR = (230, 290); r.footL = (210, 290); r.blink = blink(T); r.draw(c); c.rect(r.x + 10, r.fy - 300 * r.s - 50, 1100, r.fy - 300 * r.s + 60, SHEET, 30)
    hx, hy = r.hand_pos; c.rect(hx - 20, hy - 60, hx + 40, hy + 30, (20, 20, 26), 8); c.rect(hx - 14, hy - 54, hx + 34, hy + 24, (200, 220, 255), 6)
    c.rect(560, 1240, 1100, 1300, SHEET, 20)
    im.alpha_composite(c.out()); glow(im, hx + 10, hy - 20, 260, (200, 220, 255), 120)
    o = cam(im, t, d, "pan_r", (700, 1100))
    dd = ImageDraw.Draw(o); dd.rounded_rectangle([140, 1560, 480, 1700], radius=24, fill=(14, 14, 18)); dd.text((310, 1630), "3:11", font=F(96, True), fill=(255, 60, 60), anchor="mm")
    lbl(o, T, [(w(71), "LAST NIGHT", "LAST"), (w(78), "WIDE AWAKE", "AWAKE")], 80)
    return fin(o, T)
def s_lock(t, d, T):   # the door was locked
    im = vgrad((14, 16, 30), (22, 24, 40)); c = Cv(); c.rect(240, 300, 840, 1900, (44, 40, 52), 10); c.rect(270, 330, 810, 1900, (56, 50, 64), 6)
    c.circ(720, 1100, 54, (150, 140, 110)); k = ease(clamp((T - w(86)) / 0.4)); a = math.pi / 2 * k
    c.line([(720 - math.cos(a) * 50, 1100 - math.sin(a) * 50), (720 + math.cos(a) * 50, 1100 + math.sin(a) * 50)], (90, 84, 60), 18)
    c.rect(680, 940, 760, 1000, (150, 140, 110), 10); dust(c, T); im.alpha_composite(c.out())
    o = cam(im, t, d, "tilt_down", (640, 1100)); lbl(o, T, [(w(86), "DOOR LOCKED", "LOCKED")], 84)
    return fin(o, T)
def s_wait(t, d, T):   # tonight I don't sleep: sitting up, watching the speaker
    if T < w(93) - 0.1:
        im = room(T, on=0.0); c = Cv(); r = sam(640, 1400, 0.8, look=(1, 0), mouth="flat", brow=0.6, handR=(70, 160), handL=(50, 170)); r.sit = True; r.footR = (230, 290); r.footL = (210, 290); r.blink = 0; r.draw(c); c.rect(r.x + 10, r.fy - 300 * r.s - 50, 1100, r.fy - 300 * r.s + 60, SHEET, 30)
        c.rect(560, 1240, 1100, 1300, SHEET, 20); im.alpha_composite(c.out())
        o = cam(im, t, d, "pull", (760, 1100))
    else:   # over your shoulder at the speaker
        im = vgrad((8, 10, 22), (14, 18, 34)); c = Cv(); c.rect(0, 1400, W, H, (36, 30, 40)); speaker(c, 640, 1250, 1.6, 0.0)
        c.circ(150, 1500, 330, INK); c.rect(-200, 1700, 500, H + 100, TEE[1], 160)   # the back of your head and shoulder
        dust(c, T); im.alpha_composite(c.out()); o = cam(im, t - (w(93) - 0.1 - SH_T0['s_wait']), max(0.5, d - (w(93) - 0.1 - SH_T0['s_wait'])), "push", (600, 1200), 0.6)
    lbl(o, T, [(w(89), "TONIGHT, I DON'T SLEEP", "DON'T"), (w(99), "I WATCH THE SPEAKER", "WATCH")], 74)
    return fin(o, T)
def s_count(t, d, T):   # 3:11... 3:12
    im = vgrad((6, 6, 12), (12, 12, 22)); c = Cv(); clock(c, 540, 960, "3:12" if T > w(104) - 0.05 else "3:11", 1.3); im.alpha_composite(c.out()); glow(im, 540, 960, 500, (255, 40, 40), 60)
    o = cam(im, t, d, "pull", (540, 960)); return fin(o, T)
def s_on(t, d, T):   # the blue light comes on. "Goodnight, Sam."
    on = clamp((T - w(107)) / 0.6); im = vgrad((8, 10, 22), (14, 18, 34)); c = Cv(); c.rect(0, 1450, W, H, (36, 30, 40)); speaker(c, 540, 1250, 2.2, on); dust(c, T); im.alpha_composite(c.out()); speaker_glow(im, 540, 1250, 2.2, on)
    o = cam(im, t, d, "push", (540, 1100), 0.7); bubble(o, T, w(111) - 0.1, "Goodnight, Sam.", 540, 600, 60)
    return fin(o, T)
def s_hall(t, d, T):   # POV from your bed: the dark hallway... and your own voice answers
    im = vgrad((8, 10, 22), (14, 18, 34)); c = Cv()
    c.rect(220, 300, 860, 1700, (20, 22, 36), 8); c.rect(260, 340, 820, 1700, (2, 2, 6))   # doorway into the hallway
    fig = clamp((T - w(118)) / 1.6)
    if fig > 0:
        a = int(200 * fig); c.circ(540, 900, 110, (14, 14, 24, a)); c.rect(440, 1010, 640, 1700, (14, 14, 24, a), 50)
        for dx in (-34, 34): c.ell(540 + dx - 18, 870, 540 + dx + 18, 920, (235, 240, 255, int(255 * fig)))
    c.rect(-50, 1650, W + 50, H + 50, SHEET, 120); c.ell(160, 1600, 480, 1800, (74, 84, 120)); c.ell(600, 1610, 920, 1810, (74, 84, 120))   # your knees under the blanket
    dust(c, T); im.alpha_composite(c.out()); glow(im, 1080, 1500, 500, BLUE, 90)
    o = cam(im, t, d, "push", (540, 1000), 1.0)
    if T > w(123) - 0.1: bubble(o, T, w(123) - 0.1, "goodnight.", 540, 560, 56)
    lbl(o, T, [(w(116), "THE DARK HALLWAY", "DARK"), (w(119), "MY OWN VOICE", "OWN")], 80)
    return fin(o, T)

SH = [(0, s_hook), (w(6) - .1, s_two), (w(14) - .1, s_weeks), (w(19) - .1, s_clock), (w(22) - .1, s_wake), (w(29) - .1, s_gn1), (w(33) - .1, s_gn2),
      (w(37) - .1, s_history), (w(43) - .1, s_list), (w(59) - .1, s_press), (w(66) - .1, s_myvoice), (w(70) - .1, s_awake), (w(84) - .1, s_lock),
      (w(88) - .1, s_wait), (w(102) - .1, s_count), (w(106) - .1, s_on), (w(113) - .1, s_hall), (w(124) - .1, s_loop)]
SH_T0 = {fn.__name__: a for a, fn in SH}
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/hz1_{T:05.2f}.png")
        sys.exit()
    if mode == "sheet":
        ts = []
        for i, (a, fn) in enumerate(SH):
            b = SH[i + 1][0] if i + 1 < len(SH) else END
            ts += [a + 0.45, (a + b) / 2, b - 0.12] if b - a > 2.6 else [a + 0.45, b - 0.12]
        cols = 9; rows = math.ceil(len(ts) / cols); tw, th = 210, 373
        sheet = Image.new("RGB", (cols * tw, rows * (th + 26)), (255, 255, 255)); ds = ImageDraw.Draw(sheet)
        for j, T in enumerate(ts):
            im = frame(T).resize((tw, th)); x, y = (j % cols) * tw, (j // cols) * (th + 26); sheet.paste(im, (x, y)); ds.text((x + tw / 2, y + th + 13), f"{T:.2f}s", font=F(18, True), fill=(20, 20, 30), anchor="mm")
        sheet.save(f"{JOB}/review.png"); print(len(ts), "stills"); sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.12)
    for i in [10, 12, 29, 34, 111]: place(fx, w(i) - 0.15, ding(880, 1.2, 0.5), 0.35)   # the speaker's chime
    for i in [65, 86, 104, 119]: place(fx, w(i), thud(), 0.6)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{JOB}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
