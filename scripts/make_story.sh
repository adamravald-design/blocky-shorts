#!/usr/bin/env bash
# usage: scripts/make_story.sh <ep>  -> concatenates _head.py + _shots.py, writes story.json, final.json, storyboard.json
set -euo pipefail
D=projects/$1
cat $D/_head.py <(echo) $D/_shots.py > $D/make_story.py
.venv/bin/python $D/make_story.py
npx tsx scripts/build-video.ts $D
# the no-trespassing check: nobody walks through anybody, nothing sits inside anything, the camera never enters a prop.
# Fails the build on any error (COLLIDE=warn to look at a draft anyway; never render with errors)
npx tsx scripts/collide.ts $D ${COLLIDE:+--warn-only} 2>&1 | grep -v "DEPRECAT\|require(\"three\")\|trace-deprecation"
npx tsx scripts/storyboard.ts $D >/dev/null
