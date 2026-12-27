# Every shot's camera path against everything solid: prints what the camera goes THROUGH or comes NEAR (0.3). Run after the film files are loaded (see film_check.py). sys.argv: shot names, like 6,8,19
# campath.py i j : every shot's camera path (all frames) against the scene as it stands in 3 moments of the shot. Prints what the camera flies through or nearly touches.
import sys; LS_=sys.argv[1].split(','); sys.argv=['prev.py','dbg','8x8','1']; exec(open('prev.py').read())
fly0=fly; KEYS=[]
def fly(t,keys,*a,**k): KEYS[:]=[keys,a,k]; return fly0(t,keys,*a,**k)
def one_(S_):
    a,b=S_['t0'],S_['t1']; f0,f1=round(a*30),round(b*30)-1; out={}
    for q in(.15,.5,.85):
        f=int(f0+(f1-f0)*q); [setattr(o,'hide_viewport',False) for o in sc.objects if o.hide_viewport]; scene_at(f); [setattr(o,'hide_viewport',True) for o in sc.objects if o.hide_render]; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); K=list(KEYS); P=[]
        lo,hi=int(f0+(f1-f0)*(q-.18)),int(f0+(f1-f0)*(q+.18))
        for g in range(max(f0,lo),min(f1,hi)+1): fly0(g/30,K[0],*K[1],**K[2]); P.append((g,CAM['p'].copy(),CAM['q'].copy()))
        for (g,p,l),(g2,p2,_) in zip(P,P[1:]):
            d=V(p2)-V(p)
            if d.length>1e-4:
                r=sc.ray_cast(dg,V(p),d.normalized(),distance=d.length+.12)
                if r[0]: out.setdefault('THROUGH '+r[4].name,[]).append(g)
            v=(V(l)-V(p)).normalized()
            for u in((0,0,1),(0,0,-1),tuple(v.cross(V((0,0,1)))),tuple(-v.cross(V((0,0,1)))),tuple(v)):
                r=sc.ray_cast(dg,V(p),V(u).normalized(),distance=.3)
                if r[0]: out.setdefault('NEAR '+r[4].name,[]).append(g); break
    if out: print('##',S_['name'],{k:(min(v),max(v),len(v)) for k,v in out.items()},flush=True)
[one_(q) for q in SHOTS if q['name'].split()[0] in LS_]
print('done')
