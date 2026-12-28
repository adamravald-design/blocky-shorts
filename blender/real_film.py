# A moving picture in the real-looking world: python real_film.py <scene.py> <folder> <W> <H> <samples> <first-last[:step]|a,b,c> ['{"json":"settings"}']
# The world is built once, then every picture is worked out from its own number, so any picture can be drawn alone and on any machine. SCANS and KIT say where the scans and the people are.
import bpy, sys, os, json, math, time
HERE=os.path.dirname(os.path.abspath(__file__)); SCENE,OUTD,PW,PH_,SPP,FRM=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]),sys.argv[6]; G=json.loads(sys.argv[7]) if len(sys.argv)>7 else {}; T0=time.time(); sys.path.insert(0,HERE); os.makedirs(OUTD,exist_ok=True); tell=lambda s:print('>>> '+s,flush=True)
import OpenEXR, numpy as np, air
from PIL import Image
bpy.ops.wm.read_factory_settings(use_empty=True); G.setdefault('scans',os.environ.get('SCANS','')); G.setdefault('dir',os.environ.get('KIT','')); src=open(SCENE,encoding='utf-8').read()
exec(src[:src.index('# ==== world')])                                                   # the scene's own settings come before the kits
for part in ('kit.py','realkit.py','rig.py',G.get('world','world_winter.py')): exec(compile(open(HERE+'/'+part,encoding='utf-8').read(),part,'exec'))
exec(compile(src,SCENE,'exec'))
if 'cycles' not in bpy.context.preferences.addons: bpy.ops.preferences.addon_enable(module='cycles')
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_adaptive_sampling=True; cy.adaptive_threshold=G.get('noise',.04); cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.transparent_max_bounces=8; cy.transmission_bounces=3; cy.volume_bounces=0; cy.sample_clamp_indirect=6; cy.caustics_refractive=False; cy.caustics_reflective=False
vl=sc.view_layers[0]; vl.use_pass_z=True; r=sc.render; r.use_persistent_data=True; r.resolution_x,r.resolution_y=PW,PH_; r.image_settings.media_type='MULTI_LAYER_IMAGE'; r.image_settings.file_format='OPEN_EXR_MULTILAYER'; r.image_settings.color_depth='16'; r.motion_blur_shutter=.5; r.motion_blur_position='CENTER'
if G.get('band'): r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x=0,1; r.border_min_y,r.border_max_y=1-G['band'][1],1-G['band'][0]      # only a strip of the picture, to mend something in a finished film (fractions from the top)
def rd(f): pt={p.name().split('.')[-1]:np.asarray(list(p.channels.values())[0].pixels) for p in OpenEXR.File(f).parts}; z=pt['Depth'].astype(np.float64); return pt['Combined'][...,:3],z[...,0] if z.ndim==3 else z
tell('built in %.0f s, %d things'%(time.time()-T0,len(bpy.data.objects)))
L=[f for q in FRM.strip(',').split(',') for f in (lambda a,st:range(int(a[0]),int(a[-1])+1,st))(q.split(':')[0].split('-'),int(q.split(':')[1]) if ':' in q else 1)]   # first-last[:step], any number of them with commas between
def aim(o,c):                                                                     # c: place, turn (3x3), angle
    o.location=c[0]; o.rotation_mode='QUATERNION'; q=mu.Matrix(np.asarray(c[1]).tolist()).to_quaternion(); aim.q=q if not hasattr(aim,'q') or aim.q.dot(q)>=0 else -q; o.rotation_quaternion=aim.q; cam.angle=c[2]
raw=OUTD+'/_%d.exr'%os.getpid(); r.filepath=raw
if G.get('dry'):                                                                  # only the acting, no drawing: which faces are used, how fast bodies turn and cameras move
    CM=[]
    for f in L: frame(f); c=camera(f); CM.append((f,np.asarray(c[0]).tolist(),np.asarray(c[1]).tolist(),float(c[2])))
    json.dump(dict(faces=sorted(globals().get('FACES_USED',FACE_IMG)),track={k:[(q[0],q[1].tolist(),float(q[2])) for q in v] for k,v in globals().get('TRACK',{}).items()},miss=globals().get('MISS',[]),cam=CM),open(OUTD+'/dry.json','w')); tell('dry run done'); sys.stdout.flush(); os._exit(0)
for f in L:
    out=OUTD+'/%05d.png'%f
    if os.path.exists(out): continue
    t=time.time(); info=frame(f); c0,c,c1=camera(f-.5),camera(f),camera(f+.5); fast_=np.linalg.norm(c1[0]-c0[0])/max(1.0,info.get('focus',10))+np.linalg.norm(c1[1]-c0[1]); co.animation_data_clear(); MV=info.get('moves') or ([(o_,info['move'][1]) for o_ in info['move'][0]] if info.get('move') else []); r.use_motion_blur=bool(fast_>.012 or MV)
    if MV:                                                                       # things that fly along with the camera: they move too while the picture is taken, so they stay sharp
        for o_,vel in MV:
            l_=o_.location.copy()
            for k,g_ in((0,-.5),(2,.5)): o_.location=l_+V([float(x)*g_ for x in vel]); o_.keyframe_insert('location',frame=k)
            for fc in (o_.animation_data.action.fcurves if hasattr(o_.animation_data.action,'fcurves') else [x for l in o_.animation_data.action.layers for s_ in l.strips for b_ in s_.channelbags for x in b_.fcurves]):
                for kp in fc.keyframe_points: kp.interpolation='LINEAR'
            o_.location=l_
    if r.use_motion_blur:
        for k,q in((0,c0),(2,c1)): aim(co,q); co.keyframe_insert('location',frame=k); co.keyframe_insert('rotation_quaternion',frame=k)
        for fc in (co.animation_data.action.fcurves if hasattr(co.animation_data.action,'fcurves') else [x for l in co.animation_data.action.layers for s_ in l.strips for b_ in s_.channelbags for x in b_.fcurves]):
            for kp in fc.keyframe_points: kp.interpolation='LINEAR'
        sc.frame_set(1)
    else: aim(co,c)
    bpy.ops.render.render(write_still=True); [o_.animation_data_clear() for o_,_ in MV]; t1=time.time(); im,Z=rd(raw); Z=np.where(Z<=0,1e9,Z) if G.get('band') else Z; GG=dict(G,**info.get('grade',{})); GG['haze']=info['haze']; Image.fromarray(air.finish(im,Z,dict(loc=c[0],rot=c[1],fov=c[2]),GG,info.get('vols',()),f/30,f)).save(out+'.part.png'); os.replace(out+'.part.png',out); tell('picture %d: drawn %.1f s, air %.1f s%s'%(f,t1-t,time.time()-t1,', blur' if r.use_motion_blur else ''))
if os.path.exists(raw): os.remove(raw)
sys.stdout.flush(); os._exit(0)
