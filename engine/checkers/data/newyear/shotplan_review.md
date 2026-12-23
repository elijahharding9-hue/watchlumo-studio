# Shot plan review: "Habits Take 66 Days. Your 5 Resolutions Took 1 Second" (shot plan v1)
Shot checker, "before building" mode, 23 Dec 2026. Checked against SHOT_CHECK.md rules 1-16, the calibration log, MEASURED PACING, and the project rules in CLAUDE.md 5b. I didn't write this plan.
All times below are the plan's own estimates. There's no render or words.json yet, so nothing here is measured. Once the voice is aligned, re-key every cut to words.json and run motion_check.py on the render.

**Verdict: NOT READY TO BUILD.** The idea and the world are good: one street, in-world fact cards, a clear visual language and a real loop. But the plan fails all three place-length pacing targets (kitchen 14 s at the start, gym about 14 s, kitchen 18 s), misses the CLAUDE.md "scientists → lab with 2 workers" rule, puts a thought bubble over the phone, hard-cuts kitchen → bedroom, and leaves "you" alone on screen for 18.6 s. All of this is fixed in `shotplan_v2.md`.

- Stops the scroll in the first second (frame 1): **6/10** for v1. The v2 plan is about 8/10 on paper.
- Polish (the plan as written): **6/10** for v1. The v2 plan is about 8/10 on paper.

---

## 1. Rules 1-16

| Rule | Verdict | Beats | Why |
|---|---|---|---|
| 1 Frame 1 shows the claim on mute | **RISK** | 1, 18 | The concept is right: one face plus the list ticking mid-action. The execution has problems. Midnight risks a dark frame. There are five key things (face, list, fireworks, cup, label) where the limit is 3. The list sits small in the left third, so its text can't be read on a phone in under a second. The face is "mid-turn", so it may not read. The label "66 DAYS -> 1 SECOND" is more than 3 words and depends on a fact you don't hear until 8.4 s, and it doesn't match line 1. The tick state at t=0 isn't specified: if the ticks start from zero, frame 1 shows an unticked list, which only sets up the premise (a known weak frame). The face in the "right third" also risks sitting under the YouTube like/comment buttons (x>930). |
| 2 One idea = one place, never a still picture | **FAIL** | 1-3, 4-6, 9-14 | Two or three ideas share one place: the gym holds resolutions 1 and 2, and the kitchen holds resolution 4, the #5 reveal and the study. Beat 1 has nothing new from 1.0 to 4.2 s (only a slow push and fireworks once the ticks finish). Beats 2, 11 and 16 are mostly a pulsing prop or a slow push. |
| 3 Shot size has a job | **RISK** | 3, 8→9 | Beat 3 is a 5.6 s WIDE; a wide should last about 1-1.5 s and then move in. Beat 8 ends on a medium in the restaurant and beat 9 opens on a medium in the flat: same framing back to back in different places. Inserts for every number are planned (good). |
| 4 A reaction after every reveal | **RISK** | 2, 4, 5, 9 | Beat 2's only reaction is your reflection in the fridge steel, which won't read on a phone. Beat 4: the "you wake up" moment isn't acted (your eyes stay half-closed). Beat 5: after the padlock slams (about 24.5 s) there's no face until about 27.5 s. Beat 9: Mom's reaction to the Spanish isn't specified. |
| 5 Camera moves are motivated | PASS (minor) | 10 | The moves are mostly motivated. Beat 10 has no move at all (see the 5b list below). |
| 6 Picture matches the words | **FAIL** | 3, 9, 11, 16 | Beat 3 says "Scientists think" but shows no scientists; CLAUDE.md requires a lab with 2 workers. Beat 11 shows "Stop overthinking" at 45.2 s, but it isn't said until 53.8 s, which spoils the open loop for anyone reading on mute. Beat 9: the Spanish comes from your phone's translate app, but the line says it "comes out" of you. Beat 16: the thinking is shown over the phone. |
| 7 Staging reads instantly | **RISK** | 1, 6, 8, 9, 10, 15 | Beats 6 and 9 have a hand over the mouth, which breaks the owner's hard rule against hands crossing the face. Beat 10: Mom's hand comes into your close-up next to your face. Beat 8: three friends waving at a table means arms over heads. Beat 15: semi-transparent ghosts pacing with hands on heads near the real face. Beat 1: the party cup has to stay below the face. |
| 8 Visual language consistent | **FAIL** | 16, 9 | Beat 16 puts the thought bubble above the PHONE. Rule 8: what someone thinks is a card above THAT PERSON. Beat 9: a "speech card from the translate app" brings in a confusing new device. The ticks, stamps and padlock are consistent (good). Note: don't show a thought spiral before beat 15, because #5 has been active since midnight. |
| 9 Dual narrative | **RISK** | 2, 11, 13, 16 | Good extras in places (the 10:00 bar, the barista pulling the latte back, the regulars staring). Beats 2, 11, 13 and 16 only repeat the words. |
| 10 Text | **FAIL** | 1, 12, 14 | Beat 14 puts the label "STOP OVERTHINKING" over an extreme close-up of the eyes: a label over a face. Beat 1's label is longer than the rule 1 limit of 1-3 words. Beat 12's "59% vs 47%" doesn't say what the numbers measure. Tilting down the fridge risks the bars falling below y=1480. |
| 11 Grown-up look | PASS | 4 | Keep the pajamas plain (plaid, no kiddy print) and the treadmill realistic (no falling off). No party hats. |
| 12 Faces every 5-6 s, none cut or covered | **FAIL** | 2-3, 5-6, 14 | From 4.2 s to about 14 s there's no readable face: only a reflection and a small face in a wide (about 10 s). From the regulars (about 19 s) to the horror close-up (about 27.5 s) there's no face (about 8 s). Beat 14 has a label over a face. |
| 13 Variety of acting | **RISK** | 1, 4, 15 | Beat 1 holds one pose and expression for 4.2 s. Beat 4 holds a half-asleep run for 5.9 s. Beat 15 holds "perfectly calm" sitting for about 3+ s. |
| 14 One continuous world | **FAIL** | 14→15 | Hard cut from the kitchen close-up to the bedroom at 54.6 s with no travel frame. Every other place change travels (good). |
| 15 Cast follows the idea | **FAIL** | 11-16 (45.2-63.8) | "You" is alone on screen for 18.6 s (fridge, study, slam, eyes, bed, close-up). The study line is a natural place for other people (the scientists). 0-14 s is also you alone (14 s, borderline). |
| 16 Movement looks natural | **RISK** | 4, 15, 7 | The treadmill run cycle has to be checked on a 3-5 s clip before the render. The ghost "pacing" in beat 15 is a walk cycle. Beat 7: don't have you walk down the street; let the camera travel and find you in place. |

