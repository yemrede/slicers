"""Nozulun içi: 3B kesit animasyonu (Blender/Cycles, bpy modülü).
Kullanım: python sahne.py <çıktı_klasörü> [kare,kare,...]   (kare verilmezse hepsi; var olan kareler atlanır)
"""
import bpy, sys, os, json, math
import numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
FPS, SURE = 24, 27.0
N = int(FPS * SURE)
KES1, KES2 = 3.5, 23.3          # vazo -> kesit, kesit -> vazo
HIZ = 4.0                       # filament ilerleme hızı mm/s

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def srgb(h):
    c = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c) + (1,)

def mat(name, col, metal=0., rough=.4, **kw):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = srgb(col)
    b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough
    for k, v in kw.items(): b.inputs[k.replace('_', ' ')].default_value = v
    return m, b

PIRINC, _ = mat('pirinc', '#D9A441', 1, .24)
ALU, _ = mat('alu', '#C9CCD1', 1, .30)
BAKIR, _ = mat('blok', '#B9785A', 1, .30)
CELIK, _ = mat('celik', '#B4B9C1', 1, .36)
KOYU, _ = mat('koyu', '#1E1E21', .3, .5)
TURUNCU, _ = mat('turuncu', '#F26B2A', 0, .3, Coat_Weight=.4)
ISITICI, b = mat('isitici', '#FF5A1F', 0, .5)
b.inputs['Emission Color'].default_value = srgb('#FF5210'); b.inputs['Emission Strength'].default_value = 1.6

def sicak_mat(name, eksen, a, bb, guc, serit=False):
    """Dünya konumuna göre katı turuncudan parlayan erimiş plastiğe geçen malzeme."""
    m, p = mat(name, '#F26B2A', 0, .3, Coat_Weight=.5)
    nt = m.node_tree; L = nt.links
    geo = nt.nodes.new('ShaderNodeNewGeometry'); sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    L.new(geo.outputs['Position'], sep.inputs[0])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'
    mr.inputs['From Min'].default_value = a; mr.inputs['From Max'].default_value = bb
    L.new(sep.outputs[eksen], mr.inputs['Value'])
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    mix.inputs[6].default_value = srgb('#F26B2A'); mix.inputs[7].default_value = srgb('#FF8A1C')
    L.new(mr.outputs[0], mix.inputs[0])
    p.inputs['Emission Color'].default_value = srgb('#FF7A0A')
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = guc
    L.new(mr.outputs[0], mul.inputs[0]); L.new(mul.outputs[0], p.inputs['Emission Strength'])
    kay = None
    if serit:   # ilerlemeyi görünür kılan ince halkalar
        add = nt.nodes.new('ShaderNodeMath'); add.operation = 'ADD'; kay = add.inputs[1]
        L.new(sep.outputs[2], add.inputs[0])
        fr = nt.nodes.new('ShaderNodeMath'); fr.operation = 'PINGPONG'; fr.inputs[1].default_value = 1.5
        L.new(add.outputs[0], fr.inputs[0])
        st = nt.nodes.new('ShaderNodeMath'); st.operation = 'GREATER_THAN'; st.inputs[1].default_value = 1.32
        L.new(fr.outputs[0], st.inputs[0])
        inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1
        L.new(mr.outputs[0], inv.inputs[1])
        k = nt.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'
        L.new(st.outputs[0], k.inputs[0]); L.new(inv.outputs[0], k.inputs[1])
        m2 = nt.nodes.new('ShaderNodeMix'); m2.data_type = 'RGBA'; m2.inputs[7].default_value = srgb('#A83C0C')
        L.new(k.outputs[0], m2.inputs[0]); L.new(mix.outputs[2], m2.inputs[6]); L.new(m2.outputs[2], p.inputs['Base Color'])
    else:
        L.new(mix.outputs[2], p.inputs['Base Color'])
    return m, kay

FIL, SERIT = sicak_mat('filament', 2, 19, 11, .95, True)
BONCUK, _ = sicak_mat('boncuk', 0, -3.2, 0, .85)
DUVAR, _ = mat('duvar', '#F26B2A', 0, .35, Coat_Weight=.3)
VAZO, _ = mat('vazo', '#F26B2A', 0, .32, Coat_Weight=.4)

