# "How High Is The Sky?", the start in one shot, no cuts: off the grass (opening picture A), the camera chases him, looks down on the little town, then flies out to the side until the tallest tower on Earth fits under his shoes.
G['world']='world_sky.py'; G.setdefault('exp',.25); G.setdefault('sat',1.14); G.setdefault('towerlit',.05)
# ==== world
exec(compile(open(HERE+'/scenes/deep_lib.py',encoding='utf-8').read(),'deep_lib','exec'))
import runpy; WY=runpy.run_path(HERE+'/../projects/sky/way.py'); height,big,hip,wcam,U_,TOWER,WE,WA=[WY[k] for k in('height','big','hip','cam','U','TOWER','el','az')]; WORDS[:]=json.load(open(HERE+'/../projects/sky/words.json'))['words']; cam.clip_end=200000
END=G.get('end',240); jetpack(K,(6.4,.66))
town(-300.); tufts(500 if FAST else 1500,9,-6,30); FAR=farland(); ZM=FAR.data.materials[0].node_tree.nodes['zoom'].outputs[0]; HO=[toyhouse(i) for i in range(6)]; hamlets(HO,firs(3)); TW=burj(); TW=TW if hasattr(TW,'location') and TW.name in col.objects else put(TW,(0,0,0))[0]; TW.scale=(U_,)*3; _m=TW.data.materials[0]; [(_m.node_tree.links.new(node(_m.node_tree,'ShaderNodeTexCoord').outputs['Object'],l.to_socket)) for l in [l for l in _m.node_tree.links if l.from_node.bl_idname=='ShaderNodeNewGeometry' and l.from_socket.name=='Position']]; TW.location=(*TOWER,-1.); TW.rotation_euler=(0,0,.35)
FL_=bpy.data.lights.new('flame','POINT'); FLO=bpy.data.objects.new('flame',FL_); col.objects.link(FLO); FL_.color=srgb('#ff9a3c')[:3]
# ==== his body in the air
A_=arm(arm(lean(rest(),-6),'L',(1,-.35,.55)),'R',(1,-.30,.28)); A_['lL']=_limb(.55,.10); A_['lR']=_limb(-.02,-.10)
B_=arm(arm(lean(rest(),-3),'L',(1,-.28,.80)),'R',(1,-.22,.30)); B_['lL']=_limb(.42,.14); B_['lR']=_limb(.10,-.14)
C_=arm(arm(lean(rest(),-3),'L',(1,-.46,-.10)),'R',(1,-.38,.30)); C_['lL']=_limb(.16,.10); C_['lR']=_limb(-.01,-.10)
D_=arm(arm(lean(rest(),3),'L',(.90,-.60,-.45)),'R',(.80,-.40,-.55)); D_['lL']=_limb(.20,.12); D_['lR']=_limb(-.02,-.12)
def body(f):
    p=mix(A_,B_,ramp(f,14,46)); p=mix(p,C_,ramp(f,66,100)); p=mix(p,D_,ramp(f,150,186)); w=ramp(f,3,16)*(1-.75*ramp(f,70,104)); t=f/30
    p=lean(p,2.5*math.sin(t*5.1)*w,4*math.sin(t*3.7+1)*w); s=1-.6*ramp(f,80,110)
    for sd,ph in(('L',0),('R',2.1)): p['a'+sd]=rx(.13*s*math.sin(t*8.5+ph))@ry(.12*s*math.sin(t*6.7+ph*1.7))@p['a'+sd]
    for sd,ph in(('L',0),('R',math.pi)): p['l'+sd]=_limb(.05+.11*s*math.sin(t*7.3+ph),0)@p['l'+sd]
    lk=ramp(f,112,128); dn=ramp(f,180,196); yw=4+2*math.sin(t*2.1); pt=8-42*ramp(f,18,44)+26*ramp(f,58,92); return head(p,yw*(1-lk)+lk*(27-6*dn),pt*(1-lk)+lk*(6-3*dn),4*math.sin(t*2.7)*w)
def turnb(f): t=f/30; w=ramp(f,4,20)*(1-.7*ramp(f,76,108)); return rz(.22-.30*ramp(f,30,60)+.20*ramp(f,96,126)+.10*math.sin(t*2.3)*w)@rx(-.26*ramp(f,22,46)*(1-ramp(f,62,92))+.07*math.sin(t*3.1)*w)@ry(.10-.20*ramp(f,24,48)+.13*ramp(f,70,100)+.09*math.sin(t*2.7+.6)*w)
def face(f):
    b='b' if (f%74) in(33,34,35) and f>95 else ''
    return 'bigHappy__' if f<6 else 'howl__' if f<72 else 'laugh__' if f<118 else ('shock__b' if b else 'shock__') if f<176 else ('smug__b' if b else 'smug__d')
