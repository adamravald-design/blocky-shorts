# the order of every line in film 4 -> time_full.json
from tl import *
import tl,sys
NN=('n1','n2','n3','n4','n5','n6','n7','n8','n9')
def W(f,i,j): return WD[f][SE[f][i][0]][1],WD[f][SE[f][j][1]][2]
ST=dict(half=('r',0,2),stroll=('k',0,1),boat=('r',3,3),what=('c',0,0),ware=('k',2,2),ducks=('k',3,3),meet=('m',0,0),smell=('k',4,4),true=('g',0,0),
 dog=('m',1,1),like=('r',4,4),did=('k',5,7),cake=('m',2,3),bike=('k',8,9),so7=('r',5,5),loud=('r',6,7),why=('k',10,11),dads=('r',8,8),flt=('r',9,9),
 love=('g',1,1),twelve=('k',12,12),all=('g',2,2),still=('g',3,3),fri=('k',13,13),eight=('g',4,4))
ST={k:(f,*W(f,i,j)) for k,(f,i,j) in ST.items()}
def sy(k,gap,g=1.): say(k,*ST[k],gap,g)
S=.35
# 1 night one, the study, the promise
nar('n1',0,2,0,{1:.45,2:.5}); nar('n1',3,8,.45,{4:.4,5:.4,6:.45,7:.35,8:.4}); rest('fall',.9)
nar('n1',9,11,0,{10:.45,11:.45})
# 2 leave out the score
nar('n1',12,13,.55,{13:.35}); nar('n1',14,15,.5,{15:.35}); sy('half',.4); rest('medal',.5); nar('n1',16,16,.2); sy('stroll',.4); rest('wheel',.9)
nar('n1',17,18,.1,{18:.4})
nar('n2',0,5,.6,{1:.4,2:.35,3:.35,4:.45,5:.55}); nar('n2',6,9,.6,{7:.45,8:.45,9:.35}); nar('n2',10,11,.55,{11:.45})
nar('n2',12,15,.55,{13:.45,14:.45,15:.35}); nar('n2',16,19,.55,{17:.35,18:.4,19:.4}); rest('locked',1.5); nar('n2',20,21,0,{21:.45})
nar('n2',22,24,.6,{23:.35,24:.5}); rest('tryit',1.9); nar('n2',25,27,0,{26:.4,27:.4}); nar('n2',28,29,.5,{29:.45})
# 3 game night
rest('enter',1.0); nar('n3',0,2,.1,{1:.4,2:.5}); sy('boat',.45); rest('yacht',.7); nar('n3',3,3,.1); nar('n3',4,5,.6,{5:.4}); rest('fly',2.0); nar('n3',6,7,0,{7:.45})
# 4 quiet, but not invisible
nar('n3',8,9,.6,{9:.35}); nar('n3',10,14,.55,{11:.4,12:.45,13:.35,14:.4}); rest('bars',.5); nar('n3',15,16,.3,{16:.45}); rest('toast',1.3)
nar('n3',17,20,0,{18:.45,19:.45,20:.4}); nar('n3',21,21,.55); rest('gone',.6)
nar('n4',0,2,.4,{1:.4,2:.45}); sy('what',.6); sy('ware',.4); rest('slam',1.0); nar('n4',3,4,0,{4:.45}); sy('ducks',.5); rest('duck',1.5); nar('n4',5,5,0)
nar('n4',6,9,.6,{7:.4,8:.45,9:.4}); rest('lamp',.8); nar('n4',10,11,.1,{11:.45}); nar('n4',12,13,.55,{13:.45})
nar('n4',14,14,.65); sy('meet',.4); rest('turn',1.3); sy('smell',0); rest('hush',1.6); sy('true',0); rest('roar',2.2); nar('n4',15,16,.0,{16:.4})
# 5 hand the story back
nar('n4',17,17,.6); sy('dog',.45); sy('like',.02); rest('pushed',1.1); nar('n4',18,19,0,{19:.4}); rest('pocket',1.3); nar('n4',20,21,0,{21:.5})
nar('n5',0,4,.6,{1:.45,2:.45,3:.5,4:.45}); nar('n5',5,7,.55,{6:.5,7:.35}); nar('n5',8,11,.5,{9:.4,10:.45,11:.4}); rest('inhale',1.3); sy('did',0); rest('lights',.9); sy('cake',0); rest('cream',2.3)
nar('n5',12,14,0,{13:.4,14:.45}); nar('n5',15,19,.55,{16:.45,17:.45,18:.35,19:.4}); nar('n5',20,23,.5,{21:.4,22:.4,23:.45}); rest('pizza',1.2)
nar('n5',24,27,0,{25:.45,26:.4,27:.4}); nar('n6',0,0,.55)
nar('n6',1,4,.55,{2:.4,3:.45,4:.35}); nar('n6',5,6,.5,{6:.4}); nar('n6',7,8,.5,{8:.7})
# 6 go back
rest('bed',1.4); nar('n6',9,12,0,{10:.45,11:.45,12:.45}); nar('n6',13,15,.55,{14:.5,15:.35})
nar('n6',16,21,.5,{17:.4,18:.5,19:.35,20:.45,21:.45}); nar('n6',22,23,.5,{23:.5})
nar('n7',0,3,.6,{1:.45,2:.4,3:.45}); rest('cross',1.0); nar('n7',4,6,.2,{5:.45,6:.45}); nar('n7',7,8,.55,{8:.55}); rest('six',1.8)
nar('n7',9,10,0,{10:.4}); nar('n7',11,16,.55,{12:.45,13:.45,14:.45,15:.35,16:.5}); nar('n7',17,21,.55,{18:.45,19:.45,20:.4,21:.45})
nar('n8',0,3,.6,{1:.4,2:.45,3:.45})
# 7 night two to eight
rest('sign2',1.1); nar('n8',4,6,0,{5:.45,6:.4}); rest('show',.9); sy('bike',0); rest('dice',3.0); nar('n8',7,9,0,{8:.45,9:.45})
rest('sign3',.8); nar('n8',10,12,0,{11:.6,12:.6}); rest('sign7',1.9); nar('n8',13,13,0); sy('so7',.45); rest('nobody',1.9); nar('n8',14,14,0); sy('loud',.35); rest('roll',1.0); nar('n8',15,15,0)
nar('n8',16,19,.65,{17:.45,18:.45,19:.45}); rest('glass',1.6); sy('why',0); rest('stop',1.8); sy('dads',0); rest('garage',2.0); sy('flt',0)
nar('n9',0,3,1.0,{1:.5,2:.45,3:.5}); nar('n9',4,5,.6,{5:.5}); nar('n9',6,9,.6,{7:.45,8:.5,9:.45}); rest('sign8',3.4); nar('n9',10,11,0,{11:.45}); rest('boat8',1.4)
# 8 what you take with you
nar('n9',12,14,.2,{13:.5,14:.5}); nar('n9',15,19,.55,{16:.45,17:.45,18:.45,19:.5}); nar('n9',20,23,.6,{21:.45,22:.45,23:.45})
# 9 friday
rest('street',2.2); sy('love',0); sy('twelve',.5); sy('all',.5); rest('steps',1.8); sy('still',0); sy('fri',.25); sy('eight',.55); rest('silence',1.4)
nar('n9',24,24,.3); rest('pan',.9); nar('n9',25,28,0,{26:.4,27:.5,28:.45}); rest('tail',2.2)
T=dict(open=0,total=round(tl.t,2),k=KT)
for n in NN: T[n]=dict(w=[WT[n].get(i,['',0,0]) for i in range(len(WD[n]))],s=[[WT[n].get(a,['',0,0])[1],WT[n].get(b,['',0,0])[2]] for a,b in SE[n]])
T['kw']={}
for k,(f,a,b) in ST.items(): T['kw'][k]=[[w[0],round(KT[k][0]+w[1]-a,3)] for w in WD[f] if a-.01<=w[1]<=b]
json.dump(T,open('time_full.json','w'))
if __name__=='__main__':
    print('total %d:%05.2f'%(tl.t//60,tl.t%60)); miss=[(n,i) for n in NN for i in range(len(SE[n])) if T[n]['s'][i][1]==0]; print('not used:',miss)
    for n in NN: print(n,[(i,round(s[0],1)) for i,s in enumerate(T[n]['s'])])
    print({k:v[0] for k,v in KT.items()})
