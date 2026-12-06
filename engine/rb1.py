"""Space: the cloud that tastes like raspberries (Sgr B2), Cotton Candy formula + one-word captions. Clean style."""
import sys
_argv = sys.argv; sys.argv = ['x', 'none']
import cc1 as C
sys.argv = _argv
from eng import *
from shots import *
import meteor3 as M
from touch3 import thud
import iron3 as I
vgrad = I.vgrad
OUT = "/home/claude/v3/rb1"; JOB = "/home/claude/rb"
WD = json.load(open(f"{JOB}/words.json"))
def w(i): return WD[i][1]
END = 32.2
RASP = (220, 40, 90); RASP_D = (160, 20, 60); FOG = [(255, 140, 190), (240, 110, 170), (255, 190, 215), (200, 90, 160)]
fluff = C.fluff; lumo = C.lumo; draw_lumo = C.draw_lumo; STARS = C.STARS
def lbl(o, T, items, size=76, y=230):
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
    txt = wd.strip('".,?!').replace("...", ""); k = min(1.0, back((T - a + 0.04) / 0.16, 1.6)); f = F(int(88 * max(0.7, k)), True); d = ImageDraw.Draw(o)
    d.text((544, 1566), txt, font=f, fill=(0, 0, 0, 160), anchor="mm"); d.text((540, 1560), txt, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=7, stroke_fill=(30, 8, 30))
def fin(o, T, lut=None): caption(o, T); return finish(o, T, lut=lut or LUT_NIGHT, bloom=0.4, vig=0.8)
def raspberry(c, x, y, s, rot=0.0):
    for i in range(19):
        a = i * 2.4 + rot; rr = (0.15 + 0.85 * ((i * 7) % 19) / 19) * 70 * s; px, py = x + math.cos(a) * rr * 0.9, y + math.sin(a) * rr * 1.05 + 10 * s
        c.circ(px, py, 26 * s, RASP_D); c.circ(px - 4 * s, py - 4 * s, 22 * s, RASP); c.circ(px - 8 * s, py - 9 * s, 6 * s, (255, 150, 180))
    for i in range(5): a = -math.pi / 2 + (i - 2) * 0.5; c.poly([(x, y - 80 * s), (x + math.cos(a - 0.2) * 60 * s, y - 80 * s + math.sin(a - 0.2) * 30 * s), (x + math.cos(a) * 80 * s, y - 85 * s + math.sin(a) * 40 * s)], (70, 160, 70))
def nebula(T, dark=0.0):
    im = STARS.copy(); c = Cv(); rr = np.random.default_rng(11)
    for i in range(46):
        x = rr.uniform(-100, W + 100); y = rr.uniform(300, 1700); col = FOG[i % 4]
        fluff(c, x + 20 * math.sin(T * 0.4 + i), y, rr.uniform(140, 260), mix(col, (40, 20, 50), dark) + (150,), 6, i, T)
    im.alpha_composite(c.out().filter(ImageFilter.GaussianBlur(10))); glow(im, 540, 960, 700, (255, 120, 180), 80); return im
def floaters(c, T, n=8, s=0.7):
    rr = np.random.default_rng(5)
    for i in range(n):
        x = (rr.uniform(0, W) + T * 30 * (1 if i % 2 else -1)) % (W + 200) - 100; y = rr.uniform(400, 1500) + 30 * math.sin(T + i); raspberry(c, x, y, s * rr.uniform(0.6, 1.1), T * 0.3 + i)
LOOPL = END - (w(102) - 0.1)
def hook_scene(Tm, label_t):
    im = nebula(Tm); c = Cv(); floaters(c, Tm, 9, 0.75); raspberry(c, 540, 980, 2.0, 0.2); im.alpha_composite(c.out())
    o = cam(im, Tm % 2.6, 2.6, "push", (540, 980), 0.25)
    kinetic(o, "THIS CLOUD TASTES", label_t, 230, 76, red=("TASTES",)); kinetic(o, "LIKE RASPBERRIES", label_t - 0.15, 370, 70, red=("RASPBERRIES",))
    return fin(o, Tm)
