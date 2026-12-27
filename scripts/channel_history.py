"""Full public Shorts history (oldest -> newest, views) of channels. Read-only, public pages, free.
Use: python3 scripts/channel_history.py <outdir> <channelId or @handle> ...  -> <outdir>/<channelId>.json"""
import sys,json,re,time,urllib.request
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from yt_public import walk,items
H={"User-Agent":"Mozilla/5.0","Accept-Language":"en"}; OUT=sys.argv[1]; __import__("os").makedirs(OUT,exist_ok=True)
def get(u,body=None):
    for k in range(4):
        try:
            r=urllib.request.Request(u,data=json.dumps(body).encode() if body else None,headers={**H,**({"Content-Type":"application/json"} if body else {})})
            return urllib.request.urlopen(r,timeout=30).read().decode('utf8','replace')
        except Exception as e:
            err=e; time.sleep(2*(k+1))
    raise err
def token(d):
    return next((x['continuationCommand']['token'] for x in walk(d) if 'continuationCommand' in x and x['continuationCommand'].get('request','').endswith('BROWSE')),None)
def run(c):
    try:
        base=f"https://www.youtube.com/channel/{c}" if c.startswith('UC') and len(c)==24 else f"https://www.youtube.com/@{c.lstrip('@')}"
        h=get(base+"/shorts?hl=en"); d=json.loads(re.search(r"ytInitialData\s*=\s*(\{.*?\});</script>",h,re.S)[1])
        ver=re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"',h)[1]
        meta=d.get('metadata',{}).get('channelMetadataRenderer',{})
        subs=next((x['content'] for x in walk(d.get('header',{})) if 'subscriber' in str(x.get('content',''))),'')
        out=items(d); grid=[x for x in walk(d) if 'richGridRenderer' in x]; t=token(grid[0] if grid else d); n=0
        seen={o[3] for o in out}
        while t and n<40:
            j=json.loads(get("https://www.youtube.com/youtubei/v1/browse?prettyPrint=false",{"context":{"client":{"clientName":"WEB","clientVersion":ver,"hl":"en","gl":"US"}},"continuation":t}))
            new=[o for o in items(j) if o[3] not in seen]; seen|={o[3] for o in new}; out+=new; t=token(j) if new else None; n+=1
        r=dict(key=c,title=meta.get('title'),id=meta.get('externalId'),subs=subs,more=bool(t),videos=[dict(v=o[0],t=o[1],id=o[3]) for o in out][::-1])
        json.dump(r,open(f"{OUT}/{r['id'] or c}.json",'w')); return f"{c:28} {r['title']!s:26} {subs!s:20} {len(out)} shorts {'(cut)' if t else ''}"
    except Exception as e: return f"{c} FAILED {type(e).__name__} {e}"
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        for l in ex.map(run,sys.argv[2:]): print(l,flush=True)
