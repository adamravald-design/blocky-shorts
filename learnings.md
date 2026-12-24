# Playbook (what works on @klerkxd) — updated every Monday from data

The daily run MUST read this before writing anything and follow the **Rules**. Each rule cites its evidence.
Rules start as hypotheses (H) and become confirmed (C) after ≥3 videos agree. Remove rules the data contradicts.

## Rules
1. (H) **Topic lane (owner, 2026-12-21: "our current video topics are ass")**: Ancient Genius ("how people did the impossible with no modern tech", ~70 %)
   + Wild True Stories (~30 %). The paradox goes in the title (ice + desert). Kit acts it out: tries, fails, learns the trick. See topics.md → THE LANE.
   Evidence: Persia ice 5,094 (best, 2.8× anything else); true stories 1.3–1.8k; the "what it takes to make X" science run 0.9–1.8k and fading.
2. (H) Open with a literally-true weird twist in the first 2 s ("Lightning is hotter than the sun. And it starts with ice.").
3. (H) Titles: a shock claim or a "how/why" question, ≤ 50 chars, 1–2 emoji at the end.
4. (H) **~30 s** (owner's call, 2026-12-18), ~200 wpm, 16–20 moving shots in the STYLE.md arc (owner's reference look, 2026-12-20). Shorter should raise average view % and loops; glass (59 s) held 62 %.
6. (H) **The first 2 s decide the feed swipe.** Evidence (YouTube Studio "stayed to watch", 28 d to 2026-12-20): campfire glass 71.7 % (one bright fire, dark night, a "why" question) vs sugar glass 55.3 % (busy grid with a red X); channel 57.5 %. Rules in DAILY.md step 2. Target ≥ 70 %.
7. (H) **Reference 3 criteria (owner, 2026-12-21; style/reference_xKDHbRca_gk.md)**: every key noun/number visual on its word (CALLOUT, 4-8 per video),
   one human-fingerprint line per script, dense SFX, one content lane. Evidence: a Roblox-style channel monetized in 7 days; check our stayed-to-watch and avg view % against it.
