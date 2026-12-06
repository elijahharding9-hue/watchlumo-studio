# WatchLumo Studio: automatic Shorts pipeline (runbook)

> **READ `HANDOFF.md` FIRST (current state + latest locked style), then `WEEK_PLAN.md`. Both override this file** (2 videos a day, build only APPROVED scripts from `QUEUE.md`, Stickadox look, 60-80s, light checks, usage brakes).

You are making ONE finished YouTube Short for the WatchLumo channel (UK owner, nearly 18) without him present, then asking him for a single "yes" to post it. Follow every step. The quality bar is his: if a shot looks messy, fix it before he sees it.

## The bar: Glass Planet
The channel's best Short, "The Planet Where It Rains Glass" (49s, 4.4K views, 77 likes), had **75.4% stayed to watch** (others were about 50%), an average view of 0:37 out of 0:49, and its retention started ABOVE 100% (people rewatched the opening). Its first second was the whole screen full of motion (blue glass streaking sideways) with the insane fact in the title, no slow intro, and a flat middle with no cliff. Every video aims to beat 75% stayed to watch: frame 1 full of motion and the craziest image, the first line is the craziest fact, something new every 1-1.5s so there's no mid-video cliff, and a loop ending.

## 0. Setup (every run)
1. If `/home/claude/watchlumo-studio` is missing: call `add_repo` (owner `elijahharding9-hue`, repo `watchlumo-studio`, access `push`), clone as it says, then run `bash setup.sh` from the repo root.
2. `git pull` first. Read `HISTORY.md` (never repeat a topic) and `LEARNINGS.md` (the rules the data has taught us; they override older guesses in this file).
3. The slot name is `YYYY-MM-DD-HHMM` (UK time of this run). Your job folder is `jobs/<slot>/`.

## 0b. Backlog first
If `BACKLOG.md` has any items, post the top one this run (see that file) instead of making a new video. Backlog posts go to YouTube AND TikTok too (step 8).

## 1a. Self-review (teach yourself, every run)
- Windsor `youtube`: `get_data` with fields video_title, published_at, views, engaged_views, average_view_percentage, average_view_duration, likes, comments, subscribers_gained, date_preset last_28d (the trial refuses anything older than 30 days). Check that channel_title is WatchLumo.
- Update the Scoreboard in `LEARNINGS.md`: swipe score = engaged_views/views, likes per 1K, subs per 1K. Add any video that newly appears.
- If a new video is a hit (swipe ≥55%) or a miss (<45%), write one line in the Log about WHY (hook line, frame 1, topic type), and change "Current rules" if the pattern has now shown up twice. Commit LEARNINGS.md with the job.
- Use the rules when picking the topic and writing line 1 below.

## 1. Pick the topic (data first)
**Credits:** vidIQ's free plan has 150 credits a month (ran out on 30 Nov 2026; refills 28 Dec). Call `vidiq_balance` (free) first. Drafting, `vidiq_video_upload` and publishing are FREE and always work. Research tools (`vidiq_user_videos`, `vidiq_outliers`, analytics) cost about 5 credits each. If the balance is under 20, skip them and use free sources instead: the Windsor.ai connector (`youtube` account: call `get_fields`, then `get_data` for recent video views and likes; first check the channel is WatchLumo), WebSearch for what space and "what if" Shorts are trending this week, and HISTORY.md. Never stop a run just because vidIQ credits are out.
- vidIQ `vidiq_user_videos` for channel `UCzejUhr-YNqRjNcxZeXGPuA` shows recent views and likes. When analytics have caught up, `vidiq_channel_analytics` shows engaged views / views, the share who didn't swipe away. Favour formats that beat the others.
- vidIQ `vidiq_outliers` (contentType short, publishedWithin thisMonth, minEngagementRate 0.02) on space / "what if X for 5 seconds" / scary space facts, to see what's breaking out right now.
- Proven winners: weird or deadly planets (Glass Planet 4.4K, KELT-9b), "Space Is Scary" POV with Lumo, "What if ___ for 5 seconds?". The channel is SPACE-focused. Rotate: "Space Is Scary" → "5 Seconds" → "Absurd True History" (a true story that sounds made up, like the Emu War; owner approved 30 Nov 2026). Lean toward whichever has the best swipe score in LEARNINGS.md.
- Never: UK-specific lines ("here in the UK"), WW2, gore, music.

