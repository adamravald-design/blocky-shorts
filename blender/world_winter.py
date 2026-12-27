# The world of "Somebody Has To Walk Winter Home": a canyon town in autumn, a gate of two stone hands that hold each other, and winter on the other side. After kit.py and realkit.py.
import mathutils
D2R=math.pi/180
RNG=np.random.default_rng(11)
G['rocksat']={'namaqualand_cliff_02':(.8,1.0,'#f3e0c8'),'namaqualand_cliff_01':(.8,1.0,'#f3e0c8'),'rock_face_01':(.55,1.0,'#f5dcc0'),'mountainside':(.7,1.15,'#f0dcc4')}
STONE_W=scan('stone_warm','rock_face_03',26,'#e8c9a0',1.15,.75,.5,snow=.75,dirt=.75,edge=.45,k2=('large_sandstone_blocks_01',46),rv=None)
STONE_C=scan('stone_cold','rock_face_03',26,'#c3d3e6',1.35,.2,.5,snow=1.0,dirt=.7,edge=.45,k2=('large_sandstone_blocks_01',46),rv=None)
STONE_WB=scan('stone_warm_b','rock_face_03',22,'#e8c090',1.1,.8,.45,snow=.75,dirt=.8,k2=('large_sandstone_blocks_01',40),rv=(.62,1.3)); STONE_CB=scan('stone_cold_b','rock_face_03',22,'#b9cce2',1.2,.2,.45,snow=1.0,dirt=.8,k2=('large_sandstone_blocks_01',40),rv=(.6,1.25))
WALLS=scan('walls','large_sandstone_blocks_01',19,'#f3e3cc',1.35,.6,.3,dirt=.6)
SOIL=scan('soil','brown_mud_dry',34,'#f6e0bc',2.5,.72,.5,dirt=0,k2=('dirt',60),up=(.3,.55))
MOUNT=scan('mount','aerial_rocks_02',300,'#cdbfb0',1.0,.55,3.5,dirt=0,k2=('rock_face_03',420),all_over='height',up=(.50,.72))
PLAS=[scan('pl%d'%i,'plastered_wall_04',9,c,2.0,.55,.08,dirt=.45) for i,c in enumerate(('#e59a55','#f6dca8','#c4654a','#f0c063','#f3e6cc','#9fb09a','#f7ead0','#7098a0'))]
ROOFS=[scan('rf%d'%i,'clay_roof_tiles_02',11,c,1.9,.75,.1,dirt=.4) for i,c in enumerate(('#ff9f78','#e0745a','#b98a70','#7fa0b4'))]
TIMB=scan('timb','brown_planks_09',8,'#a98463',1.3,.7,.08,dirt=.4); TIML=scan('timl','brown_planks_09',8,'#ecd2ab',2.0,.6,.08,dirt=.4)
GLASS,_,_=mat('glass','#15202a',.12); LIT=glow('lit','#ffb45e',4)
FLAKE,_,_=mat('flake','#f4f8ff',.6)
CLOTHS=[mat('cl%d'%i,c,.85)[0] for i,c in enumerate(('#c8402e','#f1e8d6','#3e6d8e','#e2a53a','#7a9a5b'))]
# ---- houses with real parts: stone foot, jettied floors, timber, shutters, flower boxes, balconies, single roof tiles
def rhouse(seed,tower=False):
    R.seed(seed); b=B(); pl=PLAS[(0,1,3,4,5,6,7,1,2,4,3,0,6,5)[seed%14]]; rf=R.choice(ROOFS); w=R.uniform(8,13); d=R.uniform(8,11); fl=R.choice((2,3,3,4)); h=0; b.box((0,0,1.6),(w+.7,d+.7,5.2),WALLS); h=4.0
    if tower:
        r=R.uniform(3.6,5); H=R.uniform(20,34); n=14; b.cone((0,0,-2),r*1.12,6,WALLS,n,r2=r*1.04); b.cone((0,0,3.8),r,H-4,R.choice((WALLS,pl)),n,r2=r*.95); b.cone((0,0,H-1),r*1.0,1.4,TIMB,n,r2=r*1.3); b.cone((0,0,H+.4),r*1.22,5,pl,n,r2=r*1.22)
        for k in range(n): a=(k+.5)*2*math.pi/n; b.box((math.cos(a)*r*1.2,math.sin(a)*r*1.2,H+2.9),(.5,.35,5),TIMB,(0,0,a)); b.box((math.cos(a)*r*1.19,math.sin(a)*r*1.19,H+3),(.22,1.2,1.9),R.choice((GLASS,GLASS,LIT)),(0,0,a)) if k%2 else None
        L=r*1.9
        for j in range(9):
            u=j/9; rr=r*1.62*(1-u); n2=max(6,int(rr*5)); 
            for i in range(n2): a=(i+.5*(j%2))*2*math.pi/n2; b.box((math.cos(a)*rr*.96,math.sin(a)*rr*.96,H+5.4+u*L+.25),(1.6,2*math.pi*rr/n2*1.03,.22),rf,(0,.95,a),.03)
        b.cone((0,0,H+5.2),r*1.55,L*.98,rf,16); b.cone((0,0,H+5+L-.5),.16,3.2,IRON,6); b.quad([(0,0,H+L+6.4),(2.2,.5,H+L+6.2),(2.1,.4,H+L+7.4),(0,0,H+L+7.6)],R.choice(CLOTHS))
        for z in range(8,int(H)-2,6):
            for a in(-1.9,-1.2,.3,2.6): b.box((math.cos(a)*r,math.sin(a)*r,z),(.4,1.1,1.9),R.choice((GLASS,GLASS,LIT)),(0,0,a)); b.box((math.cos(a)*r*1.02,math.sin(a)*r*1.02,z-1.15),(.7,1.6,.3),TIML,(0,0,a))
        return b.obj('tower%d'%seed)
    def window(x,z,M,y,ww,hh):
        lit=R.random()<.3; b.box((x,y+.02,z),(ww,.16,hh),LIT if lit else GLASS,M=M); [b.box((x+s*ww/2,y-.14,z),(.24,.34,hh+.4),TIML,M=M) for s in(-1,1)]; [b.box((x,y-.14,z+s*hh/2),(ww+.4,.36,.24),TIML,M=M) for s in(-1,1)]; b.box((x,y-.08,z),(.1,.16,hh),TIML,M=M); b.box((x,y-.08,z+hh*.12),(ww,.16,.1),TIML,M=M)
        sh=R.choice((TIMB,TIML,PLAS[7],PLAS[2])); 
        if R.random()<.7: [b.box((x+s*(ww/2+.55),y-.16,z),(.82,.14,hh+.1),sh,(0,0,s*R.uniform(0,.35)),M=M) for s in(-1,1)]
        if R.random()<.45:
            b.box((x,y-.45,z-hh/2-.3),(ww+.3,.6,.42),TIMB,M=M); [b.blob((x+R.uniform(-.5,.5)*ww,y-.5,z-hh/2+.06),(.22,.2,.2),R.choice((CLOTHS[0],CLOTHS[3],CLOTHS[4],CLOTHS[4])),1,.5,3,M) for _ in range(9)]
    jet=0
    for f in range(fl):
        fh=6.2 if f else 6.6; ww,dd=w+jet,d+jet; up=f>0 or R.random()<.3; m=pl if up else R.choice((pl,WALLS)); b.box((0,0,h+fh/2),(ww,dd,fh),m); b.box((0,0,h+.05),(ww+.5,dd+.5,.5),TIMB)
        for side in range(4):
            L=ww if side%2==0 else dd; Q=mathutils.Matrix.Rotation(side*math.pi/2,4,'Z'); y=-(dd if side%2==0 else ww)/2
            if m is pl:
                n=max(2,int(L/2.9)); [b.box((-L/2+i*L/n,y-.08,h+fh/2),(.42,.3,fh),TIMB,M=Q) for i in range(n+1)]
                for i in range(n):
                    if R.random()<.35: b.box((-L/2+(i+.5)*L/n,y-.06,h+fh/2),(.3,.24,math.hypot(L/n,fh)*.93),TIMB,(0,R.choice((-1,1))*math.atan2(L/n,fh),0),M=Q)
            n=max(1,int(L/4.2))
            for i in range(n):
                if f==0 and side==0 and i==n//2: 
                    x=-L/2+(i+.5)*L/n; b.box((x,y-.1,h+1.9),(2.7,.3,5.6),TIMB,M=Q); b.box((x,y-.3,h+4.9),(3.7,.6,.5),TIML,M=Q); [b.box((x,y-.7-k*.8,h-1.0-k*.55),(3.6,1.0,.6),WALLS,M=Q) for k in range(5)]
                elif R.random()<.86: window(-L/2+(i+.5)*L/n,h+fh*.52,Q,y,1.7,2.4)
        if f>0 and R.random()<.4:
            y=-dd/2; b.box((0,y-1.2,h+.3),(ww*.7,2.4,.3),TIMB); n=int(ww*.7/.6); [b.box((-ww*.35+(i+.5)*.6,y-2.3,h+1.4),(.14,.14,2.0),TIML) for i in range(n)]; b.box((0,y-2.3,h+2.4),(ww*.72,.26,.22),TIML); [b.box((s*ww*.3,y-.9,h-.9),(.3,2.2,.3),TIMB,(.8,0,0)) for s in(-1,1)]
            [b.quad([(x,y-2.45,h+2.5),(x+1.5,y-2.45,h+2.5),(x+1.45,y-2.6,h+.5),(x+.05,y-2.55,h+.4)],R.choice(CLOTHS)) for x in(-2.4,.4) if R.random()<.6]
        h+=fh; jet+=R.choice((0,.8,1.1))
    ww,dd=w+jet+1.6,d+jet; ri=dd*R.uniform(.5,.72); sl=math.hypot(dd/2+1,ri*(dd/2+1)/(dd/2)); an=math.atan2(ri,dd/2)
    b.add([(-ww/2+.8,-dd/2,h),(-ww/2+.8,dd/2,h),(-ww/2+.8,0,h+ri),(ww/2-.8,-dd/2,h),(ww/2-.8,dd/2,h),(ww/2-.8,0,h+ri)],[[0,2,1],[3,4,5],[0,1,4,3],[0,3,5,2],[1,2,5,4]],pl); nx=int(ww/.95); ny=int(sl/.95)
    for s in(-1,1):
        for j in range(ny):
            t=(j+.5)/ny; y=(dd/2+1)*t
            for i in range(nx): b.box((-ww/2+(i+.5)*ww/nx,s*y,h+ri-ri*y/(dd/2)+.28),(ww/nx*.98,sl/ny*1.22,.2),rf,(s*-an-(s*.07),0,0),.045)
        for x in(-1,1): b.box((x*(ww/2),s*(dd/2+1)/2,h+ri-ri*(dd/2+1)/dd+.1),(.3,sl,.55),TIML,(s*-an,0,0))
    [b.box((-ww/2+(i+.5)*ww/nx,0,h+ri+.42),(ww/nx*.95,.8,.3),rf,j=.04) for i in range(nx)]
    for s in(-1,1): window(0,h+ri*.36,mathutils.Matrix.Rotation(s*math.pi/2,4,'Z'),-(ww/2-.8),1.5,2.0)
    cx=R.choice((-1,1))*ww*.28; b.box((cx,dd*.18,h+ri*.85+1),(1.7,1.7,6.5),WALLS); b.box((cx,dd*.18,h+ri*.85+4.2),(2.1,2.1,.5),WALLS); [b.cone((cx+s*.4,dd*.18,h+ri*.85+4.4),.3,.9,ROOFS[0],8,r2=.25) for s in(-1,1)]
    if R.random()<.6:                                                            # dormer
        x=-cx*.7; y=-dd*.3; z=h+ri*.42; b.box((x,y,z+.9),(2.6,2.6,2.6),pl); window(x,z+1.0,None,y-1.32,1.3,1.5); [b.box((x+s*.95,y-.1,z+2.7),(2.3,3.4,.2),rf,(0,s*.75,0)) for s in(-1,1)]
    return b.obj('rh%d'%seed)
