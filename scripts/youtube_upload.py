#!/usr/bin/env python3
"""Upload a short to YouTube with the Data API v3 (stdlib only).

usage:
  youtube_upload.py check                      # verify credentials: prints the channel the token belongs to
  youtube_upload.py upload <video.mp4> <youtube.json>
env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (GitHub Actions secrets)

youtube.json: {"title": "...", "description": "...", "tags": [...], "categoryId": "27",
               "publishAt": "2026-12-19T12:00:00+02:00"}   # omit publishAt to publish immediately
"""
import json, os, sys, urllib.request, urllib.parse, urllib.error

def token():
    data = urllib.parse.urlencode({"client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
                                   "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
    with urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=data)) as r:
        return json.load(r)["access_token"]

def call(req):
    try:
        with urllib.request.urlopen(req) as r: return r
    except urllib.error.HTTPError as e:
        sys.exit(f"YouTube API error {e.code}: {e.read().decode()[:2000]}")

def check(tok):
    req = urllib.request.Request("https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&mine=true",
                                 headers={"Authorization": f"Bearer {tok}"})
    with urllib.request.urlopen(req) as r: d = json.load(r)
    for c in d.get("items", []): print(f"OK: token works for channel {c['snippet']['title']} ({c['id']}), {c['statistics'].get('subscriberCount')} subs")
    if not d.get("items"): sys.exit("token works but no channel found for this Google account")

def upload(tok, path, meta_path):
    m = json.load(open(meta_path, encoding="utf-8"))
    title = m["title"].replace("<", "").replace(">", "")[:100]
    status = {"selfDeclaredMadeForKids": False, "privacyStatus": "public"}
    if m.get("publishAt"): status.update(privacyStatus="private", publishAt=m["publishAt"])   # YouTube makes it public then
    body = {"snippet": {"title": title, "description": m.get("description", ""), "tags": m.get("tags", [])[:30],
                        "categoryId": str(m.get("categoryId", "27")), "defaultLanguage": "en", "defaultAudioLanguage": "en"},
            "status": status}
    size = os.path.getsize(path)
    init = urllib.request.Request("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
        data=json.dumps(body).encode(), method="POST",
        headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    loc = call(init).headers["Location"]
    with open(path, "rb") as f:
        put = urllib.request.Request(loc, data=f.read(), method="PUT", headers={"Content-Type": "video/mp4", "Content-Length": str(size)})
    with call(put) as r: v = json.load(r)
    vid = v["id"]; st = v.get("status", {})
    print(f"uploaded https://youtube.com/shorts/{vid}  privacy={st.get('privacyStatus')} publishAt={st.get('publishAt')}")
    if st.get("privacyStatus") == "private" and not m.get("publishAt"):
        print("WARNING: YouTube kept it private — the API project is probably not audited yet.")
    thumb = os.path.join(os.path.dirname(meta_path), "thumb.jpg")
    if os.path.exists(thumb): set_thumbnail(tok, vid, thumb)
    out = os.environ.get("GITHUB_OUTPUT")
    if out: open(out, "a").write(f"video_id={vid}\n")

def set_thumbnail(tok, vid, path):
    """Shorts thumbnails only apply after processing finishes. A refusal (channel not eligible yet) is only a warning."""
    import time
    for _ in range(40):
        req = urllib.request.Request(f"https://www.googleapis.com/youtube/v3/videos?part=processingDetails&id={vid}",
                                     headers={"Authorization": f"Bearer {tok}"})
        with urllib.request.urlopen(req) as r: items = json.load(r).get("items", [])
        st = items[0].get("processingDetails", {}).get("processingStatus") if items else None
        if st in ("succeeded", "failed", "terminated"): break
        time.sleep(15)
    data = open(path, "rb").read()
    req = urllib.request.Request(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}", data=data, method="POST",
                                 headers={"Authorization": f"Bearer {tok}", "Content-Type": "image/jpeg", "Content-Length": str(len(data))})
    try:
        with urllib.request.urlopen(req): print("thumbnail set")
    except urllib.error.HTTPError as e:
        print(f"WARNING: thumbnail not set ({e.code}): {e.read().decode()[:300]}")

if __name__ == "__main__":
    t = token()
    if sys.argv[1] == "check": check(t)
    elif sys.argv[1] == "upload": upload(t, sys.argv[2], sys.argv[3])
    else: sys.exit(__doc__)
