#!/usr/bin/env bash
# Re-render only some pieces of a finished cloud render and join them with the good pieces of that run (its pieces are kept for 1 day).
# usage: scripts/patch_render.sh <project> <old_run_id> <replace: old piece numbers, e.g. "0 1 2 19"> <ranges: frames that fill those pieces, in order> <out_dir>
# TRIM="18:65" keeps only the first 65 frames of old piece 18 (when a changed shot starts inside a good piece).
# The ranges must cover exactly the frames of the replaced pieces, and nothing else in the video may have changed.
set -euo pipefail
P=$1; OLD=$2; REP=" $3 "; RANGES=$4; OUT=$5; REPO=${REPO:-adamravald-design/blocky-shorts}
[ -z "$(git status --porcelain -- projects/$P src sfx public/audio/$P.wav)" ] && git diff --quiet origin/main -- projects/$P src sfx || { echo "commit and push first"; exit 1; }
T=$OUT/_patch; mkdir -p "$T/old" "$T/new"
before=$(gh api "repos/$REPO/actions/runs?per_page=1" --jq '.workflow_runs[0].id // 0')
gh api -X POST "repos/$REPO/actions/workflows/render.yml/dispatches" -f ref=main -f "inputs[project]=$P" -f "inputs[chunks]=20" -f "inputs[scale]=1" -f "inputs[ranges]=$RANGES"
R=$before; while [ "$R" = "$before" ]; do sleep 5; R=$(gh api "repos/$REPO/actions/runs?per_page=1" --jq '.workflow_runs[0].id'); done
echo "run $R: https://github.com/$REPO/actions/runs/$R"
get() { gh api "repos/$REPO/actions/runs/$1/artifacts?per_page=100" --jq '.artifacts[]|select(.name|startswith("chunk-"))|.name+" "+(.id|tostring)' | while read -r n id; do k=${n#chunk-}; [ "$2" = old ] && [[ "$REP" == *" $k "* ]] && continue; gh api "repos/$REPO/actions/artifacts/$id/zip" > "$T/x.zip"; unzip -o -q "$T/x.zip" -d "$T/$2"; done; }
get "$OLD" old
for t in ${TRIM:-}; do printf -v F "$T/old/chunk_%03d.mp4" "${t%%:*}"; TB=$(ffprobe -v error -select_streams v -show_entries stream=time_base -of csv=p=0 "$F")
  ffmpeg -y -v error -i "$F" -frames:v "${t#*:}" -c:v libx264 -preset slow -crf 10 -pix_fmt "$(ffprobe -v error -select_streams v -show_entries stream=pix_fmt -of csv=p=0 "$F")" -video_track_timescale "${TB#1/}" "$T/t.mp4"; mv "$T/t.mp4" "$F"; done
while :; do st=$(gh api "repos/$REPO/actions/runs/$R" --jq '.status+" "+(.conclusion//"")'); [ "${st%% *}" = completed ] && break; sleep 20; done
echo "$st"; [ "${st#* }" = success ] || exit 1
get "$R" new
python3 - "$T" "$3" "$RANGES" <<'PY'
import sys, glob, os, subprocess
T, rep, ranges = sys.argv[1], [int(x) for x in sys.argv[2].split()], [tuple(map(int, r.split("-"))) for r in sys.argv[3].split(",")]
n = lambda f: int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(","))
new = [(a, b, f"{T}/new/chunk_{k:03d}.mp4") for k, (a, b) in enumerate(ranges)]
for a, b, f in new: assert n(f) == b - a + 1, (f, n(f), a, b)
old = {int(os.path.basename(f)[6:9]): f for f in glob.glob(f"{T}/old/chunk_*.mp4")}
out, at, k = [], 0, 0
while k in old or k in rep:
    if k in old: out.append(old[k]); at += n(old[k]); k += 1; continue
    while k in rep: k += 1
    while new and new[0][0] == at: a, b, f = new.pop(0); out.append(f); at = b + 1
assert not new, ("ranges that fit nowhere", new)
open(f"{T}/list.txt", "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in out)); print(at, "frames in", len(out), "pieces")
PY
# one uniform encode, never a stream copy: pieces with different H.264 headers play in ffmpeg but freeze phone/browser players at the join
ffmpeg -y -v error -f concat -safe 0 -i "$T/list.txt" -fps_mode cfr -r 30 -c:v libx264 -preset medium -crf 15 -profile:v high -pix_fmt yuv420p -g 60 -video_track_timescale 15360 "$T/video.mp4"
ffmpeg -y -v error -i "$T/video.mp4" -i "public/audio/$P.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart "$OUT/$P.mp4"
ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames -of csv=p=0 "$OUT/$P.mp4"; echo "saved $OUT/$P.mp4"
