"""Sound design for 'search history went public' (search.py). FilmCow foley + quiet ElevenLabs reactions. -> /tmp/se_fx.wav"""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
# billboard street
ev(0.0, "ambience - car sedan idling", .08, 0, 2.95); ev(0.15, "el laugh", .14); ev(0.5, "mouse click 1", .12); ev(1.1, "mouse click 1", .1); ev(1.5, "woosh 12", .12); ev(1.55, "clicky button 1", .12); ev(1.7, "el snicker", .12); ev(2.1, "mouse click 1", .1)
# 7 a.m.
ev(1.6, "woosh 11", .14); ev(3.28, "woosh 21", .2); ev(3.35, "sheets rustling", .14); ev(3.57, "old phone ring 1", .24, 0, 1.1); ev(4.6, "body get up 1", .2); ev(4.75, "phone ring", .14, 0, .45)
ev(5.3, "woosh 13", .14); ev(5.35, "beep 3", .2); ev(5.75, "plastic panel open 1", .2)
for i in range(8): ev(6.35 + i * .08, "clicky button 2", .08)
for i in range(4): ev(7.15 + i * .25, "switch press 1", .07)
# kitchen
ev(8.24, "woosh 22", .2)
for i in range(3): ev(8.35 + i * .33, "footstep dirt %d" % (i + 1), .1)
ev(9.3, "el snicker", .12); ev(10.0, "clicky button 1", .14); ev(10.05, "ding 2", .1); ev(10.3, "el laugh", .12)
ev(11.56, "clicky button 1", .14); ev(11.6, "ding 2", .1); ev(11.9, "el laugh", .16); ev(12.4, "slap 1", .1)
ev(13.36, "woosh 23", .18); ev(13.4, "ventilation hum", .14, 0, .78); ev(13.42, "clicky button 1", .12); ev(13.5, "beep 1", .12)
ev(14.16, "rock 1 low", .34); ev(14.17, "punch soft thud 2", .3); ev(14.2, "squishy and wet 2", .26, 0, .6); ev(14.3, "wet sounds 1", .18); ev(14.55, "el ooh", .1)
# school hall
ev(15.28, "woosh 24", .2)
for i in range(4): ev(15.35 + i * .3, "footstep dirt %d" % (i % 4 + 1), .1)
ev(16.6, "el snicker", .12); ev(16.9, "mouse click 1", .1); ev(17.2, "mouse click 1", .1)
ev(17.6, "clicky button 1", .12); ev(17.65, "clothes ruffle 2", .16); ev(17.75, "ding 1", .1)
ev(18.45, "slide whistle 1", .2); ev(18.7, "body fall 2", .3); ev(19.0, "metal hit floor small 1", .14); ev(19.1, "el laugh", .12)
ev(19.47, "woosh 25", .18); ev(19.5, "clicky button 1", .12); ev(20.85, "el snicker", .1)
# class
ev(22.0, "woosh 12", .18)
for i in range(5): ev(22.3 + i * .14, "mouse click 1", .07)
ev(23.36, "clicky button 1", .14); ev(23.5, "chair squeak 12", .16); ev(23.9, "chair squeak 13", .14); ev(24.3, "wood hit 1", .36); ev(24.32, "punch soft thud 1", .3); ev(24.55, "el laugh", .14)
ev(25.84, "woosh 13", .18); ev(26.3, "switch 1", .16); ev(26.35, "ding 2", .12); ev(27.04, "clicky button 1", .14); ev(27.45, "cough 1", .16); ev(28.3, "el snicker", .14); ev(28.45, "el snicker", .1)
ev(28.96, "woosh 14", .16)
for i in range(4): ev(29.0 + i * .15, "mouse click 1", .07)
ev(29.65, "glass ding 2", .14); ev(30.22, "woosh 15", .14); ev(30.3, "ding 1", .16); ev(30.5, "el ooh", .14)
# cafeteria
ev(31.6, "woosh 16", .18); ev(31.7, "ambience - air conditioner", .06, 0, 2.5); ev(32.6, "woosh 17", .08); ev(32.95, "woosh 18", .08); ev(33.5, "gulp 1", .2)
# the twist
ev(34.24, "plastic grinding 2", .22, 0, .35); ev(34.3, "woosh 19", .18); ev(35.5, "woosh 20", .14)
for i in range(5): ev(35.7 + i * .3, "woosh 1", .07)
for i in range(12): ev(36.5 + i * .1, "switch press 1", .05)
ev(37.76, "clicky button 3", .16)
for i in range(18): ev(38.8 + i * .094, "clicky button 2", .06)
ev(39.2, "ding 2", .08); ev(40.44, "punch soft thud 2", .3); ev(40.46, "ding 2", .14); ev(41.6, "clicky button 3", .16)
for i in range(10): ev(41.7 + i * .13, "clicky button 2", .05)
ev(43.0, "clicky button 1", .22); ev(43.15, "air duster 1", .2, 0, .6)
# 6:59 -> 7:00 -> billboard
ev(44.35, "woosh 21", .16); ev(44.45, "sheets rustling", .1); ev(45.75, "woosh 22", .14); ev(46.42, "old phone ring 1", .22, 0, .4); ev(46.8, "woosh 23", .2)

if __name__ == "__main__":
    hyb.mix_sfx(E, 47.45, "/tmp/se_fx.wav"); print("fx ok", len(E))
