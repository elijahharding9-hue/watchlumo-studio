"""Sound design for 'Someone is already living in 2027' (t27.py). -> /tmp/t27_fx.wav"""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
def boom(t, g=1.0): ev(t - .35, "slide whistle 2", .06 * g); ev(t, "rock 5 low", .22 * g); ev(t + .05, "punch soft thud 2", .14 * g); ev(t + .12, "bag of tortilla chips 2", .06 * g, 0, .6)
# Kiritimati
ev(0.0, "peri waves", .06, 0, 3.1); ev(0.15, "el laugh", .14); ev(0.0, "bag of tortilla chips 1", .05, 0, 3.0)
for t in (0.35, 1.0, 1.6, 2.3): boom(t, .9)
ev(1.7, "party blower 1", .1)
ev(1.55, "woosh 12", .14); ev(0.7, "glass clink 1", .08); ev(1.2, "mouth sounds", .06)
ev(3.16, "woosh 11", .16); ev(3.2, "air duster 1", .1, 0, .6); ev(4.1, "clicky button 1", .14); ev(5.7, "ding 2", .12); ev(6.4, "woosh 12", .16)
for i in range(6): ev(7.1 + i * .12, "switch press 1", .07)
ev(7.84, "glass ding 2", .2); ev(7.9, "ding 1", .12); ev(8.32, "ding 2", .14); ev(8.4, "el ooh", .12)
for t in (9.4, 9.75, 10.05): boom(t)
ev(10.16, "el laugh", .14); ev(10.2, "clothes ruffle 1", .14); ev(11.2, "paper handled 2", .16); ev(11.45, "ding 1", .12)
# kitchen, morning of the 31st
ev(12.41, "woosh 21", .18); ev(12.6, "glass clink 1", .12); ev(12.95, "mouth sounds", .1); ev(13.4, "glass clink 10", .1); ev(13.85, "beep 2", .14)
for i in range(5): ev(14.0 + i * .25, "switch press 1", .05)
# the wave around the planet
ev(15.22, "woosh 13", .16); ev(15.4, "water moving through 1", .12, 0, 3.0); ev(15.9, "clicky button 1", .12); ev(17.2, "clicky button 1", .12)
for t in (18.6, 18.85, 19.6, 19.85, 20.6, 20.85, 21.7, 22.3, 22.6, 23.0, 23.6): boom(t, .8)
for i in range(14): ev(21.4 + i * .1, "switch press 1", .05)
ev(22.85, "woosh 25", .14); ev(23.8, "woosh 14", .12)
ev(18.59, "woosh 22", .14); ev(19.58, "woosh 23", .12); ev(20.59, "woosh 24", .12); ev(22.0, "el ooh", .08)
# Samoa / American Samoa
ev(24.42, "plastic grinding 2", .2, 0, .35); ev(24.45, "woosh 25", .16); ev(26.02, "clicky button 2", .12); ev(26.77, "clicky button 2", .12)
ev(28.8, "measuring tape extend 1", .22); ev(29.4, "ding 2", .12); ev(31.1, "clicky button 3", .12); ev(31.4, "clicky button 3", .12); ev(31.9, "ding 1", .12)
ev(32.93, "woosh 12", .16); ev(33.4, "beep 1", .16); ev(33.85, "beep 1", .16); ev(34.2, "beep 3", .2); ev(34.3, "party blower 1", .14); ev(34.35, "el laugh", .16)
ev(35.0, "clothes ruffle 2", .16)
for t in (36.1, 36.45, 36.9): boom(t)
# the plane
ev(37.46, "woosh 13", .14); ev(37.5, "distand bird", .1)
for i in range(3): ev(37.55 + i * .3, "footstep dirt %d" % (i + 1), .1)
ev(38.43, "ventilation hum", .16, 0, 2.0); ev(38.45, "woosh 14", .16); ev(39.95, "glass ding 2", .14); ev(40.38, "suitcase dropped to floor 1", .14); ev(40.45, "metal sliding 1", .08)
ev(40.9, "el snicker", .1); ev(41.3, "woosh 15", .14); ev(41.45, "slide whistle 3", .16); ev(41.8, "ding 1", .14)
ev(42.8, "woosh 16", .14); ev(42.9, "beep 1", .16); ev(43.3, "beep 1", .16); ev(43.65, "beep 3", .2); ev(43.95, "party blower 1", .14); ev(44.0, "el laugh", .16)
for t in (44.1, 44.5, 44.9): boom(t)
# globe: 26 hours
ev(45.24, "woosh 17", .16); ev(45.4, "clicky button 1", .12); ev(46.1, "clicky button 1", .12)
for i in range(26): ev(46.6 + i * .115, "switch press 1", .05)
ev(49.6, "punch soft thud 2", .26); ev(49.62, "ding 2", .14)
# your phone -> loop
ev(50.73, "woosh 18", .14)
for i in range(10): ev(50.8 + i * .11, "clicky button 2", .05)
ev(52.35, "woosh 19", .18); boom(53.05, .7)
if __name__ == "__main__":
    hyb.mix_sfx(E, 53.6, "/tmp/t27_fx.wav"); print("fx ok", len(E))
