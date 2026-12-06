"""Detailed, reusable Look 2.0 scenes with props (owner, 6 Dec: 'at breakfast should show you sitting at a table eating breakfast').
Each set returns a background; foreground props (table fronts, desk fronts) are drawn AFTER characters so people sit behind them."""
import math, random, os, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from look2 import add_light, shaft, grade, vignette, blank, HEAD, WHITE, SHIRT
from sx import W, H, K, P, grad, D, font
WOOD, WOOD2 = (120, 82, 58), (96, 64, 46)
def kitchen_morning():
    im = blank((70, 56, 50)); d = D(im)
    for x in range(0, W, 90): d.rectangle([P(x), 0, P(x + 45), P(1150)], fill=(76, 61, 54))       # wallpaper stripes
    # window with sunrise + sill plant
    d.rectangle([P(560), P(260), P(980), P(760)], fill=(40, 30, 30)); sky = grad((120, 170, 230), (255, 200, 140))
    im.alpha_composite(sky.crop((P(575), P(275), P(965), P(745))), (P(575), P(275))); d = D(im)
    d.ellipse([P(690), P(560), P(830), P(700)], fill=(255, 235, 180)); d.line([(P(770), P(275)), (P(770), P(745))], fill=(40, 30, 30), width=P(10)); d.line([(P(575), P(510)), (P(965), P(510))], fill=(40, 30, 30), width=P(10))
    d.rectangle([P(545), P(755), P(995), P(780)], fill=(60, 46, 40)); d.rounded_rectangle([P(880), P(690), P(950), P(760)], radius=P(10), fill=(170, 90, 60)); d.ellipse([P(860), P(620), P(970), P(710)], fill=(70, 130, 80))
    # wall cupboards + handles
    for k in range(3):
        x = 40 + k * 170; d.rounded_rectangle([P(x), P(220), P(x + 150), P(520)], radius=P(8), fill=(150, 170, 160)); d.rectangle([P(x + 120), P(350), P(x + 130), P(400)], fill=(220, 210, 180))
    # counter with kettle + toaster
    d.rectangle([P(0), P(820), P(520), P(1150)], fill=(140, 160, 150)); d.rectangle([P(0), P(800), P(540), P(840)], fill=(225, 220, 205))
    d.rounded_rectangle([P(70), P(700), P(200), P(805)], radius=P(30), fill=(200, 70, 60)); d.line([(P(190), P(730)), (P(230), P(700))], fill=(200, 70, 60), width=P(14))
    d.rounded_rectangle([P(300), P(730), P(460), P(805)], radius=P(16), fill=(200, 205, 215)); d.rectangle([P(330), P(720), P(370), P(735)], fill=(40, 40, 46)); d.rectangle([P(390), P(720), P(430), P(735)], fill=(40, 40, 46))
    # fridge on the right
    d.rounded_rectangle([P(1000), P(300), P(1120), P(1150)], radius=P(20), fill=(225, 228, 232)); d.rectangle([P(1010), P(600), P(1020), P(720)], fill=(150, 150, 160))
    # hanging lamp
    d.line([(P(300), 0), (P(300), P(170))], fill=(20, 16, 14), width=P(6)); d.polygon([(P(230), P(230)), (P(370), P(230)), (P(340), P(165)), (P(260), P(165))], fill=(60, 50, 40))
    d.rectangle([0, P(1150), P(W), P(H)], fill=(90, 66, 50))
    for k in range(9): d.line([(0, P(1150 + k * 90)), (P(W), P(1150 + k * 90))], fill=(80, 58, 44), width=P(4))      # floorboards
    shaft(im, [(575, 745), (965, 745), (1080, 1600), (300, 1600)], (255, 210, 150), 70, 30); add_light(im, 770, 600, 600, (255, 200, 140), 0.7); add_light(im, 300, 240, 260, (255, 210, 150), 0.6)
    grade(im); vignette(im); return im