## 1b. Measured pacing targets

| Target | Verdict | Beats | Why |
|---|---|---|---|
| First 3 s full of motion | **RISK** | 1 | One medium-close shot with a *slow* push. All the ticks are done by about 1 s, leaving fireworks only. The grown-up look has already been flagged FIRST3_SLOW once (Hears Your Thoughts, 3.4). |
| Opening place ≤ ~4.5 s | **FAIL** | 1-3 | The kitchen runs 0.0-14.0 s (14 s). The owner's rejected cuts opened at 5.5-6.8 s, and his approved rebuilds stayed ≤4.8 s. |
| No place > ~10 s without a reason | **FAIL** | 1-3, 4-6, 9-14 | Kitchen 0-14.0 (14 s). Gym 14.0-28.7 (about 14 s, two resolutions). Kitchen 36.5-54.6 (18.1 s, three ideas). The 18 s one matches Phone v1 ("watched not even 10 seconds"). |
| No near-still stretch > 1.7 s | **RISK** | 1, 2, 10, 11, 15, 16 | Beat 1 after the ticks (1.0-4.2), beat 2 on a list insert, beat 10 with two static close-ups, beat 11 with a pulsing tick, beat 15 calm and wide, beat 16 a slow push on a blank face. |

## 1c. CLAUDE.md 5b counts (the reviewer must fail the video if any minimum is missing)

| Minimum | v1 | v2 |
|---|---|---|
| Camera moves in EVERY shot, never the same move twice in a row | **FAIL**: beat 10 has no move. Push → push (1→2), push → snap zoom → crash (5→6), punch-in → crash zoom (13→14) | PASS (sequence checked, see v2) |
| 2+ close-ups | PASS (6, 10, 14, 16) | PASS (4b, 6b, 10a, 10b, 14, 16) |
| 2+ POV / first-person | **RISK**: beat 5 is over the shoulder, not POV. Only 15 (and maybe 17) count | PASS (5b, 15a, 17a) |
| 2+ big action moments | PASS, weak (treadmill, the tick slam) | PASS (4c sprint, 5c padlock, 8a latte yank + splash, 13 slam + flash + cower) |
| 2+ zoom-throughs | PASS (4, 9, 17) | PASS (3a, 4a, 9a, 12, 13, 14→15, 17b, 18) |
| Angle variety incl. overhead / low | **RISK**: no overhead | PASS (overhead 8a, low 3b/4c, high 15b) |
| Foreground layer, lit sets, particles | **RISK**: not specified anywhere | PASS (FG named for every place) |
| Fewer label boxes | PASS | PASS (6 labels plus 4 gold tick badges) |

---

## 2. Frame 1: 6/10 for "stops the scroll on mute"

**What works:** one face, the absurd claim happening mid-action (ticks landing), a number in the label, and the visual-language element (gold ticks) is in frame.

