# GTA Kıraathanesi logosu - Artoz Lab stili (VI zemin + balon harfler + çarpı gözlü surat + çay bardağı ı)
import math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/user/slicers/gta6-icerik/'
OUT=R+'logo_kiraathane/'
SS=2; W,H=1300*SS,1000*SS
CH=lambda s: ImageFont.truetype(R+'fonts/Chewy-Regular.ttf',int(s*SS))
DARK=(59,10,79,255); BORDER=(90,26,122,255)
def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(len(a)))
def vgrad(w,h,stops):
    im=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(im)
    for y in range(h):
        t=y/(h-1)
        for i in range(len(stops)-1):
            if stops[i][0]<=t<=stops[i+1][0]:
                c=lerp(stops[i][1],stops[i+1][1],(t-stops[i][0])/(stops[i+1][0]-stops[i][0])); break
        d.line([(0,y),(w,y)],fill=c)
    return im
def palm(d,x,y,h,s,col):
    pts=[(x+(i/40)**2*70*SS*s,y-i/40*h) for i in range(41)]
    for i in range(40): d.line([pts[i],pts[i+1]],fill=col,width=int(22*SS*abs(s)*(1-0.4*i/40)))
    tx,ty=pts[-1]
    for ang in [-170,-140,-105,-70,-35,-10,20]:
        a=math.radians(ang); L=170*SS*abs(s); up=[];dn=[]
        for j in range(21):
            t=j/20; px=tx+math.cos(a)*L*t; py=ty+math.sin(a)*L*t+t*t*80*SS*abs(s)
            wd=math.sin(t*math.pi)*24*SS*abs(s); nx,ny=-math.sin(a),math.cos(a)
            up.append((px+nx*wd,py+ny*wd)); dn.append((px-nx*wd,py-ny*wd))
        d.polygon(up+dn[::-1],fill=col)
im=Image.new('RGBA',(W,H),(0,0,0,0))
# --- VI zemin ---
V=[(20,20),(330,20),(500,560),(670,20),(900,20),(570,980),(420,980)]
I=[(930,20),(1280,20),(1280,980),(930,980)]
mask=Image.new('L',(W,H),0); md=ImageDraw.Draw(mask)
for p in (V,I): md.polygon([(x*SS,y*SS) for x,y in p],fill=255)
fill=vgrad(W,H,[(0,(70,110,230,255)),(0.3,(170,70,210,255)),(0.62,(255,80,160,255)),(1,(255,175,70,255))])
pl=Image.new('RGBA',(W,H),(0,0,0,0)); pd=ImageDraw.Draw(pl)
for x,y,h,s in [(160,760,520,1.0),(380,700,420,-0.8),(760,820,560,0.9),(1100,760,600,-1.0),(1230,600,380,0.7)]:
    palm(pd,x*SS,y*SS,h*SS,s,(120,30,140,70))