# ---- autumn trees
def atree(seed,H=16):
    R.seed(seed); b=B(); rg=np.random.default_rng(seed); tips=[]
    def br(p,d,L,r,lv):
        for k in range(3): q=p+d*L/3; ax=(q-p).to_track_quat('Z','Y').to_matrix().to_4x4(); b.cone(p,r*(1-k*.12),L/3*1.06,TIMB,7,ax=ax,r2=r*(1-(k+1)*.12)); p=q; d=(d+V([R.uniform(-.18,.18) for _ in range(3)])).normalized()
        if lv==0: tips.append(p); return
        for i in range(R.choice((3,4))): dd=(d*.75+V((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-.1,.7)))*.85).normalized(); br(p,dd,L*R.uniform(.6,.78),r*.58,lv-1); tips.append(p+dd*L*.5) if lv<3 else None
    br(V((0,0,-.4)),V((0,0,1)),H*.36,H*.032,3); n=len(tips); C=np.array(tips); N_=5200; c=C[rg.integers(0,n,N_)]+rg.normal(0,H*.052,(N_,3)); u=rg.normal(size=(N_,3)); u/=np.linalg.norm(u,axis=1,keepdims=True); v=np.cross(u,rg.normal(size=(N_,3))); v/=np.linalg.norm(v,axis=1,keepdims=True); s=rg.uniform(.16,.34,(N_,1))*H/16
    q=np.stack([c-u*s,c-v*s*.7,c+u*s,c+v*s*.7],1).reshape(-1,3); o=len(b.v); b.v+=list(map(tuple,q)); k=b.mi(LEAF[seed%len(LEAF)]); b.f+=[[o+4*i+j for j in range(4)] for i in range(N_)]; b.m+=[k]*N_; b.r+=list(rg.uniform(0,1,N_)); return b.obj('at%d'%seed,smooth=True)
