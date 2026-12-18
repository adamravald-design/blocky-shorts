#!/usr/bin/env bash
# usage: scripts/make_story.sh <ep>  -> concatenates _head.py + _shots.py, writes story.json, final.json, storyboard.json
set -euo pipefail
D=projects/$1
cat $D/_head.py <(echo) $D/_shots.py > $D/make_story.py
.venv/bin/python $D/make_story.py
npx tsx scripts/build-video.ts $D
npx tsx scripts/storyboard.ts $D >/dev/null
