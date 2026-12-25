"""Işığı Saklayan Değnek: karanlıktan korkan Can, babasıyla karanlıkta parlayan bir değnek basar, sonra onu kardeşine verir (Blender/Cycles).
Kullanım: python degnek.py <doku_klasörü> <kare_klasörü> [kare,kare,...]      RD_OLCEK: deneme için render yüzdesi.
Doku klasörü: outfit800.ttf, degnek.png (marka/cizim-degnek.png), tv.png (marka/cizim-tv-buyucu.png). Karakterler, büyücü ve değnek özgündür.
"""
from karakter import *
OUT = sys.argv[2]; FPS = 24; PI = math.pi
T = dict(yatak=0, izle=4.4, dal=7.0, ciz=10.0, baski=13.2, sonuk=20.8, parla=25.2, kork=32.4, yuru=36.2, ver=40.2, son=46.6)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]; random.seed(8)
CAN = insan('can', .82, '#4C86C6', '#FFD27A', '#33211A', 'kerem'); BABA = insan('baba', 1.12, '#B4573F', '#F1E3CB', '#3A251A', 'genc', TEN2); ELA = insan('ela', .64, '#F08FA6', '#FFF1DC', '#8A5432', 'deniz')
CER = mat('cerceve', '#F1ECE0', 0, .5); AH = ahsap('ahsap', '#7A4A2C', '#B07C50'); ZEM = ahsap('zemin', '#A9754A', '#C99763'); YD = 5.2; KRM = mat('kar', '#F4F7FC', 0, .85)
def gok_mat(ad, alt, ust, guc, z0, z1):
    m = mat(ad, '#000000', 0, .9); nt = m.node_tree; ge = nt.nodes.new('ShaderNodeNewGeometry'); s = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = z0; mr.inputs['From Max'].default_value = z1
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; p = nt.nodes['Principled BSDF']; mx.inputs[6].default_value = srgb(alt); mx.inputs[7].default_value = srgb(ust); p.inputs['Emission Strength'].default_value = guc
    for a, b in ((ge.outputs['Position'], s.inputs[0]), (s.outputs[2], mr.inputs['Value']), (mr.outputs[0], mx.inputs[0]), (mx.outputs[2], p.inputs['Emission Color'])): nt.links.new(a, b)
    return m, mx.inputs[6], mx.inputs[7], p.inputs['Emission Strength']
def duzlem(m, w, h, loc, ata=None, rot=DIK):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0,0,0), rotation=rot); bpy.context.object.scale = (w,h,1); o = son(m, False); o.location = loc; o.parent = ata; return o
def isik_bul(ad, renk, guc): return mat(ad, renk, 0, .8, em=renk, guc=guc)
# ---------- EV
EV = bos('ev'); SAL = bos('salon', EV); DUV = mat('duvar', '#E7CDB4', 0, .9); LAMB = mat('lambri', '#C98F6B', 0, .7)
kutu(ZEM, (70,50,1), (0,-10,-.5), bev=.1).parent = EV; kutu(DUV, (70,.5,40), (0,YD+.3,18), bev=0).parent = EV; birles([kutu(LAMB, (70,.3,3.0), (0,YD-.02,1.5), bev=.05), kutu(CER, (70,.5,.3), (0,YD-.12,3.1), bev=.08)], 'lambri', EV)
GOK, GALT, GUST, GGUC = gok_mat('gok', '#FFFFFF', '#A9D2F2', 1, 7, 15)
def pencere(ata, cx, cz, w, h, gok, y):
    birles([kutu(CER, (w+1,.8,.6), (cx,y,cz-h/2-.2)), kutu(CER, (w+1,.8,.6), (cx,y,cz+h/2+.2)), kutu(CER, (.6,.7,h+.3), (cx-w/2-.2,y,cz)), kutu(CER, (.6,.7,h+.3), (cx+w/2+.2,y,cz)), kutu(CER, (.26,.5,h), (cx,y,cz), bev=.05), kutu(CER, (w,.42,.24), (cx,y,cz+.6), bev=.05), kutu(CER, (w+2,1.5,.35), (cx,y-.4,cz-h/2-.65)), kutu(KRM, (w,.4,.4), (cx,y-.05,cz-h/2+.2), bev=.18)], 'pencere', ata)
    duzlem(gok, w, h, (cx,y-.02,cz), ata)
