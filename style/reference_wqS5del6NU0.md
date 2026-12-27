# Reference: SensBlox, "Zombies Chase Sounds" (youtube.com/shorts/wqS5del6NU0)
The owner sent the file itself on 2026-12-27, so this is our own look at the frames (30 fps, 3851 frames, 720x960), measured. It replaces the AI reports, which were wrong on the main thing. Learn the craft, never copy the story, places or lines.
11.5M views, 94K likes, 128 s, posted 2026-12-05 (vidIQ, 2026-12-27).

## The main thing: the camera is a drone that flies to what is being said
- **42 shots, not 61.** Mean 3.1 s, median 2.7, shortest 1.8, longest 8.0. The "extra cuts" in the AI reports are the camera flying through something: the bridge tower (4.2), over the bunker roofs into the door and down the hall to the sign (13.7-18.2), under the garage door (23.4), out through the windscreen (68.8), over the wall (54.6), backward out of the empty bus and over the gap (105.2-106.2), out of the door to the last view (126.1).
- **One shot = one or two sentences, 2-5 things.** It drifts slowly on a thing (0.3-1.5 s), flies fast to the next (0.3-0.8 s), slows down again, exactly when the word is said.
- **Slow, fast, slow, cut.** Shots begin and end almost still (0.1-0.5 % of the width per frame) and reach 3-6 % in the middle. The cut is made on the calm, not in the speed.
- Fast frames are crisp: almost no motion blur (only the very first frame is blurred).

| Measured the same way | theirs | our wave | our home |
|---|---|---|---|
| camera speed, median (% of width per frame) | **0.89** | 0.14 | 0.13 |
| frames that fly (>2.5 %) | **22 %** | 0.6 % | 0.3 % |
| frames that stand still (<0.15 %) | **7 %** | 52 % | 53 % |
| mean shot | 3.1 s | 2.2 s | 2.6 s |
We cut more often and move six times less. This is what "has always felt off". Check every test with `scripts/camera_check.py`.

## Bodies (frames at 30 fps)
- Fast and simple. Sleeping to sitting upright when the siren starts: 4-5 frames. Hand to the number card 4, push 4, card over 4, hand away 2. Leaning onto the horn: about 9. Gate from shut to open: 3.
- The whole body is one clear shape: arms out and body at 45 degrees in the skate jump (about 11 frames in the air), upright again 1-2 frames after landing.
- Then they hold the pose and the camera keeps the picture alive. Small life in the hold: head turns, a blink, pupils move, two or three mouth shapes, a smile that comes after the last word (50.6, 100.6).
- Things in the world arrive together with the camera: the girl runs from the door to the horn while the camera flies the same way.
- Fear = eyes turn into big black holes; crying = drawn wet eyes. Faces swap in one frame.
- Zombies turn one after the other over about 0.7 s, the nearest last and biggest.
## World
- One connected place: city, wall, yard, bunker, workshop, bridge, hills lie where the camera can fly between them. Seen from the air first, so every later place is known.
- The hero ramp is built from doors and road signs in many colours. Signs carry the rule (NO NOISE AFTER DARK, SHHH!, QUIET). Children's drawings, tally marks, a stove, washing lines.
- Close, middle, far in every picture; often something passes right in front of the lens.
- Light tells the story: blue day, golden clouds, warm garage, pink dusk, red sunset for his line, blue night with red alarm flashes, pink for the goodbye, warm sunrise at the end.
## Captions
One word at a time, white, rounded, bold, black edge, at about 69 % of the height, same size, no pop.
## Their mistakes
The sky jumps from blue night (83.0) to pink (87.1) in the same minute. Hands sit in the steering wheel. Sound could not be listened to, only its loudness: it never goes really silent, not even at "everything went quiet".
