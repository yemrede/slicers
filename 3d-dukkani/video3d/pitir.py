"""Pıtır'ın Yaması: anne, otobüste unutulan bez tavşanı tek fotoğrafından modelleyip basar (Blender/Cycles).
Kullanım: python pitir.py <doku_klasörü> <kare_klasörü> [kare,kare,...]      RD_OLCEK: deneme için render yüzdesi.
Doku klasörü: outfit800.ttf; kalp-govde.stl (openscad -D dikis_sayisi=0 ../modeller/kalp-yama.scad); foto1.png, foto2.png (python pitir.py <doku> foto).
"""
from karakter import *
OUT = sys.argv[2]; FOTO = OUT == 'foto'; FPS = 24; PI = math.pi
T = dict(gece=0, oto=4.6, foto=10.0, cevir=14.4, bos=19.0, dik=24.0, claude=27.4, baski=34.6, sabah=39.4, yama=43.6, saril=45.4, son=50.0)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]; random.seed(8)
MIRA = insan('mira', .82, '#9B7BD0', '#F7E3B0', '#7A4528', 'deniz'); ANNE = insan('anne', 1.0, '#3E8E7E', '#F7F5F0', '#2E1F18', 'anne')

# ---------- Pıtır: bez / model (yapay zekânın çıkardığı) / baskı
RENK = dict(g='#EAD9BE', s='#FFF6E6', p='#F2A79B', k='#1B1B1F', t='#F26B2A', w='#FFFFFF')
def bez_mat(ad, col, rough=.95):
    m = mat(ad, col, 0, rough); nt = m.node_tree; no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 9; bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .45; bu.inputs['Distance'].default_value = .06
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], no.inputs['Vector']); nt.links.new(no.outputs[0], bu.inputs['Height']); nt.links.new(bu.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal']); return m
def mlz(ad, k, col, tur): return bez_mat(ad+k, col, .95 if k not in 'kw' else .25) if tur == 'bez' else baski(ad+k, col, ad, .4 if k != 'k' else .2, lh=.12)
GB = (2.05, 1.85, 2.15)                              # gövde yarıçapları (merkez 0,0,2.15)
def tavsan(ad, tur):
    A = bos(ad); M = {k: mlz(ad, k, c, tur) for k, c in RENK.items()}; G, S, P, K, O, B = (M[k] for k in 'gspktw')
    g = [kure(G, 1, (0,0,2.15), GB, seg=56), kure(S, 1.35, (0,-.86,2.0), (1,.75,1.1), seg=40), kure(G, 1, (0,-.1,5.35), (1.95,1.75,1.72), seg=56), kure(S, .62, (-.36,-1.6,4.85), (1,.7,.8), seg=28), kure(S, .62, (.36,-1.6,4.85), (1,.7,.8), seg=28),
         kure(P, .24, (0,-2.08,5.2), (1.2,.7,.85), seg=20), kure(S, .72, (0,1.95,.95), seg=28), tor(O, 1.32, .34, (0,-.05,3.86), (.08,0,0)), kutu(O, (.62,.3,1.5), (.75,-1.45,3.1), (.22,.12,0), bev=.12)]
    for s in (-1, 1):
        g += [kure(K, .27, (s*.8,-1.6,5.62), (1,.6,1.2), seg=24), kure(B, .085, (s*.8+.07,-1.76,5.76), seg=12), kure(P, .3, (s*1.28,-1.3,5.0), (1,.5,.7), seg=20)]
        g += [kure(G, .85, (s*1.25,-1.5,.72), (.82,1.35,.85), seg=32), kure(P, .42, (s*1.25,-2.6,.8), (1,.3,1.1), seg=20), boru(G, [(s*1.45,-.35,3.15),(s*1.95,-.95,2.5),(s*1.75,-1.55,2.0)], .42)]
    g += [kure(G, 1, (-.85,.05,7.9), (.58,.4,1.75), (0,-.14,0), 36), kure(P, 1, (-.85,-.27,7.9), (.34,.14,1.3), (0,-.14,0), 28)]                     # dik kulak
    g += [kure(G, 1, (.85,.05,7.35), (.58,.4,1.15), (0,.16,0), 36), kure(G, 1, (1.62,-.12,7.75), (.98,.38,.52), (0,.62,0), 36), kure(P, 1, (1.72,-.42,7.68), (.7,.14,.32), (0,.62,0), 24)]   # kırık kulak
    o = birles(g, ad+'_g', A); return A, o
o1 = 20/32
def _k(t): return Vector((16*math.sin(t)**3, 13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)))*o1
_m = Vector((0,-1.2*o1)); _y = [_m+(_k(2*PI*i/180)-_m)*.81 for i in range(181)]; _b = [0]
for a, b in zip(_y, _y[1:]): _b.append(_b[-1]+(b-a).length)
def yer(d):                                          # kalp-yama.scad ile aynı dikiş yolu (mm)
    d %= _b[-1]; k = max(i for i in range(180) if _b[i] <= d); return _y[k].lerp(_y[k+1], (d-_b[k])/(_b[k+1]-_b[k]))
ND = 22; KS = .115; KZ = 2.75
def egri(v):                                         # düz kalbi tavşanın sırtına sarar
    X, Z = -v[0]*KS, KZ+v[1]*KS; return Vector((X, GB[1]*math.sqrt(max(.02, 1-(X/GB[0])**2-((Z-2.15)/GB[2])**2))-.03+v[2]*KS, Z))
