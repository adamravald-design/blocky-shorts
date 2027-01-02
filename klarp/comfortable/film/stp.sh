# stp.sh out t0 step n ... : strips of 8 per row
python3 - "$@" > sf.txt <<'P'
import sys
a=sys.argv[2:]; F=[]
for i in range(0,len(a),2):
    t,s=float(a[i]),int(a[i+1]); F+=[int(round(t*30))+k*s for k in range(8)]
print(' '.join(map(str,F)))
P
rm -rf sq; mkdir sq; for q in 0 1 2 3; do node film3.js 0 1 sq $(tr ' ' '\n' < sf.txt | sort -un | awk "NR%4==$q" | paste -sd,) >/dev/null & done; wait
python3 - $1 <<'P'
import sys
from PIL import Image,ImageDraw
F=open('sf.txt').read().split(); S=Image.new('RGB',(8*240,len(F)//8*138),(90,90,90)); d=ImageDraw.Draw(S)
for i,f in enumerate(F):
    S.paste(Image.open('sq/%05d.jpg'%int(f)).resize((238,134)),(i%8*240,i//8*138)); d.text((i%8*240+3,i//8*138+120),'%.2f'%(int(f)/30),fill=(255,255,0))
S.save(sys.argv[1])
P
