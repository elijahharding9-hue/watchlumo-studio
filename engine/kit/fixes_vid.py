import sys, subprocess; sys.path.insert(0, "/home/claude/kit")
import cairocffi as cairo
from side import draw
from baby import baby_crawl, BABIES
from old_lineup import GRAN, GRAMP
from styles import hexc
W, H = 1280, 760
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "/home/claude/Old Hurry and Baby Crawl.mp4"], stdin=subprocess.PIPE)
for f in range(120):
    t = f / 30
    o = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(o); c.set_source_rgb(*hexc("#7fd3ff")); c.paint()
    c.set_source_rgb(*hexc("#c9c3b8")); c.rectangle(0, 420, W, 12); c.fill(); c.rectangle(0, 730, W, 12); c.fill()
    for i, (body, st) in enumerate((("woman", GRAN), ("man", GRAMP))):
        c.save(); c.translate(320 + i * 640, 424); c.scale(0.38, 0.38); c.translate(0, -1250)
        draw(c, body, st, 0, t + i * 0.2, "run", ground=1250); c.restore()
    for i, (lab, st) in enumerate(BABIES):
        baby_crawl(c, st, i * 320 + 140, 734, t + i * 0.2)
    c.set_source_rgb(0.1, 0.1, 0.15); c.select_font_face("Poppins", 0, 1); c.set_font_size(26)
    c.move_to(20, 40); c.show_text("Old people: hurry (no running)"); c.move_to(20, 470); c.show_text("Babies: crawl")
    o.flush(); p.stdin.write(bytes(o.get_data()))
p.stdin.close(); p.wait()
