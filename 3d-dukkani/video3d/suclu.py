"""Suçlu Kim?: her gece spagetti yapan yazıcının gizemi; suçlu, sıcak tablayı yatak sanan kedi Pamuk (Blender/Cycles).
Kullanım: python suclu.py <doku_klasörü> <kare_klasörü> [kare,...]      Doku: outfit800.ttf. Can ve babası Değnek filmindekilerdir.
"""
from film import *
T = dict(cam=0, suc=3.9, ded=10.3, kam=14.2, gece=17.4, yaka=21.1, sicak=23.6, yatak=27.0, kabin=31.0, uyku=34.4, ama=37.2, son=40.6)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]
CAN = insan('can', .82, '#4C86C6', '#FFD27A', '#33211A', 'kerem'); BABA = insan('baba', 1.12, '#B4573F', '#F1E3CB', '#3A251A', 'genc', TEN2)
KS = .36; B0 = 2.48; BY = B0+2.3*KS; YAZ.scale = (KS,)*3; YAZ.location = (0,-6.3,B0)
# ---------- PAMUK: pofuduk beyaz kedi. PO oturan (yüz -y), PY kıvrılmış uyuyan
BYZ = mat('pamuk', '#F6F1E8', 0, .98); GRI = mat('pamuk2', '#C9B8A6', 0, .98); BRN = mat('burun', '#F2909A', 0, .6); GOZY = mat('gozy', '#7FC46B', 0, .3); PRL = mat('prl', '#FFFFFF', 0, .3, em='#FFFFFF', guc=1.2)
def bas_(g, c, k=1.):                                         # kafa: c merkez
    X = lambda x, y, z: (c[0]+x*k, c[1]+y*k, c[2]+z*k); g += [kure(BYZ, .92*k, c, (1.12,.92,.92), seg=44)]+[kure(BYZ, .30*k, X(s*.17,-.82,-.22), (1,.8,.8), seg=20) for s in (-1,1)]+[kure(BRN, .09*k, X(0,-1.03,-.08), (1.3,.8,.9), seg=14)]
    for s in (-1, 1): g += [koni(GRI, .38*k, .05*k, .72*k, X(s*.60,-.02,.86), (0,s*.32,0), 24), koni(BRN, .22*k, .03*k, .48*k, X(s*.60,-.20,.80), (0,s*.32,0), 20)]+[boru(GRI, [X(s*.38,-.90,-.20+.09*q),X(s*1.15,-.80,-.26+.2*q)], .014*k, 6) for q in (-1,0,1)]
    return X
def kedi_otur():
    A = bos('po'); K_ = bos('po_k', A, (0,-.25,2.35)); g = [kure(BYZ, 1.0, (0,.15,.95), (1.02,1.0,1.12), seg=44), kure(GRI, .5, (0,.75,1.4), (1.2,.8,1.1), seg=24)]+[kure(BYZ, .3, (s*.36,-.80,.20), (1,1.35,.72), seg=20) for s in (-1,1)]+[koni(BYZ, .27, .24, 1.1, (s*.36,-.62,.72), v=20) for s in (-1,1)]; birles(g, 'po_g', A)
    h = []; bas_(h, (0,0,0)); birles(h, 'po_h', K_); L = {}
    L['acik'] = birles([kure(GOZY, .20, (s*.37,-.75,.12), (1,.55,1.1), seg=24) for s in (-1,1)]+[kure(SIYAH, .13, (s*.37,-.84,.12), (1,.5,1.2), seg=20) for s in (-1,1)]+[kure(PRL, .045, (s*.37+.05,-.905,.19), seg=10) for s in (-1,1)], 'po_a', K_)
    L['parlak'] = birles([kure(mat('gparlak', '#C8FFD0', 0, .3, em='#C8FFD0', guc=3), .22, (s*.37,-.76,.12), (1,.55,1.1), seg=24) for s in (-1,1)], 'po_p', K_)
    L['kapali'] = birles([boru(SIYAH, [(s*.37-.17+.0425*q, -.86, .10-.09*math.sin(PI*q/8)) for q in range(9)], .032, 6) for s in (-1,1)], 'po_c', K_)
    KY = bos('po_t', A, (.55,.85,.35)); birles([boru(BYZ, [(.0+.16*q,.1*math.sin(q*.6),.02*q*q) for q in range(10)], .17, 12), kure(GRI, .2, (1.45,-.08,1.62), seg=16)], 'po_tg', KY); return A, K_, L, KY
