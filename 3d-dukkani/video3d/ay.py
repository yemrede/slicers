"""Aya Merdiven: yılbaşı gecesi nöbette olan hemşire annesi yolunu bulsun diye, kızı babasıyla ay lambası basar (Blender/Cycles).
Kullanım: python ay.py <doku_klasörü> <kare_klasörü> [kare,kare,...]      Doku: outfit800.ttf, ay.png (marka/cizim-ay.png)
"""
from film import *
T = dict(cam=0, hast=3.9, ay=7.1, kalem=11.5, ciz=14.3, baski=18.3, gece=23.6, sokak=29.4, bak=32.0, kimin=34.5, saril=39.9, son=42.9)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]; random.seed(8)
DEF = insan('def', .70, '#F2B22F', '#FFF1DC', '#5A3420', 'ada'); BABA = insan('baba', 1.12, '#3E7C86', '#F1E3CB', '#3A251A', 'genc', TEN2); ANNE = insan('anne', 1.02, '#58B0AC', '#FFFFFF', '#6B3F26', 'anne')
# hemşire forması: yaka, cep, kalpli kart, steteskop | sokakta: mont, atkı, çanta
FOR = bos('forma', ANNE[0]); birles([boru(KOYU, [(-.62,-.62,4.0),(-.72,-1.05,3.3),(-.35,-1.48,2.55),(0,-1.55,2.35),(.35,-1.48,2.55),(.72,-1.05,3.3),(.62,-.62,4.0)], .07), boru(KOYU, [(0,-1.55,2.35),(.1,-1.62,1.9),(.3,-1.62,1.55)], .06), uygula(koni(KROM, .2, .2, .1, (0,0,0), DIK), loc=(.32,-1.66,1.42)), kutu(BEYAZ, (.62,.1,.78), (-.72,-1.36,2.25), (.12,0,-.45), bev=.05), kutu(mat('kart_k', '#F26B2A', 0, .5), (.34,.1,.3), (-.735,-1.42,2.3), (.12,0,-.45), bev=.04)], 'forma_g', FOR)
MNT = bos('mont', ANNE[0]); MM = mat('montm', '#B5483F', 0, .9); ATK = mat('atki', '#FFF1DC', 0, .98)
birles([torna(MM, [(1.5,-.02),(1.72,.25),(1.72,1.3),(1.52,2.7),(1.15,3.75),(.72,4.3),(.4,4.4)]), tor(ATK, .82, .3, (0,-.05,4.15), seg=40), boru(ATK, [(.45,-.95,4.0),(.55,-1.4,3.3),(.6,-1.68,2.5)], .24), kutu(mat('canta', '#5A3B2A', 0, .6), (1.3,.6,1.1), (-1.95,.1,1.0), bev=.2), boru(mat('canta2', '#5A3B2A', 0, .6), [(-1.95,.1,1.5),(-1.5,-.3,3.0),(-.9,-.6,4.0)], .08)]+[kure(ALTIN, .11, (0,-1.74+.1*q,1.0+.8*q), (1,.5,1), seg=12) for q in range(3)], 'mont_g', MNT)
MKOL = {s: boru(MM, [(0,0,0),(s*.35,0,-.9),(s*.5,-.1,-1.75)], .43) for s in (-1, 1)}
for s in (-1, 1): MKOL[s].parent = ANNE[2][s]
# ---------- AY LAMBASI: taban altı z=0, ay yarıçapı 2
def ay_mat(ad, grup):
    m = baski(ad, '#FFF1D6', grup, .55, lh=.09, em='#FFE0A6'); nt = m.node_tree; b = nt.nodes['Principled BSDF']; nn = nt.nodes.new; tc = nn('ShaderNodeTexCoord'); nz = nn('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .85; nz.inputs['Detail'].default_value = 6
    cr = nn('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = .40; e[0].color = srgb('#D99A52'); e[1].position = .60; e[1].color = srgb('#FFE6B4'); c2 = nn('ShaderNodeValToRGB'); f = c2.color_ramp.elements; f[0].position = .40; f[0].color = srgb('#EADBC2'); f[1].position = .60; f[1].color = srgb('#FBF1DE')
    for x, y in ((tc.outputs['Object'], nz.inputs[0]), (nz.outputs[0], cr.inputs[0]), (nz.outputs[0], c2.inputs[0]), (cr.outputs[0], b.inputs['Emission Color']), (c2.outputs[0], b.inputs['Base Color'])): nt.links.new(x, y)
    return m, b.inputs['Emission Strength']
MRK = Vector((.55,.1,2.75)); AA, AB = Vector((-2.35,-.5,.4)), Vector((-1.0,-.45,4.35))
def ay_lamba(ad, grup=None):
    A = bos(ad); M, g = ay_mat(ad+'m', grup); B = baski(ad+'b', '#FFFFFF', grup, .6); O = baski(ad+'o', '#F2B22F', grup, .4, lh=.06); D = baski(ad+'d', '#8A5836', grup, .5, lh=.06); S = baski(ad+'s', '#5A3420', grup, .5, lh=.06); E_ = baski(ad+'t', '#F3BE98', grup, .5, lh=.06); L = baski(ad+'l', '#34507E', grup, .5, lh=.06); K = baski(ad+'k', '#1B1B1F', grup, .3); P = baski(ad+'p', '#F26B2A', grup, .4)
    pl = plaka(D, [(3.5*math.copysign(abs(math.cos(a))**.75, math.cos(a)), 1.75*math.copysign(abs(math.sin(a))**.75, math.sin(a))) for a in [2*PI*k/72 for k in range(72)]], .42, 0, .08)
    y = yaz(mat(ad+'y', '#FFE9C4', 0, .5) if not grup else baski(ad+'y', '#FFE9C4', grup), 'Annem', .62, 0, 0, 0, .07); uygula(y, DIK, (.5,-1.74,.21))
    g_ = [pl, y]+[kure(B, r, (x,y_,.62), (1.1,1,.72), seg=28) for x, y_, r in ((-.7,-.2,.55),(.1,-.75,.62),(1.0,-.8,.6),(1.8,-.25,.6),(1.2,.6,.6),(.2,.7,.6))]; birles(g_, ad+'_t', A)
    o = kure(M, 2.0, tuple(MRK), seg=96); o.name = ad+'_ay'; o.parent = A; yn = (AB-AA).normalized(); h = []
    for dy in (-.24,.24): h.append(boru(D, [tuple(AA+Vector((0,dy,0))), tuple(AB+yn*.35+Vector((0,dy,0)))], .07))
    for k in range(1, 9): p = AA+(AB-AA)*(k/8.6); h.append(boru(D, [tuple(p+Vector((0,-.24,0))), tuple(p+Vector((0,.24,0)))], .05))
    p = AA+(AB-AA)*.60+Vector((-.24,-.02,.35)); h += [uygula(torna(O, [(0,-.05),(.40,0),(.42,.12),(.33,.55),(.2,.86),(0,.9)], 40), loc=p), kure(E_, .36, tuple(p+Vector((.03,-.06,1.15))), seg=28), kure(S, .37, tuple(p+Vector((-.05,.06,1.2))), seg=28)]
    h += [kure(S, .17, tuple(p+Vector((-.1,dy,1.47))), seg=16) for dy in (-.3,.3)]+[kure(K, .042, tuple(p+Vector((.03,-.06,1.15))+Vector(v).normalized()*.355), seg=10) for v in ((.15,-1,.05),(.85,-.55,.05))]
    for dy, q in ((-.13,.48),(.13,.56)): b = AA+(AB-AA)*q; h.append(boru(L, [tuple(p+Vector((0,dy,.05))), tuple(b+Vector((-.14,dy,.32))), tuple(b+Vector((-.03,dy,.09)))], .11))
    yz = Vector((-.62,-.75,5.05)); ku = p+Vector((.12,-.2,.72)); h += [boru(O, [tuple(ku), tuple((ku+yz)/2+Vector((-.08,0,0))), tuple(yz+Vector((-.3,0,-.25)))], .1), kure(E_, .11, tuple(yz+Vector((-.27,0,-.21))), seg=14), boru(O, [tuple(p+Vector((.12,.16,.7))), tuple(AA+(AB-AA)*.84+Vector((0,.2,0)))], .1)]
    st = mat(ad+'st', '#FFE9B0', 0, .4, em='#FFC24A', guc=.2) if not grup else baski(ad+'st', '#FFE9B0', grup, .4); h.append(uygula(plaka(st, yld(.48, d=.2), .16, 0, .03), DIK, tuple(yz+Vector((0,.08,0))))); birles(h, ad+'_h', A)
    return A, g, (GUC(st) if not grup else None)
AYL, AYG_, STG = ay_lamba('lamba'); BSL, BSG, _ = ay_lamba('basilan', 'bas'); BSG.default_value = .0
pl_, PAR = nokta('parilti', '#FFC88A', .5); HM, HG = hale_mat('hale', '#FFB45E', .3); bpy.ops.mesh.primitive_plane_add(size=2); HAL = son(HM, False); HAL.visible_shadow = HAL.visible_diffuse = HAL.visible_glossy = False
# ---------- gök ve ay (pencerede)
AYM = mat('gokay', '#FFF3CF', 0, .9, em='#FFF1CC', guc=1.25); nt = AYM.node_tree; nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.1; cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .42; cr.color_ramp.elements[0].color = srgb('#E6D3A0'); cr.color_ramp.elements[1].position = .56; cr.color_ramp.elements[1].color = srgb('#FFF6DC'); tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], nz.inputs[0]); nt.links.new(nz.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], nt.nodes['Principled BSDF'].inputs['Emission Color'])
YLM = isik_bul('yil', '#FFFFFF', 1.8)
def gokyuzu(ata, cx, cz, w, h, ay, r, y=YD-.13, n=16, sd=3):
    g = random.Random(sd); birles([kure(YLM, .03+.03*g.random(), (x,y,z), (1,.3,1), seg=8) for x, z in [(cx+(g.random()-.5)*w, cz+(g.random()-.5)*h) for _ in range(n)] if math.hypot(x-ay[0], z-ay[1]) > r+.25], 'yil_g', ata); kure(AYM, r, (ay[0],y,ay[1]), (1,.05,1), seg=48).parent = ata