5. (C) Post 2 shorts/day (owner's call, 2026-12-18). Every short gets one ~1–2k push then flattens → consistency (daily) matters more than any single video.

## Production lessons (read before making anything; every run adds to this)
Each run appends 1–3 short lines: a problem it hit and the fix, or something that made the video better.
Merge duplicates, and delete a lesson once DAILY.md or a script covers it.
- 2026-12-21 (egypt bug scan, owner: "people's mass not moving, walking through each other, effects and assets on top of each other"). Fixed in the engine:
  - Crowds were placed at random (members inside each other), and walkers turned round at the rectangle's end, so ~40 % walked backwards through the rest. Crowds now keep spacing; free walkers get one lane each; rope teams use `march` (crowd.ts, story-format.md).
  - The sky-dive blurred its landing: 8 samples of him still falling 10 studs a frame made a ghost column. SKYFALL now blurs only frames 0–36, and its dust is soft lumps round his feet.
  - Splash droplets now burn out (`life`) instead of lying on the sand as blue cubes.
  Per shot:
  - Characters walking a path must stay ≥ 4 studs (arms) from anyone standing beside it.
  - Run-leaning pullers reach ~2.8 ahead, so space them ≥ 3.4 apart.
  - Never film from inside a crowd lane, or bodies smear across the lens.
  - Check what world props (palms, lamp posts, crate and block piles) sit between a new camera and its subject; `CLEAR(vfx, zones)` in egypt/_shots.py drops them for one shot.
- 2026-12-21 (owner: "they are pulling a statue in the middle of nowhere ... build a world per video that the video plays inside"): the colossus haul (15-17) stood on open sand behind the town: the town was built, the place the story moved to was not. Built the haul road into the Egypt WORLD: the quarry the statue came from (cut cliff, half-cut blocks, scaffold, an unfinished obelisk with quarrymen), the Nile with palms, reeds, sailing boats and a barge waiting for the statue, the workers' camp, onlookers on both sides and water jars / spare rollers along the road. Added a "middle of nowhere" measure to collide.ts (share of the frame on far, open bare ground): the empty road scored 14 % (now an error at >= 12 %), the built one 1 %, every other shot <= 8 %. Also fixed the crowd placer: spacing checked in both members' frames and cheerers kept 2.1 apart front/back (raised arms hit the next head). Lesson: when the story moves, the world moves with it; build the destination with what really stood there before writing the shot.
- 2026-12-21 (owner: "make it so that no object can trespass where it shouldn't"): built `scripts/collide.ts`, an automatic frame-by-frame collision check in make_story and in front of every cloud render. Its first run on the already-scanned Egypt cut found 196 errors that eyes on stills had missed: the two crew rows had their inner arms inside each other (rows ±1.55 → ±2.1), the ropes went through the pullers' torsos (rope at ±0.95 → through the inner hands at ±0.6), the marching teams' arms reached into the man in front (gap 2.2 → 2.5, hold 50 → 42, jitter 12 % → 4 %), a block pile stood inside a house, a palm stood inside a house, the scientist's hands went into the lab gear, Ama's head went into her own jug when she let go (the jug now drops), and the leavers' waving arm hit the other row (wave with the outer hand: `waveL`; walk single-file, never side by side at 3.4). The 8 fps scan of the next render still showed blurred heads of the marching team filling the corner of the 172 shot (a telephoto 30° lens, 7 studs away): added the on-screen rule (an extra's head ≥ 12 % of frame height = error) and craned that camera back and up. Lesson: never trust stills for contact; run the checker, and plant a bug now and then to prove it still catches them.
- 2026-12-21 (egypt): in a 9:16 frame the horizontal view is narrow. Close cameras (5–8 units) on a crew or on Klerk crop heads and hide the subject, so film crowds from high and ahead (y 10–11, 16+ units back), and keep Klerk's hero close-ups ~7 units away with the target at chest height. Held props in front of the chest hide the klerk logo: hold them low and forward (`HELD(fwd=1.9, up=2.15)`) in the shot the logo has to read.
- 2026-12-21 (egypt): callouts used to run 45 frames past the cut ("2 TONS" over "DRY SAND"). build-video.ts now ends a callout at the next cut; pass `carry=True` when the next shot is about the same number.
- 2026-12-21 (egypt): 105 words came out at 30.7 s / ~205 wpm with Liam: on target. Tombs, caves and night need hemi ≥ 1.5 plus a fill lamp near the camera, or the scene goes near-black.
- 2026-12-20 (owner: "at least 1080p"): output is now 1080×1920 9:16 (was 720×960, a 3:4 frame that Shorts showed with bars). `Engine.fitFov` keeps old framings' width; the cloud workflow splits chunks by cost because the motion-blurred sky-dive (8 samples a frame) timed out on an even split. Stills: max 2 at once at scale 1, or they come out blank white.
- 2026-12-20 (worlds): ready-made HARBOR / SNOWTOWN / DESERT (projects/worldtest). Props behind the camera must go through `BACKDROP()` at z ≥ 52, or they block wide cameras (z ~30) and cover the town in the sky-dive.
- 2026-12-20 (reindeer): macro/cut-away shots on the nightField set showed brown ground under the object; put a dark backdrop box just behind it (`BACK` in reindeer/_shots.py) and pull the camera back so the whole diagram fits (eye radius 3.2 needs ~16 units at fov 45). `tex="fabric"` on animal fur reads as a dark checker mesh; leave fur untextured.
- 2026-12-20 (reindeer): new engine option `anchor: "left"` makes a box grow along +x from its pos (light rays/beams via `BEAM`). Script of 100 words with Liam came out at 31 s / ~194 wpm after processing: 100 words is the right length.
- 2026-12-20 (seasalt demo): the owner saw "many bugs and misplacements" that the one-frame-per-shot storyboard hid (rock hidden behind an arm, rain beside its cloud, salt floating above the rock, puddles showing as black holes under the river). Always run the 2 fps grid check in DAILY step 8. PUDDLES: only on open ground, never under or next to other flat props.
- 2026-12-20 (mistletoe): narration came out at 221 wpm, too fast to follow. Keep the script ≤ 100 words for 30 s rather than speeding the voice; target 195–210 wpm.
- 2026-12-19 (voice.sh): `head -1` after tighten_pauses caused a broken pipe; fixed in the script.

