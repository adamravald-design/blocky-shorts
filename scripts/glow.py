#!/usr/bin/env python3
"""Finds light flashes in a finished video: a hand, fur or a snowflake that passes too close to a hidden lamp.
usage: glow.py <project> <video.mp4>   Looks at every frame (small), prints the biggest sudden bright patches per shot.
Look at every spike above ~120 yourself: moving camera, lit windows and paper can be fine, a glowing hand is not."""
import json, subprocess, sys, numpy as np
P, V = sys.argv[1:3]; W, H = 108, 192; sh = json.load(open(f"projects/{P}/final.json"))["shots"]["shots"]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", V, "-vf", f"scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).max(3); want = sum(s["frames"] for s in sh); assert len(v) == want, (len(v), want)
cap = np.zeros((H, W), bool); cap[108:146] = True   # the captions change all the time
R, at = [], 0
for s in sh:
    n = s["frames"]; hot = ((v[at:at + n] > 215) & ~cap).sum((1, 2)); near = np.array([np.median(hot[max(0, k - 7):k + 8]) for k in range(n)]); sp = hot - near; k = int(sp.argmax()); R.append((int(sp[k]), s["id"], at + k, int(np.median(hot)))); at += n
for r in sorted(R, reverse=True)[:15]: print("spike %4d  %-16s frame %d   usual %d" % r)