## 2. Script (web-check every fact; keep sources in `jobs/<slot>/sources.md`)
- About 30-35 seconds spoken (about 95-115 words). The hook is the craziest fact in the FIRST line, and it must pass the **impossible-claim test**: on its own, with no context, it sounds false or impossible. If it needs set-up ("Have you ever wondered..."), rewrite it. Write 3 candidate first lines and keep the most impossible-sounding. One thread told as a mini-STORY happening to "you": small relatable, sensory moments and feelings at every step (never a robotic list of facts; see LEARNINGS rule 8). A twist, a concrete ending.
- LOOP ending: the last line runs straight into the first (for example it ends "...because" and the first line follows on).
- ElevenLabs v4 delivery tags: [curious] [amazed] [tense] [excited] [nervous] [mischievously] [surprised] [impressed] [relieved]. Never one at the very start. No whispers unless it really fits, no laughing or chuckling, no SFX tags. Write numbers out in words.
- Hedge anything disputed ("scientists think").
- Save it as `jobs/<slot>/script.txt` (with tags) and `jobs/<slot>/script_plain.txt` (no tags, used for alignment).

## 3. Voiceover (Brady J, the owner's voice)
- ElevenLabs connector: `creative_generate_speech`, voice_id `eVbXsk380msCd98VvvmQ` (Brady J - Engaging E-Learning Tutor), model `eleven_v4`, **generations_count 1**. Never call it twice for one script, because each call costs credits.
- Get the mp3 link: wait about 10 seconds, then call `creative_get_flow_run_status` once and take `media[0].url`.
- Your workspace CANNOT download from ElevenLabs (blocked). Write the link to `jobs/<slot>/audio_url.txt`, commit and push. The GitHub Action `fetch-audio` downloads it to `jobs/<slot>/raw.mp3` and commits it. `git pull` every 20 seconds (up to 5 minutes) until `raw.mp3` exists.

## 4. Prepare and align the audio
- Cut silences to about 0.15s (silencedetect -40dB d=0.25), atempo 1.05-1.08, and for a loop video NO tail pad. Export `vo.wav` (48k) and `vo16.wav` (16k s16 mono). Keep working files in `/home/claude/<slot>/`.
- Force-align with pocketsphinx using `engine/align_template.py` as the pattern (add a new entry with the plain script; add missing words to PR with ARPAbet). Output `words.json` as [word, start, end].

## 5. Build the video (Style 3.2, the clean 2D engine)
- Engine: `/home/claude/v3/eng.py` (Rig character, kinetic labels, finish, no grain) + `shots.py`. **Start from `m1.py` (5 Seconds) or `h1.py` (true story): the owner called these 'legit perfect'.** Older templates: `iron3.py`, `jup3.py`, `rogue3.py` (Space Is Scary with Lumo the astronaut: `iron3.astro` + `iron3.helmet`), `spin3.py`, `grav3.py` (5 Seconds: hoodie "you", `spin3.countdown`, city/kitchen sets).
- Write `/home/claude/v3/<slot>.py` with shots keyed to word times. **Every scene must match what's being said at that moment.** If the script mentions NASA or scientists, cut to a lab or control room with 2 workers. Top labels are kinetic, navy box, red keyword, at y=230. No bottom subtitles.
- Frame 1 = the most insane image of the video plus its label. The last frame must match frame 1 (loop): use a hook_scene(Tm, label_t) function as the templates do.
- SFX only: whoosh on cuts, pop on labels, ding on reveals, thud on impacts. No music.
### 5b. SHOT VARIETY (owner, 30 Nov 2026: "camera don't move much, simple plain, characters just stand". He wants ALL of these)
Use `engine/shots.py` (`from shots import *`). Every video must have, at minimum (scale up for longer videos):
- **The camera moves in EVERY shot**: `cam(im, t, d, move, pt)` with push, pull, pan_l/pan_r, tilt_up/tilt_down, dutch or crash. Never use the same move twice in a row. A plain `zoom(im, 1.0)` hold is not allowed.
- **2+ close-ups**: `closeup(T, mouth=..., brow=...)`, a face filling the screen at the big emotional beats (shock, fear, relief).
- **2+ POV / first-person shots**: `pov_hands(c, T, hold=...)` for waking up, looking out of a window, holding things, looking down.
- **2+ big action moments**: characters DOING things (`run_pose`, `fall_pose`, `jump_pose`, `cower_pose`) with `debris`, `splash`, `speedlines`, `bolt` + `flash(lightning_k)`, and shake.
- **2+ zoom-through transitions**: `zoom_through(o, t, d, pt_out=...)` diving into a window, eye, screen or planet, and `pt_in=` on the next shot.
- **Also vary the angle**: wide, medium, close, overhead, low angle. Never two similar framings in a row.
- **Depth and detail**: a foreground layer (`fg_layer`, `lens_drops` kept to the edges), lit sets, weather and particles. No flat empty colour backgrounds.
- **Characters always act**: nobody stands still with arms down unless the line is about standing still.
- **Fewer label boxes**: a label only when it adds the key word, not on every shot. Some shots carry only the visual.
In the 6b review, also ask the reviewer to count these and fail the video if any minimum is missing.

