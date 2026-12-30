"""Kar Yağmayan Şehir: hiç kar görmeyen Ece ile babasının bastığı kar tanelerinin bütün sokağa yayılması (Blender/Cycles).
Kullanım: python sehir.py <doku_klasörü> <kare_klasörü> [kare,...]      Doku: outfit800.ttf, sehir.png (marka/cizim-sehir.png)
"""
from film import *
T = dict(cam=0, kos=3.6, sor=7.3, goster=10.9, ciz=14.5, baski=18.2, balkon=23.4, komsu=26.4, yayil=29.6, uyan=32.4, sokak=34.4, yagdir=38.2, son=42.0)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]
ECE = insan('ece', .70, '#3E78B2', '#FFF4E2', '#33241C', 'deniz'); BABA = insan('baba', 1.10, '#C8743A', '#F6EEDF', '#2F2320', 'genc', TEN2); NINE = insan('nine', .92, '#7E6BB0', '#F7F5F0', '#E6E1DA', 'nine'); DEDE = insan('dede', .98, '#4F7F5C', '#3A5F45', '#EFEDE6', 'dede', TEN2); KMS = insan('kms', .98, '#C9617B', '#FFF1DC', '#3A251A', 'anne')
YUN = mat('yun', '#F26B2A', 0, .98); YUNB = mat('yunb', '#FFF4E2', 0, .98)
BER = bos('bere', ECE[1], (0,.08,.02)); BER.rotation_euler = (-.12,0,0); birles([torna(YUN, [(1.80,.62),(1.80,.95),(1.62,1.45),(1.22,1.92),(.6,2.18),(0,2.26)]), torna(YUNB, [(1.74,.52),(1.96,.56),(2.02,.78),(1.96,1.0),(1.74,1.04)]), kure(YUNB, .52, (0,0,2.55), seg=24)], 'bere_g', BER)
ATK = bos('atki', ECE[0]); birles([tor(YUN, .92, .36, (0,-.05,4.12), seg=40), boru(YUN, [(.42,-1.0,3.95),(.52,-1.5,3.2),(.55,-1.72,2.4)], .27), kutu(YUNB, (.6,.2,.3), (.55,-1.78,2.25), bev=.08)], 'atki_g', ATK)
# ---------- KAR TANESİ: kol (t, dal boyu)
DAL = [[(.45,.36),(.72,.26)], [(.55,.42)], [(.35,.2),(.62,.34)], [(.3,.42),(.52,.32),(.74,.2)]]
def cizgiler(k):                                              # birim yarıçaplı tanenin doğru parçaları
    L = []
    for q in range(6):
        a = q*PI/3; R = lambda x, y: (x*math.cos(a)-y*math.sin(a), x*math.sin(a)+y*math.cos(a)); L.append((R(0,0), R(0,1)))
        for t, l in DAL[k]: L += [(R(0,t), R(s*l*.82,t+l*.57)) for s in (-1, 1)]
    return L
def asili(ad, k, r, m, ip=.55):                               # xz düzleminde, ipe asılı tane (merkez 0)
    g = [boru(m, [(a[0]*r,0,a[1]*r),(b[0]*r,0,b[1]*r)], .062*r+.012, 6, False) for a, b in cizgiler(k)]
    if k == 1: g += [kure(m, .13*r, (r*math.sin(q*PI/3),0,r*math.cos(q*PI/3)), seg=12) for q in range(6)]
    if k == 2: g.append(tor(m, .3*r, .055*r, rot=DIK, seg=24))
    return birles(g+[kutu(IPM, (.022,.022,ip), (0,0,r+ip/2), bev=0)], ad)
def yatik(k, r, h, m, w=.15):                                 # tablada yatan, kalın basılmış tane (taban z=0)
    g = []
    for a, b in cizgiler(k): a, b = Vector(a)*r, Vector(b)*r; g.append(kutu(m, (w*r,(b-a).length+w*r,h), ((a.x+b.x)/2,(a.y+b.y)/2,h/2), (0,0,math.atan2(b.y-a.y,b.x-a.x)-PI/2), bev=.02))
    return g
