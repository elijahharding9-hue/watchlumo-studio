"""HYBRID engine: the old Style 3.x look (eng.py drawing: Rig, space3, kinetic labels, finish)
driven by the new-engine brain: a spring camera that flows through a 2D world (cues, follow, cuts),
fast parallel 2 s segment renders with a cache, and real-SFX mixing.

  cam = SpringCam(END, cues=[(t, dict(x=, y=, z=, rot=, k=, cut=False)), ...])   x/y/z may be callables of t
  v = cam(t) -> View with .S(wx, wy) world->screen, .z zoom, .rot, .x, .y
  render(frame_fn, END, out, name, only=None)   frame_fn(t) -> PIL RGB/RGBA image W x H
  mix_sfx(events, END, path)   events: (t, name | callable -> np.array, gain)
"""
import os, sys, math, subprocess
import numpy as np
sys.path.insert(0, "/home/claude/v3")
from eng import *
from PIL import Image

class View:
    def __init__(s, x, y, z, rot): s.x, s.y, s.z, s.rot = x, y, z, rot
    def S(s, wx, wy): return ((wx - s.x) * s.z + W / 2, (wy - s.y) * s.z + H / 2)
    def sz(s, v): return v * s.z

class SpringCam:
    """critically damped spring toward the active cue's target; cut=True teleports. Deterministic (pre-integrated)."""
    def __init__(s, END, cues, fps=FPS):
        s.cues = sorted(cues, key=lambda c: c[0]); s.fps = fps; n = int(END * fps) + 3
        s.track = np.zeros((n, 4)); st = None; vel = np.zeros(4); dt = 1.0 / fps
        for i in range(n):
            t = i * dt; cue = s._cue(t); tgt = s._tgt(cue, t)
            if st is None or (cue[1].get('cut') and abs(t - cue[0]) < dt * 0.999): st = tgt.copy(); vel[:] = 0
            else:
                k = cue[1].get('k', 4.0); w = k                       # natural frequency
                acc = w * w * (tgt - st) - 2 * w * vel
                vel += acc * dt; st = st + vel * dt
                if cue[1].get('follow'): st[0], st[1] = tgt[0], tgt[1]; vel[0] = vel[1] = 0   # locked follow on x/y (fast movers)
            s.track[i] = st
    def _cue(s, t):
        cur = s.cues[0]
        for c in s.cues:
            if c[0] <= t + 1e-9: cur = c
        return cur
    def _tgt(s, cue, t):
        d = cue[1]; v = lambda key, dflt: (d[key](t) if callable(d.get(key)) else d.get(key, dflt))
        return np.array([v('x', 0.0), v('y', 0.0), v('z', 1.0), v('rot', 0.0)], float)
    def __call__(s, t):
        i = t * s.fps; i0 = int(min(max(i, 0), len(s.track) - 2)); f = i - i0
        x, y, z, r = s.track[i0] * (1 - f) + s.track[i0 + 1] * f
        return View(float(x), float(y), float(z), float(r))

def apply_rot(im, rot):
    """small camera roll without black corners (slight over-zoom)."""
    if abs(rot) < 0.05: return im
    z = 1.0 + abs(math.sin(math.radians(rot))) * 0.9
    big = im.resize((int(W * z), int(H * z)), Image.BICUBIC).rotate(rot, resample=Image.BICUBIC)
    ox, oy = (big.width - W) // 2, (big.height - H) // 2
    return big.crop((ox, oy, ox + W, oy + H))

# ---------------- render: 2 s segments in parallel, cached ----------------
_FR = [None]
def _seg(args):
    i, f0, f1, path = args; fn = _FR[0]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-g', str(FPS), path], stdin=subprocess.PIPE)
    for k in range(f0, f1): p.stdin.write(fn(k / FPS).convert('RGB').tobytes())
    p.stdin.close(); p.wait(); return i
def render(frame_fn, END, out, name, only=None, seg=2.0, jobs=None):
    import multiprocessing as mp
    d = '/tmp/segs/' + name; os.makedirs(d, exist_ok=True)
    nf = int(round(END * FPS)); sf = int(seg * FPS); n = (nf + sf - 1) // sf
    paths = [os.path.join(d, 'seg_%03d.mp4' % i) for i in range(n)]
    todo = list(range(n)) if only is None else [i for i in range(n) if not os.path.exists(paths[i]) or any(a < (i + 1) * seg and b > i * seg for a, b in only)]
    work = [(i, i * sf, min(nf, (i + 1) * sf), paths[i]) for i in todo]; _FR[0] = frame_fn
    jobs = jobs or os.cpu_count() or 2
    print('rendering %d of %d segments on %d cores' % (len(work), n, jobs), flush=True)
    with mp.get_context('fork').Pool(jobs) as pool:
        for _ in pool.imap_unordered(_seg, work): pass
    with open(os.path.join(d, 'list.txt'), 'w') as f: f.writelines("file '%s'\n" % q for q in paths)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(d, 'list.txt'), '-c', 'copy', out], check=True)
    print('ok', out)

# ---------------- sound: real recordings only ----------------
from scipy.io import wavfile
SR = 48000; LIB = '/home/claude/sfx48/'; _SC = {}
def snd(name, a=0.0, d=None):
    if name not in _SC:
        sr, x = wavfile.read(LIB + name + '.wav'); x = x.astype(np.float32)
        if x.ndim > 1: x = x.mean(1)
        x /= max(1e-6, np.abs(x).max()); _SC[name] = x
    x = _SC[name]; i0 = int(a * SR); x = x[i0:] if d is None else x[i0:i0 + int(d * SR)]
    n = min(len(x), int(0.02 * SR)); x = x.copy()
    if n: x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    return x
def mix_sfx(events, END, path):
    buf = np.zeros(int((END + 2) * SR), np.float32)
    for ev in events:
        t, what, g = ev[:3]
        s = what() if callable(what) else (snd(what) if isinstance(what, str) else snd(*what))
        i = max(0, int(t * SR)); j = min(len(buf), i + len(s)); buf[i:j] += s[:j - i] * g
    buf = buf[:int(END * SR)]; buf /= max(1.0, np.abs(buf).max() / 0.89)
    wavfile.write(path, SR, (buf * 32767).astype(np.int16))

def sheet(frame_fn, ts, path, w=216):
    h = int(w * H / W); cols = min(9, len(ts)); rows = (len(ts) + cols - 1) // cols
    out = Image.new('RGB', (cols * w, rows * (h + 24)), (0, 0, 0)); d = ImageDraw.Draw(out)
    for k, t in enumerate(ts):
        t = float(t); im = frame_fn(t).convert('RGB').resize((w, h)); x, y = (k % cols) * w, (k // cols) * (h + 24)
        out.paste(im, (x, y + 24)); d.text((x + 4, y + 2), '%.2f' % t, fill=(255, 255, 0), font=F(18))
    out.save(path)
