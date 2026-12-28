# Words and sound on a drawn film: python finish_film.py <pictures folder> <words.json> <font.ttf> <sound.wav> <out.mp4> [height of the words 0-1] [names] [width of the film, such as 1080: pictures are made bigger first, so the words stay sharp]
import sys,os,json,glob,subprocess,tempfile
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import captions
from PIL import Image
P,WJ,F,AU,OUT=sys.argv[1:6]; HY=float(sys.argv[6]) if len(sys.argv)>6 else .66; T=tempfile.mkdtemp(); captions.BASE=1920*HY; captions.main(WJ,F,T+'/c',*(sys.argv[7:8])); I=json.load(open(T+'/c/index.json')); C={}
L=sorted(f for f in glob.glob(P+'/[0-9]*.png') if '.part' not in f); W,H=Image.open(L[0]).size; BIG=int(sys.argv[8]) if len(sys.argv)>8 else W; H=H*BIG//W; W=BIG; k=W/1080
OV=None                                                                          # a film can have a painter of its own (counters, names): a file with draw(picture, number)
if len(sys.argv)>9: import runpy; OV=runpy.run_path(sys.argv[9],init_globals=dict(FONT=F))['draw']
f0=[int(os.path.basename(f)[:5]) for f in L]; assert f0==list(range(f0[0],f0[0]+len(L))),'pictures missing: %s'%sorted(set(range(f0[0],f0[-1]+1))-set(f0))[:20]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',AU,'-map','0:v','-map','1:a','-c:v','libx264','-crf','15' if W<1000 else '18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for n,f in zip(f0,L):
    im=Image.open(f).convert('RGB'); im=im if im.width==W else im.resize((W,H),Image.LANCZOS); c=None
    if OV: im=OV(im,n) or im
    for q in I:
        if q[0]<=n/30+.017: c=q
    if c:
        if c[1] not in C: a=Image.open(T+'/c/'+c[1]); C[c[1]]=a.resize((max(1,round(a.width*k)),max(1,round(a.height*k))),Image.LANCZOS)
        im.paste(C[c[1]],(round(c[2]*k),round(c[3]*k)),C[c[1]])
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); print(len(L),'pictures ->',OUT)
