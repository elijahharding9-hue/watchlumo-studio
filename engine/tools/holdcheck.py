"""Hold check: flags stretches where the picture barely changes (same framing, nobody doing anything).
usage: python3 holdcheck.py video.mp4 [thresh]   -> prints per-second change scores and flagged holds"""
import sys, subprocess, numpy as np
path = sys.argv[1]; th = float(sys.argv[2]) if len(sys.argv) > 2 else 6.0
fps = 4; w, h = 72, 128
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={fps},scale={w}:{h},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
# exclude the caption band (y 374-506 of 1920) so changing captions don't count as "something happening"
F[:, int(360 / 1920 * h):int(520 / 1920 * h), :] = 0
lag = int(1.0 * fps)
d = [np.abs(F[i + lag] - F[i]).mean() for i in range(len(F) - lag)]
print("t   change(over 1s)")
for i in range(0, len(d), fps // 2): print(f"{i / fps:5.1f} {d[i]:6.1f} {'#' * int(d[i])}")
run = []; flag = []
for i, v in enumerate(d):
    if v < th: run.append(i)
    else:
        if len(run) / fps >= 1.0: flag.append((run[0] / fps, (run[-1] + lag) / fps))
        run = []
if len(run) / fps >= 1.0: flag.append((run[0] / fps, (run[-1] + lag) / fps))
print("\nHOLDS (picture nearly frozen >= 2s):" if flag else "\nno holds found")
for a, b in flag: print(f"  {a:5.1f} - {b:5.1f}s")
