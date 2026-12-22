# Cinematic kit: the house style for every video (owner, 2026-12-20)

**Since 2026-12-22 `PREMIUM_SKILLSET.md` comes first: use its light, colours and finish; the actions, worlds and recipes here still apply.**

> "Keep the Roblox look, but everything else like this": reference 2, *The best katana?* (youtube.com/shorts/v_34pSNZHxY).
> Full analysis: `style/reference_v_34pSNZHxY.md`. Training scene that uses every piece: `projects/katanatest/_shots.py` (copy from it).

Our characters stay blocky Roblox avatars. The world, light, acting, object physics, camera, sound and pacing follow the reference.
Every helper below is in `scripts/story_head.py`, in the **CINEMATIC KIT** section, so every new episode already has it.

## 1. The 15 techniques and the call for each

| # | Reference technique | Kit call |
|---|---|---|
| 1 | Simple characters, faces change every beat | `CHAR(name, x, z, yaw, face, faces=[(word, face)], clips=[AT(clip, f)])` with the cast `kit master elder smith strong ama` |
| 2 | Wet stone with reflections, leaf decals | `VILLAGE()` already has it; for other worlds use `{"type": "wetfloor", ...}` + `{"type": "scatter", "kinds": ["maple"]}` |
| 3 | Snappy timing: holds, 1-frame smears, no ease into impacts | The ACTION clips: `stance`, `slashDown`, `slashSide`, `hammerHit`, `hammerLoop`, `jammed` (strike on clip frame 4) |
| 4 | Curved white slash ribbon fading in 3–5 frames | `SWING(...)["vfx"]` (lined up with the arm automatically) or `SLASH(center, radius, a0, a1, f, ax, ay)` |
| 5 | 45° clean slice: hover 2–3 frames, slide, tumble, bounce | `SLICE(x, z, f, "bamboo"/"log"/"carrot"/"ice"/"tofu"/"cheese", delay=k)`; `mode="stuck"` = the blade jams halfway |
| 6 | 2–3 frame camera impulse on every hit | `HIT(f)` in the camera's `shake` (`SWING` returns it as `sw["shake"]`) |
| 7 | Macro cutaway to explain the physics | A close camera (fov 30–45, `DOF(..., 0.016–0.02)`) on a prop built for the diagram (see `blade_display` in katanatest) |
| 8 | Red / green force arrows | `ARROW(p0, p1, "#3ad05a" or "#e8302a", f=pop_frame)`, in `props(...)` |
| 9 | Golden-hour key from behind (rim light), cool shadows | Scene `"village"` (`VILLAGE_LOOK`); copy its `lights` for any outdoor scene |
| 10 | Ground fog, dust motes, falling leaves | `VILLAGE()` adds `groundfog` + `leaves`; add `MOTES(c)` for dust in sunbeams |
| 11 | Word-pop captions, lower third | Built in (captions) |
| 12 | Background characters react in sync | `gasp`, `headGrab`, `laughLoop`, `point`, `dropArms`, `nod`, `thinkChin` on the SAME cue frame (±2) |
| 13 | Layered Foley: whoosh → shing → thud | `SWING` (whoosh + shing), `CUT_SOUNDS(f, n)` (chop + thud), `HAMMER_SOUNDS(hits)` (clang), `SPARKS` for the picture |
| 14 | Depth of field on the background | `DOF(camera, 0.008–0.012)` on medium shots, `0.016–0.02` on close-ups |
| 15 | Exaggerated line-of-action poses | The strike clips lunge (torso 18–26°, hips ±30–40°, rootY −0.7); `yankLoop` leans back 26° |
| + | Slow motion for "watch closely" beats | `speed=SLOWMO(f0, f1, 0.3)`; sound frames inside it: `REAL(shot_frame, f0, f1, 0.3)` |
| + | Dutch tilt on the finale | `DUTCH(camera, -6)` (roll in degrees) |

## 2. World pieces (all return prop lists: wrap them in `props(...)`)

