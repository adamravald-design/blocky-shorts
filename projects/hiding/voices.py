"""Klerk's take plus the giant's whisper ("there are two", words 151-153), a sharp loud second hiccup (word 121) and the scary pauses.
Run after voice.sh, with klerk_only.wav + words_klerk.json in place. usage: voices.py  -> audio/narration.wav + words.json"""
import json, subprocess, numpy as np, imageio_ffmpeg
D = "projects/hiding"; A = D + "/audio"; FF = imageio_ffmpeg.get_ffmpeg_exe(); SR = 48000; f = int(0.008 * SR)
def ff(inp, af, data=None): return np.frombuffer(subprocess.run([FF, "-v", "error", *inp, *(["-af", af] if af else []), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], input=data, capture_output=True, check=True).stdout, np.float32).copy()
rd = lambda n, af=None: ff(["-i", f"{A}/{n}.wav"], af)
filt = lambda m, af: ff(["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-"], af, m.astype(np.float32).tobytes())
lvl = lambda x: np.sqrt(np.mean(x[np.abs(x) > 0.05 * np.abs(x).max()] ** 2))
def edge(p): p = p.copy(); p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f); return p
v = rd("klerk_only"); W = json.load(open(D + "/words_klerk.json"))["words"]; L = lvl(v)
def cut(k):                                                       # quietest 20 ms between word k and k+1
    if k + 1 >= len(W): return len(v)
    a, b = int((W[k]["end"] - 0.05) * SR), int((W[k + 1]["t"] + 0.02) * SR); n = int(0.02 * SR); c = [np.mean(v[i:i + n] ** 2) for i in range(a, max(a + 1, b - n), 240)]; return a + int(np.argmin(c)) * 240 + n // 2
out, nw = [], []; N = lambda: sum(map(len, out)) / SR; z = lambda s: out.append(np.zeros(int(s * SR), np.float32))
def klerk(i, j, gain=1.0):
    a = cut(i - 1) if i else 0; b = cut(j); base = N() - a / SR; out.append(edge(v[a:b]) * gain)
    for k in range(i, j + 1): nw.append({**W[k], "t": round(W[k]["t"] + base, 3), "end": round(W[k]["end"] + base, 3)})
def other(m, words): b = N(); out.append(edge(m)); nw.extend({"w": t, "t": round(b + p, 3), "end": round(b + q, 3)} for t, p, q in words)

W[93]["t"] = round(W[93]["t"] + 0.45, 3)                           # the aligner started "It" in the silence before it
klerk(0, 54); z(0.25); klerk(55, 65); z(0.12); klerk(66, 72); z(0.12); klerk(73, 80); z(0.15); klerk(81, 92); z(0.10); klerk(93, 98); z(0.25); klerk(99, 107); z(0.68); klerk(108, 108); z(0.45); klerk(109, 118); z(0.55); klerk(119, 120); z(0.50)
h = rd("hicA", "atempo=1.12"); h = h[int(0.585 / 1.12 * SR):int(1.10 / 1.12 * SR)]; h = h * L * 1.45 / lvl(h); other(h, [("Hic.", 0.02, 0.40)]); z(1.05)
klerk(122, 126); z(0.08); klerk(127, 131); z(0.36); klerk(132, 132, 1.15); z(0.88); klerk(133, 138); z(0.28); klerk(139, 141); z(0.40); klerk(142, 150); z(0.35)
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
klerk(154, 155); z(0.10); klerk(156, 158)
o = np.concatenate(out); o = np.tanh(o / 0.95) * 0.95; subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", A + "/narration.wav"], input=o.astype(np.float32).tobytes(), check=True)
full = open(D + "/script.txt").read().split(); assert len(nw) == len(full) and all(p["t"] < q["t"] for p, q in zip(nw, nw[1:])), (len(nw), len(full))
for x, t in zip(nw, full): assert x["w"] == t, (x["w"], t)
json.dump({"speech_end": nw[-1]["end"], "words": nw}, open(D + "/words.json", "w"), indent=1); print(f"speech ends {nw[-1]['end']:.2f} s, file {len(o) / SR:.2f} s, peak {np.abs(o).max():.2f}")
