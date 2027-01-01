"""For 24 Hours You Can Understand Animals (Sat 16 Jan 2027 08:00). Came-True style on wish.py's engine.
python3 animals24.py sheet <out.png> | sfx <out.wav> | <f0> <f1> <out.mp4>"""
import sys, math, json, random
sys.path.insert(0, "/home/claude/kit")
import says as S2
import freeze as FZ
import ant as AT
import wish as Wm
from wish import *

WORDS = json.load(open("/home/claude/animals24/words.json")); Wm.WORDS = WORDS
def wt_(word, n=1):
    k = 0
    for ww, s, e in WORDS:
        if "".join(ch for ch in ww if ch.isalnum()) == word:
            k += 1
            if k == n: return s
    raise KeyError(word)
person, dog_at, cat_face, room = S2.person, FZ.dog_at, AT.cat_face, FZ.room
REST, SHR, POINT = S2.REST, S2.SHR, S2.POINT
UPA = dict(L=(118, 160, False), R=(118, 160, False)); ARMS = dict(L=(30, 60, False), R=(30, 60, False)); IDEA = dict(L=(30, 128, False), R=(42, -55, False))


def bowl(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 8, OLC)
    c.arc(0, 0, 200, 0, 6.3); c.set_source_rgba(.75, .9, 1, .5); c.fill(); c.save(); c.arc(0, 0, 200, 0, 6.3); c.clip(); c.rectangle(-220, -60, 440, 300); c.set_source_rgba(.35, .7, 1, .6); c.fill(); c.restore()
    fx = 30 * math.sin(lt * 1.5); A.poly([(fx + 70, 40), (fx + 130, 0), (fx + 130, 80)], H_("#ff8a1f")); A.ell(fx, 40, 85, 55, H_("#ff9f43")); A.ell(fx - 45, 25, 12, 12, H_("#ffffff")); A.ell(fx - 48, 25, 6, 6, H_("#111111"))
    c.arc(0, 0, 200, 0, 6.3); c.set_source_rgb(*OLC); c.set_line_width(8); c.stroke(); c.restore()


def pigeon(c, x, y, s, lt, face=1):
    c.save(); c.translate(x, y); c.scale(s * face, s); A = Art(c, 7, OLC); bob = 8 * math.sin(lt * 8 + x)
    for fx in (-30, 20): A.limb([(fx, 60), (fx, 130)], 10, H_("#ff8f6b"))
    A.ell(0, 0, 130, 85, H_("#9aa3b5")); A.ell(-40, 10, 70, 45, H_("#7c859a")); A.ell(95, -70 + bob, 55, 55, H_("#8d96aa")); A.poly([(140, -75 + bob), (185, -62 + bob), (140, -52 + bob)], H_("#ffb020"))
    A.ell(110, -82 + bob, 12, 12, H_("#ff6b3d")); c.restore()


def sandwich(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC)
    A.poly([(-130, 30), (130, 30), (0, -110)], H_("#f3d09a")); A.poly([(-120, 25), (120, 25), (110, 45), (-110, 45)], H_("#5fbf5a")); A.poly([(-130, 50), (130, 50), (0, 190)], H_("#f3d09a")); c.restore()


def hamster(c, x, y, s, lt):
    c.save(); c.translate(x, y); c.scale(s, s); A = Art(c, 7, OLC)
    for sx in (-1, 1): A.ell(sx * 70, -100, 35, 35, H_("#e0a36a"))
    A.ell(0, 0, 130, 115, H_("#e8b27a")); A.ell(0, 30, 80, 70, H_("#fbe4c8"))
    for sx in (-1, 1): A.ell(sx * 45, -30, 12, 14, H_("#111111")); A.ell(sx * 60, 10, 18, 12, H_("#ff9fb0"))
    A.ell(0, 0, 10, 7, H_("#ff6f8f")); c.restore()


