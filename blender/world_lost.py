# The world of `lost`: the high desert of Arizona by night, at dawn and by day, and a small ranch. After kit.py, realkit.py and rig.py. Z up; 1 unit is 24 cm.
# The desert lies around (0,0); the ranch around (0,-1000): its gate at y=-900, the house at y=-1010 looks at the gate (+Y). G['sites'] says which places a scene needs.
_d=open(HERE+'/world_deep.py',encoding='utf-8').read(); exec(compile(_d[:_d.index("ROCK=scan('cliffrock'")],'world_deep','exec')); SITES=G.get('sites'); need=lambda n:SITES is None or n in SITES; LOW=2 if G.get('fast') else 1
GATE=A([0.,-900.]); HOUSE=A([0.,-1010.]); TREE=A([60.,-60.]); WALLP=A([0.,16.]); RIDGE=230.0; CREST=A([200.,0.]); PILE=A([420.,60.])
_FLAT=[(0,2,34,34),(60,-58,24,26),(200,-20,20,26),(420,40,22,20),(0,-950,60,95),(24,-560,26,330),(0,-1010,60,40),(-46,60,20,20)]     # x, y, half sizes: quite flat where somebody acts
def gz(x,y):                                                                       # how high the ground is
    x,y=np.asarray(x,float),np.asarray(y,float); f=1.0
    for a,b_,r,s_ in _FLAT: q=np.maximum(np.abs(x-a)/r,np.abs(y-b_)/s_); f=f*(.10+.90*np.clip((q-1)/1.6,0,1)**2*(3-2*np.clip((q-1)/1.6,0,1)))
    z=(fbm(x/120+3.3,y/120+1.7,4,5)-.5)*34*f+(fbm(x/26,y/26,3,9)-.5)*2.6*(.25+.75*f); z=z+19*np.exp(-((y-RIDGE-6*np.sin(x/40))/30)**2)*np.exp(-(x/190)**4)*1.0; s=np.clip((y+10)/140,0,1); z=z+np.exp(-((x-200)/120)**4)*np.clip((y-14)/150,0,1.4)*34; return z
G0=lambda x,y:float(gz(x,y))
DES=scan('desert','dry_ground_rocks',15,'#e0bd97',1.12,.80,.35,snow=0,dirt=0,k2=('gravelly_sand',11),rough=.95,rv=None)
ROAD=scan('dirtroad','gravelly_sand',12,'#e8cfae',1.10,.70,.25,snow=0,dirt=0,rough=.95,rv=None)
def ground(cx,cy,hx,hy,cell=1.0,name='ground',m=None,lift=0.0): x=np.arange(cx-hx,cx+hx+cell*LOW,cell*LOW); y=np.arange(cy-hy,cy+hy+cell*LOW,cell*LOW); X,Y=np.meshgrid(x,y,indexing='ij'); return grid(name,X,Y,gz(X,Y)+lift-(.22*np.clip((5.4-np.abs(X-6*np.sin((Y+900)/60)*np.clip((Y+880)/60,0,1)))/1.2,0,1)*((Y>-993)&(Y<-761)) if name=='ranchg' else 0),m or DES)
q_=np.linspace(-1,1,240); q_=np.sign(q_)*np.abs(q_)**1.5*2600
_X,_Y=np.meshgrid(q_+100,q_-400,indexing='ij'); _Z=gz(_X,_Y)-.9; _Z=_Z-6*np.clip((np.hypot(_X-100,_Y+400)-1500)/900,0,1); FARG=grid('farground',_X,_Y,_Z,DES)
def leaf(a,sat=1.0,val=1.0,tint='#ffffff',only=None):                              # a scanned plant with its colours moved towards the dry high desert
    key=a+tint
    if key in SCANS: return SCANS[key]
    L=model(a)
    for me in L:
        for m in me.materials:
            nt=m.node_tree; b=nt.nodes.get('Principled BSDF'); bc=b.inputs['Base Color'].links if b else None
            if not bc or m.get('dry') or (only and not any(w in m.name.lower() for w in only)): continue
            m['dry']=1; h=node(nt,'ShaderNodeHueSaturation',i_Saturation=sat,i_Value=val); nt.links.new(bc[0].from_socket,h.inputs['Color']); nt.links.new(mixc(nt,1.0,h.outputs[0],srgb(tint),'MULTIPLY'),b.inputs['Base Color'])
            if b.inputs['Alpha'].links: m['cut']=1
    SCANS[key]=L; return L
