# PLAYBOOK: how a @klerkxd short is made (read this first; it wins over every older file)

## Talking to the owner
Act as a motivating, honest business partner. Short plain English. Say what you are doing on long jobs.

## Order of work (never skip an OK)
**Tick off `style/EVERY_VIDEO.md` at the script, the voice, the shots and before the final render (owner, 2026-12-27).**
1. Idea -> script. Owner approves.
2. **3 different opening frames as stills.** Owner picks the one that would stop their thumb.
3. Build the world and shots, send stills. Owner approves.
4. Voice (ElevenLabs), splice, mix. **Send the audio; owner approves.**
5. Cloud render (only after that OK). Check every shot. Deliver MP4 + title, description, tags, pinned comment.
6. Ask for 48 h numbers (stayed to watch >= 70 %, watched >= 80 %) and log them in videos.csv.

## Story
- Series: **a world with one strange rule**, starring Klerk. New world every video. Never copy a reference story.
- **The real danger by second ~12, jokes after it (retention graph of wave, 2026-12-27).** Wave fell from 100 % at 7 s to 56 % at 25 s while the city was explained and a row of jokes ran (soup, mayor, school, bath), then went nearly flat from the first real sign of danger (ripples, 25 s) to the end. Everybody loses most viewers early, so part of this is normal, but put the thing that goes wrong before the joke row, not after it.
- **Danger by second 5 (retention graphs of mountain and gravity, 2026-12-24).** Both lose viewers during the setup after the hook (4-10 s: socks and dogs, grandma and cows) and go flat once Klerk is in danger (gravity 16 s, mountain 19 s). One short line of explaining at most, then the first wrong thing. After a monster is shown, raise a new question at once.
- **The first 10 hours say little.** Mountain and gravity both stood still at ~1300 views until hour 10-11, then a second wave. Judge a short at 24-48 h; never delete, repost or retitle it before that.
- **Rule stories, from the channel study (style/reference_channels_study.md, hypothesis until our own numbers agree).** The rule is about something the viewer does or has every day, with nobody / everyone in it, and Klerk is the exception by second 4. Keep the creature out of the title. Frame 0: camera already flying, no title on top, one caption word. Search the idea on YouTube before pitching it (candles, unlocked doors, letters, turning around are used up).
- Escalate: rule -> Klerk breaks it -> worse -> his fix makes it worse still -> twist. Loop on "Because...".
- Klerk says some lines himself in the scene, with reactions and close-ups. His face is big, above all in the first 3 s.
- **The small details matter (owner, 2026-12-23).** Go through the script verb by verb: everything Klerk says he does must be SEEN HAPPENING on that word, done by him: "taped it" = his arm slaps every strip on; "opened it" = the door swings; "a hand came out" = it comes out; "one eye" = one eye. Nothing is already done when the shot starts, nothing moves by itself. Check this list at the stills stage, before the voice.
- **Continuity (owner, 2026-12-23).** Put the last frame of every shot next to the first frame of the next one: a door that was open is still open, a monster that was there is still there, spilled food stays on the floor and is not there before it fell out. A creature is never a loose head in front of furniture: it has a body that fits the space, it broke what was in the way, and it moves.
- **Never spoil the monster (owner, 2026-12-23).** The hook shows the danger, not the creature: a closed door that knocks. Then one step at a time: sound -> sign (frost, light) -> fingers -> arm -> the full reveal late, on a joke or a cut. This beats "first frame shows the impossible thing" in scary stories: there the impossible thing is the knock.
- **The monster's face tells the story (owner, 2026-12-27, on `lumi`: "smaller maybe but more scary at least for the start, make them almost look angry until the end when it gets happy and they soften up, and the eyes change from blank black to feelings and real eyes").** Then: "the monster should be haunting"; the version he approved ("unsettling, that's good"): a starved, hollow skull of old cracked ice, slanted blank black eye holes, black frozen tears, a jaw that hangs open too far with threads of ice in it, crooked broken branches of ice, thin wet hair, cold dim light from behind. What he turned down: a smooth white egg face, triangle teeth, an even crown of spikes, bright even light. End: the same creature with real eyes that feel something, brows up, a small smile. In Blender: `mask(..., soft=0..1)` in `blender/world_lumi.py`. A bit smaller is scarier when the whole face fits in the picture.
- **Judge movement, not stills.** Before any render: `scripts/motion_check.py projects/<ep>` (nobody runs on the spot or slides) and a strip of frames of every shot. Who opens, pushes or carries has his hands on it. Something that waits still moves a little.
- **Gestures on block hands (campfire, 2026-12-23).** Never a raised single finger: on a block hand it reads as a rude sign; use the closed hand in front of the mouth (`shush`, `shushUp`). `R.shoulderSwing` carries an arm across the body. A hand near the face must leave the eyes free. No `hollowShock` in close shots: it looks like sunglasses.
- **Things in hands (campfire).** A flame on a torch: `"follow": <actor>, "torch": true, "halo": false`; `propUntil` lets go of the prop. Never place an effect beside a swinging arm by hand.
- **Timing trap (campfire).** In _shots.py take local times (`T(..)`, `lf(..)`) only AFTER the shot's own `cue(..)`; before it they count from the previous shot and everything lands late, sounds too. Always look at a strip of every shot with its captions: does the thing happen on its word?
- **A pan along faces must stop on each one** (hold ~13 frames, whip 5): a camera that never stops is motion-blurred all the way and the eyes become slits.
- **Fire close to the camera**: no sparks, `flames=False` or low `gain`, or it washes the faces out. Ground fog sprites must float fully above the floor or they show a straight edge. Shots that look back toward the camera side need forest there too.
- **No cow** as a recurring sidekick (owner, 2026-12-22).
- ~30 s; about 40 s allowed for the stronger story (pace.py limits are written for 30 s: 12-14 shots, 65-80 words; scale with care and say so).
- First frame already shows the impossible thing with Klerk in it, something large moving near the camera. Made-up stories have no skydive.
  The skydive opening is locked for videos that use it: do not change it without asking.
