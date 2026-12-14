"""The 5th Person - full render. python3 fifth_render.py sheet | video"""
import sys, math, json, subprocess, random
sys.path.insert(0, "/home/claude/kit")
from fifth import *

FPS = 30
END = 36.1
JOB = "/home/claude/watchlumo-studio/jobs/next-5th-person"

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def back(x, s=1.7):
    x = max(0.0, min(1.0, x)); x -= 1; return x * x * ((s + 1) * x + s) + 1

# ---------- plates (scene drawn crisp at a zoom around a focus point) ----------
_cache = {}
def plate(key, z, fx, fy, **kw):
    if key in _cache: return _cache[key]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgb(0, 0, 0); c.paint()
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-fx, -fy)
    wide(c, **kw); s.flush()
    a = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
    _cache[key] = (a, z, fx, fy); return _cache[key]

def to_screen(p, wx, wy):
    _, z, fx, fy = p; return (W / 2 + (wx - fx) * z, H / 2 + (wy - fy) * z)

# camera: zoom s from s0->s1, offset dx,dy (px), rotation deg
def cam(img, s, dx=0, dy=0, rot=0):
    M = cv2.getRotationMatrix2D((W / 2, H / 2), rot, s); M[0, 2] += dx; M[1, 2] += dy
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), M

def apply(M, x, y): return (M[0, 0] * x + M[0, 1] * y + M[0, 2], M[1, 0] * x + M[1, 1] * y + M[1, 2])

MOVES = {   # (s0, s1, dx0, dx1, dy0, dy1, rot0, rot1)
    "push": (1.04, 1.16, 0, 0, 0, 0, 0, 0), "pull": (1.16, 1.04, 0, 0, 0, 0, 0, 0),
    "pan_r": (1.12, 1.12, 50, -50, 0, 0, 0, 0), "pan_l": (1.12, 1.12, -50, 50, 0, 0, 0, 0),
    "tilt_up": (1.12, 1.12, 0, 0, -60, 60, 0, 0), "tilt_down": (1.12, 1.12, 0, 0, 60, -60, 0, 0),
    "dutch": (1.10, 1.16, 0, 0, 0, 0, -1.5, 3.5), "crash": (1.0, 1.55, 0, 0, 0, 0, 0, 0),
    "slow": (1.04, 1.09, 0, 0, 0, 0, 0, 0),
}
def cam_at(move, k):
    s0, s1, x0, x1, y0, y1, r0, r1 = MOVES[move]; e = ease(k) if move != "crash" else k ** 3
    return s0 + (s1 - s0) * e, x0 + (x1 - x0) * e, y0 + (y1 - y0) * e, r0 + (r1 - r0) * e

# ---------- shot list (times from the voice) ----------
DISPLAY = (540, 395)
SHOTS = [
    # (t0, t1, move, plate_key, plate_args, extras)
    (0.00, 4.00, "pull", "hook", dict(z=1.3, fx=540, fy=760), dict(label=(0.0, "ONLY 4 OF US", "4"), glitch=[(0.45, 0.62)], hum=True)),
    (4.00, 6.62, "pan_r", "me_lady", dict(z=1.75, fx=380, fy=1130), dict(counter=[(4.10, 1), (4.80, 2)])),
    (6.62, 9.34, "tilt_down", "suit", dict(z=2.3, fx=800, fy=1080, suit_exp="unsure", suit_look=(-6, 12)), dict(counter=[(6.62, 2), (6.80, 3)])),
    (9.34, 12.10, "pan_l", "girl", dict(z=2.1, fx=840, fy=1180), dict(counter=[(9.34, 3), (9.55, 4)])),
    (12.10, 14.50, "pull", "count", dict(z=1.0, fx=540, fy=960), dict(bubbles=[(12.55, 470, 880, 1), (12.85, 250, 705, 2), (13.15, 830, 665, 3), (13.45, 790, 1130, 4)], label=(13.68, "FOUR.", "FOUR."))),
    (14.50, 15.86, "dutch", "dark", dict(z=1.25, fx=540, fy=990, lights_on=False, me_exp="scared", lady_exp="scared", suit_exp="shocked", girl_exp="scared"), dict(flicker=True)),
    (15.86, 18.76, "tilt_up", "stuck", dict(z=1.35, fx=540, fy=720, count=None, floor_no="7 / 8", me_exp="scared", lady_exp="scared", suit_exp="shocked", girl_exp="scared"), dict(label=(16.0, "STUCK BETWEEN 7 AND 8", "STUCK"), thud=16.32)),
    (18.76, 20.30, "pan_r", "silent", dict(z=1.6, fx=540, fy=1150, lady_exp="sad", suit_exp="unsure", me_exp="unsure", girl_exp="sad"), dict()),
    (20.30, 22.72, "crash", "screen", dict(z=1.8, fx=540, fy=650), dict(glitch=[(21.1, 21.25), (21.9, 22.0)])),
    (22.72, 25.12, "push", "tug", dict(z=1.75, fx=580, fy=1230, girl_x=700, girl_exp="scared", me_exp="unsure", me_look=(12, 10), girl_pose=dict(L=(100, 15, True))), dict()),
    (25.12, 27.52, "slow", "girlcu", dict(z=2.6, fx=760, fy=1270, girl_x=700, girl_exp="scared", me_exp="unsure", me_look=(12, 10)), dict(label=(25.3, "BEHIND YOU", "BEHIND"))),
    (27.52, 28.76, "pan_l", "turn", dict(z=1.45, fx=520, fy=1150, me_view="back", me_exp="scared", lady_exp="unsure", suit_exp="unsure", girl_exp="scared"), dict(whoosh_in=True)),
    (28.76, 30.00, "push", "nobody", dict(z=2.3, fx=530, fy=1230, pov=True, me_exp="scared", lady_exp="unsure", suit_exp="unsure", girl_exp="scared"), dict(label=(28.8, "NOBODY'S THERE", "NOBODY'S"))),
    (30.00, 31.70, "dutch", "where", dict(z=2.7, fx=470, fy=1010, me_exp="scared", girl_exp="scared"), dict(label=(30.0, "WHERE'S NUMBER 5?", "5?"))),
    (31.70, 33.86, "pull", "mirror", dict(z=1.45, fx=540, fy=1080, me_exp="scared", girl_exp="scared"), dict()),
    (33.86, END, "push", "hook", dict(z=1.3, fx=540, fy=760), dict(label=(33.9, "FIND HIM", "HIM"))),
]