PO, POK, POL, POT = kedi_otur()
def kedi_uyu():
    A = bos('py'); G = bos('py_b', A); birles([kure(BYZ, 1.2, (.15,.1,.62), (1.18,.92,.62), seg=48), kure(GRI, .7, (.55,.35,.95), (1.1,.8,.55), seg=28), kure(BYZ, .5, (.95,-.30,.42), (1,.9,.8), seg=24)], 'py_g', G); h = []; X = bas_(h, (-.72,-.62,.72), .86); birles(h+[boru(SIYAH, [X(s*.37-.17+.0425*q, -.87, .06-.09*math.sin(PI*q/8)) for q in range(9)], .030, 6) for s in (-1,1)], 'py_h', A)
    birles([kure(BYZ, .24, (-.35,-1.32,.18), (1.3,1,.7), seg=18), kure(BYZ, .24, (-1.05,-1.30,.18), (1.3,1,.7), seg=18)], 'py_p', A); KY = bos('py_t', A, (1.25,-.05,.35)); birles([boru(BYZ, [(.42*math.sin(.32*q),-.28*q+.02*q*q,-.10+.012*q) for q in range(7)], .17, 12), kure(GRI, .2, (.42*math.sin(.32*6),-.28*6+.72,-.03), seg=16)], 'py_tg', KY); return A, G, KY
PY, PYB, PYT = kedi_uyu()
def poz(yer, rz=0, s=1., bas=(0,0,0), goz='acik', t=0): serbest(PO, yer, (0,0,rz), s); POK.rotation_euler = bas; POT.rotation_euler = (0,0,.35*math.sin(t*2.2)); [setattr(o, 'hide_render', k != goz) for k, o in POL.items()]
def uyut(yer, rz=0, s=1., t=0): serbest(PY, yer, (0,0,rz), s); n = .035*math.sin(t*2.1); PYB.scale = (1+n*.3,1+n*.3,1+n); PYT.rotation_euler = (0,0,.18*math.sin(t*1.7))
# ---------- SPAGETTİ: üst üste ilmekler; SP[k] büyüyen yığınlar
SPM = mat('spag', '#FF7A2E', 0, .4)
def yigin(ad, n, r, h, tohum, ata=None):
    g = random.Random(tohum); L = []
    for _ in range(n):
        a = g.uniform(0,6.28); m = Vector((g.gauss(0,r*.32), g.gauss(0,r*.32), 0)); P = []; q0 = g.uniform(.35,.6)*r; f1, f2 = g.uniform(.7,1.5), g.uniform(.6,1.4); zz = g.random()
        for k in range(46): b = a+k*.30; q = q0*(1+.45*math.sin(k*.23*f2+a)); d = Vector((q*math.cos(b*f1),q*math.sin(b),0))+m+Vector((.012*k*g.uniform(-.4,.4),0,0)); u = min(1, d.length/r); P.append((d.x,d.y,.05+h*(1-u*u*.85)*(.35+.65*zz)*(.72+.28*math.sin(k*.9+a))))
        L.append(boru(SPM, P, .040, 7))
    A = bos(ad, ata); birles(L, ad+'_g', A); return A
