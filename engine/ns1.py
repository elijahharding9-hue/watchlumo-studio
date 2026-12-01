"""What happens if you don't sleep for 11 days (Randy Gardner). Hoodie 'you', calm story, one-word captions, clean style."""
import sys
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
vgrad = I.vgrad; blink = M.blink
OUT = "/home/claude/v3/ns1"; JOB = "/home/claude/ns"
WD = json.load(open(f"{JOB}/words.json"))
def w(i): return WD[i][1]
END = 58.2
SEPIA = grade_lut((40, 26, 14), (255, 236, 200), 1.08)
def lbl(o, T, items, size=74, y=230):
    cur = None
    for t0, tx, rd in items:
        if T >= t0 - 0.1: cur = (t0, tx, rd)
    if cur: kinetic(o, cur[1], T - (cur[0] - 0.1), y, size if len(cur[1]) < 20 else int(size * 0.8), red=(cur[2],))
def caption(o, T):
    cur = None
    for i, (wd, a, b) in enumerate(WD):
        if a - 0.04 <= T: cur = i
    if cur is None: return
    wd, a, b = WD[cur]
    if T > b + 0.45: return
    txt = wd.strip('".,?!').replace("...", ""); k = min(1.0, back((T - a + 0.04) / 0.16, 1.6)); f = F(int(86 * max(0.7, k)), True); d = ImageDraw.Draw(o)
    d.text((544, 1646), txt, font=f, fill=(0, 0, 0, 160), anchor="mm"); d.text((540, 1640), txt, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=7, stroke_fill=(12, 12, 24))
def fin(o, T, lut=None): caption(o, T); return finish(o, T, lut=lut or LUT_DAY, bloom=0.3, vig=0.85)
def you(x, fy, s, **kw):
    r = Rig(x=x, fy=fy, s=s, face=1, look=(1, 0), mouth="flat"); r.__dict__.update(kw); return r
def tired_eyes(c, r, k=1.0):   # dark bags under the eyes
    hx, hy = r.P(r.tilt * 10, 640); s = r.s; f = r.face
    for dx in (-19, 19): c.arc([hx + f * 20 * s + dx * s - 16 * s, hy + 4 * s, hx + f * 20 * s + dx * s + 16 * s, hy + 26 * s], 20, 160, (110, 60, 120, int(220 * k)), 5 * s)
def room(T, night=1.0):
    im = vgrad(mix((235, 225, 205), (30, 34, 60), night), mix((215, 200, 180), (20, 22, 40), night)); c = Cv()
    c.rect(0, 1500, W, H, mix((150, 110, 80), (50, 40, 50), night))
    c.rect(640, 420, 960, 820, (40, 50, 80), 10); c.rect(660, 440, 940, 800, mix((150, 200, 240), (20, 30, 70), night)); c.circ(860, 520, 40, (230, 235, 250)) if night > 0.5 else None
    c.rect(80, 1150, 520, 1500, (120, 80, 55), 10); c.rect(60, 1120, 540, 1170, (140, 95, 65), 8)   # desk
    im.alpha_composite(c.out()); glow(im, 300, 1100, 260, (255, 210, 140), int(120 * night)); return im
def clock(c, x, y, txt, s=1.0, col=(255, 70, 70)):
    c.rect(x - 220 * s, y - 90 * s, x + 220 * s, y + 90 * s, (20, 20, 26), 22 * s); c.text(x, y, txt, int(110 * s), col, heavy=True)
# ---------------- hook
LOOPL = 0
def s_hook(t, d, T):   # wide-eyed, eye bags, a clock racing through the days
    im = room(T, 1.0); c = Cv(); r = Rig(x=540, fy=1200 + 640 * 3.3, s=3.3, face=1, look=(0, 0), mouth="flat", brow=0.8); r.handR = (40, 236); r.handL = (-40, 236); r.blink = 0; r.draw(c); tired_eyes(c, r)
    day = min(11, 1 + int(t / d * 11)); clock(c, 540, 560, f"DAY {day}", 1.0)
    im.alpha_composite(c.out()); o = cam(im, t, d, "push", (540, 1000), 0.6)
    lbl(o, T, [(-0.6, "11 DAYS NO SLEEP?", "11")], 84)
    return fin(o, T, LUT_NIGHT)
