# START HERE (written 18 Dec 2026 for a fresh Claude account)

You are helping Elijah (UK, the owner) run **WatchLumo**, a YouTube Shorts + TikTok channel (@WatchLumoo, YouTube channel UCzejUhr-YNqRjNcxZeXGPuA). He wants direct, practical answers and short messages.

## Read these, in this order
1. **This file** (the latest state + the rules that matter most right now)
2. `NIGHTLY.md`: the standing orders, posting setup and vidIQ playbook (some older parts are overridden below)
3. `LEARNINGS.md`: the end has the newest lessons (17-18 Dec)
4. `HISTORY.md`: every video made (never repeat a topic)

## What is working (18 Dec): COPY THIS
Two breakouts, both about 70% stayed-to-watch (normal is about 50%):
- **"The Worst Thing You Could Say If It Came True 😱"** (16 Dec): 11K+ views, 207 likes. Funny what-if with Jake (kid in an orange hoodie). Script: `jobs/next-say/script_idea.txt`. Build: `engine/kit/say.py`.
- **"Don't miss the biggest moon in 9 years! 🎄"** (18 Dec, 3D style rendered on the owner's PC): climbing fast, about 1 like per 9 views (best ever).

Why they won: the premise is clear in second 1 and it's about YOU; the payoff is a feeling (funny / exciting, something to do), not a lesson; one simple idea; a reason to stay to the end.

## RULES RIGHT NOW (owner, 18 Dec)
- Every video is either a **FUNNY "What if YOU…"** (Jake, like Came True) or a **TIMELY "don't miss it / this is happening to you"** hook (like the moon). **No calm science explainers** (tickle, octopus, stomach all flopped at about 1.1K).
- **Visuals: SUPER SIMPLE like Came True.** One clear picture per line, plain soft background, calm gentle camera (one slow move per shot). **NO jump cuts, NO tilting/bouncing, NO busy effects.** The owner hated the bouncy wish video.
- Claude writes the scripts (the owner said Claude's are the best). Use vidIQ for research, title scoring and the length check, but don't chase the vidIQ "content score": it is noisy (the same video scored 45 → 38 → 37) and made the videos worse.
- **Pitch 3-4 topics first and let the owner pick before building.** Don't build things he hasn't picked. Save usage: build each video once, at most one vidIQ check.
- Voice: ElevenLabs Daniel `8GmsjNWRZ3Rk8VmRpvBZ`, model `eleven_v4`, generations_count 1, ONE generation per script (never retry). Say "mom", never "mum". Never scary, no UK mentions.
- Titles: keep them clean for people; hashtags go in the description.

## Posting
- **YouTube:** schedule through vidIQ (`vidiq_video_upload` the mp4 from the `media` branch raw URL → `vidiq_social_post_draft_create` → `vidiq_social_post_publish`). Slots: 12:30 and 18:30 UK. Max 3 YouTube uploads a day.
- **TikTok via vidIQ is BROKEN since 17 Dec** (posts stick on "TikTok is still processing"; the account shows connected). **The owner posts TikToks by hand:** send him the mp4 (SendUserFile) + the exact caption + the time.
- Never touch the "Motion Detected Part 2" draft (7fff37a7-1b5a-4b41-a5f7-c49ae2561338).
- Unpublished vidIQ draft "Worst Wish" (cf27fc82-...): the owner said the video is bad. Leave it unpublished.

## How videos get made (tech)
- Setup: clone the repo, `bash setup.sh`, copy `engine/kit` to `/home/claude/kit`, `pip install --break-system-packages cairocffi` if missing.
- Engine: `engine/kit` (2D cairo). Start from `say.py` (the winner). `stomach.py` / `wish.py` are newer files, but their camera is too bouncy, so copy say.py's camera instead.
- Audio: ElevenLabs returns a link the workspace can't download, so write it to `jobs/<slot>/audio_url.txt` and push; the GitHub Action `fetch-audio` commits `raw.mp3`. The ElevenLabs status result also includes word timings, so save them as `words.json`.
- Render: two halves in parallel (`python3 <file>.py f0 f1 out.mp4`), concat, then mix (voice loudnorm I=-14, FX 0.6, alimiter 0.8). Put the mp4 on the `media` branch.

## Queue / next up
1. **Moon follow-up, "TONIGHT is the night 🌕"**: goes live 23 Dec (the full moon peaks 24 Dec 01:28 GMT, a supermoon, the closest since 2018). Same moon look and voice.
2. Pitch the owner 2 funny + 2 timely topics. Ideas: "What if everything you thought appeared above your head"; "The shortest day of the year is Monday" (winter solstice 21 Dec); cheese plan in `jobs/2026-12-18-cheese/PLAN.md`.
3. On hold: owner's vidIQ sodium script (`jobs/next-sodium/`). It's the explainer type, so ask before making it.

## Owner's other notes
- Owner's PC has an RTX 3060 render watcher (see NIGHTLY.md, "OWNER'S PC RENDERER"). The moon 3D was made there. Only use it if he asks.
- He's watching usage closely: be efficient, no wasted re-renders.

## STATE AT 20 Dec 21:45 (all of 21-26 Dec is scheduled, nothing left to build)
- Mon 21: 12:30 Never Slept | 18:30 Year 3026
- Tue 22: 12:30 Quicksand | 18:30 Reactions 10x
- Wed 23: 12:30 TONIGHT moon (3D, owner's PC; YT post 7d9705d4 = IYeD4iTS2W0, TikTok post f1f0aad6) | 18:30 Whale
- Thu 24: 12:30 Dog talks | 18:30 Santa 30 hours
- Fri 25: 12:30 Christmas Island crabs | 18:30 Read your mind
- Sat 26: 12:30 Moon leaving us | 18:30 Off switch (sleep paralysis) | + Christmas Time Loop LONG (owner moved it here himself; 3 YouTube = the daily max)
- Next open slot: Sun 27 Dec. Pitched ideas waiting: Ethiopia still in 2019 (Thu 31 Dec), New Year twice (Wed 30 Dec), closest to the Sun (Fri 1 Jan), Quadrantids (Sat 2 Jan). See EVENTS.md.
- TikTok goes through vidIQ again (20 Dec rule), separate post from YouTube.
- 20 Dec 22:00 owner: "Never do the auto runs in this chat, make sure this is always our chat." Nightly 2-Shorts task (trig_01PManUtTvrPBhWNAX6ANFPK) turned OFF: the week is fully scheduled and another run would have doubled up Tue 22. Only the 19:36 events research task is still on (research + pitch only, own session). The owner's main chat is session_01CCxDQsQTibMMF2KbzMRd7X.
