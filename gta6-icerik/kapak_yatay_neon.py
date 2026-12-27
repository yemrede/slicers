# Yatay (1280x720) neon kapak. Kullanım: python3 kapak_yatay_neon.py spec.json
# spec: src, scale, off [x,y] (karenin tuvaldeki yeri), l1, l2 [satırlar], rib, circle [x0,y0,x1,y1] kaynak px, out
import sys,json,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R=os.path.dirname(os.path.abspath(__file__)); sp=json.load(open(sys.argv[1])); K=2; W,H=1280*K,720*K
A=lambda s:ImageFont.truetype(R+'/fonts/Anton-Regular.ttf',s*K)
PINK=(255,70,170);TEAL=(33,230,193);NIGHT=(28,8,48)
im=Image.open(sp['src']).convert('RGB'); s=sp['scale']*K; ox,oy=[v*K for v in sp['off']]
bg=im.resize((W,H)).filter(ImageFilter.GaussianBlur(60)); bg=Image.blend(bg,Image.new('RGB',(W,H),NIGHT),.6)
fg=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS); fg=ImageEnhance.Contrast(ImageEnhance.Color(fg).enhance(1.25)).enhance(1.12); fg=ImageEnhance.Sharpness(fg).enhance(1.6)
m=Image.new('L',fg.size,255); d=ImageDraw.Draw(m)
for i in range(160*K): d.line([(i,0),(i,fg.height)],fill=int(255*i/(160*K)))
bg.paste(fg,(ox,oy),m); bg=bg.convert('RGBA')
g=Image.new('L',(W,1)); [g.putpixel((x,0),int(235*max(0,min(1,(sp.get('dark',760)*K-x)/(420*K))))) for x in range(W)]
sh=Image.new('RGBA',(W,H),NIGHT+(255,)); sh.putalpha(g.resize((W,H))); bg.alpha_composite(sh)
def glow(l,r,k=2):
    q=l.filter(ImageFilter.GaussianBlur(r*K)); o=Image.new('RGBA',l.size,(0,0,0,0))
    for _ in range(k): o.alpha_composite(q)
    o.alpha_composite(l); return o
if sp.get('circle'):
    a,b,c,e=sp['circle']; L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L); q=[a*s+ox,b*s+oy,c*s+ox,e*s+oy]
    d.ellipse(q,outline=(255,80,200,255),width=12*K); d.ellipse([q[0]+4*K,q[1]+4*K,q[2]-4*K,q[3]-4*K],outline=(255,255,255,255),width=4*K); bg.alpha_composite(glow(L,12))
L=Image.new('RGBA',(W,H),(0,0,0,0))
def yaz(t,x,y,size,col,gl,mw=640):
    f=A(size); w=f.getlength(t)
    if w>mw*K: size=int(size*mw*K/w); f=A(size)
    l=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(l); d.text((x*K,y*K),t,font=f,fill=gl+(255,),stroke_width=15*K,stroke_fill=gl+(255,)); l=glow(l,12,1)
    d=ImageDraw.Draw(l); d.text((x*K,y*K),t,font=f,fill=col+(255,),stroke_width=9*K,stroke_fill=NIGHT+(255,)); d.text((x*K,y*K),t,font=f,fill=col+(255,)); L.alpha_composite(l)
    b=f.getbbox(t); return y+b[3]/K
y=yaz(sp['l1'],50,sp.get('y0',12),104,(255,255,255),TEAL)
for t in sp['l2']: y=yaz(t,50,y-8,sp.get('l2s',178),PINK,(255,46,136))
f=A(58); w=f.getlength(sp['rib'])/K; d=ImageDraw.Draw(L); yy=y+sp.get('ribdy',34)
d.polygon([(62*K,yy*K),((62+w+70)*K,yy*K),((44+w+70)*K,(yy+86)*K),(44*K,(yy+86)*K)],fill=TEAL+(255,)); d.text((88*K,(yy+43)*K),sp['rib'],font=f,fill=NIGHT+(255,),anchor='lm')
bg.alpha_composite(L.rotate(3,resample=Image.BICUBIC,center=(300*K,360*K)))
lg=Image.open(R+'/logo_kiraathane/logo_artoz_stili.png').convert('RGBA'); lg=lg.crop(lg.getbbox()); h=int(150*K); lg=lg.resize((int(lg.width*h/lg.height),h),Image.LANCZOS); bg.alpha_composite(lg,(W-lg.width-22*K,H-h-18*K))
bg.convert('RGB').resize((1280,720),Image.LANCZOS).save(sp['out'],quality=94)
