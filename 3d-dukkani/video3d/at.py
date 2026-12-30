"""Eksik At: satranç takımının kayıp atı, Hasan amcanın boş sandalyesi ve karşısına oturan torun (Blender/Cycles).
Kullanım: python at.py <doku_klasörü> <kare_klasörü> [kare,...]      Doku: outfit800.ttf, at.png (marka/cizim-at.png)
"""
from film import *
T = dict(dede=0, kayip=3.9, olc=7.8, ciz=9.6, baski=12.2, koy=16.7, bos=22.0, hasan=25.4, otur_=29.0, eksik=34.2, pazar=37.0, son=41.6)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]
DED = insan('ded', 1.02, '#6E8B5E', '#4C6640', '#EFEDE6', 'dede'); HAS = insan('has', 1.02, '#4B6C9C', '#33507A', '#C9C6BE', 'dede', TEN2); TOR_ = insan('tor', .76, '#E07A3A', '#FFF4E2', '#4A2C1A', 'kerem'); BABA = insan('baba', 1.10, '#8C6BB0', '#F6EEDF', '#3A251A', 'genc')
KSP = mat('kasp', '#6B5A48', 0, .95); birles([torna(KSP, [(1.72,.55),(1.74,.75),(1.62,1.25),(1.2,1.62),(.5,1.78),(0,1.8)]), kure(KSP, 1.0, (0,-1.35,.70), (1.15,.75,.16), seg=36), kure(KSP, .14, (0,0,1.82), seg=14)], 'kasket', HAS[1])
YAS = kure(mat('yas', '#CFE9FF', 0, .05), .09, (0,0,0), (1,.7,1.35), seg=18); YAS.parent = DED[1]
# ---------- SATRANÇ: taşların tabanı z=0, kare K
K = .40; ACK = ahsap('acik_t', '#E6C48E', '#F3DDB3'); KYT = ahsap('koyu_t', '#5A3220', '#7D4A2E'); TNC = mat('tnc', '#F26B2A', 0, .35)
PRF = {'piyon': [(.13,0),(.14,.05),(.10,.10),(.055,.18),(.05,.27),(.085,.30),(.05,.32),(.09,.37),(.10,.43),(.07,.49),(0,.52)],
       'kale': [(.15,0),(.16,.06),(.11,.12),(.085,.24),(.085,.40),(.13,.44),(.13,.56),(.09,.56),(.09,.50),(0,.50)],
       'fil': [(.15,0),(.16,.06),(.11,.12),(.06,.24),(.055,.44),(.10,.47),(.06,.50),(.10,.58),(.09,.67),(.04,.75),(.05,.79),(0,.82)],
       'vezir': [(.16,0),(.17,.07),(.12,.14),(.065,.28),(.06,.55),(.11,.58),(.07,.61),(.14,.78),(.09,.78),(.05,.84),(0,.88)],
       'sah': [(.16,0),(.17,.07),(.12,.14),(.07,.28),(.065,.60),(.12,.63),(.08,.66),(.13,.84),(.08,.88),(0,.90)]}
ATP = [(-.62,0),(.66,0),(.62,.5),(.56,1.05),(.52,1.45),(.36,1.82),(.10,2.05),(.02,2.30),(-.12,2.04),(-.34,1.92),(-.60,1.58),(-.92,1.28),(-.98,1.06),(-.84,.92),(-.62,.96),(-.36,1.10),(-.18,1.08),(-.30,.80),(-.50,.45)]
ATB = ATP[:11]+[(-.98,1.12),(-.84,1.03),(-.62,.95),(-.44,.87),(-.34,.80),(-.50,.45)]   # basılan at: çenesi boyna bağlı, havada başlayan katman yok
assert len(ATP) == 19
def at_tasi(m, s=1., ad='at', goz=KOYU, P=ATP):                                # yan profil at; boyu 2.75*s
    g = [torna(m, [(0,0),(.86,0),(.90,.10),(.86,.24),(.70,.34),(.66,.46),(0,.46)], 48), uygula(plaka(m, P, .56, -.28, .10), (PI/2,0,0), (0,0,.42)), uygula(plaka(m, [(x+.05,y) for x, y in ((.60,.55),(.72,.9),(.70,1.4),(.50,1.86),(.16,2.16),(.10,2.0),(.36,1.7),(.46,1.3),(.44,.7))], .30, -.15, .06), (PI/2,0,0), (0,0,.42))]+[kure(goz, .075, (-.38,q*.27,2.02), (1,.5,1), seg=14) for q in (-1, 1)]
    o = birles(g, ad); o.data.transform(Matrix.Scale(s, 4)); return o
