from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F='/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/fonts/'
A=lambda s: ImageFont.truetype(F+'Anton-Regular.ttf',s)
M=lambda s,w=800: (lambda f:(f.set_variation_by_axes([w]),f)[1])(ImageFont.truetype(F+'Montserrat[wght].ttf',s))
W,H=1080,1920
def L(n): return Image.open(f'kapak/{n}.png').convert('RGB')
def cover(im,w,h,cx=0.5,cy=0.5):
    s=max(w/im.width,h/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=int((im.width-w)*cx); y=int((im.height-h)*cy); return im.crop((x,y,x+w,y+h))
tl=L('tlou').crop((880,40,1300,740))
tiles=[('SUPER MARIO',L('mario'),(0.35,0.2),(220,40,40)),
       ('THE LAST OF US',tl,(0.5,0.4),(40,150,80)),
       ('SILENT HILL',L('sh').crop((250,90,1750,960)),(0.45,0.5),(120,120,130)),
       ('DOOM',L('doom'),(0.5,0.35),(240,110,20))]
bg=cover(L('doom2'),W,H).filter(ImageFilter.GaussianBlur(28))
bg=Image.blend(bg,Image.new('RGB',(W,H),(28,14,40)),0.6).convert('RGBA')
d=ImageDraw.Draw(bg)
# title
def ctext(y,s,f,fill,stroke=0):
    w=d.textbbox((0,0),s,font=f)[2]; d.text(((W-w)//2,y),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
    return d.textbbox(((W-w)//2,y),s,font=f)
ctext(250,"GTA 6'NIN İÇİNE",A(118),(245,245,250),4)
f2=A(150)
while d.textbbox((0,0),"4 OYUN SAKLANMIŞ!",font=f2)[2]>W-90: f2=A(f2.size-4)
b=ctext(385,"4 OYUN SAKLANMIŞ!",f2,(245,176,74),5)
# tiles
tw,th,gap=488,430,24; x0=(W-2*tw-gap)//2; y0=640
for i,(lab,im,(cx,cy),col) in enumerate(tiles):
    x=x0+(i%2)*(tw+gap); y=y0+(i//2)*(th+gap+40)
    t=cover(im,tw,th,cx,cy)
    if lab=='DOOM': t=ImageEnhance.Color(t).enhance(1.3)
    m=Image.new('L',(tw,th),0); ImageDraw.Draw(m).rounded_rectangle([0,0,tw-1,th-1],30,fill=255)
    sh=Image.new('RGBA',(tw+40,th+40),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([20,24,tw+20,th+24],30,fill=(0,0,0,160))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)),(x-20,y-20))
    bg.paste(t,(x,y),m)
    d.rounded_rectangle([x,y,x+tw-1,y+th-1],30,outline=(255,255,255) if lab!='DOOM' else (255,60,40),width=5 if lab!='DOOM' else 8)
    f=M(40,900); lw=d.textbbox((0,0),lab,font=f)[2]
    px=x+(tw-lw)//2-26; py=y+th-38
    d.rounded_rectangle([px,py,px+lw+52,py+70],35,fill=col,outline=(255,255,255),width=3)
    d.text((px+26,py+11),lab,font=f,fill=(255,255,255))
# question mark badge on DOOM tile
x=x0+tw+gap; y=y0+th+gap+40
d.ellipse([x+tw-110,y-30,x+tw+20,y+100],fill=(225,30,40),outline=(255,255,255),width=5)
f=A(96); d.text((x+tw-70,y-30),"!",font=f,fill=(255,255,255))
# bottom bar
f=A(84); s="SONUNCUSU ÇOK KORKUNÇ"
w=d.textbbox((0,0),s,font=f)[2]; yb=1620
d.rounded_rectangle([(W-w)//2-40,yb,(W+w)//2+40,yb+128],34,fill=(225,30,40))
d.text(((W-w)//2,yb+6),s,font=f,fill=(255,255,255))
# logo
lg=Image.open('/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/gta6/artozlab_logo.png'); lg=lg.resize((200,round(lg.height*200/lg.width)),Image.LANCZOS)
bg.alpha_composite(lg,((W-200)//2,70))
bg.convert('RGB').save('kapak/kapak.jpg',quality=93)
bg.convert('RGB').resize((540,960)).save('kapak/prev.jpg')
