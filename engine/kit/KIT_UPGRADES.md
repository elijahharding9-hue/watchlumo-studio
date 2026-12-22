# Engine upgrades (22 Dec 2026, owner: "build them into the engine rn")

New modules in `engine/kit/` (copy to `/home/claude/kit/` with the rest of the kit). Use them in EVERY new video.

| Module | What it gives you | Use |
|---|---|---|
| `hookkit.py` | Frame 1 that SHOWS the impossible claim (split-screen contrast, title as the seam) and the matching loop ending | `hook = split_hook(make_view(world, people, BUBS.clear), top=(x,y,z), bottom=(x,y,z), title=(...), top_tag=..., bottom_tag=...)`, then in `frame(i)`: `if t < HOOK_T: return hook(t)` and `if t >= END - .65: return hook(t - END)` |
| `acting.py` | named poses (`POSE["CHEER"]`, `HANDS_UP`, `CHEEKS`, `HIPS`, `SHRUG`, `NERVOUS`, `REACH`, `POINT_R`, `HEART`, `FIST_PUMP`, `HUG_L/HUG_R`...; no crossed arms / hands-on-head, they look broken on this rig), `face="left"/"right"` turns a character 3/4 toward someone (heads turning to look), unknown expressions are mapped (the rig draws a BLANK face for words it doesn't know), `act()` = jump with squash and stretch, party bounce, eyes on the action (`look_at`), wobbling party hat, contact shadow, all in one call | `act(c, "kid", ME, x, fy, 1.0, t, "happy", POSE["CHEER"], seed=1, jump=(t0, 80), look_at=(wx, wy), hat="#e23b5a")` |
| `depth.py` | `crowd_fg` (foreground crowd silhouettes with phones and hats), `fg_leaves` (frame-edge foliage), `glow` (screens, lamps, fireworks), `grade(img, "night"/"warm"/"pop")` colour grade + vignette | foreground + action + detailed background in every shot |
| `earth.py` | Real globe: Natural Earth land outlines (public domain), tilt, edge clipping, atmosphere, 3D shading, date line, `shade_fn` regions, pins with tags; returns a projector for placing labels | `P = globe(c, 540, 1080, 460, lon0, lat0, shade_fn=..., dateline=True, pins=[...])` |
| `capk.py` | Karaoke captions: current word yellow with a small pop | `def caption(c, t): karaoke(c, t, WORDS, CAP, END)` |
| `mixdown.py` | Final mix with a voice clarity chain (high-pass, presence boost, gentle compression) + the proven FX/limiter settings | `python3 mixdown.py video.mp4 fx.wav raw.mp3 out.mp4 END` |
| `depth.spotlight / depth.punch` | Focus pull on a key reveal; zoom punch + shake for the twist beat (post effects on the frame) | in `frame(i)`: `img = punch(img, t, T_TWIST)` |
| `autocheck.py` | Automatic pre-send check: caption/label over a face, hair or hat; faces cut by the frame edge; > 5 s with no face; same pose > 3.5 s; loop mismatch; frozen picture (with `--mp4`) | `python3 autocheck.py <module> --mp4 <render.mp4>` must print 0 issues before the fresh-eyes reviewer |

Order of work for every video: build -> `autocheck.py` until clean -> render -> holdcheck -> fresh-eyes reviewer rounds -> owner.
