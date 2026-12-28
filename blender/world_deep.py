# The world of "How Deep Can You Go?": a cliff, the sea with a black hole in it, and what hangs and lies in the deep. After kit.py, realkit.py and rig.py.
# Sea level is z=0; the sea is towards -Y, the cliff's wall at y=0, land at y>0. 1 unit is 1/5 of a child. The water's colour is painted afterwards by air.water().
D2R=math.pi/180; FROST=(9000,9100); A=np.array
_src=open(HERE+'/world_bus.py',encoding='utf-8').read(); exec(compile(_src[_src.index('def ownmat('):_src.index('PAINT=ownmat')],'ownmat','exec')); exec(compile(_src[_src.index('def text('):_src.index('def bus_body')],'text','exec'))
def mk1(b,n): return put(b.obj(n),(0,0,0))[0]
def sky(turn=0.0,gain=1.0):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; e=node(nt,'ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(PH+'qwantani_puresky/qwantani_puresky.hdr',check_existing=True); m=node(nt,'ShaderNodeMapping'); m.inputs['Rotation'].default_value=(0,0,turn*D2R); tc=node(nt,'ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'],m.inputs[0]); nt.links.new(m.outputs[0],e.inputs[0]); b=nt.nodes['Background']; nt.links.new(e.outputs[0],b.inputs[0]); b.inputs[1].default_value=gain; return b
def sun(d,e=4.5,c='#fff0d8',ang=.6): l=bpy.data.lights.new('sun','SUN'); l.energy=e; l.color=srgb(c)[:3]; l.angle=ang*D2R; o=bpy.data.objects.new('sun',l); o.rotation_euler=V(tuple(-A(d,float))).to_track_quat('-Z','Y').to_euler(); col.objects.link(o); return o
ROCK=scan('cliffrock','rock_face_03',26,'#d9c7ae',1.25,.8,snow=0); GRASS=scan('cliffgrass','forest_floor',7,'#86a04e',1.5,1.1,snow=0); SAND=ownmat('deepsand','brown_mud_dry',30,'#cbb894',1.6,.4,.95,bump=.8,dirt=.2)
def edge(x): return 3.5*(fbm(x*.05,0*x+.3,5,2)-.5)*2                              # where the cliff's edge runs
def cliff(top=62,bot=-160,x0=-130,x1=130,back=150):
    s=2 if G.get('fast') else 1; x=np.linspace(x0,x1,520//s); v=np.linspace(0,1,430//s); X,Q=np.meshgrid(x,v,indexing='ij'); Z=top+(bot-top)*Q; strata=(fbm(X*.02,Z*.35,4,8)-.5)*4.0; big=(fbm(X*.045,Z*.03,6,5)-.5)*22; Y=edge(X)-big*np.clip(Q*14,0,1)-strata*np.clip(Q*20,0,1)-9*np.clip((Q-.05),0,1)*Q-1.0*np.clip(1-Q*60,0,1)
    a=grid('wall',X,Y,Z,ROCK); y=np.linspace(0,1,160//s)**1.7; X,U=np.meshgrid(x,y,indexing='ij'); Y=edge(X)-1.0+U*back; Z=top+(fbm(X*.06,Y*.06,5,3)-.5)*3.0*np.clip(U*6,0,1)*np.clip(np.abs(X)/9-.3,0,1); return a,grid('land',X,Y,Z,GRASS)
def seamat(hole=None,r=30.0):
    m,nt,b=mat('sea','#0a5f73',.06); L=nt.links; g=node(nt,'ShaderNodeNewGeometry'); P=g.outputs['Position']; sp=node(nt,'ShaderNodeSeparateXYZ'); L.new(P,sp.inputs[0]); nz=node(nt,'ShaderNodeTexNoise',i_Scale=.045,i_Detail=6); L.new(P,nz.inputs['Vector']); n1=nz.outputs[0]
    shore=ramp2(nt,M2(nt,'ADD',M2(nt,'MULTIPLY',sp.outputs[1],-1.0),M2(nt,'MULTIPLY',n1,60)),10,300); c=mixc(nt,shore,srgb('#1fb3b0'),srgb('#0a4a72')); pt=node(nt,'ShaderNodeTexNoise',i_Scale=.09,i_Detail=5); L.new(P,pt.inputs['Vector']); c=mixc(nt,M2(nt,'MULTIPLY',ramp2(nt,pt.outputs[0],.5,.68),.45),c,srgb('#0b4d55'))
    if hole:
        dx=M2(nt,'SUBTRACT',sp.outputs[0],hole[0]); dy=M2(nt,'SUBTRACT',sp.outputs[1],hole[1]); q=M2(nt,'ADD',M2(nt,'SQRT',M2(nt,'ADD',M2(nt,'MULTIPLY',dx,dx),M2(nt,'MULTIPLY',dy,dy))),M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',n1,.5),9)); ring=ramp2(nt,q,r*1.45,r*1.02); c=mixc(nt,M2(nt,'MULTIPLY',ring,.75),c,srgb('#5fe0cf')); c=mixc(nt,ramp2(nt,q,r*1.06,r*.80),c,srgb('#010a16')); L.new(M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',1.0,ramp2(nt,q,r*1.06,r*.80)),.5),b.inputs['Specular IOR Level'])
    foam=node(nt,'ShaderNodeTexNoise',i_Scale=.55,i_Detail=9,i_Roughness=.7); L.new(P,foam.inputs['Vector']); f=M2(nt,'MULTIPLY',ramp2(nt,foam.outputs[0],.50,.62),ramp2(nt,M2(nt,'ADD',sp.outputs[1],M2(nt,'MULTIPLY',n1,30)),-8,12)); c=mixc(nt,f,c,srgb('#f4fbff')); L.new(c,b.inputs['Base Color'])
    b.inputs['IOR'].default_value=1.33; h=node(nt,'ShaderNodeTexNoise',i_Scale=.35,i_Detail=7,i_Roughness=.55); L.new(P,h.inputs['Vector']); bp=node(nt,'ShaderNodeBump',i_Strength=.55,i_Distance=1.4); L.new(h.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
def undermat():                                                                    # the surface seen from below: a bright trembling net
    m,nt,b=mat('under','#000000',1.0); L=nt.links; g=node(nt,'ShaderNodeNewGeometry'); P=g.outputs['Position']; w=node(nt,'ShaderNodeTexNoise',i_Scale=.05,i_Detail=3); L.new(P,w.inputs['Vector']); ad=node(nt,'ShaderNodeVectorMath',operation='ADD'); L.new(P,ad.inputs[0]); sc_=node(nt,'ShaderNodeVectorMath',operation='SCALE'); L.new(w.outputs[1],sc_.inputs[0]); sc_.inputs['Scale'].default_value=16; L.new(sc_.outputs[0],ad.inputs[1])
    e=0
    for s_ in(.09,.23): v=node(nt,'ShaderNodeTexVoronoi',feature='SMOOTH_F1',i_Scale=s_); L.new(ad.outputs[0],v.inputs['Vector']); e=M2(nt,'ADD',e,M2(nt,'POWER',v.outputs[0],3.0))
    L.new(mixc(nt,ramp2(nt,e,.1,1.1),srgb('#0e8fb0'),srgb('#e9ffff')),b.inputs['Emission Color']); L.new(M2(nt,'ADD',.5,M2(nt,'MULTIPLY',e,3.2)),b.inputs['Emission Strength']); return m
def sea(m,x=900,y0=-1500,y1=30,z=0,amp=.8):
    s=2 if G.get('fast') else 1; X,Y=np.meshgrid(np.linspace(-x,x,520//s),np.linspace(y0,y1,620//s),indexing='ij'); return grid('sea',X,Y,z+(fbm(X*.05,Y*.05,4,6)-.5)*2*amp,m)
# ==== the tallest tower in the world, 828 high in its own metres; built as it is: three wings that step back in a spiral
def towermat():
    m,nt,b=mat('tower','#8fa3b5',.22,Metallic=.85); L=nt.links; P=node(nt,'ShaderNodeTexCoord').outputs['Object']; sp=node(nt,'ShaderNodeSeparateXYZ'); L.new(P,sp.inputs[0]); fr=M2(nt,'FRACT',M2(nt,'MULTIPLY',sp.outputs[2],1/7.8)); band=ramp2(nt,fr,.62,.70); c=mixc(nt,band,srgb('#5d7f9c'),srgb('#e3e7ea')); mech=M2(nt,'LESS_THAN',M2(nt,'FRACT',M2(nt,'MULTIPLY',sp.outputs[2],1/118.)),.05); c=mixc(nt,mech,c,srgb('#2c3238')); L.new(c,b.inputs['Base Color'])
    wn=node(nt,'ShaderNodeTexWhiteNoise'); sn=node(nt,'ShaderNodeVectorMath',operation='SNAP'); L.new(P,sn.inputs[0]); sn.inputs[1].default_value=(3.4,3.4,7.8); L.new(sn.outputs[0],wn.inputs[0]); lit=M2(nt,'MULTIPLY',M2(nt,'GREATER_THAN',wn.outputs[0],.90),M2(nt,'SUBTRACT',1.0,band)); b.inputs['Emission Color'].default_value=srgb('#ffc87a'); L.new(M2(nt,'MULTIPLY',lit,G.get('towerlit',1.6)),b.inputs['Emission Strength']); return m
def burj():
    b=B(); m=towermat(); n=20
    def cyl(x,y,r,h,z0=0,r2=None): b.cone((x,y,z0),r,h,m,n,r2=r if r2 is None else r2)
    for w in range(3):
        a=(90+120*w)*D2R; tops=[(12,585-26*w,15),(27,500-40*w,14),(41,400-38*w,13),(54,290-40*w,12),(66,170-36*w,11)]
        for d,h,r in tops: cyl(d*math.cos(a),d*math.sin(a),r,h); [cyl(d*math.cos(a)+s_*7*-math.sin(a),d*math.sin(a)+s_*7*math.cos(a),r*.62,h-14) for s_ in(-1,1)]
        cyl(76*math.cos(a),76*math.sin(a),14,9)
    for r,z0,h in((17,0,612),(12,612,34),(8.5,646,34),(6,680,40),(3.8,720,44)): cyl(0,0,r,h,z0)
    b.cone((0,0,764),2.4,64,m,12,r2=.3); return b.obj('burj')
def snowrock():                                                                   # rock where it is steep, snow where it can lie
    m,nt,b=mat('snowrock','#777777',.8); L=nt.links; g=node(nt,'ShaderNodeNewGeometry'); P=g.outputs['Position']; sp=node(nt,'ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],sp.inputs[0]); nz=node(nt,'ShaderNodeTexNoise',i_Scale=.25,i_Detail=8,i_Roughness=.65); L.new(P,nz.inputs['Vector']); f=ramp2(nt,M2(nt,'ADD',sp.outputs[2],M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',nz.outputs[0],.5),.7)),.50,.66); c=mixc(nt,f,mixc(nt,nz.outputs[0],srgb('#2a2622'),srgb('#6d655c')),srgb('#f2f7ff')); L.new(c,b.inputs['Base Color']); bp=node(nt,'ShaderNodeBump',i_Strength=.8,i_Distance=1.2); L.new(nz.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
def everest(per_m,peak):
    """the real mountain (height data), per_m units for a metre in every direction, its top at `peak`; its face to -Y"""
    z=np.load(PH+'_dem/everest.npz'); h=z['h'].astype(float); mp=float(z['mpp']); r0,c0=np.unravel_index(h.argmax(),h.shape); k=150; w=h[r0-k:r0+k,c0-k:c0+k]; u=(np.arange(2*k)-k)*mp*per_m; X,Y=np.meshgrid(u,-u,indexing='ij'); Z=(w.T-w.max())*per_m; Z=Z+(fbm(X*.12,Y*.12,6,4)-.5)*3.0*np.clip(-Z/12,0,1); return grid('everest',X+peak[0],-Y*-1+peak[1],Z+peak[2],snowrock())
