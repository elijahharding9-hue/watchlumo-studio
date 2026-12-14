import sys, subprocess, math
sys.path.insert(0, "/home/claude/kit")
import numpy as np, cairocffi as cairo, cv2
from bro import W, H, ME, MUM, label, zoomto
from tenx import drive, parcel
from anim import actor, shadow
from fx import *
END = 10.0
KID = [(0.0, dict(exp="unsure", pose=dict(L=(30, 128, False), R=(30, 128, False)))),
       (1.6, dict(exp="shocked", pose=dict(L=(130, 175, False), R=(130, 175, False)), jump=190)),
       (2.9, dict(exp="happy", pose=dict(L=(150, 165, False), R=(150, 165, False)), hop=40, wave=14)),
       (5.6, dict(exp="scared", pose=dict(L=(100, 155, False), R=(100, 155, False)), shake=5)),
       (8.0, dict(exp="happy", pose=dict(L=(150, 165, False), R=(150, 165, False)), hop=30))]
MOMT = [(0.0, dict(exp="angry", pose=dict(L=(42, -55, False), R=(42, -55, False)))), (6.4, dict(exp="angry", pose=dict(R=(100, 110, False), L=(42, -55, False)), lean=3)),
        (8.0, dict(exp="happy", pose=dict(L=(130, 175, False), R=(130, 175, False)), hop=25))]
LBL = [(0.0, "REACTION ICONS", "ICONS"), (1.6, "IMPACT + SPEED LINES", "IMPACT"), (2.9, "DUST + CONFETTI", "CONFETTI"),
       (4.4, "SPARKLES + IDEAS", "SPARKLES"), (5.6, "ANGER + SWEAT", "SWEAT"), (8.0, "HEARTS + FLASH", "HEARTS")]
def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    sx, sy = shake_offset(t, 1.6, 0.45, 22)
    c.save(); c.translate(sx, sy); zoomto(c, 1.2, 540, 1120); drive(c)
    if 1.6 <= t < 2.9: speedlines(c, W, H, t, 420, 1400, 0.42)
    if t < 1.6:
        pop_in(c, 760, 1830, (t - 0.2) / 0.6, lambda cc: parcel(cc, 0, 0, 300, 260, 1.0, "10x"))
        sparkles(c, 760, 1650, t, 6, 180, 1.0)
    else:
        burst(c, 760, 1700, (t - 1.6) / 0.6, 260, "#ffd23f")
    shadow(c, 420, 1880, 150)
    actor(c, "kid", ME, 420, 1880, 0.95, KID, t)
    dust(c, 420, 1880, (t - 2.45) / 0.7)
    if t >= 5.6:
        mx = 1300 - 500 * min(1, (t - 5.6) / 0.5)
        shadow(c, mx, 1880, 140); actor(c, "mom", MUM, mx, 1880, 0.9, MOMT, t, seed=1.7)
        react(c, mx, 1880 - 900 * 0.9 - 60, "anger", ((t - 5.9) / 2.0) if t < 8.0 else 0, 1.0)
    hx = 420; hy = 1880 - 720 * 0.95 - 70
    react(c, hx, hy, "?", t / 1.5 if t < 1.5 else 0)
    react(c, hx, hy - 40, "!", (t - 1.6) / 1.2 if 1.6 <= t < 2.8 else 0)
    react(c, hx + 120, hy + 120, "sweat", (t - 5.8) / 2.1 if 5.8 <= t < 7.9 else 0, 0.9)
    react(c, hx, hy - 20, "idea", (t - 4.4) / 1.2 if 4.4 <= t < 5.6 else 0)
    if 4.4 <= t < 5.6: sparkles(c, 420, 1500, t, 8, 300, 1.2, seed=9)
    if t >= 8.0: hearts_float(c, 650, 1300, t)
    c.restore()
    confetti(c, W, H, t, 2.9) if t < 5.6 else None
    flash(c, W, H, (t - 1.6) / 0.25); flash(c, W, H, (t - 8.0) / 0.3, (1, 0.85, 0.9))
    lt, w_, kw = [l for l in LBL if l[0] <= t][-1]; label(c, w_, kw, (t - lt) / 0.25 if lt > 0 else 1.0)
    s.flush(); return np.ndarray((H, W, 4), np.uint8, buffer=s.get_data()).copy()
tiles = [cv2.resize(frame(t)[:, :, :3], (216, 384)) for t in (0.9, 1.75, 2.2, 3.4, 4.9, 6.6, 8.6)]
cv2.imwrite("/tmp/fx_sheet.png", np.hstack(tiles))
if len(sys.argv) > 1:
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "/home/claude/Effects Test.mp4"], stdin=subprocess.PIPE)
    for f in range(int(END * 30)): p.stdin.write(frame(f / 30).tobytes())
    p.stdin.close(); p.wait()
