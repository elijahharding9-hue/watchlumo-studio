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