def s_hook(t, d, T): return hook_scene(T % END, T + LOOPL)
def s_loop(t, d, T): return hook_scene(T % END, T - (w(102) - 0.1))
def s_float(t, d, T):   # imagine you're there: you float into a giant pink fog
    im = nebula(T); c = Cv(); k = ease(t / d)
    r = lumo(T, lerp(260, 600, k), 1450, 1.1, look=(1, -0.2), mouth="grin", handR=(150, -60), handL=(-120, 40), handshapeR="open"); r.tilt = 0.15; r.bob = 20 * math.sin(T * 1.5); draw_lumo(c, r, (255, 170, 210))
    im.alpha_composite(c.out()); c = Cv()
    for i in range(4): fluff(c, 80 + i * 320, 1800, 200, FOG[i] + (220,), 6, 60 + i, T)
    o = cam(im, t, d, "pan_r", (540, 1150)); o.alpha_composite(c.out().filter(ImageFilter.GaussianBlur(4)))
    lbl(o, T, [(w(9), "IMAGINE YOU'RE THERE", "THERE"), (w(17), "A GIANT PINK FOG", "PINK")], 74)
    return fin(o, T)
def s_sniff(t, d, T):   # close-up: a deep breath... it smells sweet
    im = nebula(T); im = im.filter(ImageFilter.GaussianBlur(6)); c = Cv()
    r = Rig(x=540, fy=1250 + 640 * 3.3, s=3.3, face=1, col=I.SUIT, look=(0, -0.3), mouth="smile", brow=-0.4); r.handR = (40, 236); r.handL = (-40, 236); r.blink = 1.0 if T > w(22) else 0; draw_lumo(c, r, (255, 170, 210))
    for i in range(3):
        pts = [(260 + i * 140 + 30 * math.sin(y / 50 + T * 3 + i), y) for y in range(900, 420, -30)]; c.line(pts, (255, 120, 170, 200), 12)
    im.alpha_composite(c.out())
    o = cam(im, t, d, "push", (540, 1150)); lbl(o, T, [(w(22), "A DEEP BREATH...", "BREATH..."), (w(26), "IT SMELLS SWEET", "SWEET")], 76)
    return fin(o, T)
def s_rasp(t, d, T):    # just like raspberries
    im = vgrad((255, 230, 240), (250, 190, 215)); c = Cv(); raspberry(c, 540, 980, 3.2, 0.1 + t * 0.2)
    for i in range(6): a = i / 6 * 2 * math.pi + T; c.circ(540 + math.cos(a) * 420, 980 + math.sin(a) * 420, 10, (255, 255, 255))
    im.alpha_composite(c.out()); o = cam(im, t, d, "crash", (540, 980), 0.3)
    return fin(o, T, LUT_DAY)
def s_galaxy(t, d, T):  # Sagittarius B2, near the centre of our galaxy
    im = STARS.copy(); c = Cv()
    for arm in range(2):
        for i in range(160):
            q = i / 160; a = arm * math.pi + q * 4.2 + T * 0.03; rr = 60 + q * 520; c.circ(540 + math.cos(a) * rr, 1000 + math.sin(a) * rr * 0.55, 10 * (1 - q) + 3, (200, 190, 255, int(200 * (1 - q * 0.6))))
    c.circ(540, 1000, 50, (255, 240, 220)); im.alpha_composite(c.out().filter(ImageFilter.GaussianBlur(3))); glow(im, 540, 1000, 300, (255, 220, 200), 140)
    c = Cv(); px, py = 640, 960; c.circ(px, py, 30, (255, 120, 180)); ring = 60 + 20 * math.sin(T * 5); c.arc([px - ring, py - ring, px + ring, py + ring], 0, 360, (255, 120, 180), 8)
    c.line([(px, py), (820, 760)], (255, 255, 255, 200), 5); im.alpha_composite(c.out())
    o = cam(im, t, d, "pull", (600, 1000)); lbl(o, T, [(w(33), "SAGITTARIUS B2", "B2"), (w(38), "NEAR THE CENTRE OF OUR GALAXY", "CENTRE")], 72)
    return fin(o, T)
