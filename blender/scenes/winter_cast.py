# Grandpa, Mr. Pine and the things the story needs: glasses, beard, needles, coats, boards, giant scarf. After winter_lib.py
GOLDM=mat('goldm','#c9a24a',.25,Metallic=1.0)[0]; WHITEH=mat('whiteh','#eeebe4',.8)[0]; NEED2=mat('needlew','#caa06a',.4)[0]; GLS=mat('gls','#eaf4ff',.04,Transmission_Weight=1.0,IOR=1.05)[0]
def ring(b,c,r,t,m,ax='y',n=20):
    for i in range(n):
        a=(i+.5)*2*math.pi/n; L=2*math.pi*r/n*1.12
        if ax=='y': b.box((c[0]+math.cos(a)*r,c[1],c[2]+math.sin(a)*r),(t,t,L),m,(0,-a,0))
        else: b.box((c[0]+math.cos(a)*r,c[1]+math.sin(a)*r,c[2]),(t,L,t),m,(0,0,a))
def grandpa(name='GRANDPA'):
    P=Person('grandpa',1.0,name); b=B(); gz,gy=G.get('gz',.70),G.get('gy',-.665)
    for sx in(-1,1): ring(b,(sx*.27,gy,gz),.205,.045,GOLDM); b.box((sx*.55,gy+.17,gz+.03),(.05,.40,.045),GOLDM,(0,0,-sx*.42))
    b.box((0,gy-.01,gz+.04),(.13,.045,.045),GOLDM); [b.box((sx*.27,gy+.075,1.0),(.30,.10,.10),WHITEH,(0,sx*.16,0)) for sx in(-1,1)]                    # glasses, white brows
    [b.blob((sx*.16,gy+.05,.425),(.20,.09,.085),WHITEH,2,.3,2) for sx in(-1,1)]; [b.blob((x,-.50+.18*abs(x)**1.5,z),(.22,.17,.20),WHITEH,2,.35,2) for x,z in((-.42,.12),(-.2,.02),(0,-.03),(.2,.02),(.42,.12),(-.52,.30),(.52,.30),(-.1,-.14),(.1,-.14))]
    P.add('head',mk(b,name+'specs'),I4); return P
I4=np.eye(4)
def coat_mesh(seed,c,c2,w=1.45,h=2.7):                                            # hangs by its collar from (0,0,0); wide side along X
    R.seed(seed); m=mat('coat%d'%seed,c,.85)[0]; m2=mat('coatb%d'%seed,c2,.8)[0]; b=B(); n,k=20,9; P=[]; F=[]
    for i in range(k):
        z=-.12-(h-.12)*i/(k-1); s=.62+.38*min(1,i/2.2)+.10*i/k
        for j in range(n): a=j*2*math.pi/n; f=1+.10*math.sin(a*5+seed+i*.3)*i/k; x=math.cos(a); P.append((math.copysign(abs(x)**.7,x)*w/2*s*f,math.sin(a)*.34*s*f,z-.08*abs(x)*(i<2)))
    F=[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(k-1) for j in range(n)]; b.add(P,F,m)
    for sx in(-1,1): b.box((sx*(w*.52),0,-1.15),(.42,.44,1.9),m,(0,sx*-.16,0),0); b.box((sx*(w*.52+.16),0,-2.05),(.46,.48,.22),m2,(0,sx*-.16,0))
    b.box((0,-.02,-.12),(.62,.46,.26),m2); [b.box((.0,-.40,-.75-.5*i),(.10,.06,.10),GOLDM) for i in range(4)]; b.box((0,-.375,-1.4),(.05,.02,2.3),m2); return b.obj('coat%d'%seed)
COATC=[('#c23a2a','#f1e8d6'),('#2f5a8c','#e8c040'),('#4d6b3a','#e8dcc0'),('#7a3f7c','#f0d8f0'),('#d98e1a','#5a3a20'),('#8c8f99','#2c2c34'),('#1f6f6a','#f4f0e8'),('#a8506a','#f7ead0')]
# the three boards of the rules: a hand, words, a lantern
def pictobox(b,c,size,m,rot=0): b.box(c,size,m,(0,rot,0))
WHT=mat('wpaint','#f5efe0',.6)[0]; RDP=mat('rpaint','#c4241a',.55)[0]; BLK=mat('kpaint','#1c1c22',.6)[0]; YLW=glow('ylw','#ffb43c',1.6)
def board(kind,half=0):
    R.seed(60+kind); b=B(); w,h=3.7,1.95; fx=lambda x:x
    for k in range(3): b.box((0,0,(k-1)*h/3),(w-.1*(k%2),.20,h/3*.96),TIML)
    [b.box((sx*w*.40,-.12,0),(.16,.12,h*.98),TIMB) for sx in(-1,1)]; y=-.13
    if kind==0:                                                                   # a mitten
        b.box((-.15,y,-.12),(.72,.08,.80),BLK); b.box((-.15,y,.42),(.60,.08,.40),BLK); b.box((.38,y,-.02),(.30,.08,.50),BLK,(0,.5,0)); b.box((-.15,y,-.62),(.80,.09,.20),RDP)
    if kind==1:                                                                   # a speech bubble
        b.box((0,y,.12),(1.5,.08,.82),BLK); b.box((-.42,y,-.40),(.26,.08,.42),BLK,(0,.6,0)); [b.box((x,y-.05,.12),(.18,.06,.18),WHT) for x in(-.42,0,.42)]
    if kind==2:                                                                   # a burning lantern
        b.box((0,y,.0),(.62,.08,.80),BLK); b.box((0,y-.05,.0),(.36,.06,.52),YLW); b.box((0,y,.52),(.40,.08,.16),BLK); b.box((0,y,-.50),(.80,.08,.14),BLK); [b.box((math.cos(a)*.92,y,math.sin(a)*.72),(.30,.06,.08),YLW,(0,-a,0)) for a in(.5,0,-.5,math.pi-.5,math.pi,math.pi+.5)]
    if kind<2: ring(b,(0,y-.07,0),.88,.15,RDP,'y',26); b.box((0,y-.07,0),(.15,.10,1.70),RDP,(0,math.pi/4,0))
    for sx in(-1,1): [b.box((sx*w*.40,-.20,z),(.10,.06,.10),IRON) for z in(-.6,0,.6)]
    return b.obj('board%d'%kind)
