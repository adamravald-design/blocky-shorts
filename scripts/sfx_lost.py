"""Cuts the sounds of "40 People Couldn't Find Him" out of the raw takes (ElevenLabs sound effects): python scripts/sfx_lost.py <folder with ds_*.mp3> -> sfx/ds_*.wav (32 kHz, one channel)"""
import sys, subprocess, wave, numpy as np
D=sys.argv[1]; SR=32000
def rd(n): r=subprocess.run(['ffmpeg','-v','error','-i',f'{D}/{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).astype(float)
def cut(x,a,b,fi=.01,fo=.05): y=x[int(a*SR):int(b*SR)].copy(); i,o=int(fi*SR),int(fo*SR); y[:i]*=np.linspace(0,1,i); y[-o:]*=np.linspace(1,0,o); return y
def loop(x,a,b,f=.6): n=int(f*SR); y=x[int(a*SR):int(b*SR)].copy(); w=np.sin(np.linspace(0,np.pi/2,n)); y[:n]=y[:n]*w+y[-n:]*w[::-1]; return y[:-n]
def out(n,y,peak=None,rms=None):
    g=10**(peak/20)/np.abs(y).max() if rms is None else 10**(rms/20)/np.sqrt((y**2).mean()); y=np.tanh(y*g*.95)/.95 if rms is not None else y*g; w=wave.open(f'sfx/{n}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-.98,.98)*32767).astype('<i2').tobytes()); w.close(); print(n,round(len(y)/SR,2),'s, loudest',round(20*np.log10(np.abs(y).max()),1))
def pitch(y,k): return np.interp(np.arange(0,len(y)-1,k),np.arange(len(y)),y)
x=rd('ds_night'); out('ds_night',loop(x,.4,11.6,1.0),rms=-27); x=rd('ds_morning'); out('ds_morning',loop(x,.4,11.6,1.0),rms=-27); x=rd('ds_heli'); out('ds_heli',loop(x,.3,5.5,.5),rms=-20)
x=rd('ds_pant'); out('ds_pant',loop(x,.98,2.76,.12),rms=-24); x=rd('ds_bark'); y=cut(x,.20,1.6,.004,.3); out('ds_bark',y,-1.5); x=rd('ds_coyotes'); y=cut(x,.33,.66); out('ds_yip',y,-4); out('ds_yip2',pitch(y,1.16),-5); out('ds_yip3',pitch(y,.90),-5)
