# Karma neon kapak: gerçek oyun karesi + neon başlık (GTA Kıraathanesi paleti) + turkuaz şerit + neon daire + logo çıkartması
# Kullanım: python3 kapak_neon.py spec.json   (kapak_v2 json'u + n_l1, n_l2[list], n_rib, out)
import sys,json,math,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
ROOT=os.path.dirname(os.path.abspath(__file__))
A=lambda s: ImageFont.truetype(ROOT+'/fonts/Anton-Regular.ttf',s)
W,H=1080,1920
PINK=(255,46,136); HOT=(255,80,200); TEAL=(33,230,193); DARK=(40,6,60); NIGHT=(22,8,40)
sp=json.load(open(sys.argv[1]))
src=Image.open(sp['src']).convert('RGB'); SW,SH=src.size
x,y,w,h=sp['crop']
# arka plan: aynı karenin bulanık, büyütülmüş hali
fs=max(W/w,H/h)
bgb=src.crop((x,y,x+w,y+h)).resize((int(w*fs),int(h*fs)),Image.LANCZOS)
bgb=bgb.crop(((bgb.width-W)//2,(bgb.height-H)//2,(bgb.width-W)//2+W,(bgb.height-H)//2+H)).filter(ImageFilter.GaussianBlur(28))
bgb=Image.blend(bgb,Image.new('RGB',(W,H),(60,10,70)),0.45)
# ön plan: temiz kırpma (başka yayıncı yazısı içermeyen kutu) genişliğe oturur
s=W/w; fh=int(h*s)
fg=src.crop((x,y,x+w,y+h)).resize((W,fh),Image.LANCZOS)
fg=ImageEnhance.Color(fg).enhance(1.45); fg=ImageEnhance.Contrast(fg).enhance(1.18); fg=ImageEnhance.Sharpness(fg).enhance(1.5)
FY=int(sp.get('n_fg_y', max(560, 1640-fh)))
fm=Image.new('L',(W,fh),255); fmd=ImageDraw.Draw(fm)
for r in range(140): fmd.line([(0,r),(W,r)],fill=int(255*r/140)); fmd.line([(0,fh-1-r),(W,fh-1-r)],fill=int(255*r/140))
bgb.paste(fg,(0,FY),fm)
bg=Image.blend(bgb,Image.new('RGB',(W,H),(90,10,90)),0.12).convert('RGBA')
bx,by=x-0/s,y-FY/s
def vmask(stops):
    m=Image.new('L',(1,H))
    for yy in range(H):
        t=yy/(H-1)
        for i in range(len(stops)-1):
            if stops[i][0]<=t<=stops[i+1][0]:
                u=(t-stops[i][0])/(stops[i+1][0]-stops[i][0]); m.putpixel((0,yy),int(stops[i][1]+(stops[i+1][1]-stops[i][1])*u)); break
    return m.resize((W,H))
top=Image.new('RGBA',(W,H),NIGHT+(255,)); top.putalpha(vmask([(0,255),(0.2,245),(0.46,120),(0.6,0),(1,0)])); bg.alpha_composite(top)
bot=Image.new('RGBA',(W,H),(150,20,110,255)); bot.putalpha(vmask([(0,0),(0.72,0),(0.9,150),(1,230)])); bg.alpha_composite(bot)
# yan vinyet
vg=Image.new('L',(W,1));[vg.putpixel((i,0),int(150*max(0,abs(i-W/2)/(W/2)-0.55)/0.45)) for i in range(W)]
side=Image.new('RGBA',(W,H),(60,0,80,255)); side.putalpha(vg.resize((W,H))); bg.alpha_composite(side)
def glow(layer,r,k=2):
    g=layer.filter(ImageFilter.GaussianBlur(r)); out=Image.new('RGBA',layer.size,(0,0,0,0))
    for _ in range(k): out.alpha_composite(g)
    out.alpha_composite(layer); return out
# neon daire
if sp.get('circle'):
    x0,y0,x1,y1=sp['circle']; X0,Y0,X1,Y1=[(v-o)*s for v,o in ((x0,bx),(y0,by),(x1,bx),(y1,by))]
    pad=18; L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.ellipse((X0-pad,Y0-pad,X1+pad,Y1+pad),outline=HOT+(255,),width=14)
    d.ellipse((X0-pad+5,Y0-pad+5,X1+pad-5,Y1+pad-5),outline=(255,255,255,255),width=4)
    bg.alpha_composite(glow(L,16,2))
# palmiye siluetleri alt köşelerde
def palm(d,x,y,hh,sc,col):
    pts=[(x+(i/40)**2*60*sc,y-i/40*hh) for i in range(41)]
    for i in range(40): d.line([pts[i],pts[i+1]],fill=col,width=int(18*abs(sc)*(1-0.4*i/40)))
    tx,ty=pts[-1]
    for ang in [-170,-140,-105,-70,-35,-10,20]:
        a=math.radians(ang); Lh=150*abs(sc); up=[];dn=[]
        for j in range(21):
            t=j/20; px=tx+math.cos(a)*Lh*t; py=ty+math.sin(a)*Lh*t+t*t*70*abs(sc)
            wd=math.sin(t*math.pi)*20*abs(sc); nx,ny=-math.sin(a),math.cos(a)
            up.append((px+nx*wd,py+ny*wd)); dn.append((px-nx*wd,py-ny*wd))
        d.polygon(up+dn[::-1],fill=col)
P=Image.new('RGBA',(W,H),(0,0,0,0)); pd=ImageDraw.Draw(P)
palm(pd,40,H+20,560,1.0,(25,4,40,235)); palm(pd,W-30,H+20,480,-0.9,(25,4,40,235))
bg.alpha_composite(P)
# --- başlık katmanı (eğik) ---
T=Image.new('RGBA',(W,1000),(0,0,0,0)); d=ImageDraw.Draw(T)
def fit(txt,size,maxw):
    while size>40 and d.textbbox((0,0),txt,font=A(size))[2]>maxw: size-=4
    return A(size)
yy=20
# küçük üst satır (beyaz)
f1=fit(sp['n_l1'],150,860); bb=d.textbbox((0,0),sp['n_l1'],font=f1); tw=bb[2]-bb[0]
g=Image.new('RGBA',T.size,(0,0,0,0)); ImageDraw.Draw(g).text(((W-tw)//2-bb[0],yy-bb[1]),sp['n_l1'],font=f1,fill=TEAL+(255,),stroke_width=14,stroke_fill=TEAL+(255,))
T.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
d.text(((W-tw)//2-bb[0],yy-bb[1]),sp['n_l1'],font=f1,fill=(255,255,255,255),stroke_width=10,stroke_fill=DARK+(255,))
yy+=bb[3]-bb[1]+28
# ana satırlar (neon pembe)
for line in sp['n_l2']:
    f2=fit(line,230,1000); bb=d.textbbox((0,0),line,font=f2); tw=bb[2]-bb[0]; px=(W-tw)//2-bb[0]; py=yy-bb[1]
    g=Image.new('RGBA',T.size,(0,0,0,0)); ImageDraw.Draw(g).text((px,py),line,font=f2,fill=PINK+(255,),stroke_width=26,stroke_fill=PINK+(255,))
    T.alpha_composite(g.filter(ImageFilter.GaussianBlur(20))); T.alpha_composite(g.filter(ImageFilter.GaussianBlur(8)))
    d.text((px,py),line,font=f2,fill=(255,255,255,255),stroke_width=16,stroke_fill=DARK+(255,))
    m=Image.new('L',T.size,0); ImageDraw.Draw(m).text((px,py),line,font=f2,fill=255,stroke_width=6,stroke_fill=255)
    m2=Image.new('L',T.size,0); ImageDraw.Draw(m2).text((px,py),line,font=f2,fill=255)
    grad=Image.new('RGBA',T.size); gd=ImageDraw.Draw(grad)
    for r in range(bb[3]-bb[1]+20):
        t=r/(bb[3]-bb[1]+20); c=tuple(int(a+(b-a)*t) for a,b in zip((255,120,220),(255,30,120)))
        gd.line([(0,py+bb[1]+r-10),(W,py+bb[1]+r-10)],fill=c+(255,))
    wl=Image.new('RGBA',T.size,(0,0,0,0)); wl.paste((255,255,255,255),(0,0),m); T.alpha_composite(wl)
    pl=Image.new('RGBA',T.size,(0,0,0,0)); pl.paste(grad,(0,0),m2); T.alpha_composite(pl)
    yy+=bb[3]-bb[1]+30
# turkuaz şerit
f3=fit(sp['n_rib'],84,760); bb=d.textbbox((0,0),sp['n_rib'],font=f3); tw=bb[2]-bb[0]; th=bb[3]-bb[1]
rw=tw+90; rx=(W-rw)//2; ry=yy+16; sk=22
R=Image.new('RGBA',T.size,(0,0,0,0)); rd=ImageDraw.Draw(R)
rd.polygon([(rx+sk,ry),(rx+rw+sk,ry),(rx+rw-sk,ry+th+44),(rx-sk,ry+th+44)],fill=TEAL+(255,))
T.alpha_composite(glow(R,12,1))
d.polygon([(rx+sk,ry),(rx+rw+sk,ry),(rx+rw-sk,ry+th+44),(rx-sk,ry+th+44)],outline=DARK+(255,),width=7)
d.text(((W-tw)//2-bb[0],ry+22-bb[1]),sp['n_rib'],font=f3,fill=DARK+(255,))
yy=ry+th+60
T=T.crop((0,0,W,yy+30)).rotate(5,resample=Image.BICUBIC,expand=True)
bg.alpha_composite(T,((W-T.width)//2,int(sp.get('n_y',280))))
# logo çıkartması (sağ alt, 3:4 güvenli alanın içinde)
lg=Image.open(os.environ.get('LOGO',ROOT+'/logo_kiraathane/logo_artoz_stili.png')).convert('RGBA')
lw=int(sp.get('n_logo_w',230)); lg=lg.resize((lw,round(lg.height*lw/lg.width)),Image.LANCZOS).rotate(-8,resample=Image.BICUBIC,expand=True)
sh=Image.new('RGBA',lg.size,(0,0,0,0)); sh.putalpha(lg.getchannel('A').point(lambda v:int(v*0.6)))
bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)),(W-lg.width-30+8,1680-lg.height-20+10))
bg.alpha_composite(lg,(W-lg.width-30,1680-lg.height-20))
bg.convert('RGB').save(sp['out'],quality=93)
print(sp['out'])
