"""Sound design for dryv.py -> /tmp/dryv_fx.wav. Polar wind, gravel, the katabatic gust, the seal reveal. No music."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
END = 57.95
ev(0.0, "peri winter wind", .045, 0, END)                                                       # thin, cold air the whole time
ev(0.0, "woosh 21", .05); ev(1.0, "air duster 1", .02)                                          # rain hissing away to nothing
ev(4.1, "woosh 13", .07); ev(4.65, "clicky button 1", .04)                                      # pull up: Antarctica
ev(6.4, "plastic panel open 1", .04); ev(6.48, "woosh 11", .09)                                  # umbrella down, dive to you
for i, t0 in enumerate((7.6, 8.0, 8.4)): ev(t0, "footstep dirt %d" % (i + 1), .05)
ev(9.3, "woosh 12", .05); ev(11.15, "tube expanding 2", .04); ev(11.6, "ding 2", .03)          # Mars?
ev(12.95, "clicky button 2", .05); ev(13.0, "woosh 14", .05)                                    # "what's lying up ahead?"
ev(14.75, "clothing movement 1", .05)                                                           # you hold out your hand
ev(16.45, "glass ding 2", .02); ev(18.4, "air duster 1", .04)                                    # a snowflake... gone
ev(20.3, "woosh 15", .07); ev(20.8, "rock 5 low", .04); ev(21.0, "ding 1", .03)                  # mountains block the ice
ev(22.3, "venus wind", .12, 0, 9.0); ev(22.4, "woosh 22", .1); ev(22.5, "clothes ruffle 1", .06, 0, 4.2)   # the katabatic wind hits
for i in range(10): ev(22.6 + i * .45, "rock 1 low", .012)
ev(24.6, "clicky button 1", .04); ev(25.4, "ding 2", .03)                                       # 320 km/h
ev(27.5, "air duster 1", .05); ev(28.6, "air duster 1", .04); ev(29.8, "tube expanding 2", .03)  # snow turning to vapour
ev(31.8, "woosh 16", .06); ev(32.1, "punch soft thud 1", .02)                                   # close-up: lips crack
ev(33.45, "woosh 17", .08); ev(34.38, "punch soft thud 2", .05)                                 # the seal
ev(35.05, "clicky button 1", .04)
for t0 in (38.35, 38.68, 39.0): ev(t0, "clicky button 2", .05)                                  # guess...
ev(39.9, "ding 1", .06); ev(39.92, "punch soft thud 1", .05)                                    # ~2,000 years
ev(42.65, "woosh 18", .07); ev(43.05, "clicky button 1", .04)
for i in range(8): ev(43.6 + i * .5, "footstep dirt %d" % (1 + i % 5), .025)                    # the ghost seal humping inland
ev(48.15, "woosh 19", .07); ev(49.25, "clicky button 1", .04); ev(49.5, "ventilation hum", .02, 0, 2.6)
for t0 in (49.6, 50.9): ev(t0, "metal sliding 1", .035)                                         # rover arm scooping
ev(52.3, "woosh 20", .07); ev(52.5, "clicky button 2", .04); ev(53.9, "ding 2", .04)            # timeline
ev(55.5, "woosh 23", .08); ev(56.3, "plastic panel open 1", .05)                                 # back to you, umbrella up
ev(4.62, "punch soft thud 1", .05); ev(4.15, "air duster 1", .03)                             # Sahara? crossed out
ev(21.55, "punch soft thud 2", .04)                                                             # the ice stops dead
ev(27.05, "clicky button 1", .04); ev(27.6, "tube expanding 2", .025)                           # it warms up
ev(40.45, "clicky button 2", .04); ev(42.9, "metal spinning 12", .02, 0, 2.2); ev(45.95, "clicky button 1", .04)   # carbon-dated, centuries pass
if __name__ == "__main__":
    hyb.mix_sfx(E, END, "/tmp/dryv_fx.wav"); print("fx ok", len(E))
