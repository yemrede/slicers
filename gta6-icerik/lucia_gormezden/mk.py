from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F='/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/fonts/'
A=lambda s: ImageFont.truetype(F+'Anton-Regular.ttf',s)
W,H=1080,1920
L=lambda n: Image.open(f'kapak/{n}.png').convert('RGB')
def cover(im,w,h,cx=0.5,cy=0.5):
    s=max(w/im.width,h/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=int((im.width-w)*cx); y=int((im.height-h)*cy); return im.crop((x,y,x+w,y+h))
src=L('luc')
bg=cover(src,W,H).filter(ImageFilter.GaussianBlur(30))
bg=Image.blend(bg,Image.new('RGB',(W,H),(20,10,25)),0.5)
main=ImageEnhance.Brightness(src.crop((250,30,1250,1030))).enhance(1.25).resize((1080,1080),Image.LANCZOS)
bg.paste(main,(0,640))
bg=ImageEnhance.Contrast(bg).enhance(1.12); bg=ImageEnhance.Color(bg).enhance(1.15)
bg=bg.convert('RGBA')
g=Image.new('L',(1,H))
for y in range(H): g.putpixel((0,y),int(0 if y<1250 else min(230,(y-1250)*0.6)))
grad=Image.new('RGBA',(W,H),(10,5,15,255)); grad.putalpha(g.resize((W,H)))
bg.alpha_composite(grad)
d=ImageDraw.Draw(bg)
def ctext(y,s,f,fill,stroke=6):
    w=d.textbbox((0,0),s,font=f)[2]; d.text(((W-w)//2,y),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
def fit(s,size):
    f=A(size)
    while d.textbbox((0,0),s,font=f)[2]>W-80: f=A(f.size-4)
    return f
ctext(190,"GTA 6'DA",A(120),(245,245,250))
ctext(330,"LUCIA'YI EKERSEN",fit("LUCIA'YI EKERSEN",150),(255,214,60))
ctext(510,"NE OLUR?",A(125),(255,255,255))
# red circle on Lucia's face
d.ellipse([300,730,930,1290],outline=(230,30,40),width=14)
# broken heart (right of face)
def heart(cx,cy,s,col):
    hm=Image.new('L',(4*s,4*s),0); hd=ImageDraw.Draw(hm)
    hd.ellipse([0,0,2*s,2*s],fill=255); hd.ellipse([2*s,0,4*s,2*s],fill=255)
    hd.polygon([(int(0.15*s),int(1.5*s)),(int(3.85*s),int(1.5*s)),(2*s,int(3.9*s))],fill=255)
    hd.line([(2*s,int(0.4*s)),(int(1.6*s),int(1.5*s)),(int(2.4*s),int(2.3*s)),(int(1.9*s),int(3.9*s))],fill=0,width=max(8,s//5))
    ol=hm.filter(ImageFilter.MaxFilter(15))
    layer=Image.new('RGBA',hm.size,(255,255,255,0)); layer.putalpha(ol)
    bg.alpha_composite(layer,(cx-2*s,cy-2*s))
    c=Image.new('RGBA',hm.size,col+(255,)); c.putalpha(hm); bg.alpha_composite(c,(cx-2*s,cy-2*s))
heart(170,840,60,(230,30,40))
def inset(im,box,cx,cy,xy,r):
    t=cover(ImageEnhance.Brightness(im.crop(box)).enhance(1.2),2*r,2*r,cx,cy); m=Image.new('L',(2*r,2*r),0); ImageDraw.Draw(m).ellipse([0,0,2*r-1,2*r-1],fill=255)
    bg.paste(t,xy,m); d.ellipse([xy[0],xy[1],xy[0]+2*r,xy[1]+2*r],outline=(255,255,255),width=8)
inset(L('jas'),(1000,100,1900,1000),0.5,0.4,(40,1310),150)
inset(L('club'),(300,80,1150,930),0.5,0.3,(W-340,1310),150)
for x in (280,W-90):
    d.ellipse([x-55,1290,x+55,1400],fill=(230,30,40),outline=(255,255,255),width=5)
    f=A(80); w=d.textbbox((0,0),"?",font=f)[2]; d.text((x-w//2,1290),"?",font=f,fill=(255,255,255))
f=A(86); s="SONU ÇOK KÖTÜ"
w=d.textbbox((0,0),s,font=f)[2]; yb=1680
d.rounded_rectangle([(W-w)//2-40,yb,(W+w)//2+40,yb+130],34,fill=(225,30,40))
d.text(((W-w)//2,yb+8),s,font=f,fill=(255,255,255))
lg=Image.open('/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/gta6/artozlab_logo.png'); lg=lg.resize((190,round(lg.height*190/lg.width)),Image.LANCZOS)
bg.alpha_composite(lg,((W-190)//2,30))
bg.convert('RGB').save('kapak/kapak.jpg',quality=93)
bg.convert('RGB').resize((540,960)).save('kapak/prev.jpg')
