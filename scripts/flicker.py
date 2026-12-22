"""Find one-frame glitches in a finished video: something that vanishes or pops for a single frame.
usage: .venv/bin/python scripts/flicker.py <video.mp4>   (exit 1 when any frame is suspicious)
A glitch frame differs from BOTH neighbours in some block of the picture, while the neighbours agree with each other there."""
import sys, subprocess, shutil, numpy as np
W, H, B = 90, 160, 10
FF = shutil.which("ffmpeg") or "ffmpeg"
raw = subprocess.run([FF, "-v", "error", "-i", sys.argv[1], "-vf", f"scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.float32)
blk = lambda d: np.abs(d).mean(axis=-1).reshape(H // B, B, W // B, B).mean(axis=(1, 3))
bad = []
for n in range(1, len(v) - 1):
    a, b, c = blk(v[n] - v[n - 1]), blk(v[n] - v[n + 1]), blk(v[n + 1] - v[n - 1])
    k = (np.minimum(a, b) > 14) & (np.minimum(a, b) > 2.2 * c)
    if k.sum() >= 5: bad.append((int(k.sum()), n))
print(f"{len(v)} frames checked, {len(bad)} suspicious: " + ", ".join(f"f{n} ({k} blocks)" for k, n in bad))
sys.exit(1 if bad else 0)
