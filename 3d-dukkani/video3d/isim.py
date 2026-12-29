"""Duvardaki İsim: kardeşi olacak Mert'in kenarda kalışı ve adını da duvara yazan ev lambası (Blender/Cycles).
Kullanım: python isim.py <doku_klasörü> <kare_klasörü> [kare,...]      Doku: outfit800.ttf, isim.png (marka/cizim-isim.png). Mert ve babası Pati filmindekilerdir.
"""
from film import *
T = dict(haber=0, soru=3.9, yalniz=7.6, ciz=10.7, baski=13.5, isik=19.2, gulum=23.8, cevir=26.6, yan=32.9, bebek=38.2, son=42.2)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]
MERT = insan('mert', .82, '#E8A92B', '#2F6FB5', '#5A3423', 'kerem'); BABA = insan('baba', 1.12, '#3F7F6A', '#F1E3CB', '#3A251A', 'genc', TEN2); ANNE = insan('anne', 1.04, '#E08C7A', '#FFF1DC', '#5A3423', 'anne'); NINE = insan('nine', .98, '#8E6BB0', '#F7F5F0', '#E6E1DA', 'nine'); DEDE = insan('dede', 1.06, '#7C5A3C', '#5E4430', '#EFEDE6', 'dede', TEN2)
KRN = kure(mat('karin', '#E08C7A', 0, .85), 1.12, (0,-.95,1.75), (1.05,.9,1.0), seg=40); KRN.parent = ANNE[0]
# ---------- EV LAMBASI: genişlik 3, taban z=0, yüz -y
def evl(ad, g=None):
    A = bos(ad); B = baski(ad+'b', '#F6EBDA', g, .6, lh=.08); C = baski(ad+'c', '#E4602B', g, .45, lh=.08); D = baski(ad+'d', '#8A5836', g, .5, lh=.07); Y = baski(ad+'y', '#3F7A4E', g, .6, lh=.07); I = baski(ad+'i', '#8A6A44', g, .5, lh=.08) if g else mat(ad+'i', '#6B5236', 0, .5, em='#FFC46A', guc=0)
    bes = [(-1.4,0),(1.4,0),(1.4,1.9),(0,3.3),(-1.4,1.9)]; h = [plaka(D, [(2.0*math.copysign(abs(math.cos(a))**.6, math.cos(a)), 1.55*math.copysign(abs(math.sin(a))**.6, math.sin(a))) for a in [2*PI*k/64 for k in range(64)]], .3, 0, .06)]
    for y in (-1.05, .85): h.append(uygula(plaka(B, bes, .2, 0, .03), DIK, (0,y+.2,.3)))
    h += [kutu(B, (.2,1.9,1.9), (s*1.3,0,1.25), bev=.03) for s in (-1, 1)]; L = math.hypot(1.75,1.75)
    h += [kutu(C, (L+.05,2.6,.2), (s*.84,-.1,2.98), (0,s*PI/4,0), bev=.05) for s in (-1, 1)]+[kutu(C, (.42,.42,.95), (.85,.2,3.55), bev=.05), koni(Y, .42, .03, .9, (-1.65,-1.0,.85)), koni(Y, .34, .03, .7, (-1.65,-1.0,1.25)), koni(Y, .34, .03, .75, (1.68,-1.05,.72))]
    birles(h, ad+'_g', A); w_ = []
    def pn(P): return uygula(plaka(I, P, .06, 0, 0), DIK, (0,-1.05,.3))
    w_ = [pn([(-.36,.02),(.36,.02),(.36,.85)]+[(.36*math.cos(a), .85+.36*math.sin(a)) for a in [PI*k/14 for k in range(1,14)]]+[(-.36,.85)])]+[pn([(s*.88-.3,.85),(s*.88+.3,.85),(s*.88+.3,1.5),(s*.88-.3,1.5)]) for s in (-1, 1)]+[pn([(.33*math.cos(a), 2.15+.33*math.sin(a)) for a in [2*PI*k/32 for k in range(32)]])]
    p = birles(w_, ad+'_p', A); q = birles([kutu(B, (.05,.06,.66), (s*.88,-1.13,1.475), bev=0) for s in (-1, 1)]+[kutu(B, (.62,.06,.05), (s*.88,-1.13,1.475), bev=0) for s in (-1, 1)], ad+'_q', A); return A, None if g else GUC(I)
