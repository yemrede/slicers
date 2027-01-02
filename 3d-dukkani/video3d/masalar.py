"""İki Masa: uzaktaki kızına kilimin desenini yollayan anne; kilim motifli tütsülük ve kalemliğin hediye hikâyesi (Blender/Cycles).
Kullanım: python masalar.py <doku_klasörü> <kare_klasörü> [kare,...]      Doku: outfit800.ttf, kilim.png, not.png (masalar_doku.js). Ürün: tutsuluk.py
"""
from tutsuluk import *
T = dict(arama=0, duvar=5.0, kilim=9.9, kalp=16.7, kutu=20.5, desen=22.85, nott=25.5, yak=31.0, ozle=36.2, cevir=41.0, iki=44.3, urun=48.9, son=51.4)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]
ZEY = insan('zeynep', 1.0, '#3E7F8A', '#F1E3CB', '#4A2E20', 'deniz'); KIZ = insan('kiz', .72, '#F2B04C', '#FFF1DC', '#4A2E20', 'deniz'); ANS = insan('anne', 1.04, '#7C5A8E', '#F1E3CB', '#8A7A72', 'anne', TEN2)
U1 = urun('u1'); U2 = urun('u2')
GOZY = mat('gozyasi', '#CFE9FF', 0, .05, em='#BFE2FF', guc=.5); YAS = {}
for P, n_ in ((ZEY, 'z'), (ANS, 'a')): YAS[n_] = [kure(GOZY, .085, (0,0,0), (1,.6,1.25), seg=14) for s in (-1, 1)]; [setattr(o, 'parent', P[1]) for o in YAS[n_]]
# ---------- ŞEHİRDEKİ DAİRE: soğuk, boş duvar
EVI, DM = oda('ev', '#8E9BB2'); DR0, DR1 = srgb('#8E9BB2'), srgb('#D2A582'); GEC, *_ = gok_mat('gece', '#3D5C9E', '#122046', 1.0, 6, 14); PEN = bos('pen', EVI); pencere(PEN, -4.3, 9.4, 3.6, 5.2, GEC, kar=False)
rr = random.Random(4); IL = mat('isikli', '#FFD28A', 0, .8, em='#FFC271', guc=1.6); birles([kutu(mat('siluet', '#1B2746', 0, .9), (.9,.04,h), (-5.6+.9*k,YD-.16,6.8+h/2), bev=0) for k, h in enumerate((1.6,2.6,1.2))]+[kutu(IL, (.16,.03,.24), (-5.9+.9*k+.27*a,YD-.2,7.2+.5*b), bev=0) for k, m_ in enumerate((2,4,1)) for a in range(3) for b in range(m_) if rr.random() < .6], 'silu', PEN)
CIV = bos('civi', EVI); birles([koni(KROM, .05, .05, .35, (1.35,YD-.1,11.3), DIK, 12), koni(KROM, .11, .11, .05, (1.35,YD-.28,11.3), DIK, 16)], 'civi_g', CIV)
KTN = mat('karton', '#B98A58', 0, .95); KOL = bos('koliler', EVI); birles([kutu(KTN, (3.0,2.4,2.2), (5.4,3.4,1.1), bev=.05), kutu(KTN, (2.4,2.0,1.7), (5.6,3.5,3.05), (0,0,.15), bev=.05), kutu(mat('bant', '#D9BE93', 0, .5), (.35,2.42,2.22), (5.4,3.4,1.11), bev=.02)], 'koli_g', KOL)
MS1 = masa(None, 12, 4.4, (0,-5.2,0), m=ahsap('acik_ah', '#C9A37A', '#E0C29C')); MT = 2.475
GRI = mat('lap', '#C9CBD0', .7, .35); EKR = mat('ekran', '#DCE8FF', 0, .6, em='#CFE0FF', guc=.9); LAP = bos('laptop'); birles([kutu(GRI, (5.2,3.4,.2), (0,0,.1), bev=.08)], 'lap_g', LAP); KAP = bos('kapak', LAP, (0,1.62,.18)); KAP.rotation_euler.x = -.25; kutu(GRI, (5.2,.16,3.4), (0,.05,1.7), bev=.07).parent = KAP; duzlem(EKR, 4.9, 3.1, (0,-.045,1.72), KAP)
LMB = bos('m_lamba'); AMP = mat('ampul', '#FFE9C0', 0, .5, em='#FFD08A', guc=5); birles([koni(KOYU, .6, .6, .16, (0,0,.08)), boru(KROM, [(0,0,.1),(.25,0,1.9),(-.35,-.05,3.0)], .06), koni(TUR, .75, .35, .8, (-.5,-.08,3.0), (0,.4,0)), kure(AMP, .26, (-.6,-.1,2.72), seg=16)], 'lmb_g', LMB)
# ---------- BABA EVİ: sıcak duvar, kırmızı kilim
ESK, EM_ = oda('eski', '#DDAE78'); KL, _ = kilim('kl', 6.4, 8.4, ESK, (0,YD-.02,9.4)); GUN, *_ = gok_mat('gun', '#FFE3B0', '#BFE0F5', 1.1, 5, 13); PE2 = bos('pen2', ESK); pencere(PE2, -6.2, 8.6, 3.2, 5.0, GUN, kar=False); hali(ESK, '#9E3B36', '#F1E3CB', 5.6, (0,-2.6,0))
YTK = bos('yatak', None); birles([kutu(AH, (8.2,3.6,1.0), (0,2.7,.7), bev=.15), kutu(mat('dosek', '#F4EBDC', 0, .95), (8.0,3.4,.8), (0,2.7,1.5), bev=.3), kutu(mat('yorgan', '#C9634F', 0, .95), (5.0,3.5,.7), (1.5,2.66,1.95), bev=.32), kutu(BEYAZ, (2.0,2.2,.7), (-2.9,2.9,2.1), bev=.33)], 'ytk', YTK)
MS2 = masa(None, 12, 4.4, (0,-5.2,0)); SHP = bos('sehpa'); birles([koni(AH, 1.5, 1.5, .2, (0,0,1.6)), koni(AH, .22, .35, 1.5, (0,0,.8)), koni(ALTIN, .62, .8, .18, (0,0,1.8)), koni(ALTIN, .12, .1, .3, (0,0,1.95)), koni(mat('tt0', '#8A5A2E', 0, .95), .06, .06, 2.2, (0,0,3.1), v=12), kure(mat('kor0', '#FF6A24', 0, .9, em='#FF6A24', guc=5), .075, (0,0,4.22), seg=12)], 'shp', SHP)
VZ = bos('cay', MS2, (-4.0,.2,MT)); birles([koni(mat('cam_', '#C7E0E8', 0, .1), .30, .36, .95, (0,0,.55)), koni(mat('cay_', '#A8401C', 0, .2), .31, .345, .7, (0,0,.52)), koni(BEYAZ, .7, .75, .1, (0,0,.06))], 'cay_g', VZ)
SAY, SAG = isikli_mat('say', '#FFE9B8', 0); SB = [duz(yassi(SAY, [(.66*math.cos(a), .66*math.sin(a)) for a in (0,PI/2,PI,1.5*PI)])) for _ in range(5)]
S1, S2 = Serit('d1'), Serit('d2'); K1, K2 = Serit('k1', 1.), Serit('k2', 1.); DUM = [S1.o, S2.o, K1.o, K2.o]
# ---------- KUTU, NOT, KİBRİT
KUT = bos('kutu'); kx, ky, kh = 2.2, 1.25, 1.95; birles([kutu(KTN, (2*kx,.1,kh), (0,s*ky,kh/2), bev=.02) for s in (-1, 1)]+[kutu(KTN, (.1,2*ky,kh), (s*kx,0,kh/2), bev=.02) for s in (-1, 1)]+[kutu(KTN, (2*kx,2*ky,.1), (0,0,.05), bev=.02), kutu(mat('bant', '#D9BE93', 0, .5), (.5,.03,kh*.45), (0,-ky-.05,kh*.76), bev=0)], 'kutu_g', KUT); KPK = []
for s, e in ((-1,'x'),(1,'x'),(-1,'y'),(1,'y')):
    a = bos(f'kpk{s}{e}', KUT, (s*kx,0,kh) if e == 'x' else (0,s*ky,kh)); kutu(KTN, (kx,2*ky,.07) if e == 'x' else (2*kx,ky,.07), (-s*kx/2,0,0) if e == 'x' else (0,-s*ky/2,.05), bev=.02).parent = a; KPK.append((a, s, e))
