from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S='/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/'
A=lambda s: ImageFont.truetype(S+'fonts/Anton-Regular.ttf',s)
W,H=1080,1920
L=lambda n: Image.open(n).convert('RGB')
def cover(im,w,h,cx=0.5,cy=0.5):
    s=max(w/im.width,h/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=int((im.width-w)*cx); y=int((im.height-h)*cy); return im.crop((x,y,x+w,y+h))
src=L('kapak/main2.png')
bg=cover(src,W,H).filter(ImageFilter.GaussianBlur(30))
bg=Image.blend(bg,Image.new('RGB',(W,H),(25,5,10)),0.55)
main=src.crop((620,0,1700,1080))
main=ImageEnhance.Brightness(main).enhance(1.15); main=ImageEnhance.Contrast(main).enhance(1.2); main=ImageEnhance.Color(main).enhance(1.4)
bg.paste(main.resize((1080,1080),Image.LANCZOS),(0,640))
bg=bg.convert('RGBA')
# top fade into image
g=Image.new('L',(1,H))
for y in range(H): g.putpixel((0,y),int(255-min(255,(y-640)*3) if 640<=y<725 else (255 if y<640 else 0)))
top=Image.new('RGBA',(W,H),(25,5,10,255)); top.putalpha(g.resize((W,H))); bg.alpha_composite(top)
g=Image.new('L',(1,H))
for y in range(H): g.putpixel((0,y),int(0 if y<1600 else min(240,(y-1600)*1.6)))
grad=Image.new('RGBA',(W,H),(10,0,5,255)); grad.putalpha(g.resize((W,H))); bg.alpha_composite(grad)
d=ImageDraw.Draw(bg)
def tw(s,f): return d.textbbox((0,0),s,font=f)[2]
def ctext(y,s,f,fill,stroke=7):
    d.text(((W-tw(s,f))//2,y),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
ctext(170,"GTA 6'DA",A(100),(255,255,255))
# WAiNK'İ (yellow) + YANLIŞ on red tilted box
f=A(165); a="WAiNK'İ"; b="YANLIŞ"
wa=tw(a,f); wb=tw(b,f); gap=30; x0=(W-(wa+gap+wb+40))//2; y=280
d.text((x0,y),a,font=f,fill=(255,220,40),stroke_width=8,stroke_fill=(0,0,0))
box=Image.new('RGBA',(wb+60,250),(0,0,0,0)); bd=ImageDraw.Draw(box)
bd.rounded_rectangle([0,20,wb+59,240],22,fill=(230,25,35),outline=(255,255,255),width=7)
bd.text((30,0),b,font=f,fill=(255,255,255),stroke_width=6,stroke_fill=(90,0,0))
box=box.rotate(-5,expand=True,resample=Image.BICUBIC)
bg.alpha_composite(box,(x0+wa+gap-10,y-10))
ctext(495,"KULLANIYORSUN!",A(125),(255,255,255))
# panel inset, zoomed, tilted with shadow
p=Image.open('fr/pan.png').convert('RGB').crop((100,20,540,350))
p=ImageEnhance.Contrast(p).enhance(1.15).resize((round(p.width*1.45),round(p.height*1.45)),Image.LANCZOS)
pw,ph=p.size
card=Image.new('RGBA',(pw+24,ph+24),(255,255,255,255)); card.paste(p,(12,12))
cd=ImageDraw.Draw(card)
ty=12+round((207-20)*1.45); by=12+round((253-20)*1.45)
cd.rectangle([6,ty-4,pw+18,by+4],outline=(255,30,40),width=10)
card=card.rotate(4,expand=True,resample=Image.BICUBIC)
sh=Image.new('RGBA',card.size,(0,0,0,0)); sh.putalpha(card.split()[3].point(lambda v:int(v*0.7)))
sh=sh.filter(ImageFilter.GaussianBlur(18))
px,py=W-card.width+25,1105
bg.alpha_composite(sh,(px+18,py+22)); bg.alpha_composite(card,(px,py))
# big red arrow pointing at TRACKER row
d=ImageDraw.Draw(bg)
ax,ay=px+30,py+round((ty+by)/2)+28
arrow=[(ax-20,ay),(ax-150,ay-95),(ax-150,ay-45),(ax-330,ay-45),(ax-330,ay+45),(ax-150,ay+45),(ax-150,ay+95)]
d.polygon(arrow,fill=(255,30,40),outline=(255,255,255),width=7)
# phone inset circle with ?
def inset(im,box,xy,r):
    t=cover(ImageEnhance.Brightness(im.crop(box)).enhance(1.25),2*r,2*r); m=Image.new('L',(2*r,2*r),0); ImageDraw.Draw(m).ellipse([0,0,2*r-1,2*r-1],fill=255)
    bg.paste(t,xy,m); d.ellipse([xy[0]-4,xy[1]-4,xy[0]+2*r+4,xy[1]+2*r+4],outline=(255,220,40),width=12)
inset(L('kapak/phone.png'),(700,100,1500,900),(40,760),165)
x,y=330,760
d.ellipse([x-62,y-20,x+62,y+104],fill=(230,25,35),outline=(255,255,255),width=6)
f=A(92); d.text((x-tw("?",f)//2,y-24),"?",font=f,fill=(255,255,255))
# bottom bar yellow
f=A(92); s="3. SIR ÇOK ÖNEMLİ"; w=tw(s,f); yb=1700
d.rounded_rectangle([(W-w)//2-45,yb,(W+w)//2+45,yb+140],36,fill=(255,215,30),outline=(0,0,0),width=6)
d.text(((W-w)//2,yb+10),s,font=f,fill=(15,5,5))
# warning triangle
def warn(cx,cy,s):
    d.polygon([(cx,cy-s),(cx-s*1.1,cy+s*0.8),(cx+s*1.1,cy+s*0.8)],fill=(255,215,30),outline=(0,0,0),width=6)
    f=A(int(s*1.25)); d.text((cx-tw("!",f)//2,cy-s*0.85),"!",font=f,fill=(0,0,0))
warn(105,1770,58); warn(W-105,1770,58)
lg=Image.open(S+'gta6/artozlab_logo.png'); lg=lg.resize((190,round(lg.height*190/lg.width)),Image.LANCZOS)
bg.alpha_composite(lg,((W-190)//2,30))
bg.convert('RGB').save('kapak/kapak.jpg',quality=93)
bg.convert('RGB').resize((540,960)).save('kapak/prev.jpg')
