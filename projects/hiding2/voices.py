"""Klerk's take plus the giant's whisper ("there are two", words 113-115), a sharp loud last hiccup (word 83) and the scary pauses.
Run after voice.sh, with klerk_only.wav + words_klerk.json in place. usage: voices.py  -> audio/narration.wav + words.json"""
import json, subprocess, numpy as np, imageio_ffmpeg
D = "projects/hiding2"; A = D + "/audio"; FF = imageio_ffmpeg.get_ffmpeg_exe(); SR = 48000; f = int(0.008 * SR)
def ff(inp, af, data=None): return np.frombuffer(subprocess.run([FF, "-v", "error", *inp, *(["-af", af] if af else []), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], input=data, capture_output=True, check=True).stdout, np.float32).copy()
rd = lambda n, af=None: ff(["-i", f"{A}/{n}.wav"], af)
filt = lambda m, af: ff(["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-"], af, m.astype(np.float32).tobytes())
lvl = lambda x: np.sqrt(np.mean(x[np.abs(x) > 0.05 * np.abs(x).max()] ** 2))
def edge(p): p = p.copy(); p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f); return p
v = rd("klerk_only"); W = json.load(open(D + "/words_klerk.json"))["words"]; L = lvl(v)
W[81].update(t=26.60, end=26.86); W[82].update(t=26.87, end=27.24)   # the aligner put "And" into the silence before it: the smile came 0.2 s early
def cut(k):                                                       # quietest 20 ms between word k and k+1
    if k + 1 >= len(W): return len(v)
    a, b = int((W[k]["end"] - 0.05) * SR), int((W[k + 1]["t"] + 0.02) * SR); n = int(0.02 * SR); c = [np.mean(v[i:i + n] ** 2) for i in range(a, max(a + 1, b - n), 240)]; return a + int(np.argmin(c)) * 240 + n // 2
out, nw = [], []; N = lambda: sum(map(len, out)) / SR; z = lambda s: out.append(np.zeros(int(s * SR), np.float32))
def klerk(i, j, gain=1.0):
    a = cut(i - 1) if i else 0; b = cut(j); base = N() - a / SR; out.append(edge(v[a:b]) * gain)
    for k in range(i, j + 1): nw.append({**W[k], "t": round(W[k]["t"] + base, 3), "end": round(W[k]["end"] + base, 3)})
def other(m, words): b = N(); out.append(edge(m)); nw.extend({"w": t, "t": round(b + p, 3), "end": round(b + q, 3)} for t, p, q in words)