class Scarf:                                                                      # the scarf round Winter's neck, with one long end in the wind
    def __init__(s): s.r=Sheet(56,9,knitmat('knitr','#d3221a','#6d0a08',10,64),'scarfring'); s.t=Sheet(46,9,knitmat('knitt','#d3221a','#6d0a08',9,58),'scarftail'); s.t2=Sheet(30,9,knitmat('knitu','#d3221a','#6d0a08',9,34),'scarftail2'); HIDE.extend([s.r.o,s.t.o,s.t2.o])
    def set(s,f,q,k,yaw,grow=1.0,wind=1.0,held=None,t0=0):                         # held: two hands that hold it up; at t0 they throw it, it swings round his neck and the ends roll out
        t=f/30; R_=rz(yaw); S_,H_1=q['shoulder'],q['headp']; c=S_*.72+H_1*.28+A([0,0,.25*k]); fw=R_@A([0,-1.,0]); sd=R_@A([1.,0,0]); a=np.linspace(-math.pi*.5,-math.pi*.5+2*math.pi*1.06*grow+1e-3,56); r=np.linspace(1,1.10,56)
        C=c+np.outer(np.cos(a)*r,sd)*2.75*k+np.outer(-np.sin(a)*r,fw)*2.35*k+np.outer(-np.sin(a)*-.10-.35*np.maximum(-np.sin(a),0)+.12*r,A([0,0,1.]))*k; W=np.tile(A([0,0,.98*k]),(56,1))+np.outer(np.cos(a),sd)*.25*k+np.outer(-np.sin(a),fw)*.25*k; th=.24*k
        if held is not None:
            v=np.linspace(0,1,56); e=np.clip((f-t0-6*np.abs(v-.5)*2)/10,0,1); e=e*e*(3-2*e); th1=(v*2-1)*math.pi*1.03; h0,h1=map(A,held); up_=A([0,0,1.])
            a0=h0+(h1-h0)*v[:,None]-up_*(4*v*(1-v)*.9)[:,None]-fw*(1.0*np.sin(np.pi*v))[:,None]-c; x=a0@sd/(2.75*k); y=a0@fw/(2.35*k)          # held up between the two hands; the middle goes under his chin, the two ends sweep round the outside of him to the back
            an=np.arctan2(x,y)*(1-e)+th1*e; ro=np.hypot(x,y)*(1-e)+(1+.05*np.abs(v-.5))*e+.55*np.sin(np.pi*e)*np.abs(v-.5)*2; z1=(.10*np.cos(th1)-.35*np.maximum(np.cos(th1),0)+.12)*k; ez=e**(1+6*(1-2*np.abs(v-.5))); zz=a0[:,2]*(1-ez)+z1*ez      # the middle first goes in under the chin and only then up behind it
            C=c+np.outer(np.sin(an)*ro*2.75*k,sd)+np.outer(np.cos(an)*ro*2.35*k,fw)+np.outer(zz,up_); W1=np.tile(A([0,0,.98*k]),(56,1))+np.outer(np.sin(an),sd)*.25*k+np.outer(np.cos(an),fw)*.25*k; e_=ez[:,None]; W=np.tile(A([0,0,.75]),(56,1))*(1-e_)+W1*e_; th=lerp(.16,.24*k,float(e.mean()))
        s.r.set(C,W,float(th),grow>.02,.20*k if held is None else .20*k*float(e.mean()))
        for sh,sg,L,ph in((s.t,1,8.2,0),(s.t2,-1,5.0,2)):
            n=sh.n; u=np.linspace(0,1,n)[:,None]; p0=c+fw*2.55*k+sd*sg*.85*k-A([0,0,.35*k]); wv=np.sin(u*5-t*3.0+ph)*u*.55*wind; C=p0+A([0,0,-1.])*u*L*k*(1-.10*wind*u)+fw*(.55*np.sin(np.clip(u*2.2,0,1)*math.pi/2)+wv*.6)*k+sd*(sg*.35*u+wind*1.5*u**1.6+wv)*k; W=np.tile(sd*.95*k,(n,1))+np.outer(np.sin(np.linspace(0,1,n)*4-t*2.2),fw)*.18*k*wind; ro=1.0 if held is None else clamp((f-t0-6-(sg<0)*2)/9)
            if ro<1: ro=ro*ro*(3-2*ro); C=p0+(C-p0)*ro+fw*((.9 if sg>0 else 0)*k*math.sin(math.pi*ro)*u); W=W*(.45+.55*ro)       # rolls out from under his chin
            sh.set(C,W,.20*k,grow>.97 and ro>.02)