NG, NE = 3.96, 3.0; NM = resim_mat('notm', os.path.join(DOK, 'not.png'), .9); nt_ = NM.node_tree; mx_ = nt_.nodes.new('ShaderNodeMix'); mx_.data_type = 'RGBA'; mx_.inputs[7].default_value = srgb('#F3E9D2'); ge_ = nt_.nodes.new('ShaderNodeNewGeometry'); tx_ = [n for n in nt_.nodes if n.type == 'TEX_IMAGE'][0]; [nt_.links.new(a, b) for a, b in ((ge_.outputs['Backfacing'], mx_.inputs[0]), (tx_.outputs[0], mx_.inputs[6]), (mx_.outputs[2], RNK(NM)))]; bpy.ops.mesh.primitive_grid_add(x_subdivisions=2, y_subdivisions=80, size=1); NOT = bpy.context.object; NOT.name = 'not'; NOT.data.materials.append(NM); NOT.data.shade_smooth(); NV = np.array([v.co[:] for v in NOT.data.vertices])
def not_ac(p):                                                # üstten alta açılan rulo; p: açılan oran
    s = (.5-NV[:,1])*NE; L_ = NE*p; r = .17+.05*(1-p); a = np.maximum(0, s-L_)/r; V = np.stack([NV[:,0]*NG, NE/2-np.where(s < L_, s, L_+r*np.sin(a)*np.maximum(.4, 1-a*.03)), np.where(s < L_, .01, .01+r*(1-np.cos(a)*np.maximum(.4, 1-a*.03)))], 1); NOT.data.vertices.foreach_set('co', V.reshape(-1).astype(np.float32)); NOT.data.update()
