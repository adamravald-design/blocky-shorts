#!/usr/bin/env bash
# usage: scripts/new_episode.sh <ep>   -> projects/<ep>/ with cast.json, _head.py, _shots.py stub
set -euo pipefail
E=$1; D=projects/$E; mkdir -p $D/audio
cp scripts/cast.json $D/
sed "s#projects/<ep>#projects/$E#g" scripts/story_head.py > $D/_head.py
[ -f $D/_shots.py ] || cat > $D/_shots.py <<PY
# ==== $E: extra scenes/assets, then one S(...) per shot, cued on word indices from words.json
# look and motion: style/PREMIUM_SKILLSET.md. Copy patterns from projects/greekfire, projects/premiumtest, projects/motiontest
# D = PREMIUM("desert", "day")   # colour script: main colours ..., accent ...

story = {"audio": "audio/$E.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
PY
echo "created $D"
