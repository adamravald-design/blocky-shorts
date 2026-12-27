#!/usr/bin/env bash
# usage: scripts/voice.sh <ep> <takeA_url> [takeB_url]
# downloads ElevenLabs takes, aligns, picks the cleaner, tightens pauses, speeds to x1.265 (PITCH=1.0: Little Dude is already high),
# writes projects/<ep>/audio/narration.wav + words.json
set -euo pipefail
E=$1; D=projects/$E; A=$D/audio; mkdir -p $A; shift
i=0; for u in "$@"; do t=$(printf "\\x$(printf %x $((65+i)))"); curl -sSL -o $A/take$t.mp3 "$u"
  ffmpeg -y -loglevel error -i $A/take$t.mp3 -ac 1 -ar 48000 $A/take$t.wav
  .venv/bin/python scripts/align.py $A/take$t.wav $D/script.txt $D/words_$t.json | tail -1
  .venv/bin/python scripts/voice_check.py $A/take$t.wav $D/words_$t.json | grep -iE "noise|clip|pace|problem" || true
  i=$((i+1)); done
T=${PICK:-A}; echo "using take $T (set PICK=B to choose the other)"
.venv/bin/python scripts/tighten_pauses.py $A/take$T.wav $D/words_$T.json $A/take_tight.wav --target ${TIGHT:-0.20} --breath ${BREATH:-0.45} > $A/tighten.log; head -1 $A/tighten.log
ffmpeg -y -loglevel error -i $A/take_tight.wav -af "atempo=$(python3 -c "print(round(1.265/${PITCH:-1.0},4))"),asetrate=48000*${PITCH:-1.0},aresample=48000" -ac 1 $A/narration.wav
.venv/bin/python scripts/align.py $A/narration.wav $D/script.txt $D/words.json | tail -1
.venv/bin/python scripts/voice_check.py $A/narration.wav $D/words.json | tail -6
.venv/bin/python scripts/told_fast.py $D || true      # as fast as the winners?
if [ "${INTRO:-1}" != "0" ]; then   # the faceplant intro (scream, thud, "oh, sh-" + bleep) goes in front: SKYFALL(..., plant=True)
  mv $A/narration.wav $A/narration_body.wav; mv $D/words.json $D/words_body.json; .venv/bin/python scripts/intro.py $D; fi
python3 -c "
import json;W=json.load(open('$D/words.json'))['words'];print(' '.join(f'{i}:{x[\"w\"]}@{x[\"t\"]:.1f}' for i,x in enumerate(W)))"