## Running experiment
- **Hook style A/B**: the 12:00 slot uses `weird-twist`, the 17:00 slot uses a `question` hook ("How do you make a diamond from peanut butter?");
  swap slots each Monday so post time doesn't bias the result.
  Compare views_d7 after 6 videos each, then keep the winner and start a new experiment.

## Experiment backlog (one at a time)
- Captions: a 2-3 word phrase with the spoken word highlighted yellow (reference 3) vs today's single white word (reference 1).
- Post time: 12:00 vs 17:00 (read from the hook test data, slots swap weekly)
- Title: shock-claim vs how-question
- Ending: callback joke vs "follow for part 2" cliffhanger
- Topic: Ancient Genius vs Wild True Stories (log topic_category = ancient | truestory in videos.csv)
- VO pace: ~200 wpm vs ~170 wpm (the reference style uses ~160)
- Length: 25 s vs 33 s (only after 2 weeks of 30 s data)

## Change log
- 2026-12-21: owner: new main character **Klerk** (hoodie with a clean "klerk" logo, baggy gym pants). Built into the engine (hoodie torso, baggy legs) and set in scripts/cast.json; see STYLE.md.
- 2026-12-21: owner: "our current video topics are ass". Dropped the "what it takes to make X" science lane (reindeer stopped) for Ancient Genius + Wild True Stories (topics.md). Compare views_d7 of the new lane with the science run (median ~1.4k).
- 2026-12-20: owner: "keep the Roblox look, everything else like reference 2 (v_34pSNZHxY)". Built the cinematic kit (style/CINEMATIC_KIT.md:
  village world, wet flagstones, slice/slash/debris/sparks physics, action + reaction clips, katana/hammer props, slow motion, Dutch tilt,
  arrows, synthesised Foley) and trained it over 6 still rounds in projects/katanatest. Biggest fixes: glitter/glare floor, blade grip,
  edge-on slash, cramped cameras, roofs on turned houses. Compare views_d7 / stayed_pct of kit videos against the earlier style.
- 2026-12-20: opening rules (bright moving subject on frame 1, voice from 0.0 s, hook title, sound hit) after the owner saw 42.5 % swiped away. Track `stayed_pct` in videos.csv; goal ≥ 70 %.
- 2026-12-20: owner chose the look of reference short YC7kiScw35Q → STYLE.md (golden hour, camera moves, dense world, slower pacing arc). Compare views_d7/avg_view_pct of new-style videos vs before.
- 2026-12-18: format changed to ~30 s by the owner; compare avg_view_pct and views_d7 against the 59 s episodes.
- 2026-12-18: playbook created from 11 videos (vidIQ).
- 2026-12-20: owner: every video opens with Kit falling from the sky into the scene (SKYFALL helper, DAILY step 2 rule 5). Lessons from building it: a camera looking UP at a falling body shows only the soles: fall WITH him (skydive cam); aim above the head so the hook title doesn't cover the face; let the camera stop before the landing so the slam happens in a still frame (a following camera smears the whole picture); keep dust puffs small (≤0.5) and short-lived (13 frames).
- 2026-12-20 v2: owner wanted a real skydive: camera above, falling through clouds, 2 s hook, human flailing. Lessons: scene fog turns a ground 300 studs below into a white screen: override fog per shot (`sf["over"]`); cloud layers between camera and ground = white frames: keep cloud banks at the sides, only one quick punch-through; add a huge plain so the world's edge never shows from altitude; a 6-frame camera swing smears, a 2-frame whip reads as a cut.
- 2026-12-20 v3: owner: fall FACE DOWN, film his back. Looking down toward the land side needs a patchwork of fields below (a flat plain shows no height); cloud banks must sit ≥ 40 studs to the sides or they fill the frame.
- 2026-12-20 v4: owner: camera further above and a longer fall: 480 studs, camera 22 above, lands f58; hook shot 2.47 s (rain shot moved from 'Rain' to 'slightly').
- 2026-12-20 fireworks (first night video, VILLAGE(night=True) + "villageNight", FIREWORK/ATOM/SHELL_CUTAWAY/MORTAR helpers): **any `lf()` computed on its own line before `S(...)` must come after `at(<cue>)`** (lf is relative to the last cue set: 5 shots fired their events in the wrong place until `at(43); lt = lf(45)`). Night lanterns: glow ≤ 0.6 with bloom 0.45 / thr 0.85 (1.1 = white blobs). Bursts in the skydive need flash ≤ 0.35 and ≥ 90 studs below Kit or they become a blown-out glow. A tilt following a launched shell into an empty sky reads as nothing: crane back as you tilt so the pagoda/roofs stay at the bottom of the frame. Keep the end of the last shot full (add bursts through the crane, not only at the start).

