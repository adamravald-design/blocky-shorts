# Draws a whole film: blender -b --factory-startup -P film_render.py -- [--quick] [--only 0-211] [--size 720x1280] [--samples 48] [--dry]     Reads job.json next to it. Finished pictures are kept, so stop and start as you like.
import bpy, sys, os, json, time, math, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); OUTD=os.path.dirname(HERE); ARGV=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []; QUICK='--quick' in ARGV; optn=lambda n:ARGV[ARGV.index(n)+1] if n in ARGV else None
JOB=json.load(open(HERE+'/job.json')); G={'dir':HERE,**JOB}; tell=lambda s:print('\n   >>> '+s+'\n',flush=True); srcf=lambda p:compile(open(HERE+'/'+p,encoding='utf-8').read(),p,'exec'); BL=HERE+'/world.blend'
if not os.path.exists(BL):
    tell('Building the world. This happens once and takes a few minutes.'); bpy.ops.wm.read_factory_settings(use_empty=True)
    NS=dict(G=G,bpy=bpy,sys=sys,os=os,json=json,time=time,math=math,np=np,__name__='film')
    for q in JOB['parts']+[JOB['build']]: exec(srcf(q),NS)
    NS['build_world'](); G=NS['G']; PANES=NS['PANES']; np.savez_compressed(HERE+'/faces.npz',**G['faces']); np.savez_compressed(HERE+'/panes.npz',**{k+'/'+q:v.astype(np.float32) for k,d in PANES.items() for q,v in d.items()}); json.dump(dict(slide=G['slide']),open(HERE+'/world.json','w')); bpy.ops.wm.save_as_mainfile(filepath=HERE+'/_w.blend',compress=True); os.replace(HERE+'/_w.blend',BL)
bpy.ops.wm.open_mainfile(filepath=BL); G={'dir':HERE,**JOB}; NS=dict(G=G,bpy=bpy,sys=sys,os=os,json=json,time=time,math=math,np=np,__name__='film')      # the film has its own names
for q in JOB['parts']: exec(srcf(q),NS)
s_=open(HERE+'/'+JOB['build'],encoding='utf-8').read(); exec(compile(s_[:s_.index('def build_world')],JOB['build'],'exec'),NS)
for q in JOB['film']: exec(srcf(q),NS)
sc,FPS,SHOTS,scene_at=(NS[q] for q in('sc','FPS','SHOTS','scene_at'))
def gpu():
    if 'cycles' not in bpy.context.preferences.addons: bpy.ops.preferences.addon_enable(module='cycles')
    P_=bpy.context.preferences.addons['cycles'].preferences
    for kind in('OPTIX','CUDA','HIP','ONEAPI','METAL'):
        try: P_.compute_device_type=kind; P_.get_devices(); d=[x for x in P_.devices if x.type==kind]
        except Exception: continue
        if d:
            for x in P_.devices: x.use=x.type==kind
            return kind,' + '.join(x.name for x in d)
    return None,'no graphics card found, using the processor'
