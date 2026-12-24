"""Ada'nın Yeni Arkadaşı: Ada, hiç konuşmayan yeni çocuğun çizdiği yalnız robotu basar (Blender/Cycles).
Kullanım: python arkadas.py <doku_klasörü> <kare_klasörü> [kare,kare,...]
Doku klasörü: outfit800.ttf, robot.png ve ikisi.png (marka/cizim-robot.png, marka/cizim-ikisi.png).  RD_OLCEK: deneme için render yüzdesi.
"""
from karakter import *
OUT = sys.argv[2]; FPS = 24
T = dict(sinif=0, ciz=5.2, defter=8.6, baski=13.6, sira=20.2, gul=25.0, iki=29.2, mer=34.4, son=41.5)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]; random.seed(21)

ADA = insan('ada', .82, '#FFC53D', '#F26B2A', '#6B3F25', 'ada'); KER = insan('kerem', .82, '#4C7FB8', '#F7F5F0', '#2B1E17', 'kerem', TEN2); ANNE = insan('anne', 1.12, '#E5484D', '#F7F5F0', '#5A3423', 'anne')
SF = [insan('s1', .8, '#8E5BB5', '#F7E3B0', '#C98A3C', 'deniz'), insan('s2', .84, '#3F9A5C', '#F7F5F0', '#6B3F25', 'kerem'), insan('s3', .8, '#E5736B', '#FFE3A8', '#2B1E17', 'deniz', TEN2)]
TOP = 3.1; DY = -3.3; KX, AX = 1.9, -1.9; OY = -.3; OZ = 1.0          # sıra üstü, oturma yerleri
RB, RK = robot('robot', 'robot'); CN = canavar('canavar', 'canavar'); CK = {s: bpy.data.objects[f'canavar_kol{s}'] for s in (-1, 1)}

# ---------- SINIF
SIN = bos('sinif_o'); YD = 9; ZEM = ahsap('zemin', '#A9754A', '#C99763'); SM = ahsap('sira_m', '#C08A56', '#D9A871', (1.6,.12,1)); BOYA = mat('sira_boya', '#4F8F8A', .1, .45)
DUV = mat('duvar', '#D9DCCF', 0, .9); LAMB = mat('lambri', '#8FB3AC', 0, .7); CER = mat('cerceve', '#F1ECE0', 0, .5); MTR = mat('mantar', '#B98A5A', 0, .95)
kutu(ZEM, (90,50,1), (0,-6,-.5), bev=.1).parent = SIN; kutu(DUV, (90,.5,60), (0,YD+.3,20), bev=0).parent = SIN
birles([kutu(LAMB, (90,.3,4.6), (0,YD-.02,2.3), bev=.05), kutu(CER, (90,.5,.3), (0,YD-.12,4.7), bev=.08)], 'lambri', SIN)
def sira(ad, x, y, w, sand):
    A = bos(ad, SIN, (x,y,0)); g = [kutu(SM, (w,3.2,.28), (0,0,TOP-.14), bev=.1), kutu(BOYA, (w-.7,2.4,.5), (0,.15,TOP-.55), bev=.08), kutu(BOYA, (w-.6,.14,1.3), (0,-1.05,TOP-1.2), bev=.05)]
    for sx in (-1, 1): g += [boru(BOYA, [(sx*(w/2-.35),-1.1,.15),(sx*(w/2-.35),-1.1,TOP-.3)], .13), boru(BOYA, [(sx*(w/2-.35),1.1,.15),(sx*(w/2-.35),1.1,TOP-.3)], .13)]
    for q in sand: g += [kutu(SM, (2.3,2.1,.22), (q,3.1,.95), bev=.08), kutu(SM, (2.3,.22,1.5), (q,4.2,3.0), (-.08,0,0), bev=.09)] + [boru(BOYA, [(q+sx*.95,4.1,.1),(q+sx*.95,4.15,3.2)], .09) for sx in (-1,1)] + [boru(BOYA, [(q+sx*.95,2.2,.1),(q+sx*.95,2.2,.9)], .09) for sx in (-1,1)]
    birles(g, ad+'_g', A); return A
