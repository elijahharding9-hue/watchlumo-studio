# Engine v2 (stage.py) - how to build a 2.5D one-shot scene

Lessons (owner feedback, 21 Dec 2026) and the fix for each:
- Characters walked "on" the baggage belt / "inside" shelves -> every solid object is a `Thing` with a footprint;
  objects + characters are depth-sorted EVERY frame (`depth_order`). Never call "draw all characters" at one spot.
- Walk routes are planned with A* around solids (`plan`, `hold`). Never type straight-line paths through a set.
- `Scene.check()` runs before every render: walks-through, bumps-into, hero too small / cut off / under the top label,
  hero face covered. Render refuses to run until CLEAN.
- `FollowCam` keeps the hero a fixed share of the screen (frac) at a screen x (sx); cues push in / pull out.
  Visible width at the hero's depth is only ~2.4 m at frac 0.28 -> background life must happen within ~1.5 m
  of the hero sideways, or further back (deeper = wider view).
- Footsteps come from the walk cycle automatically; other sounds are events at the exact action time
  (real FilmCow recordings in /home/claude/sfx48, see SFX_SOURCES.md).
- Pose library + props held in hands (they follow the hand). Kids: Actor(scale=0.72).
- Pointing/reaching arm must be on the side of the thing pointed at.
Proof: airport2.py -> "Engine v2 Airport.mp4".

## Round 2 (supermarket) - new skills + lessons
- Pose blending (`blend`, BLEND=0.22s) - no more snapping between poses. New poses: sneak, push, crouch, hide, pickup,
  jump (tuck legs), windup, throw, relief. bean.py legs_pose 'crouch' / 'tuck'.
- Moving solid objects: Thing.move(t) -> (dx,dz), Thing.owner = actor that pushes it (not counted as a collision).
- Lighting: Scene(darkness=0.7, lights=fn) -> dark pass with light holes + coloured glow. point_light(), torch_beam().
  Lesson: light radius is in METRES; a 2 m light right next to the camera blows out the whole frame. Keep 0.9-1.2 m.
  Lights hidden behind solid shelves must not be used (they glow through).
- Two-shot camera cue: {'with': [actor]} fits hero + others. Lesson: a two-shot across 4 m makes the hero ~12%;
  stage the second character within ~2.5 m of the hero.
- Check: Scene.must_see = [(t0, t1, actor)] flags when someone the story needs is off-screen.
  Check report now lists each continuous problem stretch separately.

## Round 2 review -> fixes (owner: "scan it, find everything wrong, fix it, remember it")
Every new scene must pass these BEFORE it is shown:
1. Hands touch what they use: pose 'reach' = {arm_index: world point} (+ 'reach_w' to ease in/out). bean.py has 2-bone IK
   (arms spec ('ik', x, y)). B.HAND[0]=viewer-left, B.HAND[1]=viewer-right hand (props use these, fixed indices).
2. Use the NEAR arm for reaching: facing -1 -> arm 0, facing +1 -> arm 1. The far arm hides behind the body.
3. Characters turn (facing +-1) to the thing they use/throw at. Never interact while facing the camera.
4. Props sized to the bean body (1.25 m tall): trolley handle 0.6 m, basket 0.28-0.64 m. Real-world sizes look giant.
5. Crouch must read: bob 110-120 + knees forward (bean 'crouch' legs). bob 70 looked like standing.
6. Story logic: a hiding place must be BETWEEN the hider and the searcher; the torch never lands on the hider.
7. Throws: flight 0.5-0.6 s with an arc + spin and a landing bounce + sound; 0.3 s is unreadable.
8. Shot changes inside the one take: FollowCam cues (frac/sx/eye/k) + {'at': (x,z)} to whip to something
   (checks pause while looking away) + {'with': [actor]} two-shots. Low eye (0.55-0.7) + frac 0.45-0.5 = tense close-up.
9. Dark scenes: darkness 0.8; light radius 0.7-1.1 m; no floor 'reflection' streaks (they read as glitches);
   torch_beam = convex-hull cone + soft pool; characters near a torch get a long shadow (Actor.light_from).
10. Fill dead space at the top: ceiling fixtures, overstock on shelves, security camera; keep labels clear of signs.
11. Life: blinking LED, flickering tube (+ its buzz), mop bucket, sale signs.
12. Sound: bigger characters use step='heavy'; tension drone under the threat; heartbeat thumps with the heart icon.

