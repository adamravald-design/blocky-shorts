#!/usr/bin/env bash
# usage: scripts/voice.sh <ep> <takeA_url> [takeB_url]
# downloads ElevenLabs takes, aligns, picks the cleaner, tightens pauses, speeds +15% & pitches +10%,
# writes projects/<ep>/audio/narration.wav + words.json
set -euo pipefail
E=$1; D=projects/$E; A=$D/audio; mkdir -p $A; shift
i=0; for u in "$@"; do t=$(printf "\\x$(printf %x $((65+i)))"); curl -sSL -o $A/take$t.mp3 "$u"
  ffmpeg -y -loglevel error -i $A/take$t.mp3 -ac 1 -ar 48000 $A/take$t.wav
  .venv/bin/python scripts/align.py $A/take$t.wav $D/script.txt $D/words_$t.json | tail -1
  .venv/bin/python scripts/voice_check.py $A/take$t.wav $D/words_$t.json | grep -iE "noise|clip|pace|problem" || true
  i=$((i+1)); done
T=${PICK:-A}; echo "using take $T (set PICK=B to choose the other)"
.venv/bin/python scripts/tighten_pauses.py $A/take$T.wav $D/words_$T.json $A/take_tight.wav > $A/tighten.log; head -1 $A/tighten.log
ffmpeg -y -loglevel error -i $A/take_tight.wav -af "atempo=1.15,asetrate=48000*1.10,aresample=48000" -ac 1 $A/narration.wav
.venv/bin/python scripts/align.py $A/narration.wav $D/script.txt $D/words.json | tail -1
.venv/bin/python scripts/voice_check.py $A/narration.wav $D/words.json | tail -6
python3 -c "
import json;W=json.load(open('$D/words.json'))['words'];print(' '.join(f'{i}:{x[\"w\"]}@{x[\"t\"]:.1f}' for i,x in enumerate(W)))"