SP = [yigin(f'sp{k}', n, r, h, 5+k) for k, (n, r, h) in enumerate(((3,.7,.22),(8,1.0,.6),(18,1.45,1.25)))]; SPK = yigin('spk', 9, .85, .42, 31)
# ---------- ATÖLYE ODASI
ODA, DVM = oda('oda', '#CFE0D8'); GK, GA, GB, GG = gok_mat('gok1', '#FFE9C9', '#A9D2F2', 1.0, 5, 13); PEN = bos('pen', ODA); pencere(PEN, 4.6, 8.8, 4.2, 5.0, GK); AYG = kure(isik_bul('ayg', '#FFF3CF', 1.6), .75, (5.4,YD-.12,10.0), (1,.06,1), seg=36); AYG.parent = ODA; hali(ODA, '#E0A94A', '#FFF1DC', 5.4, (0,-3.0,0))
birles([kutu(AH, (4.8,1.0,.22), (-4.4,YD-.6,z), bev=.05) for z in (7.6,10.2)]+[tor(mat(f'mak{k}', c, 0, .45), .62, .30, (-6.0+1.55*k,YD-.65,8.65 if k < 3 else 11.2), DIK, 36) for k, c in enumerate(('#F26B2A','#3FA796','#F2B22F'))]+[koni(mat(f'kav{k}', c, 0, .45), .38, .38, .9, (-5.8+1.3*k,YD-.6,10.8), v=26) for k, c in enumerate(('#E5736B','#8FCBB8'))], 'raflar', ODA)
SAAT = bos('saat', ODA, (.2,YD-.15,11.6)); birles([koni(CER, 1.15, 1.15, .18, (0,0,0), DIK, 60), tor(TUR, 1.15, .12, (0,-.05,0), DIK, 60)]+[kutu(SIYAH, (.07,.05,.2), (.9*math.sin(PI*k/6),-.12,.9*math.cos(PI*k/6)), (0,PI*k/6,0), bev=.01) for k in range(12)]+[kutu(SIYAH, (.17,.07,.62), (.30,-.15,0), (0,PI/2,0), bev=.02), kutu(SIYAH, (.12,.07,.9), (0,-.17,.42), bev=.02), kure(TUR, .1, (0,-.18,0), seg=12)], 'saat_g', SAAT)
MSA = masa(None, w=15, d=6.4)
# baba için ayar ekranı yerine filament makarası; dedektif kasketi ve büyüteç
MKR = bos('makara'); birles([tor(SPM, .62, .30, (0,0,0), DIK, 44)]+[koni(KOYU, .95, .95, .08, (0,s*.32,0), DIK, 44) for s in (-1,1)]+[koni(BEYAZ, .28, .28, .7, (0,0,0), DIK, 28)], 'makara_g', MKR)
KSM = mat('kasket', '#8A6742', 0, .95); KSM2 = mat('kasket2', '#5F452B', 0, .95); KSK = bos('kasket', CAN[1], (0,0,0)); birles([kure(KSM, 1.62, (0,.02,.48), (1.02,1.02,.80), seg=48), tor(KSM2, 1.56, .12, (0,.02,.62), seg=60), kure(KSM, 1.0, (0,-1.32,.66), (1.05,.72,.12), (.22,0,0), 30), kure(KSM, 1.0, (0,1.35,.62), (1.0,.62,.12), (-.2,0,0), 30), kure(TUR, .2, (0,.02,1.78), seg=18)], 'kasket_g', KSK)
BYT = bos('buyutec'); CAMB, CBG = isikli_mat('camb', '#BFE6FF', .10); birles([tor(KOYU, .62, .09, (0,0,0), DIK, 44), koni(KSM2, .11, .13, 1.0, (0,0,-1.15), v=18)], 'byt_g', BYT); duz(koni(CAMB, .58, .58, .02, (0,0,0), DIK, 44)).parent = BYT
# gece kamerası: üç ayak, göz, kırmızı ışık
KMR = bos('kamera'); LED = mat('led', '#FF3B30', 0, .4, em='#FF3B30', guc=3); birles([kure(CER, .62, (0,0,1.5), (1,1,1), seg=36), koni(SIYAH, .40, .40, .2, (0,-.52,1.5), DIK, 36), kure(KOYU, .24, (0,-.60,1.5), (1,.5,1), seg=24)]+[koni(KOYU, .05, .07, 1.0, (.42*math.sin(a),.42*math.cos(a),.48), (-.42*math.cos(a),.42*math.sin(a),0), 12) for a in (0,2.1,4.2)], 'kmr_g', KMR); kure(LED, .08, (0,-.53,1.93), seg=12).parent = KMR; GLED = GUC(LED)
# gölge: duvarda büyüyen kedi silueti (yüz sola)
GLG = mat('golge', '#0C1326', 0, 1); GOL = bos('golge_o'); EL = lambda cx, cz, a, b, n=40: [(cx+a*math.cos(2*PI*k/n), cz+b*math.sin(2*PI*k/n)) for k in range(n)]
for P in (EL(0,1.05,1.75,1.0), EL(-1.95,2.15,.92,.82), [(-2.75,2.5),(-2.62,3.55),(-2.0,2.9)], [(-1.95,2.9),(-1.35,3.5),(-1.18,2.4)], [(-1.4,1.0),(-1.05,1.0),(-1.1,-.4),(-1.45,-.4)], [(-.75,1.0),(-.4,1.0),(-.55,-.4),(-.9,-.4)], [(.75,1.0),(1.15,1.0),(1.0,-.4),(.65,-.4)], [(1.2,1.0),(1.6,1.0),(1.7,-.4),(1.35,-.4)], [(1.4,1.2)]+[(1.5+1.25*math.sin(.17*q)+.0,1.4+.24*q) for q in range(10)]+[(1.8+1.25*math.sin(.17*q)+.0,1.35+.24*q) for q in range(9,-1,-1)]): o = yassi(GLG, P); o.parent = GOL
# kedi yatağı: yastıklı halka, iki kulak, isimlik; baskı ve gerçek
def yatak_(ad, g=None):
    A = bos(ad); K = baski(ad+'k', '#F26B2A', g, .5, lh=.05); Y = baski(ad+'y', '#FFF1DC', g, .8, lh=.05); birles([tor(K, 1.55, .36, (0,0,.36), seg=64), koni(K, 1.6, 1.6, .2, (0,0,.1), v=64)]+[koni(K, .42, .08, .75, (s*1.05,1.1,.95), (0,s*.22,0), 26) for s in (-1,1)]+[kure(Y, 1.32, (0,0,.30), (1,1,.20), seg=44), kutu(Y, (1.75,.16,.52), (0,-1.86,.40), bev=.06), uygula(yaz(KOYU if not g else baski(ad+'s', '#3A2A20', g, .5, lh=.05), 'PAMUK', .36, 0, 0, 0, .05), DIK, (0,-1.94,.40))], ad+'_g', A); return A
