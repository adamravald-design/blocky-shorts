# One picture from a scene file, for pictures the owner chooses from: python still.py <scene.py> <out.png> <W> <H> <samples> ['{"json":"settings"}']
import bpy, sys, os, json, math, time
HERE=os.path.dirname(os.path.abspath(__file__)); SCENE,OUTF,W,H,SPP=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); G=json.loads(sys.argv[6]) if len(sys.argv)>6 else {}; T0=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
src=open(HERE+'/render.py',encoding='utf-8').read(); GLOW=src[src.index('def glow('):src.index('fr=[f for f')]
for part in (HERE+'/kit.py',HERE+'/'+G.get('world','world_lumi.py'),SCENE): exec(compile(open(part,encoding='utf-8').read(),part,'exec'))
import numpy as np; _g=glow; exec(GLOW.replace('def glow(','def bloom('))
if 'cycles' not in bpy.context.preferences.addons: bpy.ops.preferences.addon_enable(module='cycles')
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=8; cy.transparent_max_bounces=12; cy.transmission_bounces=6; cy.volume_bounces=0; cy.sample_clamp_indirect=6; cy.use_light_tree=True; sc.cycles_curves.shape='RIBBONS'; cy.caustics_refractive=False; cy.caustics_reflective=False
sc.render.resolution_x,sc.render.resolution_y=W,H; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=G.get('exp',.15); sc.render.image_settings.file_format='PNG'; sc.render.filepath=OUTF+'.raw.png'; print('built in %.0f s'%(time.time()-T0),flush=True)
bpy.ops.render.render(write_still=True); bloom(OUTF+'.raw.png',OUTF); os.remove(OUTF+'.raw.png'); print('done in %.0f s'%(time.time()-T0),flush=True); os._exit(0)
