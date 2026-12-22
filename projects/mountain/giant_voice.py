"""Swap Klerk's "Is that bacon?" (words 76-78) for the giant's own whisper: slowed, an octave-ish lower double under it, a short cave echo. Run after voice.sh (INTRO=0)."""
import json, subprocess, sys, numpy as np, imageio_ffmpeg
D = "projects/mountain"; A = D + "/audio"; FF = imageio_ffmpeg.get_ffmpeg_exe(); SR = 48000; T = sys.argv[1] if len(sys.argv) > 1 else "A"
def rd(p, af=None): return np.frombuffer(subprocess.run([FF, "-v", "error", "-i", p, *(["-af", af] if af else []), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
import os, shutil
if not os.path.exists(A + "/klerk_only.wav"): shutil.copy(A + "/narration.wav", A + "/klerk_only.wav"); shutil.copy(D + "/words.json", D + "/words_klerk.json")
v = rd(A + "/klerk_only.wav"); W = json.load(open(D + "/words_klerk.json")); w = W["words"]
P = 0.86; base = f"asetrate={int(SR * P)},aresample={SR}"
g = rd(f"{A}/giant{T}.mp3", f"aresample={SR},{base}"); sub = rd(f"{A}/giant{T}.mp3", f"aresample={SR},asetrate={int(SR * P * 0.7)},aresample={SR},atempo={1 / 0.7:.4f},lowpass=f=420")
n = max(len(g), len(sub)) + int(0.35 * SR); m = np.zeros(n, np.float32); m[:len(g)] += g; m[:len(sub)] += 0.55 * sub[:n]
for d, k in ((0.061, 0.22), (0.113, 0.14), (0.19, 0.09)): s = int(d * SR); m[s:] += k * m[:-s]
rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2)); m *= rms(v) * 1.15 / rms(m); m = np.clip(m, -0.95, 0.95)
cut0 = int((w[75]["end"] + 0.10) * SR); cut1 = int((w[79]["t"] - 0.03) * SR); f = int(0.008 * SR); a, b = v[:cut0].copy(), v[cut1:].copy(); a[-f:] *= np.linspace(1, 0, f); b[:f] *= np.linspace(0, 1, f)
fade = int(0.3 * SR); m[-fade:] *= np.linspace(1, 0, fade); lead = int(0.10 * SR); out = np.concatenate([a, np.zeros(lead, np.float32), m[:-int(0.12 * SR)], b])
subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", A + "/narration.wav"], input=out.tobytes(), check=True)
t0 = (cut0 + lead) / SR; sh = (cut0 + lead + len(m) - int(0.12 * SR) - cut1) / SR
spans = {"A": [(0.08, 0.32), (0.48, 0.92), (1.2, 1.92)], "B": [(0.08, 0.32), (0.48, 0.92), (1.2, 1.92)], "C": [(0.08, 0.32), (0.48, 0.88), (1.12, 2.0)]}[T]
nw = [dict(x) for x in w]
for i, (p, q) in zip((76, 77, 78), spans): nw[i]["t"], nw[i]["end"] = round(t0 + p / P, 3), round(t0 + q / P, 3)
for i in range(79, len(nw)): nw[i]["t"] = round(nw[i]["t"] + sh, 3); nw[i]["end"] = round(nw[i]["end"] + sh, 3)
json.dump({"speech_end": round(W["speech_end"] + sh, 3), "words": nw}, open(D + "/words.json", "w"), indent=1)
print(f"giant {T} at {t0:.2f}-{nw[78]['end']:.2f} s, speech ends {W['speech_end'] + sh:.2f} s")
