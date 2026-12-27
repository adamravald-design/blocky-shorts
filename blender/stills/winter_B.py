# Still B: Winter bends down through the gate and holds out one hand. Everybody steps back. Klerk looks at us.
src_=open(HERE+'/stills/winter_A.py',encoding='utf-8').read(); cut=lambda a,b:src_[src_.index(a):src_.index(b)]
G.setdefault('melt',(-112,-88))
exec(compile(cut('FAST=',"names=['dad'"),'winter_A_world','exec'))
KP=(-3.1,-117.5); k0=gh(*KP)
def look_at(P,p,loc,yaw,tgt):                                                      # turn the head towards a place
    d=rz(-yaw)@nrm(np.asarray(tgt,float)-(np.asarray(loc,float)+[0,0,4.6])); return head(p,math.degrees(math.atan2(d[0],-d[1])),-math.degrees(math.asin(d[2])))
names=['dad','dadout','mom','girl','tobias','may1','may2']; R.seed(14); fc=['shock__','scream__','worried__','nervous__','hollowShock__','grittedAngry__','shock__']; sp={n:[] for n in names}
for sd in(-1,1):
    for row in range(4):
        y=-100+R.uniform(0,3)
        while y<-24: n=R.choice(names); sp[n].append((sd*(11.5+row*3.8+R.uniform(-1.3,1.3)),y,-sd*.9+R.uniform(-.35,.35),R.uniform(.92,1.08)*(.72 if n=='girl' else 1))); y+=R.uniform(3,6.5)
for i,n in enumerate(names):
    P=Person(n); P.setface(fc[i]); q=rest(); q=arm(q,'L',(.25,-.55,.35) if i%2 else (.3,-.8,-.2)); q=arm(q,'R',(-.25,-.5,.45) if i%3 else (-.2,-.85,-.1)); q=lean(q,-9); crowd(P,q,sp[n])
NEAR=[('may1',(23,-86),.7,'hollowShock__',1)]
for n,(x_,y_),yw,f_,s_ in NEAR:
    P=Person(n,s_,n+'_near'); P.setface(f_); q=lean(arm(arm(rest(),'L',(.3,-.75,.55)),'R',(-.25,-.7,.5)),-12); L_=(x_,y_,gh(x_,y_)); q=look_at(P,q,L_,yw,(0,-96,16)); P.solve(q,L_,yw); P.apply()
K=Person('kit',1.0,'KLERK'); K.setface(G.get('kf','shock__')); q=rest(); q=lean(q,4); q=arm(q,'L',(.12,-.25,-1)); q=arm(q,'R',(-.12,-.2,-1)); L_=(KP[0],KP[1],k0); yw=G.get('kyaw',.35); q=look_at(K,q,L_,yw,(1,-150,7)); K.solve(q,L_,yw); K.apply()
GK=G.get('gk',4.2); GI=winter_giant(GK); gx,gy=G.get('gp',(5,-22)); g0=gh(gx,gy); A=np.array
SHO=A([gx+3,gy-20,g0+9.2*GK]); HD=A(G.get('hd',[gx+1.5,gy-34,g0+8.2*GK])); HAND=A(G.get('hand',[17.0,-90,4.6]))
GI.pose(foot=A([gx+2,gy+12,g0-1]),shoulder=SHO,headp=HD,look=A(G.get('gl',[KP[0]+1,KP[1]-8,k0+6])),hands={'L':dict(w=HAND,z=(-.86,-.50,.03),y=(-.12,-.22,.96),curl=(.10,.06,.10,.16,.0),spread=1.05,el=HAND+A([22,32,10])),'R':dict(w=A([gx-6.2*GK,gy-8,g0+3.0*GK]),z=(.1,-.25,-1),y=(.9,-.1,0),curl='claw')},mouth=0.0,soft=0.0,roll=G.get('roll',.10),t=0.0)
for n_,o_ in GI.o.items():
    if n_.startswith('neck'): o_.matrix_world=mu.Matrix.Translation(V(tuple(SHO*.55+HD*.45)))@mu.Matrix.Scale(GK*.85,4)
exec(compile(cut('# ---- things in the air','cam=bpy.data.cameras.new'),'winter_A_light','exec'))
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); cam.sensor_fit='VERTICAL'; cam.angle=math.radians(G.get('fov',58)); cam.clip_end=6000; cam.clip_start=.3; sc.camera=co; co.location=G.get('cam',(-.4,-135,k0+3.4)); co.rotation_euler=(V(G.get('look',(1.6,-60,k0+16.5)))-co.location).to_track_quat('-Z','Y').to_euler()
if G.get('dof',1): cam.dof.use_dof=True; cam.dof.focus_distance=(V((*KP,k0+4))-co.location).length; cam.dof.aperture_fstop=G.get('fstop',.12)*0+G.get('fs',.9)
HAZE=dict(c=G.get('hazec',(.60,.70,.82)),d=G.get('hazed',2300),h=G.get('hazeh',160))
