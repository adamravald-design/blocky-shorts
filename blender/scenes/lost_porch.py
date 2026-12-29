# Pictures 414-494: it sleeps all day, in the black shade under a porch; then the sun goes down.
G['world']='world_lost.py'; G.setdefault('exp',.30); G.setdefault('sites',['ranch'])
# ==== world
exec(compile(open(HERE+'/scenes/lost_lib.py',encoding='utf-8').read(),'lost_lib','exec'))
W_=newq('dog','WILD',.95,wild=1.,seed=4,shag=.62); UX,UY,UZ=UNDER[0]+.3,UNDER[1]-.9,UNDER[2]; SD=.30
@shot(414,494)
class Sleep:
    def act(s,f):
        u=clamp((f-458)/27.); e=s.cam(f)[0]
        if u<=0: a=.0; hz=noon(4.6,nrm((.30,.80,.62)))
        else:                                                                      # the sun runs down the sky, the shadows run over the yard
            v=smooth(u); d=nrm((.30+.55*v,.80-.35*v,.62*(1-v)**1.2+.05)); hz=dusk(clamp(v*1.02),d); w=1-ramp(u,0,.35); n_=noon(4.6,d) if w>.01 else None
            if w>.01: hz2=hz; dusk(clamp(v*1.02),d); _mx.inputs[0].default_value=1-w; WB.inputs[1].default_value=1.0; hz=dict(hz2,c=tuple(A(hz2['c'])*(1-w)+A(n_['c'])*w),d=1500+1900*w)
            if v>.75: stars(e,ramp(v,.75,1.0)); SUNO.data.energy=max(SUNO.data.energy,2.4*ramp(v,.8,1.)); SUNO.data.color=(1-.45*ramp(v,.8,1.),.7,.6+.4*ramp(v,.8,1.))
        keylight((UX-2.5,UY+9,4.5),(UX,UY+1.5,.8),70*ramp(u,.55,1.),'#8fb2ff',4) if u>=.8 else None; lit_windows(5.0*ramp(f,472,480)); MILL.rotation_euler=(0,f*.07+max(0,f-458)*.35,0); t=f/30; br=math.sin(2*math.pi*t/2.3); wk=ramp(f,474,488); g_=UZ
        nt=f>=480; yw=math.pi if nt else SD; ux,uy=(UX+.1,UY-.7) if nt else (UX,UY+.3)
        b=W_.stand((ux,uy,g_),yw,ch=.72+.05*br,hh=.74+.075*br,cp=4,hpt=-2,feet=[(.45,-2.35+.0),(-.40,-1.95),(.80,.9),(-.80,.9)]); 
        if wk>0: q=W_.stand((ux,uy,g_),yw,ch=.80,hh=.78,cp=2,feet=[(.45,-1.3),(-.40,-1.45),(.80,.9),(-.80,.9)]); b=bmix(b,q,wk,.30)
        tw=.0; W_.pose(b,neck=(138-12*wk+1.5*br,8*(1-wk)),head=(-44-0*wk,6*(1-wk),8*(1-wk)),lids=1-ramp(f,483,488),jaw=1.5+1.5*br*(1-wk),f=0 if wk<=0 else (f-474)*.3,tail=(-24,30,2)); W_.shine(14*ramp(f,483,488)); fx,fy=b['F'][0][0][:2]
        k=(1-wk) if u<.8 else 0; (keylight((UX+1.5,UY+8,6.0),(UX,UY+2.5,.8),170*(1-smooth(u)),'#ffe0b8',4) if u<.8 else None); return dict(focus=8,haze=hz,vols=DUST.vols(f,[(q_,UX-.1+.4*math.sin(q_),UY+4.4,g_+.0) for q_ in range(416,474,69)],r=.35,amt=.22,life=30,lit=.8))
    def cam(s,f): return ck(f,[(414,(UX+2.6,UY+12.5,UZ+1.9),(UX-.2,UY+1.5,UZ+1.5),50),(440,(UX+1.8,UY+10.6,UZ+1.45),(UX-.1,UY+1.5,UZ+1.25),49),(462,(UX+1.2,UY+10.0,UZ+1.35),(UX+.2,UY,UZ+1.8),53),(495,(UX+.7,UY+9.0,UZ+1.2),(UX+.1,UY,UZ+1.7),52)],.6,s=7)
if G.get('check'): check(*G['range'])
