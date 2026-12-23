import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
p, out = sys.argv[1], sys.argv[2]
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
ts = [t + 0.3 for t in range(0, 10)] + list(np.arange(11, dur - 0.3, 2.5))
W, H = 180, 320; cols = 8; rows = (len(ts) + cols - 1) // cols
S = Image.new("RGB", (cols * W, rows * (H + 22)), "white"); d = ImageDraw.Draw(S)
fnt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
for i, t in enumerate(ts):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", p, "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    im = Image.frombytes("RGB", (W, H), raw); x, y = (i % cols) * W, (i // cols) * (H + 22)
    S.paste(im, (x, y + 22)); d.text((x + 4, y + 2), f"{t:.1f}s", fill="black", font=fnt)
S.save(out); print(out, len(ts))
