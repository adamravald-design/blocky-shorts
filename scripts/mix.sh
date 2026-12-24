#!/usr/bin/env bash
# usage: scripts/mix.sh <ep>  -> public/audio/<ep>.wav (voice + sfx; no music bed: owner 2026-12-21)
set -euo pipefail
D=projects/$1
.venv/bin/python scripts/mix_audio.py $D/audio/narration.wav $D/words.json public/audio/$1.wav --sounds $D/sounds.json --sfx-dir sfx --tail "${TAIL:-0}" --duck "${DUCK:-0}" | tail -1
bash scripts/master.sh public/audio/$1.wav $D/audio/_master.wav && mv $D/audio/_master.wav public/audio/$1.wav
