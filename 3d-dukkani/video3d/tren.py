"""Babam da Çocukmuş: tavan arasında bulunan eski tren, basılan tekerlek ve yeniden çocuk olan baba (Blender/Cycles).
Kullanım: python tren.py <doku_klasörü> <kare_klasörü> [kare,...]      Doku: outfit800.ttf, tren.png (marka/cizim-tren.png)
"""
from film import *
T = dict(yorgun=0, tavan=3.3, teker=7.0, olc=11.4, ciz=13.3, baski=16.0, kapi=20.7, durdu=24.0, cuf=28.0, yemek=32.3, cocuk=37.2, son=42.0)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]
KER = insan('ker', .72, '#E3A32C', '#FFF4E2', '#3A251A', 'kerem'); ANN = insan('ann', 1.0, '#B8567A', '#FFF1DC', '#5A3520', 'anne'); BABA = insan('baba', 1.12, '#5E86BE', '#F6EEDF', '#2F2320', 'genc', TEN2); COC = insan('coc', .74, '#5E86BE', '#F6EEDF', '#2F2320', 'genc', TEN2)
KRV = mat('kravat', '#C8413A', 0, .7)
for P in (BABA, COC): birles([kure(KRV, .2, (0,-1.18,3.78), (1.1,.8,.9), seg=20), boru(KRV, [(0,-1.25,3.6),(.03,-1.52,2.9),(.05,-1.78,2.1)], .17), koni(KRV, .02, .24, .34, (.055,-1.82,1.86), (.15,0,0), v=20)], 'kravat_g', P[0])
# ---------- TREN (+x'e gider, tekerlek alt noktası z=0)
KIR = mat('kir', '#C9473B', 0, .45); LAC = mat('lac', '#2F5D8C', 0, .45); SAR = mat('sar', '#E9B44C', 0, .45); KOYU = mat('koyu', '#3B2E2A', 0, .5); TKT = mat('tkt', '#8A5A35', 0, .6); YENI = mat('yeni', '#F26B2A', 0, .35); PIR = mat('pir', '#D9A441', .8, .3); R_ = .46
def teker(m, r=R_, h=.2, kirik=False, ata=None, loc=(0,0,0)):
    n = 8; g = [koni(PIR if m is not YENI else m, .13, .13, h*1.5, rot=DIK, v=24)]
    if kirik: g += [boru(m, [(r*.88*math.cos(a),0,r*.88*math.sin(a)) for a in [.9+3.5*q/24 for q in range(25)]], r*.13, 8, False)]+[kutu(m, (r*.1,h*.5,r*.82), (r*.42*math.sin(a),0,r*.42*math.cos(a)), (0,a,0), bev=.01) for a in (-2.6,-1.9,-1.1,-.3)]
    else: g += [tor(m, r*.88, r*.13, rot=DIK, seg=40)]+[kutu(m, (r*.1,h*.5,r*1.7), (0,0,0), (0,q*2*PI/n,0), bev=.01) for q in range(n//2)]
    return birles(g, 'teker', ata, loc)
def tren(ad):
    A = bos(ad); G = bos(ad+'_u', A)
    birles([kutu(KIR, (3.1,1.0,.32), (0,0,.62), bev=.08), koni(LAC, .5, .5, 1.7, (.5,0,1.25), (0,PI/2,0), v=40), koni(SAR, .53, .53, .14, (1.32,0,1.25), (0,PI/2,0), v=40), koni(SAR, .53, .53, .12, (.3,0,1.25), (0,PI/2,0), v=40), kure(PIR, .2, (1.42,0,1.25), seg=20), koni(KOYU, .16, .27, .62, (.95,0,1.98), v=28), tor(SAR, .26, .06, (.95,0,2.28), seg=28), kure(PIR, .2, (.32,0,1.8), seg=20),
            kutu(KIR, (1.05,1.12,1.25), (-.9,0,1.38), bev=.08), kutu(KOYU, (.55,1.16,.5), (-.9,0,1.62), bev=.06), kutu(LAC, (1.4,1.4,.18), (-.9,0,2.08), bev=.08), koni(KOYU, .02, .3, .5, (1.72,0,.55), (0,-PI/2,0), v=24, sc_=(1,1,1))], ad+'_g', G)
    y = yaz(mat(ad+'yz', '#FFF1DC', 0, .8, em='#FFF1DC', guc=.35), 'MURAT', .62, 0, 0, 0, .05); uygula(y, (PI,0,0), (0,0,.45)); y.parent = G
    TK = {(x, s): teker(TKT, ata=G, loc=(x,s*.58,R_)) for x in (-.92, .92) for s in (-1, 1)}; return A, G, TK
TRN, TG, TK = tren('tren'); KRK = teker(TKT, kirik=True, ata=TG, loc=(.92,-.58,R_)); YNT = teker(YENI, ata=TG, loc=(.92,-.58,R_)); VAG = bos('vagon'); birles([kutu(SAR, (1.9,1.0,.3), (0,0,.6), bev=.08), kutu(LAC, (1.8,.14,.7), (0,-.46,1.05), bev=.05), kutu(LAC, (1.8,.14,.7), (0,.46,1.05), bev=.05), kutu(LAC, (.14,1.0,.7), (-.85,0,1.05), bev=.05), kutu(LAC, (.14,1.0,.7), (.85,0,1.05), bev=.05), koni(KOYU, .06, .06, .7, (1.15,0,.6), (0,PI/2,0), v=12)]+[kure(c, .3, (x,0,1.35), seg=20) for c, x in ((YENI,-.45),(KIR,0),(PIR,.45))], 'vagon_g', VAG); VT = [teker(TKT, r=.36, ata=VAG, loc=(x,s*.55,.36)) for x in (-.55,.55) for s in (-1,1)]
def suru(d, yeni=True):                                       # d: gidilen yol
    for o in list(TK.values())+[KRK, YNT]: o.rotation_euler = (0, d/R_, 0)
    for o in VT: o.rotation_euler = (0, d/.36, 0)
    if yeni is not None: gorunur(TK[(.92,-1)], False); gorunur(KRK, not yeni); gorunur(YNT, yeni)
DMM = mat('duman', '#FFFFFF', 0, 1., em='#FFF6EA', guc=.25); DMN = [kure(DMM, .3, (0,0,0), seg=20) for _ in range(26)]
def duman(t, p, v=(0,0), gor=True):                           # bacadan yükselen pofuduk duman
    for k, o in enumerate(DMN): q = (t*.75+k/9) % 1; o.hide_render = not gor or q < .04 or k > 8; o.location = (p[0]+v[0]*q+.14*math.sin(k*2+q*5), p[1]+v[1]*q, p[2]+1.9*q); o.scale = ((.25+1.15*q)*(1-q**4),)*3
# ---------- ODA
ODA, DVM = oda('oda', '#E9CDA6'); hali(ODA, '#8E4A5B', '#FFE9C9', 5.8, (0,-1.6,0)); HOL = isik_bul('hol', '#FFD9A0', .55); KPR = mat('kapi_r', '#FBF3E2', 0, .5); KPM = mat('kapi_m', '#7FA08E', 0, .55)
duzlem(HOL, 3.9, 8.4, (0,YD-.02,4.2), ODA); birles([kutu(KPR, (.5,.5,8.5), (s*2.15,YD-.08,4.25), bev=.08) for s in (-1, 1)]+[kutu(KPR, (4.8,.5,.55), (0,YD-.08,8.75), bev=.08)], 'kasa', ODA)
KAN = bos('kanat', ODA, (-1.92,YD-.22,0)); birles([kutu(KPM, (3.8,.22,8.4), (1.9,0,4.2), bev=.06)]+[kutu(KPR, (2.6,.1,2.9), (1.9,-.1,z), bev=.05) for z in (2.3,6.1)]+[kure(PIR, .24, (3.4,-.3,4.2), seg=24), koni(PIR, .09, .09, .3, (3.4,-.15,4.2), DIK, v=14)], 'kanat_g', KAN)
birles([kutu(AH, (.3,.16,1.8), (x,YD-.05,9.6-.0), bev=.03) for x in ()]+[kutu(AH, (2.2,.2,2.7), (4.6,YD-.06,6.9), bev=.08), kutu(mat('tab', '#F4D9A8', 0, .9), (1.8,.24,2.3), (4.6,YD-.09,6.9), bev=.03), kure(mat('tb1', '#E8804A', 0, .8), .5, (4.6,YD-.18,7.2), (1,.06,1)), kutu(AH, (1.9,.2,1.9), (-4.5,YD-.06,7.2), bev=.08), kutu(mat('tb2', '#9CC3C9', 0, .9), (1.5,.24,1.5), (-4.5,YD-.09,7.2), bev=.03)], 'tablo', ODA)
KLT = mat('koltuk', '#6F8F86', 0, .95); KOL = bos('koltuk', None, (.6,1.2,0)); birles([kutu(KLT, (6.6,3.0,1.7), (0,.2,.95), bev=.4), kutu(KLT, (6.6,1.0,5.0), (0,1.7,2.7), bev=.45)]+[kutu(KLT, (.95,3.0,2.7), (s*3.4,.1,1.6), bev=.38) for s in (-1, 1)]+[kutu(mat('yast', '#E8B04A', 0, .95), (1.6,.6,1.6), (-2.3,.7,2.6), (-.25,.2,0), bev=.28)], 'koltuk_g', KOL)
LMB = bos('lamba', None, (4.9,2.4,0)); LM = isik_bul('abajur', '#FFD08A', 1.3); birles([koni(PIR, .8, .8, .15, (0,0,.1), v=30), koni(PIR, .08, .08, 6.0, (0,0,3.0), v=14), koni(LM, 1.15, .7, 1.3, (0,0,6.5), v=36)], 'lamba_g', LMB)
CNT = bos('canta'); DER = mat('deri', '#7A4B2D', 0, .55); birles([kutu(DER, (1.9,.62,1.35), (0,0,.68), bev=.14), kutu(mat('deri2', '#5E3820', 0, .55), (1.94,.66,.5), (0,0,1.12), bev=.12), kutu(PIR, (.3,.1,.24), (0,-.34,.88), bev=.03), boru(DER, [(-.4,0,1.35),(-.32,0,1.66),(.32,0,1.66),(.4,0,1.35)], .08)], 'canta_g', CNT)
RAY = bos('ray', None, (0,-2.3,.1)); RR = 2.75; birles([tor(mat('cel', '#B9BEC4', .7, .35), RR+s*.42, .05, (0,0,.12), seg=90) for s in (-1, 1)]+[kutu(AH, (1.35,.24,.09), (RR*math.cos(a),RR*math.sin(a),.05), (0,0,a), bev=.02) for a in [2*PI*q/30 for q in range(30)]], 'ray_g', RAY)
# ---------- TAVAN ARASI
TVN = bos('tavan'); TA = ahsap('tavan_a', '#8A5B38', '#A9754A'); kutu(ZEM, (40,40,1), (0,-6,-.5), bev=.05).parent = TVN; birles([kutu(TA, (30,.4,26), (0,5.6,8), bev=0)]+[kutu(TA, (16,30,.4), (s*4.9,-6,7.2), (0,s*math.radians(50),0), bev=0) for s in (-1, 1)]+[kutu(AH, (15,.5,.5), (s*4.65,y,6.95), (0,s*math.radians(50),0), bev=.06) for s in (-1, 1) for y in (4.6,.4,-3.8)]+[kutu(AH, (6.4,.5,.5), (0,4.6,8.6), bev=.06)], 'cati', TVN).visible_shadow = False
GT, *_ = gok_mat('gokt', '#FFF0CF', '#FFD58F', 1.6, 5, 9); o = koni(GT, 1.25, 1.25, .1, (0,5.3,6.2), DIK, v=60); o.parent = TVN; birles([tor(CER, 1.35, .2, (0,5.25,6.2), DIK, seg=60), kutu(CER, (.14,.2,2.6), (0,5.2,6.2), bev=.03), kutu(CER, (2.6,.2,.14), (0,5.2,6.2), bev=.03)], 'yuv', TVN)
KRT = mat('karton', '#C79A66', 0, .95); birles([kutu(KRT, (2.4,2.0,1.9), (-4.0,2.6,.95), (0,0,.2), bev=.05), kutu(KRT, (1.8,1.6,1.4), (-3.8,2.6,2.6), (0,0,-.15), bev=.05), kutu(mat('bant', '#E7CFA0', 0, .7), (.4,2.04,1.94), (-4.0,2.6,.95), (0,0,.2), bev=.03), kutu(KRT, (2.2,2.0,1.6), (4.1,2.8,.8), (0,0,-.3), bev=.05), kure(YENI, .75, (3.9,2.6,2.3), seg=36), tor(KRV, .76, .07, (3.9,2.6,2.3), (.4,.3,0)), kutu(DER, (2.4,.8,1.7), (2.6,3.9,.85), (0,.0,.15), bev=.15)], 'esya', TVN)
SND = bos('sandik', TVN, (0,-3.3,0)); birles([kutu(AH, (4.0,.22,1.7), (0,-1.1,.85), bev=.06), kutu(AH, (4.0,.22,1.7), (0,1.1,.85), bev=.06), kutu(AH, (.22,2.3,1.7), (-1.9,0,.85), bev=.06), kutu(AH, (.22,2.3,1.7), (1.9,0,.85), bev=.06), kutu(AH, (3.8,2.2,.2), (0,0,.15), bev=.03)]+[kutu(PIR, (.24,.1,1.74), (x,-1.2,.85), bev=.03) for x in (-1.4,1.4)]+[kutu(PIR, (.5,.14,.5), (0,-1.22,1.35), bev=.05)]+[kutu(c, (1.3,.9,.6), (x,.2,1.2), (0,.1*x,x), bev=.25) for c, x in ((mat('bz1', '#9FB9C9', 0, .95),-1.0),(mat('bz2', '#E3C9A0', 0, .95),.9))], 'sandik_g', SND)
OTK = bos('oturak', TVN, (0,-1.1,0)); birles([kutu(KRT, (2.5,1.9,1.0), (0,0,.5), bev=.05), kutu(bpy.data.materials['bant'], (.4,1.94,1.03), (0,0,.5), bev=.03)], 'oturak_g', OTK)   # çocuğun bastığı koli
TOZ = Kar(150, .022); TOZ.o.data.materials[0] = isik_bul('toz', '#FFE7B0', 1.2)
# ---------- MASA
MSA = masa(None); KGT, KGE = kagit('kagit_o', 'tren.png', 3.3, 4.03, (0,-6.4,2.5)); EL = kol_on('el_ciz', bpy.data.materials['annk'], TEN, [(.25,-.35,.12),(1.1,-1.7,.75),(1.9,-3.6,1.6)], True)
KMP = bos('kumpas'); CEL = mat('celik', '#C9CED4', .75, .3); birles([kutu(CEL, (3.6,.3,.09), (.9,.0,0), bev=.02), kutu(CEL, (.3,1.5,.1), (-.62,-.65,0), bev=.03)], 'kmp_g', KMP); KMC = bos('kmc', KMP); birles([kutu(CEL, (.3,1.5,.1), (.15,-.65,0), bev=.03), kutu(YENI, (.95,.44,.14), (.45,0,.01), bev=.04)], 'kmc_g', KMC)
BAS = bos('basilan'); BM = baski('bm', '#F26B2A', 'bas', .35, lh=.05); ic_dolu(BM, '#F26B2A', .7); g = [torna(BM, [(.82,0),(1.0,0),(1.03,.03),(1.03,.31),(1.0,.34),(.82,.34),(.82,0)], 72), torna(BM, [(.10,0),(.30,0),(.30,.40),(.10,.40),(.10,0)], 40)]+[kutu(BM, (.60,.12,.24), (.57*math.cos(a),.57*math.sin(a),.14), (0,0,a), bev=.01) for a in [q*PI/4 for q in range(8)]]; birles(g, 'bas_g', BAS)
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f
YOL = dict(yorgun=[(0,.2,0,3.9,13.0,-6,5,18),(3.3,.1,0,3.8,11.0,-1,5,18)],
           tavan=[(0,0,-2.5,3.9,12.0,8,9,18),(3.7,0,-2.5,4.0,9.2,2,8,16)],
           teker=[(0,.35,-3.4,2.5,6.2,16,8,10),(1.7,.55,-3.4,2.35,5.2,8,6,10),(2.5,.0,-3.4,2.5,5.8,0,5,12),(4.4,.0,-3.4,2.6,5.0,0,5,12)],
           olc=[(0,.0,-5,3.9,10.0,-6,20,12),(1.9,.0,-5,3.8,9.2,-2,20,12)],
           ciz=[(0,0,-7.1,2.5,7.8,0,76,14),(2.7,0,-7.0,2.5,7.0,0,74,14)],
           baski=[(0,0,-6.6,3.3,5.4,-14,38,6),(2.6,0,-6.6,3.5,6.0,-5,31,6),(4.7,.05,-5.0,4.2,10.6,3,12,7)],
           kapi=[(0,-.3,-1.0,3.2,10.6,8,7,18),(3.3,-.1,-1.0,3.0,9.4,2,7,18)],
           durdu=[(0,.1,1.0,4.4,11.6,0,1,18),(1.6,.1,1.0,4.6,10.2,0,1,18),(4.0,.1,.5,3.9,10.0,-3,3,18)],
           cuf=[(0,.15,-1.5,3.1,10.8,-9,8,16),(4.3,.15,-1.5,3.2,9.8,3,8,16)],
           yemek=[(0,0,-1.6,3.6,13.8,6,16,24),(4.9,0,-1.6,3.5,12.6,-4,15,24)],
           cocuk=[(0,.1,-1.8,3.0,11.6,-4,12,18),(1.7,.05,-1.8,2.9,10.2,0,11,18),(4.8,0,-1.8,2.8,9.6,2,10,18)])
def aksam(): mod('lambali'); IS['ana'].energy = 3000; IS['dolgu'].energy = 1500; BG.inputs[1].default_value = .5
TK0 = TK[(-.92,-1)]
goster = gosterici([KER[0], ANN[0], BABA[0], COC[0], TRN, VAG, ODA, TVN, KOL, LMB, CNT, RAY, MSA, KGT, EL, KMP, YAZ, BAS, TOZ.o]+DMN)
def halka(a, z=.24):                                          # tren ve vagon rayda: a tren açısı
    for o, d, s in ((TRN, 0, .62), (VAG, -.62, .62)): b = a+d; serbest(o, (RR*math.cos(b), -2.3+RR*math.sin(b), z), (0,0,b+PI/2), s)
    suru(a*RR/.62)
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); nk.energy = 0; NOK.location = (0,-5,6); f = None; kr = kirpik(t); kp = kirpik(t, 1.3); bas = 999; KAN.rotation_euler.z = 0; KAN.rotation_euler.x = 0; kon = (u*3.2) % 1 < .55; TG.rotation_euler = (0,0,0); TG.location = (0,0,0); TK0.parent = TG; TK0.location = (-.92,-.58,R_); TK0.scale = (1,)*3
    if ad == 'yorgun':
        aksam(); goster(ODA, KOL, LMB, BABA[0], KER[0], CNT); nk.energy = 160; nk.color = srgb('#FFC98E')[:3]; NOK.location = (4.2,-2,6.6); n = .03*math.sin(u*2.0); d = ys((u-1.0)/1.2); serbest(CNT, (2.9,-2.2,0), (0,0,-.3), 1.0)
        otur(BABA, 1.0, -.7, t, (.10+.20*d+n,.16*d,-.10), (-.35,-.35), z=.15); yuz(BABA, 'kapali' if u > 1.9 or .5 < u < .7 else 'acik', 'duz', 'kas_uz'); otur(KER, -2.35, -1.5, t, (-.10,.05*math.sin(u*2),.55), (-.5,-.5), rz=.25); yuz(KER, 'kapali' if kr else 'acik', 'duz' if u < 1.8 else 'uz', 'kas_uz')
    elif ad == 'tavan':
        mod('lambali'); IS['ana'].energy = 2300; IS['arka'].energy = 0; goster(TVN, KER[0], TRN, TOZ.o); nk.energy = 420; nk.color = srgb('#FFE0A8')[:3]; NOK.location = (0,2.5,6.2); e = ys((u-.9)/1.1); suru(0, False); z = .9+1.35*e; serbest(TRN, (0,-3.05,z), (.0,-.06*math.sin(u*3)*e,-.12*e), .92)
        OTK.scale.z = 1.35; otur(KER, 0, -1.35, t, (.34-.30*e,0,.10*math.sin(u*2)*e), (-.85-.35*e,-.85-.35*e), z=1.35); yuz(KER, 'saskin' if u > 1.1 and u < 2.8 else ('mutlu' if u >= 2.8 else 'acik'), 'o' if 1.1 < u < 2.6 else 'gul'); TOZ.at(t, (0,-2.2,0), 3.6, 1.0, .5, 7.5, .25)
    elif ad == 'teker':
        mod('lambali'); IS['ana'].energy = 2700; IS['arka'].energy = 0; goster(TVN, KER[0], TRN, TOZ.o); gorunur(SND, False); nk.energy = 300; nk.color = srgb('#FFE0A8')[:3]; NOK.location = (0,2.5,6.2); q = ys((u-1.75)/.6); suru(.35*math.sin(u*2.5)*(u < 1.7), False); s = 1.05; TG.location = (0,0,-1.2*q); serbest(TRN, (0,-3.4,1.15+1.25*q), (-PI/2*q*.98,0,0), s); TG.location = (0,0,-.9*q)
        OTK.scale.z = .35; otur(KER, 0, -1.2, t, (.24-.18*q,.05*math.sin(u*2),0), (-1.25-.30*q,-1.25-.30*q), kz=-.12*q, z=.35); yuz(KER, 'kapali' if kr else ('saskin' if u > 2.6 else 'acik'), 'uz' if u < 1.7 else 'o', 'kas_uz' if u < 1.7 else None); TOZ.at(t, (0,-1.8,0), 2.6, .8, .5, 6, .25)
    elif ad == 'olc':
        mod('yuva'); goster(ODA, MSA, KER[0], ANN[0], TRN, KMP); suru(0, False); serbest(TRN, (-1.5,-5.9,2.48), (0,0,.2), .72); gorunur(TK[(-.92,-1)], False); c = ys((u-.2)/.8); serbest(TK[(-.92,-1)], (1.05,-7.1,2.62), (PI/2,0,0), 1.35); gorunur(TK[(-.92,-1)], True); KMP.location = (1.05,-6.35,2.72); KMP.rotation_euler = (0,0,0); KMP.scale = (1,)*3; KMC.location.x = .47+.7*(1-c)
        otur(ANN, 1.75, -3.0, t, (.20,.05,-.30), (-1.1,-.9), rz=-.1); ANN[2][-1].rotation_euler = (-2.0+.05*math.sin(u*6),0,.55); yuz(ANN, 'kapali' if kp else ('mutlu' if u > 1.2 else 'acik'), 'o' if u < 1.2 else 'gul'); otur(KER, -1.8, -3.1, t, (.22,-.04,.42), (-1.1,-1.1), rz=.1, z=1.05); yuz(KER, 'mutlu' if u > 1.3 else ('kapali' if kr else 'acik'), 'gul')
    elif ad == 'ciz':
        mod('yuva'); goster(ODA, MSA, KGT, EL); KGT.location = (0,-6.4,2.5); nk.energy = 120; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (-2.5,-8,6.5); p = cl((u+.2)/2.3); e = .97-.94*p; KGE.default_value = e if p < 1 else -1; lx = .42*math.sin(u*12)*(1-.35*abs(2*p-1)); g = ys((u-2.15)/.3); EL.location = (lx*3.3+.32, -6.4+(e-.5)*4.03-.4-g*1.2, 2.95+.03*abs(math.sin(u*22)))
    elif ad == 'baski':
        mod('yuva'); goster(ODA, MSA, YAZ, BAS, KER[0], ANN[0]); ks = .33; b0 = 2.48; YAZ.scale = (ks,)*3; YAZ.location = (0,-6.5,b0); by = b0+2.3*ks+.03; p = cl(.08+u/3.5); ty = .8*math.sin(u*4.6)*(1-ys((u-3.25)/.3)); TAB.location.y = ty; j = ys((u-3.45)/.5)
        serbest(BAS, (0,-6.55+ty*ks-.35*j,by+1.45*j), (PI/2*j,0,0), 1.0); BAS.rotation_euler = (PI/2*j, 5.5*(u-3.45)*(u > 3.45), 0) if j >= 1 else (PI/2*j,0,0); L_ = by+.40*p; bas = L_ if p < 1 else 999; KOP.location.z = (L_-b0)/ks+1.42+7.2*ys((u-3.15)/.5); xk = 2.9*math.sin(u*5.3)*(p < 1); YK.location.x = xk; nk.energy = 90; nk.color = srgb('#FFE6C8')[:3]; NOK.location = (xk*ks,-7.9,L_+1.6)
        otur(KER, -2.15, -3.0, t, (.14+.03*math.sin(u*2),.05,.26), (-.9-.9*j,-.9-.9*j), .75); yuz(KER, 'mutlu' if u > 3.7 else ('kapali' if kr else 'acik'), 'gul'); otur(ANN, 2.35, -1.4, t, (.2,-.06,-.30), (-.7,-.5), .1); yuz(ANN, 'mutlu' if u > 3.6 else ('kapali' if kp else 'acik'), 'gul'); f = (0,-6.5+1.5*ys((u-2.8)/1.2),3.6)
    elif ad == 'kapi':
        aksam(); goster(ODA, LMB, KER[0], TRN); nk.energy = 200; nk.color = srgb('#FFC98E')[:3]; NOK.location = (4.2,-2,6.6); e = ys(u/1.9); x = -2.9+3.4*e; suru(x/1.0); serbest(TRN, (x,-1.2,.1), (0,0,0), 1.0); b = ys((u-2.1)/.7); otur(KER, x-2.25-.9*b, -.9+.3*b, t, (.22-.25*b,.0,.75-.55*b), (-1.35+.5*b,-1.35+.5*b), rz=.95*(1-b)+.25*b, z=.08*abs(math.sin(u*7))*(e < 1)); KER[2][-1].rotation_euler = (-.85-1.3*b,0,.55*b) if b > 0 else (-1.35,0,0); yuz(KER, 'mutlu' if 2.3 < u < 2.9 else ('kapali' if kr else 'acik'), 'gul' if u < 2.2 else 'o')
    elif ad == 'durdu':
        aksam(); goster(ODA, LMB, BABA[0], TRN, CNT, KER[0]); nk.energy = 240; nk.color = srgb('#FFC98E')[:3]; NOK.location = (3.6,-2.5,6.6); KAN.rotation_euler.z = -1.75; suru(0); serbest(TRN, (.5,-1.2,.1), (0,0,0), 1.0); b = ys((u-1.75)/.8); g = ys((u-1.1)/.5); y_ = 2.6-.7*ys(u/.8)
        otur(BABA, 0, y_, t, (.06+.30*g*(1-.3*b),.05*math.sin(u*1.7),0), (-.12,-.12-.0), z=0); BABA[2][1].rotation_euler = (-.12-.35*b*(1-ys((u-2.6)/.4)),0,-.12); yuz(BABA, 'saskin' if 1.1 < u < 2.7 else ('kapali' if u < .25 or 2.7 < u < 2.82 else 'acik'), 'duz' if u < 1.1 else ('o' if u < 2.7 else 'gul'), 'kas_uz' if u < 1.1 else None)
        serbest(CNT, (2.25,y_-.65,1.55*(1-b)**1.2+.02), (0,.05*math.sin(u*6)*(1-b),-.15), 1.0); otur(KER, -3.3, -.2, t, (-.12,0,.62), (-.8,-.8), rz=.35); yuz(KER, 'kapali' if kr else 'acik', 'gul' if u > 2.6 else 'o')
    elif ad == 'cuf':
        aksam(); goster(ODA, LMB, BABA[0], TRN, KER[0], *DMN); nk.energy = 260; nk.color = srgb('#FFC98E')[:3]; NOK.location = (3.6,-3.5,6.6); KAN.rotation_euler.z = -1.75; d = ys(u/.7); w_ = cl((u-1.6)/.4); x = .3+1.15*math.sin((u-1.6)*2.1)*w_; suru(x); serbest(TRN, (x,-3.3,.1), (0,.05*math.sin(u*14)*w_,0), 1.0); duman(u, (x+.95,-3.3,2.35), (-.9*math.cos((u-1.6)*2.1)*w_,0), u > 1.7)
        otur(BABA, 1.25+.2*(x-.3), -.9, t, (.24,.07*math.sin(u*4.2)*w_,-.18+.10*(x-.3)), (-1.25,-1.25+.18*math.sin(u*2.1)*w_), z=1.2*(1-d)-1.2+.06*abs(math.sin(u*6.5))*w_); yuz(BABA, 'mutlu' if u > 1.5 else ('kapali' if kp else 'acik'), ('o' if (u*2.6) % 1 < .5 else 'konus') if 1.6 < u < 3.0 else 'gul')
        otur(KER, -2.2, -1.3, t, (.02,.06*math.sin(u*5)*w_,.38), (-.9-1.3*ys((u-1.9)/.3),-.9-1.3*ys((u-1.9)/.3)), rz=.2, z=.2*abs(math.sin(u*7))*(u > 1.9)); yuz(KER, 'saskin' if u < 1.8 else 'mutlu', 'o' if u < 1.8 else 'gul')
    elif ad == 'yemek':
        aksam(); goster(ODA, LMB, BABA[0], KER[0], ANN[0], TRN, VAG, RAY, *DMN); nk.energy = 260; nk.color = srgb('#FFC98E')[:3]; NOK.location = (3.6,-3.5,7.2); KAN.rotation_euler.z = -1.75; a = -2.3+u*.95; halka(a); duman(u, (RR*math.cos(a),-2.3+RR*math.sin(a),1.6), (.6*math.sin(a),-.6*math.cos(a))); m = any(q < u < q+.55 for q in (.45,1.35,2.25)); hk = any(q < u < q+.55 for q in (1.35,2.25))
        otur(ANN, -.25, 3.4, t, (.04-.08*m,.05*math.sin(u*2),.10*math.sin(u*2.2)), (-.5,-.5)); ANN[2][1].rotation_euler = (-2.1-.2*m,0,-.55) if u < 3.0 else (-.9,0,.35); yuz(ANN, 'kapali' if kp else ('mutlu' if u > 3.4 else 'acik'), 'konus' if m else ('duz' if u < 3.2 else 'gul'), 'kas_kiz' if 2.0 < u < 3.1 else None)
        tx, ty_ = RR*math.cos(a), RR*math.sin(a); otur(BABA, 3.0, .7, t, (.22,.05*math.sin(u*3),-.35+.06*tx), (-1.0+.25*math.sin(u*4),-1.0-.25*math.sin(u*4)), rz=-.35, z=-1.1+.05*abs(math.sin(u*6))); yuz(BABA, 'mutlu' if (u % 2.4) > .8 else 'acik', 'gul'); otur(KER, -2.75, .55, t, (.16,-.05*math.sin(u*3),.35+.06*tx), (-1.0-.4*math.sin(u*5),-1.0+.4*math.sin(u*5)), rz=.35, z=-.1+.10*abs(math.sin(u*6))); yuz(KER, 'mutlu' if (u % 2.1) > .7 else 'acik', 'gul')
    else:                                                     # cocuk: babası bir an için küçücük
        k = ys((u-1.7)/.9); kar_mod('lambali', 'yuva', k); IS['ana'].energy = 3000+500*k; IS['dolgu'].energy = 1500; q = cl((u-1.55)/.75); c = u > 1.85; goster(ODA, LMB, COC[0] if c else BABA[0], KER[0], TRN, VAG, RAY, TOZ.o, *DMN); nk.energy = 260; nk.color = srgb('#FFC98E')[:3]; NOK.location = (3.6,-3.5,7.2); KAN.rotation_euler.z = -1.75; a = 2.3+u*.95; halka(a); TOZ.at(t, (0,-1.2,0), 3.8, 1.8, .5, 7, .3); z_ = .16*abs(math.sin(u*6.5))
        if c: g = geri(cl((u-1.85)/.45)); otur(COC, 1.45, .35, t, (.10,.06*math.sin(u*4),-.42), (-1.2-.9*ys((u-2.6)/.4),-1.2-.9*ys((u-2.6)/.4)), rz=-.2, z=z_*(u > 2.5)); COC[0].scale = (.74*(.4+.6*g),)*3; yuz(COC, 'mutlu' if u > 2.5 else 'acik', 'gul')
        else: otur(BABA, 1.75, .45, t, (.18,.06*math.sin(u*3),-.40), (-1.1,-1.1), rz=-.2, z=-1.1); yuz(BABA, 'mutlu', 'gul')
        otur(KER, -1.55, .3, t, (.06,-.05*math.sin(u*4),.42), (-1.0-1.0*ys((u-2.7)/.4),-1.0-1.0*ys((u-2.7)/.4)), rz=.2, z=z_*(u > 2.7)); yuz(KER, 'saskin' if 1.8 < u < 2.7 else 'mutlu', 'o' if 1.8 < u < 2.7 else 'gul')
        if 0 < q < 1:
            for j, o in enumerate(DMN): b = j*2.4; g = ((j+.5)/26)**.5; e = .55+.75*q; o.hide_render = False; o.location = (1.62+1.75*g*e*math.cos(b),-1.0-.3*(j % 3),3.15+2.75*g*e*math.sin(b)); o.scale = (3.5*math.sin(PI*min(1,q**.75*.97+.06))**.7*(.8+.4*((j*7) % 5)/4),)*3
        else: duman(u, (RR*math.cos(a),-2.3+RR*math.sin(a),1.6), (.6*math.sin(a),-.6*math.cos(a)))
    kes('bas', bas); hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera((hx,hy,hz_), H, az, el_, fs, f)
if __name__ == '__main__': uret(durum, N)
