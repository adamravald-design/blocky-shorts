# A: inside, his palm on the pane, his face to us, the giant hand on the other side and the eyes above it
S=os.environ['LUMI']+'/'                                      # folder with the baked people (bake.cjs + pack.py): kside, kglass2
room(.7); windowframe(); frostpane(((-.35,3.9,1.0),),.36); actor(S+'kside',(.2,3.12,0),math.radians(104),touch=.05)
hand(mu.Matrix.Translation((-.15,-.62,-1.7)),-1,1.25,s=1.15).put('hand',.05)
sky(); aurora(); giant((-3.5,-17,-6),(-3.6,-10.5,6.8),(-3.3,-6.2,7.7),(1.8,5,4.8),[],1.0,mouth=.7,fur=40000)
lamp('AREA',(-9,-3.5,10),'#9fcaff',420,4,(-3,-6,7)); lamp('AREA',(4,-4,11),'#3dffb0',330,4,(-3,-6,7)); lamp('AREA',(6.5,8.5,8.5),'#ffffff',560,2.5,(.2,3,4.6)); lamp('AREA',(3.5,-4,9.5),'#9fcaff',220,2,(.7,-.6,5)); flakes(150,(-6,-7,0),(6,-1.5,10),.02)
camera((6.6,9.6,4.8),(-.75,.6,5.2),45,(.2,3,4.8),5)