def ekle(name, v, f, m, smooth=True, aci=35):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(x) for x in v], [], f); me.update()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); me.materials.append(m)
    if smooth:
        me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(aci))
    return o

def torna(name, prof, m, kesik=True, n=96, bevel=.12):
    """(r,z) kapalı profili döndürür; kesik=True ise kameraya bakan dilim açık bırakılır."""
    a0, a1 = (-math.pi/2 + math.radians(62), 1.5*math.pi - math.radians(62)) if kesik else (0, 2*math.pi)
    P = len(prof); A = np.linspace(a0, a1, n + 1) if kesik else np.linspace(a0, a1, n, endpoint=False)
    v = [(r*math.cos(a), r*math.sin(a), z) for a in A for r, z in prof]
    f = []; K = len(A)
    for i in range(K - 1 if kesik else K):
        j = (i + 1) % K
        for k in range(P):
            q = (k + 1) % P; f.append((i*P+k, j*P+k, j*P+q, i*P+q))
    if kesik: f += [tuple(range(P))[::-1], tuple((K-1)*P + k for k in range(P))]
    o = ekle(name, v, f, m)
    bm = o.modifiers.new('b', 'BEVEL'); bm.width = bevel; bm.segments = 2; bm.limit_method = 'ANGLE'; bm.angle_limit = math.radians(40)
    return o

kafa = bpy.data.objects.new('kafa', None); sc.collection.objects.link(kafa)
parca = []
parca.append(torna('nozul', [(.2,0),(.55,0),(2.3,2.1),(3.6,2.1),(3.6,5.2),(2.9,5.2),(2.9,11),(1,11),(1,1.7),(.2,.65)], PIRINC, bevel=.05))
parca.append(torna('blok', [(2.95,5.6),(7.6,5.6),(7.6,8),(7.0,8),(7.0,13),(7.6,13),(7.6,16),(1.6,16),(1.6,11.1),(2.95,11.1)], BAKIR, bevel=.2))
parca.append(torna('isitici', [(7.02,8.3),(7.5,8.3),(7.5,12.7),(7.02,12.7)], ISITICI, bevel=.08))
parca.append(torna('isikesici', [(1,11.1),(1.55,11.1),(1.55,21),(1,21)], CELIK, bevel=.04))
kan = [(1.05,20)]
kan += [(3.6,20)]
for i in range(9):
    z = 20 + i*2.4; kan += [(9,z) if i else (9,20), (9,z+.9), (3.6,z+.9)] + ([(3.6,z+2.4)] if i < 8 else [])
kan = [(1.05,20)] + kan[2:] + [(3.6,42),(1.05,42)]
parca.append(torna('sogutucu', kan, ALU, bevel=.1))
# filament + erimiş çekirdek
parca.append(torna('filament', [(0.001,0.0),(.19,0.0),(.19,.66),(.96,1.72),(.97,14),(.875,19),(.875,95),(0.001,95)], FIL, kesik=False, n=48, bevel=0.001))
for p in parca: p.parent = kafa

def disli(x, ad):
    n, R, h, w = 34, 6.0, .55, 2.0
    pts = []
    for i in range(n):
        for fr, r in ((0, R-h), (.25, R-h), (.42, R), (.68, R)):
            a = 2*math.pi*(i+fr)/n; pts.append((r*math.cos(a), r*math.sin(a)))
    P = len(pts); v = [(a, -w, b) for a, b in pts] + [(a, w, b) for a, b in pts]
    f = [tuple(range(P)), tuple(range(2*P-1, P-1, -1))] + [(i, i+P, (i+1)%P+P, (i+1)%P) for i in range(P)]
    o = ekle(ad, v, f, CELIK, aci=25)
    b = o.modifiers.new('b','BEVEL'); b.width=.08; b.segments=2; b.limit_method='ANGLE'
    o.location = (x, 0, 53); o.parent = kafa
    for k in range(5):                      # dönüşü belli eden delikler
        a = 2*math.pi*k/5
        bpy.ops.mesh.primitive_cylinder_add(radius=.75, depth=.3, vertices=32, location=(3.4*math.cos(a), -w-.02, 3.4*math.sin(a)), rotation=(math.pi/2,0,0))
        c = bpy.context.object; c.data.materials.append(KOYU); c.parent = o
    bpy.ops.mesh.primitive_cylinder_add(radius=1.5, depth=1.0, vertices=48, location=(0,-w-.2,0), rotation=(math.pi/2,0,0))
    c = bpy.context.object; c.data.materials.append(TURUNCU); c.parent = o; c.data.shade_smooth(); c.data.set_sharp_from_angle(angle=.6)
    return o