sira('sira1', 0, DY, 8.4, (AX, KX)); sira('sira2', -5.9, 2.2, 6.4, (-1.5, 1.5)); sira('sira3', 7.2, 2.2, 6.4, (-1.5, 1.5))
def gok_mat(ad, alt, ust, guc, z0, z1):
    m = mat(ad, '#000000', 0, .9); nt = m.node_tree; ge = nt.nodes.new('ShaderNodeNewGeometry'); s = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = z0; mr.inputs['From Max'].default_value = z1
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; p = nt.nodes['Principled BSDF']; mx.inputs[6].default_value = srgb(alt); mx.inputs[7].default_value = srgb(ust); p.inputs['Emission Strength'].default_value = guc
    for a, b in ((ge.outputs['Position'], s.inputs[0]), (s.outputs[2], mr.inputs['Value']), (mr.outputs[0], mx.inputs[0]), (mx.outputs[2], p.inputs['Emission Color'])): nt.links.new(a, b)
    return m, mx.inputs[6], mx.inputs[7], p.inputs['Emission Strength']
def pencere(ata, cx, cz, w, h, gok):
    y = YD-.1; birles([kutu(CER, (w+1,.8,.6), (cx,y,cz-h/2-.2)), kutu(CER, (w+1,.8,.6), (cx,y,cz+h/2+.2)), kutu(CER, (.6,.7,h+.3), (cx-w/2-.2,y,cz)), kutu(CER, (.6,.7,h+.3), (cx+w/2+.2,y,cz)), kutu(CER, (.26,.5,h), (cx,y,cz), bev=.05), kutu(CER, (w,.42,.24), (cx,y,cz+1), bev=.05), kutu(CER, (w+2,1.5,.35), (cx,y-.4,cz-h/2-.65))], 'pencere', ata)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(cx,y-.02,cz), rotation=DIK); bpy.context.object.scale = (w,h,1); son(gok, False).parent = ata
GOK, GALT, GUST, GGUC = gok_mat('gok', '#FFFFFF', '#A9D2F2', 1, 7, 18); pencere(SIN, -10.2, 12.2, 6.4, 9.5, GOK)
PX_, PZ_ = 1.2, 11.4                                 # mantar pano
birles([kutu(MTR, (12.4,.2,7.2), (PX_,YD-.1,PZ_), bev=.03)] + [kutu(CER, (13.0,.4,.45), (PX_,YD-.15,PZ_+s*3.75), bev=.1) for s in (-1,1)] + [kutu(CER, (.45,.4,7.9), (PX_+s*6.4,YD-.15,PZ_), bev=.1) for s in (-1,1)], 'pano', SIN)
HRF = ['#F26B2A','#2F6FB5','#E5484D','#35905A','#E0A21B','#8E5BB5']
def kagit(ata, res, x, z, w, h, rz, y=YD-.24, renk='#FBF7EC'):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0,0,0), rotation=DIK); bpy.context.object.scale = (w,h,1); o = son(resim_mat('r'+res, os.path.join(DOK, res)) if res else mat('kgt', renk, 0, .9), False); A = bos('kagit', ata, (x,y,z)); A.rotation_euler.y = rz; o.parent = A
    kure(mat('raptiye', '#E5484D', 0, .3), .13, (0,-.08,h/2-.25), seg=14).parent = A; return A
PK = bos('pano_k', SIN)                             # sıradan sınıf resimleri
for q, (x, z, rz, c) in enumerate(((-3.4,12.9,.06,'#FFF3D6'),(-.4,13.1,-.05,'#E4F1F7'),(2.9,12.8,.04,'#FDE7E2'),(5.8,13.0,-.06,'#EAF4E2'))):
    A = kagit(PK, None, x, z, 2.3, 2.7, rz, renk=c); m1, m2 = (mat(f'pk{q}{k}', HRF[(q+k*2)%6], 0, .9) for k in (0,1))
    if q % 3 == 0: g = [kure(m1, .5, (0,-.03,.1), (1,.04,1), seg=20)] + [boru(m1, [(.68*math.cos(a),-.03,.1+.68*math.sin(a)),(.95*math.cos(a),-.03,.1+.95*math.sin(a))], .04) for a in np.arange(8)*math.pi/4]
    elif q % 3 == 1: g = [kutu(m1, (1.1,.03,.85), (0,-.03,-.45), bev=0), boru(m2, [(-.75,-.03,0),(0,-.03,.72),(.75,-.03,0)], .07), kutu(m2, (.28,.04,.45), (0,-.04,-.65), bev=0)]
    else: g = [kure(m1, .26, (.36*math.cos(a),-.03,.25+.36*math.sin(a)), (1,.06,1), seg=16) for a in np.arange(5)*2*math.pi/5] + [kure(m2, .2, (0,-.04,.25), (1,.1,1), seg=16), boru(mat('sap','#35905A',0,.9), [(0,-.03,-.2),(.05,-.03,-1.0)], .05)]
    birles(g, None, A)
