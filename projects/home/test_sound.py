"""rough sound for the motion test (no voice): one sound per action. usage: .venv/bin/python projects/home/test_sound.py -> public/audio/home.wav"""
import subprocess, numpy as np, wave
SR = 48000; T = 223 / 30; out = np.zeros(int(T * SR) + 1)
def put(p, frame, db, dur=None, skip=0.0, fade=0.08):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").astype(float)[int(skip * SR):]
    x = x[:int(dur * SR)].copy() if dur else x.copy(); x *= 10 ** (db / 20) / (abs(x).max() + 1e-9); k = min(int(fade * SR), len(x)); x[-k:] *= np.linspace(1, 0, k); i = int(frame / 30 * SR); x = x[:len(out) - i]; out[i:i + len(x)] += x
put("sfx/klerk_scream.mp3", 0, -5, 1.25)
put("sfx/m_neck.wav", 14, -6, 0.85)
for f in (13, 28, 43): put("sfx/knock.wav", 40 + f, -3); put("sfx/thud.wav", 40 + f, -9)
put("sfx/m_neck.wav", 40 + 55, -12)
put("sfx/m_breath.wav", 130, -10, 2.0, fade=0.4)
put("sfx/m_jaw.wav", 130 + 56, -4)
out /= max(1, abs(out).max() / 0.92); w = wave.open("public/audio/home.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype("<i2").tobytes()); w.close(); print(round(len(out) / SR, 2), "s")
