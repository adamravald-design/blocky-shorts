# Building blocks for Blender worlds: materials (wood, snow, rock, ice, lit windows), a mesh collector, houses, pines, lamps.
# Everything is built by code from a seed, so a new world is a new list of places, not a new pile of models.
import bpy, json, sys, os, math, time, random, bmesh, mathutils as mu, numpy as np
from mathutils import noise as N, Vector as V
R=random.Random(7); sc=bpy.context.scene; col=sc.collection
def srgb(h): h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]
def mat(n,color,rough=.8,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=srgb(color); b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m,m.node_tree,b
def node(nt,t,**k):
    n=nt.nodes.new(t)
    for a,v in k.items():
        if a.startswith('i_'): n.inputs[a[2:].replace('_',' ')].default_value=v
        else: setattr(n,a,v)
    return n
def wood(n,c,c2,worn=.35):
    m,nt,b=mat(n,c,.75); L=nt.links; tc=node(nt,'ShaderNodeTexCoord'); mp=node(nt,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(5,5,.45); L.new(tc.outputs['Object'],mp.inputs[0])
    n1=node(nt,'ShaderNodeTexNoise',i_Scale=2.2,i_Detail=9,i_Roughness=.68); L.new(mp.outputs[0],n1.inputs['Vector'])
    at=node(nt,'ShaderNodeAttribute',attribute_name='rnd'); hs=node(nt,'ShaderNodeHueSaturation'); hs.inputs['Color'].default_value=srgb(c); mr=node(nt,'ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.55; mr.inputs['To Max'].default_value=1.25; L.new(at.outputs['Fac'],mr.inputs['Value']); L.new(mr.outputs[0],hs.inputs['Value'])
    rp=node(nt,'ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.60-worn*.2; rp.color_ramp.elements[1].position=.66; L.new(n1.outputs[0],rp.inputs[0])
    mx=node(nt,'ShaderNodeMix',data_type='RGBA'); mx.inputs[7].default_value=srgb(c2); L.new(rp.outputs[0],mx.inputs[0]); L.new(hs.outputs[0],mx.inputs[6]); L.new(mx.outputs[2],b.inputs['Base Color'])
    bp=node(nt,'ShaderNodeBump',i_Strength=.55,i_Distance=.06); L.new(n1.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
def snowmat():
    m,nt,b=mat('snow','#e9f0fb',.55); L=nt.links; b.inputs['Subsurface Weight'].default_value=.35; b.inputs['Subsurface Radius'].default_value=(.5,.7,1); b.inputs['Subsurface Scale'].default_value=.25
    tc=node(nt,'ShaderNodeTexCoord'); a=node(nt,'ShaderNodeTexNoise',i_Scale=1.3,i_Detail=10,i_Roughness=.62); L.new(tc.outputs['Object'],a.inputs['Vector']); c=node(nt,'ShaderNodeTexNoise',i_Scale=26,i_Detail=3); L.new(tc.outputs['Object'],c.inputs['Vector'])
    ad=node(nt,'ShaderNodeMath',operation='MULTIPLY_ADD'); ad.inputs[1].default_value=.18; L.new(c.outputs[0],ad.inputs[0]); L.new(a.outputs[0],ad.inputs[2])
    bp=node(nt,'ShaderNodeBump',i_Strength=.5,i_Distance=.25); L.new(ad.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    v=node(nt,'ShaderNodeTexVoronoi',i_Scale=38); L.new(tc.outputs['Object'],v.inputs['Vector']); g=node(nt,'ShaderNodeMath',operation='GREATER_THAN'); sp=node(nt,'ShaderNodeSeparateColor'); L.new(v.outputs['Color'],sp.inputs[0]); g.inputs[1].default_value=.965; L.new(sp.outputs[0],g.inputs[0])
    mr=node(nt,'ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.6; mr.inputs['To Max'].default_value=.08; L.new(g.outputs[0],mr.inputs['Value']); L.new(mr.outputs[0],b.inputs['Roughness']); return m
SNOW=snowmat(); RED=wood('red','#8e2a22','#5b3a2a'); GRN=wood('grn','#2f5a43','#4d3a2a'); BLU=wood('blu','#34507a','#54402e'); OCH=wood('och','#b3782c','#5d4026'); TRIM=wood('trim','#e2dccd','#8b7a64',.2); DARK=wood('dark','#4a3222','#2a1c14'); PLANK=wood('plank','#7b5234','#4a301e')
def rock():
    m,nt,b=mat('rock','#77757c',.9); L=nt.links; at=node(nt,'ShaderNodeAttribute',attribute_name='rnd'); r=node(nt,'ShaderNodeValToRGB'); r.color_ramp.elements[0].color=srgb('#4d4c55'); r.color_ramp.elements[1].color=srgb('#8f8a88'); L.new(at.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color'])
    n=node(nt,'ShaderNodeTexNoise',i_Scale=6,i_Detail=8); bp=node(nt,'ShaderNodeBump',i_Strength=.6,i_Distance=.1); L.new(n.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
ROCK=rock(); ICE,_,_=mat('ice','#cfe6ff',.08,Transmission_Weight=.85,IOR=1.31); IRON,_,_=mat('iron','#1b1b20',.4,Metallic=.9)
def glow(n,c,e): m,nt,b=mat(n,c,.5); b.inputs['Emission Color'].default_value=srgb(c); b.inputs['Emission Strength'].default_value=e; return m
def window():
    m,nt,b=mat('win','#ffb45a',.25); L=nt.links; tc=node(nt,'ShaderNodeTexCoord'); s=node(nt,'ShaderNodeSeparateXYZ'); L.new(tc.outputs['UV'],s.inputs[0]); r=node(nt,'ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=srgb('#ffdc8c'); e[1].color=srgb('#c2551a'); L.new(s.outputs[1],r.inputs[0]); n=node(nt,'ShaderNodeTexNoise',i_Scale=3.5); mx=node(nt,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=.8; L.new(tc.outputs['UV'],n.inputs['Vector']); L.new(r.outputs[0],mx.inputs[6]); L.new(n.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=G.get('win',5); return m
WIN=window(); BULB=glow('bulb','#ffc46a',45); FLAME=glow('flame','#ff9a3a',60)
NEED,nt_,b_=mat('needle','#1d3d2c',.7); 
class B:                                                    # collects many small shapes into one mesh, each with its own random value
    def __init__(s): s.v=[];s.f=[];s.m=[];s.r=[];s.mats=[];s.uv={}
    def mi(s,m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def add(s,verts,faces,m,M=None,uv=None):
        o=len(s.v); s.v+=[tuple(M@V(p)) if M else tuple(p) for p in verts]; r=R.random(); k=s.mi(m)
        for i,f in enumerate(faces):
            if uv: s.uv[len(s.f)]=uv[i]
            s.f.append([o+q for q in f]); s.m.append(k); s.r.append(r)
    def box(s,c,size,m,rot=(0,0,0),j=0,M=None):
        x,y,z=[q/2 for q in size]; b=min(x,y,z)*.28; vs=[];                                     # chamfered box
        for sx in(-1,1):
            for sy in(-1,1):
                for sz in(-1,1): vs+= [(sx*(x-b),sy*(y-b),sz*z),(sx*(x-b),sy*y,sz*(z-b)),(sx*x,sy*(y-b),sz*(z-b))]
        bm=bmesh.new(); [bm.verts.new(p) for p in vs]; bm.verts.ensure_lookup_table(); h=bmesh.ops.convex_hull(bm,input=bm.verts); bm.verts.index_update(); vv=[tuple(q.co) for q in bm.verts]; ff=[[q.index for q in f.verts] for f in bm.faces]; bm.free()
        T=mu.Matrix.Translation(V(c)+V([R.uniform(-j,j) for _ in range(3)]))@mu.Euler(rot).to_matrix().to_4x4(); s.add(vv,ff,m,(M@T) if M else T)
    def quad(s,p,m,M=None): s.add(p,[[0,1,2,3]],m,M,[[(0,0),(1,0),(1,1),(0,1)]])
    def cone(s,c,r,h,m,n=7,M=None,r2=0.0,ax=None):
        vs=[(r*math.cos(a*2*math.pi/n),r*math.sin(a*2*math.pi/n),0) for a in range(n)]+[(r2*math.cos(a*2*math.pi/n),r2*math.sin(a*2*math.pi/n),h) for a in range(n)]
        T=mu.Matrix.Translation(V(c)); T=T@ax if ax else T; s.add(vs,[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)]+[list(range(n))[::-1],list(range(n,2*n))],m,(M@T) if M else T)
    def blob(s,c,size,m,sub=2,amp=.25,fr=1.0,M=None,seed=None):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); o=V([R.uniform(0,99)]*3)
        vs=[(p.co*(1+amp*N.noise(p.co*fr+o))) for p in bm.verts]; vs=[(p.x*size[0],p.y*size[1],p.z*size[2]) for p in vs]; ff=[[q.index for q in f.verts] for f in bm.faces]; bm.free(); T=mu.Matrix.Translation(V(c)); s.add(vs,ff,m,(M@T) if M else T)
    def obj(s,name,smooth=True):
        me=bpy.data.meshes.new(name); me.from_pydata(s.v,[],s.f); [me.materials.append(m) for m in s.mats]; me.polygons.foreach_set('material_index',s.m); a=me.attributes.new('rnd','FLOAT','FACE'); a.data.foreach_set('value',s.r)
        if s.uv:
            uv=me.uv_layers.new(); 
            for fi,c in s.uv.items():
                for k,li in enumerate(me.polygons[fi].loop_indices): uv.data[li].uv=c[k]
        me.polygons.foreach_set('use_smooth',[smooth]*len(s.f)); me.update(); 
        if smooth: me.set_sharp_from_angle(angle=math.radians(38))
        return me
def place(me,loc,rot=0,s=1): o=bpy.data.objects.new(me.name,me); o.location=loc; o.rotation_euler=(0,0,rot); o.scale=(s,s,s) if not isinstance(s,tuple) else s; col.objects.link(o); return o
def house(paint,w=11,d=9,h=7.2,rise=5.2,big=True,seed=1):   # front looks to -Y
    R.seed(seed); b=B()
    for side in range(4):                                     # stone foot
        L=w if side%2==0 else d; n=int(L/1.0); 
        for row in range(2):
            for i in range(n+1):
                p=(-L/2+(i+.5*(row%2))*L/n); c={0:(p,-d/2,.35+row*.55),1:(w/2,p,.35+row*.55),2:(p,d/2,.35+row*.55),3:(-w/2,p,.35+row*.55)}[side]; b.blob(c,(.62,.5,.42) if side%2==0 else (.5,.62,.42),ROCK,2,.35,1.4)
    pw=.62
    for side in range(4):                                     # upright planks, each its own
        L=w if side%2==0 else d; n=int(L/pw)
        for i in range(n):
            p=-L/2+(i+.5)*L/n; top=h+(rise*(1-abs(p)/(d/2)) if side%2==1 else 0); z0=1.0; hh=top-z0-R.uniform(0,.05); dep=R.uniform(-.03,.05); a=R.uniform(-.004,.004)
            c={0:(p,-d/2-dep,z0+hh/2),1:(w/2+dep,p,z0+hh/2),2:(p,d/2+dep,z0+hh/2),3:(-w/2-dep,p,z0+hh/2)}[side]
            b.box(c,(L/n*.965,.22,hh) if side%2==0 else (.22,L/n*.965,hh),paint,(a,a,0))
    b.box((0,0,h/2+.4),(w-.2,d-.2,h-.6),DARK)
    for x in(-1,1):
        for y in(-1,1): b.box((x*w/2,y*d/2,h/2+.5),(.6,.6,h-.6),TRIM)
    b.box((0,-d/2-.1,h-.1),(w+.4,.35,.45),TRIM); b.box((0,d/2+.1,h-.1),(w+.4,.35,.45),TRIM)
    sl=math.hypot(d/2+1.1,rise*(d/2+1.1)/(d/2)); an=math.atan2(rise,d/2)
    def roofp(x,t,up,sgn): y=(d/2+1.1)*t; return (x,sgn*(y+up*math.sin(an)),h+rise-rise*y/(d/2)+up*math.cos(an))
    for sgn in(-1,1):
        for i in range(int(sl/.8)): t=(i+.5)*.8/sl; b.box(roofp(0,t,.18,sgn),(w+2,.86,.16),DARK,(-sgn*an*1 if sgn<0 else -an,0,0) if False else ((an if sgn<0 else -an),0,0),.01)
        nx,ny=64,30; vs=[];fs=[]; o=V((seed*3.1,sgn*5,0)); ww=w+2.3                          # thick, soft snow that bulges over the edge
        for lay in(0,1):
            for i in range(nx+1):
                for j in range(ny+1):
                    u,v=i/nx,j/ny; x=(u-.5)*ww; e=min(1,(1-abs(2*u-1))*9)*min(1,(1-v)*8+.0); e=math.sqrt(max(0,1-(1-e)**2)); wob=.28*N.noise(V((x*.45,v*3,0))+o)+.1*N.noise(V((x*1.7,v*9,0))+o)
                    lip=1+.035*N.noise(V((x*.9,3,seed)))+.02*N.noise(V((x*2.6,7,seed))); up=.24+(lay*(.95+wob+.35*v)*max(.05,e) if lay else 0); p=list(roofp(x*(1+(.012 if lay else 0)*e),v*lip,up,sgn)); 
                    if lay and v>.9: p[2]-=(v-.9)*2.2
                    vs.append(tuple(p))
        K=(nx+1)*(ny+1); id=lambda l,i,j:l*K+i*(ny+1)+j
        for i in range(nx):
            for j in range(ny): fs.append([id(1,i,j),id(1,i+1,j),id(1,i+1,j+1),id(1,i,j+1)]); fs.append([id(0,i,j),id(0,i,j+1),id(0,i+1,j+1),id(0,i+1,j)])
            fs.append([id(0,i,ny),id(1,i,ny),id(1,i+1,ny),id(0,i+1,ny)]); 
        for j in range(ny): fs.append([id(0,0,j),id(1,0,j),id(1,0,j+1),id(0,0,j+1)]); fs.append([id(0,nx,j),id(0,nx,j+1),id(1,nx,j+1),id(1,nx,j)])
        b.add(vs,fs,SNOW)
        for i in range(46): 
            x=R.uniform(-ww/2+.3,ww/2-.3); L=R.choice([.3,.45,.7,1.1,1.7])*R.uniform(.7,1.2); p=roofp(x,1.0,.1,sgn); b.cone((p[0],p[1],p[2]+.1),.05+L*.055,-L,ICE,7,r2=.004)
        for x in(-1,1):
            for i in range(9): t=(i+.5)/9; b.box(roofp(x*(w/2+1.02),t,.0,sgn),(.24,sl/9+.05,.6),TRIM,((an if sgn<0 else -an),0,0))
    def win(x,z,ww=2.3,hh=2.5,M=None,dd=None):
        y=-(dd or d)/2-.17; b.quad([(x-ww/2,y,z-hh/2),(x+ww/2,y,z-hh/2),(x+ww/2,y,z+hh/2),(x-ww/2,y,z+hh/2)],WIN,M)
        for sx in(-1,1): b.box((x+sx*ww/2,y-.12,z),(.26,.36,hh+.5),TRIM,M=M); b.box((x+sx*(ww/2+.72),y-.06,z),(1.0,.16,hh+.2),DARK,M=M); [b.box((x+sx*(ww/2+.72),y-.16,z-hh/2+.3+k*.36),(.8,.1,.2),DARK,(.35,0,0),M=M) for k in range(int(hh/.36))]
        for sz in(-1,1): b.box((x,y-.12,z+sz*hh/2),(ww+.5,.4,.26),TRIM,M=M)
        b.box((x,y-.1,z),(.13,.2,hh),TRIM,M=M); b.box((x,y-.1,z),(ww,.2,.13),TRIM,M=M); b.blob((x,y-.42,z-hh/2+.24),(ww/2+.25,.34,.22),SNOW,3,.3,2,M); b.blob((x,y-.2,z+hh/2+.24),(ww/2+.2,.28,.16),SNOW,3,.3,2,M)
        for sx in(-1,1): b.blob((x+sx*ww*.42,y-.05,z-hh*.42),(.42,.08,.4),SNOW,2,.4,2,M)
    for sg in(-1,1):
        Q=mu.Matrix.Rotation(sg*math.pi/2,4,'Z'); win(0,h+1.5,1.5,1.7,Q,w); win(2.1 if seed%2 else -2.1,4.1,1.9,2.2,Q,w) if d>8 else win(0,4.1,2,2.2,Q,w)
    win(2.5,4.3); win(-3.6,4.3,1.7) if w>10 else None
    y=-d/2-.2; b.box((-.7,y,3.2),(1.9,.2,4.4),DARK); [b.box((-.7-.76+k*.38,y-.12,3.2),(.35,.12,4.3),RED if paint!=RED else GRN) for k in range(5)]; [b.box((-.7+s*1.12,y-.12,3.3),(.32,.4,4.8),TRIM) for s in(-1,1)]; b.box((-.7,y-.12,5.6),(2.6,.42,.32),TRIM); b.blob((-.7,y-.2,5.85),(1.35,.34,.2),SNOW,3,.3,2); b.blob((-.2,y-.26,3.1),(.1,.1,.1),IRON)
    for k in range(26): a=k/26*2*math.pi; b.blob((-.7+.5*math.cos(a),y-.28,4.3+.5*math.sin(a)),(.17,.12,.17),NEED,1,.8,3)
    for k in range(6): a=k/6*2*math.pi; b.blob((-.7+.5*math.cos(a),y-.4,4.3+.5*math.sin(a)),(.07,.07,.07),RED,1)
    for k in range(3): b.box((-.7,y-.6-k*.6,.75-k*.28),(3.0-.0*k,.75,.3),PLANK); b.blob((-.7+R.uniform(-.8,.8),y-.6-k*.6,.93-k*.28),(1.0,.32,.09),SNOW,3,.3,2)
    b.box((1.0,y-.35,5.2),(.12,.6,.12),IRON); b.box((1.0,y-.62,4.75),(.42,.42,.55),FLAME); b.cone((1.0,y-.62,5.03),.38,.3,IRON,4,r2=.05); [b.box((1.0+sx*.22,y-.62+sy*.22,4.75),(.06,.06,.62),IRON) for sx in(-1,1) for sy in(-1,1)]
    cx,cy=w*.28,d*.18
    for r_ in range(9):
        for s in range(4):
            for i in range(2): p=(-.45+i*.9+(r_%2)*.12); q={0:(cx+p,cy-.8),1:(cx+.8,cy+p),2:(cx+p,cy+.8),3:(cx-.8,cy+p)}[s]; b.blob((q[0],q[1],h+rise-3+r_*.55),(.5,.42,.34) if s%2==0 else (.42,.5,.34),ROCK,2,.35,1.5)
    b.box((cx,cy,h+rise-.8),(1.3,1.3,5),ROCK); b.blob((cx,cy,h+rise+2.05),(1.15,1.15,.4),SNOW,3,.25,1.5)
    for k in range(34):                                       # warm bulbs along the eave
        x=-ww/2+.3+k*(ww-.6)/33; p=roofp(x,1.02,-.25,-1); b.blob((p[0],p[1]-.05,p[2]-.22-.1*math.sin(k*math.pi/3)**2),(.085,.085,.12),BULB,1,0) if big else None
    return b.obj('house%d'%seed)
def pine(seed,H=15):
    R.seed(seed); b=B(); b.cone((0,0,-.5),.42,H*.93,DARK,9,r2=.05); z=1.6; k=0
    while z<H*.97:
        f=(z-1.6)/(H-1.6); Lb=(1-f)**.85*H*.3+.25; n=max(5,int(11*(1-f)+4))
        for i in range(n):
            a=(i+R.random()*.6)*2*math.pi/n+k*.7; L=Lb*R.uniform(.8,1.12); dr=-.28-.25*(1-f); T=mu.Matrix.Translation((0,0,z+R.uniform(-.12,.12)))@mu.Matrix.Rotation(a,4,'Z')
            seg=int(4+L*3.2); vs=[];fs=[]
            for q in range(seg):
                u=(q+.5)/seg; x=u*L; zz=dr*L*u*.9+.32*L*u*u*.55; wd=(.2+.62*math.sin(math.pi*min(1,u*.85+.1)))*L*.33
                for sd in(-1,1):
                    for m_ in range(3): 
                        o_=len(vs); yy=sd*wd*R.uniform(.75,1.15); th=.14+.05*L/4; xx=x+R.uniform(-.1,.25); dz=R.uniform(-.3,.02)*wd*.8-m_*.05
                        vs+=[(x-th,0,zz+.02),(x+th,0,zz-.02),(xx+.3*wd,yy,zz+dz)]; fs.append([o_,o_+1,o_+2])
            o_=len(vs); vs+=[(L*.75,-.12,dr*L*.6),(L*.75,.12,dr*L*.6),(L*1.12,0,dr*L*.72)]; fs.append([o_,o_+1,o_+2]); b.add(vs,fs,NEED,T)
            if R.random()<.8: u=R.uniform(.5,.74); b.blob((u*L,0,dr*L*u*.9+.176*L*u*u+.13),(L*.33,L*.17,.13+.03*L),SNOW,2,.5,2,T)
        z+=.34+.62*(1-f)*H/15; k+=1
    b.blob((0,0,H*.97),(.18,.18,.4),SNOW,2,.3); return b.obj('pine%d'%seed)
def lamp(kind,loc,c,e,size=.2,tgt=None):
    L=bpy.data.lights.new(kind,kind); L.color=srgb(c)[:3]; L.energy=e; o=bpy.data.objects.new(kind,L); col.objects.link(o); o.location=loc
    if kind=='SUN': L.angle=math.radians(size)
    elif kind=='AREA': L.size=size
    else: L.shadow_soft_size=size
    if tgt: o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler()
    return o
