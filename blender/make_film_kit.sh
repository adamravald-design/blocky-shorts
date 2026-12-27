#!/usr/bin/env bash
# A whole film as a zip the owner renders on their own Windows PC.   usage: blender/make_film_kit.sh <job> <people folder made by people.cjs> <out.zip>
set -euo pipefail
cd "$(dirname "$0")/.."; J=blender/jobs/$1; T=$(mktemp -d); g() { python3 -c "import json;j=json.load(open('$J/job.json'));v=j.get('$1','');print(' '.join(v) if isinstance(v,list) else v)"; }
N="klerk-$1"; K=$T/$N; P=projects/$(g project); mkdir -p "$K/files/people"; cp "$2"/* "$K/files/people/"; cp "$J/job.json" "$P/words.json" "$P/cast_sizes.json" blender/moves/quaternius.npz "$K/files/"
for f in $(g parts) $(g build) $(g film); do cp "blender/$f" "$K/files/"; done; cp blender/film_render.py "$K/files/render.py"; cp blender/START.bat blender/READ_ME.txt "$K/"
python3 blender/captions.py "$P/words.json" public/fonts/Poppins-Bold.ttf "$K/files/captions"
A=$(g audio); if [ -f "public/audio/$A" ]; then cp "public/audio/$A" "$K/files/"; else python3 - "$K/files/job.json" <<'PY'
import json, sys; j = json.load(open(sys.argv[1])); j["audio"] = ""; json.dump(j, open(sys.argv[1], "w"))
PY
fi
rm -f "$3"; O=$(realpath -m "$3"); (cd "$T" && python3 -m zipfile -c "$O" "$N"); rm -rf "$T"; ls -la "$3"
