# Builds everything for lumi once and saves it: one connected world on a hillside. Runs after kit.py, world_lumi.py, rig.py, giant.py.
#   street of windows (x -130..-20) | our house: his room (x 0), Lumi's room (x 19.8), a corridor behind them, stairs down to the hall with the front door (x 38) and the kitchen window (x 50), floor at z -6
#   far away, out of sight of each other: the school gym (0,-400), the storm of seven winters ago (-400,-400)
FZ=-6.0; GH=-7.2; DOORX=38.0; KITX=50.6; LX=19.8; TX=-48.0; STREET=(-28.,TX,-68.,-88.,-108.); PANES={}
MAIN=col
def cset(name):                                              # everything built from now on belongs to this set
    global col; c=bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if name not in sc.collection.children: sc.collection.children.link(c)
    col=c; return c
class moved:                                                 # with moved(dx,dy,dz): build as if at the origin, then it is put there
    def __init__(s,x=0,y=0,z=0,rot=0): s.M=mu.Matrix.Translation((x,y,z))@mu.Matrix.Rotation(rot,4,'Z')
    def __enter__(s): s.bf=set(bpy.data.objects)
    def __exit__(s,*a):
        bpy.context.view_layer.update()
        for o in bpy.data.objects:
            if o not in s.bf: o.matrix_world=s.M@o.matrix_basis
sm=lambda x:(lambda q:q*q*(3-2*q))(min(1,max(0,x)))
def gz(x,y):                                                 # the ground everywhere: hills behind, the slope down to our front door
    h=34*(1-math.exp(-(max(0,y-26)/70)**1.8)); near=min(1,max(0,(-1.2-y)/3)) if y<14 else 1; h+=(.55*N.noise(V((x*.06,y*.06,2)))+.10*N.noise(V((x*.6,y*.6,7))))*near
    return h+GH*sm((x-30.4)/5.5)*(1-sm((y-30)/50))
def frostmask():                                             # frost that spreads over things from up to four places; film.py moves the places and sizes
    g=bpy.data.node_groups.new('FrostSpread','ShaderNodeTree'); g.interface.new_socket('Mask',in_out='OUTPUT',socket_type='NodeSocketFloat'); L=g.links; out=g.nodes.new('NodeGroupOutput'); geo=g.nodes.new('ShaderNodeNewGeometry'); n1=node(g,'ShaderNodeTexNoise',i_Scale=1.1,i_Detail=7,i_Roughness=.7); L.new(geo.outputs['Position'],n1.inputs['Vector'])
    f=lambda op,a,c=None,c3=None:(lambda n:([L.new(q,n.inputs[k]) if hasattr(q,'links') else setattr(n.inputs[k],'default_value',q) for k,q in enumerate((a,c,c3)) if q is not None],n.outputs[0])[-1])(node(g,'ShaderNodeMath',operation=op)); acc=None
    for i in range(4):
        c=node(g,'ShaderNodeCombineXYZ'); c.name=f'C{i}'; r=node(g,'ShaderNodeValue'); r.name=f'R{i}'; r.outputs[0].default_value=-50; d=node(g,'ShaderNodeVectorMath',operation='DISTANCE'); L.new(geo.outputs['Position'],d.inputs[0]); L.new(c.outputs[0],d.inputs[1]); q=f('SUBTRACT',f('MULTIPLY_ADD',n1.outputs[0],2.4,f('SUBTRACT',r.outputs[0],1.2)),d.outputs['Value']); q=f('MULTIPLY',q,1.6); acc=q if acc is None else f('MAXIMUM',acc,q)
    n2=node(g,'ShaderNodeTexNoise',i_Scale=9,i_Detail=5); L.new(geo.outputs['Position'],n2.inputs['Vector']); m=f('MINIMUM',f('MAXIMUM',acc,0),f('MULTIPLY_ADD',n2.outputs[0],.55,.62)); L.new(m,out.inputs[0]); return g
def frosty(m):                                               # let a material be frozen over
    if m.get('frosty'): return m
    m['frosty']=1; nt=m.node_tree; L=nt.links; out=nt.nodes['Material Output']; old=out.inputs[0].links[0].from_socket; g=nt.nodes.new('ShaderNodeGroup'); g.node_tree=FS; b=node(nt,'ShaderNodeBsdfPrincipled'); b.inputs['Base Color'].default_value=srgb('#dcecfb'); b.inputs['Roughness'].default_value=.32; b.inputs['Emission Color'].default_value=srgb('#9fd0ff'); b.inputs['Emission Strength'].default_value=.05
    geo=node(nt,'ShaderNodeNewGeometry'); v=node(nt,'ShaderNodeTexVoronoi',i_Scale=5,feature='DISTANCE_TO_EDGE'); L.new(geo.outputs['Position'],v.inputs['Vector']); bp=node(nt,'ShaderNodeBump',i_Strength=.5,i_Distance=.05); L.new(v.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); mx=node(nt,'ShaderNodeMixShader'); L.new(g.outputs[0],mx.inputs[0]); L.new(old,mx.inputs[1]); L.new(b.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0]); return m
