#!/usr/bin/env bash
# One-time setup of a fresh container (≈3 min). Run from the repo root.
set -euo pipefail
[ -d node_modules ] || npm ci --no-audit --no-fund
[ -x .venv/bin/python ] || { python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt; }
command -v ffmpeg >/dev/null || { sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg; } || true
mkdir -p ~/.claude/skills && cp -r .claude/skills/blocky-3d-story-video ~/.claude/skills/ 2>/dev/null || true
echo "bootstrap ok: node $(node -v), $(.venv/bin/python -V), $(ffmpeg -version | head -1 | cut -c1-30)"