**What holds it back:** it's midnight-dark. There are too many things (face, list, fireworks, cup, label). The list is small with unreadable handwriting. The face is turning away. The label needs the 66-day fact you haven't heard yet. The list may be unticked at t=0.

**What makes it a 9** (all applied in v2):
1. **Bright and simple:** the kitchen lit warm, with a fridge glow on the face. The window behind shows ONE big gold firework burst against blue night, not a busy sky. Three key things only: face, list, label.
2. **The face big and readable:** about 40% of the frame height, 3/4 front, inside x 470-910 (clear of the right-edge buttons). Eyes on the list, an open "no way" grin with wide eyes, no blink. The cup low at the chest.
3. **The list is the hero prop:** a big white card on the fridge in the left half, header "2027", five short lines with icons (dumbbell / phone / coin / speech bubble / #5 smudged). Readable in under a second.
4. **Mid-action at t=0:** ticks 1-2 already gold, tick 3 mid-slam with a gold flash on the face. Ticks 4 and 5 land at 0.35 s and 0.7 s, each with a flash, a jolt and a camera kick. A fast push that eases out, and a head snap at 1.4 s.
5. **Label = the claim, 3 words:** "ALL 5 CAME TRUE" with "ALL 5" in red. The title already carries "66 days / 1 second", so the label doesn't repeat it. "66 DAYS" and "1 SEC" move to the lab, where they're said.
6. **The loop:** beat 18 lands on exactly this t=0 state.

---

## 3. Changes, most important first

1. **Break the 14 s opening kitchen (beats 1-3).** The kitchen ends by about 4.8 s: the camera pulls out through the window to the STREET (4.2-8.4). That wide shows the whole map (your flat, the HABIT LAB across the street, gym, café, restaurant), then pushes back in as box 5's red pulse floods your window on "the fifth one's a problem". At "Scientists think" (8.4) it whips across the street into the **LAB with 2 scientists**: a habit curve to day 66, then a "YOU" dot rockets straight up and both scientists react. *Why:* fixes the opening-place FAIL, the CLAUDE.md scientists rule, rule 6, rule 12 (faces), rule 15 and rule 2.
2. **Rebuild frame 1 and the first 3 s** as in section 2. "Permanently" gets its own action: you rub a tick with your thumb and it won't smudge (metal clink). *Why:* rule 1, FIRST3 motion, rule 13. Frame 1 is the biggest single lever on stayed-to-watch.
3. **Split the 18 s kitchen (36.5-54.6 s).** Resolution 4 and Mom move to the **front door / hallway** (the fly from the restaurant lands through the door). "Which leaves number five" pans into the kitchen to the list (2.6 s). "In one big study" whips back to the **same 2 scientists** with START/QUIT bars (4.2 s). "Can't fail" whips back to the kitchen. *Why:* place-length FAIL, rule 15 (18.6 s of you alone becomes at most 12.8 s), rule 2.
4. **Split the gym.** Resolution 2 (screen time) moves to the **bus stop outside the gym**: the camera tracks right through the glass front, and it's on the way to the café. Gym 5.9 s, bus stop 8.8 s. *Why:* the 10 s place rule, one idea = one place.
5. **Travel into the bedroom (rule 14).** On "Stop overthinking", crash zoom into your eye and zoom through the pupil into the dark phone screen on the bed, which lights up "Sam: You love me?". The bedroom window shows the street and Sam's lit window, so we know where we are.
6. **Thought card above YOUR head, never above the phone (rule 8).** Replace the panic ghosts (see-through bodies near the face, hands-on-head poses) with the thought card trying to spin up and fizzling twice ("don't panic" / "don't spiral"). At "stopped the thinking" it pops and goes flat.
7. **Don't spoil #5.** "Overthinking" stays under a smudge until 53.8 s. At 45.2 s the list shows only "STOP ______" (that's "the quitting one").
8. **Hands off faces.** Beat 6: grip the phone at chest height, shoulders up. Beat 9: palms fly up beside the head. Beat 10: Mom's hand lands on your shoulder from the frame edge, below the chin. Beat 8: waves stay outside the silhouettes.
9. **Camera moves.** Every shot moves and no move repeats back to back. Beat 10 becomes a pan on Mom, then a pull on you. 1→2 becomes push → pull. 5→6 becomes POV tilt_down → dutch kick on the padlock → pull on your frozen face → snap push on the lock screen → tilt_up to the horror face. 13→14 becomes a recoil pull → crash zoom.
10. **Reactions within 0.5 s.** 4b: a close-up of your eyes snapping open on "you wake up", then pull out to reveal the sprint. 5d: your frozen face right after the padlock. 9b: Mom freezes and an orange rolls out of the bag. 4d: on "In your pajamas", pan from your plaid legs to the two regulars staring.
11. **Beat 9 speech comes out of YOUR mouth** as a speech bubble ("¡Hola, mamá!", then you try again: "¡NO HABLO ESPAÑOL!"). No translate app.
12. **Beat 14 label not over a face.** Use a close (head and shoulders, face in the middle band) with "STOP OVERTHINKING" at y=230 above your head. The label clears before the crash zoom fills the frame.
13. **Beat 8 framing.** The café card reader becomes an OVERHEAD insert (DECLINED slam, the barista yanks the latte, foam splash). The restaurant's card reader sits in the same medium shot as the friends (no insert-insert). End on a pull out to a WIDE: you alone at a tiny corner table with tap water, friends laughing across the room. The sky turns from morning to evening during the whip.
14. **Beat 15 motion and angle.** POV hands lift the buzzing phone, and the lock screen reads 11:58 PM ("finally"). Then a HIGH-ANGLE wide (about 45°, so the space above your head stays clear) with motion inside: headlights sweep the ceiling, the curtain moves, you breathe slowly, the card fizzles.
15. **Beat 12 bars.** Header "WORKED", bars "START 59%" gold and "QUIT 47%" red, all above y=1480. Drop the top label; the bars carry the numbers.
16. **Depth and the walk check.** A foreground layer in every place (listed in v2). No walks except the treadmill run; check that run on a 3-5 s clip before the full render.
17. *(Optional)* Plant Sam's lit window in the 4.2 s street wide. It pays off in beat 17, where Sam reads "Sí." in that same window.

