import sys
from PIL import Image,ImageDraw
out=sys.argv[1];F=[]
for r in sys.argv[2:]:
    a,b,s=(float(x) for x in r.split(':')); t=a
    while t<b: F.append(round(t*30)); t+=s
W=6;w,h=320,180;im=Image.new('RGB',(W*w,(len(F)+W-1)//W*h),(70,70,70))
for i,f in enumerate(F):
    try: p=Image.open('full/%05d.jpg'%f)
    except Exception: continue
    p.draft('RGB',(640,360)); p=p.resize((w-3,h-3)); ImageDraw.Draw(p).text((4,2),'%.2f'%(f/30),fill=(255,255,0)); im.paste(p,(i%W*w,i//W*h))
im.save(out)