fill.alpha_composite(pl)
# damalı şerit (Artoz logosundaki gibi)
ck=Image.new('RGBA',(W,H),(0,0,0,0)); cd=ImageDraw.Draw(ck); sq=22*SS
for r in range(int(150*SS)//sq, int(600*SS)//sq):
    for c in range(3):
        if (r+c)%2==0: cd.rectangle((870*SS+c*sq,r*sq,870*SS+(c+1)*sq,(r+1)*sq),fill=(40,40,40,255))
        else: cd.rectangle((870*SS+c*sq,r*sq,870*SS+(c+1)*sq,(r+1)*sq),fill=(235,235,235,255))
fill.alpha_composite(ck)
bg=Image.new('RGBA',(W,H),(0,0,0,0)); bg.paste(fill,(0,0),mask)
# çerçeve: koyu mor dış + turuncu iç çizgi
edge=mask.filter(ImageFilter.MaxFilter(2*18*SS+1))
frame=Image.new('RGBA',(W,H),BORDER); frame.putalpha(edge)
inner=mask.filter(ImageFilter.MinFilter(2*8*SS+1)); ring=Image.new('L',(W,H),0)
ring.paste(mask,(0,0)); ring=Image.composite(Image.new('L',(W,H),0),ring,inner)
orange=Image.new('RGBA',(W,H),(255,170,60,255)); orange.putalpha(ring)
im.alpha_composite(frame); im.alpha_composite(bg); im.alpha_composite(orange)
# --- balon yazı ---
def bubble_text(layer,items,stroke=22):
    # items: list of (kind,x,y,data)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); st=Image.new('RGBA',(W,H),(0,0,0,0)); tx=Image.new('L',(W,H),0)
    ds=ImageDraw.Draw(sh); dt=ImageDraw.Draw(st); dx=ImageDraw.Draw(tx)
    for kind,x,y,data in items:
        if kind=='t':
            txt,f=data
            ds.text((x+10*SS,y+12*SS),txt,font=f,fill=(40,0,50,200),stroke_width=stroke*SS,stroke_fill=(40,0,50,200))
            dt.text((x,y),txt,font=f,fill=DARK,stroke_width=stroke*SS,stroke_fill=DARK)
            dx.text((x,y),txt,font=f,fill=255)
        elif kind=='c':  # daire (surat)
            r=data
            ds.ellipse((x-r-stroke*SS+10*SS,y-r-stroke*SS+12*SS,x+r+stroke*SS+10*SS,y+r+stroke*SS+12*SS),fill=(40,0,50,200))
            dt.ellipse((x-r-stroke*SS,y-r-stroke*SS,x+r+stroke*SS,y+r+stroke*SS),fill=DARK)
            dx.ellipse((x-r,y-r,x+r,y+r),fill=255)
        elif kind=='r':  # yuvarlak dikdörtgen (a sapı)
            x1,y1,x2_,y2_=data; rr=(x2_-x1)//2
            ds.rounded_rectangle((x1-stroke*SS+10*SS,y1-stroke*SS+12*SS,x2_+stroke*SS+10*SS,y2_+stroke*SS+12*SS),rr+stroke*SS,fill=(40,0,50,200))
            dt.rounded_rectangle((x1-stroke*SS,y1-stroke*SS,x2_+stroke*SS,y2_+stroke*SS),rr+stroke*SS,fill=DARK)
            dx.rounded_rectangle((x1,y1,x2_,y2_),rr,fill=255)
        elif kind=='p':  # poligon (bardak)
            pts=data
            ds.polygon([(a+10*SS,b+12*SS) for a,b in pts],fill=(40,0,50,200)); 
            ds.line(pts+[pts[0]],fill=(40,0,50,200),width=2*stroke*SS)
            dt.polygon(pts,fill=DARK); dt.line(pts+[pts[0]],fill=DARK,width=2*stroke*SS,joint='curve')
            dx.polygon(pts,fill=255)
    layer.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4*SS))); layer.alpha_composite(st)
    wf=vgrad(W,H,[(0,(255,255,255,255)),(0.5,(250,250,252,255)),(1,(200,200,215,255))])
    # parlak beyaz: her satır için ayrı degrade yerine genel + hafif alt gölge
    wl=Image.new('RGBA',(W,H),(0,0,0,0)); wl.paste(wf,(0,0),tx); layer.alpha_composite(wl)
    return tx
