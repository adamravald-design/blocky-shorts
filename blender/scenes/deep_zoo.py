# a test picture: all animals of deep_animals.py side by side
G['world']='world_deep.py'; G.setdefault('exp',.25); G.setdefault('sat',1.12)
# ==== world
for _n in('deep_lib','deep_things','deep_animals'): exec(compile(open(HERE+'/scenes/%s.py'%_n,encoding='utf-8').read(),_n,'exec'))
HIDE+=[lambda f:[setattr(o,'hide_render',True) for o in K.tor[:3]],lambda f:[setattr(q[0],'hide_render',True) for q in SNOW]]
@shot(0,400)
class Z:
    def act(s,f):
        deep(1.0); K.show(False); L=(('turtle',(-4.6,0,8.5),(-1,-.5,.0)),('sword',(4.2,0,8.5),(-1,-.35,0)),('squid',(-4.4,0,3.6),(-1,-.3,.1)),('angler',(4.4,0,3.2),(-1,-.8,0)),('dumbo',(-4.4,0,-3),(0,0,1)),('snail',(4.4,0,-3),(-1,-.5,0)))
        for n,p,h in L: BEASTS[n].pose(f,p,h,7.0 if n in('turtle','angler','snail') else 5.4 if n=='dumbo' else 8.2)
        bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
        for n,_,_ in L:
            for o in BEASTS[n].all:
                if o.type=='LIGHT': continue
                e=o.evaluated_get(dg); B8=np.array([list(o.matrix_world@__import__('mathutils').Vector(c)) for c in e.bound_box]); d_=np.ptp(B8,0).max()
                if d_>9.5: print('>>> BIG',n,o.name,round(float(d_),1))
        keylight((-6,-22,14),(0,0,2),9000,'#ffffff',8); return dict(focus=22,haze=AIRH)
    def cam(s,f): return camto((0,-26,3),(0,0,3),52,f,1,0)