EL = kol_on('el_not', bpy.data.materials['zeynepk'], TEN, [(.25,-.35,.12),(1.1,-1.7,.75),(1.9,-3.6,1.6)]); CAK = kol_on('el_kib', bpy.data.materials['zeynepk'], TEN, [(.38,-.1,-.12),(1.7,-.5,-.8),(3.8,-.9,-2.2)], r=.3); koni(ALTIN, .045, .045, 1.5, (-.75,0,.35), (0,-1.05,0), v=8).parent = CAK
ALV = bos('alev', CAK, (-1.42,0,.75)); birles([kure(mat('alev1', '#FFB03A', 0, .8, em='#FF7A10', guc=2.2), .12, (0,0,.1), (1,1,1.8), seg=18), kure(mat('alev2', '#FFF3C4', 0, .8, em='#FFE08A', guc=5), .08, (0,-.09,.04), (1,1,1.6), seg=14)], 'alev_g', ALV); al_, ALI = nokta('alevi', '#FFB060', .2)
# ---------- GÖRÜNTÜLÜ ARAMA ÇERÇEVESİ: elde tutulan tablet, arkası bulanık oda; yerel birim: kameradan 10 uzaklık
def tablet(ad, arka, kumas, ten):
    A = bos(ad); GX, GZ, B_ = 1.04, 1.62, .11; Z0 = .45; m = mat(ad+'m', arka, 0, 1, em=arka, guc=.35); E = 30
    g = [kutu(m, (E,.02,E), (0,.2,Z0+s*(GZ+.03+E/2)), bev=0) for s in (-1, 1)]+[kutu(m, (E,.02,2*GZ+.1), (s*(GX+.03+E/2),.2,Z0), bev=0) for s in (-1, 1)]
    duz(birles(g, ad+'_mask', A)); g = [kutu(KOYU, (2*GX+2*B_+.02,.1,B_), (0,0,Z0+s*(GZ+B_/2)), bev=.03) for s in (-1, 1)]+[kutu(KOYU, (B_,.1,2*GZ+.02), (s*(GX+B_/2),0,Z0), bev=.03) for s in (-1, 1)]+[kure(mat(ad+'kmr', '#39404A', .2, .2), .022, (0,-.055,Z0+GZ+B_/2), seg=10)]
    for s in (-1, 1): g += [boru(ten, [(s*(GX+.34),.05,Z0-1.50),(s*(GX+.20),-.10,Z0-1.10),(s*(GX-.02),-.13,Z0-.86)], .085, 12), kure(ten, .20, (s*(GX+.30),.12,Z0-1.42), (.9,.8,1.3), seg=20), boru(kumas, [(s*(GX+.36),.10,Z0-1.66),(s*(GX+.50),0,Z0-2.4),(s*(GX+.5),0,Z0-3.4)], .25, 14)]
    duz(birles(g, ad+'_g', A)); return A
