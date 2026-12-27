"""How much does the camera move? Measured on a finished video or a test: python scripts/camera_check.py <video.mp4>   (needs cv2)
Median background movement per frame in % of the picture width. Zombies Chase Sounds (11.5M views): median 0.89, fast 22 %, still 7 %, a cut every 3.1 s.
Our first two finished videos: median 0.14, fast 0.5 %, still 52 %, a cut every 2.2-2.6 s."""
import subprocess,numpy as np,cv2,sys,os
def run(f):
    p=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','fps=30,crop=iw:iw*4/3,scale=120:160','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    F=np.frombuffer(p,np.uint8).reshape(-1,160,120,3); g=[cv2.cvtColor(x,cv2.COLOR_RGB2GRAY) for x in F]
    h=np.array([np.histogramdd(x[::2,::2].reshape(-1,3).astype(float),bins=(8,)*3,range=((0,256),)*3)[0].ravel()/4800 for x in F]); hd=np.abs(np.diff(h,axis=0)).sum(1); d=np.array([np.abs(F[i+1].astype(int)-F[i]).mean() for i in range(len(F)-1)])
    C=[]
    for i in range(len(d)):
        a=np.median(np.r_[d[max(0,i-6):i],d[i+1:i+7]]); b=np.median(np.r_[hd[max(0,i-6):i],hd[i+1:i+7]])
        if d[i]/(a+2)>1.9 and d[i]>12 and hd[i]/(b+.08)>1.6 and (not C or i+1-C[-1]>4): C.append(i+1)
    s=np.full(len(g),np.nan)
    for i in range(1,len(g)):
        if i in C: continue
        q=cv2.calcOpticalFlowFarneback(g[i-1],g[i],None,.5,4,21,3,7,1.5,0); s[i]=np.median(np.hypot(q[...,0],q[...,1]))/1.2
    print(os.path.basename(f)[:40],'len %.0f s'%(len(g)/30),'cuts',len(C),'mean shot %.2f'%(len(g)/30/(len(C)+1)),'speed median %.2f'%np.nanmedian(s),'fast>2.5%%: %.1f%%'%(np.nanmean(s>2.5)*100),'still<.15: %.1f%%'%(np.nanmean(s<.15)*100),'p95 %.2f'%np.nanpercentile(s,95))
run(sys.argv[1])
