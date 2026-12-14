import sys, subprocess, math
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cairocffi as cairo, cv2
from bro import W, H, ME, bedroom, label, zoomto
from anim import actor, shadow
TRACK = [
    (0.0, dict(exp="idle")),
    (1.6, dict(exp="shocked", pose=dict(L=(130, 175, False), R=(130, 175, False)), jump=170)),
    (2.7, dict(exp="happy", pose=dict(L=(150, 165, False), R=(150, 165, False)), hop=45, wave=14)),
    (4.2, dict(exp="smug", pose=dict(R=(95, 90, False), L=(42, -55, False)), lean=-4)),
    (5.4, dict(exp="scared", pose=dict(L=(100, 155, False), R=(100, 155, False)), shake=7)),
    (6.6, dict(exp="unsure", pose=dict(L=(30, 128, False), R=(30, 128, False)))),
]
LBL = [(0.0, "IDLE: BREATHING + BLINK", "BLINK"), (1.6, "SHOCKED JUMP", "JUMP"), (2.7, "HAPPY BOUNCE", "BOUNCE"),
       (4.2, "POINT + LEAN", "LEAN"), (5.4, "SCARED SHAKE", "SHAKE"), (6.6, "SHRUG", "SHRUG")]
END = 8.0
def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.save(); zoomto(c, 1.35, 540, 1205); bedroom(c, poster=True)
    shadow(c, 540, 1840, 170); actor(c, "kid", ME, 540, 1840, 1.0, TRACK, t); c.restore()
    lt, w_, kw = [l for l in LBL if l[0] <= t][-1]; label(c, w_, kw, (t - lt) / 0.25 if lt > 0 else 1.0)
    s.flush(); return np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "/home/claude/Movement Test.mp4"], stdin=subprocess.PIPE)
for f in range(int(END * 30)): p.stdin.write(frame(f / 30).tobytes())
p.stdin.close(); p.wait()
tiles = [cv2.resize(frame(t)[:, :, :3], (216, 384)) for t in (0.5, 1.95, 2.45, 3.1, 4.5, 5.6, 7.0)]
cv2.imwrite("/tmp/anim_sheet.png", np.hstack(tiles))
