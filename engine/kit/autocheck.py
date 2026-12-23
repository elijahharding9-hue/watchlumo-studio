"""Automatic pre-send check for a WatchLumo video module (catches what the reviewers kept catching).

    python3 autocheck.py t27                       # check every 0.25 s
    python3 autocheck.py t27 --mp4 "/home/claude/Already In 2027.mp4"   # also run the freeze check on the render

Reports, as time ranges:
  CAPTION   the caption box covers a face or a party hat
  LABEL     a label / pill / pop text covers a face
  EDGE      a face is partly cut off by the frame edge (camera not whipping)
  FACELESS  (info only) more than 5 s with no face; fine for graphic stretches the owner likes, but keep them moving
  SAFE      a label sits where the YouTube/TikTok buttons and title cover it (right column, bottom 22%)
  SMALL     label text too small to read on a phone
  BADFACE   a character drawn with an expression the rig can't draw (blank face)
  POSE      a character holds the same pose + expression for more than 3.5 s
  LOOP      the last frame does not match frame 1
  HOLD      picture nearly frozen for 2 s or more (with --mp4)
Exit code 1 when anything is found.
"""
import sys, os, importlib, subprocess, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
args = sys.argv[1:]; MOD = args[0]; STEP = .25; MP4 = None
if "--step" in args: STEP = float(args[args.index("--step") + 1])
if "--mp4" in args: MP4 = args[args.index("--mp4") + 1]
sys.argv = [MOD]
M = importlib.import_module(MOD)
import y3026
from acting import FACE, HEAD
cairo = y3026.cairo
W, H = 1080, 1920
REC = {"faces": [], "labels": [], "caption": None, "hats": [], "badface": []}

def _dev_box(c, x0, y0, x1, y1):
    pts = [c.user_to_device(x, y) for x, y in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]; return (min(xs), min(ys), max(xs), max(ys))

ORIG_A = y3026.A_
def A_rec(c, kind, st, x, fy, sc, lt, exp, *a, **kw):
    r = ORIG_A(c, kind, st, x, fy, sc, lt, exp, *a, **kw)
    pose = a[0] if a else kw.get("pose"); seed = a[1] if len(a) > 1 else kw.get("seed", 0)
    view = a[2] if len(a) > 2 else kw.get("view", "front"); mul = a[3] if len(a) > 3 else kw.get("mul")
    if view in ("front", "3q") and exp not in ("idle", "happy", "unsure", "smug", "shocked", "tired", "sad", "angry", "scared", "sleep"): REC["badface"].append((kind, exp))
    if view in ("front", "3q") and mul is None and kind in FACE:
        ft, fb, hw = FACE[kind]; ht = HEAD[kind]
        face = _dev_box(c, x - hw * sc, fy - ft * sc, x + hw * sc, fy - fb * sc); hat = _dev_box(c, x - hw * sc, fy - (ht + 10) * sc, x + hw * sc, fy - ft * sc)   # hair / top of head
        key = (kind, seed, str(st.get("top")), str(st.get("skin")))
        REC["faces"].append(dict(kind=kind, key=key, pose=repr(pose) + "|" + str(exp), face=face, hat=hat))
    return r
for m in list(sys.modules.values()):
    try:
        if getattr(m, "A_", None) is ORIG_A: setattr(m, "A_", A_rec)
    except Exception: pass

def _scratch_bbox(fn, c, *a, **kw):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); k = cairo.Context(s); k.set_matrix(c.get_matrix())
    try: fn(k, *a, **kw)
    except Exception: return None
    s.flush(); al = np.ndarray((H, W, 4), np.uint8, buffer=s.get_data())[:, :, 3]
    ys, xs = np.where(al[::4, ::4] > 40)
    if len(xs) == 0: return None
    return (xs.min() * 4, ys.min() * 4, xs.max() * 4 + 4, ys.max() * 4 + 4)

def wrap_label(modobj, name):
    f = getattr(modobj, name, None)
    if not callable(f) or getattr(f, "_wrapped", False): return
    def g(c, *a, **kw):
        b = _scratch_bbox(f, c, *a, **kw)
        if b: REC["labels"].append((name, b))
        return f(c, *a, **kw)
    g._wrapped = True; setattr(modobj, name, g)
