"""Sound design for the sneeze Short (sneeze.py). Sneezes are puffs + whooshes; quiet whooshes, no music. python3 sz_sfx.py -> /tmp/sz_fx.wav"""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
ev(0.02, "woosh 14", .14); ev(0.05, "glass ding 2", .1); ev(0.1, "distand bird", .05, 0, 4.8)
ev(3.2, "metal cup on metal tray 1", .08); ev(4.3, "clothes ruffle 1", .12)
for tp in (5.2, 9.3, 15.55, 19.55, 39.15): ev(tp, "tube expanding 2", .22); ev(tp + .05, "woosh 21", .2); ev(tp + .4, "woosh 16", .16)
ev(5.3, "balloon bounce 2", .1)
ev(5.7, "ambience - woods near suburbs", .07, 0, 4.0); ev(6.4, "el ooh", .08); ev(8.2, "balloon bounce 1", .12)
ev(9.8, "distand bird", .1, 0, 2.2); ev(11.3, "woosh 12", .12); ev(11.4, "footstep dirt 2", .12)
ev(12.0, "ambience - air conditioner", .06, 0, 3.6); ev(12.3, "paper handled 1", .1); ev(14.3, "clothes ruffle 2", .12)
ev(16.0, "ambience - car sedan inside", .05, 0, 3.6); ev(17.6, "el ooh", .14); ev(18.2, "woosh 13", .12)
ev(20.0, "metal cup on metal tray 1", .1); ev(20.6, "glass ding 2", .1); ev(21.6, "woosh 22", .18); ev(22.5, "ding 1", .14)
ev(23.3, "woosh 23", .16); ev(23.6, "beep 1", .1); ev(24.2, "beep 2", .1); ev(25.7, "woosh 24", .16); ev(26.05, "sheets rustling", .22)
ev(26.9, "ding 2", .12); ev(28.5, "woosh 25", .18)
for i in range(6): ev(28.8 + .3 * i, "footstep dirt %d" % (1 + i % 4), .1)
ev(29.7, "balloon bounce 3", .12); ev(30.7, "tube expanding 2", .12); ev(32.2, "woosh 12", .12); ev(33.2, "clothes ruffle 1", .14); ev(33.5, "punch soft thud 1", .2)
ev(36.7, "balloon bounce 2", .14); ev(37.4, "clothes ruffle 2", .12)
if __name__ == "__main__":
    hyb.mix_sfx(E, 40.0, "/tmp/sz_fx.wav"); print("fx ok", len(E))