JUN=[leaf('island_tree_02',.70,.80,'#e4f0dc'),leaf('island_tree_01',.70,.80,'#e4f0dc')]; BUSH=[leaf('searsia_burchellii',.55,2.2,'#e9efd6'),leaf('wild_rooibos_bush',.7,1.8,'#eadfb8')]; TUFT=leaf('grass_medium_01',.55,1.75,'#f3d79a'); SHR=leaf('shrub_04',.5,1.7,'#e6e6c4'); STN=leaf('namaqualand_stones_01',.9,1.0,'#e8d2b8'); TWIG=model('dry_branches_medium_01')
BOU=[model(n) for n in('namaqualand_boulder_02','namaqualand_boulder_04','boulder_01','namaqualand_boulder_05')]
def foot_(me): return min(v.co.z for v in me.vertices)
def split(L): return [[m,foot_(m)] for m in L]                                     # some scans hold several plants lying side by side: each one alone, brought to the middle
def singles(L):
    out=[]
    for m in L: v=np.array([p.co[:] for p in m.vertices]); c=(v.max(0)+v.min(0))/2; m2=m.copy(); m2.transform(mu.Matrix.Translation((-c[0],-c[1],-v[:,2].min()))); out.append(m2)
    return out
TUFT,SHR,STN,TWIG,BU2=[singles(q) for q in(TUFT,SHR,STN,TWIG,BUSH[1])]
def hgt(me): v=[p.co.z for p in me.vertices]; return max(v)-min(v)
HG={}
def plant(L,x,y,h,rg,sink=.04):                                                  # one of the list, `h` high
    me=rg.choice(L); q=HG.setdefault(me.name,hgt(me)); return put(me,(x,y,G0(x,y)-sink*h),rg.uniform(0,6.28),h/max(q,.02))
VEG=[]; CLEAR=[(0,0,20),(0,-900,16),(60,-58,9),(200,-10,14),(200,-34,14),(200,62,40),(200,125,60),(420,34,14),(-46,60,13),(0,-1010,26)]; LANE=[((0,-880),(0,-985),13),((60,-60),(0,-880),7),((60,-34),(60,-60),6),((-60,RIDGE),(60,RIDGE),12),((-30,4),(30,4),9),((0,-10),(0,-40),8),((200,-44),(200,40),9),((-46,40),(-46,66),6),((-70,-955),(-26,-955),12),((26,-955),(70,-955),12)]        # where nothing may grow: people, paws and the camera pass there
def free(x,y,r=0.):
    if any(math.hypot(x-a,y-b_)<q+r for a,b_,q in CLEAR): return False
    for (a,b_),(c,d),q in LANE:
        vx,vy=c-a,d-b_; u=clamp(((x-a)*vx+(y-b_)*vy)/(vx*vx+vy*vy)); 
        if math.hypot(x-a-u*vx,y-b_-u*vy)<q+r: return False
    return True