## Round 3 (stairs/house) - new skills + lessons
- Scene ground: Actor.ground = fn(x,z,t) -> feet height (stairs, upstairs floors). stair_y eases each step down so feet
  land on treads. FollowCam eye is relative to the hero's ground height (bug found: camera stayed downstairs).
- Thing.floor = True (stairs, rugs): never counted as a collision and always drawn under actors standing on it.
- Pose 'rot' (radians) rotates the whole body about the feet (slips, falls, slides).
- Sitting ON THE FLOOR needs bob=150 (hips at the ground); 'sit' alone looks like standing on short legs.
- Folded arms = IK both hands to the chest (reach), not arm angles (angles read as waving).
- Custom characters: Actor.drawer = fn(c, feet, sc, t, pose) (the dog). Dogs ~0.6 x a person or they vanish on screen.
- Lights can switch: Scene(darkness=fn(t)). Step sounds can depend on where you are: Actor.step = fn(t) ('creak' on stairs).
- Dark house props near the camera (toys on the floor) read as floating squares: keep small props back against walls.

## Round 3 review -> fixes
- Start in the character's real situation (asleep in bed at 3 AM) - owner said this on Santa too. Lying = pose rot=-pi/2,
  Actor.yoff for height above the floor, bed = floor Thing, duvet = see-through Thing just in front of him.
- Every sound must come from something we SEE: open on the dog knocking the bowl (CLANK), then crane the camera up.
- Never exempt something from the face check by marking it see-through to pass. Move it instead (handrail -> on the wall).
- A wall/door between the camera and the path will cover the face: use dollhouse cut-away walls (low) + thin door frames.
- Stairs read when tread tops are LIGHT and risers DARK, with a bright nosing line.
- Night: give the hero a soft key light that follows him; never let the main character go muddy.
- Slips must read: feet fly up (rot back + arms flail, 0.2 s) THEN bump down with "bump" pops + thuds per step.
- Contact beats need contact: the lick shows a tongue on his cheek, not just a dog nearby.
- Adults Actor(scale=1.22). A late entrance needs to be seen: backlight the doorway they come through.
- Camera moves through walls/floors go black: don't draw a cut-away slab when the camera is past it (cam.z > its z).

## Round 3 second review -> fixes (owner: "this has to be the last fix")
- FACES: bean brows were inverted - 'worried' and 'smug' read ANGRY. Brows now defined as (inner, outer, arch).
  New expressions: 'scared' (raised brows, wide eyes, flat open mouth) and 'angry'. Use scared for fright, worried for
  sneaking, angry for telling-off. Always render a face strip after touching face code.
- CHECKS: face check uses the REAL head (head_at: sitting/lying/rotated) and real body boxes; new 'PILED ON' check
  (two characters overlapping >30% on screen). Contact beats go in scene.allow_overlap, but FACE COVERED is never allowed.
- Contact props: the bowl sits at the dog's nose and the dog shoves it.
- Getting out of bed = lie -> sit bolt upright (duvet flies off) -> legs over the edge -> hop down. Never rotate a
  standing body up from lying (looks like flying). Thrown-back duvet lies FLAT.
- Floors/ceilings: don't draw a floor's top when the camera is below it (dark wedges). Lit rooms need a light ceiling.
- Wall handrail at body height (0.5 m over the treads) and it must END before where the hero ends up.
- No small loose props near the camera in dark rooms; rugs stay back and small.
- Beats must not stack: landing burst, dog, "bump" text each get their own space and time.
- Leaving a room = a REAL door he opens: wall with a door leaf (hinge at the back so it swings away from his path),
  hand IK on the handle while he pulls, then it swings open on its own. Walking through the side wall is a deliberate
  'wipe' (scene.wipes) - the only time a wall may pass over the hero.

## Round 4 (outdoors / weather / crowd) - new skills + lessons
- snowfall(wind_x) weather layer (endless flakes around the camera, wind gusts move them), footprint_decals() from the
  walk cycle, arc_pos() for thrown things, breath puffs, head props (props hand index 'head'), hats on dogs too.
- FollowCam 'at' can be a FUNCTION of t -> the camera chases a flying object (needs k ~10 to keep up with fast things).
- Crowd lanes must not cross: give each walker its own lane (z) and keep dogs/leash walkers in their own lane.
- 'PILED ON' only counts people within 1.2 m in depth; people far behind are background.
- Two-shots: keep the pair within ~2 m or the hero gets too small (check flags it).
- Props must fit the bean scale: snowman 1.5 m (head at 1.3) so a 1.25 m kid can reach it with a hop.
- Hats sit ABOVE the brows (offset up 0.42 R) or they cover the eyes.
- Benches / street furniture away from the routes and away from the camera side, or they cover legs.

