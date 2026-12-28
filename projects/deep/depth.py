"""How deep he is on every picture, and where everything on the way hangs. Used by the scene (blender/scenes/deep_zoom.py) and by the painter of the numbers (overlay.py), so that both always agree."""
import math
# (picture, meters): in between the depth grows evenly in proportion, so the picture zooms out evenly; it never stands quite still
KEYS=[(99,14),(116,40),(166,45),(202,140),(226,332),(292,352),(318,828),(410,858),(431,1000),(527,1070),(600,1720),(646,1960),(700,2992),(742,3060),(772,3800),(842,3810),(917,8849),(938,9010),(980,10300),(1044,10935),(1288,10935),(1319,9)]
STOPS=(116,226,318,431,700,772,917,1044)                                          # here the number lands: it swells for a moment
YS,YK,YB=.200,.660,.715                                                           # height in the picture (0 top .. 1): the surface, his depth, his depth on the bottom
RX=.070                                                                           # where the measuring line stands
MARKS=[(40,'40 m'),(332,'332 m'),(828,'828 m'),(2992,'2,992 m'),(3800,'3,800 m'),(8849,'8,849 m')]
_x=[k for k,_ in KEYS]; _y=[math.log(v) for _,v in KEYS]; _d=[(_y[i+1]-_y[i])/(_x[i+1]-_x[i]) for i in range(len(_x)-1)]; _m=[_d[0]]
for i in range(1,len(_d)):
    a,b=_d[i-1],_d[i]; w1,w2=2*(_x[i+1]-_x[i])+_x[i]-_x[i-1],_x[i+1]-_x[i]+2*(_x[i]-_x[i-1]); _m.append(0. if a*b<=0 else (w1+w2)/(w1/a+w2/b))
_m.append(_d[-1])
def depth(f):
    if f<=_x[0]: return KEYS[0][1]
    if f>=_x[-1]: return KEYS[-1][1]
    i=max(j for j in range(len(_x)-1) if _x[j]<=f); h=_x[i+1]-_x[i]; t=(f-_x[i])/h; return math.exp((2*t**3-3*t*t+1)*_y[i]+(t**3-2*t*t+t)*h*_m[i]+(3*t*t-2*t**3)*_y[i+1]+(t**3-t*t)*h*_m[i+1])
def _r(f,a,b): t=min(1,max(0,(f-a)/(b-a))); return t*t*(3-2*t)
def line(f): return YK+(YB-YK)*(_r(f,985,1040)-_r(f,1288,1298))                   # where his depth is in the picture
def surf(f): return YS                                                              # the surface always stays in the picture (owner, 2026-12-28)
def scale(f): return (line(f)-surf(f))/depth(f)                                    # how much of the picture's height one meter takes
def ypos(m,f): return line(f)-(depth(f)-m)*scale(f)
PASS={40:116,62:140,332:226,828:318,2992:700,3800:772,8849:917,10935:1044}        # when he gets there
def size(m,f): return scale(f)/scale(PASS[m])                                       # how big a thing is beside what it was when he met it
