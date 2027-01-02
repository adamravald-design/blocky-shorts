# Klarp: the long-video channel

Second channel, long videos only (8-12 minutes), helping tips for men. Not the 3D style of the Shorts.

**Look (approved 2026-12-30):** detailed black and white ink drawings on pure black. Klarp's green hoodie and backwards cap are the strong colour; orange and red only for key words. Bold white text, simple cards, bars and clocks, made in code. Drawings come from an AI image tool, always from our own Klarp sheet in `look/`. `look/sample.js` drew the approved 11-second sample.

**Reference:** youtu.be/fDr58RsxmVo (The Rep Theory, 8:03, 6.1M views on 2026-12-30). What we learn from it, never copy its hero:
- Hook question, promise and proof with numbers in the first 30 seconds.
- A test the viewer does at the start, the result only at the end.
- Numbered steps, each ending with a reason to hear the next.
- Drawings stand almost still; text, clocks and bars move. New picture every 3-6 seconds.
- Calm male voice, about 170 words a minute. No memes or GIFs.

**Rules:** every fact checked at its source and listed in `facts.md`; no brand marks in drawings; kind to women, a no is a no; every video clearly different.

## How a film is made (from the first 47 seconds)
- **Klarp = B** (`look/klarp_B.png`). Narrator: Brian, calm and steady. Klarp's own lines: Brandon. The girl: Katie.
- Drawings: one AI ink drawing per idea on pure black, always with Klarp B and the girl as reference pictures. Put several poses, faces or objects in one drawing and cut them out in code: cheaper, and the face stays the same.
- Real drawing cost at 2K: about 140 credits with no reference, 260 with one, 380 with two.
- Never leave the screen black while the voice talks: check every picture for black before sending.
- A brand-like mark on a shoe comes back often: look at the shoes up close and paint it out.

## The full film (first one: `crush`, 8:53, built 2026-12-30)
Everything is in `crush/film/`; run it from one folder that also has `f/Poppins-Bold.ttf`.
1. Voices in long takes (`v/`), word times in `tr.json`. `flow.py` (uses `tl.py`) puts every line in order with short pauses and writes `time_full.json`.
2. `page.js` = every shot after the opening. A shot starts at a word (`w('n1','spotlight',1)` = second time the word is said) so text lands on the word. `film3.js` draws it, `film2.js` draws the opening.
3. `look.sh` = contact sheets of all shots; `strip.py out.png 195:199:.13` = a close look at a movement; `dark.py` = finds black moments; `redo.py 84 163` = draws only the shots at those seconds again.
4. `events.js` finds the moment every text, bubble, bar and line arrives; `mix_full.py` gives each its sound; `master.sh` = -16 LUFS; `enc.sh` = the film. Listen check: faster-whisper against the script.
5. `srt.py` = correct subtitles (automatic ones hear "Clark").

What went wrong the first time, so check it:
- Which time a word is said: five texts came too early because the word was counted wrong.
- A shot that starts with an empty screen until the first word lands: put a heading there from the first picture.
- A thrown ball must leave from the hand, never pass through text, and never hang in the air when it has arrived.
- Bubbles over faces, text over hands, titles running off the right edge.
- Thin arrows from the font: draw them.
Real cost: about 14,100 ElevenLabs credits for 36 drawings, voices and 18 sounds.

## The second film (`speech`, 9:00, built 2026-12-30)
Same way, everything in `speech/film/`. New: no separate opening; the shots are written in `shots.js` and `page.py` joins them with the helpers of film 1 into `page.js` (run it after every edit); `clean.py` paints out marks in the drawings. Real cost: about 16,800 credits (the price of a drawing had doubled).

New faults found, so check them too:
- **A first word cut off ("Thanks!", "I", "So...").** The word list can be up to half a second late after a stage direction in [brackets]. Compare every short character line with where the sound really starts.
- Falling or moving things that cross a text.
- A red line through a sentence that already says "don't": it turns into its opposite.
- Cut drawings with a hard edge: fade the side that is cut.
- One sound far louder than the rest (a crack in the campfire).

## The third film (`clothes`, 9:16, built 2026-12-31, opening rebuilt the same day)
Same way, everything in `clothes/film/`. New: the shots are written in `body.js`, cut drawings in `head.js`, the hanging price tags in `hud.js`; `build.sh` joins them, `chk.js` runs every shot without drawing (finds errors in seconds). `mix_full.py` = `seg(sound, from, to, when, level)` plays only a piece of a long sound. Cost: roughly 18,000-20,000 credits.

New faults found, so check them too:
- "NOT JANUARY" with a red line through it: the line takes the "not" away. Cross out only the wrong thing.
- Labels lying on people, and a word like "SHORT" landing on somebody in a crowd: put such words big in the middle, alone.
- A price tag that changes colour before it has turned: each side has its own colour.
- Two seconds of black before a text that comes late in its shot: fill the time with a drawing (`dark.py` finds it).
- A counter in the corner (the $40 tag) must never cover a face.