def kalp(ad, m1, m2, sar, ata=None):
    A = bos(ad, ata); bpy.ops.wm.stl_import(filepath=os.path.join(DOK, 'kalp-govde.stl')); o = bpy.context.object; bm = bmesh.new(); bm.from_mesh(o.data)
    if sar:
        for _ in range(5): bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > 1.3], cuts=1); bmesh.ops.triangulate(bm, faces=bm.faces[:])
        for v in bm.verts: v.co = egri(v.co)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); o.data.materials.clear(); o.data.materials.append(m1); o.name = ad+'_g'; o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(35)); o.parent = A; D = []
    for i in range(ND):
        d = (i+.5)*_b[-1]/ND; p = [yer(d+q*.85) for q in (-1, 0, 1)]; p = [Vector((*q, 2.2)) for q in p]; c = p[1]; p = [egri(q) for q in p] if sar else p; c = egri(c) if sar else c
        q = boru(m2, [tuple(x-c) for x in p], .45*(KS if sar else 1)); q.name = f'{ad}_d{i}'; q.parent = A; q.location = c; D.append(q)
    return A, o, D
BZ, BZg = tavsan('bez', 'bez'); MD, MDg = tavsan('model', 'model'); BS, BSg = tavsan('bas', 'bas')
KIR, IPL = '#D8433B', '#FFF1D8'
KB = kalp('kbez', bez_mat('kb1', KIR), bez_mat('kb2', IPL), True, BZ); KBS = kalp('kbas', baski('kba1', KIR, 'bas', lh=.12), baski('kba2', IPL, 'bas', lh=.12), True, BS)
KM = kalp('kmod', baski('km1', KIR, 'kalpm', lh=.12), baski('km2', IPL, 'kalpm', lh=.12), True, MD); KD = kalp('kduz', mat('kd1', KIR, 0, .35, em=KIR, guc=.28, Coat_Weight=.4), mat('kd2', IPL, 0, .4), False)
# modelin tahmin edilemeyen sırtı: şekil anahtarı arka yarıyı düzleştirir
MDg.shape_key_add(name='esas'); DZ = MDg.shape_key_add(name='duz')
for v in DZ.data:
    if v.co.y > .1: v.co.y = .1+(v.co.y-.1)*.035
# nokta bulutu: fotoğraftan modele
RC = [tuple(srgb(RENK[k])) for k in 'gspktw']; adl = {f'model{k}': i for i, k in enumerate('gspktw')}; me = MDg.data; me.calc_loop_triangles()
al_ = np.array([p.area*(1 if p.center.y < .05 else .0) for p in me.polygons]); rg = np.random.default_rng(4); sec = rg.choice(len(al_), 1500, p=al_/al_.sum())
NC = np.array([me.polygons[i].center for i in sec]); NR = np.array([RC[adl[me.materials[me.polygons[i].material_index].name.split('.')[0]]] for i in sec]); NF = rg.random(len(sec))
_o = np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)], float); _f = [(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]
nm = bpy.data.meshes.new('nokta'); nm.from_pydata([(0,0,0)]*6*len(sec), [], [tuple(6*i+q for q in f) for i in range(len(sec)) for f in _f]); at = nm.color_attributes.new('renk', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.repeat(NR, 6, 0).ravel().astype(np.float32))
NOKT = bpy.data.objects.new('nokta', nm); sc.collection.objects.link(NOKT); m = mat('noktam', '#FFFFFF', 0, .5); nt = m.node_tree; a_ = nt.nodes.new('ShaderNodeAttribute'); a_.attribute_name = 'renk'
for k in ('Base Color', 'Emission Color'): nt.links.new(a_.outputs['Color'], nt.nodes['Principled BSDF'].inputs[k])
nt.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .55; nm.materials.append(m)
def noktalar(P, r): V = (P[:,None,:]+_o[None]*np.asarray(r).reshape(-1,1,1)).reshape(-1,3); nm.vertices.foreach_set('co', V.ravel().astype(np.float32)); nm.update()

# ---------- ortak ev parçaları
CER = mat('cerceve', '#F1ECE0', 0, .5); AH = ahsap('ahsap', '#7A4A2C', '#B07C50'); ZEM = ahsap('zemin', '#A9754A', '#C99763'); YD = 5.2
def gok_mat(ad, alt, ust, guc, z0, z1):
    m = mat(ad, '#000000', 0, .9); nt = m.node_tree; ge = nt.nodes.new('ShaderNodeNewGeometry'); s = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = z0; mr.inputs['From Max'].default_value = z1
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; p = nt.nodes['Principled BSDF']; mx.inputs[6].default_value = srgb(alt); mx.inputs[7].default_value = srgb(ust); p.inputs['Emission Strength'].default_value = guc
    for a, b in ((ge.outputs['Position'], s.inputs[0]), (s.outputs[2], mr.inputs['Value']), (mr.outputs[0], mx.inputs[0]), (mx.outputs[2], p.inputs['Emission Color'])): nt.links.new(a, b)
    return m, mx.inputs[6], mx.inputs[7], p.inputs['Emission Strength']
def pencere(ata, cx, cz, w, h, gok, y):
    birles([kutu(CER, (w+1,.8,.6), (cx,y,cz-h/2-.2)), kutu(CER, (w+1,.8,.6), (cx,y,cz+h/2+.2)), kutu(CER, (.6,.7,h+.3), (cx-w/2-.2,y,cz)), kutu(CER, (.6,.7,h+.3), (cx+w/2+.2,y,cz)), kutu(CER, (.26,.5,h), (cx,y,cz), bev=.05), kutu(CER, (w,.42,.24), (cx,y,cz+.6), bev=.05), kutu(CER, (w+2,1.5,.35), (cx,y-.4,cz-h/2-.65))], 'pencere', ata)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(cx,y-.02,cz), rotation=DIK); bpy.context.object.scale = (w,h,1); son(gok, False).parent = ata
