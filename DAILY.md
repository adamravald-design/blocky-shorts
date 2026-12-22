# Daily short: runbook

**Two shorts per day** for **@klerkxd** (channel `UCg96_yp-0gSZ6wPL_urRg_w`): the **12:00** slot and the **17:00** slot, Europe/Helsinki.
Each run makes ONE short for the slot named in its task prompt. The two runs share this repo, so always `git pull --rebase` before every push.
Owner posts manually since 2026-12-21: make the video in the chat, deliver the MP4 + title/description/tags (step 9). No music beyond the current soft bed.
Format: *Ancient Genius ("how people did the impossible with no modern tech") or a Wild True Story* (topics.md → THE LANE), blocky 3D, narrated, captioned, **9:16 at 1080×1920** (owner 2026-12-20: "at least 1080p"; full-screen Shorts, no bars), **~30 s (27–33 s)**.
Shots are still framed as before: the engine keeps a 3:4 frame's width and opens up the height on 9:16 (`Engine.fitFov`), so framings
gain headroom and foreground. Keep key action in the middle 75 % of the height; captions sit 66 % down, the hook 22 % down.

**House skillset for EVERY video (owner, 2026-12-20: "from now on we make every video with this kinda skillset"):** the cinematic kit
(`style/CINEMATIC_KIT.md`: rim-lit cinematic light, depth of field, fog, wet/reflective ground, living set dressing, the acting cast with
synced reactions, physical interactions with Foley, slow motion, arrow/atom-style diagrams, real VFX like FIREWORK), a **new world per video**
(step 4), the **sky-dive into that whole world** (`SKYFALL(world=...)`, step 2 rule 5), ≥ 2 still review passes (step 5) and the 4 fps check of
the final MP4 (step 8). Reference episode: **`projects/fireworks/_shots.py`** (Every Firework Color Is A Burning Metal, 2026-12-20).

Run the steps in order. Keep the user (the channel owner) posted in one short line per step.
**Never publish without the owner's explicit OK on the draft** (step 9).

## 0. Setup (fresh container)
`scripts/bootstrap.sh` (npm, Python venv, ffmpeg, installs the skill). The `blocky-3d-story-video` skill and its
`references/` describe the engine in depth; this file overrides its workflow where they differ (no stage-by-stage approvals,
no character sheets, the repo itself is the studio).

## 1. Research and pick today's topic
Follow **RESEARCH.md** (daily part every day, plus the Monday part on Mondays) and obey the rules in **learnings.md**.
Episode folder name: short lowercase slug, e.g. `rainbow`. `scripts/new_episode.sh <ep>`.
**Slot already filled?** If `topics.md` has a `[~]` entry marked `FOR <today> <your slot>` (made ahead in a manual session with the owner),
do NOT make another short: check that episode's draft/upload status, finish only what is missing, and notify the owner.
**Claim the topic immediately** so the other slot can't pick it: mark it `- [~] <topic> (in progress <date> <slot>)` in `topics.md`,
commit and push right away. Skip any topic already marked `[~]` or `[x]`.