def s_night1(t, d, T):   # night one: a normal all-nighter, a bit proud
    im = room(T, 1.0); c = Cv(); r = you(320, 1500, 1.1, look=(0.5, 0.3), mouth="grin", handR=(140, 90), handshapeR="grip", handL=(-40, 200)); r.sit = True; r.footR = (120, 0); r.footL = (100, 0); r.blink = blink(T); r.draw(c)
    hx, hy = r.hand_pos; c.rect(hx - 20, hy - 60, hx + 40, hy + 30, (20, 20, 26), 8); c.rect(hx - 14, hy - 54, hx + 34, hy + 24, (200, 220, 255), 6)
    clock(c, 740, 1000, "3:00 AM", 0.55); im.alpha_composite(c.out()); glow(im, hx + 10, hy - 20, 220, (200, 220, 255), 110)
    o = cam(im, t, d, "pan_r", (540, 1150)); lbl(o, T, [(w(12), "NIGHT ONE", "ONE"), (w(25), "PROUD OF YOURSELF", "PROUD")], 78)
    return fin(o, T, LUT_NIGHT)
def s_slow(t, d, T):     # reactions as slow as someone who's been drinking: you miss a falling cup
    im = room(T, 0.2); c = Cv(); k = clamp((T - w(36)) / 1.8)
    r = you(420, 1720, 1.3, look=(0.6, 0.7), mouth="open" if k > 0.7 else "flat", brow=0.5, handR=(lerp(40, 170, clamp((k - 0.5) * 2)), lerp(220, 120, clamp((k - 0.5) * 2))), handshapeR="open"); r.blink = 0; r.draw(c); tired_eyes(c, r, 0.5)
    cy_ = lerp(1000, 1660, k * k); c.rect(700, cy_ - 60, 790, cy_ + 60, (240, 240, 245), 14); c.rect(710, cy_ - 50, 780, cy_ - 10, (120, 180, 230), 8)
    if k >= 1: splash(c, 745, 1680, clamp((T - w(36) - 1.8) / 0.6), (150, 200, 240), 12, 0.8)
    im.alpha_composite(c.out()); o = cam(im, t, d, "push", (560, 1250), 0.7)
    lbl(o, T, [(w(30), "YOUR BRAIN'S STRUGGLING", "BRAIN'S"), (w(39), "REACTIONS LIKE A DRUNK", "DRUNK")], 70)
    return fin(o, T)
def s_blink(t, d, T):    # day two: microsleeps. You blink... and seconds are gone
    im = room(T, 0.3); im = im.filter(ImageFilter.GaussianBlur(4)); c = Cv()
    closing = w(65) - 0.05 < T < w(69)
    r = Rig(x=540, fy=1250 + 640 * 3.3, s=3.3, face=1, look=(0, 0), mouth="flat", brow=0.4); r.handR = (40, 236); r.handL = (-40, 236); r.blink = 1.0 if closing else 0; r.draw(c); tired_eyes(c, r)
    sec = 14 + (3 if T > w(69) else 0); clock(c, 540, 640, f"3:12:{sec:02d}", 0.9, (255, 255, 255))
    im.alpha_composite(c.out()); o = cam(im, t, d, "pull", (540, 1100))
    if closing: o = Image.blend(o.convert("RGB"), Image.new("RGB", (W, H)), 0.75).convert("RGBA")
    lbl(o, T, [(w(52), "DAY TWO", "TWO"), (w(73), "MICROSLEEPS", "MICROSLEEPS")], 82, y=230 if not closing else 230)
    return fin(o, T)
