"""Every sound of the bus film on its picture (30 a second). python projects/bus/sounds.py -> sounds.json"""
import json, os
S=[]; f=lambda n:round(n/30,3)
def on(n,k,g=0): S.append(dict(t=f(n),type=k,gain=g))
def bed(a,b,k,g=0): S.append(dict(t=f(a),type=k,dur=f(b-a),gain=g))
def step(n,g=0): on(n-9,'creak',-10+g); on(n,'lx_step',6+g); on(n,'thud',3+g)            # one heavy foot: the joint, the weight, the ground
bed(0,240,'hx_wind',-9); bed(0,240,'rumble',-14)                                          # the morning, the motor far up
on(3,'rope_creak',-4); on(12,'whoosh_short',-4); step(27,3); on(27,'boom',5); on(28,'lx_shatter',-7); on(29,'breath',-2)
step(50,-9); step(63,-7); on(52,'lx_tick',-2); on(60,'lx_tick',-4); on(66,'m_neck',-3); step(78,-6)
on(91,'whoosh_quick',2); step(100,5); on(100,'boom',7); on(101,'lx_shatter',-4); on(103,'breath',3); on(110,'pillow',-2)
step(113,-9); step(144,-6); step(156,0); step(168,-2); step(176,-3); step(184,0); step(190,-6); step(196,1); step(202,-5); step(206,-4); step(213,-7); step(219,-7)
on(214,'hiss',0); on(218,'lx_drag',-8)                                                    # the brakes let out their air
json.dump(S,open(os.path.dirname(os.path.abspath(__file__))+'/sounds.json','w'),indent=0); print(len(S),'sounds')
