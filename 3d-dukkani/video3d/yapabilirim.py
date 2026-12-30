"""Yapabilirim: "Anne, bana al!" diyen çocuğun kendi çizdiği üç gözlü dinozoru basması, devrilince yeniden çizmesi (Blender/Cycles).
Kullanım: python yapabilirim.py <doku_klasörü> <kare_klasörü> [kare,...]      Doku: outfit800.ttf, yap1.png, yap2.png (marka/cizim-yapabilirim{,2}.png)
"""
from film import *
T = dict(vitrin=0, oda=4.4, hayal=8.9, ciz=10.9, baski=13.6, devril=19.0, karar=24.2, yeniden=26.8, ayakta=29.0, kaldir=31.6, sor=33.7, son=39.6)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]
DNZ = insan('dnz', .74, '#2F9C8A', '#FFF1DC', '#A8693A', 'kerem'); ANN = insan('ann', 1.02, '#5B6FB8', '#FFF1DC', '#7A3B24', 'anne')
rn = lambda ad, c, r=.4, m=0: mat('yr_'+ad, c, m, r); KRZ = rn('krz', '#E0483E', .35); MAV = rn('mav', '#3F7FC9', .35); SRI = rn('sri', '#F5B82E', .4); YSL = rn('ysl', '#5DB075', .45); BYZ = rn('byz', '#F8F4EA', .4); GRI = rn('gri', '#4A5563', .5); PMB = rn('pmb', '#EE8FB0', .5); AYK = rn('ayk', '#C08A55', .95); AYA = rn('aya', '#EFD3A8', .95); PIR = rn('pir', '#D9A441', .3, .8)
# ---------- ÜÇGÖZ: gövde grubu + minik / kocaman ayak (taban z=0, yüzü -y)
LH = .07; DY = baski('dy', '#7CC24A', 'din', .36, lh=LH); DT = baski('dt', '#F26B2A', 'din', .34, lh=LH); DK = baski('dk', '#FFF0BE', 'din', .45, lh=LH); DB = baski('db', '#FFFFFF', 'din', .3, lh=LH); DS = baski('ds', '#1F1B22', 'din', .22, lh=LH); DM = baski('dm', '#45597F', 'din', .4, lh=LH)
for m, c in ((DY,'#7CC24A'),(DT,'#F26B2A'),(DK,'#FFF0BE'),(DB,'#FFFFFF'),(DS,'#1F1B22'),(DM,'#45597F')): ic_dolu(m, c, .55)
DIN = bos('din'); DG = bos('din_u', DIN)
KY = [Vector(p) for p in ((.45,.35,1.15),(.95,.55,1.0),(1.45,.55,1.12),(1.85,.45,1.5),(2.05,.35,2.0))]; KYR = (.62,.52,.40,.27,.12)
g = [kure(DY, .92, (0,0,1.55), (1,.9,1.08), seg=48), kure(DK, .66, (0,-.34,1.48), (.92,.82,1.08), seg=36), kure(DY, 1.02, (0,-.10,3.0), (1.08,.92,.86), seg=52)]
for a, b, ra, rb in zip(KY, KY[1:], KYR, KYR[1:]): g += [kure(DY, ra+(rb-ra)*k/6, tuple(a+(b-a)*k/6), seg=24) for k in range(6)]
g += [koni(DT, .30, .02, .62, (0,0,4.05), v=24), koni(DT, .19, .02, .42, (1.0,.55,1.62), (0,.15,0), 20), koni(DT, .17, .02, .38, (1.42,.56,1.62), (0,-.25,0), 20), koni(DT, .15, .02, .36, (1.72,.46,1.86), (0,-.7,0), 20), kure(DT, .13, tuple(KY[-1]), seg=18)]
for x, z, r in ((-.60,3.42,.30),(0,3.58,.33),(.60,3.42,.30)): g += [kure(DB, r, (x,-.86,z), (1,.62,1), seg=32), kure(DS, r*.50, (x*.95,-.86-r*.50,z-.02), (1,.5,1.1), seg=22), kure(DB, r*.15, (x*.95+.06,-.86-r*.74,z+.07), seg=10)]
ag = lambda x: -.10-.94*math.sqrt(max(0,1-(x/1.10)**2-((2.72-.20*(1-(x/.62)**2)-3.0)/.88)**2))-.01
g += [boru(DS, [(x, ag(x), 2.72-.20*(1-(x/.62)**2)) for x in np.linspace(-.62,.62,19)], .05, 8)]+[koni(DB, .075, .01, .19, (x,ag(x)-.02,2.45), (PI,0,0), 14) for x in (-.22,.22)]+[kure(DT, .13, (s*.80,-.72,2.92), (1,.4,.7), (0,0,s*.75), seg=16) for s in (-1, 1)]
for s in (-1, 1): g += [boru(DY, ([(.72,-.22,2.0),(1.05,-.45,1.92),(1.22,-.72,2.12)] if s > 0 else [(-.72,-.22,2.0),(-.90,-.55,1.86),(-.90,-.90,1.70)]), .17), boru(DY, [(s*.44,0,.95),(s*.46,-.02,.36)], .27)]
birles(g, 'din_g', DG)
tkr = lambda r, x, y, z: [koni(DM, r, r, .16, (x,y,z), (0,PI/2,0), 36), koni(DB, r*.32, r*.32, .19, (x,y,z), (0,PI/2,0), 18)]
MIN = birles([o for s in (-1, 1) for o in [kutu(DT, (.42,.62,.22), (s*.46,-.06,.21), bev=.08)]+tkr(.10, s*.46-.14, -.26, .10)+tkr(.10, s*.46+.14, -.26, .10)+tkr(.10, s*.46-.14, .16, .10)+tkr(.10, s*.46+.14, .16, .10)], 'minik', DIN)
KOC = birles([o for s in (-1, 1) for o in [kure(DT, .62, (s*.74,-.34,.42), (.98,1.62,.62), seg=40), kutu(DT, (1.10,1.86,.22), (s*.74,-.34,.32), bev=.10)]+[q for y in (-.98,.32) for x in (s*.74-.58,s*.74+.58) for q in tkr(.29, x, y, .29)]], 'kocaman', DIN)
def din(loc, rot=(0,0,0), s=.52, koc=False): serbest(DIN, loc, rot, s); gorunur(DIN, True); gorunur(MIN, not koc); gorunur(KOC, koc); DG.location.z = .42 if koc else .04
# ---------- OYUNCAKLAR (taban z=0)
TOP = bos('top'); birles([kure(KRZ, .8, (0,0,.8), seg=40), tor(BYZ, .78, .09, (0,0,.8), (.35,.25,0)), kure(SRI, .3, (0,-.62,1.12), (1,.5,1), seg=20)], 'top_g', TOP)
ARB = bos('araba'); birles([kutu(MAV, (2.3,1.15,.6), (0,0,.62), bev=.2), kutu(MAV, (1.15,1.0,.62), (-.12,0,1.12), bev=.2), kutu(BYZ, (.85,1.06,.36), (-.12,0,1.16), bev=.08), kure(SRI, .13, (1.12,-.34,.66), seg=14), kure(SRI, .13, (1.12,.34,.66), seg=14)]+[o for x in (-.7,.7) for y in (-.58,.58) for o in (koni(GRI, .34, .34, .22, (x,y,.34), DIK, 30), koni(SRI, .15, .15, .26, (x,y,.34), DIK, 20))], 'araba_g', ARB)
RKT = bos('roket'); birles([torna(BYZ, [(0,.35),(.45,.4),(.60,1.1),(.52,1.9),(.0,2.0)], 40), koni(KRZ, .52, .03, .85, (0,0,2.3), v=36), koni(MAV, .22, .22, .1, (0,-.56,1.42), DIK, 24), tor(PIR, .23, .05, (0,-.58,1.42), DIK, 24), koni(PIR, .42, .3, .35, (0,0,.22), v=28)]+[kutu(KRZ, (.12,.62,.9), (.58*math.cos(a),.58*math.sin(a),.48), (0,0,a+PI/2), bev=.05) for a in (-.5,PI/2,PI+.5)], 'roket_g', RKT)
KUP = bos('kup'); birles([kutu(c, (.86,.86,.86), (x,y,z), (0,0,a), bev=.12) for c, x, y, z, a in ((KRZ,-.5,0,.43,.1),(SRI,.48,.05,.43,-.15),(MAV,0,0,1.29,.25))], 'kup_g', KUP)
ORD = bos('ordek'); birles([kure(SRI, .78, (0,0,.66), (1.15,.9,.82), seg=36), kure(SRI, .52, (-.55,0,1.55), seg=32), koni(TUR, .2, .05, .34, (-1.12,0,1.50), (0,-PI/2,0), 18), koni(SRI, .3, .04, .5, (.92,0,1.02), (0,.7,0), 18)]+[kure(SIYAH, .08, (-.80,s*.33,1.68), seg=12) for s in (-1, 1)], 'ordek_g', ORD)
AYI = bos('ayi'); birles([torna(AYK, [(0,0),(.95,.05),(1.18,.5),(1.08,1.3),(.72,1.95),(0,2.1)], 40), kure(AYA, .82, (0,-.66,.98), (.92,.74,.98), seg=28), kure(AYK, 1.12, (0,0,2.75), (1.06,.96,.95), seg=40), kure(AYA, .5, (0,-.92,2.51), (1.1,.75,.85), seg=24), kure(KOYU, .17, (0,-1.32,2.69), (1.25,.7,.85), seg=16), tor(KRZ, .74, .2, (0,-.02,2.02), (.08,0,0), 36)]+[o for s in (-1, 1) for o in (kure(AYK, .48, (s*.78,-.75,.32), (.95,1.35,.95), seg=24), kure(AYK, .36, (s*1.12,-.18,1.35), (.85,.9,1.7), (0,-s*.45,0), seg=20), kure(SIYAH, .13, (s*.42,-.96,2.93), (1,.6,1.15), seg=16), kure(AYK, .46, (s*.86,.02,3.57), (1,.62,1), seg=24), kure(AYA, .29, (s*.88,-.22,3.55), (1,.4,1), seg=18))], 'ayi_g', AYI)
RBT = bos('robot'); birles([kutu(GRI, (1.5,1.0,1.4), (0,0,1.25), bev=.2), kutu(SRI, (.8,.12,.6), (0,-.5,1.3), bev=.05), kutu(MAV, (1.8,1.25,1.25), (0,0,2.65), bev=.28), koni(PIR, .06, .06, .5, (0,0,3.45), v=12), kure(KRZ, .18, (0,0,3.75), seg=18)]+[o for s in (-1, 1) for o in (kutu(GRI, (.55,.85,.6), (s*.42,-.08,.3), bev=.14), kure(BYZ, .28, (s*.40,-.60,2.72), (1,.5,1), seg=22), kure(SIYAH, .13, (s*.40,-.74,2.72), (1,.5,1), seg=14), boru(GRI, [(s*.8,0,1.7),(s*1.15,-.1,1.35),(s*1.2,-.45,1.1)], .16))], 'robot_g', RBT)
OYN = [TOP, ARB, RKT, KUP, ORD, AYI, RBT]
# ---------- DÜKKÂN VİTRİNİ (içeriden dışarı bakış): cam y=CY, önünde ürünler, arkada sokak
CY = -3.75; VIT = bos('vitrin'); VCR = rn('vcr', '#C8413A', .5); VAH = ahsap('vah', '#9A6238', '#C48E5C')
birles([kutu(VAH, (14,.55,.5), (0,CY,2.05), bev=.08), kutu(VAH, (14,3.6,.3), (0,CY-1.9,1.55), bev=.06), kutu(VCR, (14,.5,1.0), (0,CY,8.6), bev=.08), kutu(VCR, (14,.3,3.4), (0,CY-3.62,-.25), bev=.05)]+[kutu(VAH, (.42,.55,8), (x,CY,5), bev=.08) for x in (-3.35,3.35)], 'vit_cer', VIT)
birles([o for k in range(12) for o in (kutu((VCR, BYZ)[k % 2], (.9,.16,1.05), (-4.95+.9*k,CY-.35,7.55), bev=.05), koni((VCR, BYZ)[k % 2], .44, .44, .11, (-4.95+.9*k,CY-.35,7.06), DIK, 28))], 'tente', VIT)
AMP = isik_bul('amp', '#FFD890', 3.0); birles([boru(GRI, [(-3.4+.34*k, CY-.75, 6.75-.36*math.sin(PI*((k % 7)/7))) for k in range(21)], .03, 6)], 'kablo', VIT); birles([kure(AMP, .11, (-3.4+.34*k, CY-.77, 6.60-.36*math.sin(PI*((k % 7)/7))), (1,1,1.3), seg=14) for k in range(0,21,2)], 'ampuller', VIT)
CAMP, CAMG = isikli_mat('camp', '#CFE6F5', .05); [setattr(o, 'parent', VIT) for o in (yassi(CAMP, [(-2.9,2.4),(-1.9,2.4),(1.0,6.9),(0.0,6.9)]), yassi(CAMP, [(-1.3,2.4),(-.9,2.4),(2.0,6.9),(1.6,6.9)]))]; [setattr(o, 'location', (0,CY-.05,0)) for o in VIT.children if o.name.startswith('ys')]
BGU, BGG = isikli_mat('bugu', '#E9F4FA', .10); BUG = yassi(BGU, [(.36*math.cos(a),.30*math.sin(a)) for a in [2*PI*k/36 for k in range(36)]])
[setattr(o, 'visible_shadow', False) for o in VIT.children]
ETK = {}                                                       # fiyat etiketleri
for k, x in enumerate((-1.95,-.1,1.85)): o = kutu(SRI, (.62,.06,.40), (0,0,0), (-.25,0,0), bev=.03); o.location = (x,CY-3.45,1.90); o.parent = VIT; ETK[k] = o; b_ = birles([kutu(GRI, (.36,.05,.05), (0,-.04,.05), (-.25,0,0), bev=.01), kutu(GRI, (.22,.05,.05), (0,-.015,-.06), (-.25,0,0), bev=.01)], 'etk', VIT); b_.location = o.location
SKK = bos('sokak'); GKS, *_ = gok_mat('goks', '#F3EBD8', '#8CC8EE', 1.0, 3, 22); duzlem(GKS, 90, 60, (0,26,16), SKK); birles([kutu(rn('kal', '#C9C2B6', .95), (60,14,1), (0,2.6,-.5), bev=.05), kutu(rn('asf', '#7C8088', .95), (60,14,.9), (0,16,-.6), bev=.05)], 'yer', SKK)
for k, (x, c, h, tc) in enumerate(((-7.6,'#E7B78C',13,'#5E8F8A'),(-.2,'#CFDCC2',15,'#D8804A'),(7.2,'#E9C9CF',12.5,'#5A79B0'))):
    m = rn(f'bn{k}', c, .95); birles([kutu(m, (7.2,3,h), (x,13,h/2), bev=.08), kutu(CER, (7.4,3.2,.5), (x,13,h), bev=.1), kutu(rn(f'tn{k}', tc, .7), (6.2,1.6,.35), (x,10.9,4.7), (.35,0,0), bev=.1)]+[o for q in (-2,0,2) for z in (7.4,10.6) if z < h-1 for o in (kutu(CER, (1.5,.3,2.1), (x+q,11.45,z), bev=.06), kutu(rn(f'pc{k}{q}{z}', '#A9CBE0' if (q+k) % 4 else '#FFE3A3', .3), (1.15,.34,1.75), (x+q,11.4,z), bev=.03))]+[kutu(rn(f'vt{k}', '#BFD9E2', .3), (5.4,.3,3.0), (x,11.45,2.2), bev=.08)], 'bina', SKK)