G1, G1A, G1U, G1G = gok_mat('gok1', '#3D5A9A', '#182A58', .9, 4, 12)
# ---------- SALON (gece ve sabah aynı pencere)
SAL, SDV = oda('salon', '#D8B79C'); PX, PZ, PW_, PH_ = 0, 7.6, 6.2, 6.2; pencere(SAL, PX, PZ, PW_, PH_, G1); GY = bos('gokayi', SAL); gokyuzu(GY, PX, PZ, PW_-.3, PH_-.4, (1.45,9.0), .98)
PRD = mat('perde', '#C2574A', 0, .95); birles([kutu(PRD, (.62,.4,10.5), (s*(4.05+.52*k),YD-.55-.12*(k%2),6.0), bev=.19) for s in (-1, 1) for k in range(4)]+[boru(ALTIN, [(-6.4,YD-.6,11.35),(6.4,YD-.6,11.35)], .13)], 'perde_g', SAL)
AMP = ['#FFC76B','#FF9A5A','#FFE2A8']; pts = [(-6.2+12.4*i/64, YD-.95, 11.1-.75*(1-(2*((i/64*4)%1)-1)**2)) for i in range(65)]; boru(KOYU, pts, .035, kapak=False).parent = SAL
for i in range(16): p = pts[i*4+2]; kure(isik_bul(f'am{i}', AMP[i%3], 3.2), .14, (p[0],p[1]-.08,p[2]-.2), seg=14).parent = SAL
hali(SAL, '#3F7C78', '#FFF1DC', 5.4, (0,-3.4,0))
SEH = bos('sehpa', None); birles([kutu(AH, (7.4,2.2,.35), (0,0,2.6), bev=.12), kutu(AH, (6.8,1.9,.3), (0,0,.55), bev=.1)]+[koni(AH, .17, .2, 2.5, (sx*3.3,sy*.75,1.25)) for sx in (-1,1) for sy in (-1,1)], 'sehpa_g', SEH); SEH.location = (0,3.2,0)
SAAT = bos('saat', None, (-1.75,YD-.2,9.6)); birles([uygula(koni(AH, 1.25, 1.25, .3), DIK), uygula(koni(BEYAZ, 1.08, 1.08, .34), DIK)]+[kutu(KOYU, (.07,.05,.2), (math.sin(a)*.88,-.19,math.cos(a)*.88), (0,a,0), bev=0) for a in [PI*k/6 for k in range(12)]], 'saat_g', SAAT)
AKR = birles([kutu(KOYU, (.12,.05,.62), (0,-.21,.28), bev=.02)], 'akrep', SAAT); YEL = birles([kutu(TUR, (.08,.05,.86), (0,-.24,.4), bev=.02), kure(TUR, .09, (0,-.24,0), seg=12)], 'yelkovan', SAAT)
BAT = mat('battaniye', '#7D9BD1', 0, .98); BTN = birles([kure(BAT, 1.25, (0,0,1.45), (1.08,.98,1.25), seg=36), tor(mat('bat2', '#FFF1DC', 0, .98), 1.02, .16, (0,0,2.35), (.1,0,0), 36)], 'battaniye_g')
MSA = masa(None); KGT, KGE = kagit('kagit_o', 'ay.png', 3.3, 4.03, (0,-6.4,2.5)); EL = kol_on('el_ciz', bpy.data.materials['babak'], TEN2, [(.25,-.35,.12),(1.1,-1.7,.75),(1.9,-3.6,1.6)], True)
KLM = birles([boru(TUR, [(0,0,-.5),(0,0,.95)], .1), koni(TEN, .02, .1, .28, (0,0,-.66), v=16)], 'kalem')
# ---------- HASTANE
HST, _ = oda('hastane', '#BFD9DC', mat('hzem', '#D5DEE3', 0, .35)); G2, *_ = gok_mat('gok2', '#3A5898', '#152450', .9, 4, 11); pencere(HST, 1.35, 7.4, 3.6, 4.8, G2); gokyuzu(bos('ha', HST), 1.35, 7.4, 3.4, 4.4, (1.95,8.55), .72, sd=5, n=12)
birles([kutu(mat('serit', '#58B0AC', 0, .6), (60,.12,.5), (0,YD-.02,3.0), bev=.03), kutu(BEYAZ, (2.7,.2,1.0), (-2.6,YD-.1,9.3), bev=.1)], 'h_g', HST); o = yaz(mat('hyz', '#2C7F7B', 0, .5), 'HEMŞİRE', .5, 0, 0, 0, .06); uygula(o, DIK, (-2.6,YD-.22,9.3)); o.parent = HST
birles([kutu(BEYAZ, (12,2.3,.3), (0,-7.6,2.55), bev=.1), kutu(mat('bnk', '#8FC4C4', 0, .6), (11.6,1.9,2.4), (0,-7.5,1.2), bev=.1), kutu(BEYAZ, (1.5,1.0,.1), (1.5,-7.7,2.76), (0,0,.2), bev=.02), kutu(KOYU, (.12,1.2,.06), (2.35,-7.8,2.76), (0,0,.4), bev=.02)], 'banko', HST)
FNC = birles([torna(TUR, [(0,.02),(.34,.02),(.4,.1),(.42,.78),(.38,.8),(.36,.2),(0,.15)]), tor(TUR, .2, .05, (.52,0,.42), DIK, 24)], 'fincan', HST, (-1.75,-7.7,2.7))
# ---------- DIŞ CEPHE (üst kattaki pencere; arkasında oda), SOKAK
DIS = bos('dis'); TAS = mat('cephe', '#C98E72', 0, .95); Z0 = 9.0; w_, h_ = 4.6, 5.2
birles([kutu(TAS, (20,.7,26), (-12.3,.35,11), bev=0), kutu(TAS, (20,.7,26), (12.3,.35,11), bev=0), kutu(TAS, (4.6,.7,8.4), (0,.35,2.2), bev=0), kutu(TAS, (4.6,.7,14), (0,.35,18.6), bev=0)], 'cephe_g', DIS); birles([kutu(KRM, (60,60,1), (0,-29,-.5), bev=.1)], 'yer_kar', DIS)
birles([kutu(CER, (.5,.5,h_+.4), (s*(w_/2+.1),-.1,Z0), bev=.08) for s in (-1, 1)]+[kutu(CER, (w_+1.1,.6,.5), (0,-.12,Z0+h_/2+.2), bev=.1), kutu(CER, (w_+1.6,1.1,.4), (0,-.3,Z0-h_/2-.15), bev=.1), kutu(KRM, (w_+1.5,.95,.42), (0,-.34,Z0-h_/2+.2), bev=.2), kutu(KRM, (w_+1.2,.7,.3), (0,-.2,Z0+h_/2+.55), bev=.14)], 'dpen', DIS)
KAN = {s: birles([kutu(CER, (.16,.2,h_-.1), (0,0,0), bev=.04)], f'kanat{s}', DIS) for s in (0,)}; KAN[0].location = (1.35,0,Z0)
DCM = mat('kcam', '#22325C', 0, .25, em='#26386A', guc=.35)
for x, z, a in ((-8,9,0),(8,9,0),(-5.2,1.9,1),(-11,1.9,0)): birles([kutu(CER, (3.4,.3,4.4), (x,-.05,z), bev=.08), kutu(DCM, (2.9,.34,3.9), (x,-.06,z), bev=.02), kutu(CER, (.16,.4,3.9), (x,-.08,z), bev=.03), kutu(KRM, (3.8,.8,.35), (x,-.3,z-2.25), bev=.15)], 'kpen', DIS)
birles([kutu(CER, (3.3,.4,5.6), (3.9,-.05,2.6), bev=.1), kutu(mat('dkapi', '#3E7C86', 0, .5), (2.7,.5,5.0), (3.9,-.1,2.4), bev=.12), kure(ALTIN, .16, (2.95,-.5,2.4), seg=16), tor(mat('celenk', '#3F7A4E', 0, .9), .6, .2, (3.9,-.5,3.7), DIK, 32), kure(TUR, .2, (3.9,-.75,3.15), seg=16), kutu(KRM, (3.7,1.2,.4), (3.9,-.4,5.65), bev=.18), kutu(mat('basamak', '#A9A6B4', 0, .9), (3.8,2.0,.5), (3.9,-1.1,.2), bev=.12)], 'dkapi_g', DIS)
birles([kutu(mat('ioda', '#E8B98A', 0, .9), (13,.4,14), (0,8.5,9), bev=0), kutu(ZEM, (13,8.5,.4), (0,4.4,5.0), bev=0), kutu(AH, (2.6,.6,4.8), (3.6,8.0,7.6), bev=.1), kure(TUR, .7, (-2.4,8.1,10.2), (1,.1,1), seg=24)]+[kutu(mat(f'ktp{k}', c, 0, .8), (.32,.4,1.1+.2*(k%3)), (2.8+.38*k,7.8,10.7), bev=.03) for k, c in enumerate(('#4C86C6','#F2B22F','#5FA886','#D9534A','#F7E3C1'))], 'icoda', DIS)
PRS = birles([kutu(PRD, (.5,.3,5.6), (s*(2.35-.42*k),1.05+.1*(k%2),Z0), bev=.14) for s in (-1, 1) for k in range(2)], 'dperde', DIS)
SOK = bos('sokak_o'); G3, G3A, G3U, G3G = gok_mat('gok3', '#F2B48E', '#5C6FB0', .85, 0, 22); duzlem(G3, 90, 50, (0,34,18), SOK); kutu(KRM, (90,90,1), (0,0,-.5), bev=.1).parent = SOK
for k, (x, h, c) in enumerate(((-13,9,'#7C7FA8'),(-7,12,'#8E86AC'),(7.5,11,'#8589B2'),(13.5,8,'#7A7DA8'))): birles([kutu(mat(f'ev{k}', c, 0, .95), (5.6,5,h), (x,20,h/2), bev=.1), kutu(KRM, (6.2,5.6,.6), (x,20,h+.2), bev=.25)]+[kutu(DCM, (1.0,.2,1.4), (x+sx*1.4,17.4,z), bev=.03) for sx in (-1, 1) for z in np.arange(2.5,h-1,2.8)], f'uzak{k}', SOK)
birles([koni(KOYU, .14, .2, 8, (3.6,8,4)), boru(KOYU, [(3.6,8,8),(3.3,8,8.6),(2.6,8,8.7)], .1), kure(isik_bul('sokl', '#FFD9A0', 4), .4, (2.5,8,8.4), (1,1,.8), seg=20), kutu(KRM, (30,1.4,.7), (0,9.5,.2), bev=.3)], 'direk', SOK)
KAR = Kar(); FIS = [Taneler(60, isik_bul(f'fis{k}', c, 3.2), f'fis{k}') for k, c in enumerate(('#FFB547','#FF7E8E','#8FE0FF'))]
def fisek(u):                                                 # pencerede açılan havai fişekler (salon göğü önünde)
    for k, F in enumerate(FIS):
        P, R = [], []
        for b in range(2):
            t0 = .5+.75*k+2.2*b; q = u-t0; cx, cz = ((-1.0,9.2),(1.5,8.3),(-.1,9.9))[(k+b) % 3]; g = np.random.default_rng(k*7+b)
            for j in range(30): a = 2*PI*j/15+(j//15)*.2; r = (1.9 if j < 15 else 1.1)*(1-math.exp(-max(0,q)*3.4))*(.9+.2*g.random()); P.append((cx+r*math.cos(a), YD-.2, cz+r*math.sin(a)-.32*max(0,q)**2)); R.append(.10*(q > 0)*cl(1.5-q)+1e-5)
        F.koy(P, R)
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f
YOL = dict(cam=[(0,.15,0,8.0,6.0,-7,1,10),(3.9,.05,0,7.95,7.3,-2,2,12)],
           hast=[(0,-.1,-5,4.0,9.4,5,5,14),(3.2,.1,-5,4.1,8.5,0,5,14)],
           ay=[(0,.3,0,4.1,12.8,-4,3,20),(4.4,.3,0,4.3,11.7,1,2,20)],
           kalem=[(0,.1,-5,3.3,10.0,7,9,12),(2.8,.0,-5,3.3,9.2,2,9,12)],
           ciz=[(0,0,-7.1,2.5,7.8,0,76,14),(4.0,0,-7.0,2.5,7.0,0,74,14)],
           baski=[(0,0,-6.6,3.55,6.0,-14,16,5),(2.8,0,-6.6,3.7,6.0,-5,13,5),(5.3,.05,-4.8,4.1,10.6,4,8,6)],
           gece=[(0,-.1,2.5,5.5,14.0,6,5,30),(3.0,.05,2.5,5.2,12.6,1,4,30),(5.8,.05,2.5,4.9,11.3,-3,4,30)],
           sokak=[(0,0,-9,3.9,9.6,6,4,12),(2.6,0,-9,4.0,8.0,1,2,12)],
           bak=[(0,.1,-4,5.7,16.6,0,1,60),(2.5,.1,-4,6.3,13.6,0,2,60)],
           kimin=[(0,.1,0,3.5,11.8,-6,5,16),(5.4,.05,0,3.45,10.8,0,5,16)],
           saril=[(0,.05,0,3.45,10.8,0,5,16),(3.0,.25,0,3.8,11.9,4,5,20)])
goster = gosterici([DEF[0], BABA[0], ANNE[0], YAZ, AYL, BSL, SAL, HST, DIS, SOK, SEH, SAAT, MSA, KGT, EL, KLM, BTN, KAR.o, HAL]+[F.o for F in FIS], (KLM,))
def kiyafet(m): gorunur(FOR, not m); gorunur(MNT, m); [gorunur(MKOL[s], m) for s in (-1, 1)]
def lamba(yer, s, g, rz=0., en=260): serbest(AYL, yer, (0,0,rz), s); AYG_.default_value = .04+.95*g; STG.default_value = .1+1.6*g; pl_.energy = en*g; return Vector(yer)+Matrix.Rotation(rz, 3, 'Z') @ (MRK*s), s
def saat(sa, dk): AKR.rotation_euler = (0,2*PI*(sa+dk/60)/12,0); YEL.rotation_euler = (0,2*PI*dk/60,0)
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); nk.energy = 0; NOK.location = (0,-5,6); f = None; hl = None; kr = kirpik(t); kp = kirpik(t, 1.3); bas = 999; pl_.energy = 0; SEH.location = (0,3.2,0); SAAT.location = (-1.75,YD-.2,9.6); G1A.default_value, G1U.default_value, G1G.default_value = srgb('#3D5A9A'), srgb('#182A58'), .9; KAN[0].location.x = 1.62
    if ad == 'cam':
        mod('karan'); IS['arka'].energy = 300; IS['ana'].energy = 4300; IS['ana'].color = srgb('#C9C4F2')[:3]; IS['dolgu'].energy = 2500; IS['dolgu'].color = srgb('#D8C4DC')[:3]; goster(DIS, DEF[0], KAR.o); KAR.at(t, (0,-3.2), 4.5, 2.6, 3, 13, ac=(-.1,.72,4.35)); nk.energy = 700; nk.color = srgb('#FFC078')[:3]; NOK.location = (-1.6,4.4,11.0)
        e = ys((u-2.2)/.8); otur(DEF, .1, 1.35, t, (-.16+.30*e,.05*math.sin(u),.34*math.sin(u*1.15+.4)*(1-e)), (-1.35,-1.35), z=5.35); yuz(DEF, 'kapali' if 1.3 < u < 1.42 or 3.0 < u < 3.12 else 'acik', 'uz', 'kas_uz'); f = (0,.6,8.6)
        for s in (-1, 1): DEF[2][s].rotation_euler = (-1.75,0,s*.12)
    elif ad == 'hast':
        mod('hastane'); goster(HST, ANNE[0]); e = ys((u-1.35)/.7); otur(ANNE, -1.0, -4.6, t, (.10*(1-e)-.16*e,-.05,.12+1.0*e), (-.75,-.95), rz=.05+.35*e); kiyafet(False); yuz(ANNE, 'kapali' if .8 < u < .92 or 2.75 < u < 2.87 else 'acik', 'gul' if u > .95 else 'uz')
        nk.energy = 160*e; nk.color = srgb('#FFF0CC')[:3]; NOK.location = (1.6,-5.4,7.4)
    elif ad == 'ay':
        mod('yuva'); IS['ana'].energy = 1900; goster(SAL, DEF[0], BABA[0]); e = ys((u-.9)/.5)*(1-ys((u-3.75)/.5)); ks = u > .25 and u < 3.9
        otur(DEF, -1.75, -.2, t, (-.12*e+.02,.05,.55-.25*e), (-.4,-.5), rz=.28); DEF[2][1].rotation_euler = (-.5-2.1*e, .1*e, .05+.1*math.sin(u*5)*e); yuz(DEF, 'kapali' if kr else 'acik', 'konus' if ks and (u*3.1) % 1 < .55 else 'gul')
        b2 = ys((u-1.6)/.6); otur(BABA, 2.05, .9, t, (.12-.12*b2,-.05,-.5+.18*b2), (-.4,-.3), rz=-.22); yuz(BABA, 'kapali' if kp else ('saskin' if 2.9 < u < 3.9 else 'acik'), 'o' if u > 3.0 else 'gul')
    elif ad == 'kalem':
        mod('yuva'); goster(SAL, DEF[0], BABA[0], MSA, KGT, KLM); gorunur(GY, False); KGT.location = (-.2,-6.6,2.5); KGE.default_value = 2; e = ys((u-1.0)/.7); gl_ = abs(math.sin(u*9))*(u < 1.0)
        otur(BABA, 1.5, -3.3, t, (.05-.12*(u < 1)+.18*e,0,-.28+.1*math.sin(u*1.5)), (-.8,-.7), rz=-.15, z=.07*gl_-.4); yuz(BABA, 'mutlu' if u < 1.5 else ('kapali' if kp else 'acik'), 'konus' if u < .95 else 'gul'); BABA[2][-1].rotation_euler = (-.75-1.15*e,0,-.1-.15*math.sin(u*2)*e); elde(KLM, BABA, -1, (0.5,0,0), 1.25, (0,-.32,-2.1)); gorunur(KLM, e > .02)
        otur(DEF, -1.5, -3.6, t, (.0,.04,.45-.2*e), (-1.0,-1.0), rz=.12, z=.12+.12*abs(math.sin(u*6.5))*(u > 1.4)); yuz(DEF, 'mutlu' if u > 1.5 else ('kapali' if kr else 'acik'), 'konus' if u > 1.6 else 'gul')
    elif ad == 'ciz':
        mod('yuva'); goster(SAL, MSA, KGT, EL); KGT.location = (0,-6.4,2.5); nk.energy = 120; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (-2.5,-8,6.5); p = cl((u+.2)/3.3); e = .97-.94*p; KGE.default_value = e if p < 1 else -1; lx = .42*math.sin(u*11)*(1-.35*abs(2*p-1)); g = ys((u-3.15)/.35)
        EL.location = (lx*3.3+.32, -6.4+(e-.5)*4.03-.4-g*1.2, 2.95+.03*abs(math.sin(u*22)))
    elif ad == 'baski':
        mod('gece'); goster(SAL, MSA, YAZ, BSL, DEF[0], BABA[0]); ks = .33; b0 = 2.48; YAZ.scale = (ks,)*3; YAZ.location = (0,-6.5,b0); by = b0+2.3*ks; s = .40; p = cl(.04+u/4.5); ty = .8*math.sin(u*4.6)*(1-ys((u-4.4)/.4)); TAB.location.y = ty
        serbest(BSL, (0,-6.55+ty*ks,by), (0,0,.12), s); L_ = by+5.62*s*p; bas = L_ if p < 1 else 999; KOP.location.z = (L_-b0)/ks+1.42+2.2*ys((u-4.45)/.7); xk = 3.0*math.sin(u*5.3)*(p < 1); YK.location.x = xk; nk.energy = 105; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (xk*ks,-7.9,L_+1.0)
        otur(DEF, -1.95, -3.0, t, (.10+.03*math.sin(u*2),.05,.26), (-.9,-.9), .25, .16); yuz(DEF, 'mutlu' if u > 4.4 else ('kapali' if kr else 'saskin'), 'gul'); otur(BABA, 2.35, -.9, t, (.2,-.06,-.14), (-.7,-.5), -.75, -.16); yuz(BABA, 'mutlu' if u > 4.7 else ('kapali' if kp else 'acik'), 'gul'); f = (0,-6.5+2.4*ys((u-3)/1.8),3.8)
    elif ad == 'gece':
        fl = sum(math.exp(-(u-(.5+.75*k+2.2*b))*3.2)*(u >= .5+.75*k+2.2*b) for k in range(3) for b in range(2)); mod('karan'); IS['ana'].energy = 700; IS['arka'].energy = 1500+1500*fl; goster(SAL, SEH, AYL, SAAT, DEF[0], BTN, HAL, *[F.o for F in FIS]); gorunur(GY, False); fisek(u); G1G.default_value = .85+.5*fl; SAAT.location = (-4.15,YD-1.0,9.7); SAAT.scale = (.86,)*3; k = ys(u/.6); saat(11+k, 59 if k < .5 else 60) if u < .6 else saat(12, 0)
        hl = lamba((-1.1,3.0,2.78), .92, 1, .10, 300); nf = .012*math.sin(u*2.2); otur(DEF, 1.75, 1.1, t, (.30+nf,.36,-.12), (-1.0,-.9), rz=.12, z=.55+nf); yuz(DEF, 'kapali', 'gul'); nk.energy = 190; nk.color = srgb('#FFC68E')[:3]; NOK.location = (.6,-3.2,5.2); BTN.location = (1.75,1.05,.35+nf); BTN.scale = (1.12+nf,1.12,1.0)
    elif ad == 'sokak':
        mod('safak'); goster(SOK, ANNE[0], KAR.o); kiyafet(True); KAR.at(t, (0,-11), 5, 3, 0, 9); fz = u*2*PI*1.05*(u < 1.5)+1.5*2*PI*1.05*(u >= 1.5); y0 = -7.4-1.1*min(u,1.5); e = ys((u-1.35)/.55); d = 1-ys((u-1.35)/.4)
        otur(ANNE, .05*math.sin(fz/2), y0, t, (.26*(1-e)-.24*e,.06*math.sin(fz/2)*d,.10), (.28*math.sin(fz/2)*d,-.28*math.sin(fz/2)*d), z=.09*abs(math.sin(fz/2))*d); ANNE[0].rotation_euler.y = .045*math.sin(fz/2)*d; yuz(ANNE, 'kapali' if .5 < u < .66 else ('saskin' if u > 1.75 else 'acik'), 'uz' if u < 1.75 else 'o', 'kas_uz' if u < 1.6 else None); nk.energy = 210*e; nk.color = srgb('#FFC88A')[:3]; NOK.location = (.6,-13.2,7.4); f = (0,y0-1.2,5)
    elif ad == 'bak':
        mod('safak'); IS['ana'].energy = 1500; IS['arka'].energy = 0; goster(DIS, ANNE[0], AYL, KAR.o, HAL); kiyafet(True); KAR.at(t, (0,-9), 6, 6, 0, 15); otur(ANNE, -1.55, -11.2, t, (-.30,.05,-.12), (-.1,-.1), rz=PI-.10, z=0); yuz(ANNE); hl = lamba((-.30,1.55,Z0-h_/2+.30), .84, 1, 0, 430); PAR.location = (0,0,0); nk.energy = 420; nk.color = srgb('#FFC078')[:3]; NOK.location = (1.2,5.0,11.4)
    else:
        k = u if ad == 'kimin' else u+5.4; mod('safak'); G1A.default_value, G1U.default_value, G1G.default_value = srgb('#F6BE96'), srgb('#7C8FCB'), .95; goster(SAL, SEH, AYL, ANNE[0], DEF[0], BABA[0], HAL); gorunur(GY, False); kiyafet(False); SEH.location = (.15,3.2,0); hl = lamba((.2,3.1,2.78), .86, 1, .05, 240)
        sr = ys((k-5.3)/.7); kn = .7 < k < 1.9; dk = 2.75 < k < 3.6 or 4.1 < k < 5.1
        lb = 1-ys((k-1.75)/.5); otur(ANNE, 1.75+.10*sr, .4, t, (.10-.18*lb+.16*sr, -.20*sr, (-.35-.55*lb)*(1-sr)), (-.35,-.8), rz=-.55+.27*sr, z=-1.15+.95*sr, eg=.05*sr)
        a = ys(k/.4)*(1-ys((k-1.9)/.5)); ANNE[2][-1].rotation_euler = (-.6-.65*sr-.75*a,0,-.2+.42*sr); ANNE[2][1].rotation_euler = (-.7-.55*sr,0,-.40*sr); yuz(ANNE, 'mutlu' if k > 4.7 else ('kapali' if kp else 'acik'), 'konus' if kn and (k*3.3) % 1 < .55 else ('o' if 3.6 < k < 4.6 else 'gul'), None)
        otur(DEF, -1.60+2.02*sr, -.3-1.15*sr, t, (-.12+.06*sr,.24*sr,.42-.3*sr), (-.4,-.5), rz=.5-.22*sr, z=.08*abs(math.sin(k*7))*(5.3 < k < 6)); p_ = ys((k-2.6)/.4)*(1-ys((k-5.0)/.4)); DEF[2][1].rotation_euler = (-.5-.85*p_-.5*sr,0,.3*p_-.25*sr); DEF[2][-1].rotation_euler = (-.4-.5*sr,0,.3*sr); yuz(DEF, 'mutlu' if k > 5.2 else ('kapali' if kr else 'acik'), 'konus' if dk and (k*3.3) % 1 < .55 else 'gul')
        otur(BABA, -3.35, 2.6, t, (.05,.06,.35), (-.3,-.3), rz=.35); yuz(BABA, 'mutlu' if k > 4.4 else ('kapali' if kirpik(t, 2.2) else 'acik'), 'gul')
    kes('bas', bas); hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera((hx,hy,hz_), H, az, el_, fs, f); bpy.context.view_layer.update(); HAL.hide_render = True
    if hl: q, s = hl; bk = (cam.location-q).normalized(); PAR.location = q+bk*(2.0*s+.75)+Vector((0,0,-.1)); HAL.hide_render = False; HAL.location = q-bk*.2; HAL.rotation_euler = cam.rotation_euler; HAL.scale = (4.6*s,4.6*s,1); HG.default_value = .24
if __name__ == '__main__': uret(durum, N)
