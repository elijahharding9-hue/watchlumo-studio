"""'Humans might not be from Earth' (our own script): minimal hologram look, one glowing icon at a time, one-word captions, follow CTA.
Usage: python3 hn1.py still T.. | sheet | partN | mix"""
from eng import *
import meteor3 as M
from touch3 import thud
import iron3 as I
import eng as _E
_ik0 = _E.ik
def _ik_down(sx, sy, tx, ty, l1, l2, bend=1):
    a = _ik0(sx, sy, tx, ty, l1, l2, 1); b = _ik0(sx, sy, tx, ty, l1, l2, -1)
    return a if a[0][1] >= b[0][1] else b
_E.ik = _ik_down
OUT = "/home/claude/v3/hn1"; JOB = "/home/claude/hn"
WD = json.load(open(f"{JOB}/words.json"))
def w(i): return WD[i][1]
END = 38.95
HOLO = (140, 205, 255); HOLO_L = (215, 240, 255); TAG = (40, 120, 230); REDG = (255, 90, 80)
CX, CY = 540, 860

def bg(T):
    im = Image.new("RGBA", (W, H), (8, 14, 30, 255)); glow(im, 540, 860, 900, (30, 60, 120), 120)
    c = Cv(); rr = np.random.default_rng(4)
    for i in range(110):
        x = rr.uniform(0, W); y = (rr.uniform(0, H) + T * rr.uniform(3, 10)) % H; c.circ(x, y, rr.uniform(1, 3), (200, 220, 255, int(rr.uniform(40, 160))))
    im.alpha_composite(c.out()); return im
BG = None
def holo(layer, strength=1.0):
    """turn a drawn layer into a glowing blue hologram (keeps its shape)"""
    a = layer.split()[3]; base = Image.new("RGBA", layer.size, HOLO + (0,)); base.putalpha(a.point(lambda v: int(v * 0.85)))
    g = base.filter(ImageFilter.GaussianBlur(18)); out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    out.alpha_composite(g); out.alpha_composite(g); out.alpha_composite(base)
    edge = a.filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 40 else 0); hl = Image.new("RGBA", layer.size, HOLO_L + (0,)); hl.putalpha(edge); out.alpha_composite(hl)
    return out
def holo_person(T, x=CX, fy=1250, s=0.95, tint=None, **kw):
    c = Cv(); r = Rig(x=x, fy=fy, s=s, face=1, look=(0, 0), mouth="flat"); r.__dict__.update(kw); r.blink = M.blink(T); r.draw(c)
    lay = holo(c.out())
    if tint is not None:
        k, col = tint; t_ = Image.new("RGBA", lay.size, col + (0,)); t_.putalpha(lay.split()[3].point(lambda v: int(v * k))); lay.alpha_composite(t_)
    return lay, r
def tag(o, text, T, t0, y):
    if T < t0 - 0.05: return
    k = min(1.0, back((T - t0) / 0.3, 1.5)); d = ImageDraw.Draw(o); f = F(46, True); tw = d.textlength(text, font=f)
    bw = (tw + 44) * k; d.rounded_rectangle([CX - bw / 2, y - 36, CX + bw / 2, y + 36], radius=10, fill=TAG + (255,))
    if k > 0.6: d.text((CX, y), text, font=f, fill=(255, 255, 255), anchor="mm")
def caption(o, T):
    cur = None
    for i, (wd, a, b) in enumerate(WD):
        if a - 0.04 <= T: cur = i
    if cur is None: return
    wd, a, b = WD[cur]
    if T > b + 0.45: return
    txt = wd.strip('".,?!').replace("...", "")
    k = min(1.0, back((T - a + 0.04) / 0.16, 1.6)); f = F(int(92 * max(0.7, k)), True); d = ImageDraw.Draw(o)
    d.text((CX + 4, 1506), txt, font=f, fill=(0, 0, 0, 160), anchor="mm"); d.text((CX, 1500), txt, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(6, 10, 24))
def earth(im, x, y, r, T): planet3(im, x, y, r, T, "earth")
def ring(c, x, y, r, col, w_=6): c.arc([x - r, y - r, x + r, y + r], 0, 360, col, w_)
def reticle(c, x, y, r, T, col=HOLO):
    ring(c, x, y, r, col + (200,), 5); a = T * 2
    for i in range(4): aa = a + i * math.pi / 2; c.line([(x + math.cos(aa) * (r - 30), y + math.sin(aa) * (r - 30)), (x + math.cos(aa) * (r + 30), y + math.sin(aa) * (r + 30))], col, 6)

