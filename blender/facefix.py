# face_scream__ is cut off at the lower edge: seen from above its teeth smear under the chin. This draws the same scream with a closed mouth line and skin below: face_howl__ (and b, d, u). python facefix.py
from PIL import Image,ImageDraw
import os; d=os.path.dirname(os.path.abspath(__file__))+'/kits/winter/people/'; S=4
for v in('','b','d','u'):
    im=Image.open(d+'face_scream__%s.png'%v).convert('RGBA'); n=im.size[0]; k=n*S/500; a=im.resize((n*S,n*S),Image.LANCZOS); m=Image.new('L',a.size,0); q=ImageDraw.Draw(m); T,B_=307,468
    L=[(158-34*min(1,(y-T)/110)**.8,y) for y in range(T,430)]; Rr=[(342+34*min(1,(y-T)/110)**.8,y) for y in range(T,430)]; import math
    arc=[(250+126*math.cos(t*math.pi/40)**.7*1.0 if t<20 else 250-126*abs(math.cos(t*math.pi/40))**.7,430+(B_-430)*math.sin(t*math.pi/40)) for t in range(41)]
    q.polygon([(x*k,y*k) for x,y in Rr+arc+L[::-1]],fill=255)
    keep=a.crop((0,0,a.size[0],int(298*k))); o=Image.new('RGBA',a.size,(0,0,0,0)); low=a.copy(); lp=low.load; o.paste(keep,(0,0))
    ch=Image.new('RGBA',a.size,(0,0,0,0)); src=Image.open(d+'face_bigHappy__.png').convert('RGBA').resize(a.size,Image.LANCZOS); side=Image.new('L',a.size,0); sd=ImageDraw.Draw(side); sd.rectangle([0,int(298*k),int(146*k),int(420*k)],fill=255); sd.rectangle([int(354*k),int(298*k),a.size[0],int(420*k)],fill=255); o.paste(src,(0,0),side)      # the blush on the cheeks
    w=ImageDraw.Draw(o); o.paste((10,10,10,255),(0,0),m); tn=Image.new('L',a.size,0); ImageDraw.Draw(tn).ellipse([188*k,424*k,312*k,500*k],fill=255); inn=Image.new('L',a.size,0); ImageDraw.Draw(inn).rectangle([0,0,a.size[0],int(456*k)],fill=255); from PIL import ImageChops
    o.paste((232,138,160,255),(0,0),ImageChops.multiply(ImageChops.multiply(tn,m),inn)); [w.rectangle([x*k,321*k,(x+26.5)*k,350*k],fill=(255,255,255,255)) for x in(175,206,237,268,299)]
    o.resize((n,n),Image.LANCZOS).save(d+'face_howl__%s.png'%v)
