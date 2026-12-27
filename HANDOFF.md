# HANDOFF: read this FIRST (written 6 Dec 2026, ~7pm UK)

The owner (Elijah, UK, nearly 18) is moving from the old cloud chat "WatchLumo daily Shorts" to a NEW desktop chat, so Claude can use the built-in browser on his PC. This file is the full state so the new chat picks up exactly where we left off.

Also read GAME_PLAN.md (the agreed long-video plan). Then read, in order: `WEEK_PLAN.md` (overrides CLAUDE.md), `LEARNINGS.md` (rules 1-30, the newest rules win), `HISTORY.md` (never repeat a topic), `QUEUE.md`. `CLAUDE.md` is the older runbook. Its pipeline steps still work, but its style/voice parts are out of date (see below).

## How the owner works now
- **Automation is OFF.** The scheduled task is disabled (owner: "imma just do it manual"). He asks for each video in chat.
- He wants videos **made fully by Claude**: script, voice, visuals, title, tags, thumbnail. He posts himself, or asks Claude to schedule through vidIQ.
- **Never post or schedule without his explicit yes on the shown draft.**
- **Don't make things he didn't ask for.** He got angry ("stop making shit") when Claude kept changing things after a video was posted. Once a video is posted, don't re-render it unless he asks.
- He gets frustrated with long explanations. Keep replies short and direct, and fix things rather than explain them.
- **Usage:** weekly limit resets **Saturday 9pm UK**. He was at **27% on Sunday 6 Dec**, already past the Sunday brake (20%), so keep sessions lean and make 1 video a day max until the reset unless he says otherwise.

## Current style (LOCKED, newest decisions)
- **RULE 43 (7 Dec): CLEAN + SIMPLE visuals only, ideas that need few on-screen things (see LEARNINGS 43).**
- **LOOK: the stickman marker style** (owner: "this style is better than the other style"). It replaces Look 2.0.
  - Shared engine: `engine/juliane.py`, which has Pen (wobbly boiling marker lines), `head()` with hair types (curly / long / bun / short / hat / ranger / fire / frizz / up), `person()` with poses (stand / walk / run / jump / point / hands_head / call / wave / axe / push / tired / fish / swing / hold), plus cloud, bolt, tree, canopy, water and hut.
  - Examples:
    - `engine/juliane.py`: Juliane true story, 9:16
    - `engine/roy.py`: Lightning 7 Times, 9:16
    - `engine/lastlong.py`: long video, 16:9 (patches `J.W, J.H` to 1920x1080 and has its own street, car, boat, iss, capsule, dog, deer and more)
  - Labels: Permanent Marker font `engine/fonts/pm.woff`, with ink stroke, sparingly. Marker subtitles at the bottom. White pop on cuts, shake on impacts.
- **EVERYTHING THAT MOVES GOES LEFT → RIGHT** (owner rule after the plane flew backwards in Juliane). Things face right and travel right, and the background scrolls left. Check every moving shot with 3 frames per shot (`roy.py motion` mode does this).
- **One shot per phrase**, constant motion, and **detailed literal scenes** for every line (rules 25, 27). Show exactly what is said: breakfast = at a kitchen table eating.
- **Pace (rule 30):** about 130-150 words for a Short. No speed-up on the voice (atempo 1.0-1.03). Avoid lots of separate title cards; the Lightning video felt too fast.
- **Ending:** hold the last screen about 1.5s (Shorts) or 4s (long), with picture and audio fading out together. The owner thought the long video "cut out" when it ended 1s after the last word.
- **Voice: Liam (Viral Short-Form Storyteller) `VCgLBmBjldJmfphyB8sZ`** (owner, 27 Dec 2026; Daniel `8GmsjNWRZ3Rk8VmRpvBZ` is retired), eleven_v4, generations_count 1. For long scripts, split into parts of about 1,200-2,300 characters at chapter breaks.
- **Script rules:**
  - The hook grabs instantly (craziest claim or image, mid-action).
  - Flowing story with connective tissue, not a list.
  - A twist ending, and don't repeat the same twist type.
  - A choice/question ending for comments.
  - Say "MOM" never "mum".
  - No "Day three" markers.
  - No "Not A. Not B." openers.
  - No cheesy lines ("abuse it").
  - Never mention the UK.
  - Web-check facts and hedge disputed ones.
  - **Send the script for his OK before generating voice.**
- **Formats working now:** TRUE STORIES that sound made up (Juliane Koepcke, Roy Sullivan) in stickman style. Also "what if" stories. Rejected: Freeze Time as a long video ("it's ass"), toon style, Brady J voice.

## What was made / posted on 6 Dec
- **Juliane Koepcke, "She fell 2 miles and lived"** (51s): posted by the owner. It has a backwards-flying plane. The engine is fixed now, but don't re-post.
- **Lightning 7 Times (Roy Sullivan)** (57s): scheduled via vidIQ for **6:15pm UK 6 Dec** on YouTube Shorts (`wFFq9JYMlcU`) and TikTok (post `fafb8832-7a53-41e9-b04d-e81e9b879f02`). Owner verdict: "okay", "a bit fast".
- **LONG: "What If You Were The Last Person On Earth?"** (5:38, 16:9): scheduled via vidIQ, live **6:00pm UK 6 Dec** on YouTube (`jzQHosNg6YY`). Owner: "this vid is class".
  - Thumbnail: the owner made "THEY'RE ALIVE?!" / "EVERYONE'S GONE" versions in his "YouTube thumbnail design" chat. Claude recommended **"THEY'RE ALIVE?!"**. Claude's own versions were rejected as not good enough; the second try is `engine/thumb_lastperson.py`.
