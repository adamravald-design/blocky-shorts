# High above the air: a man under a balloon, the Space Station, a person in a window. Runs after sky_lib.py.
def balloon():                                                                     # a huge, thin, half see-through balloon; its foot is at 0
    m=bpy.data.materials.new('balloon'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=srgb('#eef4fb'); b.inputs['Roughness'].default_value=.22; b.inputs['Alpha'].default_value=.62; b.inputs['Coat_Weight' if 0 else 'Coat Weight'].default_value=.5; tc=node(nt,'ShaderNodeTexCoord'); w=node(nt,'ShaderNodeTexNoise',i_Scale=1.6,i_Detail=6); mp=node(nt,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.18); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],w.inputs['Vector']); bp=node(nt,'ShaderNodeBump',i_Strength=.5,i_Distance=.25); nt.links.new(w.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    t,u=np.meshgrid(np.linspace(0,2*np.pi,145),np.linspace(0,1,90),indexing='ij'); from scipy.interpolate import PchipInterpolator as PI_; r=PI_([0,.12,.35,.62,.85,.96,1],[.10,.55,3.6,8.6,9.4,5.6,.0])(u); z=PI_([0,.35,.62,.85,.96,1],[0,9.5,18,26,29.4,30.0])(u); g=1+.020*np.cos(24*t)*np.sin(np.pi*u); o=grid('balloon',r*g*np.cos(t),r*g*np.sin(t),z,m); b=B(); G_=mat('blg','#c9ced4',.3,Metallic=.8)[0]; b.cone((0,0,-.35),.30,.5,G_,20,r2=.16); return [o,mk(b,'balloonfoot')]
class Chute:                                                                       # a parachute that opens: a = 0 (a packed roll) .. 1 (wide and round)
    def __init__(s):
        s.S=[]; t=np.linspace(0,1,9); C_=[mat('chu%d'%i,c,.8)[0] for i,c in enumerate(('#f0762a','#f7f7f4'))]
        for i in range(14): o=grid('chute',*np.meshgrid(np.linspace(0,1,8),np.linspace(0,1,14),indexing='ij'),np.zeros((8,14)),C_[i%2]); s.S.append(o)
        s.L=[Rope(8,.022,mat('chl','#e9e4d6',.8)[0],'chline') for i in range(14)]; s.o=s.S+[r.o for r in s.L]; [setattr(o,'hide_render',True) for o in s.o]; HIDE.append(lambda f:[setattr(o,'hide_render',True) for o in s.o])
    def pose(s,f,top,to,a):                                                        # hangs over `to`, its crown at `top`
        top,to=A(top,float),A(to,float); ax=nrm(top-to); e1=nrm(np.cross(ax,[0,1,.01])); e2=np.cross(ax,e1); R_=.35+5.4*a; H=1.0+2.6*a**.5
        for i,o in enumerate(s.S):
            u=np.linspace(0,1,8)[:,None]; v=np.linspace(0,1,14)[None]; an=(i+u)/14*2*np.pi; pu=np.sin(np.pi*u); r=R_*np.sin(v*1.45)*(1+.05*pu*v)*(1+.05*(1-a)*np.sin(an*5+f*.7)); d=H*(1-np.cos(v*1.45))+.05*np.sin(an*3+f*.9)*v; P=top+r[...,None]*(np.cos(an)[...,None]*e1+np.sin(an)[...,None]*e2)-(d+0*an)[...,None]*ax; upgrid_(o,P); o.hide_render=False; s.L[i].set(P[0,-1][None]*(1-np.linspace(0,1,8)[:,None])+to[None]*np.linspace(0,1,8)[:,None]); s.L[i].o.hide_render=False
def upgrid_(o,P): o.data.vertices.foreach_set('co',P.reshape(-1,3).astype(np.float32).ravel()); o.data.update()
# ==== the Space Station: a long lattice beam across x, eight golden wings, white rooms in a row along y; about 110 wide. Its middle is at 0
def station():
    W_=ownmat('stw','plastered_wall_04',5,'#eceff2',1.7,.0,.45,bump=.02,dirt=.35); G_=mat('stg','#b9bfc6',.35,Metallic=.7)[0]; D_=mat('std','#30353c',.5)[0]; FO_=mat('stfoil','#d9a43a',.3,Metallic=.9)[0]; WG=mat('stgl','#8fc6ff',.05,Coat_Weight=1.0)[0]; WL=mat('stlit','#ffd9a0',.4,Emission_Strength=1.0)[0]
    try: WL.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=srgb('#ffcf8a'); WL.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=3.0
    except Exception: pass
    m,nt,b=mat('stsol','#b0752a',.35); tc=node(nt,'ShaderNodeTexCoord').outputs['Object']; br=node(nt,'ShaderNodeTexBrick',i_Scale=1.0); br.offset=0; br.inputs['Color1'].default_value=srgb('#c98a2e'); br.inputs['Color2'].default_value=srgb('#a96a22'); br.inputs['Mortar'].default_value=srgb('#3a2410'); br.inputs['Mortar Size'].default_value=.035; br.inputs['Brick Width'].default_value=.9; br.inputs['Row Height'].default_value=.9; mp=node(nt,'ShaderNodeMapping'); nt.links.new(tc,mp.inputs[0]); sw=node(nt,'ShaderNodeSeparateXYZ'); nt.links.new(tc,sw.inputs[0]); cx=node(nt,'ShaderNodeCombineXYZ'); nt.links.new(sw.outputs[0],cx.inputs[0]); nt.links.new(sw.outputs[2],cx.inputs[1]); nt.links.new(cx.outputs[0],br.inputs['Vector']); nt.links.new(br.outputs[0],b.inputs['Base Color']); b.inputs['Metallic'].default_value=.55; b.inputs['Coat Weight'].default_value=.6
    b=B(); n=46; xs=np.linspace(-52,52,n)                                            # the beam
    for y,z in((-1.1,-1.1),(-1.1,1.1),(1.1,-1.1),(1.1,1.1)): b.box((0,y,z),(104,.22,.22),G_)
    for i,x in enumerate(xs):
        [b.box((x,y,0),(.14,.14,2.2),G_) for y in(-1.1,1.1)]; [b.box((x,0,z),(.14,2.2,.14),G_) for z in(-1.1,1.1)]
        if i<n-1: w=xs[1]-xs[0]; an=math.atan2(2.2,w); [b.box((x+w/2,y,0),(math.hypot(w,2.2),.10,.10),G_,(0,-an if i%2 else an,0)) for y in(-1.1,1.1)]
        if i%7==3: b.box((x,0,0),(1.7,1.7,1.7),(FO_,W_)[i%2])
    for sx in(-1,1):
        for x in(sx*31,sx*47):
            b.cone((x,0,-1.7),.8,3.4,G_,20)
            for sz in(-1,1):
                b.box((x,0,sz*2.6),(1.2,1.0,1.8),W_); b.box((x,.12,sz*16.5),(.35,.35,27),G_)
                for q in(-1,1): b.box((x+q*2.75,0,sz*17),(4.7,.07,26),m); b.box((x+q*2.75,0,sz*30.3),(4.9,.5,.5),W_); b.box((x+q*2.75,0,sz*3.8),(4.9,.5,.5),W_)
        for k in(-1,0,1): b.box((sx*(16+k*3.6),4.6,.4),(3.2,8.6,.14),W_); b.box((sx*(16+k*3.6),4.6,.30),(2.9,8.3,.1),mat('strad','#dfe6ee',.4)[0])
    ax=mu.Matrix.Rotation(-math.pi/2,4,'X'); ay=mu.Matrix.Rotation(math.pi/2,4,'Y')
    def room(y0,L_,r,x=0,z=-4.2,M_=W_): b.cone((x,y0,z),r,L_,M_,36,r2=r,ax=ax); [b.cone((x,y0+e*L_-.18,z),r*1.05,.36,G_,36,r2=r*1.05,ax=ax) for e in(.0,.33,.67,1.0)]; [b.box((x+r*1.0*math.cos(a),y0+L_/2,z+r*1.0*math.sin(a)),(.09,L_*.86,.09),D_) for a in np.linspace(.4,2.8,4)]
    room(-15,9,2.15); room(-5.6,10.6,2.3); room(5.4,8,2.1); room(13.8,10.5,2.0); b.cone((0,24.3,-4.2),2.0,1.9,D_,30,r2=.9,ax=ax); b.cone((0,-15,-4.2),2.15,-1.5,G_,36,r2=1.2,ax=ax) if 0 else b.cone((0,-16.4,-4.2),1.25,1.45,G_,36,r2=2.15,ax=ax)
    for sx in(-1,1): b.cone((sx*2.0,-10.5,-4.2),2.0,sx*7.5,W_,36,r2=2.0,ax=ay) if sx>0 else b.cone((-9.5,-10.5,-4.2),2.0,7.5,W_,36,r2=2.0,ax=ay); [b.cone((sx*2+sx*e*7.5-.16,-10.5,-4.2),2.1,.32,G_,36,r2=2.1,ax=ay) for e in(.1,.5,.98)]
    b.box((0,0,-2.0),(2.2,2.4,2.4),G_); [b.box((sx*7,21,-4.2),(10,2.8,.10),m) for sx in(-1,1)]; [b.box((sx*2.4,21,-4.2),(1.2,.3,.3),G_) for sx in(-1,1)]
    for y in(-12.5,-3.2,-.2,2.6,8,10.6): b.cone((2.02 if y>5 else 2.2,y,-3.9),.52,.16,G_,24,r2=.52,ax=ay); b.cone((2.10 if y>5 else 2.28,y,-3.9),.40,.12,WL,24,r2=.40,ax=ay)
    b.blob((5,0,2.6),(1.3,1.3,.5),W_,3,0); b.cone((5,0,1.1),.12,1.4,G_,10); b.cone((-6,-.4,1.1),.10,6,G_,8); b.blob((-6,-.4,7.3),(.3,.3,.3),mat('stred','#ff4a3a',.4,Emission_Strength=2.0)[0],2,0); return mk(b,'station')
def cabin():                                                                       # a wall of the Station from outside with one big round window, and the lit room behind it. The wall is y = 0, outside is -y, the window's middle is 0
    b=B(); W_=ownmat('cbw','plastered_wall_04',2.4,'#e7eaee',1.8,.0,.5,bump=.02,dirt=.35); G_=mat('stg','#b9bfc6',.35,Metallic=.7)[0]; D_=mat('std','#30353c',.5)[0]; IN=ownmat('cbi','plastered_wall_04',3,'#eef1f4',1.8,.0,.6,bump=.01,dirt=.15); R_=3.1; n=64; th=np.linspace(0,2*np.pi,n+1); out=[]
    for j,(r0,r1,y0,y1,M_) in enumerate(((R_,R_+.55,-.55,-.55,G_),(R_+.55,R_+.75,-.55,0,G_),(R_,R_,-.55,.9,D_),(R_+.75,11.,0,0,W_),(R_,12.,.9,.9,IN))):
        P=[(r*math.cos(a),y,r*math.sin(a)) for r,y in((r0,y0),(r1,y1)) for a in th[:-1]]; b.add(P,[[i,(i+1)%n,n+(i+1)%n,n+i][::(1 if j!=4 else -1)] for i in range(n)],M_)
    for a in np.linspace(0,2*math.pi,17)[:-1]: b.blob(((R_+.28)*math.cos(a),-.56,(R_+.28)*math.sin(a)),(.11,.07,.11),D_,2,0)
    for z in(-8.6,-5.6,5.6,8.6): b.box((0,-.02,z),(22,.05,.05),D_)
    for x in(-8,-5.2,5.2,8): b.box((x,-.02,0),(.05,.05,22),D_)
    [b.box((x,-.35,z),(.18,.18,1.9),mat('cbh','#e8b021',.4)[0]) for x in(-6.4,6.4) for z in(-2.4,2.4)]; [b.box((x,-.18,z+q*.9),(.22,.36,.18),G_) for x in(-6.4,6.4) for z in(-2.4,2.4) for q in(-1,1)]
    b.box((0,9.2,0),(14,.2,14),IN); [b.box((sx*6.0,5,0),(.2,8.4,14),IN) for sx in(-1,1)]; [b.box((0,5,sz*5.6),(14,8.4,.2),IN) for sz in(-1,1)]
    for i,(x,z,c) in enumerate(((-3.6,2.6,'#2f7fd0'),(-3.6,.2,'#c9ced4'),(-3.6,-2.2,'#e8b021'),(3.6,2.6,'#c9ced4'),(3.6,.2,'#d8402e'),(3.6,-2.2,'#c9ced4'))): b.box((x,8.7,z),(2.5,.9,2.1),mat('cbx%d'%i,c,.6)[0]); b.box((x,8.2,z-.7),(1.3,.12,.18),D_)
    b.box((0,8.9,2.4),(3.6,.4,2.3),D_); b.box((0,8.66,2.4),(3.2,.06,1.9),mat('cbs','#1f5f8a',.3,Emission_Strength=1.2)[0]); b.box((0,5,5.3),(5.5,1.1,.25),mat('cbl','#fff3dc',.4,Emission_Strength=9.0)[0]); o=mk(b,'cabin'); g=B(); gm,nt,bb=mat('cbg','#cfe6ff',.02,Coat_Weight=1.0); bb.inputs['Alpha'].default_value=.04; g.cone((0,.25,0),R_,.05,gm,64,r2=R_,ax=mu.Matrix.Rotation(-math.pi/2,4,'X')); q=mk(g,'cbglass'); q.visible_shadow=False; return [o,q]

class Spit:                                                                        # foam that boils out of his mouth: many small bubbles that swell, wobble up and burst
    def __init__(s,n=90,seed=5):
        m,nt,b=mat('spit','#f2f8fd',.06,Coat_Weight=1.0); b.inputs['Alpha'].default_value=.80; b.inputs['Subsurface Weight'].default_value=.35; b.inputs['Subsurface Scale'].default_value=.05; q=B(); q.blob((0,0,0),(1,1,1),m,3,0); g=mat('spitg','#ffffff',.2,Emission_Strength=1.0)[0]; q.blob((-.42,-.80,.46),(.17,.10,.14),g,1,0); o=mk(q,'spit'); s.o=[o]+[bpy.data.objects.new('spit',o.data) for _ in range(n-1)]; [col.objects.link(a) for a in s.o[1:]]; rg=np.random.default_rng(seed); s.q=rg.uniform(-1,1,(n,6)); s.n=n; [setattr(a,'hide_render',True) for a in s.o]; HIDE.append(lambda f:[setattr(a,'hide_render',True) for a in s.o])
    def pose(s,f,M,f0,f1,full):                                                    # M(f): the head's place; bubbles are born between f0 and f1, at their thickest from `full`
        life=26.
        for i,o in enumerate(s.o):
            a,b,c,d,e,g=s.q[i]; k=math.floor((f-i*.31-f0)/life/1.12); b0=f0+i*.31+k*life*1.12; t=(f-b0)/life*(1+.25*c)
            if not(0<=t<1) or b0<f0 or b0>f1 or (i/s.n)>.18+.82*clamp((b0-f0)/max(1,full-f0)): continue
            r=(.035+.040*abs(d))*(1.15 if i%7==0 else .85)*min(1,t*4.5+.1)*(1+.5*t)*(1 if t<.93 else 1+3*(t-.93)); sd=(1 if a>0 else -1); L=A([.20*a+sd*(.30+.75*abs(e))*t**1.15+.05*math.sin(t*9+g*3),-.665-.06*abs(b)-.75*t*(.35+.65*abs(d)),.30+.06*b+(.95*t**2.0)*(.35+.65*abs(c))-.10*math.sin(t*3.1)]); H_=M(f)@fr_(I3,L); o.location=tuple(H_[:3,3]); w=1+.10*math.sin(f*1.1+i); o.scale=(r*w,r*w,r/w); o.rotation_euler=(0,0,a*.4); o.hide_render=False
