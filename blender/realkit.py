# Real-looking building blocks: scanned rock, ground and stone (Poly Haven, CC0; fetched by get_scans.py), an eroded mountain, a clasped-hands gate, detailed houses, autumn trees.
# Runs after kit.py. Pictures are projected from three sides in world space, so nothing needs UVs, and height gives real bumps.
import glob
PH=G['scans']
def ptex(nt,a,k,scale,cs=False,vec=None,blend=.35):
    f=PH+a+'/'+k+'.jpg'; im=bpy.data.images.load(f,check_existing=True); im.colorspace_settings.name='sRGB' if cs else 'Non-Color'
    t=node(nt,'ShaderNodeTexImage',projection='BOX',projection_blend=blend); t.image=im; mp=node(nt,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/scale,)*3
    if vec is None: vec=node(nt,'ShaderNodeNewGeometry').outputs['Position']
    nt.links.new(vec,mp.inputs[0]); nt.links.new(mp.outputs[0],t.inputs[0]); return t.outputs[0]
def M2(nt,op,a,c=None,d=None):
    n=node(nt,'ShaderNodeMath',operation=op)
    for i,q in enumerate((a,c,d)):
        if q is None: continue
        if hasattr(q,'links'): nt.links.new(q,n.inputs[i])
        else: n.inputs[i].default_value=q
    return n.outputs[0]
def mixc(nt,f,a,c,mode='MIX'):
    n=node(nt,'ShaderNodeMix',data_type='RGBA',blend_type=mode)
    for i,q in((0,f),(6,a),(7,c)):
        if hasattr(q,'links'): nt.links.new(q,n.inputs[i])
        else: n.inputs[i].default_value=q
    return n.outputs[2]
def ramp2(nt,x,a,b_): n=node(nt,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); nt.links.new(x,n.inputs[0]); n.inputs[1].default_value=a; n.inputs[2].default_value=b_; return n.outputs[0]
# where winter has reached: 0 in our town, 1 past the gate (world y), with a ragged edge
FROST=G.get('frost',(-14,26)); FRONT=[]; SPOT=G.get('spot')                            # FRONT: every place where the edge of winter can be moved while a film runs; SPOT (x,y,r): a small round piece of winter
def front_at(a,b_):
    for n in FRONT: n.inputs[1].default_value=a; n.inputs[2].default_value=b_
def frostline(nt,y,pos):
    n=node(nt,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); nt.links.new(y,n.inputs[0]); n.inputs[1].default_value,n.inputs[2].default_value=FROST; FRONT.append(n); f=n.outputs[0]
    if SPOT: v=node(nt,'ShaderNodeVectorMath',operation='SUBTRACT'); nt.links.new(pos,v.inputs[0]); v.inputs[1].default_value=(SPOT[0],SPOT[1],0); q=node(nt,'ShaderNodeSeparateXYZ'); nt.links.new(v.outputs[0],q.inputs[0]); r=M2(nt,'SQRT',M2(nt,'ADD',M2(nt,'MULTIPLY',q.outputs[0],q.outputs[0]),M2(nt,'MULTIPLY',q.outputs[1],q.outputs[1]))); nz=node(nt,'ShaderNodeTexNoise',i_Scale=.9,i_Detail=6); nt.links.new(pos,nz.inputs['Vector']); r=M2(nt,'ADD',r,M2(nt,'MULTIPLY_ADD',nz.outputs[0],2.4,-1.2)); f=M2(nt,'MAXIMUM',f,M2(nt,'SUBTRACT',1.0,ramp2(nt,r,SPOT[2]-.5,SPOT[2]+.35)))
    return f
def snowed(nt,b,colr,rough,bump,amount=1.0,all_over=None,up=(.42,.68)):
    """snow lies on everything that looks up, where winter is; `amount` can also be a socket"""
    L=nt.links; g=node(nt,'ShaderNodeNewGeometry'); s=node(nt,'ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],s.inputs[0]); p=node(nt,'ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],p.inputs[0])
    nz=node(nt,'ShaderNodeTexNoise',i_Scale=.09,i_Detail=8,i_Roughness=.65); L.new(g.outputs['Position'],nz.inputs['Vector']); wob=M2(nt,'MULTIPLY_ADD',nz.outputs[0],60,-30)
    y=M2(nt,'ADD',p.outputs[1],wob); y=M2(nt,'ADD',y,M2(nt,'MULTIPLY',p.outputs[0],.35)); fr=frostline(nt,y,g.outputs['Position']) if all_over is None else ramp2(nt,M2(nt,'ADD',p.outputs[2],M2(nt,'MULTIPLY',wob,2.2)),*G.get('snowline',(190,400))) if all_over=='height' else all_over
    n2=node(nt,'ShaderNodeTexNoise',i_Scale=.6,i_Detail=9,i_Roughness=.7); L.new(g.outputs['Position'],n2.inputs['Vector']); q=M2(nt,'MULTIPLY_ADD',n2.outputs[0],.55,-.27); flat=ramp2(nt,M2(nt,'ADD',s.outputs[2],q),*up)
    f=M2(nt,'MULTIPLY',fr,flat); f=M2(nt,'MULTIPLY',f,amount); fine=ptex(nt,'snow_02','Diffuse',9,True)
    c=mixc(nt,f,colr,mixc(nt,.5,fine,srgb('#eef3fa'))); L.new(c,b.inputs['Base Color']); r=node(nt,'ShaderNodeMix'); L.new(f,r.inputs[0]); L.new(rough,r.inputs[2]) if hasattr(rough,'links') else setattr(r.inputs[2],'default_value',rough); r.inputs[3].default_value=.6; L.new(r.outputs[0],b.inputs['Roughness'])
    hs=ptex(nt,'snow_02','Displacement',9); h=node(nt,'ShaderNodeMix'); L.new(f,h.inputs[0]); L.new(bump,h.inputs[2]); L.new(hs,h.inputs[3]); return f,h.outputs[0]
