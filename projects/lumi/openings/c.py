# C: the whole village, the giant bent over his house, its hand on the only bright window
S=os.environ['LUMI']+'/'                                      # folder with the baked people (bake.cjs + pack.py): kside, kglass2
village(); homefront(); windowframe(); frostpane(((-1.7,4.3,1.0),(-.3,4.7,1.7)),.35); actor(S+'kglass2',(-.3,1.7,0),touch=.05)
b=B(); b.box((0,7.6,5),(13,.4,11),PLANK); b.box((0,4,-.1),(13,8,.3),FLOOR); place(b.obj('in'),(0,0,0)); lamp('POINT',(1,4.5,7.5),'#ffb060',1500,.5); lamp('AREA',(-1.0,.9,7.8),'#ffe2c0',120,1.2,(0,1.8,4.8))
WR=mu.Matrix.Translation((1.5,-.75,.6))@mu.Matrix.Rotation(.12,4,'Y'); WL=mu.Matrix.Translation((12.4,-7.5,8.6))@mu.Matrix.Rotation(math.pi-.12,4,'Y')
giant((11.5,-2.5,0),(10,-5,16.5),(6.4,-9.6,16.6),(-6,-19,7.5),[(WR,-1,1.1,(8.4,-9.5,6.4),.86),(WL,1,.8,(14.4,-6.5,11.5),.86)],1.12,mouth=.6,fur=60000)
q=SB(); R.seed(9); [q.blob((R.uniform(-13,14),R.uniform(-22,-9),-.25),(R.uniform(1.2,3),R.uniform(1,2),R.uniform(.35,.8)),SNOW,3,.3,1.2) for _ in range(22)]; q.put('drifts',.12)
sky(); aurora(); lamp('SUN',(-60,-40,70),'#8fb0ff',1.1,1.5,(0,0,0)); lamp('AREA',(-10,-26,22),'#a9ccff',3800,8,(5,-6,14)); lamp('AREA',(24,4,26),'#3dffb0',5000,8,(9,-4,14)); lamp('POINT',(-.5,-3.2,4.5),'#ff9d48',130,.8); flakes(700,(-14,-26,0),(16,10,28),.035); air((-160,-45,-2),(160,200,45),.0012)
camera((-8,-35,3.4),(3.9,0,11.6),49)