- Earlier ones are in HISTORY.md (Faster, See Them Again, Backwards, Own Number, Bones, Freeze, IQ 1000). The owner posts these himself; which are posted isn't tracked.

## UPDATE 6 Dec ~9pm: NEW MAIN FORMAT
- Owner wants Hardy Humans-style LONG videos (LEARNINGS 34-35). First one: "What If The Internet Disappeared Forever? (Day 1 to Day 365)". Look = engine/style_hh.py (world-space illustrated street, owner loved it). Fix first: the world must MOVE (walkers, driving cars, birds), see rule 35.
- Okene Short scheduled 7 Dec 1pm (YT Hq2Nh2_hnn8). Ask for its Studio 'chose to view' screenshot ~9 Dec.
- Owner is at high usage this week: keep the next chat lean (script first, OK, then build).

## UPDATE 6 Dec ~7:15pm: DIRECTION LOCKED BY CLAUDE (owner: "go with whatever you think, it's your shit")
- Research done: LEARNINGS rules 31 (channels) + 32 (algorithm playbook). READ RULE 32 BEFORE EVERY VIDEO.
- LANE LOCKED for 15+ videos: "IMPOSSIBLE BUT TRUE", stickman marker style. Alternate A) true stories that sound made up and B) "you" facts that sound false. No more lane/style switching.
- Running a 7-video test (alternate A/B, alternate ~40s/~90s). Video 1 = Harrison Okene, script in QUEUE.md, waiting for the owner's OK, then build it in a fresh chat.
- Every video passes rule 32's 5-point first-second checklist. Ask the owner for Studio "chose to view" + APV 48h after each post.

## NEXT STEPS (older, from before the research)
1. **YouTube research in the browser (the reason for moving chats):**
   - Go through Stickadox plus 3-4 similar animated "what if" / true-story Shorts channels.
   - Sort their recent Shorts into hits and flops compared with that channel's usual views.
   - For each, note the hook line, topic, title, length and thumbnail / first frame.
   - Turn that into a script formula and 15 ranked topic ideas.
   - Save the results to LEARNINGS.md as rule 31 and commit.
   - Keep it to ONE session (usage).
2. Then the next Short: probably another true story in stickman style, built from the research. Pitch 3 topics, he picks, then the script for his OK, then build.
3. Long videos: one a week. The next topic comes from research. Optional idea he hasn't confirmed: a "10 years later" chapter if long videos need more length.
4. Ask him for stats about 48h after posting (Windsor connector `youtube` / his TikTok screenshots) to compare stickman with the older looks.

## Pipeline cheat-sheet (unchanged, see CLAUDE.md for detail)
- **Audio:** the workspace can't download ElevenLabs links.
  - Write the URL to `jobs/<slot>/audio_url.txt` (must be a TOP-LEVEL folder `jobs/<name>/`, not nested) and push.
  - The GitHub Action fetch-audio commits `raw.mp3`. Run `git pull` until it appears.
- **Prep:** `silenceremove ... stop_silence=0.15` plus atempo, then `vo.wav` (48k) and `vo16.wav` (16k mono). Align with pocketsphinx with `python3 engine/align.py <workdir with vo16.wav> <script_plain.txt>` (writes words.json; add ARPAbet entries to its PR dict for missing words).
- **Render:** 2 halves in parallel (2 CPUs).
- **Mix:** voice loudnorm I=-15, FX at 0.65 (`engine/lib/sfx.py`: whoosh, boom, ding, pop), alimiter 0.8.
- **Posting via vidIQ** (0 research credits until 28 Dec; drafting, upload and publish are free):
  1. Push the mp4 (under 100 MB; re-encode with crf 24 if needed) to the `media` branch as `media/<name>.mp4`.
  2. Run `vidiq_video_upload` with `https://raw.githubusercontent.com/elijahharding9-hue/watchlumo-studio/media/media/<name>.mp4`.
  3. Run `vidiq_social_post_draft_create`, show it to him, and publish only after his yes.
  4. YouTube account `UCzejUhr-YNqRjNcxZeXGPuA`, categoryId 28, public.
  5. TikTok account `_000xekwwujRcF9FzYV6QGx029f8sXcCFRgN`: PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true (his own choices).
  6. Limit: 3 YouTube uploads a day through vidIQ.
- **Commit trailer lines** go on every commit (see the system's attribution instructions).

## UPDATE 6 Dec ~midnight: READ LEARNINGS rules 40-41 FIRST (why Ep1 failed + the plan)
- This week: WatchLumo stickman Shorts only. Okene live 7 Dec 1pm. Then the look A/B test (rule 41).

## UPDATE 6 Dec ~11:15pm: Days Later Ep1 PAUSED
- Script approved + voice generated and aligned (jobs/dayslater-ep1, words.json). Do NOT regenerate voice.
- 2D engine (engine/ep1.py) judged not good enough by owner: "too many mess ups, weird animations, no animations". Don't keep patching it.
- Blender works here (pip bpy 5.3). Cycles ~6s/frame at 960x540 = ~24h render for 10 min; too heavy for now. Test: blender/classroom_test.py.
- Owner is worried about credits/usage. Next chat: don't start big builds without agreeing scope first. Keep WatchLumo Shorts running (Okene goes live 7 Dec 1pm); check its stats ~9 Dec.