AGC = bos('agac', SKK, (-3.2,7.2,0)); birles([koni(rn('gvd', '#8F6244', .9), .30, .22, 4.4, (0,0,2.2), v=18)]+[kure(rn(f'yp{k}', c, .9), r, p, seg=26) for k, (c, r, p) in enumerate((('#5FA85E',1.5,(0,0,5.4)),('#74BB6B',1.1,(-.9,-.3,4.8)),('#4F9653',1.05,(.9,.1,4.9))))], 'agac_g', AGC)
# ---------- ÇOCUK ODASI
ODA, DVM = oda('oda', '#BFD6DE'); GKO, *_ = gok_mat('gko', '#E6F3F8', '#86C3EC', 1.0, 4.6, 9.6); pencere(ODA, 2.9, 7.1, 4.4, 4.8, GKO, kar=False); hali(ODA, '#E9A85A', '#FFF1DC', 5.4, (0,-2.4,0)); PRD = rn('prd', '#F6D58B', .95)
birles([kutu(PRD, (.5,.4,8.0), (2.9+s*(2.9+.42*k),YD-.55-.12*(k%2),5.6), bev=.17) for s in (-1, 1) for k in range(3)]+[boru(ALTIN, [(-1.2,YD-.6,10.0),(7.0,YD-.6,10.0)], .1)], 'perde_g', ODA)
birles([kutu(AH, (4.4,1.1,.25), (-3.5,YD-.55,7.0), bev=.06)]+[kutu(rn(f'kt{k}', c, .7), (.34,.75,h), (-5.2+.38*k,YD-.5,7.13+h/2), bev=.04) for k, (c, h) in enumerate((('#E8506A',1.3),('#F2B22F',1.1),('#3F9F8C',1.4),('#5B7FD0',1.2),('#8A5FC0',1.0)))]+[kure(rn('kur', '#4C93C9', .5), .55, (-2.3,YD-.5,7.75), seg=30)], 'raf', ODA)
KGD = []                                                       # duvardaki resimler (kaldir sahnesinde Üçgöz'ün çizimi de asılı)
for k, (x, z, c) in enumerate(((-4.4,4.9,'#F6B04E'),(-2.4,4.7,'#8FBFE0'))): KGD.append(birles([kutu(BYZ, (1.5,.05,1.8), (0,0,0), (0,(-.05,.06)[k],0), bev=.01), kure(rn(f'ks{k}', c, .9), .42, (0,-.02,.1), (1,.08,1), seg=24), kutu(YSL, (1.1,.06,.16), (0,-.03,-.5), bev=.02)], 'resim', ODA, (x,YD-.03,z)))
# ---------- MASA
MSA = masa(None); KGT, KGE = kagit('kagit_o', 'yap1.png', 3.3, 4.03, (0,-6.4,2.5)); KG2, KGE2 = kagit('kagit_i', 'yap2.png', 3.3, 4.03, (0,-6.4,2.5))
m = bpy.data.materials['kagit_ic']; t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(DOK, 'yap1.png'), check_existing=True); m.node_tree.links.new(t.outputs[0], [n for n in m.node_tree.nodes if n.type == 'MIX'][0].inputs[6])   # ikinci kâğıt: çizilmemiş yerde ilk çizim durur
EL = kol_on('el_ciz', bpy.data.materials['dnzk'], TEN, [(.25,-.35,.12),(1.1,-1.7,.75),(1.9,-3.6,1.6)], True, .30)
KLM = bos('kalem'); birles([boru(TUR, [(0,0,.18),(0,0,1.25)], .10), koni(TEN, .02, .10, .28, (0,0,.06), v=16)], 'kalem_g', KLM)
BOY = bos('boyalar', None, (0,0,0)); birles([boru(c, [(x,y,.1),(x+.85*math.cos(a),y+.85*math.sin(a),.1)], .09) for c, x, y, a in ((KRZ,-2.9,.4,.5),(MAV,-2.7,-.3,1.1),(YSL,2.2,.5,2.3),(SRI,2.6,-.4,1.8))], 'boya_g', BOY)
YLD = [birles([plaka(isik_bul(f'yl{k}', c, .5), yld(.3), .1, -.05, .03)], 'yldz') for k, c in enumerate(('#FFD25E','#FFF1C2','#A9DE7C')*6)]
def yildizlar(q, m, r0=1.4, r1=3.6, egim=1.):
    for k, o in enumerate(YLD): b = k*2.4; s = math.sin(PI*cl(q*1.02))**.6*(.6+.5*((k*7) % 5)/4) if 0 < q < 1 else 0; o.hide_render = s < .02; r = r0+(r1-r0)*(1-(1-q)**2)*(.7+.3*((k*3) % 4)/3); o.location = (m[0]+r*math.cos(b), m[1], m[2]+r*math.sin(b)*egim); o.rotation_euler = (PI/2,q*3+k,0); o.scale = (max(s,.001),)*3
