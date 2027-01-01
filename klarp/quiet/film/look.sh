# look.sh: two frames of every shot (or the shots given) as contact sheets l0.png ...
rm -rf lk; mkdir lk
node film3.js 0 1 x shots > shots.json
python3 -I - "$@" <<'P'
import json,sys
L=json.load(open('shots.json')); ids=[int(a) for a in sys.argv[1:]] or range(len(L)); F=[]
for i in ids:
    a,b=L[i]; n=2 if b-a<6 else 3
    if b-a<.8: n=1
    F+=[(i,int((a+(b-a)*(k+.93)/n*(1 if n>1 else 1))*30) if n>1 else int((a+b)/2*30)) for k in range(n)]
json.dump(F,open('lk.json','w'))
for q in range(4): open('lk%d.txt'%q,'w').write(','.join(str(f) for i,f in F[q::4]))
P
for q in 0 1 2 3; do node film3.js 0 1 lk $(cat lk$q.txt) & done; wait
/home/user/blocky-shorts/.venv/bin/python - <<'P'
import json
from PIL import Image,ImageDraw
F=json.load(open('lk.json')); n=24
for s in range(0,len(F),n):
    S=Image.new('RGB',(1928,1632),(90,90,90)); d=ImageDraw.Draw(S)
    for j,(i,f) in enumerate(F[s:s+n]):
        S.paste(Image.open('lk/%05d.jpg'%f).resize((478,269),Image.LANCZOS),(j%4*482,j//4*272)); d.text((j%4*482+4,j//4*272+255),'%d  %.1f'%(i,f/30),fill=(255,255,0))
    S.save('l%d.png'%(s//n))
print(len(F))
P