YTK = yatak_('ytk'); YTB = yatak_('ytb', 'bas')
# kapaklı kabin: ahşap çerçeve, cam yüzler, menteşeli ön kapak
KBN = bos('kabin', None, (0,-6.3,B0)); GC, _ = isikli_mat('kcam', '#BFE3FF', .014); x_, y_, z_ = 2.75, 2.55, 7.55; KC = mat('kabinc', '#E9C48A', 0, .6)
birles([kutu(KC, (.24,.24,z_), (sx*x_,sy*y_,z_/2), bev=.05) for sx in (-1,1) for sy in (-1,1)]+[kutu(KC, (2*x_+.3,2*y_+.3,.26), (0,0,z_+.05), bev=.08), kutu(KC, (2*x_+.3,.24,.2), (0,y_,.1), bev=.04)]+[kutu(KC, (.24,2*y_,.2), (s*x_,0,.1), bev=.04) for s in (-1,1)], 'kabin_g', KBN); [setattr(duz(kutu(GC, (.02,2*y_-.2,z_-.2), (s*x_,0,z_/2), bev=0)), 'parent', KBN) for s in (-1,1)]
KPK = bos('kapak', KBN, (-x_,-y_-.14,0)); birles([kutu(KC, (.24,.14,z_-.1), (q,0,z_/2), bev=.04) for q in (.12,2*x_-.12)]+[kutu(KC, (2*x_,.14,.24), (x_,0,q), bev=.04) for q in (.14,z_-.14)]+[kure(TUR, .16, (2*x_-.14,-.16,z_/2), seg=18)], 'kapak_g', KPK); duz(kutu(GC, (2*x_-.3,.02,z_-.3), (x_,0,z_/2), bev=0)).parent = KPK
KLT = mat('koltuk', '#6E86A8', 0, .95); KOL = bos('koltuk', None, (0,-1.0,0)); birles([kutu(KLT, (7.6,3.0,1.6), (0,.2,.9), bev=.4), kutu(KLT, (7.6,1.0,4.6), (0,1.6,2.6), bev=.45)]+[kutu(KLT, (1.0,3.0,2.6), (s*3.9,.1,1.5), bev=.38) for s in (-1,1)], 'koltuk_g', KOL); BTN = kure(mat('batt', '#F2C46B', 0, .98), 1., (0,0,0), (3.3,1.2,.95), seg=48)
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f
YOL = dict(cam=[(0,0,-6.0,4.1,7.6,-8,12,10),(1.6,0,-6.0,4.4,9.2,-3,9,12),(3.9,0,-5.6,4.7,11.0,0,8,14)],
           suc=[(0,.7,-4,4.3,11.6,6,6,14),(2.2,.7,-4,4.3,11.2,4,6,14),(3.9,.4,-4,4.2,11.2,2,6,14),(6.4,.2,-4,4.1,10.6,0,6,14)],
           ded=[(0,0,-4,3.4,8.8,-6,4,14),(1.7,0,-4,3.5,7.8,-2,4,14),(1.75,2.5,-5,4.2,9.6,8,8,12),(3.9,2.6,-5,4.1,8.8,4,8,12)],
           kam=[(0,2.3,-6.6,3.9,8.6,12,8,8),(3.2,1.5,-6.4,4.4,10.4,6,8,10)],
           gece=[(0,0,-4,6.1,13.6,0,6,30),(3.7,0,-4,6.1,12.8,0,6,30)],
           yaka=[(0,0,-6.0,4.6,9.4,0,8,14),(.5,0,-6.0,4.4,7.0,0,8,14),(2.5,0,-6.0,4.4,6.4,2,8,14)],
           sicak=[(0,0,-6.2,4.0,5.6,-10,20,8),(3.4,0,-6.2,4.2,6.8,3,17,10)],
           yatak=[(0,0,-6.2,4.0,6.6,-8,14,8),(2.4,0,-6.0,4.3,9.8,-2,11,12),(4.0,.0,-5.6,4.5,11.6,1,9,14)],
           kabin=[(0,-.1,-5.4,5.4,15.2,-8,8,20),(3.4,-.1,-5.4,5.4,14.4,-3,8,20)],
           uyku=[(0,0,-2,4.3,11.2,4,8,16),(2.8,0,-2,4.3,10.4,0,8,16)],
           ama=[(0,4.8,-6.2,3.3,7.0,-4,22,10),(.8,4.6,-6.2,3.5,7.0,-3,20,10),(2.0,.2,-6.2,9.6,7.6,3,7,12),(3.4,.1,-6.2,9.8,7.0,5,6,12)])
