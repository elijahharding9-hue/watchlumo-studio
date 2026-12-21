"""Shared runner for the flat-style videos: run.go(module globals). Auto captions (short phrases, split at punctuation)."""
import sys, json, subprocess, numpy as np, cv2
import moonv as M, longnight as N
from bro import W, H
def caps(words, start, mx=4, chars=20):
    """Phrases of up to mx words, always broken after . , ? ! or a pause."""
    out, a = [], start
    for i in range(start, len(words)):
        if i + 1 < len(words) and words[i + 1][0] == "": continue
        w = words[i][0] or words[i - 1][0] or words[i - 2][0]; s = " ".join(x[0] for x in words[a:i + 1]); last = i == len(words) - 1
        nxt = len(s) + 1 + len(words[i + 1][0]) if not last else 0
        if last or w.rstrip("\"")[-1:] in ".,?!" or words[i + 1][1] - words[i][2] > .16 or i - a + 1 >= mx or nxt > chars: out.append((a, i)); a = i + 1
    i = 1
    while i < len(out):                                   # glue a lonely middle word to the phrase before it
        (a, b), (c, d) = out[i - 1], out[i]
        if c == d and words[b][0].rstrip("\"")[-1:] not in ".,?!" and len(" ".join(x[0] for x in words[a:d + 1])) <= chars + 6: out[i - 1:i + 1] = [(a, d)]
        else: i += 1
    return out
def setup(g):
    N.WORDS, N.CAP, N.SKIP, N.END = g["WORDS"], g["CAP"], g["SKIP"], g["END"]
    M.WORDS, M.CAP, M.SHOTS, M.END, M.title, M.caption = g["WORDS"], g["CAP"], g["SHOTS"], g["END"], g["title"], N.caption
def go(g):
    setup(g); a = sys.argv; OUT, END, SHOTS, FPS = g["OUT"], g["END"], g["SHOTS"], 30; frame = M.frame
    if a[1] == "caps": print([" ".join(w[0] for w in g["WORDS"][x:y + 1]) + f" <{x}>" for x, y in g["CAP"]]); return
    if a[1] == "sfx":
        from bro import whoosh, pop, ding, thud, place, SR, write_wav
        np.random.seed(7); buf = np.zeros(int((END + 1) * SR))
        for t0, *_ in SHOTS[1:]: place(buf, t0 - .12, whoosh(.35), .10)
        for k, snd, v in (("pop", pop(), .28), ("ding", ding(1320, .8), .22), ("thud", thud(), .48)):
            for tb in g["FX"].get(k, ()): place(buf, tb, snd, v)
        write_wav(a[2], buf[:int(END * SR)]); return
    if a[1] == "sheet":
        tiles = []
        for j, (t0, *_) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END
            for tt in ((0 if j == 0 else t0 + .4), t0 + (t1 - t0) * .9): im = cv2.resize(frame(int(tt * FPS))[:, :, :3], (297, 528), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{j+1} {tt:.1f}s", (8, 518), 0, .7, (0, 0, 255), 2); tiles.append(im)
        while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
        R = [np.hstack(tiles[r:r + 8]) for r in range(0, len(tiles), 8)]
        for n in range(0, len(R), 2): cv2.imwrite(a[2].replace(".png", f"_{n//2}.png"), np.vstack(R[n:n + 2]))
        return
    if a[1] == "thumb": cv2.imwrite(a[2], frame(g.get("THUMB", 8))[:, :, :3], [cv2.IMWRITE_JPEG_QUALITY, 93]); return
    if a[1] == "still":
        cv2.imwrite(OUT + "/stills.png", np.hstack([cv2.resize(frame(int(float(x) * FPS))[:, :, :3], (432, 768), interpolation=cv2.INTER_AREA) for x in a[2:]])); return
    f0, f1, out = int(a[1]), int(a[2]), a[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()

# side.py does `from run import run_leg` (the old side-view run cycle in kit/run.py): expose it here too,
# because the flat videos alias `run` to this module.
import importlib.util as _ilu
_sp = _ilu.spec_from_file_location("kit_run_cycle", "/home/claude/kit/run.py"); _m = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_m)
run_leg = _m.run_leg