L=Image.new('RGBA',(W,H),(0,0,0,0))
# satır 1: "gt" + surat(a)
F1=CH(430); d=ImageDraw.Draw(L)
gt_w=d.textbbox((0,0),'gt',font=F1)[2]; r=118*SS
x0=(W-(gt_w+2*r+30*SS+40*SS))//2; y0=60*SS
bb=d.textbbox((x0,y0),'gt',font=F1)
cx=x0+gt_w+r+30*SS; cy=bb[3]-r-95*SS
# satır 2: "k" + bardak(ı) + "raathanesi"
F2=CH(250); k_w=d.textbbox((0,0),'k',font=F2)[2]; rest='raathanesi'; rw=d.textbbox((0,0),rest,font=F2)[2]
gw=84*SS; gap=14*SS; tot=k_w+gap+gw+gap+rw
x2=(W-tot)//2; y2=560*SS
bb2=d.textbbox((x2,y2),'k',font=F2); base=bb2[3]; xh=d.textbbox((0,0),'r',font=F2)
gtop=base-int(150*SS); gx=x2+k_w+gap+gw//2
def gw_at(t): return gw/2*(1-0.33*math.sin(t*math.pi))
glass=[(gx-gw_at(t),gtop+t*(base-gtop)) for t in [i/20 for i in range(21)]]+[(gx+gw_at(t),gtop+t*(base-gtop)) for t in [i/20 for i in range(20,-1,-1)]]
stem=(cx+r-62*SS,cy-r+6*SS,cx+r+28*SS,cy+r)
tx=bubble_text(L,[('t',x0,y0,('gt',F1)),('r',0,0,stem),('c',cx,cy,r),('t',x2,y2,('k',F2)),('p',0,0,glass),('t',x2+k_w+2*gap+gw,y2,(rest,F2))])
im.alpha_composite(L)
dd=ImageDraw.Draw(im)
# surat: çarpı gözler + gülüş (Artoz stili)
e=30*SS; lw=12*SS
for ex in (cx-48*SS,cx+48*SS):
    ey=cy-35*SS; dd.line([(ex-e/2,ey-e/2),(ex+e/2,ey+e/2)],fill=DARK,width=lw); dd.line([(ex-e/2,ey+e/2),(ex+e/2,ey-e/2)],fill=DARK,width=lw)
dd.chord((cx-60*SS,cy-5*SS,cx+60*SS,cy+80*SS),0,180,fill=DARK)
dd.chord((cx-44*SS,cy+5*SS,cx+44*SS,cy+50*SS),0,180,fill=(255,255,255,255))
# bardağın içine çay
tea=vgrad(W,H,[(0,(255,140,50,255)),(1,(170,40,15,255))])
tm=Image.new('L',(W,H),0); ImageDraw.Draw(tm).polygon([(gx-gw_at(t)+9*SS,gtop+28*SS+t*(base-gtop-38*SS)) for t in [i/20 for i in range(21)]]+[(gx+gw_at(t)-9*SS,gtop+28*SS+t*(base-gtop-38*SS)) for t in [i/20 for i in range(20,-1,-1)]],fill=255)
tl=Image.new('RGBA',(W,H),(0,0,0,0)); tl.paste(tea,(0,0),tm); im.alpha_composite(tl)
# buhar (ı'nın noktası yerine)
for off in (-16,16):
    pts=[(gx+off*SS+math.sin(t/8*math.pi*2)*8*SS, gtop-25*SS-t*7*SS) for t in range(9)]
    dd.line(pts,fill=DARK,width=26*SS,joint='curve'); dd.line(pts,fill=(255,255,255,255),width=10*SS,joint='curve')
im=im.crop(im.getbbox())
out=im.resize((im.width//SS,im.height//SS),Image.LANCZOS)
out.save(OUT+'logo_artoz_stili.png')
sm=out.copy(); sm.thumbnail((420,420)); sm.save(OUT+'filigran_artoz_stili.png')
# profil (kare, daire güvenli)
P=1080; pr=Image.new('RGBA',(P,P),(28,8,44,255))
g=vgrad(P,P,[(0,(28,8,44,255)),(1,(90,20,90,255))]); pr.alpha_composite(g)
c=out.copy(); c.thumbnail((int(P*0.80),int(P*0.80)),Image.LANCZOS); pr.alpha_composite(c,((P-c.width)//2,(P-c.height)//2))
pr.convert('RGB').save(OUT+'profil_artoz_stili.png')
m=Image.new('L',(P,P),0); ImageDraw.Draw(m).ellipse((0,0,P,P),fill=255)
pv=Image.new('RGB',(P,P),'white'); pv.paste(pr.convert('RGB'),(0,0),m); pv.save(OUT+'_daire_artoz_stili.png')
print(out.size)
