> # STOP: READ THIS BEFORE ANYTHING ELSE (18 Dec 2026, 23:05 UK)
> The owner said "No build nothing yet", then kept this nightly task on for "extra checking". So this run is **CHECKS ONLY**, even though the task's saved prompt says to make and schedule 2 videos without asking. That older go-ahead (14 Dec) is replaced.
> - **Do NOT** make a voiceover, build, upload, draft, schedule or publish anything unless the owner has picked that exact video after 18 Dec 23:05 and the pick is written in STRUCTURE.md's queue as "PICKED". "ON HOLD" and "pitched" do not count.
> - **Do:** check how the latest videos are doing (views, likes, comments, shares, how many watch to the end), check the moon video's odd like jump, check that nothing failed to post, read tonight's EVENTS.md entry (the 19:36 events task writes it) and double-check its dates. Add short findings to LEARNINGS.md and push.
> - Then send him ONE short message: what moved, anything wrong, and the best idea waiting for his pick. No mp4s.
> - The rule to switch this task off after 21 Dec still applies.

> **18 Dec 2026: read `START_HERE.md`, then `STRUCTURE.md` FIRST. They are newer and override this file** (pitch topics and build only what the owner picked, no calm explainers, no chasing the vidIQ 60 score, TikTok posted by hand).

# NIGHTLY RUN (owner's standing order, 14 Dec 2026, 23:55 UK)

> Owner: "I want you to make 2 vids at the end of every night. You do the research on what topic and what vibe does best, and do it. Then make it and schedule both a day."
> Week handover: owner, 14 Dec 23:58, "don't even ask just run the channel for a week" (15-21 Dec). Don't ask him anything; just send the summary.
> **This file overrides HANDOFF.md, WEEK_PLAN.md and CLAUDE.md** wherever they disagree (approval steps, look, length, voice).

## OWNER RULES, 16 Dec 2026 21:30 (these come first, every run)
> Owner: "Have you not done your daily's homework and research... why are you okay with the vids being 26/100 it's poor we want it 60+ from now on"

### 1. Do the full research EVERY night before picking or writing anything. No skipping.
- Run the whole vidIQ PLAYBOOK research block below, plus Windsor and WebSearch: `vidiq_youtube_video_idea` (poll until done), `vidiq_outliers`, `vidiq_instagram_tiktok_outlier_search`, `vidiq_tiktok_my_post_analytics`, `vidiq_user_videos`.
- Write 3-5 lines of findings into LEARNINGS.md each night: what is winning, why, and what you'll copy (the format, never the exact topic). Use them in the script and the visuals.
- Locked or queued topics still get the research. It shapes the hook, the caption and the visuals even when the topic is fixed.

### 2. vidIQ content score must be 60+ before anything is scheduled
- After rendering, run `vidiq_view_forecast` (videoUrl, short, title, platformAccountId).
- If the score is under 60: apply EVERY fix it lists (any impact, not just high), raise the motion (see below), re-render and check again. Up to 3 checks a video (45 credits).
- Never schedule a video under 60. If it is still under 60 after 3 checks, don't post it. Message the owner with the score and what's dragging it down, and leave that slot empty unless he says otherwise.
- Log every score in HISTORY.md (v1 → v2 → v3).
- Past scores: Every Door 57 (detailed kit look), Octopus 45 → 50, Tickle 26 (clean look: the motion strip was almost all under 0.1, so the frames were too static).
- What drags the score down: static frames, a still opening, text to scan at 0:00, distracting overlays. So: a character mid-action from frame 1, ONE short hook line, movement in every second (characters doing big actions, props flying in, quick cuts about every 1.5-2s, real camera moves, not tiny drifts).

### 3. What the 16 Dec research found (use it)
- **YouTube:** almost every Short stalls at about 1.0-1.3K views (the first test pool). Only IQ 1000 (2.2K) broke out. "What If Everything You Said Came True?" had the best start: 1.4K views and 51 likes in its first hours, a 3.5% like rate (most others are under 2%). So funny Jake personal-power what-ifs earn the most likes.
- **TikTok:** the 2 winners are "$1 every time someone says your name → Bro" (3.6K) and "Close your left eye and try this" (blind spot, 3.3K). Everything else gets 200-800.
  - Interactive "try this right now" body tests and a funny payoff win.
  - Captions that START with the action ("Close your left eye and try this 👁️") beat question captions.