def duzlem(m, w, h, loc, ata=None, rot=DIK):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0,0,0), rotation=rot); bpy.context.object.scale = (w,h,1); o = son(m, False); o.location = loc; o.parent = ata; return o
# ---------- YATAK ODASI
ODA = bos('oda'); DUV = mat('duvar', '#E9D7D2', 0, .9); YOR = bez_mat('yorgan', '#5B8FC2'); YOR2 = bez_mat('yorgan2', '#FBF3E4'); YAS = bez_mat('yastik', '#FFF6EA'); BLK = mat('yatak', '#F1E3CB', 0, .5)
kutu(ZEM, (60,50,1), (0,-10,-.5), bev=.1).parent = ODA; kutu(DUV, (60,.5,40), (0,YD+.3,18), bev=0).parent = ODA
birles([kutu(BLK, (8.2,.7,6.4), (0,4.3,3.2), bev=.3), kutu(BLK, (8.2,.6,2.6), (0,-7.6,1.3), bev=.25), kutu(BLK, (.5,11.6,1.3), (-3.9,-1.7,1.0), bev=.15), kutu(BLK, (.5,11.6,1.3), (3.9,-1.7,1.0), bev=.15), kutu(YAS, (7.4,11.4,1.5), (0,-1.7,1.5), bev=.45)], 'yatak_g', ODA)
kure(YAS, 1, (0,3.2,4.0), (2.7,.8,1.55), (-.25,0,0), 48).parent = ODA
def yorgan():                                        # diz kabartılı yorgan
    nx, ny = 60, 80; v = []; f = []
    for j in range(ny):
        for i in range(nx):
            x = -4.15+8.3*i/(nx-1); y = -7.3+7.9*j/(ny-1); z = 2.42+1.0*math.exp(-(x/1.75)**4)*ys((y+7.3)/2.5)*(.72+.28*math.cos((y+2.2)*.75))+.05*math.sin(x*3+y*1.3)+.04*math.sin(y*3.1-x)
            z -= 1.5*max(0, (abs(x)-3.6)/.55)**2; v.append((x, y, z))
    for j in range(ny-1):
        for i in range(nx-1): a = j*nx+i; f.append((a, a+1, a+nx+1, a+nx))
    me = bpy.data.meshes.new('yor'); me.from_pydata(v, [], f); me.materials.append(YOR); me.materials.append(YOR2); me.shade_smooth()
    for p in me.polygons: p.material_index = 1 if p.center.y > -.35 or (p.center.y % 1.5) < .22 else 0
    o = bpy.data.objects.new('yorgan', me); sc.collection.objects.link(o); o.parent = ODA