`PAGODA(x, z, tiers, s)`, `HOUSE(x, z, w, d, h, yaw, roof=TILE_GREY|TILE_RED)`, `ROOF(...)`, `MAPLE(x, z, s, seed)`,
`BAMBOO(x, z, h)`, `BAMBOO_GROVE(x0, x1, z0, z1, n)`, `LANTERNS(x0, x1, y, z, n)`, `STONE_LANTERN(x, z)`, `WOOD_FENCE(x0, x1, z)`,
`BARREL`, `CRATE`, `SWORD_RACK`, `FORGE(x, z)` (+ `FLAME`, `EMBERS`), `ANVIL(x, z)`, `TARGET_STAND(x, z, w, yaw)`.
`VILLAGE(seed, avoid=[(x, z, r), ...])` builds the whole plaza (characters stand round (0, 0) facing +Z) and returns a vfx list.
Props held in the right hand: `prop="katana"|"hammer"|"spear"`; `propAngle=` tilts it (default katana 58° down the arm, 18–25° for a ready stance).

A topic that isn't Japanese still uses the kit: keep the light, wet ground, leaves and fog, the interactions, the camera and the Foley,
and swap the buildings (the same `HOUSE`/`ROOF` pieces in other colours, or the older sets).

## 3. Recipes (copy these)

**A strike that cuts three things** (the signature shot):
```python
sw = SWING(KX, KZ, 90, 24, "side", radius=3.9)          # actor at (KX, KZ) facing +X; the blade lands on local frame 24
S("slash", at(6), "village",
  [KIT(KX, KZ, 90, "angryFrown", clips=[AT("stance", 0)] + sw["clips"], prop="katana", talk=None)],
  DOF(path([(cam0, tgt), (cam1, tgt)], NORMAL, shake=sw["shake"], ease="easeOutSine"), 0.01, maxblur=0.01),
  vfx=VILLAGE(2, avoid=AVOID) + [props(TARGET_STAND(...))] + [SLICE(x, z, 24, "bamboo", h=6.5, cut=3.0, angle=32, dir=80, delay=k) for k, (x, z) in enumerate(STALKS)] + sw["vfx"],
  sfx=sw["sfx"] + CUT_SOUNDS(24, 3), motionBlur=sw["blur"], dress=False)
```
**The slow-motion close-up right after it**: same actor and SLICEs with the strike on frame 3, camera fov ~32 at ~9 studs,
`DUTCH(..., -6)`, `speed=SLOWMO(0, 34, 0.3)`, sounds at `REAL(3, 0, 34)`.
**The reaction**: 4–5 cast members in a shallow arc, all reacting within 2 frames of each other, the cut pieces lying in the foreground
(`SLICE(..., f=-80)` = already fallen), the hero in the foreground with his back to the camera.
**The forge**: smith facing the anvil, camera on the smith's FRONT side (never behind his arm), `FLAME(..., light=11)`, `SPARKS` + `HIT` +
`HAMMER_SOUNDS` on every blow (hammerLoop blows land on frames 10, 25, 40...).
**The diagram**: a big clean prop that fits the 9:16 frame (stand long things UPRIGHT), arrows popping in one after another (`f=6`, `f=30`).

## 4. Rules learned in training (6 rounds, 2026-12-20; see the round sheets in the log)
1. **Wet floor = mirror + a ROUGH stone layer.** A glossy top layer turns the low sun into a blown-out glare patch; small cobbles with
   noisy normals glitter like confetti. Use the `flag` surface (big slabs, flat tops), `wet` 0.2–0.25, roughness 0.8 (the defaults).
2. **Fewer, bigger leaves**: ~130 maple leaves over the plaza (size 0.7–1.1). Hundreds of small ones read as glitter.
3. **Lantern glow ≤ 0.35** and warm cream paper; higher blows out to white balls. Bloom 0.24, threshold 0.92. Fog density ≤ 0.003.
4. **Fill light 1.75** (hemi) with the rim key: faces must read even when the sun is behind the cast.
5. **Medium-wide by default**: camera ~16–18 studs from the cast, height ~4, so feet and floor show; stagger the cast in a shallow arc
   (gaps ≥ 3 studs), never a straight row behind the hero.
