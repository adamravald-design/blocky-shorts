"""Is every word louder than the sounds around it (300-4000 Hz)? usage: .venv/bin/python scripts/voice_clear.py <ep>; words under 3 dB are named"""
import numpy as np, subprocess, json, sys
e = sys.argv[1]; r = lambda p: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
m, v = r(f'public/audio/{e}.wav'), r(f'projects/{e}/audio/narration.wav'); n = min(len(m), len(v)); m, v = m[:n], v[:n]; f = np.fft.rfftfreq(n, 1 / 16000); b = (f > 300) & (f < 4000); B = lambda x: np.fft.irfft(np.fft.rfft(x) * b, n); mb, vb = B(m), B(v)
w = json.load(open(f'projects/{e}/words.json'))['words']; o = []
for a, c in zip(w, w[1:] + [{'t': n / 16000}]):
    i, j = int(a['t'] * 16000), int(min(c['t'], a['t'] + .35) * 16000); g = max(0, (mb[i:j] @ vb[i:j]) / (vb[i:j] @ vb[i:j] + 1e-12)); x = mb[i:j] - g * vb[i:j]; o.append((a['w'], round(10 * np.log10(g * g * (vb[i:j] @ vb[i:j]) / (x @ x + 1e-9) + 1e-9))))
print(' '.join(f'{a}:{b}' for a, b in o)); print('hard to hear:', [a for a, b in o if b < 3] or 'none')
