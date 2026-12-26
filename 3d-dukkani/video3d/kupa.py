"""Karne Kupası: boş hediye kutusundan isimli kupaya (Blender/Cycles). Sorun -> çözüm -> kişiye özel -> baskı -> kapanış.
Kullanım: python kupa.py <doku_klasörü> <kare_klasörü> [kare,kare,... | /0 | /1]  (/0 ve /1: çift ve tek kareler, iki paralel iş)      RD_OLCEK: deneme için render yüzdesi.
Dekor, ışık ve kamera anahtar.py'den gelir. Tasarım özgündür.
"""
from anahtar import *
T = dict(sorun=0, cozum=4.4, isim=8.8, baski=13.0, son=16.8, bit=26.0); N = int(round(T['bit']*FPS)); SAHNE = list(T)[:-1]
ADA = insan('ada', .82, '#3FA796', '#FFF1DC', '#6B3F25', 'ada'); ANNE = insan('anne', 1.06, '#E5736B', '#F7F5F0', '#5A3423', 'anne'); BABA = insan('baba', 1.12, '#4C7FB8', '#F1E3CB', '#3A251A', 'genc', TEN2)
sc.cycles.transparent_max_bounces = 48
# ---------- kupa: yerel z yukarı, ön yüz -y; yükseklik 6.4
KPR = [(0,1.95),(1.0,1.95),(1.02,2.1),(.75,2.25),(.42,2.55),(.36,2.95),(.5,3.15),(.62,3.2),(.55,3.3),(.9,3.55),(1.35,4.05),(1.62,4.7),(1.74,5.5),(1.8,6.2),(1.92,6.28),(1.92,6.4),(1.7,6.4),(1.62,5.5),(1.48,4.75),(1.2,4.2),(.7,3.75),(0,3.65)]
def yildiz(m, r, h): return plaka(m, [((r if k%2 == 0 else r*.5)*math.sin(k*PI/5), (r if k%2 == 0 else r*.5)*math.cos(k*PI/5)) for k in range(10)], h, 0, .04)
def dondur(o, rot, loc): bpy.context.view_layer.update(); o.data.transform(Matrix.Translation(loc) @ Euler(rot).to_matrix().to_4x4() @ o.matrix_world); o.matrix_world = Matrix(); return o
def kupa(ad, col, taban, yld, isim, grup=None):
    A = bos(ad); B = bos(ad+'_b', A); K = baski(ad+'k', col, grup, .3, lh=.12); K.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .3; F = baski(ad+'f', taban, grup, .42, lh=.12); Y = baski(ad+'y', yld, grup, .4, lh=.12); W_ = baski(ad+'w', '#FFF8EC', grup, .5, lh=.12)
    g = [torna(K, KPR, 72)]+[boru(K, [(s*(1.66-.42*(a/PI)**2+.95*math.sin(a)**.8), 0, 5.75-1.75*(a/PI)) for a in np.linspace(.02, PI-.02, 22)], .17, 10) for s in (-1, 1)]
    g += [kutu(F, (4.5,3.1,.9), (0,0,.45), bev=.1), kutu(F, (3.5,2.4,1.15), (0,0,1.42), bev=.1), yazi(W_, 'YILIN KAHRAMANI', .40, .12, (0,-1.56,.31), .008), yazi(W_, isim, .92, .16, (0,-1.22,1.13), .012), dondur(yildiz(Y, .78, .34), (PI/2+.15,0,0), (0,-1.44,4.95))]
    birles(g, ad+'_g', B); return A, B
