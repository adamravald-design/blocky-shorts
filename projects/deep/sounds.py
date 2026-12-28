"""Every sound of "How Deep Can You Go?" on its picture (30 a second). python projects/deep/sounds.py -> sounds.json"""
import json, os
S=[]; f=lambda n:round(n/30,3)
def on(n,k,g=0): S.append(dict(t=f(n),type=k,gain=g))
def bed(a,b,k,g=0): S.append(dict(t=f(a),type=k,dur=f(b-a),gain=g))
bed(0,72,'hx_wind',-6); [on(q,'hx_step',2) for q in(1,10,19)]                      # his feet land at 5.5, 14.2 and 23
on(24,'whoosh_quick',2); on(26,'w_yell',-7); on(38,'whoosh_air',2); on(52,'whoosh_air',4); on(68,'whoosh_short',-2)
on(72,'dx_splash',6); on(72,'boom',1); on(76,'bubbles',-2)
bed(73,204,'dx_under',1); [on(q,'dx_stroke',-4) for q in(105,138,171)]; on(118,'bubbles',-9); on(126,'breath_out',-14); on(140,'bubbles',-6); on(116,'bell_pop',-9); on(166,'whoosh_air',-8); on(178,'bubbles',-8)
# the sign, the tower, the dark
bed(204,296,'dx_under',0); [on(q,'dx_stroke',-5) for q in(206,239,306)]; on(226,'bell_pop',-9); on(256,'whoosh_air',-7); on(262,'shing',-13); on(240,'bubbles',-9)
bed(296,424,'dx_under',-1); on(318,'bell_pop',-9); on(306,'whoosh_air',2); on(380,'whoosh_air',-10); on(346,'riser',-12); on(394,'boom',-3)
bed(424,527,'dx_under',-3); on(431,'bell_pop',-9); on(451,'dx_dark',1); on(484,'m_click',2); on(486,'m_click',-2); on(496,'breath',-9); bed(462,540,'lx_hum',-14)
# somebody next to him
bed(527,750,'dx_under',-3); on(530,'lx_hum',-8); [on(q,'dx_stroke',-5) for q in(536,558,580)]; on(562,'riser_fear',-11); on(594,'boom',1); on(620,'dx_whale',-3); on(706,'dx_whale',-8); on(700,'bell_pop',-9); on(727,'pop_soft',-8); on(660,'bubbles',-9)
# the ship and the mountain
bed(750,840,'dx_under',-3); on(772,'bell_pop',-9); on(762,'rope_creak',-8); on(786,'rumble',-6); on(806,'boom',3); on(812,'creak',-8)
bed(840,980,'dx_under',-2); on(842,'whoosh_air',2); on(870,'riser',-12); on(852,'rumble',-8); on(917,'bell_pop',-5); on(930,'pop',-7)
# the bottom and the bag
bed(980,1243,'dx_under',-4); on(984,'bubbles',-9); on(1044,'bell_pop',-9); on(1044,'thud',2); on(1045,'sand',-4); on(1100,'lx_hum',-9); on(1150,'riser_burst',-14) if False else None; on(1150,'pillow',-4); on(1163,'w_yell',-6); on(1163,'whoosh_quick',0); on(1181,'hx_paper',-5); on(1230,'pop_soft',-8)
bed(1243,1288,'dx_under',-7); on(1243,'camera_shutter',0); on(1262,'hx_paper',-9)
# all the way back up
bed(1288,1318,'dx_under',2); on(1288,'whoosh_air',3); on(1296,'bubbles',-3); on(1306,'whoosh_air',5); on(1318,'dx_splash',7); on(1324,'whoosh_quick',2); on(1335,'thud',0); bed(1316,1359,'hx_wind',-6); on(1346,'whoosh_short',0); on(1355,'pillow',-2); [on(q,'hx_step',1) for q in(1343,1351)]
S.sort(key=lambda q:q['t'])
json.dump(S,open(os.path.dirname(os.path.abspath(__file__))+'/sounds.json','w'),indent=0); print(len(S),'sounds')