def nozzle(f): return hip(f)+turnb(f)@A([0,1.26,-1.3])*big(f)
_FI=[e for e in K.extra if e[1] in [q[0] for q in K.fire]]; _FM=[e[2].copy() for e in _FI]; _FK={o:(s_,k_) for o,s_,k_ in K.fire}
def fire(f):
    t=f/30
    for e,M in zip(_FI,_FM):
        s_,k_=_FK[e[1]]; a=1+.10*math.sin(t*31+s_*2)+.07*math.sin(t*53+s_)+.05*math.sin(t*83+k_*9); b=1+.05*math.sin(t*41+s_*3); L_=(1.0+.35*(1-ramp(f,0,26)))*a*(1-.22*ramp(f,80,112)); N=M.copy(); N[2,2]*=L_; N[0,0]*=b; N[1,1]*=b; e[2]=N
    for m in(FIREO.materials[0],FIREI.materials[0]): m.node_tree.nodes['flow'].inputs['Location'].default_value[2]=t*4.2
# ==== the smoke: a rope of it from the grass to his feet, thin where he was small, and the cloud on the ground
ramp_=lambda x,a,b:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def trail(f):
    n=max(6,int(min(f+1.5,400)*2)); g=np.linspace(-1.5,f,n); N=A([nozzle(q) for q in g]); k=A([big(q) for q in g]); age=(f-g)/30; r=k*(.62+1.5*(1-np.exp(-age*2.2))+.10*age); z=N[:,2]-4.2*k-7.0*k*(1-np.exp(-age*1.4))*np.clip(np.arange(n)/12.,0,1)*ramp_(g,14,40); o=np.maximum.accumulate(z+np.arange(n)*1e-6); a=np.clip(age*9,0,1)*np.exp(-age*.13); x=N[:,0]+.25*r*np.sin(g*.9); y=N[:,1]; ok=o>.2
    if ok.sum()<4: return []
    o,x,y,r,a=o[ok],x[ok],y[ok],r[ok],a[ok]; r=np.convolve(np.pad(r,3,'edge'),np.ones(7)/7,'valid'); ss=np.r_[0,np.cumsum(np.diff(o)/(.5*(r[1:]+r[:-1])))]; top=float(o[-1]); Z=[float(o[0])]
    while Z[-1]<top-1e-3 and len(Z)<16: Z.append(min(top,Z[-1]+7*float(np.interp(Z[-1],o,r))+.02*top))
    Z[-1]=top; V_=[]
    for a0,a1 in zip(Z,Z[1:]):
        m=(o>=a0-1e-3)&(o<=a1+1e-3); xs=np.r_[x[m],np.interp((a0,a1),o,x)]; ys=np.r_[y[m],np.interp((a0,a1),o,y)]; rr=float(max(r[m].max() if m.any() else 0,np.interp(a1,o,r)))*1.35
        V_.append(dict(kind='trail',zs=o,xs=x,ys=y,rs=r,**{'as':a},ss=ss,z0=a0,z1=a1,lo=(xs.min()-rr,ys.min()-rr,a0),hi=(xs.max()+rr,ys.max()+rr,a1),t=0,scale=rr*2,amount=1.0,k=1.3/rr,steps=18,lit=(1.18,1.13,1.05),shade=(.55,.61,.73)))
    return V_
puff=lambda c,r,am,t,**k:dict(dict(kind='puff',c=tuple(c),r=tuple(r),lo=tuple(A(c,float)-A(r)*1.3),hi=tuple(A(c,float)+A(r)*1.3),t=t,move=(0,0,-1.0),scale=3.2,amount=am,soft=1.5,rag=3.0,k=.9,steps=24,lit=(1.15,1.10,1.02),shade=(.52,.58,.70)),**k)
def dust(f):
    if f>70: return []
    t=f/30; g=1-math.exp(-(t+.16)*2.2); q=(1-ramp(f,34,70)); V_=[]
    for i in range(9):
        a=-.35+i*(math.pi+.7)/8; d=2.4+13*g*(1+.22*math.sin(i*2.3)); r=1.9+4.6*g; V_.append(puff((d*math.cos(a),2.0+d*math.sin(a)*.8,.30+.26*r),(r*1.15,r,.46*r),q,t,scale=2.6+2.2*g,k=.9/(1+1.4*g),steps=18))
    if f<14: V_.append(puff((-.1,1.0,.6),(2.4+t*4,2.2+t*4,1.2),1-ramp(f,4,14),t,lit=(2.6,1.5,.6),shade=(1.3,.6,.25)))
    return V_
