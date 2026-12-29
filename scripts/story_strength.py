"""How strong is a true story, whoever tells it? Free public pages only. python3 scripts/story_strength.py <stories.json>
stories.json: {name: {"re": "words the title must have", "q": ["search", ...]}}. Only Shorts 1-21 days old whose title fits; the MIDDLE of them, so one lucky video does not decide.
Read it with care: YouTube search picks the sample, and it shows good videos sooner than flops."""
import subprocess,re,sys,json,os,statistics as st
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); Q=json.load(open(sys.argv[1]))
def run(q): return subprocess.run([sys.executable,H+'/yt_public.py','search',q],capture_output=True,text=True).stdout
def age(a):
    m=re.search(r'\b(\d+) ?(min|h|d|w|mo|y)\b.*ago',a); return None if not m else int(m[1])*dict(min=1/1440,h=1/24,d=1,w=7,mo=30,y=365)[m[2]]
keys=[(k,q) for k in Q for q in Q[k]['q']]
with ThreadPoolExecutor(5) as P: R=dict(zip(keys,P.map(run,[q for _,q in keys])))
T=[]
for k in Q:
    V={}
    for q in Q[k]['q']:
        for l in R[(k,q)].splitlines():
            m=re.match(r'\s*([\d,]+)\s{2}(.*?)\s+\|\s+(.*?)\s+(\S{11})$',l)
            if m and re.search(Q[k]['re'],m[2],re.I): V[m[4]]=(int(m[1].replace(',','')),m[2][:70],age(m[3]))
    n=sorted((v for v in V.values() if v[2] and 1<=v[2]<=21),reverse=True); T.append((int(st.median([v[0] for v in n])) if n else 0,len(n),sum(v[0]>=1e4 for v in n),k,max([v[0] for v in V.values()] or [0]),n[:3]))
print('middle | fresh Shorts | of them over 10K | story | best ever seen')
for a in sorted(T,reverse=True):
    print(f'{a[0]:>8,} {a[1]:>4} {a[2]:>4}  {a[3]}  (best {a[4]:,})'); [print('            ',f'{v[0]:,}',v[1],f'{v[2]:.0f}d') for v in a[5]]