def leafm(n,c1,c2,c3):
    m,nt,b=mat(n,c1,.6); at=node(nt,'ShaderNodeAttribute',attribute_name='rnd'); r=node(nt,'ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=srgb(c1); e[1].color=srgb(c3); q=e.new(.5); q.color=srgb(c2); nt.links.new(at.outputs['Fac'],r.inputs[0]); g_=node(nt,'ShaderNodeNewGeometry'); q_=node(nt,'ShaderNodeSeparateXYZ'); nt.links.new(g_.outputs['Position'],q_.inputs[0]); nz=node(nt,'ShaderNodeTexNoise',i_Scale=.09,i_Detail=8,i_Roughness=.65); nt.links.new(g_.outputs['Position'],nz.inputs['Vector']); fz=frostline(nt,M2(nt,'ADD',M2(nt,'ADD',q_.outputs[1],M2(nt,'MULTIPLY_ADD',nz.outputs[0],60,-30)),M2(nt,'MULTIPLY',q_.outputs[0],.35)),g_.outputs['Position']); r2=mixc(nt,M2(nt,'MULTIPLY',fz,.86),r.outputs[0],srgb('#e9f1fb')); nt.links.new(r2,b.inputs['Base Color']); b.inputs['Transmission Weight'].default_value=0; b.inputs['Subsurface Weight'].default_value=0
    t=node(nt,'ShaderNodeBsdfTranslucent'); nt.links.new(r2,t.inputs[0]); mx=node(nt,'ShaderNodeMixShader'); mx.inputs[0].default_value=.4; nt.links.new(b.outputs[0],mx.inputs[1]); nt.links.new(t.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0]); return m
