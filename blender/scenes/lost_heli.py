# Pictures 229-360: the helicopter, two mountain lions in its light, and then only small prints that lead into the dark.
G['world']='world_lost.py'; G.setdefault('exp',.35); G.setdefault('sites',['pile'])
# ==== world
exec(compile(open(HERE+'/scenes/lost_lib.py',encoding='utf-8').read(),'lost_lib','exec'))
H_=heli(); L1=newq('lion','L1',1.0,fine=2.5); L2=newq('lion','L2',1.0,seed=8,fine=2.5); PX,PY=420.,40.; g=lambda x,y:G0(x,y)
for o in bpy.data.objects: o.hide_viewport=False
[q.show(False) for q in QUADS]; bpy.context.view_layer.update(); _dg=bpy.context.evaluated_depsgraph_get(); _qo={o.name for q in QUADS for _,o in q.o}; _tx,_ty=np.arange(PX-14,PX+14,.35),np.arange(PY+2,PY+32,.35)
def _ray(x,y):                                                                     # the highest stone there, measured once, before anybody stands on it
    z=60.
    for _ in range(12):
        h,p,n,_,o,_=sc.ray_cast(_dg,V((x,y,z)),V((0,0,-1)))
        if not h: return g(x,y)
        if o.name not in _qo and 'island' not in o.data.name and 'shrub' not in o.data.name and 'bush' not in o.data.name: return p.z
        z=p.z-.01
    return g(x,y)
_tz=np.array([[_ray(x,y) for y in _ty] for x in _tx]); from scipy.interpolate import RegularGridInterpolator as _RG; _top=_RG((_tx,_ty),_tz,bounds_error=False,fill_value=None); topof=lambda x,y:float(_top((x,y)))
if G.get('tops'):
    for j in range(len(_ty)-1,-1,-3): print('%5.1f '%(_ty[j]-PY)+' '.join('%4.1f'%v for v in _tz[::4,j]))
    print('      '+' '.join('%4.0f'%(x-PX) for x in _tx[::4]))
MOONH=nrm((.55,-.55,.40)); LP=A([PX-4.5,PY+17.4]); LPZ=topof(*LP); L2P=A([PX-1.7,PY+15.9]); LZ2=topof(*L2P)
PK=[(f,A(p,float)) for f,p in((228,(PX+7,PY-27,25)),(250,(PX+5,PY-9,23.5)),(275,(PX+2.6,PY+0,22)),(300,(PX+2,PY+1.5,21.5)),(326,(PX+1.5,PY+0,21)),(340,(PX+6.5,PY-3,10.5)),(362,(PX+2.5,PY-14,9.5)))]; _hp=[PI_([q[0] for q in PK],[q[1][i] for q in PK]) for i in range(3)]; HP=lambda f:A([float(q(f)) for q in _hp])+A([.25*math.sin(f*.11),.2*math.sin(f*.09),.35*math.sin(f*.13)])
AIM=lambda f:keyf(f,[(229,(PX+2,PY-26,0)),(250,(PX-7,PY-6,0)),(266,(PX+9,PY+3,0)),(284,(PX-2.9,PY+16,6.6)),(327,(PX-2.9,PY+16,6.6)),(342,(PX-9.5,PY-7,-1)),(362,(PX-14.5,PY-19,-1))])
DUSTH=[]
def lions(f,cl=False):
    al=ramp(f,284,292); e=11*al*(1-ramp(f,327,336)); src=HP(f)+A([0,0,-3]); t=f/30; cr=ramp(f,300,316)
    b=L1.stand((LP[0],LP[1],LPZ-.05),.25,ch=2.0-.35*cr,hh=2.02+.03*math.sin(t*2),cp=4*cr,ground=lambda x,y:max(topof(x,y),LPZ-.9)-.03); lk=lerp(A([PX-20,PY-30,4]),src*.35+A([PX,PY-18,6])*.65,ramp(f,286,296)); L1.pose(b,neck=(10*cr,0),look=lk,lw=.9,lids=.30+.12*al-.2*cr,angry=16*cr,jaw=2+24*ramp(f,304,314)*(1-.35*ramp(f,320,330)),ears=-1.0*cr,tail=(20,18*math.sin(t*3.1),-14),f=f); L1.shine(e)
    b=L2.stand((*L2P,LZ2-.05),-.30,ch=1.55-.10*cr,hh=1.85,cp=6,ground=lambda x,y:max(topof(x,y),LZ2-.9)-.03); L2.pose(b,neck=(18-6*al,0),look=lerp(A([PX+14,PY-20,1]),src*.3+A([PX,PY-18,4])*.7,ramp(f,289,300)),lw=.9,lids=.32+.1*al,angry=14*cr,jaw=2+14*ramp(f,310,320),ears=-.8*cr,tail=(14,20*math.sin(t*2.7+1),-10),f=f); L2.shine(e)
