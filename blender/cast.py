# The acting, baked from our own engine (bake.ts, pack.py): loads the characters and the monster once and puts them in place for any frame.
# Fur becomes real hair strands. Our engine is Y up, Blender is Z up.
BK=G['dir']; ME_=json.load(open(BK+'/meshes.json')); Z=np.load(BK+'/acting.npz'); FRAMES=[int(x) for x in Z['frames']]; WORLD,VIS,CAM,FOV=Z['world'],Z['vis'],Z['cam'],Z['fov']
def un16(name):
    s,(lo,st)=Z[name+'_s'],Z[name+'_r']; d=Z[name].T.copy().tobytes(); d=np.frombuffer(d,np.uint16).reshape(s[2],s[1],s[0]).transpose(2,1,0); u=np.cumsum(d,axis=0,dtype=np.uint16); return lambda k:u[k]*st.astype(np.float32)+lo.astype(np.float32)
before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=BK+'/cast.glb',import_shading='NORMALS'); OB={int(o.name.split('.')[0][1:]):o for o in bpy.data.objects if o not in before and o.type=='MESH' and o.name[0]=='m' and o.name.split('.')[0][1:].isdigit()}
C4=np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1]],float); HAIR={}; INST={}; PTS={}
hm=bpy.data.materials.new('coat'); hm.use_nodes=True; hn=hm.node_tree; hb=hn.nodes['Principled BSDF']; hb.inputs['Roughness'].default_value=.5; hb.inputs['Specular IOR Level'].default_value=.35; ha=node(hn,'ShaderNodeAttribute',attribute_name='tone'); hn.links.new(ha.outputs['Color'],hb.inputs['Base Color'])
rgba=lambda c,k=1:np.repeat(np.c_[c,np.ones(len(c))],k,0).astype(np.float32).ravel()
for i,mi in enumerate(ME_):
    o=OB[i]; o.parent=None; n=mi['inst']
    for m in o.data.materials:
        q=m and m.node_tree and m.node_tree.nodes.get('Principled BSDF')
        if q and mi['vc'] and mi['tag']=='knocker' and i>0: q.inputs['Roughness'].default_value=.85; q.inputs['Specular IOR Level'].default_value=.15
    if n and mi['n']==21:
        h=bpy.data.hair_curves.new('coat%d'%i); h.add_curves([5]*n); h.materials.append(hm); ho=bpy.data.objects.new('coat%d'%i,h); col.objects.link(ho); t=h.attributes.new('tone','FLOAT_COLOR','CURVE'); t.data.foreach_set('color',rgba(Z['ic%d'%i]))
        if 'radius' not in h.attributes: h.attributes.new('radius','FLOAT','POINT')
        HAIR[i]=(ho,un16('hair%d'%i)); bpy.data.objects.remove(o); OB[i]=ho
    elif n:
        base,ix=Z['base%d'%i],Z['ix%d'%i]; me=bpy.data.meshes.new('inst%d'%i); Fc=(ix[None]+np.arange(n)[:,None,None]*len(base)).reshape(-1,3); me.from_pydata(np.zeros((n*len(base),3)),[],Fc); mm=o.data.materials[0].copy(); me.materials.append(mm); me.polygons.foreach_set('use_smooth',[True]*len(Fc)); a_=me.attributes.new('tone','FLOAT_COLOR','POINT'); a_.data.foreach_set('color',rgba(Z['ic%d'%i],len(base)))
        an=node(mm.node_tree,'ShaderNodeAttribute',attribute_name='tone'); mm.node_tree.links.new(an.outputs['Color'],mm.node_tree.nodes['Principled BSDF'].inputs['Base Color']); mo=bpy.data.objects.new('inst%d'%i,me); col.objects.link(mo); INST[i]=(mo,Z['inst%d'%i],np.c_[base,np.ones(len(base))]); bpy.data.objects.remove(o); OB[i]=mo
    elif 'pts%d'%i in Z:
        PTS[i]=un16('pts%d'%i)
        if 'custom_normal' in o.data.attributes: o.data.attributes.remove(o.data.attributes['custom_normal'])
        assert len(o.data.vertices)==mi['n'],('points differ',i)
for o in [o for o in bpy.data.objects if o.type=='EMPTY']: bpy.data.objects.remove(o)
T_=np.linspace(0,1,5); KZ=.55*np.sin(T_*math.pi*.9)*(1-.35*T_); KW=(1-T_**1.6)*(.65+.7*np.sin(np.minimum(1,T_*1.7)*math.pi)*.5)
zup=lambda a:np.c_[a[:,0],-a[:,2],a[:,1]].astype(np.float32).ravel()
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); cam.sensor_fit='VERTICAL'; cam.clip_end=3000; sc.camera=co; FOLLOW=[]    # FOLLOW: the world adds functions(head position) for lights that follow the monster
def scene_at(f):
    k=FRAMES.index(f)
    for i,o in OB.items():
        o.hide_render=not VIS[k,i]
        if not VIS[k,i]: continue
        if i in HAIR:
            a=HAIR[i][1](k); p=a[:,None,3:6]*T_[None,:,None]+a[:,None,6:9]*KZ[None,:,None]+a[:,None,:3]; o.data.position_data.foreach_set('vector',zup(p.reshape(-1,3))); o.data.attributes['radius'].data.foreach_set('value',(a[:,9:10]*KW[None]*.62+.002).astype(np.float32).ravel()); o.data.update_tag()
        elif i in INST: o.data.vertices.foreach_set('co',zup(np.einsum('nij,vj->nvi',INST[i][1][k],INST[i][2]).reshape(-1,3))); o.data.update()
        else:
            o.matrix_world=mu.Matrix((C4@WORLD[k,i].astype(float)@C4.T).tolist())
            if i in PTS: o.data.vertices.foreach_set('co',zup(PTS[i](k))); o.data.update()
    co.matrix_world=mu.Matrix((C4@CAM[k]).tolist()); cam.angle=math.radians(FOV[k]); hd=next((i for i,m in enumerate(ME_) if m['tag']=='knocker'),None)
    if hd is not None: w=WORLD[k,hd]; [fn(V((w[0,3],-w[2,3],w[1,3]))) for fn in FOLLOW]
