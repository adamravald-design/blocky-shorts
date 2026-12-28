# long videos (4+ min) from YouTube's public search, last month; then subscriber counts of the channels
import urllib.request,urllib.parse,json,re,statistics as st
from concurrent.futures import ThreadPoolExecutor
H={'User-Agent':'Mozilla/5.0','Accept-Language':'en-US,en','Cookie':'CONSENT=YES+1; SOCS=CAI'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=25).read().decode('utf8','replace')
def num(s):
    m=re.search(r'([\d.,]+)\s*([KMB])?',s or ''); return 0 if not m else int(float(m[1].replace(',',''))*{'K':1e3,'M':1e6,'B':1e9}.get(m[2],1))
def walk(o):
    if isinstance(o,dict):
        if 'videoRenderer' in o: yield o['videoRenderer']
        for v in o.values(): yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
def tx(x): return (x or {}).get('simpleText') or ''.join(r['text'] for r in (x or {}).get('runs',[]))
def search(q):
    out=[]
    for sp in ('EgQIBBAB',):   # this month, videos
        try: t=get('https://www.youtube.com/results?hl=en&gl=US&search_query='+urllib.parse.quote(q)+'&sp='+sp)
        except Exception as e: print('fail',q,e); continue
        m=re.search(r'var ytInitialData = (\{.*?\});</script>',t,re.S)
        if not m: print('no data',q); continue
        for v in walk(json.loads(m[1])):
            L=tx(v.get('lengthText')); p=[int(a) for a in L.split(':')] if L else []
            s=sum(a*60**i for i,a in enumerate(reversed(p)))
            u=((v.get('ownerText') or {}).get('runs') or [{}])[0]; b=u.get('navigationEndpoint',{}).get('browseEndpoint',{}).get('canonicalBaseUrl','')
            if s>=240: out.append((v['videoId'],num(tx(v.get('viewCountText'))),s,tx(v.get('title')),tx(v.get('ownerText')),b))
    return out
RAW={}
def subs(b):
    try: t=get('https://www.youtube.com'+b+'?hl=en&gl=US')
    except Exception: return b,None
    t=t.replace('\\u00a0',' ').replace('\u00a0',' ')
    h=t
    m=re.search(r'"accessibilityLabel":"([\d.,]+)\s*(K|M|B|thousand|million|billion)? subscribers?, ',h)
    RAW[b]=m[0] if m else None
    if not m: return b,None
    return b,int(float(m[1].replace(',',''))*{None:1,'K':1e3,'thousand':1e3,'M':1e6,'million':1e6,'B':1e9,'billion':1e9}[m[2]])
N={'how it is built 3D':['how it was built 3d animation','ancient engineering 3d animation','how castles were built 3d','roman engineering 3d explained','how tunnels are built 3d animation','how bridges are built 3d animation'],
'blocky/Roblox story':['roblox story animation full movie','blocky scary story animation','roblox horror story animation full','in this town story animation full','sad roblox story full movie','roblox story narrated long'],
'3D what if / story explainer':['what if 3d animation explained','3d animated story long','what happens if 3d animation','survival story 3d animation','history story 3d animation','scary story 3d animation narrated']}
import sys
N=dict([list(N.items())[int(sys.argv[1])]])
with ThreadPoolExecutor(12) as P:
    for n,qs in N.items():
        V={v[0]:v for r in P.map(search,qs) for v in r}; S=dict(P.map(subs,{v[5] for v in V.values() if v[5]}))
        L=list(V.values()); sm=sorted([v for v in L if S.get(v[5]) is not None and S[v[5]]<5000],key=lambda v:-v[1]); q=[v[1] for v in sm]
        print(f'\n## {n}: {len(L)} long videos this month, median {int(st.median([v[1] for v in L])) if L else 0:,}; middle length {int(st.median([v[2] for v in L]))//60 if L else 0} min; known subs {sum(S.get(v[5]) is not None for v in L)}')
        if q: print(f'   small channels (<5K subs): {len(q)} videos, median {int(st.median(q)):,}, over 1K {100*sum(x>=1e3 for x in q)//len(q)}%, over 10K {100*sum(x>=1e4 for x in q)//len(q)}%')
        for v in sm[:9]: print(f'   {v[1]:>9,} | {v[2]//60}:{v[2]%60:02d} | {S[v[5]]} subs | {v[4][:22]} | {v[3][:75]}')

