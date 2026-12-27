# film_join.py <pictures folder> <captions folder> <sound.wav> <out.mp4> [--crf 16] [--from f --to f]
# Puts the spoken words on the finished pictures (one word at a time) and joins them with the sound. For pictures drawn in the cloud (film.yml, --plain).
import sys,os,json,subprocess; from PIL import Image
A=sys.argv[1:]; opt=lambda n,d:A[A.index(n)+1] if n in A else d
P,C,S,O=A[:4]; FPS=30; fr=sorted(int(f[:5]) for f in os.listdir(P) if f[:5].isdigit() and f.endswith('.png')); a,b=int(opt('--from',0)),int(opt('--to',fr[-1])); have=set(fr); miss=[f for f in range(a,b+1) if f not in have]
if miss: print('MISSING',len(miss),'pictures, first',miss[:5],'(the picture before is held)')
CI=json.load(open(C+'/index.json')); W,H=Image.open(f'{P}/{fr[0]:05d}.png').size; k=W/1080; cc={}
def word(t):
    c=None
    for q in CI:
        if q[0]<=t+.5/FPS: c=q
        else: break
    if c is None: return None
    if c[1] not in cc: im=Image.open(C+'/'+c[1]).convert('RGBA'); cc[c[1]]=im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),Image.LANCZOS) if k!=1 else im
    return cc[c[1]],(round(c[2]*k),round(c[3]*k))
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-ss',str(a/FPS),'-t',str((b-a+1)/FPS),'-i',S,'-map','0:v','-map','1:a','-c:v','libx264','-preset','slow','-crf',opt('--crf','16'),'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:a','aac','-b:a','256k','-movflags','+faststart',O],stdin=subprocess.PIPE)
last=None
for f in range(a,b+1):
    if f in have: last=Image.open(f'{P}/{f:05d}.png').convert('RGB')
    im=(last or Image.new('RGB',(W,H))).copy(); w=word(f/FPS)
    if w: im.paste(w[0],w[1],w[0])
    ff.stdin.write(im.tobytes())
ff.stdin.close(); assert ff.wait()==0; print('READY',O,b-a+1,'pictures',os.path.getsize(O)//1024,'KB')