IPM = mat('ipm', '#F2E6D0', 0, .9); KM = [mat('kr0', '#FFFFFF', 0, .45, em='#EAF4FF', guc=.22), mat('kr1', '#E3F1FF', 0, .4, em='#CFE6FF', guc=.2), mat('kr2', '#F7FBFF', 0, .35, em='#FFFFFF', guc=.25)]
KAL = [asili(f'kal{k}{j}', k, 1, KM[j]) for k in range(4) for j in range(3)]; [(setattr(o, 'hide_render', True), setattr(o, 'location', (0,0,-80))) for o in KAL]
ILK = asili('ilk', 3, .72, KM[0], .25)
# ---------- SOKAK: cephe y=0, balkonlar -y'ye çıkar; kat tabanları Z
SOK = bos('sokak'); Z = [0.2, 8.4, 16.6]; X = [-6.7, 0, 6.7]; DUV = ['#E9B08F', '#F3DDB3', '#8FBFB2']; DEM = mat('demir', '#FBF6EA', 0, .5); KAPI = mat('kapi', '#4E8C93', 0, .5); CAMM = mat('camm', '#8FB9CF', 0, .15); TUL = mat('tul', '#FFF6E8', 0, .95); KRE = mat('kiremit', '#C8623C', 0, .8); SAK = mat('saksi', '#C96F43', 0, .8); YAP = mat('yaprak', '#4F9A5B', 0, .7); CIC = [mat(f'cic{k}', c, 0, .6) for k, c in enumerate(('#E8506A','#FFC23C','#FFF4E2'))]; g_ = random.Random(4)
for cx, c in zip(X, DUV):
    m = mat('duv'+c, c, 0, .95); birles([kutu(m, (6.7,1,27), (cx,.55,12.0), bev=.03)], 'cephe', SOK); birles([kutu(KRE, (7.0,2.4,.5), (cx,.2,25.7), bev=.12), kutu(CER, (6.9,1.7,.35), (cx,.2,25.2), bev=.08)], 'cati', SOK)
    for z in Z:
        L = [kutu(CER, (4.0,.3,6.2), (cx,-.0,z+3.0), bev=.06), kutu(KAPI, (3.5,.34,5.8), (cx,-.03,z+2.9), bev=.05)]+[kutu(CAMM, (1.35,.36,4.4), (cx+s*.82,-.06,z+3.2), bev=.03) for s in (-1, 1)]+[kutu(TUL, (.42,.38,4.4), (cx+s*(1.28-.0),-.08,z+3.2), bev=.1) for s in (-1, 1)]
        if z > 1:
            L += [kutu(CER, (5.9,3.0,.4), (cx,-1.5,z-.2), bev=.1), kutu(DEM, (5.8,.2,.2), (cx,-2.9,z+1.95), bev=.06), kutu(DEM, (5.8,.14,.14), (cx,-2.9,z+.25), bev=.04)]+[kutu(DEM, (.2,2.8,.2), (cx+s*2.85,-1.5,z+1.95), bev=.06) for s in (-1, 1)]+[koni(DEM, .055, .055, 1.8, (cx-2.85+.38*k,-2.9,z+1.05), v=10) for k in range(16)]+[koni(DEM, .055, .055, 1.8, (cx+s*2.85,-.4-.42*k,z+1.05), v=10) for s in (-1, 1) for k in range(6)]
            for s in (-1, 1):
                sx = cx+s*1.95; L.append(kutu(SAK, (1.5,.55,.55), (sx,-3.3,z+1.5), bev=.1))
                for q in range(5): x_ = sx-.55+.275*q; L += [kure(YAP, .24, (x_,-3.3,z+1.88), seg=12), kure(CIC[g_.randrange(3)], .15, (x_+g_.uniform(-.08,.08),-3.45,z+2.05+g_.uniform(0,.12)), seg=10)]
        birles(L, 'kat', SOK)
