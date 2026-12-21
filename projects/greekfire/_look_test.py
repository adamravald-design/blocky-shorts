"""builds props files for the look test from greekfire/final.json: now | dusk (brighter evening) | day, the last two painted + inked"""
import json, copy, sys
OUT="/tmp/claude-0/s/180805285172/scratchpad/look"
base=json.load(open("/home/user/blocky-shorts/projects/greekfire/final.json")); base["scale"]=1
import math
sys.path.insert(0,"/tmp/claude-0/s/180805285172/scratchpad/look")
DUSK={"sky":{"top":"#4a5fb4","horizon":"#ffa468","gradientHeight":0.5,"haze":"#ffc294","hazeHeight":0.05,"cloudLight":"#ffe6cc","cloudDark":"#d08a90","cloudCover":0.25,"cloudScale":1.3,"cloudSeed":31,"cumulus":0.45,"sunFrom":[0.6,0.35,0.7]},
 "fog":{"color":"#dca48c","density":0.0013},
 "lights":{"hemi":{"sky":"#e4e0ff","ground":"#a88a7c","intensity":0.8},"key":{"color":"#ffdcb4","intensity":2.5,"from":[0.6,0.5,0.7],"shadow":True}},
 "env":{"intensity":1.1,"ground":"#8a6a5c","sun":{"color":"#ffb870","gain":7}},"bevel":True,
 "post":{"toneMapping":"none","exposure":1,"bloom":{"strength":0.22,"radius":0.6,"threshold":0.95},"ao":{"radius":2.2,"intensity":1},
 "grade":{"saturation":1.04,"contrast":1.03,"lift":[0,0,0.01],"gain":[1.02,1,1],"gamma":1.0,"vignette":0.12}}}
DAY={"sky":{"top":"#3f7fd0","horizon":"#a9d0f0","gradientHeight":0.55,"haze":"#d8eaf6","hazeHeight":0.03,"cloudLight":"#ffffff","cloudDark":"#b4c2d8","cloudCover":0.2,"cloudScale":1.2,"cloudSeed":31,"cumulus":0.5,"sunFrom":[0.6,0.6,0.6]},
 "fog":{"color":"#bcd8ec","density":0.0010},
 "lights":{"hemi":{"sky":"#eaf2ff","ground":"#b8a490","intensity":0.75},"key":{"color":"#ffeccc","intensity":2.6,"from":[0.6,0.8,0.6],"shadow":True}},
 "env":{"intensity":1.1,"ground":"#94806a","sun":{"color":"#fff0d0","gain":7}},"bevel":True,
 "post":{"toneMapping":"none","exposure":1,"bloom":{"strength":0.18,"radius":0.6,"threshold":0.97},"ao":{"radius":2.2,"intensity":1},
 "grade":{"saturation":1.12,"contrast":1.05,"lift":[0,0,0],"gain":[1,1,1],"gamma":1.0,"vignette":0.1}}}
WATER={"dusk":{"deep":"#1c4a7e","light":"#2f78ac","line":"#ffdcb8","lineAmount":0.14,"glint":"#ffd0a0"},"day":{"deep":"#0f5488","light":"#1f86b4","line":"#e8fbff","lineAmount":0.14,"glint":"#ffffff"}}
RECOLOR={"#4a3022":"#8a5c3a","#6a4a30":"#c8a070","#e8dcc0":"#f4ead2","#a8302a":"#c0241c","#2a4a7a":"#1f4a8c","#c89850":"#e0a040","#8a6a48":"#b0824e"}
def P(shape,pos,size,color,**kw): return dict(shape=shape,pos=[round(x,3) for x in pos],size=size,color=color,**kw)
WOOD={"kind":"wood","tile":0.9}; GOLD="#ffc860"; NAVY="#1c2f5a"; RED="#c0241c"
def crate(x,z,s=1.3,y=0,ry=0):
    o=[P("box",[x,y+s/2,z],[s,s,s],"#b88850",rotY=ry,tex=WOOD)]
    for h in (0.09,s-0.09): o.append(P("box",[x,y+h,z],[s+0.1,0.18,s+0.1],"#7a5230",rotY=ry))
    return o
def barrel(x,z,h=1.7,r=0.62):
    o=[P("cyl",[x,h/2,z],[r,h,r],"#c08a54",tex=WOOD,segments=18)]
    for y in (0.22,h/2,h-0.22): o.append(P("cyl",[x,y,z],[r+0.05,0.12,r+0.05],GOLD,metal=1,rough=0.3,segments=18))
    return o
