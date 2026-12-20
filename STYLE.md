# Visual style (owner's call, 2026-12-20): look like the reference short YC7kiScw35Q
Analysis: `style/reference_YC7kiScw35Q.md`. Demo of every tool: `projects/styletest/_shots.py`.
The tools below live in `scripts/story_head.py` (STYLE KIT), so every new episode has them.

## Light and world
- Outdoor shots use the golden-hour scenes: `gfield` (meadow, houses on the horizon), `gplaza`, `gtown`. Use `nfield` (crisp noon) for contrast,
  and the old dark/storm looks only when the topic needs night or a storm.
- Add `MOTES(centre)` (dust in the sunlight) to almost every outdoor shot.
- **Three layers in every frame**: foreground (fence, rocks, a tree, a prop edge), the subject, and a background (mountains, houses, sky).
  Helpers: `TREE`, `FENCE`, `ROCKS`. Build a `WORLD = ...` list once per episode and add it to every shot in that place.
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

## Review checklist (add to the storyboard passes)
1. Is the hook a moving wide shot of a lit, detailed world (not a narrator close-up)?
2. Does every outdoor shot have warm light, motes and three depth layers?
3. Does the camera move in every shot, with at least 1 crane, 1 orbit and 1 telephoto reveal per video?
4. Is there at least one scale-contrast shot (tiny vs colossal)?
5. Is the pacing arc right (slower setup, fast climax, a hold at the end)?

## Not possible yet in the engine
- No depth-of-field blur: use the telephoto lens and haze to separate subject and background instead.
- No music bed in the mixer yet; voice + SFX only.
- VO pace: the reference is ~160 wpm, ours is ~200 wpm (the owner asked for a faster voice). Kept at ~200 wpm; it is in the experiment backlog.