TB1 = tablet('tb1', '#6E4630', bpy.data.materials['annek'], TEN2); TB2 = tablet('tb2', '#3C4A66', bpy.data.materials['zeynepk'], TEN)
def tam(A, kam, d=10.): A.matrix_world = kam @ Matrix.Translation((0,0,-d)) @ Matrix.Rotation(-PI/2, 4, 'X')     # yerel -y kameraya, z yukarı
# ---------- İKİ MASA: ortadan ikiye bölünmüş ekran
IKI = bos('iki'); DS, DG = mat('ds', '#6F83A6', 0, .9), mat('dg', '#DDAE78', 0, .9)
for m, s in ((DS,-1),(DG,1)): kutu(m, (20,.5,40), (s*10.0,YD+.3,16), bev=0).parent = IKI; kutu(ZEM, (20,50,1), (s*10.0,-10,-.5), bev=.02).parent = IKI
kutu(CER, (.16,.16,11.3), (0,-7.6,2.8), bev=.04).parent = IKI; birles([kutu(bpy.data.materials['acik_ah'], (10,4.2,.35), (-5.1,-5.2,2.3), bev=.06)], 'im1', IKI); birles([kutu(AH, (10,4.2,.35), (5.1,-5.2,2.3), bev=.06)], 'im2', IKI)
PE3 = bos('pen3', IKI); pencere(PE3, -3.3, 9.6, 2.4, 4.4, GEC, kar=False); KL2, _ = kilim('kl2', 4.6, 6.0, IKI, (3.6,YD-.02,9.8)); HYL, HG = kilim('hyl', 4.9, 6.3, EVI, (1.35,YD-.04,8.1), True)
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f
YOL = dict(arama=[(0,.1,-2.5,4.6,13.8,-16,7,20),(5.0,0,-2.5,4.5,11.6,-10,6,16)],
           duvar=[(0,0,-1.6,4.25,8.6,0,2,8),(1.7,0,-1.6,4.35,8.0,0,2,8),(4.0,.9,5,8.9,7.4,0,0,8),(4.9,1.0,5,9.1,6.6,0,0,8)],
           kilim=[(0,0,1,6.0,15.0,-4,5,30),(3.5,-.1,2,6.3,13.4,-1,4,30),(3.55,.4,-3,5.6,12.2,7,5,14),(6.8,.3,-3,6.3,13.4,3,4,20)],
           kalp=[(0,0,-3,6.9,13.4,0,3,24),(3.8,0,-3,7.3,12.6,0,3,24)],
           kutu=[(0,0,-4.2,4.0,12.4,-8,9,14),(2.35,0,-4.2,4.2,10.6,-3,12,14)],
           desen=[(0,.25,-5.2,2.9,5.2,24,13,8),(1.2,.95,-5.2,2.85,3.7,20,8,6),(2.65,1.2,-5.2,2.85,3.3,4,7,6)],
           nott=[(0,.95,-5.2,3.9,5.0,10,24,7),(1.55,.9,-5.2,4.1,5.2,6,26,7),(1.6,0,-5.35,2.5,8.0,0,72,10),(5.5,0,-5.3,2.5,7.0,0,74,10)],
           yak=[(0,-.9,-5.2,3.9,4.2,8,8,5),(1.5,-.9,-5.2,3.9,3.9,6,7,5),(3.6,.25,-1,4.9,15.2,0,3,30),(5.2,.35,-1,5.2,14.4,0,3,30)],
           ozle=[(0,.1,-2.6,3.5,9.4,-4,4,10),(4.8,.05,-2.6,3.75,7.8,2,3,10)],
           cevir=[(0,0,-1.6,4.5,9.4,0,2,10),(1.3,0,-1.6,4.55,8.9,1,2,10),(1.95,-4.0,-5.2,3.25,8.8,-3,7,10),(3.3,-3.95,-5.2,3.3,8.2,-1,6,10)],
           iki=[(0,0,-3,4.7,14.2,0,3,40),(4.6,0,-3,5.2,15.0,0,3,40)],
           urun=[(0,.05,-5.2,3.75,9.6,27,13,14),(2.5,.05,-5.2,3.7,8.9,15,10,14)])