D1, D2 = disli(6.65, 'd1'), disli(-6.65, 'd2')

# --- Katman duvarı (kesit sahnesi)
LH, LW = .25, .46
def cizgi(ad, x0, x1, m):
    rs = []
    for i in range(24):                      # süperelips kesit
        a = 2*math.pi*i/24; c, s = math.cos(a), math.sin(a)
        rs.append((LW/2*math.copysign(abs(c)**.75, c), LH/2*1.04*math.copysign(abs(s)**.75, s)))
    P = 24; X = np.linspace(x0, x1, 2)
    v = [(x, y, z) for x in X for y, z in rs]
    f = [(i, (i+1)%P, (i+1)%P+P, i+P) for i in range(P)] + [tuple(range(P))[::-1], tuple(range(P, 2*P))]
    return ekle(ad, v, f, m, aci=50)
duvar = []; KAT = 9
for k in range(1, KAT):
    o = cizgi(f'k{k}', -40, 40, DUVAR); o.location.z = -LH*(k+.5); duvar.append(o)
ust = cizgi('ust', -40, 0, BONCUK); ust.location.z = -LH/2
nt = DUVAR.node_tree                       # hafif yüzey dokusu: hareket hissi
for M in (DUVAR, BONCUK):
    nt = M.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); no = nt.nodes.new('ShaderNodeTexNoise'); bu = nt.nodes.new('ShaderNodeBump')
    mp.inputs['Scale'].default_value = (1, .3, .3); no.inputs['Scale'].default_value = 2.2; bu.inputs['Strength'].default_value = .25; bu.inputs['Distance'].default_value = .08
    nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], no.inputs['Vector']); nt.links.new(no.outputs[0], bu.inputs['Height'])
    nt.links.new(bu.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal'])

# --- Tabla
TABLA, tb = mat('tabla', '#1B1B1D', .3, .38)
nt = TABLA.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); br = nt.nodes.new('ShaderNodeTexBrick')
br.offset = 0; br.inputs['Color1'].default_value = br.inputs['Color2'].default_value = srgb('#1B1B1D'); br.inputs['Mortar'].default_value = srgb('#4A4844')
br.inputs['Scale'].default_value = 1; br.inputs['Mortar Size'].default_value = .06; br.inputs['Brick Width'].default_value = 10; br.inputs['Row Height'].default_value = 10
nt.links.new(tc.outputs['Object'], br.inputs['Vector']); nt.links.new(br.outputs[0], tb.inputs['Base Color'])
# uzakta zemine karışıp kaybolan tabla: sert ufuk çizgisi olmasın
ln = nt.nodes.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; mr = nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'
mr.inputs['From Min'].default_value = 25; mr.inputs['From Max'].default_value = 95; mr.inputs['To Min'].default_value = 1; mr.inputs['To Max'].default_value = 0
nt.links.new(tc.outputs['Object'], ln.inputs[0]); nt.links.new(ln.outputs['Value'], mr.inputs['Value']); nt.links.new(mr.outputs[0], tb.inputs['Alpha'])
bpy.ops.mesh.primitive_plane_add(size=200); tabla = bpy.context.object; tabla.data.materials.append(TABLA)

# --- Vazo
VL, VLH, NT, ALT = 96, .42, 300, 4
def yaricap(th, z):
    u = z/(VL*VLH); r = 11.5 + 4.2*np.sin(u*math.pi*1.15 + .15) - 1.2*u
    return r*(1 + .085*np.cos(6*(th + .038*z)))
th = np.linspace(0, 2*math.pi, NT, endpoint=False)
V = []
for l in range(VL):
    for s in range(ALT):
        q = (s+.5)/ALT; z = (l+q)*VLH
        r = yaricap(th, l*VLH) + .17*math.sqrt(max(0, 1-(2*q-1)**2)) - .1
        V.append(np.stack([r*np.cos(th), r*np.sin(th), np.full(NT, z)], 1))
