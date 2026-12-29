"""Every sound of "How High Is The Sky?" on its picture (30 a second). python projects/sky/sounds.py -> sounds.json"""
import json, os
S=[]; f=lambda n:round(n/30,3)
def on(n,k,g=0): S.append(dict(t=f(n),type=k,gain=g))
def bed(a,b,k,g=0): S.append(dict(t=f(a),type=k,dur=f(b-a),gain=g))
on(0,'sk_ignite',-3); bed(0,60,'sk_jet',-3); bed(60,104,'sk_jet',-3); bed(104,322,'sk_jet',-5); on(11,'w_yell',-7); bed(14,322,'hx_wind',-8); on(26,'whoosh_air',3); on(44,'whoosh_air',-4)
on(74,'riser',-12); on(84,'whoosh_air',4); on(101,'whoosh_quick',3); on(112,'boom',-3); on(112,'bell_pop',-7); on(160,'whoosh_air',-12); on(186,'pop_soft',-8)
# the highest mountain slides in, and somebody on the top
on(230,'whoosh_air',2); on(236,'rumble',-7); on(247,'bell_pop',-8); on(298,'boom',-6); on(298,'bell_pop',-7); on(280,'whoosh_air',-3); on(306,'whoosh_short',-4)
# alone above the clouds; big, slow wings come closer
bed(322,453,'hx_wind',-9); bed(322,453,'sk_jet',-11); [on(q,'whoosh_air',g) for q,g in((364,-9),(390,-4),(412,-3))]; on(399,'riser_fear',-14); on(424,'bell_pop',-8)
on(425,'boom',-2); on(439,'pop_soft',-10)
# the plane
bed(453,534,'hx_wind',-9); bed(453,534,'sk_jet',-13); bed(466,520,'launch',-9); on(476,'whoosh_air',5); on(483,'boom',0); on(484,'clang',-9); on(486,'rumble',-6); on(498,'whoosh_quick',-8)
# the spit that boils
bed(534,656,'hx_wind',-18); bed(534,656,'sk_jet',-14); on(539,'bell_pop',-7); on(566,'pop_soft',-6); bed(576,618,'bubbles',-8); bed(590,618,'sizzle',-14); on(620,'thud',-9)
# the man under the balloon
bed(656,738,'sk_jet',-16); bed(656,759,'lx_hum',-15); on(661,'bell_pop',-7); on(666,'rope_creak',-9); on(684,'rope_creak',-8); on(698,'whoosh_air',0); on(700,'riser',-16); on(724,'pillow',2); on(725,'whoosh_short',-3)
# one hundred kilometres: everything fades to nothing at all (759-836)
bed(738,750,'sk_jet',-18); on(740,'whoosh_air',-7); on(744,'bell_pop',-7); on(759,'boom',-4)
# from here on there is no air: only what he hears inside himself, and a dull knock through his feet
on(842,'bell_pop',-9); bed(840,908,'dx_dark',-10); on(846,'dx_whale',-15); on(908,'whoosh_short',-9); on(928,'pop_soft',-7)
bed(959,1064,'dx_dark',-7); on(985,'whoosh_air',-9); on(1004,'pop_soft',-12); on(1034,'pop_soft',-12); on(1046,'riser',-12); on(1064,'boom',-1); on(1064,'bell_pop',-8)
bed(1064,1386,'dx_dark',-13); on(1098,'thud',2); on(1099,'sand',-9); on(1112,'boom',-8); [on(q,'thud',-7) for q in(1133,1142,1149,1158,1166)]; [on(q,'sand',-15) for q in(1134,1143,1150,1159,1167)]
on(1176,'hx_paper',-12); on(1194,'pop_soft',-11); on(1210,'pop_soft',-11); on(1282,'hx_paper',-9); on(1282,'pop_soft',-10); on(1300,'whoosh_air',-8); on(1378,'hx_paper',-8); on(1378,'pop_soft',-9)
# and home
on(1386,'sk_ignite',-9); bed(1387,1404,'sk_jet',-7); on(1403,'whoosh_air',2); bed(1404,1416,'sk_jet',-4); bed(1404,1436,'hx_wind',-9); on(1405,'whoosh_air',5); on(1415,'thud',4); on(1416,'pillow',-3); [on(q,'pop',-8) for q in(1423,1426)]; on(1430,'sk_ignite',-4); bed(1431,1436,'sk_jet',-4)
S.sort(key=lambda q:q['t'])
json.dump(S,open(os.path.dirname(os.path.abspath(__file__))+'/sounds.json','w'),indent=0); print(len(S),'sounds')