6. **Never put the camera behind a working arm** (forge round 1–3): stand on the side the character faces.
7. **A side slash must be tilted** (`side_tilt` 22°, the default) or the camera sees the ribbon edge-on as a flat line.
8. **Held blades lean down the arm** (`propAngle` 58° default); at 0° the blade points straight up whenever the arm swings forward.
9. **Bamboo radius 0.3**, stalks 6–7 tall, cut at ~3 (chest height of the lunge).
10. **Turned buildings**: tilted pieces need `order="YXZ"` (turn first, then tilt about the piece's own axis). `ROOF` does this.
11. Sparks need `glow` + `life` (they bloom and burn out in ~9 frames); plain boxes read as gravel.

### Worlds (owner, 2026-12-20)
- **Never the same set twice in a row; not one of the last 5 videos' worlds** (videos.csv notes `world:<name>`). The kit is the *style*
  (light, fog, wet ground, leaves, acting, camera, interactions); the *place* changes with every topic.
- Sky-dive: `SKYFALL(..., world=<theme>, night=)` builds the whole land below with the engine `landscape` (instanced: thousands of pieces,
  a few draw calls). Themes: japan, desert, snow, beach, city, farm, jungle. It is shown only from the sky (gone after the whip);
  a drone shot can add `{"type": "landscape", ...}` on its own (see fireworks "rise").
- **Ready-made worlds** (`scripts/story_head.py`, section WORLDS; test stills: `projects/worldtest`). Each is a fn returning a vfx list
  (`fn(seed, avoid=[(x, z, r)...], night=False)`), a scene name with its own light, and a sky-dive theme: `SKYFALL(x, z, yaw, **SKY_WORLD[scene])`.
  Characters stand round (0, 0) facing +Z; the background is toward -Z.

  | fn | scene | sky-dive | the place | fits topics like |
  |---|---|---|---|---|
  | `VILLAGE()` | village / villageNight | japan | Japanese plaza, pagoda, maples, lanterns (**retired for now**) | steel, fire, paper |
  | `HARBOR()` | harbor | beach + open sea | stone quay ending at z -18, sea behind with boats, pier, striped lighthouse, colourful houses, golden sun over the water | salt, fish, boats, waves, tides, rope, sponges |
  | `SNOWTOWN()` | snowtown | snow | alpine square, log cabins with smoking chimneys and icicles, snowy pines, snowman, sled, huge snow-capped mountains, falling snow | snowflakes, ice, cold, avalanches, hot chocolate |
  | `DESERT()` | desert | desert | oasis market: adobe houses, striped spice stalls, palms round a pool, dunes on the horizon, drifting dust | glass, sand, spices, mirages, cactus, heat |

  Pieces to build new worlds from: `TOWNHOUSE`, `GABLE` (closed 45° roof), `BOAT`, `PIER`, `LIGHTHOUSE`, `NETS`, `FISH_CRATE`, `BOLLARD`,
  `LOG_CABIN` (returns props + chimney top for `STEAM`), `PINE`/`PINES`, `MOUNTAIN`, `SNOWMAN`, `SLED`, `WOODPILE`, `ADOBE`, `PALM`, `STALL`,
  `DUNE`, `LAMP_POST`, plus the village pieces (HOUSE, PAGODA, MAPLE, BAMBOO, LANTERNS, BARREL, CRATE, FORGE, ANVIL ...).
  When a topic needs a place that isn't here (a farm, a lab, a castle, a jungle, a city street), build it the same way and add it to this table.

### Night + fireworks (added 2026-12-20, fireworks episode)
- `VILLAGE(seed, night=True)` + scene `"villageNight"` (blue-hour sky, lantern strings that light the wet street).
- `FIREWORK(pos, f, "red"|"green"|"blue"|"gold"|"mix", n, speed, size, light, launch=(x,y,z), rise, white=frames, flash)` + `FIREWORK_SOUNDS(f)`;
  `MORTAR(x, z)`, `PUFF(...)`, `SHELL_CUTAWAY(x, y, z, f_open, r)`, `ATOM(x, y, z, f_up, f_down)` → (props, vfx), `{"type": "lamp", ...}` for coloured light.
- Night lanterns glow ≤ 0.6; bursts seen from the skydive ≥ 90 studs below Kit with flash ≤ 0.35; follow a launch by craning back, not just tilting.

### On-screen callouts (reference 3, 2026-12-21: style/reference_xKDHbRca_gk.md)
"Every key noun and number has an on-screen asset on its word." The 3D shows the thing; a 2D callout names it.
- `CALLOUT(word, text, kind, sub=, color=, x=0.5, y=0.3, rot=, dur=45)` → add `"callouts": CALLOUTS` to the story dict.
  kinds: `"number"` (huge yellow digits + white sub line: `CALLOUT(31, "1,500°C", "number", sub="hotter than lava")`),
  `"label"` (white card + colour dot: `CALLOUT(14, "STRONTIUM", "label", sub="burns red", color="#ff2a1a")`),
  `"stamp"` (slammed red frame: MYTH / FALSE / 100 % REAL), `"check"` / `"cross"` (green tick / red cross + text, for the works / fails pair).
- Each pops in on its word with a rubber-band scale and its own sound (number pop_b, label pop, stamp thud, check bell_pop, cross thud).
- **4-8 per 30 s video**: every number the narrator says, the 1-3 key materials, the verdict. Never two at once unless it's a ✓/✕ pair
  (put them at y 0.26 and 0.36). Keep them at y 0.25-0.4 (the hook sits at 22 % in the first 2 s, captions at 66 %) and off faces.

## 5. Review checklist (add to DAILY step 5)
- [ ] Golden rim light from behind, faces still readable; wet stone reflects without glare or glitter.
- [ ] Every strike has anticipation → 1-frame smear → held lunge, a slash ribbon, a micro-shake and whoosh + shing.
- [ ] Every cut object hovers, slides, tumbles and comes to rest on the ground (check frames f+3, f+8, f+20).
- [ ] At least one slow-motion close-up and one sync reaction shot per video.
- [ ] Background characters react on the same beat; nobody stands idle in a reaction shot.
- [ ] Diagram shots: one big readable object, ≤ 2 arrows, red = what fails, green = what works.
- [ ] Medium shots show feet and floor; no camera behind an arm or inside a prop.
- [ ] `scripts/collide.ts` passes with 0 errors (make_story runs it; cloud_render refuses otherwise): nobody through anybody, nothing inside anything.
- [ ] Every shot plays inside the built world: where the action moves (a work site, a road, a river), that place is built with what
      really stood there; no "middle of nowhere" finding from collide.ts.
- [ ] A new world for this video (not in the last 5 videos' `world:` notes), and the sky-dive lands in that whole world (`SKYFALL(world=)`).
- [ ] The locked opening (owner approved 2026-12-21: "that's good, really good"): `SKYFALL(...)` faceplant with the Little Dude intro
      (scream, "HOLY FU-" + bleep, thud, 0.75 s stunned silence, "oh SH-" + bleep, "uuugh", "oh!"), narration opens "Did you know that ...",
      Klerk wears the KLERK brand logo (`logoStyle: "brand"`: brush letters, purple crown and swoosh). Don't change it without asking.
- [ ] Every face that talks or reacts is visible (no arm over it, no head cut by the frame); nobody freezes in an end pose.
- [ ] Key props are lit (a `lamp` near them at night); no shot is > 1 s of empty sky; flashes ≤ 0.35 so the effect shows.
- [ ] Every number and key material has a `CALLOUT` on its word (4-8 per video), none covering a face or the action.
- [ ] The final MP4 checked at 4 fps (DAILY step 8) before it goes to the owner.
