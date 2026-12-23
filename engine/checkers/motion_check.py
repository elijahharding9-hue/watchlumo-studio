"""motion_check.py <video.mp4>  - measured pacing check (trained 23 Dec 2026 on 14 posted Shorts).
Hold (avg view %, adjusted for length and stayed) rose with: motion in the first 3 s (rho +0.66, bootstrap 99% > 0),
overall motion (+0.50), brightness (+0.42); fell with the longest near-still stretch (-0.40).
Channel's best-hold videos: first-3 s motion 5-19, median motion 3-6, longest still <= 1.7 s, brightness 135-195."""
import sys, subprocess, numpy as np
p = sys.argv[1]
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-vf", "fps=10,scale=90:160,format=gray", "-f", "rawvideo", "-"])
fr = np.frombuffer(raw, np.uint8).reshape(-1, 160, 90).astype(np.int16)
d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
run = best = bstart = start = 0
for i, x in enumerate(d):
    if x < 1.0:
        if run == 0: start = i
        run += 1
        if run > best: best, bstart = run, start
    else: run = 0
f3, mot, br = d[:30].mean(), np.median(d), fr.mean()
print(f"length {dur:.1f}s | first-3s motion {f3:.1f} (aim >= 5) | median motion {mot:.2f} (aim >= 3) | longest near-still {best/10:.1f}s at {bstart/10:.1f}s (aim <= 1.7) | brightness {br:.0f} (aim >= 130) | cuts/10s {(d>28).sum()/dur*10:.1f}")
flags = [n for n, bad in (("FIRST3_SLOW", f3 < 5), ("LOW_MOTION", mot < 3), ("LONG_STILL", best / 10 > 1.7), ("DARK(soft: weak evidence, space videos are dark by nature)", br < 100)) if bad]
print("FLAGS:", ", ".join(flags) if flags else "none")
# per-second motion so you can see the dead spots
import signal; signal.signal(signal.SIGPIPE, signal.SIG_DFL)
print("per-second motion:", " ".join(f"{d[i:i+10].mean():.0f}" for i in range(0, len(d), 10)))
