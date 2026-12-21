# Hybrid style (owner, 21 Dec 2026): OLD look + NEW movement
- Drawing = old Style 3.x engine (`engine/eng.py`, `shots.py`, `iron3.py`): black-headed Rig characters, space3 backgrounds, navy kinetic labels with red keyword, finish()/LUT grade.
- Brain = `hyb.py`: SpringCam (cues with x/y/z/rot, `cut=True` teleports, `follow=True` locks x/y on fast movers), world->screen `View.S()`, apply_rot, parallel 2 s segment render with cache (`/tmp/segs/<name>`, ONLY=a,b re-renders a range), mix_sfx with real FilmCow sounds only.
- Old engine lives in /home/claude/v3 (needs stub /home/claude/batch/v11/words.json and /home/claude/v15/words.json for dust3/meteor3 imports).
- Lessons (cold star): numpy floats break PIL blur (cast to float); a spring can't keep up with a fast mover (use follow=True); semi-transparent puffs need a blurred layer; keep tags/stamps out of zoom-through dives; never put frost over a face (use a ring).
- Full render ~10 min for 34 s on 2 cores.
