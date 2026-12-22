#!/usr/bin/env bash
# usage: scripts/make_story.sh <ep>  -> concatenates _head.py + _shots.py, writes story.json, final.json, storyboard.json
set -euo pipefail
D=projects/$1
cat $D/_head.py <(echo) $D/_shots.py > $D/make_story.py
.venv/bin/python $D/make_story.py
npx tsx scripts/build-video.ts $D
# the readability check: scenes, popups and signs stay up long enough, cuts wait for the sentence (old episodes: PACE=warn)
.venv/bin/python scripts/pace.py $D
# the no-trespassing check: nobody walks through anybody, nothing sits inside anything, the camera never enters a prop.
# Fails the build on any error (COLLIDE=warn to look at a draft anyway; never render with errors)
bash scripts/collide.sh $D ${COLLIDE:+--warn-only}
npx tsx scripts/storyboard.ts $D >/dev/null
