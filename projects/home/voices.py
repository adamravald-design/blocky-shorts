"""Klerk's take with the exact pauses of the story; "Is everybody home?" is said by the monster (its own recording, deeper, with the cold night around it).
Run after voice.sh, with klerk_only.wav + words_klerk.json in place. usage: voices.py [dante|moss]  -> audio/narration.wav + words.json"""
import sys
import json, subprocess, wave, numpy as np, imageio_ffmpeg
D = "projects/home"; A = D + "/audio"; FF = imageio_ffmpeg.get_ffmpeg_exe(); SR = 48000; f = int(0.008 * SR)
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

WHO = sys.argv[1] if len(sys.argv) > 1 else "dante"
# where each of the six lines stands in the two recordings: (take, from s, to s)
LINES = {"dante": [("1", 0.0, 2.35), ("2", 3.5, 6.75), ("2", 0.0, 2.2), ("1", 3.35, 6.35), ("2", 7.9, 9.95), ("1", 10.7, 12.0)],
         "moss": [("1", 0.05, 2.6), ("2", 3.75, 7.1), ("2", 0.05, 2.5), ("1", 4.15, 7.6), ("1", 8.5, 10.75), ("2", 11.35, 12.7)]}[WHO]
SPEED = (1.12, 1.25, 1.12, 1.2, 1.05, 1.0)
def monster(k, i, s, gain=1.0, pitch=0.80):
    """line k (0..5) over the words i..i+2: lower, a second voice an octave under it, a short cold echo; the last one is gentle"""
    t, a, b = LINES[k]; m = ff(["-ss", str(a), "-t", str(b - a), "-i", f"{A}/{WHO}{t}.mp3"], "highpass=f=55"); q = np.abs(m) > 0.03 * np.abs(m).max(); m = m[max(0, int(np.argmax(q)) - 900):len(m) - max(0, int(np.argmax(q[::-1])) - 3500)]
    soft = k == 5; p = 0.86 if soft else pitch; sh = lambda x, r, sp: filt(x, f"asetrate={int(SR * r)},aresample={SR},atempo={sp / r:.4f}")
    x = sh(m, p, SPEED[k]); y = sh(m, p * 0.62, SPEED[k]); n = max(len(x), len(y)); x, y = np.pad(x, (0, n - len(x))), np.pad(y, (0, n - len(y))); x = x / lvl(x) + (0.22 if soft else 0.5) * y / lvl(y); d = n / SR
    x = filt(np.pad(x / np.abs(x).max() * 0.7, (0, int(0.35 * SR))), "aecho=0.9:0.55:43|71|113:0.22|0.16|0.10,equalizer=f=2600:t=q:w=1:g=4,acompressor=threshold=-22dB:ratio=3:attack=5:release=120"); x = x * L / lvl(x) * gain
    b0 = N(); cut_ = [0.0, 0.18 * d, 0.62 * d, d]
    out.append(edge(x[:int((d + min(0.3, s)) * SR)])); nw.extend({**W[i + r], "t": round(b0 + cut_[r], 3), "end": round(b0 + cut_[r + 1], 3)} for r in range(3)); z(max(0.0, s - min(0.3, s)))
run((0, 7, 1.70), (8, 12, 0.35)); monster(0, 13, 0.60)
run((16, 20, 0.55), (21, 25, 0.70), (26, 35, 0.35), (36, 43, 0.80), (44, 53, 0.65), (54, 57, 0.75), (58, 67, 0.45)); monster(1, 68, 0.75)
run((71, 71, 0.22), (72, 75, 0.75), (76, 80, 0.40), (81, 85, 0.45), (86, 92, 0.65), (93, 98, 0.35), (99, 104, 0.40), (105, 112, 0.45), (113, 120, 0.75), (121, 129, 0.85),
    (130, 139, 0.45), (140, 146, 0.70), (147, 150, 0.65), (151, 152, 1.15), (153, 156, 1.35)); monster(2, 157, 0.60)
run((160, 164, 0.55), (165, 168, 0.85), (169, 174, 0.60), (175, 183, 0.80), (184, 186, 0.50)); monster(3, 187, 0.70)
run((190, 194, 0.65), (195, 197, 0.90), (198, 202, 1.20), (203, 209, 0.55), (210, 217, 0.60)); monster(4, 218, 0.75, 1.1)
run((221, 221, 0.20), (222, 223, 0.45), (224, 227, 1.10), (228, 234, 0.75), (235, 240, 0.45), (241, 244, 0.45), (245, 248, 1.05), (249, 253, 0.40), (254, 263, 0.40), (264, 267, 0.40), (268, 273, 0.85), (274, 277, 0.60), (278, 278, 0.80),
    (279, 280, 0.16), (281, 283, 0.55), (284, 287, 0.30), (288, 291, 0.35), (292, 294, 0.18), (295, 296, 0.55), (297, 306, 1.25), (307, 310, 0.65), (311, 326, 0.55), (327, 335, 0.40), (336, 339, 0.70), (340, 350, 0.50), (351, 355, 1.15),
    (356, 367, 0.55), (368, 373, 0.55), (374, 378, 0.55), (379, 383, 1.75), (384, 387, 1.35)); monster(5, 388, 0.65)
run((391, 394, 0.60), (395, 398, 0.60), (399, 399, 0.18), (400, 401, 0.60), (402, 411, 0.50), (412, 413, 1.05), (414, 414, 0.18), (415, 416, 0.40), (417, 417, 0.30), (418, 419, 0.80), (420, 425, 0.75), (426, 430, 0.0))
o = np.concatenate(out); o = np.clip(o, -0.98, 0.98); w = wave.open(A + "/narration.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype("<i2").tobytes()); w.close()
assert len(nw) == len(W); json.dump({"words": nw, "speech_end": round(nw[-1]["end"], 2)}, open(D + "/words.json", "w"))
print(round(N(), 2), "s;", " ".join(f"{x['w']}@{x['t']:.1f}" for x in nw if x["w"].rstrip('"')[-1] in ".?!"))
