# WatchLumo LEARNINGS (the system teaches itself here)

Every run reads this before picking a topic. Step 1a of CLAUDE.md updates it. Newest findings go at the top of "Log". Rules in "Current rules" are the ones the runs follow; change them only when the data says so (and write why in the Log).

## Metrics (what we measure, and where)
- **Swipe score** = engaged_views / views (Windsor `youtube` connector, `get_data`, last_28d; the trial only allows 30 days back). This is the closest thing to YouTube's "stayed to watch". Glass Planet's real "stayed to watch" was 75.4%, and its swipe score is 61%.
- **Watch %** = average_view_percentage (above 100% means rewatches).
- **Subs per 1K views** = subscribers_gained / views * 1000 (this tells us if the channel is gaining fans or just views).
- **Likes per 1K views.**
- vidIQ analytics give the same and more when credits are available (refill 28 Dec).

## Current rules (learned from data)
1. **The first second decides everything.** Viewers who stay usually rewatch (Watch % is 63-79% even on weak videos, and some curves start above 100%). Weak videos lose people at the swipe, not in the middle. So every hour of effort goes into frame 1 and line 1.
2. **The impossible-claim test.** Line 1 must sound false or impossible on its own, with no context ("It rains glass sideways at five thousand miles an hour"). If it needs set-up ("Have you ever wondered why..."), rewrite it. The winners: Glass Planet, Emu War, Rats. The context-needed losers: Hot Coffee 31%, Monopoly 48%.
3. **Space builds the channel.** Glass Planet gets 4.8 subs per 1K views; the facts videos get 0-1.6. Space stays the core.
4. **Rotation** (approved by the owner 30 Nov 2026): Space Is Scary → 5 Seconds → Absurd True History (things like the Emu War, where a true story sounds made up; no WW2, no gore). Then repeat. Pick whichever of the three currently has the best swipe score more often.
10. **THE STANDARD (owner, 30 Nov 2026: 'legit perfect, all the shots and angles'):** engine/m1.py (5 seconds at the bottom of the ocean) and engine/h1.py (Molasses Flood). Copy their structure for every new video: a mini-story script, a camera move in every shot, close-ups, POV hands and feet, action poses, zoom-throughs, countdown or counters, and a reviewer pass before rendering.
9. **Visual variety (owner, 30 Nov 2026):** the videos felt 'all the same': a static camera, plain backgrounds, characters standing. Fix: CLAUDE.md 5b and engine/shots.py (camera moves every shot, close-ups, POV hands, action poses, zoom-throughs, depth layers, fewer labels).
8. **Story, not a list (owner, 30 Nov 2026):** write every script as a mini-story happening to YOU, with small, relatable, sensory moments (waking up to rain on the window, shoes sinking into grass, a smell in your room, your best friend's family leaving). Each step needs a feeling or a personal detail, not just a fact. Never a robotic 'Day 1: X. Day 3: Y.' The visuals follow the same personal moments.
7. **More scenes (owner, 30 Nov 2026):** a NEW scene or a big visual change every 1.5-2s. Never hold one screen while the voice keeps talking. Plan about 1 shot per sentence-part: for a 90s video, 40+ shots; for a 35s one, 18+. Every list in the script (tools, ingredients, names) gets one quick shot per item. Crime uses the bright 2D stickman style (the owner rejected the dark and realistic tests).
6. **Long video trigger:** when any Short passes 10K views OR the channel passes 300 subscribers, tell the owner it's time for the first long video (8-10 min, "Every Planet That Could Kill You", reusing Short research and visuals). Until then, Shorts only (owner agreed 30 Nov 2026).
5. **Score bar:** swipe score ≥ 55% is a hit, under 45% is a miss. Copy what hits; drop formats that miss twice.

11. **THE SCRIPT FORMULA (owner, 1 Dec 2026, Cotton Candy Planet: "that script is elite"):** engine/cc1.py + jobs/2026-12-01-0050. Every script follows these beats:
   1. HOOK = something cute, familiar or harmless made impossible ("a planet as light as COTTON CANDY"). Frame 1 shows that exact thing.
   2. BAIT = "Imagine you're there." Put the viewer inside it straight away.
   3. FUN BEAT = a relatable, sensory moment (grab a handful, soft "just like at the fair"). They're enjoying it.
   4. TURN = "But then you look down..." The mood flips to danger in one line (no ground, you start sinking).
   5. ONE REAL FACT, as simple numbers: the name (Kepler-51), then ONE comparison anyone gets (as big as Jupiter, 100x lighter). Show it as a picture (balance scale).
   6. TWIST + IMAGE ENDING: a callback to the familiar thing ("like cotton candy in the rain") that loops back to the hook.
   Rules: one thread only (no side facts like "it also orbits backwards"; owner said the ruby script was "all over the place"). The visuals follow the story literally: space, zoom in, standing, eating, looking down, sinking. About 100 to 115 words, about 35s.

12. **REFERENCE: "Humans might not be from Earth" (Instagram, 50K likes, 61s), studied 1 Dec 2026.** What it does that we don't:
   - The topic is about the VIEWER ("your body", "the sun burns you", "food makes you sick"), so they check it against themselves. It's debatable, which drives comments and shares.
   - Captions show ONE WORD at a time in the centre (works with the sound off). We have no word captions: ADD THEM (centre, white, bold, under the main image).
   - Minimal look: dark navy space, one glowing hologram-blue icon per beat (human outline, burger, sun, Earth), a small blue label tag above, a new icon every 1 to 1.5s, everything centred.
   - Narration is dense and continuous, with no pauses.
   - It ends on an open loop and a CTA ("follow the page to find out about..."), which turns viewers into followers.
   Next tests: a "you" topic (your body or your brain plus space), word-by-word captions, a follow CTA on the last line, and keep facts honest (hedge fringe ideas).

13. **ASK BEFORE BUILDING (owner, 1 Dec 2026):** never pick a topic and build it without his OK. First send him 3 to 4 topic options with their hook lines, and build only the one he picks. He also wants MASS-APPEAL topics that everyone already cares about (your body, sleep, death, the Moon or Sun disappearing, black holes and you, money, phones). Obscure space facts (Sgr B2 'raspberry cloud', HAT-P-7b) are "cool but most people won't care".

14. **NEW DIRECTION (owner, 1 Dec 2026 23:09):** "professional, slow and clean, better details, not blocky; scripts must be professional." Chosen: CALM DOCUMENTARY narration (measured, no slang or jokey lines). Visual recommendation: DETAILED ILLUSTRATION (shading, textures, rich backgrounds, slow camera drifts, no bouncy moves). Do a style-test still first and get his OK before making full videos in it.

## Scoreboard (last 28 days, Windsor, pulled 2026-11-30)
| Video | Views | Swipe score | Watch % | Likes/1K | Subs/1K |
|---|---|---|---|---|---|
| Planet Where It Rains Glass | 2090 | 61.1% | 63.2% | 24.9 | 4.8 |
| Baby Pigeons | 1231 | 48.6% | 64.4% | 21.9 | 1.6 |
| Casinos No Clocks | 1251 | 48.2% | 78.7% | 19.2 | 0.0 |
| Nicotine Never Existed | 1176 | 47.3% | 75.7% | 27.2 | 0.9 |
Older (YouTube Studio screenshots, "stayed to watch"): Glass 75.4%, Emu War 62.8%, Rats 60.6%, Eiffel 56.2%, Casinos 53%, Voyager 52.4%, Pigeons 51.8%, Nicotine 50.4%, Monopoly 48.4%, Hot Coffee 31.1%. Channel average 56.9%.
Not in Windsor yet (data lags 2-3 days): KELT-9b, Iron rain, Jupiter, Rogue planets, Earth stopped spinning. Score these on the next review.


## Scoreboard update (Windsor last_28d, pulled 2026-12-15 nightly)
| Video | Views | Swipe | Watch % | Likes/1K |
|---|---|---|---|---|
| You've Never Actually Touched Anything | 5330 | 59.5% | 75.4% | 9.6 |
| Planet Where It Rains Glass | 4537 | 59.0% | 81.0% | 17.0 |
| What If It Rained for 100 Years | 2879 | 51.3% | 86.0% | 6.9 |
| It Rains Diamonds On Neptune | 2264 | 55.7% | 82.5% | 16.8 |
| What If Your IQ Was 1,000? | 2188 | 53.6% | 109.5% | 15.5 |
| What If Every Lie Glowed Red? | 1256 | 57.4% | 64.7% | 22.3 |
| Camera Says Someone's In The Living Room | 1165 | 51.5% | 67.2% | 20.6 (17 comments) |
| What If You Could Freeze Time? | 755 | 47.7% | 61.0% | 9.3 |
Note: the nightly what-if series (from 14 Dec) is not in Windsor yet; score it next run.


## FULL REVIEW 21 Dec 2026 (Windsor YT last_28d + TikTok @watchlumo + vidIQ outliers)
YouTube last 28 days: 130.7K views, 152 subs gained (Moon alone: 41.9K views, 39 subs).
| Video | Views | Swipe | Watch % | Likes/1K | Subs |
|---|---|---|---|---|---|
| Don't miss the biggest moon in 9 years (timely sky event) | 41,866 | 61% | 82% | 24.0 | 39 |
| The Worst Thing You Could Say If It Came True (funny what-if) | 11,350 | 52% | 113% | 18.2 | 17 |
| You've Never Actually Touched Anything | 5,332 | 60% | 75% | 9.6 | 5 |
| Planet Where It Rains Glass | 4,556 | 59% | 81% | 16.9 | 14 |
| everything else | ~1,000-2,900 each | | | | |
TikTok: Longest Night Tomorrow (timely, bedroom, "what time would you fall asleep?") 52.7K views, 2.5K likes, 248 shares, 207 saves. Everything else 200-2.5K. The same Moon video that did 41.9K on YT did only 627 on TikTok (posted 6 days before the event; TikTok wants it the day before / "tomorrow").
Outliers this month (space Shorts): "Don't miss these December sky events" lists 878K and 213K, "Final sky events of December" 28.8K at 9x, Elon 1M satellites 1.6M. Solarballs-style planet characters also break out.

18. **THE WINNING FORMULA (data, 21 Dec):** a REAL date coming up + "you" at home + a sky/space thing + a question to answer in comments. Moon (YT 41.9K) and Longest Night (TikTok 52.7K) are 10-40x everything else. Post it 1 day before the event ("TOMORROW..."), on both platforms the same day.
19. **Second best: funny personal what-if with a payoff** ("Worst thing you could say if it came true" 11.4K, 113% watch = rewatches).
20. **Upcoming dates to hit:** New Year's Eve/first sunrise of 2027; Quadrantids night of 3/4 Jan 2027 (up to ~80/hr, dark sky); perihelion 3 Jan (scheduled); Wolf Moon 22 Jan = only supermoon of 2027; Jupiter opposition 11 Feb.
21. **Thumbnail = first frame (owner, 21 Dec).**

## Log
- 2026-12-27 Weekly research: YT last 28d (Windsor, posts to 24 Dec): TONIGHT moon 58.1K (12.8 likes/1K), Biggest moon 54.1K, Year 3026 28.1K (620 likes), Came True 11.4K; last week's floor videos 1.1-2.5K (Santa 30 Hours 1.1K, 2 likes = worst; Dog 89 Words 2.5K best non-event). TikTok: TONIGHT moon only 4K vs 58K on YT, and 23-27 Dec posts 59-790 views, so TikTok is cold outside "tomorrow/day before" sky posts. Sky-date lane now 3 for 3 on YT. vidIQ outliers: "sky events of 2027" list Shorts are exploding this week (682K in 18h, 111K in a day from a 439-sub channel, 1.5M for January 2027): a list of real dates is the format of the moment through New Year. Pitched: 2027 sky calendar (Wolf Moon 22 Jan, Jupiter 10-11 Feb, eclipse 2 Aug until 2114), darkest morning (latest sunrise ~1-2 Jan), Wolf Moon pair 19/21 Jan, Lunar New Year + ring of fire 6 Feb.
- 2026-12-21: full review (see FULL REVIEW). Timely sky events win by 10-40x; funny what-ifs second; obscure facts ~1K.
- 2026-11-30: First self-review. Windsor confirmed as the WatchLumo channel. Glass Planet still leads on every metric that matters (swipe score and subs). The three facts videos have high Watch % but a weak swipe score, so their hooks fail and not their middles. Set rules 1-5 above.

15. **LOCKED STYLE (owner, 2 Dec 2026: "that style is now it, keep it"):** the "Sun Never Set" look. Calm documentary narration (Daniel voice 8GmsjNWRZ3Rk8VmRpvBZ, eleven_v4), 1:30-2:00 "What if ___?" story following ONE named character through time (Stickadox-style arc: hook question → big one-word card → "imagine waking up" → fun → problems escalate → science twist → years later, old character + grandchild → ending question for comments). Visuals: engine/sun_v2.py (built on sun_full.py + sun_demo.py): warm graded flat-illustration sets built once at 2x, slow camera moves, front-view characters from person() (hair, hoodie, jeans, trainers, hands, simple faces), sparing navy pill labels, big Poppins word cards, bottom phrase subtitles, soft whooshes only. A full 1:43 video cost about 7% of the weekly Pro limit.
16. **Motion + pacing (owner, 2 Dec 2026, on Sun v1: "images not moving, want more scenes, whoosh way too loud"):** a new shot every 2-3 s (~35 for 1:43), reusing each set with different framings (wide, then close on the clock/sign/face). Characters are drawn EVERY frame as actors (walking, waving, blinking, breathing, crowds moving, gauges rising), never baked still. Whooshes: soft band-passed air at about 0.1 amplitude, fx bus 0.5.

17. **STICKADOX STUDY (2 Dec 2026, vidIQ data + transcript). Channel started ~1 Nov 2026, 61 Shorts in a month (~2/day), now 14.4K subs.**
- Top: "What If You Had an IQ of 1000" 1.3M views (393x breakout, 2,182 comments), "IQ Reached 1,000,000" 1.4M, then sequels 100M (506K), 10M (129K), 1B: they milk a winner with escalating-number sequels.
- PERSONAL POWER fantasies ("What if YOU had/could ___") massively beat nature/space disasters (Earth 100 suns 62K, sun disappeared 51K, 1000 ft tall only 24K). Every title has a BIG NUMBER. All 2:00-3:00 long.
- Winning script formula (IQ 1000):
  1. Hook: "What if you woke up tomorrow with X? Not A. Not B. X." (escalating negation works, data beats taste)
  2. "Day one." Time markers (Day 1 / 3 / 7 / 30) but each is a vivid mini-SCENE, not a list item.
  3. Concrete power-fantasy moments (chess vs grandmasters, spotting errors in a 600-page textbook).
  4. A hero moment with shouted dialogue ("EVERYONE, GET OUT!" building collapses, 20 saved).
  5. Escalation to world-scale (billion-dollar company, world knows your name).
  6. TWIST = a moral dilemma with a catch (AI saves millions but watches everyone forever).
  7. Countdown "10... 9... 8... 3, 2, 1" for tension.
  8. Ending = a binary CHOICE ("Would you activate it or destroy it?"), which drives comments.

18. **LOCKED LOOK (owner, 2 Dec 2026: "way better"): the Stickadox look.** Black round heads with big white oval eyes, small black pupils, white brows and mouth; main character in an ORANGE hoodie (226,92,52), thin black legs, white trainers; side characters in muted blue/purple hoodies; moody navy/purple night gradients, stars, lit city skylines; soft glow rings around heads (cyan = curious, orange/red = danger); glowing navy thought/speech bubbles; Poppins Bold titles in cream + warm yellow with glow. Engine: engine/sx_demo.py (look) + engine/sx_thoughts.py (full video). Scripts follow rule 17 (Stickadox formula). Replaces the documentary (rule 15) and stickman looks.

19. **OWNER'S GOLD STANDARD (5 Dec 2026): "What if your life had a battery percentage?" (Stickadox, 73s, ref NzoVMe67nps).** Owner: "visuals unbelievable, concept is class". Why it works, and why our power-fantasy lists ("Faster") felt "poor, not fun":
- CONCEPT = one simple, original RULE with a visible NUMBER (a battery % over every head; at 0% you die). Not a superpower montage.
- It's a MYSTERY the viewer solves with "you": see the number -> everyone has one (neighbour 64%, best friend 91%, MUM 32%) -> a stranger hits 1% and drops = proof it's real (~33s) -> EXPERIMENTS in threes (sleep 12h: nothing / exercise: nothing / healthiest meal: nothing) -> the discovery (an argument with your boss: 87% -> 86%; extreme stress costs battery, PERMANENTLY) -> you change your life, it still drains -> open ending ("Day 5", 78%), begging for part 2.
- Calm, plain narration. No jokes, no shouting, no hero rescue, no "Day 3" jumps for their own sake.
- VISUALS: one recurring UI motif (the battery) in almost every shot, so the number changing IS the "something new every second"; dark moody navy/brown sets with warm windows; small figure in a big set, then a big face close-up reaction every ~5-8s; full-screen clean UI cards (giant battery, "EXPERIMENT LOG" checklist that gets ticked/crossed, red "PERMANENT" stamp, "-1%" ticks); soft blur/depth of field; a glitch on "no change". Cuts every 2-3s, slow camera.
- Template for every new script: "What if [a hidden rule of life became visible as a number]?" -> discover -> everyone has one (someone you love is low) -> proof it's deadly real -> 3 experiments that fail -> the real rule (twist) -> cost -> open ending / choice.

20. **Twist endings (owner, 5 Dec 2026):** 'See them again' was 'really good' but needed 'a twist or a better end'. Fix that landed: flip who the story is about in the last line (grandad: "I know. I can see them too." ...he's looking at YOUR number: 1). Every script ends on a twist that recontextualises the whole video, not a soft emotional fade.

21. **LOOK LOCKED (owner, 6 Dec 2026): the dark battery-video look** used in "See Them Again" (engine/seeagain.py): moody navy/brown sets, glowing number motif, big face close-ups, full-screen UI cards, red/mint glow. A bright outlined "toon" test (engine/toon_test.py, copying a 3D-camera cartoon reference) was rejected as "nothing like it": our 2D code engine can't match 3D-camera productions, so don't chase that style. Revisit only with a Blender test after a usage reset.

22. **LOOK 2.0 LOCKED (owner, 6 Dec 2026: "so much better"), replaces rule 21's flat look. Engine: engine/look2.py.** Real light sources (sunset window + light shaft on the floor, lamp cones, glowing windows, add_light/shaft), warm/cool grade, vignette + grain; ONLY two shot sizes: tiny figures in big wide sets OR huge rim-lit close-ups (gold rim ring) with a heavy depth-of-field blur behind; thin stick characters in blue shirts (stick/bigface); the rule's number/date glows ABOVE the head (diegetic, like the battery). Almost no on-screen text: no title boxes, no pill labels. Detailed reusable sets: bedroom_sunset, street_dusk (add kitchen-with-lamp, city night, lab as needed).

23. **THE BLOW-UP PLAYBOOK (research, 6 Dec 2026). Every video is built to these numbers.**
- The gate is VIEWED vs SWIPED AWAY (our engaged_views/views). Industry benchmarks (not official, but they match our own data exactly): ~55% viewed = capped around 500-2K views (that's us: 47-60%), 70%+ = YouTube keeps expanding, 80%+ = viral. Target 70%+.
- Second signal: average % viewed / view duration. Loops push it over 100% (replays count as views since 31 Mar 2025). Paddy Galloway data: high-AVD Shorts massively outperform.
- YouTube (Todd Sherman): posting time and frequency don't matter, deleting/reposting is treated as spam, Shorts look for a "seed audience" and can take off later. TikTok: watch time/completion, rewatches, shares and saves outweigh likes.
- LENGTH: 30-40 seconds (Zack D. Films, 20M avg views, sub-minute animated curiosity). Our 55-60s versions sit at ~55% viewed. Cut the middle, keep setup -> one test -> twist.
- FIRST 2 SECONDS: frame 0 already moving, a face/number on screen, the hook as big on-screen text for the first ~2s (no subtitles otherwise), voice from frame 0, line 1 <= 8 words and impossible-sounding. No context, no intro.
- Something changes every ~1-1.5s for the first 5s. One open question held until the last 2 seconds; the last line/frame flows straight back into the first (loop).
- Series: when a video beats 65% viewed, make Part 2 / a sequel with a bigger number within 48h (Stickadox: IQ 1000 -> 1,000,000 -> 100M).
- Measure: 48h after each post, pull engaged/views + avg % viewed (Windsor) and log it; drop formats under 55%, double down on 65%+.

24. **VOICE LOCKED: Daniel 8GmsjNWRZ3Rk8VmRpvBZ** (owner, 6 Dec 2026, after hearing Brady vs Daniel on the same Bones script). Early TikTok signal: 1,000,000x Faster = 561 views, 44 likes (7.8% like rate, ~2x our usual) and a "cure" comment within 4h: the binary CHOICE ending gets people commenting their answer. Keep choice/twist endings.

25. **CONSTANT MOTION RULE (owner, 6 Dec 2026, angry: "basically a still image for loads of talking... how many times do I have to say").** One shot PER PHRASE (~1-1.5s, ~30+ beats per 50s), never one shot per sentence. Every phrase is shown LITERALLY as an action ("walk over" = a walk cycle, "move him" = carrying him, "for hours" = a spinning clock). Characters always animate (walk cycles, gesturing arms, head turns, jumps), plus particles, ticking numbers and a camera that tracks the action. A held picture with a slow zoom is a fail.

26. **OWN-CHANNEL SCRIPT MINING (6 Dec 2026, script word counts vs Windsor stats).**
| Script | Words | Stayed (swipe) | Avg % viewed |
|---|---|---|---|
| Rain 100 years | 142 | 51% | 86% |
| Neptune diamonds | 118 | 56% | 83% |
| Cotton candy | 111 | 57% | 71% |
| Sunscreen planet | 133 | 47% | 63% |
| Last person on Earth | 199 | 48% | 60% |
| 1,000,000x Stronger | 357 | 60% | 57% |
| Sun never set | 284 | 54% | 55% |
| 1,000,000 Thoughts | 280 | 60% | 48% |
- LENGTH drives % viewed: every 110-145-word script held 63-86%; every 200+ word script held 48-60%. Keep scripts ~110-150 words (~35-45s).
- HOOK TYPE drives stayed %: "What if YOU woke up with [huge power]" got the channel's joint-best stayed (60%) twice; "There's a planet where..." space hooks 47-57%.
- Best combo we haven't shipped yet: the 60%-stay "you + huge power" hook in a ~130-word script (Stronger's hook, Rain's length).
- TOMORROW (owner's PC on, built-in browser): research Stickadox + similar channels, hits vs flops, transcripts + views -> build the formula table.

27. **DETAILED, LITERAL SCENES IN EVERY VIDEO (owner, 6 Dec 2026: "the vid is better now with that... I want that for every vid").** Every line is shown in a real, specific, detailed place doing exactly what the voice says: "at breakfast" = the kitchen (engine/sets2.py kitchen_morning) with you seated at the table eating cereal; "at school" = the classroom_day set with kids at desks. Props and set-dressing are what let viewers imagine it. Add new sets to sets2.py whenever a script needs a place (living room, corridor, hospital, park, car...), never a vague backdrop. Long video: NOT Freeze Time (owner: "ass") - pick the long topic from research.

28. **STICKMAN MARKER STYLE LIKED (owner, 6 Dec 2026, on the Juliane Koepcke true story: "I like that style a lot, that vid's good").** Engine: `engine/juliane.py` (self-contained, the newest version of the `last_person.py` look): wobbly marker outlines that "boil", white round heads with hair variants (long/bun/curly/hard hat/hair blown up when falling), flat colours, Permanent Marker labels with ink stroke, marker subtitles at the bottom, a white pop on every cut, shake on impacts. Made with ONE shot per phrase (32 shots / 51s), every shot literal and detailed (x-ray for "broken collarbone", one bare foot for "one shoe", a blurred view for "glasses are gone", 92 heads greying out to 1). True story + this look = a strong combo. TRIAL: the owner chose to make the next few videos in this style and compare the stats against Look 2.0.

29. **DIRECTION CHECK (owner, 6 Dec 2026, after Juliane was posted: the plane flew BACKWARDS, "rookie mistake").** Anything that moves (planes, cars, boats, people walking, animals) must travel the way its nose/face points, and the background must scroll the opposite way. Stills can't show this: before sending, watch every moving shot in the real video (or render 3 frames per moving shot and compare positions). Add it to the reviewer checklist. **OWNER RULE (6 Dec 2026): everything that moves goes LEFT TO RIGHT** (faces right, travels right, background scrolls left). Planes, cars, boats, walkers, animals, falling things drifting sideways: all rightward.

30. **PACE (owner, 6 Dec 2026, on Lightning 7 Times: "a bit fast", script "could have been better").** 170 words + atempo 1.06 + 6 quick strike cards felt rushed. Next time: about 130-150 words, atempo 1.0-1.03 (no more speed-up), and fewer separate title cards (put a counter in the corner of the action shot instead).

31. **CHANNEL RESEARCH (6 Dec 2026, built-in browser, public view counts). Hit = 3x+ the channel's median, flop = under 1/3 (ignoring Shorts under 3 days old).**
- NOTE: `@Stickadox` is a different comedy channel (1.35K subs). The real one is **`@stickadoxy`** (14.8K subs, 48 Shorts, median about 34K views).
- **Stickadoxy hits:** IQ 1,000,000 (1.4M), 99.999% Speed of Light (626K), IQ 100,000,000 (534K), 1000 Years of Knowledge (237K), Live 10,000 Years (211K), Aliens IQ 1000 (174K), Woke Up 500 Years in the Future (149K), Rain 100 Years (116K), Earth 100x Bigger (105K).
- **Stickadoxy flops:** WW2 D-Day 1944 (654), $1 Cancer Cure (2.8K), Cancer Cure (3.4K), 1000x Brainpower (4.9K), 100% of Your Brain (6.7K), 1,000,000 Years of Knowledge (6.9K), Predict 1000 Years (7K), Clones (7.8K), IQ 999 (8K), Fell Off a Cruise Ship (8.2K). Dec uploads are sliding overall (AI Turned Evil 1.2K): sequel fatigue.
- Their pattern: every video is 148-179s. Hook = "What if YOU [huge number]?" then "Imagine waking up tomorrow..." then "Not one week. Not one month. FOR ONE HUNDRED YEARS!". **Hits = YOU + a giant number + TIME (future, centuries, light speed), with one emotional thread** (the light-speed one: you promise your 8-year-old daughter you'll be back). **Flops = serious real-world issues (cancer, WW2), realistic survival (cruise ship), and the 3rd+ rewording of the same idea (brainpower / 100% brain / IQ 999).** First frame: a big character face close-up or one glowing word ("FREE WILL"), dark navy.
- **Zack D. Films** (29.9M subs, median about 4.5M): true-story hits Trapped In A Car With No Brakes (10M, 74s), She Poisoned Her Opponent With Mercury (5.1M, 28s), Why This Morgue Left The Light On (5M), Entertainers Took Charge As The Ship Sank (4.3M, 33s). Flops: Why People Wait Until Problems Get Worse (86K), Woman Donates A Kidney And Gets Fired (427K, 53s), How An Elephant Trunk Works (976K). Almost all 28-38s. Titles = a plain past-tense sentence of the craziest fact + one emoji, never "what if". First frame = a close-up face or the subject, no text. **Flops are slow "why" lessons and sad injustice; hits are danger + a body/survival twist.**
- **Stick Knows** (4.95K subs, stickman history, median about 1.1K, 47-59s): hits Sports Fans Who Nearly Ended Rome (1.9K), King Tut Skipped Gym (1.6K), Caesar Told His Kidnappers To Raise His Ransom (1.4K), Dragged 72 Ships Over a Hill (1.3K). Flops: Caesar Got Every Warning (96), Caesar's Last Work Meeting (195), Egypt's Queen Asked the Enemy for a Husband (238). **Hits = one absurd ACTION + a number in the title; flops = famous stories everyone already knows told straight.**
- `@paperhours17`: a brand-new animated survival channel already doing Juliane-style stories ("17 years old, alone in the jungle", "Lightning hit her plane at 10,000 feet") at 0-630 views. Proof the topic isn't enough: the title must state the impossible thing.
- **OUR TRUE-STORY FORMULA (stickman, 130-150 words, about 45-55s):**
  1. TITLE: a past-tense statement of the impossible fact with a number. "He Survived 3 Days At The Bottom Of The Ocean", not "The Story of Harrison Okene". No "what if" on true stories.
  2. FRAME 1 + LINE 1: the impossible moment itself, mid-action, under 10 words ("A baby fell four floors. Onto the same man. Twice."). Voice from frame 0.
  3. LINE 2: "And this really happened." (the true-story bait; it's what makes "sounds made up" work).
  4. ROLL BACK to an ordinary moment (breakfast, the job, the weather), then the story flows forward with ONE thread, in literal detailed scenes, one shot per phrase.
  5. ONE clear number on screen as a corner counter (days, feet, years), not separate title cards.
  6. TWIST that recontextualises (the survival detail nobody expects, or the ironic ending), a different twist type each video.
  7. CHOICE question for comments ("Would you have jumped?").
  - Avoid: war-heavy / medical-tragedy topics, stories everyone already knows (Titanic sinking itself, Caesar), slow "why" explanations.
- **For "what if" videos:** use Stickadoxy's winning lane, YOU + giant number + TIME, with one emotional person-thread, at OUR length (130-150 words). Don't do a 3rd version of any idea.
- **15 RANKED TOPICS (true stories unless marked; web-check every fact before scripting):**
  1. Harrison Okene: trapped about 60 hours in an air bubble inside a sunk tugboat on the seabed (2013).
  2. Larry Walters: flew a lawn chair tied to 45 weather balloons to about 16,000 ft near LAX (1982).
  3. Joseph Figlock: two babies fell from windows onto the same man a year apart (Detroit, 1930s; hedge details).
  4. Violet Jessop, "Miss Unsinkable": aboard the Olympic crash, the Titanic AND the Britannic sinking, and lived.
  5. Ann Hodges: a meteorite crashed through her roof and hit her on her sofa (1954).
  6. Mauro Prosperi: lost about 9 days in the Sahara in a sandstorm mid-race, ended up in another country (1994).
  7. Hiroo Onoda: kept hiding in the jungle for 29 years because nobody told him the war was over (light on war, about the not-knowing).
  8. Vincenzo Peruggia: hid in a cupboard overnight and walked out of the Louvre with the Mona Lisa under his smock (1911).
  9. WHAT IF: "What if you slept for 1,000 years?" (YOU + number + TIME, thread: the note you left your MOM).
  10. Frane Selak: "world's luckiest unluckiest man", 7 near-death escapes then won the lottery (heavily disputed, hedge: "he says").
  11. Charles Joughin: the Titanic baker who drank whisky and treaded freezing water for hours (twist angle, not the sinking).
  12. Mike the Headless Chicken: lived 18 months after losing his head (1945-47); keep it cartoony, no gore.
  13. Beck Weathers: left for dead on Everest overnight, then walked back into camp (1996).
  14. WHAT IF: "What if you traveled 1,000 years into the future and came back?" (light-speed lane, thread: your little brother is now old).
  15. Poon Lim: 133 days alone on a raft in the ocean (1942); fishing with a nail hook.

32. **THE ALGORITHM PLAYBOOK (6 Dec 2026, owner: "this YouTube is your account, try break the algorithm"). Research + our own channel. Every video and every decision follows this.**
- **HOW SHORTS GET PUSHED (YouTube's own description, via Todd Sherman, plus 2026 guides):** each Short goes to a small "seed" test group. The ONE number that decides if it widens is **"viewed vs swiped away"** (Studio: "How many chose to view"). Then average % viewed (loops count, over 100% is possible), then shares and comments. There's no click-through rate on Shorts: no thumbnail is clicked, frame 1 IS the thumbnail. Posting time and frequency don't matter. Deleting and re-uploading is not a fix. A Short can take off days later.
- **The bars:** under about 60% viewed means it stays in the seed test (1-2K views). 70%+ means it gets pushed wider. 80%+ is viral territory. APV target is 80%+ on 40s, 100%+ with a loop.
- **OUR DIAGNOSIS (public counts, 6 Dec):** 34 Shorts, 76 subs. **31 of 34 sit at 1.0-1.8K views = the seed test, never widened.** It's not bad luck, it's the first second. Only 3 broke out, and they share one thing: **an impossible-sounding claim about YOU/your world, true, visual in frame 1**:
  - "You've Never Actually Touched Anything" 5.3K (best ever)
  - "The Planet Where It Rains Glass" 4.5K
  - "What If It Rained for 100 Years Straight?" 2.8K
  - Zack D's biggest are the same type ("Why Your Stomach Growls" 4.9M, "How Far Could Your DNA Stretch?" 7M, "How Handshakes Transfer Bacteria" 8.1M).
- **PROBLEM 2: we've changed lane almost daily** (space, facts, crime, horror, what-if, true story; 6 looks in a week). The system learns who to seed from past videos' viewers. Constant pivots mean it never finds our audience. **FIX: one lane for at least 15 videos.**
- **THE LANE (pick this): "IMPOSSIBLE BUT TRUE", stickman marker style.** Two formats in it, alternating:
  - A) true stories that sound made up (Juliane, Roy, Okene, Larry Walters...)
  - B) "you" facts that sound false ("You've never touched anything", "You're a different person every 7 years?", "Your body glows").
  - Same look, voice, title style and end question every time so viewers (and the system) recognise us. Different story each time, which keeps us clear of YouTube's July 2026 "inauthentic / template content" demonetisation rule (it targets the same characters in the same situation over and over, low-value AI farms). Real research, real narration, and a varied story = safe.
- **FIRST SECOND CHECKLIST (no video ships without all 5):**
  1. Frame 0 already moving, showing the impossible thing (not a title card, not a set-up).
  2. The hook as big on-screen text for the first ~2s (works with the sound off).
  3. Voice starts on frame 0, line 1 at most 8-10 words, sounds false.
  4. Something changes every ~1s for the first 5s.
  5. The title says the same impossible fact in plain words (past tense for true stories), with one emoji.
- **KEEP THEM WATCHING:** one open question held to the end. The last line flows back into the first (loop). Choice question in the last 2s for comments. Something every viewer would SEND to a friend ("you won't believe this is real") = shares, which TikTok weighs above likes.
- **LENGTH: the data disagrees, so we TEST it.** Galloway (5,400 Shorts, 2023): 50-60s did best. Quso (108K Shorts): 11-20s peak. Virlo (10.8K Shorts, Oct 2026): under 15s and 90s-3min both beat 30-90s. Stickadoxy's hits are all ~2.5 min. Ours: 110-145 words held 63-86% viewed, 200+ words held 48-60%. **Test: alternate ~40s (130 words) and ~90s (250 words, only for stories with a real middle) and compare viewed % + APV at 48h.**
- **SEQUELS:** any Short past 3K views (3x our usual) gets a follow-up in the same lane within 48h (Stickadoxy's IQ 1000 → 1,000,000 → 100M made the channel).
- **MEASURE EVERY VIDEO at 48h:** ask the owner for the Studio screenshot of "chose to view" % + APV (Windsor can't see "stayed to watch"; engaged/views is the proxy, and its YouTube quota runs out). Log it in the scoreboard. Two videos in a row under 60% viewed = change the hook style, not the lane.
- **LONG VIDEOS:** one a week in the same lane (e.g. "7 People Who Survived The Impossible"). Link each Short to it with the Shorts "related video" link so Shorts viewers become long-video watch time and subs.
- **Honest note:** nobody "hacks" this. There's no hidden setting. The algorithm is just viewers voting in the first second; the only lever is making frame 1 + line 1 impossible to swipe past, then staying in one lane long enough to be learned.
- **NEXT 7 VIDEOS (the test plan):** alternate A/B formats, alternate 40s/90s, all stickman, all through the 5-point checklist. Topics from rule 31's list + "you" facts. Review at video 7.

33. **DEEPER ALGORITHM RESEARCH (6 Dec 2026, round 2). What changes from video 2 on.**
- **YouTube's own 3 buckets (support.google.com/youtube/answer/16559650):** APPEAL (did they choose to watch, or ignore / tap "not interested"), ENGAGEMENT (did they stay), SATISFACTION (did they enjoy it: likes, dislikes, post-watch surveys; YouTube sends millions of surveys a month). So a hook that doesn't pay off is punished later by surveys and "not interested". Our hooks must be TRUE and PAID OFF, never bait.
- **End the moment the question is answered.** Zack D's biggest Short (How Stitches Work, 253M views) is 31s and stops the instant it answers its one question; a 31s video watched 1.4x beats a 60s one abandoned halfway. Okene ran on past its payoff ("two years later" + a question, 52s). From video 2: the twist IS the last line, then cut/loop. Target 30-38s (~100-115 words at Daniel's pace; he reads ~2.85 words/s INCLUDING pauses, so 125 words = 50s).
- **Loop every Short.** Jake Fellman's average % viewed went from ~97% to ~187% after he started making his Shorts loop. The last line/frame must flow into line 1 (e.g. end "...and that's how he spent" → "three days at the bottom of the ocean").
- **Benchmarks:** ~80% still watching at 3s = the line between Shorts that get pushed and ones that stall; average Shorts retention ~73%. Paddy Galloway: 70-90% viewed vs swiped = best performers, under 60% = collapse. Average Short view duration is now ~16s (Metricool, 799K videos), so attention is short: frontload everything.
- **First-second details (Emplifi data):** a person/face on screen in the first 3s = +3.6% retention at 3s, +10.1% at 10s; speech from the first frame beats music-only; on-screen text helps but less than people think (+5.1% at 3s). So frame 1 = a FACE mid-reaction + the impossible thing, voice from frame 0, hook text as support. Add a pattern interrupt in the first ~0.8s (fast zoom + sound hit).
- **Metadata:** Shorts traffic is mostly the feed, but titles also show in Search and Google carousels. Title = the plain impossible fact + ONE emoji, no hashtags in the title (one 14K-video comparison found title-hashtag-free Shorts had higher median views; correlation only). 2-3 hashtags in the description, never more than 5.
- **Shorts → subscribers → long videos:** set the "Related video" link on EVERY Short (Studio → Content → the Short → Related video) to the matching long video. Most channels convert ~0.04% of Shorts viewers to long-form; 0.5-1% is the target. Open-loop Shorts that leave part of the story for the linked long video are claimed to convert 3-5x better (vendor claim, test it). So the weekly long video should be the "full version" the Shorts point to.
- **No posting-time / frequency hacks, no delete-and-repost** (YouTube: posting more doesn't change reach; low-quality volume can hurt).
- **VIDEO 2 SPEC (from all of this):** 30-38s, ~105 words, frame 1 = a face mid-shock inside the impossible moment + hook text + zoom/sound hit at 0-0.8s, one shot per phrase, ends on the twist, loops to line 1, title = plain fact + 1 emoji, related-video link set. Compare its chose-to-view % and APV against Okene (52s, no loop).

34. **HARDY HUMANS (@HardyHumans) = THE OWNER'S TARGET FORMAT (6 Dec 2026: "these are the vids I wanna be doing, the animation's class").** Public numbers pulled 6 Dec:
- Channel only ~1 month old (first uploads early Nov 2026), 5.98K subs. Posts a LONG video almost every day (11-37 min).
- **Hits:** "What If You Were the Last Human on Earth for 3 Years? (Full Story)" 677K views in 2 weeks (37 min = parts 1-3 stitched together); "GTA 5 Characters Saying Goodbye to You" 200K; "What If Earth Stopped Spinning for One Year? (Day 1 to Day 365)" 134K; "What If It Rained for 1 Year? Day 1 to Day 365" 131K. Typical video 5-50K.
- **Flops:** one-offs that aren't "Day 1 to Day 365" survival stories ("Ancient Humans All Day" 1.9K, "Invisible at Will" 1.7K, "Deadly Puzzle Game" 2.7K, "Sun Disappeared Day 1-30" 2.6K).
- **Their Shorts flop just like ours (78 to 2.3K views)**, and they're clips cut from the long videos ("Day 3: Your Tap Runs Dry" 2.3K). Their growth comes from LONG videos, not Shorts. That's the biggest lesson: our 34 Shorts stuck at 1-2K isn't unique to us, and a small animated channel can break out on long-form instead.
- **Format:** title "What If [disaster/YOU]? (Day 1 to Day 365)"; 2nd person "you"; one named place (Manhattan) + named companions (a dog called Bagel, a 64-year-old cargo pilot called Ruth); chapters every ~40-60s titled "Day N · The Thing" (Day 1 The Street, Day 3 The Water, Day 21 The Pack, Day 100 The Last Voice, Day 365 The Sky); each part ends on a cliffhanger (a contrail in the sky, a fire that gets an answer); sequels as Part 2..8, then a "(Full Story)" compilation that becomes the mega-hit. Description opens with a vivid cold open ("It's 8:14 on a Tuesday morning... You blink. And they're gone.") and ends with a comment question ("Which day would have broken you first?").
- **We've already shown this works for us:** our long "What If You Were The Last Person On Earth?" (owner: "this vid is class") and our Short "What If It Rained for 100 Years" (our 3rd best ever) are this exact format. Hardy Humans got 131K for Rain and 677K for Last Human.
- **Plan:** long-form "Day 1 to Day 365" what-if series becomes the main growth engine (Part 1 ~12-15 min, sequels, then a Full Story compilation). Shorts = 30-40s cliffhanger clips of single days, each with the Related-video link to the long video. Visual bar: Hardy Humans is full illustrated cartoon animation (detailed sets, crowds, lighting); our code engine can get closer (detailed sets, lighting, crowds, as in Look 2.0 + stickman scenes) but not match hand animation. Usage reality: a 12-15 min video is ~300-400 shots and several voice parts, likely 15-25% of the weekly limit, so 1-2 a week max on the current plan.

35. **LONG-VIDEO LOOK LOCKED IN PRINCIPLE (owner, 6 Dec 2026 on engine/style_hh.py v3: "fucking good asf").** Illustrated street built in WORLD SPACE (metres -> perspective), so nothing can stand in the road or float: people only on pavements, cars only in lanes, sizes shrink with distance, one light source (sun at the end of the street = rim light, shadows toward camera), right-hand traffic, varied crowd/trees, real shop fronts and signs. Owner's flaws found and fixed: floating hero, phone not in hand, cut cheek/hair gap, copy-paste trees, identical crowd, cars facing wrong way, rings in the sky. Shorter cartoon legs (fy() in figure).
- **Owner on the 3s animated test: "there was no movement, the whole world is stopped."** Idle bobs, blinks and small arm moves are NOT enough. Every shot of the real video needs BIG visible motion: people WALKING along the pavements (side-view walk cycle, left to right), cars DRIVING (cross traffic at junctions moves left to right; street traffic moves along its lane), pigeons hopping/flying off, leaves/litter blowing, a bus pulling away, doors opening, someone running across. Plus the camera move. The background world is alive; only things the story says have stopped may stop.
- Next build: add a side-view walk cycle + moving vehicles to style_hh.py, then the sets (bedroom, kitchen, supermarket, subway) in the same world-space way, then the Internet video (Day 1 to Day 365).

36. **"THAT'S OUR STYLE" (owner, 6 Dec 2026, on the 5s living-street test).** Days Later look = engine/style_hh.py (world-space illustrated street, living crowd, traffic, pigeons, litter, birds, camera push) + engine/sound_hh.py (ambience bed, synced footsteps, crossing beeps, pigeon flaps, traffic hum, phone error tone, paper rustle). Every long-video scene gets full sound design under the narration; silence reads as unfinished (owner: "0 sounds").

37. **REFERENCE (owner sent, 6 Dec 2026): Jamie Nyland reel, "This YouTuber got 1,000,000 subscribers from ONE video" (81s, talking head; his 48s Short = 53.6M views, 1M subs).** Rough transcript (offline speech-to-text, gist only): views don't make subscribers, a REASON to come back does: a connection with a person/character, emotion/stakes, and something ongoing to follow; his one-word answer is "Storytelling".
- For Days Later this backs: ONE recurring main character (teal hoodie) + named companions viewers care about; a SERIES (Part 1, 2, 3...) with a cliffhanger every episode; the end card / last line gives the reason to subscribe ("Day 2 is where it gets bad. Part 2 is on the channel.") rather than a generic "subscribe".

38. **REFERENCE (owner sent, 6 Dec 2026): "Claude Code built me a niche finder" reel (37s).** Creator had Claude build a tool that lists NEW animation channels (under 1 month old) getting 10M+ views in 7 days, then "bring it to English": copy a format that's exploding in another language (his example: a 3-week-old Spanish animated channel, 100M views in 7 days) into English. Ends with comment-bait ("comment FINDER").
- ACTION for Days Later: build our own niche finder in the built-in browser before locking topics: YouTube searches (upload date = this week, sort by views) across "what if" / animated story / survival terms in English AND Spanish/Portuguese/Hindi equivalents ("qué pasaría si", "e se", "agar"), keep channels under ~60 days old with breakout views, record format/topic/length/thumbnail. Run it weekly; it feeds the topic bank (GAME_PLAN.md).

39. **NICHE FINDER RUN #1 (6 Dec 2026, built-in browser: YouTube search, uploaded this week, sorted by views; EN/ES/PT/HI/DE).** Brand-new animated "What if YOU" channels breaking out THIS WEEK:
| Channel | Age / size | Breakout this week |
|---|---|---|
| Curious What If | 7 videos, oldest 6 days ago, 8.2K subs | "What If You Got STUCK in an Elevator With Your CRUSH for 16 HOURS?" 1.0M (7:53); "What If Your CRUSH Was Your BABYSITTER?" 590K |
| YsiVerso (Spanish) | 10 videos, ~2 wks, 14.1K subs | "¿Qué Pasaría si Estuvieras Esposado con tu CRUSH por 1 Semana?" (handcuffed to your crush for 1 week) 1.4M (13:47) |
| IFNation | ~2 months, 44.5K subs | "Reborn as Your Crush's Little Brother" 1.7M; "Secretly Owned the Company You Work At" 750K; "Stuck in the Year Your Parents Met" 573K |
| Only You Noticed | 12 videos, ~2 wks, 4.6K subs | "If Mom Is Asleep in the Car… but She's Also Waiting at Every Stop…" 822K (eerie family) |
| Lost Signal Space | 11 videos, ~12 days, 3.7K subs | "Survive 1 Year on a Planet Where Aliens Live Only 1 Day" 571K |
| TV Head Kid | 5 videos, 9 days, 4.5K subs | "What If You Grew 1 Inch Every Time You Lied?" 362K |
| Miko | ~1 month, 30K subs | "What If You Wore 1,000-Pound Weights for 10 Years?" 2.0M (14:52) |
| Mikey | 10 videos, 2 wks, 1.1K subs | "What If Your Crush Moved Into Your House?" 358K |
- PATTERNS: (1) **CRUSH + forced closeness + a time limit** is the hottest lane by far (elevator 16 hours, handcuffed 1 week, crush moves in, crush babysitter, reborn as crush's brother), in English AND Spanish. (2) Wish-fulfilment life swaps (secret owner of the company, reborn, back to 5th grade with an adult mind; the same topics appear in EN/ES/PT channels = cross-language copying works). (3) "Survive 1 Year in/on ___" survival. (4) Eerie family twists ("If Mom texts… but she's…"). Lengths 7-20 min. Titles: "What If You ___ [CAPS key word] for [time]?".
- Brand-new channels (under 2 weeks, under 15 videos) are getting 300K-1.4M on single videos, so the lane is open RIGHT NOW. Don't copy titles; combine a hot lane with our Day-1-to-365 series format.

40. **DAYS LATER EP1 BUILD FAILED (6 Dec 2026 night). Lessons, read before ANY new video, short or long.** Owner verdicts in order: "exact same screen the whole time", "it needs to show what it says", "slow it down, it's so fast at the start", "not enough visuals showing the story", "too many mess ups, weird animations and no animations". Rules from now on:
   - **The picture shows the line.** Every sentence of narration gets a shot that shows THAT sentence (the object, the action, the place it names). Never hold a previous shot over a new idea. Plan the shot list line-by-line against the script BEFORE drawing anything, and list any line with no matching visual.
   - **Everything moves, always.** Every shot needs real motion inside it (people doing things, props moving, weather, light changing), not just a camera zoom on a still. Check by measuring frame difference across each shot AND by watching the clip; stills/contact sheets can't show "nothing moves".
   - **Pace with breath.** A wall of 1-2s cuts under fast narration feels rushed; owner wanted it slower. Leave ~0.5s breaths between sentences in openings and emotional beats, hold shots 2.5-5s there, cut faster only in action.
   - **Only promise acting the engine can do.** The code-drawn 2D rig can stand, walk, point, shrug, sit (added), hold a small prop. It can't hug, cook, drive, hand things over, lie down convincingly. Write/plan shots around what the rig can do, or build the pose and test it on one still before a full render.
   - **Prove small before building big.** No long build until the owner has said yes to a 20-30s finished clip (with sound) of that exact style. A 10-min episode built on an unapproved look wastes the whole day's usage.
   - **Owner rejected:** Blender 3D (looked bad + ~6s/frame Cycles = ~24h per 10 min), and an ElevenLabs GPT-Image character lineup ("photos shit"). Don't offer either again unless he asks.
   - **Facts for later:** Claude can't make raster images itself; the ElevenLabs connector in Claude is voice/SFX only (re-adding it doesn't unlock images); ElevenLabs web app images cost ~23-26 credits each (GPT Image 2 / 2.5 Flare), Nano Banana ~190-250; vidIQ images 12-28 credits with 150/month.
   - **What still stands:** WatchLumo stickman style (owner "legit perfect"); style_hh street look as a 5s scene ("that's our style"); Glass Planet rule (frame 1 full of motion, something new every 1-1.5s, no flat middle) for Shorts.
41. **NEXT: let viewers pick the look (plan agreed 6 Dec).** Make the SAME Short twice (stickman vs style_hh street look), post both on WatchLumo, compare "stayed to watch" in YouTube Studio after 48h. The winner becomes the Days Later style. Days Later Ep1 script + voice (jobs/dayslater-ep1, words.json) are kept and reused once the look is proven.

## 42. Dark minimal look kills the first second (7 Dec 2026, Studio data)
- Stayed to watch: Never Touched ~60%, Glass Planet ~59%, Neptune ~56% (all 2K+ views) vs THE SCORE 48% (56 views/7h), Bones 37.5% (31 views/80min).
- Frame 1 of a still, dark character face loses the swipe. Hits open on full-screen motion + an impossible fact. Under ~55% stayed = YouTube stops the push.
- Freeze Time + IQ 1000 (same look) held, not posted. Next: 30-45s space/"you" fact, frame 1 full of motion.
- UPDATE: Lightning 7 Times (stickman marker, true story) = 67.7% stayed, best ever (1.2K, flat after ~3h). Winning lane = stickman marker + true story that sounds impossible (the 6 Dec lock). Go back to it; slightly calmer pace.
- UPDATE 7 Dec 8pm: Bones (dark navy x-ray stickman, glowing skeleton + timer frame 1) = 1,980 TikTok views / 28 likes / 5 comments in ~2h, best TikTok start. YouTube Bones score was only 8 viewers (too small). Owner PREFERS the darker stickman vibe. The Score's problem = its frame 1 (still dark face), not the dark look itself. Next: test stickman story in the Bones dark/glow look.
- UPDATE 7 Dec 10:50pm: Bones TikTok 3,176 / 46 likes / 10 comments; Bones YT recovered 31 -> 702 (slow starter, don't judge a Short at 1h). Falling Baby YT 757 in 3h, TikTok 429. Score YT 59 (dead). Bones' "206 -> 207" twist drives comments ("207???"). RULE: every video needs one deliberate "wait, what?" detail that makes people comment.
- 7 Dec 11pm: Black Hole Short REJECTED by owner ("visuals pretty poop, script not the best"). Why: too many different quick-drawn sets (room, scale, cutaway, space) instead of ONE strong visual idea carried through (Bones = one x-ray skeleton the whole way). Script told events instead of making you feel them. Don't build at the end of a long day; one visual concept per video, polished. Not posted.

## 43. LOCKED STYLE RULE: CLEAN + SIMPLE (owner, 7 Dec 11:24pm)
Owner: "our style and visuals need to look clean... try not to make vids where loads of things need to be going on, you legit can't make anything look visually good when it comes to details."
- Only pick ideas that can be SHOWN SIMPLY: one character, one object or one body part (Bones skeleton, Falling Baby stickman). No rooms full of props, flying furniture, crowds, detailed sets.
- Clean frames: big simple shapes, flat colours, plain/dark background, 2-3 things on screen max.
- Vary the pace: calm holds + big hits (snap/zoom on the key moment), never the same speed all the way.
- Script gate: before pitching, check every line can be shown cleanly with almost nothing on screen. If not, don't pitch it.
- Owner add (7 Dec 11:29pm): "do more chill calm easy stuff, the script and topic carry it." Priority order = TOPIC (must pass "no way that's real" alone) > SCRIPT (hook, build, twist, comment line) > VISUALS (calm, clean, simple, just show the line). Pitch 5 topics first, pick only ones strong enough to carry a simple video.

## 44. THUMBNAILS = ChatGPT (owner, 8 Dec)
Owner made the plane thumbnail in ChatGPT ("this is class"): flat 2D stickman, thick black outlines, big bold white text with black outline at top, huge expression, one clear action, plain bright background. Every posting pack now includes a ready-to-paste ChatGPT thumbnail prompt in this style. Videos stay in our own engine (owner: AI stills aren't real motion; keep what we've got).

## 45. SUBTITLES HIGH (owner, 8 Dec): bottom captions are hidden under TikTok/Shorts UI (username + caption cover ~bottom 25%). Burned-in subtitles now at y≈1330 of 1920 (~70%). Hide them on shots whose key image sits there (e.g. the 3AM crawl reveal).

## 46. LENGTH IS THE LEVER (8 Dec 10pm, Studio)
IQ 1000 (41s, Look 2.0 dark, "what if you had a power", ends on keep-or-give-back question) = 92.5% avg viewed, 1.1K/25 likes/1 comment in 4h20, best retention ever. Same topic family, longer: Faster 59s = 60%, Stronger 1:51 = 56.5%. Plane (true story) 9 views at 1h20 (slow starter like Bones; re-check next day).
RULE: "What if you had [power]" at ~40s with an arguable ending question is the YouTube winner. Keep 35-45s. Next 3 (Thu/Fri/Sat) in this format.

## 47. New style in progress: "Pub 3D" (9 Dec 2026, owner: "starting to look good... definitely going somewhere")
- Method: render each 3D set ONCE in Blender as a sharp plate (+ foreground layer), then draw 2D cartoon cast on top per frame (engine/pub3d: plate.py, cast.py, comp.py). ~5 min per set, ~15s per 6s of animation. Full 3D per-frame rendering was rejected (3h per 30s, and looked like cardboard cut-outs).
- Look: warm saturated interiors, tight framing, chunky-headed flat characters with thick ink, 2-tone shading, floor shadows, varied builds and costumes, real actions (drink, point, turn, react).
- TODO next: owner says "the arms still bugging". Fix arms first: proper bent elbows (no straight sticks crossing the body), arms that start behind the torso edge, hands that grip props, no arm lines crossing faces or other characters.
- Topic lane for this style: absurd true history (reference channel's Pig War, Molasses Flood, Cadaver Synod).

## 48. Posting times (owner, 9 Dec 2026)
- Default slots are 12:30 and 18:30 UK. Never pick another time myself; ask first.
- IQ update (9 Dec, 27h): 2.0K views (72% above channel norm), avg view 0:43 = 106.4%, retention above 100% the WHOLE video (rewatches), shared more than usual, +3 subs. Best retention ever. "What if you had [power]" + dark Look 2.0 + loop ending = make more.

## 49. Interactive = winner (10 Dec 2026)
- TikTok: Eyes (blind-spot test, "close your left eye") 3,232 views / 56 likes / 10 comments / 5 saves, 5x the others (Plane 655, 3AM 623, Swap 593, Days Left 576, Same Person 331). YouTube: Days Left 1K in 8h; Swap 188 in 21h; Same Person 61 in 3h.
- Rule: put a "try this right now" moment in the video (the viewer DOES something), it drives comments + saves. Philosophy/vote-only endings underperform.

## 50. Open loops (owner reference, 10 Dec 2026): 1K views with 7 likes is NOT good enough (like rate under 1%; aim 3-5%)
- Every line must open a new question before the last one is answered ("wait, what, again?"), so viewers cannot leave. Hold the payoff to the end.
- Leave one thing unexplained for them to wonder about: that is what drives comments and likes.
- Our weak videos list facts and answer too early (Swap, Same Person). Write scripts as a chain of open loops.

## 51. TODO next week: try Remotion (owner sent a reference, 10 Dec 2026)
- Remotion = make videos with React code (github.com/remotion-dev/remotion, + remotion skills: best-practices, captions, render). Smoother motion (springs, easing, camera moves) than our per-frame PIL drawing.
- First test it installs here: npm is allowed, but its headless Chrome download may be blocked by the network allowlist. Free licence for individuals.
- Plan: re-cut the dire wolf video (REDO_PLAN.md) in Remotion using the existing rendered sets as backgrounds.
- Also from owner (10 Dec): "Blender Skills" (github arjun988/blender-skills, skill packs for Blender + Claude Code). Read its guidance before trying; do not install unknown third-party code blindly. Real-looking 3D needs downloaded assets/HDRIs (blocked from this workspace) and long renders.

## 52. Nightmare POV lesson (owner, 10 Dec: "good enough, not the best, script ruins it")
- Our script repeated one pattern 3x (alert -> check camera -> nothing): predictable, viewers check out. The threat was never shown until the end.
- Fix: every beat must ESCALATE and change location/stakes (reference: phone -> map -> gas station -> car follows -> eyes). Show the threat early (a shape, a car, eyes) and bring it closer each beat. Never repeat a beat.

53. Shadow Rule v1 (10 Dec): owner said the 2D cast looked pasted ON TOP of the 3D sets, not inside them, and the grade, booms and drones made it feel horror instead of the warm 'in my town' vibe. Next time either go fully 3D (blocky cast built in Blender, same light) or fully flat 2D, and keep stories like this bright and cosy: daylight, saturated colour, soft music, no horror stings.

54. Motion Detected Part 2 (13 Dec): first full 3D blocky build (Blender boxes, dark night lighting, under-bed). Owner: 'not that good, the visual style isn't what I wanted'. It took about 6 hours of renders. Lesson: lock the LOOK against his reference with a side-by-side BEFORE building anything long. Don't assume 'blocky 3D' = what he means.

55. LOCKED (13 Dec): the Motion Detected series = Nightmare POV look (low-poly 3D sets + simple 2D round-head cartoon kid). NEVER blocky Roblox cubes unless the owner asks by name. When he says 'like the vid', ask WHICH vid before building.

56. Pacing (13 Dec): owner said some shots are 'just too fast'. Keep every shot at least ~1.0-1.2s, and never split a short line into two shots (merge instead). A shot that changes twice in under 1s (e.g. town rise + planet) needs at least 2s.

57. HOOK FIRST (owner, 13 Dec): score frame 1 (reviewer agent, 1-10) BEFORE building the rest; aim 7+. Nobody Remembers You: kid-waking opener scored 3/10 -> rebuilt as mum's shocked face while you glitch out of existence + 'NOBODY REMEMBERS YOU' label (6/10 before the final tweak).
58. Arms: keep IK targets within reach, no straight rubber-tube arms; walking = small arm swing (+/-8 deg), not big swings.

59. Owner verdict on Nobody Remembers You (13 Dec): 'script is good, visuals are just ass'. The 2D round-head cast on 3D plates has hit its ceiling (stiff arms, IK can't do hugs/touching without crossing faces). Next: a new character rig or style before the next big build, tested with a look-lock first.

## World kit: character build process (owner, 13 Dec 2026)
- Style A (bold cartoon, thick navy outline, bright colours, no cheek blush) is LOCKED. Code: engine/kit/ (styles.py kid, woman.py mom, side_face.py, walk.py, run.py, mom_walk.py, mom_run.py).
- Every new character goes through the same steps, ONE AT A TIME, owner OKs each: 1) look (front idle, shown alone) 2) 5 front faces (idle, happy, scared, shocked, sad) 3) side walk (planted feet) 4) run (keyframed, camera follows) 5) 5 side faces matching the front ones.
- Show only the thing being worked on. Don't show other characters next to it unless asked.
- The face in any shot must match what's happening (scared when chased, etc).
- Done so far: main kid, mom. Kid variety (hair: messy/curly/long/buzz/spiky/bun; outfits: hoodie/tee/jacket) exists for background kids.
- NO fixed main characters (owner, 13 Dec 2026). The kit is a world/cast pool: any kid, woman or man can lead a video depending on the story. "Main kid" and "mom" are just the first builds, not stars.
- Bodies so far: kid, woman, man (each with hair/outfit/skin variety). Every body type must end up with front faces, side faces, walk and run for ALL its looks.
- Old people never run (they hurry: faster shuffle + lean + cane). Babies crawl. Kids/adults run. (owner, 13 Dec 2026)
- Cast done: kids (6 looks), young kids 5-10 (4), women (6), men (6), grandma/grandad, babies (4, sit + crawl), pets (dog, cat). All have the shared 5 expressions; everyone walks/runs (side.py).
- Views locked: front, 3/4 (view="3q"), side (side.py), back (view="back"). Above/below camera warp parked (camera.py).
- Actions locked: actions.py (wave, point, hips, crossed, shrug, phone call, texting, hands up, cheer), actions2.py (sit, crouch, cower, sleep, fall w/ kicked leg), hug.py (profile bodies, one arm high round shoulders / one low round waist, heads front-facing cheek to cheek on own necks).
- Owner wants references checked for tricky poses before building (hug took 5 tries).
- NO fixed sets (owner, 14 Dec 2026): sets get built fresh per video so every one is different. Instead build a library of set PIECES/props (furniture, doors, windows, beds, sofas, TVs, kitchen bits, lamps, plants, posters, trees, cars, street lights, shop shelves, school desks...) that slot together. Lighting moods (day/night/cosy/scary) apply on top.
- NEXT: set-piece library, one category at a time, then a test scene.
- Set-piece build plan (owner wants fastest + least usage):
  1. One file engine/kit/pieces.py; each piece is ONE parametric function (size, colour, open/closed, day/night) so one drawing gives many variations.
  2. A whole category per step (e.g. all furniture), drawn in one go, checked by me on ONE small contact sheet, then sent as ONE sheet for the owner's OK. No piece-by-piece back-and-forth.
  3. My own checks on small crops/low-res stills only; no repeated full-size re-reads; no reviewer agent unless something is hard.
  4. Reuse Art/limb/poly helpers and the existing outline/colour style; no new systems.
  5. Order: furniture -> room parts (doors/windows/walls/floors/stairs) -> room stuff (TV, lamps, kitchen, plants, posters) -> outside (houses, trees, cars, street) -> lighting moods. Then one short test scene.
- SCALE BUG (owner, 14 Dec 2026): in the test scene the characters looked huge next to the furniture. Fix before any real video: one shared world scale so sizes are automatic. Reference rules: adult = about 85% of a door's height; a kid's head reaches about an adult's chest; sofa seat = knee height; table/counter = an adult's hip; a TV on the wall sits at an adult's head height. Owner said: don't build anything until he says go.
- 2026-12-14: Riddle 'The 5th Person' scrapped: the hidden answer was too easy to spot. Riddle/find-it videos only work if the answer is genuinely hard; owner wants proper story videos.
- 2026-12-14 (owner on Bro): 'vid is pretty good' but whooshes too loud. Rule: whoosh on cuts at gain ~0.10 (FX bus 0.6), long jet-style whoosh max 0.18. Keep them barely-there.
- 2026-12-14 (owner): end videos with a viewer question card (e.g. 'What would you draw first?') to pull comments.

## LOCKED PLAN (owner, 14 Dec 2026) - NO MORE SWITCHING
Owner was losing hope because we kept swapping topics/formats. Locked:
- ONE format: CRAZY "What if you..." fantasy story (owner: "just do crazy what if and keep it at that") (~40s): weird power/rule -> clever use -> it gets huge -> twist -> question for the comments. Models: Bro ($1 per name), Everything You Draw Comes Alive.
- ONE style: the kit (engine/kit) exactly as in bro.py / drawreal.py. No redesigns. Quiet whooshes (0.10).
- ONE rule: make 20 of these before judging. Then double down on whichever "what if" types win (swipe score, subs).
- Do NOT pitch new formats (facts, scary, A/B, POV comedy, survival) unless the owner asks.
- 14 Dec (owner goal): views sit at 1-3K reliably; the GOAL now is likes + comments from those views (target 50+ likes per 1K-ish, comments every video). Bro: 1.1K in 2h (best start of last 10) but 12 likes, 0 comments -> cliffhanger with no payoff/no question. Every video now ends with: a satisfying "ohhh" beat, THEN a direct question to the viewer (last VO line + end card), plus a pinned comment question. Owner replies to early comments.
- 14 Dec (owner, angry on 10x v1): "what happened to show the viewer EXACTLY what we are saying". RULE: every spoken noun/action gets its own literal visual at that moment (say "tiny gold ring" -> show the tiny ring; "you order a burger" -> show ordering it; "size of a bus" -> show a bus next to it). Before/after comparisons must show BOTH states. Check this line by line on the contact sheet before rendering.
- 14 Dec (owner): 'not enough images'. Aim for a NEW picture on every phrase (~1-1.5s per shot, ~25 shots in 38s), and the very first line must be shown literally too.
- 14 Dec evening (owner): topic stays GENERAL crazy "What if..." (not only money). Vibe: funny/cheeky, never scary, same orange-hoodie kid as the "you" every time, money counter only when it fits, every video ends on a twist + "What would YOU...?" question. Next focus = improving the VISUALS step by step (one thing at a time, owner OKs each), not hunting for new formats.
- 14 Dec (owner's idea, LOCKED PROCESS): build sets per video, and the OWNER PICKS THE VISUALS before render.
  Flow: 1) script -> owner OK  2) STORYBOARD: one still per line (numbered, with the line under it) -> owner approves / changes any picture  3) only then voice + full render. No full render before the storyboard is approved. New sets are built for the video and kept in engine/kit/locations.py for reuse.
- 14 Dec VISUAL UPGRADE DONE (owner OK'd each step), use in EVERY new video (engine/kit):
  1) anim.py actor(): breathing, blinks, pose tweening w/ overshoot, jump/hop/shake/lean, squash & stretch + shadow()
  2) fx.py: react icons (! ? sweat heart anger idea zzz), burst, speedlines, motion_lines, dust, sparkles, confetti, hearts_float, flash, shake_offset, pop_in
  3) locations.py: bedroom, kitchen, classroom, corridor, park, street, supermarket, beach (+FG foreground). Build new sets per video and add them here.
  4) polish.py: draw characters on new_layer() -> composite_chars() (drop shadow + rim light), floor_ao() on indoor sets, finish() = bloom + colour grade on every frame.