EVL, EVG = evl('evl'); BSL, BSG = evl('bsl', 'bas'); pl_, PAR = nokta('parilti', '#FFC88A', .35)
# ---------- duvardaki ışık: açı -> x = D tan(açı)
IM, IG = isikli_mat('isik1', '#FFD592', 0); IY, IYG = isikli_mat('isik2', '#FFC070', 0); LK = []; g_ = random.Random(11)
def leke(L, aci, z, kat=0): L = duz(birles(L)); LK.append((L, aci, z, kat)); return L
A_NIL, A_MERT = 0., -54.; NZ = 9.4
leke([yassi_yazi(IM, 'NİL', 1.85)], A_NIL, NZ); leke([yassi_yazi(IY, 'NİL', 1.85, .06)], A_NIL, NZ, 1); leke([yassi_yazi(IM, 'MERT', 1.85)], A_MERT, NZ); leke([yassi_yazi(IY, 'MERT', 1.85, .06)], A_MERT, NZ, 1)
for k in range(150):
    a = g_.uniform(-74, 60); z = g_.uniform(5.4, 12.6)
    if abs(z-NZ) < 1.65 and (abs(a-A_NIL) < 25 or abs(a-A_MERT) < 22 or abs(a+23) < 9): continue
    b = g_.random(); leke([yassi(IM, [(x, y) for x, y in (yld(.16+.24*g_.random(), n=5, ic=.45, d=g_.random()) if b < .4 else [(.09*math.cos(q), .09*math.sin(q)) for q in [2*PI*j/14 for j in range(14)]])])], a, z)
KLP = leke([yassi(IM, [(.62*math.sin(a)**3, .62*.0625*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))) for a in [2*PI*k/60 for k in range(60)]])], A_NIL-23.0, NZ)
DV = 5.4                                                      # lamba ile duvar arası (izdüşüm için)
def isikduvar(g, don, x0=0.):                                # g: parlaklık, don: evin dönüş açısı (derece)
    IG.default_value = .62*g; IYG.default_value = .22*g
    for o, a, z, kat in LK:
        q = a+don; v = abs(q) < 66 and g > .005; o.hide_render = not v
        if v: x = x0+DV*math.tan(math.radians(q)); o.location = (x, YD-.03-.004*kat, z)