yorgan()
GOK, GALT, GUST, GGUC = gok_mat('gok', '#FFFFFF', '#A9D2F2', 1, 7, 14); pencere(ODA, -4.6, 10.6, 5, 5.6, GOK, YD-.1); AYM = mat('ay', '#FFF6DA', 0, .9, em='#FFF1C9', guc=2.2); AY = kure(AYM, .7, (-5.6,YD-.35,11.9), (1,.06,1)); AY.parent = ODA
SK = mat('abajur', '#FFD9A0', 0, .8, em='#FFB765', guc=1.4); birles([kutu(BLK, (2.4,2.4,3.4), (6.0,2.6,1.7), bev=.2), koni(TUR, .5, .35, .3, (6.0,2.4,3.55)), koni(KROM, .1, .1, 1.2, (6.0,2.4,4.2))], 'komodin', ODA); koni(SK, 1.0, .65, 1.3, (6.0,2.4,5.3)).parent = ODA
for q, (x, z, c) in enumerate(((2.2,10.4,'#F2A79B'),(4.9,11.4,'#8FCBB8'),(3.4,8.0,'#F7CF7A'))): kutu(CER, (2.0,.2,2.2), (x,YD-.05,z), bev=.08).parent = ODA; kure(mat(f'tb{q}', c, 0, .8), .62, (x,YD-.2,z), (1,.08,1), seg=24).parent = ODA
# ---------- SOKAK
SOK = bos('sokak'); ASF = mat('asfalt', '#3C4252', .1, .32); KLD = mat('kaldirim', '#8D90A0', 0, .8)
kutu(ASF, (140,14,1), (0,3,-.5), bev=.05).parent = SOK; kutu(KLD, (140,10,1.3), (0,-9.2,-.35), bev=.12).parent = SOK; kutu(KLD, (140,8,1.3), (0,14,-.35), bev=.12).parent = SOK; duzlem(gok_mat('aksam', '#E59A7B', '#33406F', .75, 3, 24)[0], 160, 60, (0,34,20), SOK)
rr = random.Random(5); bn = []; pn = []; x = -34
IL = mat('isikli', '#FFD28A', 0, .8, em='#FFC271', guc=2.0); SN = mat('sonuk', '#2A3354', 0, .5)
while x < 36:
    w = rr.uniform(6,9); h = rr.uniform(9,19); bn.append(kutu(mat('bina', rr.choice(['#4A4F7A','#5B4A72','#3F5677','#6A4E6A']), 0, .9), (w,5,h), (x+w/2,22,h/2), bev=.15))
    for i in range(int(w//2)):
        for j in range(int(h//2.6)): pn.append(kutu(IL if rr.random() < .45 else SN, (1.0,.1,1.4), (x+1.3+i*2,19.45,1.9+j*2.6), bev=0))
    x += w+.3
birles(bn+pn, 'binalar', SOK)
birles([koni(KOYU, .12, .14, 8.6, (-6.6,-5.2,4.5)), kutu(mat('levha', '#2F6FB5', 0, .4), (2.0,.16,2.0), (-6.6,-5.3,8.0), bev=.1), kutu(BEYAZ, (1.3,.1,.8), (-6.6,-5.42,8.1), bev=.1)], 'durak', SOK)
OTO = bos('otobus'); OG = mat('oto_g', '#2F8F8A', .1, .3, Coat_Weight=.5); IC = mat('oto_ic', '#FFE2B0', 0, .9, em='#FFCB85', guc=.75); LST = mat('lastik', '#1B1C20', 0, .7); PEM = mat('koltuk', '#C7514F', 0, .8)
PX = [-9.7,-5.1,-.5,4.1,8.7]
g = [kutu(OG, (19.6,4.4,2.7), (-.5,0,2.35), bev=.35), kutu(OG, (19.6,4.4,1.1), (-.5,0,7.5), bev=.35), kutu(BEYAZ, (19.62,4.42,.35), (-.5,0,2.0), bev=.05), kutu(TUR, (19.64,4.44,.16), (-.5,0,1.6), bev=.04), kutu(KOYU, (19.2,3.9,.2), (-.5,0,3.72), bev=.02)]
g += [kutu(OG, (.55,4.4,3.6), (x,0,5.3), bev=.12) for x in PX] + [kutu(KROM, (4.2,.16,.12), (x+2.3,-2.1,3.78), bev=.03) for x in PX[:-1]]
g += [kutu(PEM, (1.5,1.6,2.1), (x,.2,4.7), bev=.3) for x in (-7.6,-3.9,3.0,6.2)] + [kutu(mat('stop', '#FF4B3A', 0, .4, em='#FF3B2A', guc=3), (.12,.7,.7), (-10.35,-1.5,2.6), bev=.05)]
for x in (-6.6, 5.2): g += [koni(LST, 1.15, 1.15, .7, (x,-1.95,1.15), DIK), koni(KROM, .55, .55, .74, (x,-1.98,1.15), DIK)]
birles(g, 'oto_govde', OTO); kutu(IC, (19,.1,3.6), (-.5,1.7,5.3), bev=0).parent = OTO
# ---------- ÇALIŞMA MASASI (gece)
EV = bos('ev'); DUG = mat('duvar_g', '#3A4A72', 0, .85); kutu(ZEM, (60,50,1), (0,-6,-.5), bev=.1).parent = EV; kutu(DUG, (60,.5,40), (0,YD+.3,18), bev=0).parent = EV
pencere(EV, -4.9, 11, 4.6, 6, gok_mat('gece', '#3D5C9E', '#122046', 1.0, 7, 15)[0], YD-.1)
birles([kutu(AH, (13,5.6,.35), (0,-6.5,2.3), bev=.1)] + [koni(AH, .2, .26, 2.2, (sx*5.9,-6.5+sy*2.2,1.1)) for sx in (-1,1) for sy in (-1,1)], 'masa', EV)
birles([kutu(AH, (6.4,1.6,.25), (4.6,4.2,z), bev=.05) for z in (7.4,10.4)] + [kutu(mat('kitap', c, 0, .7), (.42,1.2,h), (2.2+.46*i,4.1,7.55+h/2+(3 if i > 5 else 0)), bev=.04) for i, (c, h) in enumerate((('#F26B2A',1.9),('#2F6FB5',2.1),('#C7514F',1.7),('#5E9A72',2.0),('#E0B04A',1.8),('#F1ECE0',2.1),('#8E5BB5',1.9),('#2F6FB5',1.7),('#F26B2A',2.0)))], 'raf', EV)
AB = bos('masa_lamba', EV, (-3.0,-5.2,2.48)); birles([koni(KOYU, .7, .7, .18, (0,0,.09)), boru(KROM, [(0,0,.1),(-.3,0,1.6),(.15,-.1,2.7)], .07), koni(TUR, .85, .4, .9, (.3,-.15,2.75), (0,-.35,0)), kure(mat('ampul','#FFE9C0',0,.5,em='#FFD08A',guc=6), .3, (.42,-.17,2.45), seg=16)], 'lamba', AB)
LAP = bos('laptop', None, (0,-6.3,2.48)); GRI = mat('lap', '#C9CBD0', .7, .35); EKR = mat('ekran', '#FBF3E4', 0, .6, em='#F3EADB', guc=.55)
birles([kutu(GRI, (5.2,3.4,.2), (0,0,.1), bev=.08)] + [kutu(KOYU, (.36,.34,.05), (-2.05+.41*i,.9-.42*j,.22), bev=.03) for i in range(11) for j in range(4)] + [kutu(mat('dok', '#AEB1B8', .6, .4), (1.7,.95,.03), (0,-1.05,.21), bev=.03)], 'lap_g', LAP)
KAP = bos('kapak', LAP, (0,1.62,.18)); KAP.rotation_euler.x = -.22; kutu(GRI, (5.2,.16,3.6), (0,.05,1.8), bev=.07).parent = KAP; duzlem(EKR, 4.9, 3.25, (0,-.045,1.82), KAP)
def foto_mat():                                      # dağınık arka plan -> sade arka plan
    m = mat('fotom', '#000000', 0, .5); nt = m.node_tree; L = nt.links; nn = nt.nodes.new; p = nt.nodes['Principled BSDF']; mx = nn('ShaderNodeMix'); mx.data_type = 'RGBA'; tc = nn('ShaderNodeTexCoord'); s = nn('ShaderNodeSeparateXYZ'); L.new(tc.outputs['UV'], s.inputs[0]); gt = nn('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; L.new(s.outputs[1], gt.inputs[0]); L.new(gt.outputs[0], mx.inputs[0])
    for q, k in ((6,'foto1.png'),(7,'foto2.png')): t = nn('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(DOK, k)); L.new(t.outputs[0], mx.inputs[q])
    L.new(mx.outputs[2], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = .85; return m, gt.inputs[1]
TEL = bos('telefon')
if not FOTO:
    FM, FE = foto_mat(); FL = duzlem(FM, 2.5, 2.5, (0,-.06,1.82), KAP)
    kutu(KOYU, (2.7,.24,5.0), (0,0,0), bev=.11).parent = TEL; q = duzlem(FM, 2.46, 4.7, (0,-.125,0), TEL)
    for l in q.data.uv_layers.active.data: l.uv.x = .5+(l.uv.x-.5)*2.46/4.7     # kare fotoğrafın dikey ortası
CZG = kutu(mat('tara', '#5CE0C8', 0, .5, em='#5CE0C8', guc=5), (2.46,.03,.05), (0,-.14,0), bev=0); CZG.parent = TEL
def kol_on(ad, kumas, ten, uclar, igne=False):       # el (0,0,0) çevresinde, kadraja giren kol
    A = bos(ad); g = [kure(ten, .4, (0,0,0), (1.05,1,.85), seg=28), boru(kumas, uclar, .33), tor(kumas, .3, .1, tuple(Vector(uclar[0])*.92), tuple((Vector(uclar[1])-Vector(uclar[0])).to_track_quat('Z','Y').to_euler()), 28)]
    if igne: g.append(koni(KROM, .035, .012, 1.3, (-.62,.62,.0), (PI/2,0,PI/4), v=12))
    else: g += [boru(ten, [(-.2,.0,.05),(-.62,.1,.02)], .14)]
    for q in range(3): g.append(kure(ten, .15, (-.26,-.12+.12*q,.16-.1*q), (1.2,1,1), seg=14))
    birles(g, ad+'_g', A); return A
EA = kol_on('el_igne', bpy.data.materials['annek'], TEN, [(.35,-.1,-.15),(1.5,-.4,-1.0),(3.6,-.9,-2.6)], True); ET = kol_on('el_tel', bpy.data.materials['annek'], TEN, [(.35,-.1,-.2),(1.3,-.2,-1.5),(2.2,.2,-4.0)]); EM = kol_on('el_mira', bpy.data.materials['mirak'], TEN, [(.38,-.1,.1),(1.6,-.5,.5),(4.0,-1.0,1.6)])
EM.rotation_euler.z = PI
FON = bos('fon'); kutu(mat('fonm', '#F4EEE2', 0, .9), (60,1,40), (0,8,10), bev=0).parent = FON; kutu(mat('fonm2', '#F4EEE2', 0, .9), (60,40,1), (0,-6,-.5), bev=0).parent = FON
KAR = bos('karma')                                   # fotoğrafın dağınık arka planı
birles([kutu(YOR, (20,3,7), (0,6,3.0), bev=.8), kutu(PEM, (4.5,1.6,4.2), (-4.2,3.4,4.6), (0,.2,.1), bev=.7), kutu(mat('ys','#F7CF7A',0,.9), (4.2,1.6,4.0), (4.6,3.2,4.2), (0,-.25,-.1), bev=.7), kure(OG, 1.4, (4.4,-.6,1.4)), kutu(TUR, (1.8,1.8,1.8), (-4.0,-.2,.9), (0,0,.5), bev=.2), kutu(OG, (1.5,1.5,1.5), (-3.9,0,2.55), (0,0,.2), bev=.2), kutu(ZEM, (40,16,.6), (0,0,-.3), bev=.1), kutu(DUV, (40,.5,30), (0,8,10), bev=0)], 'karma_g', KAR)
ZM = mat('zerre', '#FFE9B8', 0, .9, em='#FFDFA0', guc=1.4); ZER = []
for i in range(50): o = kure(ZM, random.uniform(.014,.03), seg=10); ZER.append((o, random.uniform(-5,5), random.uniform(-6,3), random.uniform(1,13), random.uniform(0,6), random.uniform(.15,.5)))

# ---------- ışık
IS = dict(ana=alan('ana', (-13,-15,16), (0,-2,4), 9, 12), dolgu=alan('dolgu', (13,-20,9), (0,-2,5), 18, 18), arka=alan('arka', (8,3.5,15), (0,-4,3), 5, 6))
nk = bpy.data.lights.new('nokta', 'POINT'); nk.shadow_soft_size = .8; NOK = bpy.data.objects.new('nokta', nk); sc.collection.objects.link(NOK)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']
MOD = {'gece': dict(ana=(1500,'#93A8DE'), dolgu=(1300,'#A9B2DA'), arka=(2000,'#7C99E6'), bg=(.36,'#5E72A8'), gok=('#2C437A','#14224A',.8)),
 'aksam': dict(ana=(2300,'#C3B4DE'), dolgu=(2000,'#E0B8B4'), arka=(2600,'#FFA988'), bg=(.55,'#8A83B4'), gok=('#2C437A','#14224A',.8)),
 'masa': dict(ana=(1700,'#FFD9B0'), dolgu=(1500,'#A9B2DA'), arka=(2000,'#7C99E6'), bg=(.4,'#6072A4'), gok=('#2C437A','#14224A',.8)),
 'ani': dict(ana=(4700,'#FFD2A0'), dolgu=(1500,'#FFE3C4'), arka=(2600,'#FFC98C'), bg=(.5,'#E8C8A8'), gok=('#FFE3AE','#BFDDF2',1.4)),
 'sabah': dict(ana=(4600,'#FFE2BC'), dolgu=(1800,'#FFF0E0'), arka=(2600,'#FFDDAC'), bg=(.62,'#E8E0DA'), gok=('#FFF0D2','#A9D2F2',1.35)),
 'altin': dict(ana=(5600,'#FFDAAA'), dolgu=(2100,'#FFEBD6'), arka=(3600,'#FFCF98'), bg=(.66,'#EDE3DA'), gok=('#FFE3AE','#BFDDF2',1.6))}
def mod(a, b=None, u=0.):
    A, B = MOD[a], MOD[b or a]; m = lambda x, y_: x+(y_-x)*u; r = lambda x, y_: [m(p, q) for p, q in zip(srgb(x), srgb(y_))]
    for k in IS: IS[k].energy = m(A[k][0], B[k][0]); IS[k].color = r(A[k][1], B[k][1])[:3]
    BG.inputs[1].default_value = m(A['bg'][0], B['bg'][0]); BG.inputs[0].default_value = r(A['bg'][1], B['bg'][1]); GALT.default_value = r(A['gok'][0], B['gok'][0]); GUST.default_value = r(A['gok'][1], B['gok'][1]); GGUC.default_value = m(A['gok'][2], B['gok'][2])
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
YOL = dict(gece=[(0,-.5,0,5.6,12.5,-12,9,60),(4.6,0,0,5.0,8.6,-3,10,14)],
           oto=[(0,-2.7,-1.6,4.5,4.6,-8,3,4),(2.0,-2.7,-1.6,4.4,5.4,-4,3,4),(2.001,-1.9,-4,4.0,14.0,5,6,40),(5.4,-1.0,-4,4.0,16.0,12,6,40)],
           foto=[(0,0,-8,5.2,10.2,-9,6,5),(1.6,0,-8,5.2,9.2,-3,5,5),(4.4,0,-8,5.15,8.6,3,5,5)],
           cevir=[(0,0,-6.8,4.5,8.8,-9,9,7),(2.2,0,-7.2,4.45,8.2,-3,9,7),(4.6,0,-7.4,4.45,7.7,4,8,7)],
           bos=[(0,0,-7.4,4.45,7.7,4,8,7),(3.0,0,-7.5,4.35,6.6,-3,8,6),(5.0,.1,-7.0,4.6,7.2,-3,8,7)],
           dik=[(0,0,-6.5,3.1,3.6,14,16,5),(3.4,0,-6.5,3.05,3.0,4,13,5)],
           claude=[(0,0,-7.4,4.8,7.6,0,8,7),(4.4,0,-7.6,4.5,6.8,0,8,6),(5.6,0,-7.6,4.4,7.2,-4,8,6),(7.2,0,-7.4,4.4,6.8,5,8,7)],
           baski=[(0,0,-6.4,3.9,5.0,-14,13,3.4),(1.8,0,-6.4,4.1,5.4,-8,11,3.4),(4.8,-.2,-5,5.0,12.5,5,7,4)],
           sabah=[(0,0,0,5.0,10.5,-6,10,20),(1.6,0,-.6,5.0,8.2,-3,10,8),(4.2,0,-.6,4.9,7.2,2,9,8)],
           yama=[(0,0,-1.5,4.3,3.4,168,34,8),(1.8,0,-1.5,4.3,2.9,176,34,8)],
           saril=[(0,0,0,5.0,7.0,4,8,8),(1.2,0,0,5.0,7.2,2,8,10),(2.6,-1.2,0,5.2,10.2,-2,8,20),(4.6,-1.2,0,5.3,11.0,-4,8,30)])
HEP = [MIRA[0], ANNE[0], BZ, MD, BS, KD[0], NOKT, ODA, SOK, OTO, EV, LAP, TEL, YAZ, EA, ET, EM, FON, KAR]
def goster(*L):
    for o in HEP: gorunur(o, False)
    for o in L: gorunur(o, True)
def otur(P, x, y, t, bas=(0,0,0), k=(-1.12,-1.12), z=0., rz=0.):
    P[0].location = (x, y, z); P[0].rotation_euler = (0, .012*math.sin(t*1.9+x), rz); P[1].rotation_euler = bas
    for q, a in zip((-1,1), k): P[2][q].rotation_euler = (a, -q*.12, 0)
def koy(A, x, y, z, s, rz=0., rx=0.): A.location = (x,y,z); A.scale = (s,)*3; A.rotation_euler = (rx,0,rz)
def dikisler(K, n):
    for i, d in enumerate(K[2]): s = geri(n-i); d.scale = (max(.001, s),)*3; d.hide_render = s < .01
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); kG = {k: 999 for k in KESIM}; nk.energy = 0; nk.color = srgb('#FFDDB4')[:3]; f = None; ABg = None
    for P in (ANNE, MIRA): P[0].rotation_euler = P[1].rotation_euler = (0,0,0)
    kirp = (t % 3.1) < .12; DZ.value = 0; FE.default_value = -1
    for K in (KB, KBS, KM): dikisler(K, 99)
    if ad == 'gece':
        mod('gece'); goster(ODA, MIRA[0]); nk.energy = 160; nk.color = srgb('#FFB765')[:3]; NOK.location = (5.6,1.0,5.6); b = ys((u-1.5)/.8)
        otur(MIRA, 0, 1.7, t, (.2+.12*b, .05*b, -.45*b), (-.75,-.75+.25*b), 1.55); yuz(MIRA, 'kapali' if kirp or 3.6 < u < 3.8 else 'acik', 'uz', 'kas_uz')
    elif ad == 'oto':
        mod('aksam'); v = cl((u-1.9)/3.5); x = 25*v**2.1; goster(SOK, OTO, BZ, *([ANNE[0], MIRA[0]] if u > 2.0 else [])); OTO.location = (x,0,.05*math.sin(u*9)*(v > 0)); koy(BZ, x-2.75, -1.55, 3.82, .3, -.12); nk.energy = 90; NOK.location = (x-2.6,-1.2,6.6)
        k = ys((u-2.4)/.5); otur(ANNE, -4.0, -8.6, t, (.0,0,0), (0,0), .3, PI-.35); otur(MIRA, -1.5, -8.9, t, (0,0,0), (-.1,-1.5*k), .3, PI-.45)
        for P in (ANNE, MIRA) if u > 2.0 else (): yuz(P, 'acik', 'uz', 'kas_uz')
    elif ad == 'foto':
        mod('masa'); goster(EV, TEL, ET, ANNE[0]); TEL.scale = (.92,)*3; TEL.location = (0,-8,4.75+.04*math.sin(u*1.6)); TEL.rotation_euler = (-.1,.03*math.sin(u*1.2),.04*math.sin(u)); p = cl((u-1.7)/1.3); FE.default_value = 1.02-1.04*ys(p); z_ = -2.35+4.7*(1.02-1.04*ys(p)); CZG.location.z = cl(z_,-2.33,2.33); CZG.hide_render = not 0 < p < 1
        ET.location = (1.34,-8.05,3.6+.04*math.sin(u*1.6)); nk.energy = 70; NOK.location = (0,-7.0,5.2)
        otur(ANNE, .15, -4.6, t, (.42,.03*math.sin(u*1.3),0), (-.7,-1.0), 2.75); yuz(ANNE, 'kapali' if kirp else 'acik', 'gul' if u > 2.6 else 'uz', None if u > 2.6 else 'kas_uz')
    elif ad in ('cevir', 'bos'):
        mod('masa'); rz = 0 if ad == 'cevir' else 1.57*ys(u/1.2)+1.93*ys((u-2.0)/1.2)-.36*ys((u-3.4)/1.2); z0 = 2.95+.05*math.sin(t*2); s = .29; koy(MD, 0, -7.7, z0, s, rz); DZ.value = 1; goster(EV, LAP, ANNE[0], *([MD] if ad == 'bos' or u > 2.4 else []), *([NOKT] if ad == 'cevir' else [])); gorunur(KM[0], False); nk.energy = 130; nk.color = srgb('#FFEBD0')[:3]; NOK.location = (0,-8.6,6.4)
        FL.hide_render = ad == 'bos' and u > .3
        if ad == 'cevir':
            LAP_ = Matrix.Translation(LAP.location) @ Matrix.Translation(KAP.location) @ Euler(KAP.rotation_euler).to_matrix().to_4x4(); H9 = 9.7
            ek = np.array([LAP_ @ Vector((c[0]*.215, -.08, 1.82-1.08+c[2]*.225)) for c in NC]); hd = np.column_stack([NC[:,0]*s, -7.7+np.where(NC[:,1] > .1, .1, NC[:,1])*s, z0+NC[:,2]*s])
            a = np.clip((u-.7-NF*1.1)/1.0, 0, 1); a = (a*a*(3-2*a))[:,None]; yk = np.sin(a*PI)*np.column_stack([np.cos(NF*40)*.5, -.35+0*NF, np.sin(NF*60)*.35+.2]); kp = cl((u-2.4)/1.5); L_ = z0+9.8*s*ys(kp); kG['model'] = L_ if kp < 1 else 999
            P = ek*(1-a)+hd*a+yk; r = .04*np.clip((u-.35-NF*.5)/.3, 0, 1)*np.clip(1-(L_-P[:,2]+.1)/.25 if u > 2.4 else 1, 0, 1); noktalar(P, r); NOKT.hide_render = kp >= 1
        gz = 'saskin' if (ad == 'cevir' and u > 1.2) or (ad == 'bos' and u > 4.0) else 'acik'; uz_ = ad == 'bos' and 1.6 < u
        otur(ANNE, .55, -2.0, t, (.3,.03*math.sin(u*1.4),-.06), (-.9,-.9), 2.3); yuz(ANNE, 'kapali' if kirp else gz, ('o' if u > 4.0 and ad == 'bos' else 'uz') if uz_ else 'gul', 'kas_uz' if uz_ and u < 4 else None)
    elif ad == 'dik':
        mod('ani'); goster(EV, BZ, EA); koy(BZ, 0, -6.5, 2.48, .34, PI+.05*math.sin(u), .0); n = 7+u*4.2; dikisler(KB, n); k = n-.5; d = (k+.5)*_b[-1]/ND; q = egri((*yer(d), 2.4)); a = BZ.rotation_euler.z; R = Matrix.Rotation(a, 3, 'Z'); q = R @ (q*.34)+BZ.location; c_ = .5-.5*math.cos(k*2*PI)
        EA.scale = (.62,)*3; EA.location = q+Vector((.66,-.66-.2*c_,.0+.1*c_)); nk.energy = 60; NOK.location = (-1.5,-8.6,5.4)
    elif ad == 'claude':
        mod('masa'); g_ = ys((u-4.7)/.8); goster(EV, LAP, ANNE[0], *([KD[0]] if 2.2 < u < 6.25 else []), *([MD] if u > 4.45 else [])); FL.hide_render = True; nk.energy = 140; nk.color = srgb('#FFEBD0')[:3]; NOK.location = (0,-8.8,6.2)
        s = .27; z0 = 2.75+.35*abs(math.sin(cl((u-4.5)/1.0)*2*PI)); rx_ = -4.2*(1-ys((u-4.5)/1.0)); rz = PI+.9-1.1*ys((u-4.8)/1.3)-.25*math.sin(max(0,u-6.2)*1.7); koy(MD, rx_, -7.4, z0, s, rz); DZ.value = 1-geri((u-5.35)/.55) if u < 5.9 else 0; gorunur(KM[0], u >= 6.2)
        e = geri((u-2.25)/.6); hv = ys((u-5.45)/.75); q = Matrix.Rotation(rz, 3, 'Z') @ (egri((0,0,0))*s)+Vector((0,-7.4,z0)); p0 = Vector((0,-8.0,4.35+.75*g_)); KD[0].location = p0.lerp(q, hv)+Vector((0,-.9*math.sin(hv*PI),.25*math.sin(hv*PI))); k = max(.001, .105*e*(1-.35*g_)); k = k+(KS*s-k)*hv; KD[0].scale = (k, k, k*(.12+.88*ys((u-2.7)/.6)))
        KD[0].rotation_euler = (PI/2-.12*(1-hv), 0, (.55*math.sin((u-2.2)*1.5)+1.6*(1-ys((u-2.25)/.8)))*(1-hv)+(rz-PI)*hv); dikisler(KD, (u-3.1)*14)
        if u > 6.2: dikisler(KM, 99)
        otur(ANNE, .5, -2.0, t, (.3,.03*math.sin(u*1.4),-.05), (-.9+.08*math.sin(u*14)*(u < 2.1),-.9+.08*math.sin(u*14+2)*(u < 2.1)), 2.3); yuz(ANNE, 'kapali' if kirp else ('mutlu' if u > 6.1 else 'acik'), 'gul')
    elif ad == 'baski':
        mod('gece'); goster(EV, YAZ, BS, ANNE[0]); gorunur(AB, False); ks = .33; b0 = 2.48; YAZ.scale = (ks,)*3; YAZ.location = (0,-6.5,b0); by = b0+2.3*ks; s = .25; H = 9.8*s; p = cl(.14+u/3.6); L_ = by+H*p; ty = .9*math.sin(u*4.6)*(1-ys((u-3.1)/.4)); TAB.location.y = ty; koy(BS, 0, -6.5+ty*ks, by, s, PI-.5); kG['bas'] = L_ if p < 1 else 999
        KOP.location.z = (L_-b0)/ks+1.42+2.6*ys((u-3.1)/.7); YK.location.x = 1.6*math.sin(u*6.1)*(1 if p < 1 else 0); nk.energy = 110; NOK.location = (.5*math.sin(u*6.1),-7.8,L_+.8)
        otur(ANNE, 1.3, -2.6, t, (.2,0,-.18), (-.8,-.8), .3, -.12); yuz(ANNE, 'mutlu' if u > 3.3 else ('kapali' if kirp else 'acik'), 'gul'); f = (0,-6.3+2.0*ys((u-2.4)/1.5),4.2)
    elif ad in ('sabah', 'yama', 'saril'):
        mod('sabah', 'altin', 0 if ad == 'sabah' else 1); s = .28
        if ad == 'sabah':
            goster(ODA, MIRA[0], BS); w_ = ys((u-1.0)/.4); k = ys((u-1.9)/.6); koy(BS, 0, -1.75+.35*k, 3.36+.08*k, s, .12*(1-k)+.0)
            otur(MIRA, 0, 1.7, t, (.32-.05*w_+.1*k, .12*(1-w_), 0), (-.8-.42*k,)*2, 1.55); yuz(MIRA, 'kapali' if u < 1.1 or 1.3 < u < 1.42 else 'saskin', 'uz' if u < 1.3 else 'o')
            for q in (-1, 1): MIRA[2][q].rotation_euler.z = -q*.35*k
        elif ad == 'yama':
            goster(ODA, BS, EM); koy(BS, 0, -1.4, 3.6, s, .06*math.sin(u)); q = egri((*yer(9+7*ys((u-.5)/1.1)), 2.7))*s+BS.location; EM.location = q+Vector((-.62-.9*(1-ys(u/.5)),.12+.25*(1-ys(u/.5)),.0))
        else:
            goster(ODA, BS, MIRA[0], ANNE[0]); h = ys(u/.7); hp = .06*math.sin(u*4.5)*(u > .8); koy(BS, .42*h, -.95+.35*h, 3.2, .25, PI+hp, -.05)
            otur(MIRA, 0, 1.7, t, (.1, .13*h+.05*math.sin(u*2.1)*h, hp), (-1.25,-1.25), 1.55, hp*.6); kn = .15 < u < 1.4; yuz(MIRA, 'mutlu' if u > .75 else 'saskin', 'konus' if kn and (u*3.4) % 1 < .6 else 'gul')
            for q in (-1, 1): MIRA[2][q].rotation_euler.z = -q*(.3+.32*h)
            an = ys((u-1.2)/1.1); otur(ANNE, -6.2+3.45*an, .9, t, (.08,.16*an,.3), (-.6,-1.0), 1.35+.12*abs(math.sin(u*6))*(an < 1), .42); yuz(ANNE, 'mutlu' if u > 2.0 else ('kapali' if kirp else 'acik'), 'gul')
        nk.energy = 0
    gorunur(AY, ad == 'gece'); SK.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.4 if ad == 'gece' else .1; zer = ad in ('dik','sabah','saril')
    for q, (o, x, y_, z, fz, h) in enumerate(ZER): o.hide_render = not zer; o.location = (x+.5*math.sin(t*h+fz), y_+.4*math.cos(t*h*.8+fz), 1+((z-1+t*h*.5) % 12))
    for k, v in kG.items(): kes(k, v)
    hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera((hx,hy,hz_), H, az, el_, fs, f); bpy.context.view_layer.update()

import addon_utils; addon_utils.enable('cycles')
sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = 12; c.use_adaptive_sampling = True; c.adaptive_threshold = .07
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 64
c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; sc.render.use_persistent_data = True; sc.view_settings.view_transform = 'Khronos PBR Neutral'
if FOTO:                                             # Pıtır'ın fotoğrafı: dağınık ve sade arka planla
    sc.render.resolution_x = sc.render.resolution_y = 720; sc.render.image_settings.file_format = 'PNG'; c.samples = 16; mod('sabah'); IS['ana'].energy = 3300; koy(BZ, 0, 0, 0, 1, .18)
    for o, _, _, _, _, _ in ZER: o.hide_render = True
    for q, a in ((1, KAR), (2, FON)): goster(BZ, a); kamera((0,0,4.75), 12.5, 4, 5, 12); sc.render.filepath = os.path.join(DOK, f'foto{q}.png'); bpy.ops.render.render(write_still=True)
    sys.exit()
sc.render.resolution_x, sc.render.resolution_y = 720, 1280; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 96
sc.render.resolution_percentage = int(os.environ.get('RD_OLCEK', 100)); os.makedirs(OUT, exist_ok=True)
for i in ([int(k) for k in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(N)):
    y = os.path.join(OUT, f'{i:05d}.jpg')
    if len(sys.argv) <= 3 and os.path.exists(y): continue
    durum(i); sc.render.filepath = y; bpy.ops.render.render(write_still=True)
