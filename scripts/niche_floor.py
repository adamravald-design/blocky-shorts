"""How high is the floor of a niche? Free public pages only. python3 scripts/niche_floor.py <outdir> [niches.json]
Many searches per niche, only Shorts 1-14 days old; then whole histories of a random pick of the channels behind them (hits AND misses), so one lucky channel does not decide."""
import subprocess,re,json,sys,random,urllib.request,urllib.parse,statistics as st,os
from concurrent.futures import ThreadPoolExecutor
O=sys.argv[1]; os.makedirs(O,exist_ok=True); HERE=os.path.dirname(os.path.abspath(__file__)); random.seed(4)
N={"blocky stories (now)":"in this world story shorts|in this town story shorts|roblox story animation shorts|never tell roblox story|in this world everyone|blocky scary story shorts|roblox sad story shorts|in this town never|in this world you can|roblox horror story shorts",
"what if twice/10x":"what if twice as big every time|what if doubled every day|what if 10x bigger|what if every step|what if you grew every hour|what if every jump twice|what if every second faster|what if doubled every second|what if it never stopped growing|what if 3d animation shorts",
"satisfying 3d, no words":"satisfying 3d loop|satisfying blender animation|oddly satisfying 3d simulation|infinite loop 3d animation|3d marble satisfying shorts|glass shatter 3d satisfying|last gap brick satisfying|blocks fit perfectly 3d satisfying|soft body satisfying 3d|satisfying tiles floor 3d loop",
"which one wins test 3d":"which bridge can hold 3d|which wheel wins 3d simulation|can the ball pass 3d simulation|which car can climb 3d simulation|guess which one 3d simulation|will it fit 3d simulation|how many to stop hydraulic press 3d|domino chain reaction 3d|marble race 3d which wins|0% vs 100% simulation 3d",
"how it is built 3d":"how it is built 3d animation shorts|how castles were built 3d|how do they build 3d animation|ancient engineering 3d animation|underground city 3d animation|how tunnels are built 3d|how it works 3d animation shorts|roman engineering 3d shorts|build a house in 3d shorts|bridge construction 3d animation"}
if len(sys.argv)>2: N=json.load(open(sys.argv[2]))                                   # other niches: a JSON file {name: 'search|search|...'}
def age(a):
    m=re.search(r'\b(\d+) ?(min|h|d|w|mo|y)\b.*ago',a)
    return None if not m else int(m[1])*dict(min=1/1440,h=1/24,d=1,w=7,mo=30,y=365)[m[2]]
def who(v):
    try: return json.load(urllib.request.urlopen('https://www.youtube.com/oembed?format=json&url='+urllib.parse.quote('https://www.youtube.com/watch?v='+v),timeout=20))['author_url'].split('@')[-1]
    except Exception: return None
def num(s):
    m=re.search(r'([\d.,]+)\s*(K|M|thousand|million)? subscriber',s.replace('\u00a0',' ')); return 0 if not m else float(m[1].replace(',',''))*{'K':1e3,'thousand':1e3,'M':1e6,'million':1e6}.get(m[2],1)
for n,qs in N.items():
    out=subprocess.run([sys.executable,HERE+'/yt_public.py','search',*qs.split('|')],capture_output=True,text=True).stdout; V={}
    for l in out.splitlines():
        m=re.match(r'\s*([\d,]+)\s{2}(.*?)\s+\|\s+(.*?)\s+(\S{11})$',l)
        if m and age(m[3]) and 1<=age(m[3])<=14: V[m[4]]=int(m[1].replace(',',''))
    vs=sorted(V.values()); pct=lambda L,t:100*sum(q>=t for q in L)//max(1,len(L))
    print(f'\n## {n}\n videos 1-14 days: {len(vs)}, median {int(st.median(vs)):,}, over 3K {pct(vs,3e3)}%, over 10K {pct(vs,1e4)}%, over 100K {pct(vs,1e5)}%',flush=True)
    ids=random.sample(sorted(V),min(60,len(V)))
    with ThreadPoolExecutor(8) as P: ch=sorted({c for c in P.map(who,ids) if c})
    d=O+'/'+re.sub(r'\W+','_',n); subprocess.run([sys.executable,HERE+'/channel_history.py',d,*ch],capture_output=True,text=True); H=[]
    for p in os.listdir(d):
        j=json.load(open(d+'/'+p)); v=[x['v'] or 0 for x in j['videos']]; 
        if len(v)>=5: H.append((num(json.dumps(j['subs'],ensure_ascii=False)),v))
    F=[st.median(v[:10]) for _,v in H]; sm=[v for s,v in H if s<5000]; al=[q for v in sm for q in v]
    if H: print(f' channels {len(H)}: middle of their first ten videos {int(st.median(F)):,}; channels whose first ten had a video over 100K: {100*sum(max(v[:10])>=1e5 for _,v in H)//len(H)}%')
    if al: print(f' small channels (<5K subs) {len(sm)}: median video {int(st.median(al)):,}, over 3K {pct(al,3e3)}%, over 10K {pct(al,1e4)}%, over 100K {pct(al,1e5)}%; channels with a 100K video: {100*sum(max(v)>=1e5 for v in sm)//len(sm)}%',flush=True)