## 2026-12-21 · faceplant intro, new voice
- Owner picked **Little Dude II** (fBD19tfE58bkETeiwUoC) over Liam/Lukas/Marshal/Valf for Klerk: a cartoon voice fits a blocky character.
  Narration and intro are the same voice now; x1.265 pace, no pitch shift.
- The intro is a scripted gag, not a voice line: scream, "HOLY FU-" + bleep, thud, "oh SH-" + bleep, "uuugh", "oh!" -> "Did you know that ...".
  Swears stay bleeped (ad-safe in the first seconds); the bleep reads as the joke.
- Timing lives in ONE place: sfx/klerk_intro.json (land/lift/up frames). clips.ts imports it and _SKYPLANT reads it, so a new intro take
  re-times body and camera automatically. Cut the takes from loudness + zero-crossing envelopes (an "sh" is the high-ZCR run).
- 2026-12-23 (H): gravity at ~10 h held 80 % watched but only 53.9 % stayed (mountain 53.2 %, same calm "In our town / Our whole village" opening line; monk 62 %, opened on a skydive and scream). Test on shadow: first line is the event itself, not the world's rule.
- 2026-12-23 (H): fridge short tests a hook with you + danger + order ("If your fridge knocks at 3 a.m., don't let it out") and a closed fridge knocking in frame 0; the monster stays hidden until "Nope" (~16 s; owner: never spoil the creature). World used: night kitchen, washing room, blue bedroom; do not reuse them next time. Owner caught an unseen action (tape) and a creature without a body: both are playbook rules now. Final render checked in motion: arms must not dip between two clips (holdHandleL), hidden limbs must start hidden.
- 2026-12-23: mountain at 19 h: 4506 views, stayed 63.0 %, avg 0:28. An early reading said 53.2 % and ~1300 views and we nearly called it weak: the second wave came many hours later. Do not judge a short before 24-48 h. Hypothesis: warning title ("Never ...") helps; fridge uses one too. 0 subs: test a reason to follow.
- 2026-12-24 (H): **the ideas changed, the first second did not.** Mountain 65.2, gravity 60.2, fridge 60.1 (11 h), camp 59.9 (4.5 h): all four open on Klerk standing in the middle facing us, title on top, caption on his chest, a calm sentence. Nothing HAPPENS in second 1. Best ever stayed: glass 71.7 (one bright fire, no presenter). Same-age readings did rise (53-54 -> 60), so the warning hook helps a little. Next test: change ONLY the opening: frame 1 is the event in mid-action, a sound before the first word, Klerk's face huge or no Klerk, no title text. Judge at 24-48 h, goal 70 %.
- 2026-12-24 **hiding, after the render (H = check these on every video):** when the voice adds pauses, every shot gets longer than its stills: look at the LAST second of each shot for things that stop dead in the air (the barrel lid) or rock for ever (the pan). A thrown thing must leave the picture. Items that move together need one shared centre (`rock.about`, TUMBLE), never a tilt of their own. A mouth that speaks must be seen: above the caption (y < 0.58), lit, opened to 0.7-1. A lamp closer than ~5 to a face that moves burns it white. The cloud's MP4 came back with half the sound once: cloud_render.sh now lays the sound in again and measures it.
