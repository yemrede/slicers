"""Ayıcığın Kulağı: işitme cihazı takan Masal, ayıcığı Minnoş'un mor cihazı ve "Süper kulağım!" (Blender/Cycles).
Kullanım: python kulak.py <doku_klasörü> <kare_klasörü> [kare,...]      Doku: outfit800.ttf, kulak.png (marka/cizim-kulak.png)
"""
from film import *
T = dict(sac=0, cihaz=4.3, fisil=8.0, olc=13.2, ciz=15.1, baski=17.1, sabah=21.0, saril=26.1, topla=30.2, okul=32.1, sor=34.0, super=36.2, son=40.8)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]
MAS = insan('mas', .78, '#E8A0B4', '#FFF4E2', '#6B3E22', 'kerem'); ANN = insan('ann', 1.04, '#4E8C8A', '#FFF1DC', '#5A3520', 'anne'); ALI = insan('ali', .76, '#4A86C5', '#FFF4E2', '#2A1C16', 'kerem', TEN2); ELA = insan('ela', .74, '#E3A32C', '#FFF4E2', '#D9A24E', 'ada')
MOR = mat('mor', '#7B4FB5', 0, .28); MORA = mat('mora', '#CBB3EA', 0, .3); SACM = bpy.data.materials['mass']
def cihaz(ata, loc, r=.40, s=1, m=MOR):                       # kulak arkası işitme cihazı: gövde + ince hortum + kulak kalıbı (yz düzleminde kıvrılır)
    P = lambda a, q: (0, q*math.cos(a), q*math.sin(a)); g = [boru(m, [P(a, r) for a in [.95+2.35*k/14 for k in range(15)]], .165, 14), kure(m, .20, P(2.75, r*1.02), (1,1,1.35), seg=24), kure(BEYAZ, .05, (s*.17,)+P(2.2, r)[1:], seg=12), kure(MORA, .07, (s*.17,)+P(2.75, r)[1:], (.5,1,1), seg=14)]
    g += [boru(MORA, [P(.95, r), (s*.03,.02+r*.62,-.02), (s*.08,-.02+r*.15,-.13), (s*.08,0,-.05)][0:1]+[(s*.05,-r*.55*0+r*.72,.05),(s*.09,r*.45,-.12),(s*.10,.05,-.06)], .05, 10), kure(MORA, .12, (s*.06,0,-.04), seg=18)]; return birles(g, 'cihaz', ata, loc)
CH = cihaz(MAS[1], (1.60,.0,.02), .42, 1); CH.scale = (1,1,1)
ORT = {}                                                      # kulağı örten saç: üstten menteşeli iki perçem + arkada uzun saç
for s in (-1, 1): P_ = bos(f'per{s}', MAS[1], (s*1.42,.05,.62)); birles([kure(SACM, .78, (s*.10,.0,-.78), (.52,1.05,1.5), seg=36), kure(SACM, .5, (s*.02,.08,-1.62), (.62,1.0,1.1), seg=28)], 'per_g', P_); ORT[s] = P_
UZN = birles([kure(SACM, 1.35, (0,.62,-.75), (1.02,.62,1.12), seg=36)], 'uzun', MAS[1]); TPK = birles([tor(TUR, .34, .14, (0,.62,1.55), (.5,0,0)), kure(SACM, .60, (0,.98,1.95), (.9,.9,1.0), seg=30), kure(SACM, .50, (0,1.55,1.45), (.8,.8,1.35), (.7,0,0), seg=28)], 'topuz', MAS[1])
TOK = birles([kure(TUR, .2, (-.72+.24*q,-1.30-.02*q,1.02+.02*abs(q-0)), (1,.5,.8), (0,.5-1.0*q,0), seg=18) for q in (0,1)]+[kure(BEYAZ, .09, (-.60,-1.40,1.03), seg=12)], 'toka', MAS[1])
def sacli(v):                                                 # True: saç açık, kulak örtülü
    for s in (-1, 1): gorunur(ORT[s], v); ORT[s].rotation_euler = (0,0,0)
    gorunur(UZN, v); gorunur(TPK, not v)