birles([kutu(mat('kaldirim', '#E7D6BC', 0, .95), (40,8,.4), (0,-3.5,0), bev=.05), kutu(mat('yol', '#B9A78F', 0, .95), (60,40,.3), (0,-27,-.15), bev=.02)], 'yer', SOK)
GK, GKA, GKU, GKG = gok_mat('gokd', '#D8F0FB', '#6FB9EC', 1.0, 6, 34); duzlem(GK, 120, 90, (0,30,20), SOK)
def palmiye(ad, h, ata, loc, r=3.6, n=9, kay=.8, sd=1):
    A = bos(ad, ata, loc); g = random.Random(sd); GOV = mat(ad+'g', '#A87B4F', 0, .9); YP = [mat(ad+f'y{k}', c, 0, .65) for k, c in enumerate(('#3F9A5F','#57B06B','#2F8553'))]; L = [koni(GOV, .42-.018*k, .34-.018*k, h/12+.08, (kay*(k/12)**2,0,h*(k+.5)/12), v=18) for k in range(12)]; tp = Vector((kay,0,h))
    for j in range(n):
        a = 2*PI*j/n+g.uniform(-.2,.2); u = Vector((math.cos(a),math.sin(a),0)); v = Vector((-u.y,u.x,0)); V, F = [], []; M_ = 14; yk = g.uniform(.5,1.0)
        for i in range(M_+1):
            q = i/M_; p = tp+u*r*q+Vector((0,0,yk*1.7*q-2.6*q*q)); w = .62*math.sin(PI*min(1,q*.93+.05))**.7*(1 if i % 2 else .62); V += [tuple(p+v*w-Vector((0,0,w*.55))), tuple(p), tuple(p-v*w-Vector((0,0,w*.55)))]
        for i in range(M_): b = i*3; F += [(b,b+1,b+4,b+3),(b+1,b+2,b+5,b+4)]
        me = bpy.data.meshes.new('yap'); me.from_pydata(V, [], F); me.materials.append(YP[j % 3]); me.shade_smooth(); o = bpy.data.objects.new('yap', me); sc.collection.objects.link(o); L.append(o)
    L += [kure(mat(ad+f'h{k}', '#7A4E2E', 0, .6), .3, tuple(tp+Vector((.32*math.cos(k*2.1),.32*math.sin(k*2.1),-.35))), seg=14) for k in range(3)]; birles(L, ad+'_g', A); return A
PL1 = palmiye('palm1', 11.6, SOK, (3.75,-5.2,.2), 3.0, kay=.5); PL2 = palmiye('palm2', 17.5, SOK, (-9.4,-6.5,.2), 3.8, kay=-.9, sd=3); PL3 = palmiye('palm3', 19.0, SOK, (9.8,-5.5,.2), 3.8, kay=.9, sd=5)
# ---------- ipler ve asılı taneler
IPL = bos('ipler', SOK); IPS, FL, BAG = [], [], {}; g_ = random.Random(21)
def ip(A, B, sark, sira, yog=1.25, r=(.42,.72)):              # sark: ipin sarkması, sira: belirme zamanı (0-1)
    A, B = Vector(A), Vector(B); P = lambda q: A.lerp(B, q)-Vector((0,0,4*sark*q*(1-q))); IPS.append((boru(IPM, [tuple(P(j/24)) for j in range(25)], .028, 6, False), sira)); n = int((B-A).length*yog)
    for j in range(n):
        q = (j+.5+g_.uniform(-.25,.25))/n; s = g_.uniform(*r); u = g_.uniform(.35,1.5); me = KAL[g_.randrange(12)].data; o = bpy.data.objects.new('fl', me); sc.collection.objects.link(o); p = P(q); ek_ = u-.55*s
        FL.append((o, p-Vector((0,0,ek_+s)), s, g_.uniform(0,6.28), sira+.10*q, p, u)); t_ = kutu(IPM, (.02,.02,max(.02,ek_)), (p.x,p.y,p.z-ek_/2), bev=0); IPS.append((t_, sira+.10*q)); BAG[o] = t_