def kitchen(T):
    im = vgrad((240, 236, 225), (215, 208, 195)); c = Cv(); c.rect(0, 1500, W, H, (180, 170, 160))
    c.rect(560, 700, 1080, 1500, (230, 230, 232), 10); c.rect(560, 1080, 1080, 1100, (180, 180, 185)); c.rect(1000, 820, 1020, 1000, (150, 150, 155), 6)   # fridge/counter
    c.rect(-20, 520, 300, 1500, (120, 90, 70), 6); c.rect(10, 550, 270, 1500, (60, 45, 40))   # doorway
    im.alpha_composite(c.out()); return im
def s_room(t, d, T):     # day four: you walk into a room and forget why
    im = kitchen(T); c = Cv(); k = ease(clamp(t / 1.2))
    r = you(lerp(150, 470, k), 1760, 1.3, look=(0.2, -0.4) if k >= 1 else (1, 0), mouth="flat", brow=0.7, handR=(60, 200), handL=(-30, -60) if k >= 1 else (-40, 220), handshapeL="open")
    if k < 1: walk_pose(r, T * 6)
    r.blink = blink(T); r.draw(c); tired_eyes(c, r, 0.7)
    if k >= 1:
        for i in range(3):
            q = back(clamp((T - SH_T0['s_room'] - 1.2 - i * 0.25) / 0.3), 1.5); c.text(330 + i * 160, 860 - i * 60, "?", int(120 * q) + 1, (60, 60, 80), heavy=True)
    im.alpha_composite(c.out()); o = cam(im, t, d, "pan_r", (540, 1250))
    lbl(o, T, [(w(83), "DAY FOUR", "FOUR"), (w(91), "WHY DID I COME IN HERE?", "WHY")], 70)
    return fin(o, T)
def s_sentence(t, d, T): # you start a sentence and lose the end of it
    im = kitchen(T); im = im.filter(ImageFilter.GaussianBlur(5)); c = Cv()
    r = Rig(x=470, fy=1300 + 640 * 3.0, s=3.0, face=1, look=(0.4, -0.3), mouth="open", brow=0.6); r.handR = (40, 236); r.handL = (-40, 236); r.blink = blink(T); r.draw(c); tired_eyes(c, r)
    im.alpha_composite(c.out()); d_ = ImageDraw.Draw(im)
    txt = "So I was gonna say..."; n = int(clamp((T - w(99)) / 1.2) * len(txt)); d_.rounded_rectangle([140, 340, 940, 520], radius=60, fill=(255, 255, 255)); d_.polygon([(560, 515), (640, 515), (590, 600)], fill=(255, 255, 255))
    d_.text((540, 430), txt[:n], font=F(58, True), fill=(30, 30, 40), anchor="mm")
    o = cam(im, t, d, "push", (520, 1000), 0.5); return fin(o, T)
def street(T, morph=0.0):
    im = vgrad((24, 30, 60), (50, 50, 80)); c = Cv(); c.rect(0, 1400, W, H, (60, 60, 70))
    for x in (0, 760): c.rect(x, 600, x + 320, 1400, (40, 42, 60), 8)
    x, y = 540, 1400; c.rect(x - 12, y - 620, x + 12, y, (150, 150, 160))
    if morph < 1: c.rect(x - 120, y - 760, x + 120, y - 580, (60, 160, 80, int(255 * (1 - morph))), 14)
    if morph > 0:   # the sign becomes a dark figure
        a = int(255 * morph); c.circ(x, y - 700, 80, (12, 12, 20, a)); c.rect(x - 90, y - 620, x + 90, y - 250, (12, 12, 20, a), 40)
        for dx in (-26, 26): c.ell(x + dx - 12, y - 720, x + dx + 12, y - 690, (240, 240, 255, a))
    im.alpha_composite(c.out()); glow(im, 220, 700, 260, (255, 210, 140), 90); return im