goster = gosterici([CAN[0], BABA[0], YAZ, PO, PY, ODA, MSA, MKR, KSK, BYT, KMR, GOL, YTK, YTB, KBN, KOL, BTN, SPK]+SP, [KSK, SPK, BYT, MKR])
def gok(g): GA.default_value, GB.default_value = (srgb('#2E4684'), srgb('#0D1736')) if g else (srgb('#FFE9C9'), srgb('#A9D2F2')); GG.default_value = .55 if g else 1.; gorunur(AYG, g)
def yazici(t, x=None, z=3.0): KOP.location.z = 2.3+z; YK.location.x = x if x is not None else 1.6*math.sin(t*4); TAB.location.y = 0
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); nk.energy = 0; NOK.location = (0,-5,6); f = None; kr = kirpik(t); kp = kirpik(t, 1.3); bas = 999; GLED.default_value = 3*(math.sin(t*6) > -.2); KPK.rotation_euler.z = 0; kon = lambda q=0: (u*3.2+q) % 1 < .55; RNK(DVM).default_value = srgb('#CFE0D8')
    tt = lambda P, x, y, bas=(0,0,0), k=(-.5,-.5), **q: otur(P, x, y, t, bas, k, **q); tabla = lambda k=0: (0,-6.35+k,BY); zpl = lambda j: .09*abs(math.sin(j))
    if ad == 'cam':
        mod('gunduz'); goster(ODA, MSA, YAZ, CAN[0], BABA[0], SP[2]); gok(False); yazici(t, .5*math.sin(u*3), 5.2); serbest(SP[2], tabla(), (0,0,.1*u), 1.12+.05*math.sin(u*5)*(u < 1)); h = .10*abs(math.sin(u*8))*(u < 1.2)
        tt(CAN, -2.55, -2.9, (.16,.05,.42), (-1.5,-1.5) if u < 1.6 else (-.6,-.6), rz=.15, z=1.0+h); yuz(CAN, 'saskin' if u < 2.4 else ('kapali' if kr else 'acik'), 'o' if u < 2.2 else 'uz'); tt(BABA, 2.6, -2.2, (.20,-.05,-.42), (-1.2,-1.2-.9*ys((u-1.8)/.5)), rz=-.15, z=.55+h*.6); yuz(BABA, 'kapali' if 2.6 < u < 3.1 else ('saskin' if u < 2.6 else 'acik'), 'o' if u < 1.7 else 'uz', 'kas_uz' if u > 2.6 else None)
    elif ad == 'suc':                                          # önce ayarlar (ekranı gösterir), sonra filament, sonra Can
        mod('gunduz'); goster(ODA, MSA, YAZ, CAN[0], BABA[0], SP[1]); gok(False); yazici(t, 0, 5.2); serbest(SP[1], tabla(), (0,0,.4), 1.1); a = u < 2.3; b = 2.3 <= u < 3.95; c = ys((u-3.95)/.3)
        if a: tt(BABA, 2.95, -2.3, (.34,0,-.18+.05*math.sin(u*9)), (-1.25-.12*math.sin(u*9),-.4), rz=-.12, z=.55); yuz(BABA, 'acik', 'konus' if kon() else 'duz', 'kas_kiz')
        elif b: tt(BABA, 2.95, -2.3, (.10,.05,-.25+.05*math.sin(u*9)), (-1.75,-.4), rz=-.1, z=.55); yuz(BABA, 'acik', 'konus' if kon() else 'duz', 'kas_kiz'); gorunur(MKR, True); serbest(MKR, (1.35,-4.2,4.35+.06*math.sin(u*9)), (0,.25*math.sin(u*6),1.05), .85)
        else: tt(BABA, 2.95, -2.3, (.12,0,-.75), (-1.45-.10*math.sin(u*9),-.5), rz=-.35, z=.55); yuz(BABA, 'acik', 'konus' if kon() and u < 5.8 else 'duz', 'kas_kiz')
        tt(CAN, -2.7, -2.9, (.12-.2*c,.06*math.sin(u*1.7),.50+.1*c), (-.5-1.0*c,-.5-1.0*c), rz=.12, z=1.0+.14*abs(math.sin((u-4)*8))*(4.0 < u < 4.5)); yuz(CAN, 'saskin' if c > .5 and u < 6.0 else ('kapali' if kr else 'acik'), 'o' if c > .5 else 'duz')
    elif ad == 'ded':
        mod('yuva'); gok(True); nk.energy = 160; NOK.location = (-2,-8,7)
        if u < 1.75:
            goster(ODA, CAN[0], KSK, BYT); e = geri(cl((u-.25)/.4)); gorunur(PEN, True); KSK.location = (0,0,.34+1.6*(1-min(1,e))); q = ys((u-.6)/.35); tt(CAN, 0, -3.5, (.02,-.06,.12), (-.5-1.35*q,-.5), z=.0, rz=.0); CAN[2][-1].rotation_euler = (-.5-1.25*q,0,.45*q); yuz(CAN, 'acik', 'gul'); serbest(BYT, (-1.0,-5.2,2.35+1.0*q), (.0,-.2,0), .95)
        else:
            goster(ODA, MSA, YAZ, CAN[0], KSK, KMR); KSK.location = (0,0,.34); yazici(t, 0, 2.6); v = u-1.75; e = ys((v-.2)/.8); serbest(KMR, (3.55-.2*(1-e),-6.9+1.2*(1-e),2.48+1.3*(1-e)), (0,0,-.55), 1.0); tt(CAN, 3.0, -2.7, (.34,0,-.12), (-1.15-.3*(1-e),-1.15-.3*(1-e)), z=1.0, rz=-.05); yuz(CAN, 'mutlu' if v > 1.3 else ('kapali' if kr else 'acik'), 'gul')
    elif ad == 'kam':
        kar_mod('yuva', 'gece', ys((u-.4)/1.2)); gok(True); goster(ODA, MSA, YAZ, KMR, YTB); gorunur(YTB, False); p = .05+u/9; yazici(t, 1.7*math.sin(u*4.5), 1.4); nk.energy = 90; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (0,-7.8,4.6); serbest(KMR, (3.55,-6.9,2.48), (0,0,-.20+.5*math.sin(u*1.1)), 1.0)
        gorunur(KLP_, True); L_ = BY+1.4*(.25+.10*u); bas = L_; KOP.location.z = (L_-B0)/KS+1.42; f = (2.0,-6.6,4)
    elif ad == 'gece':                                         # gece görüşü: yeşilimsi, gölge duvarda büyür
        mod('karan'); IS['ana'].color = IS['dolgu'].color = srgb('#A6E8C0')[:3]; IS['ana'].energy = 1500; IS['dolgu'].energy = 1000; IS['arka'].energy = 900; BG.inputs[0].default_value = srgb('#4E8A70'); gok(True); goster(ODA, MSA, YAZ, GOL); gorunur(PEN, False); gorunur(AYG, False); yazici(t, 1.5*math.sin(u*4.5), 1.4+1.0*KS); gorunur(KLP_, True); L_ = BY+1.4*(.60+.02*u); bas = L_; KOP.location.z = (L_-B0)/KS+1.42
        a = ys((u-.9)/2.4); s = 1.0+.75*a; GOL.location = (6.6-5.4*a,YD-.26,3.7+.12*abs(math.sin(u*5))+.3*a); GOL.scale = (s,1,s); GOL.rotation_euler = (0,.03*math.sin(u*5),0)
    elif ad == 'yaka':
        fl = math.exp(-max(0,u-.05)*9)*(u >= .05); mod('yuva'); IS['ana'].energy = 3000*(1+1.6*fl); IS['dolgu'].energy = 1500*(1+1.6*fl); gok(True); goster(ODA, MSA, YAZ, PO, SPK, SP[1]); yazici(t, 1.35, 9.8); serbest(SP[1], tabla(-.1), (0,0,1.0), 1.25); e = ys((u-1.15)/.35); poz((0,-6.15,BY+.12), .0, .80, (.0+.05*math.sin(u*2),.22*e,.0), 'acik' if not .95 < u < 1.05 else 'kapali', t); SPK.parent = POK; SPK.matrix_parent_inverse = Matrix(); SPK.location = (.05,0,.74); SPK.rotation_euler = (0,.08,0); SPK.scale = (.95,)*3
    elif ad == 'sicak':
        mod('gece'); gok(True); goster(ODA, MSA, YAZ, PY, SPK, SP[0]); nk.energy = 200; nk.color = srgb('#FFB870')[:3]; NOK.location = (1.2,-8.4,4.9); IS['ana'].energy *= 1.4; yazici(t, .9+.45*math.sin(u*4), 7.0); uyut((.05,-6.25,BY+.02), .12, .95, t); g_ = ys(u/3.0); serbest(SPK, (.42,-6.05,BY+1.02), (0,0,u*.35), .55+.45*g_); serbest(SP[0], (-.9,-7.4,BY), (0,0,.4), .8)
    elif ad == 'yatak':
        mod('gunduz'); gok(False); goster(ODA, MSA, YAZ, YTB, CAN[0], BABA[0]); s = .92; p = cl(.05+u/3.0); ty = .7*math.sin(u*4.6)*(1-ys((u-2.9)/.3)); TAB.location.y = ty; serbest(YTB, (0,-6.32+ty*KS,BY), (0,0,.0), s); L_ = BY+1.42*s*p; bas = L_ if p < 1 else 999; KOP.location.z = (L_-B0)/KS+1.42+3.0*ys((u-3.0)/.6); xk = 2.8*math.sin(u*5.3)*(p < 1); YK.location.x = xk
        tt(CAN, -2.5, -2.9, (.16,.05,.40), (-.8,-.8), rz=.15, z=1.0); yuz(CAN, 'mutlu' if u > 2.8 else ('kapali' if kr else 'acik'), 'gul'); tt(BABA, 2.6, -2.2, (.20,-.05,-.42), (-.8,-.8), rz=-.15, z=.55); yuz(BABA, 'mutlu' if u > 2.4 else 'acik', 'gul')
    elif ad == 'kabin':
        mod('gunduz'); gok(False); goster(ODA, MSA, YAZ, KBN, CAN[0], BABA[0], SP[0]); gorunur(SP[0], False); yazici(t, 1.4*math.sin(u*3), 5.0); gorunur(KLP_, True); bas = BY+1.4*.8; e = ys((u-.5)/1.3); KPK.rotation_euler.z = -1.75*(1-e)+.05*math.sin((u-1.8)*18)*math.exp(-max(0,u-1.8)*6)*(u > 1.8)
        tt(CAN, -4.05, -3.0, (.02,.05,.42), (-1.4,-1.4) if u > 2.0 else (-.7,-.9), rz=.25, z=1.0+.12*abs(math.sin(u*8))*(u > 2.0)); yuz(CAN, 'mutlu' if u > 1.9 else 'acik', 'gul'); tt(BABA, 4.0, -2.4, (.06,-.05,-.42), (-.8,-.8), rz=-.2, z=.55); yuz(BABA, 'mutlu' if u > 1.9 else 'acik', 'gul')
    elif ad == 'uyku':
        mod('gece'); IS['ana'].energy = 2500; gok(True); goster(ODA, KOL, CAN[0], BABA[0], BTN); gorunur(PEN, True); n = .03*math.sin(u*2); nk.energy = 90; nk.color = srgb('#FFC68E')[:3]; NOK.location = (-3,-7,6); tt(BABA, 1.25, -1.5, (-.12+n,.18,.05), (-.5,-.5), z=.75); yuz(BABA, 'kapali', 'o' if (u*.8) % 1 < .5 else 'duz'); tt(CAN, -1.25, -1.9, (.10+n,.32,.15), (-.5,-.5), z=1.15); yuz(CAN, 'kapali', 'gul'); BTN.location = (0,-2.8,1.35+n)
    else:
        mod('gece'); IS['ana'].energy = 3000; IS['dolgu'].energy = 1900; gok(True); goster(ODA, MSA, YAZ, KBN, YTK, PY); nk.energy = 170; nk.color = srgb('#FFC68E')[:3]; NOK.location = (1.5,-9.5,8.5 if u > 1.2 else 5.5); yazici(t, 1.4*math.sin(u*3), 5.0); gorunur(KLP_, True); bas = BY+1.4*.8; serbest(YTK, (4.9,-6.4,2.5), (0,0,-.1), .92); uyut((.15,-6.35,B0+7.55+.18), .10, 1.05, t)
    kes('bas', bas); hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera((hx,hy,hz_), H, az, el_, fs, f)
KLP_ = bos('is_', None, (0,-6.35,BY)); KM = baski('ism', '#3FA796', 'bas', .4, lh=.05); birles([torna(KM, [(.75+.18*math.sin(k*.5), .07*k) for k in range(21)], 40)], 'is_g', KLP_); goster_ = goster
def goster(*L): goster_(*L); gorunur(KLP_, False)
if __name__ == '__main__': uret(durum, N)
