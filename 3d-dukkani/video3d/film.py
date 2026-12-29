"""Hikâye filmlerinin ortak sahne, ışık, kamera ve render döngüsü (degnek.py'den süzüldü). Kullanan film: from film import *  ->  sahneyi kur, durum(i) yaz, uret(durum, N).
Komut satırı: python <film>.py <doku_klasörü> <kare_klasörü> [kare,kare,...]      RD_OLCEK: deneme render yüzdesi, RD_TERS: sondan başa.
"""
from karakter import *
OUT = sys.argv[2]; FPS = 24; PI = math.pi
CER = mat('cerceve', '#F1ECE0', 0, .5); AH = ahsap('ahsap', '#7A4A2C', '#B07C50'); ZEM = ahsap('zemin', '#A9754A', '#C99763'); KRM = mat('kar', '#F4F7FC', 0, .85); YD = 5.2
RNK = lambda m: m.node_tree.nodes['Principled BSDF'].inputs['Base Color']
GUC = lambda m: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
def gok_mat(ad, alt, ust, guc, z0, z1):
    m = mat(ad, '#000000', 0, .9); nt = m.node_tree; ge = nt.nodes.new('ShaderNodeNewGeometry'); s = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = z0; mr.inputs['From Max'].default_value = z1
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; p = nt.nodes['Principled BSDF']; mx.inputs[6].default_value = srgb(alt); mx.inputs[7].default_value = srgb(ust); p.inputs['Emission Strength'].default_value = guc
    for a, b in ((ge.outputs['Position'], s.inputs[0]), (s.outputs[2], mr.inputs['Value']), (mr.outputs[0], mx.inputs[0]), (mx.outputs[2], p.inputs['Emission Color'])): nt.links.new(a, b)
    return m, mx.inputs[6], mx.inputs[7], p.inputs['Emission Strength']
def duzlem(m, w, h, loc, ata=None, rot=DIK):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0,0,0), rotation=rot); bpy.context.object.scale = (w,h,1); o = son(m, False); o.location = loc; o.parent = ata; return o
def isik_bul(ad, renk, guc): return mat(ad, renk, 0, .8, em=renk, guc=guc)
def pencere(ata, cx, cz, w, h, gok, y=YD-.1, kar=True):
    birles([kutu(CER, (w+1,.8,.6), (cx,y,cz-h/2-.2)), kutu(CER, (w+1,.8,.6), (cx,y,cz+h/2+.2)), kutu(CER, (.6,.7,h+.3), (cx-w/2-.2,y,cz)), kutu(CER, (.6,.7,h+.3), (cx+w/2+.2,y,cz)), kutu(CER, (.26,.5,h), (cx,y,cz), bev=.05), kutu(CER, (w,.42,.24), (cx,y,cz+.6), bev=.05), kutu(CER, (w+2,1.5,.35), (cx,y-.4,cz-h/2-.65))]
           + ([kutu(KRM, (w,.4,.4), (cx,y-.05,cz-h/2+.2), bev=.18)] if kar else []), 'pencere', ata)
    if gok: duzlem(gok, w, h, (cx,y-.02,cz), ata)
def plaka(m, P, h, z0=0., bev=.07):                           # xy çokgenini z yönünde kalınlaştırır
    me = bpy.data.meshes.new('p'); o = bpy.data.objects.new('p', me); sc.collection.objects.link(o); bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x,y,z0)) for x, y in P]); f.normal_update()
    if f.normal.z > 0: f.normal_flip()
    r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0,0,h), verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if bev: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if min(v.co.z for v in e.verts) > z0+h*.5], offset=bev, segments=3, profile=.5, affect='EDGES')
    bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(40)); return o