TREES=[]; NOTREE=[(0,195,50)]+[(-14*i,-22-37*i,20+3*i) for i in range(7)]+[(60-14*i,-84-37*i,20+3*i) for i in range(5)]                   # no trees in front of the searchers, nor in the way of the moonlight on the wall
def tree(x,y,s=5.0,kind=0,rot=0.0): L=JUN[kind]; o=put(L,(x,y,G0(x,y)-.05*s),rot,s); TREES.append((x,y,s)); return o
def scatter(cx,cy,R0,n=(26,60,420,90),seed=1,r0=10.):
    n=(n[0],n[1]*2,int(n[2]*3.2),n[3])                              # trees, bushes, grass, stones around a place
    rg=random.Random(seed); pos=lambda p=.6:(lambda a,d:(cx+d*math.cos(a),cy+d*math.sin(a)))(rg.uniform(0,6.283),r0+(R0-r0)*rg.random()**p); used=[]
    for _ in range(n[0]):
        x,y=pos(.55); s=rg.uniform(4.2,8.2)
        if free(x,y,s*1.7) and all(math.hypot(x-a,y-b_)>q for a,b_,q in NOTREE) and all(math.hypot(x-a,y-b_)>9 for a,b_ in used): tree(x,y,s,rg.randrange(2),rg.uniform(0,6.28)); used.append((x,y))
    for _ in range(n[1]):
        x,y=pos(.6); 
        if free(x,y,3): k=rg.random(); plant(SHR if k<.55 else BU2,x,y,rg.uniform(1.0,2.4),rg)
    for _ in range(n[2]):
        x,y=pos(.75)
        if free(x,y,-6) and vnoise(np.array(x/17.),np.array(y/17.),3)[0]>.36: plant(TUFT,x,y,rg.uniform(.7,1.7),rg)
    for _ in range(n[3]):
        x,y=pos(.7)
        if free(x,y,-3): put(rg.choice(STN),(x,y,G0(x,y)-.06),(rg.uniform(-.4,.4),rg.uniform(-.4,.4),rg.uniform(0,6.28)),rg.uniform(2,7))
