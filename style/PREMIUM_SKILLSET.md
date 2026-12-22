# Premium skillset: the locked look and motion for every new video
**Approved by the owner on 2026-12-22 ("Approved", on the greekfire v3 stills).** This is the default for every new episode. It comes first;
CINEMATIC_KIT.md (actions, slices, worlds, callouts) and STYLE.md still apply where this file says nothing. Older episodes keep their own look.
Working examples: `projects/greekfire/_shots.py` (full episode), `projects/premiumtest` (other worlds in this look), `projects/motiontest` (camera and prop moves).
Reference: SensBlox. Look from 81 stills, motion in `reference_94Vk_o0FM-o.md` and `reference_YC7kiScw35Q.md`. Learn the technique, never copy a video.

**Fixed, don't change without asking the owner:** the sky-dive opening (movement, timing, sound), Klerk's outfit and logo, voice and TIGHT=0.20, no music, owner posts manually.

## 1. Turn it on (one line)
```python
D = PREMIUM("desert", "day")          # "day" | "sunset" | "winter" | "inside"; then use D as the scene in S(...)
D = PREMIUM("harbor", "sunset", fog={"color": "#e0a890"}, sky={"top": "#4a6aa0"})   # this video's own colours
```
It gives rounded edges, sky reflections, real clouds, cloth folds, wood planks, fine-ripple water and the film grade. A new world only needs a `SCENES["x"]` entry.
`bevel: True` in a look is the switch; without it nothing in the engine changes.

## 2. Look targets (measure: `.venv/bin/python scripts/measure_look.py <stills>`, use 8+ stills)
| number | his median | ours at approval | keep it |
|---|---|---|---|
| brightness | 0.41 | 0.38 | 0.35-0.50 |
| saturation | 0.39 | 0.37 | 0.30-0.45 (never candy colours) |
| colourfulness | 0.18 | 0.20 | 0.15-0.25 |
| blown highlights | 0 % | 1.0 % | < 1.5 % (fire scenes at most 3 %) |
| near-black | 2.7 % | 1.2 % | < 5 % |
| edge detail | 2.6 | 3.2 | 2.3-3.5 (more = noisy, less = empty) |

If a number is off: change light and base colours first, the grade last. Night videos may be darker, but faces must read on a phone.

## 3. World rules
1. **One colour script per video**: 2-3 main colours plus one accent that belongs to the important thing. Write it at the top of `_shots.py`.
2. **One giant thing** per video (ship, statue, machine, creature) seen at least twice, once with tiny people beside it.
3. **Three layers** in every frame: something near and soft, the subject, something far.
4. **Text lives in the world.** `SIGN(...)`, `TEXT3D(...)`, labels on jars, writing on pages. Screen `CALLOUT` stickers only for numbers and verdicts: at most 3 per video.
5. Pieces: `BOOKCASE DRAPE CRATE CASK URN AMPHORA SPIRE TREE CYPRESS_T GOLD_RING POLE SHIELD ROPE_COIL SEA_BANNER SHIP_TRIM` (premium), plus the worlds in CINEMATIC_KIT.
   Gold trim (`GILT`, metal 0.7-1, rough 0.25-0.35) on the important things only.
6. Splashes = `SPRAY`, torn paper = `SCRAPS`. Never see-through balls for dust, foam or smoke.