def shot_at(t):
    for i, s in enumerate(SHOTS):
        if s[0] <= t < s[1]: return i, s
    return len(SHOTS) - 1, SHOTS[-1]

def get_plate(key, args):
    a = dict(args); z, fx, fy = a.pop("z"), a.pop("fx"), a.pop("fy")
    return plate(key, z, fx, fy, **a)

def overlay(frame, draw):
    s = cairo.ImageSurface.create_for_data(memoryview(frame).cast('B'), cairo.FORMAT_ARGB32, W, H, W * 4)
    c = cairo.Context(s); draw(c); s.flush()

def pop_label(c, words, key, k):
    sc = 0.6 + 0.4 * back(k)
    c.save(); c.translate(W / 2, 230); c.scale(sc, sc); c.translate(-W / 2, -230); label(c, words, key); c.restore()

def frame_at(t):
    i, (t0, t1, move, key, args, ex) = shot_at(t)
    p = get_plate(key, args)
    img = p[0]
    if key in ("hook",) and t < 1.0:   # display flickers 4 -> 5 at the start of the hook
        img = get_plate("hook4", dict(args, count="4"))[0] if 0.45 <= t < 0.62 else img
    k = (t - t0) / max(0.01, t1 - t0)
    s, dx, dy, rot = cam_at(move, k)
    # shake
    for tt in ([ex["thud"]] if "thud" in ex else []):
        if 0 <= t - tt < 0.5:
            a = 22 * (1 - (t - tt) / 0.5); dx += a * math.sin(t * 90); dy += a * math.cos(t * 77)
    if ex.get("flicker"):
        dx += 6 * math.sin(t * 60)
    out, M = cam(img, s, dx, dy, rot); out = np.ascontiguousarray(out)
    # glitches on the display (hook + screen shot)
    for (g0, g1) in ex.get("glitch", []):
        if g0 <= t < g1:
            out = cv2.add(out, np.full_like(out, 40)); out = np.roll(out, 14, axis=1)
    if ex.get("flicker"):
        on = int(t * 13) % 3 == 0 or (t - t0) % 0.45 < 0.06
        if not on:
            out = cv2.convertScaleAbs(out, alpha=0.32, beta=0); out[:, :, 0] = cv2.add(out[:, :, 0], 22)
    # labels + count bubbles
    def draw(c):
        for (bt, wx, wy, n) in ex.get("bubbles", []):
            if t >= bt:
                x, y = to_screen(p, wx, wy); x, y = apply(M, x, y); bubble(c, x, y - 40, n, back((t - bt) / 0.25) * (1.25 if p[1] > 1.5 else 1.0))
        cur = [(ct, n) for (ct, n) in ex.get("counter", []) if t >= ct]
        if cur:
            ct, n = cur[-1]; kk = back((t - ct) / 0.25) if ct > t0 + 0.01 else 1.0
            c.save(); c.translate(W - 150, 430); c.scale(1.6 * kk, 1.6 * kk); bubble(c, 0, 0, n, 1.0); c.restore()
        if "label" in ex and t >= ex["label"][0]:
            lt, words, kw = ex["label"]; pop_label(c, words, kw, (t - lt) / 0.25 if lt > 0 else 1.0)
    overlay(out, draw)
    return out

