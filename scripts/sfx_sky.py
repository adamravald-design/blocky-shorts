"""Sounds made from nothing for "How High Is The Sky?": the jetpack that burns (a long layer that can loop) and the blast when it starts."""
import numpy as np, wave
R=48000; rng=np.random.default_rng(12)
def wr(p,x,pk=.8): x=x/np.abs(x).max()*pk; w=wave.open(p,'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
def noise(n,shape):                                                               # noise with any colour, runs on in a circle, so it loops without a seam
    f=np.fft.rfftfreq(n,1/R); return np.fft.irfft(np.fft.rfft(rng.normal(size=n))*shape(np.maximum(f,1)),n)
n=8*R; t=np.arange(n)/R
low=noise(n,lambda f:np.exp(-(np.log(f/85)/.75)**2)); mid=noise(n,lambda f:np.exp(-(np.log(f/420)/.9)**2)); air=noise(n,lambda f:np.exp(-(np.log(f/2600)/.8)**2)); low,mid,air=[x/x.std() for x in(low,mid,air)]
flut=noise(n,lambda f:(f<17)*1.0); flut/=np.abs(flut).max(); c=np.clip(mid-1.7,0,None)*np.sign(noise(n,lambda f:np.exp(-(np.log(f/900)/1.)**2)))      # the crackle of a hard burning flame
jet=(low*.9+mid*.42*(1+.5*flut)+air*.13*(1+.6*flut)+c*1.1)*(1+.22*flut); jet=np.tanh(jet/3.2); wr('sfx/sk_jet.wav',jet,.7)
m=int(1.7*R); u=np.arange(m)/R; e=np.exp(-u*2.6)*np.clip(u*180,0,1); th=np.sin(2*np.pi*np.cumsum(95*np.exp(-u*7)+34)/R)*np.exp(-u*4.2); wr('sfx/sk_ignite.wav',np.tanh((low[:m]*.8+mid[:m]*.7+air[:m]*.35+c[:m])*e*.8+th*2.2),.9)
