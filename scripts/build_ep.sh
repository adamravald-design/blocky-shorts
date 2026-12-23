set -o pipefail   # a crash in _shots.py must stop the build, not reuse the old story.json
cd "$(dirname "$0")/.."; e=$1; S=${STILLS:-/tmp/blocky}; mkdir -p $S
sed "s#projects/<ep>#projects/$e#g" scripts/story_head.py > projects/$e/_head.py; cat projects/$e/_head.py <(echo) projects/$e/_shots.py > projects/$e/make_story.py
.venv/bin/python projects/$e/make_story.py 2>&1 | tail -4 || exit 1
npx tsx scripts/build-video.ts projects/$e 2>&1 | tail -4
python3 -c "
import json
for n in('final','story'):
    p='projects/$e/%s.json'%n; json.dump(json.load(open(p)),open(p,'w'),separators=(',',':'))
d=json.load(open('projects/$e/final.json')); t=0
for s in d['shots']['shots']: print(s['id'],t,s['frames'],end=' | '); t+=s['frames']
"
cp projects/$e/final.json $S/$e.json
[ -n "$2" ] || npx remotion bundle src/index.ts --out-dir=$S/bundle --log=error 2>&1 | tail -2
