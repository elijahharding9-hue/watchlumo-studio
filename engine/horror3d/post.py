"""Three Knocks: assemble the rendered stills into the video (camera moves, knocks, captions, grade, sound)."""
import json, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
WD = json.load(open("words.json")); w = lambda i: WD[i][1]
END = 38.1
BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-BoldItalic.ttf"
try: ImageFont.truetype(BOLD, 10)
except Exception: BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
IM = {}
def still(n):
    if n not in IM: IM[n] = Image.open(f"shots/{n}.png").convert("RGB").resize((W, H), Image.LANCZOS)
    return IM[n]
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def crop(im, z, cx, cy, rot=0.0):
    cw, ch = W / z, H / z; cx = min(max(cx, cw / 2), W - cw / 2); cy = min(max(cy, ch / 2), H - ch / 2)
    o = im.resize((W, H), Image.BICUBIC, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))
    return o.rotate(rot, Image.BICUBIC, fillcolor=(0, 0, 0)) if rot else o
KN1 = [w(8), w(8) + 0.17, w(9)]   # the rule: three knocks (illustration)
KN2 = [w(28), w(29), w(30)]       # once, twice, three times
KN3 = [w(72), w(73), w(74)]       # four, five, six
BUZZ = w(50)
# (start, name, move, z0, z1, (cx0, cy0), (cx1, cy1), face_shot)
SH = [(0, "hook", 1.0, 1.15, (540, 1300), (540, 1500), False), (w(5) - .1, "knock", 1.1, 1.25, (560, 900), (600, 800), False),
      (w(10) - .1, "rule", 1.25, 1.05, (540, 800), (540, 960), True), (w(15) - .1, "alone", 1.0, 1.2, (540, 1000), (420, 900), False),
      (w(23) - .1, "knock", 1.0, 1.35, (540, 960), (600, 900), False), (w(32) - .1, "listen", 1.05, 1.25, (540, 900), (600, 820), True),
      (w(42) - .1, "reach", 1.1, 1.35, (540, 1000), (640, 900), False), (w(47) - .1, "text", 1.0, 1.2, (540, 960), (540, 900), True),
      (w(64) - .1, "backaway", 1.3, 1.05, (540, 800), (540, 960), True), (w(67) - .1, "knock", 1.2, 1.5, (600, 900), (640, 800), False),
      (w(75) - .1, "keyh", 1.0, 1.35, (540, 900), (540, 880), False), (w(82) - .1, "eye", 1.25, 1.6, (540, 880), (540, 850), False),
      (w(83) + 0.55, "terror", 1.1, 1.3, (540, 900), (540, 880), True)]
def shot_at(T):
    for i, s in enumerate(SH):
        b = SH[i + 1][0] if i + 1 < len(SH) else END
        if s[0] <= T < b: return s, T - s[0], b - s[0]
    return SH[-1], T - SH[-1][0], END - SH[-1][0]
def knock_amt(T, ks, a=1.0):
    return max([a * math.exp(-(T - k) * 18) for k in ks if 0 <= T - k < 0.4] + [0])
# 2-3 word caption phrases, current word in yellow
words = [(x[0].strip('"'), x[1], x[2]) for x in WD]
phrases = []; cur = []
for i, (t, a, b) in enumerate(words):
    cur.append(i)
    if len(cur) == 3 or t[-1:] in ".,?!" or (i + 1 < len(words) and words[i + 1][0].startswith('"')) or t[-1:] in ".,?!" or (i + 1 < len(words) and words[i + 1][1] - b > 0.35): phrases.append(cur); cur = []
if cur: phrases.append(cur)
FT = ImageFont.truetype(BOLD, 84)
def caption(o, T, y):
    ph = None
    for p in phrases:
        if words[p[0]][1] - 0.05 <= T < (words[p[-1]][2] + 0.35): ph = p
    if not ph: return
    d = ImageDraw.Draw(o); toks = [words[i][0].replace("...", "") for i in ph]
    age = T - words[ph[0]][1]; s = min(1.0, 0.8 + age * 3); f = ImageFont.truetype(BOLD, int(84 * s))
    ws = [d.textlength(t, font=f) for t in toks]; gap = 22; x = W / 2 - (sum(ws) + gap * (len(ws) - 1)) / 2
    for i, (t, ww) in enumerate(zip(toks, ws)):
        on = words[ph[i]][1] - 0.03 <= T
        live = on and (i == len(ph) - 1 or T < words[ph[i + 1]][1] - 0.03)
        col = (255, 214, 40) if live else (255, 255, 255)
        if on:
            d.text((x + ww / 2 + 5, y + 6), t, font=f, fill=(0, 0, 0), anchor="mm")
            d.text((x + ww / 2, y), t, font=f, fill=col, anchor="mm", stroke_width=7, stroke_fill=(10, 10, 14))
        x += ww + gap
