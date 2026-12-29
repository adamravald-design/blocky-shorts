"""How high he is on every picture, how big, and where the camera stands. Used by the scene (blender/scenes/sky_intro.py) and by the painter of the numbers (overlay.py), so both always agree.
1 unit is 24 cm at the ground. While the picture zooms out he grows with it, so he stays big in the picture (as in "How Deep Is The Ocean?")."""
import math, numpy as np
A=np.array; U=1/.24; HIPZ=2.0
def curve(KS,log=False):                                                          # a smooth way through all keys that never overshoots
    x=[k for k,_ in KS]; y=[math.log(v) if log else float(v) for _,v in KS]; n=len(x); d=[(y[i+1]-y[i])/(x[i+1]-x[i]) for i in range(n-1)]; m=[d[0]]
    for i in range(1,n-1):
        a,b=d[i-1],d[i]; h0,h1=x[i]-x[i-1],x[i+1]-x[i]; w1,w2=2*h1+h0,h1+2*h0; m.append(0. if a*b<=0 else (w1+w2)/(w1/a+w2/b))
    m.append(d[-1])
    def g(f):
        if f<=x[0]: v=y[0]+m[0]*(f-x[0])
        elif f>=x[-1]: v=y[-1]+m[-1]*(f-x[-1])
        else: i=max(j for j in range(n-1) if x[j]<=f); h=x[i+1]-x[i]; t=(f-x[i])/h; v=(2*t**3-3*t*t+1)*y[i]+(t**3-2*t*t+t)*h*m[i]+(3*t*t-2*t**3)*y[i+1]+(t**3-t*t)*h*m[i+1]
        return math.exp(v) if log else v
    return g
height=curve([(0,.80),(8,2.6),(20,12),(40,42),(60,100),(77,190),(94,440),(112,828),(150,872),(228,960),(238,2150),(250,6000),(260,8000),(269,8560)],True)      # meters under his shoes
big=curve([(0,1),(60,1.02),(72,2.6),(94,38),(112,185),(140,215),(228,232),(240,700),(254,1750),(262,2060),(269,2160)],True)
dist=curve([(0,9.7),(9,13),(20,16),(34,11.5),(48,9.4),(60,13),(74,60),(94,1050),(112,6900),(140,7950),(228,8500),(240,26000),(254,64000),(262,74500),(269,78000)],True)
el=curve([(0,-25.7),(5,-38),(10,-47),(20,-32),(33,8),(48,40),(60,42),(76,27),(94,10),(112,5),(228,3.2),(269,2.6)])
az=curve([(0,11),(16,17),(40,6),(60,-10),(84,-13),(112,-6),(228,8),(269,-10)])                 # degrees round him, + = to our right
fov=curve([(0,66),(40,74),(60,72),(94,54),(112,50),(228,50),(269,50)])
ox=curve([(0,.25),(40,.2),(60,.2),(80,1.0),(100,2.2),(112,2.55),(228,2.5),(269,3.0)]); oz=curve([(0,.7),(20,1.2),(46,.4),(60,.6),(78,-.6),(94,-4.0),(112,-8.5),(140,-7.7),(228,-7.8),(269,-6.6)])      # what the camera looks at, seen from his hips, in his own size
def hip(f): k=big(f); return A([-.3*k**.0-.35*math.sin(f*.11)*min(1,f/20)*k,.25*math.sin(f*.083+1)*min(1,f/20)*k,height(f)*U+HIPZ*k])
def cam(f):
    k=big(f); h=sum(w*hip(f+d) for d,w in((-4,.1),(-2,.2),(0,.4),(2,.2),(4,.1))); h[2]=hip(f)[2]; t=h+k*A([ox(f),0,oz(f)]); e_,a_=math.radians(el(f)),math.radians(az(f)); sh=.012*math.exp(-f/16)+.0035*math.exp(-max(0,f-60)/25)+.0008; e_+=sh*math.sin(f*2.1); a_+=sh*math.sin(f*1.7+1)
    z=A([math.sin(a_)*math.cos(e_),-math.cos(a_)*math.cos(e_),math.sin(e_)]); x=np.cross([0,0,1.],z); x/=np.linalg.norm(x); y=np.cross(z,x); r=.03*math.sin(f*.07); x,y=x*math.cos(r)+y*math.sin(r),y*math.cos(r)-x*math.sin(r); e=t+dist(f)*z; e[2]=max(e[2],1.3); return e,np.stack([x,y,z],1),math.radians(fov(f))
def seen(p,f): e,R,a=cam(f); q=R.T@(A(p,float)-e); t=math.tan(a/2); return .5+q[0]/-q[2]/t*.5*16/9,.5-q[1]/-q[2]/t*.5
TOWER=(1560.,260.)
if __name__=='__main__':
    for f in(0,8,16,24,32,40,50,60,70,77,85,94,103,112,130,160,190,228,236,244,252,260,268):
        h=hip(f); e,_,_=cam(f); s=lambda p:'(%.2f %.2f)'%seen(p,f); print(f,'%.0f m'%height(f),'k %.1f'%big(f),'eye z %.0f'%e[2],'hip',s(h),'ground',s((h[0],h[1],0)),'tower foot',s((*TOWER,0)),'tip',s((*TOWER,828*U)))