pencere(EV, -8.6, 10.6, 5, 5.8, GOK, YD-.1)
KLT = mat('koltuk', '#5C8F8A', 0, .95); HAL_ = mat('hali', '#C7514F', 0, .98); HAL2 = mat('hali2', '#FFF1DC', 0, .98)
birles([kutu(KLT, (7.5,3.0,1.7), (4.2,3.4,1.2), bev=.4), kutu(KLT, (7.5,1.1,4.0), (4.2,4.5,2.6), bev=.45), kutu(KLT, (1.2,3.2,2.7), (.6,3.4,1.6), bev=.4), kutu(mat('ysk','#F2B544',0,.95), (2.0,.8,1.9), (2.6,3.4,3.0), (-.25,.2,0), bev=.35)], 'koltuk_g', SAL)
birles([koni(HAL_, 5.6, 5.6, .1, (0,-1.2,.05), v=80), tor(HAL2, 5.0, .07, (0,-1.2,.09), seg=80), tor(HAL2, 4.5, .05, (0,-1.2,.09), seg=80)], 'hali_g', SAL)
for q, (x, z, c) in enumerate(((2.0,10.6,'#F2A79B'),(4.6,11.6,'#8FCBB8'),(4.3,8.9,'#F7CF7A'))): kutu(CER, (2.0,.2,2.2), (x,YD-.05,z), bev=.08).parent = EV; kure(mat(f'tb{q}', c, 0, .8), .62, (x,YD-.2,z), (1,.08,1), seg=24).parent = EV
AMP = ['#FFC76B','#FF9A5A','#FFE2A8']; pts = [(-13+26*i/64, YD-.35, 15.6-1.3*(1-(2*((i/64*4)%1)-1)**2)) for i in range(65)]; boru(KOYU, pts, .04, kapak=False).parent = EV
for i in range(16): p = pts[i*4+2]; kure(isik_bul(f'am{i}', AMP[i%3], 4), .15, (p[0],p[1]-.1,p[2]-.22), seg=14).parent = EV
MSA = bos('masa_o', EV); birles([kutu(AH, (14,5.8,.35), (0,-6.5,2.3), bev=.1)] + [koni(AH, .2, .26, 2.2, (sx*6.2,-6.5+sy*2.2,1.1)) for sx in (-1,1) for sy in (-1,1)], 'masa', MSA)
# kâğıt ve çizim
DEF = bos('kagit_o', None, (0,-6.4,2.5)); PW, PH = 3.3, 4.03; kutu(mat('kgt', '#FBF7EC', 0, .9), (PW+.1,PH+.1,.05), (0,0,0), bev=.01).parent = DEF
def cizim_mat():
    m = resim_mat('ciz', os.path.join(DOK, 'degnek.png'), .9); nt = m.node_tree; L = nt.links; nn = nt.nodes.new; p = nt.nodes['Principled BSDF']; t = [n for n in nt.nodes if n.type == 'TEX_IMAGE'][0]
    uv = nn('ShaderNodeTexCoord'); s = nn('ShaderNodeSeparateXYZ'); L.new(uv.outputs['UV'], s.inputs[0]); si = nn('ShaderNodeMath'); si.operation = 'SINE'; mu = nn('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 21; L.new(s.outputs[0], mu.inputs[0]); L.new(mu.outputs[0], si.inputs[0])
    ma = nn('ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = .022; L.new(si.outputs[0], ma.inputs[0]); L.new(s.outputs[1], ma.inputs[2])
    gt = nn('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; L.new(ma.outputs[0], gt.inputs[0]); mx = nn('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = srgb('#FBF7EC'); L.new(gt.outputs[0], mx.inputs[0]); L.new(t.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], p.inputs['Base Color']); return m, gt.inputs[1]
CZM, CZE = cizim_mat(); bpy.ops.mesh.primitive_plane_add(size=1); bpy.context.object.scale = (PW,PH,1); SYF = son(CZM, False); SYF.parent = DEF; SYF.location = (0,0,.032)
def kol_on(ad, kumas, ten, uclar, kalem=False, r=.33):       # el (0,0,0) çevresinde, kadraja giren kol
    A = bos(ad); g = [kure(ten, .4, (0,0,0), (1.05,1,.85), seg=28), boru(kumas, uclar, r), tor(kumas, r*.95, .1, tuple(Vector(uclar[0])*.92), tuple((Vector(uclar[1])-Vector(uclar[0])).to_track_quat('Z','Y').to_euler()), 28)]
    for q in range(3): g.append(kure(ten, .15, (-.28+.12*q,.3,-.05-.05*q), (1,1.2,1), seg=14))
    if kalem: u = Vector((.42,-.5,1)).normalized(); b = Vector((-.32,.4,-.42)); g += [boru(TUR, [tuple(b+u*.3),tuple(b+u*1.75)], .11), koni(TEN, .02, .11, .3, tuple(b+u*.15), tuple(u.to_track_quat('Z','Y').to_euler()), 16)]
    birles(g, ad+'_g', A); return A

# ---------- DEĞNEK: +x yönünde uzanır, sap 0'ın çevresinde; karanlıkta parlayan filament
PRF = [(-.78,0),(-.76,.12),(-.66,.2),(-.52,.225),(-.36,.17),(-.18,.155),(.0,.17),(.2,.2),(.36,.235),(.46,.235),(.5,.16),(.62,.15),(.68,.19),(.74,.15),(.86,.145),(1.6,.125),(2.35,.105),(2.42,.135),(2.52,.15),(2.62,.135),(2.68,.07),(2.7,0)]
def degnek(ad, grup=None, lh=.05):
    P = baski(ad+'p', '#DDE8C6', grup, .42, lh=lh, em='#5BFF8E'); O = baski(ad+'o', '#F26B2A', grup, .36, lh=lh); A = bos(ad)
    o = torna(P, [(r, x) for x, r in PRF], 40); o.rotation_euler = (0,PI/2,0); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; o = son(None)
    sar = [(-.68+1.0*k/40, .2*math.cos(k*.47), .2*math.sin(k*.47)) for k in range(41)]
    h = [o, boru(O, sar, .042, 8), tor(O, .15, .05, (.62,0,0), (0,PI/2,0), 32), tor(O, .145, .04, (.8,0,0), (0,PI/2,0), 32)]
    birles(h, ad+'_g', A); return A, P.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
DGN, DGE = degnek('degnek'); BSD, BSE = degnek('basilan', 'bas', .035)
gl = bpy.data.lights.new('parilti', 'POINT'); gl.shadow_soft_size = .45; gl.color = srgb('#B6FFCB')[:3]; PAR = bpy.data.objects.new('parilti', gl); sc.collection.objects.link(PAR)
HM, HG = hale_mat('hale', '#4DFF8A', .5); bpy.ops.mesh.primitive_plane_add(size=2); HAL = son(HM, False); HAL.visible_shadow = False; HAL.visible_diffuse = False; HAL.visible_glossy = False
DAL = bos('dal'); birles([boru(mat('dalm', '#7A4F30', 0, .9), [(-.7,0,0),(.1,.04,.03),(.9,-.05,.06),(1.7,.05,-.02),(2.5,-.02,.09)], .1), boru(mat('dalm2', '#7A4F30', 0, .9), [(.95,-.05,.06),(1.3,.1,.42)], .06), kure(mat('yaprak', '#6FA052', 0, .8), .2, (1.42,.12,.58), (.6,.25,1.1), (0,.6,0), seg=16)], 'dal_g', DAL)
def elde(o, P, s, rot=(0,0,-PI/2), boy=1.18):                # değneği P'nin s elinde tut (kol yerelinde -y ucu)
    o.parent = P[2][s]; o.matrix_parent_inverse = Matrix(); o.location = (s*.53,-.3,-2.12); o.rotation_euler = rot; o.scale = (boy,)*3
def serbest(o, loc, rot, s): o.parent = None; o.matrix_parent_inverse = Matrix(); o.location = loc; o.rotation_euler = rot; o.scale = (s,)*3
# ---------- YATAK ODASI (Can ve Ela; duvar, yorgan rengi sahnede değişir)
ODA = bos('oda'); ODV = mat('odv', '#7F95C4', 0, .9); YOR = mat('yorgan', '#3F6FB5', 0, .95); YLD = mat('yildiz', '#FFD978', 0, .8); YAS = mat('yastik', '#FFF6EA', 0, .95); BLK = mat('karyola', '#D9A873', 0, .5); HLO = mat('halo_', '#F1D9B0', 0, .98)
RNK = lambda m: m.node_tree.nodes['Principled BSDF'].inputs['Base Color']
kutu(ZEM, (60,50,1), (0,-10,-.5), bev=.1).parent = ODA; kutu(ODV, (60,.5,40), (0,YD+.3,18), bev=0).parent = ODA; birles([kutu(CER, (60,.3,1.1), (0,YD-.02,.55), bev=.05)], 'supur', ODA)
birles([koni(HLO, 4.4, 4.4, .1, (0,-5.2,.05), v=80), tor(mat('halk', '#F2A65A', 0, .98), 3.9, .07, (0,-5.2,.09), seg=80)], 'odahali', ODA)
OG, OALT, OUST, OGUC = gok_mat('odagok', '#33508F', '#14224A', 1, 3.5, 9)
PEN = bos('pen', ODA); pencere(PEN, 0, 7.0, 3.4, 4.2, OG, YD-.1); AY = kure(isik_bul('ay', '#FFF3CF', 2.2), .42, (.85,YD-.17,8.2), (1,.06,1), seg=28); AY.parent = PEN
birles([kure(isik_bul('yil', '#FFFFFF', 2), .045, (x,YD-.17,z), (1,.3,1), seg=8) for x, z in ((-1.2,8.5),(-.6,7.9),(-1.3,6.6),(.5,7.0),(1.3,6.9),(-.5,8.9),(.4,5.6))], 'yil_g', PEN)
YTK = bos('ytk', ODA); birles([kutu(BLK, (6.0,.5,5.2), (0,4.7,2.6), bev=.4), kutu(BLK, (6.0,7.6,1.2), (0,1.0,.95), bev=.2), kutu(YAS, (5.6,7.2,.9), (0,1.0,1.7), bev=.35), kutu(YAS, (3.6,1.0,2.3), (0,4.0,3.2), (-.25,0,0), bev=.45)]+[kure(BLK, .34, (s*2.8,4.7,5.3), seg=24) for s in (-1, 1)], 'ytk_g', YTK)
def yildiz(m, r, loc, rot):
    v = [(rr_*math.sin(k*PI/5), 0, rr_*math.cos(k*PI/5)) for k in range(10) for rr_ in [r if k % 2 == 0 else r*.5]]; me = bpy.data.meshes.new('yl'); me.from_pydata(v, [], [tuple(range(10))]); o = bpy.data.objects.new('yl', me); sc.collection.objects.link(o); me.materials.append(m); o.location = loc; o.rotation_euler = rot
    bpy.context.view_layer.objects.active = o; o.select_set(True); md = o.modifiers.new('s', 'SOLIDIFY'); md.thickness = .05; bpy.ops.object.modifier_apply(modifier='s'); return o
birles([kutu(YOR, (6.3,5.6,1.5), (0,-.35,2.1), bev=.6), kutu(YOR, (6.3,.7,2.6), (0,-3.0,1.45), bev=.3), kure(YOR, 1.5, (0,1.3,2.0), (1.55,1.0,.85))]+[yildiz(YLD, .3, (x,-3.37,z), (0,q,0)) for x, z, q in ((-2.2,1.9,.2),(-.8,1.1,.5),(.6,2.0,0),(1.9,1.2,.3))]+[yildiz(YLD, .32, (x,y,2.87), (-PI/2,0,q)) for x, y, q in ((-1.9,-.6,.3),(1.7,-1.0,.8),(-.2,-1.5,.1))], 'yorgan_g', YTK)
ELK = {(P, s): kure(t, .36*b, seg=24) for P, t, b in (('can',TEN,1),('ela',TEN,.85)) for s in (-1, 1)}          # yorganı tutan eller
KOM = bos('komodin', ODA); birles([kutu(AH, (2.0,1.8,2.2), (0,0,1.1), bev=.14), kutu(CER, (1.6,.1,.75), (0,-.92,1.5), bev=.05), kutu(CER, (1.6,.1,.75), (0,-.92,.62), bev=.05), kure(TUR, .12, (0,-1.02,1.5), seg=14), kure(TUR, .12, (0,-1.02,.62), seg=14)], 'kom_g', KOM)
ABJ = mat('abajur', '#FFD9A0', 0, .8, em='#FFB45E', guc=1); ABG = ABJ.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
LMP = bos('lamba_o', KOM, (0,0,2.2)); birles([koni(TUR, .42, .32, .14, (0,0,.07)), koni(CER, .09, .09, .8, (0,0,.5)), torna(ABJ, [(.78,.75),(.8,.78),(.5,1.65),(.47,1.65),(.76,.75)])], 'lmp_g', LMP)
# ---------- TELEVİZYON (duvarda), KORİDOR
TVO = bos('tvo', EV); TVM = resim_mat('tvm', os.path.join(DOK, 'tv.png'), .5, 1.6); TVG = TVM.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
birles([kutu(KOYU, (7.0,.4,4.6), (0,YD-.5,6.0), bev=.15), kutu(AH, (8.4,2.0,1.9), (0,YD-1.2,1.15), bev=.15), kutu(KOYU, (.6,.3,1.6), (0,YD-.5,3.0), bev=.05)], 'tv_g', TVO); duzlem(TVM, 6.6, 4.125, (0,YD-.72,6.0), TVO)
KOR = bos('koridor'); KDV = mat('kdv', '#8C86B4', 0, .9); kutu(ZEM, (14,60,1), (0,0,-.5), bev=.1).parent = KOR
birles([kutu(KDV, (.5,40,13), (s*4.0,4,6.5), bev=0) for s in (-1, 1)]+[kutu(KDV, (9,.5,13), (0,16.3,6.5), bev=0)]+[kutu(CER, (.3,40,1.0), (s*3.7,4,.5), bev=.05) for s in (-1, 1)], 'kor_d', KOR)
birles([kutu(CER, (.3,3.6,8.2), (s*3.68,y,4.1), bev=.1) for s, y in ((-1,1.5),(1,6.5),(-1,11))]+[kutu(BLK, (.34,2.9,7.6), (s*3.62,y,3.8), bev=.12) for s, y in ((-1,1.5),(1,6.5),(-1,11))]+[kure(ALTIN, .2, (s*3.3,y-1.1,3.7), seg=16) for s, y in ((-1,1.5),(1,6.5),(-1,11))]+[kutu(CER, (.2,1.8,2.3), (s*3.68,y,6.6), bev=.08) for s, y in ((1,.4),(-1,6.0),(1,11.5))], 'kor_k', KOR)
KPN = bos('kpen', KOR, (0,11.1,0)); pencere(KPN, 0, 7.4, 3.6, 4.6, OG, YD-.1); kutu(mat('yolluk', '#A84A5A', 0, .98), (3.4,34,.08), (0,1,.04), bev=.02).parent = KOR
KM = bpy.data.materials['cank']; EK = kol_on('el_ciz', KM, TEN, [(.25,-.35,.12),(1.1,-1.7,.75),(1.9,-3.6,1.6)], True)
# baskı üstündeki kesit kapağı (yatık değneğin dolu görünmesi için)
KPX = np.linspace(-.78, 2.7, 90); KPR = np.interp(KPX, [p[0] for p in PRF], [p[1] for p in PRF]); km = bpy.data.meshes.new('kapak'); km.from_pydata([(0,0,0)]*180, [], [(2*k,2*k+2,2*k+3,2*k+1) for k in range(89)]); KPM = mat('kpm', '#DDE8C6', 0, .5, em='#5BFF8E'); km.materials.append(KPM); KPK = bpy.data.objects.new('kapak', km); sc.collection.objects.link(KPK); KPK.parent = BSD
def kapak(h):                                                # h: eksene göre yükseklik (yerel)
    w = np.sqrt(np.maximum(0, KPR**2-h*h)); v = np.zeros((180,3)); v[0::2,0] = v[1::2,0] = KPX; v[0::2,1] = -w; v[1::2,1] = w; v[:,2] = h-.002; km.vertices.foreach_set('co', v.reshape(-1).astype(np.float32)); km.update()
# ---------- ışık
IS = dict(ana=alan('ana', (-13,-15,16), (0,-2,3), 9, 12), dolgu=alan('dolgu', (13,-20,9), (0,-2,4), 18, 18), arka=alan('arka', (8,3.5,15), (0,-4,3), 5, 6)); IS0 = {k: bpy.data.objects[k].location.copy() for k in IS}
nk = bpy.data.lights.new('nokta', 'POINT'); nk.shadow_soft_size = .8; NOK = bpy.data.objects.new('nokta', nk); sc.collection.objects.link(NOK)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']
MOD = {'karan': dict(ana=(900,'#8FA3E6'), dolgu=(980,'#8F94D0'), arka=(1700,'#7C9BF0'), bg=(.26,'#55629E'), gok=('#33508F','#14224A',1.0)),
 'lambali': dict(ana=(2300,'#FFC790'), dolgu=(1000,'#D9B9C0'), arka=(1500,'#FFB98A'), bg=(.36,'#8F84A8'), gok=('#33508F','#14224A',1.0)),
 'tv': dict(ana=(950,'#A9A4E6'), dolgu=(700,'#B49AD8'), arka=(1300,'#8F9CF0'), bg=(.3,'#6A66A8'), gok=('#2C437A','#14224A',.8)),
 'yuva': dict(ana=(2500,'#FFCB98'), dolgu=(1100,'#D9B9C0'), arka=(1900,'#FFB98A'), bg=(.38,'#8F84A8'), gok=('#3D5A9A','#182A58',.9)),
 'gece': dict(ana=(1500,'#A8B0DE'), dolgu=(1200,'#C4AFC8'), arka=(2000,'#8FA4E6'), bg=(.34,'#6C76A8'), gok=('#2C437A','#14224A',.8))}
def kar_mod(a, b, k):                                        # iki ışık düzeni arasında geçiş
    A, B_ = MOD[a], MOD[b]; f = lambda p, q: p+(q-p)*k; r = lambda x, y: tuple(f(p, q) for p, q in zip(srgb(x), srgb(y)))
    for n_ in IS: IS[n_].energy = f(A[n_][0], B_[n_][0]); IS[n_].color = r(A[n_][1], B_[n_][1])[:3]; bpy.data.objects[n_].location = IS0[n_]
    BG.inputs[1].default_value = f(A['bg'][0], B_['bg'][0]); BG.inputs[0].default_value = r(A['bg'][1], B_['bg'][1])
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
YOL = dict(yatak=[(0,0,1.0,2.15,6.4,-6,12,8),(1.8,0,1.0,2.2,7.2,-4,12,9),(4.4,-.3,1.4,3.1,12.6,2,11,16)],
           izle=[(0,.1,2,4.3,11.6,-5,7,12),(2.6,.0,2,4.5,10.4,0,7,12)],
           dal=[(0,.1,-1.2,2.2,9.4,-10,8,9),(3.0,.1,-1.2,2.3,8.2,2,8,9)],
           ciz=[(0,0,-7.1,2.5,7.8,0,76,14),(3.2,0,-7.0,2.5,7.0,0,74,14)],
           baski=[(0,0,-6.6,3.1,5.2,-14,22,5),(2.6,0,-6.6,3.3,5.0,-6,18,5),(4.6,-.1,-4.8,4.6,11.8,4,8,5),(7.6,-.1,-4.8,4.6,11.2,7,8,6)],
           sonuk=[(0,.1,-5.6,2.3,9.0,-8,8,10),(4.4,0,-5.6,2.4,7.6,3,8,8)],
           parla=[(0,.35,-5.4,2.9,12.6,8,8,14),(2.0,.25,-5.4,2.9,11.8,3,8,14),(4.4,.15,-5.4,2.9,11.4,0,8,12),(7.2,-.15,-5.4,3.0,10.2,-5,8,12)],
           kork=[(0,.2,1.4,3.6,12.4,4,10,16),(3.8,0,1.2,2.6,8.4,-3,12,10)],
           yuru=[(0,0,0,2.7,10.6,3,6,9),(4.0,0,0,2.6,8.6,-3,6,8)],
           ver=[(0,0,-5.4,2.2,9.8,6,8,14),(2.6,.1,-5.4,2.1,9.0,0,8,12),(6.4,.3,-5.4,2.2,8.6,-6,8,12)])
HEP = [CAN[0], BABA[0], ELA[0], YAZ, BSD, DGN, DAL, EV, ODA, KOR, DEF, EK, HAL]+list(ELK.values())
def goster(*L):
    for o in HEP: gorunur(o, False)
    for o in L: gorunur(o, True)
    for o in (DAL, DGN): gorunur(o, o in L)                 # kola bağlı nesneler karakterle birlikte açılmasın
def otur(P, x, y, t, bas=(0,0,0), k=(-1.12,-1.12), z=0., rz=0., kz=0., eg=0.):
    P[0].location = (x, y, z); P[0].rotation_euler = (eg, .012*math.sin(t*1.9+x), rz); P[1].rotation_euler = bas
    for q, a in zip((-1,1), k): P[2][q].rotation_euler = (a, -q*.12, -q*kz)

def oda_renk(d, y): RNK(ODV).default_value = srgb(d); RNK(YOR).default_value = srgb(y)
def lamba(g, yer=None): ABG.default_value = 2.6*g+.02; nk.energy = 260*g; nk.color = srgb('#FFC078')[:3]; NOK.location = yer or (KOM.location+Vector((0,-.1,3.6)))
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); kG = {k: 999 for k in KESIM}; nk.energy = 0; NOK.location = (0,-5,6); f = None; kay = Vector(); glo = 0; dgn = None
    kirp = (t % 3.1) < .12; pk = (t % 2.7) < .11; OALT.default_value, OUST.default_value, OGUC.default_value = srgb('#33508F'), srgb('#14224A'), 1.0; KOM.location = (4.3,3.9,0); PEN.location = (-3.9,0,0)
    if ad == 'yatak':
        mod('karan'); goster(ODA, CAN[0], ELK['can',-1], ELK['can',1]); oda_renk('#7F95C4','#3F6FB5'); lamba(0); b = ys((u-1.7)/.35)*(1-ys((u-2.6)/.35)); b2 = ys((u-3.0)/.35); tit = .012*math.sin(u*41)
        kac = ys((u-3.3)/.5); otur(CAN, tit, 2.7, t, (.05+.1*kac,0,.5*b-.55*b2+.1*math.sin(u*.9)), z=-.72-.75*kac); yuz(CAN, 'kapali' if .55 < u < .68 or 2.75 < u < 2.86 else 'saskin', 'uz', 'kas_uz')
        for s in (-1, 1): ELK['can',s].location = (s*.72+tit, 1.0, 3.12-.02*kac); ELK['can',s].scale = (1,.9,.85)
    elif ad == 'izle':
        mod('tv'); goster(EV, CAN[0], BABA[0]); gorunur(SAL, False); gorunur(MSA, False); TVG.default_value = 1.55+.12*math.sin(t*7)+.08*math.sin(t*17); nk.energy = 420+60*math.sin(t*7); nk.color = srgb('#B79BFF')[:3]; NOK.location = (0,2.6,6.0); h = .16*abs(math.sin(u*5))*ys((u-1.2)/.3)
        otur(CAN, -1.45, -.6, t, (-.22,.05*math.sin(u*2),.1), (-.2,-.2), z=h-.5, rz=PI-.1); yuz(CAN); otur(BABA, 1.95, -.3, t, (-.12,.04,.12), (-.1,-.1), z=-2.0, rz=PI+.1); yuz(BABA)
    elif ad == 'dal':
        mod('tv'); goster(EV, CAN[0], DAL); gorunur(TVO, False); gorunur(MSA, False); fl = .8+.2*math.sin(t*7)+.1*math.sin(t*17); nk.energy = 330*fl; nk.color = srgb('#B9A2FF')[:3]; NOK.location = (0,-7.5,5); e = ys((u-1.55)/.45)
        sal = math.sin(u*8.5)*(1-ys((u-1.15)/.35)); elde(DAL, CAN, 1); otur(CAN, -.05, -1.2, t, (.02+.16*e,.03,.30*sal*.4+.30*e), (-.35,-1.5), rz=.05); CAN[2][1].rotation_euler = (-1.5+.34*sal+.05*e, 0, -.12+.4*sal+.22*e)
        yuz(CAN, 'kapali' if kirp or 2.2 < u < 2.33 else ('mutlu' if u < 1.1 else 'acik'), 'konus' if u < 1.1 else ('uz' if u > 1.7 else 'o'), 'kas_uz' if u > 1.7 else None)
    elif ad == 'ciz':
        mod('yuva'); goster(EV, DEF, EK); gorunur(SAL, False); gorunur(TVO, False); nk.energy = 120; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (-2.5,-8,6.5); p = cl((u+.2)/2.6); e = .97-.94*p; CZE.default_value = e if p < 1 else -1; lx = .42*math.sin(u*11)*(1-.35*abs(2*p-1)); git = ys((u-2.45)/.35)
        EK.location = (lx*PW+.32, -6.4+(e-.5)*PH-.4-git*1.2, 2.95+.03*abs(math.sin(u*22)))
    elif ad == 'baski':
        mod('gece'); goster(EV, YAZ, BSD, CAN[0], BABA[0]); gorunur(SAL, False); gorunur(TVO, False); ks = .33; b0 = 2.48; YAZ.scale = (ks,)*3; YAZ.location = (0,-6.5,b0); by = b0+2.3*ks; s = .86; r_ = .235; p = cl(.05+u/5.4); h = -r_+2*r_*p; ty = .9*math.sin(u*4.6)*(1-ys((u-5.1)/.4)); TAB.location.y = ty
        BSD.location = (-.82,-6.6+ty*ks,by+r_*s); BSD.scale = (s,)*3; BSD.rotation_euler = (0,0,.05); L_ = by+(h+r_)*s; kG['bas'] = L_ if p < 1 else 999; kapak(min(h, r_)); BSE.default_value = KPM.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .10
        KOP.location.z = (L_-b0)/ks+1.42+3.4*ys((u-5.2)/.8); xk = 3.3*math.sin(u*5.3)*(p < 1); YK.location.x = xk; nk.energy = 105; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (xk*ks,-7.8,L_+1.1)
        otur(CAN, -1.75, -2.7, t, (.24+.03*math.sin(u*2),.05,.2), (-.9,-.9), .1, .16); yuz(CAN, 'mutlu' if u > 5.2 else ('kapali' if kirp else 'saskin'), 'gul'); otur(BABA, 2.35, -.6, t, (.24,-.06,-.12), (-.7,-.5), -.55, -.16); yuz(BABA, 'mutlu' if u > 5.6 else ('kapali' if (t+1.2) % 3 < .12 else 'acik'), 'gul'); f = (0,-6.5+2.8*ys((u-2.6)/1.8),3.6+.6*ys((u-2.6)/1.8))
    elif ad == 'sonuk':
        k = ys((u-1.25)/.12); kar_mod('lambali', 'karan', k); goster(ODA, CAN[0], DGN); oda_renk('#7F95C4','#3F6FB5'); KOM.location = (2.35,-4.9,0); lamba(1-k); e = ys((u-2.3)/.7); a = ys((u-.15)/.6)
        elde(DGN, CAN, -1); otur(CAN, -.35, -5.4, t, (.05+.26*e,.05*e,-.12*e), (-1.55+.35*e,-.4), rz=.08+.1*(1-k)); CAN[2][1].rotation_euler = (-.55-.95*a*(1-ys((u-1.45)/.4)), 0, .55*a*(1-ys((u-1.45)/.4))); CAN[1].rotation_euler.z += .35*a*(1-ys((u-1.35)/.3))
        yuz(CAN, 'kapali' if kirp else ('mutlu' if u < .9 else 'saskin' if u < 2.4 else 'acik'), 'gul' if u < 2.0 else 'uz', 'kas_uz' if u > 2.4 else None); dgn = DGN
    elif ad == 'parla':
        k = ys((u-4.4)/.12); kar_mod('lambali', 'karan', k); goster(ODA, CAN[0], BABA[0], DGN); oda_renk('#7F95C4','#3F6FB5'); KOM.location = (.62,-5.6,0); lamba(1-k); y_ = ys((u-1.3)/.7); kl = ys((u-5.0)/.7); e = ys((u-4.4)/.35)
        elde(DGN, CAN, 1); otur(CAN, -1.65, -5.2, t, (.12*(1-e)-.12*kl,.05,.32*(1-e)+.05*kl), (-.45-.7*kl,-1.35), rz=.1, eg=.02); CAN[2][1].rotation_euler = (-1.25-.45*kl, 0, .50*y_-.42*kl); yuz(CAN, 'mutlu' if u > 5.7 else 'saskin' if u > 4.4 else ('kapali' if kirp else 'acik'), 'konus' if u > 5.0 else ('o' if u > 4.4 else 'gul'))
        otur(BABA, 2.15, -3.7, t, (.22,-.05,-.35+.1*math.sin(u)), (-1.0,-.4), rz=-.28); yuz(BABA, 'mutlu' if u > 5.2 or .4 < u < 1.3 else ('kapali' if (t+1.2) % 3 < .12 else 'acik'), 'konus' if 1.8 < u < 3.6 and (u*3.2) % 1 < .55 else 'gul'); dgn = DGN; glo = .12*ys((u-2)/2)*(1-k)+(.35+.65*ys((u-4.5)/.8))*k
    elif ad == 'kork':
        sim = max([math.exp(-(u-q)*9)*(u >= q)*g for q, g in ((.25,1),(.42,.7),(2.35,.8))]); mod('karan'); goster(ODA, ELA[0], ELK['ela',-1], ELK['ela',1]); oda_renk('#B493BE','#C76B8C'); lamba(0); IS['arka'].energy += 9000*sim; IS['ana'].energy += 2600*sim; IS['ana'].color = srgb('#C9D6FF')[:3]; OGUC.default_value = 1+7*sim; OALT.default_value = srgb('#7E92D8') if sim > .1 else srgb('#33508F')
        ir = math.exp(-max(0,u-.3)*4)*(u > .3)+.6*math.exp(-max(0,u-2.4)*4)*(u > 2.4); tit = .014*math.sin(u*43); otur(ELA, tit, 2.55, t, (.1+.12*ir,.06*math.sin(u*2),.15*math.sin(u*1.3)-.2*ir), z=.28-.2*ir); yuz(ELA, 'kapali' if .35 < u < .8 or 2.45 < u < 2.8 else 'saskin', 'o' if u < 1.2 else 'uz', 'kas_uz')
        for s in (-1, 1): ELK['ela',s].location = (s*.62+tit, 1.0, 3.14); ELK['ela',s].scale = (1,.9,.85)
    elif ad == 'yuru':
        mod('karan'); IS['arka'].energy = 700; goster(KOR, CAN[0], DGN); y0 = 5.5-1.55*u; kay = Vector((0,y0,0)); fz = u*2*PI*1.45; sim = math.exp(-(u-1.7)*8)*(u >= 1.7); OGUC.default_value = 1+6*sim; tt = 1-ys((u-1.9)/.8)
        elde(DGN, CAN, 1); otur(CAN, .05*math.sin(fz/2), y0, t, (-.02,.05*math.sin(fz/2),.22*math.sin(u*2.6)*tt), (.25*math.sin(fz/2),-1.5), z=.1*abs(math.sin(fz/2))); CAN[0].rotation_euler.y = .05*math.sin(fz/2); CAN[2][1].rotation_euler = (-1.5+.05*math.sin(fz),0,.1)
        yuz(CAN, 'kapali' if kirp else ('saskin' if u < 1.95 else 'acik'), 'uz' if u < 1.95 else 'gul', 'kas_uz' if u < 1.95 else None); dgn = DGN; glo = 1; f = (0,y0-1,4)
    else:
        mod('karan'); goster(ODA, CAN[0], ELA[0], DGN); oda_renk('#B493BE','#C76B8C'); lamba(0); g = ys(u/.9); v = u >= 1.45; uz_ = ys((u-.6)/.7); sr = ys((u-2.6)/.8); kl = ys((u-1.5)/.6); w_ = math.sin(u*2.4)
        otur(CAN, -2.6+1.35*g+.28*sr, -5.3, t, (.22,.1*sr,.45), (-.6-.5*sr,-1.0), rz=.5+.25*sr, z=.08*abs(math.sin(u*7))*(u < .9), eg=.04); CAN[2][1].rotation_euler = (-1.05-.05*uz_-.25*sr, 0, .25*uz_+.45*sr)
        otur(ELA, 1.05-.42*sr, -5.55, t, (-.12-.05*kl,-.16*sr,-.5+.42*sr), (-1.25*uz_-.1,-.5-.75*kl), rz=-.45+.2*sr, z=.1*abs(math.sin(u*6))*(1.6 < u < 2.5))
        if v: elde(DGN, ELA, 1, boy=1.38); ELA[2][1].rotation_euler = (-1.45,.0,.12+.05*w_)
        else: elde(DGN, CAN, 1)
        yuz(CAN, 'mutlu' if u > 2.4 else ('kapali' if kirp else 'acik'), 'gul'); yuz(ELA, 'mutlu' if u > 2.5 else ('kapali' if pk else 'saskin'), 'konus' if 1.6 < u < 2.6 else ('uz' if u < .9 else 'gul'), 'kas_uz' if u < .9 else None); dgn = DGN; glo = 1
    if ad in ('ciz','baski'): gorunur(MSA, True)
    for k_, v_ in kG.items(): kes(k_, v_)
    hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera(Vector((hx,hy,hz_))+kay, H, az, el_, fs, f); bpy.context.view_layer.update()
    nef = 1+.05*math.sin(t*5); DGE.default_value = .02+1.5*glo*nef; gl.energy = 0; HAL.hide_render = True
    if glo > .01 and dgn: m_ = dgn.matrix_world; q = m_ @ Vector((1.7,0,0)); gl.energy = 185*glo*nef; bk = (cam.location-q).normalized(); PAR.location = q+Vector((-.1,-.7,0)); HAL.hide_render = False; HAL.location = q-bk*.6; HAL.rotation_euler = cam.rotation_euler; HAL.scale = (2.3,2.3,1); HG.default_value = .30*glo*nef
    bpy.context.view_layer.update()

import addon_utils; addon_utils.enable('cycles')
sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = 12; c.use_adaptive_sampling = True; c.adaptive_threshold = .07
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 64
c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; sc.render.use_persistent_data = True; sc.view_settings.view_transform = 'Khronos PBR Neutral'
sc.render.resolution_x, sc.render.resolution_y = 720, 1280; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 96
sc.render.resolution_percentage = int(os.environ.get('RD_OLCEK', 100)); os.makedirs(OUT, exist_ok=True)
for i in ([int(k) for k in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(N)[::-1 if os.environ.get('RD_TERS') else 1]):
    y = os.path.join(OUT, f'{i:05d}.jpg')
    if len(sys.argv) <= 3 and os.path.exists(y): continue
    durum(i); sc.render.filepath = y; bpy.ops.render.render(write_still=True)