SOLID=[]                                                                           # boulders as balls: (x, y, z, r) – nobody and no camera goes in there
def boulder(k,x,y,s,rot=0.0,z=None,tilt=(0,0)): me=BOU[k]; z=G0(x,y)-.12*s if z is None else z; v=np.array([p.co[:] for p in me[0].vertices]); r=float(np.abs(v[:,:2]).max())*s; SOLID.append((x,y,z+.35*s,r)); return put(me,(x,y,z),(tilt[0],tilt[1],rot),s)
# ==== places
if need('wall') or need('night'):
    # the rock wall behind the boy: pale sandstone, so that a shadow can be read on it
    WALLM=scan('wallrock','rock_face_03',24,'#e4d8cc',1.75,.42,.9,snow=0,dirt=.30,rv=None); u=np.linspace(-62,62,420//LOW); v=np.linspace(0,1,170//LOW); U,Vv=np.meshgrid(u,v,indexing='ij'); top=25+7*(fbm(U*.05+2,0*U,4,3)-.5)*2-16*np.clip((np.abs(U)-34)/28,0,1)**1.5; Zz=-3+(top+3)*Vv; bul=(fbm(U*.05,Zz*.05,5,12)-.5)*10*(.35+.65*np.clip((np.abs(U)-14)/14,0,1))+(fbm(U*.16,Zz*.42,4,14)-.5)*1.7; Yy=WALLP[1]-bul+.16*Zz+(np.abs(U)/44)**3*16; WALLO=grid('wall',U,Yy,Zz,WALLM); u2=np.linspace(0,1,40); U2,Q2=np.meshgrid(u,u2,indexing='ij'); tY=Yy[:,-1:]; tZ=Zz[:,-1:]; grid('walltop',U2,tY+Q2*40,tZ-Q2**1.4*(tZ+8)+(fbm(U2*.1,Q2*4,4,4)-.5)*3*np.clip(Q2*8,0,1),WALLM)
if need('night'): ground(0,10,130,130,1.0); scatter(0,-20,125,(16,60,420,110),3,18); boulder(1,-21,9,3.2,.7); boulder(0,24,8,3.0,2.1); boulder(3,17.5,6.5,2.6,.4)
if need('tree'): ground(60,-60,100,100,1.0,lift=.01); scatter(60,-60,95,(18,60,420,80),5,14); TR=tree(TREE[0],TREE[1],11.5,0,1.9); boulder(1,48,-70,2.6,.2); [put(TWIG[i%len(TWIG)],(60+a,-60+b_,G0(60+a,-60+b_)+.02),r,2.4) for i,(a,b_,r) in enumerate(((4.5,3,.4),(-5,1.5,2.2),(6.5,-4,1.0)))]
if need('crest'): ground(200,60,150,150,1.2); scatter(200,60,150,(34,80,420,60),7,16)
if need('pile'):
    ground(420,60,130,130,1.0); scatter(420,50,125,(34,60,420,90),9,16)
    for k,x,y,s,r,dz in((0,0,20,5.2,.3,0),(1,8.5,17,5.0,1.4,0),(2,-9.5,18,7.0,.5,0),(1,-3.5,15.5,4.0,2.4,0),(3,4.0,13.2,5.6,.9,0),(0,1.5,27,6.0,2.0,2.4),(2,-6,25,7.5,1.1,2.0),(3,-13,13,4.6,2.7,0),(3,13.5,12.5,4.2,.4,0),(1,16,24,5.5,.2,0)): boulder(k,420+x,60-20+y,s,r,G0(420+x,40+y)-.10*s+dz)
if need('ridge'): ground(0,RIDGE,200,90,1.2); scatter(0,RIDGE-10,170,(12,60,300,40),11,14)
if need('trail'): scatter(30,-470,360,(120,160,900,60),13,8); ground(30,-470,150,420,1.6,'trailg',lift=-.02)
if need('eyes'): ground(-46,70,70,70,1.0,lift=.02); scatter(-46,74,66,(0,40,200,30),15,14); [tree(-46+a,60+b_,s,k,r) for a,b_,s,k,r in((-13,9,7.5,0,.4),(12.5,8,8,1,2.),(-3,24,9,0,1.2),(9,27,8,1,.2),(-16,26,8,1,3.),(-24,14,7,0,5.),(25,20,8.5,0,2.4))]
# ---- mountains far away, all around: real ground from height data near Flagstaff and Seligman
MTM=scan('mountm','aerial_rocks_02',120,'#c9a98c',1.15,.7,3.0,snow=0,dirt=0,rough=1.0,rv=None)
def range_(name,cx,cy,turn,scale=.10,lift=1.6,cols=(-330,330),rows=(-330,330),drop=20,step=2):
    z=np.load(PH+'_dem/'+name+'.npz'); h,c0,r0,mp=z['h'],float(z['cx']),float(z['cy']),float(z['mpp']); r=np.arange(int(r0+rows[0]),int(r0+rows[1]),step*LOW); c=np.arange(int(c0+cols[0]),int(c0+cols[1]),step*LOW); r=r[(r>=0)&(r<h.shape[0])]; c=c[(c>=0)&(c<h.shape[1])]; H_=h[np.ix_(r,c)]; b0=np.percentile(H_,12); X=((c-c0)*mp*scale)[None]+0.*r[:,None]; Y=((r0-r)*mp*scale)[:,None]+0.*c[None]; e=np.minimum(1,np.minimum(np.minimum(X-X.min(),X.max()-X),np.minimum(Y-Y.min(),Y.max()-Y))/120); Q=(H_-b0)*scale*lift*e-drop; ca,sa=math.cos(turn),math.sin(turn); return grid('range'+name,cx+X*ca-Y*sa,cy+X*sa+Y*ca,Q,MTM)
range_('sfpeaks',260,2350,.5,.17,1.25); range_('aubrey',-1900,900,1.1,.14,3.4); range_('aubrey',2100,300,3.6,.14,3.6); range_('sfpeaks',-700,-3100,2.4,.15,1.0)
# ---- the ranch
OLDW=ownmat('oldwood','brown_planks_09',4,'#b79a7c',1.25,.55,.8,bump=.12,dirt=.5); GREYW=ownmat('greywood','brown_planks_09',3.4,'#b9afa2',1.5,.25,.85,bump=.12,dirt=.45); WHITEW=ownmat('whitewood','brown_planks_09',4.4,'#f0e8da',2.6,.18,.7,bump=.10,dirt=.45); TINR=ownmat('tinroof','rusty_metal_02',9,'#c79a80',1.2,.7,.5,.5,bump=.10,dirt=.2); DARKM=mat('darkm','#120c08',.95)[0]; GLS=mat('gls','#26323c',.08,Coat_Weight=1.0)[0]; WINL,WINB=(lambda t:(t[0],t[2]))(mat('winl','#ffcf8a',.3)); WINB.inputs['Emission Color'].default_value=srgb('#ffb45c'); WINB.inputs['Emission Strength'].default_value=0
DECK=2.6                                                                            # how high the porch floor is
def lit_windows(e): WINB.inputs['Emission Strength'].default_value=e
if need('ranch'):
    ground(0,-960,170,150,1.0,'ranchg'); scatter(0,-960,168,(30,60,520,60),17,20); X,Y=np.meshgrid(np.linspace(-1,1,14),np.linspace(-994,-760,240//LOW),indexing='ij'); w=6.2+1.2*(fbm(Y*.08,0*Y+X*0,3,5)-.5)*2; cx=6*np.sin((Y+900)/60)*np.clip((Y+880)/60,0,1); grid('drive',X*w+cx,Y,gz(X*w+cx,Y)+.05*(1-np.abs(X)**6)-.03-.10*np.exp(-((np.abs(X)-.52)/.12)**2)*1.0+.06*(fbm(X*4,Y*.8,3,2)-.5),ROAD)
    def fence(x0,y0,x1,y1,gap=6.0,seed=1):
        rg=random.Random(seed); L_=math.hypot(x1-x0,y1-y0); n=max(1,int(L_/gap)); a=math.atan2(y1-y0,x1-x0); b=B(); P=[(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n) for i in range(n+1)]
        for x,y in P: z=G0(x,y); b.box((x,y,z+1.5),(.42,.42,3.9),GREYW,(rg.uniform(-.05,.05),rg.uniform(-.05,.05),a))
        for (xa,ya),(xb,yb) in zip(P,P[1:]):
            za,zb=G0(xa,ya),G0(xb,yb); l=math.hypot(xb-xa,yb-ya)
            for h in(1.05,2.05,3.0): b.box(((xa+xb)/2-.24*math.sin(-a)*0,(ya+yb)/2,(za+zb)/2+h+rg.uniform(-.06,.06)),(l+.3,.15,.42),GREYW,(0,-math.atan2(zb-za,l)+rg.uniform(-.012,.012),a))
        return mk1(b,'fence')
    FENCES=[(-8,-900,-70,-900),(8,-900,70,-900),(-70,-900,-70,-1040),(70,-900,70,-1040)]; [fence(*q,seed=i) for i,q in enumerate(FENCES)]
    b=B(); g0=G0(0,-900); [b.box((s*7,-900,g0+5.6),(.95,.95,12.4),OLDW,(0,0,.1*s)) for s in(-1,1)]; b.box((0,-900,g0+11.6),(17.5,.8,.95),OLDW); b.box((0,-900,g0+12.45),(18.2,1.1,.28),OLDW); [b.box((s*5.6,-900,g0+10.4),(3.6,.4,.42),OLDW,(0,s*.80,0)) for s in(-1,1)]
    b.box((0,-900.05,g0+9.55),(6.0,.26,1.9),OLDW); [b.box((s*2.3,-900,g0+10.8),(.07,.07,1.0),IRON) for s in(-1,1)]; mk1(b,'gate'); st=put(text('RANCH',1.35,WHITEW,.10),(0,0,0))[0]; st.location=(0,-899.86,g0+9.55); st.rotation_euler=(math.pi/2,0,math.pi); s2=st.copy(); s2.location=(0,-900.24,g0+9.55); s2.rotation_euler=(math.pi/2,0,0); col.objects.link(s2)
    # the house: white boards, a deep porch on posts with a dark, cool space underneath
    hx,hy=HOUSE; hz=G0(hx,hy-8); W_,D_=30.,18.; b=B(); y1=hy-6; rg=random.Random(4)                # y1: front wall; the porch lies between y1 and y1+11
    for i in range(20): z=hz+DECK+.32+i*.62; b.box((hx,y1,z),(W_,.24,.64),WHITEW,(-.10,0,0)); [b.box((hx+s*W_/2,y1-D_/2,z),(.24,D_,.64),WHITEW) for s in(-1,1)]
    b.box((hx,y1-D_/2-.3,hz+DECK/2+6.3),(W_-.5,D_-.5,DECK+12.2),DARKM); b.box((hx,y1-D_/2,hz+DECK/2),(W_+.3,D_+.3,DECK),mat('found','#8b7c6c',.95)[0])
    for x in(-9.8,9.8): b.box((hx+x,y1+.10,hz+DECK+6.2),(4.6,.30,5.2),WINL); [b.box((hx+x+s*2.4,y1+.2,hz+DECK+6.2),(.42,.42,6.0),OLDW) for s in(-1,1)]; [b.box((hx+x,y1+.2,hz+DECK+6.2+s*2.75),(5.4,.42,.42),OLDW) for s in(-1,1)]; b.box((hx+x,y1+.26,hz+DECK+6.2),(.18,.2,5.2),OLDW); b.box((hx+x,y1+.26,hz+DECK+6.2),(4.6,.2,.18),OLDW)
    b.box((hx,y1+.14,hz+DECK+4.3),(4.4,.3,8.6),OLDW); b.box((hx,y1+.34,hz+DECK+6.3),(2.6,.12,3.0),WINL); b.box((hx+1.6,y1+.42,hz+DECK+4.1),(.24,.3,.24),IRON); [b.box((hx+s*2.45,y1+.24,hz+DECK+4.5),(.5,.42,9.2),WHITEW) for s in(-1,1)]; b.box((hx,y1+.24,hz+DECK+9.0),(5.6,.44,.55),WHITEW)
    PY=y1+11.0; n=24                                                               # the porch: boards, posts, rail, steps
    for i in range(n): b.box((hx,y1+.25+11*(i+.5)/n,hz+DECK-.11),(W_+2,11/n*.96,.22),GREYW,(0,0,rg.uniform(-.002,.002)))
    b.box((hx-9.4,PY-.12,hz+DECK-.50),(W_/2+1-6.0,.26,.62),GREYW); b.box((hx+9.4,PY-.12,hz+DECK-.50),(W_/2+1-6.0,.26,.62),GREYW); b.box((hx,PY-.12,hz+DECK-.42),(8.0,.26,.40),GREYW)
    for x in(-15.4,-9.4,-4.0,4.0,9.4,15.4): b.box((hx+x,PY-.5,hz+DECK/2-.3),(.62,.62,DECK+.6),OLDW); b.box((hx+x,PY-.5,hz+DECK+5.0),(.52,.52,10.0),WHITEW)
    for x0,x1 in((-15.4,-9.4),(-9.4,-4.0),(4.0,9.4),(9.4,15.4)): c=(x0+x1)/2; [b.box((hx+c,PY-.5,hz+DECK+h),(x1-x0-.4,.2,.26),WHITEW) for h in(1.0,3.0)]; [b.box((hx+x0+(x1-x0)*k/8,PY-.5,hz+DECK+2.0),(.14,.14,2.0),WHITEW) for k in range(1,8)]
    for k in range(3): b.box((hx,PY+.55+1.15*k,hz+DECK-.65*(k+1)-.10),(7.4,1.25,.20),GREYW); [b.box((hx+s*3.75,PY+.5+1.15*k,hz+(DECK-.65*(k+1))/2-.2),(.24,1.2,DECK-.65*(k+1)),GREYW) for s in(-1,1)]
    pr=math.atan2(2.6,12.6); 
    for i in range(34): b.box((hx-16.6+i*33.2/33,y1+5.6,hz+DECK+11.1-.0),(1.04,12.8/math.cos(pr)*1.0,.12),TINR,(-pr,0,0))
    b.box((hx,PY-.5,hz+DECK+9.95),(W_+2,.5,.6),WHITEW)
    rf=math.atan2(8.2,D_/2+1); [b.box((hx-16.6+i*33.2/33,y1-D_/2+s*(D_/2+.6)/2,hz+DECK+12.6+4.1),(1.04,(D_/2+1.6)/math.cos(rf),.14),TINR,(-s*rf,0,0)) for i in range(34) for s in(-1,1)]
    for s in(-1,1): b.add([(hx+s*W_/2,y1,hz+DECK+12.5),(hx+s*W_/2,y1-D_,hz+DECK+12.5),(hx+s*W_/2,y1-D_/2,hz+DECK+20.6)],[[0,1,2]],WHITEW)
    b.box((hx+9,y1-D_/2+3,hz+DECK+20),(2.4,2.4,7),mat('chim','#8a4a35',.9)[0]); mk1(b,'house'); UNDER=A([hx-6.6,PY-3.0,hz])                                 # the dark place under the porch, beside the steps
    # a barn, a water pump that turns in the wind, a trough, a hay stack
    b=B(); bx,by_=44.,-1000.; bz=G0(bx,by_)-.3; [b.box((bx-10.5+i*21/26,by_+9,bz+5.5),(.78,.3,11),RED) for i in range(27)]; [b.box((bx+s*10.6,by_-9+i*18/22,bz+5.5),(.3,.79,11),RED) for i in range(23) for s in(-1,1)]; b.box((bx,by_,bz+5),(20.6,17.4,10),DARKM); b.box((bx,by_+9.2,bz+4.4),(7.4,.3,8.8),DARKM); [b.box((bx+s*3.9,by_+9.36,bz+4.4),(.5,.3,8.9),WHITEW) for s in(-1,1)]; b.box((bx,by_+9.36,bz+8.9),(8.3,.3,.5),WHITEW)
    for k,(x0,z0,x1,z1) in enumerate(((-10.6,11,-7.4,17),(-7.4,17,0,20.4),(0,20.4,7.4,17),(7.4,17,10.6,11))): l=math.hypot(x1-x0,z1-z0); b.box((bx+(x0+x1)/2,by_,bz+(z0+z1)/2+.2),(l+.5,20.4,.35),TINR,(0,-math.atan2(z1-z0,x1-x0),0))
    [b.add([(bx-10.6,by_+s*9.05,bz+11),(bx-7.4,by_+s*9.05,bz+17),(bx,by_+s*9.05,bz+20.3),(bx+7.4,by_+s*9.05,bz+17),(bx+10.6,by_+s*9.05,bz+11)],[[0,1,2,3,4]],RED) for s in(-1,1)]; b.box((bx,by_+9.3,bz+14.6),(3.4,.3,3.6),DARKM); mk1(b,'barn')
    b=B(); wx,wy=-40.,-985.; wz=G0(wx,wy); H_=26.; [b.box((wx+sx*1.9*(1-.42),wy+sy*1.9*(1-.42),wz+H_/2),(.30,.30,H_*1.008),GREYW,(sy*.085,-sx*.085,0)) for sx in(-1,1) for sy in(-1,1)]
    for k in range(6): h=2.2+k*3.9; r=2.25*(1-h/H_)+.35; [b.box((wx+s*r,wy,wz+h),(.16,2*r,.16),GREYW) for s in(-1,1)]; [b.box((wx,wy+s*r,wz+h),(2*r,.16,.16),GREYW) for s in(-1,1)]
    b.box((wx,wy-1.8,wz+H_+.6),(.16,5.0,.16),IRON); b.quad([(wx,wy-4.2,wz+H_+.2),(wx,wy-6.8,wz+H_-.6),(wx,wy-6.8,wz+H_+2.0),(wx,wy-4.2,wz+H_+1.1)],TINR); mk1(b,'pump'); b=B(); MILLM=mat('millm','#c9ccd0',.35,Metallic=.8)[0]
    for i in range(16): a=i*math.pi/8; c,s=math.cos(a),math.sin(a); b.box((c*2.5,0,s*2.5),(2.9,.06,.72),MILLM,(.5*0,-a,0)); 
    b.cone((0,0,0),.4,.3,MILLM,12,ax=mu.Matrix.Rotation(math.pi/2,4,'X')); MILL=mk1(b,'mill'); MILLP=(wx,wy+.8,wz+H_+.6); MILL.location=MILLP
    b=B(); [b.box((-26,-990+s*1.6,G0(-26,-990)+.9),(8,.25,1.8),TINR) for s in(-1,1)]; [b.box((-26+s*4,-990,G0(-26,-990)+.9),(.25,3.4,1.8),TINR) for s in(-1,1)]; b.box((-26,-990,G0(-26,-990)+1.35),(7.7,3.1,.05),mat('wat','#1c3038',.03,Coat_Weight=1.0)[0]); mk1(b,'trough')
    HAY=ownmat('hay','forest_leaves_04',2.2,'#f0cf7c',2.2,.5,.9,bump=.25,dirt=.3); b=B(); [b.box((28+x,-1008+y,G0(28,-1008)+z),(4.4,2.4,2.0),HAY,(0,0,r)) for x,y,z,r in((0,0,1,.05),(4.8,.3,1,-.04),(2.2,.1,3.05,.1),(0,-3,1,0),(4.8,-3,1,.06))]; mk1(b,'hay')
