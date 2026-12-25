"""Pati'nin Tekerlekleri: Mert, arka ayakları tutmayan köpeğe babasıyla tekerlekli yürüteç basar (Blender/Cycles).
Kullanım: python pati.py <doku_klasörü> <kare_klasörü> [kare,kare,...]      RD_OLCEK: deneme için render yüzdesi.
Doku klasörü: outfit800.ttf, pati.png (marka/cizim-pati.png).
"""
from karakter import *
OUT = sys.argv[2]; FPS = 24; PI = math.pi
T = dict(bul=0, soz=5.0, olc=10.2, ciz=12.5, baski=14.8, dev=22.2, ayar=26.6, adim=31.0, kos=35.2, iz=40.2, saril=45.4, son=48.2)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]; random.seed(8)
MERT = insan('mert', .82, '#E8A92B', '#2F6FB5', '#5A3423', 'kerem'); BABA = insan('baba', 1.12, '#3F7F6A', '#F1E3CB', '#3A251A', 'genc', TEN2)

# ---------- kışlıklar (yalnız dışarıda)
def bere(P, ad, renk, r=1.9):
    M = mat(ad+'m', renk, 0, .9); bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=48, ring_count=30); o = bpy.context.object; bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < .7+.3*v.co.y*-1/r], context='VERTS'); bm.to_mesh(o.data); bm.free(); o.data.materials.append(M); o.data.shade_smooth()
    pts = [(1.02*math.sqrt(max(0, r*r-.6))*math.cos(a), 1.02*math.sqrt(max(0, r*r-.6))*math.sin(a), .72-.3*math.sin(a)) for a in np.linspace(0, 2*PI, 49)]
    A = bos(ad, P[1]); birles([o, boru(mat(ad+'b', '#FFF3DF', 0, .95), pts, .2, kapak=False), kure(BEYAZ, .42, (0,.1,r+.2), seg=20)], ad+'_g', A); return A
def atki(P, ad, renk):
    M = mat(ad+'m', renk, 0, .95); A = bos(ad, P[0]); birles([tor(M, .82, .3, (0,-.05,4.12), (.06,0,0)), kutu(M, (.55,.24,1.5), (.5,-1.3,3.2), (-.28,0,-.1), bev=.1)], ad+'_g', A); return A
KIS = [bere(MERT, 'bere', '#E5484D'), atki(MERT, 'atki', '#E5484D'), atki(BABA, 'atki2', '#F26B2A'), bere(BABA, 'bere2', '#2F4F7A')]

# ---------- PATİ (önü -y; kök yerde, gövde ekseni omuzda)
KH, KR, BEJ = mat('tuy', '#D0924F', 0, .85), mat('tuy2', '#6E4325', 0, .85), mat('tuy3', '#FFF1DC', 0, .85); DIL = mat('dil', '#F0788A', 0, .5)
PT = bos('pati'); GV_ = bos('pati_gov', PT, (0,-.95,1.55)); OY_ = 1.95
birles([kure(KH, .92, (0,0,.12), (1,1.05,1.02)), koni(KH, .9, .78, 1.9, (0,.95,.08), (-PI/2,0,0)), kure(KH, .8, (0,1.85,.05)), kure(BEJ, .74, (0,-.33,-.02), (.92,.95,1.0)), kure(BEJ, .66, (0,.9,-.2), (.95,1.7,.98)), kure(KR, .5, (.42,1.1,.45), (.9,1.3,.75)), kure(KH, .66, (0,-.3,.75), (1,1,1.1))], 'pati_g', GV_)
def bacak(ad, y, z, on):
    r = {}
    for s in (-1, 1):
        A = bos(f'{ad}{s}', GV_, (s*.48,y,z)); g = [boru(KH, [(0,0,0),(0,-.02,-.6),(0,-.04,-.98)], .29), kure(BEJ, .36, (0,-.13,-1.03-(.1 if not on else 0)), (1,1.25,.75), seg=24)]
        if not on: g += [kure(KH, .5, (s*.04,0,-.05), (.75,1.1,1.05), seg=24), boru(KH, [(0,0,-.9),(0,-.04,-1.06)], .27)]
        for q in (-1, 0, 1): g.append(kure(KR, .055, (q*.13,-.56,-1.06-(.1 if not on else 0)), (.6,.6,1.2), seg=10))
        birles(g, f'{ad}{s}_g', A); r[s] = A
    return r
ON, ARK = bacak('p_on', -.08, -.25, True), bacak('p_ark', OY_, -.15, False)
KYR = bos('p_kuyruk', GV_, (0,2.5,.35)); birles([boru(KH, [(0,-.1,-.05),(0,.28,.28),(0,.4,.72),(0,.32,1.05)], .17), kure(BEJ, .21, (0,.29,1.12), (1,1,1.35), seg=18)], 'p_kuyruk_g', KYR)
BS = bos('p_bas', GV_, (0,-.5,.95))
birles([kure(KH, 1.05, (0,-.25,.55), (1.04,.96,.96), seg=56), kure(BEJ, .56, (0,-1.08,.24), (1.1,.92,.76)), kure(BEJ, .4, (0,-1.02,.95), (.42,.5,1.15), seg=24), kure(KR, .4, (.44,-.96,.74), (1,.55,1.12), seg=24), kure(SIYAH, .2, (0,-1.58,.48), (1.3,.8,.92), seg=24)]
       + [kure(PEMBE, .2, (s*.74,-1.0,.24), (1,.4,.7), (0,0,s*.6), seg=16) for s in (-1, 1)], 'p_bas_g', BS)
