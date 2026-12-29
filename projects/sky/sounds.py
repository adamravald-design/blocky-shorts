"""Every sound of "How High Is The Sky?" on its picture (30 a second). python projects/sky/sounds.py -> sounds.json"""
import json, os
S=[]; f=lambda n:round(n/30,3)
def on(n,k,g=0): S.append(dict(t=f(n),type=k,gain=g))
def bed(a,b,k,g=0): S.append(dict(t=f(a),type=k,dur=f(b-a),gain=g))
on(0,'sk_ignite',-3); bed(0,60,'sk_jet',-3); bed(60,104,'sk_jet',-3); bed(104,240,'sk_jet',-5); on(11,'w_yell',-7); bed(14,240,'hx_wind',-8); on(26,'whoosh_air',3); on(44,'whoosh_air',-4)
on(74,'riser',-12); on(84,'whoosh_air',4); on(101,'whoosh_quick',3); on(112,'boom',-3); on(112,'bell_pop',-7); on(160,'whoosh_air',-12); on(186,'pop_soft',-8)
S.sort(key=lambda q:q['t'])
json.dump(S,open(os.path.dirname(os.path.abspath(__file__))+'/sounds.json','w'),indent=0); print(len(S),'sounds')
