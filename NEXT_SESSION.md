# Handoff for the next session (written 2 Dec 2026)

The owner bought usage credits and wants to crank out as many videos as possible in a FRESH chat (this one got too long and expensive).

## Locked decisions
- LOOK: the Stickadox look (LEARNINGS rule 18). Engine start point: `engine/sx_demo.py` (black round heads, big white eyes, orange hoodie hero, navy night scenes, glow rings, glowing bubbles, Poppins titles). A full multi-scene SX engine still needs building. Copy the structure of `engine/thoughts.py` (phrase-keyed shot list, per-frame animated characters, subtitles, 2-part render, soft whooshes at 0.09 amp, fx bus 0.5).
- SCRIPT FORMULA: LEARNINGS rule 17 (Stickadox study). "What if YOU had/could ___ [BIG NUMBER]" power fantasy, hook with escalating negation ("Not A. Not B. X."), Day 1/3/7/30 vivid mini-scenes, a shouted hero moment, world-scale escalation, moral-dilemma twist, countdown, and a binary CHOICE ending. 2:00-2:45 long.
- VOICE: Daniel 8GmsjNWRZ3Rk8VmRpvBZ, eleven_v4, generations_count 1.
- Rules 13 + owner feedback: ALWAYS show topics and the script and get his OK before building. He rejected these topics as not good enough: rewind 10s, never sleep, $1B tomorrow, and the 1,000,000 Thoughts script ("feel like it's shit, could be better scripts").

## What to do first in the new chat
1. Research before writing: look at what's actually breaking out right now in "what if" Shorts (vidIQ credits are ~0 until 28 Dec, so use WebSearch, and HISTORY/LEARNINGS). Stickadox's top performers for reference: IQ 1000 (1.3M), IQ 1,000,000 (1.4M), 99.999% speed of light (621K), IQ 100M (506K), 1000 years of knowledge (235K), live 10,000 years (210K), woke up 500 years in the future (149K). Weak for them: 1000 ft tall (24K), Earth 100 suns (62K).
2. Pitch 5-6 FRESH topic ideas with one-line hooks; let him pick.
3. Write the script to the formula, raise the bar (specific, surprising, emotional moments; every line makes you need the next), and get his OK.
4. Build the full SX engine once, then reuse it for every video (only scenes change).

## Analytics snapshot (2 Dec)
Older Shorts: ~1,000-5,000 views, ~50-59% engaged, 70-97% avg viewed. New uploads (Sun 35 views, Humans 5) are barely being shown: likely distribution, not retention (Sun had 42.5% of 1:43 watched). Advice given: stop deleting, post 1-2 a day consistently in ONE style.

## Ready but unposted
- jobs/last-person (stickman, /home/claude/lp/WatchLumo_LastPersonOnEarth.mp4 in the old session; re-render from engine/last_person.py if needed)
- jobs/thoughts (stickman; voice raw.mp3 + words.json reusable)

## Update 3 Dec 00:30
- The full SX engine now exists: `engine/sx.py` (reusable: characters with poses/legs, faces/moods, sets, titles, pills, bubbles, fx, camera, zoom-throughs, word subtitles) + `engine/strong.py` (first video, use as the template: shot functions + phrase-keyed shot list, `stills` contact sheet, `render a b out`). Render ~0.25 s/frame; run two halves in parallel (2 cores) ≈ 8 min for 1:50.
- New video = copy strong.py, set SXJOB, write new shot functions; reuse sets (city_night, bedroom, kitchen, park, dusk_bridge, lab, space, home_hall).