def yaz(m, s, boy, x, y, z, h=.12):                           # xy düzleminde kabartma yazı
    cu = bpy.data.curves.new('y', 'FONT'); cu.body = s; cu.font = bpy.data.fonts.load(os.path.join(DOK, 'outfit800.ttf'), check_existing=True); cu.size = boy; cu.space_character = 1.06; cu.extrude = h/2; cu.bevel_depth = .012; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    o = bpy.data.objects.new('y', cu); sc.collection.objects.link(o); o.location = (x,y,z+h/2); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.convert(target='MESH'); o = son(None, True, 35); o.data.materials.clear(); o.data.materials.append(m); return o
def yld(r, cx=0, cy=0, ic=.5, d=0., n=5): return [(cx+(r if k%2 == 0 else r*ic)*math.sin(k*PI/n+d), cy+(r if k%2 == 0 else r*ic)*math.cos(k*PI/n+d)) for k in range(2*n)]
def yvr(r, n=5, ic=.62, k=9):                                 # köşeleri yumuşak yıldız (kurabiye): yarıçap dalgası
    return [((r*(1+ic)/2+r*(1-ic)/2*math.cos(n*a)+r*.05*math.cos(2*n*a))*math.sin(a), (r*(1+ic)/2+r*(1-ic)/2*math.cos(n*a)+r*.05*math.cos(2*n*a))*math.cos(a)) for a in [2*PI*q/(n*2*k) for q in range(n*2*k)]]
