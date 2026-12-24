"""Can a viewer keep up? Checks cuts, popups and signs against the narration.
usage: .venv/bin/python scripts/pace.py projects/<ep>     (exit 1 on any error; PACE=warn only reports)
Owner, 2026-12-22, on the mountain video: "the signs and popups come so fast noone has time to read it and scenes change before narrator says it"."""
import json, os, sys

FPS, MIN_SHOT, MIN_HIT, MAX_HITS, MIN_MEAN, MAX_POPUPS, HOLD = 30, 1.6, 0.9, 2, 2.0, 4, 0.25
SMALL = {"z", "zz", "zzz", "klerk"}
read_time = lambda text: max(1.4, 0.8 + 0.3 * len(text.split()))   # find it, then read it: 1 word 1.4 s, 3 words 1.7 s, 6 words 2.6 s


def texts(o):
    """every piece of writing built into the world of a shot"""
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("text", "lines") and isinstance(v, (str, list)): yield from [v] if isinstance(v, str) else [t for t in v if isinstance(t, str)]
            else: yield from texts(v)
    elif isinstance(o, list):
        for v in o: yield from texts(v)


def check(shots, words, callouts, hook=None, match_cuts=()):
    errors, hits, at, rows = [], [], 0, []
    for k, s in enumerate(shots):
        a, b = at / FPS, (at + s["frames"]) / FPS; at += s["frames"]; rows.append((s["id"], a, b)); last = k == len(shots) - 1
        said = [w for w in words if a - 0.02 <= w["t"] < b - 0.02]
        if b - a < MIN_SHOT - 0.01 and not last: hits.append((s["id"], b - a))
        if not said or last: continue
        end = said[-1]
        if s["id"] in match_cuts: pass                              # a deliberate cut on a movement (thrown here, flying there), inside one sentence
        elif not end["w"].rstrip("\"'”’)").endswith((".", "!", "?", ",", ":", ";", "…", "-", "—")): errors.append(f"{s['id']}: cuts in the middle of a sentence, after \"{end['w']}\"")
        elif b - end["end"] < HOLD - 0.05: errors.append(f"{s['id']}: cuts {b - end['end']:.2f} s after \"{end['w']}\" (hold the picture {HOLD} s)")
        sign = max(texts([v for v in s.get("vfx", [])]), key=lambda t: len(t.split()), default="")
        if sign and not sign.isdigit() and sign.lower() not in SMALL and b - a < read_time(sign) - 0.05: errors.append(f"{s['id']}: the sign \"{sign}\" needs {read_time(sign):.1f} s, the shot is {b - a:.1f} s")
    short = [h for h in hits if h[1] < MIN_HIT]
    errors += [f"{i}: {d:.2f} s is too short for any shot (at least {MIN_HIT} s)" for i, d in short]
    if len(hits) > MAX_HITS: errors.append(f"{len(hits)} shots under {MIN_SHOT} s, at most {MAX_HITS} quick hits per video: " + ", ".join(f"{i} {d:.1f}" for i, d in hits))
    mean = at / FPS / max(1, len(shots))
    if mean < MIN_MEAN: errors.append(f"mean shot {mean:.2f} s, at least {MIN_MEAN} s: use fewer shots")
    if len(callouts) > MAX_POPUPS: errors.append(f"{len(callouts)} popups, at most {MAX_POPUPS}")
    seen = [(c["text"] + " " + (c.get("sub") or ""), c["f"] / FPS, c["until"] / FPS) for c in callouts] + ([(hook["text"], 0, hook["until"] / FPS)] if hook else [])
    for t, a, b in seen:
        if b - a < read_time(t) - 0.05: errors.append(f"popup \"{t.strip()}\": {b - a:.2f} s on screen, needs {read_time(t):.1f} s")
    for (t, a, b), (t2, a2, b2) in zip(seen, seen[1:]):
        if a < b2 and a2 < b: errors.append(f"popups \"{t.strip()}\" and \"{t2.strip()}\" are up at the same time")
    return errors, mean


if __name__ == "__main__":
    d = sys.argv[1]; f = json.load(open(f"{d}/final.json")); words = json.load(open(f"{d}/words.json"))["words"]; shots = f["shots"]["shots"]
    errors, mean = check(shots, words, f.get("callouts", []), f.get("hook"), json.load(open(f"{d}/pace.json")).get("match_cuts", []) if os.path.exists(f"{d}/pace.json") else ())
    for e in errors: print("  PACE", e)
    print(f"pace: {len(errors)} errors, {len(shots)} shots, mean {mean:.2f} s, {len(f.get('callouts', []))} popups")
    if errors and os.environ.get("PACE") != "warn": print("slow it down before rendering: fewer shots, fewer popups, or more breath in the voice (old episodes: PACE=warn)"); sys.exit(1)