## Nightly research, 17 Dec 2026
- YouTube: "Everything You Said Came True" is now 9.7K views / 207 likes / 22 comments (best ever). Octopus 1.2K/28 likes, Tickle 519/8 in its first 2h. Funny Jake what-ifs out-earn the calm science explainers on likes per view, about 21 vs 15 per 1K.
- TikTok: the vidIQ auto-posts stay stuck on "reconciliationRequired" (octopus x2, tickle). Only hand-posted videos appear. Bro (3.6K) is still the top post.
- Breakouts this month: body explainers with a "your body secretly does X" statement hook and a 2D cutaway diagram ("Before you fart, your body takes a sample" IG 4.1M, 525x; "There's a valve in your stomach that decides how drunk you get" 148x; "Your Stomach vs a Fingernail" YT 19x; "Why do fingers wrinkle" 7.2M). We copy the format: a statement hook about YOUR body + a cutaway, not a question.
- vidIQ content score on the stomach explainer stayed about 30 (33/33/29) even after measured motion doubled (avg 0.05 -> 0.11, beat-cuts every 1.1s). So motion is NOT the main lever for the score. Each check said "the opening takes too long before the core question". Calm 6-part science scripts score 26-33; funny what-ifs scored 45-57. Next science script: put the QUESTION in the first 2 seconds (one hook shot, no second shot repeating the hook idea), or lean back to funny what-ifs.

