"""Find legs that lie: an actor whose legs walk while he stays on the spot, or who slides along without moving his legs.
usage: .venv/bin/python scripts/motion_check.py projects/<ep>   (exit 1 on any error)"""
import sys, json, math
LEGS = {"walk": 2.2, "runLeaning": 2.6, "tiptoe": 0.8, "tiptoeCarry": 0.8, "hobble": 1.0}   # clip -> slowest believable speed, units a second
d = json.load(open(sys.argv[1] + "/final.json")); S = d["shots"]["shots"] if isinstance(d["shots"], dict) else d["shots"]; err = 0; t = 0
for s in S:
    n = s["frames"]
    for a in s.get("actors", []):
        P = sorted(a.get("path") or [], key=lambda p: p["f"]); C = sorted([c for c in a.get("clips", []) if "at" in c], key=lambda c: c["at"])
        def pos(f):
            if not P: return a.get("pos", [0, 0])[:2]
            if f <= P[0]["f"]: return P[0]["pos"]
            for p, q in zip(P, P[1:]):
                if f <= q["f"]: k = (f - p["f"]) / max(1, q["f"] - p["f"]); return [p["pos"][i] + (q["pos"][i] - p["pos"][i]) * k for i in (0, 1)]
            return P[-1]["pos"]
        legs = [None] * n
        for c in C:
            if c["clip"] in LEGS or c["clip"] in ("standStill", "tapeR", "tapeL", "gasp", "stance", "hammerHit"):
                for f in range(max(0, c["at"]), n): legs[f] = c["clip"] if c["clip"] in LEGS else None
        f = 0
        while f < n:
            g = f
            while g < n and legs[g] == legs[f]: g += 1
            if g - f >= 6:
                k = max(1, g - f - 1); v = sum(math.dist(pos(i), pos(i + 1)) for i in range(f, g - 1)) / k * 30
                if legs[f] and v < LEGS[legs[f]]: err += 1; print(f"ERROR {s['id']} {a['character']} frames {t+f}-{t+g-1}: {legs[f]} at {v:.1f} units/s, he runs on the spot")
                if not legs[f] and v > 0.5: err += 1; print(f"ERROR {s['id']} {a['character']} frames {t+f}-{t+g-1}: slides {v:.1f} units/s with still legs")
            f = g
    t += n
print(f"motion: {err} errors in {len(S)} shots"); sys.exit(err > 0)
