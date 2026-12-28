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
# ---- the door, the empty driver's seat, the chase
bed(240,258,'hx_wind',-9); bed(240,330,'rumble',-13); on(238,'hiss',-2); on(240,'hx_door',2); on(247,'creak',-8); on(249,'whoosh_air',-8)
bed(258,288,'rumble',-6); on(258,'transition',-9); on(263,'rope_creak',1); on(270,'lx_drag',-10); on(276,'rope_creak',2); on(284,'click',-4)
bed(288,330,'hx_wind',-8); on(289,'whoosh_quick',1); [on(q,'hx_step',-3) for q in range(292,366,7)]; on(294,'breath',-1); on(310,'breath',-1)
step(308,0); step(313,1); step(316,-3); step(321,1); step(325,0); step(329,-2); on(321,'boom',2)
# ---- the road just ended, the valley
bed(330,503,'hx_wind',-5); on(332,'whoosh_short',-3); on(345,'lx_drag',2); on(348,'pillow',-2); on(354,'breath',4); on(358,'lx_crack2',-4); on(371,'whoosh_air',4); [on(q,'lx_tick',-3) for q in(362,369,377,388)]; on(392,'rumble',-4); on(404,'lx_shatter',-11); on(418,'gull',-16)
# ---- the legs came closer
[step(q,-10) for q in(436,443,449)]; [step(q,g) for q,g in((455,-3),(461,-8),(467,-12),(472,-3),(479,-4),(485,-9),(490,0),(497,2),(503,1),(510,-1))]; on(472,'boom',1); on(487,'boom',-1); on(490,'whoosh_quick',0); on(495,'breath',4)
# ---- it bent down, and it honked, really softly
bed(503,549,'hx_wind',-9); [step(q,-14) for q in(518,524,526,530)]; on(512,'creak',2); on(520,'lx_drag',-9); on(531,'hiss',-6); on(544,'bus_toot',-10)
bed(549,610,'hx_wind',-13); on(558,'breath_out',-5); on(574,'lx_tap',-8); on(593,'bus_toot',-9)
# ---- the windows, his class
bed(607,646,'hx_wind',-12); on(609,'creak',-6); on(612,'whoosh_air',-2); on(626,'pop_soft',-2); on(630,'pop_soft',-3); on(634,'pop_soft',-3)
on(647,'crowd_cheer',-7); bed(646,703,'hx_wind',-16); [on(q,'pop_b',-8) for q in(652,659,667)]; on(676,'w_meet',-9); on(686,'lx_giggle',-4)
# ---- one seat, his name
bed(703,776,'rumble',-19); on(703,'whoosh_short',-5); on(706,'w_crowd',-13); on(718,'lx_giggle',-9); on(728,'whoosh_air',-7); on(750,'bell_pop',-4); on(764,'pillow',-6)
# ---- never late
bed(776,806,'hx_wind',-9); on(776,'whoosh_air',0); [step(q,-9) for q in(780,785,794,799)]
# ---- it came back for me
bed(806,830,'rumble',-18); on(808,'crowd_cheer',-6); on(812,'whoosh_short',-7); on(818,'lx_giggle',-7)
# ---- the next stop: straight into the first picture again
bed(830,850,'hx_wind',-9); bed(830,850,'rumble',-14); on(832,'rope_creak',-4); on(842,'lx_tick',-5)
S.sort(key=lambda q:q['t'])
json.dump(S,open(os.path.dirname(os.path.abspath(__file__))+'/sounds.json','w'),indent=0); print(len(S),'sounds')
