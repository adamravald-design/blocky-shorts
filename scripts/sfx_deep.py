"""Two sounds made from nothing for "How Deep Can You Go?": a whale that calls far away in the dark, and the light that dies."""
import numpy as np, wave
R=48000; rng=np.random.default_rng(4)
def wr(p,x): x=x/np.abs(x).max()*.8; w=wave.open(p,'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
def room(x,s=2.2,wet=.55): n=int(s*R); t=np.arange(n)/R; h=rng.normal(0,1,n)*np.exp(-t*3.2); k=np.exp(-np.arange(400)/60.); h=np.convolve(h,k/k.sum(),'same'); N=len(x)+n; y=np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(h,N),N); y=y/np.abs(y).max()*np.abs(x).max(); return np.r_[x,np.zeros(n)]*(1-wet)+y*wet
def call(d,keys,vib=5.0):
    t=np.arange(int(d*R))/R; f=np.interp(t/d,[k[0] for k in keys],[k[1] for k in keys]); f=np.convolve(np.pad(f,4000,'edge'),np.ones(8001)/8001,'valid')*(1+.012*np.sin(2*np.pi*vib*t)); ph=2*np.pi*np.cumsum(f)/R; x=sum(np.sin(ph*n+.3*n)*a for n,a in((1,1),(2,.55),(3,.30),(4,.16),(5,.08))); return x*np.sin(np.pi*np.clip(t/d,0,1))**.7
wr('sfx/dx_whale.wav',room(np.r_[call(1.5,((0,150),(.35,250),(.7,215),(1,120))),np.zeros(int(.15*R)),call(.9,((0,190),(.5,330),(1,260)))*.7]))
t=np.arange(int(1.0*R))/R; f=420*np.exp(-t*2.6)+38; wr('sfx/dx_dark.wav',room((np.sin(2*np.pi*np.cumsum(f)/R)+.4*np.sin(4*np.pi*np.cumsum(f)/R))*np.exp(-t*1.6)*np.clip(t*60,0,1),1.2,.35))
