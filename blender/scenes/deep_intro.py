# "How Deep Can You Go?", pictures 0-203 (30 a second): he runs at us and leaps off the cliff on "jumped", the black hole under him, the sea cut open when he goes in, the first strokes, the diver who turns around at 40 meters.
G['world']='world_deep.py'; G.setdefault('exp',.25); G.setdefault('sat',1.12)
# ==== world
exec(compile(open(HERE+'/scenes/deep_lib.py',encoding='utf-8').read(),'deep_lib','exec'))
C1,C2,C3,C4=34,62,99,204; TO=24; VX=15.0; VZ=15.0                                  # cuts; the picture where he leaves the ground; how fast he runs and jumps
_o=set(bpy.data.objects)
cliff(CT); R.seed(4); exec(compile(firs_(),'firs','exec')); FR=firs(3 if FAST else 6); GRASSM=model('grass_medium_01'); SWAY=[]
def land_z(x,y): return CT+float(((fbm(A([x*.06]),A([y*.06]),5,3)-.5)*3.0*np.clip(A([(y+1)/150*6]),0,1)*np.clip(np.abs(A([x]))/9-.3,0,1))[0])
for k in range(90 if FAST else 150):
    x,y=R.uniform(-75,75),R.uniform(28,145)
    if abs(x)<7+.05*y: continue
    put(R.choice(FR),(x,y,land_z(x,y)-.5),(R.uniform(-.04,.04),R.uniform(-.04,.04),R.uniform(0,6)),R.uniform(.55,1.0))
for k in range(420 if FAST else 1500):
    x,y=R.gauss(0,9),R.uniform(.6,42)
    if abs(x)<1.9 or y<edge(np.array([x]))[0]+7.5: continue
    o=put(R.choice(GRASSM),(x,y,land_z(x,y)-.06),(0,0,R.uniform(0,6.3)),R.uniform(2.2,4.6))[0]; SWAY.append((o,R.uniform(0,6.3)))
BO=[model(a) for a in('boulder_01','namaqualand_boulder_05')]
for k in range(26):
    x,y=R.choice((-1,1))*R.uniform(4.5,30),R.uniform(3,60); s_=R.uniform(.5,1.6); put(R.choice(BO),(x,y,land_z(x,y)-.35*s_),(R.uniform(-.3,.3),R.uniform(-.3,.3),R.uniform(0,6.3)),s_*1.6)
SEAM=seamat(tuple(HC),HR); sea(SEAM); SETS['above']=[o for o in bpy.data.objects if o not in _o]; _o=set(bpy.data.objects)
def section(o,y,m):                                                                # cut a hill straight off where the glass wall of the sea stands: the cut face shows its rock
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,y,0),plane_no=(0,-1,0),clear_outer=True); L=sorted([tuple(v.co) for v in bm.verts if abs(v.co.y-y)<1e-3]); bm.transform(o.matrix_world.inverted()); bm.to_mesh(o.data); bm.free(); x=np.array([p[0] for p in L]); z=np.array([p[2] for p in L]); q=np.linspace(0,1,40); X,Q=np.meshgrid(x,q,indexing='ij'); return grid('section',X,X*0+y,z[:,None]+(-420-z[:,None])*Q,m)
# the sea cut open, at true scale: the tower from the surface down, the mountain from the bottom up
SK=6.8; PM=36/828; TOWER=burj(); put(TOWER,(12,20,0),(math.pi,0,.4),PM); MT=everest(PM,(8,58,-(10935-8849)*PM)); CUTM=ownmat('cutrock','rock_face_03',26,'#7d7a78',1.0,.5,.85,bump=1.6,dirt=.5); section(MT,1.2,CUTM); CW,CL=cliff(17,-230,-150,-33,60); CW.data.materials[0]=CUTM; CW.location.y=CL.location.y=-17; UNDER=undermat(); sea(UNDER,900,2,3000,0,.5); LIPM=mat('lip','#dff8ff',.15)[0]; b=B(); [b.cone((p,1.5,.35*math.sin(p*.35)+.2*math.sin(p*.9)),.30,.42,LIPM,8,ax=mu.Matrix.Rotation(math.pi/2,4,'Y')) for p in np.arange(-32,75,.25)]; mk1(b,'lip')
SETS['cut']=[o for o in bpy.data.objects if o not in _o]; _o=set(bpy.data.objects)
shaft(); US=sea(UNDER,500,-600,500,0,.5); US.visible_shadow=False; SETS['shaft']=[o for o in bpy.data.objects if o not in _o]
DV=scuba(Person('man1',1.0,'DIVER')); PEOPLE.append(DV); FISH=School(26 if FAST else 46); BK=Bubbles(60,1.6,3.2,1); BD=Bubbles(40,1.1,2.6,7,size=(.06,.24)); HIDE+=[lambda f:FISH.show(False),lambda f:[setattr(o,'hide_render',True) for B_ in(BK,BD) for o in B_.o],lambda f:setattr(DV.hose.o,'hide_render',True),lambda f:[setattr(q[0],'hide_render',True) for q in DROPS]]
# water that flies up when he goes in
R.seed(9); _w=B(); _w.blob((0,0,0),(1,1,1),mat('drop','#e8fbff',.05,Transmission_Weight=.6,IOR=1.33)[0],2,.12); DROPM=_w.obj('drop'); DROPS=[]
for k in range(330):
    a=R.uniform(0,6.283); v=R.uniform(14,62); vz=R.uniform(35,135)*(1-.35*v/62); DROPS.append((put(DROPM,(0,0,0))[0],math.cos(a)*v,math.sin(a)*v*.55,vz,R.uniform(.14,.62),R.uniform(0,2.6)))