- **Breakout Shorts this month:** "things your body won't let you do" (274K, 2.5x), "What happens if you sneeze with your eyes open" (490K, 21x), "What if you could run on water" (19x on a 115-sub channel), "What if you drank the entire ocean" (16x).
  - Body "can't do / try it" facts and physical what-ifs are hot right now.

## What changed
- **No approval rounds.** Don't send scripts, storyboards or shots for an OK. The owner has given you standing approval to pick, make and **schedule** both videos. That replaces CLAUDE.md's "never post without his yes" for these nightly videos only.
- **Safety valve:** after scheduling, send him both mp4s plus the go-live times and captions in ONE SendUserMessage, so he can cancel before they go live. Never post instantly; always schedule for the next day.
- Leave everything else alone. Never publish or touch the old Motion Detected Part 2 draft (post 7fff37a7-1b5a-4b41-a5f7-c49ae2561338).

## Each run: 2 videos for TOMORROW
- Video A goes live at **12:30 UK** and video B at **18:30 UK** tomorrow, on YouTube + TikTok in the same vidIQ draft.
- YouTube limit: 3 uploads a day.

## 1. Research (about 10 min, free sources first)
- Windsor `youtube` (check channel_title is WatchLumo): last_28d video_title, views, engaged_views, likes, comments. Find which titles and vibes got the most views AND likes per view, and update the LEARNINGS.md scoreboard.
- `vidiq_balance`: if it's 20 or more, run `vidiq_outliers` (short, thisMonth) on "what if" ideas. Otherwise skip it (credits are empty until 28 Dec).
- WebSearch: which "what if" / hypothetical Shorts and TikToks are trending this week.
- Read HISTORY.md and never repeat a topic.
- Pick 2 topics that fit the locked format below, and write one line in HISTORY.md on why each was picked.

## 2. Locked format (owner rules, all still apply)
- **Crazy, funny, cheeky "What if…" videos. Never scary.**
  - Best so far: "What if you got $1 every time someone said your name" (1.1K views).
  - Simple personal superpowers / funny consequences work best.
- "You" is always **Jake**, the same kid in the orange hoodie (kit `ME`).
- **Script:** 95-120 words, about 35-45s. It must flow with linking words ("so", "then", "but that evening…"), not a rushed list.
  - First line = the "What if…" question, or the craziest moment.
  - Escalate through 3-4 funny situations.
  - Finish with a funny twist/payoff.
  - Last line is always **"So what/which would YOU …?"** to drive comments.
  - Write numbers as words, say "mom" not "mum", no UK mentions, no WW2, gore or music.
- **Voice:** ElevenLabs Daniel `8GmsjNWRZ3Rk8VmRpvBZ`, `eleven_v4`, generations_count 1, ONE call per script (never retry).
  - Tags: [excited] [mischievously] [nervous] [surprised], never at the very start.
  - Get the mp3 through jobs/<slot>/audio_url.txt → push → `gh api -X POST repos/elijahharding9-hue/watchlumo-studio/actions/workflows/fetch-audio.yml/dispatches -f ref=main` → git pull until raw.mp3 exists.

## 3. Look: CLEAN + SIMPLE (owner, 14 Dec 23:49)
> "go back to very basic but super clean and understandable visuals that isn't too much… it just shows everything the script is saying so the viewer can picture what is being said"

- **Every phrase of the script gets its own picture.** Map each line to a shot and check nothing said is left unshown. Expect about 1 new shot every 2-2.5s, so 15-20 shots.
- Plain soft gradient background per shot (colour = mood or place), a soft ground shadow, and **ONE clear subject in the middle**: Jake doing the thing, plus the one prop or place that line is about. No clutter (no posters, rugs or extra furniture).
  - Reference: engine/kit/clean_test.py (`bg`, `ground`, one big white outlined keyword at y=330).
