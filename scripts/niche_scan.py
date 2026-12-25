#!/usr/bin/env python3
"""Compare niches for blocky 3D shorts. Free public search via yt_public.py.
usage: niche_scan.py "label=query a|query b" ...
Per niche: videos found under 30 days old, median views, share over 100K, best ones.
A search page is a sample chosen by YouTube, not a census."""
import re,subprocess,sys,statistics as st
from pathlib import Path
Y=Path(__file__).with_name('yt_public.py')
niches=[a.split('=',1) for a in sys.argv[1:]]
qs=[q for _,v in niches for q in v.split('|')]
out=subprocess.run([sys.executable,str(Y),'search',*qs],capture_output=True,text=True).stdout
res,cur={},None
for l in out.splitlines():
    if l.startswith('## '): cur=res.setdefault(l[3:].strip(),[]);continue
    m=re.match(r'\s*([\d,]+)\s{2}(.*?)\s+\|\s+(.*?)\s+(\S{11})$',l)
    if m and cur is not None: cur.append((int(m[1].replace(',','')),m[2],m[3],m[4]))
def fresh(a): return bool(re.search(r'\b\d+ ?(min|h|d|w)\b.*ago',a))
for n,v in niches:
    vids={x[3]:x for q in v.split('|') for x in res.get(q,[])}
    f=[x for x in vids.values() if fresh(x[2])]
    if not f: print(f'\n## {n}: {len(vids)} found, none fresh');continue
    vs=[x[0] for x in f]
    print(f'\n## {n}: found {len(vids)}, fresh {len(f)}, median {int(st.median(vs)):,}, over 100K: {sum(a>=1e5 for a in vs)} ({100*sum(a>=1e5 for a in vs)//len(vs)}%)')
    for x in sorted(f,reverse=True)[:5]: print(f'   {x[0]:>11,}  {x[1][:85]} | {x[2]}')
