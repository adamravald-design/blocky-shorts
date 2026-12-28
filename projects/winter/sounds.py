"""Every sound of the winter film on its picture (30 a second). python projects/winter/sounds.py -> sounds.json"""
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
# ---- the rest of the film (winter_town.py, winter_road.py, winter_house.py); one sound for each thing that happens, long layers softly under it
def steps(a,b,n=15,g=-7,k='hx_step'): [on(q,k,g+(-1.5 if i%2 else 0)) for i,q in enumerate(range(a,b,n))]
# the rules
bed(240,344,'hx_wind',-8); on(240,'crowd_panic',-12); on(262,'whoosh_short',-6); on(302,'whoosh_quick',-2)
[on(q,'thud',1+i) for i,q in enumerate((314,320,326))]; [on(q,'creak',-9) for q in(316,328)]
bed(344,454,'hx_wind',-5); on(345,'m_breath',0); on(352,'lx_drag',-4); on(366,'lx_freeze',0); on(378,'m_neck',3); on(392,'pop_soft',-6); on(394,'lx_tick',3); on(405,'m_breath',2); on(425,'crackle',0); on(437,'hiss',-5); on(440,'riser_fear',-10)
bed(454,557,'hx_wind',-10); on(456,'whoosh_short',-6); on(478,'lx_tap',0); on(480,'lx_freeze',5); on(488,'lx_crack',2); on(498,'lx_crack2',-3); [on(q,'pillow',-1+(i%2)) for i,q in enumerate((512,518,524,530,536,542))]; on(548,'lx_tick',-2)
# Grandpa
bed(557,825,'hx_wind',-9); on(558,'transition',-3); on(574,'lx_drag',-5); on(584,'lx_hand',3); on(588,'boom',0); [on(q,'click',-3) for q in range(560,674,8)]; on(606,'w_crowd2',0); on(622,'w_crowd2',-3); on(618,'sniff',-3); on(634,'pop_soft',-8)
on(676,'rope_creak',-7); on(684,'m_breath',2); on(700,'lx_hum2',-8); on(764,'lx_tick',1); on(772,'m_neck',0); on(790,'whoosh_air',1); on(798,'hx_sled',-4); on(806,'riser',-9); on(812,'pillow',0)
bed(825,1004,'hx_wind',-13); on(848,'pop',-3); on(856,'lx_drag',-13); on(866,'pillow',-5); on(884,'sniff',0); on(890,'w_plip',-5); on(897,'rope_creak',-2); on(908,'rope_creak',-3); on(920,'snap',-4); on(944,'click',2); on(950,'rope_creak',-5); on(952,'whoosh_short',-6); on(958,'crackle',-3); steps(968,1004)
# the storm
bed(1004,1107,'hx_wind',2); steps(1004,1068,15,-3); on(1040,'whoosh_air',2); on(1047,'thunder',-6); on(1050,'m_step',2); on(1066,'m_step2',2)
on(1070,'rope_creak',2); on(1077,'snap',7); on(1078,'lx_crack',7); on(1080,'creak',4); on(1099,'boom',7); on(1100,'lx_shatter',0); on(1084,'lx_run',-3)
bed(1107,1203,'hx_wind',-1); [on(q,'splash',-6) for q in(1108,1114,1120)]; on(1112,'lx_freeze',7); on(1126,'lx_crack2',2); [on(q,'lx_tick',0) for q in(1118,1130,1138,1146)]; on(1150,'lx_freeze',2); on(1134,'breath',-5)
on(1183,'lx_tap',-5); on(1194,'riser',-13); bed(1203,1335,'hx_wind',-6); on(1208,'whoosh_air',-10); on(1250,'lx_hum2',-9); on(1268,'whoosh_air',-3); on(1290,'m_breath',2); on(1300,'riser_fear',-6)
steps(1310,1334,12,-3); on(1323,'m_step',3); on(1335,'boom',8); on(1336,'m_step',5); bed(1340,1476,'hx_wind',-12); on(1350,'breath',-3); on(1374,'lx_drag',3); on(1384,'creak',1); on(1398,'rope_creak',0); on(1406,'m_neck',4); on(1428,'m_breath',5); on(1444,'riser_fear',-4); on(1452,'m_jaw',3)
on(1480,'whoosh_air',5); on(1488,'crackle',2); on(1496,'hiss',-3)
# the dark
bed(1500,1604,'hx_wind',-19); on(1508,'breath',0); on(1530,'teeth',2); on(1556,'breath_out',-3); on(1574,'rumble',5); on(1594,'rumble',6); bed(1604,1720,'rumble',-6); [on(q,'lx_tick',-5) for q in range(1580,1720,14)]
on(1636,'riser',-5); on(1673,'boom',5); on(1674,'hx_sled',-3); bed(1720,1952,'hx_wind',-13); [on(q,'teeth',-1) for q in(1722,1746,1770)]; on(1732,'lx_hum2',-7); on(1780,'m_breath',-4); on(1786,'sniff',2); on(1797,'lx_tick',2); on(1822,'w_plip',2)
[(on(q,'snap',6),on(q,'chop',2),on(q+12,'thud',-4)) for q in (1840,1846,1854)]; on(1884,'breath',-7); on(1912,'pillow',-9)
bed(1952,2020,'hx_wind',-7); on(1955,'whoosh_short',-9); on(1966,'pillow',0); on(1970,'fire',-6); on(1984,'bell_pop',-7); on(2019,'whoosh_quick',0); on(2021,'lx_tick',-5); on(2034,'lx_hum',-11); on(2082,'lx_crack2',-6); on(2088,'bell_pop',-3); on(2124,'pop_soft',-9); on(2136,'lx_hum',-9)
# the house
bed(2161,2274,'hx_wind',-20); steps(2161,2250,15,-9); on(2164,'whoosh_air',-7); [on(q,'pop_b',-4) for q in(2221,2227,2233,2239,2246)]; on(2250,'bell_pop',-4)
on(2274,'whoosh_quick',-4); on(2276,'crowd_cheer',-9); bed(2274,2496,'fire',2); on(2300,'w_crowd',-7); [on(q,'click',3) for q in(2320,2323,2326)]; on(2324,'clang',-16); on(2333,'whoosh_short',-8); [on(q,'click',-3) for q in range(2340,2412,8)]; on(2388,'hx_purr',-18)
on(2412,'hx_door',-3); bed(2412,2465,'hx_wind',-12); on(2448,'sniff',1); on(2468,'click',0); bed(2496,2555,'fire',-3); on(2499,'lx_drag',-5); on(2504,'rope_creak',-8); on(2526,'w_plip',0); on(2536,'lx_hum2',-10); on(2540,'w_plip',-1)
bed(2555,2650,'hx_wind',-3); on(2556,'lx_hum2',-4); [on(q,'splash',-8) for q in(2576,2590,2604)]; [on(q,'pillow',0) for q in(2583,2597,2611)]; on(2586,'whoosh_air',2); on(2618,'pillow',-3); bed(2650,2718,'hx_wind',-14); on(2652,'pop_soft',-5); on(2664,'lx_drag',-10); on(2671,'pillow',0); on(2684,'pop',1); [on(q,'pillow',-3) for q in(2686,2688,2690,2693)]; on(2688,'whoosh_air',2); on(2692,'crowd_cheer',-6)
# home
bed(2718,2771,'hx_wind',-17); on(2718,'whoosh_air',0); on(2735,'lx_tick',-4); on(2748,'whoosh_air',-2); on(2771,'crowd_cheer',-7); steps(2771,2820,15,-8); on(2787,'crowd_cheer',-3); bed(2820,3190,'hx_wind',-21)
on(2832,'lx_crack2',2); on(2836,'lx_shatter',4); on(2839,'sizzle',2); on(2848,'pop_b',-2); on(2852,'breath_out',-2); on(2876,'whoosh_short',-7); on(2885,'whoosh_quick',-6); on(2887,'pillow',-2)
on(2912,'m_step',-3); on(2920,'lx_drag',-9); on(2930,'crowd_cheer',-6); on(2938,'lx_giggle',-3); on(2973,'rope_creak',-6); on(2979,'whoosh_air',1); on(2990,'pillow',2); on(2994,'w_meet',-9); on(3008,'lx_giggle',-9)
on(3030,'creak',-7); on(3051,'pop_soft',0); on(3052,'pillow',2); on(3056,'lx_giggle',-2); on(3064,'bell_pop',-7); steps(3083,3150,15,-9); on(3096,'crowd_cheer',-4); on(3110,'whoosh_air',-4); on(3130,'crowd_cheer',-9); on(3150,'lx_hum',-12)
S.sort(key=lambda q:q['t']); print(len(S),'sounds')
json.dump(S,open(os.path.dirname(os.path.abspath(__file__))+'/sounds.json','w'),indent=0)
