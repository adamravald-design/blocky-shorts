"""Cuts the wave episode's recordings into the clips the mix uses (sfx/w_*.wav). usage: .venv/bin/python scripts/sfx_wave.py"""
import subprocess, wave, numpy as np
SR = 32000
CUTS = {  # name: (file, from s, seconds, fade out s)
    "w_roar": ("wave_roar", 0.0, 30.0, 0.0), "w_street": ("wave_street", 4.47, 3.0, 0.5), "w_statue": ("wave_statue", 0.44, 2.4, 0.5), "w_meet": ("wave_meet", 2.22, 1.95, 0.9),
    "w_scream": ("klerk_scream", 0.0, 1.9, 0.15), "w_yell": ("klerk_scream", 5.0, 0.95, 0.15), "w_crowd": ("wave_crowd", 4.0, 2.4, 0.4), "w_crowd2": ("wave_crowd", 9.0, 2.4, 0.4),
    "w_ripple": ("wave_tub", 0.22, 1.3, 0.3), "w_plip": ("wave_tub", 2.08, 0.7, 0.2), "w_bell": ("wave_bell", 0.34, 2.6, 0.6), "w_beach": ("wave_beach", 0.0, 12.0, 0.0), "w_push": ("creak.wav", 0.0, 1.05, 0.3)}
DENSE = {"w_street", "w_statue", "w_meet", "w_scream", "w_yell"}      # the big moments: evened out so they stay loud after their first peak
for n, (f, a, d, k) in CUTS.items():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"sfx/{f}" if "." in f else f"sfx/{f}.mp3", *(["-af", "acompressor=threshold=-26dB:ratio=5:attack=4:release=140"] if n in DENSE else []), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").copy()[int(a * SR):int((a + d) * SR)]
    if k: q = int(k * SR); x[-q:] *= np.linspace(1, 0, q); p = int(0.003 * SR); x[:p] *= np.linspace(0, 1, p)
    x *= 0.9 / abs(x).max(); w = wave.open(f"sfx/{n}.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes()); w.close()
    print(n, round(len(x) / SR, 2), "s, loudest at", round(int(abs(x).argmax()) / SR, 2))