## 4. Motion rules
| # | rule | call |
|---|---|---|
| 1 | The camera moves in about 9 of 10 shots, slowly, with a reason; keep 1-2 still shots for contrast | `crane orbit dolly reveal path` |
| 2 | **One flowing flight between places per video**, where the story goes from A to B (top to bottom, outside to inside) | `PLUNGE(x, z, y0, y1, end, end_target)` for a drop between floors, `FLY([(pos, target), ...])` for anything else; whoosh on the drop |
| 3 | All other changes are hard cuts on the word. Whip-pan at most once, villain to victim or cause to effect | `whip_to(...)` |
| 4 | Straight push-in on every turning point | `path([far, near], NORMAL, ease="easeOutSine")` |
| 5 | Reveal = fast pull back from medium to wide, with shake, then hold | `path(..., shake=HIT(f))` |
| 6 | Pose in 2-3 frames, then hold it. Never drift from pose to pose | the ACTION clips |
| 7 | Face swap on the exact word, 2+ per speaking shot | `faces=[(word, face)]` |
| 8 | Nobody is a statue: idle people get a clip or a crowd `mood`, started at different frames | `CHAR(..., clips=[AT(clip, 0-20)])` |
| 9 | Idle crowd out of step, **shocked crowd in step** (all within 2 frames) | `gasp headGrab laughLoop` on one frame |
| 10 | One thing in the background keeps working: lamp, sail, fire, wheel, steam, water | `SWAY(items)`, `flicker`, `spin`, flags, `STEAM` |
| 11 | The air is alive but light: one particle layer that fits the place | `MOTES`, leaves, snow, embers |
| 12 | Magic or status things float | `BADGE(x, y, z, "?")`, `HOVER(items)` |
| 13 | Thrown and falling things turn over, then land with dust, thud and a small shake | `TUMBLE(items, f0, f1, move)` + `PUFF` + `HIT(f1)` |
| 14 | A hit is three things on one frame: it breaks, debris, shake (3-5 frames) | `HIT SPARKS SLICE` |
| 15 | Slow motion once, on the thing that decides the story | `SLOWMO(f0, f1)` |
| 16 | Every visible move has a sound on the same frame | `snd(...)` |

People can stand on upper floors: `CHAR(..., y=13)`. Crowds stand on y = 0 or on their deck only.
Pacing for our ~30 s (owner, 2026-12-22: "signs and popups come so fast noone has time to read it and scenes change before narrator says it"). `scripts/pace.py` enforces it and no render starts without it:
- **12-14 shots, 65-80 spoken words.** 1.6-3 s per shot, mean at least 2 s, up to 4 s when the camera travels. At most 2 quick hits (0.9-1.6 s) per video, for the climax.
- **One picture per sentence, never the other way round.** Two short sentences ("So we whisper. We walk in socks.") share one shot and the action moves on inside it. Never cut in the middle of a sentence; hold the picture 0.25 s after its last word.
- **What the narrator says is already on screen when it is said**, and stays until the thought is finished.
- **At most 4 popups**, never two at once, 1.4 s for one word, +0.3 s per extra word. Do not pop up a word the caption already shows. A sign in the world gets the same reading time.
- Voice: tight inside a sentence (TIGHT=0.20), a breath after it (BREATH=0.45).

## 5. How a video gets made and approved
1. Topic and script OK. 2. World + colour script. 3. Stills first (`STILLS=out/stills node scripts/still_batch.mjs <props>:<frame> ...`), at least one per shot.
4. Fix, measure (section 2), collisions 0 errors. 5. **Stills to the owner, wait for OK.** 6. Only then the full cloud render. 7. Check the MP4, deliver with title, description and tags.

## 6. Checklist
- [ ] `PREMIUM(...)` scene in every shot; the numbers in section 2 are inside the bands.
- [ ] New world, own colour script, one giant thing, three layers, text built in, at most 3 stickers.
- [ ] Exactly one flowing flight between places, and it lands with the subject in frame (look at 5 stills along the way).
- [ ] No frozen people, one working thing in the background, air alive.
- [ ] Klerk's face and logo visible in his shots; light behind or beside him in dark rooms.
- [ ] Pace 0 errors, then watch it once without sound: every sign and popup can be read at normal speed.
- [ ] Collisions 0 errors. No bubbles, no floating props, no text cut by the frame edge.

