"""motion_check.py
PLACES (owner feedback test, 23 Dec): first versions the owner rejected had an opening place of 5.5-6.8 s ("the start is just the same scene for 5 seconds") or an 18 s place ("watched not even 10 seconds"); his approved rebuilds were <= 4.8 s and <= 7 s. Longest place vs hold: rho -0.45 (n=14).
 <video.mp4>  - measured pacing check (trained 23 Dec 2026 on 14 posted Shorts).
Hold (avg view %, adjusted for length and stayed) rose with: motion in the first 3 s (rho +0.66, bootstrap 99% > 0),
overall motion (+0.50), brightness (+0.42); fell with the longest near-still stretch (-0.40).
Channel's best-hold videos: first-3 s motion 5-19, median motion 3-6, longest still <= 1.7 s, brightness 135-195."""
import sys, subprocess, numpy as np, cv2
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
# places: a "place" lasts while the colour mix stays close to the frame that opened it
raw4 = subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-vf", "fps=4,scale=90:160", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"])
f4 = np.frombuffer(raw4, np.uint8).reshape(-1, 160, 90, 3); H = []
for f in f4:
    h = cv2.calcHist([cv2.cvtColor(f, cv2.COLOR_BGR2HSV)], [0, 1], None, [18, 8], [0, 180, 0, 256]); cv2.normalize(h, h); H.append(h)
st = [0]; anc = H[0]
for i in range(1, len(H)):
    if cv2.compareHist(anc, H[i], cv2.HISTCMP_BHATTACHARYYA) > 0.35: st.append(i); anc = H[i]
segs = [(st[k] / 4, (st[k + 1] if k + 1 < len(st) else len(H)) / 4) for k in range(len(st))]
opening = segs[0][1]; longest = max(segs, key=lambda s: s[1] - s[0])
print(f"places {len(segs)} | opening place {opening:.1f}s (owner complaints came at > 5 s) | longest place {longest[1]-longest[0]:.1f}s at {longest[0]:.1f}-{longest[1]:.1f}s (soft limit 10 s)")
flags = [n for n, bad in (("OPENING_SAME_PLACE", opening > 5), ("LONG_PLACE(soft: fine if one idea + motion inside)", longest[1] - longest[0] > 10), ("FIRST3_SLOW", f3 < 5), ("LOW_MOTION", mot < 3), ("LONG_STILL", best / 10 > 1.7), ("DARK(soft: weak evidence, space videos are dark by nature)", br < 100)) if bad]
print("FLAGS:", ", ".join(flags) if flags else "none")
# per-second motion so you can see the dead spots
import signal; signal.signal(signal.SIGPIPE, signal.SIG_DFL)
print("per-second motion:", " ".join(f"{d[i:i+10].mean():.0f}" for i in range(0, len(d), 10)))