LEAF=[leafm('lf0','#c2410f','#e07a1c','#e9ad2e'),leafm('lf1','#d98e1a','#ecc040','#b9661a'),leafm('lf2','#8f1f14','#c8391c','#e06a24')]
# ---- the gate: two arms of stone blocks, two hands that hold each other
def column(b,P0,P1,w0,d0,w1,d1,m,bh=5.0,bw=6.5):
    P0,P1=V(P0),V(P1); ax=(P1-P0); L=ax.length; q=ax.to_track_quat('Z','Y').to_matrix().to_4x4(); X=q.inverted()@V((1,0,0)); T=mathutils.Matrix.Translation(P0)@q@mathutils.Matrix.Rotation(math.atan2(X.y,X.x),4,'Z'); n=int(L/bh)
    for k in range(n):
        u=(k+.5)/n; w,d=w0+(w1-w0)*u,d0+(d1-d0)*u; hh=L/n; ring=0
        b.box((0,0,(k+.5)*hh),(w-3,d-3,hh+.4),m,M=T)
        for side in range(4):
            LL=(w if side%2==0 else d); c=max(2,round(LL/bw)); Q=T@mathutils.Matrix.Rotation(side*math.pi/2,4,'Z'); y=-(d if side%2==0 else w)/2; e=[-LL/2]+[-LL/2+(i+(.5 if k%2 else 0)*(0<i<c)+R.uniform(-.12,.12)*(0<i<c))*LL/c for i in range(1,c+1)]; e[-1]=LL/2; e=sorted(e)
            for i in range(len(e)-1):
                ww=e[i+1]-e[i]
                if ww<.6: continue
                b.box(((e[i]+e[i+1])/2,y+1.4-R.uniform(-.25,.35)-(0 if R.random()<.95 else -1),(k+.5)*hh),(ww-.12,3.6,hh-.12),m,(R.uniform(-.012,.012),0,R.uniform(-.012,.012)),M=Q)
    return T,L
