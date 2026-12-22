#!/usr/bin/env bash
# Replace any frames of a finished cloud render: only the given ranges are rendered again, the rest comes from the old run's pieces (kept 1 day).
# usage: scripts/patch_frames.sh <project> <old_run_id> <ranges, e.g. "124-127,128-131"> <out_dir>     LAST=907 ends the video after that frame
# Nothing outside the ranges may have changed. The sound is public/audio/<project>.wav as it is now.
set -euo pipefail
P=$1; OLD=$2; RANGES=$3; OUT=$4; REPO=${REPO:-adamravald-design/blocky-shorts}
[ -z "$(git status --porcelain -- projects/$P src sfx public/audio/$P.wav ":(exclude)projects/$P/collisions.json")" ] && git diff --quiet origin/main -- projects/$P src sfx public/audio/$P.wav ":(exclude)projects/$P/collisions.json" || { echo "commit and push first"; exit 1; }
T=$OUT/_frames; mkdir -p "$T/old" "$T/new"
before=$(gh api "repos/$REPO/actions/runs?per_page=1" --jq '.workflow_runs[0].id // 0')
gh api -X POST "repos/$REPO/actions/workflows/render.yml/dispatches" -f ref=main -f "inputs[project]=$P" -f "inputs[chunks]=20" -f "inputs[scale]=1" -f "inputs[ranges]=$RANGES"
R=$before; while [ "$R" = "$before" ]; do sleep 5; R=$(gh api "repos/$REPO/actions/runs?per_page=1" --jq '.workflow_runs[0].id'); done
echo "run $R: https://github.com/$REPO/actions/runs/$R"
get() { gh api "repos/$REPO/actions/runs/$1/artifacts?per_page=100" --jq '.artifacts[]|select(.name|startswith("chunk-"))|.name+" "+(.id|tostring)' | while read -r n id; do gh api "repos/$REPO/actions/artifacts/$id/zip" > "$T/x.zip"; unzip -o -q "$T/x.zip" -d "$T/$2"; done; }
get "$OLD" old
while :; do st=$(gh api "repos/$REPO/actions/runs/$R" --jq '.status+" "+(.conclusion//"")'); [ "${st%% *}" = completed ] && break; sleep 15; done
echo "$st"; [ "${st#* }" = success ] || exit 1
get "$R" new
python3 - "$T" "$RANGES" "${LAST:-}" <<'PY'
import sys, glob, subprocess
T, ranges, last = sys.argv[1], [tuple(map(int, r.split("-"))) for r in sys.argv[2].split(",")], sys.argv[3]
n = lambda f: int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(","))
src = []                                            # frame -> (file, frame inside it)
for f in sorted(glob.glob(f"{T}/old/chunk_*.mp4")): src += [(f, i) for i in range(n(f))]
for k, (a, b) in enumerate(ranges):
    f = f"{T}/new/chunk_{k:03d}.mp4"; assert n(f) == b - a + 1, (f, n(f), a, b); src[a:b + 1] = [(f, i) for i in range(b - a + 1)]
src = src[: int(last) + 1] if last else src; seg = []
for f, i in src:
    if seg and seg[-1][0] == f and seg[-1][2] == i: seg[-1][2] += 1
    else: seg.append([f, i, i + 1])
cmd = ["ffmpeg", "-y", "-v", "error"] + [x for s in seg for x in ("-i", s[0])]
fc = "".join(f"[{k}:v]trim=start_frame={a}:end_frame={b},setpts=N/30/TB,fps=30,setsar=1[v{k}];" for k, (_, a, b) in enumerate(seg)) + "".join(f"[v{k}]" for k in range(len(seg))) + f"concat=n={len(seg)}:v=1:a=0[v]"
subprocess.run(cmd + ["-filter_complex", fc, "-map", "[v]", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-profile:v", "high", "-pix_fmt", "yuv420p", "-g", "60", "-video_track_timescale", "15360", f"{T}/video.mp4"], check=True)
got = n(f"{T}/video.mp4"); assert got == len(src), (got, len(src)); print(got, "frames from", len(seg), "segments")
PY
ffmpeg -y -v error -i "$T/video.mp4" -i "public/audio/$P.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart "$OUT/$P.mp4"
ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames,duration -of csv=p=0 "$OUT/$P.mp4"; echo "saved $OUT/$P.mp4"
