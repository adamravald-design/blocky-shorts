"""Every sound of "40 People Couldn't Find Him" on its picture (30 a second). python projects/lost/sounds.py -> sounds.json"""
import json, os
S=[]; f=lambda n:round(n/30,3)
def on(n,k,g=0): S.append(dict(t=f(n),type=k,gain=g+4))
def bed(a,b,k,g=0): S.append(dict(t=f(a),type=k,dur=f(b-a),gain=g))
def steps(q,k,g,d=(0,-2,-1,-3)): [on(n,k,g+d[i%4]) for i,n in enumerate(q)]
# night: small feet, and something big behind them
bed(0,229,'ds_night',-2); bed(0,117,'dx_dark',-9); bed(0,117,'hx_wind',-14); steps(range(4,116,14),'lx_step',-13); on(1,'m_step',1); on(44,'m_step',-5); on(84,'m_step',-1); on(8,'m_breath',-1); on(50,'m_breath',-6); on(62,'riser',-9); on(88,'m_jaw',-4); on(90,'boom',1)
on(117,'whoosh_air',-5); on(141,'pop_soft',-11); on(163,'whoosh_air',-6); [on(n,'click',g) for n,g in((170,-6),(174,-8),(177,-10),(181,-11),(186,-13))]
# the helicopter, two mountain lions, and then only small prints
bed(224,286,'ds_heli',6); bed(286,360,'ds_heli',2); bed(229,360,'hx_wind',-13); on(229,'whoosh_air',-2); on(286,'whoosh_short',-3); on(288,'boom',-7); on(296,'m_breath',-10); on(326,'whoosh_air',-8); [on(n,'pop_soft',g) for n,g in((334,-9),(341,-11),(348,-13))]
# something else
bed(360,414,'ds_night',-4); bed(360,414,'dx_dark',-5); on(364,'rumble',-10); on(372,'m_breath',-6); on(397,'boom',2); on(403,'m_jaw',-4)
# it sleeps all day; then the sun goes down
bed(414,476,'ds_morning',-3); [on(n,'m_breath',g) for n,g in((417,-8),(452,-11))]; [on(n,'creak',-15) for n in(428,456)]; on(458,'whoosh_air',-5); bed(470,570,'ds_night',-2); bed(468,570,'dx_dark',-7); on(476,'click',-10); on(484,'boom',-4); on(485,'rumble',-10)
# it walks
bed(494,570,'hx_wind',-12); [on(n,'m_step',g) for n,g in((496,-1),(501,-6),(505,-3),(510,-7),(514,-2),(518,-7),(523,-3))]; on(500,'sand',-10); on(514,'sand',-11); on(506,'m_breath',-7); on(525,'whoosh_air',-7); [on(n,'m_step',-13) for n in(529,533,538,543)]; on(541,'riser',-14); on(558,'m_neck',-6); on(562,'boom',1)
# the boy under the tree
bed(570,626,'ds_night',-3); bed(570,626,'dx_dark',-7); steps((573,577,581),'lx_step',-12); on(593,'pillow',-5); on(594,'sand',-12); on(601,'m_breath',-6); [on(n,'m_step',g) for n,g in((599,-10),(606,-8),(613,-6))]; on(608,'riser_burst',-15); on(618,'m_jaw',-7)
# they search all night and find nothing
bed(626,698,'hx_wind',-7); bed(626,698,'ds_night',-5); on(626,'whoosh_air',-3); on(640,'whoosh_air',-7); on(664,'whoosh_short',-6); [on(n,'click',g) for n,g in((674,-9),(678,-10),(681,-8))]; on(684,'click',-3); on(685,'hiss',-15); on(688,'breath_out',-6)
# morning: over the trail to the ranch
bed(694,846,'ds_morning',1); bed(698,774,'hx_wind',-9); on(700,'whoosh_air',-4); on(722,'whoosh_air',-2); on(748,'whoosh_air',-4); on(760,'creak',-13); on(774,'whoosh_short',-6)
on(786,'pop_soft',-9); on(793,'whoosh_quick',-9); on(799,'clang',-10); on(801,'thud',-8); steps((810,817,825,832,840),'lx_step',-15)
# he wasn't alone
bed(846,912,'dx_dark',-7); bed(846,1116,'ds_morning',-2); on(846,'boom',-5); on(852,'m_step2',-9); on(864,'m_step2',-6); on(874,'m_breath',-8); on(890,'riser',-12)
on(913,'bell_pop',-1); bed(915,937,'ds_pant',-6); on(924,'pop_soft',-8)
on(936,'whoosh_short',-8); [on(n,'whoosh_quick',-13) for n in(981,986,991)]; on(1007,'pop_soft',-9); on(1033,'whoosh_quick',-9); on(1069,'pop',-10); bed(1064,1116,'ds_pant',-10); on(1095,'whoosh_quick',-7); on(1102,'bell_pop',-3)
# every night he walks the ranch
bed(1116,1243,'ds_night',-2); steps((1119,1124,1129,1134,1139,1144),'lx_step',-10); on(1116,'whoosh_air',-7); on(1161,'ds_bark',4); on(1172,'ds_bark',2); on(1168,'ds_yip',-6); on(1174,'ds_yip2',-7); on(1180,'ds_yip3',-9); bed(1178,1208,'lx_run',-10); on(1180,'sand',-10); on(1187,'sand',-12)
# that night
on(1210,'whoosh_air',-8); steps((1215,1219,1224),'lx_step',-12); bed(1220,1243,'ds_pant',-10); on(1230,'pillow',-5); on(1234,'pop_soft',-8); bed(1243,1354,'ds_morning',0); steps((1246,1252,1257,1263,1268,1274,1280),'lx_step',-13)
# cheese, steak, and back to work
on(1283,'whoosh_short',-9); on(1290,'hx_paper',-8); on(1299,'pop_soft',-8); on(1306,'pop_c',-8); on(1318,'whoosh_short',-9); on(1329,'snap',-5); on(1331,'m_claw',-14); [on(n,'teeth',-12) for n in(1341,1349)]; bed(1332,1354,'ds_pant',-13)
on(1356,'whoosh_air',-7); bed(1360,1436,'ds_night',-1); on(1367,'click',-9); steps((1391,1397,1404,1411),'lx_step',-11); on(1394,'woof',-6)
bed(1412,1436,'dx_dark',-9); bed(1412,1436,'hx_wind',-14); steps((1418,1425,1431),'lx_step',-10); on(1422,'m_step',-9)
S.sort(key=lambda q:q['t']); lib=os.path.dirname(os.path.abspath(__file__))+'/../../sfx/'; miss={q['type'] for q in S if not os.path.exists(lib+q['type']+'.wav')}; print('missing',miss)
json.dump(S,open(os.path.dirname(os.path.abspath(__file__))+'/sounds.json','w'),indent=0); print(len(S),'sounds')