def S_hook(c, lt, k):           # For the next twenty-four hours, you can understand animals.
    bg(c, "#bfe8ff", "#e9f7ff"); ground(c, 1900, 560)
    person(c, "kid", ME, 540, 1960, 1.0, lt, "shocked", ARMS)
    dog_at(c, 220, 1500, .5); pigeon(c, 860, 1380, .9, lt, -1); cat_face(c, 830, 780, .45, lt)
    bubble(c, 250, 1050, "HEY!", popk(lt, .3), 60, (1, 1)); bubble(c, 800, 1150, "COO?!", popk(lt, .6), 56, (0, 1)); bubble(c, 650, 560, "...", popk(lt, .9), 56, (0, 1))
    return (None, 0)
def title_hook(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 290); c.scale(q, q)
    outline_text(c, "YOU CAN HEAR", 0, -60, 105, "#ffffff", 14); outline_text(c, "ANIMALS TALK", 0, 70, 120, "#ffd23f", 18); c.restore()
def S_dog(c, lt, k):            # Your dog wakes you up and says,
    room(c, "#d8e6ff", "#c9a77c"); P.bed(c, 620, 2050, 1.6); dog_at(c, 720, 1690, .7, "happy")
    person(c, "kid", ME, 170, 1980, .8, lt, "tired", REST)
    return ("WAKE UP", .1)
def S_final(c, lt, k):          # "Finally. I've been waiting for eight hours."
    room(c, "#d8e6ff", "#c9a77c"); dog_at(c, 540, 1350, 1.6, "happy"); bubble(c, 540, 700, "FINALLY. 8 HOURS!", popk(lt, .1), 64, (0, 1))
    return (None, 0)
def S_fish(c, lt, k):           # At breakfast, your goldfish won't stop complaining about the view.
    room(c, "#fff3dc"); P.table(c, 540, 1900, 1.5, "#b07a45"); bowl(c, 660, 1340, 1.0, lt)
    bubble(c, 700, 900, "THIS VIEW? UGH.", popk(lt, .4), 60, (1, 1)); person(c, "kid", ME, 220, 2050, 1.0, lt, "unsure", SHR)
    return ("BREAKFAST", .05)
def S_pigeon(c, lt, k):         # Outside, two pigeons are arguing about who gets your sandwich.
    bg(c, "#9fd3ff", "#e6f4ff"); c.rectangle(-300, 1650, W + 600, 600); c.set_source_rgb(*H_("#b8bfcc")); c.fill()
    sandwich(c, 540, 1500, .9); pigeon(c, 250, 1550, 1.1, lt, 1); pigeon(c, 830, 1550, 1.1, lt, -1)
    bubble(c, 260, 1130, "MINE!", popk(lt, .3), 64, (1, 1)); bubble(c, 820, 1130, "NO, MINE!", popk(lt, .8), 60, (0, 1))
    return ("PIGEON FIGHT", .05)
def S_hamster(c, lt, k):        # At school, the class hamster whispers the answers to the test...
    room(c, "#dff3e4", "#b9a27e"); A = Art(c, 10, OLC); A.poly([(120, 520), (960, 520), (960, 940), (120, 940)], H_("#2f5d46")); outline_text(c, "TEST", 540, 780, 120, "#ffffff", 0)
    P.desk(c, 720, 1900, 1.2, "#f4ead8", False, False); hamster(c, 720, 1610, .9, lt)
    bubble(c, 760, 1320, "psst... B!", popk(lt, .5), 56, (1, 1)); person(c, "kid", ME, 300, 2050, 1.0, lt, "happy", SHR)
    return ("CLASS HAMSTER", .05)
def S_wrong(c, lt, k):          # but they're all wrong.
    room(c, "#dff3e4", "#b9a27e"); A = Art(c, 10, OLC); A.poly([(240, 600), (840, 600), (840, 1400), (240, 1400)], H_("#ffffff"))
    outline_text(c, "0/10", 540, 1080, 220, "#e23b3b", 0); person(c, "kid", ME, 540, 2300, 1.4, lt, "shocked", ARMS, shake=3)
    return ("ALL WRONG", .05)