for k, (z, s) in enumerate(((Z[1]+6.9,.0),(Z[1]+6.9,.16),(Z[1]+6.9,.30),(Z[2]+6.6,.42),(Z[2]+6.6,.36),(Z[2]+6.6,.5))): cx = X[(1,0,2,1,0,2)[k]]; ip((cx-2.8,-2.75,z), (cx+2.8,-2.75,z), .25, s, 1.1, (.38,.6))
for A, B, sk, s in (((-10,-6,24.2),(10,-7,22.6),1.3,.55),((-10,-9,17.4),(10,-8,19.6),1.4,.62),((-10,-7,9.0),(10,-9,8.0),1.0,.70),((-10,-11,27.5),(10,-10,25.8),1.6,.60),((-10,-12,6.2),(10,-10,7.4),1.2,.78),((-10,-8,13.6),(-3.3,-6,16.2),.6,.66),((3.4,-8,16.4),(10,-8,13.4),.6,.74)): ip(A, B, sk, s)
YUZ = [(X[1],Z[1]+3.4,2.45),(1.45,Z[1]+4.5,1.75),(X[0],Z[1]+3.6,1.9),(X[2],Z[1]+3.9,1.9),(X[0],Z[2]+4.0,1.9),(X[1],Z[2]+3.9,2.0)]       # yüzlerin önü açık kalsın
TUM = FL; FL = [f for f in FL if all(math.hypot(f[1].x*1.0-a, f[1].z-b) > r for a, b, r in YUZ)]; tut = {f[0] for f in FL}; at_ = {BAG[f[0]] for f in TUM if f[0] not in tut}; IPS = [q for q in IPS if q[0] not in at_]; [bpy.data.objects.remove(o) for o in list(at_)+[f[0] for f in TUM if f[0] not in tut]]
for o, _ in IPS: o.parent = IPL
def taneler(t, ac, gor=True):                                 # ac: 0-1 ilerleme; taneler sırayla açılır ve ipte döner
    for o, s in IPS: o.hide_render = not gor or ac < s
    for o, p, s, f, sr, tp, u in FL:
        k = geri((ac-sr)/.035) if ac > sr else 0; o.hide_render = not gor or k <= .01
        if o.hide_render: continue
        sal = .07*math.sin(t*1.6+f); o.location = tp+Vector((sal*u,0,-u)); o.scale = (s*k,)*3; o.rotation_euler = (0,-sal*.8,.75*math.sin(t*.9+f*2)+.25*math.sin(t*2.1+f))
# ---------- ODA
SAL, _ = oda('salon', '#EBC9A6'); G1, *_ = gok_mat('gok1', '#D8F0FB', '#6FB9EC', 1.0, 3, 10); PX, PZ, PW_, PH_ = 0, 6.6, 7.0, 6.6; pencere(SAL, PX, PZ, PW_, PH_, G1, kar=False); hali(SAL, '#3F8E8A', '#FFF1DC', 5.6, (0,-2.4,0))
DIS_ = bos('manzara', SAL); y_ = YD-.14; kure(isik_bul('gunes', '#FFE07A', 1.5), .72, (2.0,y_,8.6), (1,.05,1), seg=40).parent = DIS_
for k, (x, w_, h_, c) in enumerate(((-2.7,1.5,1.7,'#E9B08F'),(-1.2,1.4,1.1,'#8FBFB2'),(.5,1.8,1.5,'#F0CF93'),(2.4,2.0,1.0,'#DE9C86'))): birles([kutu(mat(f'mz{k}', c, 0, .9, em=c, guc=.35), (w_,.06,h_), (x,y_,3.35+h_/2), bev=0), kutu(mat(f'mc{k}', '#C8623C', 0, .9, em='#C8623C', guc=.3), (w_+.15,.07,.16), (x,y_,3.35+h_), bev=0)], 'mz', DIS_)
def yassi_palm(x, z0, h, s): 
    YM = mat(f'yp{x}', '#3F9A5F', 0, .8, em='#3F9A5F', guc=.3); GM = mat(f'gp{x}', '#8F6A44', 0, .9, em='#8F6A44', guc=.25); L = [kutu(GM, (.16*s,.06,h), (x,y_-.03,z0+h/2), bev=0)]
    for a in (-2.7,-2.1,-1.2,-.45,.35,.9): P = [(x+s*1.25*q*math.cos(a)*(1), y_-.06, z0+h+s*(.9*q*math.sin(abs(a))*.6+.35*q-1.1*q*q)) for q in [j/8 for j in range(9)]]; L.append(boru(YM, P, .10*s, 6))
    birles(L, 'yp', DIS_)