def el_yer(P, s, loc=(.53,-.12,-2.05)):                       # P'nin s elinin dünya konumu
    A = P[0]; K = P[2][s]; return Matrix.Translation(A.location) @ A.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((*A.scale,1)) @ Matrix.Translation(K.location) @ K.rotation_euler.to_matrix().to_4x4() @ Vector((s*loc[0],loc[1],loc[2]))
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f
YOL = dict(vitrin=[(0,.0,-3,4.2,6.6,0,2,9),(2.1,.05,-3,4.2,7.4,2,3,9),(4.4,.35,-3,4.25,9.2,4,4,12)],
           oda=[(0,.1,-1.4,3.1,13.2,-7,9,20),(4.5,.0,-1.4,2.9,9.8,0,7,18)],
           hayal=[(0,0,-5,4.1,9.4,6,9,12),(2.0,0,-5,4.1,8.4,1,10,12)],
           ciz=[(0,0,-7.0,2.5,7.6,0,76,14),(2.7,0,-6.9,2.5,6.6,0,74,14)],
           baski=[(0,.05,-6.6,3.6,5.6,-14,24,6),(3.0,.05,-6.6,3.9,6.4,-5,19,6),(5.4,.05,-5.4,4.3,10.6,3,10,8)],
           devril=[(0,.0,-5.4,4.1,9.6,-3,8,11),(1.6,-.2,-5.4,3.9,8.8,0,8,11),(2.6,-.5,-5,4.2,7.6,2,7,12),(5.2,-.6,-5,4.3,6.8,2,7,12)],
           karar=[(0,-.4,-5,4.1,8.6,-4,8,12),(2.6,-.4,-5,4.2,7.4,0,8,12)],
           yeniden=[(0,0,-7.2,2.5,6.0,0,74,14),(2.2,0,-7.4,2.5,5.2,0,72,14)],
           ayakta=[(0,.1,-5.4,4.0,8.0,4,8,10),(2.6,.0,-5.2,4.1,9.4,0,8,12)],
           kaldir=[(0,.0,-1.5,4.0,9.6,-3,1,16),(2.1,.1,-1.5,4.4,11.4,0,0,18)],
           sor=[(0,-.15,-3,4.25,9.0,-4,3,10),(2.6,-.05,-3,4.2,8.8,-2,3,12),(5.9,.2,-2.6,4.5,9.6,2,2,14)])