## 6. PRE-SEND CHECK (owner's hard rule)
Render stills of EVERY shot and look at them. Fix and re-check until there's none of:
- arms or hands crossing the face, weird bends, pointing at nothing
- faces hidden or messy, or semi-transparent shapes erasing faces (draw glass on its own layer)
- labels, props or particles on heads or faces; anything cut off at the edges
- characters too small, empty frames, a blink on frame 1
- a scene that doesn't match the voiceover line
### 6b. Fresh-eyes review (owner asked for this)
Before the full render, build a contact sheet of stills from every shot (about 1-2 per shot, labelled with their times) and save it as `/home/claude/<slot>/review.png`. Then use the Agent tool to start ONE separate reviewer (subagent_type `general-purpose`) that has not seen your work. Give it: the path to review.png (it can Read images), the script, the word timings for each shot, and the checklist above. Ask it to be harsh and to answer with numbered problems (shot, time, what's wrong, suggested fix), plus a 1-10 score for "would this stop someone scrolling in the first second?" and one suggestion to make the hook stronger. Fix every real problem it finds, re-render the affected stills, and only then do the full render. If it scores the hook under 7, improve frame 1 first. Save its review to `jobs/<slot>/review.md`.

Then render the parts, mix (voice loudnorm I=-15, FX at 0.65, alimiter 0.8), and spot-check frames of the final mp4, including the first and last frame.

## 7. Get the file to vidIQ
- Put the mp4 on the `media` branch: copy it to a temp worktree or orphan branch `media` as `media/<slot>.mp4`, commit, push. The public link is `https://raw.githubusercontent.com/elijahharding9-hue/watchlumo-studio/media/media/<slot>.mp4`.
- vidIQ `vidiq_video_upload` with that `url` gives an uploadId.

## 8. Draft and ask for the yes
- `vidiq_social_post_draft_create`: YouTube account `UCzejUhr-YNqRjNcxZeXGPuA`, title with an emoji (no hashtags in the title), description of 1-2 lines plus at most 5 hashtags, tags starting with `watchlumo`, categoryId 28, privacyStatus public, publishAt about 2 hours after the run started (UK time). The YouTube limit is 3 uploads a day, resetting at 8am UK.
- In the SAME draft, add a second destination for TikTok: platform `TIKTOK`, platformAccountId `_000xekwwujRcF9FzYV6QGx029f8sXcCFRgN` (Watchlumo), its own `text` = the TikTok caption (at most 5 hashtags, ending in #fyp), its own `publishAt` = the same time as YouTube, `privacyLevel` `PUBLIC_TO_EVERYONE`, `allowComment` true, `musicUsageConfirmed` true. The owner chose these settings himself on 30 Nov 2026 ("everyone, comments on, yes to music terms"). Never add music.
- Send the owner the mp4 (`SendUserFile`, status proactive) and a `SendUserMessage` with: the title, the time it'll go live on YouTube and TikTok, a one-line summary, and the TikTok caption. Ask "Post it?".
- Only call `vidiq_social_post_publish` after he says yes in this session. If the planned time has passed by then, update it to 15 minutes from now first.
- Add a line to `HISTORY.md` and commit `jobs/<slot>/` (script, sources, words.json; NOT big files except raw.mp3).

## Never
- Never post without his yes. Never generate more than one voiceover per run.
- Never mention the UK in scripts. Never use copyrighted music, characters or logos.