## Film 4, quiet guys (`quiet/`, 2027-01-01, 10:06)
Everything in `quiet/film/`: `base.js`, `head.js`, `help3.js` hold the tools, `hud.js` the NIGHT 1-8 sign, `body1-3.js` the 203 shots; `build.sh` joins them. New: one picture of the whole table that the camera moves across (`pull`, `cam`), so six people need few drawings. Cost about 18,300 credits.
New faults found, so check them too:
- **A drawing that is missing for one single frame**: the browser took the picture before the drawing was ready. `film3.js` now waits until every drawing is decoded and painted before it takes the picture, and `flick.py` finds every blink and every dark gap in the finished frames (about a minute). Bubbles that pop in and the turning sign show up there too: look at the three pictures before calling it a fault. Film 3 has one real one, a single frame at 5:00.
- In a shot, `u` is time in the shot and `t` is time in the film. Mixing them shows the end of a movement from the start.
- A search that never finds anything: when the picture promises something (a magnifier), show the find before the cut.
- A cut-out in front of another drawing needs `ltn(...)`, or its black box covers what is behind it.
- Speech bubbles off the right edge, and text on faces: look at every shot at least twice in its own time, not only in the middle.

## Film 5, comfortable anywhere (`comfortable/`, 2027-01-02, 10:26)
Everything in `comfortable/film/`, 193 shots, 22 drawings. New: `help5.js` (two heart lines in the corner, sweat, candle light, film-camera corners, note, water glass), two drawings of the same table (everybody tense, everybody laughing) that the camera moves across, `stp.sh` (strips of 8 pictures to check a movement). Cost 19,460 credits: voices 9,956, drawings 9,451, three sounds 53.
New faults found, so check them too:
- **Cut first sounds in nine lines** ("Start" became "art", "First day?" became "Or stay?"): the word list starts late. `ext.py` now walks back from every cut to the real silence, and forward at the end, and never takes sound that another piece uses. Run `hear4.py` on the finished sound and check every first word that comes back wrong.
- A text that waits for its word while the screen is black (up to 1.3 s): `flick.py` lists the dark gaps; put the text or drawing on the first picture of the shot.
- The heart box in the corner lay on caps and hair: move the person left when a box is in the corner.
- The reveal came too early: the camera showed Theo's face before the voice said "It's Theo". Show slippers first.
- A word that shrinks or grows needs its own space beside it ("MAKE ITSMALL").

## The opening: help first (new rule, 2026-12-31)
Film 1 kept only 22 % (1:56 of 8:53, 16 h, 61 views). Our first tip came at 1:16, 1:11 and 1:35. The Rep Theory's three million-view films:
| Film | Proof with a number | What you will get, said by | First part starts |
|---|---|---|---|
| Tendons, 6.1M | 0:17 | 0:05 | 0:35, a hold you do right now |
| Quit the Gym, 2.2M | 0:12 | 0:35 | 0:00 a push-up test, 1:21 reason five |
| Skinny guys, 1.1M | 0:00 | 0:25 | 0:35 |
So: 1) the curious thing in the first five seconds, 2) say what they will learn, 3) one proof with a number, 4) first tip at about 0:35-0:40, 5) never a silent countdown, 6) the story about Klarp comes after the first tip, not before. Film 3 was rebuilt this way before posting (first tip 1:35 -> 0:41, 9:41 -> 9:16; 83 credits). `flow.py` holds the order of every sentence, so an opening can be moved in minutes.

**Film 1's retention graph (2026-12-31 23:19, 27 h, average 2:11 = 24.7 %).** The curve moves in steps of 1/14, so it seems to rest on only about 14 viewings; times are read off the picture, +-5 s.
- 0:06-0:17: 93 %, flat. **The silent countdown lost nobody; the quiz held.** The guess above that the countdown was the fault was wrong.
- 0:17-0:33: 93 -> 57 %, the big drop: "falls into one of three groups ... At the end, I'll tell you which one you picked. This is Klarp."
- 0:43 50 %, 1:21 36 % (just as move one starts), 2:47 22 % (long explanation of "I am excited"), then almost flat: 3 stay from 2:47 to 5:20, 1 almost to the end.
- Lesson so far: after the hook, go straight to the help. No talk about how the answers are sorted, no "at the end I'll tell you" without giving something first. Check against films 2 and 3 before making it a rule.

**Views are not clicks (since 2026-08-24):** YouTube counts a view from the first frame, also when a film starts by itself on the home page (https://blog.youtube/inside-youtube/engaged-views-youtube-explained/). Click rate, average time and retention still rest on "engaged views". Film 1 at 27 h: 108 views, 1,164 impressions, 1.7 % clicks (about 20 clicks; the newest ~560 impressions about 1.2 %), 0.9 watch hours, average 2:11, so about 25 real viewings. Judge by engaged views, clicks and time, not by the big number.

**Film 1 and 2, 2027-01-01 morning.** Film 1: 31 h 130 views, 1,400 impressions, 2.1 %; 39 h 197 views. Film 2 (speech) at 23 h: 320 impressions, almost all in one burst about 8-10 h after upload and then flat; 1.2 % (about 4 clicks), 5 views, 2:39, all from suggested videos, 1 like, 1 comment. Too few people to judge.
**Thumbnail rule:** it must make sense at 246 px to somebody who has not seen the film, and must not give away the answer the film saves for the end.

**Thumbnails** (`crush/thumb/`): two people in contrast, large faces, two or three words, at most one red arrow; one new drawing each (380 credits), text in code (`mk.js` + `thumbs.js`, drawings as `d_a.png`, `d_b.png`). Always look at it 168 pixels wide before sending, and keep the bottom right corner free of text (YouTube puts the length there).