kind,name=gpu(); w,h=(JOB['w'],JOB['h']) if not QUICK else (270,480); spp=JOB['samples'] if kind else JOB.get('samples_cpu',32); spp=8 if QUICK else int(optn('--samples') or spp)
if optn('--size'): w,h=map(int,optn('--size').split('x'))
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='GPU' if kind else 'CPU'; cy.samples=spp; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=6 if h>800 else 4; cy.sample_clamp_indirect=6; cy.use_light_tree=True; sc.cycles_curves.shape='RIBBONS'; sc.render.use_persistent_data=True; sc.render.resolution_percentage=100
if kind: cy.denoising_use_gpu=True
sc.render.resolution_x,sc.render.resolution_y=w,h; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.render.image_settings.file_format='PNG'
# ---- after drawing: light spills softly from lamps and snow, a little more colour, then the spoken word
def load(p): im=bpy.data.images.load(p); a=np.empty(im.size[0]*im.size[1]*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(im.size[1],im.size[0],4); return im,a
CI=json.load(open(HERE+'/captions/index.json')) if os.path.exists(HERE+'/captions/index.json') else []; CC={}
def caption(a,t):
    c=None
    for q in CI:
        if q[0]<=t+.5/FPS: c=q
        else: break
    if c is None: return
    H_,W_=a.shape[:2]; k=W_/1080
    if c[1] not in CC:
        im,p=load(HERE+'/captions/'+c[1]); bpy.data.images.remove(im); p=p[::-1].copy(); p[...,:3]*=p[...,3:]; n=max(1,round(1/k))
        if k!=1: hh,ww=max(1,round(p.shape[0]*k)),max(1,round(p.shape[1]*k)); C=np.cumsum(np.cumsum(np.pad(p,((1,0),(1,0),(0,0))).astype(np.float64),0),1); y=np.linspace(0,p.shape[0],hh+1); x=np.linspace(0,p.shape[1],ww+1); f=lambda Y,X:(lambda yi,xi,fy,fx:(C[yi][:,xi]*(1-fy)*(1-fx)+C[np.minimum(yi+1,p.shape[0])][:,xi]*fy*(1-fx)+C[yi][:,np.minimum(xi+1,p.shape[1])]*(1-fy)*fx+C[np.minimum(yi+1,p.shape[0])][:,np.minimum(xi+1,p.shape[1])]*fy*fx))(np.floor(Y).astype(int),np.floor(X).astype(int),(Y%1)[:,None,None],(X%1)[None,:,None]); I=f(y,x); p=((I[1:,1:]-I[:-1,1:]-I[1:,:-1]+I[:-1,:-1])/((p.shape[0]/hh)*(p.shape[1]/ww))).astype(np.float32)
        CC[c[1]]=p
    p=CC[c[1]]; y,x=round(c[3]*k),round(c[2]*k); b=a[::-1][y:y+p.shape[0],x:x+p.shape[1]]; b[...,:3]=b[...,:3]*(1-p[...,3:])+p[...,:3]
def finish(sp,dp,t):
    im,a=load(sp); h,w=a.shape[:2]; c=a[...,:3]; hi=np.clip((c-.74)*3,0,1); q=2; s=hi[:h//q*q,:w//q*q].reshape(h//q,q,w//q,q,3).mean((1,3)); hh,ww=s.shape[:2]; F=np.fft.rfft2(np.pad(s,((hh//4,)*2,(ww//4,)*2,(0,0))),axes=(0,1)); ph,pw=hh+2*(hh//4),ww+2*(ww//4); fy,fx=np.fft.fftfreq(ph)[:,None],np.fft.rfftfreq(pw)[None]
    for r,k in((w/90,.22),(w/22,.18),(w/8,.12)): b=np.fft.irfft2(F*np.exp(-2*(math.pi*r/q)**2*(fy**2+fx**2))[...,None],s=(ph,pw),axes=(0,1))[hh//4:hh//4+hh,ww//4:ww//4+ww]; b=np.repeat(np.repeat(b,q,0),q,1); c=1-(1-c)*(1-np.clip(np.pad(b,((0,h-b.shape[0]),(0,w-b.shape[1]),(0,0)),mode='edge')*k,0,1))
    m=.45; c=m+(c-m)*1.05; y=(c@np.array([.299,.587,.114],np.float32))[...,None]; a[...,:3]=np.clip(y+(c-y)*1.10,0,1); 
    if '--plain' not in ARGV: caption(a,t)
    im.pixels.foreach_set(a.ravel()); im.filepath_raw=dp; im.file_format='PNG'; im.save(); bpy.data.images.remove(im)
LAST=int(round(SHOTS[-1]['t1']*FPS))-1; fr=list(range(0,LAST+1)); fr=[60,2000] if QUICK else fr; one=[int(q) for q in optn('--only').split('-')] if optn('--only') else None; fr=[f for f in fr if not one or one[0]<=f<=one[-1]]; PD=OUTD+('/pictures_quick' if QUICK else '/pictures'); os.makedirs(PD,exist_ok=True); fn=lambda f:'%s/%05d.png'%(PD,f)
# ---- the best quality this computer can finish in JOB['hours']: three heavy and light moments are drawn coarse and fine once, the choice is kept for the next start
QF=OUTD+'/quality.txt'
if JOB.get('hours') and (kind or '--test-quality' in ARGV) and not QUICK and not one and not optn('--samples'):
    if os.path.exists(QF): spp=int(open(QF).read().split()[0])
    else:
        tell('Testing how fast your graphics card is (a few minutes, the first picture is slow) ...'); sc.render.filepath=PD+'/_raw.png'; lo,hi=8,40; C0=[]; C1=[]
        for n_,f in enumerate([JOB['test'][0]]+JOB['test']):
            q=[]
            for v in(lo,hi): scene_at(f+(v==hi)); cy.samples=v; t=time.time(); bpy.ops.render.render(write_still=True); q.append(time.time()-t)
            if n_: k=max(1e-4,(q[1]-q[0])/(hi-lo)); C1.append(k); C0.append(max(0,q[0]-lo*k)+2)
        c0,c1=sum(C0)/len(C0),sum(C1)/len(C1); spp=int(max(24,min(JOB['samples'],(JOB['hours']*3600/len(fr)-c0)/c1))); os.remove(PD+'/_raw.png')
        open(QF,'w').write('%d   samples per picture. %.1f s fixed + %.3f s per sample. Delete this file to test again, or write another number (24 = fast, 96 = finest).\n'%(spp,c0,c1)); tell('Quality %d chosen: about %.1f hours for the whole video.'%(spp,(c0+c1*spp)*len(fr)/3600))
    cy.samples=spp
todo=[f for f in fr if not os.path.exists(fn(f))]; T=[]; tell('Drawing with: %s. %d of %d pictures left.'%(name,len(todo),len(fr)))
for k,f in enumerate(todo):
    t=time.time(); s=scene_at(f); sc.render.filepath=PD+'/_raw.png'; bpy.ops.render.render(write_still=True); finish(PD+'/_raw.png',PD+'/_done.png',f/FPS); os.replace(PD+'/_done.png',fn(f)); T.append(time.time()-t); per=sorted(T[1:] or T)[len(T[1:] or T)//2]
    if len(todo)<30 or k%5==0: tell('Picture %d of %d (shot %s): %.1f seconds. About %d minutes left.'%(len(fr)-len(todo)+k+1,len(fr),s['name'].split()[0],T[-1],math.ceil(per*(len(todo)-k-1)/60)))
if os.path.exists(PD+'/_raw.png'): os.remove(PD+'/_raw.png')
if T: per=sorted(T[1:] or T)[len(T[1:] or T)//2]; open(OUTD+('/RESULT_quick.txt' if QUICK else '/RESULT.txt'),'w').write('Graphics card: %s (%s)\nPicture size: %d x %d, quality %d\nSeconds per picture: %.1f\nThis whole video (%d pictures) takes about %.1f hours\n'%(name,kind or 'CPU',w,h,spp,per,LAST+1,per*(LAST+1)/3600))
if one: sys.stdout.flush(); os._exit(0)                                         # only some pictures: another machine makes the film
mp4=OUTD+('/quick.mp4' if QUICK else '/'+JOB['name']+'.mp4'); vs=bpy.data.scenes.new('film'); vs.render.resolution_x,vs.render.resolution_y=w,h; vs.render.fps=FPS; vs.view_settings.view_transform='Standard'; vs.sequence_editor_create(); st=vs.sequence_editor.strips; im=st.new_image('p',fn(fr[0]),2,1)
for f in fr[1:]: im.elements.append(os.path.basename(fn(f)))
im.frame_final_duration=len(fr)
if JOB.get('audio') and not QUICK: st.new_sound('a',HERE+'/'+JOB['audio'],1,1)
vs.frame_start,vs.frame_end=1,len(fr); r=vs.render; r.use_sequencer=True; s=r.image_settings; s.media_type='VIDEO'; s.file_format='FFMPEG'; r.ffmpeg.format='MPEG4'; r.ffmpeg.codec='H264'; r.ffmpeg.constant_rate_factor='PERC_LOSSLESS'; r.ffmpeg.ffmpeg_preset='GOOD'; r.ffmpeg.audio_codec='AAC'; r.ffmpeg.audio_bitrate=192; r.filepath=mp4; r.use_file_extension=False
bpy.ops.render.render(animation=True,scene='film'); assert os.path.getsize(mp4)>1000; tell('READY: '+mp4)
