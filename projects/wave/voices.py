"""Klerk's take with the exact pauses of the story; the Mayor (183-185) is the same voice lower, the kid (226-231) higher.
Run after voice.sh, with klerk_only.wav + words_klerk.json in place. usage: voices.py  -> audio/narration.wav + words.json"""
import json, subprocess, wave, numpy as np, imageio_ffmpeg
D = "projects/wave"; A = D + "/audio"; FF = imageio_ffmpeg.get_ffmpeg_exe(); SR = 48000; f = int(0.008 * SR)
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
def as_other(i, j, s, pitch, gain=1.0):
    """words i..j in another character's voice: pitch moved, same speed"""
    a, b = hush(i - 1)[1], hush(j)[0]; a, b = max(0, a - int(0.02 * SR)), min(len(v), b + int(0.05 * SR)); base = N() - a / SR
    m = filt(v[a:b], f"asetrate={int(SR * pitch)},aresample={SR},atempo={1 / pitch:.4f}"); m = np.pad(m, (0, max(0, b - a - len(m))))[:b - a]; out.append(edge(m * lvl(v[a:b]) / lvl(m) * gain))
    for k in range(i, j + 1): nw.append({**W[k], "t": round(max(a / SR, W[k]["t"]) + base, 3), "end": round(min(W[k]["end"], b / SR) + base, 3)})
    z(max(0.0, s - 0.07))
run((0, 9, 0.60), (10, 18, 0.50), (19, 28, 0.62), (29, 35, 0.28), (36, 40, 0.40), (41, 45, 0.78), (46, 48, 0.60), (49, 55, 0.35), (56, 61, 0.45), (62, 64, 0.18), (65, 71, 0.32), (72, 76, 0.62), (77, 82, 0.42),
    (83, 83, 0.45), (84, 87, 0.30), (88, 88, 1.00, 1.2), (89, 92, 0.75), (93, 93, 0.25), (94, 95, 0.75), (96, 98, 0.14), (99, 100, 0.42), (101, 103, 0.14), (104, 105, 0.45), (106, 107, 0.42), (108, 111, 0.22), (112, 113, 0.55),
    (114, 119, 0.85), (120, 125, 0.76), (126, 127, 0.32), (128, 139, 0.55), (140, 143, 0.34), (144, 149, 0.42), (150, 155, 0.28), (156, 156, 0.36), (157, 158, 0.80), (159, 167, 0.42), (168, 174, 0.95),
    (175, 176, 0.40), (177, 178, 0.30), (179, 179, 0.75, 1.2), (180, 182, 0.42))
as_other(183, 185, 0.42, 0.80, 1.1)
run((186, 188, 0.35), (189, 191, 0.55), (192, 197, 0.75), (198, 198, 1.45, 1.1), (199, 205, 0.55), (206, 207, 1.15), (208, 208, 0.35), (209, 209, 0.95, 1.5), (210, 214, 0.16), (215, 219, 0.85), (220, 225, 0.85))
as_other(226, 231, 0.75, 1.16)
run((232, 233, 0.0))
for k, d in ((144, 0.14), (189, 0.08), (209, 0.10)): nw[k]["t"] = round(nw[k]["t"] + d, 3)   # the aligner put these labels before the sound (measured)
o = np.concatenate(out); o = np.clip(o, -0.98, 0.98); w = wave.open(A + "/narration.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype("<i2").tobytes()); w.close()
assert len(nw) == len(W); json.dump({"words": nw, "speech_end": round(nw[-1]["end"], 2)}, open(D + "/words.json", "w"))
print(round(N(), 2), "s;", " ".join(f"{x['w']}@{x['t']:.1f}" for x in nw if x["w"][-1] in ".?!"))
