# The world of "How High Is The Sky?": a small sunny town on a meadow, the ground cut open in front, a jetpack with fire. After kit.py, realkit.py and rig.py.
# The ground is z=0, the town lies towards +Y, the cut face looks to -Y. 1 unit is 24 cm (Klerk is 5.3 high).
exec(compile(open(HERE+'/world_deep.py',encoding='utf-8').read(),'world_deep.py','exec'))
_s=open(HERE+'/world_bus.py',encoding='utf-8').read(); _i=_s.index('def firs('); exec(compile(_s[_i:_s.index('\ndef ',_i+5)],'firs','exec'))
# ==== fire: a long drop that burns white at the nozzle and dies out red; mesh is 1 long (z 0 .. -1) and 1 wide
def firemat(n,c0,c1,c2,e,a=1.0,seed=0.0):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links; P=node(nt,'ShaderNodeTexCoord').outputs['Object']; sp=node(nt,'ShaderNodeSeparateXYZ'); L.new(P,sp.inputs[0]); t=M2(nt,'MULTIPLY',sp.outputs[2],-1.0)
    mp=node(nt,'ShaderNodeMapping'); mp.name='flow'; mp.inputs['Scale'].default_value=(2.6,2.6,1.5); mp.inputs['Location'].default_value=(seed,seed*2,0); L.new(P,mp.inputs[0]); nz=node(nt,'ShaderNodeTexNoise',i_Scale=1.5,i_Detail=4); L.new(mp.outputs[0],nz.inputs['Vector']); q=M2(nt,'ADD',t,M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',nz.outputs[0],.5),.75))
    c=mixc(nt,ramp2(nt,q,.0,.38),srgb(c0),srgb(c1)); c=mixc(nt,ramp2(nt,q,.35,.95),c,srgb(c2)); lw=node(nt,'ShaderNodeLayerWeight',i_Blend=.5); f=M2(nt,'POWER',M2(nt,'SUBTRACT',1.0,lw.outputs['Facing']),1.3); al=M2(nt,'MULTIPLY',M2(nt,'MULTIPLY',f,M2(nt,'SUBTRACT',1.0,ramp2(nt,q,.45,1.0))),a)
    E=node(nt,'ShaderNodeEmission'); L.new(c,E.inputs[0]); L.new(M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',1.25,ramp2(nt,q,0,.9)),e),E.inputs[1]); T=node(nt,'ShaderNodeBsdfTransparent'); X=node(nt,'ShaderNodeMixShader'); L.new(al,X.inputs[0]); L.new(T.outputs[0],X.inputs[1]); L.new(E.outputs[0],X.inputs[2]); L.new(X.outputs[0],node(nt,'ShaderNodeOutputMaterial').inputs[0]); return m
def flamemesh(n,m,w0=.55):
    u=np.linspace(0,1,40); a=np.linspace(0,2*np.pi,33); r=(w0+(1-w0)*np.sin(np.minimum(u/.30,1)*np.pi/2))*np.clip(1-u,0,1)**.62; U,T=np.meshgrid(u,a,indexing='ij'); R_=r[:,None]*np.ones_like(T); o=grid(n,R_*np.cos(T),R_*np.sin(T),-U,m); me=o.data; bpy.data.objects.remove(o); return me
FIREO=flamemesh('fireout',firemat('fireo','#ffd04a','#ff7a10','#d82a04',9,.85,1.0)); FIREI=flamemesh('firein',firemat('firei','#ffffff','#fff2b0','#ffa020',26,1.0,4.0),.7)
# ==== the jetpack: two fat red tanks with white bands, steel nozzles, small wings, a belt in front
JR=ownmat('jetred','plastered_wall_04',4,'#e0261c',1.9,.0,.24,bump=.015,wear=('rusty_metal_02',(.72,.82)),dirt=.35,coat=.9); JW=ownmat('jetwhite','plastered_wall_04',4,'#f4f1ea',1.7,.0,.30,bump=.015,dirt=.35,coat=.7); JS=ownmat('jetsteel','rusty_metal_02',4,'#a5abb3',1.1,.2,.28,metal=.9,bump=.03); JD=mat('jetdark','#17181c',.55)[0]; JY=glow('jety','#ffb52a',4)
TX=.86; TY=1.26
def jetpack(P,flame=(5.2,.62)):
    b=B()
    for s in(-1,1):
        x=s*TX; b.cone((x,TY,1.75),.56,2.35,JR,28,r2=.56); b.blob((x,TY,4.10),(.56,.56,.62),JR,3,0); [b.cone((x,TY,z),.585,.26,JW,28,r2=.585) for z in(2.15,3.55)]; b.cone((x,TY,4.60),.10,.26,JS,12,r2=.05)
        b.cone((x,TY,1.30),.30,.46,JD,20,r2=.44); b.cone((x,TY,.78),.60,.62,JS,28,r2=.32); b.cone((x,TY,.74),.62,.10,JD,28,r2=.62)
        w=[(x+s*.50,TY-.07,3.3),(x+s*.50,TY-.07,2.0),(x+s*1.45,TY-.07,1.45),(x+s*1.45,TY-.07,1.95)]; W2=[(p[0],p[1]+.16,p[2]) for p in w]; b.add(w+W2,[[0,1,2,3],[7,6,5,4],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]],JW)
    b.box((0,.86,3.0),(1.0,.95,1.5),JD); b.box((0,TY+.24,3.05),(.62,.12,.62),JS); b.cone((0,TY+.28,3.05),.2,.1,JY,16,ax=mu.Matrix.Rotation(-math.pi/2,4,'X'))
    for s in(-1,1): b.box((s*.66,-.50,3.05),(.24,.12,1.95),JD); b.box((s*.66,.34,4.00),(.24,1.8,.10),JD)
    b.box((0,-.51,2.55),(2.04,.13,.26),JD); b.box((0,-.60,2.55),(.42,.10,.38),JY.copy() if 0 else JS); P.add('torso',b.obj('jetpack') and mk1(b,'jetpack')); P.fire=[]
    for s in(-1,1):
        for me,k in((FIREO,1.0),(FIREI,.52)): o=put(me,(0,0,0))[0]; o.visible_shadow=False; M=np.diag([flame[1]*(1 if k==1 else .62),flame[1]*(1 if k==1 else .62),flame[0]*k,1.]); M[:3,3]=(s*TX,TY,.74); P.add('torso',o,M); P.fire.append((o,s,k))
    return P
# ==== the town
HW=[ownmat('hw%d'%i,'plastered_wall_04',9,c,1.75,.0,.85,bump=.05,dirt=.45) for i,c in enumerate(('#ffe2a8','#f7b7a0','#bfe0e8','#fff6e6','#c9dfa8','#f3c969'))]; ROOFR=ownmat('roofr','clay_roof_tiles_02',9,'#ffb79a',1.5,1.15,.75,bump=.35,dirt=.35); ROOFG=ownmat('roofg','grey_roof_tiles_02',9,'#9fb4c8',1.25,.7,.7,bump=.35,dirt=.35); TRIM=ownmat('trimw','plastered_wall_04',5,'#ffffff',1.8,.0,.6,bump=.02,dirt=.35); DOORM=[ownmat('door%d'%i,'brown_planks_09',4,c,1.5,.6,.55,bump=.06,dirt=.35) for i,c in enumerate(('#c8402c','#2f7f8c','#e2a02e'))]; PANEM=mat('panew','#4f86a8',.06,Coat_Weight=1.0)[0]; BRK=ownmat('chim','castle_brick_broken_06',5,'#d98d74',1.3,.9,.85,bump=.2,dirt=.4)
def toyhouse(i):
    b=B(); w,d,h,r=[(15,12,9.5,7),(13,13,12,6.5),(18,12,9,7.5),(12,11,14,6),(16,14,10,8),(14,12,9,8)][i%6]; W_=HW[i%6]; RF=ROOFR if i%3!=2 else ROOFG; o=1.1
    b.box((0,0,h/2),(w,d,h),W_); b.box((0,0,.45),(w+.4,d+.4,.9),BRK); [b.add([(s*w/2,-d/2,h),(s*w/2,d/2,h),(s*w/2,0,h+r)],[[0,1,2] if s>0 else [1,0,2]],W_) for s in(-1,1)]; L_=math.hypot(d/2+o,r*(d/2+o)/(d/2)); a=math.atan2(r,d/2)
    for s in(-1,1): b.box((0,s*(d/4+o/2),h+r/2-o*r/d+.28),(w+2.0,L_,.5),RF,(s*-a,0,0)); b.box((0,s*(d/2+o),h-r*o/(d/2)+.1),(w+2.1,.3,.55),TRIM)
    b.box((0,0,h+r+.42),(w+2.1,.8,.4),TRIM); b.box((w*.27,d*.16,h+r*.95),(1.7,1.7,4.2),BRK); b.box((w*.27,d*.16,h+r*.95+2.2),(2.1,2.1,.4),TRIM)
    fl=max(1,int(h//5)); dx=-w*.18 if i%2 else w*.22
    for s in(-1,1):
        for k in range(fl):
            for x in np.linspace(-w*.32,w*.32,3 if w>14 else 2):
                if s<0 and k==0 and abs(x-dx)<2.4: continue
                z=3.4+k*4.7; y=s*d/2; b.box((x,y+s*.05,z),(2.0,.2,2.5),PANEM); [b.box((x+q*1.1,y+s*.12,z),(.28,.3,2.9),TRIM) for q in(-1,1)]; [b.box((x,y+s*.12,z+q*1.35),(2.5,.36,.28),TRIM) for q in(-1,1)]; b.box((x,y+s*.13,z),(.14,.2,2.5),TRIM); b.box((x,y+s*.13,z),(2.0,.2,.14),TRIM)
    b.box((dx,-d/2-.05,2.6),(2.3,.24,4.4),DOORM[i%3]); [b.box((dx+q*1.3,-d/2-.12,2.7),(.3,.36,4.8),TRIM) for q in(-1,1)]; b.box((dx,-d/2-.12,5.0),(2.9,.36,.3),TRIM); b.box((dx,-d/2-1.0,.25),(3.0,1.9,.5),BRK); return b.obj('toyhouse%d'%i)
def groundmat():                                                                   # grass near, a quilt of fields further out
    m=scan('meadow','forest_floor',7,'#7fae45',1.7,1.0,snow=0,dirt=0,rv=None,k2=('forest_floor',17)); nt=m.node_tree; L=nt.links; b=nt.nodes['Principled BSDF']; old=b.inputs['Base Color'].links[0].from_socket; g=node(nt,'ShaderNodeNewGeometry'); P=g.outputs['Position']; sp=node(nt,'ShaderNodeSeparateXYZ'); L.new(P,sp.inputs[0])
    vo=node(nt,'ShaderNodeTexVoronoi',i_Scale=1/85,distance='CHEBYCHEV'); L.new(P,vo.inputs['Vector']); sc_=node(nt,'ShaderNodeSeparateColor'); L.new(vo.outputs['Color'],sc_.inputs[0]); r1=sc_.outputs[0]; c=mixc(nt,ramp2(nt,r1,.30,.34),srgb('#6f9a34'),srgb('#a9b84a')); c=mixc(nt,ramp2(nt,r1,.55,.58),c,srgb('#e0c25a')); c=mixc(nt,ramp2(nt,r1,.75,.78),c,srgb('#4f8434')); ln=M2(nt,'FRACT',M2(nt,'MULTIPLY',M2(nt,'ADD',sp.outputs[0],M2(nt,'MULTIPLY',sp.outputs[1],.35)),1/4.5)); c=mixc(nt,M2(nt,'MULTIPLY',ramp2(nt,ln,.45,.55),.16),c,srgb('#3d3a16'))
    c=mixc(nt,.35,c,old,'MULTIPLY'); d=M2(nt,'SQRT',M2(nt,'ADD',M2(nt,'MULTIPLY',sp.outputs[0],sp.outputs[0]),M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',sp.outputs[1],60),M2(nt,'SUBTRACT',sp.outputs[1],60)))); c=mixc(nt,ramp2(nt,d,150,190),old,c); L.new(c,b.inputs['Base Color']); return m
def gz(x,y): x,y=np.asarray(x,float),np.asarray(y,float); d=np.sqrt(x*x+(y-60)**2); return (fbm(x*.012,y*.012,5,3)-.5)*46*np.clip((d-170)/420,0,1)+np.clip((d-420)/700,0,1)*95*fbm(x*.004+7,y*.004,4,9)
def meadow(y0=-3.0,R0=1500):
    s=2 if G.get('fast') else 1; q=lambda n:np.sign(np.linspace(-1,1,n))*np.abs(np.linspace(-1,1,n))**2.2; X,Y=np.meshgrid(q(420//s)*R0,y0+(np.linspace(0,1,360//s)**2.2)*R0 if y0>-500 else q(420//s)*R0,indexing='ij'); return grid('meadow',X,Y,gz(X,Y)+(fbm(X*.12,Y*.12,4,2)-.5)*.5*np.clip((Y-y0)*2,0,1),groundmat())
def soilmat():
    m,nt,b=mat('soil','#6b4a2c',.95); L=nt.links; g=node(nt,'ShaderNodeNewGeometry'); P=g.outputs['Position']; sp=node(nt,'ShaderNodeSeparateXYZ'); L.new(P,sp.inputs[0]); n=node(nt,'ShaderNodeTexNoise',i_Scale=.22,i_Detail=7,i_Roughness=.62); L.new(P,n.inputs['Vector']); z=M2(nt,'ADD',sp.outputs[2],M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',n.outputs[0],.5),2.4)); t=ptex(nt,'brown_mud_dry','Diffuse',9,True); rk=ptex(nt,'rock_face_03','Diffuse',15,True)
    A1=mixc(nt,1.0,t,srgb('#8a5c36'),'MULTIPLY'); hs=node(nt,'ShaderNodeHueSaturation',i_Value=2.0); L.new(A1,hs.inputs['Color']); A2=mixc(nt,1.0,t,srgb('#d9a566'),'MULTIPLY'); h2=node(nt,'ShaderNodeHueSaturation',i_Value=2.2); L.new(A2,h2.inputs['Color']); c=mixc(nt,ramp2(nt,z,-2.0,-2.6),hs.outputs[0],h2.outputs[0]); h3=node(nt,'ShaderNodeHueSaturation',i_Saturation=.5,i_Value=1.1); L.new(rk,h3.inputs['Color']); c=mixc(nt,ramp2(nt,z,-7.6,-8.2),c,h3.outputs[0]); c=mixc(nt,ramp2(nt,z,-.75,-.45),c,srgb('#3a2a16')); L.new(c,b.inputs['Base Color']); bp=node(nt,'ShaderNodeBump',i_Strength=.9,i_Distance=.5); L.new(ptex(nt,'brown_mud_dry','Displacement',9),bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
def cutface(y0=-3.0,w=70,dep=26):
    s=2 if G.get('fast') else 1; X,Z=np.meshgrid(np.linspace(-w,w,560//s),-dep*np.linspace(0,1,160//s),indexing='ij'); Y=y0-(fbm(X*.35,Z*.35,5,8)-.5)*1.1*np.clip(-Z*2,0,1); o=grid('cut',X,Y,Z,soilmat())
    return o
def town(y0=-3.0,seed=5):
    """houses along a street that runs away from us; trees and bushes; nothing stands where he takes off"""
    R.seed(seed); H=[toyhouse(i) for i in range(6)]; FR=firs(3 if G.get('fast') else 6); road=scan('street','worn_asphalt',14,'#8d9098',1.1,.2,.4,snow=0,dirt=0,rv=None); y=np.linspace(y0,620,260); xc=10*np.sin(y*.012)+13; X=np.stack([xc-4.6,xc+4.6]); grid('road',X,np.stack([y,y]),gz(X,np.stack([y,y]))+.32,road)
    for k in range(13):
        yy=30+k*25
        for s in(-1,1):
            if s<0 and k<3 or R.random()<.10: continue
            x=10*math.sin(yy*.012)+13+s*R.uniform(15,20); i=R.randrange(6); put(H[i],(x,yy+R.uniform(-3,3),float(gz(x,yy))-.1),(0,0,s*-math.pi/2+R.uniform(-.16,.16)))
    for k in range(5): x=(-52,-36,46,64,84)[k]; yy=(46,82,38,74,48)[k]; put(H[k],(x,yy,float(gz(x,yy))-.1),(0,0,R.uniform(-.35,.35)))
    # cars on the street, a pond, hedges, a church with a pointed tower
    for k in range(9): yy=16+k*24+R.uniform(-5,5); sd=1 if k%2 else -1; x=10*math.sin(yy*.012)+13+sd*2.2; put(toycar(k%4),(x,yy,float(gz(x,yy))+.36),(0,0,-math.atan(.12*math.cos(yy*.012))+(math.pi if sd<0 else 0)))
    ph=np.linspace(0,2*np.pi,80); rr=np.linspace(0,1,12); PH_2,RR=np.meshgrid(ph,rr,indexing='ij'); w_=1+.22*np.sin(PH_2*2+1)+.12*np.sin(PH_2*3); grid('pond',-62+RR*w_*30*np.cos(PH_2),128+RR*w_*19*np.sin(PH_2),RR*0+.35,mat('pond','#2f86a8',.05,Coat_Weight=1.0)[0]); grid('shore',-62+(.9+RR*.2)*w_*30*np.cos(PH_2),128+(.9+RR*.2)*w_*19*np.sin(PH_2),RR*0+.28,ownmat('shore','brown_mud_dry',9,'#e6d3a0',2.0,.4,.9,bump=.1,dirt=0))
    put(church(),(-18,150,-.1),(0,0,.25))
    FT=[(-13,16,.5),(-24,30,.62),(-30,19,.55),(-19,44,.7),(38,20,.55),(52,24,.65),(-44,28,.7)]+[(R.uniform(-190,190),R.uniform(60,340),R.uniform(.45,.95)) for _ in range(130)]
    for x,yy,k in FT:
        if abs(x-(10*math.sin(yy*.012)+13))<31 and yy>22: continue
        put(R.choice(FR),(x,yy,float(gz(x,yy))-.3),(0,0,R.uniform(0,6.3)),k)
CARM=[ownmat('car%d'%i,'plastered_wall_04',4,c,1.8,.0,.2,bump=.01,dirt=.3,coat=1.0) for i,c in enumerate(('#e8b021','#2f7fd0','#f2f2f0','#d8382a'))]
def toycar(i):
    b=B(); b.box((0,0,1.25),(2.9,6.2,1.3),CARM[i]); b.box((0,-.2,2.35),(2.5,3.3,1.2),PANEM); b.box((0,-.2,3.0),(2.55,3.0,.28),CARM[i]); [b.cone((sx*1.1-.35,sy*1.95,.75),.72,.7,JD,16,r2=.72,ax=mu.Matrix.Rotation(math.pi/2,4,'Y')) for sx in(-1,1) for sy in(-1,1)]; [b.box((sx*1.0,3.12,1.4),(.55,.12,.4),JY) for sx in(-1,1)]; return b.obj('toycar%d'%i)
def church():
    b=B(); W_=HW[3]; b.box((0,0,7),(14,26,14),W_); b.add([(-7,sy*13,14) for sy in(-1,1)]+[(7,sy*13,14) for sy in(-1,1)]+[(0,sy*13,22) for sy in(-1,1)],[[0,2,4],[3,1,5]],W_); a=math.atan2(8,7); [b.box((s*3.9,0,18.1),(11.6,27.4,.5),ROOFG,(0,s*a,0)) for s in(-1,1)]; b.box((0,-16,13),(8.4,8.4,26),W_); b.cone((0,-16,26),6.6,17,ROOFR,4,ax=mu.Matrix.Rotation(math.pi/4,4,'Z')); b.box((0,-16,26),(9.2,9.2,.7),TRIM); b.box((0,-20.3,3.4),(3.2,.3,6.4),DOORM[0]); [b.box((sx*7.05,y,8),(.3,2.2,6),PANEM) for sx in(-1,1) for y in(-7,0,7)]; b.cone((0,-20.25,19),1.9,.25,TRIM,24,r2=1.9,ax=mu.Matrix.Rotation(math.pi/2,4,'X')); return b.obj('church')
def tufts(n,w,y0,y1,keep=2.2,s=(2.0,4.0)):
    GM=model('grass_medium_01'); R.seed(31)
    for k in range(n):
        x,y=R.gauss(0,w),R.uniform(y0,y1)
        if math.hypot(x,y)<keep or abs(x-(10*math.sin(y*.012)+13))<6 and y>7: continue
        put(R.choice(GM),(x,y,float(gz(x,y))-.05),(0,0,R.uniform(0,6.3)),R.uniform(*s))
# ==== the big land seen from high up: fields, woods, a river, more villages, the tallest tower
def farland(R1=34000.):
    s=2 if G.get('fast') else 1; m=groundmat(); nt=m.node_tree; L=nt.links; b=nt.nodes['Principled BSDF']; old=b.inputs['Base Color'].links[0].from_socket; P=node(nt,'ShaderNodeNewGeometry').outputs['Position']; sp=node(nt,'ShaderNodeSeparateXYZ'); L.new(P,sp.inputs[0]); X_,Y_=sp.outputs[0],sp.outputs[1]
    ln=node(nt,'ShaderNodeVectorMath',operation='LENGTH'); L.new(P,ln.inputs[0]); d=ln.outputs['Value']; c=old
    zm=node(nt,'ShaderNodeValue'); zm.name='zoom'; zm.outputs[0].default_value=0
    for sc_,a,b_ in((520,900,2200),(2600,7000,16000)):
        vo=node(nt,'ShaderNodeTexVoronoi',i_Scale=1/sc_,distance='CHEBYCHEV'); L.new(P,vo.inputs['Vector']); q=node(nt,'ShaderNodeSeparateColor'); L.new(vo.outputs['Color'],q.inputs[0]); r=q.outputs[1]; k=srgb('#6f9a34')
        g=mixc(nt,ramp2(nt,r,.28,.30),srgb('#6b9434'),srgb('#9fb048')); g=mixc(nt,ramp2(nt,r,.52,.54),g,srgb('#d9bd58')); g=mixc(nt,ramp2(nt,r,.70,.72),g,srgb('#4c7f34')); g=mixc(nt,ramp2(nt,r,.88,.90),g,srgb('#b98f4a')); g=mixc(nt,.42,g,old); c=mixc(nt,M2(nt,'MAXIMUM',ramp2(nt,d,a,b_),zm.outputs[0]) if sc_<999 else ramp2(nt,d,a,b_),c,g)
    n=node(nt,'ShaderNodeTexNoise',i_Scale=1/1500,i_Detail=6,i_Roughness=.6); L.new(P,n.inputs['Vector']); w=M2(nt,'MULTIPLY',ramp2(nt,n.outputs[0],.56,.60),ramp2(nt,d,700,1100)); c=mixc(nt,w,c,srgb('#1f4a26'))
    yr=M2(nt,'ADD',M2(nt,'ADD',1500.,M2(nt,'MULTIPLY',M2(nt,'SINE',M2(nt,'MULTIPLY',X_,1/780.)),330.)),M2(nt,'MULTIPLY',M2(nt,'SINE',M2(nt,'MULTIPLY',X_,1/2900.)),900.)); rv=M2(nt,'SUBTRACT',1.0,ramp2(nt,M2(nt,'ABSOLUTE',M2(nt,'SUBTRACT',Y_,yr)),80,96)); bank=M2(nt,'SUBTRACT',1.0,ramp2(nt,M2(nt,'ABSOLUTE',M2(nt,'SUBTRACT',Y_,yr)),105,135)); c=mixc(nt,bank,c,srgb('#cdbf86')); c=mixc(nt,rv,c,srgb('#2f86a8'))
    dt=node(nt,'ShaderNodeVectorMath',operation='DISTANCE'); L.new(P,dt.inputs[0]); dt.inputs[1].default_value=(1560,260,0); t=dt.outputs['Value']; c=mixc(nt,M2(nt,'SUBTRACT',1.0,ramp2(nt,t,560,580)),c,srgb('#cfc4a4')); L.new(c,b.inputs['Base Color']); ro=node(nt,'ShaderNodeMix'); L.new(rv,ro.inputs[0]); ro.inputs[2].default_value=.9; ro.inputs[3].default_value=.12; L.new(ro.outputs[0],b.inputs['Roughness'])
    g=lambda n:np.sinh(np.linspace(-1,1,n)*6.0)/np.sinh(6.0)*R1; X,Y=np.meshgrid(g(1100//s),g(1100//s),indexing='ij'); return grid('farland',X,Y,fz(X,Y)+(fbm(X*.12,Y*.12,4,2)-.5)*.5*np.exp(-(X*X+Y*Y)/2e5),m)
def fz(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float); d=np.sqrt(x*x+y*y); t=np.sqrt((x-1560)**2+(y-260)**2); yr=1500+330*np.sin(x/780)+900*np.sin(x/2900); z=gz(x,y)*np.clip((t-560)/500,0,1)+np.clip((d-2500)/6000,0,1)*1500*np.maximum(fbm(x/5200+3,y/5200,5,6)-.42,0); w=np.clip((np.abs(y-yr)-90)/220,0,1); return z*w-(1-w)*3
def hamlets(H,FR):
    R.seed(77)
    for cx,cy,n in((-820,520,34),(620,900,30),(-260,1010,26),(-1500,1000,30),(2500,1150,34),(900,2300,30),(-900,2500,34)):
        for k in range(n):
            x,y=cx+R.gauss(0,95),cy+R.gauss(0,75); put(R.choice(H),(x,y,float(fz(x,y))-.4),(0,0,R.choice((0,1.57,3.14,4.71))+R.uniform(-.2,.2)),R.uniform(1.1,1.7))
        for k in range(n): x,y=cx+R.gauss(0,190),cy+R.gauss(0,150); put(R.choice(FR),(x,y,float(fz(x,y))-1),(0,0,R.uniform(0,6)),R.uniform(1,2))
