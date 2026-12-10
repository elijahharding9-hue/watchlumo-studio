# The Shadow Rule v2: owner brief (10 Dec 2026, 23:55)

**OWNER RULE (23:57): DO NOT START BUILDING when he says "build shadow v2".** It's a big project, so first LOCK the idea with him: confirm the topic/script is still the one, the character designs (show a test still of each blocky character), the sets, a shot-by-shot flow of what each character is doing and where the camera goes, and the length/render time. Build only after he explicitly says it's locked. He sees this as possibly 'the upgrade we need to blow up', so get it right.

The owner wants it "like how it is in the vid" (the blocky Hollow Creek reference):
- Full 3D blocky characters INSIDE the sets (blocky-story-studio skill), with the same light and real shadows. No 2D cast pasted on top.
- The story FLOWS: characters walk, act and do things the whole time (Dad cooking, the kid coming downstairs, walking to the truck, driving, fishing, walking to the dock). Nobody just stands there.
- The camera follows the action from different angles (over-the-shoulder, low, tracking, close), not a still with a cut on every line.
- Bright, warm, cosy "in my town" mood: sunny daylight, saturated colour, soft music. No horror stings or drones and no sepia gloom (the flashback can be a light warm tint only).
- Keep the current voiceover (jobs/next-shadow/raw.mp3, words.json). NO new voice generation.

Build: one Blender scene per location (house exterior + street, kitchen, grandma's kitchen, lake, dock), animated blocking keyed to words.json.
Render about 99s at 720x1280 to 1080p, Cycles at a low sample count, in chunks across turns.
Shadows are the story: Dad and the kid must cast NO shadow (shadow-catcher off: `visible_shadow=False` on their objects). Everyone else casts one.
