# blocky-shorts

Studio for the @klerkxd history shorts (Ancient Genius + Wild True Stories, since 2026-12-21) (Three.js + Remotion, rendered in code).
- **Read PLAYBOOK.md first. It wins over DAILY.md, STYLE.md and the older style files where they differ.**
- DAILY.md (old scheduled runbook, disabled). Learning loop: **RESEARCH.md** → **learnings.md** (playbook) + **videos.csv** (per-video data). Topics: **topics.md**.
- Visual style: **style/PREMIUM_SKILLSET.md FIRST** (the locked look and motion, owner approved 2026-12-22: `PREMIUM(scene, time)` in every new video; stills to the owner before any full render), then **style/CINEMATIC_KIT.md** (the house skillset for EVERY video, owner 2026-12-20; reference episode projects/fireworks; a new world per video; helpers in the CINEMATIC KIT section of scripts/story_head.py), then **STYLE.md**.
- Engine notes: `.claude/skills/blocky-3d-story-video/SKILL.md` and `references/`.
- Renders run on GitHub Actions (`.github/workflows/render.yml`, 20 parallel machines). Local renders need `--gl=swangle` (no GPU).
- YouTube publishing: **the owner posts manually (2026-12-21)**. Make the video, send the MP4 and a copy-paste title/description/tags block; never upload, draft or publish (vidIQ or API). The scheduled daily run is disabled.
- Never commit secrets. Commit straight to `main` (the workflow runs from it).