MES = {}
for k, pr in PRF.items():
    for r_, m in enumerate((ACK, KYT)): o = birles([torna(m, pr, 28)]+([kutu(m, (.035,.035,.14), (0,0,.95), bev=.005), kutu(m, (.10,.035,.035), (0,0,.97), bev=.005)] if k == 'sah' else []), f'{k}{r_}'); o.hide_render = True; o.location = (0,0,-80); MES[k, r_] = o.data
for r_, m in enumerate((ACK, KYT)): o = at_tasi(m, .27, f'at{r_}'); o.hide_render = True; o.location = (0,0,-80); MES['at', r_] = o.data
TAH = bos('tahta'); birles([kutu(AH, (8.9*K,8.9*K,.2), (0,0,.1), bev=.05)]+[kutu(ACK if (a+b) % 2 else KYT, (K,K,.05), ((a-3.5)*K,(b-3.5)*K,.205), bev=0) for a in range(8) for b in range(8)], 'tahta_g', TAH); ZT = .23
SIR = ['kale','at','fil','vezir','sah','fil','at','kale']; TAS = {}     # dede solda (koyu, x-), karşısı sağda (açık, x+)
def tas(tur, r_, a, b): o = bpy.data.objects.new('tas', MES[tur, r_]); sc.collection.objects.link(o); o.parent = TAH; o.location = ((a-3.5)*K,(b-3.5)*K,ZT); o.rotation_euler = (0,0,0 if r_ == 0 else PI); return o
for b in range(8):
    TAS[1,0,b] = tas(SIR[b], 1, 0, b); TAS[1,1,b] = tas('piyon', 1, 1, b); TAS[0,7,b] = tas(SIR[b], 0, 7, b); TAS[0,6,b] = tas('piyon', 0, 6, b)
KA = (1,0,1); KB = 1; KYB = TAS[KA]; YER = lambda a, b: ((a-3.5)*K, (b-3.5)*K, ZT); YAT = at_tasi(TNC, .27, 'yeniat'); BLG = birles([tor(isik_bul('blg', '#FFC04D', 1.2), .19, .018, (0,0,0), seg=36)], 'bilgi', TAH)
def dizil(oyun=0):                                            # 0: açılış dizilişi, 1: ortasında bir oyun
    for (r_, a, b), o in TAS.items(): o.location = YER(a, b); o.hide_render = False
    KYB.hide_render = True
    if oyun:
        for k, (a, b) in {(1,1,3):(3,3),(1,1,4):(2,4),(0,6,4):(4,4),(0,6,2):(5,2),(1,0,6):(2,5),(0,7,1):(5,1),(0,7,5):(4,1),(1,1,6):(3,6),(0,6,7):(5,7)}.items(): TAS[k].location = YER(a, b)
        for k in ((0,6,3),(1,1,2),(0,7,6)): TAS[k].hide_render = True
