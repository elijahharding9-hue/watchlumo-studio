Owner approved this script 30 Dec 2026 ('that script is amazing'). Liam eleven_v4, 78.6 s, one generation (flow iGNHRiG8byxuw7KdtXjM). First use: a 15 s style test in the reference IG video's look.

30 Dec: 20.3 s style test built in the reference look (round white heads, purple outlines, letterboxed panel, title + EPISODE 1, hard cuts like the reference): engine/kit/rhstyle.py + nolie15.py + nl_sfx.py. Shots: hallway walk, smirk close-up, classroom truth, honest billboard, 10-second interview, mom's helmet haircut. Voice: words.json (pause-cut 71.1 s).

## Full episode built (30 Dec 2026, overnight, owner asleep)
- File: "In This World Nobody Can Lie - Episode 1.mp4" (71.7 s, 1080x1920, -13 LUFS). Not posted.
- Style: round-head 2D cast composited into lit Blender sets (engine/kit/sets3d.py) with a depth pass so desks/props hide characters correctly.
  Sets: hallway, classroom (3 angles), street, office, kitchen, night fire street (5 angles: wide, net, ledge, POV down, crowd).
- Engine: engine/kit/nolie_full.py (0-20.4 s = nolie15b tester; 20.4 s onward = new shots), sound engine/kit/nl_sfx_full.py.
- Checks done: stills of every shot, opening frame of all 43 shots (blinks/framing), camera-inside-set check on all 2151 frames,
  final-file frames every 1.5 s, per-second audio level (no gaps), first/middle/last full frames.
- Bugs found and fixed on the way: aimed-camera matrix not updated before saving (sets3d render now updates the view layer),
  stale classroom2_fg.png ghost desk, worry/angry brows were swapped, blink lid box, seated kids had no legs.
