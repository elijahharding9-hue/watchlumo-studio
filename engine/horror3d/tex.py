"""Face decals, phone screen and keyhole textures for 'Three Knocks'."""
from PIL import Image, ImageDraw, ImageFont
import os
os.makedirs("tex", exist_ok=True)
BOLD = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"; REG = "/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf"
S = 512
def face(name, eye_h=1.0, pupil=1.0, look=(0, 0), brow=0.0, mouth="flat", sweat=False):
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for sx in (-1, 1):
        cx, cy = 256 + sx * 105, 220; ew, eh = 62, 78 * eye_h
        d.ellipse([cx - ew, cy - eh, cx + ew, cy + eh], fill=(255, 255, 255), outline=(15, 15, 20), width=12)
        pr = 30 * pupil; px, py = cx + look[0] * 20, cy + look[1] * 22
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(15, 15, 20)); d.ellipse([px - pr * 0.25 + 8, py - pr * 0.6, px + pr * 0.25 + 8, py - pr * 0.1], fill=(255, 255, 255))
        by = cy - eh - 32; tilt = brow * 26 * sx
        d.line([(cx - 55, by + tilt), (cx + 55, by - tilt)], fill=(15, 15, 20), width=16)
    if mouth == "flat": d.line([(206, 390), (306, 390)], fill=(15, 15, 20), width=14)
    elif mouth == "worried": d.arc([196, 380, 316, 450], 200, 340, fill=(15, 15, 20), width=14)
    elif mouth == "scream": d.ellipse([216, 350, 296, 460], fill=(40, 10, 14), outline=(15, 15, 20), width=10)
    elif mouth == "smile": d.arc([186, 320, 326, 420], 20, 160, fill=(15, 15, 20), width=14)
    if sweat: d.polygon([(440, 120), (420, 175), (460, 175)], fill=(140, 200, 255)); d.ellipse([418, 160, 462, 204], fill=(140, 200, 255))
    im.save(f"tex/face_{name}.png")
face("neutral", mouth="smile")
face("worried", eye_h=1.05, brow=-0.6, mouth="worried", sweat=True)
face("listen", eye_h=1.1, pupil=0.8, look=(0.6, 0), brow=-0.4, mouth="flat")
face("terror", eye_h=1.25, pupil=0.45, brow=-0.9, mouth="scream", sweat=True)
# phone screen: Mom's text
im = Image.new("RGB", (540, 1080), (16, 16, 22)); d = ImageDraw.Draw(im)
d.text((270, 90), "Mom", font=ImageFont.truetype(BOLD, 46), fill=(240, 240, 245), anchor="mm"); d.text((270, 140), "9:02 PM", font=ImageFont.truetype(REG, 28), fill=(150, 150, 160), anchor="mm")
d.rounded_rectangle([40, 420, 500, 700], radius=40, fill=(58, 58, 66))
for i, ln in enumerate(["Stuck at work till", "midnight.", "DON'T open the door."]):
    d.text((70, 460 + i * 70), ln, font=ImageFont.truetype(BOLD, 40), fill=(255, 90, 90) if i == 2 else (245, 245, 250))
im.save("tex/phone.png")
Image.new("RGB", (540, 1080), (10, 10, 14)).save("tex/phone_off.png")
# keyhole plate texture: plain, and with an eye looking in
for name, eye in (("keyhole", False), ("keyhole_eye", True)):
    im = Image.new("RGB", (512, 1024), (178, 146, 74)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 20, 492, 1004], radius=60, outline=(120, 96, 44), width=18)
    d.ellipse([186, 360, 326, 500], fill=(6, 6, 8)); d.polygon([(206, 470), (306, 470), (336, 720), (176, 720)], fill=(6, 6, 8))
    if eye:
        d.ellipse([196, 380, 316, 480], fill=(235, 235, 230)); d.ellipse([236, 405, 276, 455], fill=(10, 10, 10)); d.ellipse([254, 412, 266, 424], fill=(255, 255, 255))
    im.save(f"tex/{name}.png")
print("ok")
