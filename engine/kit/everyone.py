"""Everyone in the kit walking (or running) in one grid video."""
import sys, subprocess; sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from side import draw
from styles import hexc
from lineup import KIDS
from women_lineup import WOMEN
from men_lineup import MEN
from old_lineup import GRAN, GRAMP
from young import KIDS as YK
import animals as an

ROWS = [
    [(l, "kid", s) for l, s in KIDS],
    [(l, "woman", s) for l, s in WOMEN],
    [(l, "man", s) for l, s in MEN],
    [("Grandma", "woman", GRAN), ("Grandad", "man", GRAMP)] + [(l, "young", s) for l, s in YK],
    [(l, "pet", (fn, s)) for l, fn, s in an.PETS],
]
CW, RH, SC = 300, 330, 0.31
W, H = CW * 6, RH * len(ROWS)

def frame(t, mode):
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(out)
    c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
    an.GAIT.update(t=t, mode=mode)
    for r, row in enumerate(ROWS):
        gy = (r + 1) * RH - 26
        c.set_source_rgb(*hexc("#c9c3b8")); c.rectangle(0, gy - 4, W, 14); c.fill()
        for i, (lab, body, st) in enumerate(row):
            x = i * CW + CW * 0.45 + (CW * 0.5 if r == 4 else 0) * (i * 0.0)
            c.save()
            if body == "pet":
                fn, s = st
                c.translate(i * CW * 1.5 + CW * 0.55, gy); c.scale(SC * 1.25, SC * 1.25); c.translate(-300, -600)
                fn(c, s, (300, 600))
            else:
                c.translate(x, gy); c.scale(SC, SC); c.translate(0, -1250)
                draw(c, body, st, 0, t + i * 0.17 + r * 0.05, mode, ground=1250)
            c.restore()
    return out

if __name__ == "__main__":
    for mode, dur in (("walk", 4.0), ("run", 3.0)):
        path = f"/home/claude/Everyone {mode.title()}ing.mp4".replace("Runing", "Running").replace("Walking", "Walking")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
        for f in range(int(dur * 30)):
            o = frame(f / 30, mode); o.flush(); p.stdin.write(bytes(o.get_data()))
        p.stdin.close(); p.wait()
    frame(1.0, "walk").write_to_png("/tmp/ev_walk.png"); frame(1.0, "run").write_to_png("/tmp/ev_run.png")