- One big keyword at the top (white outlined text), not a full-sentence box.
- **Animation:**
  - The camera moves in every shot (push, pull, pan or tilt, never the same move twice in a row).
  - Characters always act.
  - Props pop in on their word.
  - A quick white flash on magic moments.
- **Rules:** arms never cross faces, nothing on faces, nothing cut off at the edges, no black bars, front view preferred (3q noses look odd), moving things travel left to right.
  - Use `handpos.hands()` to put props exactly in hands.
- **Engine:** kit in engine/kit (copy to /home/claude/kit).
  - `doors_anim.py` is the full working pipeline: shot list with start times from words.json, camera(), render(), labels, SFX, 2-process render, concat, mix.
  - `anim.actor`, `styles` (exp: happy smug unsure tired shocked scared sad angry), `pieces` (door bed table chair desk fridge sofa tv…), `fx` (react outline_text confetti sparkles speedlines dust), `locations` (only if a place really needs it, kept simple).
- **Word timings:** engine/align.py (pocketsphinx) on vo16.wav gives words.json, so every shot starts on its word.
- **SFX:** quiet whooshes on cuts (gain 0.10), pops on props and labels, dings on ideas, thuds on landings. No music.
- **Mix:** voice loudnorm I=-14, FX volume 0.6, amix normalize=0, alimiter 0.8, AAC 160k stereo.
- **Check:** one contact sheet (2 stills per shot) → ONE fresh general-purpose reviewer subagent with the checklist → fix the real problems → final spot-check of the first and last frame.

## 4. Schedule
- Put each mp4 on the `media` branch (worktree, `media/<slot>.mp4`, rebase on origin/media first). Then `vidiq_video_upload` with the raw.githubusercontent URL.
- `vidiq_social_post_draft_create`:
  - **YouTube** `UCzejUhr-YNqRjNcxZeXGPuA`: title with an emoji (no hashtags), 1-2 line description + at most 5 hashtags, tags starting `watchlumo`, categoryId 28, privacyStatus public, publishAt = tomorrow 12:30 or 18:30 UK.
  - **TikTok** `_000xekwwujRcF9FzYV6QGx029f8sXcCFRgN`: caption with at most 5 hashtags ending #fyp, the same publishAt, PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true.