## Round 5 (space station / zero-g) - new skills + lessons
- Floating actors: step=None (no footsteps), noshadow=True, Actor.yoff for height, poses 'float'/'glide' with
  bean legs_pose 'float' (knees forward, feet trailing) - straight legs read as standing.
- pivot='center' rotates the body round its middle (somersaults, upside-down); screen/body boxes + head_at follow the
  rotation, and 'too small' uses the long side of a rotated body.
- Upside-down on a ceiling = feet at the ceiling height (yoff ~2.3) + rot pi.
- Fast moves (glides, dashes) need the camera ahead of them (sx 0.3 for moving right) and k 6-7, or he leaves frame.
- No big dark boxes near the camera at floor level (treadmill read as a black slab).
- Earth window: huge circle below the frame, atmosphere rim glow, city lights on the night side, sunrise = orange band
  then the sun bursts over the limb + a soft white flash.

## Round 5 review -> fixes (space v2)
- Zero-g kit: st['zero_g']=True -> hair floats up in tufts; zg() adds a slow drift-spin round the body centre to any pose;
  loose objects drift; Scene.roll(t) slowly rolls the whole picture (zoomed so no corners show; checks include the zoom).
- A space station is a TUNNEL: octagonal cross-section, back half + front-lower panels drawn (no black void under it),
  every panel packed with kit, hatch rings between modules, a porthole. No flat 'office floor' horizon.
- Glide/somersault heights: with pivot='center' the body centre is 0.62 m above the 'feet' y - plan clearances with that.
- Checks now cover EVERY important character's face (not just the hero) and every pair for pile-ups
  (that's how 'Jake glides through the commander's head' slipped past before). Crowd extras: Actor.important=False.
- Contact beats: hands on the pouch with both hands (squeeze), water grows out of the straw.
- Earth must look ROUND: big circle with a visibly curved edge inside the window, layered atmosphere rim, clouds,
  city lights at night; sunrise light goes on faces/window only - never a full-screen white-out.

## Owner's standard (21 Dec 2026)
"It doesn't have to be perfect - it has to SHOW what's happening so people understand it." Readability beats polish:
every beat must be obvious at a glance (what he holds, what he does, where the sound comes from). Don't burn time on
polish nobody will notice; never skip anything that makes a beat unreadable.

## Speed (21 Dec 2026, after the Venus video)
- render() now splits the video into 2 s segments and renders them on every CPU core at once (cached in /tmp/segs/<scene>/).
  Venus (38 s, 1137 frames): about 1 min for a full render.
- Fixing one moment: re-render only the segments around it (render(..., only=[(t0, t1)]), or `ONLY=30.5,31.5 python3 venus.py out.mp4`)
  -> about 5 s, then the cached segments are stitched back together. Never re-render the whole video for a small fix.
- Don't sleep a fixed 5 minutes waiting for a render: run it in the foreground (it finishes in about a minute).
- Always pass -y to ffmpeg (a missing -y hangs on the overwrite prompt).

## Lessons from the perihelion video (v1 was rejected, 21 Dec 2026)
- SOUND: real recordings only. Never a generated hum/wind/waves/"chatter". FX bus 0.5 and check every 3 s window: FX at least 12 dB under the voice.
- No shot may hold still for more than ~1.5 s: the character acts on every line (rub arms, turn, point, pull on a jumper...) and the camera keeps moving.
- If the script states a fact about the character (e.g. "three jumpers"), SHOW it: bean st['layers'] (hems peek out) + bw puffiness + numbered tags.
- FollowCam cue k must stay <= 10: k=30/50 makes the spring blow up (black frames).
- Rooms need a ceiling (no black band at the top). Hands/props near the desk: put the actor in FRONT of the furniture (smaller z) or the desk covers the hand.
- Earth's night side must face AWAY from the sun (pass the direction TO the sun).
- Review = the FULL 0.5 s sheet of the final mp4 + the audio level table. Never a handful of stills.

## Thumbnail rule (owner, 21 Dec 2026)
- Every video's FIRST frame (and the matching last frame) must work as the thumbnail: hero big and centred, clear face, the hook text big at the top, the key image (sun, planet...) in shot, no motion blur or half-finished transition. The owner picks it as the thumbnail after posting.
- Check it: export frame 0 as a still and look at it like a thumbnail before sending.