def chunk(name,parts,m,vox=.42,amp=.5,seed=3):
    """big carved pieces melted into one stone, then weathered: soft wear, chips, cracks"""
    b=B(); [b.box(c,s,m,r) for c,s,r in parts]; me=b.obj(name,False); o=put(me,(0,0,0))[0]; md=o.modifiers.new('bv','BEVEL'); md.width=.9; md.segments=3; md=o.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=vox; md.use_smooth_shade=True; md=o.modifiers.new('s','SMOOTH'); md.iterations=4; md.factor=.6
    dg=bpy.context.evaluated_depsgraph_get(); m2=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=m2; n=len(m2.vertices); co=np.zeros(n*3); m2.vertices.foreach_get('co',co); co=co.reshape(-1,3); no=np.zeros(n*3); m2.vertices.foreach_get('normal',no); no=no.reshape(-1,3)
    A=(fbm(co[:,0]*.16+co[:,1]*.11,co[:,2]*.16-co[:,1]*.13,6,seed)-.5)*2; c=np.abs(fbm(co[:,0]*.10+co[:,1]*.07+9,co[:,2]*.10+co[:,1]*.09,5,seed+9)-.5); crack=np.exp(-(c/.010)**2); ch=np.clip(fbm(co[:,0]*.3+co[:,1]*.2,co[:,2]*.3+4+co[:,1]*.25,4,seed+20)-.60,0,1)*5
    co+=no*(A*amp-crack*.55-ch*.9)[:,None]; m2.vertices.foreach_set('co',co.astype(np.float32).ravel()); m2.materials.clear(); m2.materials.append(m); m2.update(); return o
