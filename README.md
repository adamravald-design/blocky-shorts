# Blocky science shorts

Code-built 3D explainer shorts (Three.js + Remotion).

**Render in the cloud:** Actions → *Render short* → Run workflow → enter the project name (e.g. `lightning`).
The video is split across up to 20 machines, joined, and published as the `<project>-video` artifact.

From a terminal with `gh` signed in: `scripts/cloud_render.sh lightning` (dispatches, waits, downloads `out/lightning.mp4`).
