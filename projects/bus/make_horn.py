"""The bus's small, shy horn, made from nothing but numbers. python projects/bus/make_horn.py <sfx folder>"""
import numpy as np, sys, wave
R=44100; out=np.zeros(int(1.5*R))
def toot(at,ln,vol):
    n=int((ln+.25)*R); t=np.arange(n)/R; env=np.clip(t/.07,0,1)**1.3*np.where(t<ln,1,np.exp(-(t-ln)/.06)); pit=1-.035*np.exp(-t/.05)+.004*np.sin(t*34)-.03*np.clip((t-ln)/.2,0,1); s=0
    for fr in(311.1,392.0):
        ph=2*np.pi*np.cumsum(fr*pit)/R
        for k in range(1,12): s=s+np.sin(k*ph+k*.7)*np.exp(-((k-2.2)/2.6)**2)*(1 if k%2 else .7)
    s=s*env*(1+.10*np.sin(2*np.pi*27*t)); s=np.convolve(s,np.hanning(23)/np.hanning(23).sum(),'same'); a=int(at*R); out[a:a+n]+=vol*s
toot(.02,.16,.8); toot(.30,.42,1.0)
wet=out.copy()
for d,g in((.11,.22),(.19,.15),(.31,.10),(.43,.06)): k=int(d*R); wet[k:]+=g*out[:-k]                 # the valley answers
wet*=.7/np.abs(wet).max(); w=wave.open(sys.argv[1]+'/bus_toot.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((wet*32767).astype('<i2').tobytes()); w.close()
