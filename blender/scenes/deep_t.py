# test: does anything of Klerk go into what he passes?
G['world']='world_deep.py'
# ==== world
exec(compile(open(HERE+'/scenes/deep_zoom.py',encoding='utf-8').read(),'deep_zoom','exec'))
from mathutils.bvhtree import BVHTree as BV
from mathutils import Vector as VV
def wv(o): n=len(o.data.vertices); a=np.empty(n*3); o.data.vertices.foreach_get('co',a); M=np.array(o.matrix_world); return a.reshape(-1,3)@M[:3,:3].T+M[:3,3]
def T_():
    for f in range(*G['r3']):
        frame(f); bpy.context.view_layer.update(); mine=[(j,o) for j,L in K.parts.items() for o in L if o.type=='MESH']+([('torch',o) for o in K.tor[:2]] if f>=475 else []); mine=[(j,o,wv(o)) for j,o in mine if not o.hide_render]
        for n,L in (('whale',WL.all),('tower',TWS),('ever',EVER),('ship',SHIP),('sign',SIGN),('ledge',[LG]),('beast',[o for b_ in BEASTS.values() for o in b_.all]),('diver',[o for q in DV.parts.values() for o in q])):
            for o in L:
                if o.type!='MESH' or o.hide_render or not len(o.data.polygons): continue
                W=wv(o); lo,hi=W.min(0),W.max(0); c=[(j,V[((V>lo)&(V<hi)).all(1)][::7]) for j,_,V in mine]; c=[(j,V) for j,V in c if len(V)]
                if not c: continue
                t=BV.FromPolygons([tuple(v) for v in W],[tuple(p.vertices) for p in o.data.polygons])
                for j,V in c:
                    k_=0
                    for v in V:
                        h_=0; p=VV(v); d=VV((.0123,1,.0171))
                        while h_<40:
                            q=t.ray_cast(p,d)
                            if q[0] is None: break
                            h_+=1; p=q[0]+d*1e-3
                        k_+=h_%2
                    if k_: print('>>> IN',f,j,n,o.name,k_)
T_()
print('>>> tested',G['r3'])