## 7. Gap-closers (built 2026-12-22; patterns to copy: projects/gapstest/_shots.py)
| What | How |
|---|---|
| A filled world: stalls, signs, bunting, trees, crowds, real mountains | `v, c = LUSH("harbor" / "snowtown" / "desert", seed, avoid=[(x, z, r), ...])`, then `S(..., vfx=v, crowds=c)`. Never use the bare HARBOR / SNOWTOWN / DESERT in this look |
| Props and crowds that never stand in each other | `PLACE(group, busy)`, `CROWD_AT(crowd, busy)`; put every character (and where they get thrown to) in `avoid` |
| Worn floors | automatic on "wetfloor" (`wear` 0..1, `soft` = snow / earth without cracks); on a prop: `tex={"kind": "wood", "tile": 5, "wear": 0.9}` |
| Crowd clothes | automatic: 12 garments, 6 trouser types, bare hands, shoes. Palettes added: sea, winter, market |
| Wings | `WINGS(x, 3.7, z, 6, yaw, flap=22, beat=24)` |
| Thrown back, up again | clip `thrownBack` (11 studs + a skid, lands on frame 20 + start: HIT and dust there), then `getUp` straight after it |
| Dodge-roll | clip `dodgeRoll` (24 frames, 8.5 studs the way the character faces) |
| Climb, slide | clip `climb` or `slide` + `rise=[[f, y], ...]` on the actor, 2.4 studs in front of the ladder |
| Eat, drink, torch | clip `eat` + `prop="bread"` / `"mug"`; `prop="torch"` |
| Mood and effort | clips `slump`, `tremble`, `carry` |
| Carried pile that wobbles | `WOBBLE(HELD(x, z, yaw, BOOK_PILE(7)), 5, 18)`; hanging things `SWAY(items)` swing as one from the hook |
| Book: pages flip, ink writes itself | `OPEN_BOOK(..., flips=9, f0, f1, lines=[...])` |
| Number reel that clicks to a stop | `NUMBER_REEL(x, y, z, list("0123456789"), final=[6, 7, 2], f0, f1)` |

Measured on the gapstest stills: saturation 0.27-0.40 (0.50 in the dark room), edge detail 2.1-2.4, blown under 0.5 %. Still off target: day and winter are a
little bright (0.53-0.60, target 0.50) and the sunset harbor a little pale (0.27, target 0.30). Not checked in motion yet: no video was rendered.

## 8. Flying monk additions (2026-12-22, projects/monk)
| Need | Use |
|---|---|
| Medieval England | `D = PREMIUM("abbey", "day")`, `ABBEY(seed, avoid, country=, near=)`; tower deck = `ABBEY_T`; sky-dive `**SKY_WORLD["abbey"]`. `country=True` for flights and views from the tower; `country={"clear": [[x0, z0, x1, z1]]}` keeps ground free |
| Monks | cast `hair: tonsure`, `outfit.habit {color, cord}` (robe swings with the legs) |
| Someone who flies | actor `wings {span, color, color2, arm, feet, tail}`: wings hang on the arms, so clips beat them. Clips `wingsOut`, `leapOff`, `glide`, `flapPanic`, `crashLegs`; height with `rise`, ground track with `path`; camera `CHASE()` in the episode |
| Hurt | clips `sitHurt`, `hobble` + `prop: "crutches"` |
| Flat shapes (plane wings, fins, kites) | prop shape `panel` with `pts`; never stairs of boxes |
| A modern jet | `AIRLINER(x, y, z, yaw, s, tail=colour)` |
| Walls of cut stone | tex `flag`, tile 7 (coursed blocks). `stone` at a big tile looks like cartoon cobbles |

## First frame (owner's numbers on the mountain video, 2026-12-22, early: swipe rate about the same or worse, watch time better)
The story holds; the first second has to stop the thumb. Working theory, to be tested on the gravity video:
- Frame 0 already shows the impossible thing, with Klerk in the middle of it and a big face. Never open on somebody standing or walking while the twist waits for the camera.
- Something large is moving close to the camera on frame 0, and the title names the idea without the voice.
- Look at the still of frame 0 alone: a stranger with the sound off must see what is strange.

## The world around the story (owner, 2026-12-22: "so it doesn't just look put there")
Working example: `FARCITY`, `BAY`, `FARHOUSE`, `FIG`, `FTREE` in `projects/gravity/_shots.py`.
- The background is one place with the foreground: a bridge, road or stairs you can follow with your eye from the hero to the horizon.
- The story happens out there too (gravity is off for the far boats and people as well), and stops when the story says so.
- No rows of copies: 4+ building types, own yaw, height and depth, uneven ground, gaps with trees. Same textures and roof colours as the near houses.
- Every edge is finished: quay wall, garden walls, steps, lamps, awnings, tiny people. Look at a full-size crop (`DRAFT=0`) for things standing in water or air.
- Two landmarks the eye can find again in every shot.