def breakfast_table_front(im, y=1420, x0=60, x1=1020, bowls=((300, None), (760, None)), t=0.0):
    """Table top + front edge; cereal bowls, spoons, juice. Draw AFTER the seated people."""
    d = D(im); d.rectangle([P(x0), P(y - 20), P(x1), P(y + 30)], fill=(150, 104, 74)); d.rectangle([P(x0), P(y + 30), P(x1), P(y + 70)], fill=WOOD2); d.rectangle([P(x0 + 20), P(y + 70), P(x1 - 20), P(y + 360)], fill=(176, 64, 58)); [d.line([(P(xx), P(y + 70)), (P(xx), P(y + 360))], fill=(150, 50, 46), width=P(6)) for xx in range(x0 + 60, x1, 80)]
    for xl in (x0 + 40, x1 - 80): d.rectangle([P(xl), P(y + 70), P(xl + 40), P(H)], fill=WOOD2)
    for bx, _ in bowls:
        d.chord([P(bx - 90), P(y - 110), P(bx + 90), P(y + 10)], 0, 180, fill=(240, 240, 245)); d.ellipse([P(bx - 90), P(y - 70), P(bx + 90), P(y - 40)], fill=(250, 245, 235))
        rr = random.Random(bx)
        for k in range(10): cx, cy = bx + rr.uniform(-70, 70), y - 60 + rr.uniform(-8, 6); d.ellipse([P(cx - 10), P(cy - 6), P(cx + 10), P(cy + 6)], fill=(230, 170, 80))
    d.rounded_rectangle([P(510), P(y - 150), P(570), P(y - 10)], radius=P(10), fill=(255, 170, 60, 220)); d.rectangle([P(510), P(y - 150), P(570), P(y - 130)], fill=(255, 255, 255, 120))
def classroom_day():
    im = blank((200, 190, 170)); d = D(im)
    d.rectangle([0, 0, P(W), P(1080)], fill=(214, 204, 180))
    for x in (40, 260): d.rectangle([P(x), P(200), P(x + 180), P(560)], fill=(120, 150, 190)); d.rectangle([P(x + 10), P(210), P(x + 170), P(550)], fill=(180, 215, 245))
    d.rectangle([P(470), P(230), P(1050), P(620)], fill=(90, 64, 44)); d.rectangle([P(485), P(245), P(1035), P(605)], fill=(36, 70, 56)); d.rectangle([P(500), P(605), P(1020), P(620)], fill=(170, 150, 120))
    d.ellipse([P(700), P(80), P(800), P(180)], fill=(250, 250, 250), outline=(60, 60, 60), width=P(6)); d.line([(P(750), P(130)), (P(750), P(95))], fill=(30, 30, 30), width=P(5)); d.line([(P(750), P(130)), (P(780), P(140))], fill=(30, 30, 30), width=P(5))
    for k, c in enumerate(((230, 120, 110), (110, 170, 230), (240, 200, 90))): d.rectangle([P(60 + k * 130), P(620), P(170 + k * 130), P(760)], fill=c)
    d.rectangle([0, P(1080), P(W), P(H)], fill=(150, 120, 96))
    for k in range(10): d.line([(0, P(1080 + k * 90)), (P(W), P(1080 + k * 90))], fill=(138, 110, 88), width=P(4))
    add_light(im, 130, 380, 400, (255, 245, 220), 0.5); add_light(im, 350, 380, 400, (255, 245, 220), 0.5); grade(im, a=0.06); vignette(im, 130); return im
DESK_ROWS = [(1260, 0.62, (180, 470, 760, 1000)), (1480, 0.8, (140, 420, 700, 980)), (1760, 1.0, (80, 380, 700, 1010))]
def desk_front(d, x, y, s):
    d.rectangle([P(x - 120 * s), P(y - 16 * s), P(x + 120 * s), P(y + 10 * s)], fill=(170, 130, 90)); d.rectangle([P(x - 112 * s), P(y + 10 * s), P(x + 112 * s), P(y + 150 * s)], fill=(140, 104, 72))
    for sg in (-1, 1): d.rectangle([P(x + sg * 100 * s - 6 * s), P(y + 150 * s), P(x + sg * 100 * s + 6 * s), P(y + 170 * s)], fill=(80, 80, 90))
    d.rectangle([P(x - 50 * s), P(y - 26 * s), P(x + 30 * s), P(y - 16 * s)], fill=(240, 240, 245))