yassi_palm(-1.5, 3.4, 3.5, 1.0); yassi_palm(.95, 3.4, 2.6, .8)
PRD = mat('perde', '#F2C9A0', 0, .95); birles([kutu(PRD, (.6,.4,9.2), (s*(4.45+.5*k),YD-.55-.12*(k%2),5.4), bev=.19) for s in (-1, 1) for k in range(3)]+[boru(ALTIN, [(-6.2,YD-.6,10.4),(6.2,YD-.6,10.4)], .12)], 'perde_g', SAL)
MSA = masa(None); KGT, KGE = kagit('kagit_o', 'sehir.png', 3.3, 4.03, (0,-6.4,2.5)); EL = kol_on('el_ciz', bpy.data.materials['babak'], TEN2, [(.25,-.35,.12),(1.1,-1.7,.75),(1.9,-3.6,1.6)], True); KLM = birles([boru(TUR, [(0,0,-.5),(0,0,.95)], .1), koni(TEN, .02, .1, .28, (0,0,-.66), v=16)], 'kalem')
BM = [baski('bm0', '#FFFFFF', 'bas', .4, lh=.05), baski('bm1', '#CFE6FF', 'bas', .4, lh=.05), baski('bm2', '#FFFFFF', 'bas', .4, lh=.05)]; [ic_dolu(m, c, 1.2) for m, c in zip(BM, ('#F2F5FA','#CFE6FF','#F2F5FA'))]; BAS = bos('basilan')
def kaynas(o, v=.02):                                         # üst üste binen kolları tek gövde yapar (kesitte iç duvar kalmasın)
    m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = v; m.use_smooth_shade = False; ma = o.data.materials[0]; me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me; me.materials.clear(); me.materials.append(ma)
kaynas(birles(yatik(3, 1.12, .32, BM[0]), 'b0', BAS, (0,-.1,0))); kaynas(birles(yatik(1, .52, .32, BM[1], .2), 'b1', BAS, (-1.05,1.0,0)), .016); kaynas(birles(yatik(2, .52, .32, BM[2], .2), 'b2', BAS, (1.05,1.0,0)), .016)
KNF = Kar(260, .075); KNF.o.data.materials[0] = KM[0]
GUN = bpy.data.lights.new('gun', 'SUN'); GUN.angle = .06; GUN.color = srgb('#FFE9C4')[:3]; GUN.energy = 0; o = bpy.data.objects.new('gun', GUN); sc.collection.objects.link(o); o.rotation_euler = (math.radians(48),0,math.radians(-34))
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f
B1 = Z[1]
YOL = dict(cam=[(0,.35,-1.5,B1+3.7,8.6,14,-1,14),(3.6,.25,-1.5,B1+3.6,7.4,8,1,14)],
           kos=[(0,.3,0,4.1,13.0,5,4,20),(1.6,.1,0,4.0,11.6,2,4,20),(3.7,0,0,3.8,8.6,0,4,16)],
           sor=[(0,.3,0,4.2,12.4,-5,3,20),(3.6,.35,0,4.4,11.2,0,3,20)],
           goster=[(0,.0,-5,3.5,10.4,7,8,12),(3.6,.0,-5,3.5,9.2,2,8,12)],
           ciz=[(0,0,-7.1,2.5,7.8,0,76,14),(3.7,0,-7.0,2.5,7.0,0,74,14)],
           baski=[(0,0,-6.6,3.3,5.6,-14,40,6),(2.6,0,-6.6,3.5,6.2,-5,33,6),(5.2,.05,-5.0,4.3,11.0,4,14,7)],
           balkon=[(0,.45,-1.5,B1+4.0,10.8,-8,0,20),(3.0,.5,-1.5,B1+4.1,9.8,-2,-1,20)],
           komsu=[(0,X[0]+.2,-1.5,B1+3.9,8.8,10,0,18),(3.2,X[0]+.3,-1.5,B1+4.0,7.8,5,0,18)],
           yayil=[(0,0,-1,12.4,18,-5,0,60),(2.8,0,-1,14.0,29,-1,0,60)],
           uyan=[(0,0,-1.5,B1+3.6,8.4,4,2,9),(2.0,0,-1.5,B1+3.7,7.4,0,2,9)],
           sokak=[(0,0,-1,8.6,17,10,8,60),(3.8,0,-1,14.4,31.5,-2,1,60)],
           yagdir=[(0,.15,-1.5,B1+4.0,8.8,-5,1,16),(3.8,.15,-1.5,B1+4.6,11.4,2,-1,20)])