KUL = {}
for s in (-1, 1): KUL[s] = birles([kure(KR, .5, (s*.2,-.02,-.52), (.45,.78,1.3), (0,-s*.22,0), seg=28)], f'p_kulak{s}', BS, (s*.84,-.12,1.12))
PY = {}
PY['acik'] = birles([kure(SIYAH, .18, (s*.42,-1.19,.7), (1,.55,1.2), seg=20) for s in (-1, 1)] + [kure(BEYAZ, .062, (s*.42+.06,-1.29,.79), seg=10) for s in (-1, 1)], 'p_acik', BS)
PY['mutlu'] = birles([boru(SIYAH, [(s*.42-.2+.05*i, -1.24-.03*math.sin(PI*i/8), .62+.17*math.sin(PI*i/8)) for i in range(9)], .042) for s in (-1, 1)], 'p_mutlu', BS)
PY['kapali'] = birles([boru(SIYAH, [(s*.42-.19+.0475*i, -1.24-.03*math.sin(PI*i/8), .72-.1*math.sin(PI*i/8)) for i in range(9)], .036) for s in (-1, 1)], 'p_kapali', BS)
PY['agiz'] = birles([boru(SIYAH, [(s*(.02+.3*k/8), -1.58+.17*(k/8)**2, .16-.1*math.sin(PI*k/8)) for k in range(9)], .028) for s in (-1, 1)] + [boru(SIYAH, [(0,-1.6,.36),(0,-1.6,.16)], .026)], 'p_agiz', BS)
PY['dil'] = birles([kure(AGIZ, .24, (0,-1.44,.05), (1.05,.5,.72), seg=20), kure(DIL, .19, (0,-1.56,-.06), (.9,.42,1.25), seg=20)], 'p_dil', BS)
PY['uz'] = birles([boru(KR, [(s*.24,-1.2,1.1),(s*.44,-1.19,1.02),(s*.62,-1.1,.88)], .055) for s in (-1, 1)], 'p_uz', BS)
TAS = bos('tasma', GV_, (0,-.36,.62)); TAS.rotation_euler.x = .55; birles([tor(TUR, .74, .13, (0,0,0)), koni(ALTIN, .27, .27, .1, (0,-1.02,-.3), (PI/2-.75,0,0), 28), kure(TUR, .1, (0,-1.05,-.33), (1.2,1,1), seg=12)], 'tasma_g', TAS)
KB_ = bos('p_kar', BS); birles([kure(BEYAZ, .42, (0,-.2,1.5), (1.3,1.2,.42), seg=24), kure(BEYAZ, .2, (-.35,-.5,1.42), (1.2,1,.5), seg=16)], 'p_kar_g', KB_)     # başındaki kar

# ---------- YÜRÜTEÇ: ayarlanabilir tekerlek açıklığı
RT = .78; LAS = mat('lastik', '#26262B', 0, .75)
def teker(ad, ata, grup=None, sfx=''):
    A = bos(ad, ata); T1 = baski('tk'+ad, '#21A891', grup, .35, lh=.09); g = [tor(LAS if not grup else T1, .64, .14, (0,0,0), (0,PI/2,0), 56), tor(T1, .5, .07, (0,0,0), (0,PI/2,0), 48), koni(T1, .17, .17, .3, (0,0,0), (0,PI/2,0), 28), koni(TUR, .08, .08, .36, (0,0,0), (0,PI/2,0), 20)]
    for k in range(5): a = k*2*PI/5; g.append(boru(T1, [(0,.12*math.cos(a),.12*math.sin(a)),(0,.52*math.cos(a),.52*math.sin(a))], .065, 8))
    birles(g, ad+'_g', A); return A
def arac(ad, ata, kemer=True):
    A = bos(ad, ata); F = baski(ad+'f', '#F26B2A', None, .34, lh=.09); K = mat(ad+'k', '#2F6FB5', 0, .9); ark = [(1.0*math.cos(a), 2.15+.62*math.sin(a), .0) for a in np.linspace(0, PI, 17)]
    g = [boru(F, [(1.0,-.15,0)]+ark+[(-1.0,-.15,0)], .11)] + [kure(F, .2, (s*1.0,OY_-.05,0), seg=20) for s in (-1, 1)] + [kutu(F, (.2,.5,.34), (s*1.0,.35,0), bev=.06) for s in (-1, 1)]
    if kemer: g += [tor(K, .95, .075, (0,.35,.06), DIK), boru(K, [(.94*math.cos(a), OY_-.35, .8*math.sin(a)-.05) for a in np.linspace(PI, 2*PI, 21)], .14)]
    birles(g, ad+'_g', A); D = {s: birles([koni(F, .1, .1, 1, (0,0,.5), v=20)], f'{ad}_d{s}', A) for s in (-1, 1)}; Tk = {s: teker(f'{ad}_t{s}', A) for s in (-1, 1)}
    def ayar(w, don=0.):
        for s in (-1, 1):
            a = Vector((s*1.0,OY_-.05,0)); b = Vector((s*(w-.14),OY_-.05,RT-1.55)); v = b-a; D[s].location = a; D[s].rotation_euler = v.to_track_quat('Z','Y').to_euler(); D[s].scale = (1,1,v.length); Tk[s].location = (s*w,OY_-.05,RT-1.55); Tk[s].rotation_euler.x = don
    ayar(1.65); return A, ayar
YUR, YAYAR = arac('yurutec', GV_); MAC, MAYAR = arac('masa_yurutec', None)
def pati(x, y, rz, s=.72, z=0., egim=0., on=(0,0), ark=(0,0), arkz=0., bas=(0,0,0), goz='acik', dil=False, uz=False, kuyruk=0., kulak=0., roll=0., tasma=True, yurutec=False, w=1.65, don=0., kar=False):
    PT.scale = (s,)*3; R = Matrix.Rotation(rz, 3, 'Z') @ Matrix.Rotation(roll, 3, 'Y'); p = Vector((math.copysign(w, roll),0,0)) if roll else Vector(); PT.location = Vector((x,y,z)) + (Matrix.Rotation(rz, 3, 'Z') @ p - R @ p)*s; PT.rotation_euler = R.to_euler()
    GV_.rotation_euler = (egim,0,0)
    for q, k in enumerate((-1, 1)): ON[k].rotation_euler = (on[q]-egim,0,0); ARK[k].rotation_euler = (ark[q],0,k*arkz); KUL[k].rotation_euler = (0,-k*kulak,0)
    BS.rotation_euler = (bas[0]-egim,bas[1],bas[2]); KYR.rotation_euler = (0,kuyruk,0); gorunur(TAS, tasma); gorunur(YUR, yurutec); gorunur(KB_, kar); YAYAR(w, don)
    for k, o in PY.items(): o.hide_render = k not in (goz, 'dil' if dil else 'x', 'agiz', 'uz' if uz else 'x')
OTUR = dict(egim=-.44, ark=(-1.05,-1.05), arkz=.38)          # arka ayaklar yerde
ASK = dict(ark=(.95,.95))                                    # arka ayaklar askıda

