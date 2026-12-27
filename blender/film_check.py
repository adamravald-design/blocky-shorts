# Goes through a film without drawing it (exec'd after the film's files; argv: a b step): bodies inside things, bodies inside each other, sliding feet, the camera inside something, faces hidden or under the words.
from mathutils.bvhtree import BVHTree
import collections
BV={}
def bvh(c):
    if c in BV: return BV[c]
    if c in('back','aurora'): return None                                    # far away
    if c=='storm' or len(BV)>5: BV.clear()
    vs,fs,own,names=[],[],[],[]; n=0
    for o in COLS[c].all_objects:
        if o.type!='MESH' or o.hide_render or o.name in('DoorL','DoorR','T_sash','N_sash') or not len(o.data.polygons): continue
        me=o.data; v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); M=np.array(o.matrix_world); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]; me.calc_loop_triangles(); q=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',q); vs.append(v); fs.append(q.reshape(-1,3)+n); own+= [len(names)]*(len(q)//3); names.append(o.name); n+=len(v)
    BV[c]=(BVHTree.FromPolygons(np.concatenate(vs).tolist(),np.concatenate(fs).tolist()),own,names) if vs else None; return BV[c]
BOX={'head':(-.62,.62,-.62,.62,.05,1.2),'torso':(-.95,.95,-.45,.45,2.1,3.85),'armL':(.05,.95,-.45,.45,-2.0,-.3),'armR':(-.95,-.05,-.45,.45,-2.0,-.3),'legL':(.05,.95,-.45,.45,-1.95,-.3),'legR':(-.95,-.05,-.45,.45,-1.95,-.3)}
def pts(b,n=3): x0,x1,y0,y1,z0,z1=b; return np.array([[x0+(x1-x0)*i/(n-1),y0+(y1-y0)*j/(n-1),z0+(z1-z0)*k/(n-1),1] for i in range(n) for j in range(n) for k in range(n)])
PT={k:pts(b) for k,b in BOX.items()}
def deep(p,sets,lim=3.0):
    w=(0,'')
    for c in sets:
        b=bvh(c)
        if not b: continue
        r=b[0].find_nearest(V(p),lim)
        if r[0] is None: continue
        d=(V(p)-r[0]).dot(r[1])
        if d<0 and r[3]>w[0]:
            h=b[0].ray_cast(V(p),V((.13,.21,.97))); g=b[0].ray_cast(V(p),V((.3,-.9,.31)))        # really inside: both looks out hit a back side
            if h[0] is not None and g[0] is not None and h[1].dot(V((.13,.21,.97)))>0 and g[1].dot(V((.3,-.9,.31)))>0: w=(r[3],b[2][b[1][r[2]]])
    return w