KU = [kupa('k1', '#F0AE2B', '#F26B2A', '#FFF8EC', 'Ada'), kupa('k2', '#1FA08D', '#14655B', '#FFD257', 'Efe'), kupa('k3', '#5677D8', '#2E458A', '#FFD257', 'Duru')]; BK = kupa('kb', '#F0AE2B', '#F26B2A', '#FFF8EC', 'Ada', 'bas')
KP1 = kutu(pla('kpt', '#F26B2A'), (1,1,.02), (0,0,0), bev=0); KP2 = koni(pla('kpk', '#F0AE2B'), 1, 1, .02, (0,0,0), v=48)
# ---------- hediye kutusu, karne, takvim
KRT = mat('kutuk', '#2FA394', 0, .6); KRI = mat('kutui', '#17564E', 0, .9); KRD = mat('kurdele', '#F26B2A', 0, .45); S_ = 4.6
KT = esya('hkutu', [kutu(KRT, (S_,.16,3.2), (0,s*(S_/2-.08),1.6), bev=.03) for s in (-1, 1)]+[kutu(KRT, (.16,S_-.2,3.2), (s*(S_/2-.08),0,1.6), bev=.03) for s in (-1, 1)]+[kutu(KRI, (S_-.2,S_-.2,.1), (0,0,.1), bev=0)]+[kutu(KRD, (.75,.06,3.2), (0,-S_/2-.02,1.6), bev=.01), kutu(KRD, (.06,.75,3.2), (S_/2+.02,0,1.6), bev=.01), kutu(KRD, (.06,.75,3.2), (-S_/2-.02,0,1.6), bev=.01)])
def fiyonk(s): return [tor(KRD, .62, .2, (s*.72,0,.62), (PI/2,s*.55,0), 32), kure(KRD, .3, (s*.75,-.55,.32), (1.6,.8,.35), (0,0,s*-.7), seg=16)]
KPK = esya('hkapak', [kutu(KRT, (S_+.35,S_+.35,.8), (0,0,.4), bev=.07), kutu(KRD, (.78,S_+.4,.83), (0,0,.4), bev=.05), kutu(KRD, (S_+.4,.78,.83), (0,0,.4), bev=.05), kure(KRD, .34, (0,0,1.0), seg=20)]+[dondur(o, (0,0,0), (0,0,.42)) for s in (-1, 1) for o in fiyonk(s)])
KA = mat('karnek', '#FBF6EA', 0, .85); KIR = mat('karner', '#D9534A', 0, .6); GRI = mat('grik', '#C9C0AE', 0, .9)
KRN = esya('karne', [plaka(KA, [(-1.8,-2.4),(1.8,-2.4),(1.8,2.4),(-1.8,2.4)], .06, 0, .02), kutu(KIR, (3.6,1.0,.03), (0,1.9,.075), bev=0), yaz(mat('kby', '#FFFFFF', 0, .6), 'KARNE', .72, 0, 1.9, .09, .02)]+[kutu(GRI, (1.7,.14,.02), (-.7,.85-.55*k,.07), bev=0) for k in range(5)]+[dondur(yildiz(mat('kyl', '#F2B22F', 0, .5), .2, .03), (0,0,0), (.95+.42*(q-.5),.85-.55*k,.065)) for k in range(5) for q in range(2)])
SRU = bos('soru'); birles([yazi(TUR, '?', 3.0, .5, (0,0,0), .05)], 'soru_g', SRU)
random.seed(11); KNF = []; KMR = [mat(f'kf{k}', c_, 0, .5) for k, c_ in enumerate(('#F26B2A','#F2B22F','#2FA394','#E4506B','#4B6CC9','#FFF8EC'))]
for k in range(70): o = kutu(KMR[k%6], (.24,.13,.02), (0,0,0), bev=0); KNF.append((o, [random.random() for _ in range(8)]))
HEP += [ADA[0], ANNE[0], BABA[0], BK[0], KP1, KP2, KT, KPK, KRN, SRU]+[k[0] for k in KU]+[o for o, _ in KNF]
YOL = dict(sorun=[(0,.0,.2,1.9,17.5,-14,38,16),(4.4,0,.2,2.3,15.8,5,34,16)],
           cozum=[(0,0,0,5.6,17.5,-8,16,16),(4.4,0,0,5.9,16.2,6,11,16)],
           isim=[(0,0,-1,4.2,14.6,-6,8,16),(4.2,0,-1,4.2,13.8,7,8,16)],
           baski=[(0,0,0,5.8,17.5,-20,20,16),(2.0,0,0,7.0,19,-6,18,16),(3.8,0,0,7.2,20,8,17,16)],
           son=[(0,0,-1,4.7,17.0,-7,6,16),(3.6,0,-1,4.7,17.4,0,6,16),(9.2,0,-1,4.7,18.6,5,6,16)])
