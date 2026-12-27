"""Is the story told as fast as the winners tell theirs? (style/STORYTELLING.md: 29 hits 4.2 words a second, slowest 3.25; ours were 2.7-3.2)
usage: .venv/bin/python scripts/told_fast.py projects/<ep>|<words.json> [low high]     (exit 1 if the pace is outside 3.3-3.8)"""
import json, os, sys
p = sys.argv[1]; p = os.path.join(p, "words.json") if os.path.isdir(p) else p; lo, hi = (float(x) for x in sys.argv[2:4]) if len(sys.argv) > 3 else (3.3, 3.8)
W = json.load(open(p))["words"]; T = W[-1]["end"] - W[0]["t"]; v = len(W) / T; bad = not lo <= v <= hi
print(f"{len(W)} words in {T:.1f} s = {v:.2f} words a second (goal {lo}-{hi}): " + ("too slow" if v < lo else "too fast" if v > hi else "right"))
if v < lo: print(f"  at {(lo + hi) / 2:.2f} it would last {len(W) / ((lo + hi) / 2):.0f} s: join sentences, shorten pauses, only then speed up the voice")
gaps = sorted(((b["t"] - a["end"], a["w"], a["end"]) for a, b in zip(W, W[1:])), reverse=True)[:5]
print("  longest pauses (keep them only before a hit): " + ", ".join(f"{g:.2f} s after \"{w}\" at {t:.0f} s" for g, w, t in gaps))
win = [(sum(a["t"] <= w["t"] < a["t"] + 10 for w in W) / 10, a["t"]) for a in W if a["t"] + 10 <= W[-1]["end"]]
if win: s, t = min(win); print(f"  slowest ten seconds: {s:.1f} words a second, from {t:.0f} s")
sys.exit(bad)