def gate():
    R.seed(4); b=B(); column(b,(56,4,-6),(29,2,107),38,34,23,21,STONE_CB,6.2,8); column(b,(-54,4,-6),(-26,2,105),29,27,17,16,STONE_WB,5.0,6.5)
    # cuffs: thick rings with a band of relief
    def cuff(P0,P1,u,w,d,h,m,sg):
        P0,P1=V(P0),V(P1); ax=(P1-P0); q=ax.to_track_quat('Z','Y').to_matrix().to_4x4(); X=q.inverted()@V((1,0,0)); T=mathutils.Matrix.Translation(P0.lerp(P1,u))@q@mathutils.Matrix.Rotation(math.atan2(X.y,X.x),4,'Z')
        for z,k in((-h/2,1.10),(h/2,1.10)): column_ring(b,T,z,w*k,d*k,2.4,m)
        b.box((0,0,0),(w,d,h),m,M=T); n=int(w/4.4)
        for i in range(n):
            x=-w/2+(i+.5)*w/n
            if sg>0: [b.box((x,-d/2-.3,0),(.8,1.6,h*.55),m,(0,a,0),M=T) for a in(0,1.047,-1.047)]                        # snow star
            else: b.box((x,-d/2-.3,0),(2.5,1.6,2.5),m,(0,.785,0),M=T); b.box((x,-d/2-.8,0),(1.3,1.6,1.3),m,(0,.785,0),M=T)   # knitted diamond
    def column_ring(b,T,z,w,d,h,m): 
        for side in range(4): L=(w if side%2==0 else d); Q=T@mathutils.Matrix.Rotation(side*math.pi/2,4,'Z'); y=-(d if side%2==0 else w)/2; n=max(3,int(L/4)); [b.box((-L/2+(i+.5)*L/n,y+1,z),(L/n-.1,3.4,h),m,j=.08,M=Q) for i in range(n)]
    cuff((56,4,-6),(29,2,107),.80,30,28,10,STONE_CB,1); cuff((-54,4,-6),(-26,2,105),.80,22.5,21.5,8,STONE_WB,-1)
    # round carved shields on the forearms
    for sx,x,z,r,m,y in((1,46.5,34,10,STONE_CB,-13.6),(-1,-43.5,34,8,STONE_WB,-9.6)):
        for i in range(28): a=i*2*math.pi/28; b.box((x+math.cos(a)*r,y-1.2,z+math.sin(a)*r),(2.0,4.2,2*math.pi*r/28*.98),m,(0,-a,0))
        b.box((x,y+.2,z),(r*1.7,3,r*1.7),m,(0,.4,0)); b.box((x,y+.2,z),(r*1.7,3,r*1.7),m,(0,1.18,0))
        if sx>0:
            for k in range(6): a=k*math.pi/3; b.box((x+math.cos(a)*r*.4,y-1.6,z+math.sin(a)*r*.4),(r*.84,3,1.2),m,(0,-a,0)); [b.box((x+math.cos(a)*r*.55+math.cos(a+s*.9)*1.6,y-1.6,z+math.sin(a)*r*.55+math.sin(a+s*.9)*1.6),(3.4,2.6,.9),m,(0,-(a+s*.9),0)) for s in(-1,1)]
        else: b.box((x,y-1.4,z),(r*.7,3.4,r*.7),m,(0,.785,0)); [b.box((x+math.cos(a)*r*.68,y-1.4,z+math.sin(a)*r*.68),(r*.42,3,1.3),m,(0,-a,0)) for a in [k*math.pi/4 for k in range(8)]]
    put(b.obj('gate_arms'),(0,0,0))
    # hands: fingers are bent bars that melt together. Winter's (right, big) folds over the small one (left)
    def bar(p,q,w,h):
        p,q=V(p),V(q); a=q-p; return (tuple((p+q)/2),(a.length+w*.55,w,h),tuple(a.to_track_quat('X','Z').to_euler()))
    def finger(pts,w,h,taper=.86):
        o=[]
        for i in range(len(pts)-1): k=taper**i; o.append(bar(pts[i],pts[i+1],w*k,h*k))
        for i in range(1,len(pts)-1): k=taper**i; c=V(pts[i]); o.append((tuple(c+V((0,-.5,0))),(w*k*1.12,w*k*1.12,h*k*1.05),(0,.785,0)))        # knuckles
        return o
    P=[bar((31,2,102),(20,2,117),20,21),((18.5,1.5,118),(20,14,27),(0,-.30,0)),((10,-3,121),(9,11,27),(0,-.12,0))]
    for i,(l,z) in enumerate(((0,131.5),(1.6,124.2),(.8,116.8),(-1.6,109.8))): P+=finger([(12,-6.4,z),(1.5-l*.4,-11.2,z-.8),(-11-l,-10.6,z-2.2),(-17.5-l,-4.6,z-3.2),(-18-l,2,z-3.8)],7.0,6.5,.95)
    P+=finger([(20,-2,130),(12.5,-7,138.5),(1.5,-8.6,139.5),(-6,-7.2,136.5)],8.2,8.2,.92); chunk('hand_big',P,STONE_C,.38,.42,3)
    Q=[bar((-28,2,100),(-22,2,112),15.5,16),((-19,2,114),(17,11,19),(0,.30,0)),((-9,3,116),(15,9,19),(0,.1,0))]
    for i,z in enumerate((124,118.4,113,108)): Q+=finger([(-3,5,z),(8,9.5,z),(17,11.5,z-1),(22,8,z-1.5)],5.4,5.1,.93)
    Q+=finger([(-20,-2,122),(-19,-6,130),(-13,-8,136)],6.4,6.4,.9); chunk('hand_small',Q,STONE_W,.34,.35,7)
    # ice and snow on winter's hand
    R.seed(8); b=B(); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()                # icicles grow from the real underside of the hand
    for _ in range(420):
        x,y=R.uniform(-16,34),R.uniform(-13,9); hit,p,n,_i,_o,_m=sc.ray_cast(dg,V((x,y,70)),V((0,0,1)))
        if hit and p.z<128 and n.z<-.25: L=R.uniform(1.5,13)*R.random()**.9+.8; b.cone((p.x,p.y,p.z+.5),.16+L*.055,-L,ICE,8,r2=.02)
    put(b.obj('gate_ice'),(0,0,0))

FURM=bpy.data.materials.new('frosthair'); FURM.use_nodes=True; _n=FURM.node_tree; _b=_n.nodes['Principled BSDF']; _b.inputs['Roughness'].default_value=.42; _b.inputs['Subsurface Weight'].default_value=.3; _b.inputs['Specular IOR Level'].default_value=.6; _a=node(_n,'ShaderNodeAttribute',attribute_name='tone'); _n.links.new(_a.outputs['Color'],_b.inputs['Base Color'])
def winter_giant(k=4.0):
    """the frost giant with real joints (giant.py), taken from the saved world"""
    global frm; src=G['dir']+'/world.blend'; bf=set(bpy.data.objects)
    with bpy.data.libraries.load(src,link=False) as (a,b_): b_.objects=[n for n in a.objects if n.startswith('G_')]
    for o in b_.objects: 
        if o: col.objects.link(o)
    exec(compile(open(HERE+'/giant.py',encoding='utf-8').read(),'giant.py','exec'),globals()); return Giant({q:v for q,v in np.load(G['dir']+'/faces.npz').items()},fur=G.get('fur',9000),k=k)
