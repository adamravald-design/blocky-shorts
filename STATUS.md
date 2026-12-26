# STATUS: where we are now (keep this short; update it at the end of every video)

_Last update: 2026-12-25_

## The channel
@klerkxd on YouTube. Blocky 3D shorts with Klerk (hoodie with the KLERK logo), made in code. The owner posts by hand.

| Video | Stayed to watch | Note |
|---|---|---|
| Never Wake The Mountain | 66.7 % (~16.9K views) | the winner so far: a giant and one rule |
| Gravity Turns Off At Noon | 60.2 % (~3.1K) | second wave of views after ~10 h |
| If Your Fridge Knocks At 3 AM | 60.1 % (~1K at ~11 h) | first scary one |
| If You Count One Friend Too Many | 59.9 % (~1.1K at ~4.5 h) | 60 s test |
| **Never Get The Hiccups In This Town** (`hiding2`; the channel page shows a new short titled "When he stops, you stop", probably this one: ask) | waiting | posted 2026-12-25 ~11:20 Helsinki time |

`hiding` (59 s, "When The Mountain Holds Its Breath") was rejected as boring: never post it.

## Next step
1. About 24 h after posting, the owner sends Studio screenshots of `hiding2`. Log them in videos.csv. Look at stayed %, seconds 4-8 and the window scene (27-31 s).
2. High stayed % -> part 2 of the same story ("there are two", the eye in the sky). Low stayed % -> change only the opening next time. A drop in the middle -> cut that scene.
3. **NOW: a new world, built like the winners.** The owner wants a start like the Mountain but another and much bigger world. Research done: `pitches/2026-12-25-breakdowns.md` (21 shorts taken apart, with a recipe for 75-90 s). Owner OK'd 75-90 s. Idea and script approved (`pitches/2026-12-25-wave.md`, project `wave`, title "If We Touch Land, We All Die"). Opening picture: A, Klerk on the lookout arm with the city behind. All 37 shots are built (`projects/wave/script.txt`); the picture sheet was sent to him on 2026-12-25. Pictures OK'd 2026-12-25 ("Yes"). Motion test: `projects/wavetest` (12 big actions + `scripts/wavetest_mix.py` for rough sound; sounds `sfx/wave_*.mp3`). Things that fall now use SLIDEOFF / BREAKOFF in story_head.py (real weight), the waves really crash (vfx `seaburst`). Motion test OK'd 2026-12-25 ("Yes good"). Voice, exact pauses (`projects/wave/voices.py`) and one sound per action (`SFX` at the end of `_shots.py`, clips from `scripts/sfx_wave.py`) are made: 84.6 s, mix with `TAIL=1.13 DUCK=11 bash scripts/mix.sh wave`. Sound OK'd ("Go for it"), rendered in the cloud and delivered 2026-12-25 with title, description, tags and pinned comment (Who are "the others"? -> possible part 2). Posted 2026-12-25 21:24 UTC (AOA4xswBQQc); first numbers strong (videos.csv). NEXT: Studio numbers about 24 h and 48 h after posting; many stay -> pitch part 2, "the others". Owner stopped the part 2 planning and asked for a NEW story in the same style: `pitches/2026-12-26-flying-city.md`, APPROVED 2026-12-26 (project `fly`, world in `src/engine/vfx/skycity.ts`); three opening pictures sent, waiting for his pick (A lookout + falling bakery, B everybody pedals, C hanging over the fields = recommended). After the pick: test the turn-around and the giant's catch. PAUSED by the owner 2026-12-26 before picking: stories must be scary first, wholesome and happy at the end (PLAYBOOK). New idea approved: `pitches/2026-12-26-everybody-home.md`; script v1 APPROVED 2026-12-26 ("the monster needs to look shit scary"). New monster `src/engine/vfx/knocker.ts` (mouth, pupil, big, lid = scary to lovable), snow town in `projects/home/_shots.py`; owner wanted him a bit smaller: size 9 -> 7 (2026-12-26); he chose B first, then a quick cut to A. Motion test 1 (7 s, `projects/home/_shots.py`, sound `test_sound.py`) OK'd 2026-12-26 ("Yes good"); its three flaws are fixed (knock from the wrist, uneven roof snow, Klerk shakes). STORYBOARD: all 60 shots of the approved script are built in `projects/home/_shots.py` (edit this file directly) and sent as 5 picture sheets 2026-12-26, OK'd 2026-12-26 ("Yes good is the town big enough"): the town was too small (7 houses), now BIGTOWN in `_shots.py`: after his note "make sure the town actually looks good, it doesnt have to be that close to eachother, look at reference background towns": one winding lane up to a clock tower, about 30 gabled houses well apart, fences, firs, lamps, blue moonlit snow (`NIGHT()`: the night had by mistake used the warm light of the rooms); shot 10 rises over it, in shot 35 the lights go out house by house. Collision check before the town grew: clean (only wanted touches allowed). People can hang from his teeth or ride on his back (`carried` on an actor), knitted scarf = cloth `flag` with `knit`. Next after the OK: Klerk's voice, a voice for the monster ("Is everybody home?"), exact pauses, one sound per action, then real times in `words.json` instead of the made-up ones. Fix with the real times: walking speed in 06_fog and 54_momplate (`scripts/motion_check.py` says they run on the spot). Placeholder words and sound. Movement rules from the big channels: `style/motion_study_2026-12-25.md`.
   Dropped: the town on one rope (`projects/rope`, several videos already tell it, and the world was too small); the giant rope `bigrope` and the clips `edgeHang`, `ropeCling`, `touchRope` stay usable.
   Saved for later: `strong` ("I Get Twice As Strong Every Night"; second motion test of the truck with Klerk's own scream made, not approved; sounds in `sfx/truck_*.mp3`, `sfx/klerk_scream.mp3`), the balloon story (-niche.md), "Tonight I Hold The Door" (-scary.md), `reflector` (paused: frame unclear; giant foot `vfx/walker.ts`).
4. New ideas come from the coworker `.claude/agents/shorts-strategist.md` (free research: `scripts/yt_public.py`). Saved for later: "Never Stand In The Gap At The Bus Stop", "Something Is Stealing Our Town". Dropped: the sauna.
5. Spare ideas: midnight loudspeakers; campfire part 2. Search an idea on YouTube before pitching it.

## Things a new chat cannot guess
- **Klerk's voice:** ElevenLabs "Little Dude II", voice id `fBD19tfE58bkETeiwUoC`, model `eleven_v4`, sped up x1.265 (`scripts/voice.sh`). Locked, do not change.
- **How his lines are written for the voice:** one emotion tag per sentence, e.g. `[nervous] Every night... [scared] It has no eyes. [deadpan] Now we have no baker. [excited] I threw my frying pan...`; 2 takes, `voice.sh` picks. Exact pauses in `voices.py`.
- **The giant's whisper:** ElevenLabs "Ancient Beast", voice id `C6J5avpvCt5D3XfSKeaC`; lowered and given an echo in `voices.py`.
- **Environment for the chat:** "Nordnet Bot" (open network; ElevenLabs downloads need it). Tested 2026-12-25: a fresh copy + `bootstrap.sh` builds `hiding2` identically.
- **Monster:** `src/engine/vfx/stalker.ts` + `alive.ts`; best example is `projects/hiding2/_shots.py` (copy its helpers: STALK, GAIT, STOMPS, NIGHT, DARKEN). `_shots.py` is edited by hand; build with `scripts/build_ep.sh`.
- **Monster sounds:** `sfx/m_*.wav`. Never download or synthesise new ones when these fit.
- Work and push straight to `main` of this repository: the cloud render runs from it. If the chat was given another branch, ask the owner once if `main` is fine.
- The raw voice takes (`projects/*/audio/`) are not on GitHub. The finished sound of every video is (`public/audio/`).
- Finished MP4s up to 2026-12-25 are in the repository `adamravald-design/xauusd-signals`, branch `claude/vibrant-euler-alr068`, folder `videos/`.
- vidIQ: about 1,640 credits on 2026-12-25 (renewed 2027-01-25). Research calls cost 5-10. Ask before other spending. Its watch reports invent music: never trust them on sound.
- Claude can measure sound but not hear it: always ask the owner to listen.

## What the owner cares about
Small details. Creatures that are really scary, move smoothly and are not spoiled early. Every spoken action is seen on its word, and has one sound, not two. No music. No slow stretches. Pictures first, then sound, then the full render, each with an OK.