goster = gosterici([DNZ[0], ANN[0], DIN, VIT, SKK, BUG, ODA, MSA, KGT, KG2, EL, KLM, BOY, YAZ]+OYN+YLD)
def urunler(t):                                                # vitrindeki oyuncaklar (kamera içeride, arkaları bize dönük olmasın)
    serbest(RBT, (-1.95,CY-1.7,1.72), (0,0,.25), .60); serbest(ARB, (-.15,CY-2.2,1.72), (0,0,-.25), .56); serbest(RKT, (1.95,CY-1.5,1.72), (0,0,.2), .82); serbest(TOP, (3.2,CY-1.9,1.72), (0,0,0), .8); serbest(KUP, (-3.2,CY-1.7,1.72), (0,0,0), .9)
def masa_isik(): mod('gunduz'); IS['ana'].energy = 2900; IS['dolgu'].energy = 1700
TEMAS = [Vector(p) for p in ((-.67,0,0),(.67,0,0),(-1.10,0,3.0),(-1.07,0,1.72),(-.92,0,1.55))]   # devrilen Üçgöz'ün masaya değen noktaları
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); nk.energy = 0; NOK.location = (0,-5,6); f = None; kr = kirpik(t) and t > .5; kp = kirpik(t, 1.3); bas = 999; kon = (u*3.2) % 1 < .55; tt = lambda P, x, y, b=(0,0,0), k=(-.5,-.5), **q: otur(P, x, y, t, b, k, **q); M0 = 2.475; S = .52
    if ad == 'vitrin':
        mod('gunduz'); goster(VIT, SKK, DNZ[0], ANN[0], BUG, *OYN); gorunur(ORD, False); gorunur(AYI, False); urunler(t); m = 2.2 < u < 3.45; d = ys((u-2.0)/.35)*(1-ys((u-3.7)/.4)); n = .5+.5*math.sin(u*3.2)
        tt(DNZ, 0, -2.34, (.03+.02*math.sin(u*2),.05*math.sin(u*1.7),.42*d), (-2.25,-2.25), z=.10*abs(math.sin(u*8))*(m), kz=-.10); yuz(DNZ, 'kapali' if kr and not m else ('acik' if d > .3 else 'saskin'), 'konus' if m and kon else ('o' if u < 1.6 else 'gul'), 'kas_uz' if m else None); BUG.location = (0,CY-.06,3.28); BUG.scale = (.7+.35*n,)*3; BGG.default_value = .13*(1-d)*(.5+.5*n)
        tt(ANN, 2.05, -.35, (.10,.06*d,-.30-.1*d), (-.45,-.45), rz=-.12); yuz(ANN, 'kapali' if kp else 'acik', 'duz' if m else 'gul', 'kas_uz' if u > 2.6 else None)
    elif ad == 'oda':
        mod('gunduz'); goster(ODA, DNZ[0], *OYN); a = ys(u/1.5); serbest(ARB, (-.9+3.3*a,-3.6+1.0*a,.1), (0,0,.25), .95); serbest(RBT, (-3.0,.4,.1), (0,0,.35), .95); serbest(TOP, (-1.95,1.9,.1), (0,0,0), 1.05); serbest(KUP, (-2.55,-1.7,.1), (0,0,.4), .85); serbest(AYI, (2.9,1.2,.1), (0,.0,-.35), .95); serbest(RKT, (1.75,2.6,.1), (0,0,0), 1.25); serbest(ORD, (2.2,-3.9,.1), (0,0,-.5), .75); s = ys((u-1.7)/.7); n = math.sin(u*1.6)
        tt(DNZ, 0, -1.3, (.05+.30*s,.20*s+.03*n,.45*(1-s)*ys(u/.5)-.05), (-.9+.45*s,-1.35+.9*s), z=-.55); yuz(DNZ, 'kapali' if kr or 2.9 < u < 3.6 else 'acik', 'duz' if u < 1.7 else 'uz', 'kas_uz' if u > 1.7 else None)
    elif ad == 'hayal':
        masa_isik(); goster(ODA, MSA, DNZ[0], ANN[0], KGT, KLM, BOY); KGE.default_value = -1 if u > .5 else -1; KGT.location = (.0,-6.7,2.5); BOY.location = (0,-6.6,M0); e = ys((u-.9)/.4); n = math.sin(u*13)*(1-e)
        tt(DNZ, 0, -3.35, (.26-.32*e,.04*math.sin(u*2),0), (-1.0-.0*e,-1.12-1.15*e+.03*n), z=1.0, kz=.05+.12*e); DNZ[2][1].rotation_euler.z += .10*n; yuz(DNZ, 'mutlu' if u > 1.35 else ('kapali' if kr else 'acik'), 'o' if .9 < u < 1.35 else 'gul'); h = el_yer(DNZ, 1); KLM.location = h+Vector((0,-.18,-.42+.12*e)); KLM.rotation_euler = (-.45+.2*e,.25,0); KLM.scale = (.85,)*3
        tt(ANN, 2.35, -1.6, (.20,.05,-.30), (-.7,-.5), rz=-.1); yuz(ANN, 'kapali' if kp else 'acik', 'gul')
    elif ad == 'ciz':
        masa_isik(); goster(ODA, MSA, KGT, EL, BOY); BOY.location = (0,-6.4,M0); KGT.location = (0,-6.4,2.5); nk.energy = 120; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (-2.5,-8,6.5); p = cl((u+.2)/2.2); e = .97-.94*p; KGE.default_value = e if p < 1 else -1; lx = .42*math.sin(u*12)*(1-.35*abs(2*p-1)); g = ys((u-2.05)/.3); EL.location = (lx*3.3+.32, -6.4+(e-.5)*4.03-.4-g*1.4, 2.95+.03*abs(math.sin(u*22)))
    elif ad == 'baski':
        masa_isik(); goster(ODA, MSA, YAZ, DNZ[0], ANN[0]); ks = .33; b0 = 2.48; YAZ.scale = (ks,)*3; YAZ.location = (0,-6.5,b0); by = b0+2.3*ks+.03; p = cl(.10+u/4.4); ty = .8*math.sin(u*4.6)*(1-ys((u-3.8)/.3)); TAB.location.y = ty; din((-.16,-6.55+ty*ks,by), (0,0,.12), S); H_ = 4.42*S; L_ = by+H_*p; bas = L_ if p < 1 else 999; j = ys((u-4.1)/.5); KOP.location.z = (L_-b0)/ks+1.42+4.2*j; xk = 2.6*math.sin(u*5.3)*(p < 1); YK.location.x = xk; nk.energy = 90; nk.color = srgb('#FFE6C8')[:3]; NOK.location = (xk*ks,-7.9,L_+1.4)
        tt(DNZ, -2.2, -1.9, (.12+.03*math.sin(u*2),.05,.30), (-.9-1.3*j,-.9-1.3*j), z=.95+.10*abs(math.sin(u*8))*(u > 4.4), kz=-.18*j); yuz(DNZ, 'mutlu' if u > 4.3 else ('kapali' if kr else 'acik'), 'o' if 1.2 < u < 2.3 else 'gul'); tt(ANN, 2.35, -1.2, (.18,-.06,-.28), (-.7,-.5), rz=-.1); yuz(ANN, 'mutlu' if u > 4.2 else ('kapali' if kp else 'acik'), 'gul'); f = (0,-6.5+1.3*ys((u-3.4)/1.2),3.8)
    elif ad in ('devril', 'karar'):
        masa_isik(); goster(ODA, MSA, DNZ[0], ANN[0]); q = cl((u-.95)/.42)**2 if ad == 'devril' else 1; w_ = .09*math.sin(u*9)*cl(u/.4)*(u < .95) if ad == 'devril' else 0; sek = .10*abs(math.sin((u-1.37)*9))*math.exp(-(u-1.37)*5) if ad == 'devril' and u > 1.37 else 0; a = -(1.44*q-sek)+w_*(u < .95); px = -.67*S*(1 if a <= 0 else -1); R = Matrix.Rotation(a, 3, 'Y'); b_ = Vector((.75,-6.35,M0)); L = b_+Vector((px,0,0))-R @ Vector((px,0,0)); L.z = M0-min((R @ q_).z for q_ in TEMAS)*S; din(L, (0,a,0), S)
        if ad == 'devril': s = ys((u-1.15)/.3); z_ = ys((u-2.3)/.9); tt(DNZ, -.55, -3.0, (.20+.10*z_,.05*math.sin(u*2)*(1-s),.10-.10*z_), (-1.35-.75*s*(1-z_)+.7*z_,-1.35-.75*s*(1-z_)+.7*z_), z=.95, kz=-.12*s*(1-z_)); yuz(DNZ, 'saskin' if 1.05 < u < 2.4 else ('kapali' if kr or 3.7 < u < 3.95 else ('mutlu' if u < .8 else 'acik')), 'gul' if u < 1.0 else ('o' if u < 2.4 else 'uz'), 'kas_uz' if u > 2.4 else None); tt(ANN, 2.15, -2.0, (.18,-.04,-.20-.14*z_), (-.9-.5*s*(1-z_),-.7-.7*s*(1-z_)), rz=-.1); yuz(ANN, 'saskin' if 1.05 < u < 2.2 else ('kapali' if kp else 'acik'), 'gul' if u < 1.0 else ('o' if u < 2.2 else 'duz'), 'kas_uz' if u > 2.2 else None)
        else:
            m = .4 < u < 2.35; s = ys((u-1.55)/.4); gorunur(KLM, u > 1.45); tt(DNZ, -.55, -3.0, (.30-.22*s,.16*(1-s)*math.sin(min(u,1)*PI/2),.22*(1-s)), (-1.0,-1.05-1.15*s), z=.95, kz=.12*s); yuz(DNZ, 'kapali' if kr else 'acik', ('konus' if kon else 'duz') if m else ('duz' if u < .4 else 'gul'), 'kas_uz' if u < .4 else None); h = el_yer(DNZ, 1); KLM.location = h+Vector((0,-.18,-.15)); KLM.rotation_euler = (-.25,.2,0); KLM.scale = (.85,)*3
            tt(ANN, 2.15, -2.0, (.16,-.05,-.32), (-.7,-.5), rz=-.1); yuz(ANN, 'kapali' if kp else 'acik', 'o' if .5 < u < 1.5 else 'gul')
    elif ad == 'yeniden':
        masa_isik(); goster(ODA, MSA, KG2, EL, BOY); BOY.location = (0,-6.4,M0); KG2.location = (0,-6.4,2.5); nk.energy = 120; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (-2.5,-8,6.5); p = cl((u-.1)/1.55); e = .30-.27*p; KGE2.default_value = e if p < 1 else -1; lx = .36*math.sin(u*13); g = ys((u-1.7)/.3); EL.location = (lx*3.3*(1-g)+.32+g*.9, -6.4+(e-.5)*4.03-.3-g*.7, 2.95+.03*abs(math.sin(u*22)))
    elif ad == 'ayakta':
        masa_isik(); goster(ODA, MSA, DNZ[0], ANN[0], *YLD); r = ys(u/.75); w_ = .07*math.sin((u-.7)*11)*math.exp(-(u-.7)*2.6)*(u > .7); din((1.9-1.65*r,-6.35,M0), (0,w_,-.35*(1-r)), S, True); s = ys((u-1.35)/.3); yildizlar((u-1.3)/1.2, (.25,-5.7,3.9), 1.1, 2.4)
        tt(DNZ, -1.15, -3.0, (.22-.14*s,.06*math.sin(u*5)*s,.22), (-1.1-1.15*s,-1.1-1.15*s), z=.95+.14*abs(math.sin(u*9))*s, kz=-.16*s); yuz(DNZ, 'mutlu' if u > 1.35 else 'saskin', 'gul' if u > 1.35 else 'o'); tt(ANN, 2.0, -2.0, (.16,.04*math.sin(u*4)*s,-.24), (-.9-.4*s,-.9-.4*s), rz=-.1); yuz(ANN, 'mutlu' if u > 1.4 else ('kapali' if kp else 'acik'), 'gul')
    elif ad == 'kaldir':
        mod('gunduz'); goster(ODA, DNZ[0], ANN[0], *YLD); e = geri(cl(u/.5)); z_ = .16*abs(math.sin(u*6.5)); tt(DNZ, -.75, -2.3, (-.10*e,.10*e,.06*math.sin(u*3)), (-.5-.5*e,-1.0-1.75*e), z=.1+z_, kz=.30*e); h = el_yer(DNZ, 1); din(h+Vector((.02,-.05,.12)), (0,.10*math.sin(u*5),.05), S*.86, True); yuz(DNZ, 'mutlu', 'gul'); yildizlar((u-.25)/1.8, (h.x,-1.9,h.z+1.0), 1.0, 3.0)
        a = .5+.5*math.sin(u*11); tt(ANN, 2.4, -.2, (.10,.05*math.sin(u*4),-.34), (-1.35,-1.35), rz=-.18); ANN[2][-1].rotation_euler = (-1.35,0,.25+.30*a); ANN[2][1].rotation_euler = (-1.35,0,-.25-.30*a); yuz(ANN, 'mutlu', 'gul')
    else:                                                     # sor: aynı vitrin, başka soru
        mod('gunduz'); goster(VIT, SKK, DNZ[0], ANN[0], DIN, *OYN); gorunur(ORD, False); gorunur(AYI, False); urunler(t); gorunur(KUP, False); serbest(RBT, (-3.15,CY-1.7,1.72), (0,0,.3), .60); d = ys((u-2.55)/.5); m = 3.45 < u < 4.95; s = ys((u-4.9)/.35)
        tt(DNZ, -.35, -2.25, (.04-.06*d,.05*math.sin(u*2),-.28*(1-d)*ys(u/.6)+.55*d), (-1.52,-1.75+.45*d), z=.10*abs(math.sin(u*7))*(s > 0), kz=.05, rz=.18*d); yuz(DNZ, 'mutlu' if u > 4.95 else ('kapali' if kr else 'acik'), ('konus' if kon else 'gul') if m else ('duz' if u < 2.5 else 'gul')); DNZ[2][-1].rotation_euler.z = -.22; h = el_yer(DNZ, -1); din(h+Vector((-.05,-.10,-.10)), (0,0,.1+.18*d), S*.80, True)
        tt(ANN, 1.95, -.65, (.12+.05*d,.06*d,-.36), (-.45-.95*s,-.45-.95*s), rz=-.15); yuz(ANN, 'saskin' if 4.0 < u < 4.95 else ('mutlu' if u >= 4.95 else ('kapali' if kp else 'acik')), 'o' if 4.0 < u < 4.95 else 'gul')
    kes('din', bas); hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera((hx,hy,hz_), H, az, el_, fs, f)
if __name__ == '__main__': uret(durum, N)
