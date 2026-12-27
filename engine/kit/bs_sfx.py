"""Sound design for the body swap Short (bodyswap.py). Real FilmCow recordings, quiet whooshes (~0.1-0.2), no music.
python3 bs_sfx.py -> /tmp/bs_fx.wav"""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
# hook (bathroom)
ev(0.03, "woosh 14", .14); ev(0.08, "glass ding 2", .12); ev(1.65, "clothes ruffle 1", .2); ev(2.95, "woosh 12", .12)
# phone: check / top row / 24h
ev(3.9, "swoosh 1", .18); ev(4.05, "beep 1", .14)
for t in (5.05, 5.4, 5.75): ev(t, "beep 2", .08)
ev(6.2, "mouse click 1", .3); ev(6.6, "swoosh 1", .12); ev(7.86, "ding 2", .2)
ev(8.65, "woosh 16", .2)
for i in range(6): ev(9.1 + .16 * i, "balloon bounce %d" % (1 + i % 3), .11)
ev(10.05, "ding 1", .16); ev(10.72, "woosh 17", .2)
# kitchen
for i, t in enumerate((11.15, 11.45, 11.75)): ev(t, "footstep dirt %d" % (1 + i), .1)
ev(12.2, "metal cup on metal tray 1", .07); ev(12.42, "balloon bounce 2", .13); ev(13.7, "woosh 12", .1)
ev(14.0, "zipper 1", .16); ev(14.25, "woosh 22", .2); ev(14.3, "ambience - car sedan idling", .08, 0, 1.2); ev(14.6, "distand bird", .08, 0, 1.0)
# office
ev(15.4, "ambience - air conditioner", .09, 0, 3.7)
for i in range(3): ev(15.6 + .25 * i, "balloon bounce %d" % (1 + i), .1)
for i, t in enumerate((16.95, 17.15)): ev(t, "footstep dirt %d" % (3 + i), .12)
ev(17.35, "punch soft thud 2", .42); ev(17.38, "paper rough handling 1", .24); ev(17.85, "woosh 13", .16); ev(18.1, "beep 2", .2); ev(18.55, "woosh 12", .1)
# fly to school + class
ev(19.1, "woosh 23", .22); ev(19.22, "ding 2", .1); ev(19.3, "distand bird", .08, 0, 1.0)
for i in range(4): ev(20.0 + .35 * i, "footstep dirt %d" % (1 + i % 4), .1)
ev(21.5, "el ooh", .15); ev(22.0, "balloon bounce 1", .1); ev(22.6, "chair squeak 12", .12); ev(23.0, "balloon bounce 2", .13); ev(23.4, "el snicker", .14); ev(24.25, "mouse click 1", .18)
# your messages / group chat
ev(24.62, "swoosh 1", .16)
for i, t in enumerate((24.7, 24.85, 25.0, 25.15)): ev(t, "beep %d" % (1 + i % 3), .11)
ev(25.25, "ding 1", .14); ev(25.6, "swoosh 1", .12)
for t in (26.05, 26.4, 26.75): ev(t, "beep 2", .08)
ev(27.0, "mouse click 1", .28); ev(27.55, "woosh 18", .18); ev(27.7, "ding 2", .11); ev(28.35, "orange hit soft 10", .24); ev(28.8, "woosh 19", .22)
# night bedroom
ev(29.2, "ambience - woods near suburbs", .05, 0, 3.3); ev(29.5, "sheets rustling", .2); ev(30.1, "balloon bounce 3", .15)
ev(30.85, "swoosh 1", .14)
for i in range(8): ev(30.97 + .065 * i, "clicky button %d" % (1 + i % 3), .09)
ev(31.47, "mouse click 1", .2); ev(31.55, "swoosh 1", .18); ev(31.6, "glass ding 2", .13)
ev(32.35, "light switch on", .28); ev(32.5, "woosh 24", .2)
if __name__ == "__main__":
    hyb.mix_sfx(E, 33.4, "/tmp/bs_fx.wav"); print("fx ok", len(E))