goster = gosterici([ZEY[0], KIZ[0], ANS[0], YAZ, U1['kok'], U2['kok'], EVI, ESK, IKI, MS1, MS2, LAP, LMB, YTK, SHP, KUT, NOT, EL, CAK, TB1, TB2]+SB+DUM)
def koy(U, yer, rz=0., s=.36, kor=0., cubuk=True, kalem=True, rulo=False): serbest(U['kok'], yer, (0,0,rz), s); gorunur(U['cubuk'], cubuk); gorunur(U['kalem'], kalem); gorunur(U['rulo'], rulo); U['kor'].default_value = kor; U['rulo'].location = (3.2,-.1,2.6); U['rulo'].rotation_euler = (.03,.10,0)
def duman(S, U, t, h=5., w=.45, guc=.9, bu=1., s=.36, f=0., egim=0.): bpy.context.view_layer.update(); p = uc(U) if isinstance(U, dict) else Vector(U); S.o.hide_render = False; S.koy(yukselen(p, h, t, f, .55*h/5, egim), (.035+w*V_**.8)*(h/5), p.y-.02, t, guc, bu); return p
def kalp_ciz(S, p, c, r, yon_, t, k, guc=1., w=.16, tas=0.):  # uçtan kalkan duman k=0: düz, k=1: kalbin yarısı
    q = .36; v1 = np.clip(V_/q, 0, 1); v2 = np.clip((V_-q)/(1-q), 0, 1); dip = np.array([c[0], c[1]-17*r*.0625*1.05]); a = PI*(1-v2); H_ = np.stack([c[0]+yon_*r*np.sin(a)**3, c[1]+r*.0625*(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a))*1.05], 1)
    e = 1-(1-v1)**(2.3 if tas else 1); e = v1*v1*(3-2*v1) if not tas else e; G = np.stack([p[0]+(dip[0]-p[0])*e+.10*np.sin(v1*9-t*2)*np.sin(PI*v1), p[2]+(dip[1]-p[2])*v1], 1); G = np.where(V_[:,None] < q, G, H_+.035*np.sin(V_[:,None]*26-t*2.4)); D = yukselen(p, 7.2, t, 0 if yon_ > 0 else .5, .55); P = D+(G-D)*k; S.us.default_value = k; S.o.hide_render = False; S.koy(P, .03+w*(.35+.65*np.sin(PI*np.clip(V_*1.05, 0, 1))**.5)*np.minimum(1, V_*7+.15), p[1]-.02, t, guc, 1.)