V = np.concatenate(V); F = []
R = VL*ALT
for l in range(VL):
    for i in range(NT):
        j = (i+1) % NT
        for s in range(ALT):
            a = l*ALT+s
            if a+1 < R: F.append((a*NT+i, a*NT+j, (a+1)*NT+j, (a+1)*NT+i))
vazo = ekle('vazo', V, F, VAZO, aci=80); NF = len(F)
bl = vazo.modifiers.new('insa', 'BUILD'); so = vazo.modifiers.new('kalin', 'SOLIDIFY'); so.thickness = .45; so.offset = -1

# --- Işık
def alan(ad, loc, hedef, w, h, guc, renk):
    l = bpy.data.lights.new(ad, 'AREA'); l.shape = 'RECTANGLE'; l.size = w; l.size_y = h; l.energy = guc; l.color = srgb(renk)[:3]
    o = bpy.data.objects.new(ad, l); sc.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(hedef) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
isik = bpy.data.objects.new('isik', None); sc.collection.objects.link(isik)
for a in [('ana', (-45,-60,45), (0,0,0), 40, 60, 52000, '#FFF1E0'), ('kontur', (55,35,25), (0,0,0), 14, 90, 60000, '#FF9A5C'),
          ('kontur2', (-60,45,10), (0,0,0), 12, 90, 42000, '#9DB8FF'), ('dolgu', (50,-60,5), (0,0,0), 50, 50, 26000, '#FFE3CC')]:
    alan(*a).parent = isik
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']
bg.inputs[0].default_value = srgb('#3A3530'); bg.inputs[1].default_value = .5
b2 = nt.nodes.new('ShaderNodeBackground'); lp = nt.nodes.new('ShaderNodeLightPath'); mx = nt.nodes.new('ShaderNodeMixShader')
tc = nt.nodes.new('ShaderNodeTexCoord'); vm = nt.nodes.new('ShaderNodeVectorMath'); vm.operation = 'DISTANCE'; vm.inputs[1].default_value = (.5,.42,0)
cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = srgb('#6A4A35'); cr.color_ramp.elements[1].color = srgb('#1A1918'); cr.color_ramp.elements[1].position = .62
nt.links.new(tc.outputs['Window'], vm.inputs[0]); nt.links.new(vm.outputs['Value'], cr.inputs[0]); nt.links.new(cr.outputs[0], b2.inputs[0])
nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); nt.links.new(bg.outputs[0], mx.inputs[1]); nt.links.new(b2.outputs[0], mx.inputs[2])
nt.links.new(mx.outputs[0], nt.nodes['World Output'].inputs[0])

# --- Kamera
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam
cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.lens = 50; cd.clip_start = .05; cd.clip_end = 2000; cd.shift_y = .07
cd.dof.use_dof = True
#  t, hedef(x,z), görüş yüksekliği, azimut°, yükseklik°
YOL = [(3.5,0,56,62,-14,8),(4.6,0,53,40,-8,6),(7.4,0,53,37,6,5),(8.5,0,31,42,10,6),(11.4,0,30,39,-6,9),(12.5,0,12.5,34,-9,6),
       (15.4,0,12,31,6,8),(16.5,0,1.7,8.2,8,5),(19.2,0,1.5,7.4,-5,7),(20.3,-.5,-.1,5.8,-22,13),(23.3,-.75,-.2,5.2,-34,17)]
def yumusak(x): return x*x*(3-2*x)
def yol(t, Y):
    for a, b in zip(Y, Y[1:]):
        if t <= b[0]:
            u = yumusak(max(0, min(1, (t-a[0])/(b[0]-a[0])))); break
    else: a = b = Y[-1]; u = 0
    v = [p+(q-p)*u for p, q in zip(a[1:], b[1:])]
    v[2] = math.exp(math.log(a[3])+(math.log(b[3])-math.log(a[3]))*u); return v
