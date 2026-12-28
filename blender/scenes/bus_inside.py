# "The School Bus Had Legs", inside the bus: 258-287 nobody is driving; 703-775 the one seat that is left, with his name on it; 806-829 Klerk in his seat, the valley outside.
# The bus stands still here and the world outside sways. It looks to -Y; the floor is at z=2.2; same measures as the bus from outside.
G['world']='world_bus.py'; G.setdefault('exp',.35); G.setdefault('sat',1.08)
# ==== world
exec(compile(open(HERE+'/scenes/bus_lib.py',encoding='utf-8').read(),'bus_lib','exec'))
for o in list(bpy.data.objects):
    if o.name.split('.')[0] in('busbody','buswheel','busdoor','thigh','shin','claw','beam','t','head','sign','POINT','chip'): o.hide_render=True
WALL=ownmat('wallin','plastered_wall_04',6,'#b9c4a8',1.5,.1,.55,bump=.04,wear=('rusty_metal_02',(.68,.78))); CEIL=ownmat('ceilin','plastered_wall_04',6,'#e8dfc8',1.7,.1,.6,bump=.04); FLO=ownmat('floorin','worn_asphalt',3,'#4a4038',1.0,.4,.6,bump=.05); LEA=ownmat('leather','plastered_wall_04',4,'#9a4a28',1.5,.0,.40,bump=.03,wear=('brown_mud_dry',(.68,.80)),coat=.25); LEA2=ownmat('leather2','plastered_wall_04',4,'#6b3420',1.4,.0,.45,bump=.03); BELT=mat('belt','#23232a',.6)[0]
L0,L1,FL=-11.0,14.0,2.2; mid=(L0+L1)/2; ln=L1-L0; SY=lambda i:-6.0+i*3.0375
def shell():
    R.seed(5); b=B(); b.box((0,mid+1.6,FL-.2),(8.8,ln-3.2,.4),FLO); b.box((-1.6,-9.4,FL-.2),(5.6,3.4,.4),FLO); [b.box((x,mid+1.8,FL+.03),(.10,ln-3.8,.06),BLACK) for x in np.linspace(-.8,.8,6)]
    b.box((0,mid,9.55),(8.8,ln,.5),CEIL); [b.box((s*3.95,mid,9.0),(1.0,ln,.9),CEIL,(0,s*.55,0)) for s in(-1,1)]; b.box((0,mid,9.27),(.9,ln-3,.12),INLIT)
    for i in range(9): y=L0+.35+i*(ln-.7)/8; b.box((0,y,9.2),(8.2,.16,.14),STEEL)
    for sd in(-1,1):
        lo=L0 if sd<0 else -7.7; b.box((sd*4.25,(lo+L1)/2,3.6),(.3,L1-lo,2.9),WALL); b.box((sd*4.25,mid,8.5),(.3,ln,1.3),WALL); b.box((sd*4.02,(lo+L1)/2,4.98),(.42,L1-lo-.1,.16),STEEL)
        for i in range(9): y=L0+.35+i*(ln-.7)/8; b.box((sd*4.2,y,6.45),(.42,.62,3.2),WALL)
        for i in range(8):
            if sd>0 and i==0: continue
            y=L0+.35+(i+.5)*(ln-.7)/8; w_=(ln-.7)/8-.55; [b.box((sd*4.2,y,z),(.30,w_+.1,.16),BLACK) for z in(5.12,5.36,7.84)]; [b.box((sd*4.2,y+s*w_/2,6.45),(.30,.14,2.9),BLACK) for s in(-1,1)]
        b.cone((sd*1.35,L0+4,8.6),.07,ln-5,CHROME,10,ax=mu.Matrix.Rotation(-math.pi/2,4,'X'))                                                                   # the rail to hold on to
        for i in range(8): b.cone((sd*1.35,L0+4+i*2.85,8.6),.05,.6,CHROME,8)
    b.box((0,L1-.15,5.5),(8.6,.3,6.8),WALL); b.box((0,L1-.36,6.5),(4.2,.12,2.4),BLACK)
    # the front: dashboard, windscreen, post
    y=L0; b.box((-.1,y+.75,3.6),(8.4,1.4,2.6),BLACK); b.box((-.1,y+.95,4.95),(8.3,1.5,.35),LEA2,(-.12,0,0)); b.box((0,y+.12,6.5),(.26,.3,3.1),BLACK); [b.box((s*4.05,y+.15,6.5),(.7,.5,3.2),WALL) for s in(-1,1)]; [b.box((0,y+.12,z),(8.2,.36,.24),BLACK) for z in(5.05,7.95)]; b.box((0,y+.2,8.6),(8.4,.5,1.3),WALL); b.box((0,y+.02,6.5),(8.0,.05,2.9),PANE)
    for k,(x_,m_) in enumerate(((-3.4,EYEA),(-2.9,CHROME),(-1.9,CHROME),(-1.4,EYER))): b.cone((x_,y+1.50,4.55),.24 if m_ is CHROME else .10,.12,m_,16,ax=mu.Matrix.Rotation(-math.pi/2,4,'X'))
    b.box((3.2,-9.2,.6),(1.8,2.7,.3),FLO); b.box((2.0,-9.2,1.5),(.7,2.7,.3),FLO)
    return b.obj('busin')