- Then `vidiq_social_post_publish` (this schedules it), and check with `vidiq_social_post_status`.
- Add lines to HISTORY.md, commit jobs/<slot>/ (script, words.json, raw.mp3) + LEARNINGS.md. Commit trailers:
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`
- Finally send the owner ONE SendUserMessage: both titles, go-live times, one-line summaries and captions, plus the 2 mp4s (SendUserFile, proactive). Say he can reply "cancel A" or "cancel B".
- If something blocks you (a connector, the Action, vidIQ, usage limits), finish what you can, send him a short message saying what broke, and stop. Never retry a voice generation.

## Already scheduled (done 15 Dec, 00:04 UK)
- 15 Dec 12:30: What If Everything You Ordered Arrived 10x Bigger? (vidIQ post 2fac0671-ca62-4f4c-8f77-85c38c47c23e)
- 15 Dec 18:30: $1 Million Now or a Penny That Doubles? (post 3e1aaca9-38bc-4112-a97d-0a8871b858f7)
- 16 Dec 12:30: Every Door (post 54e83358-687a-4100-bb87-98cbd75d8e7c; YouTube upload published at the 08:10 UK limit reset)
- **So the 15 Dec night run makes ONLY ONE video, for 16 Dec 18:30** ("Anything you say comes true"). From 16 Dec on, make 2 a night as above.
- vidIQ free plan: max 3 YouTube uploads per day, resetting at midnight Pacific (08:00 UK). The upload counts when you call publish, not at the go-live time.

## TOPIC RULE (owner approved 15 Dec 22:35: "Yes make a new topic rule 100%"). This overrides the topic lines above.
Based on the deep analysis of 46 YouTube Shorts + 50 TikToks (dashboard https://claude.ai/artifact/T32xSu5ExFDEtm2BM3hCdZ):
- **Pick "YOU" science/world what-ifs with stakes:** a crazy change to your body, the world or physics that happens to YOU, with a clock or a danger in the first line.
  - Winners on BOTH apps: "Your bones just disappeared… you've got 10 seconds" (TT 3.3K), "1,000,000x stronger" (TT 3.3K), "$1 every time someone says your name" (TT 3.6K), "IQ of 1,000" (YT 2.2K), "What if it rained for 100 years" (YT 2.9K), "You've never actually touched anything" (YT 5.3K).
  - Good next ideas: your skin turns see-through, gravity flips for 10 seconds, the Moon disappears tonight, you stop needing sleep, the oceans drain for a day, you can't feel pain.
- **Avoid** pure space-planet facts (YouTube only, TikTok flop), "nice" superpower fantasies with no danger (freeze time, swap lives, lies glow red: floor on both), and long videos.
- **First line** = the stakes, impossible-sounding, with no set-up ("Your bones just disappeared… and you've got ten seconds").
- **End** with a PICK-ONE question ("Would you keep it or take the cure?", "A or B?"). Penny's choice ending got the most comments of the new batch.
- **TikTok caption = the hook line itself** + the pick-one question + max 5 hashtags ending #fyp. Example: "Your bones just disappeared… you've got 10 seconds 🦴 Keep fighting or give up? #whatif #science #animation #fyp". Not a plain "Which would YOU…?" line.
- **YouTube title** = the same hook in title case with an emoji.
- Still Jake, the clean simple look, funny payoff, 30-55s.
- **vidIQ moved to a NEW account on 15 Dec** (2,000 credits a month, TikTok + YouTube reconnected). Old post IDs above are gone. Research tools are affordable now: use `vidiq_tiktok_my_post_analytics` (5 credits) and `vidiq_user_videos` (5) each night to check what's working.

## COMPETITOR RESEARCH RULES (15 Dec 23:00; full doc https://claude.ai/artifact/NeaVGyZUNcKHU44UR6cjkP). These add to the topic rule above.
- **Title shapes that win in our niche:** "What If [X] Happened/Disappeared For [5/10] Seconds" and "What If You [extreme change] For [time]" / "…Every Day/Hour" with a counter.
  - Molli Kroni (48.5K subs) "What If Time Stopped For 5 Seconds" has 16.4M views. Small channels (78-1.3K subs) broke out 10-14x with "for 5/10 seconds".
  - NEVER reuse a competitor's exact topic.
- **Script shape** (from transcripts of 16.4M, 9.4M and 7x-breakout videos):
  - Line 1 already IS the twist; no "imagine" or "have you ever wondered".
  - A new consequence for YOU every 3-5s, using real science said simply.
  - Sensory, everyday details (coffee, sneakers, mom's hug).
  - A COST halfway through (the power turns on you).
  - Escalating counter where it fits (Day 1… Day 20 / 10x… 1000x).
  - End on a callback joke OR a two-option choice. Never a summary.
- **Length:** aim for 55-65 seconds (one cut for both apps). TikTok's what-if breakouts this month are 1-4 min, Creator Rewards needs 60s+, and Molli Kroni's YouTube hits are 45-60s.
- **Frame 1:** the premise visual PLUS the title question as big on-screen text (our stayed-to-watch is about 50-60%; the next test pool needs about 70%).
- **Topic list for the next 2 weeks** is in the doc. Work through it in order unless the nightly research finds something hotter:
  hair 1m/hour, see-through skin 10s, 1 year younger every day, 1-hour day, sneeze at speed of sound, weight doubles every hour, hear everything within 10 miles, Moon as close as a plane, teaspoon of a dead star, heart 10x faster for a day, mirrors 10s late, snow upwards for a day, taste colours, shadow moves on its own.

## vidIQ PLAYBOOK (tested 16 Dec on the new account: 2,000 credits a month, resets 15th; budget about 50 credits a night)
Every night, in this order:
1. **Research (about 20 credits):**
   - `vidiq_youtube_video_idea` (channelId, videoFormat short, topic "what if science hypothetical you"; FREE) then `vidiq_job_poll`. It returns this week's breakout what-if Shorts with multiples and transcripts, plus our channel's title habits. Read `topic_videos`.
   - `vidiq_outliers` (short, thisWeek, keyword "what if").
   - `vidiq_instagram_tiktok_outlier_search` (what-if animation, sort outlier_score).
   - `vidiq_tiktok_my_post_analytics` (platformAccountId `_000xekwwujRcF9FzYV6QGx029f8sXcCFRgN`, limit 20).
   - `vidiq_user_videos` (our last 20 Shorts).
   - Optional, when a breakout looks copyable: `vidiq_video_transcript` (5).
2. **Title check:** `vidiq_score_title` (5, type short) on 2 options, and keep the higher. Statement hooks scored a bit higher than questions ("Your Hair Now Grows 1 Metre Every Hour…" 92 vs "What If Your Hair Grew…?" 89).
3. **PRE-PUBLISH CHECK, the most useful tool found:** after rendering, `vidiq_video_upload` the mp4 (free), then `vidiq_view_forecast` with `videoUrl` + videoFormat short + title + platformAccountId UCzejUhr-YNqRjNcxZeXGPuA (15 credits; poll `vidiq_job_poll`).
   - It reads the frames and audio and returns a content score, timed "moments to fix" and opening fixes.
   - Example: Every Door scored 57/100 and was flagged "first 3 seconds are static… add motion / have the character react immediately" plus "too much text to scan at 0:00-0:01".
   - Rule: if any HIGH-impact fix is about the opening, fix it and re-render the first shot before scheduling (one fix round only). Log the score in HISTORY.md.
4. **Don't use:**
   - `vidiq_keyword_research` rising (it returned AI and gaming noise for "what if").
   - `vidiq_view_forecast` with only a postUrl on a scheduled video (no inputs, useless).
   - `vidiq_channel_analytics_extended` (needs the vidIQ browser extension on the owner's computer; not installed).
- **Audience (YouTube, 28 days):**
  - 62% male. Ages: 13-17 21%, 18-24 10%, 25-34 24%, 35-44 28%.
  - Top countries: GB 19.8K and US 18.1K views, then PH, IN, MY, CA, AU. So keep jokes universal, not teen-only.
- **Posting times** (subscriber activity, UTC = UK in winter): best windows Wed 12-15, Tue 18-21 and 21-24. 12:30 and 18:30 are right.
- **What viewers in this niche ask for:** "Part 2 / make this a series" (most common request), and complaints about scripts that "sound like they came straight out of a prompt" and "copy cat videos".
  - So: when a video beats 1.5x our median, make a Part 2 within 2 days.
  - Write in a natural, specific voice, and never clone a competitor's script.
- **Breakout what-ifs this week** (from video_idea, as angle ideas, never copies):
  - "What if there was a floor 9000?" (232x)
  - "What If You Never Stopped Charging Your Phone?" (42x; escalating %)
  - "What If You Found a Black Hole in Your Pocket?" (70x)
  - "What Happens If You Drop Mount Everest?" (88x)
  - "What If You Couldn't Blink?" (50x)
  - "What if you could add ONE zero to your hearing" (20x)
  - "$1,000,000 to Outrun a T-Rex… Which One Are You Picking?" (choice)
  - "Realistic superpower" what-ifs (laser eyes, iron suit) are huge too, but NEVER use a named or copyrighted character: make it a generic power.

## DONE, do NOT remake: the octopus video was made on 16 Dec 01:10 from vidIQ's own script (jobs/next-octopus, media/octopus-v2.mp4, vidIQ draft 0baefb01-42ce-4036-bd83-28ce11146ba3 planned for 17 Dec 12:30, awaiting the owner's yes). Old queue note kept below for reference:
- Make it in our format: **"What If You Had Three Hearts Like An Octopus?"** It's a "you" body what-if with a twist, a 55-65s clean-look video.
- FACT CHECK before writing:
  - Octopuses do have 3 hearts: 2 branchial hearts pump blood through the gills, 1 systemic heart pumps it round the body.
  - It's the SYSTEMIC heart that stops beating while it swims, which is why swimming tires it and it prefers crawling.
  - vidIQ's suggested hook "two stop beating when it swims" is WRONG: don't use it.
  - The blood is blue (copper-based haemocyanin). Web-check all of these and put the sources in jobs/<slot>/sources.md.
- Funny angle:
  - You get 2 extra hearts, then super stamina, then blue blood at the doctor's.
  - Twist: your main heart stops every time you go swimming, so you have to crawl across the pool.
  - Ending choice: "Keep three hearts and never swim again, or stay normal?"
- Title options to score: "You Just Got Two Extra Hearts…" / "What If You Had Three Hearts Like An Octopus?"

## STANDING RULE (owner, 16 Dec 01:14): "I don't have to say yes bro, just post any vids you build, you're still running the channel."
- Any video Claude builds, nightly or on request, gets scheduled into the next free 12:30/18:30 slot without asking.
- Octopus (vidIQ post 0baefb01-42ce-4036-bd83-28ce11146ba3) takes **17 Dec 12:30**, so the **16 Dec night run makes ONLY ONE video, for 17 Dec 18:30**.
- If vidIQ asks for "YouTube verification" when publishing, send the owner the link it returns (he must open it himself and tick every box), then retry.

## OWNER'S vidIQ SCRIPT PICKS (16 Dec 01:19): use these before inventing topics
1. **Christmas Moon** (TIME-SENSITIVE: must go live by Tue 22 Dec 18:30). FACT FIX: the full moon is NOT on Christmas Day this year. It peaks 24 Dec 01:28 GMT (23 Dec in the US). It's a SUPERMOON, the closest full moon since Jan 2018 (Farmer's Almanac, Sky at Night). The last Christmas Day full moon was 2015 and the next is 2034 (NASA). Rewrite the hook around "the biggest full moon in 9 years lands on Christmas Eve". Keep vidIQ's structure and close.
2. **Why you can't tickle yourself**: strong, with a "try it right now" moment, and body facts do well on TikTok. Keep vidIQ's script (cerebellum prediction).
3. **Stomach lining renews every few days**: OK. Hedge "dissolve metal" to "strong enough to eat through some metals". Use as a backup.
- SKIP: the 4th dimension and the speed/time ones (too abstract to show cleanly, and overdone).

## LOCKED DATES for the owner's picks (owner OK'd 16 Dec 01:22)
- Wed 16 Dec night run → TICKLE → goes live Thu 17 Dec 18:30 (the only video made that night) [DONE, post 7a3e086c]
- Thu 17 Dec night run → CHRISTMAS MOON (Fri 18 Dec 12:30) + STOMACH LINING (Fri 18 Dec 18:30)
- Sat 19 Dec onward: back to the normal topic research.

## SCRIPT STYLE: LOCKED (owner, 16 Dec 01:23). Every script I write from now on matches the owner's vidIQ scripts
Reference examples: jobs/next-octopus/script_plain.txt plus the 5 scripts sent on 16 Dec (tickle, moon, stomach, 4D, speed).
Write it in this exact 6-part shape:
1. HOOK: one short line, either a shocking fact or a direct "Why can't you…?" / "What would happen if…?" question.
2. SETUP: what most people think, or what you've already tried ("You've probably tried…", "Most people think…").
3. UNEXPECTED ACTION: the turn. Something is secretly going on ("Your brain is actually playing a trick on you").
4. EXPLANATION: 2-4 plain sentences on the real science. Name the real thing (cerebellum, 29.5-day cycle) but explain it simply.
5. PAYOFF: one line that reframes it ("Tickle is fundamentally about surprise…").
6. CLOSE: a question to the viewer, or a "try it right now" dare.
Tone: calm, clear and confident, like a smart friend explaining. Short sentences. No forced jokes, no slang, no "Part 2", no overhyped words. One topic only, explained properly, not a list of facts. This REPLACES the older "crazy funny what-if with Jake" script format (the visual look stays clean and simple).

## FIRST BREAKOUT (17 Dec 10:25): "Everything You Said Came True" (D9AFsXCECBI)
6,874 views, 189 likes (27.5 per 1K, the best ever), 18 comments in about 16h. The owner says about 70% stayed to watch.
Why it worked: 40s (short), a funny "what if" with Jake, simple clean visuals, an instant premise. The title was renamed to "The Worst Thing You Could Say If It Came True 😱".
RULE: do NOT drop the funny what-if format. ALTERNATE it: one science explainer (owner's 6-part style) + one funny "what if you…" (same 6-part bones: hook, setup, twist, explanation of the consequences, payoff, pick-one/question close) every day. Keep it 40-50s. Make a follow-up idea in the same vein soon (e.g. "Anything you draw becomes real" was done; try "Every lie you tell appears on your forehead" or "Whatever you wish for, your enemy gets double").
- TITLES: the owner used vidIQ's suggested title on the breakout ("The Worst Thing You Could Say If It Came True 😱 #shorts #whatif #funny"). Every night, run vidiq_score_title on 2-3 options and use the best. Lead with curiosity or danger ("The Worst…", "Why Can't You…"). 2-3 hashtags in the title are OK.

## NEW LOOK IN PROGRESS: 3D Blender style (owner, 17 Dec 11:36)
The owner loved the round-2 Blender test (engine/blender/: a real 3D world, wet reflective floor, flat cartoon card-characters standing in it, crowd, DOF, moving camera, Freestyle outlines). He PREFERS the fully built 3D background over AI-painted plates ("nothing can move in the back"). NO AI image credits for backgrounds.
To fix before using it: the main character is still too big, and he should hold the sword with TWO hands. Characters: wl2.py (big white heads).
Do NOT switch the nightly videos to this look until the owner says so.

## 17 Dec 12:04: 3D test verdict (owner): NOT good enough
The moon 3D hook was pixelated (rendered too small and upscaled), the moon was blown out, and worst of all the visuals didn't explain the script (it just zoomed into people on a Christmas street). The 3D style is paused. Keep the clean 2D style for nightly videos.
RULE (again, hardest rule): every shot must SHOW what the line says. E.g. "biggest full moon in nine years" = a normal moon next to a bigger one with "+14%" or a calendar flipping 2018 to 2026. "oval orbit" = a diagram of Earth and the moon on an oval with "CLOSE" and "FAR". Never just atmosphere.
CHRISTMAS MOON VOICEOVER ALREADY EXISTS: jobs/next-moon/raw.mp3 (53.8s, Daniel, made 17 Dec). Do NOT generate a new one; reuse it tonight. The script is jobs/next-moon/script_plain.txt.

## OWNER'S PC RENDERER (RTX 3060), set up 17 Dec
Folder: C:\Users\emily\OneDrive\Desktop\watchlumo (device desktop-4bkp29d). Files: engine/pc/.
Once the owner has run install_watcher.bat, a Windows task checks the folder every minute. To render: write <job>.py (+ tex/) into the folder, then write go.txt containing just the job filename. Watch log.txt / progress.txt / DONE.txt, then stage the frames back. The PC must be on and the Claude desktop app open. If it's not reachable, fall back to the cloud 2D style.

## 17 Dec 15:20: CHRISTMAS MOON IS BEING MADE NOW IN 3D (owner: "make the full vid rn")
Rendering on the owner's PC with EEVEE (engine/pc/moon_full.py). I'll schedule it myself for Fri 18 Dec 12:30 (YT + TikTok).
TONIGHT'S RUN: do NOT make the moon video. Check vidIQ/YouTube: if the moon is already scheduled for Fri 12:30, make ONLY the stomach video (Fri 18:30). If the moon is somehow NOT scheduled, make the moon in 2D from jobs/next-moon/raw.mp3 for 12:30 as a fallback.

## 17 Dec 16:05: CHRISTMAS MOON 3D: DONE + SCHEDULED
YouTube 1GGzDq6-IYs + TikTok, both Fri 18 Dec 12:30 UK (vidIQ post 82b53daf). TONIGHT: make ONLY the stomach video (Fri 18:30). Do not remake the moon.
PC 3D pipeline that worked: write job .py + tex into the PC folder → go.txt → EEVEE renders frames (~1.2-2.2 s/frame) → go.txt encode_full.py → stage moon_full_raw.mp4 → finish_full.py (captions, labels, VO, sfx) here.

## 17 Dec 15:43: OWNER VERDICT: 3D STYLE DROPPED. Keep the old clean 2D style for everything.
"no point waiting that long for it to end up like that". Don't use the PC/Blender pipeline unless the owner asks again. The moon 3D video that's already scheduled for Fri 12:30 stays as it is unless the owner says to swap it.

## 17 Dec 15:57: notes for tonight's run
- The octopus TikTok got stuck twice ("TikTok is still processing"). The owner posted it by hand. Never re-send it.
- Tonight: check that the TIKTOK post for tickle (18:30 today) actually went public (vidiq_social_post_status / vidiq_tiktok_profile_videos). If it's stuck on "processing", DON'T re-send it: tell the owner in the summary message and attach the mp4 so he can post it by hand.
- Apply vidIQ's moon feedback to the stomach video: ONE big clear hook line on frame 1 (no stacked labels), and show the main subject (the stomach + acid) in the first second.

## 17 Dec 20:20: TIKTOK AUTO-POSTING IS BROKEN. Do NOT post to TikTok through vidIQ any more
Every vidIQ TikTok post since 17 Dec has stuck on "TikTok is still processing" and never appeared: octopus x2, tickle. The account shows as connected but posts don't go live.
NEW RULE until the owner says it's fixed: schedule YouTube ONLY through vidIQ. For TikTok, send the owner the mp4 (SendUserFile, proactive) + the exact caption + the time to post it (12:30 / 18:30). He posts by hand.
The moon TikTok (vidIQ post 82b53daf) was cancelled so it can't double-post. The owner posts it by hand Fri 12:30.

## 20 Dec: TIKTOK THROUGH vidIQ, TRYING AGAIN (owner: "I ain't doing it, I want you to"). Replaces the 17 Dec "post by hand" rule.
- Post TikToks through vidIQ again, with his saved settings (everyone, comments on, music terms accepted). Use a separate vidIQ post from YouTube's.
- The sun video was the test: it sat on "inProgress" for at least 7 minutes, then showed "completed" by about 15 minutes. So wait 25 minutes before calling a post stuck.
- "completed" only means delivered. Confirm with vidiq_tiktok_my_post_analytics. NEVER re-send a stuck one (double posts).

## 20 Dec: SOUND MIX, use engine/kit/mix.sh from now on
The old mix (loudnorm I=-14 + alimiter 0.8) kept the voice pressed against the limiter (about 10% of the last 5s on Year 3026), which vidIQ heard as a rough ending. mix.sh uses gentle compression + steady gain (about 1%). Run: mix.sh <folder with vo.wav, v.mp4, fx.wav> <out.mp4>.

## LOCKED PLAN, 22-26 Dec (owner + vidIQ agreed, 20 Dec). Two a day, YouTube + TikTok
- Tue 22: 12:30 Quicksand | 18:30 Reactions 10x faster
- Wed 23: 12:30 TONIGHT moon (3D on the owner's PC, made LAST, must be up by 12:30) | 18:30 Whale swallows you
- Thu 24: 12:30 Your dog can talk for one day | 18:30 Santa's got 30 hours
- Fri 25: 12:30 Christmas Island crabs | 18:30 Everyone can read your mind (Christmas morning)
- Sat 26: 12:30 The moon is leaving us | 18:30 Sleep paralysis (gentle, "your body has an off switch", not horror)
Scripts for dog, Santa and mind-reading were shown to him in the 20 Dec chat; the other six go to him before any voice. Each video still needs his yes before it is scheduled.
