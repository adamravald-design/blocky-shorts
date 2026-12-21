#!/usr/bin/env bash
# usage: scripts/master.sh <in.wav> <out.wav>   two-pass loudness master to -14 LUFS / -1.5 dBTP (YouTube's playback level;
# quake measured -12.5 LUFS with a 0.0 dBTP peak = clipping risk after re-encode). Linear gain + true-peak limiting, no EQ.
set -euo pipefail
FF=$(.venv/bin/python -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
J=$($FF -hide_banner -i "$1" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | .venv/bin/python -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
$FF -y -loglevel error -i "$1" -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" -ar 48000 "$2"
echo "mastered: $(g input_i) LUFS -> -14, peak $(g input_tp) dBTP -> <= -1.5"