for m in list(sys.modules.values()):
    for nm in ("pill", "tag", "pop_text", "draw_bubs"):
        try:
            if getattr(m, "__name__", "") in (MOD, "earth", "readaloud", "y3026") and hasattr(m, nm): wrap_label(m, nm)
        except Exception: pass
def wrap_hat(modobj, name):
    f = getattr(modobj, name, None)
    if not callable(f) or getattr(f, "_wrapped", False): return
    def g(c, *a, **kw):
        b = _scratch_bbox(f, c, *a, **kw)
        if b: REC["hats"].append(b)
        return f(c, *a, **kw)
    g._wrapped = True; setattr(modobj, name, g)
import acting
for m in (M, acting):
    for nm in ("hat", "party_hat"): wrap_hat(m, nm)
if hasattr(M, "kid_face"):
    _kf = M.kid_face
    def kid_face_rec(c, x, y, r, *a, **kw):
        REC["faces"].append(dict(kind="inset", key=("inset",), pose="inset", face=_dev_box(c, x - r, y - r, x + r, y + r), hat=None)); return _kf(c, x, y, r, *a, **kw)
    M.kid_face = kid_face_rec
if hasattr(M, "caption"):
    _cap = M.caption
    def caption_rec(c, t):
        REC["caption"] = _scratch_bbox(_cap, c, t); return _cap(c, t)
    M.caption = caption_rec

def inter(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1]); return max(0, w) * max(0, h)
def area(a): return max(1e-6, (a[2] - a[0]) * (a[3] - a[1]))
def in_ui(t): return any(p <= t <= q for p, q in getattr(M, "UIS", ()))
def whipping(t):
    if not hasattr(M, "CAM"): return False
    a, b = M.CAM(max(0, t - 1 / 30)), M.CAM(t); return abs(b.x - a.x) * b.z > 25 or abs(b.z - a.z) > .02
def moving(t):                                                               # pans / pushes: faces entering and leaving the frame is fine
    if not hasattr(M, "CAM"): return False
    a, b = M.CAM(max(0, t - 1 / 30)), M.CAM(t); return abs(b.x - a.x) * b.z > 4 or abs(b.z - a.z) > .004

def check_frame(i):
    t = i / 30; REC["faces"] = []; REC["labels"] = []; REC["caption"] = None; REC["hats"] = []; REC["badface"] = []
    M.frame(i); out = []; seen = []; ui = in_ui(t); wh = whipping(t); mv = moving(t)
    for f in REC["faces"]:
        fb = f["face"]; vis = inter(fb, (0, 0, W, H)) / area(fb); big = (fb[3] - fb[1]) > 50
        if ui and f["kind"] != "inset": continue
        if vis > .6 and big: seen.append((f["key"], f["pose"]))
        if wh: continue
        if .12 < vis < .8 and big and not wh and not mv and f["kind"] != "inset": out.append(("EDGE", "%s face cut by the %s edge" % (f["kind"], "left" if fb[0] < 0 else "right" if fb[2] > W else "top" if fb[1] < 0 else "bottom")))
        cap = REC["caption"]
        if cap and vis > .3:
            if inter(cap, fb) / area(fb) > .08: out.append(("CAPTION", "caption box over a %s face" % f["kind"]))
            elif f["hat"] and inter(cap, f["hat"]) / area(f["hat"]) > .2: out.append(("CAPTION", "caption box over a %s's hair / head top" % f["kind"]))
        for nm, lb in REC["labels"]:
            if vis > .3 and inter(lb, fb) / area(fb) > .10: out.append(("LABEL", "%s over a %s face" % (nm, f["kind"])))
    if not wh:
        for nm, lb in REC["labels"]:
            if nm == "draw_bubs": continue
            cx_, cy_ = (lb[0] + lb[2]) / 2, (lb[1] + lb[3]) / 2; hh = lb[3] - lb[1]
            if inter(lb, (0, 0, W, H)) / area(lb) < .5: continue
            if cy_ > 1500 or (lb[2] > 960 and 820 < cy_ < 1750): out.append(("SAFE", "%s at y=%d x=%d sits under the app's buttons/title (keep labels x<930, y<1480)" % (nm, cy_, cx_)))
            if hh < 46: out.append(("SMALL", "%s text only %d px tall (min ~46)" % (nm, hh)))
    for kind, e in set(REC["badface"]): out.append(("BADFACE", "%s drawn with expression '%s' = BLANK FACE (use acting.fix_exp)" % (kind, e)))
    cap = REC["caption"]
    if cap and not ui and not wh:
        for hb in REC["hats"]:
            if inter(hb, (0, 0, W, H)) / area(hb) > .5 and inter(cap, hb) / area(hb) > .25: out.append(("CAPTION", "caption box over a party hat")); break
    return t, out, seen, ui