YH = bos('hosgeldin', SIN)                          # panoda karşılama şeridi
for q, h in enumerate('HOŞ GELDİN'):
    if h != ' ': o = yazi(mat(f'h{q}', HRF[q%6], 0, .7), h, 1.3, .08, (0,0,0), 0); o.parent = YH; o.location = (PX_+(q-4.5)*1.12, YD-.3, 9.75+.09*math.sin(q*1.7)); o.rotation_euler.y = .07*math.sin(q*2.3)
CIFT = kagit(SIN, 'ikisi.png', PX_-1.2, 11.6, 6.4, 4.51, -.02, YD-.42)
raf = [kutu(SM, (5.6,1.6,.25), (12.2,8.0,z), bev=.05) for z in (5.6,8.6,11.6)]; rr = random.Random(3)
for z in (5.6,8.6,11.6):
    x = 9.8
    while x < 14.4: w = rr.uniform(.28,.5); h = rr.uniform(1.5,2.2); raf.append(kutu(mat('kitap', rr.choice(['#F26B2A','#2F6FB5','#C7514F','#5E9A72','#E0B04A','#F1ECE0']), 0, .7), (w,1.2,h), (x,7.8,z+.12+h/2), bev=.04)); x += w+.04
birles(raf, 'raf', SIN)
# defter: resim yukarıdan aşağı çizilerek belirir
DEF = bos('defter', None, (KX,DY+.1,TOP+.06)); KGT = mat('kagit', '#FBF7EC', 0, .9); PW, PH = 2.15, 2.63
birles([kutu(mat('kapak','#2F6FB5',0,.6), (4.7,2.95,.06), (0,0,-.02), bev=.02), kutu(KGT, (2.2,2.75,.05), (-1.14,0,.03), bev=.01), kutu(KGT, (2.2,2.75,.05), (1.14,0,.03), bev=.01)] + [tor(KROM, .09, .022, (0,-1.2+.2*i,.06), DIK, 16) for i in range(13)], 'defter_g', DEF)
def cizim_mat():
    m = resim_mat('ciz', os.path.join(DOK, 'robot.png'), .9); nt = m.node_tree; L = nt.links; nn = nt.nodes.new; p = nt.nodes['Principled BSDF']; t = [n for n in nt.nodes if n.type == 'TEX_IMAGE'][0]
    uv = nn('ShaderNodeTexCoord'); s = nn('ShaderNodeSeparateXYZ'); L.new(uv.outputs['UV'], s.inputs[0]); si = nn('ShaderNodeMath'); si.operation = 'SINE'; mu = nn('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 21; L.new(s.outputs[0], mu.inputs[0]); L.new(mu.outputs[0], si.inputs[0])
    ma = nn('ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = .022; L.new(si.outputs[0], ma.inputs[0]); L.new(s.outputs[1], ma.inputs[2])
    gt = nn('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; L.new(ma.outputs[0], gt.inputs[0]); mx = nn('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = srgb('#FBF7EC'); L.new(gt.outputs[0], mx.inputs[0]); L.new(t.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], p.inputs['Base Color']); return m, gt.inputs[1]
CZM, CZE = cizim_mat(); bpy.ops.mesh.primitive_plane_add(size=1, location=(0,0,0)); bpy.context.object.scale = (PW,PH,1); SYF = son(CZM, False); SYF.parent = DEF; SYF.location = (-1.14,0,.064); SYF.rotation_euler.z = math.pi
def kalem(renk):
    m = mat('kalem', renk, 0, .5); u = Vector((.42,.5,1)).normalized(); P = lambda d: tuple(u*d); a = koni(m, .02, .11, .3, (0,0,.15), v=16); b = koni(m, .11, .11, 1.5, (0,0,1.05), v=16); c = koni(BEYAZ, .115, .115, .5, (0,0,1.0), v=16); o = birles([a, b, c]); o.rotation_euler = u.to_track_quat('Z','Y').to_euler(); return son(None)
def kol_on(ad, kumas, ten, uclar, kal=None):         # kadraja giren kol: el (0,0,0) çevresinde
    A = bos(ad); g = [kure(ten, .4, (0,0,0), (1.05,1,.85), seg=28), boru(kumas, uclar, .33), tor(kumas, .3, .1, tuple(Vector(uclar[0])*.92), tuple((Vector(uclar[1])-Vector(uclar[0])).to_track_quat('Z','Y').to_euler()), 28)]
    if kal: k = kalem(kal); k.location = (-.28,-.36,-.42); g.append(k)
    for q in range(3): g.append(kure(ten, .15, (-.28+.12*q,-.3,-.12-.05*q), (1,1.2,1), seg=14))
    birles(g, ad+'_g', A); return A
KM_K, KM_A = bpy.data.materials['keremk'], bpy.data.materials['adak']
EK = kol_on('el_ciz', KM_K, TEN2, [(.25,.35,.12),(1.1,1.7,.75),(1.7,3.4,1.6)], '#F26B2A')
EA = kol_on('el_ada', KM_A, TEN, [(-.35,.2,.18),(-1.7,1.0,1.0),(-4.2,2.6,2.2)])
KUTU = bos('kalemler', None, (-1.55,DY-.35,TOP)); birles([boru(mat(f'pas{i}', HRF[i], 0, .5), [(.2*i-.5,-.05*i,.09),(.2*i-.62+.05*i,.95-.05*i,.09)], .085) for i in (0,1,3,4)], 'kalemler_g', KUTU)

# ---------- EV (gece)
EV = bos('ev'); DUG = mat('duvar_g', '#33446E', 0, .85); AH = ahsap('ahsap', '#6B4128', '#A87249'); kutu(AH, (80,40,1), (0,-6,-.5), bev=.1).parent = EV; kutu(DUG, (90,.5,60), (0,YD+.3,20), bev=0).parent = EV
GG, *_ = gok_mat('gece', '#3D5C9E', '#122046', 1.0, 7, 20); pencere(EV, 7.2, 13.2, 6.5, 9.5, GG); AY = mat('ay', '#FFF6DA', 0, .9, em='#FFF1C9', guc=2.2); kure(AY, .9, (8.6,YD-.2,15.8), (1,.06,1)).parent = EV
kagit(EV, 'robot.png', -3.6, 11.4, 4.6, 5.6, .05, YD-.05)
AMP = ['#FFC76B','#FF7A3C','#FFE2A8','#FF9C94']; HAL = [hale_mat(f'ha{i}', c, .7)[0] for i, c in enumerate(AMP)]; DISK = []; pts = [(-16+32*i/80, YD-.35, 19.2-2.0*(1-(2*((i/80*4)%1)-1)**2)) for i in range(81)]; boru(mat('tel','#22301F',0,.7), pts, .05, kapak=False).parent = EV
for i in range(20):
    p = pts[i*4+2]; q = (p[0], p[1]-.1, p[2]-.25); kure(mat(f'am{i}', AMP[i%4], 0, .4, em=AMP[i%4], guc=4), .17, q, seg=14).parent = EV
    bpy.ops.mesh.primitive_circle_add(vertices=32, radius=1, fill_type='NGON'); d = bpy.context.object; d.data.materials.append(HAL[i%4]); d.scale = (1.1,)*3; d.location = Vector(q)+Vector((0,-.25,0)); d.rotation_euler = DIK; d.parent = EV; d.visible_diffuse = d.visible_glossy = d.visible_shadow = False
birles([kutu(AH, (10.5,5.4,.35), (0,-6.5,2.3), bev=.1)] + [koni(AH, .2, .26, 2.2, (sx*4.7,-6.5+sy*2.2,1.1)) for sx in (-1,1) for sy in (-1,1)], 'masa_ev', EV)
ZM = mat('zerre', '#FFE9B8', 0, .9, em='#FFDFA0', guc=1.4); ZER = []
for i in range(60): o = kure(ZM, random.uniform(.016,.034), seg=10); ZER.append((o, random.uniform(-7,7), random.uniform(-2.5,7), random.uniform(1,16), random.uniform(0,6), random.uniform(.15,.5)))

# ---------- ışık
IS = dict(ana=alan('ana', (-17,-13,17), (0,0,4), 9, 12), dolgu=alan('dolgu', (13,-22,9), (0,0,5), 18, 18), arka=alan('arka', (-9,7.5,16), (0,-3,3), 5, 8))
nk = bpy.data.lights.new('nokta', 'POINT'); nk.shadow_soft_size = .8; NOK = bpy.data.objects.new('nokta', nk); sc.collection.objects.link(NOK)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']
MOD = {  # ana, dolgu, arka | fon | gökyüzü alt, üst, güç
 'soluk': dict(ana=(4700,'#C9D6EA'), dolgu=(2100,'#BCC8DC'), arka=(1900,'#C4D4EE'), bg=(.6,'#93A0B8'), gok=('#C3CEDC','#9FB0C8',.95)),
 'gece': dict(ana=(1900,'#93A8DE'), dolgu=(1900,'#A9B2DA'), arka=(2700,'#7C99E6'), bg=(.42,'#5E72A8'), gok=('#2C437A','#14224A',.8)),
 'sabah': dict(ana=(5200,'#FFE6C6'), dolgu=(1900,'#FFF0E0'), arka=(2600,'#FFDDAC'), bg=(.62,'#E0DEDC'), gok=('#FFF0D2','#A9D2F2',1.35)),
 'altin': dict(ana=(6100,'#FFDCB0'), dolgu=(2200,'#FFEBD6'), arka=(4000,'#FFCF98'), bg=(.66,'#EDE3DA'), gok=('#FFE3AE','#BFDDF2',1.6))}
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
RX, CX = 1.12, -.48; RS, CS = .19, .2                 # birlikte duruş: robot ve canavar x'i, ölçekleri
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f   (alt yazı altta: özne üst yarıda)
YOL = dict(sinif=[(0,.3,0,5.9,18,-7,8,60),(5.3,.6,-1,4.6,12.5,-2,8,14)],
           ciz=[(0,.9,-1,4.4,9.6,-18,9,6),(3.5,.55,-1,4.5,9.0,-11,10,6)],
           defter=[(0,KX-1.14,DY-.35,TOP,4.6,180,66,8),(3.0,KX-1.14,DY-.05,TOP,4.3,180,70,8),(5,KX-1.55,DY-.1,TOP,3.3,176,70,8)],
           baski=[(0,0,-6.4,4.1,4.6,-14,13,3.0),(2.0,0,-6.4,4.3,5.4,-8,11,3.0),(4.6,-.3,-4.5,5.2,14.5,5,6,2.8),(6.7,-.4,-4.5,5.3,13.8,8,6,2.8)],
           sira=[(0,.55,DY,TOP+.7,4.4,-16,8,2.6),(2.0,.7,DY,TOP+.95,5.4,-10,8,2.6),(4.9,1.15,-2,TOP+1.25,6.6,-4,7,2.8)],
           gul=[(0,KX-.1,-1,4.95,5.9,9,4,4),(4.3,KX-.05,-1,5.0,5.0,3,3,4)],
           iki=[(0,.75,DY,TOP+.75,6.6,-10,9,3.2),(2.6,.4,DY,TOP+.75,6.3,-4,8,3.2),(5.3,.32,DY,TOP+.7,5.7,3,8,3.2)],
           mer=[(0,.3,-1.5,4.7,8.6,8,6,14),(3.4,.1,-1.5,4.7,8.0,3,6,14),(7.1,.2,0,6.6,16.5,0,5,60)])

HEP = [ADA[0], KER[0], ANNE[0], *[s[0] for s in SF], RB, CN, YAZ, DEF, EK, EA, KUTU, SIN, EV]
def goster(*L):
    for o in HEP: gorunur(o, o in L)
def otur(P, x, y, t, bas=(0,0,0), k=(-1.12,-1.12), z=OZ, rz=0.):
    P[0].location = (x, y, z); P[0].rotation_euler = (0, .015*math.sin(t*1.9+x), rz); P[1].rotation_euler = bas
    for q, a in zip((-1,1), k): P[2][q].rotation_euler = (a, -q*.12, 0)
def sinif_arka(t, ada, bakis=0., nese=0.):            # arkadaki öğrenciler
    otur(SF[0], -7.4, 5.2, t, (.0,.05*math.sin(t*2.2),.75*(1-bakis)), rz=0); otur(SF[1], 5.7, 5.2, t, (.0,.05*math.sin(t*2.6+1),-.7*(1-bakis))); otur(SF[2], 8.7, 5.2, t, (0,.06*math.sin(t*2.4+2),.75*(1-bakis)))
    for q, s in enumerate(SF): yuz(s, 'mutlu' if (t*.5+q*.37) % 1 < .55 else 'acik', 'konus' if (t*1.6+q*.5) % 2 < .7 and bakis < .5 else 'gul')
    if ada is not None: otur(ADA, -4.4, 5.2, t, (.05,0,ada))
def oyuncak(A, x, y, z, s, rz): A.location = (x,y,z); A.scale = (s,)*3; A.rotation_euler = (0,0,rz)
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); kG = {k: 999 for k in KESIM}; nk.energy = 0; nk.color = srgb('#FFDDB4')[:3]; f = None; CZE.default_value = -1
    for P in (ADA, KER, ANNE, *SF): P[0].rotation_euler = P[1].rotation_euler = (0,0,0)
    for s in (-1, 1): RK[s].rotation_euler = (0, s*(1.0 if s == -1 else -.15), 0); CK[s].rotation_euler = (0,0,0)
    RK[-1].rotation_euler = (0,-1.05,0); RK[1].rotation_euler = (0,.95,0); DEF.location = (KX,DY+.1,TOP+.06); DEF.rotation_euler = (0,0,0)
    zer = ad in ('sira','gul','iki','mer')
    for q, (o, x, y_, z, fz, h) in enumerate(ZER): o.hide_render = not zer; o.location = (x+.5*math.sin(t*h+fz), y_+.4*math.cos(t*h*.8+fz), 1+((z-1+t*h*.5) % 15))
    kirp = (t % 3.1) < .12; S_ = [s[0] for s in SF]; ck = ad in ('sinif','ciz','defter')
    if ad == 'sinif':
        mod('soluk'); goster(SIN, KER[0], ADA[0], DEF, KUTU, *S_); b = ys((u-2.4)/.8); sinif_arka(t, .75*(1-b)-.0-1.0*b); yuz(ADA, 'kapali' if 2.35 < u < 2.5 else 'acik', 'gul' if u < 2.6 else 'uz')
        otur(KER, KX, OY, t, (.42+.02*math.sin(u*1.7), 0, .1)); yuz(KER, 'kapali' if kirp else 'acik', 'uz', 'kas_uz'); CZE.default_value = 2
    elif ad == 'ciz':
        mod('soluk'); goster(SIN, KER[0], ADA[0], DEF, KUTU, *S_); sinif_arka(t, None); CZE.default_value = 1.05-.25*u/3.4
        otur(KER, KX, OY, t, (.44, .03*math.sin(u*5), .12+.04*math.sin(u*5)), (-1.12+.05*math.sin(u*11), -1.12)); KER[2][-1].rotation_euler.z = .14*math.sin(u*9); yuz(KER, 'kapali' if kirp else 'acik', 'uz', 'kas_uz')
        a = ys(u/1.3); A = ADA; A[0].location = (-3.7+2.35*a, .9-.3*a, .55+.12*abs(math.sin(u*7))*(a < 1)); A[0].rotation_euler = (.05*a,.16*a,.5*a); A[1].rotation_euler = (.32*a, .1*a, .28*a); yuz(A, 'kapali' if 1.5 < u < 1.62 else ('saskin' if u > 1.9 else 'acik'), 'o' if u > 1.9 else 'gul')
        for q in (-1, 1): A[2][q].rotation_euler = (-.35*a, 0, 0)
    elif ad == 'defter':
        mod('soluk'); goster(SIN, DEF, KUTU, EK); p = cl((u+.15)/2.75); e = .93-.88*p; CZE.default_value = e if p < 1 else -1; git = ys((u-2.75)/.8)
        lx = .40*math.sin(u*10.5)*(1-.4*abs(2*p-1)); tx = KX-1.14-lx*PW*.9; ty = DY+.1-(e-.5)*PH    # resim 180° dönük: üstü -y
        EK.location = (tx+.28-git*2.4, ty+.36+git*2.6, TOP+.52+.03*abs(math.sin(u*21))*(p < 1)+git*.9)
        for o in S_: pass
    elif ad == 'baski':
        mod('gece'); goster(EV, YAZ, RB, CN, ADA[0], ANNE[0]); ks = .33; b0 = 2.48; YAZ.scale = (ks,)*3; YAZ.location = (0,-6.5,b0); by = b0+2.3*ks; s = .235; H = 9.75*s
        p = cl(.16+u/5.0); L_ = by+H*p; ty = .9*math.sin(u*4.6); TAB.location.y = ty; oyuncak(RB, 0, -6.5+ty*ks, by, s, -.25); kG['robot'] = L_ if p < 1 else 999
        KOP.location.z = (L_-b0)/ks+1.42+3.2*ys((u-4.2)/.7); YK.location.x = 1.6*math.sin(u*6.1)*(1 if p < 1 else 0); nk.energy = 100; NOK.location = (.5*math.sin(u*6.1),-7.6,L_+.7)
        oyuncak(CN, -3.05, -7.3, b0, .23, .45); CK[1].rotation_euler = (0,.35*math.sin(u*5)*ys((u-4.2)/.4),0)
        otur(ADA, 1.75, -2.9, t, (.16+.03*math.sin(u*2), .08, -.16), (-1.0,-1.0), .8, -.25); yuz(ADA, 'mutlu' if u > 4.3 else ('kapali' if (u % 2.3) < .1 else 'saskin'), 'konus' if u > 4.3 else 'gul')
        otur(ANNE, -1.9, -1.0, t, (.2,-.05,.14), (-.2,-.6), 0, .2); yuz(ANNE, 'mutlu' if u > 4.6 else ('kapali' if (u % 2.9) < .1 else 'acik'), 'gul'); f = (0,-6.3+2.6*ys((u-2.0)/2.0),4.4)
    elif ad == 'sira':
        mod('sabah'); goster(SIN, KER[0], RB, ADA[0], *S_); sinif_arka(t, -.95 if u > .8 else .3); yuz(ADA, 'acik', 'gul'); oyuncak(RB, .45, DY, TOP, RS, .15)
        a = ys(u/2.7); A = KER; A[0].location = (6.6+(KX-6.6)*a, 1.6+(OY-1.6)*a, .75+.16*abs(math.sin(u*6))*(a < 1)); A[0].rotation_euler = (0,.05*math.sin(u*6)*(1-a),-.75*(1-a)); s_ = ys((u-2.7)/.5)
        A[1].rotation_euler = (.3, .1*s_, -.32*s_); yuz(A, 'kapali' if 2.75 < u < 2.87 or 3.1 < u < 3.2 else ('saskin' if u > 2.75 else 'acik'), 'o' if u > 3.2 else 'uz', None)
        for q in (-1, 1): A[2][q].rotation_euler = (.25*math.sin(u*6)*q*(1-a), 0, 0)
        f = (.45, DY+(OY-1.0-DY)*ys((u-1.7)/1.0), 4)
    elif ad == 'gul':
        mod('sabah', 'altin', .5*ys((u-1.8)/1.2)); goster(SIN, KER[0], RB, *S_); sinif_arka(t, None); g_ = ys((u-1.7)/.5); otur(KER, KX, OY, t, (.3-.2*g_, .03*math.sin(u*2)+.09*g_, -.12+.1*g_), (-1.3,-1.3), 1.3)
        for q in (-1, 1): KER[2][q].rotation_euler.z = -q*.42
        yuz(KER, 'kapali' if .5 < u < .62 or 1.35 < u < 1.5 else ('mutlu' if u > 2.35 else 'saskin'), 'gul' if u > 1.7 else 'o')
        oyuncak(RB, KX-.02, -2.3, 2.62+.05*math.sin(u*1.8)+.12*g_, RS, 2.45+.25*math.sin(u*1.1))
    elif ad == 'iki':
        mod('altin'); goster(SIN, KER[0], RB, CN, EA, *S_); sinif_arka(t, None); a = cl(u/2.5); h = abs(math.sin(a*math.pi*4)); x = CX-3.1*(1-a); oyuncak(CN, x, DY, TOP+.38*h, CS, .22*(1-ys(a))+.05*math.sin(a*math.pi*8)*(a < 1)); d = ys((u-2.45)/.45)
        CK[1].rotation_euler = (0,.856*d,0); RK[-1].rotation_euler = (0,-1.05*(1-d),0); hp = .1*math.sin(cl((u-2.95)/.3)*math.pi)+.05*abs(math.sin((u-3.3)*5))*(3.3 < u < 4.55); oyuncak(RB, RX, DY, TOP+hp, RS, .0); CN.location.z += hp
        c_ = ys((u-2.9)/.7); EA.location = (x-.55-2.6*c_, DY+.62+.9*c_, TOP+.95+.38*h+.8*c_)
        otur(KER, KX-1.5, OY-.1, t, (.24,.05*math.sin(u*2.2),-.05), (-.5,-.5), 1.35); yuz(KER, 'mutlu' if u > 3.1 else ('kapali' if kirp else 'saskin'), 'gul')
    else:
        mod('altin'); goster(SIN, KER[0], ADA[0], RB, CN, *S_); sinif_arka(t, None, ys((u-3.6)/.8)); oyuncak(RB, RX-.3, DY-.2, TOP, RS, 0); oyuncak(CN, CX-.3, DY-.2, TOP, CS, 0); CK[1].rotation_euler = (0,.856,0); RK[-1].rotation_euler = (0,0,0)
        k = ys((u-1.2)/.6); kn = 2.75 < u < 3.0 or 3.12 < u < 3.32 or 3.42 < u < 3.7; gl = u > 3.75; sal = .05*math.sin(u*6)*gl
        otur(KER, KX, OY, t, (.22*(1-k)-.02, sal, .1-.75*k*(1-.55*ys((u-4.6)/.8))), (-1.1,-1.1)); yuz(KER, 'mutlu' if gl else ('kapali' if kirp else 'acik'), 'konus' if kn else 'gul')
        otur(ADA, AX, OY, t, (.05, -sal, .62-.3*ys((u-4.6)/.8)), (-1.1,-1.1)); yuz(ADA, 'mutlu' if u > 3.55 else ('saskin' if u > 2.95 else ('kapali' if (t % 2.7) < .11 else 'acik')), 'konus' if u > 3.55 and u < 5 else ('o' if 2.95 < u <= 3.55 else 'gul'))
        if gl: ADA[2][-1].rotation_euler = KER[2][1].rotation_euler = (-1.1-.15*abs(math.sin(u*6)),0,0)
    gorunur(YH, ad in ('sinif','ciz')); gorunur(CIFT, ad == 'mer'); gorunur(PK, ad != 'baski')
    if ad == 'mer':
        for o in list(PK.children): gorunur(o, o.location.x > 4.9 or o.location.x < -4.5)
    if ad == 'baski': gorunur(CIFT, False)
    for k, v in kG.items(): kes(k, v)
    hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera((hx,hy,hz_), H, az, el_, fs, f); bpy.context.view_layer.update()

import addon_utils; addon_utils.enable('cycles')
sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = 12; c.use_adaptive_sampling = True; c.adaptive_threshold = .07
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 64
c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; sc.render.use_persistent_data = True
sc.render.resolution_x, sc.render.resolution_y = 720, 1280; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 96; sc.view_settings.view_transform = 'Khronos PBR Neutral'
sc.render.resolution_percentage = int(os.environ.get('RD_OLCEK', 100)); os.makedirs(OUT, exist_ok=True)
for i in ([int(k) for k in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(N)):
    y = os.path.join(OUT, f'{i:05d}.jpg')
    if len(sys.argv) <= 3 and os.path.exists(y): continue
    durum(i); sc.render.filepath = y; bpy.ops.render.render(write_still=True)
