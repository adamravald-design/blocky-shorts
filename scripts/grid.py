import sys; from PIL import Image
S=sys.argv[1]; out=sys.argv[2]; vs=sys.argv[3].split(","); fs=sys.argv[4].split(","); w=int(sys.argv[5]) if len(sys.argv)>5 else 400; h=w*16//9
s=Image.new("RGB",((w+6)*len(fs),(h+6)*len(vs)))
for r,v in enumerate(vs):
    for c,f in enumerate(fs):
        try: s.paste(Image.open(f"{S}/{v}/f{f}.jpg").resize((w,h),Image.LANCZOS),(c*(w+6),r*(h+6)))
        except FileNotFoundError: print("missing",v,f)
s.save(f"{S}/{out}",quality=90)
