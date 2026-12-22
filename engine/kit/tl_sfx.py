"""Sound design for 'You're taller in the morning' (taller.py). FilmCow foley + two quiet ElevenLabs reactions. -> /tmp/tl_fx.wav"""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))

# ---------------- frame 1: pencil marks, the gap
ev(0.0, "orange hit soft 1", .2); ev(0.2, "paper rough handling 1", .14, 0, .3); ev(0.5, "paper rough handling 1", .14, .3, .3)
ev(1.3, "clothes ruffle 1", .2); ev(2.72, "woosh 12", .15); ev(4.0, "woosh 13", .2); ev(4.05, "slide whistle 1", .16); ev(4.15, "ding 2", .18)
# ---------------- X-ray: bones, discs, squish, jelly, water
ev(6.0, "light switch on", .3); ev(6.02, "ventilation hum", .07, 0, 7.0)
for i in range(12): ev(6.05 + i * .133, "wood hit 2", .06)
ev(7.0, "beep 1", .14); ev(7.75, "woosh 14", .1); ev(8.2, "bubbles 2", .08, 0, 1.0)
for i in range(11): ev(8.15 + i * .11, "switch press 1", .07)          # discs light up one by one
ev(9.55, "woosh 15", .1)
ev(9.7, "squishy and wet 1", .3, 0, .7); ev(10.02, "el snicker", .12); ev(10.72, "woosh 14", .15); ev(10.8, "rubber wobble 3", .2)
ev(12.0, "liquid pouring 1", .14, 0, 1.0); ev(12.1, "bubbles 2", .1, 0, .8)
# ---------------- morning
ev(13.08, "old phone ring 1", .26, 0, .45); ev(13.4, "sheets rustling", .25); ev(13.85, "punch soft thud 1", .15)
ev(14.64, "rock 1 low", .3); ev(14.7, "rock 5 low", .2); ev(14.75, "squishy and wet 2", .12, 0, .5)
ev(16.72, "woosh 21", .2)
for i in range(4): ev(16.8 + i * .33, "footstep dirt %d" % (1 + i % 4), .1)
ev(17.96, "woosh 22", .2); ev(18.0, "chair squeak 10", .2)
ev(19.24, "woosh 23", .18); ev(19.3, "bag of mulch picked up 1", .3)
for i in range(4): ev(20.85 + i * .48, "footstep dirt %d" % (1 + i % 4), .14); ev(20.95 + i * .48, "squishy and wet 1", .08, 0, .3)
# ---------------- squeeze, sink
for i in range(3): ev(22.5 + i * .55, "squishy and wet 2", .2, 0, .45); ev(22.6 + i * .55, "wet sounds %d" % (1 + i % 2), .12)
ev(24.4, "slide whistle 1", .22)
# ---------------- bedtime, sleep, soak, time-lapse
ev(25.36, "woosh 24", .2); ev(25.6, "orange hit soft 10", .2)
ev(27.5, "body fall 1", .25); ev(27.55, "sheets rustling", .22)
ev(29.3, "liquid pouring 1", .12, 1.0, 1.6); ev(29.4, "bubbles 2", .08, 0, 1.4)
ev(31.1, "metal spinning 1", .08, 0, 2.0); ev(32.2, "squishy and wet 3", .22, 0, .6); ev(32.45, "wet sounds 2", .12); ev(32.3, "pop 1" if False else "ding 1", .12); ev(33.0, "glass ding 2", .2)
# ---------------- wake taller, every day
ev(33.5, "slide whistle 2", .22); ev(33.75, "ding 2", .2)
for i in range(7): ev(34.86 + i * .2, "paper handled %d" % (1 + i % 3), .12)
# ---------------- space
ev(36.44, "woosh 25", .22); ev(36.9, "slide whistle 2", .16); ev(37.05, "el ooh", .1); ev(36.5, "peri space hum", .1, 2.0, 7.6); ev(36.6, "ventilation hum", .06, 0, 7.5)
ev(38.7, "slide whistle 2", .2); ev(39.6, "ding 1", .22); ev(40.64, "woosh 15", .12)
for i in range(14): ev(42.1 + i * .1, "switch press 1", .05)
ev(42.2, "woosh 16", .12)
# ---------------- home: the twins
ev(44.08, "woosh 21", .2); ev(44.3, "el laugh", .14); ev(44.6, "slap 1", .14); ev(45.6, "woosh 12", .12); ev(46.1, "ding 1", .2); ev(46.4, "el snicker", .14); ev(46.32, "chair squeak 10", .14); ev(47.6, "punch soft thud 1", .12)
# ---------------- breakfast
ev(48.08, "woosh 22", .2); ev(48.62, "orange hit soft 1", .16); ev(48.95, "paper rough handling 1", .12, 0, .35); ev(49.2, "bag of tortilla chips 1", .1, 0, .4)
ev(50.04, "woosh 13", .12); ev(50.2, "ding 2", .24)
ev(51.28, "woosh 23", .2)

if __name__ == "__main__":
    hyb.mix_sfx(E, 52.6, "/tmp/tl_fx.wav"); print("fx ok", len(E))
