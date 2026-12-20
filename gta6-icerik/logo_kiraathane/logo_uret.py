import math,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
F='/home/user/slicers/gta6-icerik/fonts/'
OUT='/home/user/slicers/gta6-icerik/logo_kiraathane/'
SS=2; S=1080*SS
PINK=(255,46,136); ORANGE=(255,158,44); PURPLE=(120,40,170); NIGHT=(22,8,40); TEAL=(33,230,193); AMBER=(214,74,18)
def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def vgrad(w,h,stops):
    im=Image.new('RGB',(w,h)); d=ImageDraw.Draw(im)
    for y in range(h):
        t=y/(h-1)
        for i in range(len(stops)-1):
            if stops[i][0]<=t<=stops[i+1][0]:
                u=(t-stops[i][0])/(stops[i+1][0]-stops[i][0]); c=lerp(stops[i][1],stops[i+1][1],u); break
        d.line([(0,y),(w,y)],fill=c)
    return im
def glow(layer,r,k=2):
    g=layer.filter(ImageFilter.GaussianBlur(r)); out=layer.copy()
    for _ in range(k): out=Image.alpha_composite(g,out)
    return out
def palm(d,x,y,h,s,col):
    # trunk curved
    pts=[];w0=26*SS*s
    for i in range(41):
        t=i/40; pts.append((x+math.sin(t*1.3)*60*SS*s*(1 if s>0 else -1)*0+ (t**2)*70*SS*s, y-t*h))
    for i in range(40):
        a,b=pts[i],pts[i+1]; w=w0*(1-0.45*i/40); d.line([a,b],fill=col,width=int(abs(w)))
    tx,ty=pts[-1]
    for ang in [-170,-140,-105,-70,-35,-10,20]:
        a=math.radians(ang); L=abs(190*SS*s)
        poly=[]
        for j in range(21):
            t=j/20; r=L*t; droop=(t**2)*90*SS*abs(s)
            px=tx+math.cos(a)*r; py=ty+math.sin(a)*r+droop
            poly.append((px,py))
        up=[];dn=[]
        for j,(px,py) in enumerate(poly):
            t=j/20; wd=math.sin(t*math.pi)*26*SS*abs(s)
            nx,ny=-math.sin(a),math.cos(a)
            up.append((px+nx*wd,py+ny*wd)); dn.append((px-nx*wd,py-ny*wd))
        d.polygon(up+dn[::-1],fill=col)
def emblem(S,bg=True):
    im=Image.new('RGBA',(S,S),(0,0,0,0))
    if bg:
        im=vgrad(S,S,[(0,NIGHT),(0.55,(70,16,90)),(1,(150,30,110))]).convert('RGBA')
    cx=S//2
    # sun with retro stripes
    R=int(330*SS); sy=int(500*SS)
    sun=vgrad(2*R,2*R,[(0,(255,214,80)),(0.45,ORANGE),(1,PINK)]).convert('RGBA')
    m=Image.new('L',(2*R,2*R),0); md=ImageDraw.Draw(m); md.ellipse((0,0,2*R,2*R),fill=255)
    for k in range(6):
        yy=int(R*1.05+k*k*9*SS+k*26*SS); md.rectangle((0,yy,2*R,yy+int((6+k*5)*SS)),fill=0)
    md.rectangle((0,int(R*1.78),2*R,2*R),fill=0)
    sun.putalpha(m)
    sl=Image.new('RGBA',(S,S),(0,0,0,0)); sl.alpha_composite(sun,(cx-R,sy-R))
    im.alpha_composite(glow(sl,40*SS,1))
    # palms
    pl=Image.new('RGBA',(S,S),(0,0,0,0)); pd=ImageDraw.Draw(pl)
    palm(pd,int(250*SS),int(820*SS),int(430*SS),1.0,(30,6,45,255))
    palm(pd,int(830*SS),int(820*SS),int(360*SS),-0.85,(30,6,45,255))
    im.alpha_composite(pl)
    # tea glass (ince belli)
    gl=Image.new('RGBA',(S,S),(0,0,0,0)); gd=ImageDraw.Draw(gl)
    top=int(430*SS); bot=int(760*SS); waist=int(600*SS)
    def wx(y):
        if y<waist: t=(y-top)/(waist-top); return 95*SS-(95*SS-62*SS)*math.sin(t*math.pi/2)
        t=(y-waist)/(bot-waist); return 62*SS+(92*SS-62*SS)*math.sin(t*math.pi/2)
    ys=range(top,bot+1,2*SS)
    left=[(cx-wx(y),y) for y in ys]; right=[(cx+wx(y),y) for y in ys][::-1]
    gd.polygon(left+right,fill=(255,255,255,60))
    tea_top=top+int(45*SS)
    tl=[(cx-wx(y)+7*SS,y) for y in range(tea_top,bot-6*SS,2*SS)]; tr=[(cx+wx(y)-7*SS,y) for y in range(tea_top,bot-6*SS,2*SS)][::-1]
    tea=vgrad(S,S,[(0,(255,120,40)),(0.55,AMBER),(0.75,(150,30,10)),(1,(120,20,10))]).convert('RGBA')
    tm=Image.new('L',(S,S),0); ImageDraw.Draw(tm).polygon(tl+tr,fill=255); tea.putalpha(tm); gl.alpha_composite(tea)
    gd.line(left,fill=(255,255,255,230),width=5*SS); gd.line(right,fill=(255,255,255,230),width=5*SS)
    gd.ellipse((cx-95*SS,top-10*SS,cx+95*SS,top+10*SS),outline=(255,255,255,230),width=4*SS)
    # shine
    gd.line([(cx-60*SS,top+70*SS),(cx-42*SS,waist-20*SS)],fill=(255,255,255,140),width=8*SS)
    # saucer
    gd.ellipse((cx-170*SS,bot-18*SS,cx+170*SS,bot+38*SS),fill=(255,255,255,255))
    gd.ellipse((cx-150*SS,bot-10*SS,cx+150*SS,bot+22*SS),fill=(230,40,120,255))
    gd.ellipse((cx-100*SS,bot-6*SS,cx+100*SS,bot+12*SS),fill=(255,255,255,255))
    im.alpha_composite(gl)
    # steam neon teal
    st=Image.new('RGBA',(S,S),(0,0,0,0)); sd=ImageDraw.Draw(st)
    for off in (-40,0,40):
        pts=[(cx+off*SS+math.sin(t/12*math.pi*2)*16*SS, top-30*SS-t*9*SS) for t in range(13)]
        sd.line(pts,fill=TEAL+(255,),width=9*SS,joint='curve')
    im.alpha_composite(glow(st,14*SS,2))
    return im