# ---------- SALON, BEBEK ODASI
SAL, _ = oda('salon', '#E7CDB4'); G1, *_ = gok_mat('gok1', '#FFE9C9', '#A9D2F2', 1.0, 5, 13); PEN = bos('pen', SAL); pencere(PEN, -4.4, 8.2, 4.4, 5.4, G1); hali(SAL, '#C7514F', '#FFF1DC', 5.6, (0,-2.6,0))
KLT = mat('koltuk', '#5C8F8A', 0, .95); KOL = bos('koltuk', SAL); birles([kutu(KLT, (9.4,3.0,1.7), (0,3.0,1.2), bev=.4), kutu(KLT, (9.4,1.1,4.0), (0,4.2,2.6), bev=.45)]+[kutu(KLT, (1.2,3.2,2.7), (s*4.6,3.0,1.6), bev=.4) for s in (-1, 1)], 'koltuk_g', KOL)
for q, (x, z, c) in enumerate(((1.2,10.2,'#F2A79B'),(3.6,11.0,'#8FCBB8'),(3.5,8.6,'#F7CF7A'))): kutu(CER, (2.0,.2,2.0), (x,YD-.05,z), bev=.08).parent = SAL; kure(mat(f'tb{q}', c, 0, .8), .58, (x,YD-.2,z), (1,.08,1), seg=24).parent = SAL
MSA = masa(None); KGT, KGE = kagit('kagit_o', 'isim.png', 3.3, 4.03, (0,-6.4,2.5)); EL = kol_on('el_ciz', bpy.data.materials['babak'], TEN2, [(.25,-.35,.12),(1.1,-1.7,.75),(1.9,-3.6,1.6)], True)
BLK = [mat(f'blok{k}', c, 0, .5) for k, c in enumerate(('#F26B2A','#4C86C6','#5FA886','#F2B22F','#D9534A'))]; KUL = [kutu(BLK[k], (.95,.95,.95), bev=.1) for k in range(5)]; HRF = []
for k, h in enumerate('MERTİ'[:4]): y = yaz(BEYAZ, h, .62, 0, 0, 0, .05); uygula(y, DIK, (0,-.49,0)); y.parent = KUL[k]
BOD, _ = oda('bebekoda', '#5D7596', supur=1.0); hali(BOD, '#E9D8BE', '#F2A65A', 5.2, (0,-3.4,0)); AHS = mat('besikm', '#F4EADB', 0, .5)
KMD = bos('komodin', BOD); birles([kutu(AHS, (6.4,2.4,3.6), (0,3.4,1.9), bev=.16)]+[kutu(CER, (2.8,.1,1.3), (sx*1.5,2.16,z), bev=.05) for sx in (-1,1) for z in (1.1,2.7)]+[kure(TUR, .14, (sx*1.5,2.05,z), seg=14) for sx in (-1,1) for z in (1.1,2.7)], 'kmd_g', KMD)
BSK = bos('besik', None); birles([kutu(AHS, (5.4,.22,.28), (0,sy*1.4,z), bev=.08) for sy, u_ in ((-1,2.35),(1,3.5)) for z in (1.2,u_)]+[koni(AHS, .09, .09, u_-1.3, (-2.4+.6*k,sy*1.4,(u_+1.2)/2), v=14) for k in range(9) for sy, u_ in ((-1,2.35),(1,3.5))]+[kutu(AHS, (.3,3.0,4.2), (sx*2.7,0,2.1), bev=.12) for sx in (-1,1)]+[kutu(BEYAZ, (5.1,2.6,.6), (0,0,1.6), bev=.2)], 'besik_g', BSK)
# bebek: kundakta uyuyan Nil
BEB = bos('bebek', None); KND = mat('kundak', '#FFF1DC', 0, .95); birles([kure(KND, .95, (.95,0,0), (1.5,.95,.85), seg=36), kure(TEN, .78, (-.55,-.12,.18), seg=40), kure(KND, .84, (-.62,.10,.22), (1,.98,1.02), seg=36), kure(PEMBE, .13, (-.86,-.80,.02), (1,.4,.7), seg=14), kure(PEMBE, .13, (-.20,-.80,.02), (1,.4,.7), seg=14), kure(TEN, .09, (-.53,-.90,.12), seg=14), tor(TUR, .62, .07, (.5,0,.02), (0,PI/2,0), 32)]
    +[boru(SIYAH, [(-.53+s*.27-.11+.0275*i, -.868-.02*math.sin(PI*i/8)+.03*0, .27-.07*math.sin(PI*i/8)) for i in range(9)], .024, 6) for s in (-1, 1)]+[boru(AGIZ, [(-.66+.022*i, -.885, -.08-.05*(1-((i-6)/6)**2)) for i in range(13)], .026, 6)], 'bebek_g', BEB)
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f
YOL = dict(haber=[(0,0,0,4.2,13.4,-4,5,20),(1.7,0,0,4.1,12.6,-1,5,20),(3.9,-.9,-3,3.0,8.2,2,5,10)],
           soru=[(0,.2,0,4.9,14.6,3,5,30),(3.7,.1,0,4.8,13.4,-2,5,30)],
           yalniz=[(0,0,-4,2.5,9.2,-8,9,10),(3.1,0,-4,2.5,7.8,-2,8,10)],
           ciz=[(0,0,-7.1,2.5,7.8,0,76,14),(2.8,0,-7.0,2.5,7.0,0,74,14)],
           baski=[(0,0,-6.6,3.7,7.0,-10,13,5),(2.6,0,-6.4,3.8,7.4,-4,11,5),(5.7,.05,-4.8,4.1,11.2,4,8,6)],
           isik=[(0,0,1,6.3,14.2,-4,3,30),(4.6,0,1,6.6,13.0,1,2,30)],
           gulum=[(0,-.45,-3,4.3,11.4,6,2,14),(2.8,-.5,-3,4.0,9.6,2,3,14)],
           cevir=[(0,0,1,6.4,13.4,4,3,30),(3.0,-.35,1,7.0,14.4,0,2,30),(6.3,-.35,1,7.2,13.8,-1,2,30)],
           yan=[(0,-.15,-3,4.2,12.6,0,2,24),(5.3,-.25,-3,4.6,13.6,1,2,26)],
           bebek=[(0,-.1,-2,4.5,12.2,-4,7,24),(4.0,-.2,-1,5.6,14.4,1,5,30)])
