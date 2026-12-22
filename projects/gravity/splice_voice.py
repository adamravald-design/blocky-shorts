"""Put Klerk's falling scream between "So I grabbed the cow." and "We landed in hay." (it becomes word 67, "AAAAAH!"), leave a gap for the WHUMP, and give "Ten seconds left." a longer breath. Run after voice.sh (INTRO=0)."""
import json, os, shutil, subprocess, sys, numpy as np, imageio_ffmpeg
D = "projects/gravity"; A = D + "/audio"; FF = imageio_ffmpeg.get_ffmpeg_exe(); SR = 48000; T = sys.argv[1] if len(sys.argv) > 1 else "A"
rd = lambda p: np.frombuffer(subprocess.run([FF, "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
W = json.load(open(D + "/words.json"))
if len(W["words"]) == 77: shutil.copy(A + "/narration.wav", A + "/klerk_only.wav"); shutil.copy(D + "/words.json", D + "/words_klerk.json")
v = rd(A + "/klerk_only.wav"); W = json.load(open(D + "/words_klerk.json")); w = [dict(x) for x in W["words"]]; f = int(0.008 * SR)
def cut(k):                                                                                 # the quietest 20 ms between word k and the next
    a, b = int((w[k]["end"] - 0.05) * SR), int((w[k + 1]["t"] + 0.02) * SR); n = int(0.02 * SR); c = [np.mean(v[i:i + n] ** 2) for i in range(a, max(a + 1, b - n), 240)]; return a + int(np.argmin(c)) * 240 + n // 2
g = rd(f"{A}/scream{T}.mp3"); on = np.where(np.abs(g) > 0.03)[0]; g = g[max(0, on[0] - 300):on[-1] + 1500]; k = int(0.22 * SR); g[-k:] *= np.linspace(1, 0, k)
rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2)); g = np.clip(g * rms(v) * 1.2 / rms(g), -0.95, 0.95)
GAPS = {31: 0.15, 56: 0.25, 70: 0.55}                                                       # longer breaths after: the old rope, "ten seconds left", the hay
LEAD, WHUMP = 0.12, 0.55; z = lambda s: np.zeros(int(s * SR), np.float32); parts = []; pos = 0; shift = 0.0; sh = {}
def piece(a, b):
    p = v[a:b].copy(); p[:f] *= np.linspace(0, 1, f) if a else 1; p[-f:] *= np.linspace(1, 0, f); return p
for k_ in sorted([*GAPS, 66]):
    c = cut(k_); parts.append(piece(pos, c)); pos = c
    if k_ == 66: s0 = c / SR + shift + LEAD; L = len(g) / SR; parts += [z(LEAD), g, z(WHUMP)]; shift += LEAD + L + WHUMP
    else: parts.append(z(GAPS[k_])); shift += GAPS[k_]
    sh[k_] = shift
parts.append(piece(pos, len(v))); out = np.concatenate(parts)
subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", A + "/narration.wav"], input=out.tobytes(), check=True)
for i, x in enumerate(w):
    d = max([0.0] + [q for k_, q in sh.items() if i > k_]); x["t"] = round(x["t"] + d, 3); x["end"] = round(x["end"] + d, 3)
w.insert(67, {**w[66], "w": "AAAAAH!", "t": round(s0 + 0.02, 3), "end": round(s0 + L - 0.1, 3)})
json.dump({**W, "speech_end": round(W["speech_end"] + shift, 3), "words": w}, open(D + "/words.json", "w"), indent=1)
print(f"scream {T} {s0:.2f}-{s0 + L:.2f} s, 'We' at {w[68]['t']:.2f}, speech ends {W['speech_end'] + shift:.2f} s, file {len(out) / SR:.2f} s")