# ---------------- beats: (start word, fn)
def b_hook(T, t):   # Earth with a hologram human... and a red question over it
    im = BG.copy(); earth(im, CX, 1000, 300, T); c = Cv(); reticle(c, CX, 1000, 340, T, REDG if t > 0.6 or T > END - 2 else HOLO); im.alpha_composite(c.out())
    lay, r = holo_person(T, CX, 760, 0.42, look=(0, -1), handR=(100, -60), handL=(-100, -60), handshapeR="open", handshapeL="open"); im.alpha_composite(lay)
    return im, "NOT FROM EARTH?"
def b_crazy(T, t):
    im = BG.copy(); c = Cv(); k = back(min(1, t / 0.4), 1.6); c.text(CX, CY, "?", int(420 * k) + 1, (255, 255, 255), heavy=True); lay = holo(c.out()); im.alpha_composite(lay); return im, "CRAZY?"
def b_body(T, t):   # scan your body
    im = BG.copy(); lay, r = holo_person(T, CX, 1290, 1.05, look=(0.2, 0)); im.alpha_composite(lay); c = Cv()
    for sx in (-1, 1):
        for sy in (-1, 1): x0, y0 = CX + sx * 280, CY + sy * 400; c.line([(x0, y0), (x0 - sx * 70, y0)], HOLO, 8); c.line([(x0, y0), (x0, y0 - sy * 70)], HOLO, 8)
    yy = CY - 380 + ((t * 0.6) % 1) * 760; c.line([(CX - 270, yy), (CX + 270, yy)], (230, 245, 255, 220), 6); im.alpha_composite(c.out()); return im, "YOUR BODY"
def b_sun(T, t):    # the sun burns your skin
    im = BG.copy(); glow(im, 290, 520, 260, (255, 210, 90), 200); c = Cv(); c.circ(290, 520, 80, (255, 220, 110))
    for i in range(10): a = i / 10 * 2 * math.pi + T * 0.5; c.line([(290 + math.cos(a) * 110, 520 + math.sin(a) * 110), (290 + math.cos(a) * 150, 520 + math.sin(a) * 150)], (255, 220, 110), 10)
    if t > 0.4: c.line([(330, 560), (520, 760)], (255, 220, 110, 160), 8)
    im.alpha_composite(c.out()); burn = clamp((T - w(25)) / 0.8)
    lay, r = holo_person(T, 600, 1290, 1.0, look=(-0.6, -0.5), mouth="frown" if burn > 0.5 else "flat", tint=(0.8 * burn, (255, 110, 80))); im.alpha_composite(lay); return im, "SUN"
def b_back(T, t):   # your back hurts from just standing
    im = BG.copy(); lay, r = holo_person(T, CX, 1290, 1.05, look=(0, 0.3), mouth="frown", brow=0.6, handR=(-30, 210), handL=(-90, 120)); r.lean = 0.12; im.alpha_composite(lay)
    c = Cv(); x0, y0 = r.P(0, 520); x1, y1 = r.P(0, 300); p = 0.5 + 0.5 * math.sin(T * 8)
    for i in range(6): q = i / 5; c.rect(lerp(x0, x1, q) - 22, lerp(y0, y1, q) - 12, lerp(x0, x1, q) + 22, lerp(y0, y1, q) + 12, REDG + (int(160 + 90 * p),), 6)
    im.alpha_composite(c.out()); return im, "BACK PAIN"
def b_river(T, t):  # river water could make you sick
    im = BG.copy(); c = Cv()
    for i in range(4): c.line([(x, 1100 + i * 50 + 18 * math.sin(x / 70 + T * 3 + i)) for x in range(80, 1010, 30)], HOLO, 10)
    k = back(min(1, t / 0.4), 1.5); c.poly([(CX, 560 - 140 * k), (CX - 120 * k, 760), (CX + 120 * k, 760)], HOLO); c.circ(CX, 770, 122 * k, HOLO)
    lay = holo(c.out()); im.alpha_composite(lay); c = Cv()
    for i in range(7):
        a = i * 0.9 + T; c.circ(CX + math.cos(a) * 60, 740 + math.sin(a) * 60, 14, (110, 230, 120))
        for j in range(4): aa = j * 1.57 + a; c.line([(CX + math.cos(a) * 60, 740 + math.sin(a) * 60), (CX + math.cos(a) * 60 + math.cos(aa) * 26, 740 + math.sin(a) * 60 + math.sin(aa) * 26)], (110, 230, 120), 4)
    im.alpha_composite(c.out()); return im, "RIVER WATER"
def alien_planet(im, x, y, r, T):
    planet3(im, x, y, r, T, "earth"); c = Cv(); c.circ(x, y, r, (120, 60, 200, 150)); im.alpha_composite(c.out()); glow(im, x, y, r * 1.5, (150, 80, 255), 70)