def pane(name,x0=0,z0=0,amount=.55,seed=4,bloom=None,nx=300,nz=320):
    """One frosted window glass; its frost is a number for every point, kept apart so film.py can melt it under a warm hand or let it grow from a cold one."""
    X=np.linspace(-WX,WX,nx); Z_=np.linspace(WZ0,WZ1,nz); gx,gz_=np.meshgrid(X,Z_,indexing='ij'); rg=np.random.default_rng(seed); q=nx/300
    def draw(F,T,x,z,a,l,d,t0=0.0):
        k=0; st=.012 if nx>500 else .022
        while k<l:
            i,j=(x+WX)/(2*WX)*(nx-1),(z-WZ0)/(WZ1-WZ0)*(nz-1)
            if not(3<i<nx-4 and 3<j<nz-4): return
            w=(.55+1.0*(1-k/l))*q*(.75 if d==0 else 1); r=int(w+1.5); ii,jj=int(i),int(j); I,J=np.ogrid[ii-r:ii+r+1,jj-r:jj+r+1]
            if 0<=ii-r and ii+r+1<=nx and 0<=jj-r and jj+r+1<=nz: v=np.clip(1.15-np.hypot(I-i,J-j)/w,0,1)*(.45+.55*(1-k/l)); s_=F[ii-r:ii+r+1,jj-r:jj+r+1]; new=v>s_; s_[new]=v[new]; T[ii-r:ii+r+1,jj-r:jj+r+1][new]=t0+k
            if d>0 and rg.random()<.42*st/.022: s=1 if rg.random()<.5 else -1; draw(F,T,x,z,a+s*rg.uniform(.8,1.1),l*.40*(1-k/l)+.06,d-1,t0+k)
            a+=rg.normal(0,.03); x+=math.cos(a)*st; z+=math.sin(a)*st; k+=st
    F=np.zeros((nx,nz)); T=np.zeros((nx,nz)); ed=np.minimum(np.minimum(gx+WX,WX-gx),np.minimum(gz_-WZ0,WZ1-gz_))
    for _ in range(int(260*amount)):
        e=rg.integers(0,4); u=rg.uniform(0,1); x,z,a=[(-WX+.05,WZ0+u*(WZ1-WZ0),0),(WX-.05,WZ0+u*(WZ1-WZ0),math.pi),(-WX+2*WX*u,WZ0+.05,math.pi/2),(-WX+2*WX*u,WZ1-.05,-math.pi/2)][e]; draw(F,T,x,z,a+rg.normal(0,.5),rg.uniform(.5,2.0)*amount*1.3,2)
    nz2=sum(np.interp(gx*f+gz_*f*.6+7*k,np.arange(-80,120,1.0),rg.uniform(0,1,200))*np.interp(gz_*f-gx*f*.4+3*k,np.arange(-80,120,1.0),rg.uniform(0,1,200)) for k,f in enumerate((2.0,4.3)))
    base=np.clip(1.15-ed/(amount*1.5)+(nz2-.5)*.6,0,.93); A=np.maximum(np.maximum(base,F*.92),(.05+.09*nz2)*amount*1.3); keep=dict(A=A,gx=gx,gz=gz_,at=np.array([x0,z0]))
    if bloom:
        Fb=np.zeros((nx,nz)); Tb=np.full((nx,nz),99.0)
        for k in range(64): draw(Fb,Tb,bloom[0]+rg.normal(0,.12),bloom[1]+rg.normal(0,.12),k/64*6.283*3+rg.normal(0,.06),bloom[2]*rg.uniform(.45,1.1),2)
        d0=np.hypot(gx-bloom[0],gz_-bloom[1]); keep['B']=np.maximum(Fb,np.clip(.55-d0/bloom[2]*.55+(nz2-.5)*.5,0,.7)); keep['T']=np.where(Fb>0,np.minimum(Tb,d0*1.15),d0*1.25)
    me=bpy.data.meshes.new(name); vs=np.c_[gx.ravel(),np.zeros(gx.size),gz_.ravel()]; id_=np.arange(nx*nz).reshape(nx,nz); fs=np.stack([id_[:-1,:-1],id_[1:,:-1],id_[1:,1:],id_[:-1,1:]],-1).reshape(-1,4); me.from_pydata(vs,[],fs); a=me.attributes.new('frost','FLOAT','POINT'); a.data.foreach_set('value',A.astype(np.float32).ravel()); me.materials.append(PANEM); o=place(me,(x0,0,z0)); o.name=name; PANES[name]=keep; return o
def paneM():
    fp=frostpane(); m=fp.data.materials[0]; m.name='panefrost'; bpy.data.objects.remove(fp); return m
def boxes(name,items):                                       # small helper: [(centre,size,material[,rot])]
    b=B(); [b.box(*q) for q in items]; o=place(b.obj(name),(0,0,0)); o.name=name; return o