# time in the materials: waves and the net of light move
def waves(f,fade=1e6):
    t=f/30
    for n in SEAM.node_tree.nodes:
        if n.bl_idname=='ShaderNodeTexNoise' and abs(n.inputs['Scale'].default_value-.35)<.01: n.noise_dimensions='4D'; n.inputs['W'].default_value=t*.55
    UNDER.node_tree.nodes['time'].outputs[0].default_value=t*4.5; UNDER.node_tree.nodes['fade'].outputs[0].default_value=fade
    for o,ph in SWAY: o.rotation_euler[0]=.05*math.sin(t*2.6+ph+o.location.x*.2)
# ==== the run and the leap: one way for the hips, from the last step on the edge to the fall
RUN=Walk([(-30/30,(0,-.6+VX*(TO+30)/30,CT)),(TO/30,(0,-.6,CT))],'run',soft=0.0,phase=G.get('phase',.0))
def runpose(f): p,l,y=RUN.at(f/30); p=dict(p); p['T']=slerp(p['T'],I3,.35); p['H']=slerp(p['H'],I3,.45); return p,l
tell('run: hurry %.2f, natural speed %.1f'%(RUN.hurry,RUN.speed)); _p,_l=runpose(TO); K.solve(_p,_l,0); HIP0=hipof(K).copy()
def fall(f): t=(f-TO)/30; return HIP0+A([.0,-VX*t,VZ*t-.5*GR*t*t])
LEAP=arm(arm(lean(rest(),-6),'L',(1,.05,.38)),'R',(1,-.10,.16)); LEAP['lL']=_limb(.78,.10); LEAP['lR']=_limb(-.75,-.10); LEAP=head(LEAP,0,-6)
WIDE=arm(arm(lean(rest(),4),'L',(1,-.15,.35)),'R',(1,-.20,.30)); WIDE['lL']=_limb(-.10,.22); WIDE['lR']=_limb(.30,-.22); DIVE=arm(arm(lean(rest(),2),'L',(.24,-.10,1)),'R',(.24,-.10,1)); DIVE['lL']=_limb(-.06,.05); DIVE['lR']=_limb(.08,-.05)
def airpose(f):
    p,_=runpose(min(f,TO)); p=mix(p,LEAP,ramp(f,TO-3,TO+7)); p=mix(p,WIDE,ramp(f,TO+13,TO+25)); p=mix(p,DIVE,ramp(f,TO+26,TO+40)); fl_=.10*math.sin(f*1.1)*(ramp(f,TO+4,TO+9)-ramp(f,TO+28,TO+36)); return lean(p,0,fl_*20)
def jumper(f):
    if f<=TO: p,l=runpose(f); p=mix(p,LEAP,ramp(f,TO-3,TO+7)); act(K,l,0,p); return hipof(K)
    h=fall(f); whole(K,airpose(f),h,rx(ramp(f,TO+16,TO+48)*2.55)); return h
@shot(-1,C1)
class Leap:                                                                        # "I jumped off this cliff"
    def act(s,f):
        sets('above'); day(1.25,6.0); waves(f); h=jumper(f); K.setface('bigHappy__' if f<TO-3 else 'laugh__' if f<TO+3 else 'scream__'); e=s.cam(f)[0]; keylight(e+A([2.5,-1,4]),h+A([0,0,1.5]),900,'#fff2e0',4); return dict(focus=8)
    def cam(s,f):
        y=keyf(f,[(-2,[5.4]),(TO,[-9.0])],'l')[0]-(0 if f<TO else (f-TO)*.555); z=lerp([CT+2.8],[CT+2.9],ramp(f,0,TO))[0]+2.6*ramp(f,TO-4,C1+4); h=fall(f) if f>TO else A([0,-.6+VX*(TO-f)/30,CT+2]); e=A([1.5-.5*ramp(f,0,30),y,z]); t=A([.1,h[1],lerp([CT+3.3],[h[2]+1.0],ramp(f,TO-4,TO+9))[0]]); return e,rot_(e,t,.03*math.sin(f*.2)),math.radians(57)
