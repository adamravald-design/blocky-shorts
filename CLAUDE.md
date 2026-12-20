# blocky-shorts

Studio for the @klerkxd science shorts (Three.js + Remotion, rendered in code).
- Daily production: follow **DAILY.md** exactly. Learning loop: **RESEARCH.md** → **learnings.md** (playbook) + **videos.csv** (per-video data). Topics: **topics.md**.
- Visual style: **style/CINEMATIC_KIT.md** (the house skillset for EVERY video, owner 2026-12-20; reference episode projects/fireworks; a new world per video; helpers in the CINEMATIC KIT section of scripts/story_head.py), then **STYLE.md**.
- Engine notes: `.claude/skills/blocky-3d-story-video/SKILL.md` and `references/`.
- Renders run on GitHub Actions (`.github/workflows/render.yml`, 20 parallel machines). Local renders need `--gl=swangle` (no GPU).
- YouTube publishing: if `automation.json` has `"youtube_api_upload": true`, the owner pre-approved automatic uploads via `upload.yml`; otherwise post through vidIQ only after the owner approves the specific draft.
- Never commit secrets. Commit straight to `main` (the workflow runs from it).