def text(s,loc,size,m,rot=(math.pi/2,0,0),name='sign',depth=.04):
    c=bpy.data.curves.new(name,'FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=depth; o=bpy.data.objects.new(name,c); col.objects.link(o); o.location=loc; o.rotation_euler=rot; c.materials.append(m); return o
def bedroom(cx,wall,trimm,rug,quilt,doorx,girl=False):       # room() with a door in the back wall
    b=B(); R.seed(8 if not girl else 18); T=11.5; W2=9.4; x=-W2
    while x<W2-.01:
        w=.88
        for z0,z1 in(((0,WZ0-.35),(WZ1+.35,T)) if abs(x+w/2)<WX+.5 else ((0,T),)): b.box((x+w/2,.12+R.uniform(-.02,.02),(z0+z1)/2),(w*.97,.4,z1-z0),wall)
        if abs(x+w/2-doorx)<2.35: b.box((x+w/2,17,(7.4+T)/2),(w*.97,.4,T-7.4),wall)
        else: b.box((x+w/2,17,T/2),(w*.97,.4,T),wall)
        x+=w
    for sx in(-1,1): [b.box((sx*(W2+.1),y+.44,T/2),(.4,.86,T),wall) for y in np.arange(0.3,16.8,.88)]
    [b.box((x+.45,8.6,-.15),(.87,17,.3),FLOOR) for x in np.arange(-W2,W2,.9)]; b.box((0,.42,.35),(2*W2,.18,.7),trimm); b.box((0,8.5,T),(2*W2+.6,17.5,.3),DARK); [b.box((0,y,T-.5),(2*W2,.6,.8),PLANK) for y in(3,7.5,12)]
    [b.box((doorx+s*2.45,17,3.7),(.4,.75,7.4),trimm) for s in(-1,1)]; b.box((doorx,17,7.5),(5.3,.75,.4),trimm)
    for sx in(-1,1):
        n=60; vs=[]
        for i in range(n+1):
            u=i/n
            for j,z in enumerate((WZ1+1.0,6.8,5,3,1.0)): pin=1-.45*math.exp(-((z-3.3)/1.3)**2); xx=sx*(WX+.35+u*2.3*pin+(1-pin)*1.6*.6); vs.append((xx,.85+.24*math.sin(u*34)*(.6+.4*math.sin(u*9+j)),z))
        b.add(vs,[[i*5+j,(i+1)*5+j,(i+1)*5+j+1,i*5+j+1] for i in range(n) for j in range(4)],CURTB if girl else CURT)
    b.cone((-WX-3.2,.85,WZ1+1.15),.11,2*WX+6.4,DARK,10,r2=.11,ax=mu.Matrix.Rotation(math.pi/2,4,'Y'))
    for k in range(5): b.blob((0,5.0,.03),(4.4-k*.75,3.0-k*.5,.05+k*.012),rug[k%2],4,.02)
    bx=-6.5 if not girl else 6.5
    b.box((bx,9.4,1.0),(4.6,7.4,1.1),PLANK); b.box((bx,9.4,1.85),(4.3,7.1,.75),PILL); b.blob((bx,8.6,2.25),(2.35,2.9,.55),quilt,4,.2,1.6); b.blob((bx,12.0,2.5),(1.6,.8,.5),PILL,4,.15,1.5); b.box((bx,13.2,2.0),(4.8,.35,3.6),PLANK)
    sx=7.9 if not girl else -7.9
    for z in(3.2,5.6,8.0): b.box((sx,8.5,z),(2.2,5,.22),PLANK)
    for z in(3.35,5.75):
        y=6.3
        while y<10.6: w=R.uniform(.16,.36); h=R.uniform(1.1,1.75); b.box((sx-.3*(1 if sx>0 else -1),y,z+h/2),(1.2,w,h),R.choice((RED,BLU,OCH,GRN,TRIM,CURT) if not girl else (BLU,TRIM,ICEP,TRIM,CURTB)),(R.uniform(-.07,.07),0,0)); y+=w+.03
    if not girl:
        for c,s in(((0,0,.62),(.55,.45,.62)),((0,-.05,1.5),(.45,.42,.42)),((-.36,-.05,1.85),(.17,.1,.17)),((.36,-.05,1.85),(.17,.1,.17)),((-.5,-.2,.8),(.2,.2,.42)),((.5,-.2,.8),(.2,.2,.42)),((-.3,-.45,.15),(.22,.42,.2)),((.3,-.45,.15),(.22,.42,.2)),((0,-.42,1.42),(.18,.14,.14))): b.blob(V((6.6,2.2,0))+V(c)*1.25,V(s)*1.25,BEAR,3,.06,2)
    else:                                                     # a toy snowman, paper snowflakes on strings
        for z,r in((.75,.8),(1.95,.6),(2.85,.42)): b.blob((-6.4,2.4,z),(r,r,r),SNOWT,3,.03,2)
        b.cone((-6.4,2.02,2.85),.09,.5,OCH,8,r2=.01,ax=mu.Matrix.Rotation(math.pi/2,4,'X')); [b.blob((-6.4+q*.16,2.03,3.0),(.05,.05,.06),BLACK,2,0) for q in(-1,1)]; [b.blob((-6.4,2.4-.62,1.7+q*.3),(.06,.06,.06),BLACK,2,0) for q in(0,1)]
        for k in range(9):
            x,y,z=R.uniform(-8,8),R.uniform(3,14),R.uniform(7.6,9.4); b.box((x,y,(z+T)/2),(.02,.02,T-z),TRIM)
            for a in range(3): b.box((x,y,z),(1.0,.04,.10),TRIM,(0,a*math.pi/3,0))
    for i in range(34): u=i/33; x=-8.6+17.2*u; z=T-1.35-.55*abs(math.sin(u*math.pi*5)); b.blob((x,.82,z),(.1,.1,.14),BULB if not girl else BULBC,2,0)
    o=place(b.obj('room'),(0,0,0))
    if not girl: lamp('POINT',(6.6,5,6.6),'#ff9d48',900,.5); lamp('POINT',(-5,11,6.5),'#ffa65a',1100,.6); lamp('AREA',(0,1.9,T-1.2),'#ffb066',330,5,(0,3,2)); lamp('AREA',(-6,-.0+2.2,9.6),'#ffd2a0',420,2.5,(0,2.2,3.5))
    else: lamp('POINT',(-6.6,5,6.6),'#9fd0ff',800,.5); lamp('POINT',(5,12,6.5),'#ffc890',900,.6); lamp('AREA',(6,2.4,9.6),'#cfe6ff',560,2.5,(0,2.2,3.0))
def neighbour(i,x,paint,kidheight=1):                        # one house of the street: front, window, a small lit room behind it
    with moved(x,0,0):
        homefront(paint,7.2,9.6+(i%2)*.8,5.6,16); 
        windowframe(); b=B(); wl=(WALLS[i%len(WALLS)]); [b.box((q+.45,9,5),(.87,.3,11),wl) for q in np.arange(-6.8,6.8,.9)]; [b.box((sx*6.8,4.5,5),(.3,9,11),wl) for sx in(-1,1)]; b.box((0,4.5,-.15),(13.6,9,.3),FLOOR); b.box((0,4.5,10.4),(13.6,9,.3),DARK); b.box((0,.10,1.0),(13.6,.35,1.35),wl); b.box((0,.10,9.4),(13.6,.35,1.6),wl); [b.box((sx*4.95,.10,5),(3.0,.35,9),wl) for sx in(-1,1)]
        b.box((-4.4,7.4,1.6),(3.6,1.8,3.2),PLANK); [b.box((-5.6+k*.5,7.3,3.9),(.34,1.1,1.3+.3*(k%2)),R.choice((RED,BLU,OCH,GRN))) for k in range(6)]; b.cone((4.6,7.0,0),.12,5.4,IRON,8,r2=.1); b.cone((4.6,7.0,5.0),.95,1.2,SHADE,16,r2=.55)
        place(b.obj('nroom'),(0,0,0)); lamp('POINT',(4.6,6.2,5.6),'#ffb060',1000,.5); lamp('AREA',(-1.5,1.8,9.4),'#ffd9ae',420,2.2,(0,1.9,3.8))
def build_world():
    global PANEM,CURTB,ICEP,SNOWT,BULBC,WALLS,SHADE,FS
    PANEM=paneM(); CURTB,_,_=mat('curtainb','#5b8fc8',.9,Sheen_Weight=.5); ICEP=wood('icep','#a8cbe8','#7fa8cc',.2); SNOWT,_,_=mat('snowt','#eef4fc',.8,Sheen_Weight=.4); BULBC=glow('bulbc','#9fdcff',30); SHADE=glow('shade','#ffcf8a',5); WALLS=[wood('w1','#6b4a34','#4c3222',.2),wood('w2','#8a6a3e','#5e4526',.2),wood('w3','#6e3f38','#4a2a25',.2),wood('w4','#4d6a58','#33493c',.2)]; FS=frostmask()
    WALLK=wood('wallk','#8d6f56','#63493a',.2); WALLB=wood('wallb','#5f86b4','#45658c',.2); FLK_=glow('flk','#7fc8ff',1.6); BRASS,_,_=mat('brass','#c8923a',.3,Metallic=1); DOORM=wood('doorm','#4fb0a6','#2f6a66',.25); FIRE=glow('fire','#ff7a26',26); PAPER,_,_=mat('paper','#fbf8ee',.9); INKM,_,_=mat('inkm','#1b2a55',.9); REDP,_,_=mat('redp','#d8261e',.8); PORC,_,_=mat('porc','#f2f4f8',.18,Coat_Weight=.6); SOUP,_,_=mat('soup','#d8692a',.15,Coat_Weight=.5); BLANK,_,_=mat('blanket','#c8402e',1,Sheen_Weight=.6); BLANK2,_,_=mat('blanket2','#e8c070',1,Sheen_Weight=.6); WOOL,_,_=mat('wool','#f6f8fc',.95,Sheen_Weight=.8); WOOLB,_,_=mat('woolb','#7fb8ea',.95,Sheen_Weight=.8); SPUD=mat('spud','#b07a3c',.85)[0]; STEEL,_,_=mat('steel','#9aa4ae',.28,Metallic=1)
    # ---- the ground: fine in front of the houses, where people walk
    cset('ground'); xs=np.concatenate([np.arange(-190,-126,4.0),np.arange(-126,64,.5),np.arange(64,150,4.0)]); ys=np.concatenate([np.arange(-70,-34,2.0),np.arange(-34,1.0,.5),np.arange(1,60,1.6),np.arange(60,240,4.0)]); vs=[(x,y,(GH-1.5 if y>.6 and y<24.5 and 29.0<x<59.5 else gz(x,y)-.15-(1.2 if (y>.6 and y<24 and ((-9.8<x<59) or min(abs(x-q) for q in STREET)<7.0)) else 0))) for x in xs for y in ys]; m=len(ys); me=bpy.data.meshes.new('ground'); me.from_pydata(vs,[],[[i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1] for i in range(len(xs)-1) for j in range(m-1)]); me.materials.append(SNOW); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=place(me,(0,0,0)); o.name='GROUND'
    # ---- the village on the hills behind, pines
    cset('back'); HS=[house(c,w_,8,h_,5.2,seed=k+1) for k,(c,w_,h_) in enumerate(((RED,9.5,6.6),(GRN,10,7),(BLU,9,6.4),(OCH,9.6,7)))]; PS=[pine(11,15),pine(12,18)]; R.seed(5); sp=[]
    for k in range(900):
        if len(sp)>=34: break
        x,y=R.uniform(-135,85),R.uniform(40,130)
        if any(math.hypot(x-a,y-c)<14 for a,c in sp): continue
        sp.append((x,y)); place(R.choice(HS),(x,y,gz(x,y)-.4),R.uniform(-.5,.5)); lamp('POINT',(x,y-6.5,gz(x,y)+3),'#ff9d48',420,.4)
    for k in range(330):
        x,y=R.uniform(-185,145),R.uniform(29,190)
        if any(math.hypot(x-a,y-c)<8 for a,c in sp): continue
        place(R.choice(PS),(x,y,gz(x,y)-.3),R.uniform(0,6),R.uniform(.6,1.15))
    cset('aurora'); aurora()
    # ---- the street
    cset('street'); PT=(GRN,OCH,BLU,RED,GRN)
    for i,x in enumerate(STREET):
        cset('street' if x!=TX else 'tobias'); neighbour(i,x,PT[i]); pane(f'S{i}',x,0,.45,40+i)
    cset('street')
    for i,x in enumerate((-18,-38,-58,-78,-98)):              # lamp posts, mail boxes, fences between the houses
        b=B(); b.cone((x,-7.5,-.3),.14,7.2,IRON,8,r2=.1); b.box((x+.7,-7.5,6.7),(1.5,.12,.12),IRON); b.box((x+1.3,-7.5,6.0),(.62,.62,.9),FLAME); b.cone((x+1.3,-7.5,6.45),.55,.4,IRON,4,r2=.05); b.blob((x+1.3,-7.5,6.95),(.42,.42,.2),SNOW,3,.2,2); [b.box((x-2.2+k*.62,-1.2,1.0),(.34,.12,2.0+.2*math.sin(k)),TRIM) for k in range(8)]; b.box((x,-1.1,1.4),(5,.1,.2),TRIM); place(b.obj('post'),(0,0,0)); lamp('POINT',(x+1.3,-8.4,5.6),'#ffb060',260,.4)
    # Tobias's window can be pushed up; his homework; his house in ice; later the slide
    cset('tobias'); bpy.data.objects['S1'].name='S1'; text('TOBIAS',(TX+5.4,-.95,3.2),.8,TRIM,name='tobsign'); boxes('tobboard',[((TX+5.4,-.72,3.2),(3.9,.16,1.3),DARK)])
    with moved(TX,0,0): boxes('T_sash',[((0,-.05,WZ0+.12),(5.7,.2,.24),TRIM),((0,-.05,WZ1-.12),(5.7,.2,.24),TRIM),((0,-.05,5.15),(5.7,.16,.16),TRIM),((-2.75,-.05,5.15),(.24,.2,6.1),TRIM),((2.75,-.05,5.15),(.24,.2,6.1),TRIM)])
    cset('tobice'); R.seed(77); b=B()
    with moved(TX,0,0):
        sh=SHELL; w,h,rise,dp=7.6,10.2,5.9,16.4                # one clear block with a skin of icicles over the whole house
        prof=[(-w,-.4),(w,-.4),(w,h),(0,h+rise+.6),(-w,h)]; n=len(prof); vs=[(x*(1+.02*math.sin(k)),y,z) for y in(-1.45,dp) for k,(x,z) in enumerate(prof)]; b.add(vs,[list(range(n))[::-1],[n+i for i in range(n)]]+[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)],sh); o=place(b.obj('iceblock',False),(0,0,0)); md=o.modifiers.new('b','BEVEL'); md.width=.35; md.segments=3
        b=SB()
        for k in range(170): x=R.uniform(-w-1.0,w+1.0); z=h+rise*(1-min(1,abs(x)/w))+.4 if R.random()<.55 else R.uniform(1,h); spike(b,(x,-1.5+R.uniform(-.2,.1) if z>h*.99 or R.random()<.5 else -1.45,z),(R.uniform(-.06,.06),R.uniform(-.1,.0),-1),R.uniform(.6,3.4),R.uniform(.07,.2),R.choice((ICE,GICE)))
        for k in range(46): x=R.uniform(-w-1.5,w+1.5); spike(b,(x,-1.6+R.uniform(-1.2,.2),-.3),(R.uniform(-.5,.5),R.uniform(-.7,.1),1),R.uniform(.8,3.0),R.uniform(.15,.4),GICE)
        b.put('icebits',.1)
        b=B(); b.box((.2,2.2,4.55),(1.9,.05,2.5),PAPER,(.05,.12,.10)); [b.box((.2+.04,2.16,5.35-k*.27),(1.35-.35*(k%3==2),.02,.05),INKM,(.05,.12,.10)) for k in range(7)]; place(b.obj('homework'),(0,0,0)); text('HOMEWORK',(.10,2.13,5.52),.24,REDP,rot=(math.pi/2+.05,.10,.12),name='hwtext',depth=.005); boxes('hwice',[((.2,2.2,4.6),(3.0,1.3,3.6),CLEAR,(.05,.1,.08))]); b=B(); b.cone((2.0,2.4,3.0),.1,1.9,OCH,6,r2=.1,ax=mu.Euler((.3,.9,0)).to_matrix().to_4x4()); b.box((-1.7,2.6,3.4),(1.2,.3,.9),BLU,(.2,.3,.4)); place(b.obj('hwpen'),(0,0,0))
    cset('slide'); R.seed(3); b=B(); n=46; Lp=[]                 # an ice slide out of Tobias's window, down to the snow with a curve
    for i in range(n+1): u=i/n; Lp.append(V((TX+0+5.2*math.sin(u*1.9)*u,-.7-13.5*u,WZ0+.25-(WZ0-.25)*(sm(u*1.06))**.9)))
    vs=[]; prof=[(-1.75,1.0),(-1.62,1.0),(-1.45,.30),(-1.0,.06),(0,0),(1.0,.06),(1.45,.30),(1.62,1.0),(1.75,1.0),(1.7,-.35),(-1.7,-.35)]; m=len(prof)
    for i,p in enumerate(Lp): t=(Lp[min(i+1,n)]-Lp[max(i-1,0)]).normalized(); r_=t.cross(V((0,0,1))).normalized(); up=r_.cross(t); vs+=[tuple(p+r_*x+up*z) for x,z in prof]
    b.add(vs,[[i*m+k,(i+1)*m+k,(i+1)*m+(k+1)%m,i*m+(k+1)%m] for i in range(n) for k in range(m)]+[list(range(m)),[n*m+k for k in range(m)][::-1]],GICE)
    for k in range(5): p=Lp[8+k*7]; b.cone((p.x,p.y,-.3),.35,max(.1,p.z),GICE,7,r2=.22)
    place(b.obj('slide'),(0,0,0)); G['slide']=[list(p) for p in Lp]
    # ---- our house, outside
    cset('house'); homefront(RED,9.9,11.6,6.4,16)
    with moved(LX,0,0): homefront(RED,9.9,11.6,6.4,16)
    windowframe(); boxes('seam',[((9.9,-.45,5.6),(.7,.5,12.2),TRIM)])
    with moved(LX,0,0): windowframe()
    b=SB(); R.seed(12); x=29.9; pl=.88
    while x<58.6:                                             # the lower part with the front door and the kitchen window
        c=x+pl/2; zz=[(GH-.4,FZ+WZ0-.45),(FZ+WZ1+.4,5.4)] if abs(c-KITX)<WX+.5 else [(FZ+7.35,5.4)] if abs(c-DOORX)<2.62 else [(GH-.4,5.4)]
        for z0,z1 in zz: b.box((c,-.32+R.uniform(-.02,.02),(z0+z1)/2),(pl*.97,.3,z1-z0),RED)
        x+=pl
    b.box((58.6,11,-1),(.35,23,13),RED); [b.box((q,-.45,-1),(.55,.5,12.8),TRIM) for q in(30.1,58.5)]; b.box((44.3,-.5,5.45),(29.4,.6,.5),TRIM)
    for i in range(30):                                       # stones under Lumi's gable where the hill falls away
        for j in range(12): b.blob((29.75,.2+i*.8,GH+j*.62),(.4,.52,.42),ROCK,2,.35,1.5) if j<11 else None
    an=.34; 
    for i in range(26):
        for j in range(12): y=-1.9+j*1.25; b.sn.blob((30.4+i*1.14+R.uniform(-.2,.2),y,5.9+(y+1.9)*math.tan(an)+R.uniform(-.1,.12)),(.82,.86 if j else 1.05,.6),SNOW,2,.3,2)
    b.box((44.4,5.2,7.9),(30,15.6,.3),DARK,(an,0,0)); [spike(b,(R.uniform(30.4,58.4),-2.25+R.uniform(-.05,.2),5.75),(0,0,-1),R.choice((.5,.8,1.2,1.9))*R.uniform(.7,1.2),.09,ICE) for _ in range(46)]; [b.blob((30.2+k*.98,-2.2,5.35-.12*math.sin(k*math.pi/3)**2),(.11,.11,.15),BULB,2,0) for k in range(30)]
    [b.box((DOORX+s_*2.55,-.5,FZ+3.7),(.5,.7,7.5),TRIM) for s_ in(-1,1)]; b.box((DOORX,-.5,FZ+7.5),(6.0,.8,.55),TRIM); b.blob((DOORX,-.6,FZ+7.85),(3.0,.5,.22),SNOW,3,.3,2)
    for k in range(3): b.box((DOORX,-1.55-k*1.25,FZ-.22-k*.4),(7.4-.0*k,1.4 if k else 1.9,.4),PLANK); b.box((DOORX,-1.55-k*1.25,FZ-.62-k*.4),(7.2,1.3,.5),DARK) if k<2 else None
    for s_ in(-1,1): b.box((DOORX+s_*3.45,-.95,FZ+1.6),(.28,.28,3.6),TRIM); b.box((DOORX+s_*3.45,-4.1,FZ+.4),(.28,.28,3.4),TRIM); b.box((DOORX+s_*3.45,-2.5,FZ+2.6),(.2,3.5,.2),TRIM,(math.atan2(1.2,3.2),0,0)); b.box((DOORX+s_*3.95,-.9,FZ+5.2),(.5,.5,.8),FLAME)
    b.put('lowfront',.11,.12); lamp('POINT',(DOORX-3.6,-2.0,FZ+5.6),'#ffb060',230,.4); lamp('POINT',(DOORX+3.6,-2.0,FZ+5.6),'#ffb060',230,.4)
    with moved(KITX,0,FZ): windowframe()
    with moved(KITX,0,FZ): boxes('N_sash',[((0,.03,WZ0+.12),(5.7,.16,.24),TRIM),((0,.03,WZ1-.12),(5.7,.16,.24),TRIM),((-2.75,.03,5.15),(.24,.16,6.1),TRIM),((2.75,.03,5.15),(.24,.16,6.1),TRIM)])
    pane('K',0,0,.55,4,(-.62,3.95,2.3),700,750); pane('L',LX,0,.30,5,(-.35,3.35,3.4),700,750); pane('N',KITX,FZ,.38,6)
    # ---- inside: two rooms, corridor, stairs, hall with kitchen
    cset('kroom'); bedroom(0,WALL,TRIM,(RUG,CURT),QUILT,5.0)
    cset('lroom')
    with moved(LX,0,0): bedroom(LX,WALLB,TRIM,(PILL,CURTB),CURTB,-4.8,True)
    cset('corr'); b=B(); R.seed(14)
    for x in np.arange(-9.4,29.6,.88): b.box((x+.44,23.4,4.6),(.86,.4,9.4),WALLK)
    [b.box((x+.44,20.3,-.15),(.86,6.2,.3),FLOOR) for x in np.arange(-9.4,29.6,.88)]; b.box((10.2,20.2,9.2),(40.5,6.6,.3),DARK); b.box((-9.5,20.2,4.6),(.4,6.4,9.4),WALLK); [b.box((x,20.2,8.8),(.6,6.4,.6),PLANK) for x in np.arange(-6,30,7)]
    b.box((10.2,17.32,.35),(39.5,.16,.7),TRIM) if False else None
    for k in range(2): b.box((10,20.4,.03+k*.02),(38.6,3.0-k*.5,.05),(CURT,RUG)[k])
    for x,m_ in((-5,BLU),(0,OCH),(10,GRN),(22,RED),(26,BLU)): b.box((x,23.12,5.2),(2.3,.14,2.8),TRIM); b.box((x,23.03,5.2),(1.9,.1,2.4),m_); b.blob((x,22.96,4.9),(.5,.05,.6),PILL,3,.1); b.blob((x,22.95,5.75),(.32,.05,.32),BEAR,3,.05)
    for x in(-3,7,18,27.5): b.cone((x,22.6,6.4),.42,.7,SHADE,12,r2=.26); lamp('POINT',(x,21.8,6.6),'#ffae60',560,.35)
    place(b.obj('corr'),(0,0,0))
    cset('hall'); b=B(); R.seed(15); NS=10; RS_,DS=.6,1.15
    for k in range(NS): b.box((29.7+DS*(k+.5),20.2,-RS_*(k+1)+RS_/2-.3+.3),(DS+.06,6.0,RS_),PLANK) if False else None
    for k in range(NS-1):                                     # the stairs: step k is at z=-.6*(k+1)
        b.box((29.7+DS*(k+.5),20.2,-RS_*(k+1)-.10),(DS+.18,6.0,.20),PLANK); b.box((29.7+DS*k+.05,20.2,-RS_*(k+1)+.24),(.12,5.9,.62),DARK); b.box((29.7+DS*(k+.5),20.2,(-RS_*(k+1)+FZ)/2-.2),(DS,5.7,max(.1,RS_*(k+1)*-1-FZ-.1)),DARK); [b.box((29.7+DS*(k+.5),17.25,-RS_*(k+1)+1.3),(.16,.16,2.6),TRIM)]
    Lr=math.hypot(DS*NS,RS_*NS); b.box((29.7+DS*NS/2,17.25,-RS_*NS/2+2.35),(Lr,.28,.26),PLANK,(0,math.atan2(RS_,DS),0)); [b.box((x_,17.25,z_+1.6),(.42,.42,3.6),PLANK) for x_,z_ in((29.8,0),(41.2,FZ))]
    for x in np.arange(29.9,58.4,.88):
        c=x+.44; zz=[(FZ,FZ+WZ0-.35),(FZ+WZ1+.35,6)] if abs(c-KITX)<WX+.5 else [(FZ+7.35,6)] if abs(c-DOORX)<2.5 else [(FZ,6)]
        [b.box((c,.12,(z0+z1)/2),(.86,.4,z1-z0),WALLK) for z0,z1 in zz]; b.box((c,23.4,0),(.86,.4,12),WALLK)
    for y in np.arange(.3,23.3,.88): b.box((58.3,y+.44,0),(.4,.86,12),WALLK); b.box((29.75,y+.44,0 if y<16.2 else -3.1),(.4,.86,12 if y<16.2 else 5.8),WALLK)
    [b.box((x+.44,11.8,FZ-.15),(.86,23.4,.3),FLOOR) for x in np.arange(29.9,58.4,.88)]; b.box((44,11.8,6.1),(29,23.6,.3),DARK); [b.box((44,y,5.6),(29,.7,.8),PLANK) for y in(4,10,16)]
    [b.box((DOORX+s_*2.5,.35,FZ+3.7),(.42,.7,7.4),TRIM) for s_ in(-1,1)]; b.box((DOORX,.35,FZ+7.5),(5.4,.7,.42),TRIM)
    for k in range(5): b.blob((38,9.0,FZ+.03),(4.6-k*.8,3.4-k*.6,.05+k*.012),(CURT,RUG)[k%2],4,.02)
    b.box((31.0,8,FZ+2.6),(.3,5,.3),PLANK); [b.box((30.4,5.9+k*1.05,FZ+3.7),(.5,.7,2.2),m_) for k,m_ in enumerate((GRN,CURT,BLU,OCH,CURTB))]; [b.box((30.9,5.7+k*.55,FZ+.25),(1.0,.42,.5),m_) for k,m_ in enumerate((DARK,DARK,OCH,OCH,RED,RED,BLU,BLU))]
    # kitchen: table, stools, stove with a fire, shelves
    b.box((50.6,8.0,FZ+2.35),(6.4,3.8,.28),PLANK); [b.box((50.6+sx*2.8,8.0+sy*1.5,FZ+1.1),(.34,.34,2.3),PLANK) for sx in(-1,1) for sy in(-1,1)]; [b.cone((x,y,FZ),.55,1.35,PLANK,12,r2=.62) for x,y in((48.4,11.2),(52.8,11.2))]
    b.box((55.6,17.5,FZ+2.0),(4.2,3.2,4.0),IRON); b.box((55.6,15.85,FZ+1.7),(2.6,.16,1.7),FIRE); [b.box((54.5+k*.55,15.72,FZ+1.7),(.10,.12,1.8),IRON) for k in range(5)]; b.box((55.6,17.5,FZ+4.05),(4.6,3.6,.22),STEEL); b.cone((56.4,18.2,FZ+4.1),.42,8.2,IRON,14,r2=.42); b.cone((54.7,17.2,FZ+4.15),.8,.75,CURT,20,r2=.86)
    b.box((57.2,7,FZ+1.75),(1.9,9,3.5),TRIM); b.box((57.1,7,FZ+3.6),(2.2,9.2,.2),PLANK); [b.box((57.7,7,z),(1.0,8,.18),PLANK) for z in(FZ+6,FZ+8)]; [b.cone((57.6,3.6+k*.95,FZ+6.1+2*(k%2)),.32,.5,(PORC,CURTB,OCH,PORC)[k%4],14,r2=.38) for k in range(8)]
    place(b.obj('hall'),(0,0,0)); lamp('POINT',(55.4,14.4,FZ+2.4),'#ff8a48',520,.5); lamp('POINT',(50.6,8,FZ+8.2),'#ffd3a0',900,.5); lamp('POINT',(36,19.5,4.4),'#ffd0a0',700,.6); lamp('POINT',(34,12,2),'#ffcf9c',800,.6); lamp('AREA',(47,3.2,4.6),'#ffe6cc',450,3,(49,8,-3))
    # the lamp it will touch, by the door
    b=B(); b.cone((DOORX+4.2,2.6,FZ),.55,.22,BRASS,20,r2=.5); b.cone((DOORX+4.2,2.6,FZ+.2),.09,5.2,BRASS,10,r2=.09); place(b.obj('HLamp'),(0,0,0)); b=B(); b.cone((0,0,0),1.05,1.35,SHADEH,24,r2=.6); o=place(b.obj('HLampShade'),(DOORX+4.2,2.6,FZ+5.0)); l=lamp('POINT',(DOORX+4.2,2.6,FZ+5.5),'#ffb060',800,.5); l.name='HLampLight'
    # the front door: planks in two halves with a jagged crack between them
    R.seed(21); zz=[FZ+.02+k*.45 for k in range(17)]; zz[-1]=FZ+7.28; jag=[R.uniform(-.34,.34) for _ in zz]
    for sd in(-1,1):
        b=B(); cx=DOORX+sd*2.28
        for k in range(16):
            a0,a1=jag[k],jag[k+1]; e=sd*2.28; v=[]
            for y in(-.14,.14): v+=[(a0-e,y,zz[k]),(0,y,zz[k]),(0,y,zz[k+1]),(a1-e,y,zz[k+1])] if sd>0 else [(0,y,zz[k]),(a0-e,y,zz[k]),(a1-e,y,zz[k+1]),(0,y,zz[k+1])]
            b.add(v,[[0,1,2,3],[7,6,5,4],[0,4,5,1],[2,6,7,3],[1,5,6,2],[3,7,4,0]],DOORM)
        for z in(FZ+1.2,FZ+6.0): b.box((-sd*.95,-.2,z),(1.7,.12,.42),IRON); b.box((-sd*.95,.2,z),(1.7,.12,.42),IRON)
        for q in(.75,1.5): b.box((-sd*q,-.16,FZ+3.65),(.05,.05,7.1),DARK); b.box((-sd*q,.16,FZ+3.65),(.05,.05,7.1),DARK)
        if sd<0: b.blob((1.75,.32,FZ+3.4),(.16,.16,.16),BRASS,2,0); b.blob((1.75,-.32,FZ+3.4),(.16,.16,.16),BRASS,2,0)
        o=place(b.obj('Door'+('L' if sd<0 else 'R'),False),(cx,0,0)); o.name='Door'+('L' if sd<0 else 'R')
    # ---- the school gym
    cset('gym'); GYMF,_,_=mat('gymf','#c98a4a',.22,Coat_Weight=.6); LINE,_,_=mat('line','#f4f6fa',.4); LINER,_,_=mat('liner','#c8322a',.4); GW,_,_=mat('gw','#8fb0a4',.9); MATB,_,_=mat('matb','#2c5fb0',.7); BALL,_,_=mat('ball','#d8661e',.7); b=B(); R.seed(30)
    with moved(0,-400,0):
        [b.box((x+.6,0,-.15),(1.18,44,.3),GYMF) for x in np.arange(-24,24,1.2)]; b.box((0,20,9),(48,.5,18),GW); [b.box((s_*24,0,9),(.5,44,18),GW) for s_ in(-1,1)]; b.box((0,19.7,1.2),(48,.2,2.4),PLANK)
        [b.box((0,y,.012),(40,.25,.02),LINE) for y in(-12,8)]; [b.box((x,-2,.012),(.25,20,.02),LINE) for x in(-19,19)]
        for k in range(48): a=k/48*6.283; b.box((4.4*math.cos(a),-2+4.4*math.sin(a),.014),(.62,.22,.02),LINER,(0,0,a+math.pi/2))
        b.box((0,18.6,10.4),(6.4,.3,4.0),LINE); b.box((0,18.4,9.7),(2.2,.1,1.6),LINER); b.box((0,18.33,9.7),(1.8,.1,1.2),LINE)
        for k in range(28): a=k/28*6.283; b.blob((1.1*math.cos(a),17.0+1.1*math.sin(a),8.8),(.14,.14,.08),LINER,2,0); b.cone((.95*math.cos(a),17+.95*math.sin(a),7.4),.02,1.4,LINE,4,r2=.025)
        for k in range(9): b.box((-16,19.4,1+k*.9),(7,.24,.22),PLANK)
        [b.box((-16+q*3.4,19.4,4.8),(.3,.4,9.4),PLANK) for q in(-1,1)]
        b.box((0,-2,.28),(5.2,8.6,.5),MATB); b.blob((0,-2.75,.55),(2.35,3.1,1.50),BLANK,4,.10,1.6); b.blob((0,-.68,1.16),(1.95,.42,.34),PILL,4,.10,1.6); b.blob((0,.55,.82),(1.35,.8,.36),PILL,4,.12,1.4); b.blob((3.9,-4.6,.62),(.62,.62,.62),BALL,4,0); b.box((-3.8,-3.9,.55),(1.4,.9,1.1),BLU,(0,0,.3)); b.box((-3.7,-1.9,.9),(1.0,1.0,.08),PLANK); [b.box((-3.7+sx*.4,-1.9+sy*.4,.45),(.1,.1,.9),PLANK) for sx in(-1,1) for sy in(-1,1)]; b.cone((-3.7,-1.9,.95),.22,.55,SHADE,12,r2=.14)
        place(b.obj('gym'),(0,0,0)); text('SCHOOL GYM',(11.5,19.3,9.5),2.0,LINER); lamp('AREA',(0,0,17),'#cfe0ff',900,14,(0,0,0)); lamp('POINT',(-3.7,-2.9,2.0),'#ffb060',160,.3); lamp('AREA',(9,-14,9),'#ffd9ae',420,3,(0,-2,1))
    # ---- the storm of seven winters ago
    cset('storm')
    with moved(-400,-400,0):
        n=160; gx=np.linspace(-80,80,n); g2=lambda x,y:.9*N.noise(V((x*.05,y*.05,9)))+.18*N.noise(V((x*.4,y*.4,3))); vs=[(x,y,g2(x,y)*min(1,math.hypot(x,y+2)/14)) for x in gx for y in gx]; me=bpy.data.meshes.new('sg'); me.from_pydata(vs,[],[[i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1] for i in range(n-1) for j in range(n-1)]); me.materials.append(SNOW); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); place(me,(0,0,0)).name='SGROUND'
        R.seed(8)
        for k in range(70):
            a=R.uniform(-.2,3.35); r_=R.uniform(24,70); place(R.choice(PS),(r_*math.cos(a),r_*math.sin(a),-.3),R.uniform(0,6),R.uniform(.6,1.2))
    # ---- things people hold and wear (each its own object at the origin, film.py puts them in hands)
    cset('props'); 
    def mitten(name):
        b=B(); R.seed(2); b.blob((0,0,.62),(.36,.22,.46),WOOL,4,.05,2); b.blob((.36,0,.50),(.13,.13,.24),WOOL,4,.05,2); b.cone((0,0,-.02),.27,.34,WOOLB,20,r2=.29); [b.blob((.29*math.cos(a),.24*math.sin(a),.02+.3*q),(.05,.05,.05),WOOL,2,0) for a in np.linspace(0,6.283,14) for q in(0,1)]
        for a in range(3): b.box((0,-.215,.66),(.34,.03,.045),WOOLB,(0,a*math.pi/3,0))
        o=place(b.obj(name),(0,0,0)); o.name=name
    mitten('MittenA'); mitten('MittenB')
    b=B(); b.cone((0,0,-2.6),.10,4.6,PLANK,10,r2=.10); b.box((0,0,2.05),(.75,.14,.14),PLANK); b.box((0,-.04,-3.3),(1.35,.10,1.6),STEEL,(.10,0,0)); place(b.obj('Shovel'),(0,0,0)).name='Shovel'
    for q in(1,2): R.seed(q); b=B(); b.blob((0,0,0),(.42,.34,.33),SPUD,4,.22,1.5); b.blob((.02,-.05,.29),(.20,.13,.07),PILL,3,.2,2); place(b.obj('Potato'),(0,0,0)).name=f'Potato{q}'
    b=B(); b.cone((0,0,0),.45,.10,PORC,24,r2=.5); b.cone((0,0,.1),.5,.55,PORC,28,r2=.95); b.cone((0,0,.62),.84,.05,SOUP,28,r2=.86); place(b.obj('Bowl'),(0,0,0)).name='Bowl'
    for q in range(4): b=B(); b.box((0,0,0),(.34,.34,.34),CLEAR); place(b.obj('Cube'),(0,0,0)).name=f'Cube{q}'
    b=B(); b.cone((0,0,-1.6),.05,1.5,STEEL,8,r2=.05); b.blob((0,0,0),(.20,.10,.26),STEEL,3,0); place(b.obj('Spoon'),(0,0,0)).name='Spoon'
    b=B(); b.blob((0,0,0),(.55,.5,.95),WOOL,4,.06,1.5); b.blob((0,-.30,.62),(.34,.26,.34),mat('bskin','#dbe6f5',.6)[0],4,0); [b.blob((sx*.12,-.55,.66),(.045,.03,.055),BLACK,2,0) for sx in(-1,1)]; b.blob((0,.05,.85),(.44,.42,.36),WOOLB,4,.05,2); b.box((0,-.02,-.2),(1.16,1.06,.16),WOOLB,(0,.2,0)); place(b.obj('Baby'),(0,0,0)).name='Baby'
    R.seed(44)
    for q in range(6):                                        # ice that climbs up an arm: rings of crystals, from the hand (0) to the shoulder (5)
        b=SB(); z=-1.86+q*.34; 
        for sx,sy in((1,0),(-1,0),(0,1),(0,-1)):
            for k in range(3): u=(k-1)*.36; c=(.5+sx*.56+(u if sy else 0),sy*.56+(u if sx else 0),z+R.uniform(-.1,.1)); shard(b,V(c)+V((0,0,-.28)),V(c)+V((sx*.06,sy*.06,.30)),.20,.15,GICE,6,.2)
            spike(b,(.5+sx*.6,sy*.6,z),(sx,sy,R.uniform(-.2,.6)),R.uniform(.25,.6),.10,CLAW)
        if q==0: b.box((.5,0,-2.06),(1.2,1.2,.18),GICE)
        b.put(f'IceArm{q}',.05); bpy.data.objects[f'IceArm{q}'].name=f'IceArm{q}'
    b=SB(); R.seed(45)
    for k in range(34): a=R.uniform(0,6.283); r_=R.uniform(0,1)**.7; spike(b,(math.cos(a)*r_*1.6,0,math.sin(a)*r_*1.6),(math.cos(a)*r_*1.3,1.1-.6*r_,math.sin(a)*r_*1.3),R.uniform(.3,1.0)*(1.2-.6*r_),R.uniform(.06,.14),R.choice((GICE,ICE,CLAW)))
    b.put('Burst',.05); bpy.data.objects['Burst'].name='Burst'          # crystals that shoot out of a wall (towards +Y)
    b=B(); b.cone((0,0,0),1.5,1.4,PLANK,24,r2=1.7); b.cone((0,0,1.36),1.60,.06,mat('water','#6fb8e0',.05,Coat_Weight=1.0)[0],24,r2=1.60); [b.cone((0,0,z),1.6+z*.1,.12,IRON,24,r2=1.6+z*.1) for z in(.25,1.0)]; place(b.obj('Tub'),(0,0,0)).name='Tub'
    b=B(); b.box((0,.0,1.0),(3.0,2.6,.5),CURT); b.box((0,1.35,2.4),(3.2,.6,4.4),CURT); [b.box((s_*1.65,0,1.7),(.5,2.7,1.5),CURT) for s_ in(-1,1)]; [b.box((s_*1.3,q,.35),(.3,.3,.7),DARK) for s_ in(-1,1) for q in(-1,1.3)]; place(b.obj('Armchair'),(0,0,0)).name='Armchair'
    R.seed(6); b=B(); n=120; vs=[]; rows=[(.30,.50,.16),(.62,.80,.12),(.92,.99,.05),(1.03,1.06,-.16),(1.04,1.10,-.5),(1.04,1.14,-.9),(1.05,1.20,-1.35),(1.07,1.28,-1.8),(1.10,1.38,-2.25)]
    for i in range(n+1):                                      # a blanket round the shoulders, like a cloak: neck, shoulder edge, then folds
        for j,(u,w_,z) in enumerate(rows):
            a=i/n*2*math.pi; ca,sa=math.cos(a),math.sin(a); q=(abs(ca)**5+abs(sa)**5)**(-1/5); f=(.085*math.sin(a*19+.8*math.sin(a*3))+.05*math.sin(a*8+1))*max(0,j-2)/6; vs.append(((2.10*u+f)*q*ca,(.74*w_+f)*q*sa,z+.03*math.sin(a*5)*(j>6)))
    b.add(vs,[[i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1] for i in range(n) for j in range(8)],CURTB); place(b.obj('Blanket'),(0,0,0)).name='Blanket'
    text('THURSDAY',(0,0,0),.55,REDP,name='Calendar'); boxes('CalendarBoard',[((0,.08,0),(3.6,.1,2.2),PAPER),((0,.05,.95),(3.6,.14,.4),REDP)])
    b=B(); [b.box((0,-.02,0),(.30,.02,.05),FLK_,(0,a*math.pi/3,0)) for a in range(3)]; place(b.obj('Clip'),(0,0,0)).name='Clip'
    # the giant
    cset('giant'); build_giant(); cset('misc')
    for m in(DOORM,WALLK,WALLB,FLOOR,PLANK,DARK,TRIM,CURT,RUG,IRON,BRASS,SHADEH,GRN,WALL,CURTB): frosty(m)
    freeze(''); bpy.context.view_layer.update()