goster = gosterici([MERT[0], BABA[0], ANNE[0], NINE[0], DEDE[0], YAZ, EVL, BSL, SAL, BOD, MSA, KGT, EL, BSK, BEB]+KUL+[x[0] for x in LK])
def ev_koy(yer, rz, g, s=.82): serbest(EVL, yer, (0,0,rz), s); EVG.default_value = 2.4*g; pl_.energy = 150*g; PAR.location = (yer[0], yer[1]-2.3, yer[2]+1.3)
def gece(g):                                                  # bebek odası: karanlıktan lamba ışığına
    kar_mod('karan', 'lambali', .16*g); IS['ana'].energy += 250*g; nk.energy = 330*g; nk.color = srgb('#FFCB90')[:3]; NOK.location = (0,-2.0,8.2)
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); nk.energy = 0; NOK.location = (0,-5,6); pl_.energy = 0; f = None; kr = kirpik(t); kp = kirpik(t, 1.3); kq = kirpik(t, 2.1); bas = 999; EVG.default_value = 0; don = 0; g = 0
    if ad == 'haber':
        mod('gunduz'); goster(SAL, MERT[0], ANNE[0], BABA[0], *KUL[:3]); e = ys((u-1.5)/.6); h = .09*abs(math.sin(u*7))*(u < 1.4)
        otur(ANNE, 1.6, 1.6, t, (.12,.05,-.12), (-1.0,-1.0), rz=-.05, z=-.35); ANNE[2][-1].rotation_euler = (-.75,0,.55); ANNE[2][1].rotation_euler = (-.75,0,-.55); yuz(ANNE, 'mutlu' if u < 2.4 else 'acik', 'konus' if .2 < u < 1.5 and (u*3.2) % 1 < .55 else 'gul')
        otur(BABA, 4.3, 2.3, t, (.12,-.06,-.45), (-.3,-1.0), rz=-.2, z=-.45); yuz(BABA, 'mutlu', 'gul'); otur(MERT, -1.25, -3.0, t, (-.10*(1-e)+.26*e,0,.55*(1-e)-.12*e), (-.75,-.75), rz=.12, z=h-.05); yuz(MERT, 'kapali' if 1.7 < u < 1.85 or 3.1 < u < 3.22 else ('mutlu' if u < 1.1 else 'saskin' if u < 2.0 else 'acik'), 'gul' if u < 1.4 else ('o' if u < 1.95 else 'uz'), 'kas_uz' if u > 2.0 else None)
        for k, (x, y, z, r) in enumerate(((-3.0,-4.6,.5,.3),(.5,-4.7,.5,-.4),(-2.2,-5.3,.5,.9))): serbest(KUL[k], (x,y,z), (0,0,r))
    elif ad == 'soru':
        mod('gunduz'); goster(SAL, ANNE[0], NINE[0], DEDE[0], BABA[0], MERT[0]); otur(ANNE, 0, 1.0, t, (.05,.05*math.sin(u*2),.25*math.sin(u*1.7)), (-1.0,-1.0), z=-.25); ANNE[2][-1].rotation_euler = (-.75,0,.55); ANNE[2][1].rotation_euler = (-.75,0,-.55); yuz(ANNE, 'mutlu', 'gul')
        ko = lambda q: 'konus' if (u*3.0+q) % 1 < .55 else 'gul'
        otur(NINE, -2.75, .4, t, (.10,.08*math.sin(u*3),.55), (-1.3-.2*math.sin(u*4),-1.0), rz=.55, z=-.25); yuz(NINE, 'mutlu' if u > 1.8 else 'acik', ko(0)); otur(DEDE, 2.85, .3, t, (.10,.08*math.sin(u*3+1),-.5), (-1.0,-1.3-.2*math.sin(u*4+1)), rz=-.55, z=-.35); yuz(DEDE, 'mutlu' if u < 1.8 else 'acik', ko(.5) if u > .8 else 'gul'); otur(BABA, 1.7, 3.0, t, (.1,0,-.3), (-.3,-.3), z=.5); yuz(BABA, 'mutlu', 'gul')
        otur(MERT, -1.9, -3.6, t, (.10-.1*ys((u-2.2)/.5),0,-.45*math.sin(u*1.4)), (-.3,-.3), rz=PI-.35, z=-1.9); yuz(MERT)
    elif ad == 'yalniz':
        mod('gunduz'); IS['ana'].energy = 2300; goster(SAL, MERT[0], *KUL[:4]); gorunur(PEN, False); e = ys((u-.6)/.7); otur(MERT, 0, -3.2, t, (.24,.03,.12*math.sin(u*1.1)), (-.95,-.95-.15*e*(1-ys((u-1.4)/.5))), rz=.06, z=-.35); yuz(MERT, 'kapali' if kr or 2.1 < u < 2.35 else 'acik', 'uz', 'kas_uz')
        for k in range(3): serbest(KUL[k], (-1.5+1.0*k,-6.0,.5), (0,0,.06*(k-1)))
        serbest(KUL[3], (1.5,-6.0+.25*(1-e),.5+1.7*(1-e)), (0,.3*(1-e),0))
    elif ad == 'ciz':
        mod('yuva'); goster(SAL, MSA, KGT, EL); gorunur(PEN, False); gorunur(KOL, False); nk.energy = 120; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (-2.5,-8,6.5); p = cl((u+.2)/2.4); e = .97-.94*p; KGE.default_value = e if p < 1 else -1; lx = .42*math.sin(u*12)*(1-.35*abs(2*p-1)); g_ = ys((u-2.3)/.35); EL.location = (lx*3.3+.32, -6.4+(e-.5)*4.03-.4-g_*1.2, 2.95+.03*abs(math.sin(u*22)))
    elif ad == 'baski':
        mod('gece'); goster(SAL, MSA, YAZ, BSL, MERT[0], BABA[0]); gorunur(PEN, False); gorunur(KOL, False); ks = .33; b0 = 2.48; YAZ.scale = (ks,)*3; YAZ.location = (0,-6.5,b0); by = b0+2.3*ks; s = .52; p = cl(.04+u/4.9); ty = .8*math.sin(u*4.6)*(1-ys((u-4.8)/.4)); TAB.location.y = ty
        serbest(BSL, (0,-6.55+ty*ks,by), (0,0,.38), s); L_ = by+4.25*s*p; bas = L_ if p < 1 else 999; KOP.location.z = (L_-b0)/ks+1.42+2.2*ys((u-4.85)/.7); xk = 2.6*math.sin(u*5.3)*(p < 1); YK.location.x = xk; nk.energy = 230; IS['ana'].energy *= 1.7; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (xk*ks,-7.9,L_+1.0)
        otur(MERT, -1.95, -3.0, t, (.12+.03*math.sin(u*2),.05,.26), (-.9,-.9), .0, .16); yuz(MERT, 'kapali' if kr else 'acik', 'uz' if u < 3.4 else 'gul'); otur(BABA, 2.35, -.9, t, (.2,-.06,-.14-.35*ys((u-3.2)/.6)), (-.7,-.5), -.75, -.16); yuz(BABA, 'mutlu' if u > 3.8 else ('kapali' if kp else 'acik'), 'gul'); f = (0,-6.5+2.4*ys((u-3.3)/1.8),3.8)
    elif ad in ('isik', 'cevir'):
        goster(BOD, EVL, MERT[0], BABA[0], ANNE[0]) if ad == 'isik' else goster(BOD, EVL, MERT[0], BABA[0]); d_ = ys((u-.7)/2.3) if ad == 'cevir' else 0; k = ys((u-.75)/.12)*(1-.25*math.exp(-max(0,u-.75)*7)*abs(math.cos((u-.75)*22))) if ad == 'isik' else 1; g = k; don = 27*d_; ev_koy((0,2.9,3.72), .0+math.radians(27)*d_, k); gece(k)
        if ad == 'isik':
            otur(MERT, -2.35, -.6, t, (-.18*k,0,-.30*k), (-.3,-.3), rz=PI-.35); otur(BABA, 2.7, -.2, t, (-.12*k,0,.2), (-.3,-.3), rz=PI+.35, z=-.6); otur(ANNE, 5.4, 1.2, t, (-.1,0,.2), (-.3,-.3), rz=PI+.7); yuz(MERT); yuz(BABA); yuz(ANNE)
        else:
            a = 1-ys((u-3.0)/.5); otur(BABA, 2.75, .45, t, (-.10,0,.25), (-.3,-.3), rz=PI+.75*a+.3*(1-a), z=-.75); BABA[2][-1].rotation_euler = (-1.35*a-.3,0,.35*a); otur(MERT, -2.6, -.5, t, (-.22,0,-.25-.15*d_), (-.3-1.9*ys((u-4.2)/.5),-.3), rz=PI-.35, z=.10*abs(math.sin(u*7))*(4.2 < u < 5.2)); yuz(MERT); yuz(BABA)
    elif ad == 'gulum':
        g = 1; goster(BOD, EVL, MERT[0]); ev_koy((0,2.9,3.72), 0, 1); gece(1); nk.energy = 0; pl_.energy = 60; IS['ana'].energy += 500; e = ys((u-.3)/.6)*(1-ys((u-1.55)/.5)); otur(MERT, -.6, -3.2, t, (-.04+.26*ys((u-1.7)/.5),.04,.22*math.sin(u*1.2)), (-.35,-.35), rz=.15); yuz(MERT, 'kapali' if 1.0 < u < 1.12 or 2.3 < u < 2.6 else 'acik', 'gul' if .35 < u < 1.65 else 'uz', 'kas_uz'); NOK.location = (-2,-7.5,6); nk.energy = 230
    elif ad == 'yan':
        g = 1; don = 27; goster(BOD, EVL, MERT[0], BABA[0]); ev_koy((0,2.9,3.72), math.radians(27), 1); gece(1); nk.energy = 0; IS['ana'].energy += 700; NOK.location = (-1.5,-8.5,6.5); nk.energy = 300; k2 = .4 < u < 1.0 or 1.35 < u < 2.2 or 2.8 < u < 4.1; sr = ys((u-4.0)/.6)
        otur(BABA, 1.55-.15*sr, -2.6, t, (.10,-.16*sr,-.40+.15*sr), (-.8,-.4), rz=-.45, z=-2.0); BABA[2][-1].rotation_euler = (-.75-.35*sr,0,-.15+.45*sr); yuz(BABA, 'mutlu' if u > 3.9 else ('kapali' if kp else 'acik'), 'konus' if k2 and (u*3.3) % 1 < .55 else 'gul')
        otur(MERT, -1.25+.35*sr, -3.7, t, (-.10+.05*sr,.20*sr,.45-.2*sr), (-.35,-.45), rz=.42-.2*sr); MERT[2][1].rotation_euler = (-.45-.6*sr,0,-.1); yuz(MERT, 'mutlu' if u > 3.6 else ('kapali' if kr else ('saskin' if 1.0 < u < 3.2 else 'acik')), 'o' if 1.0 < u < 3.0 else 'gul')
    else:
        g = 1; don = 27; goster(BOD, EVL, MERT[0], BSK, BEB); gorunur(KMD, True); ev_koy((0,2.9,3.72), math.radians(27), 1); gece(1); IS['ana'].energy += 500; nk.energy = 260; NOK.location = (1.5,-8.0,6.0); BSK.location = (.5,-3.0,0); nf = .02*math.sin(u*2.2); BEB.location = (.75,-3.45,2.95+nf); BEB.rotation_euler = (.12,.0,.0); BEB.scale = (1+nf*.5,)*3
        otur(MERT, -2.35, -2.2, t, (.24,.12,.55-.75*ys((u-2.2)/.8)), (-1.0,-1.45), rz=.55, z=-.05); yuz(MERT, 'mutlu' if u > 1.2 else 'acik', 'gul')
    isikduvar(g, don); kes('bas', bas); hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera((hx,hy,hz_), H, az, el_, fs, f)
if __name__ == '__main__': uret(durum, N)
