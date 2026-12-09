from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
import math
S='/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/'
A=lambda s: ImageFont.truetype(S+'fonts/Anton-Regular.ttf',s)
W,H=1080,1920
O=lambda p: Image.open(p).convert('RGB')
def pop(im,b=1.1,c=1.3,s=1.4,sh=1.8):
    im=ImageEnhance.Brightness(im).enhance(b); im=ImageEnhance.Contrast(im).enhance(c)
    im=ImageEnhance.Color(im).enhance(s); return ImageEnhance.Sharpness(im).enhance(sh)
cx0,cy0=420,0
board=O('kapak/board.png').crop((cx0,cy0,1380,760))
bg=ImageOps.fit(board,(W,H)).filter(ImageFilter.GaussianBlur(35)); bg=Image.blend(bg,Image.new('RGB',(W,H),(25,8,10)),0.65)
mh=int(760*W/960); main=pop(board).resize((W,mh),Image.LANCZOS); MY=600
bg.paste(main,(0,MY)); bg=bg.convert('RGBA')
g=Image.new('L',(1,H))
for y in range(H):
    v=255 if y<MY else max(0,255-(y-MY)*4) if y<MY+64 else (0 if y<MY+mh-120 else min(255,int((y-(MY+mh-120))*2.2)))
    g.putpixel((0,y),v)
ov=Image.new('RGBA',(W,H),(25,8,10,255)); ov.putalpha(g.resize((W,H))); bg.alpha_composite(ov)
d=ImageDraw.Draw(bg); tw=lambda s,f: d.textbbox((0,0),s,font=f)[2]
def ct(y,s,f,fill,st=7): d.text(((W-tw(s,f))//2,y),s,font=f,fill=fill,stroke_width=st,stroke_fill=(0,0,0))
ct(165,"BU NPC",A(110),(255,255,255))
ct(290,"OYUNDA OLDUĞUNU",A(118),(255,220,40),8)
f=A(120); s="BİLİYOR!"; w=tw(s,f)
b=Image.new('RGBA',(w+90,200),(0,0,0,0)); bd=ImageDraw.Draw(b)
bd.rounded_rectangle([0,14,w+89,190],24,fill=(230,25,35),outline=(255,255,255),width=8); bd.text((45,8),s,font=f,fill=(255,255,255),stroke_width=5,stroke_fill=(90,0,0))
b=b.rotate(-4,expand=True,resample=Image.BICUBIC); bg.alpha_composite(b,((W-b.width)//2,435))
# red circle on IT'S A SIMULATION (full-res 510..880 x, 250..490 y)
sc=W/960; ex=[(510-cx0)*sc-25,(250-cy0)*sc+MY-20,(880-cx0)*sc+25,(490-cy0)*sc+MY+20]
d=ImageDraw.Draw(bg)
for wd,col in [(20,(255,255,255)),(12,(235,25,35))]: d.ellipse(ex,outline=col,width=wd)
# UFO inset
u=pop(O('kapak/ufo.png').crop((560,60,1360,545)),1.15,1.25,1.3); u=u.resize((560,340),Image.LANCZOS)
card=Image.new('RGBA',(u.width+24,u.height+24),(255,255,255,255)); card.paste(u,(12,12))
cd=ImageDraw.Draw(card); ux,uy=(660-560)*560/800+12,(120-60)*340/485+12
cd.ellipse([ux-48,uy-42,ux+48,uy+42],outline=(235,25,35),width=8)
card=card.rotate(4,expand=True,resample=Image.BICUBIC)
sh=Image.new('RGBA',card.size,(0,0,0,0)); sh.putalpha(card.split()[3].point(lambda v:int(v*0.7))); sh=sh.filter(ImageFilter.GaussianBlur(16))
px,py=W-card.width+10,1290; bg.alpha_composite(sh,(px+14,py+18)); bg.alpha_composite(card,(px,py))
d=ImageDraw.Draw(bg); f=A(54); s="2021: AYNI EV!"; w=tw(s,f)
d.rounded_rectangle([px+40,py-40,px+80+w,py+42],18,fill=(255,215,30),outline=(0,0,0),width=5); d.text((px+60,py-36),s,font=f,fill=(0,0,0))
# arrow from left to circle
def arrow(p0,p1,wd=22,col=(255,30,40)):
    ang=math.atan2(p1[1]-p0[1],p1[0]-p0[0]); hx,hy=p1[0]-60*math.cos(ang),p1[1]-60*math.sin(ang)
    for c2,ww in [((255,255,255),wd+12),(col,wd)]: d.line([p0,(hx,hy)],fill=c2,width=ww)
    P=lambda k:[p1,(hx+k*math.cos(ang+1.57),hy+k*math.sin(ang+1.57)),(hx+k*math.cos(ang-1.57),hy+k*math.sin(ang-1.57))]
    d.polygon(P(58),fill=(255,255,255)); d.polygon([(p1[0]-8*math.cos(ang),p1[1]-8*math.sin(ang))]+P(44)[1:],fill=col)
arrow((200,1350),(240,(490-cy0)*sc+MY+40))
f=A(84); s="NEDEN ÇIKAMIYORUM?"; w=tw(s,f); yb=1745
d.rounded_rectangle([(W-w)//2-45,yb,(W+w)//2+45,yb+130],34,fill=(255,215,30),outline=(0,0,0),width=6); d.text(((W-w)//2,yb+10),s,font=f,fill=(15,5,5))
lg=Image.open(S+'gta6/artozlab_logo.png'); lg=lg.resize((185,round(lg.height*185/lg.width)),Image.LANCZOS); bg.alpha_composite(lg,((W-185)//2,20))
bg.convert('RGB').save('kapak/kapak.jpg',quality=93)
