# the order of every line in film 5 -> time_full.json
from tl import *
import tl,sys
NN=('n1','n2','n3','n4','n5','n6','n7','n8','n9')
def W(f,i,j): return WD[f][SE[f][i][0]][1],WD[f][SE[f][j][1]][2]
ST=dict(hello=('t',0,1),terr=('t',1,1),sorry=('k',0,5),self=('g',0,0),first=('k',6,6),bad=('w',0,0),seven=('k',7,7),out=('w',1,1),
 not80=('k',8,8),carry=('k',9,11),sing=('k',12,12),ok=('k',13,13),speech=('t',2,3),but=('k',14,14),told=('t',4,5),joke=('k',15,15),every=('t',6,6),
 case=('k',16,16),four=('t',7,7),suit=('k',17,17),good=('t',8,8),why=('k',18,18),forks=('t',9,11),figured=('t',12,12),side=('k',19,20),
 scared=('g',1,1),whole=('k',21,21),look=('g',2,2),what=('g',3,3),friday=('k',22,22))
ST={k:(f,*W(f,i,j)) for k,(f,i,j) in ST.items()}
# the memory: only "...and I'm terrified"
aT=[w for w in WD['t'] if w[0].lower().startswith('and')][0]; ST['terr']=('t',aT[1],ST['terr'][2])
def sy(k,gap,g=1.): say(k,*ST[k],gap,g)
# 1 the man in the bathrobe
nar('n1',0,2,0,{1:.45,2:.50}); nar('n1',3,4,.5,{4:.40}); nar('n1',5,8,.5,{6:.40,7:.40,8:.40}); nar('n1',9,10,.5,{10:.40})
# 2 say it once
nar('n1',11,12,.6,{12:.35}); nar('n1',13,13,.5); rest('door',1.0); sy('hello',0); rest('hush',1.0); rest('roar',2.0)
nar('n1',14,17,0,{15:.45,16:.35,17:.45}); nar('n2',0,1,.55,{1:.40}); rest('fork',1.0); sy('sorry',0)
nar('n2',2,3,.5,{3:.40}); nar('n2',4,6,.6,{5:.40,6:.45}); rest('gauge',.9); nar('n2',7,8,.1,{8:.40}); nar('n2',9,11,.6,{10:.45,11:.35})
nar('n2',12,14,.55,{13:.35,14:.3}); nar('n2',15,17,.55,{16:.35,17:.3}); nar('n2',18,22,.6,{19:.4,20:.35,21:.5,22:.45})
nar('n2',23,25,.6,{24:.40,25:.40}); nar('n2',26,28,.6,{27:.45,28:.40})
# 3 seven forks
nar('n3',0,2,.9,{1:.40,2:.45}); sy('self',.5); nar('n3',3,3,.45); rest('count',2.4); nar('n3',4,8,.1,{5:.40,6:.45,7:.35,8:.45}); rest('arm',2.2); nar('n3',9,9,0)
nar('n3',10,13,1.0,{11:.40,12:.40,13:.45}); nar('n3',14,17,.6,{15:.40,16:.5,17:.45})
# 4 turn the camera around
nar('n4',0,1,.6,{1:.35}); nar('n4',2,7,.55,{3:.40,4:.40,5:.45,6:.40,7:.40}); nar('n4',8,12,.6,{9:.45,10:.45,11:.45,12:.45}); nar('n4',13,15,.5,{14:.40,15:.40}); nar('n4',16,16,.5)
nar('n4',17,20,.6,{18:.40,19:.45,20:.45}); nar('n4',21,25,.6,{22:.55,23:.5,24:.4,25:.5}); rest('spoon',2.4); nar('n4',26,29,0,{27:.45,28:.6,29:.45})
# 5 be the host
nar('n5',0,1,.8,{1:.35}); nar('n5',2,5,.55,{3:.45,4:.45,5:.45}); nar('n5',6,10,.6,{7:.45,8:.40,9:.40,10:.5}); nar('n5',11,13,.45,{12:.40,13:.35})
nar('n5',14,18,.6,{15:.45,16:.45,17:.45,18:.5}); nar('n5',19,20,.6,{20:.5}); rest('tray',1.3); sy('first',0); sy('bad',.55); sy('seven',.5); rest('lean',1.5); sy('out',0); rest('eat',1.3)
nar('n5',21,22,0,{22:.40}); rest('down',.9)
# 6 no matter the situation
nar('n6',0,2,.5,{1:.35,2:.35}); rest('q1',.35); nar('n6',3,6,.1,{4:.40,5:.45,6:.45}); rest('q2',.35); nar('n6',7,9,.1,{8:.40,9:.40}); rest('wave',1.0); rest('q3',.3); nar('n6',10,12,.1,{11:.5,12:.45})
rest('q4',.35); nar('n6',13,15,.1,{14:.55,15:.35}); rest('q5',.35); nar('n6',16,19,.1,{17:.45,18:.45,19:.35}); rest('lift',1.4)
nar('n6',20,22,.1,{21:.5,22:.45}); nar('n6',23,24,.6,{24:.45})
# 7 the cake
rest('dark',1.1); nar('n7',0,3,0,{1:.5,2:.5,3:.45}); rest('stop',1.5); rest('land',1.2); nar('n7',4,6,.1,{5:.45,6:.45}); rest('freeze',1.6); nar('n7',7,7,0)
# 8 let it be awkward
nar('n7',8,9,.7,{9:.35}); nar('n7',10,15,.55,{11:.45,12:.45,13:.40,14:.45,15:.35}); nar('n7',16,18,.55,{17:.40,18:.45}); nar('n7',19,23,.6,{20:.40,21:.35,22:.5,23:.45}); nar('n7',24,24,.55)
nar('n7',25,31,.55,{26:.40,27:.45,28:.40,29:.40,30:.5,31:.45}); nar('n7',32,33,.6,{33:.35})
# 9 twelve steps
rest('thaw',1.8); nar('n8',0,2,0,{1:.45,2:.45}); nar('n8',3,5,.55,{4:.45,5:.5}); sy('not80',.5); rest('laugh',2.2); nar('n8',6,7,0,{7:.45}); nar('n8',8,8,.5); sy('carry',.5); rest('steps',1.9)
nar('n8',9,11,0,{10:.5,11:.5}); nar('n8',12,13,.7,{13:.5}); sy('sing',.5); nar('n8',14,14,.45); rest('join',1.9); rest('all',3.0); rest('lights',2.4); rest('arm2',2.4)
# 10 the cloakroom
rest('hall',.9); nar('n8',15,18,0,{16:.5,17:.6,18:.55}); rest('flip',1.6); sy('ok',0); sy('speech',.55); sy('but',.55); sy('told',.6); rest('mem',.25); sy('terr',0,.75); rest('mem2',1.0)
sy('joke',0); sy('every',.5); rest('foot',1.0); sy('case',0); sy('four',.5); sy('suit',.6); sy('good',.45); rest('coats',1.5); sy('why',0); sy('forks',.7); rest('before',2.0); rest('after',2.2); sy('figured',0)
rest('breath',1.6); sy('side',0); rest('both',2.2)
nar('n9',0,3,0,{1:.5,2:.45,3:.5})
# 11 what you take with you
nar('n9',4,6,.8,{5:.45,6:.45}); nar('n9',7,10,.6,{8:.45,9:.45,10:.45}); nar('n9',11,13,.6,{12:.45,13:.45})
# 12 friday
rest('street',2.0); sy('scared',0); sy('whole',.5); sy('look',.5); rest('smile',1.3); sy('what',0); rest('paper',1.6); sy('friday',0); rest('pan',1.6)
nar('n9',14,15,0,{15:.45}); nar('n9',16,20,.6,{17:.3,18:.45,19:.5,20:.45}); rest('tail',2.3)
T=dict(open=0,total=round(tl.t,2),k=KT)
for n in NN: T[n]=dict(w=[WT[n].get(i,['',0,0]) for i in range(len(WD[n]))],s=[[WT[n].get(a,['',0,0])[1],WT[n].get(b,['',0,0])[2]] for a,b in SE[n]])
T['kw']={}
for k,(f,a,b) in ST.items(): T['kw'][k]=[[w[0],round(KT[k][0]+w[1]-a,3)] for w in WD[f] if a-.01<=w[1]<=b]
json.dump(T,open('time_full.json','w'))
if __name__=='__main__':
    print('total %d:%05.2f'%(tl.t//60,tl.t%60)); miss=[(n,i) for n in NN for i in range(len(SE[n])) if T[n]['s'][i][1]==0]; print('not used:',miss)
    for n in NN: print(n,[(i,round(s[0],1)) for i,s in enumerate(T[n]['s'])])
    print({k:v[0] for k,v in KT.items()}); print({k:round(b-a,2) for k,(f,a,b) in ST.items()})
