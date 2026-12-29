"""Babaannemin Kurabiyesi: adları unutan babaannenin ellerinin, basılan kurabiye kalıbıyla hatırlaması (Blender/Cycles).
Kullanım: python kurabiye.py <doku_klasörü> <kare_klasörü> [kare,...]      Doku: outfit800.ttf, kurabiye.png (marka/cizim-kurabiye.png).
"""
from film import *
T = dict(cam=0, defter=3.8, ani=7.2, kutu=11.0, baski=13.6, ver=19.0, hamur=24.0, firin=29.6, duru=33.2, saril=36.2, son=41.8)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]
DUR = insan('duru', .82, '#4FA08F', '#FFF1DC', '#6A3E26', 'deniz'); NINE = insan('nine', .98, '#B9698C', '#F7F5F0', '#ECE7E0', 'nine'); GN = insan('gn', .98, '#D9764F', '#F7F5F0', '#6A4630', 'nine'); KD = insan('kd', .58, '#F2B22F', '#FFF1DC', '#6A3E26', 'deniz')
KUR = mat('kurab', '#D99A55', 0, .85); YESIL = mat('yesil', '#5E9A5A', 0, .8); HAM = mat('hamur', '#F3DDB4', 0, .9); UN = mat('un', '#FFFDF6', 0, .95); OCAK = mat('ocak', '#3E4650', .3, .35); TNK = mat('teneke', '#8FA9B8', .6, .35); KAGM = mat('eskik', '#EAD9B4', 0, .95); CLT = mat('cilt', '#8C3B34', 0, .7)
# ---------- KURABİYE ve KALIP: gülen yumuşak yıldız, yarıçap 1, taban z=0
def yuzlu(m, h, goz=SIYAH):
    g = [plaka(m, yvr(1.), h, 0, .07)]+[kure(goz, .09, (s*.25,.10,h), (1,1.25,.6), seg=14) for s in (-1, 1)]+[boru(goz, [(-.27+.03*k, -.16-.15*(1-((k-9)/9)**2), h+.005) for k in range(19)], .038, 8)]+[kure(PEMBE, .1, (s*.46,-.10,h-.01), (1,.8,.3), seg=14) for s in (-1, 1)]; return g
def kurabiye_(ad, ata=None, m=KUR): A = bos(ad, ata); birles(yuzlu(m, .26), ad+'_g', A); return A
def halka(m, r, kal, h, z0):
    a, b = yvr(r+kal), yvr(r); n = len(a); me = bpy.data.meshes.new('h'); V = [(x,y,z) for z in (z0,z0+h) for P in (a,b) for x, y in P]; F = []
    for i in range(n): j = (i+1) % n; A0, B0, A1, B1 = 0, n, 2*n, 3*n; F += [(A0+i,A0+j,A1+j,A1+i),(B0+j,B0+i,B1+i,B1+j),(A1+i,A1+j,B1+j,B1+i),(A0+j,A0+i,B0+i,B0+j)]
    me.from_pydata(V, [], F); me.materials.append(m); o = bpy.data.objects.new('h', me); sc.collection.objects.link(o); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(40)); return o
def kalip(ad, g=None):                                        # z yukarı: tutma kenarı üstte, kesen ağız altta
    A = bos(ad); K = baski(ad+'m', '#F26B2A', g, .5, lh=.034); birles([halka(K, 1.0, .16, .16, .0), halka(K, 1.0, .07, .85, .0)]+[boru(K, [(x0,y0,.10),(x1,y1,.10)], .05, 8) for x0, y0, x1, y1 in ((-.62,.36,.62,.36),(-.55,-.42,.55,-.42))]+[kure(K, .11, (s*.25,.10,.28), (1,1.2,2.2), seg=14) for s in (-1,1)]+[boru(K, [(-.27+.03*k, -.16-.15*(1-((k-9)/9)**2), .38) for k in range(19)], .05, 8)], ad+'_g', A); return A