def sceneh(f,on=1.0,e=None):
    e=e or 1.9e5*(1-ramp(f,274,283))+3.6e4*ramp(f,274,283); hz=night(1.0,MOONH,1.5,1.2); B_=[H_(f,HP(f),math.pi+.25*math.sin(f*.03)-.25*ramp(f,326,350),.16*(1-ramp(f,255,285))-.05,.05*math.sin(f*.05),AIM(f),e=e,on=on)]; return hz,[q for q in B_ if q]
def downwash(f,c): out=[]; return DUST.vols(f,[(f-6-5*i-(f%5),c[0]+math.cos(i*2.4+math.floor(f/5))*6,c[1]+math.sin(i*2.4+math.floor(f/5))*5,G0(c[0],c[1])) for i in range(5)],r=2.6,amt=.16,life=34,lit=.35,limit=5)
@shot(229,286)
class Fly:                                                                         # it comes in over us and its light runs ahead over the ground
    def act(s,f): hz,B_=sceneh(f); lions(f); stars((PX,PY,0),.9); return dict(focus=30,haze=dict(hz,beams=B_),vols=downwash(f,AIM(f)))
    def cam(s,f): return ck(f,[(229,(PX+2.0,PY-34,3.4),(PX+4.6,PY-6,22.5),62),(248,(PX+1.5,PY-31,5.2),(PX+1,PY+0,16),62),(268,(PX+1.0,PY-23,6.4),(PX-1.0,PY+12,7.5),56),(287,(PX+.6,PY-11,5.0),(PX-2.6,PY+15,6.0),46)],.7,shake=.0016,s=3)
@shot(286,326)
class Lions:
    def act(s,f): hz,B_=sceneh(f); lions(f); return dict(focus=11,haze=dict(hz,beams=[]),vols=downwash(f,AIM(f)))
    def cam(s,f): return ck(f,[(286,(PX-.4,PY+4.0,5.4),(PX-2.9,PY+16,7.0),47),(304,(PX-.9,PY+5.2,5.3),(PX-3.1,PY+16,7.1),44),(327,(PX-1.6,PY+6.8,5.6),(PX-3.3,PY+16,7.3),42)],.8,s=4)
BPR=Prints(PX-24,PX+2,PY-34,PY+6,.05); _pw=[(PX-4.5,PY+2.),(PX-8,PY-6),(PX-10.6,PY-15),(PX-15,PY-25),(PX-19,PY-33)]; _d=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(_pw,_pw[1:])])]
for i in range(60):
    s_=.4+i*1.12
    if s_>_d[-1]-.5: break
    x,y=[np.interp(s_,_d,[p[j] for p in _pw]) for j in(0,1)]; x2,y2=[np.interp(s_+.4,_d,[p[j] for p in _pw]) for j in(0,1)]; a=math.atan2(x2-x,-(y2-y)); sd=.27*(1 if i%2 else -1); BPR.foot(-99,x+math.cos(a)*sd,y+math.sin(a)*sd,a,.66,.19)
@shot(326,360)
class NoBoy:                                                                       # the light goes on over empty ground: only small bare feet were here, and they lead out of the light
    def act(s,f): hz,B_=sceneh(f,e=5e4); BPR.set(f); return dict(focus=12,haze=dict(hz,beams=B_ if 0 else []),vols=downwash(f,AIM(f)))
    def cam(s,f): a=AIM(f); return ck(f,[(326,(PX-4.0,PY+7.5,6.6),(PX-6.6,PY-2.5,0),52),(342,(PX-6.6,PY+2.4,5.6),(PX-9.8,PY-9,0),52),(361,(PX-9.6,PY-6.0,5.0),(PX-14.2,PY-20,0),54)],.7,s=5)
if G.get('check'): check(*G['range'])