def molecule(c, x, y, s, T):
    atoms = [(-180, 0, (60, 60, 70)), (-60, 0, (60, 60, 70)), (60, 0, (230, 60, 60)), (180, 0, (60, 60, 70)), (-60, -110, (230, 60, 60)), (270, -70, (240, 240, 240)), (-270, 60, (240, 240, 240))]
    for (x1, y1, _), (x2, y2, _) in zip(atoms[:4], atoms[1:4]): c.line([(x + x1 * s, y + y1 * s), (x + x2 * s, y + y2 * s)], (230, 230, 240), 14 * s)
    c.line([(x - 60 * s, y), (x - 60 * s, y - 110 * s)], (230, 230, 240), 14 * s); c.line([(x + 180 * s, y), (x + 270 * s, y - 70 * s)], (230, 230, 240), 10 * s); c.line([(x - 180 * s, y), (x - 270 * s, y + 60 * s)], (230, 230, 240), 10 * s)
    for ax, ay, col in atoms: c.circ(x + ax * s, y + ay * s + 6 * math.sin(T * 3 + ax), (46 if col != (240, 240, 240) else 30) * s, col)
def s_chem(t, d, T):    # astronomers found ethyl formate: the raspberry flavour molecule
    im = nebula(T, 0.3); c = Cv(); molecule(c, 540, 820, 1.4, T)
    if T > w(54): raspberry(c, 540, 1300, 1.3 * min(1, back((T - w(54)) / 0.4, 1.5)), 0.3)
    im.alpha_composite(c.out()); o = cam(im, t, d, "tilt_down", (540, 1000))
    lbl(o, T, [(w(44), "ASTRONOMERS FOUND", "FOUND"), (w(51), "ETHYL FORMATE", "FORMATE"), (w(54), "THE RASPBERRY CHEMICAL", "RASPBERRY")], 70)
    return fin(o, T)
def s_rum(t, d, T):     # it even smells like rum: Lumo sniffing, grinning
    im = nebula(T); c = Cv(); r = lumo(T, 540, 1700, 1.35, look=(0.4, -0.5), mouth="grin", brow=-0.4, handR=(140, 60), handL=(-140, 60), handshapeR="open", handshapeL="open"); r.bob = 8 * abs(math.sin(T * 4)); draw_lumo(c, r, (255, 170, 210))
    for i in range(4): pts = [(200 + i * 230 + 25 * math.sin(y / 40 + T * 4), y) for y in range(1300, 700, -30)]; c.line(pts, (255, 200, 120, 200), 10)
    im.alpha_composite(c.out()); o = cam(im, t, d, "dutch", (540, 1200), 0.4); lbl(o, T, [(w(62), "IT EVEN SMELLS LIKE RUM", "RUM")], 72)
    return fin(o, T)
def s_notice(t, d, T):  # but then you notice something else in the air
    im = nebula(T, 0.5); im = im.filter(ImageFilter.GaussianBlur(5)); c = Cv()
    r = Rig(x=540, fy=1250 + 640 * 3.3, s=3.3, face=1, col=I.SUIT, look=(0.9 * math.sin(T * 2.5), 0), mouth="flat", brow=0.8); r.handR = (40, 236); r.handL = (-40, 236); r.blink = 0; draw_lumo(c, r, (200, 170, 220))
    im.alpha_composite(c.out()); o = cam(im, t, d, "pull", (540, 1150)); lbl(o, T, [(w(66), "BUT THEN...", "THEN..."), (w(70), "SOMETHING ELSE", "ELSE")], 80)
    return fin(o, T)