KLP = kalip('kalip'); KBS = kalip('kbs', 'bas')
# ---------- MUTFAK: karo duvar, dolap, fırın, raf
MUT, DUVM = oda('mutfak', '#F0D9B5'); G1, *_ = gok_mat('gok1', '#FFE9C9', '#A9D2F2', 1.0, 5, 13); PEN = bos('pen', MUT); pencere(PEN, 0, 8.6, 5.2, 5.0, G1)
KARO = mat('karo', '#F7F1E4', 0, .35); KAR2 = mat('karo2', '#8FBFB4', 0, .35); birles([kutu(KARO if (i+j) % 2 else KAR2, (1.16,.12,1.16), (-14.4+1.2*i,YD-.08,3.9+1.2*j-.6), bev=.04) for i in range(25) for j in range(2)], 'karolar', MUT)
DLP = bos('dolap', MUT); YSL = mat('dolapm', '#5E9187', 0, .6); birles([kutu(YSL, (24,2.2,3.0), (0,4.0,1.5), bev=.08), kutu(AH, (24.4,2.5,.28), (0,3.9,3.1), bev=.08)]+[kutu(mat('kapakm', '#6FA398', 0, .6), (2.7,.12,2.3), (-9+3*k,2.86,1.5), bev=.06) for k in range(7)]+[kure(TUR, .13, (-8+3*k,2.74,2.2), seg=14) for k in range(7)], 'dolap_g', DLP)
FRN = bos('firin', MUT); birles([kutu(CER, (4.2,2.4,3.5), (4.6,3.8,1.75), bev=.15), kutu(OCAK, (3.4,.15,1.9), (4.6,2.58,1.5), bev=.1), boru(TNK, [(3.2,2.4,2.75),(6.0,2.4,2.75)], .09, 10)]+[koni(TUR, .2, .2, .16, (3.3+.65*k,2.52,3.15), DIK, 20) for k in range(5)], 'firin_g', FRN); FC = mat('camf', '#5A2A10', 0, .3, em='#FF9A40', guc=.8); kutu(FC, (2.8,.05,1.35), (4.6,2.49,1.5), bev=.02).parent = FRN
RAF = bos('raf', MUT); birles([kutu(AH, (4.4,1.0,.22), (x,YD-.6,z), bev=.05) for x, z in ((-5.6,8.0),(5.6,8.0),(-5.6,10.6))]+[koni(mat(f'kav{k}', c, 0, .45), .42, .42, 1.0, (x,YD-.6,z), v=28) for k, (x, z, c) in enumerate(((-6.9,8.6,'#F2A65A'),(-5.8,8.6,'#E5736B'),(-4.7,8.6,'#F7CF7A'),(4.6,8.6,'#8FCBB8'),(5.8,8.6,'#F2A79B')))]+[kure(YESIL, .55, (6.9,YD-.6,8.8), (1,1,.9), seg=20)], 'raf_g', RAF); hali(MUT, '#C98A5A', '#FFF1DC', 5.2, (0,-3.0,0))
# koltuk (pencere önü), masa ve üstündekiler
KLT = mat('koltuk', '#7E9C6E', 0, .95); KOL = bos('koltuk', None); birles([kutu(KLT, (3.9,3.0,1.6), (0,.2,.9), bev=.4), kutu(KLT, (3.9,1.0,5.4), (0,1.7,2.9), bev=.45)]+[kutu(KLT, (.9,3.0,2.6), (s*2.1,.1,1.5), bev=.38) for s in (-1, 1)], 'koltuk_g', KOL)
MSA = masa(None, w=15); TEZ = bos('tezgah', None, (0,-6.4,2.5)); kutu(mat('tahta', '#D7A86E', 0, .7), (6.4,4.4,.12), (0,0,0), bev=.05).parent = TEZ
HMR = kure(HAM, 1., (0,0,0), seg=56); MRD = bos('merdane'); birles([koni(AH, .30, .30, 2.9, (0,0,0), (0,PI/2,0), 32)]+[koni(CLT, .13, .13, .9, (s*1.85,0,0), (0,PI/2,0), 20) for s in (-1, 1)]+[kure(CLT, .17, (s*2.3,0,0), seg=16) for s in (-1, 1)], 'merdane_g', MRD)
IZ = [plaka(HAM, yvr(.92), .16, 0, .05) for _ in range(4)]; IZC = [halka(mat('izm', '#C79C62', 0, .95), .93, .06, .03, 0) for _ in range(4)]
g_ = random.Random(4); UNL = birles([kure(UN, .05+.05*g_.random(), (g_.uniform(-3,3),g_.uniform(-2,2),.07), (1.6,1.4,.3), seg=8) for _ in range(90)], 'un_l', TEZ)
TEP = bos('tepsi'); birles([kutu(OCAK, (6.0,4.0,.14), (0,0,0), bev=.05)]+[kutu(OCAK, (6.0,.14,.4), (0,s*2.0,.15), bev=.05) for s in (-1,1)]+[kutu(OCAK, (.14,4.0,.4), (s*3.0,0,.15), bev=.05) for s in (-1,1)], 'tepsi_g', TEP); TKR = [kurabiye_(f'tk{k}', TEP) for k in range(6)]
for k, o in enumerate(TKR): o.location = (-1.9+1.9*(k % 3), -.95+1.9*(k//3), .1); o.scale = (.86,)*3; o.rotation_euler = (0,0,.12*((k*7) % 3-1))
ILK = kurabiye_('ilk')
# eski defter ve boş kutu
DFT = bos('defter', None, (0,-6.5,2.55)); birles([kutu(CLT, (6.6,4.7,.12), (0,0,.0), bev=.05)]+[kutu(KAGM, (3.12,4.4,.2), (s*1.6,0,.12), (0,s*-.02,0), bev=.05) for s in (-1, 1)]+[boru(CLT, [(0,-2.3,.16),(0,2.3,.16)], .05, 8)], 'defter_g', DFT); m_, DFE = cizim_mat('eskic', 'kurabiye.png', '#EAD9B4'); bpy.ops.mesh.primitive_plane_add(size=1); bpy.context.object.scale = (3.0,4.2,1); s_ = son(m_, False); s_.parent = DFT; s_.location = (1.6,0,.245); DFE.default_value = -1
bpy.ops.mesh.primitive_plane_add(size=1); bpy.context.object.scale = (3.0,4.2,1); s_ = son(resim_mat('eskiy', os.path.join(DOK, 'kurabiye2.png'), .95), False); s_.parent = DFT; s_.location = (-1.6,0,.245)
KTU = bos('kutu_', None); birles([kutu(TNK, (3.4,2.5,.14), (0,0,.07), bev=.05)]+[kutu(TNK, (3.4,.14,1.5), (0,sy*1.2,.75), bev=.05) for sy in (-1,1)]+[kutu(TNK, (.14,2.5,1.5), (sx*1.65,0,.75), bev=.05) for sx in (-1,1)]+[kutu(CLT, (3.5,.1,.35), (0,-1.27,.9), bev=.04)], 'kutu_g', KTU); KAP = kutu(TNK, (3.6,2.7,.3), bev=.1); D3 = [halka(TNK, .42, .05, .4, 0)]; tor(TNK, .42, .045, (0,0,.2), seg=30); D3.append(son(TNK))
BUH = Taneler(26, mat('buhar', '#FFFFFF', 0, 1, em='#FFF4E4', guc=.25), 'buhar'); UNT = Taneler(60, UN, 'unt'); gb = np.random.default_rng(5); BA = gb.random((26,3)); UA = gb.random((60,3))
def buhar(t, m, w=1.6): z = (BA[:,2]+t*.32) % 1; BUH.koy(np.stack([m[0]+(BA[:,0]*2-1)*w+.12*np.sin(t*2+BA[:,1]*9), m[1]+(BA[:,1]*2-1)*.7, m[2]+z*2.2], 1), .05*np.sin(PI*z)*(.5+BA[:,1]))
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f
YOL = dict(cam=[(0,.25,0,4.2,13.6,-6,4,20),(1.9,.2,0,4.2,12.8,-3,4,20),(3.8,.15,0,4.2,12.0,0,4,20)],
           defter=[(0,0,-6.5,2.6,8.6,0,72,14),(1.6,.5,-6.5,2.6,7.4,0,74,14),(3.4,1.35,-6.5,2.6,5.6,0,76,14)],
           ani=[(0,0,-3,4.0,12.6,5,8,20),(3.8,.1,-3,3.8,10.8,1,9,20)],
           kutu=[(0,0,-5,3.6,9.4,-4,22,16),(2.6,0,-5,3.7,8.4,-1,26,16)],
           baski=[(0,0,-6.5,3.5,6.4,-12,16,5),(2.6,0,-6.4,3.6,6.8,-5,13,5),(5.4,.0,-5.0,4.3,10.4,3,8,6)],
           ver=[(0,.15,-3,3.7,10.0,-3,4,16),(2.3,.4,-3,3.8,8.6,0,4,16),(5.0,.5,-3,4.1,7.2,3,3,16)],
           hamur=[(0,0,-5.6,3.75,8.6,-5,28,14),(2.4,0,-5.6,3.75,9.0,-1,26,14),(5.6,0,-5.2,4.1,10.0,3,18,14)],
           firin=[(0,.1,-4,3.8,10.8,-5,12,16),(3.6,0,-4,3.9,9.6,-1,9,16)],
           duru=[(0,-.1,-4,4.0,9.6,2,5,14),(3.0,-.1,-4,4.1,8.6,0,5,14)],
           saril=[(0,.2,-3,3.9,10.4,-3,4,18),(2.6,.35,-3,3.9,9.8,0,4,18),(5.6,.35,-3,4.3,11.6,3,5,24)])
goster = gosterici([DUR[0], NINE[0], GN[0], KD[0], YAZ, KLP, KBS, MUT, KOL, MSA, TEZ, HMR, MRD, TEP, ILK, DFT, KTU, KAP, BUH.o, UNT.o]+IZ+IZC+D3, [KLP, ILK])
def ta(P, x, y, t, **k): otur(P, x, y, t, k.pop('bas', (0,0,0)), k.pop('k', (-1.0,-1.0)), **k)
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); nk.energy = 0; NOK.location = (0,-5,6); f = None; kr = kirpik(t); kp = kirpik(t, 1.3); bas = 999; FC.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .15; kon = lambda q=0: (u*3.2+q) % 1 < .55; RNK(DUVM).default_value = srgb('#F0D9B5')
    if ad == 'cam':
        mod('gunduz'); IS['ana'].energy = 2500; goster(MUT, KOL, NINE[0], DUR[0]); KOL.location = (1.6,1.2,0); KOL.rotation_euler = (0,0,-.12); e = ys((u-1.6)/.7); ta(NINE, 1.6, .3, t, bas=(-.02,.05,.75-.35*e), k=(-.75,-.75), rz=.02, z=.35); yuz(NINE, 'kapali' if kp or 2.6 < u < 2.75 else 'acik', 'duz', 'kas_uz')
        ta(DUR, -1.75, -1.4, t, bas=(-.06+.22*ys((u-2.5)/.5),0,.72-.55*ys((u-2.5)/.5)), k=(-.5,-.75-.4*ys((u-.5)/.5)*(1-ys((u-2.3)/.5))), rz=.45); yuz(DUR, 'kapali' if kr else 'acik', 'uz' if u > .9 else 'gul', 'kas_uz' if u > 2.7 else None)
    elif ad == 'defter':
        mod('yuva'); goster(MUT, MSA, DFT); gorunur(PEN, False); gorunur(DLP, False); gorunur(FRN, False); nk.energy = 130; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (-2.5,-8,6.5)
    elif ad == 'ani':
        mod('yuva'); IS['ana'].energy = 3300; IS['ana'].color = srgb('#FFC07A')[:3]; BG.inputs[0].default_value = srgb('#E8B88A'); goster(MUT, MSA, GN[0], KD[0], TEP); FC.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.2; h = .10*abs(math.sin(u*6)); TEP.location = (.1,-6.6,2.75); TEP.rotation_euler = (.12,0,0); TEP.scale = (.80,)*3
        ta(GN, 1.15, -3.0, t, bas=(.24,-.08+.04*math.sin(u*2),-.22), k=(-1.15,-1.15), rz=-.06, z=.35); yuz(GN, 'mutlu', 'gul'); ta(KD, -1.75, -3.7, t, bas=(.06,.05,.18), k=(-1.5-.2*math.sin(u*6),-1.5+.2*math.sin(u*6)), rz=.1, z=1.35+h); yuz(KD, 'mutlu' if u > 1.0 else 'saskin', 'gul' if u > 1.0 else 'o')
    elif ad == 'kutu':
        mod('gunduz'); IS['ana'].energy = 2500; goster(MUT, MSA, DUR[0], KTU, KAP, *D3); KTU.location = (0,-6.3,2.5); KTU.scale = (1,)*3; KAP.location = (2.9,-6.6,2.66); KAP.rotation_euler = (0,0,.5)
        for o in D3: o.location = (.35,-6.4,2.66)
        ta(DUR, 0, -3.3, t, bas=(.40-.14*ys((u-1.4)/.5),.10*math.sin(u*2.2),.22*math.sin(u*2.6)*(u < 1.5)), k=(-1.15,-1.15), z=.55); yuz(DUR, 'kapali' if kr or 1.6 < u < 1.8 else 'acik', 'uz' if u > .6 else 'duz', 'kas_uz')
    elif ad == 'baski':
        mod('yuva'); goster(MUT, MSA, YAZ, KBS, DUR[0]); ks = .33; b0 = 2.48; YAZ.scale = (ks,)*3; YAZ.location = (0,-6.5,b0); by = b0+2.3*ks; s = .98; p = cl(.05+u/4.4); ty = .8*math.sin(u*4.6)*(1-ys((u-4.3)/.4)); TAB.location.y = ty
        serbest(KBS, (0,-6.55+ty*ks,by), (0,0,.0), s); L_ = by+.86*s*p; bas = L_ if p < 1 else 999; KOP.location.z = (L_-b0)/ks+1.42+2.4*ys((u-4.4)/.7); xk = 2.6*math.sin(u*5.3)*(p < 1); YK.location.x = xk; nk.energy = 160; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (xk*ks,-7.9,L_+1.2)
        ta(DUR, -1.5, -3.0, t, bas=(.12+.03*math.sin(u*2),.05,.22), k=(-.9,-.9), rz=.16, z=.55); yuz(DUR, 'mutlu' if u > 4.3 else ('kapali' if kr else 'acik'), 'gul'); f = (0,-6.5+2.4*ys((u-3.3)/1.6),3.6)
    elif ad == 'ver':
        mod('gunduz'); IS['ana'].energy = 2700; goster(MUT, KOL, NINE[0], DUR[0], KLP); KOL.location = (1.7,.6,0); KOL.rotation_euler = (0,0,-.12); a = ys((u-.2)/.9); g2 = ys((u-1.7)/.6); ta(NINE, 1.45, -.5, t, bas=(.30*a-.12*ys((u-4.0)/.6),.03,.12-.3*(1-g2)*a), k=(-1.18*a-.5*(1-a),-1.18*a-.5*(1-a)), rz=0, kz=.35*a, z=.30); yuz(NINE, 'kapali' if 3.2 < u < 3.5 or .8 < u < .92 else ('saskin' if 2.6 < u < 3.2 else 'acik'), 'duz' if u < 2.8 else ('o' if u < 3.9 else 'gul'))
        ta(DUR, -1.55-.35*g2, -1.7, t, bas=(.06,0,.65), k=(-.5,-1.25*(1-g2)-.5*g2), rz=.55, z=.0); DUR[2][1].rotation_euler.z = -.25; yuz(DUR, 'kapali' if kr else 'acik', 'gul')
        q0, q1 = Vector((-.55,-3.05,2.95)), Vector((1.35,-3.0,3.05)); serbest(KLP, tuple(q0.lerp(q1, ys((u-.5)/.9))), (1.15,0,.12*math.sin(u*1.5)), .66)
    elif ad == 'hamur':
        mod('yuva'); IS['ana'].energy = 3000; goster(MUT, MSA, TEZ, HMR, NINE[0], UNT.o); a = ys(u/2.3); r = .85+1.25*a; HMR.location = (0,-6.4,2.55+.05); HMR.scale = (r*1.15, r*.86, .62*(1-a)+.15); y_ = .75*math.sin(u*5.2)*(u < 2.5); k_ = ys((u-2.45)/.35); z_ = 2.62+HMR.scale[2]+.28
        if u < 2.85: gorunur(MRD, True); serbest(MRD, (0,-6.4+y_+1.5*k_,z_+.4*k_), (u*6,0,0), .92)
        j = int(cl((u-2.75)/2.6)*4); w_ = ((u-2.75)/.65) % 1
        for q in range(4):
            X = ((-1.35,-6.75),(1.35,-6.75),(-.62,-5.75),(.72,-5.75))[q]
            if u > 2.75+.65*q+.38: gorunur(IZC[q], True); serbest(IZC[q], (X[0],X[1],2.75), (0,0,0), .60)
        if u > 2.75 and u < 5.35: X = ((-1.35,-6.75),(1.35,-6.75),(-.62,-5.75),(.72,-5.75))[min(3,j)]; gorunur(KLP, True); serbest(KLP, (X[0],X[1],3.32+.75*abs(math.cos(w_*PI))-.0), (PI,0,0), .62)
        elif u >= 5.35: gorunur(KLP, True); serbest(KLP, (2.7,-6.2,2.6), (0,0,.4), .62)
        ta(NINE, 0, -2.9, t, bas=(.36-.12*ys((u-3.6)/.5),.03*math.sin(u*2),.10*math.sin(u*1.3)), k=(-1.22-.10*math.sin(u*5.2)*(u < 2.5),)*2, z=.75, kz=.15); yuz(NINE, 'mutlu' if u > 3.4 else ('kapali' if kp else 'acik'), 'gul'); UZ = (UA[:,2]+u*.55) % 1; UNT.koy(np.stack([(UA[:,0]*2-1)*2.4, -6.4+(UA[:,1]*2-1)*1.4, 2.7+1.5*UZ*(1-UZ)*3], 1), .035*np.sin(PI*UZ)*(u < 2.8))
    elif ad == 'firin':
        mod('yuva'); IS['ana'].energy = 3100; goster(MUT, MSA, TEP, NINE[0], DUR[0], ILK); FC.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.2; TEP.location = (.2,-6.6,2.75); TEP.rotation_euler = (.10,0,0); TEP.scale = (.78,)*3; gorunur(TKR[3], False); a = ys((u-.9)/1.0)
        ta(NINE, 1.45, -3.0, t, bas=(.26-.12*a,-.04,-.45*a), k=(-1.15,-1.15), rz=-.10*a, z=.45, kz=.2); yuz(NINE, 'mutlu' if u > 1.8 else 'acik', 'gul'); ta(DUR, -1.55, -3.2, t, bas=(.08,.05,.35), k=(-1.1,-1.1-.2*a), rz=.15, z=.55+.05*abs(math.sin(u*6))*(u > 2)); yuz(DUR, 'saskin' if .6 < u < 1.9 else ('mutlu' if u > 2.0 else 'acik'), 'o' if .6 < u < 1.7 else 'gul')
        q0, q1 = Vector((-1.25,-5.8,3.0)), Vector((-.05,-5.5,4.05)); serbest(ILK, tuple(q0.lerp(q1, a)), (.10+1.05*a,0,.1), .72)
    elif ad == 'duru':
        mod('yuva'); IS['ana'].energy = 3000; goster(MUT, NINE[0], DUR[0], ILK); k2 = .5 < u < 1.0 or 1.15 < u < 2.35; ta(NINE, 1.25, -2.4, t, bas=(.10,-.05,-.42), k=(-1.15,-.6), rz=-.25, z=.05); yuz(NINE, 'kapali' if kp else ('mutlu' if u > 2.0 else 'acik'), 'konus' if k2 and kon() else 'gul')
        ta(DUR, -1.45, -2.8, t, bas=(-.02,.0,.42), k=(-.7,-1.1), rz=.25, z=0); yuz(DUR, 'saskin' if 1.2 < u < 2.2 else ('kapali' if kr else 'acik'), 'o' if 1.3 < u < 2.1 else 'gul', 'kas_uz' if u > 2.2 else None); serbest(ILK, (-.02,-4.0,2.75+.03*math.sin(u*2)), (1.25,0,.05), .62)
    else:
        mod('yuva'); IS['ana'].energy = 3100; goster(MUT, NINE[0], DUR[0]); sr = ys((u-.1)/.7); ta(NINE, 1.25+.35*sr, -2.0-.5*sr, t, bas=(.12,-.22*sr,-.42+.32*sr), k=(-1.0,-.4), rz=-.25+.12*sr, z=.05); NINE[2][-1].rotation_euler = (-1.0-.15*sr,0,.45*sr); yuz(NINE, 'mutlu' if u > .5 else 'acik', 'gul')
        ta(DUR, -1.45+1.05*sr, -2.8-.55*sr, t, bas=(-.02,.22*sr,.42-.3*sr), k=(-.7,-.9), rz=.25-.15*sr, z=.05*sr); DUR[2][1].rotation_euler = (-.9-.2*sr,0,-.35*sr); yuz(DUR, 'mutlu' if u > .5 else 'acik', 'gul'); gorunur(KOL, True); KOL.location = (4.6,2.0,0); KOL.rotation_euler = (0,0,-.5)
    kes('bas', bas); hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera((hx,hy,hz_), H, az, el_, fs, f)
if __name__ == '__main__': uret(durum, N)