def dur(P, x, y, rz=0., z=0., bas=(0,0,0), kl=(.05,0,0), kr=(.05,0,0)): P[0].location = (x,y,z); P[0].rotation_euler = (0,0,rz); P[1].rotation_euler = bas; P[2][-1].rotation_euler = kl; P[2][1].rotation_euler = kr
def konfeti(u, yer, mod):
    for o, r in KNF:
        if mod == 'patla':
            v = Vector(((r[0]-.5)*9, (r[1]-.6)*6, 9+7*r[2])); d = 1+.9*u; p = Vector(yer)+Vector((v.x*u/d*1.5, v.y*u/d, v.z*u/d-3.0*u*u*.75)); gorunur(o, u > 0 and p.z > .05)
        else: z = 11-((r[2]*12+u*(1.5+r[3]))%12.0); p = Vector(((r[0]-.5)*13+.4*math.sin(u*2+r[4]*6), -3+7*r[1], z)); gorunur(o, u > 0 and z > .05)
        o.location = p; o.rotation_euler = (r[4]*6+u*(3+4*r[5]), r[6]*6+u*(2+4*r[7]), r[0]*6)
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; EV.location = (0,9,0)
    if ad == 'sorun':
        isik(2100, 1100, 800, .5); goster(EV, MAS, KT, KPK, KRN, KAL, KITAP, SRU); gorunur(KON, False); gorunur(KP, False); koy(KT, .3, 1.0, 0, .12); tit = .035*math.sin(u*38)*(1.0 < u < 1.5); a = geri((u-1.55)/.6) if u > 1.55 else 0; s_ = geri((u-2.05)/.55) if u > 2.05 else 0
        koy(KPK, .3-2.9*a, 1.0+.9*a, 2.75+2.4*a+tit+.10*math.sin(u*2.5)*a, .12-.35*a, .05*a, -.85*a); koy(KRN, -2.0, -4.1, 0, .22); koy(KAL, 2.6, -4.6, 0, .5); koy(KITAP, 3.9, -2.6, 0, -.35)
        gorunur(SRU, s_ > .02); koy(SRU, .3, .9, 1.4+2.2*s_+.12*math.sin(u*3), .25*math.sin(u*2.2), 0, 0, max(.02, s_))
    elif ad == 'cozum':
        isik(2200, 1150, 800, .5); goster(EV, MAS, KT, KU[0][0]); gorunur(KON, False); gorunur(KP, False); sars = .06*math.sin(u*45)*(u < .5); koy(KT, sars, 0, 0, 0); q = cl((u-.5)/.75); e = geri(q)
        A = KU[0][0]; A.location = (0,0,.3+3.3*e+.10*math.sin(max(0,u-1.3)*2.4)); A.rotation_euler = (0,0,2*PI*(ys(q)-1)+.16*math.sin(max(0,u-1.25)*1.6)); A.scale = (.40+.58*ys(q),)*3; gorunur(A, u > .42); konfeti(u-.55, (0,0,3), 'patla')
    elif ad == 'isim':
        isik(2200, 1150, 800, .5); q1 = cl((u-1.25)/.6); q2 = cl((u-2.65)/.6); v = 2 if q2 > .5 else 1 if q1 > .5 else 0; q = q2 if u > 2.4 else q1; r = 2*PI*ys(q); goster(EV, MAS, KU[v][0]); gorunur(KON, False); gorunur(KP, False); A = KU[v][0]; A.location = (0,-1,.05+.5*math.sin(PI*q)); A.rotation_euler = (0,0,r+.12*math.sin(u*1.3)); A.scale = (1.0,)*3
    elif ad == 'baski':
        isik(2000, 1300, 900, .5); goster(EV, MAS, YAZ, BK[0]); gorunur(KON, False); gorunur(KP, False); p = cl(.03+u/3.15); ty = .8*math.sin(u*4.4)*(p < 1); TAB.location.y = ty; s = 1.12; z0 = 2.31; h = 6.45*p; L_ = z0+h*s; BK[0].location = (0,ty,z0); BK[0].scale = (s,)*3; BK[0].rotation_euler = (0,0,.10); kes('bas', L_ if p < 1 else 999)
        gorunur(KP1, h < 1.98); gorunur(KP2, 1.98 <= h < 3.3); w_ = (4.46,3.06) if h < .9 else (3.46,2.36); KP1.scale = (w_[0]*s,w_[1]*s,1); KP1.location = KP2.location = (0,ty,L_-.02); KP1.rotation_euler = (0,0,.10); rr = float(np.interp(h, [1.95,2.1,2.25,2.55,2.95,3.2,3.3], [1.0,1.02,.75,.42,.36,.62,.55]))*s*.98; KP2.scale = (rr,rr,1)
        KOP.location.z = L_+1.42+3.4*ys((u-3.2)/.55); YK.location.x = 2.1*math.sin(u*6.3)*(p < 1)
    else:
        isik(2300, 1250, 800, .52); goster(EV, MAS, ADA[0], ANNE[0], BABA[0], KU[0][0]); gorunur(KON, False); gorunur(KP, False); zp = .30*abs(math.sin(u*5.2))*(1-ys((u-2.2)/.6)); al = math.sin(u*13)*(.9 if u < 4.6 else .0); kir = (t % 2.9) < .12; sa = .06*math.sin(u*2.2)
        dur(ADA, 0, -2.6, .05*math.sin(u*2), zp, (-.10+.05*math.sin(u*2.6),sa,0), (-1.18,0,.34), (-1.18,0,-.34)); yuz(ADA, 'mutlu' if u < 3.4 or u > 6 else ('kapali' if kir else 'acik'), 'konus' if u < 1.6 else 'gul')
        dur(ANNE, -3.05, .6, .28, 0, (.10,.05+sa,.16), (-1.2,0,.55+.14*al), (-1.2,0,-.45-.14*al)); yuz(ANNE, 'mutlu', 'gul'); dur(BABA, 3.1, .7, -.28, 0, (.12,-.05-sa,-.16), (-1.2,0,.45+.14*al), (-1.2,0,-.55-.14*al)); yuz(BABA, 'mutlu' if u > 1.2 else 'acik', 'gul')
        A = KU[0][0]; A.location = (.02,-4.75,1.02+zp); A.rotation_euler = (.0,0,.06*math.sin(u*2)); A.scale = (.36,)*3; konfeti(u+2, None, 'yag')
    hx, hy, hz, H, az, el, f = ara(u, YOL[ad]); kamera((hx,hy,hz), H, az, el, f); bpy.context.view_layer.update()
if __name__ == '__main__':
    for i in (range(int(sys.argv[3][1:]), N, 2) if sys.argv[3:] and sys.argv[3][0] == '/' else [int(k) for k in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(N)):
        y = os.path.join(OUT, f'{i:05d}.jpg')
        if (len(sys.argv) <= 3 or sys.argv[3][0] == '/') and os.path.exists(y): continue
        durum(i); sc.render.filepath = y; bpy.ops.render.render(write_still=True)