def kamera(hx, hy, hz, H, az, el, fst):
    d = H/(24/50); a, e = math.radians(az), math.radians(el)
    yon = Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))
    h = Vector((hx, hy, hz)); cam.location = h + yon*d; cam.rotation_euler = (-yon).to_track_quat('-Z', 'Y').to_euler()
    cd.dof.focus_distance = d; cd.dof.aperture_fstop = fst*d/60     # her ölçekte benzer bulanıklık
    isik.location = (0, 0, hz)
    
ETIKET = {'disli': (8.6,-2.2,48.6), 'filament': (0,-.9,62), 'kanat': (6.6,-3.5,33.2), 'isikes': (1.5,-.6,18.3), 'isitici': (7.3,-3.5,10.5), 'erimis': (0,-.97,9), 'delik': (.2,-.2,.3), 'giris': (.95,-.2,2.4), 'yeni': (-1.6,-.2,-.12), 'eski': (-1.6,-.23,-.62)}

def durum(i):
    t = i/FPS; sc.frame_set(i+1)
    vaz = t < KES1 or t >= KES2
    for o in duvar + [ust]: o.hide_render = vaz
    vazo.hide_render = not vaz
    if vaz:
        if t < KES1:
            kat = 58 + t/1.75; tam = int(kat); aci = (kat-tam)*2*math.pi; oran = kat
        else:
            u = (t-KES2)/(SURE-KES2); oran = min(VL-1, int(8 + (VL-9)*yumusak(min(1, u/.86)))); aci = (t-KES2)*2*math.pi*.9
        z = (int(oran)+1)*VLH
        bl.frame_duration = 100000; bl.frame_start = sc.frame_current - oran/VL*100000
        r = float(yaricap(aci, int(oran)*VLH)); px, py = r*math.cos(aci), r*math.sin(aci)
        kafa.location = (px, py, 0); vazo.location = (0,0,-z); tabla.location = (0,0,-z)
        if t < KES1:
            u = t/KES1; kamera(px*.8, py*.8, 2.5+2*u, 34-6*u, -28+22*u, 22-6*u, 3.5)
        else:
            u = yumusak(min(1, (t-KES2)/(SURE-KES2))); kamera(0,0,-4-9*u, 74+16*u, -30+45*u, 20-6*u, 7)
        if t >= KES2 and u > .9: kafa.location.z = (u-.9)*60
    else:
        ts = t-KES1; x = -2.2*ts + 20
        kafa.location = (0,0,0); tabla.location = (x, 0, -LH*KAT)
        for o in duvar: o.location.x = x*.5
        ust.location.x = x
        me = ust.data
        for k in range(24, 48): me.vertices[k].co.x = -x
        for k in range(24): me.vertices[k].co.x = -x-40
        me.update()
        hx, hz, H, az, el = yol(t, YOL); kamera(hx, 0, hz, H, az, el, 5)
    for o in duvar:
        if not vaz: o.location.x = ust.location.x*1.0 if abs(ust.location.x) < 35 else ust.location.x
    SERIT.default_value = HIZ*t
    D1.rotation_euler.y = HIZ*t/5.8; D2.rotation_euler.y = -HIZ*t/5.8 + math.pi/34
    bpy.context.view_layer.update()
    return {k: [round(c, 4) for c in world_to_camera_view(sc, cam, Vector(p))[:2]] for k, p in ETIKET.items()}

# --- Render
import addon_utils; addon_utils.enable('cycles')
sc.render.engine = 'CYCLES'; c = sc.cycles
c.device = 'CPU'; c.samples = 6; c.use_adaptive_sampling = True; c.adaptive_threshold = .1
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'; c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 3
c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
sc.render.use_persistent_data = True
sc.render.resolution_x, sc.render.resolution_y = 720, 1280; sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 96
sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.view_settings.exposure = -.12

if __name__ == '__main__':
    iz = [durum(i) for i in range(N)]
    json.dump({'fps': FPS, 'n': N, 'iz': iz}, open(os.path.join(OUT, 'iz.json'), 'w'))
    kareler = [int(k) for k in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(N)
    for i in kareler:
        yol_ = os.path.join(OUT, f'{i:05d}.jpg')
        if len(sys.argv) <= 2 and os.path.exists(yol_): continue
        durum(i); sc.render.filepath = yol_; bpy.ops.render.render(write_still=True)