- **Scary story shape (owner, 2026-12-24: v1 of "hiding" was "boring", v2 approved).** Under 50 s. The danger is on screen in the first shot; the face comes at about 8 s. Then show, on somebody else, what happens if you break the rule (the baker sneezes: only the hat is left) BEFORE Klerk breaks it. No stretch without the monster longer than one shot. Every line has something to see on its word.

- **Viewer first (owner, 2026-12-25).** Before originality and before any still: what does a stranger want to SEE here? Frame 0 must show without sound what the danger is and who is in trouble. The giant foot in `reflector` was original but the owner asked "is the foot supposed to be the danger?": unclear = fail. Method: .claude/agents/shorts-strategist.md.
- **Scary enough to care (owner, 2026-12-25).** The beach that eats people was turned down: ice cream and brain freeze made it a joke. The danger must be able to get Klerk himself, now, and the ending must leave the fear standing, not solve it with a gag.

- **How the winners are built (21 breakdowns, 2026-12-25; patterns, not proof).** A huge world people live in, its cost shown on someone else first, one person to fear for, a number that counts down, the solution planted early, a twist that explains the world, a last line that answers the first. Table and recipe: pitches/2026-12-25-breakdowns.md. The owner OK'd 75-90 s for the next video, as a test.

- **Scary, then wholesome, with a happy ending (owner, 2026-12-26; replaces "the ending must leave the fear standing" from 2026-12-25).** The fear is real until the end, then love + the rule solve it, everybody comes back, and the scary thing turns out to have a reason. Model: pitches/2026-12-26-breakdown-what-should-i-be.md (14.6M in 34 h).

## What blows up (research 2026-12-27, `pitches/2026-12-27-blowup-research.md`)
- Story channels in our style got their first 1M video at number 7 (middle), 36 of 40 within 20. Hits and ordinary videos look the same; the story differs, and chance is large. So: many good tries.
- Test every script: one sentence a child can repeat with a secret in it (first 3-5 s); about someone close to Klerk; ONE question held to the end, no tour of jokes; a twist that turns the first sentence around; the viewer can put himself in it.
- After a video that does well: two or three more from the same family at once.

## How to tell it (`style/STORYTELLING.md`, 47 scripts compared, 2026-12-27): read before every script
- A rule that puts a PERSON on the spot (picked, asked, tested, limited); someone Klerk loves with one habit; one spoken line that comes back three times and changes meaning; a truth that explains two odd details; he wins by using the rule.
- Comes for them at ~37 %, truth at ~58 %, hardest moment at ~74 %. First real danger still by second ~12.
- We tell a third less story per minute than every hit (2.7 against 4.2 words per second). Next script: 3.3-3.8, joined sentences, pauses only before the hits; test one voice take first.