def boxsd(J,b,P): Q=(np.linalg.inv(J)@P.T).T[:,:3]; k=np.linalg.norm(J[:3,0]); lo,hi=np.array(b[::2]),np.array(b[1::2]); return (np.minimum(Q-lo,hi-Q).min(1)*k).max()
PN_={q.split('/')[0] for q in PN.files}; A_,B_,ST=[int(q) for q in CK]; OUTL=collections.defaultdict(list); CHIN=collections.defaultdict(list)
for f in range(A_,B_,ST):
    s=scene_at(f); nm=s['name'].split()[0]; sets=[c for c in s['sets'] if c in COLS]; bpy.context.view_layer.update(); us=[n for n in USED if isinstance(n,str) and n!='giant']; c=CAM['p']; T=f/FPS
    d=deep(c,sets)
    if d[0]>.02: OUTL[(nm,'CAMERA IN',d[1])].append((T,d[0]))
    for n in us:
        J=who(n).J
        for k,P_ in PT.items():
            if k not in J: continue
            Q=(J[k]@P_.T).T[:,:3]; w=max((deep(q,sets,1.5) for q in Q),key=lambda x:x[0])
            if w[0]>.14: OUTL[(nm,n+' '+k+' in',w[1])].append((T,w[0]))
        for m in us:
            if m==n: continue
            K=who(m).J
            for k in('head','armL','armR','torso'):
                for k2 in('head','torso'):
                    if k in J and k2 in K:
                        x=boxsd(K[k2],BOX[k2],(J[k]@PT[k].T).T)
                        if x>.16: OUTL[(nm,n+' '+k+' in',m+' '+k2)].append((T,x))
        h=J['head']; fc=(h@np.array([0,-.72,.55,1]))[:3]; ch=(h@np.array([0,-.7,.05,1]))[:3]; v=CO.matrix_world.inverted()@V(ch); u=CO.matrix_world.inverted()@V(fc)
        if u.z<0:
            hh=math.tan(CAMO.angle/2); y=.5-.5*(v.y/-v.z)/hh; x=.5+.5*(u.x/-u.z)/(hh*9/16); yf=.5-.5*(u.y/-u.z)/hh; size=.6*np.linalg.norm(h[:3,0])/(-u.z*hh*9/16)
            face=(h[:3,:3]@np.array([0,-1,0]))@nrm(c-fc)/np.linalg.norm(h[:3,0])
            if 0<x<1 and 0<yf<1 and size>.10 and face>.25:
                CHIN[nm].append((round(T,2),n,round(float(y),3),round(float(size),2)))
                if .61<y<.80 and T>.1: OUTL[(nm,n+' mouth near the words','')].append((T,y))
                o_=V(fc); D_=(V(c)-V(fc)); L_=D_.length-.05; D_=D_.normalized(); dg=bpy.context.evaluated_depsgraph_get(); r=(False,)
                for _ in range(30):                                        # glass, and things that are not in this picture, do not count
                    r=sc.ray_cast(dg,o_,D_,distance=max(.01,L_-(o_-V(fc)).length))
                    if not r[0] or not(r[4].hide_render or any(c_.hide_render for c_ in r[4].users_collection) or r[4].name in PN_ or r[4].name.lower().startswith(('flake','bit','puff','snow'))): break
                    o_=r[1]+D_*.01
                if r[0]: OUTL[(nm,n+' face hidden by',r[4].name)].append((T,1))
    if 'giant' in USED:
        for sd in 'LR':
            for k,q in enumerate(list(GI.J[sd]['joints'])+list(GI.J[sd]['tips'])):
                w=deep(np.asarray(q)[:3],sets,2.0)
                if w[0]>.25: OUTL[(nm,'giant hand '+sd+' in',w[1])].append((T,w[0]))
        for n in us:                                                       # his fingers in somebody
            for sd in 'LR':
                Q=np.array([[*np.asarray(q)[:3],1] for q in list(GI.J[sd]['tips'])])
                for k in('head','torso'):
                    x=boxsd(who(n).J[k],BOX[k],Q)
                    if x>.05: OUTL[(nm,'giant finger '+sd+' in',n+' '+k)].append((T,x))
    so={(n,k):(who(n).J[k]@np.array([.5 if k[-1]=='L' else -.5,0,-2,1]))[:3].copy() for n in us for k in('legL','legR')}
    if f+1<B_ and (f+1)/FPS<s['t1']:
        scene_at(f+1)
        for(n,k),q in so.items():
            r=(who(n).J[k]@np.array([.5 if k[-1]=='L' else -.5,0,-2,1]))[:3]; o=so[(n,'legR' if k=='legL' else 'legL')]
            if abs(r[2]-q[2])<.02 and q[2]<=o[2]+.05 and np.hypot(*(r-q)[:2])>.05: OUTL[(nm,n+' '+k+' slides','')].append((T,float(np.hypot(*(r-q)[:2]))))
for k,v in OUTL.items(): print('@@',' | '.join(k),'| %.2f-%.2f s, %d times, worst %.2f at %.2f'%(v[0][0],v[-1][0],len(v),*[(x[1],x[0]) for x in [max(v,key=lambda q:q[1])]][0]))
for k,v in CHIN.items():
    if any(q[2]>.6 for q in v): print('CHIN',k,v)