## TWO BREAKOUTS (owner, 18 Dec): both ~70% stayed-to-watch (others ~50-60%)
- "The Worst Thing You Could Say If It Came True 😱" (16 Dec): 11.1K views, 207 likes, 22 comments. Funny Jake what-if, 40s.
- "Don't miss the biggest moon in 9 years! 🎄" (Christmas Moon 3D, 18 Dec): owner says ~6K, about 200 likes within hours (about 11 likes per 100 views, the best ratio ever).
- Shared traits: the premise is clear in second 1 and it is about YOU (what you'd say / something you can go and see); the payoff is emotional (a funny image / excitement + a date), not a lesson; one simple idea, no list of facts; a reason to stay to the end (horse reveal / when to look).
- Flops this week (tickle, octopus, stomach, Every Door): "here's a fact explained" with no personal stakes, about 1.1K and a 50% swipe.
- RULE: every video must be either a FUNNY "what if YOU..." or a TIMELY "don't miss / this is happening to you" hook. No more calm explainers.

## Nightly check, 19 Dec 2026 ~23:00 (checks only, nothing made or posted)
- **Christmas Moon is the channel's biggest video: 53.3K views, 1,176 likes, 25 comments** (34h). Peak about 5,900 views/h at 23:38 on 18 Dec, second wave 4,400/h at 09:40 on 19 Dec, then it flattened: 11 views/h by 22:35. Treat it as finished unless it gets another push.
- Like jump (44 -> 228 in an hour, 18 Dec): views followed straight after (2.7K -> 9.1K in the next 2h), so it fits lagging view counts. Not proven, but nothing since looks odd. Likes settled at 22 per 1K (not the early 60): about the same as Came True (18).
- Retention and shares for the moon aren't in Windsor/vidIQ analytics yet. Re-check on 20-21 Dec.
- Came True: 11.4K views, 208 likes, 24 comments, 113% average viewed (best of the week). Every Door 1.27K (47% viewed), Octopus 1.24K (54%), Tickle 1.13K (73%): all finished.
- Moon comments: 2 viewers objected to Christmas Eve being called the 23rd; several said the sound cuts out at the end. Any follow-up must say "the night of the 23rd in the US, early on the 24th in the UK", and the tail audio must be checked.
- TikTok: the moon is up (510 views, 8 likes) so the YouTube breakout did NOT carry over. Tickle isn't on the TikTok profile; vidIQ's Tickle TikTok post is still "reconciliationRequired". No failed YouTube posts, nothing scheduled.
- The 19:36 events task failed on 19 Dec (usage limit), so EVENTS.md has no entry for that night. Dates re-checked here instead: see the EVENTS.md log.

## Nightly check, 21 Dec 2026 ~19:30 (the nightly task is OFF but fired anyway; checks only, nothing made)
- Longest Night (event, 20 Dec 18:30): 3,349 views, 48 likes, 5 comments after ~25h. That's about 2.7x the channel median (~1.26K), so a second event video beat the median. Date-driven still looks like the lead format (one moon outlier + one solid result).
- Never Slept (21 Dec 12:30): 1,094 views, 6 likes after ~7h, a normal start. Year 3026 (18:30): 208 views, 3 likes, 1 comment after ~1h.
- vidIQ post list: no failed posts. All TikToks 20-21 Dec completed; 22-27 Dec TikToks scheduled.
- To check: Venus has two YouTube uploads (R-bHA_SeOdE from 15:41, not readable now so private or deleted; xVyLwCFm08o from 17:40, ready). HISTORY lists the older vidIQ post 1dab8ba3, so make sure only one goes public on 27 Dec.

## 46. WORD-MATCH PASS (owner, 21 Dec 2026): EVERY LINE'S PICTURE MUST MATCH ITS WORDS
Cold star v3 opened on the kitchen/fridge while the voice said "About seven light years away, there's a star" - the owner caught it.
The self-review checked bugs only. From now on the pre-send review has TWO passes:
1. Bug pass (0.5 s sheet: cut-offs, faces, overlaps, audio levels).
2. Word-match pass: list every caption phrase with its time and write what is on screen during it. If the picture doesn't show what's being said AT THAT MOMENT, fix it. The thumbnail never overrides this - find a frame 1 that is both the craziest image AND matches line 1.

## 47. NO SET-TO-SET CUTS (owner, 21 Dec 2026)
Say YES v1 cut from set to set with people standing still = "the old style fully". The owner wants the new engine's feel: ONE continuous world
(rooms/places laid side by side), the camera follows the character through it, people walk/run/do things, props move (pancakes flip, parrot flies, tower grows),
and the only cut is the loop back to frame 1. Template: engine/kit/sayyes2.py (world strip + kfl() travel keys + walker() + keyframed follow camera).

48. (22 Dec 2026, owner: "do I have to do this every vid") Before ANY video goes to the owner: run a separate fresh-eyes reviewer agent on 0.5 s contact sheets with the script + timings, and fix every MUST FIX it finds, then review again. My own bug pass misses "boring / doesn't read" problems. Checklist the reviewer always applies: every object reads as what it is (phone must look like a phone, toilet like a toilet), nobody idle > 1.5 s, the key idea of each line is SHOWN (cause and effect), no faces cropped / captions on heads, things don't read as something else (bubbles from a face, a thumb up = thumbs-up), frame 1 moving. "Slower" means each beat gets longer, NOT that nothing happens. Template: engine/kit/phone4.py.

49. (22 Dec 2026, owner) Still ONE continuous world with no cuts, but the camera is the star, NOT the boy. The camera FLIES through a run of rooms/places (whip-pans and fly-throughs, like swiping between settings) and lands on whoever is doing the line: scientists mid-swab, a packed gym with someone dropping their phone on the floor, strangers on a bus, etc. The main character does NOT have to be in every beat (or at all). Don't make the hero walk/run between places to "justify" a location change.

50. (22 Dec 2026, owner: "the start is the same scene for 5 seconds… it's every vid") HOLD RULE: no framing may be held longer than ~2 s, and something NEW must happen at least every 1.5 s (a new action, a reaction, a push-in to a close-up, a new character). Every script line gets its own beat/shot. Before sending, measure it: list every stretch where the camera framing and character poses stay the same for >2 s (frame-diff check) and fix each one. Speech bubbles must come from the PHONE (tail to the phone), never above a person's head, or it reads as them talking. Props never on faces.

51. (22 Dec 2026, owner: "this is great now") TEMPLATE VIDEO = engine/kit/readaloud2.py + ra_sfx.py ("What if your phone read every message out loud?"). Why it works, copy all of it:
    - ~40 beats in 44 s: every script line gets its own action + its own framing (close / medium / wide / crash zoom / POV inside the phone). Nothing held >2 s (engine/tools/holdcheck.py must say "no holds").
    - Everyone on screen is DOING something (filming him, stirring, typing, dropping chalk, flinching), not standing.
    - Show the words literally: "forty messages" = 40 bubbles pile on the bed; "can't turn it down" = slider springs back; "clears its throat" = phone face coughs.
    - Story escalates embarrassing -> worse -> worst (mum, group chat, crush), then a twist that flips it wholesome (real accessibility feature).
    - Bubbles come out of phones, drawn in screen space (never cut off, never under the caption).
    - Full sound design: foley for every action, ambience beds per place, quiet laughs (~16 dB under voice), FX bus ~14 dB under voice. Laughs/ooh via ElevenLabs sfx -> fetch-audio.
    - Loop: last frame = frame 1. 2-3 fresh-eyes reviewer rounds before the owner sees it.

52. (22 Dec 2026, owner: "build them into the engine rn") HOOK = SHOW THE CLAIM. Frame 1 must make the impossible claim visible without reading the title: split-screen contrast (2027 party on top / you at breakfast in 2026 below), a giant number, the impossible moment mid-action, or a phone showing the shocking line. The loop ending lands back on that exact frame. Tool: engine/kit/hookkit.py. The reviewer scored the plain party frame 6/10; the split made the claim readable in 1 s.
53. ACTING: nobody holds one pose for more than ~3 s. Use engine/kit/acting.py act(): named poses (CHEER, HANDS_UP, CHEEKS, HIPS, SHRUG, NERVOUS, CROSSED, REACH, HUG_L/HUG_R...), jumps with squash and stretch on big beats ("HAPPY 2027!" = everyone jumps), eyes on the action (look_at the fireworks / phone / speaker), party hats wobble, soft contact shadow under every character. A hug must look like a hug (HUG_L + HUG_R side hug), not two people standing.
54. DEPTH: every shot has a foreground (crowd silhouettes, leaves, furniture edge), the action, and a detailed background (no bare walls: window, counter, shelf, plant). Glows on screens, lamps and fireworks. engine/kit/depth.py.
55. FACES (owner 22 Dec: "I quite like the parts where faces and humans aren't in it"): graphic-only stretches (globe, skyline, map, empty islands) are GOOD, keep them, just keep them moving (new thing every 1.5 s). autocheck reports long face-less stretches as info only, not a failure.
56. GLOBES/MAPS use engine/kit/earth.py (real continent outlines, tilt, atmosphere, date line, pins). Never blob continents again.
57. CAPTIONS: karaoke style, current word yellow (engine/kit/capk.py). Position by what the shots carry: top (y~440) when the top of frame is free; LOWER THIRD (y~1360, box bottom < 1480) when the top carries a TV, clock, signs or party hats (party video, 23 Dec: three reviewer rounds kept flagging text-on-text at the top). Either way the box never covers a face, hair, hat or key prop; frame close-ups so the face sits clear of the band (autocheck CAPTION).
58. AUTOCHECK before any reviewer or owner sees a video: `python3 engine/kit/autocheck.py <module> --mp4 <render>` (caption/label on faces/hats, faces cut at the edge, faceless > 5 s, pose > 3.5 s, loop mismatch, frozen picture). Fix until it prints 0 issues. First run on the 2027 video found the 9 s faceless stretch (globe + cities) the reviewers had also flagged.
59. SAFE ZONES: YouTube Shorts and TikTok cover the bottom ~22% (title, channel, caption) and the right column (like/comment/share buttons, x > ~930 from y ~820 to 1750). Keep every label, number and key object inside x 60-930, y 150-1480. The caption box stays at y~440. (The 2027 video's "26 HOURS" and "THE PACIFIC OCEAN" pills sat under the title bar; autocheck now flags this as SAFE.)
60. TEXT SIZE: on-screen label text at least ~46 px tall on the 1080x1920 frame (autocheck SMALL). Tiny sub-labels like "AM DEC 31" / "TO GO" are decoration, never information.
61. TWIST MOMENT: the "but here's the weird part" beat gets a visual hit so viewers feel the turn: depth.punch() (zoom punch + shake) on the frame, a sound hit (slide whistle + thud), and a new location or colour. Key reveals can use depth.spotlight() to dim everything except the thing being explained.
62. VISUAL LANGUAGE stays consistent inside a video: one colour per meaning (e.g. gold = 2027/good, red = 2026/problem, blue = still waiting), one sound per meaning (ding = fact lands, whoosh = travel, pop = label, thud = impact), and screen direction (time/travel flows left to right, the same place keeps the same side). Viewers follow without thinking.
63. VOICE CLARITY: final mix via engine/kit/mixdown.py (high-pass 80 Hz, +2.5 dB at 3 kHz, gentle 2.5:1 compression, loudnorm -15, FX at 0.85, limiter level=disabled) so every word is clear on phone speakers. Ends ~-14 LUFS, -1.4 dBTP.
64. (22 Dec 2026, owner: "some vids are really hard to follow with all the changes in visuals") PACING FOR CLARITY, overrides the "new framing every 2 s" part of rule 50:
    - Don't cram. Let the script be as long as it needs for viewers to keep up: 45-75 s is normal, hard cap ~1:30. No voice speed-up; leave short pauses after key facts and before the twist.
    - One idea = one place. Stay in the same set/framing for the whole idea (often 3-6 s) and keep it alive with ACTION inside the shot (a reaction, a gesture, a push-in, something entering). Cut or fly to a new place only when the script moves to a new idea.
    - Something must still move every ~1.5-2 s (never a frozen picture), but that's motion, not a new location.
    - Fewer, bigger things on screen: one focal point per moment, labels only for the key word or number.
    - (owner 22 Dec: "if it's 10 places it's 10 places") The number of places follows the script: if the script goes to 10 places, show 10. What matters is that each place is clearly established and stays on screen for its whole idea, not how many there are.
65. (23 Dec 2026, owner on the party video: "people would rather it be a hyper realistic version… sounds more professional… more people can relate… I'm getting kid cartoon vibe") GROWN-UP TONE. Party video ("Thoughts At Midnight") is ON HOLD, not posted.
    - SCRIPT/TONE (the main ask): realistic, professional, relatable. Tell what would REALLY happen, grounded in real facts, real psychology and real reactions; serious documentary narrator; everyday situations the 13-24 audience lives (school, work, phone, friends, family). No slapstick gags or silly bits (horn in the ear, tripping over the dog), no childish framing.
    - LOOK: stay animated (owner: not a hyper-real look), but not kiddy. Test frame 23 Dec (engine/kit/grownup_test.py): teen/adult proportions for "you" (man rig, hoodie), thin soft outlines, muted real-world palette, warm motivated lighting with two-tone shading + rim light (acting.LIGHT), a small nose on front faces (styles.NOSE), filmic grade. Both switches are off by default; waiting for the owner's verdict before locking.
66. (23 Dec 2026, owner: "change posting time to 8am-7pm from this vid forward") POSTING TIMES are now **08:00 and 19:00 UK** (were 12:30 and 18:30), starting with the "Everyone Near You Hears Your Thoughts" video. Already-scheduled posts stay as they are (2027 video 31 Dec 12:30). Note: 08:00 UK is 03:00 US East, 19:00 UK is 14:00 US East; watch the first-hour numbers of the 08:00 posts against the old 12:30 ones.
67. (23 Dec 2026, owner: "make them systems... train them all night") TWO CHECKERS, in engine/checkers/ (read CHECKERS.md). They are reviewers, never the writer or builder:
    - SCRIPT CHECK (SCRIPT_CHECK.md): every script goes through it before the owner sees it. A fresh agent scores it out of 100, rewrites the weak lines, and a second fresh agent re-scores it (max 3 loops, ship at 80+, a hook under 7/10 means rewrite the title + first line). Trained on our 33 posted Shorts: its hook score now ranks our real stayed-to-watch at rho +0.65 (generic internet rules scored -0.09). Biggest lesson: a big specific number in a STATEMENT title beats a "What if" title for this channel.
    - SHOT CHECK (SHOT_CHECK.md): the shot plan is checked before building, and it is the checklist for the fresh-eyes frame reviews after building. Frame-1 rule (one big bright face/creature + a short label with a number, the claim happening mid-action; never dark, tiny, busy or set-up only) ranks our real stayed-to-watch at rho +0.64.
    - Before posting, write the checker's predicted stayed % and avg view % into engine/checkers/data/predictions.json. The daily checker task compares them with the real numbers 2-3 days later and fixes the rule that missed (only after the same miss shows up twice).
68. (24 Dec 2026, owner on "TONIGHT: Up to 100 Shooting Stars": "the vid is really good bro omg im in love no bugs the camera is sooo smooth... animations so good like the walking... keep it like that") GOLD STANDARD BUILD = engine/kit/qtonight.py. Copy its recipe for every new video:
    - One continuous world, but the shot types change with the story: wide set shots, top-down OVERHEAD shots (characters drawn upright on a ground layer and the whole group rotated about -0.32 rad, a pillow/blanket under them so it reads as lying down), POV shots (grass blades in the corners, a hand coming in to point), close-ups for reactions, and an insert for every number (watch, timer ring, gauge, calendar).
    - Smooth camera: keyframed glides between sets; zoom-blur JUMPS only for angle changes in the same place; MATCH CUTS that keep the key object on the same screen spot (ringed speck in space -> ringed grain on his fingertip).
    - Characters always doing something real: walking (side.py walk), flinging a blanket, yanking a duvet, stretching on their own side, hands behind the head when lying. Arms never cross another face; eyes open on the beat.
    - Polish loop that got it there: build -> autocheck -> 3 fresh-eyes reviewer rounds (hook 6->5->6, polish 6->6->7) fixing every MUST-FIX -> final render. Do the same every time.

69. (25 Dec 2026, owner on "7x More Trees Than Stars", after a 4-review polish and a one-take rebuild: "it's okay but not as good... there are still cuts... the other one was so clean, so smooth, visuals perfect") WRITE THE SCRIPT FOR ONE PLACE, NOT JUST THE CAMERA.
    - The quads video worked because the whole script was ONE idea in ONE place at ONE moment (you, tonight, looking up), so every line could be shown a few metres from the last one. Short glides, close-ups, overhead, POV, all in the same spot.
    - The trees script needed 10+ unrelated pictures (hill, Earth from space, city, galaxy, scientists, satellite, a forest researcher, friends, a lumberjack, farmland). Even with no hard cuts, long fast flights (hill -> space -> galaxy) blur so much they FEEL like cuts, and a camera can't fix a script that jumps between ideas.
    - Before writing: pick the ONE place and moment the whole video happens in. Every line must be showable there (bring the fact TO the place: a number in the sky, a prop in a hand), never by travelling to a new location. If a line needs a new place, cut or rewrite the line. Aim at ~40 s like the quads video.
    - Script check gets a new gate: list each line's picture; if more than 3 distinct places, or any place more than a short glide away, rewrite before showing the owner.70. (25 Dec 2026, owner on "7x More Trees": "the guy is always standing close to the camera and the world is small... keep the size of the humans realistic to actual earth in all scenes... at the start he's huge") REAL-WORLD SCALE IN EVERY SHOT.
    - People must be life-size against the world: a pine tree is 10-20x a person's height, a house about 4x, a hill dwarfs everyone. In the trees video the trees were a third of his height, so he looked like a giant on a model railway.
    - Show the scale with WIDE shots where the person is small in a big world (that is what makes it feel real and grown-up), then push in for faces. Never leave the hero filling the frame in front of tiny scenery.
    - Frame 1 and every set: check the ratio before building (person ~850 units tall in the kit -> trees 4000+ units, houses ~3000). Props a person holds stay person-size.
71. (25 Dec 2026, owner on the one-place trees rebuild: "it's good and better... but the visuals are very bare minimum, it's not showing what he is saying... I want the vid to be everything he's saying") ONE PLACE IS NOT MINIMAL. Rule 69 limits where things happen, not how much happens. Every line's subject must be shown literally, brought INTO the place: people for "everyone", a streetlight switching off for "no streetlights", the actual scientists, several rangers counting, the friend/ex/teacher as people, farms replacing the forest for "farming". A tag on a tree or a UI card alone is not showing it.

72. (26 Dec 2026, owner on the one-place builds of Dry Valleys + Krakatoa: "Both vids visuals are ass bro it's not even showing what the script is saying it's legit like the same shot the whole time") ONE PLACE + A DRIFTING CAMERA READS AS ONE SHOT. The line-by-line sheet proved it: the same wide backdrop with a small character for ~45 of 58 s. Rebuilt both as a SHOT LIST: a new composition for every phrase (~1.5-2 s each), each line shown literally (Sahara with an X, Antarctica map, boots from above, Mars set, flake -> vapour, ice-sheet cross-section, microscope "no rot", calendar 1883, logbook, thought-cloud guns, spyglass POV, gauge "off the scale", recognisable Earth with the wave lapping it), characters big, short whip-blur on each cut. Engine: engine/kit/sl.py (Shot(t0, draw, cam, ui) + make()), templates dv2.py / kr2.py. Before sending: (a) a contact sheet with one row per script sentence (4 frames each) and check every row shows its words; (b) motion_check "places" 35+ per minute, no place held > 2.5 s; (c) counters land on the spoken number when it is said; (d) 3 fresh-eyes review rounds. NOTE the tension with rule 69 ("there are still cuts"): these use fast whip cuts between shots. Owner verdict on the cut version: pending (ask him).

73. (27 Dec 2026, owner: "I just think the hooks are kinda ass") HOOK = THE FACT AS A PICTURE, NOT A REACTION. Frame 1 of a guy reacting under a title makes the viewer read the title, then decode the image. Rebuilt: Dry Valleys = a sunny, bone-dry canyon with a blizzard raging over the ice on both sides that stops dead at the canyon (storm/sun split, you with umbrella palm out, stunned); Krakatoa = the volcano blowing apart with one sharp shockwave ring (dark edge, no "force-field" fill), a ship knocked over and a palm bent in front, white flash into the next shot. Reviewers' traps: a straight brown strip reads as a ROAD; grey hatching reads as RAIN; white-on-white snow is invisible; a filled translucent dome reads as a snow globe; rows of dots read as lit windows; candy-stripe lava; straight lightning reads as a scratch. Check frame 1 with a fresh reviewer: "what does it read as in half a second?"

74. (27 Dec 2026, owner: "what about no cuts remember... fly or use cool ways to transition between sets when needed... not hard cut shit") LOCKED STYLE FOR EVERY WHAT-IF (overrides the hard cuts in rule 72; keeps its "a new picture every line"):
    - NO HARD CUTS. One continuous camera. A new picture every line (~1.5-2 s, ~25-30 beats per 40 s) comes from the CAMERA MOVING, not cutting: push into a close-up, tilt up to overhead, swing round to POV, pull back to a wide.
    - Changing place = a TRANSITION, never a cut: fly through the ceiling/window and across town; zoom THROUGH a phone screen, mirror, eye or plate into the next place; a story wipe (sneeze puff, steam, a door swinging) that clears into the new place; match moves (key object stays on the same screen spot: your plate -> mom's plate); whip-pans along rooms laid side by side. The only cut is the loop.
    - Look: grown-up animated (rule 65): teen "you" in a hoodie, thin soft outlines, real-world colours, warm lamp/window light, filmic grade, detailed sets with a foreground (rule 54), real-world scale (rule 70).
    - Every line shown literally (rules 46, 71); everyone acting (53); frame 1 = the claim as a picture + short white outlined title with one coloured word (73); last frame = frame 1.
    - Sound: Daniel, quiet whooshes on transitions (~0.10), foley for every action, room ambience, no music.
    - Process: script yes -> storyboard (one still per line + the transition into it) for the owner's OK -> voice -> build -> autocheck -> 2-3 fresh-eyes reviews -> owner.
    - Templates: engine/kit/qtonight.py (smooth camera, gold standard) + readaloud2.py (funny what-if beats). Not sl.py hard-cut shot lists.

75. (27 Dec 2026, Windsor YT last 28d, owner: "vids gone quiet, we gotta find a topic that consistently hits") SCOREBOARD 10-24 Dec:
    - TONIGHT moon 58.1K / Don't miss the biggest moon 54.1K (timely sky event, 2 for 2), You Wake Up in the Year 3026 28.1K (98% viewed, 620 likes), Worst Thing You Could Say 11.4K, Longest Night 4.6K, Dog Understands 89 Words 2.5K, Reactions 10x 2.3K. Everything else 1.0-1.4K (the floor).
    - Swipe (engaged/views 48-60%) and watch % (78-112%) are about the same on hits and flops: the difference is the TOPIC/packaging getting pushed, not retention.
    - Two lanes have repeated: (a) a real sky date + "you" (post the day before), (b) "You wake up in [another time]" with a big year. Next: sequels of 3026 (escalating like Stickadox's IQ 1,000 -> 1,000,000) + the Wolf Moon (closest full moon of 2027, 21-22 Jan).

76. (27 Dec, owner angry) The hook picture is shown ONCE (about 1 s), then every phrase after it gets its own new picture, the opening included. The 66mya v1 held the window/T. rex eye for the first 8 s over ~20 words, which broke rule 74. Before sending, check the first 10 s: no place held longer than about 1.5 s, and the frame-1 picture never comes back until the loop.

77. (27 Dec, vidIQ outliers + TikTok/IG outliers, last 4 weeks, small accounts) What breaks out in our lane right now:
   - SKY ALERTS: "Don't Miss the Christmas Supermoon" 1.1M from a 3.3K-sub channel; two more Christmas-supermoon Shorts 392K and 383K; an Ursids reel 131K from 123 followers. Plus our own 58K/54K moon videos. Every real sky date gets a "Don't miss" (about 3 days before) + "TONIGHT" (on the day) pair. Next: Wolf supermoon 21-22 Jan (closest full moon of 2027), Jupiter opposition 11 Feb, Mars 19 Feb, supermoon 20 Feb, total solar eclipse 2 Aug.
   - POV PHYSICS WHAT-IF with real numbers on screen and escalating tries: "What if you fell up?" 1.4M (8K followers), "How much water puts out the Sun?" 301K (1.6K), "tiny black hole hit you" 277K, "Everest falls from space" 159K, "water slide from space" 159K (59 followers). One continuous POV fall/flight fits rule 74.
   - Everyday-silly what-ifs (body swap, sneeze teleport, eat what you Googled) don't show up as space/science breakouts; owner also felt they weren't hits. Use the two lanes above between sky dates.

78. (27 Dec, owner) A video only goes to the owner when a fresh-eyes reviewer (new agent each round, never seen the work) scores BOTH the hook and the overall polish 7/10 or higher. Keep fixing and re-reviewing until it does. Never send a video with a sub-7 score and a "fixed it" note (the space station video went 6 -> 5 with hook 4 and was sent anyway; owner: "do it until it gets 7+ for all").

79. (Owner, 27 Dec 2026) The review bar goes up: aim for 9-10 from a fresh reviewer on both the hook and the polish. 7-8 is the lowest that ships, and nothing under 7 ever reaches him. When a video scores 7-8, use any time before its slot to push it higher, and keep the passing version as the fallback.
80. **VOICE LOCKED: Liam (Viral Short-Form Storyteller) `VCgLBmBjldJmfphyB8sZ`**, eleven_v4, generations_count 1 (owner, 27 Dec 2026, chosen after hearing Liam, Aaron Gerard, Marcus and Matt read the same ISS lines). It replaces Daniel (rule 24) for every new video.
81. (Owner, 28 Dec 2026: "10 tries and re dos, that's much usage a vid") USAGE BRAKE on reviews. (a) Get the hook right on stills first: render frame 1 plus 4-6 stills of the first 2 s and have a fresh reviewer score ONLY the hook (cheap, no full render) until it is 7+. (b) Then build the full video, check the stills yourself, and do ONE full render plus ONE fresh full review. (c) If it is under 7, fix and do at most 2 more full rounds (3 in total). If it still misses, stop and show the owner the best version with its scores, or swap the topic. Never grind 10+ rounds again (Baumgartner took 14, the water cloud 10). Reviewers contradict each other on frame 1; once a hook design has scored 7, lock it and do not redesign it for a later reviewer's taste.
82. (Owner, 30 Dec 2026: "these scripts are actually so bad... add like 'and there was two scientists'... more flowing") SCRIPT VOICE: tell it like a mate telling a story, one long flowing run joined with "and", "so", "and then", "because", "but", never choppy fact lines. Every script is a STORY ABOUT YOU where each beat is bigger or funnier than the last, at most ONE real fact as seasoning, a twist near the end, and a comment question people want to answer ("what would YOUR label say?"). Fact lists ("no potatoes, no clocks, the Moon moved 38 km") are banned, and so are premises where nothing happens (Say NO) or events you cannot go and see (Mars retrograde). Model: the Year 1,000,000 museum rewrite in jobs/week-2027-01-08/scripts.md.
83. (30 Dec 2026, owner: "go research other viral vids, compare yours, learn and upgrade") The 10M+ narrated what-if Shorts in our lane (studby 14.6M, GreenBroRants 11.2M, Ryex 16.8M) are "IN THIS WORLD, [one rule]" STORIES, 2-2.5 min, first person: rule -> funny everyday consequences -> "then there's me" underdog -> planted secret skill -> a big night where the rule causes a crisis -> the underdog saves the day using the rule -> emotional flip ending + callback joke. Zero facts. Science micro what-ifs win at 25 s in the Zack D. Films shape (premise -> mechanism -> consequence -> horrible downside). Full notes: research/2026-12-30-viral-story-scripts.md.
- 1 Jan 2027 (owner screenshots): "Someone Is Already Living In 2027" (timely New Year + you) = TikTok 6,597 views, 322 likes (~5%), 27 comments, 36 saves in a day vs YouTube 1.6K/16 likes. Sky alert "THIS SUNDAY: That Bright Star" = 165.5% avg viewed on YouTube. Untimely what-if "Everyone Near You Can Hear Your Thoughts" = 22 views in 20h. RULE: timely > untimely; TikTok is where engagement is; end on a comment question.

84. (1 Jan 2027, owner angry: "what is this visual style? ... we have sets and scenes that you swap to... more detail in the sets") NEVER build a Short on the flat wish.py "came-true" engine again (plain gradient backgrounds + hard cuts = the old style). Every video uses engine/kit/flyworld.py: detailed sets from locations.py (or custom detailed sets) laid side by side, ONE camera that whip-pans between them, pushes into close-ups on punchlines, tilts up to the sky; grown-up cast (qtonight HERO), thin outlines, film grade, karaoke captions. Templates: sayno2.py (rooms what-if), eclipse2.py (one street + sky that changes, lab). The 13 flat Shorts of 9-20 Jan are being rebuilt this way, soonest first; each swap = vidiq_social_post_draft_update(replaceScheduled, new media, full settings) and it needs a 2nd try on YouTube ("temporarilyUnavailable" the first time), then publish.

## 85. NEVER REPEAT A TOPIC: check HISTORY.md first (owner, 1 Jan 2027)
The 9-20 Jan batch repeated 5 topics we had already made: Eiffel Tower, Emu War, the raspberry cloud (Sgr B2, 1 Dec),
Freeze Time (8 Dec) and the sun disappearing, plus Say NO (a copy of Say YES, 28 Dec). The owner kept them because they were
already scheduled: "never ever make this mistake again". Before pitching or writing ANY script, run
`python3 engine/topic_check.py "<key word>" "<other key word>"` for every topic (names, places, the main thing).
Any match = pick a different topic. No sequels or flipped versions of old videos unless the owner asks for one.
