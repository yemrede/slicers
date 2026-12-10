from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
import math
S='/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/'
A=lambda s: ImageFont.truetype(S+'fonts/Anton-Regular.ttf',s)
W,H=1080,1920
def pop(im,b=1.15,c=1.25,s=1.2,sh=1.6):
    im=ImageEnhance.Brightness(im).enhance(b); im=ImageEnhance.Contrast(im).enhance(c)
    im=ImageEnhance.Color(im).enhance(s); return ImageEnhance.Sharpness(im).enhance(sh)
src=Image.open('kapak/f80.0.png').convert('RGB'); cx,cy=300,100
crop=src.crop((cx,cy,cx+1000,cy+830))
bg=ImageOps.fit(crop,(W,H)).filter(ImageFilter.GaussianBlur(35)); bg=Image.blend(bg,Image.new('RGB',(W,H),(20,4,6)),0.6)
sc=W/1000; mh=int(830*sc); MY=640
bg.paste(pop(crop).resize((W,mh),Image.LANCZOS),(0,MY)); bg=bg.convert('RGBA')
g=Image.new('L',(1,H))
for y in range(H):
    v=255 if y<MY else max(0,255-(y-MY)*4) if y<MY+64 else (0 if y<MY+mh-140 else min(255,int((y-(MY+mh-140))*2.0)))
    g.putpixel((0,y),v)
ov=Image.new('RGBA',(W,H),(20,4,6,255)); ov.putalpha(g.resize((W,H))); bg.alpha_composite(ov)
d=ImageDraw.Draw(bg); tw=lambda s,f: d.textbbox((0,0),s,font=f)[2]
def ct(y,s,f,fill,st=7): d.text(((W-tw(s,f))//2,y),s,font=f,fill=fill,stroke_width=st,stroke_fill=(0,0,0))
ct(200,"GTA 6'DA GİZLİ",A(120),(255,255,255))
f=A(132); s="TESTERE GÖREVİ"; w=tw(s,f)
b=Image.new('RGBA',(w+90,215),(0,0,0,0)); bd=ImageDraw.Draw(b)
bd.rounded_rectangle([0,14,w+89,205],24,fill=(230,25,35),outline=(255,255,255),width=8); bd.text((45,6),s,font=f,fill=(255,255,255),stroke_width=5,stroke_fill=(90,0,0))
b=b.rotate(-3,expand=True,resample=Image.BICUBIC); bg.alpha_composite(b,((W-b.width)//2,355))
d=ImageDraw.Draw(bg)
# #1 badge
f=A(90); s="#1"; w=tw(s,f); bx,by=W-w-110,560
d.rounded_rectangle([bx,by,bx+w+70,by+120],26,fill=(255,215,30),outline=(0,0,0),width=6); d.text((bx+35,by+2),s,font=f,fill=(0,0,0))
# circle on collar (full-res x 450-650, y 500-640)
ex=[(450-cx)*sc-30,(500-cy)*sc+MY-25,(660-cx)*sc+30,(650-cy)*sc+MY+25]
for wd,col in [(20,(255,255,255)),(12,(235,25,35))]: d.ellipse(ex,outline=col,width=wd)
def arrow(p0,p1,wd=22,col=(255,30,40)):
    ang=math.atan2(p1[1]-p0[1],p1[0]-p0[0]); hx,hy=p1[0]-60*math.cos(ang),p1[1]-60*math.sin(ang)
    for c2,ww in [((255,255,255),wd+12),(col,wd)]: d.line([p0,(hx,hy)],fill=c2,width=ww)
    P=lambda k:[p1,(hx+k*math.cos(ang+1.57),hy+k*math.sin(ang+1.57)),(hx+k*math.cos(ang-1.57),hy+k*math.sin(ang-1.57))]
    d.polygon(P(58),fill=(255,255,255)); d.polygon([(p1[0]-8*math.cos(ang),p1[1]-8*math.sin(ang))]+P(44)[1:],fill=col)
# arrow from TV label to collar
tvx,tvy=(900-cx)*sc,(470-cy)*sc+MY
f=A(56); s="GÖLGE ADAM"; w=tw(s,f); lx,ly=W-w-60,1380
d.rounded_rectangle([lx-25,ly,lx+w+25,ly+86],18,fill=(255,255,255),outline=(0,0,0),width=5); d.text((lx,ly+6),s,font=f,fill=(200,15,25))
arrow((lx+w//2,ly),(tvx+20,tvy+20),18)
f=A(86); s="BOYNUNDA TASMA!"; w=tw(s,f); yb=1640
d.rounded_rectangle([(W-w)//2-45,yb,(W+w)//2+45,yb+132],34,fill=(255,215,30),outline=(0,0,0),width=6); d.text(((W-w)//2,yb+10),s,font=f,fill=(15,5,5))
lg=Image.open(S+'gta6/artozlab_logo.png').convert('RGBA'); lg=lg.resize((185,round(lg.height*185/lg.width)),Image.LANCZOS); bg.alpha_composite(lg,((W-185)//2,20))
bg.convert('RGB').save('kapak/kapak.jpg',quality=93)