def shellM():                                                 # clear thick ice: you see the house through it, with white cracks and patches of frost
    m,nt,b=mat('shell','#c4e6ff',.06,Transmission_Weight=1.0,IOR=1.10); L=nt.links; geo=node(nt,'ShaderNodeNewGeometry'); f=lambda op,a,c=None,c3=None:(lambda n:([L.new(q,n.inputs[k]) if hasattr(q,'links') else setattr(n.inputs[k],'default_value',q) for k,q in enumerate((a,c,c3)) if q is not None],n.outputs[0])[-1])(node(nt,'ShaderNodeMath',operation=op))
    w=node(nt,'ShaderNodeTexNoise',i_Scale=.5,i_Detail=6); L.new(geo.outputs['Position'],w.inputs['Vector']); add=node(nt,'ShaderNodeVectorMath',operation='MULTIPLY_ADD'); L.new(w.outputs['Color'],add.inputs[0]); add.inputs[1].default_value=(1.6,1.6,1.6); L.new(geo.outputs['Position'],add.inputs[2]); v=node(nt,'ShaderNodeTexVoronoi',i_Scale=.33,feature='DISTANCE_TO_EDGE'); L.new(add.outputs[0],v.inputs['Vector']); cr=f('MULTIPLY',f('MAXIMUM',f('SUBTRACT',.022,v.outputs[0]),0),38.0); n=node(nt,'ShaderNodeTexNoise',i_Scale=.42,i_Detail=9,i_Roughness=.72); L.new(geo.outputs['Position'],n.inputs['Vector']); fr_=f('MULTIPLY',f('MAXIMUM',f('SUBTRACT',n.outputs[0],.53),0),4.2); k=f('MINIMUM',f('ADD',cr,fr_),.80)
    d=node(nt,'ShaderNodeBsdfPrincipled'); d.inputs['Base Color'].default_value=srgb('#eef7ff'); d.inputs['Roughness'].default_value=.6; mx=node(nt,'ShaderNodeMixShader'); L.new(k,mx.inputs[0]); L.new(b.outputs[0],mx.inputs[1]); L.new(d.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0]); bp=node(nt,'ShaderNodeBump',i_Strength=.35,i_Distance=.2); L.new(w.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
CLEAR,_,_=mat('clear','#e6f4ff',.05,Transmission_Weight=1.0,IOR=1.2); SHELL=shellM(); SHADEH=glow('shadeh','#ffcf8a',6)
