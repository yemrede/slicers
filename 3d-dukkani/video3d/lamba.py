"""Yeni Yılın İlk Işığı: isimli yılbaşı gece lambası (tasarım görseli, Blender/Cycles). 1 birim = 1 cm; gövde 19 x 9 x 21 cm.
Kullanım: python lamba.py <outfit800.ttf klasörü> <çıktı.png> <gece|gunduz|yakin> <İSİM>      RD_OLCEK: render yüzdesi, RD_ORNEK: örnek sayısı
Parçalar: çerçeve, arka ışık paneli, iki sahne katmanı (arka tepeler, ön çamlar + ev), taban, isim, yıldız. Tasarım özgündür.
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
PAN = mat('panel', '#FFF2DC', .7); nt = PAN.node_tree; b = nt.nodes['Principled BSDF']         # arka panel: LED şeridin alttan yayılan ışığı
tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeVectorMath'); mp.operation = 'DISTANCE'; mp.inputs[1].default_value = (0,6.5,0); cr = nt.nodes.new('ShaderNodeValToRGB'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Max'].default_value = 13
nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs['Value'], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], cr.inputs['Fac']); e = cr.color_ramp.elements; e[0].color = srgb('#FFD58A'); e[1].color = srgb('#E8743A'); k = e.new(.5); k.color = srgb('#FFB057'); nt.links.new(cr.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.9 if G else .28
# ---------- gövde
Z0 = 1.6; R = 7.6; H = 10.4                                   # taban üstü, kemer yarıçapı, düz kenar
def kemer(r, h, n=48, z=Z0): return [(-r, z), (r, z)]+[(r*math.cos(a), z+h+r*math.sin(a)) for a in [PI*k/n for k in range(n+1)]]
CER = egri('cerceve', YESIL, [kemer(R, H), [(x, z+.55*(z < Z0+.01)) for x, z in kemer(R-.7, H)]], 5.0, .6, .12)
egri('panel', PAN, [kemer(R-.65, H)], .2, 2.6, .02)
kutu(YESIL, (19,9.4,1.6), (0,-.6,.8), .35)
tz = lambda x, a, b, c, d: a+b*math.sin(x*c+d)
def tepe(ad, m, f, kal, y): X = [-(R-.68)+k*(2*(R-.68))/80 for k in range(81)]; return egri(ad, m, [[(X[0], Z0+.1), (X[-1], Z0+.1)]+[(x, f(x)) for x in X[::-1]]], kal, y, .06)
tepe('t1', TEPE, lambda x: Z0+5.7+1.1*math.sin(x*.55+.6)+.35*math.sin(x*1.3), .5, 1.75); tepe('t2', ACIK, lambda x: Z0+4.0+.8*math.sin(x*.5+3.4), .5, .95); tepe('t3', KAR, lambda x: Z0+2.7+.45*math.sin(x*.62+1.2), .8, .0)
def cam(x, z, s, m, y, kal=.4, kar=False):
    P = [(0,3.9),(.75,2.75),(.4,2.75),(1.12,1.65),(.62,1.65),(1.5,.35),(.2,.35),(.2,-.3)]; P = P+[(-a, c) for a, c in P[:0:-1]]; egri('cam', m, [[(x+a*s, z+c*s) for a, c in P]], kal, y, .05)
    if kar:
        for a, c, w in ((0,3.35,.33),(0,2.3,.55),(0,1.15,.78)): egri('ck', KAR, [[(x+s*(a+w*math.cos(q)*(1-.3*math.sin(q))), z+s*(c+.17*math.sin(q)-.07*abs(math.cos(q*3)))) for q in [2*PI*k/40 for k in range(40)]]], kal+.14, y, .05)
for x, z, s in ((-5.6,6.1,.62),(-4.3,6.6,.78),(3.6,6.2,.7),(5.2,6.6,.86)): cam(x, z+.9, s, TEPE, 1.6, .35)
for x, z, s in ((-6.0,5.3,.95),(-3.0,4.6,.8),(1.9,5.0,.78),(6.0,5.4,.95)): cam(x, z, s, ACIK, .8, .4)
cam(-4.75, 4.0, 1.75, YESIL, -.35, .5, True); cam(5.35, 4.0, 1.3, YESIL, -.35, .5, True)
# ev
ex, ez = 1.15, Z0+2.7
egri('ev', KIRMIZI, [[(ex-1.75,ez-.3),(ex+1.75,ez-.3),(ex+1.75,ez+2.2),(ex,ez+3.9),(ex-1.75,ez+2.2)]], .7, -.45, .05)
for a in (-.95,.95): egri('pn', SICAK, [[(ex+a-.36,ez+.75),(ex+a+.36,ez+.75),(ex+a+.36,ez+1.6),(ex+a-.36,ez+1.6)]], .1, -.83, .02); egri('ph', KATB, [[(ex+a-.45,ez+.62),(ex+a+.45,ez+.62),(ex+a+.45,ez+.76),(ex+a-.45,ez+.76)]], .2, -.86, .02); egri('pd', KATB, [[(ex+a-.035,ez+.75),(ex+a+.035,ez+.75),(ex+a+.035,ez+1.6),(ex+a-.035,ez+1.6)]], .08, -.9, .01)
egri('kapi', GOVDE, [[(ex-.34,ez-.25),(ex+.34,ez-.25),(ex+.34,ez+1.0),(ex,ez+1.3),(ex-.34,ez+1.0)]], .12, -.83, .02); egri('tepepn', SICAK, [[(ex+.3*math.cos(q), ez+2.45+.3*math.sin(q)) for q in [2*PI*k/32 for k in range(32)]]], .1, -.83, .02)
egri('cati', KAR, [[(ex-2.15,ez+1.75),(ex-2.0,ez+2.35),(ex,ez+4.35),(ex+2.0,ez+2.35),(ex+2.15,ez+1.75),(ex+1.85,ez+1.72),(ex,ez+3.6),(ex-1.85,ez+1.72)]], 1.0, -.45, .1); egri('baca', CATI, [[(ex+1.0,ez+3.0),(ex+1.5,ez+3.0),(ex+1.5,ez+4.35),(ex+1.0,ez+4.35)]], .5, -.3, .04); egri('bk', KAR, [[(ex+.92,ez+4.3),(ex+1.58,ez+4.3),(ex+1.5,ez+4.6),(ex+1.0,ez+4.6)]], .6, -.3, .08)
# ay ve kar taneleri: arka panele yapışık
egri('ay', SICAK, [[(-2.3+1.15*math.cos(q), Z0+13.3+1.15*math.sin(q)) for q in [2*PI*k/64 for k in range(64)]]], .18, 2.4, .03)
kt = []
while len(kt) < 24:
    x, z = random.uniform(-6.3,6.3), random.uniform(10.5,18.6)
    if x*x+max(0,z-Z0-H)**2 < 39 and all((x-a)**2+(z-c)**2 > 1.3 for a, c in kt) and (x+2.3)**2+(z-14.9)**2 > 2.6: kt.append((x, z)); r = random.uniform(.09,.2); egri('kt', TANE, [[(x+r*math.cos(q), z+r*math.sin(q)) for q in [2*PI*k/20 for k in range(20)]]], .16, 2.42, .02)
# kemerin üstünde kar
def karkapak(a0, a1, kal, s0): n = 60; A = [a0+(a1-a0)*k/n for k in range(n+1)]; ic = [((R-.02)*math.cos(a), Z0+H+(R-.02)*math.sin(a)) for a in A]; dis = [((R+kal*math.sin(PI*k/n)**.45*(.85+.22*math.sin(a*9+s0)))*math.cos(a), Z0+H+(R+kal*math.sin(PI*k/n)**.45*(.85+.22*math.sin(a*9+s0)))*math.sin(a)) for k, a in enumerate(A)]; egri('kk', KAR, [ic+dis[::-1]], 5.3, .6, .12)
karkapak(.42, PI-.42, .75, 1.0)
# yıldız
def yildiz(r, ri): return [((r if k%2 == 0 else ri)*math.sin(k*PI/5), (r if k%2 == 0 else ri)*math.cos(k*PI/5)) for k in range(10)]
o = egri('yildiz', YLD, [[(x, z) for x, z in yildiz(1.75,.85)]], .8, .5, .2); o.location = (0,.5,Z0+H+R+2.15); silindir(YESIL, .16, 1.0, (0,.5,Z0+H+R+.6))
# isim ve taban karı
def isim(m, ek, on, kal, bev):          # ek: harf dış payı, on: ön yüz konumu
    cu = bpy.data.curves.new('isim', 'FONT'); cu.body = ISIM; cu.font = bpy.data.fonts.load(os.path.join(DOK, 'outfit800.ttf'), check_existing=True); cu.size = 5.0; cu.space_character = 1.16; cu.offset = ek; cu.extrude = kal/2; cu.bevel_depth = bev; cu.bevel_resolution = 3; cu.align_x = 'CENTER'; cu.materials.append(m)
    o = bpy.data.objects.new('isim', cu); COL.objects.link(o); o.rotation_euler = (PI/2,0,0); o.location = (0,on+kal/2,1.72); return o
I = isim(KIRMIZI, .07, -4.0, 1.1, .03); I2 = isim(ISIMM, -.03, -4.16, .3, .03); bpy.context.view_layer.update(); s = min(1, 16.6/I.dimensions.x)
for o in (I, I2): o.scale = (s,s,1)
for x, r in ((-8.6,.75),(-7.7,.5),(8.5,.8),(7.6,.45)): kure(KAR, r, (x,-2.6+random.random()*.5,1.6), (1,1.1,.62))
kure(KIRMIZI, .5, (8.2,-4.1,2.05)); kure(YLD, .36, (-8.2,-4.2,1.93))
# LED ışığı (gövde içinde)
if G: isik((0,1.0,Z0+9), 420, '#FFB765', 1.0); isik((0,-1.2,Z0+8.5), 330, '#FFC890', 1.4); isik((0,-2.4,3.2), 20, '#FFB05A', .8)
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
yer, hed, cam_.lens = {'gece': ((-9,-56,17), (0,0,9.9), 70), 'gunduz': ((13,-55,18), (.3,0,9.9), 70), 'yakin': ((-15,-31,11.5), (-.8,-1,6.4), 70)}[MOD]
C.location = yer; C.rotation_euler = (Vector(hed)-Vector(yer)).to_track_quat('-Z','Y').to_euler(); cam_.sensor_width = 36; cam_.sensor_fit = 'HORIZONTAL'; cam_.dof.use_dof = True; cam_.dof.focus_distance = (Vector((0,-2.2,6))-Vector(yer)).length; cam_.dof.aperture_fstop = .045
sc.render.engine = 'CYCLES'; c = sc.cycles; c.samples = int(os.environ.get('RD_ORNEK', 200)); c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.max_bounces = 8; c.sample_clamp_indirect = 3; c.caustics_reflective = c.caustics_refractive = False
sc.render.resolution_x, sc.render.resolution_y = 1080, 1350; sc.render.resolution_percentage = int(os.environ.get('RD_OLCEK', 100)); sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = CIKTI; bpy.ops.render.render(write_still=True)
