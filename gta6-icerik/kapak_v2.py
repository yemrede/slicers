# Kapak şablonu (20 Ara kullanıcı kararı: profildeki McQueen/Falcı/Tofaş tarzı): Anton başlık (beyaz + sarı), eğik kırmızı kutu, daire+ok, alt sarı hap, logo üst ortada.
# Kullanım: python3 kapak_v2.py kapak.json  — {"src","crop":[x,y,w,h],"l1","l2","box","circle":[x0,y0,x1,y1] (kaynak koordinat),"arrow_from":[x,y],"arrow_side":bool,"pill","out"}
import sys, json, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
ROOT=__import__('os').path.dirname(__import__('os').path.abspath(__file__))
c=json.load(open(sys.argv[1]))
A=lambda s: ImageFont.truetype(ROOT+'/fonts/Anton-Regular.ttf',s); W,H=1080,1920
def pop(im,b=1.08,c=1.25,s=1.35,sh=1.8):
    im=ImageEnhance.Brightness(im).enhance(b); im=ImageEnhance.Contrast(im).enhance(c)
    im=ImageEnhance.Color(im).enhance(s); return ImageEnhance.Sharpness(im).enhance(sh)
src=Image.open(c['src']).convert('RGB'); CX,CY,CW,CH=c['crop']; cr=src.crop((CX,CY,CX+CW,CY+CH))
bg=ImageOps.fit(cr,(W,H)).filter(ImageFilter.GaussianBlur(35)); bg=Image.blend(bg,Image.new('RGB',(W,H),(25,8,10)),0.65)
mh=int(CH*W/CW); main=pop(cr,*c.get('pop',[1.08,1.25,1.35,1.8])).resize((W,mh),Image.LANCZOS); MY=640
bg.paste(main,(0,MY)); bg=bg.convert('RGBA')
g=Image.new('L',(1,H))
for y in range(H):
    v=255 if y<MY else max(0,255-(y-MY)*4) if y<MY+64 else (0 if y<MY+mh-120 else min(255,int((y-(MY+mh-120))*2.2)))
    g.putpixel((0,y),v)
ov=Image.new('RGBA',(W,H),(25,8,10,255)); ov.putalpha(g.resize((W,H))); bg.alpha_composite(ov)
d=ImageDraw.Draw(bg); tw=lambda s,f: d.textbbox((0,0),s,font=f)[2]
def ct(y,s,f,fill,st=7): d.text(((W-tw(s,f))//2,y),s,font=f,fill=fill,stroke_width=st,stroke_fill=(0,0,0))
ct(175,c['l1'],A(118),(255,255,255)); ct(305,c['l2'],A(120),(255,220,40),8)
f=A(104); s=c['box']; w=tw(s,f)
b=Image.new('RGBA',(w+90,180),(0,0,0,0)); bd=ImageDraw.Draw(b)
bd.rounded_rectangle([0,12,w+89,170],24,fill=(230,25,35),outline=(255,255,255),width=8); bd.text((45,8),s,font=f,fill=(255,255,255),stroke_width=5,stroke_fill=(90,0,0))
b=b.rotate(-4,expand=True,resample=Image.BICUBIC); bg.alpha_composite(b,((W-b.width)//2,455))
sc=W/CW; T=lambda x,y:((x-CX)*sc,(y-CY)*sc+MY)
x0,y0,x1,y1=c['circle']; p0=T(x0,y0); p1=T(x1,y1); ex=[p0[0]-25,p0[1]-25,p1[0]+25,p1[1]+25]
d=ImageDraw.Draw(bg)
for wd,col in [(20,(255,255,255)),(12,(235,25,35))]: d.ellipse(ex,outline=col,width=wd)
if c.get('crack'):
    cx=(ex[0]+ex[2])/2; pts=[(cx-10,ex[1]+40),(cx+25,ex[1]+90),(cx-20,ex[1]+130),(cx+20,ex[1]+170),(cx-5,ex[3]-40)]
    d.line(pts,fill=(255,255,255),width=16,joint='curve'); d.line(pts,fill=(20,0,0),width=7,joint='curve')
def arrow(p0,p1,wd=22,col=(255,30,40)):
    ang=math.atan2(p1[1]-p0[1],p1[0]-p0[0]); hx,hy=p1[0]-60*math.cos(ang),p1[1]-60*math.sin(ang)
    for c2,ww in [((255,255,255),wd+12),(col,wd)]: d.line([p0,(hx,hy)],fill=c2,width=ww)
    P=lambda k:[p1,(hx+k*math.cos(ang+1.57),hy+k*math.sin(ang+1.57)),(hx+k*math.cos(ang-1.57),hy+k*math.sin(ang-1.57))]
    d.polygon(P(58),fill=(255,255,255)); d.polygon([(p1[0]-8*math.cos(ang),p1[1]-8*math.sin(ang))]+P(44)[1:],fill=col)
a0=c['arrow_from']; tgt=(ex[0]-10 if a0[0]<ex[0] else ex[2]+10, (ex[1]+ex[3])/2) if c.get('arrow_side') else ((ex[0]+ex[2])/2,ex[3]+10)
arrow(tuple(a0),tgt)
f=A(80); s=c['pill']; w=tw(s,f); yb=1755
d.rounded_rectangle([(W-w)//2-45,yb,(W+w)//2+45,yb+124],34,fill=(255,215,30),outline=(0,0,0),width=6); d.text(((W-w)//2,yb+10),s,font=f,fill=(15,5,5))
lg=Image.open(os.environ.get('LOGO',ROOT+'/artozlab_logo.png')); lg=lg.resize((185,round(lg.height*185/lg.width)),Image.LANCZOS); bg.alpha_composite(lg,((W-185)//2,20))
bg.convert('RGB').save(c['out'],quality=93)
