#!/usr/bin/env bash
# Builds a zip the owner can render on their own Windows PC (double-click START.bat; it fetches Blender itself).
# usage: blender/make_kit.sh <job: folder in blender/jobs> <bakedir> <out.zip>
set -euo pipefail
cd "$(dirname "$0")/.."; J=blender/jobs/$1; N=klerk-${1//_/-}; T=$(mktemp -d); K=$T/$N; mkdir -p "$K/files"; PY=python3; [ -x .venv/bin/python ] && PY=.venv/bin/python
$PY blender/pack.py "$2" "$K/files"; get() { python3 -c "import json;print(json.load(open('$J/job.json')).get('$1',''))"; }
python3 - "$J/job.json" "$K/files/job.json" <<'PYJ'
import json, sys; j = json.load(open(sys.argv[1])); j["audio"] = "sound.wav" if j.get("audio") else ""; json.dump(j, open(sys.argv[2], "w"))
PYJ
[ -z "$(get audio)" ] || ffmpeg -v error -y -ss "$(get audio_at)" -t "$(python3 -c "print(($(get to)-$(get from)+1)/$(get fps))")" -i "public/audio/$(get audio)" "$K/files/sound.wav"
W=$(get world); cp blender/{kit,cast,render}.py "blender/$W" "$K/files/"; cp blender/START.bat "$K/"; cp blender/READ_ME.txt "$K/"
rm -f "$3"; python3 - "$T" "$N" "$3" <<'PY'
import sys, zipfile, os
T, N, out = sys.argv[1:]
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for d, _, fs in os.walk(f"{T}/{N}"):
        for f in sorted(fs): p = f"{d}/{f}"; z.write(p, os.path.relpath(p, T))
PY
rm -rf "$T"; ls -la "$3"
