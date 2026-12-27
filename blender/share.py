"""Shares the pictures of a film out between machines. python share.py <scene or list> <first-last[:step]> <this machine> <how many>
A list is a file blender/scenes/<name>.txt with one line for each scene: `winter_town 240-1003,1838-1879`. Prints one line for each scene: `scene 1,5,9,`"""
import os, sys
name,frames,k,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); D=os.path.dirname(os.path.abspath(__file__))+'/scenes/'
def rng(t): return [f for q in t.split(',') if q for f in (lambda a,s:range(int(a[0]),int(a[-1])+1,s))(q.split(':')[0].split('-'),int(q.split(':')[1]) if ':' in q else 1)]
want=set(rng(frames)); rows=[q.split() for q in open(D+name+'.txt') if q.strip()] if os.path.exists(D+name+'.txt') else [[name,frames]]; at=0
for scene,r in rows:
    fs=[f for f in rng(r) if f in want]; mine=[f for i,f in enumerate(fs) if (i+at)%n==k]; at+=len(fs)
    if mine: print(scene,','.join(map(str,mine))+',')