## Look and sound
- style/PREMIUM_SKILLSET.md (look, motion, world, pacing). A connected, detailed, finished world; not rows of copies.
- Text is readable and scenes change with the narration (scripts/pace.py). At most one popup at a time.
- **No music.** Voice: `INTRO=0 TIGHT=0.20` (BREATH=0.45). Last sound rings out: `TAIL=0.6 bash scripts/mix.sh <ep>`.
- **Every animation must sit (owner, 2026-12-25: "This series wont work if every animation doesnt sit").** For each big action, first a short moving clip with rough sound (render only that shot's frames), sent to the owner, before the voice. Things that break really bend or break frame by frame (`truck.ts`), never a swap of poses.
- **Monsters move like animals (owner, 2026-12-24).** Never slide a stiff model: use the stalker with `alive.ts` movement, gait keys (`GAIT`, `STOMPS`): feet stay planted, the head arrives first, long stillness, then one fast snap. Every heavy step shakes the ground and has a sound. Get a 10 s moving clip approved before building a video around a new creature.
- **Monster sounds are real recordings, layered (`scripts/sfx_monster.py`), never synthesised.** A phone cannot play below 150 Hz: footsteps need a slam and falling stones on top. Effects dip under the voice (`DUCK=11`), then `scripts/voice_clear.py <ep>` must say "hard to hear: none".
- **One sound per action (owner, 2026-12-24).** A real hiccup and the spoken word "hic" sound double: keep the sound, drop the word. Same for any noise Klerk makes (sneeze, gulp, scream).
- **Before the face may be seen:** `shade=0.04` on the stalker makes its head a black shape. Look at stills of the END of every shot too (camera tilts reveal things).
- **Hidden lamps stay out of reach (`home`, 2026-12-26).** A light close to something that moves flashes white: a waving hand, fur, a snowflake, a face in a doorway. Keep lamps 5+ units from hands and faces and make them stronger instead; a carried lantern gets a `lamp` with `path`; no flakes within 3 units of a face light. Check a finished video with `scripts/glow.py <ep> <mp4>`.
- **Blur switches itself on (`motionBlur` "auto") when the camera trembles**, then every frame of the shot is soft and 8 times slower to draw. Shots with a face and a small `shake` get `"motionBlur": "off"` or only the frames of the fast move (`[[69, 101]]`). Without blur a steady `alt` shake above 0.06 degrees buzzes: keep it lighter. The final must match the moving test the owner approved: compare the first second frame by frame.
- **A word never covers a face:** `"dy": 0.11` on a caption puts it lower (part of the frame height).
- **Pauses are exact:** write them in `voices.py` with `run((first, last, silence), ...)`. If a word measures as silent, its caption label is early (aligner error): correct the label, or the action on that word comes early too.

## Blender worlds and the owner's PC (2026-12-27: "i can use my pc to render if you just make a readymade zipfile")
- **Split of work:** our engine keeps the acting (poses, faces, monster, camera, timing); Blender draws the picture (world, snow, trees, real light, real hair). `blender/bake.cjs` carries the acting over, about 0.3 s per frame.
- **A new world is one file** like `blender/world_snowtown.py`, made of the parts in `blender/kit.py` (plank houses with thick snow, icicles, lit windows, bulbs, needle pines, rocks, lamps). Everything is built by code from a seed. Same models in a better renderer look almost the same (tested): the gain comes from richer models AND the light together.
- **Kit for his PC:** a folder in `blender/jobs/<job>/` (`acting.json` = the shots as in final.json, only what acts; `job.json` = world, frames, size, sound), then the workflow `blender.yml` bakes it, makes the zip and tries START.bat on a real Windows machine. By hand: `node blender/bake.cjs <acting.json> <dir> <from> <to>` and `blender/make_kit.sh <job> <dir> <zip>`. Stop and start freely, finished pictures are kept; RESULT.txt tells the speed.
- **Opening pictures and stills:** `python blender/still.py <scene.py> <out.png> <w> <h> <samples>` with Blender as a Python package (bpy 5.3); a scene file is ten lines (see `projects/lumi/openings/`), LUMI=<folder with the packed bakes>. A 360x640 try takes about 15-30 s: look at it, fix, try again. `actor(..., touch=.05)` slides a person until the palm rests on the pane.
- Not carried over yet: talking faces (the face picture changes), effects made of shaders (steam, moon glow), captions, motion blur. Add them before a whole episode is drawn in Blender.

## Commands
- Build: `bash scripts/build_ep.sh <ep> [nobundle]` (bundle after engine .ts changes). Stills: `STILLS=<dir> node scripts/still_batch.mjs <ep>:<frame> ...`; sheet: `python3 scripts/grid.py <dir> out.jpg <ep> f1,f2`.
- Checks: `bash scripts/collide.sh projects/<ep> --warn-only` (0 errors), `.venv/bin/python scripts/pace.py projects/<ep>`, `npx tsc --noEmit`.
- Render: commit and push, then `bash scripts/cloud_render.sh <ep> 20 1 <out>` in the background (30-50 min).
- A piece ran out of time (heavy sea shots, wave 2026-12-25): `python3 scripts/finish_render.py <ep> <run_id> <out>` keeps the finished pieces and splits only the missing frames.
- Fix a few frames: `scripts/patch_frames.sh <ep> <run_id> "<ranges>" <out>` (old pieces are kept 1 day).
- Final checks: scripts/flicker.py, 4 fps contact sheets of every shot, first and last frames, loudness -14 LUFS.

## Delivery and safety
Owner posts manually. Never upload, draft or publish. Ask before spending vidIQ credits. No thumbnail step unless asked.
Never put keys or the owner's email anywhere. No full render before the OKs above.