# ---------- ortak
CER = mat('cerceve', '#F1ECE0', 0, .5); AH = ahsap('ahsap', '#7A4A2C', '#B07C50'); ZEM = ahsap('zemin', '#A9754A', '#C99763'); YD = 5.2
KRM = mat('kar', '#F4F7FC', 0, .85); nt = KRM.node_tree; no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = .9; no.inputs['Detail'].default_value = 6; bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .35; bu.inputs['Distance'].default_value = .25
tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], no.inputs['Vector']); nt.links.new(no.outputs[0], bu.inputs['Height']); nt.links.new(bu.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal'])
def gok_mat(ad, alt, ust, guc, z0, z1):
    m = mat(ad, '#000000', 0, .9); nt = m.node_tree; ge = nt.nodes.new('ShaderNodeNewGeometry'); s = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = z0; mr.inputs['From Max'].default_value = z1
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; p = nt.nodes['Principled BSDF']; mx.inputs[6].default_value = srgb(alt); mx.inputs[7].default_value = srgb(ust); p.inputs['Emission Strength'].default_value = guc
    for a, b in ((ge.outputs['Position'], s.inputs[0]), (s.outputs[2], mr.inputs['Value']), (mr.outputs[0], mx.inputs[0]), (mx.outputs[2], p.inputs['Emission Color'])): nt.links.new(a, b)
    return m, mx.inputs[6], mx.inputs[7], p.inputs['Emission Strength']
def duzlem(m, w, h, loc, ata=None, rot=DIK):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0,0,0), rotation=rot); bpy.context.object.scale = (w,h,1); o = son(m, False); o.location = loc; o.parent = ata; return o
def isik_bul(ad, renk, guc): return mat(ad, renk, 0, .8, em=renk, guc=guc)
rr = random.Random(5)
# ---------- SOKAK (karlı akşam)
SOK = bos('sokak'); kutu(KRM, (140,60,1), (0,8,-.5), bev=.05).parent = SOK; kutu(mat('yol', '#C3CBDD', 0, .7), (140,7,.1), (0,9.5,.03), bev=.03).parent = SOK; duzlem(gok_mat('aksam', '#D98F86', '#2B3766', .7, 3, 26)[0], 170, 60, (0,38,20), SOK)
bn, x = [], -34; IL = isik_bul('isikli', '#FFC877', 1.9); SN = mat('sonuk', '#2A3354', 0, .5)
while x < 36:
    w = rr.uniform(6,9); h = rr.uniform(9,18); bn += [kutu(mat('bina', rr.choice(['#5A5288','#6E4F74','#456088','#7A4F68']), 0, .9), (w,5,h), (x+w/2,22,h/2), bev=.15), kutu(KRM, (w+.5,5.4,.8), (x+w/2,22,h+.25), bev=.3)]
    for i in range(int(w//2)):
        for j in range(int(h//2.8)): bn += [kutu(IL if rr.random() < .5 else SN, (1.0,.1,1.4), (x+1.3+i*2,19.45,1.9+j*2.8), bev=0), kutu(KRM, (1.25,.4,.16), (x+1.3+i*2,19.35,1.15+j*2.8), bev=.06)]
    x += w+.3
birles(bn, 'binalar', SOK)
birles([koni(KOYU, .13, .16, 9.6, (3.3,2.6,4.8)), koni(KOYU, .4, .3, .5, (3.3,2.6,.25)), boru(KOYU, [(3.3,2.6,9.5),(3.0,2.5,10.1),(2.2,2.3,10.2)], .11), koni(KOYU, .75, .3, .5, (2.2,2.3,9.95)), kure(isik_bul('lamba', '#FFD79A', 7), .42, (2.2,2.3,9.62), seg=20), kure(KRM, .7, (2.2,2.3,10.25), (1,1,.35), seg=20)]
       + [kure(KRM, r, (x,y,0), (1.4,1,.5), seg=28) for x, y, r in ((-4.6,3.5,1.7),(-6.5,4.5,2.3),(5.6,4.2,1.9),(7.5,3.6,1.4),(3.3,2.6,.9))], 'lamba_g', SOK)
KTN = mat('karton', '#B98A58', 0, .95); birles([kutu(KTN, (2.9,.14,1.5), (-.2,1.55,.75), bev=.03), kutu(KTN, (.14,2.2,1.5), (-1.62,.5,.75), bev=.03), kutu(KTN, (.14,2.2,1.5), (1.24,.5,.75), bev=.03), kutu(KTN, (1.2,2.1,.1), (-2.1,.5,1.62), (0,.5,0), bev=.02), kutu(KRM, (2.9,.5,.2), (-.2,1.6,1.58), bev=.09)], 'koli', SOK)
# ---------- PARK (karlı, altın ışık)
PRK = bos('park'); kutu(KRM, (260,120,1), (0,30,-.5), bev=.05).parent = PRK; duzlem(gok_mat('gunduz', '#FFE3B4', '#8FC1EA', 1.25, 2, 30)[0], 300, 80, (0,75,28), PRK)
birles([kure(KRM, 1, (x,y,-1.5), (rx,9,h), seg=48) for x, y, rx, h in ((-60,55,30,9),(-22,60,26,12),(20,58,30,9.5),(58,56,28,12),(-40,40,18,4.5),(5,42,20,4),(44,40,20,5))], 'tepeler', PRK)
CAM = [mat(f'cam{q}', c, 0, .9) for q, c in enumerate(('#2F6B52','#3D7D5C'))]
def cam_agaci(q):
    g = [koni(AH, .3, .22, 1.6, (0,0,.8), v=14)]
    for k in range(4): r = 2.0-.42*k; z = 1.9+1.25*k; g += [koni(CAM[q], r, .12, 1.9, (0,0,z), v=28), koni(KRM, r*.72, .1, 1.35, (0,0,z+.36), v=28)]
    return birles(g, f'cam{q}')
C_ = [cam_agaci(0), cam_agaci(1)]
for k in range(64):
    o = bpy.data.objects.new('agac', C_[k%2].data); sc.collection.objects.link(o); o.parent = PRK; y = rr.uniform(9,16) if k < 26 else rr.uniform(22,44); o.location = (-62+124*((k%26)/26 if k < 26 else (k-26)/38)+rr.uniform(-1.6,1.6),y,-.05); s = rr.uniform(.8,1.45); o.scale = (s,)*3; o.rotation_euler.z = rr.uniform(0,6)
for o in C_: o.location = (0,-300,0)
cit = []
for k in range(56): cit.append(kutu(CER, (.42,.16,1.7), (-56+2*k,6.4,.85), bev=.06)); cit.append(kure(KRM, .26, (-56+2*k,6.4,1.74), (1,.7,.5), seg=12))
birles(cit+[kutu(CER, (114,.1,.2), (0,6.5,z), bev=.03) for z in (.55,1.2)], 'cit', PRK)
# izler
IZM = mat('iz', '#A9BDDD', 0, .95); IZ = bos('izler'); IZL = bos('teker_izi', IZ); IZP = []
def pati_izi(): return birles([kure(IZM, .15, (0,0,0), (1.15,.95,.10), seg=16)] + [kure(IZM, .07, (.13*q,.19-.05*abs(q)*.8,0), (.9,1.15,.16), seg=12) for q in (-1.25,-.42,.42,1.25)])
_iz = pati_izi().data
for k in range(60): o = bpy.data.objects.new('piz', _iz); sc.collection.objects.link(o); o.parent = IZ; IZP.append(o)
bpy.data.objects.remove([o for o in sc.objects if o.data == _iz and not o.name.startswith('piz')][0])
TIZ = [kutu(IZM, (.17,1,.03), (0,.5,0), bev=0) for _ in range(2)]
for o in TIZ: o.parent = IZ
def izler(u0, u1, yon_, kon, s=.72, w=1.65):                       # kon(d): yol boyunca d mesafesindeki nokta; yon_: ilerleme açısı
    R = Matrix.Rotation(yon_, 3, 'Z'); ad = .62
    for k, o in enumerate(IZP):
        d = u0+k*ad; o.hide_render = d > u1; o.location = Vector(kon)+R @ Vector(((-1 if k%2 else 1)*.48*s, d, .012)); o.rotation_euler = (0,0,yon_)
    for s_, o in zip((-1,1), TIZ): L = max(.01, u1-u0-1.9*s); o.location = Vector(kon)+R @ Vector((s_*w*s, u0, .004)); o.rotation_euler = (0,0,yon_); o.scale = (1,L,1)
# ---------- EV
EV = bos('ev'); SAL = bos('salon', EV); DUV = mat('duvar', '#E7CDB4', 0, .9); LAMB = mat('lambri', '#C98F6B', 0, .7)
kutu(ZEM, (70,50,1), (0,-10,-.5), bev=.1).parent = EV; kutu(DUV, (70,.5,40), (0,YD+.3,18), bev=0).parent = EV; birles([kutu(LAMB, (70,.3,3.0), (0,YD-.02,1.5), bev=.05), kutu(CER, (70,.5,.3), (0,YD-.12,3.1), bev=.08)], 'lambri', EV)
GOK, GALT, GUST, GGUC = gok_mat('gok', '#FFFFFF', '#A9D2F2', 1, 7, 15)
def pencere(ata, cx, cz, w, h, gok, y):
    birles([kutu(CER, (w+1,.8,.6), (cx,y,cz-h/2-.2)), kutu(CER, (w+1,.8,.6), (cx,y,cz+h/2+.2)), kutu(CER, (.6,.7,h+.3), (cx-w/2-.2,y,cz)), kutu(CER, (.6,.7,h+.3), (cx+w/2+.2,y,cz)), kutu(CER, (.26,.5,h), (cx,y,cz), bev=.05), kutu(CER, (w,.42,.24), (cx,y,cz+.6), bev=.05), kutu(CER, (w+2,1.5,.35), (cx,y-.4,cz-h/2-.65)), kutu(KRM, (w,.4,.4), (cx,y-.05,cz-h/2+.2), bev=.18)], 'pencere', ata)
    duzlem(gok, w, h, (cx,y-.02,cz), ata)
pencere(EV, -4.6, 10.6, 5, 5.8, GOK, YD-.1)
KLT = mat('koltuk', '#5C8F8A', 0, .95); HAL_ = mat('hali', '#C7514F', 0, .98); HAL2 = mat('hali2', '#FFF1DC', 0, .98)
birles([kutu(KLT, (7.5,3.0,1.7), (4.2,3.4,1.2), bev=.4), kutu(KLT, (7.5,1.1,4.0), (4.2,4.5,2.6), bev=.45), kutu(KLT, (1.2,3.2,2.7), (.6,3.4,1.6), bev=.4), kutu(mat('ysk','#F2B544',0,.95), (2.0,.8,1.9), (2.6,3.4,3.0), (-.25,.2,0), bev=.35)], 'koltuk_g', SAL)
birles([koni(HAL_, 5.6, 5.6, .1, (0,-1.2,.05), v=80), tor(HAL2, 5.0, .07, (0,-1.2,.09), seg=80), tor(HAL2, 4.5, .05, (0,-1.2,.09), seg=80)], 'hali_g', SAL)
for q, (x, z, c) in enumerate(((2.0,10.6,'#F2A79B'),(4.6,11.6,'#8FCBB8'),(4.3,8.9,'#F7CF7A'))): kutu(CER, (2.0,.2,2.2), (x,YD-.05,z), bev=.08).parent = EV; kure(mat(f'tb{q}', c, 0, .8), .62, (x,YD-.2,z), (1,.08,1), seg=24).parent = EV
AMP = ['#FFC76B','#FF9A5A','#FFE2A8']; pts = [(-13+26*i/64, YD-.35, 15.6-1.3*(1-(2*((i/64*4)%1)-1)**2)) for i in range(65)]; boru(KOYU, pts, .04, kapak=False).parent = EV
for i in range(16): p = pts[i*4+2]; kure(isik_bul(f'am{i}', AMP[i%3], 4), .15, (p[0],p[1]-.1,p[2]-.22), seg=14).parent = EV
MSA = bos('masa_o', EV); birles([kutu(AH, (14,5.8,.35), (0,-6.5,2.3), bev=.1)] + [koni(AH, .2, .26, 2.2, (sx*6.2,-6.5+sy*2.2,1.1)) for sx in (-1,1) for sy in (-1,1)], 'masa', MSA)
# mezura
MZ = bos('mezura'); SR_ = mat('sari', '#FFD23F', 0, .6); MZS = kutu(SR_, (1,.34,.05), (.5,0,0), bev=.01); MZS.parent = MZ; MZT = [kutu(KOYU, (.035,.17 if k%5 else .3,.02), (0,-.05,.03), bev=0) for k in range(24)]
for o in MZT: o.parent = MZ
# kâğıt ve çizim
DEF = bos('kagit_o', None, (0,-6.4,2.5)); PW, PH = 3.3, 4.03; kutu(mat('kgt', '#FBF7EC', 0, .9), (PW+.1,PH+.1,.05), (0,0,0), bev=.01).parent = DEF
def cizim_mat():
    m = resim_mat('ciz', os.path.join(DOK, 'pati.png'), .9); nt = m.node_tree; L = nt.links; nn = nt.nodes.new; p = nt.nodes['Principled BSDF']; t = [n for n in nt.nodes if n.type == 'TEX_IMAGE'][0]
    uv = nn('ShaderNodeTexCoord'); s = nn('ShaderNodeSeparateXYZ'); L.new(uv.outputs['UV'], s.inputs[0]); si = nn('ShaderNodeMath'); si.operation = 'SINE'; mu = nn('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 21; L.new(s.outputs[0], mu.inputs[0]); L.new(mu.outputs[0], si.inputs[0])
    ma = nn('ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = .022; L.new(si.outputs[0], ma.inputs[0]); L.new(s.outputs[1], ma.inputs[2])
    gt = nn('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; L.new(ma.outputs[0], gt.inputs[0]); mx = nn('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = srgb('#FBF7EC'); L.new(gt.outputs[0], mx.inputs[0]); L.new(t.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], p.inputs['Base Color']); return m, gt.inputs[1]
CZM, CZE = cizim_mat(); bpy.ops.mesh.primitive_plane_add(size=1); bpy.context.object.scale = (PW,PH,1); SYF = son(CZM, False); SYF.parent = DEF; SYF.location = (0,0,.032)
def kol_on(ad, kumas, ten, uclar, kalem=False, r=.33):       # el (0,0,0) çevresinde, kadraja giren kol
    A = bos(ad); g = [kure(ten, .4, (0,0,0), (1.05,1,.85), seg=28), boru(kumas, uclar, r), tor(kumas, r*.95, .1, tuple(Vector(uclar[0])*.92), tuple((Vector(uclar[1])-Vector(uclar[0])).to_track_quat('Z','Y').to_euler()), 28)]
    for q in range(3): g.append(kure(ten, .15, (-.28+.12*q,.3,-.05-.05*q), (1,1.2,1), seg=14))
    if kalem: u = Vector((.42,-.5,1)).normalized(); b = Vector((-.32,.4,-.42)); g += [boru(TUR, [tuple(b+u*.3),tuple(b+u*1.75)], .11), koni(TEN, .02, .11, .3, tuple(b+u*.15), tuple(u.to_track_quat('Z','Y').to_euler()), 16)]
    birles(g, ad+'_g', A); return A
KM, KBB = bpy.data.materials['mertk'], bpy.data.materials['babak']; TNB = bpy.data.materials['ten2']
EK = kol_on('el_ciz', KM, TEN, [(.25,-.35,.12),(1.1,-1.7,.75),(1.9,-3.6,1.6)], True)
EL = {-1: kol_on('el_sol', KM, TEN, [(-.38,-.1,.1),(-1.4,-.9,.5),(-3.6,-2.6,1.2)]), 1: kol_on('el_sag', KBB, TNB, [(.38,-.1,.1),(1.5,-.8,.6),(4.0,-2.4,1.6)], r=.38)}
# baskı parçaları: iki tekerlek yatık, kavis ayakta
BP = bos('basilan'); BF = baski('bpf', '#F26B2A', 'bas', .32, lh=.13)
birles([boru(BF, [(-2.1,1.0,.16),(-2.1,1.0,2.0)]+[(-2.1*math.cos(a),1.0,2.0+1.9*math.sin(a)) for a in np.linspace(0,PI,19)][1:-1]+[(2.1,1.0,2.0),(2.1,1.0,.16)], .3), kutu(BF, (1.1,1.0,.3), (-2.1,1.0,.15), bev=.08), kutu(BF, (1.1,1.0,.3), (2.1,1.0,.15), bev=.08), boru(BF, [(-2.0,1.0,1.5),(2.0,1.0,1.5)], .2)], 'bp_f', BP)
for s in (-1, 1): a = teker(f'bt{s}', BP, 'bas'); a.rotation_euler = (0,PI/2,0); a.location = (s*1.45,-1.2,.3); a.scale = (1.9,)*3
# kar taneleri tek ağda; tozan kar
NF = 420; _o = np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)], float); _f = [(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]; rg = np.random.default_rng(4)
fm = bpy.data.meshes.new('tane'); fm.from_pydata([(0,0,0)]*6*NF, [], [tuple(6*i+q for q in f) for i in range(NF) for f in _f]); fm.materials.append(mat('tanem', '#FFFFFF', 0, .9, em='#FFFFFF', guc=.5)); TANE = bpy.data.objects.new('tane', fm); sc.collection.objects.link(TANE)
FP = rg.uniform((-9,-9,0),(9,14,13),(NF,3)); FV = rg.uniform(.7,1.5,NF); FZ = rg.uniform(0,6,NF); FR = rg.uniform(.022,.055,NF); TZ = rg.uniform(0,1,(70,4))
KAR_ = []
def taneler(t, mer, toz=None): KAR_[:] = [t, mer, toz]
def tane_ciz(t, mer, toz=None):
    z = (FP[:,2]-t*FV) % 13; x = (FP[:,0]+.5*np.sin(t*.8+FZ)-mer[0]+9) % 18-9+mer[0]; P = np.column_stack([x, FP[:,1]+mer[1]+.3*np.cos(t*.7+FZ), z]); r = FR.copy()
    if toz:                                          # (konumlar, yön): patilerden savrulan kar
        for k in range(70):
            a = (t*1.9+TZ[k,0]) % 1; b = toz[k % len(toz)]; P[k] = (b[0]-a*(1.2+1.3*TZ[k,1]), b[1]+(TZ[k,2]-.5)*.9*a, .05+max(0, (1.0+1.2*TZ[k,3])*a-2.2*a*a)); r[k] = .075*(1-a)*(.5+TZ[k,1])
    d_ = np.linalg.norm(P-np.array(cam.location), axis=1); r = np.where(d_ < 4.5, 0, np.minimum(r, .0045*d_)) if not toz else np.where(d_ < 4.5, 0, r)
    fm.vertices.foreach_set('co', (P[:,None,:]+_o[None]*r.reshape(-1,1,1)).reshape(-1).astype(np.float32)); fm.update()
ZM = isik_bul('zerre', '#FFDFA0', 1.4)

# ---------- ışık
IS = dict(ana=alan('ana', (-13,-15,16), (0,-2,3), 9, 12), dolgu=alan('dolgu', (13,-20,9), (0,-2,4), 18, 18), arka=alan('arka', (8,3.5,15), (0,-4,3), 5, 6)); IS0 = {k: bpy.data.objects[k].location.copy() for k in IS}
nk = bpy.data.lights.new('nokta', 'POINT'); nk.shadow_soft_size = .8; NOK = bpy.data.objects.new('nokta', nk); sc.collection.objects.link(NOK)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']
MOD = {'aksam': dict(ana=(1500,'#A9B4E6'), dolgu=(1300,'#D0B4C8'), arka=(1900,'#FFB88C'), bg=(.45,'#7480B8'), gok=('#2C437A','#14224A',.8)),
 'yuva': dict(ana=(2500,'#FFCB98'), dolgu=(1100,'#D9B9C0'), arka=(1900,'#FFB98A'), bg=(.38,'#8F84A8'), gok=('#3D5A9A','#182A58',.9)),
 'gece': dict(ana=(1600,'#A8B0DE'), dolgu=(1300,'#C4AFC8'), arka=(2100,'#8FA4E6'), bg=(.36,'#6C76A8'), gok=('#2C437A','#14224A',.8)),
 'sabah': dict(ana=(4300,'#FFE2BC'), dolgu=(1700,'#FFF0E0'), arka=(2400,'#FFDDAC'), bg=(.58,'#E8E0DA'), gok=('#FFF0D2','#A9D2F2',1.35)),
 'altin': dict(ana=(3900,'#FFD8A4'), dolgu=(900,'#DCE6FF'), arka=(3300,'#FFC98C'), bg=(.62,'#B9CCEE'), gok=('#FFE3AE','#BFDDF2',1.6))}
def mod(a, mer=(0,0)):
    A = MOD[a]
    for k in IS: IS[k].energy = A[k][0]; IS[k].color = srgb(A[k][1])[:3]; bpy.data.objects[k].location = IS0[k]+Vector((*mer,0))
    BG.inputs[1].default_value = A['bg'][0]; BG.inputs[0].default_value = srgb(A['bg'][1]); GALT.default_value = srgb(A['gok'][0]); GUST.default_value = srgb(A['gok'][1]); GGUC.default_value = A['gok'][2]
# ---------- kamera
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam
cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.lens = 50; cd.clip_end = 500; cd.dof.use_dof = True
def kamera(h, H, az, el, f=None, odak=None):
    d = H/(24/50); a, e = math.radians(az), math.radians(el); y = Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))
    cam.location = Vector(h)+y*d; cam.rotation_euler = (-y).to_track_quat('-Z','Y').to_euler(); cd.dof.focus_distance = max(.1, (Vector(odak or h)-cam.location).dot(-y)); cd.dof.aperture_fstop = f or 64
def ara(t, Y):
    for a, b in zip(Y, Y[1:]):
        if t <= b[0]: u = ys((t-a[0])/(b[0]-a[0])); return [p+(q-p)*u for p, q in zip(a[1:], b[1:])]
    return list(Y[-1][1:])
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f   (alt yazı altta: özne üst yarıda)
YOL = dict(bul=[(0,.1,0,1.0,5.6,-12,9,6),(1.6,0,0,1.05,5.4,-8,9,6),(3.4,-.35,0,2.6,11.0,4,7,20),(5.1,-.4,0,2.6,10.4,8,7,20)],
           soz=[(0,-.35,-1.2,1.95,10.0,-12,8,12),(5.3,-.35,-1.2,1.95,8.6,-2,8,10)],
           olc=[(0,-.1,-1.2,2.1,11.6,-6,12,14),(2.4,-.1,-1.2,2.1,10.8,2,12,14)],
           ciz=[(0,0,-7.1,2.5,7.8,0,76,14),(2.4,0,-7.0,2.5,7.0,0,74,14)],
           baski=[(0,0,-6.4,3.8,4.4,-14,14,3.6),(2.2,0,-6.4,4.0,5.0,-8,12,3.6),(4.8,-.1,-4.8,4.6,12.0,4,7,5),(7.5,-.1,-4.8,4.6,11.4,7,7,6)],
           dev=[(0,-1.1,-1.2,1.9,10.0,-10,10,14),(1.6,-.5,-1.2,1.8,9.6,-5,10,14),(2.4,.75,-1.2,1.75,10.2,0,11,14),(4.5,.7,-1.2,1.7,9.4,4,12,14)],
           ayar=[(0,0,-6.4,3.7,9.4,0,18,7),(1.6,0,-6.4,3.4,8.2,0,18,7),(4.5,0,-6.4,3.3,7.6,4,17,7)],
           adim=[(0,.2,0,1.2,7.8,28,6,8),(2.4,.2,0,1.2,7.3,22,6,8),(4.3,-.35,.4,1.9,9.6,14,7,16)],
           kos=[(0,.3,.3,1.8,8.2,44,7,30),(2.4,.0,.4,2.0,9.8,28,7,30),(5.1,-.5,.6,2.2,11.0,12,8,30)],
           iz=[(0,0,-9.6,0,6.4,0,68,60),(2.1,0,-6.4,.2,6.6,0,60,60),(3.7,0,-.3,1.0,7.4,0,17,20),(5.3,0,0,1.05,6.4,4,12,14)],
           saril=[(0,.2,0,2.3,9.0,-8,7,14),(2.9,.25,0,2.5,11.0,2,7,30)])
HEP = [MERT[0], BABA[0], PT, MAC, YAZ, BP, SOK, PRK, EV, MZ, DEF, EK, EL[-1], EL[1], IZ, TANE]
def goster(*L, dis=False):
    for o in HEP: gorunur(o, o in L)
    for o in KIS: gorunur(o, dis and any(o in p.children_recursive for p in L if p in (MERT[0], BABA[0])))
def otur(P, x, y, t, bas=(0,0,0), k=(-1.12,-1.12), z=0., rz=0., kz=0., eg=0.):
    P[0].location = (x, y, z); P[0].rotation_euler = (eg, .012*math.sin(t*1.9+x), rz); P[1].rotation_euler = bas
    for q, a in zip((-1,1), k): P[2][q].rotation_euler = (a, -q*.12, -q*kz)
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); kG = {k: 999 for k in KESIM}; nk.energy = 0; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (0,-5,6); f = None; kay = Vector()
    kirp = (t % 3.1) < .12; pk = (t % 2.7) < .11; wag = lambda h, g=.5: g*math.sin(t*h)
    if ad == 'bul':
        mod('aksam'); goster(SOK, PT, TANE, *([MERT[0]] if u > 1.5 else []), dis=True); taneler(t, (0,0)); nk.energy = 900; nk.color = srgb('#FFC98A')[:3]; NOK.location = (2.2,1.0,8.8); b = ys((u-2.6)/.6)
        tit = .012*math.sin(u*38)*(u % 1.4 < .7)
        pati(.0+tit, -.4, .12, bas=(.28*(1-b)-.12*b, .08*b, .75*b-.1), goz='kapali' if u < .5 or 1.15 < u < 1.28 else 'acik', uz=True, tasma=False, kar=True, kuyruk=.12*b*math.sin(t*9), **OTUR)
        a = ys((u-1.6)/1.5); otur(MERT, -4.6+2.35*a, .5-.2*a, t, (.1+.34*a,0,.12), (-.35-.45*a,-.35-.65*a), -.55*a+.14*abs(math.sin(u*6))*(a < 1)*(a > 0), 1.25*(1-a)+.95*a); yuz(MERT, 'kapali' if kirp else ('saskin' if u < 4.0 else 'acik'), 'o' if u < 3.6 else 'uz', 'kas_uz' if u > 3.6 else None)
    elif ad == 'soz':
        mod('yuva'); goster(EV, MERT[0], PT); gorunur(MSA, False); nk.energy = 190; nk.color = srgb('#FFB765')[:3]; NOK.location = (3.5,-3.2,4.8); k = ys((u-2.2)/.6); m_ = ys((u-4.2)/.4)
        pati(1.05, -1.6, -.85, bas=(-.12*k,-.1*k,.1), on=(0,-1.15*k), goz='mutlu' if u > 4.3 else ('kapali' if pk else 'acik'), dil=u > 4.3, kuyruk=wag(13,.5*ys((u-.9)/.5)), kulak=.1*k, **OTUR)
        otur(MERT, -1.75, -1.1, t, (.3,.06*k,.1), (-.9-.12*k,-.7-.45*k), -.95, .82, eg=.05); yuz(MERT, 'mutlu' if u > 3.9 else ('kapali' if kirp else 'acik'), 'konus' if 2.7 < u < 4.6 and (u*3.2) % 1 < .55 else 'gul')
    elif ad == 'olc':
        mod('yuva'); goster(EV, MERT[0], BABA[0], PT, MZ); gorunur(MSA, False); nk.energy = 160; NOK.location = (0,-4.5,6)
        pati(-.45, -1.5, PI/2-PI, bas=(0,0,.75+.15*math.sin(u*2)), goz='kapali' if pk else 'acik', dil=True, kuyruk=wag(12), **ASK)     # baba tutuyor
        L = 2.55*ys((u-.15)/1.1)+.12; MZ.location = (-1.3,-1.52,1.93); MZ.rotation_euler = (0,.02,0); MZS.scale = (L,1,1)
        for q, o in enumerate(MZT): o.location = (.1+q*.105,0,0); o.hide_render = .1+q*.105 > L-.05
        otur(MERT, -2.75, .5, t, (.22,.05,.3), (-1.0,-1.45), -.35, .45); yuz(MERT, 'kapali' if kirp else 'acik', 'gul'); otur(BABA, 2.35, .3, t, (.38,0,-.35), (-1.05,-.85), -1.7, -.6); yuz(BABA, 'acik' if (t+1.4) % 3 > .12 else 'kapali', 'gul')
    elif ad == 'ciz':
        mod('yuva'); goster(EV, DEF, EK); gorunur(SAL, False); nk.energy = 120; NOK.location = (-2.5,-8,6.5); p = cl((u+.2)/2.2); e = .97-.94*p; CZE.default_value = e if p < 1 else -1; lx = .42*math.sin(u*11)*(1-.35*abs(2*p-1)); git = ys((u-2.05)/.3)
        EK.location = (lx*PW+.32, -6.4+(e-.5)*PH-.4-git*1.2, 2.95+.03*abs(math.sin(u*22)))
    elif ad == 'baski':
        mod('gece'); goster(EV, YAZ, BP, MERT[0], BABA[0]); gorunur(SAL, False); ks = .33; b0 = 2.48; YAZ.scale = (ks,)*3; YAZ.location = (0,-6.5,b0); by = b0+2.3*ks; s = .42; H = 4.25*s; p = cl(.06+u/5.6); L_ = by+H*p; ty = .9*math.sin(u*4.6)*(1-ys((u-5.2)/.4)); TAB.location.y = ty
        BP.location = (0,-6.5+ty*ks,by); BP.scale = (s,)*3; BP.rotation_euler = (0,0,.12); kG['bas'] = L_ if p < 1 else 999
        KOP.location.z = (L_-b0)/ks+1.42+3.4*ys((u-5.3)/.8); YK.location.x = 2.3*math.sin(u*6.1)*(p < 1); nk.energy = 110; NOK.location = (.7*math.sin(u*6.1),-7.8,L_+.9)
        otur(MERT, -1.75, -2.7, t, (.24+.03*math.sin(u*2),.05,.2), (-.9,-.9), .1, .16); yuz(MERT, 'mutlu' if u > 5.4 else ('kapali' if kirp else 'saskin'), 'gul'); otur(BABA, 2.35, -.6, t, (.24,-.06,-.12), (-.7,-.5), -.55, -.16); yuz(BABA, 'mutlu' if u > 5.8 else ('kapali' if (t+1.2) % 3 < .12 else 'acik'), 'gul'); f = (0,-6.3+2.6*ys((u-2.4)/1.8),4.2)
    elif ad == 'dev':
        mod('sabah'); goster(EV, MERT[0], PT); gorunur(MSA, False); y_ = -1.9+0*u; ad_ = cl((u-.5)/1.4); x = -1.75+1.15*ys(ad_); d = cl((u-1.95)/.42); ro = 1.46*d*d-.09*math.sin(cl((u-2.37)/.35)*PI); sal = .07*math.sin(u*9)*(.6 < u < 1.95)
        g_ = ys((u-2.9)/.4); sw = .4*math.sin(u*8.5)*(0 < ad_ < 1); pati(x, y_, .5, on=(sw-.55*d,-sw-.15*d), bas=(.05-.1*d, -1.05*d*(1-.1*g_), .1-.25*d+.3*g_), goz='kapali' if 2.1 < u < 3.0 or pk else 'acik', uz=u > 1.8, kuyruk=wag(12,.35)*(u < 1.9)+.18*math.sin(t*8)*g_, roll=ro if ro > .001 else (sal if abs(sal) > .001 else 0), yurutec=True, w=.95, don=(x+1.75)/(RT*.72), kulak=.45*d*(1-g_), **ASK)
        a = ys((u-2.35)/.8); otur(MERT, -3.35+.75*a, .7-.5*a, t, (.2+.25*a,0,.05), (-.5-.6*a,-.5-.8*a), -.35-.75*a, .75-.05*a); yuz(MERT, 'saskin' if u > 1.7 else ('kapali' if kirp else 'mutlu' if u < 1.4 else 'acik'), 'o' if 1.9 < u < 3.3 else ('uz' if u > 3.2 else 'gul'), 'kas_uz' if u > 3.2 else None)
    elif ad == 'ayar':
        mod('yuva'); goster(EV, MAC, MERT[0], BABA[0], EL[-1], EL[1]); gorunur(SAL, False); nk.energy = 150; NOK.location = (0,-9,6.5); k = ys((u-2.0)/1.3); w_ = .95+.7*k; MAYAR(w_, .3*k); s = .72; MAC.scale = (s,)*3; z = 2.48+1.55*s; MAC.location = (0,-7.6,z); MAC.rotation_euler = (0,0,PI)
        ay = -7.6-(OY_-.05)*s
        for q in (-1, 1): g_ = ys((u-1.1)/.6)*(1-ys((u-3.6)/.5)); EL[q].location = (q*((w_+.12)*s+.3+1.9*(1-g_)), ay-.12-.5*(1-g_), 2.48+RT*s+.1); EL[q].scale = (.8,)*3
        otur(MERT, -1.65, -2.9, t, (.36,.04*math.sin(u*1.4),.2), (-1.0,-1.0), .35, .15); yuz(MERT, 'mutlu' if u > 3.6 else ('kapali' if kirp else 'acik'), 'gul' if u > 1.0 else 'uz', 'kas_uz' if u < 1.0 else None); otur(BABA, 1.7, -2.0, t, (.34,0,-.2), (-.9,-.9), -.4, -.15); yuz(BABA, 'kapali' if (t+1.2) % 3 < .12 else 'acik', 'gul')
        for P in (MERT, BABA): P[2][-1 if P is MERT else 1].rotation_euler.x = -1.2
    elif ad == 'adim':
        mod('altin'); goster(PRK, PT, MERT[0], IZ, TANE, dis=True); taneler(t, (0,2)); a1, a2, a3 = ys((u-.9)/.7), ys((u-2.6)/.6), ys((u-3.4)/.7); x = -1.5+.62*a1+.62*a2+.8*a3; k1, k2 = math.sin(PI*a1), math.sin(PI*a2); k3 = math.sin(2*PI*a3)
        pati(x, 0, PI/2-.42, on=(-.75*k1+.25*k2+.4*k3,.25*k1-.75*k2-.4*k3), bas=(.3*(1-a1)-.05, .06*math.sin(u*2), -.1), goz='mutlu' if u > 3.3 else ('kapali' if pk else 'acik'), dil=u > 3.0, uz=u < .9, kuyruk=wag(13,.5*ys((u-1.6)/.8)), yurutec=True, don=(x+1.5)/(RT*.72), **ASK)
        izler(0, max(.02, x+2.6), -PI/2, (-2.6,0,0))
        otur(MERT, -3.3, 2.9, t, (.18,0,.1), (-1.5,-1.5), -.5+.12*abs(math.sin(u*9))*(u > 3.3), .75, .55); yuz(MERT, 'mutlu' if u > 3.1 else ('saskin' if u > 1.0 else 'acik'), 'konus' if u > 3.1 else 'o' if u > 1.0 else 'gul')
    elif ad == 'kos':
        v = 6.6; x = -16+v*u; kay = Vector((x,0,0)); mod('altin', (x,0)); goster(PRK, PT, MERT[0], IZ, TANE, dis=True); fz = u*2*PI*2.6; hop = .2*abs(math.sin(fz/2)); s = .72
        pati(x, 0, PI/2, z=0, egim=.07*math.sin(fz), on=(.85*math.sin(fz),.85*math.sin(fz+.9)), bas=(-.12+.08*math.sin(fz+1),0,-.12+.06*math.sin(u*2)), goz='mutlu' if u > 1.0 else 'acik', dil=True, kuyruk=wag(19,.55), kulak=.45+.35*math.sin(fz+.6), yurutec=True, don=x/(RT*s), **ASK)
        GV_.location.z = 1.55+hop*.25; taneler(t, (x,2), [(x+.55,-.35),(x+.55,.35),(x-.95,-1.18),(x-.95,1.18)]); izler(0, 9.6, -PI/2, (x-9.0,0,0))
        otur(MERT, x-2.2+.6*math.sin(u*.8), 3.0, t, (-.05,.06*math.sin(u*8),-.35), (-2.5+.35*math.sin(u*9),-2.5-.35*math.sin(u*9)), .3*abs(math.sin(u*8.5)), 1.2); MERT[0].rotation_euler.y = .06*math.sin(u*8.5); MERT[2][-1].rotation_euler = (0,1.9+.3*math.sin(u*9),0); MERT[2][1].rotation_euler = (0,-1.9-.3*math.sin(u*9+.6),0); yuz(MERT, 'mutlu', 'konus' if (u*1.4) % 1 < .7 else 'gul')
    elif ad == 'iz':
        mod('altin'); goster(PRK, PT, IZ, TANE); taneler(t, (0,2)); izler(0, 14.6, 0, (0,-14.2,0)); g_ = ys((u-3.4)/.5)
        pati(0, 0, 0, bas=(-.05,.22*math.sin(max(0,u-3.4)*1.3),0), goz='mutlu' if u > 4.2 else ('kapali' if pk else 'acik'), dil=True, kuyruk=wag(14,.6), kulak=.1, yurutec=True, z=0, **ASK)
    else:
        mod('altin'); goster(PRK, PT, MERT[0], BABA[0], IZ, TANE, dis=True); taneler(t, (0,2)); izler(0, .02, 0, (0,-60,0)); h = ys(u/.6)
        pati(.75, -.9, -.62, bas=(-.18*h,.2*h+.05*math.sin(u*8),.25), goz='mutlu', dil=True, kuyruk=wag(17,.65), kulak=.12*math.sin(u*8), yurutec=True, **ASK)
        otur(MERT, -1.45, -.35, t, (.18,.2*h,.1), (-1.05,-1.35), -1.0, .75, .15, eg=.06); yuz(MERT, 'mutlu', 'gul'); a = ys((u-.7)/1.0); otur(BABA, .3, 2.6, t, (.25,.05,0), (-.4,-.4), -.3, -.05); yuz(BABA, 'mutlu', 'gul')
    if ad != 'kos': GV_.location.z = 1.55
    if ad == 'adim': kay = Vector((PT.location.x,0,0))
    if ad in ('soz','olc','ciz','baski','ayar','dev'): gorunur(SAL, ad in ('soz','olc','dev')); gorunur(MSA, ad in ('ciz','baski','ayar'))
    for k, v in kG.items(): kes(k, v)
    hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera(Vector((hx,hy,hz_))+kay, H, az, el_, fs, f); KAR_ and tane_ciz(*KAR_); bpy.context.view_layer.update()

import addon_utils; addon_utils.enable('cycles')
sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = 12; c.use_adaptive_sampling = True; c.adaptive_threshold = .07
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 64
c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; sc.render.use_persistent_data = True; sc.view_settings.view_transform = 'Khronos PBR Neutral'
sc.render.resolution_x, sc.render.resolution_y = 720, 1280; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 96
sc.render.resolution_percentage = int(os.environ.get('RD_OLCEK', 100)); os.makedirs(OUT, exist_ok=True)
for i in ([int(k) for k in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(N)):
    y = os.path.join(OUT, f'{i:05d}.jpg')
    if len(sys.argv) <= 3 and os.path.exists(y): continue
    durum(i); sc.render.filepath = y; bpy.ops.render.render(write_still=True)