CNT = bos('okulcanta', MAS[0]); CNM = mat('okc', '#F2B22F', 0, .7); birles([kutu(CNM, (2.0,.9,2.2), (0,1.75,2.4), bev=.3), kutu(TUR, (1.4,.3,.9), (0,2.2,2.0), bev=.14)]+[boru(TUR, [(s*.78,1.2,3.9),(s*.86,-.2,4.02),(s*.96,-1.05,3.4),(s*1.12,-1.35,2.4),(s*1.25,-.6,1.6)], .13) for s in (-1, 1)], 'okc_g', CNT)
# ---------- AYICIK (Minnoş): kök, baş
AYK = mat('ayk', '#C08A55', 0, .95); AYA = mat('aya', '#EFD3A8', 0, .95); FYN = mat('fyn', '#D8574A', 0, .85)
AYI = bos('ayi'); birles([torna(AYK, [(0,0),(.95,.05),(1.18,.5),(1.08,1.3),(.72,1.95),(0,2.1)], 48), kure(AYA, .82, (0,-.66,.98), (.92,.74,.98), seg=32)]+[kure(AYK, .48, (s*.78,-.75,.32), (.95,1.35,.95), seg=28) for s in (-1, 1)]+[kure(AYA, .3, (s*.80,-1.33,.36), (1,.35,1), seg=20) for s in (-1, 1)]+[kure(AYK, .36, (s*1.12,-.18,1.35), (.85,.9,1.7), (0,-s*.45,0), seg=24) for s in (-1, 1)], 'ayi_g', AYI)
ABS = bos('ayi_b', AYI, (0,0,2.75)); birles([kure(AYK, 1.12, (0,0,0), (1.06,.96,.95), seg=48), kure(AYA, .5, (0,-.92,-.24), (1.1,.75,.85), seg=28), kure(KOYU, .17, (0,-1.32,-.06), (1.25,.7,.85), seg=18), boru(KOYU, [(-.24+.04*k,-1.21-.09*(1-((k-6)/6)**2),-.42-.13*(1-((k-6)/6)**2)) for k in range(13)], .035)]+[kure(SIYAH, .13, (s*.42,-.96,.18), (1,.6,1.15), seg=18) for s in (-1, 1)]+[kure(BEYAZ, .045, (s*.42+.04,-1.04,.25), seg=10) for s in (-1, 1)]+[o for s in (-1, 1) for o in (kure(AYK, .46, (s*.86,.02,.82), (1,.62,1), seg=28), kure(AYA, .29, (s*.88,-.22,.80), (1,.4,1), seg=22))], 'ayi_bg', ABS)
birles([tor(FYN, .74, .2, (0,-.02,2.02), (.08,0,0), 40), kure(FYN, .3, (-.32,-.86,1.92), (1.2,.5,.8), (0,.4,0), seg=20), kure(FYN, .3, (.32,-.86,1.92), (1.2,.5,.8), (0,-.4,0), seg=20), kure(FYN, .15, (0,-.92,1.95), seg=16)], 'fiyonk', AYI)
ACH = bos('ayi_c', ABS, (1.24,.05,.86)); cihaz(ACH, (0,0,0), .46, 1); ACH.scale = (1.05,)*3; ACH.rotation_euler = (0,.12,-.55)
def ayi(loc, rz=0, s=1., bas=(0,0,0), c=False): serbest(AYI, loc, (0,0,rz), s); ABS.rotation_euler = bas; gorunur(ACH, c)
# ---------- YATAK ODASI
ODA, DVM = oda('oda', '#D9CBE8'); PX, PZ = 3.0, 7.2; GK, GKA, GKU, GKG = gok_mat('gok', '#BFE3F7', '#7DBFEC', 1.0, 4.6, 9.6); pencere(ODA, PX, PZ, 4.6, 5.0, GK, kar=False); hali(ODA, '#8A74B8', '#FFF1DC', 5.4, (0,-2.6,0)); y_ = YD-.16
GUN_ = bos('gun', ODA); kure(isik_bul('gunes', '#FFE07A', 1.5), .7, (4.0,y_,8.4), (1,.05,1), seg=36).parent = GUN_; birles([kure(isik_bul('tepe', '#8CC98A', .5), 1.5, (x,y_+.02,4.6), (1.3,.03,.75), seg=36) for x in (1.8,4.2)], 'tepe', GUN_)
AYG = bos('ay', ODA); kure(isik_bul('aym', '#FFF1C2', 1.5), .62, (4.0,y_,8.5), (1,.05,1), seg=36).parent = AYG; birles([kure(isik_bul('yil', '#FFFFFF', 1.6), .05, (x,y_,z), (1,.3,1), seg=8) for x, z in ((1.3,8.9),(2.0,7.9),(1.6,6.4),(2.7,9.2),(3.4,7.0),(4.6,6.6),(2.3,6.0),(4.9,9.1))], 'yildiz', AYG)
PRD = mat('perde', '#F2B8C6', 0, .95); birles([kutu(PRD, (.5,.4,8.0), (PX+s*(3.0+.42*k),YD-.55-.12*(k%2),5.6), bev=.17) for s in (-1, 1) for k in range(3)]+[boru(ALTIN, [(PX-4.2,YD-.6,10.0),(PX+4.2,YD-.6,10.0)], .1)], 'perde_g', ODA)
birles([kutu(AH, (4.4,1.0,.25), (-3.4,YD-.5,7.0), bev=.06)]+[kutu(mat(f'kt{k}', c, 0, .7), (.34,.7,h), (-5.1+.38*k,YD-.5,7.13+h/2), bev=.04) for k, (c, h) in enumerate((('#E8506A',1.3),('#F2B22F',1.1),('#3F9F8C',1.4),('#5B7FD0',1.2),('#8A5FC0',1.0)))]+[kure(mat('kur', '#4C93C9', 0, .5), .55, (-2.2,YD-.5,7.75), seg=30)], 'raf', ODA)
YTK = bos('yatak', None, (0,1.0,0)); NVR = mat('nev', '#F7D9A8', 0, .95); YRG = mat('yor', '#7FA8D9', 0, .95); birles([kutu(AH, (6.6,.4,4.6), (0,1.9,2.3), bev=.18), kutu(AH, (6.6,4.6,1.0), (0,-.4,.7), bev=.15), kutu(NVR, (6.3,4.3,.7), (0,-.4,1.35), bev=.25), kutu(YRG, (6.5,2.9,.8), (0,-1.25,1.55), bev=.32), kutu(BEYAZ, (6.5,.7,.86), (0,.1,1.6), bev=.3)]+[kutu(BEYAZ, (2.4,.8,1.5), (x,1.35,2.5), (-.25,0,0), bev=.35) for x in (-1.5,1.5)]+[kure(BEYAZ, .16, (x,-2.72,1.3+.25*(k%2)), (1,.3,1), seg=14) for k, x in enumerate((-2.4,-1.2,0,1.2,2.4))], 'yatak_g', YTK)
AYN = bos('ayna', None, (0,-6.0,4.45)); birles([o for o in [tor(ALTIN, 1.95, .17, rot=DIK, seg=80)]+[kure(ALTIN, .2, (2.05*math.cos(a),-.02,2.05*math.sin(a)), seg=16) for a in [2*PI*k/16 for k in range(16)]]], 'ayna_g', AYN); AYN.scale = (1,1,1.32)
# ---------- MASA (gece çalışması)
MSA = masa(None); KGT, KGE = kagit('kagit_o', 'kulak.png', 3.3, 4.03, (0,-6.4,2.5)); EL = kol_on('el_ciz', bpy.data.materials['annk'], TEN, [(.25,-.35,.12),(1.1,-1.7,.75),(1.9,-3.6,1.6)], True)
KMP = bos('kumpas'); CEL = mat('celik', '#C9CED4', .75, .3); birles([kutu(CEL, (2.4,.08,.26), (.5,0,0), bev=.02), kutu(CEL, (.22,.09,1.0), (-.56,0,-.45), bev=.03)], 'kmp_g', KMP); KMC = bos('kmc', KMP); birles([kutu(CEL, (.22,.09,1.0), (0,0,-.45), bev=.03), kutu(TUR, (.75,.14,.38), (.22,-.01,.01), bev=.04)], 'kmc_g', KMC)
BAS = bos('basilan'); BM = ic_dolu(baski('bm', '#7B4FB5', 'bas', .3, lh=.05), '#7B4FB5', .7); yay = [.95+2.6*k/28 for k in range(29)]; W_ = lambda a: .19+.20*cl((a-.95)/2.6)**1.4; P_ = [((.95+W_(a))*math.cos(a), (.95+W_(a))*math.sin(a)) for a in yay]+[((.95-W_(a))*math.cos(a), (.95-W_(a))*math.sin(a)) for a in reversed(yay)]
birles([plaka(BM, P_, .62, 0, .06), koni(BM, .36, .36, .62, (.95*math.cos(3.55),.95*math.sin(3.55),.31), v=40), koni(BM, .17, .17, .62, (.95*math.cos(.95),.95*math.sin(.95),.31), v=30)], 'bas_g', BAS)
YLD = [birles([plaka(isik_bul(f'yl{k}', c, .5), yld(.3), .1, -.05, .03)], 'yldz') for k, c in enumerate(('#FFD25E','#FFF1C2','#CBB3EA')*6)]
def yildizlar(q, m, r0=1.4, r1=3.6, egim=1.):                 # merkezden saçılan yıldızlar
    for k, o in enumerate(YLD): b = k*2.4; s = math.sin(PI*cl(q*1.02))**.6*(.6+.5*((k*7) % 5)/4) if 0 < q < 1 else 0; o.hide_render = s < .02; r = r0+(r1-r0)*(1-(1-q)**2)*(.7+.3*((k*3) % 4)/3); o.location = (m[0]+r*math.cos(b), m[1], m[2]+r*math.sin(b)*egim); o.rotation_euler = (PI/2,q*3+k,0); o.scale = (max(s,.001),)*3
