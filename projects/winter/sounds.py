"""Every sound of the winter opening on its picture (blender/scenes/winter_intro.py, 30 a second). python projects/winter/sounds.py -> sounds.json"""
import json, os
S=[]; f=lambda n:round(n/30,3)
def on(n,k,g=0): S.append(dict(t=f(n),type=k,gain=g))
def bed(a,b,k,g=0): S.append(dict(t=f(a),type=k,dur=f(b-a),gain=g))
bed(0,88,'hx_wind',-9); bed(88,131,'hx_wind',7); bed(131,240,'hx_wind',-3)
on(0,'whoosh_quick',2); on(7,'bubbles',-9); on(13,'whoosh_air',8)
on(41,'lx_hand',7); on(43,'lx_crack',1); on(50,'lx_drag',-4); on(56,'w_yell',-12); on(66,'m_breath',-2)
on(84,'whoosh_short',2); on(90,'lx_step',11); on(90,'boom',7); on(91,'thud',6); on(93,'crowd_panic',-1); on(97,'lx_freeze',7); on(108,'lx_crack2',-1); on(120,'lx_freeze',4)
on(134,'lx_tick',2); on(147,'whoosh_short',-8); on(154,'lx_tick',5); on(156,'lx_tap',-6); on(168,'lx_drag',-7); on(178,'m_breath',2); on(195,'whoosh_short',-6)
on(204,'lx_tap',7); on(206,'pillow',2); on(211,'lx_snow',-3); on(216,'pop_soft',-4)
json.dump(S,open(os.path.dirname(os.path.abspath(__file__))+'/sounds.json','w'),indent=0)