# ---------- SALON
ODA, DVM = oda('oda', '#D9CDA8'); PX, PZ = 0, 7.4; GK, GKA, GKU, GKG = gok_mat('gok', '#F3E2C8', '#A9CBE0', 1.0, 4.4, 10); pencere(ODA, PX, PZ, 6.0, 5.4, GK, kar=False); hali(ODA, '#7E4338', '#EBD3A0', 6.2, (0,-2.4,0)); y_ = YD-.16
birles([kure(isik_bul('tp1', '#C9A96A', .5), 2.2, (-1.6,y_+.02,4.4), (1.3,.03,.55), seg=36), kure(isik_bul('tp2', '#B08A54', .5), 2.0, (2.2,y_+.02,4.3), (1.2,.03,.5), seg=36), boru(isik_bul('dal', '#6B4A34', .2), [(2.4,y_-.04,4.4),(2.3,y_-.04,6.4),(1.7,y_-.04,8.0)], .12), boru(isik_bul('dal2', '#6B4A34', .2), [(2.3,y_-.04,6.6),(2.8,y_-.04,8.3)], .08)]+[kure(isik_bul(f'yp{k}', c, .5), .30, (1.75+.55*math.sqrt(k)*.42*math.cos(k*2.4),y_-.06-.004*k,8.1+.55*math.sqrt(k)*.36*math.sin(k*2.4)), (1,.08,.8), seg=14) for k, c in enumerate(('#E28B3C','#D96A32','#EDB04A')*9)], 'manzara', ODA)
PRD = mat('perde', '#A8584A', 0, .95); birles([kutu(PRD, (.55,.4,9.0), (s*(3.75+.46*k),YD-.55-.12*(k%2),5.4), bev=.18) for s in (-1, 1) for k in range(3)]+[boru(ALTIN, [(-5.4,YD-.6,10.3),(5.4,YD-.6,10.3)], .12)], 'perde_g', ODA)
CRC = bos('cerceve', ODA, (-6.6,YD-.1,6.6)); birles([kutu(AH, (2.6,.2,2.2), (0,0,0), bev=.08), kutu(mat('fot', '#E9D3A6', 0, .9), (2.2,.24,1.8), (0,-.02,0), bev=.03)]+[o for s, c in ((-1,'#6E8B5E'),(1,'#4B6C9C')) for o in (kure(mat(f'fk{s}', c, 0, .9), .5, (s*.5,-.14,-.55), (1,.06,.8), seg=24), kure(TEN, .34, (s*.5,-.15,.12), (1,.08,1), seg=24))], 'cer_g', CRC)
MSC = bos('masacik', None, (0,-3.6,0)); birles([koni(AH, 1.95, 1.95, .24, (0,0,2.62), v=72), tor(AH, 1.93, .13, (0,0,2.62), seg=72), koni(AH, .3, .42, 2.5, (0,0,1.3), v=24), koni(AH, 1.2, .5, .3, (0,0,.15), v=40)], 'masacik_g', MSC); ZM = 2.75
def sandalye(ad, m):                                          # yüzü -x'e bakan sandalye
    A = bos(ad); birles([kutu(m, (2.5,2.7,.36), (0,0,1.35), bev=.12), kutu(mat(ad+'mn', '#B5524A', 0, .95), (2.2,2.4,.34), (0,0,1.62), bev=.16)]+[koni(m, .13,.17,1.3,(sx*1.0,sy*1.1,.65),v=16) for sx in (-1,1) for sy in (-1,1)]+[boru(m, [(1.12,sy*1.1,1.3),(1.35,sy*1.1,5.3)], .15) for sy in (-1,1)]+[boru(m, [(1.22,sy*.4,2.9),(1.33,sy*.4,4.6)], .08) for sy in (-1,0,1)]+[kutu(m, (.26,2.5,.9), (1.36,0,4.95), (0,.06,0), bev=.12)], ad+'_g', A); return A