@shot(C1,C2)
class Over:                                                                        # "to see how deep"
    def act(s,f): sets('above'); day(); waves(f); jumper(f); K.setface('scream__'); h=fall(f); e=s.cam(f)[0]; keylight(e+A([-3,1,5]),h,2600,'#fff0dc',5); return dict(focus=14)
    def cam(s,f): h=fall(f); e,R_,a=ck(f,[(C1,(3.2,3.6,74.5),(.0,-16.5,60),66),(48,(2.4,-5.5,74.0),(-.4,-25,46),64),(C2,(1.2,-16.5,67.5),(-1.0,-37,24),62)],hand=1.2); c_=-R_[:,2]; d=nrm(h+A([0,0,1.0])-e); g=.62*ramp(f,C1,58); t=nrm(c_*(1-g)+d*g); return e,rot_(e,e+t*20,.03*math.sin(f*.13)),a
HB=lambda f: A([-10+.12*(f-C2),6,78-11.5*(f-C2)]) if f<IN else A([-10+.12*(f-C2)+5*(1-math.exp(-(f-IN)/16)),6,Z_IN-46*(1-math.exp(-(f-IN)*11.5/46/1.05))-.42*(f-IN)])
IN=69; Z_IN=78-11.5*(IN-C2)
@shot(C2,C3)
class Cut:                                                                         # "the ocean really goes."
    def act(s,f):
        sets('cut'); day(1.6,4.5,(-.35,-.75,.6)); waves(f); h=HB(f); p=DIVE if f<IN+6 else mix(DIVE,stroke(f),ramp(f,IN+8,IN+20)); whole(K,p,h,rx(-.10)@ry(2.62+.10*ramp(f,IN,IN+20))@rz(.35),SK); K.setface('scream__' if f<IN else 'nervous__'); keylight((h[0]-25,-70,h[2]+20),h,160000 if h[2]>0 else 90000,'#fff0dc',30)
        t=(f-(IN-2))/30; W_=[]
        for o,vx,vy,vz,r,d in DROPS:
            tt=t-d/30; z=vz*tt-135*tt*tt; on=tt>0 and z>-1; o.hide_render=not on
            if on: o.location=(-9.3+vx*tt,3+vy*tt,z); o.scale=(r*(1-.35*min(1,tt*1.4)),)*3
        g=f-(IN-1)
        if 0<=g<44:
            u=g/44; e=1-(1-u)**3; A_=1-u
            if g<26: v=g/26; hh=4+30*math.sin(math.pi*min(1,v*.75+.12)); W_+=[dict(kind='puff',c=(-9.3,4,hh*.42),r=(9+13*v,8,hh*.62),lo=(-36,-6,0),hi=(18,14,46),t=f/30,move=(0,0,-1.4),scale=9,amount=(1-v)**.8,soft=1.5,rag=3.4,k=.30,steps=30,lit=(1.0,1.02,1.04),shade=(.60,.72,.80))]
            W_+=[dict(kind='puff',c=(h[0]-3,5,h[2]*.5),r=(7+9*u,8,max(6,-h[2]*.62)),lo=(-40,2,-90),hi=(22,16,-.4),t=f/30,move=(0,0,-.9),scale=7,amount=.85*A_,soft=1.3,rag=3.6,k=.16,steps=34,lit=(.62,.95,1.0),shade=(.10,.42,.55))]
        return dict(focus=150,vols=W_,haze=dict(AIRH,d=5000,sea=dict(top=(.03,.42,.62),deep=(.001,.006,.020),dz=40,ds=130,rays=.9,rw=26,rz=70,y=0.,dim=.42,k=(.004,.001,.0005))))
    def cam(s,f): z=keyf(f,[(C2,[8]),(IN-1,[4]),(C3,[-66])])[0]; z-=.12*(f-C2); e=A([0,-150,z]); q=hit(f,IN,.012,5); return e,rot_(e,A([0,0,z]),q*math.sin(f*1.7))@rx(q*math.sin(f*2.3)),math.radians(62)