# ---------- OKUL BAHÇESİ
OKL = bos('okul'); DVR = mat('okd', '#F2C78C', 0, .95); KRE = mat('okk', '#D8634A', 0, .8); CMM = mat('okcm', '#9CCBE0', 0, .15); GKO, *_ = gok_mat('goko', '#DDF1FA', '#7CC0EE', 1.0, 4, 26); duzlem(GKO, 90, 60, (0,26,16), OKL)
birles([kutu(DVR, (22,1,12), (0,8.5,6), bev=.05), kutu(KRE, (23,2.2,1.0), (0,8.2,12.2), bev=.2), kutu(CER, (22.2,1.1,.8), (0,8.4,.4), bev=.05), kutu(CER, (5.2,.4,7.0), (0,7.95,3.5), bev=.08), kutu(mat('okkp', '#4E8C93', 0, .5), (4.4,.45,6.4), (0,7.9,3.2), bev=.06), kutu(CER, (.16,.5,6.4), (0,7.85,3.2), bev=.02)]+[o for x in (-7.6,-4.6,4.6,7.6) for z in (3.6,8.8) for o in (kutu(CER, (2.3,.3,2.9), (x,7.95,z), bev=.06), kutu(CMM, (1.9,.36,2.5), (x,7.92,z), bev=.03), kutu(CER, (.12,.4,2.5), (x,7.9,z), bev=.02), kutu(CER, (1.9,.4,.12), (x,7.9,z), bev=.02))]+[kutu(mat('oktb', '#3F6E9E', 0, .6), (5.4,.3,1.5), (0,7.9,8.7), bev=.12)], 'okul_g', OKL)
y = yaz(BEYAZ, 'OKUL', 1.15, 0, 0, 0, .12); uygula(y, (PI/2,0,0), (0,7.72,8.7)); y.parent = OKL
birles([kutu(mat('cim', '#8CC46F', 0, .98), (70,50,1), (0,-6,-.5), bev=.05), kutu(mat('yolo', '#EBD9B8', 0, .98), (5.4,40,.12), (0,-10,.0), bev=.03)], 'yer', OKL)
for x, y0, h in ((-6.8,2.4,1.0),(6.9,1.6,1.15)): birles([koni(mat('gvd', '#8F6244', 0, .9), .42, .32, 3.6*h, (0,0,1.8*h), v=20)]+[kure(mat(f'yp{k}', c, 0, .9), r*h, (a*h,b*h,z*h), seg=28) for k, (c, r, a, b, z) in enumerate((('#5FA85E',1.7,0,0,4.6),('#74BB6B',1.3,-1.0,-.4,4.1),('#4F9653',1.25,1.0,.2,4.2),('#6FB566',1.1,.2,-.6,5.6)))], 'agac', OKL, (x,y0,0))
birles([o for k in range(26) for x in ((-12.5+k*.95),) if abs(x) > 3.2 for o in (kutu(CER, (.42,.16,1.7), (x,4.2,.85), bev=.07),)]+[kutu(CER, (9.2,.14,.22), (s*7.9,4.3,z), bev=.05) for s in (-1, 1) for z in (.6,1.25)], 'cit', OKL)
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f
YOL = dict(sac=[(0,.1,-2,4.35,9.0,0,2,14),(4.3,.1,-2,4.35,7.6,0,1,14)],
           cihaz=[(0,.35,-2.4,4.1,5.4,6,2,9),(3.7,.55,-2.4,4.05,4.1,2,1,9)],
           fisil=[(0,.2,-.2,4.2,11.6,-7,6,18),(5.2,.25,-.2,4.2,8.4,0,5,16)],
           olc=[(0,.3,-5,4.4,9.4,-6,8,12),(1.9,.2,-5,4.5,8.2,-1,8,12)],
           ciz=[(0,0,-7.1,2.5,7.8,0,76,14),(2.0,0,-7.0,2.5,7.0,0,74,14)],
           baski=[(0,0,-6.6,3.4,5.4,-14,34,6),(2.4,0,-6.6,3.5,6.0,-5,28,6),(3.9,.1,-5.0,4.2,10.2,3,11,7)],
           sabah=[(0,1.55,-.8,4.5,4.2,-8,3,10),(1.6,1.5,-.8,4.5,4.6,-4,3,10),(2.5,.35,-.4,4.2,9.8,0,4,16),(5.1,.35,-.4,4.2,8.6,2,4,16)],
           saril=[(0,-.1,-1,4.0,10.8,-4,3,16),(4.1,.0,-1,4.1,8.2,2,3,16)],
           topla=[(0,.1,-2,4.6,8.0,0,1,14),(1.9,.1,-2,4.65,8.9,0,1,14)],
           okul=[(0,0,-1.5,4.7,15.5,-5,3,30),(1.9,0,-1.5,4.3,12.5,-1,3,26)],
           sor=[(0,.0,-3,3.8,9.6,4,3,18),(2.2,.0,-3,3.8,8.8,0,3,18)],
           super=[(0,.35,-3,3.9,7.4,-6,-1,16),(1.3,.3,-3,3.9,7.0,-3,-1,16),(2.2,0,-3,4.1,11.4,0,0,18),(4.6,0,-3,4.1,10.4,2,0,18)])
