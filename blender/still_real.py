# One picture with air in it: python still_real.py <scene.py> <out.png> <W> <H> <samples> ['{"json":"settings"}'].  Draws with Cycles, then adds haze by true distance and height, bloom and colours.
import bpy, sys, os, json, math, time
HERE=os.path.dirname(os.path.abspath(__file__)); SCENE,OUTF,W,H,SPP=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); G=json.loads(sys.argv[6]) if len(sys.argv)>6 else {}; T0=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True); G.setdefault('scans',os.environ.get('SCANS','')); G.setdefault('dir',os.environ.get('KIT',''))
for part in ('kit.py','realkit.py','rig.py',G.get('world','world_winter.py')): exec(compile(open(HERE+'/'+part,encoding='utf-8').read(),part,'exec'))
print('kit %.0f s'%(time.time()-T0),flush=True); exec(compile(open(SCENE,encoding='utf-8').read(),SCENE,'exec'))
if 'cycles' not in bpy.context.preferences.addons: bpy.ops.preferences.addon_enable(module='cycles')
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_adaptive_sampling=True; cy.adaptive_threshold=G.get('noise',.03); cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=G.get('bounces',5); cy.diffuse_bounces=3; cy.transparent_max_bounces=8; cy.transmission_bounces=4; cy.volume_bounces=0; cy.sample_clamp_indirect=6; cy.caustics_refractive=False; cy.caustics_reflective=False
vl=sc.view_layers[0]; vl.use_pass_z=True; r=sc.render; r.resolution_x,r.resolution_y=W,H; r.image_settings.media_type='MULTI_LAYER_IMAGE' if hasattr(r.image_settings,'media_type') else r.image_settings.media_type; r.image_settings.file_format='OPEN_EXR_MULTILAYER'; r.image_settings.color_depth='32'; r.filepath=OUTF+'.exr'
c_=G.get('crop')
if c_: r.use_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=c_
print('built in %.0f s, %d objects'%(time.time()-T0,len(bpy.data.objects)),flush=True); bpy.ops.render.render(write_still=True); print('drawn in %.0f s'%(time.time()-T0),flush=True)
json.dump(dict(loc=list(co.location),rot=[list(x) for x in co.matrix_world.to_3x3()],fov=cam.angle,haze=HAZE,G={k:v for k,v in G.items() if k not in('faces',)}),open(OUTF+'.json','w')); os._exit(0)
