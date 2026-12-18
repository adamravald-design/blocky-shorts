# blocky-shorts

Studio for the @klerkxd science shorts (Three.js + Remotion, rendered in code).
- Daily production: follow **DAILY.md** exactly. Learning loop: **RESEARCH.md** → **learnings.md** (playbook) + **videos.csv** (per-video data). Topics: **topics.md**.
- Engine notes: `.claude/skills/blocky-3d-story-video/SKILL.md` and `references/`.
- Renders run on GitHub Actions (`.github/workflows/render.yml`, 20 parallel machines). Local renders need `--gl=swangle` (no GPU).
- Never publish to YouTube without the channel owner approving the specific draft.
- Never commit secrets. Commit straight to `main` (the workflow runs from it).