def s_cyanide(t, d, T): # the same cloud is full of a cyanide chemical: deadly
    im = nebula(T, 0.6); c = Cv(); k = min(1, back(max(0, T - w(82)) / 0.4, 1.5))
    c.poly([(540, 760 - 260 * k), (540 - 300 * k, 760 + 260 * k), (540 + 300 * k, 760 + 260 * k)], (255, 200, 40)); c.poly([(540, 760 - 200 * k), (540 - 230 * k, 760 + 215 * k), (540 + 230 * k, 760 + 215 * k)], (30, 20, 30))
    c.rect(522, 760 - 90 * k, 558, 760 + 70 * k, (255, 200, 40), 10); c.circ(540, 760 + 140 * k, 22 * k, (255, 200, 40))
    rr = np.random.default_rng(9)
    for i in range(30): c.circ(rr.uniform(0, W), rr.uniform(1150, 1750) + 20 * math.sin(T * 2 + i), rr.uniform(8, 20), (140, 230, 120, 170))
    im.alpha_composite(c.out()); o = cam(im, t, d, "push", (540, 900), 0.6)
    lbl(o, T, [(w(77), "THE SAME CLOUD", "SAME"), (w(82), "IS FULL OF CYANIDE", "CYANIDE"), (w(86), "DEADLY", "DEADLY")], 76)
    return fin(o, T)
def s_bite(t, d, T):    # the tastiest cloud in the galaxy... would kill you on the first bite
    im = nebula(T, 0.3); c = Cv(); back_ = T > w(95)
    r = lumo(T, 360 - (60 if back_ else 0), 1700, 1.25, look=(1, -0.2), mouth="open" if back_ else "grin", brow=1.0 if back_ else -0.3, handR=(150, 140) if not back_ else (120, -60), handL=(-100, -60) if back_ else (-60, 220), handshapeR="open"); draw_lumo(c, r, (255, 170, 210))
    fluff(c, 740, 1050, 150, FOG[0], 7, 3, T); raspberry(c, 740, 1050, 0.85, 0.2)
    if back_:
        k = min(1, back((T - w(95)) / 0.3, 1.6)); c.line([(620, 930), (860, 1170)], (255, 70, 70), 22 * k); c.line([(860, 930), (620, 1170)], (255, 70, 70), 22 * k)
    im.alpha_composite(c.out()); o = cam(im, t, d, "pan_l", (560, 1200))
    lbl(o, T, [(w(88), "THE TASTIEST CLOUD", "TASTIEST"), (w(95), "WOULD KILL YOU", "KILL")], 76)
    return fin(o, T)
SH = [(0, s_hook), (w(9) - .1, s_float), (w(19) - .1, s_sniff), (w(28) - .1, s_rasp), (w(31) - .1, s_galaxy), (w(44) - .1, s_chem), (w(61) - .1, s_rum),
      (w(66) - .1, s_notice), (w(75) - .1, s_cyanide), (w(87) - .1, s_bite), (w(102) - .1, s_loop)]
def frame(T):
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): return fn(T - a, b - a, T)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "sheet":
        ts = []
        for i, (a, fn) in enumerate(SH):
            b = SH[i + 1][0] if i + 1 < len(SH) else END; ts += [a + 0.45, b - 0.15]
        cols = 8; rows = math.ceil(len(ts) / cols); tw, th = 180, 320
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
    for a, fn in SH[1:-1]: place(fx, a - 0.16, whoosh(), 0.22)
    for i in [9, 17, 22, 26, 33, 38, 44, 51, 54, 62, 66, 70, 77, 88, 95]: place(fx, w(i), pop(), 0.2)
    for i in [30, 54]: place(fx, w(i), ding(1320, 1.0, 0.45), 0.4)
    for i in [86]: place(fx, w(i), thud(), 0.55)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{JOB}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done")