SN1 = sandalye('sn1', AH); SN2 = sandalye('sn2', AH); CAY = bos('cay'); CAYM = mat('caym', '#B5451F', 0, .08); birles([torna(mat('tbk', '#F6EFE2', 0, .3), [(0,0),(.34,.02),(.42,.08),(.36,.07),(0,.05)], 32), torna(CAYM, [(0,.08),(.17,.09),(.20,.22),(.15,.34),(.19,.50),(0,.50)], 32), torna(mat('cam', '#F7E3D0', 0, .05), [(.19,.50),(.215,.60),(.195,.60),(.18,.50)], 32)], 'cay_g', CAY); CY2 = bos('cay2'); o = CAY.children[0].copy(); sc.collection.objects.link(o); o.parent = CY2
# ---------- MASA (çizim, baskı)
MSA = masa(None); KGT, KGE = kagit('kagit_o', 'at.png', 3.3, 4.03, (0,-6.4,2.5)); EL = kol_on('el_ciz', bpy.data.materials['babak'], TEN, [(.25,-.35,.12),(1.1,-1.7,.75),(1.9,-3.6,1.6)], True); ELT = kol_on('el_tor', bpy.data.materials['tork'], TEN, [(.3,.1,.35),(1.4,.9,1.5),(2.9,1.9,2.9)], False, .27)
KMP = bos('kumpas'); CEL = mat('celik', '#C9CED4', .75, .3); birles([kutu(CEL, (.28,.09,3.4), (0,0,.9), bev=.02), kutu(CEL, (1.6,.1,.26), (-.7,0,-.62), bev=.03)], 'kmp_g', KMP); KMC = bos('kmc', KMP); birles([kutu(CEL, (1.6,.1,.26), (-.7,0,0), bev=.03), kutu(TUR, (.44,.15,.9), (0,-.01,.3), bev=.04)], 'kmc_g', KMC)
ORN = at_tasi(KYT, .72, 'ornek'); BM = ic_dolu(baski('bm', '#F26B2A', 'bas', .35, lh=.05), '#F26B2A', .7); BAS = at_tasi(BM, .80, 'basilan', baski('bg', '#26231F', 'bas', .4, lh=.05), ATB); HB = 2.75*.80
# hatıra: altın tozları
TOZ = Kar(130, .032); TOZ.o.data.materials[0] = isik_bul('toz', '#FFE2A0', 1.3)
TBR = bos('tabure'); birles([torna(AH, [(0,.80),(.98,.80),(1.05,.84),(1.05,.93),(.98,.97),(0,.97)], 48)]+[koni(AH, .13, .10, .84, (.68*math.cos(a),.68*math.sin(a),.42), v=20) for a in (PI/4+q*PI/2 for q in range(4))], 'tabure_g', TBR)   # çocuğun masaya yetiştiği tabure
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f
YOL = dict(dede=[(0,-.9,-1.8,4.2,12.0,8,5,16),(3.9,-1.1,-1.8,4.3,9.8,4,5,16)],
           kayip=[(0,-.85,-4.1,3.1,3.8,22,46,8),(1.7,-1.0,-4.25,3.05,2.8,16,44,8),(2.3,-1.4,-1.8,4.7,8.2,8,6,12),(3.9,-1.4,-1.8,4.8,7.6,6,6,12)],
           olc=[(0,.0,-5,4.0,9.6,-6,10,12),(1.8,.0,-5,3.9,8.6,-2,10,12)],
           ciz=[(0,0,-7.1,2.5,7.8,0,76,14),(2.6,0,-7.0,2.5,7.0,0,74,14)],
           baski=[(0,0,-6.6,3.9,5.6,-13,18,6),(2.6,0,-6.6,4.2,6.2,-5,14,6),(4.5,.05,-5.0,4.5,10.4,3,9,7)],
           koy=[(0,-.75,-4.0,3.2,4.4,16,38,8),(1.6,-.9,-4.2,3.15,3.5,10,34,8),(2.3,-.9,-1.6,4.3,10.6,4,6,14),(5.3,-1.0,-1.6,4.4,9.4,2,5,14)],
           bos=[(0,.0,-1.6,4.1,12.0,-3,5,16),(3.4,1.5,-1.4,4.0,8.8,-8,6,14)],
           hasan=[(0,0,-1.8,4.4,13.6,-4,5,18),(3.6,0,-1.8,4.4,12.4,2,5,18)],
           otur_=[(0,.2,-1.8,4.2,13.2,2,5,16),(2.1,.1,-1.8,4.3,12.6,0,5,16),(3.0,.7,-1.8,4.5,10.0,-5,4,14),(5.2,.6,-1.8,4.5,9.6,-3,4,14)],
           eksik=[(0,-1.7,-1.8,4.8,7.2,10,5,12),(1.2,-1.5,-1.8,4.6,7.4,8,6,12),(2.8,-.2,-2.2,4.3,11.0,2,9,14)],
           pazar=[(0,0,-1.8,4.3,13.8,-4,6,18),(4.6,0,-1.8,4.3,12.2,2,5,18)])
goster = gosterici([DED[0], HAS[0], TOR_[0], BABA[0], ODA, MSC, TAH, SN1, SN2, CAY, CY2, YAT, MSA, KGT, EL, ELT, KMP, ORN, YAZ, BAS, TBR, TOZ.o], (YAS, CRC, BLG))
XD, YS, TY, OLK = 2.25, -.90, -3.6, .8                                          # oturanların masaya uzaklığı
def salon(t, oyun=0, yeni=False, x2=0., cay=True, ek_=()):    # masa, tahta, iki sandalye, çay
    goster(ODA, CRC, MSC, TAH, SN1, SN2, DED[0], *((CAY,) if cay else ()), *ek_); serbest(TAH, (0,TY,ZM), (0,0,0), OLK); dizil(oyun); serbest(SN1, (-XD-.40,-.45,0), (0,0,PI+.55), .95); serbest(SN2, (XD+.40+x2,-.45+.35*x2,0), (0,0,-.55), .95); serbest(CAY, (-.35,-1.98,ZM), (0,0,0), .95); serbest(CY2, (.55,-1.98,ZM), (0,0,0), .95); gorunur(YAS, False); gorunur(BLG, False)
    if yeni: gorunur(YAT, True); YAT.parent = TAH; YAT.matrix_parent_inverse = Matrix(); YAT.location = YER(0, KB) if yeni is True else yeni; YAT.rotation_euler = (0,0,PI); YAT.scale = (1,)*3
    else: gorunur(YAT, False)                                 # tahtanın çocuğu olduğundan ayrıca gizlenir