def s_sign(t, d, T):     # then things get weird: a street sign looks like a person
    m = clamp((T - w(123)) / 0.8) * (1 - clamp((T - w(127) - 0.6) / 0.4)); im = street(T, m); c = Cv()
    r = you(180, 1760, 1.0, look=(1, -0.4), mouth="open" if m > 0.5 else "flat", brow=0.8, handR=(40, 200)); r.draw(c); tired_eyes(c, r)
    im.alpha_composite(c.out()); o = cam(im, t, d, "push", (540, 900), 0.7)
    lbl(o, T, [(w(109), "THEN THINGS GET WEIRD", "WEIRD")], 74)
    return fin(o, T, LUT_NIGHT)
def s_maths(t, d, T):    # day eleven: counting down from 100 in sevens... stuck at 65
    im = vgrad((235, 240, 245), (210, 218, 228)); c = Cv(); c.rect(120, 520, 960, 1380, (250, 252, 255), 20); c.rect(120, 520, 960, 540, (180, 190, 200))
    nums = ["100", "93", "86", "79", "72", "65"]; n = min(len(nums), 1 + int(clamp((T - w(140)) / 2.4) * 6))
    for i in range(n): c.text(300 + (i % 3) * 240, 760 + (i // 3) * 260, nums[i], 110, (40, 60, 120), heavy=True)
    if T > w(146): q = back(clamp((T - w(146)) / 0.3), 1.6); c.text(780, 1020, "?", int(160 * q) + 1, (230, 60, 60), heavy=True)
    r = you(820, 1800, 0.8, look=(-1, -0.6), mouth="frown", brow=0.8, handR=(40, 200), handL=(-30, -60), handshapeL="open"); r.face = -1; r.draw(c); tired_eyes(c, r)
    im.alpha_composite(c.out()); o = cam(im, t, d, "push", (540, 1000), 0.5)
    lbl(o, T, [(w(128), "DAY ELEVEN", "ELEVEN"), (w(135), "100 MINUS 7, MINUS 7...", "MINUS")], 70)
    return fin(o, T)
def s_randy(t, d, T):    # this really happened: Randy Gardner, 1964, 264 hours awake
    im = vgrad((230, 215, 185), (200, 180, 145)); c = Cv(); c.rect(110, 380, 970, 1500, (245, 235, 210), 10)
    c.text(540, 470, "THE DAILY NEWS  ·  1964", 40, (90, 70, 50), heavy=True); c.line([(150, 520), (930, 520)], (90, 70, 50), 6)
    c.text(540, 620, "TEEN STAYS AWAKE", 78, (30, 25, 20), heavy=True); c.text(540, 720, "FOR 11 DAYS", 78, (30, 25, 20), heavy=True)
    c.rect(170, 800, 520, 1300, (200, 190, 170), 6); r = you(345, 1290, 0.62, look=(0.3, 0), mouth="smile", handR=(60, 200)); r.draw(c)
    for i in range(8): c.rect(580, 830 + i * 55, 910, 850 + i * 55, (170, 160, 140), 6)
    im.alpha_composite(c.out()); d_ = ImageDraw.Draw(im); hrs = int(clamp((T - w(165)) / 1.4) * 264)
    if T > w(165): d_.rounded_rectangle([290, 1370, 790, 1470], radius=40, fill=(232, 68, 58)); d_.text((540, 1420), f"{hrs} HOURS", font=F(66, True), fill=(255, 255, 255), anchor="mm")
    o = cam(im, t, d, "pull", (540, 1000)); lbl(o, T, [(w(158), "RANDY GARDNER, 17", "RANDY")], 74)
    return fin(o, T, SEPIA)
def s_slept(t, d, T):    # he slept fourteen hours and woke up fine
    im = room(T, lerp(1.0, 0.0, clamp(t / d))); c = Cv(); c.rect(200, 1250, 1000, 1500, (70, 90, 150), 30); c.rect(200, 1180, 380, 1300, (230, 230, 240), 30)
    c.circ(300, 1180, 70, INK); c.rect(330, 1240, 1000, 1330, (90, 110, 170), 30)
    for i in range(3): q = (T * 0.6 + i / 3) % 1; c.text(380 + q * 220, 1080 - q * 280, "Z", int(50 + 40 * q), (255, 255, 255, int(255 * (1 - q))), heavy=True)
    clock(c, 800, 700, f"{int(clamp(t / d) * 14)}h", 0.7, (255, 255, 255)); im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (540, 1150), 0.6); lbl(o, T, [(w(177), "SLEPT 14 HOURS", "14"), (w(182), "WOKE UP FINE", "FINE")], 78)
    return fin(o, T)
def s_twist(t, d, T):    # but decades later, he could barely sleep at all
    im = room(T, 1.0); c = Cv(); c.rect(200, 1250, 1000, 1500, (50, 60, 100), 30); c.rect(200, 1180, 380, 1300, (190, 190, 210), 30)
    c.circ(300, 1180, 70, INK); c.ell(255, 1105, 345, 1150, (200, 200, 205))   # grey hair
    for dx in (-22, 22): c.ell(300 + dx - 12, 1160, 300 + dx + 12, 1196, (240, 240, 255)); c.circ(300 + dx, 1182, 6, INK)
    c.rect(330, 1240, 1000, 1330, (70, 80, 130), 30); clock(c, 800, 700, "3:47 AM", 0.6)
    im.alpha_composite(c.out()); o = cam(im, t, d, "push", (300, 1180), 0.9)
    lbl(o, T, [(w(186), "DECADES LATER...", "DECADES"), (w(192), "HE COULD BARELY SLEEP", "BARELY")], 74)
    return fin(o, T, LUT_NIGHT)
SH = [(0, s_hook), (w(12) - .1, s_night1), (w(30) - .1, s_slow), (w(52) - .1, s_blink), (w(83) - .1, s_room), (w(99) - .1, s_sentence), (w(109) - .1, s_sign),
      (w(128) - .1, s_maths), (w(150) - .1, s_randy), (w(172) - .1, s_slept), (w(185) - .1, s_twist)]
SH_T0 = {fn.__name__: a for a, fn in SH}
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "sheet":
        ts = []
        for i, (a, fn) in enumerate(SH):
            b = SH[i + 1][0] if i + 1 < len(SH) else END; ts += [a + 0.5, (a + b) / 2, b - 0.15]
        cols = 9; rows = math.ceil(len(ts) / cols); tw, th = 180, 320
        sheet = Image.new("RGB", (cols * tw, rows * th), (255, 255, 255))
        for j, T in enumerate(ts): sheet.paste(frame(T).resize((tw, th)), ((j % cols) * tw, (j // cols) * th))
        sheet.save(f"{JOB}/review.png"); sys.exit()
    if mode != "mix": render_parts(OUT, frame, END, mode); sys.exit()
    n = nparts(END)
    with open(f"{OUT}/concat.txt", "w") as fh:
        for i in range(n): fh.write(f"file 'part{i}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-c", "copy", "video_only.mp4"], check=True, cwd=OUT)
    sys.path.insert(0, "/home/claude/pigeon"); from sfx import whoosh, pop, ding, place, write, SR
    fx = np.zeros(int((END + 1) * SR))
    for a, fn in SH[1:]: place(fx, a - 0.16, whoosh(), 0.2)
    for i in [12, 25, 39, 52, 73, 83, 91, 109, 128, 135, 158, 177, 182, 186, 192]: place(fx, w(i), pop(), 0.18)
    for i in [146, 165]: place(fx, w(i), ding(1320, 1.0, 0.45), 0.4)
    for i in [51, 127]: place(fx, w(i), thud(), 0.5)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{JOB}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done")
