"""Işıklı Çam: isimli, sade yılbaşı gece lambası (tasarım görseli, Blender/Cycles). 1 birim = 1 cm; yaklaşık 13 x 11 x 19 cm, 3 parça: çam (vazo modu), isimli taban, yıldız.
Kullanım: python lamba_sade.py <outfit800.ttf klasörü> <çıktı.png> <gece|gunduz|yakin> <İSİM>      RD_OLCEK: render yüzdesi, RD_ORNEK: örnek sayısı
Dekor lamba.py ile aynıdır.
"""
import bpy, sys, os, math, random
from mathutils import Vector
DOK, CIKTI, MOD, ISIM = sys.argv[1:5]; PI = math.pi; G = MOD != 'gunduz'; random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; COL = sc.collection
def srgb(h): return tuple(((c/12.92) if c <= .04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2], 16)/255 for i in (1,3,5)))+(1,)
def mat(ad, col, rough=.5, em=None, guc=0., eks=None, lh=.09, yari=0.):   # eks: katman çizgisi yönü (x,y,z)
    m = bpy.data.materials.new(ad); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = srgb(col); b.inputs['Roughness'].default_value = rough
    if yari: b.inputs['Subsurface Weight'].default_value = yari; b.inputs['Subsurface Radius'].default_value = (.5,.4,.3)
    if em: b.inputs['Emission Color'].default_value = srgb(em); b.inputs['Emission Strength'].default_value = guc
    if eks:
        tc = nt.nodes.new('ShaderNodeTexCoord'); w = nt.nodes.new('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = eks; w.inputs['Scale'].default_value = .314/lh; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .30; bp.inputs['Distance'].default_value = .02
        nt.links.new(tc.outputs['Object'], w.inputs['Vector']); nt.links.new(w.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m
def egri(ad, m, konturlar, kal, y=0., bev=.05):          # xz düzleminde konturlar (ilk dış, diğerleri delik), y yönünde kalınlık
    cu = bpy.data.curves.new(ad, 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = kal/2-bev; cu.bevel_depth = bev; cu.bevel_resolution = 3
    for P in konturlar:
        s = cu.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u = True
        for p, q in zip(s.points, P): p.co = (q[0], q[1], 0, 1)
    o = bpy.data.objects.new(ad, cu); COL.objects.link(o); o.rotation_euler = (PI/2,0,0); o.location = (0,y,0); cu.materials.append(m); return o
def kutu(m, b, yer, bev=.1, seg=5, rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=yer, rotation=rot); o = bpy.context.object; o.scale = b; bpy.ops.object.transform_apply(location=False, rotation=False); o.data.materials.append(m)
    if bev: d = o.modifiers.new('b', 'BEVEL'); d.width = bev; d.segments = seg
    bpy.ops.object.shade_smooth(); return o
def kure(m, r, yer, olc=(1,1,1)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=yer, segments=40, ring_count=20); o = bpy.context.object; o.scale = olc; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def silindir(m, r, h, yer, rot=(0,0,0), bev=0): bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=yer, rotation=rot, vertices=64); o = bpy.context.object; o.data.materials.append(m); d = o.modifiers.new('b', 'BEVEL'); d.width = bev or .02; d.segments = 4; d.limit_method = 'ANGLE'; bpy.ops.object.shade_smooth(); return o
def isik(yer, guc, renk, r=.5, tip='POINT', hedef=None):
    l = bpy.data.lights.new('l', tip); l.energy = guc; l.color = srgb(renk)[:3]
    if tip == 'AREA': l.size = r
    else: l.shadow_soft_size = r
    o = bpy.data.objects.new('l', l); COL.objects.link(o); o.location = yer
    if hedef: o.rotation_euler = (Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler()
    o.visible_camera = False; return o
# ---------- malzemeler
BEYAZ = mat('beyaz', '#F6F1E6', .55, eks='Z'); KATB = mat('katb', '#F6F1E6', .6); YESIL = mat('yesil', '#1F5A45', .5, eks='Z'); ACIK = mat('acik', '#5E9A83', .6); TEPE = mat('tepe', '#A9CDBF', .7); KAR = mat('kar', '#FFFDF7', .75, yari=.3)
KIRMIZI = mat('kirmizi', '#D8432F', .45); CATI = mat('cati', '#8E2A20', .5); GOVDE = mat('govde', '#7A4A2C', .6)
TANE = mat('tane', '#FFFDF7', .6, '#FFF0CF', 5 if G else .5); SICAK = mat('sicak', '#FFF0D0', .5, '#FFB04A', 9 if G else 1.2); ISIMM = mat('isim', '#FFF6E6', .42, '#FFC27A', 1.15 if G else .12, eks='Z', yari=.3); YLD = mat('yld', '#FFE7A8', .4, '#FFA52E', 1.5 if G else .30, eks='Y')
# ---------- çam: tek duvar (vazo modu), spiral oluklu, içi boş; aşağısı LED mumun ışığıyla daha parlak
TB, HC, RC = 3.4, 13.2, 4.7
def cam_gov():
    nz, na = 150, 240; V = []; Y = []
    for i in range(nz+1):
        u = i/nz; r = (RC*(1-u)**.92+.32)*(1+.045*math.sin(u*PI*6)*(1-u))
        for k in range(na): a = 2*PI*k/na; q = r*(1+.115*(1-.45*u)*math.cos(12*a+7.5*u)); V.append((q*math.cos(a), q*math.sin(a), TB+HC*u))
    for i in range(nz):
        for k in range(na): Y.append((i*na+k, i*na+(k+1)%na, (i+1)*na+(k+1)%na, (i+1)*na+k))
    Y.append(tuple(nz*na+k for k in range(na))); m = bpy.data.meshes.new('cam'); m.from_pydata(V, [], Y); m.update(); o = bpy.data.objects.new('cam', m); COL.objects.link(o)
    for p in m.polygons: p.use_smooth = True
    return o
ISK = mat('isk', '#FFF3DF', .45, eks='Z', lh=.1, yari=.35); nt = ISK.node_tree; b = nt.nodes['Principled BSDF']; tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = TB; mr.inputs['From Max'].default_value = TB+HC
cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = srgb('#FFCB70'); e[1].color = srgb('#F07A12'); k = e.new(.45); k.color = srgb('#FFA238'); lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .35; ms = nt.nodes.new('ShaderNodeMapRange'); ms.inputs['To Min'].default_value = 1.05 if G else .12; ms.inputs['To Max'].default_value = .30 if G else .03
for x, y in ((tc.outputs['Object'], sp.inputs[0]), (sp.outputs['Z'], mr.inputs['Value']), (mr.outputs[0], cr.inputs[0]), (cr.outputs[0], b.inputs['Emission Color']), (lw.outputs['Facing'], ms.inputs['Value']), (ms.outputs[0], b.inputs['Emission Strength'])): nt.links.new(x, y)
cam_gov().data.materials.append(ISK)
def yildiz(r, ri): return [((r if k%2 == 0 else ri)*math.sin(k*PI/5), (r if k%2 == 0 else ri)*math.cos(k*PI/5)) for k in range(10)]
o = egri('yildiz', YLD, [yildiz(1.45,.72)], .7, 0, .18); o.location = (0,0,TB+HC+1.05)
TBN = mat('taban', '#1F5A45', .5, eks='Z'); kutu(TBN, (12.6,10.4,TB), (0,0,TB/2), .55, 8); silindir(TBN, 4.2, .4, (0,0,TB+.1), bev=.1)
cu = bpy.data.curves.new('isim', 'FONT'); cu.body = ISIM; cu.font = bpy.data.fonts.load(os.path.join(DOK, 'outfit800.ttf')); cu.size = 2.8; cu.space_character = 1.12; cu.extrude = .16; cu.bevel_depth = .04; cu.bevel_resolution = 3; cu.align_x = 'CENTER'; cu.materials.append(mat('isimk', '#FFF6E6', .5, '#FFD9A0', .42 if G else 0))
I = bpy.data.objects.new('isim', cu); COL.objects.link(I); I.rotation_euler = (PI/2,0,0); I.location = (0,-5.3,.68); bpy.context.view_layer.update(); s = min(1, 10.8/I.dimensions.x); I.scale = (s,s,1)
if G: isik((0,-7.6,7.5), 60, '#FFB765', 2.0); isik((0,7,7), 160, '#FFB05A', 2.0); [isik((x,-3,6), 60, '#FFB05A', 1.5) for x in (-7.5,7.5)]
# ---------- ortam
MASA = mat('masa', '#8A5A3A' if G else '#D9B48C', .38); nt = MASA.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.02,.35,1); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3; nz.inputs['Detail'].default_value = 7; cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = srgb('#4A2C1A' if G else '#B98B62'); cr.color_ramp.elements[1].color = srgb('#8B5A38' if G else '#E3C39E'); cr.color_ramp.elements[0].position = .3; cr.color_ramp.elements[1].position = .7
for a, c in ((tc.outputs['Object'], mp.inputs[0]), (mp.outputs[0], nz.inputs[0]), (nz.outputs[0], cr.inputs[0]), (cr.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color'])): nt.links.new(a, c)
kutu(MASA, (160,60,4), (0,8,-2), .3); kutu(mat('duvar', '#1E2740' if G else '#EFE4D2', .9), (300,1,160), (0,46,40), 0)
CAMY = mat('camy', '#1E4A35' if G else '#3B7A58', .7)
for x, y, s in ((-21,17,1.0),(23,22,1.3)):                                         # arkada bulanık çam ağaçları
    for k in range(4): bpy.ops.mesh.primitive_cone_add(radius1=(6-1.25*k)*s, radius2=.4, depth=7*s, location=(x,y,(5+4.3*k)*s), vertices=48); bpy.context.object.data.materials.append(CAMY)
BK = [mat(f'bk{k}', c, .5, c, 26 if G else 5) for k, c in enumerate(('#FFB04A','#FF6A3C','#FFD98A','#FF9A3C'))]
for k in range(46):
    s, (x, y) = ((1.0,(-21,17)) if k%2 else (1.3,(23,22))); h = random.random(); a = random.uniform(-PI, 0); kure(BK[k%4], .28, (x+(6.3-5.2*h)*s*math.cos(a), y+(6.3-5.2*h)*s*math.sin(a), (2+17*h)*s))
for k in range(26): x = -34+k*2.8; kure(BK[k%4], .3, (x, 40, 33-5*math.sin((k%13)/12*PI)))
SUS = [mat('s1', '#C93A2B', .18), mat('s2', '#E0A93A', .2)]; SUS[1].node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .9
kure(SUS[0], 1.7, (-13.2,-1.0,1.7)); kure(SUS[1], 1.15, (-11.3,-3.9,1.15)); kure(SUS[0], 1.2, (13.3,-2.6,1.2))
HED = mat('hed', '#D9CDB8', .7); KUR = mat('kur', '#C93A2B', .4); kutu(HED, (6,5.2,4.2), (15.2,3.6,2.1), .1, rot=(0,0,.3)); kutu(KUR, (.9,5.3,4.3), (15.2,3.6,2.1), .05, rot=(0,0,.3)); kutu(KUR, (6.1,.9,4.3), (15.2,3.6,2.1), .05, rot=(0,0,.3))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#31406B' if G else '#FFF4E6'); w.node_tree.nodes['Background'].inputs[1].default_value = .34 if G else .75
if G: isik((-24,-30,30), 11000, '#A9BCF0', 16, 'AREA', (0,0,8)); isik((26,-14,22), 4200, '#FFC08C', 10, 'AREA', (0,0,8))
else: isik((-26,-30,36), 21000, '#FFF3E2', 18, 'AREA', (0,0,8)); isik((28,-20,20), 5000, '#FFE3CC', 16, 'AREA', (0,0,8))
cam_ = bpy.data.cameras.new('c'); C = bpy.data.objects.new('c', cam_); COL.objects.link(C); sc.camera = C
yer, hed, cam_.lens = {'gece': ((-9,-56,16), (0,0,8.9), 84), 'gunduz': ((13,-55,17), (.3,0,8.9), 84), 'yakin': ((-13,-33,10.5), (0,-1,5.9), 78)}[MOD]
C.location = yer; C.rotation_euler = (Vector(hed)-Vector(yer)).to_track_quat('-Z','Y').to_euler(); cam_.sensor_width = 36; cam_.sensor_fit = 'HORIZONTAL'; cam_.dof.use_dof = True; cam_.dof.focus_distance = (Vector((0,-2.2,6))-Vector(yer)).length; cam_.dof.aperture_fstop = .045
sc.render.engine = 'CYCLES'; c = sc.cycles; c.samples = int(os.environ.get('RD_ORNEK', 200)); c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.max_bounces = 8; c.sample_clamp_indirect = 3; c.caustics_reflective = c.caustics_refractive = False
sc.render.resolution_x, sc.render.resolution_y = 1080, 1350; sc.render.resolution_percentage = int(os.environ.get('RD_OLCEK', 100)); sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = CIKTI; bpy.ops.render.render(write_still=True)