# ---------- sound effects (synth, no music) ----------
SR = 48000
def env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR; e = np.minimum(1, t / a) * np.exp(-t / r); return e
def whoosh(d=0.45):
    n = int(d * SR); x = np.random.randn(n); out = np.zeros(n); y = 0
    t = np.arange(n) / n; cut = 0.02 + 0.25 * np.sin(np.pi * t)
    for i in range(n): y += cut[i] * (x[i] - y); out[i] = y
    return out * np.sin(np.pi * t) * 1.6
def pop():
    n = int(0.12 * SR); t = np.arange(n) / SR; f = 900 * np.exp(-t * 30) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.03)
def ding(f=1320, d=1.0):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.01 * t)) * env(n, 0.003, 0.35) * 0.7
def thud():
    n = int(0.7 * SR); t = np.arange(n) / SR; f = 70 * np.exp(-t * 4) + 35
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.25 * np.random.randn(n) * np.exp(-t * 30)) * env(n, 0.002, 0.18) * 1.3
def buzz(d):
    n = int(d * SR); t = np.arange(n) / SR; sq = np.sign(np.sin(2 * np.pi * 100 * t)) * 0.3
    gate = ((t * 13).astype(int) % 3 != 0).astype(float)
    return sq * gate * 0.5
def hum(d):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 55 * t) + 0.5 * np.sin(2 * np.pi * 110 * t)) * 0.10 * (1 + 0.2 * np.sin(2 * np.pi * 0.3 * t))
def glitch_snd(d=0.17):
    n = int(d * SR); return np.random.randn(n) * 0.35 * np.sign(np.sin(np.arange(n) / SR * 2 * np.pi * 40))
def place(buf, t, s, g):
    i = int(t * SR); j = min(len(buf), i + len(s)); buf[i:j] += s[:j - i] * g

def make_fx():
    np.random.seed(5)
    fx = np.zeros(int((END + 1) * SR))
    hm = hum(14.6); place(fx, 0, hm, 1.0)                        # lift hum until it stops
    for s in SHOTS[1:]:
        place(fx, s[0] - 0.18, whoosh(), 0.20)
    for s in SHOTS:
        for (bt, *_r) in s[5].get("bubbles", []) + [(ct, 0) for (ct, n) in s[5].get("counter", []) if ct > s[0] + 0.01]: place(fx, bt, pop(), 0.30)
        if "label" in s[5] and s[5]["label"][0] > 0: place(fx, s[5]["label"][0], pop(), 0.25)
        for (g0, g1) in s[5].get("glitch", []): place(fx, g0, glitch_snd(g1 - g0), 0.5)
    place(fx, 14.5, buzz(1.36), 0.5)
    place(fx, 16.32, thud(), 0.8)
    place(fx, 13.68, ding(660, 1.2), 0.35)                       # "Four." low ding
    place(fx, 28.76, thud(), 0.45)
    place(fx, 30.0, ding(1320), 0.45)
    return fx[:int(END * SR)]

def write_wav(path, x):
    x = np.clip(x, -1, 1); import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "sheet"
    if mode == "sheet":
        ts = []
        for s in SHOTS:
            ts += [s[0] + 0.05, (s[0] + s[1]) / 2 + 0.2]
        tiles = []
        for t in ts:
            f = frame_at(t)[:, :, :3]; f = cv2.resize(f, (216, 384))
            cv2.putText(f, f"{t:.1f}", (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2); tiles.append(f)
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        rows = [np.hstack(tiles[i:i + 8]) for i in range(0, len(tiles), 8)]
        cv2.imwrite("/home/claude/fifth_sheet.png", np.vstack(rows))
    elif mode == "still":
        for t in map(float, sys.argv[2:]):
            cv2.imwrite(f"/tmp/s_{t:.1f}.png", cv2.resize(frame_at(t)[:, :, :3], (540, 960)))
    elif mode == "video":
        write_wav("/home/claude/fifth_fx.wav", make_fx())
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "/home/claude/fifth_video.mp4"], stdin=subprocess.PIPE)
        n = int(END * FPS)
        for f in range(n):
            p.stdin.write(frame_at(f / FPS).tobytes())
        p.stdin.close(); p.wait()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/home/claude/fifth_video.mp4", "-i", f"{JOB}/raw.mp3", "-i", "/home/claude/fifth_fx.wav",
                        "-filter_complex", "[1:a]aresample=48000,loudnorm=I=-14:TP=-1.5,apad[v];[2:a]volume=0.6[f];[f][v]sidechaincompress=threshold=0.05:ratio=4:release=250[fd];[v][fd]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.8[a]",
                        "-map", "0:v", "-map", "[a]", "-t", str(END), "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "/home/claude/The 5th Person.mp4"], check=True)
        print("done")
