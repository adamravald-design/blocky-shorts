#!/usr/bin/env python3
"""Read public YouTube pages (titles, views). Free: no key, no vidIQ credits. Read-only.
  yt_public.py search "query one" "query two" ...    originality check (YouTube shows a sample, not everything)
  yt_public.py channel @handle @handle2 ...          newest shorts of each channel with view counts
"""
import json, re, signal, statistics, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

def page(url):
    r = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en"})
    html = urllib.request.urlopen(r, timeout=25).read().decode("utf8", "replace")
    m = re.search(r"ytInitialData\s*=\s*(\{.*?\});</script>", html, re.S)
    if not m: raise RuntimeError("page layout not recognised")
    return json.loads(m.group(1))

def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)

def num(s):
    m = re.search(r"([\d.,]+)\s*([KMB]?)", s or "")
    return int(float(m[1].replace(",", "")) * {"": 1, "K": 1e3, "M": 1e6, "B": 1e9}[m[2]]) if m else 0

def items(data):
    out, seen = [], set()
    for d in walk(data):
        if "shortsLockupViewModel" in d:
            s = d["shortsLockupViewModel"]; o = s.get("overlayMetadata", {})
            vid = next((x["videoId"] for x in walk(s.get("onTap", {})) if "videoId" in x), "")
            t, v, who = o.get("primaryText", {}).get("content", ""), next((x["content"] for x in walk([o.get("secondaryText", {}), o.get("secondRow", {})]) if "views" in str(x.get("content", ""))), ""), ""
        elif "videoRenderer" in d:
            s = d["videoRenderer"]; vid = s.get("videoId", "")
            t = "".join(r["text"] for r in s.get("title", {}).get("runs", []))
            v = s.get("viewCountText", {}).get("simpleText", "")
            who = "".join(r["text"] for r in s.get("ownerText", {}).get("runs", []))
        else: continue
        if vid and vid not in seen:
            seen.add(vid); age = re.search(r"· (.*ago)", v)
            out.append((num(v), t, who or (age[1] if age else ""), vid))
    return out

def run(mode, q):
    try:
        if mode == "search":
            return q, items(page("https://www.youtube.com/results?hl=en&search_query=" + urllib.parse.quote_plus(q)))
        return q, items(page(f"https://www.youtube.com/@{q.lstrip('@')}/shorts?hl=en"))
    except Exception as e: return q, f"FAILED: {e}"

if __name__ == "__main__":
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    if len(sys.argv) < 3 or sys.argv[1] not in ("search", "channel"): sys.exit(__doc__)
    with ThreadPoolExecutor(4) as ex:
        for q, r in ex.map(lambda q: run(sys.argv[1], q), sys.argv[2:]):
            print(f"\n## {q}")
            if isinstance(r, str) or not r: print(r or "no results (NOT proof that the idea is free)"); continue
            if sys.argv[1] == "channel":
                print(f"{len(r)} shorts, median {int(statistics.median(x[0] for x in r)):,} views (order = newest first)")
            for v, t, who, vid in r[:48 if sys.argv[1] == "channel" else 20]:
                print(f"{v:>12,}  {t[:110]}  {'| ' + who if who else ''}  {vid}")