def scan(name,a,scale,tint='#ffffff',gain=1.0,sat=1.0,dist=.6,snow=1.0,all_over=None,dirt=.55,edge=.0,k2=None,up=(.42,.68),rough=.85,rv=(.78,1.2)):
    m,nt,b=mat(name,'#888888',rough); L=nt.links; c=ptex(nt,a,'Diffuse',scale,True); h=ptex(nt,a,'Displacement',scale)
    if k2:                                                                       # the same rock again, bigger: hides the repeats
        c2=ptex(nt,k2[0],'Diffuse',k2[1],True); nz=node(nt,'ShaderNodeTexNoise',i_Scale=.03,i_Detail=6); L.new(node(nt,'ShaderNodeNewGeometry').outputs['Position'],nz.inputs['Vector']); c=mixc(nt,ramp2(nt,nz.outputs[0],.4,.6),c,c2)
    hs=node(nt,'ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=sat; hs.inputs['Value'].default_value=gain; L.new(c,hs.inputs['Color']); c=mixc(nt,1.0,hs.outputs[0],srgb(tint),'MULTIPLY')
    big=node(nt,'ShaderNodeTexNoise',i_Scale=.05,i_Detail=7,i_Roughness=.6); g=node(nt,'ShaderNodeNewGeometry'); L.new(g.outputs['Position'],big.inputs['Vector']); mr=node(nt,'ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.3; mr.inputs['From Max'].default_value=.7; mr.inputs['To Min'].default_value=.72; mr.inputs['To Max'].default_value=1.18; L.new(big.outputs[0],mr.inputs[0]); v=node(nt,'ShaderNodeCombineColor'); [L.new(mr.outputs[0],v.inputs[i]) for i in range(3)]; c=mixc(nt,1.0,c,v.outputs[0],'MULTIPLY')
    at=node(nt,'ShaderNodeAttribute',attribute_name='rnd'); rq=node(nt,'ShaderNodeMapRange'); rq.inputs['To Min'].default_value=(rv or (1,1))[0]; rq.inputs['To Max'].default_value=(rv or (1,1))[1]; L.new(at.outputs['Fac'],rq.inputs[0]); v2=node(nt,'ShaderNodeCombineColor'); [L.new(rq.outputs[0],v2.inputs[i]) for i in range(3)]; c=mixc(nt,1.0,c,v2.outputs[0],'MULTIPLY') if rv else c
    if dirt:                                                                     # dark in the joints
        ao=node(nt,'ShaderNodeAmbientOcclusion',samples=4); ao.inputs['Distance'].default_value=dist*4; d=ramp2(nt,ao.outputs['AO'],.25,.8); c=mixc(nt,M2(nt,'MULTIPLY',M2(nt,'SUBTRACT',1.0,d),dirt),c,srgb('#1d150f'))
    if edge:                                                                     # worn, lighter edges
        e=ramp2(nt,g.outputs['Pointiness'],.505,.56); c=mixc(nt,M2(nt,'MULTIPLY',e,edge),c,srgb('#f2e6cf'))
    f,h=snowed(nt,b,c,ptex(nt,a,'Rough',scale),h,snow,all_over,up); bp=node(nt,'ShaderNodeBump',i_Strength=.9,i_Distance=dist); L.new(h,bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
SCANS={}
def model(a,sm=0.0):
    """a scanned model as one mesh (metres), its own colours; snow on top where winter is"""
    if a in SCANS: return SCANS[a]
    bf=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=PH+a+'/'+a+'.gltf'); new=[o for o in bpy.data.objects if o not in bf]; ms=[o for o in new if o.type=='MESH']; out=[]
    for o in ms:
        me=o.data; me.transform(o.matrix_world); out.append(me)
        for m in me.materials:
            nt=m.node_tree; b=nt.nodes.get('Principled BSDF')
            if not b or m.get('snowed') or 'grass' in a or 'tree' in a or 'shrub' in a: continue
            m['snowed']=1; bc=b.inputs['Base Color'].links; col_=bc[0].from_socket if bc else None; ro=b.inputs['Roughness'].links; ro=ro[0].from_socket if ro else .8; nl=b.inputs['Normal'].links; nn=nl[0].from_socket if nl else None
            if col_ is None: continue
            sat=G.get('rocksat',{}).get(a,(1.0,1.0,'#ffffff')); hs=node(nt,'ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=sat[0]; hs.inputs['Value'].default_value=sat[1]; nt.links.new(col_,hs.inputs['Color']); cc=mixc(nt,1.0,hs.outputs[0],srgb(sat[2]),'MULTIPLY'); z=node(nt,'ShaderNodeValue'); z.outputs[0].default_value=0; f,h=snowed(nt,b,cc,ro,z.outputs[0]); bp=node(nt,'ShaderNodeBump',i_Strength=.6,i_Distance=.4); nt.links.new(h,bp.inputs['Height']); nt.links.new(nn,bp.inputs['Normal']) if nn else None; nt.links.new(bp.outputs[0],b.inputs['Normal'])
    for o in new: bpy.data.objects.remove(o)
    SCANS[a]=out; return out
def put(mes,loc,rot=(0,0,0),s=1.0):
    r=[]
    for me in (mes if isinstance(mes,list) else [mes]):
        o=bpy.data.objects.new(me.name,me); o.location=loc; o.rotation_euler=rot if hasattr(rot,'__len__') else (0,0,rot); o.scale=(s,)*3 if not hasattr(s,'__len__') else s; col.objects.link(o); r.append(o)
    return r
# ---- fast noise with slopes, for ground and mountains
def vnoise(x,y,seed=0):
    ix=np.floor(x).astype(np.int64); iy=np.floor(y).astype(np.int64); fx,fy=x-ix,y-iy
    h=lambda a,c:((np.sin((a*127.1+c*311.7+seed*74.7)%6283.185)*43758.5453)%1.0)
    a,b_,c,d=h(ix,iy),h(ix+1,iy),h(ix,iy+1),h(ix+1,iy+1); u=fx**3*(fx*(fx*6-15)+10); v=fy**3*(fy*(fy*6-15)+10); du=30*fx*fx*(fx*(fx-2)+1); dv=30*fy*fy*(fy*(fy-2)+1)
    k1,k2,k4=b_-a,c-a,a-b_-c+d; return a+k1*u+k2*v+k4*u*v,du*(k1+k4*v),dv*(k2+k4*u)
def fbm(x,y,o=6,seed=0,g=.5):
    s=0;a=1;t=0
    for i in range(o): s=s+a*vnoise(x,y,seed+i)[0]; t+=a; a*=g; x,y=1.6*x-1.2*y+3.1,1.2*x+1.6*y+7.7
    return s/t
def eroded(x,y,o=9,seed=0):                                                      # softer where it is steep: the look of water-cut slopes
    s=0;a=1;dx=dy=0;t=0
    for i in range(o):
        n,nx,ny=vnoise(x,y,seed+i); dx=dx+nx*a; dy=dy+ny*a; s=s+a*(1-np.abs(2*n-1))/(1+.55*(dx*dx+dy*dy)); t+=a; a*=.5; x,y=1.6*x-1.2*y+3.1,1.2*x+1.6*y+7.7
    return s/t
def grid(name,X,Y,Zz,m):
    n,k=X.shape; me=bpy.data.meshes.new(name); idx=np.arange(n*k).reshape(n,k); q=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4)
    me.vertices.add(n*k); me.vertices.foreach_set('co',np.stack([X,Y,Zz],-1).astype(np.float32).ravel()); me.loops.add(q.size); me.loops.foreach_set('vertex_index',q.ravel().astype(np.int32)); me.polygons.add(len(q)); me.polygons.foreach_set('loop_start',np.arange(0,q.size,4,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(q),bool)); me.update(calc_edges=True)
    if (np.array(me.polygons[len(q)//2].normal)[2]<0): me.flip_normals()
    me.materials.append(m); return put(me,(0,0,0))[0]

def real_mountain(name,m,scale=.15,y0=420,cols=(-300,335),rows=(-420,420),lift=1.0,step=1,rough=5.0,x0=0.0):
    """a piece of real ground (dem.py), seen from the east"""
    z=np.load(PH+'_dem/'+name+'.npz'); h,cx,cy,mp=z['h'],float(z['cx']),float(z['cy']),float(z['mpp']); r=np.arange(max(0,int(cy+rows[0])),min(h.shape[0],int(cy+rows[1])),step); c=np.arange(max(0,int(cx+cols[0])),min(h.shape[1],int(cx+cols[1])),step); Hh=h[np.ix_(r,c)]; base=np.percentile(Hh[:,-8:],30)
    X=((cy-r)*mp*scale)[:,None]+0*c[None]+x0; Y=((cx+cols[1]-c)*mp*scale)[None]+0*r[:,None]+y0; Q=(Hh-base)*scale*lift; q=(fbm(X*.05,Y*.05,6,4)-.5)*2; Q=Q+q*rough*np.clip(Q/60,0,1); f=np.clip((Y-y0)/70,0,1); Q=Q*f+(1-f)*10
    return grid(name,X,Y,Q,m)
