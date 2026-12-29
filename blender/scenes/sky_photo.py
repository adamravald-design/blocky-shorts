# The two photos that lie on the Moon in the end (drawn once, kept in kits/winter/space): 0 = the astronaut's family, 10 = Klerk and the vulture.
G['world']='world_sky.py'; G.setdefault('exp',.25); G.setdefault('sat',1.10)
# ==== world
for n_ in('sky_lib','sky_bird'): exec(compile(open(HERE+'/scenes/%s.py'%n_,encoding='utf-8').read(),n_,'exec'))
exec(compile((lambda s:s[s.index('class Deck:'):])(open(HERE+'/scenes/sky_air.py',encoding='utf-8').read()),'sky_air','exec'))
MOM=Person('c6',1.0,'MOM'); DAD=Person('tobias',1.04,'DAD'); B1=Person('c3',.72,'BOY1'); B2=Person('c1',.62,'BOY2'); PEOPLE+=[MOM,DAD,B1,B2]; VU=Vulture(); DK=Deck(H=230.,sc=.0030)
X,Y=np.meshgrid(np.linspace(-14,14,60),np.linspace(0,1,60),indexing='ij'); m_,n_t,b_=mat('drop','#6f7f8d',.95); q_=node(n_t,'ShaderNodeTexNoise',i_Scale=.28,i_Detail=5); n_t.links.new(node(n_t,'ShaderNodeTexCoord').outputs['Object'],q_.inputs['Vector']); n_t.links.new(mixc(n_t,ramp2(n_t,q_.outputs[0],.3,.7),srgb('#4c5d6e'),srgb('#93a3ae')),b_.inputs['Base Color']); BGD=grid('drop',X,np.where(Y<.5,4-14*(1-0*Y)*0-12*(1-2*Y)*1.0+0*X,4.0),np.where(Y<.5,0,(Y-.5)*2*22),m_); BGD.hide_render=True; HIDE.append(lambda f:setattr(BGD,'hide_render',True))
@shot(0,20)
class P:
    def act(s,f):
        K.show(False); [setattr(o,'hide_render',True) for o in [e[1] for e in K.extra]]
        if f<5:
            day(.35,.0,(-.5,-.6,.62)); BGD.hide_render=False; r=rest(); w=arm(rest(),'R',(.35,-.30,-.95)); act(MOM,(-1.42,1.2,0),.10,head(r,4,0,5),'happyArcs__'); act(DAD,(1.42,1.3,0),-.10,head(r,-4,0,-5),'happyArcs__'); act(B1,(-.80,-1.4,0),.08,head(r,0,0,-6),'happyArcs_bigD_' if 0 else 'happyArcs__'); act(B2,(.92,-1.5,0),-.05,head(r,0,0,7),'happyArcs_smallD_')
            for n,p,e,c,z in(('ph1',(-6,-10,9),1500,'#fff0dc',5),('ph2',(8,-9,6),620,'#e8f0ff',6)):
                L=bpy.data.lights.new(n,'AREA'); L.energy=e; L.size=z; L.color=srgb(c)[:3]; o=bpy.data.objects.new(n,L); col.objects.link(o); o.matrix_world=mu.Matrix.Translation(p)@(V(p)-V((0,0,3))).to_track_quat('Z','Y').to_matrix().to_4x4()
            return dict(focus=17,haze=NOHAZE)
        day(1.75,5.2,(-.50,-.62,.62)); DK.pose(430,-300); VU.pose((1.95,.9,.35),rz(-.18),1.0,.25,.1,look=(-.12,.02),lid=.44); p=arm(arm(rest(),'R',(.38,-1.0,.30)),'L',(.45,-.2,-1)); p=head(p,4,-4,-7); fly(f,p,(-1.05,0,-2.25),rz(.08),'bigHappy__',.6,.6); keylight((-5,-11,6),(0,0,2),900,'#fff0dc',5); return dict(focus=8,haze=dict(c=(.66,.80,1.0),d=5200,h=1600,skyk=0,far=60000))
    def cam(s,f): return cam_((0,-17,4.4),(0,0,3.05),22.5) if f<5 else cam_((-.45,-6.9,2.2),(.40,0,1.55),44)
