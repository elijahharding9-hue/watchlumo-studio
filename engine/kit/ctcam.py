"""New-engine brain for the CAME TRUE look: spring camera (cues: x, y, z, rot, k, cut, follow) applied as a cairo
transform (vector, so zooms stay crisp), whip blur on cuts, word-match report, and 2 s segment render on every core."""
import os, math, subprocess
import numpy as np, cv2, cairocffi as cairo
W, H, FPS = 1080, 1920, 30

class View:
    def __init__(s, x, y, z, r): s.x, s.y, s.z, s.rot = x, y, z, r
class SpringCam:
    def __init__(s, cues, END):
        s.cues = sorted(cues, key=lambda q: q[0]); n = int(END * FPS) + 3; s.tr = np.zeros((n, 4)); st = None; vel = np.zeros(4); dt = 1 / FPS
        for i in range(n):
            t = i * dt; cue = [q for q in s.cues if q[0] <= t + 1e-9][-1]; d = cue[1]
            g = lambda k, df: d[k](t) if callable(d.get(k)) else d.get(k, df)
            tgt = np.array([g('x', 540.0), g('y', 960.0), g('z', 1.0), g('rot', 0.0)])
            if st is None or (d.get('cut') and t - cue[0] < dt * 0.999): st = tgt.copy(); vel[:] = 0
            else:
                w = d.get('k', 4.0); vel += (w * w * (tgt - st) - 2 * w * vel) * dt; st = st + vel * dt
                if d.get('follow'): st[0], st[1] = tgt[0], tgt[1]
            s.tr[i] = st
    def __call__(s, t):
        i = t * FPS; i0 = int(min(max(i, 0), len(s.tr) - 2)); f = i - i0; x, y, z, r = s.tr[i0] * (1 - f) + s.tr[i0 + 1] * f
        return View(float(x), float(y), float(max(1.0, z)), float(r))

def make_frame(SH, CAM, END, caption, title, title_shot, title_until, cut_extra=(), no_whip=()):
    """SH: [(t0, name, draw(c, lt), ui(c, lt))...] with a final (END - x, 'loop', None, None) that replays frame 1."""
    starts = [s[0] for s in SH] + list(cut_extra)
    def frame(i):
        t = i / FPS; cur = [s for s in SH if s[0] <= t + 1e-9][-1]
        loop = cur[1] == "loop"
        if loop: cur, ts = SH[0], 0.0
        else: ts = t
        t0, name, fn, ui = cur; lt = ts - t0; v = CAM(ts)
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_join(1)
        c.translate(W / 2, H / 2); c.rotate(math.radians(v.rot)); c.scale(v.z, v.z); c.translate(-v.x, -v.y)
        fn(c, lt); c.identity_matrix()
        if ui: ui(c, lt)
        if name == title_shot and (lt < title_until or loop): title(c)
        elif not loop: caption(c, t)
        s.flush(); img = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
        if loop: return img
        nxt = sorted(q for q in starts if q > t)
        if nxt and nxt[0] - t < .12 and name not in no_whip: k = 1 - (nxt[0] - t) / .12; img = cv2.blur(img, (int(1 + 60 * k), 1))
        lc = min([t - q for q in starts if q <= t] or [9])
        if lc < .1 and t > .2 and name not in no_whip: k = 1 - lc / .1; img = cv2.blur(img, (int(1 + 60 * k), 1))
        return img
    return frame

def word_match(SH, CAP, WORDS):
    for a, b in CAP:
        t0 = WORDS[a][1]; nm = [s[1] for s in SH if s[0] <= t0 + 1e-9][-1]
        print('%5.2f %-10s %s' % (t0, nm, ' '.join(w[0] for w in WORDS[a:b + 1])))

_F = [None]
def _seg(a):
    i, f0, f1, path = a
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for k in range(f0, f1): p.stdin.write(_F[0](k).tobytes())
    p.stdin.close(); p.wait(); return i
def render(frame, END, name, out, only=None):
    import multiprocessing as mp
    d = "/tmp/segs/" + name; os.makedirs(d, exist_ok=True); nf = int(round(END * FPS)); sf = 60; n = (nf + sf - 1) // sf
    paths = [f"{d}/seg_{i:03d}.mp4" for i in range(n)]
    todo = [i for i in range(n) if only is None or not os.path.exists(paths[i]) or any(a < (i + 1) * 2 and b > i * 2 for a, b in only)]
    _F[0] = frame; print("rendering", len(todo), "of", n, flush=True)
    with mp.get_context("fork").Pool(os.cpu_count() or 2) as pool:
        for _ in pool.imap_unordered(_seg, [(i, i * sf, min(nf, (i + 1) * sf), paths[i]) for i in todo]): pass
    open(d + "/list.txt", "w").writelines(f"file '{q}'\n" for q in paths)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", d + "/list.txt", "-c", "copy", out], check=True); print("ok", out)
def stills(frame, ts, path="/tmp/st.png"):
    cv2.imwrite(path, np.hstack([cv2.resize(frame(int(float(x) * FPS))[:, :, :3], (270, 480), interpolation=cv2.INTER_AREA) for x in ts]))