_n = int(0.005 * SR); _db = 20 * np.log10(np.sqrt((v[:len(v) // _n * _n].reshape(-1, _n) ** 2).mean(axis=1)) + 1e-9); QUIET = _db < -46
def hush(k):
    """the silent stretch between word k and k+1, in samples (k = -1: before the first word)"""
    if k < 0: return 0, int(np.argmax(~QUIET)) * _n
    if k + 1 >= len(W): e = len(QUIET) - int(np.argmax(~QUIET[::-1])); return e * _n, len(v)
    lo, hi = int((W[k]["t"] + W[k]["end"]) / 2 * SR) // _n, int((W[k + 1]["t"] + W[k + 1]["end"]) / 2 * SR) // _n; best, st = (0, 0), None
    for q in range(lo, hi + 1):
        if q < hi and QUIET[q]: st = q if st is None else st
        elif st is not None: best = max(best, (q - st, st)); st = None
    if best[0] < 3: c = cut(k); return c, c
    return best[1] * _n, (best[1] + best[0]) * _n
def run(*parts):
    """(first word, last word, silence after it, gain): the silence is the WHOLE pause that is heard, what the voice left there is taken off"""
    for i, j, s, *g in parts:
        a, b = hush(i - 1)[1], hush(j)[0]; a, b = max(0, a - int(0.02 * SR)), min(len(v), b + int(0.05 * SR)); base = N() - a / SR; out.append(edge(v[a:b]) * (g[0] if g else 1.0))
        for k in range(i, j + 1): t = max(a, hush(k - 1)[1] if k == i or W[k]["end"] - W[k]["t"] > 0.4 else W[k]["t"] * SR) / SR; nw.append({**W[k], "t": round(t + base, 3), "end": round(min(W[k]["end"], b / SR) + base, 3)})
        z(max(0.0, s - 0.07))
def hiccup(k, pause, loud=1.45):
    """one real hiccup and nothing else (owner, 2026-12-24: hiccup + the spoken word "hic" sounds double). The takes hold both: the gasp, then the word 0.36 s later; only the gasp is kept"""
    if k is None: h = rd("hicA", "atempo=1.06")[:int(0.215 * SR)]
    else: a = hush(k - 1)[1]; h = v[max(0, a - int(0.01 * SR)):a + int(0.17 * SR)]
    h = edge(h * L * loud / lvl(h)); other(np.clip(h, -0.98, 0.98), [("Hic.", 0.02, 0.2)]); z(pause)
run((0, 6, 0.12), (7, 11, 0.50), (12, 16, 0.12), (17, 23, 0.25), (24, 27, 0.16), (28, 31, 0.32), (32, 36, 0.60), (37, 41, 0.32), (42, 47, 0.14))
hiccup(48, 1.12)
run((49, 51, 0.30), (52, 55, 0.14))
hiccup(56, 0.86)
run((57, 61, 0.74), (62, 71, 0.25), (72, 73, 0.66), (74, 74, 0.92), (75, 80, 0.62), (81, 82, 0.50))
hiccup(None, 1.18, 1.75)
run((84, 93, 0.36), (94, 94, 1.04, 1.15), (95, 100, 0.45), (101, 103, 0.42), (104, 106, 0.82), (107, 112, 0.28))
P = 0.86                                                          # the giant: slowed, a much lower double underneath, a short cave echo
g = rd("giantA"); seg = [(0.24, 0.80), (1.14, 1.62), (2.08, 2.72)]; gap = [0.13, 0.20]; parts, sp, t = [], [], 0.0
for n, (a, b) in enumerate(seg):
    p = edge(g[int(a * SR):int(b * SR)]); parts.append(p); sp.append((t, t + (b - a) - 0.06)); t += b - a
    if n < 2: parts.append(np.zeros(int(gap[n] * SR), np.float32)); t += gap[n]
g = np.concatenate(parts); hi = filt(g, f"asetrate={int(SR * P)},aresample={SR}"); lo = filt(g, f"asetrate={int(SR * P * 0.7)},aresample={SR},atempo={1 / 0.7:.4f},lowpass=f=420")
m = np.zeros(max(len(hi), len(lo)) + int(0.4 * SR), np.float32); m[:len(hi)] += hi; m[:len(lo)] += 0.6 * lo
for d, k in ((0.061, 0.22), (0.113, 0.14), (0.19, 0.09)): s = int(d * SR); m[s:] += k * m[:-s]
m *= L * 1.2 / lvl(m); q = int(0.3 * SR); m[-q:] *= np.linspace(1, 0, q)
other(m, [(w, a / P, b / P) for w, (a, b) in zip(("there", "are", "two."), sp)]); z(0.25)
run((116, 117, 0.14), (118, 120, 0.0))
o = np.concatenate(out); o = np.tanh(o / 0.95) * 0.95; subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", A + "/narration.wav"], input=o.astype(np.float32).tobytes(), check=True)
full = open(D + "/script.txt").read().split(); assert len(nw) == len(full) and all(p["t"] < q["t"] for p, q in zip(nw, nw[1:])), (len(nw), len(full))
for x, t in zip(nw, full): assert x["w"] == t, (x["w"], t)
json.dump({"speech_end": nw[-1]["end"], "words": nw}, open(D + "/words.json", "w"), indent=1); print(f"speech ends {nw[-1]['end']:.2f} s, file {len(o) / SR:.2f} s, peak {np.abs(o).max():.2f}")
