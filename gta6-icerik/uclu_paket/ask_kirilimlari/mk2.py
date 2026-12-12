import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
S='/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/'
A=lambda s: ImageFont.truetype(S+'fonts/Anton-Regular.ttf',s); W,H=1080,1920
def pop(im,b=1.08,c=1.25,s=1.35,sh=1.8):
    im=ImageEnhance.Brightness(im).enhance(b); im=ImageEnhance.Contrast(im).enhance(c)
    im=ImageEnhance.Color(im).enhance(s); return ImageEnhance.Sharpness(im).enhance(sh)
src=Image.open(S+'ask/kapak/f.png').convert('RGB'); CX,CY,CW,CH=760,180,1000,760; cr=src.crop((CX,CY,CX+CW,CY+CH))
bg=ImageOps.fit(cr,(W,H)).filter(ImageFilter.GaussianBlur(35)); bg=Image.blend(bg,Image.new('RGB',(W,H),(25,8,10)),0.65)
mh=int(CH*W/CW); main=pop(cr).resize((W,mh),Image.LANCZOS); MY=640
bg.paste(main,(0,MY)); bg=bg.convert('RGBA')
g=Image.new('L',(1,H))
for y in range(H):
    v=255 if y<MY else max(0,255-(y-MY)*4) if y<MY+64 else (0 if y<MY+mh-120 else min(255,int((y-(MY+mh-120))*2.2)))
    g.putpixel((0,y),v)
ov=Image.new('RGBA',(W,H),(25,8,10,255)); ov.putalpha(g.resize((W,H))); bg.alpha_composite(ov)
d=ImageDraw.Draw(bg); tw=lambda s,f: d.textbbox((0,0),s,font=f)[2]
def ct(y,s,f,fill,st=7): d.text(((W-tw(s,f))//2,y),s,font=f,fill=fill,stroke_width=st,stroke_fill=(0,0,0))
ct(175,"LUCİA SENİ",A(118),(255,255,255)); ct(305,"TERK EDEBİLİR!",A(120),(255,220,40),8)
f=A(104); s="KIRIK KALP"; w=tw(s,f)
b=Image.new('RGBA',(w+90,180),(0,0,0,0)); bd=ImageDraw.Draw(b)
bd.rounded_rectangle([0,12,w+89,170],24,fill=(230,25,35),outline=(255,255,255),width=8); bd.text((45,8),s,font=f,fill=(255,255,255),stroke_width=5,stroke_fill=(90,0,0))
b=b.rotate(-4,expand=True,resample=Image.BICUBIC); bg.alpha_composite(b,((W-b.width)//2,455))
# in-game relationship list inset
hp=Image.open(S+'ask/icon/help.png').convert('RGB').crop((800,276,1032,384)); K=3.2
t=pop(hp,1.05,1.2,1.2,1.5).resize((int(232*K),int(108*K)),Image.LANCZOS)
card=Image.new('RGBA',(t.width+24,t.height+24),(255,255,255,255)); card.paste(t,(12,12))
cd=ImageDraw.Draw(card); ix,iy=(815-800)*K+12,(368-276)*K+12
cd.ellipse([ix-42,iy-40,ix+42,iy+40],outline=(235,25,35),width=8)
card=card.rotate(-3,expand=True,resample=Image.BICUBIC)
sh=Image.new('RGBA',card.size,(0,0,0,0)); sh.putalpha(card.split()[3].point(lambda v:int(v*0.7))); sh=sh.filter(ImageFilter.GaussianBlur(16))
px,py=W-card.width-20,1330; bg.alpha_composite(sh,(px+14,py+18)); bg.alpha_composite(card,(px,py))
d=ImageDraw.Draw(bg); f=A(54); s="OYUNDAKİ KIRIK KALP!"; w=tw(s,f)
d.rounded_rectangle([px+30,py-44,px+70+w,py+40],18,fill=(255,215,30),outline=(0,0,0),width=5); d.text((px+50,py-40),s,font=f,fill=(0,0,0))
# big upscaled game icon next to Lucia
ico=Image.open(S+'ask/icon/help.png').convert('RGBA').crop((805,358,826,379)).resize((210,210),Image.LANCZOS)
ico=pop(ico.convert('RGB'),1.1,1.3,1.4,1.0).convert('RGBA')
m=Image.new('L',(210,210),0); ImageDraw.Draw(m).ellipse([0,0,209,209],fill=255)
ring=Image.new('RGBA',(250,250),(0,0,0,0)); rd=ImageDraw.Draw(ring); rd.ellipse([0,0,249,249],fill=(255,255,255,255)); rd.ellipse([8,8,241,241],fill=(235,25,35,255))
ring.paste(ico,(20,20),m); bg.alpha_composite(ring,(40,990))
d=ImageDraw.Draw(bg); f=A(80); s2="AŞK METRESİ"; w=tw(s2,f); yb=1755
d.rounded_rectangle([(W-w)//2-45,yb,(W+w)//2+45,yb+124],34,fill=(255,215,30),outline=(0,0,0),width=6); d.text(((W-w)//2,yb+10),s2,font=f,fill=(15,5,5))
lg=Image.open(S+'gta6/artozlab_logo.png'); lg=lg.resize((185,round(lg.height*185/lg.width)),Image.LANCZOS); bg.alpha_composite(lg,((W-185)//2,20))
bg.convert('RGB').save(S+'ask/kapak/kapak.jpg',quality=93)
