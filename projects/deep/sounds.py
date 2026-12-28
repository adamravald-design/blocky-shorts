"""Every sound of "How Deep Can You Go?" on its picture (30 a second). python projects/deep/sounds.py -> sounds.json"""
import json, os
S=[]; f=lambda n:round(n/30,3)
def on(n,k,g=0): S.append(dict(t=f(n),type=k,gain=g))
def bed(a,b,k,g=0): S.append(dict(t=f(a),type=k,dur=f(b-a),gain=g))
bed(0,70,'hx_wind',-6); [on(q,'hx_step',2) for q in STEPS] if (STEPS:=[0,8,16,24]) else 0
on(23,'whoosh_quick',2); on(25,'w_yell',-7); on(34,'whoosh_air',1); on(62,'whoosh_short',-2)
on(69,'dx_splash',9); on(69,'boom',4); on(72,'bubbles',-2)
bed(70,204,'dx_under',1); [on(q,'dx_stroke',-4) for q in(105,138,171)]; on(118,'bubbles',-9); on(126,'breath_out',-14); on(140,'bubbles',-6); on(106,'bell_pop',-9); on(166,'whoosh_air',-8); on(178,'bubbles',-8)
S.sort(key=lambda q:q['t'])
json.dump(S,open(os.path.dirname(os.path.abspath(__file__))+'/sounds.json','w'),indent=0); print(len(S),'sounds')