def yas(n_, k): [setattr(o, 'hide_render', k <= 0) for o in YAS[n_]]; x, z = .70+.14*k, -.20-.42*k; [setattr(o, 'location', (s*x,-.95*math.sqrt(2.25-x*x-z*z*1.06)-.03,z)) for o, s in zip(YAS[n_], (-1, 1))]
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); nk.energy = 0; al_.energy = 0; f = None; RNK(bpy.data.materials['annes']).default_value = srgb('#9A8A82'); kr = kirpik(t); kp = kirpik(t, 1.3); hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); ko = lambda q=0.: 'konus' if ((u+q)*3.1) % 1 < .55 else 'gul'; RNK(DM).default_value = DR0
    if ad == 'arama':
        mod('gece'); goster(EVI, MS1, LAP, LMB, ZEY[0]); gorunur(HYL, False); gorunur(KOL, True); yas('z', 0); serbest(LAP, (1.05,-5.3,MT), (0,0,PI-.10), .56); serbest(LMB, (-4.0,-4.6,MT), (0,0,.3), .95); k = 3.75 < u < 4.45
        otur(ZEY, -.45, -1.7, t, (.10+.05*math.sin(u*1.7)*(u < 3.6),.05,.16+.05*math.sin(u*1.3)), (-.9,-.9), rz=.10, z=-.1); yuz(ZEY, 'mutlu' if 3.6 < u < 4.7 else ('kapali' if kr else 'acik'), ('konus' if (u*5) % 1 < .5 else 'gul') if k else ('gul' if u > 3.5 or u < 1.4 else ko()))
        nk.energy = 210; nk.color = srgb('#BFD4FF')[:3]; NOK.location = (.5,-4.9,4.3)
    elif ad == 'duvar':
        mod('gece'); goster(EVI, ZEY[0], TB1); gorunur(PEN, False); gorunur(HYL, False); gorunur(KOL, False); yas('z', 0); otur(ZEY, 0, -1.7, t, (.04+.03*math.sin(u*2),.03,.05*math.sin(u*1.4)), (-.4,-.4), z=-.1); yuz(ZEY, 'kapali' if kr else 'acik', ko() if u < 1.9 else 'gul'); nk.energy = 420; nk.color = srgb('#DCE6FF')[:3]; NOK.location = (1.5,-7.0,6.5)
        f = (0,-1.6+6.6*ys((u-1.9)/1.4),0)
    elif ad == 'kilim':
        b = u >= 3.52
        if not b:
            mod('lambali'); IS['ana'].energy *= 1.25; goster(ESK, YTK, KIZ[0], *SB); gorunur(PE2, False); q = u*1.75-.35; n_ = int(cl(q, 0, 4)); pr = q-n_; MR = [(-1,0),(0,0),(1,0),(1,1),(0,1)]
            otur(KIZ, .15, 2.1, t, (-.32+.5*ys((u-2.8)/.5),0,.30-.28*cl(q/2.4)), (-.3,-2.15+.10*math.sin(u*11)*(u < 2.7)+1.5*ys((u-2.7)/.5)), rz=PI+.25, z=2.05, kz=.25); yuz(KIZ)
            for k, (a, c) in enumerate(MR): SB[k].location = (a*1.707, YD-.26, 9.4+(800-275-350*(c+1))*.00525); SB[k].hide_render = not k <= n_; 
            SAG.default_value = .55*ys((u-.1)/.3)*(1-ys((u-2.9)/.4))
        else:
            v = u-3.52; mod('gunduz'); goster(ESK, SHP, KIZ[0], ANS[0]); gorunur(PE2, True); yas('a', 0); serbest(SHP, (1.1,-4.6,0)); otur(KIZ, -1.75, -2.9, t, (-.08+.06*math.sin(v*2.1),.07,.28), (-.7,-.9), rz=.28, z=-.1); yuz(KIZ, 'mutlu' if v > .5 else 'acik', 'gul'); RNK(bpy.data.materials['annes']).default_value = srgb('#5A3626'); otur(ANS, 2.75, -1.2, t, (.12,-.05,-.28), (-.8,-.8), rz=-.3, z=-.4); yuz(ANS, 'mutlu', 'gul'); duman(S1, (1.1,-4.6,4.25), t, 7.2, .5, .95)
    elif ad == 'kalp':
        mod('lambali'); IS['ana'].energy *= 1.15; goster(ESK, SHP); gorunur(PE2, False); serbest(SHP, (0,-4.6,0)); k = ys((u-.2)/1.5); p = (0,-4.6,4.25); nb = 1+.05*math.sin(max(0,u-1.7)*6)*math.exp(-max(0,u-1.7)*.8)
        for S, s in ((K1,-1),(K2,1)): kalp_ciz(S, p, (0,8.35), 1.75*nb, s, t, k, .95, .30)
    elif ad in ('kutu', 'desen', 'nott', 'yak', 'ozle'):
        goster(EVI, MS1, U1['kok']); gorunur(HYL, False); gorunur(PEN, ad in ('kutu', 'yak')); gorunur(KOL, ad == 'kutu'); mod('gece')
        if ad == 'kutu':
            kar_mod('gece', 'yuva', ys((u-1.3)/.8)); gorunur(KUT, True); gorunur(ZEY[0], True); yas('z', 0); serbest(KUT, (0,-5.2,MT)); a = ys((u-.55)/.55); a2 = ys((u-.95)/.5); [setattr(o, 'rotation_euler', (0,s*3.9*a2,0) if e == 'x' else (-s*4.0*a,0,0)) for o, s, e in KPK]
            koy(U1, (0,-5.2,MT+.12+1.55*ys((u-1.35)/.85)), .0, cubuk=False, kalem=False, rulo=True); gorunur(U1['kok'], False) if u < .8 else None; U1['rulo'].location.z -= 1.2*(1-ys((u-1.35)/.85)); otur(ZEY, 0, -1.9, t, (.20,.04*math.sin(u*2),0), (-1.15-.25*a*(1-a2),-1.15-.25*a*(1-a2)), z=.75, kz=-.15); yuz(ZEY, 'saskin' if u > 1.25 else 'acik', 'o' if 1.35 < u < 2.0 else 'gul'); nk.energy = 260*a2; nk.color = srgb('#FFD9A0')[:3]; NOK.location = (0,-5.4,MT+1.6)
        elif ad == 'desen': mod('yuva'); koy(U1, (0,-5.2,MT), cubuk=False, kalem=False, rulo=True); nk.energy = 130; nk.color = srgb('#FFE2BC')[:3]; NOK.location = (4.5-1.5*u,-9.0,6.2)
        elif ad == 'nott':
            mod('yuva')
            if u < 1.58: koy(U1, (0,-5.2,MT), cubuk=False, kalem=False, rulo=True); q = ys((u-.45)/1.1); U1['rulo'].location.z += 3.0*q; U1['rulo'].rotation_euler.y = .10+.25*q; nk.energy = 110; nk.color = srgb('#FFE2BC')[:3]; NOK.location = (3,-8.6,6.2)
            else: v = u-1.58; koy(U1, (.25,-3.45,MT), cubuk=False, kalem=False); gorunur(NOT, True); gorunur(EL, True); p = .10+.90*ys((v+.05)/.95); NOT.location = (0,-5.72,MT+.01); not_ac(p); g = ys((v-1.0)/.5); EL.location = (1.35+.55*g, -5.72+NE/2-NE*p-.15-.35*g, MT+.42); nk.energy = 90; nk.color = srgb('#FFE2BC')[:3]; NOK.location = (-3.5,-7.5,6.5)
        elif ad == 'yak':
            k = ys((u-1.9)/1.6); kar_mod('gece', 'lambali', k); IS['ana'].energy *= 1+.25*k; RNK(DM).default_value = tuple(a+(b-a)*k for a, b in zip(DR0, DR1)); gorunur(ZEY[0], u > 1.5); yas('z', 0); kg = ys((u-.75)/.25); koy(U1, (0,-5.2,MT), kor=6.5*kg); gorunur(CAK, u < 1.9)
            if u > 1.5: otur(ZEY, 1.95, -1.5, t, (-.10-.14*ys((u-2.5)/.6),0,-.45-.30*ys((u-2.4)/.6)), (-.8,-.8), rz=-.30-.25*ys((u-2.4)/.6), z=-.2); yuz(ZEY, 'mutlu' if u > 3.9 else 'acik', 'gul')
            bpy.context.view_layer.update(); p = uc(U1); g = ys((u-1.05)/.6); CAK.location = p+Vector((1.42+2.4*g,-.05,-.80+.25*(1-ys(u/.5))-.6*g)); ALV.scale = (1,1,1+.15*math.sin(u*31)); al_.energy = 26*(1-g)*(1+.15*math.sin(u*27)); ALI.location = p+Vector((.1,-.6,.3))
            if u > .8: duman(S1, U1, t, 8.2, .5, .95, cl((u-.8)/1.9))
            for h in HG: h.default_value = ys((u-2.7)/1.5)
            gorunur(HYL, u > 2.7); duvar_parla = ys((u-2.6)/1.2); nk.energy = 420*duvar_parla; nk.color = srgb('#FFC98E')[:3]; NOK.location = (0,1.2,9.0); gorunur(CIV, True)
        else:
            mod('lambali'); RNK(DM).default_value = DR1; gorunur(ZEY[0], True); gorunur(LAP, True); serbest(LAP, (2.15,-5.3,MT), (0,0,PI-.42), .5); koy(U1, (-1.0,-5.6,MT), s=.30, kor=6); duman(S1, U1, t, 5.6, .42, .8, f=1.); ds = 2.75 < u < 3.95; otur(ZEY, .35, -1.9, t, (.14-.08*ys((u-2.5)/.5),.05,.10+.04*math.sin(u*1.6)), (-.95,-.95), rz=.06, z=-.05); yas('z', cl((u-1.0)/2.6)); yuz(ZEY, 'kapali' if .9 < u < 1.15 or 2.0 < u < 2.2 else ('mutlu' if u > 4.1 else 'acik'), ('konus' if (u*4) % 1 < .5 else 'uz') if ds else ('gul' if u > 3.95 else 'uz'), None if u > 4.0 else 'kas_uz'); nk.energy = 200; nk.color = srgb('#FFE0BE')[:3]; NOK.location = (1.6,-6.5,5.2)
    elif ad == 'cevir':
        mod('yuva'); goster(ESK, MS2, ANS[0], U2['kok'], TB2); gorunur(PE2, False); gorunur(VZ, False); koy(U2, (-4.0,-5.2,MT), s=.34, kor=6); duman(S1, U2, t, 5.6, .42, .9, f=.6); q = ys((u-1.3)/.6); otur(ANS, .10, -1.7, t, (.05,.06*math.sin(u*2),.05), (-.9,-.9), rz=-.45*q, z=-.05); yas('a', cl((u+.2)/2.0)); yuz(ANS, 'mutlu' if u > .55 else 'acik', 'gul'); nk.energy = 160; nk.color = srgb('#FFE0BE')[:3]; NOK.location = (-2.5,-8.5,6.5)
        hx += .05*math.sin(u*5.1)+.03*math.sin(u*8.3); hz_ += .05*math.sin(u*4.3+1); f = (0,-1.6-3.6*q,0)
    elif ad == 'iki':
        mod('yuva'); IS['arka'].energy *= .5; goster(IKI, ZEY[0], ANS[0], U1['kok'], U2['kok']); yas('z', 0); yas('a', 0); gz = .35+.12*ys((u-1.8)/.6)
        otur(ZEY, -2.15, -1.6, t, (.02-.10*ys((u-1.8)/.7),.06,gz), (-1.0,-1.0), rz=.18, z=.35); otur(ANS, 2.25, -1.6, t, (.02-.10*ys((u-1.8)/.7),-.06,-gz), (-1.0,-1.0), rz=-.18, z=.30); yuz(ZEY, 'mutlu' if u > 1.2 else ('kapali' if kr else 'acik'), 'gul'); yuz(ANS, 'mutlu' if u > .8 else ('kapali' if kp else 'acik'), 'gul')
        koy(U1, (-1.95,-6.0,MT), .0, .27, 6); koy(U2, (1.97,-6.0,MT), 0, .27, 6); bpy.context.view_layer.update(); k = ys((u-.9)/1.6)
        for S, s, U in ((K1,-1,U1),(K2,1,U2)): p = uc(U); kalp_ciz(S, (p.x,p.y,p.z), (0,9.35), 1.35, s, t, k, 1., .24, tas=1)
    else:
        mod('yuva'); goster(ESK, MS2, U2['kok']); gorunur(VZ, False); gorunur(PE2, False); koy(U2, (0,-5.2,MT), s=.42, kor=6); duman(S1, U2, t, 6.0, .45, .95); nk.energy = 190; nk.color = srgb('#FFE7C8')[:3]; NOK.location = (3.5,-9.5,6.0)
    kamera((hx,hy,hz_), H, az, el_, fs, f)
    if ad in ('duvar', 'cevir'):
        bpy.context.view_layer.update(); K = cam.matrix_world.copy()
        if ad == 'duvar': tam(TB1, K, 10-8.2*ys((u-1.35)/.95)**.8); gorunur(TB1, u < 2.15)
        else: tam(TB2, K)
if __name__ == '__main__': uret(durum, N)