def uygula(o, rot=(0,0,0), loc=(0,0,0)): o.data.transform(Matrix.Translation(loc) @ Euler(rot).to_matrix().to_4x4()); return o
def cizim_mat(ad, png, kagit='#FBF7EC'):                      # yukarıdan aşağı beliren çizim; ikinci değer: eşik (1 boş, 0 tam)
    m = resim_mat(ad, os.path.join(DOK, png), .9); nt = m.node_tree; L = nt.links; nn = nt.nodes.new; p = nt.nodes['Principled BSDF']; t = [n for n in nt.nodes if n.type == 'TEX_IMAGE'][0]
    uv = nn('ShaderNodeTexCoord'); s = nn('ShaderNodeSeparateXYZ'); L.new(uv.outputs['UV'], s.inputs[0]); si = nn('ShaderNodeMath'); si.operation = 'SINE'; mu = nn('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 21; L.new(s.outputs[0], mu.inputs[0]); L.new(mu.outputs[0], si.inputs[0])
    ma = nn('ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = .022; L.new(si.outputs[0], ma.inputs[0]); L.new(s.outputs[1], ma.inputs[2])
    gt = nn('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; L.new(ma.outputs[0], gt.inputs[0]); mx = nn('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = srgb(kagit); L.new(gt.outputs[0], mx.inputs[0]); L.new(t.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], p.inputs['Base Color']); return m, gt.inputs[1]
def kagit(ad, png, w, h, loc):                                # masada yatan çizim kâğıdı: (kök, eşik)
    A = bos(ad, None, loc); kutu(mat(ad+'k', '#FBF7EC', 0, .9), (w+.1,h+.1,.05), (0,0,0), bev=.01).parent = A; m, e = cizim_mat(ad+'c', png); bpy.ops.mesh.primitive_plane_add(size=1); bpy.context.object.scale = (w,h,1); s = son(m, False); s.parent = A; s.location = (0,0,.032); return A, e
def kol_on(ad, kumas, ten, uclar, kalem=False, r=.33):       # el (0,0,0) çevresinde, kadraja giren kol
    A = bos(ad); g = [kure(ten, .4, (0,0,0), (1.05,1,.85), seg=28), boru(kumas, uclar, r), tor(kumas, r*.95, .1, tuple(Vector(uclar[0])*.92), tuple((Vector(uclar[1])-Vector(uclar[0])).to_track_quat('Z','Y').to_euler()), 28)]
    for q in range(3): g.append(kure(ten, .15, (-.28+.12*q,.3,-.05-.05*q), (1,1.2,1), seg=14))
    if kalem: u = Vector((.42,-.5,1)).normalized(); b = Vector((-.32,.4,-.42)); g += [boru(TUR, [tuple(b+u*.3),tuple(b+u*1.75)], .11), koni(TEN, .02, .11, .3, tuple(b+u*.15), tuple(u.to_track_quat('Z','Y').to_euler()), 16)]
    birles(g, ad+'_g', A); return A
def oda(ad, duvar, yer=ZEM, supur=1.1, y=YD, gen=60, yuk=40):  # duvar + zemin + süpürgelik; (kök, duvar malzemesi)
    A = bos(ad); m = mat(ad+'_d', duvar, 0, .9); kutu(yer, (gen,50,1), (0,-10,-.5), bev=.1).parent = A; kutu(m, (gen,.5,yuk), (0,y+.3,yuk/2-2), bev=0).parent = A; birles([kutu(CER, (gen,.3,supur), (0,y-.02,supur/2), bev=.05)], ad+'_s', A); return A, m
def hali(ata, c1, c2, r, loc=(0,-1.2,0)): birles([koni(mat('hl'+c1, c1, 0, .98), r, r, .1, (0,0,.05), v=80), tor(mat('hk'+c2, c2, 0, .98), r*.88, .07, (0,0,.09), seg=80)], 'hali', ata, loc)
def masa(ata, w=14, d=5.8, loc=(0,-6.5,0), z=2.3, m=None): o = bos('masa_o', ata, loc); birles([kutu(m or AH, (w,d,.35), (0,0,z), bev=.1)] + [koni(m or AH, .2, .26, z-.1, (sx*(w/2-.8),sy*(d/2-.7),z/2)) for sx in (-1,1) for sy in (-1,1)], 'masa', o); return o
def elde(o, P, s, rot=(0,0,-PI/2), boy=1.18, yer=(0,-.3,-2.12)):       # nesneyi P'nin s elinde tut
    o.parent = P[2][s]; o.matrix_parent_inverse = Matrix(); o.location = (s*.53+yer[0], yer[1], yer[2]); o.rotation_euler = rot; o.scale = (boy,)*3
def serbest(o, loc, rot=(0,0,0), s=1.): o.parent = None; o.matrix_parent_inverse = Matrix(); o.location = loc; o.rotation_euler = rot; o.scale = (s,)*3
def otur(P, x, y, t, bas=(0,0,0), k=(-1.12,-1.12), z=0., rz=0., kz=0., eg=0.):
    P[0].location = (x, y, z); P[0].rotation_euler = (eg, .012*math.sin(t*1.9+x), rz); P[1].rotation_euler = bas
    for q, a in zip((-1,1), k): P[2][q].rotation_euler = (a, -q*.12, -q*kz)
def kirpik(t, f=0.): return (t+f) % 3.1 < .12
# ---------- ışık
IS = dict(ana=alan('ana', (-13,-15,16), (0,-2,3), 9, 12), dolgu=alan('dolgu', (13,-20,9), (0,-2,4), 18, 18), arka=alan('arka', (8,3.5,15), (0,-4,3), 5, 6)); IS0 = {k: bpy.data.objects[k].location.copy() for k in IS}
def nokta(ad, renk='#FFC078', r=.8): l = bpy.data.lights.new(ad, 'POINT'); l.shadow_soft_size = r; l.color = srgb(renk)[:3]; l.energy = 0; o = bpy.data.objects.new(ad, l); sc.collection.objects.link(o); return l, o
nk, NOK = nokta('nokta'); w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']
MOD = {'karan': dict(ana=(900,'#8FA3E6'), dolgu=(980,'#8F94D0'), arka=(1700,'#7C9BF0'), bg=(.26,'#55629E')),
 'lambali': dict(ana=(2300,'#FFC790'), dolgu=(1000,'#D9B9C0'), arka=(1500,'#FFB98A'), bg=(.36,'#8F84A8')),
 'yuva': dict(ana=(2500,'#FFCB98'), dolgu=(1100,'#D9B9C0'), arka=(1900,'#FFB98A'), bg=(.38,'#8F84A8')),
 'gece': dict(ana=(1500,'#A8B0DE'), dolgu=(1200,'#C4AFC8'), arka=(2000,'#8FA4E6'), bg=(.34,'#6C76A8')),
 'gunduz': dict(ana=(3300,'#FFE2BE'), dolgu=(1500,'#E6EDFF'), arka=(1700,'#FFF0D8'), bg=(.62,'#FFF3E2')),
 'safak': dict(ana=(1500,'#FFC2A0'), dolgu=(1500,'#A9B4EA'), arka=(2600,'#FFB48C'), bg=(.42,'#8E93C8')),
 'hastane': dict(ana=(1900,'#F0E4DC'), dolgu=(1300,'#BFD3E8'), arka=(1500,'#9FC0EE'), bg=(.40,'#93A9C8'))}
def kar_mod(a, b, k, mer=(0,0,0)):                           # iki ışık düzeni arasında geçiş
    A, B_ = MOD[a], MOD[b]; f = lambda p, q: p+(q-p)*k; r = lambda x, y: tuple(f(p, q) for p, q in zip(srgb(x), srgb(y)))
    for n_ in IS: IS[n_].energy = f(A[n_][0], B_[n_][0]); IS[n_].color = r(A[n_][1], B_[n_][1])[:3]; bpy.data.objects[n_].location = IS0[n_]+Vector(mer)
    BG.inputs[1].default_value = f(A['bg'][0], B_['bg'][0]); BG.inputs[0].default_value = r(A['bg'][1], B_['bg'][1])
def mod(a, mer=(0,0,0)): kar_mod(a, a, 0, mer)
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
def ic_dolu(m, col, g=.62):                                  # yarım baskıya üstten bakınca içi boş değil, basılan katman gibi görünsün
    nt = m.node_tree; ge = nt.nodes.new('ShaderNodeNewGeometry'); mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = g; p = nt.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value = srgb(col); nt.links.new(ge.outputs['Backfacing'], mu.inputs[0]); nt.links.new(mu.outputs[0], p.inputs['Emission Strength']); return m
def gosterici(HEP, kol=()):                                   # sahnede yalnız verilenleri göster; kol: elde tutulan, karakterle açılmaması gerekenler
    def goster(*L):
        for o in HEP: gorunur(o, False)
        for o in L: gorunur(o, True)
        for o in kol: gorunur(o, o in L)
    return goster
def uret(durum, N):
    import addon_utils; addon_utils.enable('cycles')
    sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = 12; c.use_adaptive_sampling = True; c.adaptive_threshold = .07
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 64
    c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; sc.render.use_persistent_data = True; sc.view_settings.view_transform = 'Khronos PBR Neutral'
    sc.render.resolution_x, sc.render.resolution_y = 720, 1280; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 96
    sc.render.resolution_percentage = int(os.environ.get('RD_OLCEK', 100)); os.makedirs(OUT, exist_ok=True)
    if os.environ.get('KAPAK'): return                        # kapak betiği kendi karesini çizer
    for i in ([int(k) for k in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(N)[::-1 if os.environ.get('RD_TERS') else 1]):
        y = os.path.join(OUT, f'{i:05d}.jpg')
        if len(sys.argv) <= 3 and os.path.exists(y): continue
        durum(i); bpy.context.view_layer.update(); sc.render.filepath = y; bpy.ops.render.render(write_still=True)
def uret_kapak(ad='sahne.png'):
    c = sc.cycles; OLC = int(os.environ.get('RD_OLCEK', 100)); c.samples = 96 if OLC == 100 else 24; c.adaptive_threshold = .02; c.denoising_quality = 'HIGH'; c.denoising_prefilter = 'ACCURATE'; sc.render.image_settings.file_format = 'PNG'; sc.render.resolution_percentage = OLC
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.filepath = os.path.join(OUT, ad); bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True)
class Taneler:                                                # kar, havai fişek, un: tek ağda çok sayıda küçük küre
    def __init__(s, n, m, ad='tane'):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1); o = bpy.context.object; s.v = np.array([v.co for v in o.data.vertices]); f = np.array([p.vertices[:] for p in o.data.polygons]); bpy.data.objects.remove(o); s.n = n; k = len(s.v)
        me = bpy.data.meshes.new(ad); me.from_pydata([(0,0,0)]*(n*k), [], [tuple(q+i*k) for i in range(n) for q in f]); me.materials.append(m); me.shade_smooth(); s.o = bpy.data.objects.new(ad, me); sc.collection.objects.link(s.o)
    def koy(s, P, R): V = (np.asarray(P)[:,None,:]+s.v[None]*np.broadcast_to(np.asarray(R, float), (s.n,))[:,None,None]).reshape(-1).astype(np.float32); s.o.data.vertices.foreach_set('co', V); s.o.data.update()
class Kar(Taneler):                                           # kutu içinde süzülen kar (merkez, yarı genişlik x,y; z0-z1)
    def __init__(s, n=190, r=.042): super().__init__(n, isik_bul('kart', '#F4F8FF', .55), 'kar_t'); g = np.random.default_rng(3); s.a = g.random((n,3)); s.r = r*(.6+.8*g.random(n)); s.h = .8+.5*g.random(n)
    def at(s, t, m, gx, gy, z0, z1, hiz=1.3, ac=None):         # ac: (x, yarı genişlik, alt z) yüzün önü açık kalsın
        z = z0+((s.a[:,2]-t*hiz*s.h/(z1-z0)) % 1)*(z1-z0); x = m[0]+(s.a[:,0]*2-1)*gx+.25*np.sin(t*1.3+s.a[:,1]*20)
        s.koy(np.stack([x, m[1]+(s.a[:,1]*2-1)*gy, z], 1), s.r if ac is None else s.r*np.clip(np.maximum(np.abs(x-ac[0])-ac[1], ac[2]-z)/.3, 0, 1))
def isikli_mat(ad, renk, guc=1.):                             # duvara düşen ışık: arkasındaki rengin üstüne eklenir
    m = bpy.data.materials.new(ad); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); nn = nt.nodes.new; em = nn('ShaderNodeEmission'); em.inputs[0].default_value = srgb(renk); em.inputs[1].default_value = guc
    tr = nn('ShaderNodeBsdfTransparent'); ad_ = nn('ShaderNodeAddShader'); o = nn('ShaderNodeOutputMaterial'); nt.links.new(em.outputs[0], ad_.inputs[0]); nt.links.new(tr.outputs[0], ad_.inputs[1]); nt.links.new(ad_.outputs[0], o.inputs[0]); return m, em.inputs[1]
def duz(o): o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; return o
def yassi(m, P):                                              # xz düzleminde tek yüzlü şekil (ışık lekesi)
    me = bpy.data.meshes.new('ys'); me.from_pydata([(x,0,z) for x, z in P], [], [tuple(range(len(P)))]); me.materials.append(m); o = bpy.data.objects.new('ys', me); sc.collection.objects.link(o); return duz(o)
def yassi_yazi(m, s, boy, kal=0.):                            # xz düzleminde düz yazı; kal: dış hattı genişletir (yumuşak kenar için)
    cu = bpy.data.curves.new('yy', 'FONT'); cu.body = s; cu.font = bpy.data.fonts.load(os.path.join(DOK, 'outfit800.ttf'), check_existing=True); cu.size = boy; cu.space_character = 1.10; cu.offset = kal; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.fill_mode = 'FRONT'; cu.dimensions = '2D'
    o = bpy.data.objects.new('yy', cu); sc.collection.objects.link(o); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.convert(target='MESH'); o = bpy.context.object; o.data.materials.clear(); o.data.materials.append(m); uygula(o, DIK); return duz(o)