goster = gosterici([ECE[0], BABA[0], NINE[0], DEDE[0], KMS[0], YAZ, SOK, SAL, MSA, KGT, EL, KLM, BAS, ILK, KNF.o]+[f[0] for f in FL], (KLM,))
def disari(e=1.):                                             # güneşli sokak ışığı
    mod('gunduz', (0,-6,10)); IS['ana'].energy = 2600*e; IS['dolgu'].energy = 5200*e; IS['arka'].energy = 0; GUN.energy = 2.9*e; BG.inputs[1].default_value = .85; BG.inputs[0].default_value = srgb('#DCEBFA')
def kis(v): gorunur(BER, v); gorunur(ATK, v)
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); nk.energy = 0; NOK.location = (0,-5,6); GUN.energy = 0; f = None; kr = kirpik(t); kp = kirpik(t, 1.3); bas = 999; ac = None
    if ad == 'cam':                                           # güneşte bere ve atkıyla kar bekleyen Ece
        disari(); goster(SOK, ECE[0]); e = ys((u-2.35)/.6); otur(ECE, .1, -1.6, t, (-.34+.52*e,.05*math.sin(u),.18*math.sin(u*1.1)*(1-e)), (-1.2,-1.2), z=B1+.35); yuz(ECE, 'kapali' if 1.35 < u < 1.47 else 'acik', 'gul' if u < 2.35 else 'uz', 'kas_uz' if u > 2.35 else None); ECE[2][-1].rotation_euler = (-1.55,0,.12); ECE[2][1].rotation_euler = (-1.55-.9*(1-e),0,.05); kis(True); ac = 0
    elif ad == 'kos':
        mod('gunduz'); goster(SAL, ECE[0]); kis(False); k = ys(u/1.15); dn = ys((u-1.9)/.6); kc = u < 1.15; otur(ECE, 2.2*(1-k)+.0, -4.6+7.0*k-1.6*dn, t, (-.12*(1-dn)+.20*ys((u-2.3)/.5),0,.18*math.sin(u*3)*(1-dn)), (-1.3+(.7*math.sin(u*13) if kc else 0),-1.3-(.7*math.sin(u*13) if kc else 0)), rz=PI*(1-dn)+(.32*(1-k))+.12*dn, z=.22*abs(math.sin(u*10))*(u < 1.2)); yuz(ECE, 'kapali' if 2.9 < u < 3.05 else 'acik', 'uz', 'kas_uz')
        if u > 2.0: [setattr(ECE[2][s], 'rotation_euler', (-1.3+1.0*dn,0,0)) for s in (-1, 1)]
    elif ad == 'sor':
        mod('gunduz'); goster(SAL, ECE[0], BABA[0]); kis(False); e = ys((u-.9)/.5)*(1-ys((u-3.0)/.5)); ks = .3 < u < 1.25 or 1.7 < u < 3.05
        otur(ECE, -1.75, -.6, t, (-.14,.06*math.sin(u*2),.50), (-.4,-.5), rz=.32); ECE[2][-1].rotation_euler = (-.4-1.9*e,.0,-.55*e+.08*math.sin(u*6)*e); yuz(ECE, 'kapali' if kr else 'acik', 'konus' if ks and (u*3.1) % 1 < .55 else 'uz', 'kas_uz'); otur(BABA, 2.15, .5, t, (.16,-.05,-.52), (-.4,-.3), rz=-.24); yuz(BABA, 'kapali' if kp else 'acik', 'duz' if u < 2.7 else 'gul')
    elif ad == 'goster':
        mod('gunduz'); goster(SAL, ECE[0], BABA[0], MSA, KGT, KLM); kis(False); KGT.location = (-.2,-6.6,2.5); KGE.default_value = 2; e = ys((u-1.9)/.6); k1 = .25 < u < 1.6 or 2.1 < u < 3.2
        otur(BABA, 1.95, -3.3, t, (.08+.08*e,0,-.36+.08*math.sin(u*1.5)), (-.8,-.7), rz=-.15, z=-.4); yuz(BABA, 'kapali' if kp else ('mutlu' if u > 2.6 else 'acik'), 'konus' if k1 and (u*3.2) % 1 < .55 else 'gul'); BABA[2][-1].rotation_euler = (-.75-.75*e,0,.12-.12*math.sin(u*2)*e); elde(KLM, BABA, -1, (.5,0,0), 1.25, (0,-.32,-2.1)); gorunur(KLM, e > .02)
        otur(ECE, -1.75, -3.6, t, (-.02,.04,.42-.2*e), (-1.0,-1.0), rz=.12, z=.15+.12*abs(math.sin(u*6.5))*(u > 2.5)); yuz(ECE, 'mutlu' if u > 2.7 else ('kapali' if kr else ('saskin' if u > .9 else 'acik')), 'gul' if u > 2.3 else ('o' if u > .9 else 'uz'), None if u > .9 else 'kas_uz')
    elif ad == 'ciz':
        mod('gunduz'); goster(SAL, MSA, KGT, EL); KGT.location = (0,-6.4,2.5); nk.energy = 120; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (-2.5,-8,6.5); p = cl((u+.2)/3.1); e = .97-.94*p; KGE.default_value = e if p < 1 else -1; lx = .42*math.sin(u*11)*(1-.35*abs(2*p-1)); g = ys((u-3.0)/.35); EL.location = (lx*3.3+.32, -6.4+(e-.5)*4.03-.4-g*1.2, 2.95+.03*abs(math.sin(u*22)))
    elif ad == 'baski':
        mod('gunduz'); goster(SAL, MSA, YAZ, BAS, ECE[0], BABA[0]); kis(False); ks = .33; b0 = 2.48; YAZ.scale = (ks,)*3; YAZ.location = (0,-6.5,b0); by = b0+2.3*ks+.03; p = cl(.06+u/4.3); ty = .8*math.sin(u*4.6)*(1-ys((u-4.1)/.4)); TAB.location.y = ty
        serbest(BAS, (0,-6.55+ty*ks,by), (0,0,.0), 1.0); L_ = by+.32*p; bas = L_ if p < 1 else 999; KOP.location.z = (L_-b0)/ks+1.42+3.0*ys((u-4.2)/.7); xk = 3.2*math.sin(u*5.3)*(p < 1); YK.location.x = xk; nk.energy = 90; nk.color = srgb('#FFE6C8')[:3]; NOK.location = (xk*ks,-7.9,L_+1.6)
        otur(ECE, -2.15, -3.0, t, (.14+.03*math.sin(u*2),.05,.26), (-.9,-.9), .0, .75); yuz(ECE, 'mutlu' if u > 4.0 else ('kapali' if kr else 'acik'), 'gul'); otur(BABA, 2.3, -.9, t, (.2,-.06,-.14-.3*ys((u-3.2)/.6)), (-.7,-.5), -.75, -.16); yuz(BABA, 'mutlu' if u > 3.8 else ('kapali' if kp else 'acik'), 'gul'); f = (0,-6.5+2.2*ys((u-3.1)/1.8),3.6)
    elif ad == 'balkon':
        disari(); goster(SOK, ECE[0], BABA[0], ILK); kis(False); ac = -1; e = ys((u-1.55)/.45); sal = .10*math.sin(u*2.6)*math.exp(-max(0,u-1.55)*.5)*(u > 1.55); ILK.location = (-.35+sal,-2.75,B1+5.68); ILK.scale = (1,)*3; ILK.rotation_euler = (0,-sal,.35*math.sin(u*1.3))
        otur(ECE, -.35, -1.8, t, (-.42,0,.0), (-2.75+1.5*e,-2.75+1.5*e), z=B1+.12+.10*abs(math.sin(u*7))*(u > 2.0)); yuz(ECE, 'mutlu' if u > 1.7 else ('kapali' if kr else 'acik'), 'gul'); otur(BABA, 2.15, -.7, t, (-.14,.05,-.42), (-.5,-.4), rz=-.3, z=B1-.35); yuz(BABA, 'kapali' if kp else ('mutlu' if u > 2.0 else 'acik'), 'gul')
    elif ad == 'komsu':
        disari(); goster(SOK, NINE[0]); ac = -1; e = ys((u-.6)/.5); k1 = .25 < u < 1.3 or 1.55 < u < 2.7; otur(NINE, X[0]-.25, -1.3, t, (.02,.06*math.sin(u*2.2),.42), (-1.45,-1.2), rz=.28, z=B1+.0); NINE[2][1].rotation_euler = (-1.55-.25*e,0,.35+.1*math.sin(u*5)*e); yuz(NINE, 'mutlu' if u > 2.6 else ('kapali' if kp else 'acik'), 'konus' if k1 and (u*3.1) % 1 < .55 else 'gul')
    elif ad in ('yayil', 'sokak'):
        disari(); goster(SOK, ECE[0], BABA[0], NINE[0], DEDE[0], KMS[0], KNF.o) if ad == 'sokak' else goster(SOK, ECE[0], BABA[0], NINE[0], DEDE[0], KMS[0]); kis(ad == 'sokak'); ac = .02+.92*ys(u/2.7) if ad == 'yayil' else 1; zp = lambda q: .16*abs(math.sin(u*5+q)); el = lambda q: -2.5+.25*math.sin(u*8+q); v = lambda s: 1 if ad == 'sokak' or ac > s else 0
        otur(ECE, .0 if ad == 'yayil' else -.7, -1.7, t, (-.18,0,.2*math.sin(u*2)), (el(0),el(2)), z=B1+.4+zp(0)); yuz(ECE, 'mutlu', 'gul'); otur(BABA, 1.45, -.9, t, (-.10,0,-.1), (-.8,el(1)), z=B1-.3); yuz(BABA, 'mutlu', 'gul')
        for P, x, z, s, q, bz in ((NINE,X[0],Z[1],.16,1,.1),(DEDE,X[2],Z[1],.30,2,-.1),(KMS,X[0],Z[2],.36,3,.0)): otur(P, x, -1.35, t, (-.12,.05*math.sin(u*2+q),-.25*(1 if x > 0 else -1)), (el(q) if v(s) else -.9, -1.2), z=z+bz+zp(q)*v(s)*.5); yuz(P, 'mutlu' if v(s) else 'acik', 'gul')
        if ad == 'sokak': KNF.at(t, (0,-7), 10, 3.5, 0, 34, 1.5)
    elif ad == 'uyan':
        disari(1.05); goster(SOK, ECE[0]); kis(False); ac = 1; e = ys(u/.7); otur(ECE, 0, -.6-1.1*e, t, (.05-.30*ys((u-.7)/.5),.08*math.sin(u*2),.45*math.sin((u-.6)*2.2)*(u > .6)), (-.6-.7*e,-.6-.7*e), z=B1+.3); yuz(ECE, 'kapali' if u < .35 else 'saskin', 'duz' if u < .5 else 'o')
    else:                                                     # yagdir: baba kız kâğıt kar yağdırıyor
        disari(); goster(SOK, ECE[0], BABA[0], KNF.o); kis(True); ac = 1; e = ys((u-1.7)/.35); g = 1-ys((u-1.3)/.4); otur(BABA, 1.55, -.95, t, (.06*g,-.06,-.30), (-1.0,-.6), rz=-.22, z=B1-.45); BABA[2][-1].rotation_euler = (-1.15-1.4*e,0,-.12*g-.15*e); yuz(BABA, 'mutlu' if u > 1.7 else ('kapali' if kp else 'acik'), 'gul')
        otur(ECE, -1.1, -1.8, t, (-.12*e,.04,.34*g+.05), (-1.1-1.5*e+.2*math.sin(u*9)*e,-1.1-1.5*e-.2*math.sin(u*9)*e), rz=.12*g, z=B1+.45+.18*abs(math.sin(u*7))*e); yuz(ECE, 'mutlu' if u > 1.6 else ('kapali' if kr else 'acik'), 'gul'); KNF.at(t, (0,-2.6), 6, 1.6, 5, 21, 1.7, ac=(.15,2.6,B1+2.6) if e < .05 else None)
        if e < .05: KNF.o.hide_render = True
    if ac is not None: taneler(t, max(0, ac), ac >= 0)
    if ad == 'balkon': IPS[0][0].hide_render = False
    kes('bas', bas); hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera((hx,hy,hz_), H, az, el_, fs, f)
if __name__ == '__main__': uret(durum, N)