def text_layer(S,w,h,y0):
    L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L)
    A=ImageFont.truetype(F+'Anton-Regular.ttf',int(210*SS)); P=ImageFont.truetype(F+'Pacifico-Regular.ttf',int(118*SS))
    t='GTA'; bb=d.textbbox((0,0),t,font=A); tw=bb[2]-bb[0]
    # GTA: white with pink outline glow
    g=Image.new('RGBA',(w,h),(0,0,0,0)); gd=ImageDraw.Draw(g)
    gd.text(((w-tw)//2-bb[0],y0),t,font=A,fill=PINK+(255,),stroke_width=14*SS,stroke_fill=PINK+(255,))
    L.alpha_composite(glow(g,22*SS,2))
    d.text(((w-tw)//2-bb[0],y0),t,font=A,fill=(255,255,255,255),stroke_width=6*SS,stroke_fill=(40,8,60,255))
    t2='Kıraathanesi'; bb2=d.textbbox((0,0),t2,font=P); tw2=bb2[2]-bb2[0]
    y1=y0+int(228*SS)
    g2=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(g2).text(((w-tw2)//2-bb2[0],y1),t2,font=P,fill=TEAL+(255,),stroke_width=8*SS,stroke_fill=TEAL+(255,))
    L.alpha_composite(glow(g2,18*SS,2))
    d.text(((w-tw2)//2-bb2[0],y1),t2,font=P,fill=(255,255,255,255),stroke_width=4*SS,stroke_fill=(20,60,70,255))
    return L
# 1) profil logosu (kare, daire güvenli)
im=emblem(S)
# karartma alt kısma, yazı için
sh=vgrad(S,S,[(0,(0,0,0)),(0.6,(0,0,0)),(1,(10,0,20))]).convert('L').point(lambda v: min(255,int(v*0)))
im.alpha_composite(text_layer(S,S,S,int(650*SS))) if False else None
# yazıyı daire içine sığdırmak için emblemi küçült
base=vgrad(S,S,[(0,NIGHT),(0.6,(70,16,90)),(1,(150,30,110))]).convert('RGBA')
em=emblem(S,bg=False).resize((int(S*0.72),int(S*0.72)),Image.LANCZOS)
base.alpha_composite(em,((S-em.width)//2,int(-10*SS)))
base.alpha_composite(text_layer(S,S,S,int(545*SS)))
base.convert('RGB').resize((1080,1080),Image.LANCZOS).save(OUT+'profil_logo.png')
# daire önizleme
pv=base.resize((1080,1080),Image.LANCZOS); m=Image.new('L',(1080,1080),0); ImageDraw.Draw(m).ellipse((0,0,1080,1080),fill=255)
c=Image.new('RGBA',(1080,1080),(255,255,255,255)); c.paste(pv,(0,0),m); c.convert('RGB').save(OUT+'_daire_onizleme.png')
# 2) video filigranı (şeffaf, yatay)
W2,H2=1400*SS//2*2,560*SS
wm=Image.new('RGBA',(W2,H2),(0,0,0,0))
em2=emblem(S,bg=False).resize((H2,H2),Image.LANCZOS); wm.alpha_composite(em2,(0,0))
tl2=text_layer(S,S,S,int(330*SS)).crop((0,int(300*SS),S,int(300*SS)+H2))
tl2=tl2.crop(tl2.getbbox()); r=min((W2-H2-20*SS)/tl2.width,H2*0.95/tl2.height); tl2=tl2.resize((int(tl2.width*r),int(tl2.height*r)),Image.LANCZOS)
wm.alpha_composite(tl2,(H2,(H2-tl2.height)//2))
wm=wm.crop(wm.getbbox()); wm=wm.resize((wm.width//SS,wm.height//SS),Image.LANCZOS); wm.save(OUT+'filigran_seffaf.png')
print('ok',wm.size)