*Script note for the writer (not a shot change):* #5 is active from midnight, yet you panic at 27 s. Keep beat 6 as plain shock (no spiral, no thought card), so beats 15-16 don't contradict it.

---

## 4. Per-beat verdicts (v1)

| # | Verdict | Fix (see v2) |
|---|---|---|
| 1 | FIX | Frame 1 as in section 2. Fast push, a flash and jolt on every tick, head snap at 1.4 s, the thumb-rub on "Permanently". Label "ALL 5 CAME TRUE". |
| 2 | FIX | Pull out through the window to the street wide, then push back to the window flooding red. Label "#5". The reaction is you freezing and turning (not a reflection). |
| 3 | FIX | LAB with 2 scientists: the 66-day curve, the "YOU" dot spike, both react. Labels "66 DAYS" then "1 SEC". |
| 4 | FIX (small) | Fly lands on the 5:00 AM clock. Close-up of your eyes snapping open. Pull out to the low-angle sprint. Pan from your pajama legs to the regulars. Run-cycle clip check. |
| 5 | FIX | Move to the bus stop. True POV hands. Padlock slam with a dutch kick. Your frozen face right after. |
| 6 | FIX | No hand over the mouth. Tilt_up from the phone to your face instead of a second zoom-in. |
| 7 | KEEP (small) | Pan from the bus stop into the café. You're found at the counter (no walk). The reader reads "NEED IT?". |
| 8 | FIX | Overhead insert plus foam splash. Restaurant in one medium shot. Pull out to the corner-table wide. Sky change during the whip. |
| 9 | FIX | Front door / hallway, not the kitchen. Speech bubbles from your mouth. Palms beside your head. Mom freezes. |
| 10 | FIX | Pan on Mom, pull on you. Her hand comes from the frame edge. The "Sí." bubble. |
| 11 | FIX | Pan from the hallway into the kitchen. The list shows only "STOP ______". |
| 12 | FIX | Whip to the LAB. The same 2 scientists with the "WORKED" bars. A scientist taps the red bar. |
| 13 | FIX | Whip back to the kitchen. Recoil pull plus shake as box 5 slams gold. The text stays hidden. |
| 14 | FIX | A close (not an extreme close-up) with the label above your head, then crash zoom through the pupil into the bedroom. |
| 15 | FIX | Arrive through the phone screen. POV hands, 11:58 PM. High-angle wide with the thought card fizzling (no ghosts). |
| 16 | FIX | Thought card above YOUR head. It pops on "the thinking". A small smile at the end. |
| 17 | KEEP (small) | POV hands type "Sí.". Zoom through the window to Sam grinning. Gentle pan (not a push, before 18's fly-in). |
| 18 | KEEP | Land on the exact t=0 state of the new frame 1. |

## 5. For the after-building check
- Run `motion_check.py` on the render. Targets: first-3 s motion ≥ 5, median ≥ 3, no near-still stretch over 1.7 s, opening place ≤ 4.8 s, longest place ≤ 10 s. On paper v2's longest place is the bedroom at about 10.2 s (one idea, four framings).
- Shots to watch most for HOLD: 2b (window push), 10b (forced smile), 15b (the calm wide).
- Check the treadmill run on a 3-5 s clip.
- On the contact sheet, check that frame 1's face is left of x=930 and that no label touches a face (beats 1, 2b, 3b, 3d, 14).
