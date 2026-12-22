# Visual style
**Locked look and motion (owner approved 2026-12-22): `style/PREMIUM_SKILLSET.md`. Read it before anything here; it wins where the two differ.**
**Current target (owner, 2026-12-20): reference 2 "The best katana?" with our Roblox characters → read `style/CINEMATIC_KIT.md` FIRST.**
It is the premade skillset for every video: world, light, acting, slices/slashes/sparks, camera, slow motion, arrows and Foley.
The sections below (reference 1, YC7kiScw35Q) still apply where the kit doesn't say otherwise.

## Reference 1 (YC7kiScw35Q)
Analysis: `style/reference_YC7kiScw35Q.md`. Demos: `projects/styletest/_shots.py` (camera + light), `projects/styletest2/_shots.py` (textures, clutter, close-ups, blur: copy this one).
The tools below live in `scripts/story_head.py` (STYLE KIT), so every new episode has them.

## Detail (the biggest gap to the reference: closed 2026-12-20)
- **Textured surfaces**: every big surface gets `tex=`: `"sand"` (wind ripples), `"strata"` (layered cliff rock), `"wood"` (grain + planks),
  `"stone"` (cobbles), `"grit"` (soil, plaster, concrete), `"bark"`, `"fabric"`. Ground: `GROUND("sand"|"grit"|"stone", colour)`.
  Use light, natural base colours (`#f0dcb4` sand, `#e0bc90` cliff); the texture darkens them a little.
- **Clutter**: `SCATTER(area, n, kinds, size)` puts hundreds of small things on the ground (`pebble`, `shell`, `scallop`, `conch`, `leaf`,
  `stick`, `plank`, `grass`, `flower`). Use 1,500–2,500 per outdoor location, plus a denser patch around the hero spot. `avoid=[(x, z, r)]` keeps feet clear.
- **Close-ups with blur**: `closeup(x, z, yaw)` frames a character chest-up with the background blurred. At least a third of the shots should be close
  (a character with an object, or the object itself). Add blur to any camera with `DOF(camera, aperture)` (0.02–0.03 for close, 0.01 for wide).
- **Objects in hands**: `HELD(x, z, yaw, items)` puts props in front of a character's hands.
- Default light is **bright clean daylight** (`nbeach`, `nfield`, `NOON`); golden hour (`gfield`, `gplaza`, `gtown`) for the hook and big moments.

## Reference look, part 3 (2026-12-20, after a side-by-side with the reference)
- **Colour separation**: the character, the ground and the background must differ in brightness or hue. Never orange on orange.
  Beach: `WET_GROUND()` (dark, glossy) in front, a pale `ROCKFACE` behind, blue sky visible (`BEACH_LOOK`, scene `nbeach`).
- **Low hero angles**: `hero(x, z, yaw, angle, dist)` puts the camera low at a three-quarter angle with the character large and off-centre.
  Use it instead of straight-on eye-level shots. Aim the camera up a little so the sky shows behind the character.
- **Acting in every shot**: clips `wave`, `holdOut` (both hands forward, put the prop there with `HELD(..., fwd=1.5, up=2.5)`),
  `inspect`, `bendPick`, `handUpQuick`, `pointUp`, `armsUp`, `reachForward`. Never a stiff arms-down character in a close-up.
- **Wet ground**: `PUDDLES([(x, z, r), ...])` makes real mirror puddles (they reflect sky and characters). Use 2–4, small, at the edges of the frame.
- **Cliffs**: `ROCKFACE(x0, x1, z, height)` builds a rough rock face with ledges and plants; `LADDER(x, z, length, tilt)` leans against it with lamps.
- **Clutter**: `SHELLS(area, n)` = fewer, bigger, colourful pieces (readable); keep gravel carpets for background only.
- Copy `projects/styletest2/_shots.py`: it rebuilds the reference's beach frames with all of this.

## Klerk, the main character (owner, 2026-12-21)
The channel mascot. The cast key stays `kit` so old episodes still build, but in scripts, captions and docs he is **Klerk**.
- Black hoodie (`torso.kind: "hoodie"`) with a clean white **klerk** wordmark on the chest, a 3D hood on the back, white drawstrings, a kangaroo pocket, a ribbed hem and ribbed cuffs.
- Heather-grey baggy gym joggers (`legs.baggy: true`) with darker knit ankle cuffs and chunky white sneakers. No satchel.
- The look lives in `scripts/cast.json` and is copied into every new episode. Never restyle him per episode: props (a jug, a hard hat) are fine, outfit swaps are not.
- The logo is drawn as vector strokes (`wordmark()` in `src/engine/avatar/outfits.ts`), not with a font, so it is identical on every render machine. Keep the chest facing the camera in his hero shots so the logo reads.
- Black reads well against sand, sky and snow. In dark scenes (tombs, night, caves) put a warm lamp near him or a rim light behind him so the hoodie doesn't sink into the background.

## Light and world
- Outdoor shots use the golden-hour scenes: `gfield` (meadow, houses on the horizon), `gplaza`, `gtown`. Use `nfield` (crisp noon) for contrast,
  and the old dark/storm looks only when the topic needs night or a storm.
