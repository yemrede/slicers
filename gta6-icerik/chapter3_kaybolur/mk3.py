from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
S='/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/'
A=lambda s: ImageFont.truetype(S+'fonts/Anton-Regular.ttf',s)
W,H=1080,1920
O=lambda p: Image.open(p).convert('RGB')
def pop(im,b=1.25,c=1.35,s=1.5,sh=2.0):
    im=ImageEnhance.Brightness(im).enhance(b); im=ImageEnhance.Contrast(im).enhance(c)
    im=ImageEnhance.Color(im).enhance(s); return ImageEnhance.Sharpness(im).enhance(sh)
room=O('kc/mo_125.5.png').crop((560,0,1400,760))
bg=ImageOps.fit(room,(W,H)).filter(ImageFilter.GaussianBlur(35)); bg=Image.blend(bg,Image.new('RGB',(W,H),(30,4,10)),0.6)
main=pop(room,1.35,1.3,1.45); main=ImageOps.fit(main,(W,980))
bg.paste(main,(0,640)); bg=bg.convert('RGBA')
# fade edges of main
g=Image.new('L',(1,H))
for y in range(H):
    v=255 if y<640 else max(0,255-(y-640)*4) if y<705 else (0 if y<1500 else min(255,int((y-1500)*2.2)))
    g.putpixel((0,y),v)
ov=Image.new('RGBA',(W,H),(30,4,10,255)); ov.putalpha(g.resize((W,H))); bg.alpha_composite(ov)
d=ImageDraw.Draw(bg); tw=lambda s,f: d.textbbox((0,0),s,font=f)[2]
def ct(y,s,f,fill,st=7): d.text(((W-tw(s,f))//2,y),s,font=f,fill=fill,stroke_width=st,stroke_fill=(0,0,0))
ct(170,"GTA 6 CHAPTER 3",A(96),(255,255,255))
ct(282,"BUNLARI KAÇIRMA!",A(118),(255,220,40),8)
f=A(104); s="SONSUZA DEK KAYBOLUR"; w=tw(s,f)
b=Image.new('RGBA',(w+70,180),(0,0,0,0)); bd=ImageDraw.Draw(b)
bd.rounded_rectangle([0,12,w+69,172],22,fill=(230,25,35),outline=(255,255,255),width=7); bd.text((35,8),s,font=f,fill=(255,255,255),stroke_width=5,stroke_fill=(90,0,0))
b=b.rotate(-3,expand=True,resample=Image.BICUBIC); bg.alpha_composite(b,((W-b.width)//2,445))
# three circles
pist=pop(O('kc/mo_173.6.png').crop((780,300,1240,760)),1.5,1.3,1.4)
bag=pop(O('kc/br_20.5.png').crop((290,370,650,730)),2.4,1.3,1.6)
pan=pop(O('kapak/panel.png').crop((610,200,990,580)),1.1,1.2,1.2)
items=[(pist,"TABANCA"),(bag,"3.500$"),(pan,"KUM SAATİ")]
r=158; ys=1330; xs=[30+ i*(2*r+28) for i in range(3)]
for i,(im,lab) in enumerate(items):
    x0=xs[i]; y0=ys+(0 if i!=1 else -40)
    glow=Image.new('RGBA',(2*r+80,2*r+80),(0,0,0,0)); ImageDraw.Draw(glow).ellipse([20,20,2*r+60,2*r+60],fill=(255,40,40,200)); glow=glow.filter(ImageFilter.GaussianBlur(18))
    bg.alpha_composite(glow,(x0-40,y0-40))
    c=ImageOps.fit(im,(2*r,2*r)); mk=Image.new('L',(2*r,2*r),0); ImageDraw.Draw(mk).ellipse([0,0,2*r-1,2*r-1],fill=255)
    bg.paste(c,(x0,y0),mk); d=ImageDraw.Draw(bg)
    d.ellipse([x0-6,y0-6,x0+2*r+6,y0+2*r+6],outline=(255,255,255),width=12)
    d.ellipse([x0-2,y0-2,x0+2*r+2,y0+2*r+2],outline=(235,25,35),width=6)
    # number badge
    bx,by=x0+8,y0+4; d.ellipse([bx,by,bx+80,by+80],fill=(255,215,30),outline=(0,0,0),width=5)
    f=A(58); n=str(i+1); d.text((bx+40-tw(n,f)//2,by+2),n,font=f,fill=(0,0,0))
    f=A(50); w=tw(lab,f); cx=x0+r
    d.rounded_rectangle([cx-w//2-20,y0+2*r-28,cx+w//2+20,y0+2*r+48],18,fill=(235,25,35),outline=(255,255,255),width=4)
    d.text((cx-w//2,y0+2*r-26),lab,font=f,fill=(255,255,255),stroke_width=2,stroke_fill=(80,0,0))
# red arrow to circle 1 from top-right of main
d=ImageDraw.Draw(bg)
def arrow(p0,p1,wd=22,col=(255,30,40)):
    import math
    ang=math.atan2(p1[1]-p0[1],p1[0]-p0[0]); L=math.hypot(p1[0]-p0[0],p1[1]-p0[1])
    hx,hy=p1[0]-60*math.cos(ang),p1[1]-60*math.sin(ang)
    for col2,ww in [((255,255,255),wd+12),(col,wd)]:
        d.line([p0,(hx,hy)],fill=col2,width=ww)
    pts=lambda k:[p1,(hx+k*math.cos(ang+1.57),hy+k*math.sin(ang+1.57)),(hx+k*math.cos(ang-1.57),hy+k*math.sin(ang-1.57))]
    d.polygon(pts(58),fill=(255,255,255)); d.polygon([(p1[0]-8*math.cos(ang),p1[1]-8*math.sin(ang))]+pts(44)[1:],fill=col)
arrow((330,1110),(200,1300))
f=A(88); s="3 ŞEY KAYBOLUYOR"; w=tw(s,f); yb=1750
d.rounded_rectangle([(W-w)//2-45,yb,(W+w)//2+45,yb+132],34,fill=(255,215,30),outline=(0,0,0),width=6); d.text(((W-w)//2,yb+10),s,font=f,fill=(15,5,5))
lg=Image.open(S+'gta6/artozlab_logo.png'); lg=lg.resize((185,round(lg.height*185/lg.width)),Image.LANCZOS); bg.alpha_composite(lg,((W-185)//2,22))
bg.convert('RGB').save('kapak/kapak2.jpg',quality=93)