def b_other(T, t):  # built for a different planet
    im = BG.copy(); alien_planet(im, CX, 1130, 230, T); lay, r = holo_person(T, CX, 905, 0.6, look=(0, -0.6), handR=(110, -80), handshapeR="open"); im.alpha_composite(lay); return im, "ANOTHER PLANET"
def b_sci(T, t):    # most scientists don't buy it
    im = BG.copy()
    for i, x in enumerate((330, 750)):
        lay, r = holo_person(T, x, 1250, 0.8, outfit="labcoat", glasses=True, look=(0.6 if i == 0 else -0.6, 0), mouth="flat", brow=-0.5, handR=(40, 230), handL=(-40, 230)); im.alpha_composite(lay)
    c = Cv(); k = back(min(1, t / 0.35), 1.6); c.line([(CX - 120 * k, 420 - 120 * k), (CX + 120 * k, 420 + 120 * k)], REDG, 26); c.line([(CX + 120 * k, 420 - 120 * k), (CX - 120 * k, 420 + 120 * k)], REDG, 26); im.alpha_composite(c.out())
    return im, "SCIENTISTS"
def b_real(T, t):   # but here's the part that's actually real
    im = BG.copy(); c = Cv(); k = back(min(1, t / 0.4), 1.6); c.line([(CX - 170 * k, CY), (CX - 40 * k, CY + 140 * k), (CX + 200 * k, CY - 170 * k)], (120, 255, 150), 46); lay = holo(c.out())
    im.alpha_composite(c.out()); glow(im, CX, CY, 360, (120, 255, 150), 70); return im, "ACTUALLY REAL"
def bennu(c, x, y, s, T, crack=0.0):
    pts = []
    for i in range(16): a = i / 16 * 2 * math.pi; rr = (1 + 0.12 * math.sin(i * 2.7)) * (1.0 if i % 8 in (0,) else 0.95); pts.append((x + math.cos(a) * 230 * s * rr, y + math.sin(a) * 200 * s * rr))
    c.poly(pts, (70, 70, 80)); c.line(pts + [pts[0]], (150, 160, 180), 6)
    for i in range(14): a = i * 1.3; c.circ(x + math.cos(a) * 140 * s * ((i % 3) / 3 + 0.3), y + math.sin(a) * 120 * s * ((i % 4) / 4 + 0.2), 14 * s, (90, 90, 100))
    if crack > 0:
        c.line([(x - 60 * s, y - 200 * s), (x - 10 * s, y - 60 * s), (x + 30 * s, y + 40 * s), (x - 20 * s, y + 190 * s)], (255, 230, 150), 10 * s * crack)
        glow_pts = [(x + math.cos(i) * 50 * s * crack, y + math.sin(i * 1.7) * 60 * s * crack) for i in range(12)]
        for p in glow_pts: c.circ(p[0], p[1], 8 * s, (255, 240, 180))
def b_bennu(T, t):  # NASA cracked open dust from asteroid Bennu
    im = BG.copy(); c = Cv(); bennu(c, CX, CY, 1.2, T, clamp((T - w(72)) / 0.6)); im.alpha_composite(c.out())
    if T > w(72): glow(im, CX, CY, 300, (255, 220, 140), int(120 * clamp((T - w(72)) / 0.6)))
    return im, "ASTEROID BENNU"
def hexmol(c, x, y, r, col):
    pts = [(x + math.cos(a) * r, y + math.sin(a) * r) for a in np.linspace(0, 2 * math.pi, 7)[:-1] + math.pi / 6]; c.poly(pts, col + (60,)); c.line(pts + [pts[0]], col, 6)