def S_cat(c, lt, k):            # Then, at the end of the day, your cat jumps on your bed, stares at you, and says...
    bg(c, "#2b2a5c", "#1d1b33"); P.window(c, 820, 650, 1.0, "night"); P.bed(c, 540, 1900, 1.6, "#5b4fb0")
    e = ease(clamp(lt / 1.0)); cat_face(c, 600, 1900 - 380 * e, .5, lt)
    person(c, "kid", ME, 170, 1980, .8, lt, "unsure", REST)
    return ("STARE...", 1.5)
def S_mid(c, lt, k):            # "We need to talk about what happens at midnight."
    bg(c, "#1d1b33", "#0d0c1c"); cat_face(c, 540, 1150, 1.2, lt); P.wall_clock(c, 900, 520, 1.0, 12, 0)
    bubble(c, 540, 560, "WE NEED TO TALK...", popk(lt, .2), 60, (0, 1))
    return ("MIDNIGHT", wt_("midnight") - wt_("We"))
def S_ask(c, lt, k):            # Which animal would you talk to first?
    bg(c, "#bfe8ff", "#e9f7ff"); ground(c, 1900, 560); dog_at(c, 220, 1500, .5); pigeon(c, 860, 1400, .9, lt, -1); bowl(c, 850, 1700, .5, lt); hamster(c, 200, 1780, .6, lt)
    person(c, "kid", ME, 540, 1960, 1.0, lt, "happy", IDEA); react(c, 700, 1200, "idea", clamp(lt / .3), .9)
    return (None, 0)
def title_ask(c, lt):
    q = back(min(1, lt / .3)); c.save(); c.translate(540, 300); c.scale(q, q)
    outline_text(c, "WHICH ANIMAL", 0, -60, 105, "#ffffff", 14); outline_text(c, "WOULD YOU PICK?", 0, 70, 105, "#ffd23f", 18); c.restore()

SHOTS = [(0.0, S_hook, "crash", False), (wt_("Your"), S_dog, "pan_r", False), (wt_("Finally"), S_final, "push", True), (wt_("At"), S_fish, "pan_l", False),
         (wt_("Outside"), S_pigeon, "push", False), (wt_("At", 2), S_hamster, "pan_r", False), (wt_("but"), S_wrong, "crash", True), (wt_("Then"), S_cat, "push", False),
         (wt_("We"), S_mid, "crash", False), (wt_("Which"), S_ask, "pull", False)]
END = round(WORDS[-1][2] + .8, 2)
Wm.SHOTS, Wm.END, Wm.S_hook, Wm.S_ask, Wm.title_hook, Wm.title_ask = SHOTS, END, S_hook, S_ask, title_hook, title_ask

if __name__ == "__main__":
    a = sys.argv
    if a[1] == "sfx":
        from bro import write_wav; write_wav(a[2], Wm.make_sfx()); sys.exit()
    if a[1] == "sheet":
        tiles = []
        for j, (t0, fn, mv, fl) in enumerate(SHOTS):
            t1 = SHOTS[j + 1][0] if j + 1 < len(SHOTS) else END; tt = t0 + (t1 - t0) * .8
            im = cv2.resize(Wm.frame(int(tt * FPS))[:, :, :3], (270, 480)); cv2.putText(im, f"{j+1} {tt:.1f}", (8, 470), cv2.FONT_HERSHEY_SIMPLEX, .7, (0, 0, 255), 2); tiles.append(im)
        while len(tiles) % 5: tiles.append(np.zeros_like(tiles[0]))
        cv2.imwrite(a[2], np.vstack([np.hstack(tiles[r:r + 5]) for r in range(0, len(tiles), 5)])); sys.exit()
    f0, f1, out = int(a[1]), int(a[2]), a[3]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(f0, f1): p.stdin.write(Wm.frame(i).tobytes())
    p.stdin.close(); p.wait()
