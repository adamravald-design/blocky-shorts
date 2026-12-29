# Pictures 698-774: morning. Over the small prints and the big ones, all the way to a ranch.
G['world']='world_lost.py'; G.setdefault('exp',.25); G.setdefault('sites',['trail','ranch'])
# ==== world
exec(compile(open(HERE+'/scenes/lost_lib.py',encoding='utf-8').read(),'lost_lib','exec'))
PXY=lambda y:60-60*((y+60)/-820.); Y0=-566.; AN=math.atan2(PXY(Y0-10)-PXY(Y0),10); PRT=Prints(PXY(Y0)-9,PXY(Y0)+5,Y0-92,Y0+6,.06)
for i in range(88):
    y=Y0+5-i*1.12; sd=.27*(1 if i%2 else -1); wob=.35*math.sin(i*1.12/.78*.09); PRT.foot(-99,PXY(y)+1.05+wob+math.cos(AN)*sd,y+math.sin(AN)*sd,AN+.05*math.sin(i*1.7),.56,.13)
for i in range(40):
    for fx,dy,sx in((1,0,1),(0,.55,1),(1,-1.28,-1),(0,-.73,-1)): y=Y0+5-i*2.55+dy; wob=.35*math.sin((y-Y0-5)/-.78*.09); PRT.paw(-99,PXY(y)-1.05+wob+sx*.50,y,AN,1.12,.13)
@shot(698,774)
class Morning:
    def act(s,f):
        u=clamp((f-690)/70.); hz=dawn(.74+.18*smooth(u),(.62,.72,.13+.03*u)); PRT.set(f); stars(s.cam(f)[0],.15*(1-ramp(f,698,720))); lit_windows(3.0); MILL.rotation_euler=(0,f*.09,0); return dict(focus=8 if f<725 else 60,haze=dict(hz,d=1900))
    def cam(s,f):
        P=lambda y,z,dx=0:(PXY(y)+dx,y,G0(PXY(y),y)+z); return ck(f,[(698,P(Y0+4,2.6,.2),P(Y0-7,.2),54),(714,P(Y0-16,2.9,.1),P(Y0-29,.8),56),(730,P(Y0-46,5.5),P(Y0-74,1.5),58),(746,P(Y0-116,15),(2,-960,2),58),(760,P(Y0-190,17,-3),(0,-985,2),52),(775,P(Y0-246,12.5,-4),(0,-985,3.5),46)],.8,s=14)
if G.get('check'): check(*G['range'])
