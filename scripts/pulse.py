"""Fast health check of a finished short, no target profile needed (from the BmPheKM-Jgc / freshstack teardown, 2026-12-21).

  .venv/bin/python scripts/pulse.py <video.mp4> [projects/<ep>/words.json]

Reports, with a PASS/FIX flag against the house targets:
  talk share      seconds of speech / seconds from first to last word        target >= 0.90 (reference ~0.99)
  pauses          gaps > 0.25 s between words, and the longest one           target <= 3, longest <= 0.35 s
  words/min       body narration                                             target 190-230
  cuts/min        hard cuts found by frame difference                        target >= 20 (a new visual every 1.5-3 s)
  dark seconds    seconds whose mean luma < 45 (0-255) - a dark opening kills the swipe-stop
  blown share     share of pixels >= 250 (clipped lights)                    target <= 2 %
  loudness        integrated LUFS and true peak                              target -14 LUFS, <= -1 dBTP
Prints one line per second (luma, motion, CUT) so dips are easy to spot."""
import sys, json, subprocess, re
import numpy as np, cv2, imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
src = sys.argv[1]; wj = sys.argv[2] if len(sys.argv) > 2 else None
W, H, FPS = 180, 320, 10
raw = subprocess.run([FF, "-v", "error", "-i", src, "-vf", f"fps={FPS},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
n = len(fr); dur = n / FPS
luma = fr.mean(axis=(1, 2)); blown = (fr >= 250).mean(axis=(1, 2))
diff = np.r_[0, np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))]
cuts = [i for i in range(1, n) if diff[i] > 28 and diff[i] > 3 * np.median(diff[max(1, i - 5):i + 6])]
cuts = [c for k, c in enumerate(cuts) if k == 0 or c - cuts[k - 1] >= 5]

rows, res = [], {}
def flag(name, ok, text): res[name] = ok; rows.append(f"{'PASS' if ok else 'FIX '}  {name:13s} {text}")

if wj:
    W_ = json.load(open(wj, encoding="utf-8"))["words"]
    body = [w for w in W_ if w.get("end") is not None]
    st = next((i for i, w in enumerate(body) if w["w"].lower().strip(".,!?") == "did"), 0)   # narration starts at "Did you know"
    b = body[st:]
    span = b[-1]["end"] - b[0]["t"]; spoken = sum(w["end"] - w["t"] for w in b)
    gaps = [(b[i + 1]["t"] - b[i]["end"], b[i]["w"]) for i in range(len(b) - 1)]
    big = sorted([g for g in gaps if g[0] > 0.25], reverse=True)
    flag("talk share", spoken / span >= 0.90, f"{spoken / span:.2f}")
    flag("pauses", len(big) <= 3 and (not big or big[0][0] <= 0.35), f"{len(big)} over 0.25 s" + (f", longest {big[0][0]:.2f} s after '{big[0][1]}'" if big else ""))
    wpm = len(b) / span * 60
    flag("words/min", 190 <= wpm <= 230, f"{wpm:.0f}")
cpm = len(cuts) / dur * 60
flag("cuts/min", cpm >= 20, f"{cpm:.0f} ({len(cuts)} cuts in {dur:.1f} s)")
sec = [luma[int(s * FPS):int((s + 1) * FPS)].mean() for s in range(int(dur))]
dark = [s for s, v in enumerate(sec) if v < 45]
flag("dark seconds", not [s for s in dark if s < 6] and len(dark) <= 3, f"{dark if dark else 'none'} (luma < 45)")
flag("blown share", blown.mean() <= 0.02, f"{blown.mean() * 100:.1f} % of pixels clipped (worst second {max(blown[int(s * FPS):int((s + 1) * FPS)].mean() for s in range(int(dur))) * 100:.1f} %)")
ln = subprocess.run([FF, "-hide_banner", "-i", src, "-af", "loudnorm=I=-14:TP=-1:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", ln, re.S)
if m:
    L = json.loads(m.group(0)); I, TP = float(L["input_i"]), float(L["input_tp"])
    flag("loudness", abs(I + 14) <= 1.5 and TP <= -0.8, f"{I:.1f} LUFS, true peak {TP:.1f} dBTP")

print(f"pulse {src}  ({dur:.1f} s)")
for s in range(int(dur)):
    a, z = int(s * FPS), int((s + 1) * FPS)
    c = [x for x in cuts if a <= x < z]
    print(f"  {s:3d}s luma {sec[s]:5.0f} {'#' * int(sec[s] / 8):32s} motion {diff[a:z].mean():5.1f} {'CUT' if c else ''}")
print("\n".join(rows))
print(f"score {sum(res.values())}/{len(res)}")
