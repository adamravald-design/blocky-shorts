#!/usr/bin/env bash
# usage: scripts/mix.sh <ep>  -> public/audio/<ep>.wav (voice + sfx + bed)
set -euo pipefail
D=projects/$1
.venv/bin/python scripts/mix_audio.py $D/audio/narration.wav $D/words.json public/audio/$1.wav --sounds $D/sounds.json --sfx-dir sfx | tail -1