- Add `MOTES(centre)` (dust in the sunlight) to almost every outdoor shot.
- **Three layers in every frame**: foreground (fence, rocks, a tree, a prop edge), the subject, and a background (mountains, houses, sky).
  Helpers: `TREE`, `FENCE`, `ROCKS`. Build a `WORLD = ...` list once per episode and add it to every shot in that place.
- **One built world per video, and every shot plays inside it** (owner, 2026-12-21: "they are pulling a statue in the middle of
  nowhere... build a world per video that the video plays inside"). When the story moves somewhere (out of the town, to the work
  site), that place is built too: ask "where would this really happen, and what would stand around it?" A colossus is dragged
  from the **quarry** it was cut in, past the **workers' camp**, to the **river** where a barge waits, with **onlookers** and
  **supplies** along the road. Ancient builders: `QUARRY`, `UNFINISHED_OBELISK`, `SCAFFOLD`, `NILE` (water, palms, reeds, boats),
  `REED_BOAT`, `BARGE`, `WORK_CAMP` (`MUD_HUT`, `BREAD_OVEN`, `CAMPFIRE`, `JAR_ROW`, `AWNING`), `ROT_ITEMS` to turn any builder.
  Put the new place into `WORLD` (so the sky-dive and every shot see the same world), not only into the shots that are there.
  `collide.ts` measures it: more than 12 % of a frame on far, open bare ground (no prop, person, building or water within 6 studs)
  = "middle of nowhere" error.
- **Scale contrast**: tiny Kit or crowds against something colossal (a mountain, a cloud, a giant version of the topic's object).
- **Crowds** react to big moments: `crowd([x0, z0, x1, z1], n, "water"|"fire", facing_deg, seed)`. Facing 180 means looking away from the camera.

## Camera: never a static shot
| move | helper | use for |
|---|---|---|
| crane | `crane(target, start, end)` (WIDE lens) | the hook and every new location: rise from low behind something to a high view |
| orbit | `orbit(target, radius, height, a0, a1)` | the hero object of the topic (the crystal, the ice block, the bolt) |
| dolly | `dolly(start, end)` | low tracking past foreground objects, for parallax and a sense of travel |
| telephoto reveal | `reveal(target, frm, to)` (TELE lens) | "how big / how many": tiny character in front, something huge behind; camera 30–45 units back |
| push / whip | `cam(...)`, `close(...)` | narrator lines, quick beats |
Lenses: `WIDE` 62, `NORMAL` 47, `TELE` 24 (vertical fov). Use shake (`IMPACT`, `RUMBLE`) only on the climax beats.

## Pacing (~30 s short)
- 16–20 shots, mean ~1.6–1.9 s, with an arc: hook crane 2–2.5 s, setup shots ~2 s, **climax 1.0–1.3 s with shake**, final hold 2–2.5 s.
- A big cut gets a boom or whoosh (`snd("thunder"/"whoosh_air", ...)`).

## Reference 4 (BmPheKM-Jgc, a 132-try Claude 3D film walkthrough, 2026-12-21)
What it does that we copy: a new visual every 1.5-2 s (20-28 cuts/min); the camera always moves; 99 % talk share at 200+ wpm;
one-word captions with an emphasis colour; **warm interiors vs cool exteriors** in the same video; constant particles (dust, embers, sparks,
motes) in every shot; props and signs carry the exposition; a micro-story (refuse -> laugh -> twist/science payoff) with the turn at 2/3;
the hook acted out in the first 3 s. What we can't match yet: hand-tuned per-shot lighting at their level and an ink-outline look
(possible as a post pass; the owner has not decided on it).
- **Particles rule**: every shot has at least one particle layer that fits the world (motes outdoors, embers near fire, spray at sea, dust indoors).
- **Warm/cool rule**: when a story moves inside, the inside is warm (2700-3500 K lamps) and the outside cool, so each cut reads as a new place.

## Review checklist (add to the storyboard passes)
0. **Frame 1** (see DAILY.md step 2): one bright moving subject, hook title on screen, voice and a sound hit from 0.0 s.
   **Skydive**: the hook shot uses `SKYFALL(...)`: top-down camera on Kit's BACK (owner: face down), his whole body mid-frame below the hook title on frame 1, ground visible far below (not white fog), lands at 1.93 s, nothing held during the fall.
1. Is the hook a moving wide shot of a lit, detailed world (not a narrator close-up)?
2. Does every outdoor shot have warm light, motes and three depth layers?
3. Does the camera move in every shot, with at least 1 crane, 1 orbit and 1 telephoto reveal per video?
4. Is there at least one scale-contrast shot (tiny vs colossal)?
5. Is the pacing arc right (slower setup, fast climax, a hold at the end)?
6. Do all big surfaces have a texture, and is the ground covered in clutter (no bare flat floors)?
7. Are at least a third of the shots close (chest-up or an object) with a blurred background?

## Not possible yet in the engine
- No music bed in the mixer yet; voice + SFX only.
- VO pace: the reference is ~160 wpm, ours is ~200 wpm (the owner asked for a faster voice). Kept at ~200 wpm; it is in the experiment backlog.
