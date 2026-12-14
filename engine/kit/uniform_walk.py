import sys, subprocess; sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from side import draw
from styles import hexc, STYLES
from wardrobe import ROLES, KID_ROLES, dress_as, random_casual
from man import MAN
from woman import MOM
cast = []
for i, role in enumerate(ROLES):
    body, base = (("man", MAN), ("woman", MOM))[i % 2]
    cast.append((role, body, dress_as(random_casual(body, seed=900 + i, base=base), role, body)))
kb = dict(STYLES["A  Bold cartoon"])
cast.append(("school uniform", "kid", dress_as(random_casual("kid", seed=77, base=kb), "school uniform", "kid")))
CW, RH, SC, COLS = 300, 360, 0.32, 9
rows = (len(cast) + COLS - 1) // COLS
W, H = CW * COLS, RH * rows
def frame(t, mode="walk"):
    o = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(o); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
    for i, (lab, body, st) in enumerate(cast):
        r, k = divmod(i, COLS); gy = (r + 1) * RH - 40
        c.set_source_rgb(*hexc("#c9c3b8")); c.rectangle(k * CW, gy - 2, CW, 10); c.fill()
        c.save(); c.translate(k * CW + CW * 0.45, gy); c.scale(SC, SC); c.translate(0, -1250); draw(c, body, st, 0, t + i * 0.11, mode); c.restore()
        c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(20)
        e = c.text_extents(lab.title()); c.move_to(k * CW + CW / 2 - e[2] / 2, gy + 32); c.show_text(lab.title())
    return o
if __name__ == "__main__":
    frame(1.0).write_to_png("/tmp/uw.png")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "/home/claude/Uniforms Walking.mp4"], stdin=subprocess.PIPE)
    for f in range(120):
        o = frame(f / 30); o.flush(); p.stdin.write(bytes(o.get_data()))
    p.stdin.close(); p.wait()