def bench():                                                                       # looks to -Y; its middle on the floor
    b=B(); b.box((0,-.05,1.45),(2.75,1.75,.55),LEA); b.box((0,.95,2.55),(2.75,.42,2.2),LEA,(-.10,0,0)); b.box((0,1.20,2.5),(2.6,.10,2.0),STEEL,(-.10,0,0)); [b.box((0,.70,z),(2.6,.06,.05),LEA2,(-.10,0,0)) for z in(1.62,3.52)]; [b.cone((s*1.15,q,0),.07,1.3,STEEL,8) for s in(-1,1) for q in(-.6,.7)]; b.cone((-1.25,1.14,3.72),.08,2.5,CHROME,10,ax=mu.Matrix.Rotation(math.pi/2,4,'Y')); return b.obj('bench')
put(shell(),(0,0,0)); BE=bench(); NAME_ROW,NAME_SD=0,1
for i in range(6): [put(BE,(sd*2.55,SY(i),FL)) for sd in(-1,1)]
# the driver's place
b=B(); b.box((0,-.05,1.55),(1.9,1.8,.6),LEA2); b.box((0,.95,3.2),(1.8,.45,3.3),LEA2,(-.12,0,0)); b.box((0,1.0,5.1),(1.1,.4,.7),LEA2,(-.12,0,0)); b.cone((0,0,0),.35,1.3,STEEL,12); DR=mk(b,'driver'); DR.location=(-2.3,-7.75,FL)
b=B(); a_=A([(-.92,.78,4.7),(-.62,.50,3.9),(-.25,.34,3.1),(.12,.20,2.5),(.50,.02,2.12),(.92,-.06,1.95)]); _t=np.linspace(0,5,17); a_=np.stack([np.interp(_t,range(6),a_[:,k_]) for k_ in range(3)],1); a_[1:-1]=(a_[:-2]+2*a_[1:-1]+a_[2:])/4
for p,q in zip(a_,a_[1:]): d_=V(q-p); x_=d_.normalized(); n_=V((0,-1,.55)); n_=(n_-x_*n_.dot(x_)).normalized(); M_=mu.Matrix((x_,n_.cross(x_),n_)).transposed().to_4x4(); M_.translation=V((p+q)/2); b.box((0,0,0),(d_.length+.05,.30,.05),BELT,M=M_)
b.box((.92,-.02,1.95),(.34,.16,.46),CHROME); BEL=mk(b,'belt'); BEL.location=DR.location                                     # the belt is buckled, around nobody
b=B()
for k in range(56): t0=k*2*math.pi/56; b.cone((1.12*math.cos(t0),1.12*math.sin(t0),0),.12,.135,BLACK,12,r2=.12,ax=V((-math.sin(t0),math.cos(t0),0)).to_track_quat('Z','Y').to_matrix().to_4x4())
b.cone((0,0,-.12),.30,.24,BLACK,16); [b.box((.55*math.cos(t0),.55*math.sin(t0),0),(1.05,.20,.10),CHROME,(0,0,t0)) for t0 in(math.pi/2,math.pi*7/6,-math.pi/6)]; WHL=mk(b,'steer'); b=B(); b.cone((0,0,0),.13,1.9,BLACK,10); COLM=mk(b,'column')
WHM=mu.Matrix.Translation((-2.3,-9.35,5.15))@mu.Matrix.Rotation(-.95,4,'X'); COLM.matrix_world=mu.Matrix.Translation((-2.3,-9.35,5.15))@(V((0,-1.15,-1.3))).to_track_quat('Z','Y').to_matrix().to_4x4()
# the door from inside
DL_=door_leaf(); DO=[(put(DL_,(0,0,0))[0],y_,sg) for y_,sg in((-10.55,1),(-7.67,-1))]
for o,y_,sg in DO: o.matrix_world=mu.Matrix.Translation((4.42,y_,0))@mu.Matrix.Rotation(-sg*1.75,4,'Z')@mu.Matrix.Scale(sg,4,(0,1,0))
# ==== his name on the seat: painted by hand, by the whole class
CHALK,_n,_b=mat('chalk','#fff4d6',.9); _b.inputs['Emission Color'].default_value=srgb('#fff0c8'); _b.inputs['Emission Strength'].default_value=.10; SIGN=[]
_S=mu.Matrix.Translation((NAME_SD*2.55,SY(NAME_ROW)+.715,FL+2.42))@mu.Matrix.Rotation(-.10,4,'X')@mu.Matrix.Rotation(math.pi/2,4,'X')@mu.Matrix.Scale(.98,4)
for k,(ch,dx,dz,r_,s_) in enumerate((('K',-.98,.0,.10,.80),('L',-.50,-.05,-.07,.76),('E',-.05,.05,.06,.74),('R',.44,-.03,-.09,.78),('K',.97,.04,.07,.82))): o=put(text(ch,s_,CHALK,.012),(0,0,0))[0]; o.matrix_world=_S@mu.Matrix.Translation((dx,dz,0))@mu.Matrix.Rotation(r_,4,'Z')
b=B(); P_=[(-.42,.60),(-.42,.98),(-.20,.76),(.0,1.06),(.20,.76),(.42,.98),(.42,.60),(-.42,.60)]; [b.box(((p[0]+q[0])/2,(p[1]+q[1])/2,0),(math.dist(p,q)+.07,.085,.03),CHALK,(0,0,math.atan2(q[1]-p[1],q[0]-p[0]))) for p,q in zip(P_,P_[1:])]; [b.box((x,-.62+.02*math.sin(k*2),0),(.34,.08,.03),CHALK,(0,0,.10*math.sin(k*1.7))) for k,x in enumerate(np.linspace(-1.05,1.05,8))]; o=mk(b,'crown'); o.matrix_world=_S
# ==== outside
OUT=bpy.data.objects.new('out',None); col.objects.link(OUT); FR=firs(4); R.seed(4); FAR=[]
for k in range(70):
    sd=R.choice((-1,1)); x_,y_=sd*R.uniform(34,90),R.uniform(-60,60); o=put(R.choice(FR),(x_,y_,R.uniform(-22,-13)),(0,0,R.uniform(0,6)),R.uniform(.9,1.3))[0]; o.parent=OUT; FAR.append(o)
