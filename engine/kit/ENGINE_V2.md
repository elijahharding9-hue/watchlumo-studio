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
