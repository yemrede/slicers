from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
S='/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/'
A=lambda s: ImageFont.truetype(S+'fonts/Anton-Regular.ttf',s)
W,H=1280,720
src=Image.open('p5.5.png').convert('RGB').crop((520,0,1800,860))
src=ImageEnhance.Brightness(src).enhance(1.3); src=ImageEnhance.Contrast(src).enhance(1.15); src=ImageEnhance.Color(src).enhance(1.3)
src=src.resize((round(src.width*H/src.height),H),Image.LANCZOS)
bg=Image.new('RGB',(W,H),(20,8,25)); OX=W-src.width+150; bg.paste(src,(OX,0)); bg=bg.convert('RGBA')
g=Image.new('L',(W,1))
for x in range(W): g.putpixel((x,0),int(245 if x<420 else max(0,245-(x-420)*1.1)))
ov=Image.new('RGBA',(W,H),(15,5,20,255)); ov.putalpha(g.resize((W,H))); bg.alpha_composite(ov)
d=ImageDraw.Draw(bg)
def t(xy,s,f,fill,st=7): d.text(xy,s,font=f,fill=fill,stroke_width=st,stroke_fill=(0,0,0))
t((45,40),"GTA 6'NIN",A(96),(255,255,255))
t((40,150),"13 GİZLİ",A(170),(255,220,40),9)
t((42,350),"SIRRI",A(150),(255,255,255),9)
f=A(64); s="ÇOĞU BİLMİYOR!"; w=d.textbbox((0,0),s,font=f)[2]
b=Image.new('RGBA',(w+60,120),(0,0,0,0)); bd=ImageDraw.Draw(b)
bd.rounded_rectangle([0,10,w+59,110],22,fill=(230,25,35),outline=(255,255,255),width=6); bd.text((30,12),s,font=f,fill=(255,255,255))
b=b.rotate(6,expand=True,resample=Image.BICUBIC); bg.alpha_composite(b,(35,560))
# circle on portal
cx,cy=OX+round((1095-520)*H/860), round(346*H/860)
d.ellipse([cx-250,cy-255,cx+250,cy+255],outline=(255,30,40),width=12)
# ufo inset
u=Image.open('ufo.png').convert('RGB').crop((360,0,1560,900)); u=ImageEnhance.Brightness(u).enhance(1.3)
uw,uh=300,225; u=ImageOps.fit(u,(uw,uh)); m=Image.new('L',(uw,uh),0); ImageDraw.Draw(m).rounded_rectangle([0,0,uw-1,uh-1],22,fill=255)
u=u.rotate(-4,expand=True,resample=Image.BICUBIC); m=m.rotate(-4,expand=True)
ux,uy=W-u.width-25,H-u.height-25
yel=Image.new('RGBA',u.size,(255,220,40,255)); yel.putalpha(m.filter(ImageFilter.MaxFilter(17)))
bg.alpha_composite(yel,(ux,uy)); bg.paste(u,(ux,uy),m)
# arrow pointing at circle
ax,ay=cx-255,cy+60
d.polygon([(ax,ay),(ax-70,ay-60),(ax-70,ay-28),(ax-150,ay-28),(ax-150,ay+28),(ax-70,ay+28),(ax-70,ay+60)],fill=(255,30,40),outline=(255,255,255),width=5)
lg=Image.open(S+'gta6/artozlab_logo.png'); lg=lg.resize((120,round(lg.height*120/lg.width)),Image.LANCZOS); bg.alpha_composite(lg,(W-140,15))
bg.convert('RGB').save('kapak_yatay.jpg',quality=92)
print(cx,cy)