for k in range(26): x_,y_=R.uniform(-26,26),R.uniform(-110,-52); o=put(R.choice(FR),(x_,y_,R.uniform(-26,-15)),(0,0,R.uniform(0,6)),R.uniform(.9,1.3))[0]; o.parent=OUT; FAR.append(o)
RID=[]                                                                             # the hills on the other side of the valley, for the ride home
for d,h,c_ in((140,9,'#8d7a86'),(220,24,'#b79a92')):
    y=np.linspace(-330,330,160); z=np.linspace(-40,1,6); Y,Z_=np.meshgrid(y,z,indexing='ij'); top=h*(.4+fbm(Y*.012,Y*0+d,5,4)); me=grid('ridge',0*Y+d,Y,np.where(Z_>0,top,Z_),mat('ridge',c_,1.0)[0]) ; RID.append(col.objects[-1])
b=B(); b.blob((0,0,0),(20,20,20),glow('sunball','#ffd08a',26),4,0); SUNO=put(b.obj('sunball'),(330,-150,62))[0]
SUNL=lamp('SUN',(0,0,0),'#ffba74',.0001,1.2,(-.80,.42,-.36)); PT=[lamp('POINT',(0,q,8.7),'#ffc98c',1,.6) for q in(-7,-1,5,11)]; [setattr(o,'visible_camera',False) for o in PT]
def sky(k): rp.color_ramp.elements[0].color=(*lerp((.42,.50,.54),(1.25,.70,.38),k),1); rp.color_ramp.elements[1].color=(*lerp((.10,.17,.26),(.24,.32,.52),k),1); HZ['c']=tuple(lerp((.34,.42,.47),(.70,.50,.38),k))
def sway(f,k=1.0): t=f/30; OUT.rotation_euler=(.010*k*math.sin(t*3.1),.018*k*math.sin(t*2.2+1),0); OUT.location=(0,0,.35*k*math.sin(t*3.6))
# ==== the class, sitting
KN=['c1','c2','c3','c4','c5','c6']; KP=[Person(n) for n in KN]; [p.show(False) for p in KP]; [p.setface('happyArcs_smileU_') for p in KP]; CL=[]; KZ=FL+1.725+.40-1.6
for i in range(6):
    for sd in(-1,1):
        if (i,sd)==(NAME_ROW,NAME_SD): continue
        j=(i*2+(sd>0)*3+i//3)%6; CL.append((Copy(KP[j],(0,0,0),0,.80,len(CL)),A3(sd*2.55+.15*math.sin(i*3+sd),SY(i)+.18,KZ),j,i,sd))
def children(f,mode='look',show=True):
    t=f/30; SE=A3(NAME_SD*2.55,SY(NAME_ROW),FL+2.8)
    for n,(c,loc,j,i,sd) in enumerate(CL):
        if not show: c.show(False); continue
        ph=n*1.9; b_=.05*abs(math.sin(t*4+ph)); L_=loc+A([0,0,b_]); yw=0.0; p=sit(rest(),1.45); near=1 if L_[0]<SE[0] else -1; p=lean(p,3+2*math.sin(t*2+ph),3*math.sin(t*1.7+ph))
        d=SE-L_; behind=d[1]<0
        if mode=='look' and n%3!=1: s_='L' if (d[0]>0)==(True) else 'R'; w=math.sin(t*9+ph); p=arm(p,s_,(.55+.30*w,-.45,.95)); o_='R' if s_=='L' else 'L'; p=arm(p,o_,(.10,-.85,-.5))
        elif mode=='look': u=.5+.5*math.sin(t*6+ph); s_='L' if d[0]>0 else 'R'; p=arm(p,s_,(.55,-.75,.10+.25*u)) ; p=arm(p,'R' if s_=='L' else 'L',(.10,-.85,-.5))
        else: w=math.sin(t*10+ph); p=arm(arm(p,'L',(.45+.2*w,-.35,1.0)),'R',(.45-.2*w,-.35,1.0)) if n%2 else arm(arm(p,'L',(.10,-.85,-.45)),'R',(.10,-.85,-.45))
        eye=A(camera_at[0]); p=lookat(p,L_,yw,eye if (mode=='look' and n%3!=1) or mode!='look' else SE,1.0,.8); c.pose(p,L_-c.loc,yw,z=L_[2]+.04,feet=False)
camera_at=[A3(0,-8,6.5)]
@shot(258,288)
class Nobody:                                                                      # "but nobody was driving"
    def act(s,f):
        sky(0); sway(f,.4); [setattr(o,'hide_render',True) for o in RID+[SUNO]]; [setattr(o,'hide_render',False) for o in FAR]; children(f,show=False); K.show(False); t=(f-258)/30; a=.15+1.5*ramp(f,259,271)-2.5*ramp(f,272,288); WHL.matrix_world=WHM@mu.Matrix.Rotation(a,4,'Z'); INLK(3); [setattr(o.data,'energy',420) for o in PT]; keylight((2.6,-10.2,8.4),(-2.3,-8.0,4.4),1900,'#dbe7f2',2.5); keylight((-3.4,-10.0,8.6),(-2.3,-8,4),260,'#ffd9a6',1.5,KEY2); SUNL.data.energy=.0001; return dict(vols=[],focus=5,haze=dict(HZ,d=110))
    def cam(s,f): return ck(f,[(258,(2.0,-8.6,8.5),(-2.0,-8.75,4.7),70),(288,(1.3,-8.8,8.2),(-2.1,-8.65,4.65),64)],hand=1.2,s=11)
def INLK(e): INLIT.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=e
@shot(703,776)
class Seat:                                                                        # "There was one seat left, and it had my name on it."
    def act(s,f):
        sky(.75); sway(f,.3); [setattr(o,'hide_render',True) for o in RID]; SUNO.hide_render=True; camera_at[0]=s.cam(f)[0]; children(f,'look'); K.show(False); WHL.matrix_world=WHM; INLK(3); [setattr(o.data,'energy',420) for o in PT]; SUNL.data.energy=5.5; keylight((.4,-9.6,8.2),(1.8,-4.5,4.8),620,'#ffe6c4',3); return dict(vols=[],focus=5,haze=dict(HZ,d=260))
    def cam(s,f): return ck(f,[(703,(-1.2,-9.7,7.6),(.5,-1,5.0),68),(728,(.3,-9.75,7.1),(1.5,-4.0,4.8),64),(750,(2.35,-9.9,5.6),(2.52,-5.3,4.75),62),(776,(2.5,-9.4,5.3),(2.55,-5.3,4.68),60)],hand=.8,s=12)
@shot(806,830)
class Home:                                                                        # "It came back for me."
    def act(s,f):
        sky(1); sway(f,1.0); [setattr(o,'hide_render',True) for o in FAR]; [setattr(o,'hide_render',False) for o in RID]; [setattr(o,'location',(0,(f-806)*.35,-3)) for o in RID]; SUNO.hide_render=False; camera_at[0]=s.cam(f)[0]; t=f/30; children(f,'cheer'); loc=A3(NAME_SD*2.5,SY(NAME_ROW)+.02,FL+1.725+.50-2.0+.05*abs(math.sin(t*4))); p=sit(rest(),1.45); w=math.sin(t*10); p=lean(p,2+1.5*math.sin(t*2.2),2*math.sin(t*1.8)); p=arm(arm(p,'L',(.12,-.85,-.45)),'R',(.12,-.85,-.45)); p=mix(p,arm(p,'R',(.62+.26*w,-.12,1.0)),ramp(f,790,798)); p=lookat(p,loc,0,lerp((14,-22,8),camera_at[0],ramp(f,798,811))); K.extra[0][1].hide_render=True; act(K,loc,0,p,'happyArcs_smileU_' if f<812 else 'happyArcs_bigD_',feet=False); K.extra[0][1].hide_render=True; INLK(3); [setattr(o.data,'energy',380) for o in PT]; SUNL.data.energy=6; keylight((-.4,-10.0,7.8),(2.5,-6,5.2),520,'#ffe6c4',3); return dict(vols=[],focus=4,haze=dict(HZ,d=420))
    def cam(s,f): return ck(f,[(806,(-.5,-10.2,7.5),(2.3,-4.6,5.5),72),(830,(-.1,-10.1,7.2),(2.4,-5.0,5.6),66)],hand=.9,s=13)