yy, xx = np.mgrid[0:H, 0:W]; VIG = (1 - 0.55 * np.clip(((xx - W / 2) / (W * 0.7)) ** 2 + ((yy - H / 2) / (H * 0.65)) ** 2, 0, 1))[..., None].astype(np.float32)
def grade(o, T):
    a = np.asarray(o).astype(np.float32) / 255
    a = a * np.array([0.92, 1.0, 1.02]) + np.array([0.0, 0.01, 0.015])   # cold teal night tint
    a = a * VIG; rng = np.random.default_rng(int(T * 30)); a += rng.normal(0, 0.012, a.shape[:2])[..., None]
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
def frame(T):
    (t0, name, z0, z1, p0, p1, face), t, d = shot_at(T); k = ease(t / max(d, 0.01))
    z = z0 + (z1 - z0) * k; cx = p0[0] + (p1[0] - p0[0]) * k + 6 * math.sin(T * 1.3); cy = p0[1] + (p1[1] - p0[1]) * k + 5 * math.sin(T * 1.7)
    shake = knock_amt(T, KN1, 0.6) + knock_amt(T, KN2, 1.0) + knock_amt(T, KN3, 1.6)
    if name in ("knock", "hook", "keyh"): cx += 18 * shake * math.sin(T * 90); cy += 10 * shake * math.cos(T * 77); z += 0.04 * shake
    if name == "text" and 0 <= T - BUZZ < 0.6: cx += 10 * math.sin(T * 120) * (1 - (T - BUZZ) / 0.6)
    o = crop(still(name), z, cx, cy)
    if name == "eye" and t < 0.12: o = Image.blend(o, Image.new("RGB", (W, H), (255, 255, 255)), 0.35 * (1 - t / 0.12))
    o = grade(o, T)
    if t < 0.08 and t0 > 0: o = Image.blend(o, Image.new("RGB", (W, H)), 0.5 * (1 - t / 0.08))   # tiny dip on every cut
    caption(o, T, int(H * (0.78 if face else 0.64)))
    return o
if __name__ == "__main__":
    import sys
    if sys.argv[1:2] == ["still"]:
        for T in map(float, sys.argv[2:]): frame(T).resize((360, 640)).save(f"/tmp/kn_{T:05.2f}.png")
        sys.exit()
    import os
    if not os.path.exists("video_only.mp4"):
      p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "video_only.mp4"], stdin=subprocess.PIPE)
      for fr in range(int(END * FPS)): p.stdin.write(frame(fr / FPS).tobytes())
      p.stdin.close(); p.wait()
    # ---------------- sound
    import soundfile as sf
    SR = 48000; N = int(END * SR); fx = np.zeros(N)
    kn, ksr = sf.read("sfx/door knock 1.wav"); kn = kn.mean(1) if kn.ndim > 1 else kn
    if ksr != SR: kn = np.interp(np.arange(int(len(kn) * SR / ksr)) * ksr / SR, np.arange(len(kn)), kn)
    env = np.abs(kn); onset = int(np.argmax(env > env.max() * 0.3)); one = kn[max(0, onset - 200): onset + int(0.16 * SR)]; one = one * np.linspace(1, 0, len(one)) ** 0.5
    def place(sig, t, v):
        s = int(t * SR); e = min(N, s + len(sig)); fx[s:e] += v * sig[: e - s]
    for t in KN1: place(one, t, 0.55)
    for t in KN2: place(one, t, 0.9)
    for t in KN3: place(one, t, 1.3)
    tt = np.arange(int(0.5 * SR)) / SR; place(np.sin(2 * np.pi * 180 * tt) * (np.sin(2 * np.pi * 14 * tt) > 0) * 0.5, BUZZ, 0.4)   # phone buzz
    td = np.arange(N) / SR; drone = (np.sin(2 * np.pi * 46 * td) + 0.6 * np.sin(2 * np.pi * 69.3 * td)) * 0.05 * np.clip(td / 4, 0, 1)
    drone *= np.where((td > w(82) - 0.9) & (td < w(82) - 0.05), 0.0, 1.0)   # real silence right before the reveal
    fx += drone
    for i in range(10):   # heartbeat while backing away
        b0 = w(64) + i * 0.62
        if b0 < w(81): tb = np.arange(int(0.15 * SR)) / SR; place(np.sin(2 * np.pi * 52 * tb) * np.exp(-tb * 30), b0, 0.5); place(np.sin(2 * np.pi * 48 * tb) * np.exp(-tb * 30), b0 + 0.18, 0.35)
    th = np.arange(int(1.6 * SR)) / SR; place(np.sin(2 * np.pi * (40 * th + 25 * np.exp(-th * 6) / 6)) * np.exp(-th * 2.0), w(82) - 0.02, 0.9)   # hit on the eye
    fx /= max(1.0, np.abs(fx).max() / 0.9); sf.write("fx.wav", fx, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "video_only.mp4", "-i", "vo.wav", "-i", "fx.wav", "-filter_complex",
                    "[1:a]adelay=0|0,loudnorm=I=-15:TP=-2:LRA=11,apad[v];[2:a]volume=0.8[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.85:level=false[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", str(END), "-movflags", "+faststart", "Horror_02_ThreeKnocks.mp4"], check=True)
    print("done")