cloud=lambda c,r,am,f:dict(kind='puff',c=c,r=r,lo=tuple(A(c,float)-A(r)*1.75),hi=tuple(A(c,float)+A(r)*1.75),t=f/30,move=(.004,0,0),scale=max(r)*.62,amount=am,k=2.4/max(r),steps=22,soft=1.7,rag=2.0,lit=(1.45,1.42,1.38),shade=(.72,.80,.95))
CL=[((-120,420,150),(95,40,34)),((130,520,250),(120,50,42)),((-60,480,330),(80,40,26)),((-900,2600,1900),(620,300,170)),((1100,5200,2700),(1100,420,260)),((-2300,6500,2600),(1300,500,300)),((2900,3300,1750),(640,320,170)),((-1700,1500,900),(330,190,90))]
def clouds(f): d=float(WY['dist'](f)); return [cloud(c,r,1.0-(ramp(f,40,64) if max(r)<130 else 0),f) for c,r in CL if (max(r)<130 and f<64) or (max(r)>130 and f>14)]
def glide(a,b,u): return math.exp(math.log(a)*(1-u)+math.log(b)*u)
@shot(-2,END)
class Up:
    def act(s,f):
        k=big(f); h=hip(f); day(1.85-.10*ramp(f,40,100),5.2,(-.50,-.62,.62)); fire(f); whole(K,body(f),h,turnb(f),k); K.setface(face(f)); keylight(h+A([-4,-9,1.5+3.5*ramp(f,20,50)])*k,h+A([0,0,2])*k,(700+500*ramp(f,20,50)+900*ramp(f,90,112))*k*k,'#fff0dc',4*k); FLO.location=tuple(h+A([0,.6,-5.0])*k); FL_.energy=2600*k*k*(1+.12*math.sin(f*1.03)+.08*math.sin(f*1.77)); FL_.shadow_soft_size=1.2*k; FLO.hide_render=False
        ZM.default_value=ramp(f,80,106); u=ramp(f,60,112); return dict(focus=float(WY['dist'](f)),vols=clouds(f)+dust(f)+trail(f),haze=dict(c=(.60,.76,.94),d=glide(1500,30000,u),h=glide(160,2600,u),skyk=lerp(.12,.16,u),far=glide(6000,60000,u)))
    def cam(s,f): return wcam(f)

# ==== nothing goes through anything: arms against the tanks, the wings and the head, legs against the nozzles
def through(a,b):
    bad=[]; tell('leg forward is y %.2f'%(_limb(.5,0)@A([0,0,-1.]))[1])
    for f in range(a,b):
        frame_(f); Mi=np.linalg.inv(K.J['torso']); Hi=np.linalg.inv(K.J['head'])
        for sd,sg in(('L',1),('R',-1)):
            V_=armverts(K,sd); q=(Mi@np.c_[V_,np.ones(len(V_))].T).T[:,:3]; q=q/1.0; n1=((np.hypot(q[:,0]-sg*TX,q[:,1]-TY)<.56)&(q[:,2]>1.7)&(q[:,2]<4.7)).sum(); n2=((q[:,0]*sg>1.35)&(q[:,0]*sg<2.3)&(q[:,1]>.93)&(q[:,1]<1.13)&(q[:,2]>1.45)&(q[:,2]<3.3)).sum(); h=(Hi@np.c_[V_,np.ones(len(V_))].T).T[:,:3]; n3=((np.abs(h[:,0])<.62)&(np.abs(h[:,1])<.62)&(h[:,2]>.05)&(h[:,2]<1.3)).sum()
            L_=np.concatenate([np.array([v.co[:] for v in o.data.vertices]) for o in K.parts['leg'+sd]]); g=(Mi@K.J['leg'+sd]@np.c_[L_,np.ones(len(L_))].T).T[:,:3]; n4=((np.hypot(g[:,0]-sg*TX,g[:,1]-TY)<.60)&(g[:,2]>.70)&(g[:,2]<1.7)).sum()
            for w,n in(('tank',n1),('wing',n2),('head',n3),('leg in nozzle',n4)):
                if n: bad.append((w+sd,f,int(n)))
    tell('through: %s'%({k:(sum(1 for q in bad if q[0]==k),[q[1:] for q in bad if q[0]==k][:4]) for k in sorted({q[0] for q in bad})} or 'nothing'))
if G.get('check'): through(-1,END)