# ==== swimming down
S0=C3-6
def way(f): d=surge(f,.30)-surge(S0,.30); return A([HC[0]+1.6-1.0*ramp(f,S0,175),HC[1]+.4*math.sin(f*.03),-15-.335*d])       # his hips: always down, faster after every pull
def face_dir(f): return rx(-.10+.05*math.sin(f*.09))@ry(2.60+.10*math.sin(f*.05+1)-.12*ramp(f,165,200))@rz(.50-.12*math.sin(f*.07))
DVP=A([HC[0]-3.4,HC[1]+3.6,-39.5])
def diver(f):
    """comes up from the deep, sees Klerk go past, stops, shakes his head, points up and turns around"""
    t=f/30; u=ramp(f,104,138); up=ramp(f,166,176); z=lerp([-6.5],[0],u)[0]+.35*math.sin(t*2.2)+ .5*max(0,f-164)**2/(max(0,f-164)+26)*.62; k=.30*math.sin(f*.42)*(1-.45*ramp(f,130,142)+.45*up)
    p=lean(rest(),6); p=arm(arm(p,'L',(.55,-.75,-.25+.10*math.sin(t*3))),'R',(.55,-.75,-.30+.10*math.sin(t*3+1))); q=arm(p,'R',(.32,-.30,1.0+.0*t)); q=lean(q,-3); p=mix(p,q,ramp(f,140,150)-.35*(ramp(f,176,190))); w=DVP+A([-1.2*up*0,0,z]); p['lL']=_limb(k+.12,.05); p['lR']=_limb(-k+.12,-.05); yw=.75-.45*ramp(f,118,132); h=way(f); p=lookat(p,w-A([0,0,HIPZ]),yw,h+A([0,0,-1.5]),.9*ramp(f,112,124)*(1-ramp(f,160,170))); s_=12*math.sin((f-146)*.50)*(ramp(f,144,149)-ramp(f,162,167)); p=head(p,0,0) if False else p; p=dict(p); p['H']=p['H']@rz(s_*D2)
    whole(DV,p,w,rz(yw)@rx(.14*math.sin(t*1.3)-.10*up)); DV.setface('worried__'); hose(DV); return w
@shot(C3,C4)
class Down:                                                                        # "At 40 meters, normal divers turn around. I kept swimming."
    def act(s,f):
        sets('shaft'); deep(1-.25*ramp(f,C3,C4)); waves(f,46.); h=way(f); p=stroke(f,.30); p=head(p,-10+8*math.sin(f*.05)-20*(ramp(f,122,136)-ramp(f,150,164)),-20); whole(K,p,h,face_dir(f)); K.setface('nervous__b' if blink(f/30,3) else 'nervous__'+('r' if 124<f<156 else 'd' if f>172 else ''))
        w=diver(f); e=s.cam(f)[0]; keylight(e+A([-4,1.5,4]),h+A([0,0,-1.5]),2600*(1-.15*ramp(f,C3,C4)),'#f2fdff',4); keylight(w+A([-4,-9,5]),w,5200,'#d9f6ff',4,KEY2)
        BK.pose(f,lambda f0:way(f0)+face_dir(f0)@A([0,-.7,2.4]),lambda f0:f0>S0 and (f0%46)<15); BD.pose(f,lambda f0:DVP+A([.2,-.9,2.6+(0 if f0<164 else .5*(f0-164)**2/(f0-138)*.62)]),lambda f0:(f0%40)<13)
        FISH.pose(f,HC.tolist()+[-33] if False else (HC[0]+15-.16*(f-C3),HC[1]+15,-31+.02*(f-C3)),-math.pi/2+.1)
        return dict(focus=12,haze=dict(AIRH,d=1e6,sea=dict(top=(.09,1.25,1.7),deep=(.0,.004,.014),dz=22,ds=120,rays=1.8,rw=22,rz=90,dim=.15,k=(.010,.0025,.001))))
    def cam(s,f):
        h=way(f); g=ramp(f,166,C4); o=lerp(lerp((1.2,-13.2,-2.6),(.4,-13.4,-1.4),ramp(f,C3,140)),(1.0,-8.6,-2.7),g); t=lerp(lerp((.3,0,-.6),(-.25,0,-.2),ramp(f,C3,130)),(.5,0,-1.7),g); b_=way(f-3)*.5+way(f+3)*.5; e=b_+o; e[2]+=lerp([5],[0],ramp(f,C3-8,C3+22))[0]*0; tt=b_+t; t_=f/30; e=e+A([noise1(t_,5),0,noise1(t_,8)])*.10; return e,rot_(e,tt,.02*noise1(t_,2)+.05*g),math.radians(62)
LABELS[:]=[('Burj Khalifa',(12,20,-20),74,C3),('Mount Everest',(8,58,-91),74,C3)]
if G.get('steps'): q_=[runpose(f/4)[0].get('air',0) for f in range(-8,TO*4+1)]; tell('feet land at '+','.join('%.1f'%((i-8)/4) for i in range(1,len(q_)) if q_[i]==0 and q_[i-1]>0))
if G.get('labels'): labels(0,C4,G['labels'])
if G.get('check'): check(*G.get('range',(0,C4)))
