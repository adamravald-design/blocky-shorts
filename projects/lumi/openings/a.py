# A: inside, his palm on the pane, his face to us, the giant hand on the other side and the eyes above it
S=os.environ['LUMI']+'/'                                      # folder with the baked people (bake.cjs + pack.py): kside, kglass2
room(.45); windowframe(); frostpane(((-.35,3.9,1.0),),.27); actor(S+'kside',(.2,3.12,0),math.radians(104),touch=.05)
hand(mu.Matrix.Translation((-.15,-.50,-.75)),-1,1.35,s=.70).put('hand',.05)
sky(); aurora(); giant((-4,-13,-9),(-3.7,-7.0,3.9),(-3.05,-3.7,7.05),(2.6,4,5.0),[],.60,mouth=.75,fur=30000,roll=.12)
lamp('AREA',(-9,-3.5,10),'#9fcaff',330,4,(-3,-6,7)); lamp('AREA',(4,-4,11),'#3dffb0',240,4,(-3,-6,7)); lamp('AREA',(6.5,8.5,8.5),'#ffffff',400,2.5,(.2,3,4.6)); lamp('AREA',(3.5,-4,9.5),'#9fcaff',220,2,(.7,-.6,5)); flakes(150,(-6,-7,0),(6,-1.5,10),.02)
camera((6.6,9.6,4.8),(-.75,.6,5.2),45,(.2,3,4.8),5)
