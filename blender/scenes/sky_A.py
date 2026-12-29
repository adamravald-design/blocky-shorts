# Three opening pictures for "How High Is The Sky?": picture 1 = A (from the grass: he has just left the ground), 2 = B (from above: he shoots up at us), 3 = C (cut open from the side, like the ocean film)
G['world']='world_sky.py'; G.setdefault('exp',.25); G.setdefault('sat',1.14)
# ==== world
A=np.array; FAST=G.get('fast',0); V_=int(FRM.split(',')[0].split('-')[0]); K=Person('kit',1.0,'KLERK'); jetpack(K,(6.4,.66) if V_!=2 else (7.5,.70)); HZ=dict(c=(.62,.78,.95),d=1500,h=160,skyk=.12)
sky(G.get('turn',40),G.get('sky',{1:1.9,2:1.3,3:1.5}[V_])); sun((-.50,-.62,.62),5.2); meadow(-3.0 if V_==3 else -900); town(-3.0 if V_==3 else -300.)
if V_==3: cutface(); tufts(500 if FAST else 1300,16,-2.6,34)
elif V_==1: tufts(500 if FAST else 1500,9,-6,30)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); cam.sensor_fit='VERTICAL'; cam.clip_end=20000; cam.clip_start=.1; sc.camera=co
def hang(p,hip,Rm): K.solve(p,(0,0,0),0,feet=False); T0=np.eye(4); T0[2,3]=-HIPZ; T1=np.eye(4); T1[:3,:3]=Rm; T1[:3,3]=hip; M=T1@T0; K.J={n:M@j for n,j in K.J.items()}; K.apply()
def look(e,t,fov): q=(V(tuple(t))-V(tuple(e))).to_track_quat('-Z','Y').to_matrix(); return A(e,float),A(q),math.radians(fov)
def flamelight(hip,e): lamp('POINT',(hip[0],hip[1]+.6,hip[2]-5.0),'#ff9a3c',e,1.2)
puff=lambda c,r,am,**k:dict(dict(kind='puff',c=c,r=r,lo=tuple(A(c,float)-A(r)*1.15),hi=tuple(A(c,float)+A(r)*1.15),t=.7,move=(0,0,-1.2),scale=3.2,amount=am,soft=1.5,rag=3.0,k=.9,steps=40,lit=(1.15,1.10,1.02),shade=(.52,.58,.70)),**k)
cloud=lambda c,r,am=1.0:puff(c,r,am,scale=max(r)*.62,k=.06*40/max(r),steps=30,soft=1.7,rag=2.0,lo=tuple(A(c,float)-A(r)*1.75),hi=tuple(A(c,float)+A(r)*1.75),lit=(1.45,1.42,1.38),shade=(.72,.80,.95))
CLOUDS1=[cloud((-120,420,150),(95,40,34)),cloud((130,520,250),(120,50,42)),cloud((-60,480,330),(80,40,26),.8)]; CLOUDS3=[cloud((-110,420,150),(80,40,28)),cloud((90,520,215),(95,50,30))]; CLOUDS2=[cloud((-150,330,150),(80,60,22)),cloud((120,420,170),(100,70,26)),cloud((20,560,120),(120,60,22),.8)]
def frame(f):
    D=dict(focus=12,haze=HZ,vols=[])
    if f==1:
        h=A(G.get('at',(-.3,0,5.6))); p=arm(arm(lean(rest(),-6),'L',(1,-.35,.55)),'R',(1,-.30,.28)); p['lL']=_limb(.55,.10); p['lR']=_limb(-.40,-.10); p=head(p,4,8); hang(p,h,rz(G.get('yaw',.22))@ry(.10)); K.setface(G.get('kf','bigHappy__')); flamelight(h,2600); lamp('AREA',(-4,-9,5),'#fff0dc',700,4,tuple(h+[0,0,2]))
        D['vols']=[puff((-4.2,1.5,.9),(4.6,4.2,1.7),1.0),puff((4.0,1.8,.9),(4.6,4.4,1.8),1.0),puff((0,4.5,1.2),(7,3.6,2.2),.9),puff((-8.5,2.5,.8),(4,3.5,1.6),.7),puff((8.8,3.0,.8),(4,3.5,1.7),.7),puff((-.1,1.0,.6),(2.4,2.2,1.1),1.0,lit=(2.6,1.5,.6),shade=(1.3,.6,.25))]+CLOUDS1
    elif f==2:
        h=A((0,0,G.get('z',95.))); p=arm(arm(lean(rest(),-4),'L',(1,-.25,.9)),'R',(1,-.2,.35)); p['lL']=_limb(.45,.12); p['lR']=_limb(-.35,-.12); p=head(p,-4,-34); hang(p,h,rx(G.get('tip',-.30))@ry(-.12)); K.setface(G.get('kf','scream__')); lamp('AREA',(-5,-9,h[2]+9),'#fff0dc',2200,4,tuple(h+[0,0,2]))
        D['vols']=CLOUDS2+[puff((3,38,3),(26,24,7),1.0,k=.5,scale=11.,steps=22)]; n=14; D['vols']+=[puff((1.1*math.sin(i*.8)*(1+i*.18),1.5+.18*i*i,h[2]-9-i*6.4),(1.5+.40*i,1.5+.40*i,4.8),1.0,k=.8,scale=4.0,steps=26) for i in range(n)]
    else:
        h=A(G.get('at',(-1.6,1.5,9.6))); p=arm(arm(lean(rest(),-5),'L',(1,-.3,.75)),'R',(1,-.3,.15)); p['lL']=_limb(.50,.10); p['lR']=_limb(-.45,-.10); p=head(p,-8,-4); hang(p,h,rz(.18)@ry(.10)); K.setface(G.get('kf','bigHappy__')); flamelight(h,2600); lamp('AREA',(-7,-12,11),'#fff0dc',1500,5,tuple(h+[0,0,2]))
        D['vols']=[puff((h[0]-.1,2.8,1.5),(2.0,1.6,2.6),1.0),puff((-4.9,2.8,1.1),(2.8,2.6,2.0),1.0),puff((1.6,2.8,1.1),(2.7,2.6,1.9),1.0),puff((-1.8,4.6,1.4),(5,2.6,2.3),.9),puff((-7.8,3.2,.8),(2.4,2.4,1.4),.8),puff((4.6,3.2,.8),(2.4,2.4,1.3),.8),puff((h[0]-.1,1.9,.7),(1.7,1.3,1.1),1.0,lit=(2.6,1.5,.6),shade=(1.3,.6,.25))]+CLOUDS3
    return D
def camera(f):
    if V_==1: return look(G.get('cam',(1.6,-8.6,2.1)),G.get('look',(0,0,6.3)),G.get('fov',66))
    if V_==2: h=G.get('z',95.); return look(G.get('cam',(1.0,-7.6,h+5.6)),G.get('look',(.3,.6,h+.4)),G.get('fov',84))
    return look(G.get('cam',(0,-25,6.4)),G.get('look',(0,0,6.4)),G.get('fov',54))
