# Renders a kit: blender -b --factory-startup -P render.py -- [--quick] [--only 12-15] [--size 720x1280] [--samples 48]     Reads job.json next to it. Stop and start as you like: finished pictures are kept.
import bpy, sys, os, json, time, math, traceback
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(HERE); A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []; QUICK='--quick' in A; opt=lambda n:A[A.index(n)+1] if n in A else None
G=json.load(open(HERE+'/job.json')); G['dir']=HERE; bpy.ops.wm.read_factory_settings(use_empty=True)
for part in ('kit.py','cast.py',G['world']): exec(compile(open(HERE+'/'+part,encoding='utf-8').read(),part,'exec'))
def gpu():
    P=bpy.context.preferences.addons['cycles'].preferences if 'cycles' in bpy.context.preferences.addons else None
    if P is None: bpy.ops.preferences.addon_enable(module='cycles'); P=bpy.context.preferences.addons['cycles'].preferences
    for kind in ('OPTIX','CUDA','HIP','ONEAPI','METAL'):
        try: P.compute_device_type=kind; P.get_devices(); d=[x for x in P.devices if x.type==kind]
        except Exception: continue
        if d:
            for x in P.devices: x.use=x.type==kind
            return kind,' + '.join(x.name for x in d)
    return None,'no graphics card found, using the processor'
kind,name=gpu(); W,H=(G['w'],G['h']) if not QUICK else (270,480); spp=G['samples'] if kind else G.get('samples_cpu',32); spp=8 if QUICK else int(opt('--samples') or spp)
if opt('--size'): W,H=map(int,opt('--size').split('x'))
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='GPU' if kind else 'CPU'; cy.samples=spp; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=6; cy.volume_bounces=0; cy.sample_clamp_indirect=6; cy.use_light_tree=True; sc.cycles_curves.shape='RIBBONS'; sc.render.use_persistent_data=True
if kind: cy.denoising_use_gpu=True
sc.render.resolution_x,sc.render.resolution_y=W,H; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=G.get('exp',.15); sc.render.image_settings.file_format='PNG'
def glow(src,dst):                                                      # soft light round lamps and the moon, then a little more colour
    im=bpy.data.images.load(src); w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(h,w,4); c=a[...,:3]; hi=np.clip((c-.686)*3,0,1); q=2; s=hi[:h//q*q,:w//q*q].reshape(h//q,q,w//q,q,3).mean((1,3)); hh,ww=s.shape[:2]; F=np.fft.rfft2(np.pad(s,((hh//4,)*2,(ww//4,)*2,(0,0))),axes=(0,1)); ph,pw=hh+2*(hh//4),ww+2*(ww//4); fy,fx=np.fft.fftfreq(ph)[:,None],np.fft.rfftfreq(pw)[None]
    for r,k in((W/90,.55),(W/22,.5),(W/8,.38)): b=np.fft.irfft2(F*np.exp(-2*(math.pi*r/q)**2*(fy**2+fx**2))[...,None],s=(ph,pw),axes=(0,1))[hh//4:hh//4+hh,ww//4:ww//4+ww]; b=np.repeat(np.repeat(b,q,0),q,1); c=1-(1-c)*(1-np.clip(np.pad(b,((0,h-b.shape[0]),(0,w-b.shape[1]),(0,0)),mode='edge')*k,0,1))
    m=c.mean(); c=m+(c-m)*1.06; y=(c@np.array([.299,.587,.114],np.float32))[...,None]; a[...,:3]=np.clip(y+(c-y)*1.12,0,1); im.pixels.foreach_set(a.ravel()); im.filepath_raw=dst; im.file_format='PNG'; im.save(); bpy.data.images.remove(im)
fr=[f for f in FRAMES if G['from']<=f<=G['to']]; fr=fr[:2] if QUICK else fr; one=[int(q) for q in opt('--only').split('-')] if opt('--only') else None; fr=[f for f in fr if not one or one[0]<=f<=one[-1]]; PD=OUT+('/pictures_quick' if QUICK else '/pictures'); os.makedirs(PD,exist_ok=True); fn=lambda f:'%s/%05d.png'%(PD,f)
todo=[f for f in fr if not os.path.exists(fn(f))]; T=[]; say=lambda s:print('\n   >>> '+s+'\n',flush=True); say('Drawing with: %s. %d of %d pictures left.'%(name,len(todo),len(fr)))
for k,f in enumerate(todo):
    t=time.time(); scene_at(f); sc.render.filepath=PD+'/_raw.png'; bpy.ops.render.render(write_still=True); glow(PD+'/_raw.png',PD+'/_done.png'); os.replace(PD+'/_done.png',fn(f)); T.append(time.time()-t); per=sorted(T[1:] or T)[len(T[1:] or T)//2]
    say('Picture %d of %d: %.1f seconds. About %d minutes left.'%(len(fr)-len(todo)+k+1,len(fr),T[-1],math.ceil(per*(len(todo)-k-1)/60)))
if T: 
    per=sorted(T[1:] or T)[len(T[1:] or T)//2]; open(OUT+('/RESULT_quick.txt' if QUICK else '/RESULT.txt'),'w').write('Graphics card: %s (%s)\nPicture size: %d x %d, quality %d\nSeconds per picture: %.1f\nA whole video of 2 min 15 s (4050 pictures) would take about %.1f hours\n'%(name,kind or 'CPU',W,H,spp,per,per*4050/3600))
if one: os._exit(0)                                                      # only some pictures: another machine makes the film
# the film
mp4=OUT+('/quick.mp4' if QUICK else '/'+G['name']+'.mp4'); vs=bpy.data.scenes.new('film'); vs.render.resolution_x,vs.render.resolution_y=W,H; vs.render.fps=G['fps']; vs.view_settings.view_transform='Standard'; vs.sequence_editor_create(); st=vs.sequence_editor.strips; im=st.new_image('p',fn(fr[0]),2,1)
for f in fr[1:]: im.elements.append(os.path.basename(fn(f)))
im.frame_final_duration=len(fr) if hasattr(im,'frame_final_duration') else None
if G.get('audio'): st.new_sound('a',HERE+'/'+G['audio'],1,1)
vs.frame_start,vs.frame_end=1,len(fr); r=vs.render; r.use_sequencer=True; s=r.image_settings; s.media_type='VIDEO'; s.file_format='FFMPEG'; r.ffmpeg.format='MPEG4'; r.ffmpeg.codec='H264'; r.ffmpeg.constant_rate_factor='PERC_LOSSLESS'; r.ffmpeg.ffmpeg_preset='GOOD'; r.ffmpeg.audio_codec='AAC'; r.ffmpeg.audio_bitrate=192; r.filepath=mp4; r.use_file_extension=False
bpy.ops.render.render(animation=True,scene='film'); assert os.path.getsize(mp4)>1000; say('READY: '+mp4)