## 2. Script (`projects/<ep>/script.txt`, **80–90 words**: the ~5.2 s faceplant intro comes first, so the body must stay ≤ ~26 s for a ~31 s video; quake had 95 words = 35 s)
**THE FIRST 2 SECONDS (owner, 2026-12-20: 42.5 % of feed viewers swiped away; best video kept 71.7 %).** Every video, no exceptions:
1. **Frame 1 is the hook image**: one clear subject in the centre, bright against a darker or plainer background, already moving
   (`fast_start(...)` on the first shot's camera). No establishing shot, no busy grid of objects, no slow camera start.
2. **Words from 0.0 s**: the hook line is ≤ 8 words and makes a promise the viewer wants answered ("This fire can't make glass. Here's why.").
   `make_story.sh` warns if the voice starts after 0.1 s: trim the silence.
3. **Hook title on screen for the first 2 s**: `story["hook"] = {"text": "HOTTER THAN THE SUN?", "highlight": "SUN"}` (2–5 words, one yellow word).
   It must say what the video is about to someone with the sound off. `make_story.sh` warns if it is missing.
4. **A sound hit on frame 1**: `snd("thunder"|"whoosh_air"|"pop_c", at=0)` on the first shot.
5. **SKYDIVE FACEPLANT OPENING (owner, 2026-12-20/21): every video starts with Klerk (cast key `kit`) falling from high in the sky into the
   video's world and faceplanting: the least-AI-feeling opening we have.** `sf = SKYFALL(x, z, yaw, **SKY_WORLD["<scene>"])` (plant=True is the default):
   the camera rides ABOVE him filming his BACK while he falls face down from 480 studs, flailing, screaming "AAAAHHH! HOLY FU-" + bleep; he slams in
   FLAT ON HIS FACE (f66: thud, boom, sand burst, shake), the camera whips to the ground in front of his face while he groans "oh SH-" + bleep,
   "uuugh"; on "oh!" his face pops up (f126) and he gets up as the narration starts with **"Did you know that ..."** (f137).
   The intro voice is built once (`scripts/make_intro_voice.py` -> sfx/klerk_intro.wav/.json) and `scripts/voice.sh` puts it in front of every
   narration (`scripts/intro.py`); the body animation and camera read their frames from that json. Intro words are caption indices 0-6;
   body word i is `7 + i` (`len(INTRO["words"]) + i`).
   Hook shot: `KIT(x, z, yaw, sf["face"], sf["faces"] + [...], clips=sf["clips"])`, camera `sf["camera"]`, `vfx=WORLD + sf["vfx"]`,
   `sfx=sf["sfx"]`, `dress=False`, `**sf["over"]`; keep ~6 studs clear in front of (x, z) (his head lands 4.6 studs ahead). The hook shot
   runs >= INTRO["up"] + 40 frames (~6 s). Example: projects/_planttest/_shots.py. Old upright landing: `SKYFALL(..., plant=False)`.
   **Always match `world=` to the video's set** (owner, 2026-12-20: "it must look like he falls into an actual world").
- Line 1 starts with **"Did you know that"** (it follows his "oh!" in the intro) and is a **weird twist hook** that is literally true ("Lightning is hotter than the sun. And it starts with ice.").
- Then fast: "You need 3 things." → thing 1/2/3, one short sentence each with a visual → the payoff number →
  one-line twist or callback ending. Cut the long home example; at most one quick relatable line.
- Short sentences, one idea each, numbers written as digits. Verify every fact (web search); no "core of the sun"-type errors.
- **Human fingerprint (reference 3, owner 2026-12-21): one line of personality per script**: a joke, an opinion, a "wait, what?",
  or an aside to the viewer ("Yes, really." / "Don't try this in your kitchen."). Generic, list-like AI phrasing is what gets channels
  refused for "reused content". Read the script out loud: if it could be any channel's, rewrite one line so it's ours.
- Every number and key material you say gets a `CALLOUT` on its word (style/CINEMATIC_KIT.md → On-screen callouts): plan them with the script.
- **Script rules from the BmPheKM-Jgc teardown + freshstack method (2026-12-21)** (the opening skyfall is untouched by these):
  - **Every line must be actable on screen.** If Klerk can't DO it or a prop can't SHOW it in that shot, rewrite the line. Props, signs and
    callouts carry the exposition; the narrator never explains what the picture already shows.
  - **Strange claim acted out, not asked.** "Did you know that ..." is followed by the weird fact HAPPENING on screen within 1 s
    (fire burning on water, the sand being wetted), never by a question to the viewer.
  - **Micro-story arc**: problem -> attempt -> reaction (laugh/shock) -> **the turn at ~2/3 of the runtime** (the twist or the science payoff).
  - **Re-hook every 5-7 s** (15-25 % of the runtime): a new number, a "but", a reveal or a location change, each with a callout + sound hit.
  - **Decide the last line's form before writing**: callback to the hook, a one-line twist, or an open question. No "and that's why..." summaries.
  - **No dead air**: 1 idea per sentence, no filler, written for ~200 wpm with almost no pauses (talk share >= 0.9, see step 3).
- `.venv/bin/python scripts/script_check.py projects/<ep>/script.txt` (structure CHECKs about story format can be ignored).

## 3. Voice (ElevenLabs connector)
- `creative_generate_speech` with voice_id `fBD19tfE58bkETeiwUoC` (Little Dude II, cartoon; owner pick 2026-12-21, the same voice as the
  faceplant intro), model `eleven_v4`, 2 takes, the script as prompt
  (one sentence per line; `[excited]` before the single "Zap!"-type word only). Poll `creative_get_flow_run_status`.
- `scripts/voice.sh <ep> <urlA> <urlB>`; pick the take with lower noise / no problems (`PICK=B` to switch).
  Target after processing: **27–33 s**, ~200 wpm (too long → trim words and regenerate, don't speed up more), voice_check all ok. Note the printed `index:word@sec` list.
  Pause tightening: `TIGHT=<s>` sets the typical pause kept between sentences (default 0.20 since 2026-12-21, owner picked it by ear; 0.36 = the old looser pace, silence cuts only,
  no time-stretch: a phase-vocoder stretch made the freshstack voice robotic). Only the body after "Did you know" is tightened: the intro is added after.
  Pulse targets: talk share >= 0.90, <= 3 pauses over 0.25 s.

## 4. Storyboard code (`projects/<ep>/_shots.py`)
**Read `style/PREMIUM_SKILLSET.md` first (locked look + motion, 2026-12-22): every shot uses a `PREMIUM(scene, time)` scene, one flowing flight between places, text built into the world.**
**A NEW WORLD EVERY VIDEO (owner, 2026-12-20: "don't reuse the same background or arena for every video").** Before writing shots, read the
`world:` notes of the last 5 rows in `videos.csv` and pick a set that is NOT among them and fits the topic (a forge for steel, a harbour for salt,
a snowy mountain town for snowflakes, a desert for glass, a farm for food, a lab, a jungle, a castle...). Build it from the kit's world pieces plus
new props, give it its own sky/light/time of day, and use the matching `SKYFALL(world=...)` theme. Write `world:<name>` in the videos.csv notes.
The Japanese village (VILLAGE / "village" / "villageNight") is used up for now: katana training + fireworks.
Ready-made worlds (table in `style/CINEMATIC_KIT.md` → Worlds): `HARBOR()` / "harbor", `SNOWTOWN()` / "snowtown", `DESERT()` / "desert",
each with its sky-dive `SKYFALL(0, 3, 0, **SKY_WORLD["<scene>"])`. Use one that fits the topic and isn't in the last 5 rows; dress it with
topic props, and if none fits, build a new world from the pieces and add it to the table.
**Read `style/CINEMATIC_KIT.md` first** (the house style: reference 2 with our Roblox cast: rim-lit golden hour, wet stone, leaves and fog,
SWING/SLICE/SPARKS interactions with micro-shakes and Foley, slow-mo close-ups, sync reactions, arrow diagrams), then `STYLE.md`.
Use the cast in `scripts/cast.json` (kit + master, elder, smith, strong, ama) with `CHAR(...)`.
Copy patterns from **`projects/fireworks/_shots.py`** (the reference episode for the house skillset: night look, cast reactions, katana cut, launch, drone shot, diagram atom, payoff crane).
- 16–20 shots, mean ~1.6–1.9 s with the STYLE.md pacing arc (slow hook crane, fast climax, end hold). Each `S(name, at(cue_word), scene, actors, camera, vfx=..., sfx=...)` — **`at(cue)` must be the
  2nd argument** so `lf(word)` inside the shot is local. One clear visual per sentence; numbers get a prop (thermometer, posts…).
- Build new props from `P("box"/"cyl", pos, size, color, glow=, opacity=, rotX/Y/Z=, segments=, flat=)` plus animation fields:
  `pop` (frame), `anim {f0,f1,from,to,ease}` (pos is an offset), `show [f0,f1]`, `flicker`, `spin`, `anchor:"bottom"`.
- `KIT(...)` is the narrator (talk on by default). Use `talk=None` when facing away / background.
- Voice: `scripts/voice.sh` speeds the narration to x1.265 with no pitch shift (Little Dude is already high); `PITCH=1.1 scripts/voice.sh ...` to go higher. No music bed: `mix.sh` mixes voice + sound effects only.
- `scripts/make_story.sh <ep>` (writes story/final/storyboard json) and then runs the **no-trespassing check** (`scripts/collide.ts`, ~15 s):
  every frame of every shot, real 3D shapes. Nobody may walk or reach through anybody, stand inside a prop, or have a rope through
  the torso. A moving prop may not drive into another prop, two separate assets may not be built into each other, and the camera
  may not enter anything or have something solid within 0.9 of the lens, and no crowd extra's head may fill ≥ 12 % of the frame height (measured on screen, so telephoto counts). No callout may cover the captions, the hook title, another
  callout or a face. **The build stops on any error and `cloud_render.sh` refuses to render**: fix the placement, never silence it.
  Read the report as "shot, what, who x what, frames, depth [parts]".
  - Held things: build them with `HELD(...)` (tagged `held`: only the holder's arms may touch them). Sand piles, puddles, mud and
    wet coats are `soft=True`; give an item `name="..."` so the report names it.
  - New world builders: wrap them `X = ASSET(X)` (`ASSET(X, terrain=True)` for dunes, mountains) so asset-inside-asset is caught.
  - A deliberate contact (a hand on a shoulder, a hug): `S(..., allowTouch=[["kit", "ama"]])` in that shot only.
  - `COLLIDE=warn scripts/make_story.sh <ep>` builds a draft anyway; never render with errors.
  - **Middle of nowhere** (same report): rays through each shot; > 12 % of the frame on far (> 30 studs), open (nothing within 6)
    bare ground = error, > 9 % = warn. The line "far open bare ground per shot" shows every shot's share. Fix it by building the place
    the action really happens in (STYLE.md "One built world per video"), never by just moving the camera to the sky.

## 5. Review & fix (do at least 2 passes; tick the checklist at the end of style/CINEMATIC_KIT.md)
First look at frame 1 alone (`npx remotion still ... --frame=1`) at phone size: would you stop scrolling? Is the subject obvious in under a second, and is the hook title readable? If not, fix that before anything else.
`scripts/board.sh <ep>` then **look at both halves**. Check the STYLE.md review checklist, then fix before moving on — today's recurring problems:
- narrator blocking the hero prop / bolt → move the actor or drop them from that shot;
- white/pale props on a pale sky → darker backdrop or night scene; glow so strong it whites out the frame → glow ≤ 1.6, step camera back;
- props floating (check base y), effect `show` windows that end before the storyboard frame, camera cropping the narrator at the edge;
- several round props merging (spacing ≥ 2.2× radius).
Re-render only the frames you fixed: `npx remotion still src/index.ts Final out/x.jpeg --props=projects/<ep>/storyboard.json --frame=<shot-1> --gl=swangle`.
At 1080×1920 run at most 2 stills at once and add `--scale=0.5` (with `"scale": 1` in the props copy): 4 at once with the default 2× supersampling
runs out of memory and gives blank white frames.

## 6. Mix
`scripts/mix.sh <ep>` → `public/audio/<ep>.wav`. It ends with `scripts/master.sh`: a two-pass loudness master to **-14 LUFS / -1.5 dBTP**
(YouTube's playback level; quake measured -12.5 LUFS with a 0.0 dBTP peak = clipping after re-encode).

**Stop here: send the stills to the owner and wait for the OK before the full render (2026-12-22, PREMIUM_SKILLSET section 5).**

## 7. Commit and render on GitHub (~10 min)
`git add -A && git commit -m "Episode: <ep>" && git push origin main` (needs `public/audio/<ep>.wav` and `projects/<ep>/final.json` — both tracked).
Then `scripts/cloud_render.sh <ep> 20 1` (20 machines, 1080×1920; ~2-3× the pixels of the old 720×960, so use all 20) → downloads `out/<ep>.mp4`. The run summary also has the public release URL:
`https://github.com/adamravald-design/blocky-shorts/releases/download/<ep>-<run_id>/<ep>.mp4`.

## 8. Check the MP4
ffprobe: 1080×1920, audio present, frame count = sum of shot frames.
**Frame-by-frame check** (the storyboard shows only one frame per shot, so it misses most placement bugs):
Extract **4 fps** and look at every frame in 3 sheets (`ffmpeg -i out/<ep>.mp4 -vf "fps=4,scale=240:-1" g/%03d.jpg`, then tile 8x5 from
001, 041, 081), the way the owner watches it. Look for everything that reads as **buggy** (owner, 2026-12-20): a face hidden behind an arm;
a head cut by the frame; a character frozen in an end pose for > 1 s; a key prop too dark to read; > 1 s of empty sky or an unreadable dot;
a flash or bloom that hides the effect it belongs to; a smear of motion blur on the key moment; the sky-dive ground reading as a grey square. Also:
objects floating or sunk into the ground; a held prop that is not in the hands or is hidden behind an arm; effects not coming from their
source (rain beside its cloud, salt hovering above a rock); props overlapping or z-fighting (flicker, black holes); people cut off at the
frame edge; an effect you cannot see (steam lost in bloom); flat slabs standing in for real objects.
If broken: fix, re-render. Never upload a broken video.
**Pulse check (2026-12-21)**: `.venv/bin/python scripts/pulse.py out/<ep>.mp4 projects/<ep>/words.json` prints a per-second luma/motion/CUT strip
and PASS/FIX on talk share, pauses, wpm, cuts/min, dark seconds, blown highlights and loudness. Fix every FIX you can before delivering.
**One-gap loop (freshstack method)**: after each render, pick the ONE biggest gap (pulse FIX, frame-check bug or reference difference),
fix only that, and log it in `projects/<ep>/REVISIONS.md` as `vN: gap -> change -> result`, with a 1-10 score for look / motion / pace /
captions / sound / story. Fix brightness with grade gamma, not exposure (exposure blows out lights). Say plainly what we can't match yet.

## 8b. Thumbnail — PAUSED (owner, 2026-12-19: "just upload the videos for now"). Skip this step until the owner asks for thumbnails again.
`.venv/bin/python scripts/thumbnail.py <ep> <frame> "<LINE 1>" "<LINE 2>" --top` → `out/<ep>_thumb.jpg` (1080×1920, title on a dark band, line 2 yellow).
Pick a frame where the hero prop is mid-frame on a dark background; the lines are the title's hook. Look at it, then copy it to `projects/<ep>/thumb.jpg`.
In 9B, add it with `vidiq_upload_image` (free) and pass its id as `thumbnailImageId` in the YouTube destination of the draft.
YouTube only shows custom Shorts thumbnails for Partner Program channels; others ignore it without failing the upload.

## 9. Upload
**MANUAL POSTING (owner, 2026-12-21: "you just create the videos inside here and I post them manually from now on").**
Videos are made in the owner's chat session, not by a scheduled run (the scheduled task is disabled). Do NOT upload, draft or
publish anywhere (no vidIQ upload/draft/publish, no YouTube API). Instead give the owner:
1. the MP4 (send the file; 1080×1920), and
2. a copy-paste block: **title** (≤ 60 chars, 1–2 emoji, hook phrasing), **description** (one curiosity line + 3–5 hashtags incl.
   #shorts #history), **tags** (8–12, comma-separated), category Education.
When the owner says it's posted (or gives the link), log it (step 10). The A/B and B/vidIQ sections below are kept for reference only.

First read `automation.json`.

### A) `"youtube_api_upload": true` — fully automatic (the owner pre-approved every upload)
1. Write `projects/<ep>/youtube.json`: `{"title", "description", "tags", "categoryId": "27", "publishAt": "<today slot time, ISO with +02:00/+03:00>"}`
   (same title/description/tag rules as below). Commit, `git pull --rebase`, push.
2. `scripts/youtube_publish.sh <ep> <release_tag>` (tag = `<ep>-<run_id>` from step 7). It prints the Shorts link and sets
   `projects/<ep>/thumb.jpg` as the thumbnail once YouTube finishes processing (commit thumb.jpg before step 2).
   If it prints the "kept it private" warning or fails, notify the owner and stop — don't retry in a loop.
3. Notify the owner: slot, title, YouTube link, experiment arm (+ Monday summary). No reply needed.

### B) `"youtube_api_upload": false` — vidIQ with the owner's OK
1. `vidiq_video_upload` with `url` = the release URL → `uploadId`.
2. `vidiq_social_post_draft_create`: destination YOUTUBE, platformAccountId `UCg96_yp-0gSZ6wPL_urRg_w`,
   `privacyStatus: "public"` (the owner chose public posting), `publishAt` today at this run's slot time, 12:00 or 17:00 Europe/Helsinki (ISO with offset),
   categoryId 27 (Education), title ≤ 60 chars with 1–2 emoji (hook phrasing, e.g. "Lightning Is Hotter Than The Sun⚡"),
   description: one curiosity line + 3–5 hashtags incl. #shorts #history, tags 8–12.
3. Send the owner a push notification: title, the release URL to preview, and "reply **post** to schedule it for <slot time>".
   **Stop and wait.** Call `vidiq_social_post_publish` only after the owner replies approving this draft.
   If the slot time has passed when they approve, move publishAt to the next free slot (now + 10 min) and say so.

## 10. Log
Change the topic's `[~]` to `[x]` in `topics.md`, add the video title + date under **Published**, and append a row to `videos.csv`
(date, video_id once known — find it the next day with the Monday refresh if needed —, episode, title, topic_category,
hook_style, title_style, length_s, post_time_local = slot time, experiment). Add today's production lessons to `learnings.md` (see RESEARCH.md, "End of every run"). Commit and push.