def dede(t, b=(0,0,0), k=(-.75,-.75), g='acik', a='duz', ks=None, P=None, s=-1, z=.85): P = P or DED; otur(P, s*XD, YS+.15, t, b, k, rz=-s*.62, z=z); yuz(P, g, a, ks)
def cocuk(t, b=(0,0,0), k=(-.9,-.9), g='acik', a='gul', ks=None, z=1.75): otur(TOR_, XD, YS+.15, t, b, k, rz=-.62, z=z); yuz(TOR_, g, a, ks)
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); nk.energy = 0; NOK.location = (0,-5,6); f = None; kr = kirpik(t); kp = kirpik(t, 1.3); bas = 999; kon = (u*3.2) % 1 < .55; kd = 'kapali' if kp else 'acik'; kc = 'kapali' if kr else 'acik'
    GKA.default_value = srgb('#F3E2C8'); GKU.default_value = srgb('#A9CBE0'); tut = lambda *L: None
    if ad == 'dede':
        mod('gunduz'); IS['ana'].energy = 2700; salon(t); e = ys((u-1.3)/1.0); dede(t, (.30+.03*math.sin(u*1.6),0,.35-.75*e), (-.55,-.55), 'kapali' if .9 < u < 1.05 or 3.0 < u < 3.15 else 'acik', 'duz', 'kas_uz')
    elif ad == 'kayip':
        mod('gunduz'); IS['ana'].energy = 2700; salon(t); gorunur(BLG, u < 2.1); BLG.location = (YER(0,KB)[0],YER(0,KB)[1],ZT+.02); s = 1+.12*math.sin(u*6); BLG.scale = (s,s,1); m = 2.0 < u < 3.6; dede(t, (.20-.16*ys((u-1.8)/.4),.04*math.sin(u*3),.10-.35*ys((u-1.8)/.4)), (-.15,-.15-1.0*ys((u-2.0)/.4)), kd, 'konus' if m and kon else 'duz', 'kas_uz')
    elif ad == 'olc':
        mod('gunduz'); goster(ODA, MSA, BABA[0], TOR_[0], ORN, KMP); c = ys((u-.2)/.8); serbest(ORN, (-.1,-6.0,2.48), (0,0,.1), 1.0); serbest(KMP, (1.05,-6.15,3.05), (0,0,0), 1.0); KMC.location.z = 1.55+.75*(1-c)
        otur(BABA, 2.0, -3.0, t, (.20,.05,-.35), (-1.2,-1.0), rz=-.12); yuz(BABA, 'mutlu' if u > 1.3 else kd, 'gul'); otur(TOR_, -1.95, -3.2, t, (.12,-.04,.42), (-1.1,-1.1), rz=.1, z=.75); yuz(TOR_, 'mutlu' if u > 1.2 else kc, 'gul')
    elif ad == 'ciz':
        mod('yuva'); goster(ODA, MSA, KGT, EL); KGT.location = (0,-6.4,2.5); nk.energy = 120; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (-2.5,-8,6.5); p = cl((u+.2)/2.2); e = .97-.94*p; KGE.default_value = e if p < 1 else -1; lx = .42*math.sin(u*12)*(1-.35*abs(2*p-1)); g = ys((u-2.05)/.3); EL.location = (lx*3.3+.32, -6.4+(e-.5)*4.03-.4-g*1.2, 2.95+.03*abs(math.sin(u*22)))
    elif ad == 'baski':
        mod('yuva'); goster(ODA, MSA, YAZ, BAS, TOR_[0], BABA[0]); ks = .33; b0 = 2.48; YAZ.scale = (ks,)*3; YAZ.location = (0,-6.5,b0); by = b0+2.3*ks+.03; p = cl(.06+u/3.5); ty = .8*math.sin(u*4.6)*(1-ys((u-3.35)/.3)); TAB.location.y = ty; serbest(BAS, (0,-6.55+ty*ks,by), (0,0,.12), 1.0); L_ = by+HB*p; bas = L_ if p < 1 else 999; KOP.location.z = (L_-b0)/ks+1.42+3.0*ys((u-3.4)/.5); xk = 2.3*math.sin(u*5.3)*(p < 1); YK.location.x = xk; nk.energy = 90; nk.color = srgb('#FFE6C8')[:3]; NOK.location = (xk*ks,-7.9,L_+1.6)
        otur(TOR_, -2.2, -3.0, t, (.10+.03*math.sin(u*2),.05,.30), (-.9-1.0*ys((u-3.6)/.3),-.9-1.0*ys((u-3.6)/.3)), z=.9); yuz(TOR_, 'mutlu' if u > 3.5 else kc, 'gul'); otur(BABA, 2.35, -1.2, t, (.16,-.06,-.30), (-.7,-.5)); yuz(BABA, 'mutlu' if u > 3.5 else kd, 'gul'); f = (0,-6.5+1.6*ys((u-2.6)/1.4),3.8)
    elif ad == 'koy':
        mod('gunduz'); IS['ana'].energy = 2900; q = ys((u-.35)/.9); gd = u < 1.95; Y0 = Vector(YER(0, KB)); pz = Y0+Vector((.55,.25,1.15))*(1-q); salon(t, 0, tuple(pz)); w_ = ys((u-2.9)/.6)
        if gd: gorunur(ELT, True); g = ys((u-1.45)/.45); ELT.location = Vector((0,TY,ZM))+(pz+Vector((.10,.12,.92)))*OLK+Vector((.8,.8,1.0))*g; ELT.scale = (.62,)*3
        e = ys((u-2.0)/.4); a_ = u > 3.7; dede(t, (.34-.20*e+.10*a_*ys((u-3.7)/.5),0,.10-.1*e), (-.15,-.15), 'mutlu' if 2.1 < u < 3.3 else ('kapali' if 3.5 < u < 3.7 else 'acik'), 'gul' if 1.6 < u < 3.6 else 'duz', 'kas_uz' if u > 3.6 else None)
        if not gd: gorunur(TOR_[0], True); gorunur(TBR, True); TBR.location = (.55,.9,0); otur(TOR_, .55, .9, t, (.10,0,-.55), (-.6,-.6), rz=-.25, z=.95); yuz(TOR_, kc, 'gul' if u < 3.8 else 'duz', None if u < 4.0 else 'kas_uz')
    elif ad == 'bos':
        mod('gunduz'); kar_mod('gunduz', 'yuva', ys(u/3.0)); salon(t, 0, True); dede(t, (.22,0,-.05+.0*u), (-.55,-.55), 'kapali' if 1.2 < u < 1.4 else 'acik', 'duz', 'kas_uz'); gorunur(TOR_[0], True); gorunur(TBR, True); TBR.location = (.25,.9,0); e = ys((u-.5)/.8); otur(TOR_, .25, .9, t, (.08,0,-.45+1.15*e), (-.6,-.6), rz=-.2+.4*e, z=.95); yuz(TOR_, kc, 'duz')
    elif ad == 'hasan':                                        # hatıra: iki arkadaş, altın ışık
        mod('yuva'); IS['ana'].energy = 4200; IS['ana'].color = srgb('#FFC67A')[:3]; IS['dolgu'].energy = 2300; IS['dolgu'].color = srgb('#FFD9A0')[:3]; BG.inputs[0].default_value = srgb('#E8B878'); BG.inputs[1].default_value = .75; GKA.default_value = srgb('#FFE7B0'); GKU.default_value = srgb('#FFC36B'); salon(t, 1, False, ek_=(HAS[0], CY2, TOZ.o)); KYB.hide_render = False; q = ys((u-.5)/.7)*(1-ys((u-1.5)/.4)); KYB.location = Vector(YER(0,1)).lerp(Vector(YER(2,2)), ys((u-.7)/.7))+Vector((0,0,.35*math.sin(PI*ys((u-.7)/.7)))); TOZ.at(t, (0,-2.8), 5.2, 2.2, .8, 8, .35)
        dede(t, (.16-.2*ys((u-1.8)/.4),.05*math.sin(u*5)*(u > 1.8),.10), (-.75,-.75-.45*q), 'mutlu' if u > 1.7 else 'acik', 'konus' if 1.9 < u < 3.2 and (u*3.4) % 1 < .5 else 'gul'); dede(t, (.20-.28*ys((u-2.0)/.4),.05*math.sin(u*5+1)*(u > 2.0),-.05), (-.75-1.1*ys((u-2.0)/.4),-.75), 'saskin' if 1.3 < u < 2.0 else ('mutlu' if u > 2.0 else 'acik'), 'o' if 1.3 < u < 2.0 else 'gul', None, HAS, 1)
    elif ad == 'otur_':
        mod('yuva'); IS['ana'].energy = 2900; e = ys((u-.2)/.8); o_ = ys((u-1.15)/.55); x2 = 1.5*e*(1-ys((u-1.75)/.45)); salon(t, 0, True, x2); gorunur(TOR_[0], True); gorunur(TBR, True); TBR.location = (.25,.9,0); x = .25+1.75*e*(1-o_)+(XD-.25)*o_; y = .9*(1-o_)+(YS+.15)*o_; m = 2.75 < u < 4.0
        otur(TOR_, x, y+.0, t, (.05,.05*math.sin(u*2),-.05-.15*o_), (-1.2+.4*o_,-1.2+.4*o_), rz=.55*(1-o_)-.62*o_, z=.97*(1-ys((u-.45)/.45))*(1-o_)+1.75*o_+.55*math.sin(PI*o_)+.12*abs(math.sin(u*9))*(1-o_)*(u > .3)); yuz(TOR_, kc, 'konus' if m and kon else ('gul' if u > 1.8 else 'duz')); g = ys((u-1.3)/.5); s_ = u > 1.4; dede(t, (.22-.22*g,0,-.05+.08*g), (-.55,-.55), 'saskin' if s_ and u < 3.6 else ('kapali' if 3.6 < u < 3.8 else 'acik'), 'o' if s_ and u < 3.2 else ('duz' if u < 3.9 else 'gul'), 'kas_uz' if u < 1.4 else None)
    elif ad == 'eksik':
        mod('yuva'); IS['ana'].energy = 3200; q = ys((u-1.2)/.8); A, B_ = Vector(YER(0,KB)), Vector(YER(2,2)); salon(t, 0, tuple(A.lerp(B_, q)+Vector((0,0,.4*math.sin(PI*q))))); dede(t, (.06+.14*ys((u-.9)/.4),0,-.05), (-.55,-.55-.75*ys((u-.8)/.4)*(1-ys((u-2.2)/.4))), 'mutlu' if u > .35 else 'acik', 'gul'); gorunur(YAS, True); w_ = cl((u-.25)/1.3); YAS.location = (-.74-.24*w_**1.4,-1.37+.31*w_**1.4,-.14-.48*w_**1.4); YAS.scale = (1.45*min(1,w_*4+.01)*(1-ys((u-1.5)/.3))+.001,)*3; cocuk(t, (.10,0,0), g=kc)
        gorunur(TOR_[0], True); yuz(TOR_, 'mutlu' if u > 2.0 else kc, 'gul')
    else:                                                     # pazar: her hafta dede kazanır
        mod('gunduz'); IS['ana'].energy = 3500; salon(t, 1, YER(2,2), ek_=(CY2,)); gorunur(TOR_[0], True); e = ys((u-.9)/.35); h = .07*abs(math.sin(u*7))*(u > 1.1); SAH_ = TAS[0,7,4]; d = ys((u-.75)/.25); SAH_.rotation_euler = (0,1.45*d,0); SAH_.location = Vector(YER(7,4))+Vector((-.1*d,0,.13*d))
        dede(t, (.10-.24*e,.05*math.sin(u*6)*e,-.10), (-.75-1.7*e+.15*math.sin(u*9)*e,-.75-1.7*e-.15*math.sin(u*9)*e), 'mutlu' if u > .8 else 'acik', 'gul', z=.85+h); g = ys((u-2.5)/.35); cocuk(t, (.16*e*(1-g)-.12*g,.06*math.sin(u*6)*g,.02), (-.9-1.5*e,-.9-1.5*e), 'saskin' if .9 < u < 2.3 else ('mutlu' if u > 2.5 else kc), 'o' if .9 < u < 2.3 else 'gul', z=1.75+.09*abs(math.sin(u*7+1))*g)
    if ad not in ('pazar',): TAS[0,7,4].rotation_euler = (0,0,0)
    kes('bas', bas); hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera((hx,hy,hz_), H, az, el_, fs, f)
if __name__ == '__main__': uret(durum, N)
