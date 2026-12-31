"""Sound bed for the Wolf Moon pair: night ambience, whoosh on every cut, pop on labels, dings on the big reveals."""
import sys, os, json, numpy as np, soundfile as sf
os.environ.setdefault("VAR", "T")
sys.argv = [sys.argv[0], "segs"] if len(sys.argv) < 2 else sys.argv
import wolf as Wf
sr = 48000; n = int((Wf.END + .3) * sr); out = np.zeros(n, np.float32)
def snd(name):
    a, r = sf.read(f"/home/claude/sfx48/{name}.wav", dtype="float32"); a = a.mean(1) if a.ndim > 1 else a; return a / (np.abs(a).max() + 1e-6)
def put(a, t, g):
    s0 = max(0, int(t * sr)); e = min(n, s0 + len(a)); out[s0:e] += a[:e - s0] * g
amb = snd("ambience - woods near suburbs"); amb = np.tile(amb, n // len(amb) + 2)[:n]; out += amb * .2
wh = snd("swoosh 1")
for s in Wf.SEG[1:]: put(wh, s[0] - .12, .5)
d1, d2 = snd("ding 1"), snd("ding 2")
T = Wf.T
for t0, a, g in ((T("lamp", after=Wf.tItll), d1, .45), (T("covers"), d2, .5), (T("wolf"), d1, .45), (T("twenty", after=Wf.tIts11), d2, .35),
                 (T("seven", after=T("around")), d2, .35), (T("fifteen"), d2, .35), (T("telescope"), d1, .3), (T("hides", after=Wf.tWhile), d2, .45)):
    put(a, t0, g)
sf.write(f"/tmp/wolf{os.environ['VAR']}_fx.wav", out, sr); print("fx ok", round(len(out) / sr, 2))
