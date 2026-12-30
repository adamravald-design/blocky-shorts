# takes away logo-like curves on shoes, loose curls on Mo's forehead, and gives the slipping hoodie its sleeve back
import cv2,numpy as np
I={}
g=lambda n:I.setdefault(n,cv2.imread(f'j0/{n}.jpg'))
def shoe(n,P,k=13):
    im=g(n); m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)],255)
    f=cv2.GaussianBlur(cv2.morphologyEx(im,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))),(5,5),0); a=cv2.GaussianBlur(m,(3,3),0)[...,None]/255.
    I[n]=(im*(1-a)+f*a).round().astype(np.uint8)
def cell(P,x0,y0,k,X,Y): return [(x0+(a-X)/k,y0+(b-Y)/k) for a,b in P]
shoe('suit',cell([(800,110),(868,52),(942,112),(897,165),(885,215),(810,190),(780,150)],330,1030,3.533,640,0))
shoe('suit',[(100,1034),(151,1043),(168,1058),(172,1066),(150,1078),(120,1075),(100,1060)])
shoe('mk2',[(1657,1031),(1675,1018),(1697,1032),(1696,1040),(1672,1054),(1663,1052)])
shoe('mk2',cell([(800,535),(875,480),(940,535),(903,580),(895,615),(820,590),(790,560)],1800,1010,3.495,640,430))
shoe('work',cell([(1597,590),(1690,500),(1745,545),(1745,615),(1645,655),(1622,645)],1292,970,3.277,1280,430))
shoe('work',cell([(118,985),(205,922),(272,1000),(238,1060),(235,1085),(140,1040)],1490,970,3.18,0,860))
shoe('night',cell([(862,995),(930,920),(985,925),(972,985),(885,1032)],1370,960,2.84,640,860))
shoe('night',cell([(1078,1085),(1150,1010),(1183,1050),(1188,1075),(1108,1132)],1370,960,2.84,640,860))
shoe('night',cell([(1022,985),(1098,985),(1094,1008),(1022,1005)],1370,960,2.84,640,860),9)
shoe('lady',[(538,1029),(560,1012),(580,1022),(570,1036),(568,1052),(545,1047),(534,1038)])
def curl(n,R):
    im=g(n); G=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); m=np.zeros(G.shape,np.uint8)
    for x0,y0,x1,y1 in R:
        s=G[y0:y1,x0:x1]; t=np.percentile(s,80)*.80; m[y0:y1,x0:x1]|=(s<t).astype(np.uint8)*255
    I[n]=cv2.inpaint(im,cv2.dilate(m,np.ones((3,3),np.uint8)),4,cv2.INPAINT_TELEA)
curl('mo',[(1034,308,1054,342),(1058,332,1075,363),(1067,361,1083,389),(1069,398,1083,423),(1788,310,1808,346),(1812,342,1832,376),(1816,360,1840,394),(1823,401,1838,427),(395,143,404,158),(403,149,413,169),(409,160,417,181),(409,181,416,194)])
curl('crowdmo',[(983,391,995,414),(998,405,1011,438),(1007,432,1019,456),(1008,457,1016,481),(877,389,889,404)])
curl('bike',[(907,104,918,127),(919,98,933,119),(949,89,958,103),(897,124,909,143),(992,98,1003,116)])
# sleeve: skin outside the hoodie turned into the hoodie's green
im=g('mk2').astype(np.float32); m=np.zeros(im.shape[:2],np.uint8)
P=[(1645,234),(1660,238),(1673,250),(1675,342),(1668,372),(1640,360),(1600,355),(1596,330),(1600,290),(1615,258)]
cv2.fillPoly(m,[np.array(P,np.int32)],255); np.save('sl.npy',m)
L=im.mean(2,keepdims=True)/255.; sat=(im.max(2)-im.min(2)); m[(sat>45)]=0
gr=np.concatenate([L*.62*255*.95,L*1.45*255*.95,L*.10*255],2); gr=np.where(L>.72,im,gr)
a=cv2.GaussianBlur(m,(3,3),0)[...,None]/255.; I['mk2']=np.clip(im*(1-a)+gr*a,0,255).astype(np.uint8)
for n,x in I.items(): cv2.imwrite(f'j/{n}.jpg',x,[1,95])
C=[('suit',60,1000,530,1138),('mk2',1530,1000,1982,1110),('work',1292,950,1700,1110),('night',1340,940,1600,1120),('lady',470,970,720,1100),('mk2',1530,140,1860,460),('mo',800,230,1130,600),('mo',1550,230,1880,600),('crowdmo',720,250,1060,650),('mo',250,90,450,300),('bike',820,60,1080,340)]
W=np.full((1290,1920,3),70,np.uint8)
for i,(n,p,q,r,s) in enumerate(C):
    c=I[n][q:s,p:r]; k=min(478/c.shape[1],428/c.shape[0]); c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); y,x=i//4*430,i%4*480; W[y:y+c.shape[0],x:x+c.shape[1]]=c
cv2.imwrite('close4.png',W)
