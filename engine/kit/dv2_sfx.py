"""Sound for dv2.py -> /tmp/dv2_fx.wav. A whoosh on every cut, pops on labels, dings on reveals, thuds on impacts. No music."""
import sys
sys.path.insert(0, '/home/claude/v3'); sys.path.insert(0, '/home/claude/kit')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
END = 57.95
CUTS = [1.93, 4.07, 5.41, 6.48, 7.74, 9.23, 10.86, 12.28, 14.65, 16.51, 18.47, 20.27, 22.22, 24.45, 26.92, 28.65, 30.56, 31.77, 33.46,
        34.33, 35.60, 36.77, 38.33, 39.37, 40.97, 42.63, 44.07, 45.28, 46.80, 48.15, 49.65, 50.61, 52.28, 53.93, 55.70, 57.16]
for i, t in enumerate(CUTS): ev(t - .06, "woosh %d" % (11 + i % 15), .055)
ev(0.0, "peri winter wind", .04, 0, END)                                                        # thin cold air under everything
ev(0.0, "venus wind", .07, 0, 1.95); ev(0.0, "woosh 22", .05); ev(.6, "air duster 1", .015)        # snow blasting across the ice, vanishing over the valley
for k in range(6): ev(2.0 + k * .27, "clicky button 1", .025)                                   # the counter rolling up
ev(4.07, "venus wind", .03, 0, 1.3); ev(4.6, "punch soft thud 1", .07)                         # the Sahara... crossed out
ev(5.45, "woosh 24", .06); ev(5.7, "clicky button 2", .05); ev(6.0, "ding 2", .03)             # crash zoom onto the pin
ev(6.68, "land in dirt 1", .09); ev(6.7, "punch soft thud 2", .05)                             # you land
ev(8.1, "clicky button 1", .04)                                                                 # "that's all of it"
for i, t in enumerate((9.4, 9.8, 10.2, 10.6)): ev(t, "footstep dirt %d" % (i + 1), .05)
ev(11.0, "tube expanding 2", .04); ev(11.5, "ding 2", .03)                                     # Mars
ev(12.85, "clicky button 2", .05)                                                               # "?"
ev(14.7, "clothing movement 1", .05)                                                            # you hold out your hand
ev(17.9, "glass ding 2", .03); ev(18.85, "air duster 1", .05); ev(19.0, "ding 1", .03)          # the flake lands... vapour
ev(20.4, "rock 5 low", .05); ev(21.15, "punch soft thud 2", .08)                               # the ice slides... and stops dead
ev(22.25, "venus wind", .11, 0, 9.4); ev(22.3, "woosh 22", .08)                                # the katabatic wind pours down
ev(23.95, "clicky button 1", .04)                                                               # "the ice sheet"
ev(24.45, "clothes ruffle 1", .07, 0, 2.4)
for i in range(8): ev(24.5 + i * .3, "rock 1 low", .012)
ev(25.4, "ding 2", .035)                                                                        # 320 km/h
ev(27.1, "tube expanding 2", .03)                                                               # it warms up
ev(29.6, "air duster 1", .05); ev(30.25, "air duster 1", .05); ev(30.7, "air duster 1", .05)   # water, ice, snow -> vapour
ev(32.4, "plastic grinding 2", .02)                                                             # lips crack
ev(33.7, "slide whistle 3", .02); ev(33.72, "ding 1", .04)                                     # !
ev(34.38, "punch soft thud 2", .07); ev(34.42, "ding 2", .04)                                  # a seal
ev(35.7, "measuring tape extend 1", .05)                                                        # the line from the sea
ev(37.2, "paper handled 1", .06)                                                                # calendar
for t in (38.35, 38.68, 39.0): ev(t, "clicky button 2", .05)                                    # guess...
ev(41.0, "punch soft thud 1", .09); ev(41.02, "ding 1", .05); ev(41.5, "clicky button 1", .04)  # stamped: 2,000 years
ev(42.7, "peri space hum", .04, 0, 1.4); ev(42.8, "glass ding 2", .02)                          # night, frost
ev(44.7, "punch soft thud 2", .08)                                                              # NO ROT
for k, t in enumerate((45.4, 45.7, 46.0)): ev(t, "clicky button %d" % (1 + k % 3), .04)         # ? ? ?
ev(46.85, "peri waves", .05, 0, 1.3)
for i in range(4): ev(46.95 + i * .32, "squishy and wet %d" % (1 + i % 3), .03)                 # the young seal flopping inland
ev(48.3, "clicky button 1", .04); ev(48.55, "clicky button 2", .04)
for i, t in enumerate((49.75, 50.1, 50.45)): ev(t, "footstep dirt %d" % (i + 2), .05)
ev(50.7, "metal sliding 1", .04); ev(51.4, "ding 2", .03)                                       # the rover scoops
ev(52.3, "water sounds 12", .06, 0, 1.6); ev(52.35, "clicky button 1", .04)                    # the old rain
ev(54.0, "measuring tape contract 1", .04); ev(54.75, "ding 1", .04)                           # the timeline
ev(55.75, "metal spinning 12", .02, 0, 1.4); ev(56.2, "clicky button 2", .03)                  # days of waiting
ev(57.2, "plastic panel open 1", .05)
if __name__ == "__main__":
    hyb.mix_sfx(E, END, "/tmp/dv2_fx.wav"); print("fx ok", len(E))