def coil(x,z,r=0.75):
    o=[]
    for k in range(3):
        for a in range(14):
            t=a/14*2*math.pi; o.append(P("cyl",[x+math.cos(t)*(r-0.05*k),0.12+0.2*k,z+math.sin(t)*(r-0.05*k)],[0.11,0.42,0.11],"#d8b880",rotX=90,rotY=0,rotZ=math.degrees(t),segments=8))
    return o
def spearrack(x,z):
    o=[P("box",[x,1.3,z],[0.16,0.16,3.0],"#7a5230"),P("box",[x,0.6,z],[0.16,0.16,3.0],"#7a5230")]
    for k in range(5):
        zz=z-1.2+k*0.6; o+=[P("cyl",[x-0.12,2.4,zz],[0.06,4.8,0.06],"#c89a60"),P("cyl",[x-0.12,5.05,zz],[0,0.6,0.15],"#dfe6ee",metal=1,rough=0.25)]
    return o
def banner(x,z,h=7.5,color=RED):   # gold pole, swallow-tailed banner with a gold cross
    o=[P("cyl",[x,h/2,z],[0.13,h,0.13],NAVY),P("ball",[x,h+0.2,z],[0.3,0.3,0.3],GOLD,metal=1,rough=0.25)]
    for y in (0.4,2.0,h-0.4): o.append(P("cyl",[x,y,z],[0.2,0.18,0.2],GOLD,metal=1,rough=0.25))
    for k in range(6):
        dz=0.12*math.sin(k*1.1); o.append(P("box",[x+0.32+k*0.42,h-1.5,z+dz],[0.46,2.0-(0.0 if k<4 else 0.35*(k-3)),0.07],color,tex={"kind":"fabric","tile":2}))
    o+=[P("box",[x+1.1,h-1.5,z+0.17],[0.18,1.3,0.06],GOLD,metal=1,rough=0.3),P("box",[x+1.1,h-1.35,z+0.17],[0.9,0.18,0.06],GOLD,metal=1,rough=0.3)]
    return o
def trim():   # gold bead along both rails, carved posts
    o=[]
    for sx in (-1,1):
        o.append(P("box",[sx*5.88,1.14,-4],[0.42,0.12,26],GOLD,metal=1,rough=0.28)); o.append(P("box",[sx*5.7,0.35,-4],[0.1,0.16,26],GOLD,metal=1,rough=0.28))
        for k in range(8):
            z=-16.5+k*3.6; o+=[P("box",[sx*5.88,1.35,z],[0.5,0.55,0.5],NAVY),P("ball",[sx*5.88,1.8,z],[0.26,0.26,0.26],GOLD,metal=1,rough=0.25)]
    return o
DECK=lambda right=True: trim()+banner(-5.0,-17.0)+(banner(4.6,-17.6,7.0,NAVY) if right else [])+crate(-4.6,-13.4)+crate(-4.4,-13.3,0.9,1.3,20)+barrel(4.6,-12.4)+barrel(3.4,-12.9,1.5,0.55)+coil(-3.3,-11.3)+crate(-4.7,-3.2,1.4,0,8)+barrel(-4.8,-5.0)+barrel(4.7,-2.6)
def make(name,look):
    f=copy.deepcopy(base)
    for s in f["shots"]["shots"]:
        if look:
            s["lookOverrides"]=copy.deepcopy(look)
            s["vfx"].append({"type":"props","items":DECK(s["id"] not in ("04_pump","05_spray"))})
            for v in s["vfx"]:
                for i in v.get("items",[]) if v["type"]=="props" else []: i["color"]=RECOLOR.get(i["color"],i["color"])
                if v["type"]=="water": v.update(WATER[name])
                if v["type"]=="landscape": v["night"]=name!="day"
        if name!="now" and s["id"]=="13_outro":
            s["actors"][0].update(pos=[2.0,-8.6],yaw=12,faces=[{"f":0,"v":"neutralTalk"},{"f":30,"v":"smug"}],clips=[{"clip":"shrugOut","at":20}])
            s["actors"][1].update(pos=[4.4,-15.6],yaw=200); s["actors"][2].update(pos=[-2.6,-15.4],yaw=165)
            s["camera"]={"fov":62,"keys":[{"f":0,"pos":[3.6,4.6,0.6],"target":[1.6,3.6,-12]},{"f":80,"pos":[5.6,8.4,4.6],"target":[1.4,2.4,-20],"ease":"easeInOutSine"}],"dof":{"aperture":0.004,"maxblur":0.004}}
    json.dump(f,open(f"{OUT}/{name}.json","w"))
make("now",None); make("dusk",DUSK); make("day",DAY)
n=0
for s in base["shots"]["shots"]: print(s["id"],n,n+s["frames"]-1); n+=s["frames"]
