# B: from outside, his face between two giant fingers
S=os.environ['LUMI']+'/'                                      # folder with the baked people (bake.cjs + pack.py): kside, kglass2
room(1.3); windowframe(); frostpane(((-1.5,4.2,.8),(0.05,5.0,1.15)),.5); actor(S+'kglass2',(0.1,1.8,0),touch=.05); lamp('POINT',(3.5,13,7),'#ffb060',900,.6); lamp('POINT',(-5,14,4),'#ffa050',500,.6)
hand(mu.Matrix.Translation((-.02,-.60,-1.25))@mu.Matrix.Rotation(.03,4,'Y'),1,1.45,s=1.22).put('hand',.05)
sky(); lamp('AREA',(-6,-9,10),'#a9ccff',560,4,(0,0,4)); lamp('AREA',(8,-5,9),'#4dffc0',150,4,(0,0,5)); lamp('AREA',(-1.0,.9,7.8),'#ffe2c0',85,1.2,(0,1.8,4.8)); lamp('POINT',(0,6,6),'#ffb070',420,.6); flakes(120,(-5,-4,0),(5,-1.2,10),.02)
homefront(); camera((.3,-9.4,5.0),(-.1,0,4.95),42,(0,1.3,4.9),4)
