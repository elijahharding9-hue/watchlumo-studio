"""Sound design for 'What if your phone read every message out loud?' (readaloud2).
Real FilmCow recordings + three ElevenLabs reaction sounds (bus laugh, class 'ooh', snicker) kept quiet.
python3 ra_sfx.py -> /tmp/rb_fx.wav"""
import sys, random
sys.path.insert(0, '/home/claude/v3')
import hyb

E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))

# ---------------- ambience beds
for t0, t1 in ((0, 6.9), (8.4, 11.0), (40.45, 44.0)): ev(t0, "ambience - car sedan inside", .16, 3.0, t1 - t0)   # bus engine rumble
ev(32.1, "distand bird", .14, 0, 8.3)                                                                         # park birds
# ---------------- bus
ev(0.0, "phone ring", .34); ev(0.15, "mouse click 1", .3)                     # phone blasts, friend hits record
ev(0.7, "el snicker", .22)                                                      # friend snickers
ev(1.25, "clothes ruffle 1", .3); ev(1.3, "beep 2", .12)
ev(2.56, "beep 3", .32); ev(2.6, "shelves rattling 1", .3)
for i in range(6): ev(2.62 + i * .1, "switch press 1", .12)
ev(3.96, "woosh 12", .18); ev(4.1, "chair squeak 12", .12)
for t in (4.35, 4.7, 5.0, 5.3): ev(t, "mouse click 1", .22)                   # everyone starts filming
ev(5.55, "el laugh", .3); ev(5.8, "slap 1", .18); ev(6.15, "slap 2", .16)      # quiet laugh + knee slaps
ev(6.85, "woosh 21", .2)
# ---------------- kitchen
ev(6.95, "bubbles 2", .14, 0, 1.4); ev(7.0, "metal cup on metal tray 1", .1)
for i in range(4): ev(7.15 + i * .14, "clicky button %d" % (1 + i % 3), .12)
ev(8.05, "swoosh 1", .2); ev(8.08, "ding 2", .14)
# ---------------- bus again
ev(8.4, "woosh 22", .2); ev(8.45, "phone ring", .26); ev(9.6, "punch soft thud 1", .15)
ev(9.7, "el laugh", .26); ev(10.05, "slap 1", .16)
ev(10.9, "woosh 23", .22)
# ---------------- bedroom
ev(11.6, "shelves rattling 1", .22); ev(11.95, "sit down on squeaky couch 1", .3); ev(11.97, "sheets rustling", .22)
ev(12.4, "plastic wrapped item set down on wood 1", .2); ev(12.92, "woosh 24", .16)
for i in range(40): ev(13.24 + i * (15.5 - 13.24) / 40, ("beep 1", "beep 2", "beep 3")[i % 3], .1)
ev(15.36, "orange hit soft 10", .3); ev(16.64, "woosh 13", .15)
for i in range(34): ev(16.7 + i * .06 + .43, "balloon bounce %d" % (1 + i % 3), .07)                  # each message lands on the bed
ev(19.0, "punch soft thud 2", .22); ev(19.02, "clothes ruffle 2", .25)
for i in range(5): ev(19.05 + i * .33 + .38, "balloon bounce %d" % (1 + i % 3), .2)                  # bubbles bonk his head
ev(20.85, "woosh 25", .2)
# ---------------- class
ev(21.05, "paper rough handling 1", .1, 0, .5); ev(21.6, "paper rough handling 1", .1, .5, .5)      # chalk on the board
for i in range(4): ev(21.9 + i * .13, "clicky button %d" % (1 + i % 3), .1)
ev(22.95, "swoosh 1", .2); ev(23.45, "ding 1", .25); ev(24.16, "beep 3", .32)
ev(25.12, "wood hit 1", .2); ev(25.15, "chair squeak 10", .2); ev(25.28, "el ooh", .3)
ev(26.4, "woosh 14", .15)
# ---------------- inside the phone
ev(27.2, "switch press 1", .3); ev(27.55, "plastic grinding 2", .2)
ev(28.1, "metal sliding 1", .2); ev(28.6, "slide whistle 1", .24); ev(28.95, "metal sliding 2", .2); ev(29.2, "slide whistle 2", .24)
ev(29.36, "plastic panel open 1", .15); ev(30.04, "cough 1", .5)                                     # AHEM
ev(30.96, "beep 2", .25)
for i in range(8): ev(31.0 + i * .11, ("beep 1", "beep 3")[i % 2], .12)
# ---------------- park
ev(32.05, "woosh 21", .22)
for i, t in enumerate((32.3, 32.75, 33.2)): ev(t, "footstep grass %d" % (1 + i), .13); ev(t + .2, "wood hit 2", .05)
ev(33.8, "shelves rattling 1", .2); ev(34.3, "clothes ruffle 2", .2)
ev(35.45, "woosh 15", .15); ev(36.2, "switch 1", .3); ev(36.25, "glass ding 2", .22)
ev(36.66, "beep 1", .25); ev(38.42, "beep 2", .22)
for i, t in enumerate((39.1, 39.6, 40.1)): ev(t, "footstep grass %d" % (1 + i), .12); ev(t + .2, "wood hit 2", .05)
# ---------------- bus (loop end)
ev(40.45, "woosh 22", .22); ev(40.75, "beep 1", .25); ev(41.6, "chair squeak 12", .15); ev(42.4, "woosh 16", .18); ev(43.2, "phone ring", .34)

if __name__ == "__main__":
    hyb.mix_sfx(E, 44.0, "/tmp/rb_fx.wav"); print("fx ok", len(E))