goster = gosterici([MAS[0], ANN[0], ALI[0], ELA[0], AYI, ODA, YTK, AYN, MSA, KGT, EL, KMP, YAZ, BAS, OKL]+YLD, (CNT,))
def gece(v):
    gorunur(AYG, v); gorunur(GUN_, not v); GKA.default_value = srgb('#3C4C8E' if v else '#D8F0FB'); GKU.default_value = srgb('#182252' if v else '#7DBFEC'); GKG.default_value = .8 if v else 1.0
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); nk.energy = 0; NOK.location = (0,-5,6); f = None; kr = kirpik(t); kp = kirpik(t, 1.3); bas = 999; kon = (u*3.2) % 1 < .55; tt = lambda P, x, y, b=(0,0,0), k=(-.5,-.5), **q: otur(P, x, y, t, b, k, **q)
    if ad in ('sac', 'topla'):                                 # aynanın içinden bakıyoruz
        mod('gunduz'); goster(ODA, AYN, MAS[0], ANN[0], CNT) if ad == 'sac' else goster(ODA, AYN, MAS[0], AYI, CNT); gece(False)
        if ad == 'sac':
            sacli(True); e = ys((u-.7)/.5)*(1-ys((u-2.9)/.5)); c = .06*math.sin(u*5)*e; tt(MAS, 0, -2.2, (.05+.10*e,.03,-.22*e), (-.4,-.4-2.0*e), z=.35, kz=0); MAS[2][1].rotation_euler = (-.4-1.95*e,0,.38*e); ORT[1].rotation_euler = (0,-.05*e+c,0); yuz(MAS, 'kapali' if kr else 'acik', 'duz' if u < 3.0 else 'uz', 'kas_uz'); tt(ANN, 2.25, 2.2, (.12,-.08,-.5), (-.9,-.9), rz=-.25); yuz(ANN, 'kapali' if kp else 'acik', 'uz' if u > 1.6 else 'duz', 'kas_uz' if u > 1.6 else None)
        else:
            q = u < .5; sacli(q); e = ys(u/.35)*(1-ys((u-.75)/.35)); tt(MAS, -.35, -2.2, (-.05,.05*math.sin(u*3),-.50*ys((u-.6)/.4)), (-.4-2.1*e,-.4-2.1*e), z=.35+.08*abs(math.sin(u*7))*(u > .8)); [setattr(MAS[2][s], 'rotation_euler', (-.4-2.2*e,0,s*.25*e)) for s in (-1, 1)]; yuz(MAS, 'mutlu' if u > .9 else ('kapali' if u > .3 else 'acik'), 'gul'); ayi((1.75,-2.0,2.2), -.35, .82, (0,.10*math.sin(u*4),0), True); yildizlar((u-.5)/1.0, (-.35,-2.6,5.2), .9, 2.4)
    elif ad == 'cihaz':
        mod('gunduz'); goster(ODA, MAS[0], CNT); gece(False); sacli(True); e = ys((u-.5)/.8)-.85*ys((u-2.9)/.5); tt(MAS, 0, -2.2, (.10,.03,-.85+.05*math.sin(u*1.5)), (-.4,-.4), z=.35); ORT[1].rotation_euler = (1.45*e,-.40*e,0); MAS[2][1].rotation_euler = (-2.35*e-.4*(1-e),0,.12); yuz(MAS, 'kapali' if kr else 'acik', 'duz' if u < 2.0 else 'uz', 'kas_uz'); yildizlar((u-1.2)/1.1, (1.05,-3.4,4.55), .35, .9)
    elif ad == 'fisil':
        mod('gece'); IS['ana'].energy = 1900; goster(ODA, YTK, MAS[0], AYI); gece(True); sacli(True); nk.energy = 330; nk.color = srgb('#FFC68E')[:3]; NOK.location = (-3.4,-4.2,6.4); e = ys((u-.7)/.9); m = 3.0 < u < 4.25; a = ys((u-4.4)/.5); tt(MAS, -1.15+.25*e, .55, (.10,.24*e,.95*e-.2*a), (-1.0,-1.0), z=1.3); MAS[2][1].rotation_euler = (-1.75,0,.75*e); yuz(MAS, 'kapali' if kr else 'acik', 'konus' if m and kon else ('o' if 1.0 < u < 3 and (u*2.6) % 1 < .5 else 'duz'), 'kas_uz'); ayi((1.45,.35,1.75), -.12, 1.0, (.03,-.10*e+.03*math.sin(u*2),-.18))
    elif ad == 'olc':
        mod('karan'); IS['ana'].energy = 2100; goster(ODA, MSA, ANN[0], AYI, KMP); gece(True); nk.energy = 420; nk.color = srgb('#FFC98E')[:3]; NOK.location = (-2.6,-8,6.6); c = ys((u-.2)/.7); ayi((-.95,-5.7,2.48), .10, .92, (.03,.04,-.05)); KMP.location = (0,-6.3,6.2); KMP.rotation_euler = (0,0,0); KMP.scale = (.9,)*3; KMC.location.x = .62+.65*(1-c)
        tt(ANN, 2.45, -3.0, (.12,.05,-.46), (-1.5,-1.1), rz=-.22, z=.2); ANN[2][-1].rotation_euler = (-1.75,0,.10); yuz(ANN, 'kapali' if kp else ('mutlu' if u > 1.3 else 'acik'), 'gul')
    elif ad == 'ciz':
        mod('yuva'); goster(ODA, MSA, KGT, EL); gece(True); KGT.location = (0,-6.4,2.5); nk.energy = 120; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (-2.5,-8,6.5); p = cl((u+.2)/1.75); e = .97-.94*p; KGE.default_value = e if p < 1 else -1; lx = .42*math.sin(u*13)*(1-.35*abs(2*p-1)); g = ys((u-1.6)/.3); EL.location = (lx*3.3+.32, -6.4+(e-.5)*4.03-.4-g*1.2, 2.95+.03*abs(math.sin(u*22)))
    elif ad == 'baski':
        mod('karan'); IS['ana'].energy = 2400; goster(ODA, MSA, YAZ, BAS, ANN[0], AYI); gece(True); ks = .33; b0 = 2.48; YAZ.scale = (ks,)*3; YAZ.location = (0,-6.5,b0); by = b0+2.3*ks+.03; p = cl(.08+u/3.1); ty = .8*math.sin(u*4.6)*(1-ys((u-2.9)/.3)); TAB.location.y = ty; j = ys((u-3.0)/.5)
        serbest(BAS, (0,-6.55+ty*ks-.35*j,by+1.35*j), (PI/2*j,0,0), .95); L_ = by+.60*p; bas = L_ if p < 1 else 999; KOP.location.z = (L_-b0)/ks+1.42+7.2*ys((u-2.7)/.5); xk = 2.9*math.sin(u*5.3)*(p < 1); YK.location.x = xk; nk.energy = 300; nk.color = srgb('#FFD2A0')[:3]; NOK.location = (-2.2,-8.2,6.0)
        tt(ANN, 2.35, -1.4, (.2,-.06,-.30), (-.7,-.5), z=.1); yuz(ANN, 'mutlu' if u > 3.0 else ('kapali' if kp else 'acik'), 'gul'); ayi((-2.55,-4.6,2.48), .45, .80, (.08,.06*math.sin(u*2),.05)); f = (0,-6.5+1.2*ys((u-2.4)/1.1),3.6); yildizlar((u-3.05)/1.0, (0,-6.9,5.1), .9, 2.0)
    elif ad in ('sabah', 'saril'):
        mod('gunduz'); IS['ana'].energy = 3600; goster(ODA, YTK, MAS[0], AYI) if ad == 'sabah' else goster(ODA, YTK, MAS[0], AYI, ANN[0]); gece(False); sacli(ad == 'sabah' or True)
        if ad == 'sabah':
            w_ = ys((u-1.7)/.6); s_ = u > 2.5; ayi((1.45,.35,1.75), -.10, 1.0, (.0,.05*math.sin(u*2.4),-.42), True); yildizlar((u-.35)/1.2, (2.35,-1.7,5.3), .6, 1.5); tt(MAS, -1.2, .45, (.10-.2*w_,.12*(1-w_),.30+.42*w_), (-.7-.8*w_,-.7-.8*w_), z=1.05+.3*w_+.10*abs(math.sin(u*8))*(u > 3.6)); ORT[1].rotation_euler = (1.3*ys((u-3.4)/.5),-.35*ys((u-3.4)/.5),0); yuz(MAS, 'kapali' if u < 2.1 else ('saskin' if u < 3.9 else 'mutlu'), 'duz' if u < 2.1 else ('o' if u < 3.9 else 'gul'))
        else:
            e = ys(u/.6); sal = .06*math.sin(u*2.2); m = 1.55 < u < 3.25; tt(MAS, -.35, .30, (.10,.16+sal,.34), (-1.45,-1.45), z=1.35); MAS[2][-1].rotation_euler = (-1.45,0,.62*e); MAS[2][1].rotation_euler = (-1.30,0,.30*e); ORT[1].rotation_euler = (1.3,-.35,0); yuz(MAS, 'mutlu', 'konus' if m and kon else 'gul'); ayi((.95,-.95,1.75), -.10, .82, (.0,-.20+sal,-.25), True); tt(ANN, -3.3, 2.2, (.08,.10,.55), (-1.6,-1.6), rz=.35, kz=-.3); yuz(ANN, 'kapali' if 1.5 < u < 2.4 else 'mutlu', 'gul')
    elif ad == 'okul':
        mod('gunduz'); goster(OKL, MAS[0], AYI, CNT, ALI[0], ELA[0]); sacli(False); y = -1.0-1.5*u/1.9; h = .14*abs(math.sin(u*8)); tt(MAS, 0, y, (-.04,.04*math.sin(u*8),-.35+.1*math.sin(u*2)), (-.5+.4*math.sin(u*8),-1.0), z=h); yuz(MAS, 'mutlu' if u > 1 else 'acik', 'gul'); ayi((1.35,y-.65,1.35+h), -.2, .66, (0,.08*math.sin(u*8),0), True); MAS[2][1].rotation_euler = (-1.0,0,-.25); tt(ALI, -4.0, 1.8, (0,0,.5), (-.5,-1.2), rz=.4); yuz(ALI, 'acik', 'gul'); tt(ELA, 4.2, 2.0, (0,0,-.5), (-.6,-.6), rz=-.4); yuz(ELA, 'kapali' if kp else 'acik', 'gul')
    else:                                                     # sor, super
        mod('gunduz'); goster(OKL, MAS[0], AYI, CNT, ALI[0], ELA[0]); sacli(False)
        if ad == 'sor':
            e = ys((u-.5)/.4); tt(ALI, -1.95, -2.5, (-.02,.10*e,.55), (-.5,-.5-1.2*e), rz=.45); ALI[2][1].rotation_euler = (-.5-1.15*e,0,.55*e); yuz(ALI, 'kapali' if kp else 'acik', 'konus' if 1.2 < u < 1.8 and kon else 'o'); tt(MAS, 1.45, -2.6, (.02+.10*ys((u-1.3)/.4),0,-.62), (-1.05,-1.15), rz=-.35); yuz(MAS, 'kapali' if kr else ('saskin' if .9 < u < 1.7 else 'acik'), 'gul' if u < .8 else 'duz'); ayi((1.55,-4.1,.70), -.25, .62, (0,.04*math.sin(u*3),0), True); tt(ELA, 4.0, -.2, (0,0,-.6), (-.6,-.6), rz=-.5); yuz(ELA, 'acik', 'uz')
        else:
            e = ys(u/.35); c = ys((u-1.35)/.5); m = .2 < u < 1.3; h = lambda q: .28*abs(math.sin(u*6.5+q))*c; tt(MAS, .15, -2.9, (-.10*e,.06*math.sin(u*3),-.62+.10*math.sin(u*2)), (-.6,-.6), z=.10+h(0)); MAS[2][1].rotation_euler = (-2.30*e-.4*(1-e),0,.10); MAS[2][-1].rotation_euler = (-.6-.2*e,0,-.85*e); yuz(MAS, 'mutlu' if u > .5 else 'acik', 'konus' if m and kon else 'gul'); ayi((.75,-5.0,.35), -.15, .62, (0,.12*math.sin(u*5),0), True)
            tt(ALI, -2.45, -1.9, (-.10*c,0,.50), (-.6-1.9*c+.2*math.sin(u*9)*c,-.6-1.9*c-.2*math.sin(u*9)*c), rz=.35, z=h(1)); yuz(ALI, 'saskin' if u < 1.6 else 'mutlu', 'o' if u < 1.6 else 'gul'); tt(ELA, 2.65, -1.7, (-.10*c,0,-.50), (-.6-1.9*c+.2*math.sin(u*9+1)*c,-.6-1.9*c-.2*math.sin(u*9+1)*c), rz=-.35, z=h(2)); yuz(ELA, 'saskin' if u < 1.5 else 'mutlu', 'o' if u < 1.5 else 'gul'); yildizlar(((u-.45) % 1.5)/1.4, (1.0,-4.4,4.7) if u < 1.9 else (.15,-3.2,5.0), .5 if u < 1.9 else 1.4, 1.5 if u < 1.9 else 3.4)
    kes('bas', bas); hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera((hx,hy,hz_), H, az, el_, fs, f)
if __name__ == '__main__': uret(durum, N)