def b_amino(T, t):  # 14 of the 20 amino acids
    im = BG.copy(); c = Cv(); n = int(clamp((T - w(82)) / 1.2) * 14)
    for i in range(20):
        x = 240 + (i % 4) * 200; y = 520 + (i // 4) * 170; on = i < n; hexmol(c, x, y, 66, HOLO_L if on else (60, 80, 120))
    im.alpha_composite(holo(c.out()) if False else c.out()); glow(im, CX, 860, 500, (90, 160, 255), 50)
    o = im; d = ImageDraw.Draw(o); d.text((CX, 1360), f"{n} / 20", font=F(84, True), fill=(255, 255, 255), anchor="mm")
    return o, "AMINO ACIDS"
def b_dna(T, t):    # all five letters of your DNA
    im = BG.copy(); c = Cv()
    for i in range(22):
        y = 380 + i * 42; a = y / 70 + T * 1.5; x1 = CX + math.sin(a) * 180; x2 = CX - math.sin(a) * 180
        c.circ(x1, y, 12, HOLO); c.circ(x2, y, 12, HOLO)
        if i % 2 == 0: c.line([(x1, y), (x2, y)], (120, 170, 230), 5)
    im.alpha_composite(holo(c.out())); d = ImageDraw.Draw(im)
    for i, L in enumerate("AGCTU"):
        if T > w(95) + i * 0.18: k = min(1, back((T - w(95) - i * 0.18) / 0.3, 1.6)); d.text((180 + i * 180, 1380), L, font=F(int(96 * k) + 1, True), fill=(255, 230, 120), anchor="mm")
    return im, "DNA"
def b_fall(T, t):   # the ingredients might have fallen from space
    im = BG.copy(); earth(im, CX, 1140, 210, T); c = Cv(); k = (t * 0.6) % 1
    for j in range(3):
        q = (k + j / 3) % 1; x = 920 - q * 420 - j * 60; y = 300 + q * 760; c.line([(x, y), (x + 120, y - 220)], (200, 230, 255, 140), 14); c.circ(x, y, 18, (255, 240, 200))
    im.alpha_composite(c.out()); return im, "FROM SPACE"
def b_part(T, t):   # part of you really isn't from here
    im = BG.copy(); lay, r = holo_person(T, CX, 1290, 1.05, look=(0, -0.2), mouth="smile"); im.alpha_composite(lay); c = Cv(); rr = np.random.default_rng(3)
    for i in range(40): x = CX + rr.uniform(-70, 70); y = rr.uniform(560, 1150); tw_ = 0.5 + 0.5 * math.sin(T * 4 + i); c.circ(x, y, 3 + 5 * tw_, (255, 240, 180, int(120 + 130 * tw_)))
    im.alpha_composite(c.out()); return im, "PART OF YOU"
def b_follow(T, t): # follow: next, what else was hiding inside that rock
    im = BG.copy(); c = Cv(); bennu(c, CX, CY, 1.0, T, 1.0); im.alpha_composite(c.out()); glow(im, CX, CY, 260, (255, 220, 140), 110)
    c = Cv(); c.text(CX, CY, "?", 260, (255, 240, 180), heavy=True); im.alpha_composite(c.out())
    d = ImageDraw.Draw(im); k = min(1, back(max(0, T - w(122)) / 0.35, 1.6)); d.rounded_rectangle([CX - 170 * k, 1200 - 50 * k, CX + 170 * k, 1200 + 50 * k], radius=50, fill=(240, 240, 245))
    if k > 0.6: d.text((CX, 1200), "+ Follow", font=F(52, True), fill=(20, 20, 30), anchor="mm")
    return im, "NEXT"
BEATS = [(0, b_hook), (6, b_crazy), (9, b_body), (15, b_sun), (27, b_back), (35, b_river), (46, b_other), (59, b_sci), (64, b_real), (71, b_bennu), (81, b_amino), (93, b_dna), (102, b_fall), (113, b_part), (122, b_follow)]
SH = [(0 if i == 0 else w(wi) - 0.08, fn) for i, (wi, fn) in enumerate(BEATS)]
def frame(T):
    global BG
    BG = bg(T)
    for i, (a, fn) in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if a <= T < b or (i == len(SH) - 1 and T >= a): t = T - a; d = b - a; break
    im, tg = fn(T, t)
    z = 1.0 + 0.06 * ease(clamp(t / max(d, 0.1))); z += 0.05 * max(0, 1 - t / 0.18)   # gentle push, tiny pop on each beat
    cw, ch = W / z, H / z; o = im.resize((W, H), Image.BICUBIC, box=(CX - cw / 2, 960 - ch / 2, CX + cw / 2, 960 + ch / 2))
    tag(o, tg, T, a + 0.05, 300); caption(o, T)
    return finish(o, T, lut=LUT_NIGHT, bloom=0.3, vig=0.9)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "still":
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/hn1_{T:05.2f}.png")
        sys.exit()
    if mode == "sheet":
        ts = [a + 0.4 for a, fn in SH]
        cols = 8; rows = math.ceil(len(ts) / cols); tw, th = 210, 373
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
    for a, fn in SH[1:]: place(fx, a - 0.1, whoosh(), 0.18)
    for a, fn in SH: place(fx, a + 0.05, pop(), 0.16)
    for i in [70, 82, 95, 122]: place(fx, w(i), ding(1320, 1.0, 0.45), 0.4)
    write(f"{OUT}/fx.wav", fx[:int(END * SR)])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", f"{JOB}/vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.65[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.8:level=false,aresample=48000[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(END), "final.mp4"], check=True, cwd=OUT)
    print("done", END)
