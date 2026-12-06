from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F='/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/fonts/'
A=lambda s: ImageFont.truetype(F+'Anton-Regular.ttf',s)
W,H=1080,1920
L=lambda n: Image.open(f'kapak/{n}.png').convert('RGB')
def cover(im,w,h,cx=0.5,cy=0.5):
    s=max(w/im.width,h/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=int((im.width-w)*cx); y=int((im.height-h)*cy); return im.crop((x,y,x+w,y+h))
# main: Jason in hat; crop away left-bottom UI
src=L('hat')
bg=cover(src,W,H).filter(ImageFilter.GaussianBlur(30))
bg=Image.blend(bg,Image.new('RGB',(W,H),(20,10,25)),0.5)
main=src.crop((700,0,1700,1000)).resize((1080,1080),Image.LANCZOS)
bg.paste(main,(0,640))
bg=ImageEnhance.Contrast(bg).enhance(1.12); bg=ImageEnhance.Color(bg).enhance(1.15)
bg=bg.convert('RGBA')
# dark gradients top & bottom
g=Image.new('L',(1,H))
for y in range(H): g.putpixel((0,y),int(0 if y<1250 else min(230,(y-1250)*0.6)))
grad=Image.new('RGBA',(W,H),(10,5,15,255)); grad.putalpha(g.resize((W,H)))
bg.alpha_composite(grad)
d=ImageDraw.Draw(bg)
def ctext(y,s,f,fill,stroke=6):
    w=d.textbbox((0,0),s,font=f)[2]; d.text(((W-w)//2,y),s,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0))
ctext(190,"GTA 6'DA",A(130),(245,245,250))
f2=A(160)
while d.textbbox((0,0),"ARTHUR MORGAN",font=f2)[2]>W-80: f2=A(f2.size-4)
ctext(340,"ARTHUR MORGAN",f2,(245,176,74))
ctext(530,"YAŞIYOR!",A(120),(255,255,255))
# red circle on hat
d.ellipse([90,730,880,1060],outline=(230,30,40),width=14)
# inset circles: chihuahua figure + book
def inset(im,box,cx,cy,xy,r):
    t=cover(im.crop(box),2*r,2*r,cx,cy); m=Image.new('L',(2*r,2*r),0); ImageDraw.Draw(m).ellipse([0,0,2*r-1,2*r-1],fill=255)
    bg.paste(t,xy,m); d.ellipse([xy[0],xy[1],xy[0]+2*r,xy[1]+2*r],outline=(255,255,255),width=8)
inset(L('chi'),(700,200,1500,1000),0.5,0.4,(40,1290),165)
inset(L('book'),(500,150,1500,1080),0.5,0.4,(W-370,1290),165)
# question badges
for x in (300,W-110):
    d.ellipse([x-55,1270,x+55,1380],fill=(230,30,40),outline=(255,255,255),width=5)
    f=A(80); w=d.textbbox((0,0),"?",font=f)[2]; d.text((x-w//2,1270),"?",font=f,fill=(255,255,255))
# bottom bar
f=A(86); s="3. İZ ÇOK ŞAŞIRTICI"
w=d.textbbox((0,0),s,font=f)[2]; yb=1680
d.rounded_rectangle([(W-w)//2-40,yb,(W+w)//2+40,yb+130],34,fill=(225,30,40))
d.text(((W-w)//2,yb+8),s,font=f,fill=(255,255,255))
lg=Image.open('/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/gta6/artozlab_logo.png'); lg=lg.resize((190,round(lg.height*190/lg.width)),Image.LANCZOS)
bg.alpha_composite(lg,((W-190)//2,30))
bg.convert('RGB').save('kapak/kapak.jpg',quality=93)
bg.convert('RGB').resize((540,960)).save('kapak/prev.jpg')
