"""Sound design for the party video (party.py) -> /tmp/party_fx.wav. FX bus; mixdown.py puts it ~14 dB under the voice."""
import sys
sys.path.insert(0, '/home/claude/v3')
import hyb
E = []
def ev(t, name, g, a=0.0, d=None): E.append((t, (name, a, d), g))
# frame 1: everyone hears you
ev(0.0, "glass ding 2", .14); ev(0.25, "el ooh", .1); ev(0.0, "bag of tortilla chips 1", .03, 0, 2.0); ev(1.92, "woosh 11", .12)
# the party before midnight
ev(4.65, "woosh 12", .14); ev(5.0, "el laugh", .1); ev(6.3, "party blower 1", .07); ev(7.2, "el laugh", .08); ev(8.1, "glass clink 1", .08); ev(8.9, "el snicker", .06)
# countdown
ev(9.56, "woosh 13", .12)
for t in (10.77, 11.67, 12.67, 13.42, 13.85): ev(t, "beep 1", .13)
for t in (12.95, 13.07, 13.19, 13.31): ev(t, "beep 1", .06)
ev(14.40, "beep 3", .16); ev(14.42, "party blower 1", .14); ev(14.45, "el laugh", .16); ev(14.95, "punch soft thud 2", .1)
# confetti cannons
ev(15.45, "tube expanding 2", .16); ev(15.5, "air duster 1", .1, 0, .5); ev(15.52, "tube expanding 2", .12); ev(15.6, "bag of tortilla chips 2", .06, 0, 1.4)
# the horn
ev(17.29, "woosh 14", .12); ev(18.24, "party blower 1", .26); ev(18.26, "novelty noise maker 1", .12); ev(18.4, "rubber wobble 1", .1)
# a voice fills the room
ev(19.8, "peri space hum", .05, 0, 3.4); ev(20.38, "glass ding 2", .12); ev(22.08, "ding 1", .1)
# memory: the dog
ev(23.3, "woosh 15", .12); ev(23.4, "walking foley", .1, 0, 1.6); ev(25.06, "body fall 1", .18); ev(25.08, "slide whistle 4", .1); ev(25.2, "bag of tortilla chips 2", .12, 0, .8); ev(25.75, "chew toy 1", .1)
# every head turns
ev(26.64, "woosh 16", .14); ev(26.66, "punch soft thud 1", .14); ev(26.8, "el ooh", .14)
# uncle: booming
ev(28.67, "woosh 17", .14)
for t in (28.9, 29.7, 30.5): ev(t, "rock 5 low", .2)
ev(32.49, "woosh 18", .1); ev(32.6, "ding 2", .1)
# aunt
ev(33.52, "woosh 19", .1); ev(34.0, "paper handled 1", .05); ev(35.33, "small object placed on table 1", .1)
# best friend
ev(36.1, "woosh 20", .14); ev(37.13, "clicky button 1", .12); ev(37.15, "bubbles 1", .07); ev(38.5, "mouse click 1", .06); ev(39.5, "ding 1", .1); ev(40.2, "plastic panel open 1", .1)
# crush + brain alarm
ev(40.78, "woosh 21", .12); ev(41.4, "ding 2", .05)
for i in range(11): ev(43.8 + i * .45, "beep 2", .05)
ev(47.85, "el snicker", .12); ev(48.1, "el laugh", .1)
# mom
ev(49.96, "woosh 22", .1); ev(50.0, "peri waves", .04, 0, 5.4)
for i in range(4): ev(52.8 + i * .55, "clicky button 3", .08)
ev(55.44, "el ooh", .14)
# host + the clock
ev(57.38, "woosh 23", .12); ev(57.5, "glass ding 2", .16); ev(60.4, "slide whistle 3", .14); ev(60.45, "metal spinning 1", .08); ev(61.24, "punch soft thud 2", .14)
ev(62.12, "woosh 24", .12); ev(62.2, "beep 3", .08); ev(63.8, "gulp 1", .2)
for i in range(15): ev(64.9 + i * .08, "switch press 1", .05)
ev(66.08, "glass ding 2", .14); ev(66.1, "el ooh", .1)
if __name__ == "__main__":
    hyb.mix_sfx(E, 66.9, "/tmp/party_fx.wav"); print("fx ok", len(E))
