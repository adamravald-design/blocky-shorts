#!/usr/bin/env bash
# Render a project on 20 GitHub machines and download the MP4.
# usage: scripts/cloud_render.sh <project> [chunks=20] [scale=1] [out_dir=out]
set -euo pipefail
P=$1; N=${2:-20}; S=${3:-1}; OUT=${4:-out}
REPO=${REPO:-adamravald-design/blocky-shorts}
# no render while anything trespasses (scripts/collide.ts): the committed final.json must pass
if ! bash scripts/collide.sh "projects/$P" > "/tmp/collide_$P.log" 2>&1; then
  grep -v "DEPRECAT\|require(\"three\")\|trace-deprecation" "/tmp/collide_$P.log" | tail -25
  echo "collisions found: fix them before rendering (projects/$P/collisions.json)"; exit 1
fi
tail -1 "/tmp/collide_$P.log"
python3 scripts/motion_check.py "projects/$P" || exit 1   # nobody runs on the spot or slides with still legs
python3 scripts/pace.py "projects/$P" || exit 1   # nobody can read it = no render (PACE=warn for old episodes)
# the soundtrack must be mixed from the current narration (scripts/mix.sh), or the video gets an old, short track
need=$(python3 -c "import json;print(json.load(open('projects/$P/words.json'))['speech_end'])")
have=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "public/audio/$P.wav" 2>/dev/null || echo 0)
if python3 -c "import sys; sys.exit(0 if float('$have') + 0.05 >= float('$need') else 1)"; then :; else
  echo "public/audio/$P.wav is $have s but the narration runs to $need s: run scripts/mix.sh $P and commit it first"; exit 1
fi
X=":(exclude)projects/$P/collisions.json"     # rewritten (timestamp) by the check above
if ! git diff --quiet origin/main -- "projects/$P" "public/audio/$P.wav" src scripts sfx "$X" 2>/dev/null || [ -n "$(git status --porcelain -- projects/$P public/audio/$P.wav src sfx "$X")" ]; then
  echo "commit and push first: the cloud renders main as it is on GitHub"; exit 1
fi
before=$(gh api "repos/$REPO/actions/runs?per_page=1" --jq '.workflow_runs[0].id // 0')
gh api -X POST "repos/$REPO/actions/workflows/render.yml/dispatches" -f ref=main \
  -f "inputs[project]=$P" -f "inputs[chunks]=$N" -f "inputs[scale]=$S"
R=$before; while [ "$R" = "$before" ]; do sleep 5; R=$(gh api "repos/$REPO/actions/runs?per_page=1" --jq '.workflow_runs[0].id'); done
echo "run $R: https://github.com/$REPO/actions/runs/$R"
while :; do st=$(gh api "repos/$REPO/actions/runs/$R" --jq '.status+" "+(.conclusion//"")'); [ "${st%% *}" = completed ] && break; sleep 30; done
echo "$st"; [ "${st#* }" = success ] || exit 1
A=$(gh api "repos/$REPO/actions/runs/$R/artifacts" --jq ".artifacts[] | select(.name==\"$P-video\") | .id")
mkdir -p "$OUT"; gh api "repos/$REPO/actions/artifacts/$A/zip" > "$OUT/$P.zip"
unzip -o -q "$OUT/$P.zip" -d "$OUT" && rm "$OUT/$P.zip"
# the sound is laid in again here and measured: once the cloud's copy came back cut off at half length (hiding, 2026-12-24)
ffmpeg -y -v error -i "$OUT/$P.mp4" -i "public/audio/$P.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart "$OUT/$P.full.mp4" && mv "$OUT/$P.full.mp4" "$OUT/$P.mp4"
a=$(ffprobe -v error -select_streams a -show_entries stream=duration -of csv=p=0 "$OUT/$P.mp4"); v=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "$OUT/$P.mp4")
python3 -c "import sys; sys.exit(0 if abs(float('$a') - float('$v')) < 0.5 else 1)" || { echo "sound $a s, picture $v s: not the same length"; exit 1; }
echo "saved $OUT/$P.mp4 (sound $a s, picture $v s)"
