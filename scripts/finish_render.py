#!/usr/bin/env python3
"""Finish a cloud render where some pieces ran out of time: keeps the pieces that are done, splits the missing frames over up to 20 machines, joins all.
usage: [REDO=1463-1668,2332-2536] finish_render.py <project> <old_run_id[,later_run_id...]> <out_dir> [new_run_id: already started]
Old pieces are kept 1 day; nothing else in the project may have changed since. REDO = whole old pieces to render again (a scene in them was changed)."""
import glob, json, os, re, subprocess, sys, time
P, OLD, OUT = sys.argv[1:4]; REPO = os.environ.get("REPO", "adamravald-design/blocky-shorts"); T = f"{OUT}/_pieces"; os.makedirs(T, exist_ok=True)
sh = lambda *c, **k: subprocess.run(c, check=True, capture_output=True, **k).stdout
api = lambda path, q: sh("gh", "api", f"repos/{REPO}/{path}", "--jq", q, text=True).split("\n")[:-1]
def pieces(run): return {int(m[1]): (int(m[2]), int(m[3]), m[4]) for l in api(f"actions/runs/{run}/jobs?per_page=100", '.jobs[]|.name+" "+(.conclusion//"")') if (m := re.match(r"render \((\d+), (\d+), (\d+)\) (\w*)", l))}
def fetch(run):
    ids = dict(l.split(" ") for l in api(f"actions/runs/{run}/artifacts?per_page=100", '.artifacts[]|select(.name|startswith("chunk-"))|.name+" "+(.id|tostring)')); d = f"{T}/{run}"; os.makedirs(d, exist_ok=True)
    for k, (a, b, ok) in pieces(run).items():
        f = f"{d}/chunk_{k:03d}.mp4"
        if ok == "success" and not os.path.exists(f):
            open(f"{d}/x.zip", "wb").write(sh("gh", "api", f"repos/{REPO}/actions/artifacts/{ids[f'chunk-{k}']}/zip")); sh("unzip", "-o", "-q", f"{d}/x.zip", "-d", d)
        if ok == "success": got[a] = (b, f)
got = {}; miss, at = [], 0
for r in OLD.split(","): fetch(r)
want = sum(s["frames"] for s in json.load(open(f"projects/{P}/final.json"))["shots"]["shots"])
for r in filter(None, os.environ.get("REDO", "").split(",")): a, b = map(int, r.split("-")); assert got.pop(a)[0] == b, "REDO must be whole old pieces"
for a, (b, f) in sorted(got.items()) + [(want, (want, ""))]:                     # the holes between the pieces that are done
    if a > at: miss.append((at, a - 1))
    at = b + 1
total = sum(b - a + 1 for a, b in miss)
print("missing", miss, flush=True)
if len(sys.argv) > 4: R = sys.argv[4]
else:
    size = max(1, -(-total // 17)); rng = [(x, min(b, x + size - 1)) for a, b in miss for x in range(a, b + 1, size)]; assert len(rng) <= 20, rng
    last = lambda: api("actions/runs?per_page=1", ".workflow_runs[0].id")[0]; before = R = last()
    sh("gh", "api", "-X", "POST", f"repos/{REPO}/actions/workflows/render.yml/dispatches", "-f", "ref=main", "-f", f"inputs[project]={P}", "-f", "inputs[chunks]=20", "-f", "inputs[scale]=1", "-f", "inputs[ranges]=" + ",".join(f"{a}-{b}" for a, b in rng))
    while R == before: time.sleep(5); R = last()
print(f"run {R}: https://github.com/{REPO}/actions/runs/{R}", flush=True)
while (st := api(f"actions/runs/{R}", '.status+" "+(.conclusion//"")')[0]).split(" ")[0] != "completed": time.sleep(30)
print(st, flush=True); fetch(R)
if not st.endswith("success"): sys.exit(1)
n = lambda f: int(sh("ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f, text=True).strip().strip(","))
at, files = 0, []
for a, (b, f) in sorted(got.items()): assert a == at and n(f) == b - a + 1, (a, b, at, n(f)); at = b + 1; files.append(f)
assert at == want, (at, want)
open(f"{T}/list.txt", "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in files))
sh("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{T}/list.txt", "-c", "copy", f"{T}/video.mp4")
sh("ffmpeg", "-y", "-v", "error", "-i", f"{T}/video.mp4", "-i", f"public/audio/{P}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/{P}.mp4")
print(f"saved {OUT}/{P}.mp4: {n(f'{OUT}/{P}.mp4')} frames from {len(files)} pieces")
