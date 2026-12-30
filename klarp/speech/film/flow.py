# the order of every line in the film -> time_full.json
from tl import *
import tl
NN=('n1','n2','n3','n4','n5','n6','n7')
nar('n1',0,5,0,{1:.42,2:.5,3:.35,4:.25,5:.35}); rest('count',5.6)
nar('n1',6,11,0,{7:.5,8:.4,9:.4,10:.45,11:.5}); nar('n1',12,14,.75,{13:.4,14:.4}); nar('n1',15,15,.45); rest('spill',1.7); nar('n1',16,16,0)
nar('n1',17,19,.7,{18:.4,19:.35}); nar('n1',20,23,.6,{21:.35,22:.4,23:.45})
nar('n2',0,17,.75,{1:.4,2:.7,3:.4,4:.4,5:.4,6:.5,7:.45,8:.5,9:.4,10:.6,11:.4,12:.4,13:.45,14:.5,15:.4,16:.35,17:.35})
nar('n2',18,22,.7,{19:.4,20:.45,21:.35,22:.45}); say('but','k',.08,1.56,.45); nar('n2',23,24,.5,{24:.4}); nar('n2',25,26,.75,{26:.4})
nar('n3',0,7,.75,{1:.4,2:.35,3:.55,4:.35,5:.5,6:.4,7:.4}); rest('yawn',1.0)
nar('n3',8,17,0,{9:.5,10:.4,11:.4,12:.45,13:.45,14:.4,15:.45,16:.7,17:.45})
nar('n3',18,27,.7,{19:.4,20:.5,21:.4,22:.4,23:.35,24:.4,25:.5,26:.4,27:.35})
nar('n3',28,33,.7,{29:.4,30:.5,31:.35,32:.8,33:.4}); rest('dry0',.7); say('dry','k',2.40,5.44,0); rest('dry1',1.5)
nar('n4',0,16,.2,{1:.4,2:.75,3:.4,4:.4,5:.5,6:.35,7:.4,8:.4,9:.35,10:.6,11:.4,12:.35,13:.4,14:.6,15:.35,16:.35})
say('whis','k',6.16,9.34,.6); say('ath','o',.05,1.13,.55); nar('n4',17,19,.7,{18:.35,19:.45}); rest('stand',1.5); rest('ting',2.0); nar('n4',20,20,.15); rest('walk',3.2)
nar('n5',0,7,.3,{1:.4,2:.75,3:.35,4:.45,5:.35,6:.4,7:.4}); nar('n5',8,18,.6,{9:.35,10:.45,11:.35,12:.5,13:.35,14:.4,15:.6,16:.35,17:.45,18:.4})
rest('squeal',2.0); say('mic1','k',10.16,13.56,0); rest('fork',1.3)
nar('n5',19,24,0,{20:.4,21:.4,22:.5,23:.45,24:.35}); rest('breath',1.6); nar('n5',25,31,0,{26:.35,27:.4,28:.45,29:.4,30:.35,31:.4}); nar('n5',32,32,.7); rest('blank',3.4)
nar('n6',0,4,0,{1:.45,2:.5,3:.7,4:.45}); nar('n6',5,12,.45,{7:.55,9:.55,11:.4,12:.45}); nar('n6',13,15,.55,{14:.35,15:.45})
rest('look',1.1); say('more','k',14.28,16.50,0); say('thx','k',16.66,20.26,.45); rest('still',1.7); rest('nose',1.5); rest('laugh',2.6); nar('n6',16,17,0,{17:.4})
nar('n7',0,4,1.0,{1:.6,2:.45,3:.4,4:.5}); nar('n7',5,8,.65,{6:.45,7:.35,8:.5}); nar('n7',9,12,.65,{10:.45,11:.4,12:.35})
nar('n7',13,17,.85,{14:.45,15:.45,16:.45,17:.55}); nar('n7',18,22,.75,{19:.35,20:.4,21:.4,22:.4})
rest('glass',.9); say('toast','k',20.96,22.62,0); rest('mo',4.2); rest('bar',.9); say('hey','g',.22,2.56,0); say('smell','k',23.27,24.94,.10); rest('black',.5)
nar('n7',23,29,0,{24:.7,25:.3,26:.9,27:.4,28:.5,29:.35}); rest('tail',1.8)
T=dict(open=0,total=round(tl.t,2),k=KT)
for n in NN: T[n]=dict(w=[WT[n].get(i,['',0,0]) for i in range(len(WD[n]))],s=[[WT[n][a][1],WT[n][b][2]] for a,b in SE[n]])
_tr=json.load(open('tr.json')); _st=dict(but=('k',.08,1.56),dry=('k',2.40,5.44),whis=('k',6.16,9.34),ath=('o',.05,1.13),mic1=('k',10.16,13.56),more=('k',14.28,16.50),thx=('k',16.66,20.26),toast=('k',20.96,22.62),hey=('g',.22,2.56),smell=('k',23.82,25.04))
def spoken(n):
    out=[];d=0
    for x in _tr[n]['words']:
        q=x['text']; o='[' in q; c=']' in q
        if o: d=1
        if not d and x.get('type','word')=='word': out.append(x)
        if c: d=0
    return out
T['kw']={c:[[x['text'],round(KT[c][0]+x['start']-a,3)] for x in spoken(n) if a-.03<=x['start']<b] for c,(n,a,b) in _st.items()}
_x=KT['smell'][0]-23.27; T['kw']['smell']=[['Thanks!',round(23.30+_x,3)],['You',round(24.06+_x,3)],['smell...',round(24.28+_x,3)]]   # the word list is half a second late here: times measured from the sound itself
json.dump(T,open('time_full.json','w'))
if __name__=='__main__':
    print('total %d:%05.2f'%(tl.t//60,tl.t%60))
    for n in NN: print(n,[tuple(round(v,1) for v in s) for s in T[n]['s']])
    print(KT)
    def lev(n,a,b): x=V[n][int(a*SR):int(b*SR)]; return [round(float(np.sqrt((x[i:i+960]**2).mean())),2) for i in range(0,len(x),960)]
    print('but',lev('k',1.4,1.8),'dry',lev('k',2.2,2.5),lev('k',5.3,5.7)); print('whis',lev('k',6.0,6.3),lev('k',9.2,9.6)); print('mic',lev('k',10.0,10.3),lev('k',13.4,13.9)); print('more',lev('k',14.2,14.5),lev('k',16.5,17)); print('thx',lev('k',20.2,20.7),'toast',lev('k',20.8,21.1),lev('k',22.4,22.9)); print('sm',lev('k',23.6,23.95),lev('k',24.7,25.12)); print('o',lev('o',0,.2),lev('o',.9,1.3)); print('g',lev('g',.1,.3),lev('g',2.3,2.56))
