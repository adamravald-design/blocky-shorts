# C: the whole village, the giant bent over his house, its hand on the only bright window
S=os.environ['LUMI']+'/'                                      # folder with the baked people (bake.cjs + pack.py): kside, kglass2
village(); homefront(); windowframe(); frostpane(((-1.7,4.3,1.0),(-.3,4.7,1.7)),.35); actor(S+'kglass2',(-.3,1.7,0),touch=.05)
b=B(); b.box((0,7.6,5),(13,.4,11),PLANK); b.box((0,4,-.1),(13,8,.3),FLOOR); place(b.obj('in'),(0,0,0)); lamp('POINT',(1,4.5,7.5),'#ffb060',1500,.5); lamp('AREA',(-1.0,.9,7.8),'#ffe2c0',120,1.2,(0,1.8,4.8))
WR=mu.Matrix.Translation((2.0,-.62,1.5))@mu.Matrix.Rotation(.12,4,'Y'); WL=mu.Matrix.Translation((10.6,-7.6,5.6))@mu.Matrix.Rotation(math.pi-.12,4,'Y')
giant((9.3,-3.2,0),(8.2,-5.6,11.0),(5.6,-8.6,11.5),(-3.5,-20,5.5),[(WR,-1,1.15,(6.6,-8.2,4.4),.66),(WL,1,.8,(11.6,-6.6,7.8),.66)],.80,mouth=.8,fur=45000,roll=.12)
q=SB(); R.seed(9); [q.blob((R.uniform(-13,14),R.uniform(-22,-9),-.25),(R.uniform(1.2,3),R.uniform(1,2),R.uniform(.35,.8)),SNOW,3,.3,1.2) for _ in range(22)]; q.put('drifts',.12)
sky(); aurora(); lamp('SUN',(-60,-40,70),'#8fb0ff',.55,1.5,(0,0,0)); lamp('AREA',(-10,-26,22),'#a9ccff',2500,8,(5,-6,10)); lamp('AREA',(24,4,26),'#3dffb0',5000,8,(9,-4,14)); lamp('POINT',(-.5,-3.2,4.5),'#ff9d48',130,.8); flakes(700,(-14,-26,0),(16,10,28),.035); air((-160,-45,-2),(160,200,45),.0012)
sc.view_settings.exposure=0
camera((-6.5,-28,3.2),(4.3,0,8.9),50)