def ranges(hits, step):
    res = {}
    for t, typ, msg in hits: res.setdefault((typ, msg), []).append(t)
    lines = []
    for (typ, msg), ts in res.items():
        ts.sort(); a = b = ts[0]
        for x in ts[1:] + [None]:
            if x is not None and x - b <= step + 1e-6: b = x; continue
            lines.append((a, "%-8s %5.2f-%5.2fs  %s" % (typ, a, b + step, msg)))
            if x is not None: a = b = x
    return [l for _, l in sorted(lines)]

if __name__ == "__main__":
    END = M.END; nf = int(END * 30); idx = list(range(0, nf, max(1, int(STEP * 30))))
    from multiprocessing import Pool
    with Pool(2) as p: results = p.map(check_frame, idx, chunksize=4)
    hits = []
    for t, out, seen, ui in results:
        for typ, msg in set(out): hits.append((t, typ, msg))
    lastface = 0.0                                                         # faceless stretches
    for t, out, seen, ui in results:
        if seen:
            if t - lastface > 5.0: hits.append((lastface, "FACELESS", "no face on screen %.1f-%.1fs (%.1f s): cut to a reaction" % (lastface, t, t - lastface)))
            lastface = t
    if END - lastface > 5.0: hits.append((lastface, "FACELESS", "no face on screen %.1f-%.1fs" % (lastface, END)))
    held = {}                                                              # same pose too long
    for t, out, seen, ui in results:
        now = dict(seen)
        for k, (p0, t0, tl) in list(held.items()):
            if k not in now or now[k] != p0 or t - tl > STEP * 2.5:
                if tl - t0 > 3.5: hits.append((t0, "POSE", "%s holds one pose %.1f-%.1fs (%.1f s): give them a new action" % (k[0], t0, tl, tl - t0)))
                del held[k]
        for k, p in now.items():
            if k == ("inset",): continue
            if k in held: held[k] = (held[k][0], held[k][1], t)
            else: held[k] = (p, t, t)
    for k, (p0, t0, tl) in held.items():
        if tl - t0 > 3.5: hits.append((t0, "POSE", "%s holds one pose %.1f-%.1fs (%.1f s)" % (k[0], t0, tl, tl - t0)))
    a = M.frame(0)[::8, ::8, :3].astype(int); b = M.frame(nf - 1)[::8, ::8, :3].astype(int); d = np.abs(a - b).mean()
    if d > 8: hits.append((END, "LOOP", "last frame differs from frame 1 (mean diff %.1f)" % d))
    lines = ranges([h for h in hits if h[1] not in ("FACELESS", "POSE", "LOOP")], STEP) + ["%-8s %s" % (h[1], h[2]) for h in sorted(hits) if h[1] in ("FACELESS", "POSE", "LOOP")]
    if MP4:
        hc = next((q for q in ("/home/claude/tools/holdcheck.py", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "holdcheck.py")) if os.path.exists(q)), None)
        r = subprocess.run([sys.executable, hc, MP4, "6"], capture_output=True, text=True).stdout if hc else ""
        for ln in r.splitlines():
            if "-" in ln and "s" in ln and ln.strip()[:1].isdigit(): lines.append("HOLD     %s  picture nearly frozen" % ln.strip())
    info = [l for l in lines if l.startswith("FACELESS")]; lines = [l for l in lines if not l.startswith("FACELESS")]
    print("AUTOCHECK %s: %d issue line(s)" % (MOD, len(lines)))
    for l in lines: print("  " + l)
    for l in info: print("  (info) " + l)
    sys.exit(1 if lines else 0)
