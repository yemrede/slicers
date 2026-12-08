from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S='/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/'
A=lambda s: ImageFont.truetype(S+'fonts/Anton-Regular.ttf',s)
W,H=1280,720
src=Image.open(S+'depo/kapak/safe.png').convert('RGB').crop((560,120,1700,1080))
src=ImageEnhance.Brightness(src).enhance(1.35); src=ImageEnhance.Contrast(src).enhance(1.2); src=ImageEnhance.Color(src).enhance(1.3)
src=src.resize((round(src.width*H/src.height),H),Image.LANCZOS)
bg=Image.new('RGB',(W,H),(20,8,20)); bg.paste(src,(W-src.width+40,0)); bg=bg.convert('RGBA')
g=Image.new('L',(W,1))
for x in range(W): g.putpixel((x,0),int(250 if x<430 else max(0,250-(x-430)*0.9)))
ov=Image.new('RGBA',(W,H),(15,5,15,255)); ov.putalpha(g.resize((W,H))); bg.alpha_composite(ov)
d=ImageDraw.Draw(bg)
def t(xy,s,f,fill,st=7): d.text(xy,s,font=f,fill=fill,stroke_width=st,stroke_fill=(0,0,0))
t((45,40),"GTA 6'DA",A(92),(255,255,255))
t((40,150),"HIZLI PARA",A(132),(255,220,40),8)
t((38,320),"12.000$",A(172),(60,230,90),10)
# red tilted badge
f=A(80); s="5 YOL"; w=d.textbbox((0,0),s,font=f)[2]
b=Image.new('RGBA',(w+70,140),(0,0,0,0)); bd=ImageDraw.Draw(b)
bd.rounded_rectangle([0,10,w+69,130],24,fill=(230,25,35),outline=(255,255,255),width=6); bd.text((35,6),s,font=f,fill=(255,255,255))
b=b.rotate(8,expand=True,resample=Image.BICUBIC); bg.alpha_composite(b,(40,560))
# gold car inset
from PIL import ImageOps
car=Image.open(S+'araba2/v/carframe.png').convert('RGB').crop((200,40,1700,940))
car=ImageEnhance.Brightness(car).enhance(1.6); car=ImageEnhance.Contrast(car).enhance(1.15)
cw,ch=380,230; car=ImageOps.fit(car,(cw,ch)); m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle([0,0,cw-1,ch-1],22,fill=255)
cx,cy=W-cw-28,H-ch-28
car=car.rotate(-4,expand=True,resample=Image.BICUBIC); m=m.rotate(-4,expand=True)
fr=Image.new('RGBA',car.size,(0,0,0,0)); fr.putalpha(m.filter(ImageFilter.MaxFilter(17)))
yel=Image.new('RGBA',car.size,(255,220,40,255)); yel.putalpha(m.filter(ImageFilter.MaxFilter(17)))
bg.alpha_composite(yel,(cx,cy)); bg.paste(car,(cx,cy),m)
# red circle on bag + arrow
d.ellipse([705,355,935,575],outline=(255,30,40),width=12)
ax,ay=712,480
d.polygon([(ax,ay),(ax-70,ay-60),(ax-70,ay-28),(ax-140,ay-28),(ax-140,ay+28),(ax-70,ay+28),(ax-70,ay+60)],fill=(255,30,40),outline=(255,255,255),width=5)
lg=Image.open(S+'gta6/artozlab_logo.png'); lg=lg.resize((120,round(lg.height*120/lg.width)),Image.LANCZOS); bg.alpha_composite(lg,(W-140,15))
bg.convert('RGB').save('kapak_yatay.jpg',quality=92)
