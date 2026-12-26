"""Cuts the recordings of the episode "home" into the clips the mix uses (sfx/h*.wav). usage: .venv/bin/python scripts/sfx_home.py"""
import subprocess, wave, numpy as np
SR = 32000
CUTS = {  # name: (file, from s, seconds, fade out s, extra filter)
    "hx_knock": ("h_knock3", 0.46, 0.38, 0.12, "asetrate=26000,aresample=32000,bass=g=5:f=110"), "hx_hello": ("h_hello", 0.55, 2.5, 0.5, "acompressor=threshold=-24dB:ratio=3"), "hx_step": ("h_steps", 0.55, 0.75, 0.25, "bass=g=5:f=90"),
    "hx_handle": ("h_handle", 0.95, 1.5, 0.2, "acompressor=threshold=-30dB:ratio=6:attack=3:release=90"), "hx_door": ("h_door", 0.5, 2.2, 0.5, "anull"), "hx_plate": ("h_plate", 0.66, 0.9, 0.3, "anull"),
    "hx_lights": ("h_lights", 0.42, 1.7, 0.4, "acompressor=threshold=-24dB:ratio=3"), "hx_paper": ("h_paper", 0.45, 2.2, 0.6, "anull"), "hx_parrot": ("h_parrot", 1.18, 0.5, 0.15, "anull"), "hx_purr": ("h_purr", 0.9, 12.6, 0.0, "acompressor=threshold=-28dB:ratio=3"),
    "hx_laugh": ("h_laugh", 0.45, 3.6, 0.8, "anull"), "hx_sled": ("h_sled", 4.0, 2.6, 0.2, "anull"), "hx_wind": ("h_wind", 0.5, 28.0, 0.0, "anull")}
for n, (f, a, d, k, fl) in CUTS.items():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(d), "-i", f"sfx/{f}.mp3", "-ac", "1", "-ar", str(SR), "-af", fl, "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").copy()
    if k: q = int(k * SR); x[-q:] *= np.linspace(1, 0, q); p = int(0.003 * SR); x[:p] *= np.linspace(0, 1, p)
    x *= 0.9 / abs(x).max(); w = wave.open(f"sfx/{n}.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes()); w.close()
    print(n, round(len(x) / SR, 2), "s, loudest at", round(int(abs(x).argmax()) / SR, 2), "rms", round(20 * float(np.log10(np.sqrt((x ** 2).mean()))), 1))
