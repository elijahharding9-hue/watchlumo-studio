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

## v2: all 12 owner-review fixes (30 Dec 2026, evening)
- Engine: engine/kit/nolie_full2.py (+ nolie15b patches), sound engine/kit/nl_sfx_full2.py, new sets night_ledge_cu / night_crowd_cu, raised night_crowd camera.
- Fixes: pose blending with overshoot + idle sway/head tilt + talk gestures; a camera move on every shot (clamped inside the set) + 6 whip
  transitions; climax rebuilt (eyes shut -> crouch -> freefall with streaking building -> net impact flash/dust ring -> crowd cheer);
  night plates colour-graded (cool darks) + warm fire rim on characters; cold open on the kid at the burning ledge; crowd from a raised
  camera with kids/tall adults and varied poses; duplicate bubbles removed (kept: homework/gaming, office, billboard, JUMP!);
  close-up sets so kid/hero close-ups aren't upscaled; clearer POV (ledge edge, feet, firefighter arms, vertigo zoom);
  word-driven mouth shapes; bigger AGE 6 tag + stronger sepia + vignette; 7 ElevenLabs SFX (jobs/sfx-nolie-*, 72 credits).
- Checks: every-frame bounds/error check (0/0), opening frame of all 46 shots, final-file frames every 1.5 s, per-second audio,
  loudness -14.3 LUFS / true peak -1.5 dBFS.
