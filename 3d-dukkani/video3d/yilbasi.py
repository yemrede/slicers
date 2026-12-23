"""Yılbaşı filmi: bir ailenin çocuğuna bastığı hediyeler (Blender/Cycles, bpy modülü).
Kullanım: python yilbasi.py <doku_klasörü> aile            -> litofan için aile fotoğrafı (aile.png)
          python yilbasi.py <doku_klasörü> <kare_klasörü> [kare,kare,...]
Doku klasörü: outfit800.ttf, cizim.png (cizim.html'den), aile.png
"""
import bpy, bmesh, sys, os, json, math, random
import numpy as np
from mathutils import Vector, Matrix, Euler

DOK, OUT = sys.argv[1], sys.argv[2]; AILE = OUT == 'aile'
FPS = 24
T = dict(yazici=0, canavar=4, lamba=10.5, ejder=15.5, litofan=20.5, sabah=26, son=34)
N = int(T['son']*FPS)
random.seed(5)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene

def srgb(h):
    c = [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]
    return tuple((x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4) for x in c) + (1,)
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ys(x): x = cl(x); return x*x*(3-2*x)
def geri(x):                                      # hafif taşan yaylanma
    x = cl(x); return 1 + 2.7*(x-1)**3 + 1.7*(x-1)**2

# ---------- malzemeler
def mat(ad, col, metal=0., rough=.45, em=None, guc=0., **kw):
    m = bpy.data.materials.new(ad); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = srgb(col); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
    if em: b.inputs['Emission Color'].default_value = srgb(em); b.inputs['Emission Strength'].default_value = guc
    for k, v in kw.items(): b.inputs[k.replace('_', ' ')].default_value = v
    return m
KESIM = {}
def baski(ad, col, grup, rough=.34, col2=None, lh=.13, em=None):
    """3B baskı görünümü: katman izi + 'grup' yüksekliğine kadar basılmış görünme."""
    m = mat(ad, col, 0, rough, em=em, Coat_Weight=.25); nt = m.node_tree; L = nt.links; nn = nt.nodes.new; p = nt.nodes['Principled BSDF']
    tc = nn('ShaderNodeTexCoord'); sp = nn('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sp.inputs[0])
    mu = nn('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 2*math.pi/lh; L.new(sp.outputs[2], mu.inputs[0])
    si = nn('ShaderNodeMath'); si.operation = 'SINE'; L.new(mu.outputs[0], si.inputs[0])
    bu = nn('ShaderNodeBump'); bu.inputs['Strength'].default_value = .5; bu.inputs['Distance'].default_value = .018; L.new(si.outputs[0], bu.inputs['Height']); L.new(bu.outputs[0], p.inputs['Normal'])
    if grup:
        ge = nn('ShaderNodeNewGeometry'); s2 = nn('ShaderNodeSeparateXYZ'); L.new(ge.outputs['Position'], s2.inputs[0])
        gt = nn('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 999; L.new(s2.outputs[2], gt.inputs[0])
        tr = nn('ShaderNodeBsdfTransparent'); mx = nn('ShaderNodeMixShader'); L.new(gt.outputs[0], mx.inputs[0]); L.new(p.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2])
        L.new(mx.outputs[0], nt.nodes['Material Output'].inputs[0]); KESIM.setdefault(grup, []).append(gt.inputs[1])
    return m
def kes(grup, z):
    for i in KESIM[grup]: i.default_value = z
def resim_mat(ad, yol, rough=.8, em=0.):
    m = mat(ad, '#FFFFFF', 0, rough); nt = m.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(yol); p = nt.nodes['Principled BSDF']
    nt.links.new(t.outputs[0], p.inputs['Base Color'])
    if em: nt.links.new(t.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = em
    return m
def hale_mat(ad, col, guc):                       # kameraya dönük yumuşak ışık halesi
    m = bpy.data.materials.new(ad); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); nn = nt.nodes.new
    tc = nn('ShaderNodeTexCoord'); ln = nn('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; mr = nn('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHERSTEP'
    mr.inputs['From Min'].default_value = 0; mr.inputs['From Max'].default_value = 1; mr.inputs['To Min'].default_value = 1; mr.inputs['To Max'].default_value = 0
    pw = nn('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 2.2; mu = nn('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = guc
    em = nn('ShaderNodeEmission'); em.inputs[0].default_value = srgb(col); tr = nn('ShaderNodeBsdfTransparent'); ad_ = nn('ShaderNodeAddShader'); o = nn('ShaderNodeOutputMaterial'); L = nt.links
    L.new(tc.outputs['Object'], ln.inputs[0]); L.new(ln.outputs['Value'], mr.inputs['Value']); L.new(mr.outputs[0], pw.inputs[0]); L.new(pw.outputs[0], mu.inputs[0]); L.new(mu.outputs[0], em.inputs[1])
    L.new(em.outputs[0], ad_.inputs[0]); L.new(tr.outputs[0], ad_.inputs[1]); L.new(ad_.outputs[0], o.inputs[0]); m['g'] = 1; return m, mu.inputs[1]

# ---------- geometri
def son(m=None, smooth=True, ang=40):
    o = bpy.context.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    if m: o.data.materials.append(m)
    if smooth: o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(ang))
    return o
def kure(m, r, loc=(0,0,0), sc_=(1,1,1), rot=(0,0,0), seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=seg, ring_count=seg//2, location=loc, scale=sc_, rotation=rot); return son(m)
def koni(m, r1, r2, h, loc=(0,0,0), rot=(0,0,0), v=40, sc_=(1,1,1)):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=h, vertices=v, location=loc, rotation=rot, scale=sc_); return son(m)
def kutu(m, s, loc=(0,0,0), rot=(0,0,0), bev=.12):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, scale=s, rotation=rot); o = son(m, False)
    if bev:
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=3, profile=.5, affect='EDGES'); bm.to_mesh(o.data); bm.free()
        o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(50))
    return o
def boru(m, pts, r, seg=10, kapak=True):          # noktalar boyunca yuvarlak uçlu boru
    cu = bpy.data.curves.new('b', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 5; cu.use_fill_caps = True
    sp = cu.splines.new('POLY'); sp.points.add(len(pts)-1)
    for q, a in zip(sp.points, pts): q.co = (*a, 1)
    o = bpy.data.objects.new('b', cu); sc.collection.objects.link(o)
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.convert(target='MESH')
    o = bpy.context.object; o.data.materials.clear(); o.data.materials.append(m); o.data.shade_smooth()
    return birles([o, kure(m, r, pts[0], seg=16), kure(m, r, pts[-1], seg=16)]) if kapak else o
def birles(L, ad=None, ata=None, loc=None):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L: o.select_set(True)
    bpy.context.view_layer.objects.active = L[0]
    if len(L) > 1: bpy.ops.object.join()
    o = bpy.context.object
    if ad: o.name = ad
    if ata: o.parent = ata
    if loc: o.location = loc
    return o
def bos(ad, ata=None, loc=(0,0,0)):
    o = bpy.data.objects.new(ad, None); sc.collection.objects.link(o); o.parent = ata; o.location = loc; return o
def torna(m, prof, n=64):
    v = [(r*math.cos(2*math.pi*i/n), r*math.sin(2*math.pi*i/n), z) for i in range(n) for r, z in prof]; P = len(prof)
    f = [(i*P+k, ((i+1)%n)*P+k, ((i+1)%n)*P+k+1, i*P+k+1) for i in range(n) for k in range(P-1)]
    me = bpy.data.meshes.new('t'); me.from_pydata(v, [], f); me.update(); o = bpy.data.objects.new('t', me); sc.collection.objects.link(o); me.materials.append(m); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(45)); return o
def yazi(m, s, boy, der, loc=(0,0,0), bev=.06):
    cu = bpy.data.curves.new('y', 'FONT'); cu.body = s; cu.font = bpy.data.fonts.load(os.path.join(DOK, 'outfit800.ttf'), check_existing=True)
    cu.size = boy; cu.extrude = der/2; cu.bevel_depth = bev; cu.bevel_resolution = 2; cu.align_x = 'CENTER'; cu.resolution_u = 16; cu.space_character = 1.04
    o = bpy.data.objects.new('y', cu); sc.collection.objects.link(o); o.rotation_euler = (math.pi/2, 0, 0); o.location = loc
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.convert(target='MESH')
    o = son(None, True, 35); o.data.materials.clear(); o.data.materials.append(m); return o
def gorunur(kok, v):
    for o in [kok] + list(kok.children_recursive): o.hide_render = not v

SIYAH = mat('siyah', '#18181B', 0, .22, Coat_Weight=.6); BEYAZ = mat('beyaz', '#FFFFFF', 0, .35); PEMBE = mat('yanak', '#FF9C94', 0, .6); AGIZ = mat('agiz', '#A33A3A', 0, .6)

# ---------- CANAVAR (çizimin oyuncağı)
def canavar(ad, grup):
    A = bos(ad); G = baski(ad+'g', '#2FBFA3', grup); B = baski(ad+'b', '#F26B2A', grup); W = baski(ad+'w', '#FFFFFF', grup, lh=.1); K = baski(ad+'k', '#1B1B1F', grup, .2); S = baski(ad+'s', '#8FE3CF', grup)
    g = [kure(G, 2.35, (0,0,3.55), (1.02,.86,1.14), seg=64), kure(S, 1.4, (0,-.92,1.95), (1,.74,.66))]
    for s in (-1, 1):
        g += [koni(G, .62, .56, 1.5, (s*.95,0,.95)), kure(G, .85, (s*1.02,-.28,.42), (1,1.3,.5)), koni(B, .52, .06, 1.7, (s*1.45,0,6.45), (0,s*.42,0))]
        g += [kure(S, .3, (s*1.75,-1.02,4.35), (1,.45,1)), kure(S, .2, (s*1.98,-.75,3.7), (1,.6,1))]
    g += [kure(W, 1.0, (0,-1.55,4.55), (1,.62,1), seg=48), kure(K, .5, (.05,-2.0,4.55), (1,.45,1)), kure(W, .15, (.24,-2.24,4.74), seg=16)]
    yz = lambda x, z: -2.02*math.sqrt(max(0, 1-(x/2.4)**2-((z-3.55)/2.68)**2))
    ag = [(x, 3.34-.42*(1-(x/1.05)**2)) for x in np.linspace(-1.05, 1.05, 25)]
    g += [boru(K, [(x, yz(x,z)-.05, z) for x, z in ag], .085)]
    g += [kutu(W, (.27,.16,.3), (x, yz(x,2.88)-.07, 2.86), bev=.04) for x in (-.36, .36)]
    birles(g, ad+'_govde', A); A['kol'] = 1
    for s in (-1, 1):
        k = birles([boru(G, [(0,0,0), (s*.75,-.1,.35), (s*1.25,-.15,1.25)], .36), kure(G, .5, (s*1.3,-.15,1.5))], f'{ad}_kol{s}', A, (s*2.15, 0, 3.75))
    return A
CAN = canavar('canavar', 'canavar')
KOL = {s: bpy.data.objects[f'canavar_kol{s}'] for s in (-1, 1)}

# ---------- İSİM LAMBASI
LAM = bos('lamba'); Lg = baski('l_govde', '#F26B2A', 'lamba'); Ly = baski('l_yuz', '#FFF6E6', 'lamba', .5, em='#FFC46B'); LYE = Ly.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
birles([kutu(Lg, (9.4,2.5,.9), (0,0,.45), bev=.3), yazi(Lg, 'ADA', 4.6, 1.3, (0,.1,.85), .08)], 'lamba_govde', LAM)
birles([yazi(Ly, 'ADA', 4.6, .5, (0,-.62,.85), .03)], 'lamba_yuz', LAM)
def yildiz(m, R, der, loc, ic=.5):
    v = []; 
    for y in (-der/2, der/2):
        for i in range(10): a = math.pi/2 + i*math.pi/5; r = R if i%2 == 0 else R*ic; v.append((r*math.cos(a), y, r*math.sin(a)))
    v += [(0,-der*.95,0), (0,der*.95,0)]; f = []
    for i in range(10): j = (i+1)%10; f += [(i, j, 20), (j+10, i+10, 21), (i, i+10, j+10, j)]
    me = bpy.data.meshes.new('yil'); me.from_pydata([(a+loc[0], b+loc[1], c+loc[2]) for a, b, c in v], [], f); me.update()
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('yil', me); sc.collection.objects.link(o); me.materials.append(m); return o
birles([yildiz(Ly, .95, .6, (3.6,-.2,5.1), .52), boru(Lg, [(3.6,0,.8),(3.6,0,4.6)], .12)], 'lamba_yildiz', LAM)

# ---------- EKLEMLİ EJDERHA
EJ = bos('ejder'); NS = 22; SEG = []
def karis(a, b, u):
    A = [int(a[i:i+2],16) for i in (1,3,5)]; B = [int(b[i:i+2],16) for i in (1,3,5)]; return '#' + ''.join(f'{round(x+(y-x)*u):02X}' for x, y in zip(A, B))
def ejrenk(u): return karis('#FFB01F', '#F2452A', u*2) if u < .5 else karis('#F2452A', '#8E2BD9', u*2-1)
for i in range(NS):
    u = i/(NS-1); r = (1.02 if i > 2 else .85+.06*i) * (1 - .78*max(0, (u-.25)/.75)**1.15); M = baski(f'ej{i}', ejrenk(u), 'ejder', .22)
    p = [kure(M, r, (0,0,r*.72), (.62,1,.74), seg=28), koni(M, r*.42, .02, r*1.0, (0,0,r*1.66), (0,-.25,0), 5, (1,.45,1)), boru(M, [(-.2,0,r*.62),(.85,0,r*.62)], r*.3)]
    for s in (-1, 1): p.append(koni(M, r*.3, .02, r*.8, (-.05, s*r*1.12, r*.5), (s*-1.9,0,0), 5, (1,1,1)))
    if i in (4, 11):
        for s in (-1, 1): p += [boru(M, [(0,s*.7,.7),(-.35,s*1.55,.55),(-.75,s*1.75,.2)], .24), kure(M, .34, (-.85,s*1.78,.2), (1.3,1,.6), seg=20)]
    o = birles(p, f'seg{i}', EJ); SEG.append((o, r))
KM = baski('ejk', ejrenk(0), 'ejder', .22); KB = baski('ejb', '#FFE9A8', 'ejder', .3); KS = baski('ejs', '#17171A', 'ejder', .15); KW = baski('ejw', '#FFFFFF', 'ejder', .2)
g = [kure(KM, 1.25, (-.2,0,1.15), (1.05,.95,.82), seg=48), kure(KM, .85, (-1.35,0,.85), (1.15,.92,.68), seg=40), boru(KM, [(0,0,.7),(1,0,.7)], .4)]
for s in (-1, 1):
    g += [boru(KB, [(.2,s*.55,1.95),(.75,s*.8,2.55),(1.5,s*.95,2.8)], .19), kure(KW, .4, (-.82,s*.68,1.62), seg=28), kure(KS, .27, (-1.06,s*.76,1.66), seg=24), kure(KW, .08, (-1.28,s*.78,1.78), seg=12)]
    g += [kure(KS, .09, (-2.2,s*.3,1.12), seg=12), koni(KM, .5, .03, 1.3, (.35,s*1.25,1.35), (s*-1.35,0,0), 5, (.9,1,.4))]
KAFA = birles(g, 'ej_kafa', EJ)
def ejder_poz(t, buyuk=1., x0=-3.0, y0=-1.2, rz=0.):
    """Omurga: dalgalanan bir yol; parçalar yol üstünde sıralanır."""
    def P(s):                                     # s: kafadan kuyruğa uzaklık
        return 1.25*math.sin(s*.40 - t*3.1)*min(1, .35+s*.12)
    x, y, yon = 0., 0., 0.; ort = []; s = 0.; ds = .1; pts = [(0,0,0)]
    while s < 30: yon = P(s) + .02*s; x += math.cos(yon)*ds; y += math.sin(yon)*ds; s += ds; pts.append((x, y, yon))
    def al(s): return pts[min(len(pts)-1, int(s/ds))]
    KAFA.location = (0,0,.08+.08*math.sin(t*6)); KAFA.rotation_euler = (0, 0, P(0)*.6 + .15*math.sin(t*3.1)); s = 1.5
    for i, (o, r) in enumerate(SEG):
        a = al(s); o.location = (a[0], a[1], 0); o.rotation_euler = (0, 0, a[2]); s += .62*r + .42
    EJ.scale = (buyuk,)*3; EJ.location = (x0, y0, 0); EJ.rotation_euler = (0,0,rz)

# ---------- LİTOFAN
LIT = bos('litofan'); Lc = baski('lit_c', '#F26B2A', 'litofan')
def panel():
    m = mat('lit_p', '#F4F1EA', 0, .55); nt = m.node_tree; L = nt.links; p = nt.nodes['Principled BSDF']; yol_ = os.path.join(DOK, 'aile.png')
    n, H, W = 40, 6.6, 6.6; v = []; uv = []
    for i in range(n+1):
        a = (i/n-.5)*.85; R = W/.85
        for z in (0, H): v.append((R*math.sin(a), R*(1-math.cos(a))*-1, z)); uv.append((i/n, z/H))
    f = [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n)]; me = bpy.data.meshes.new('pan'); me.from_pydata(v, [], f); u = me.uv_layers.new()
    for l in me.loops: u.data[l.index].uv = uv[l.vertex_index]
    me.update(); o = bpy.data.objects.new('lit_panel', me); sc.collection.objects.link(o); me.materials.append(m); me.shade_smooth()
    es = None
    if os.path.exists(yol_):
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(yol_); t.image.colorspace_settings.name = 'Non-Color'; t.extension = 'EXTEND'
        bu = nt.nodes.new('ShaderNodeBump'); bu.invert = True; bu.inputs['Strength'].default_value = .55; bu.inputs['Distance'].default_value = .12; L.new(t.outputs[0], bu.inputs['Height']); L.new(bu.outputs[0], p.inputs['Normal'])
        cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = srgb('#1E0D05'); e[0].position = .05; e[1].color = srgb('#FFF3D8'); e[1].position = .95; k = e.new(.5); k.color = srgb('#B86A2C')
        L.new(t.outputs[0], cr.inputs[0]); L.new(cr.outputs[0], p.inputs['Emission Color'])
    # kesim
    ge = nt.nodes.new('ShaderNodeNewGeometry'); s2 = nt.nodes.new('ShaderNodeSeparateXYZ'); L.new(ge.outputs['Position'], s2.inputs[0]); gt = nt.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 999; L.new(s2.outputs[2], gt.inputs[0])
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); L.new(gt.outputs[0], mx.inputs[0]); L.new(p.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], nt.nodes['Material Output'].inputs[0]); KESIM['litofan'].append(gt.inputs[1])
    return o, p.inputs['Emission Strength'], p.inputs['Base Color']
PAN, LITE, LITB = panel(); PAN.parent = LIT; PAN.location = (0, 0, 1.0)
c = []
def yay(z, r, dy=0): 
    R = 6.6/.85; return [(R*math.sin((i/24-.5)*.89), -R*(1-math.cos((i/24-.5)*.89))+dy, z) for i in range(25)]
c += [boru(Lc, yay(.85, .3), .32), boru(Lc, yay(7.65, .3), .32)]
for s in (0, -1): a = yay(0, 0)[s]; c.append(boru(Lc, [(a[0],a[1],.85),(a[0],a[1],7.65)], .32))
c.append(kutu(Lc, (6.2,2.6,.7), (0,.1,.35), bev=.25)); birles(c, 'lit_cerceve', LIT)

# ---------- YAZICI
YAZ = bos('yazici'); GV = mat('y_govde', '#2B2B30', .2, .42); MT = mat('y_metal', '#B9BDC4', 1, .3); TR = mat('y_tur', '#F26B2A', 0, .3, Coat_Weight=.5); EK = mat('y_ekran', '#0E1A1A', 0, .2, em='#5CE0C8', guc=1.6); PEI = mat('y_pei', '#3A342C', .5, .5)
birles([kutu(GV, (13,12,1.5), (0,0,.95), bev=.35), kutu(TR, (13.05,.2,.22), (0,-5.95,1.35), bev=.05), kutu(EK, (2.8,.12,.75), (4.1,-6.02,.85), bev=.04), kutu(GV, (1.1,1.5,15.5), (-6,1.2,9), bev=.25), kutu(GV, (1.1,1.5,15.5), (6,1.2,9), bev=.25), kutu(GV, (13.1,1.5,1.1), (0,1.2,16.8), bev=.25)]
       + [koni(MT, .2, .2, 14, (s*5.2,1.0,9)) for s in (-1, 1)] + [kutu(GV, (1.2,1.2,.4), (sx*5.2,sy*4.6,.2)) for sx in (-1,1) for sy in (-1,1)], 'y_sabit', YAZ)
TAB = birles([kutu(PEI, (10.2,10,.3), (0,0,2.15), bev=.08), kutu(MT, (9,8.6,.25), (0,0,1.9), bev=.05)], 'y_tabla', YAZ)
KOP = birles([kutu(MT, (11.6,.8,.7), (0,.8,0), bev=.1), kutu(GV, (1.3,1.9,1.5), (-6,1,0)), kutu(GV, (1.3,1.9,1.5), (6,1,0))], 'y_kopru', YAZ)
SICAK = mat('y_sicak', '#FFB35C', 0, .4, em='#FF8A2A', guc=5)
def kafa_yap(ad, ata):
    return birles([kutu(TR, (2.1,1.9,2.2), (0,-.5,.5), bev=.3), koni(GV, .62, .62, .16, (0,-1.5,.55), (math.pi/2,0,0)), koni(MT, .2, .55, .7, (0,-.5,-1.0)), kure(SICAK, .13, (0,-.5,-1.36), seg=16)], ad, ata)
YK = kafa_yap('y_kafa', KOP)
MAK = birles([koni(TR, 2.3, 2.3, 1.2, (0,0,0), (0,math.pi/2,0)), koni(GV, 2.6, 2.6, .15, (-.68,0,0), (0,math.pi/2,0)), koni(GV, 2.6, 2.6, .15, (.68,0,0), (0,math.pi/2,0))], 'y_makara', YAZ, (3.2,1.3,19.8))
NZ = bos('serbest'); kafa_yap('nz', NZ)            # diğer sahnelerdeki kafa

# ---------- ODA (gece masası)
ODA = bos('oda')
AH = mat('ahsap', '#8A5A3A', 0, .5); nt = AH.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.12,1.6,1); no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.1; no.inputs['Detail'].default_value = 5
cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = srgb('#6B4128'); cr.color_ramp.elements[0].position = .3; cr.color_ramp.elements[1].color = srgb('#A87249'); cr.color_ramp.elements[1].position = .72
for a, b in ((tc.outputs['Object'], mp.inputs[0]), (mp.outputs[0], no.inputs['Vector']), (no.outputs[0], cr.inputs[0]), (cr.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color'])): nt.links.new(a, b)
DUV = mat('duvar', '#33446E', 0, .85); CER = mat('cerceve', '#E9E4D8', 0, .5)
YD = 11
kutu(AH, (80,40,1), (0,-9,-.5), bev=.15).parent = ODA
kutu(DUV, (90,.5,60), (0,YD+.3,20), bev=0).parent = ODA
def pencere(ata, cx, cz, w, h, y, gok):
    p = [kutu(CER, (w+1,.8,.6), (cx,y,cz-h/2-.2)), kutu(CER, (w+1,.8,.6), (cx,y,cz+h/2+.2)), kutu(CER, (.6,.7,h+.3), (cx-w/2-.2,y,cz)), kutu(CER, (.6,.7,h+.3), (cx+w/2+.2,y,cz)), kutu(CER, (.26,.5,h), (cx,y,cz), bev=.05), kutu(CER, (w,.42,.24), (cx,y,cz), bev=.05), kutu(CER, (w+2,1.5,.35), (cx,y-.4,cz-h/2-.65))]
    p.append(kure(BEYAZ, 1, (cx,y-.3,cz-h/2-.42), (w/2*.95,.55,.4)))
    birles(p, 'pencere', ata); bpy.ops.mesh.primitive_plane_add(size=1, location=(cx,y-.02,cz), rotation=(math.pi/2,0,0)); bpy.context.object.scale = (w,h,1); g = son(gok, False); g.parent = ata
def gok_mat(ad, ust, alt, guc):
    m = mat(ad, '#000000', 0, .9); nt = m.node_tree; ge = nt.nodes.new('ShaderNodeNewGeometry'); s = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 8; mr.inputs['From Max'].default_value = 24
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = srgb(alt); mx.inputs[7].default_value = srgb(ust); p = nt.nodes['Principled BSDF']
    for a, b in ((ge.outputs['Position'], s.inputs[0]), (s.outputs[2], mr.inputs['Value']), (mr.outputs[0], mx.inputs[0]), (mx.outputs[2], p.inputs['Emission Color'])): nt.links.new(a, b)
    p.inputs['Emission Strength'].default_value = guc; return m
pencere(ODA, 5.2, 15.5, 8.5, 12, YD-.1, gok_mat('gece', '#122046', '#3D5C9E', 1.0))
AY = mat('ay', '#FFF6DA', 0, .9, em='#FFF1C9', guc=2.2); kure(AY, 1.05, (7.3,YD-.2,18.6), (1,.06,1)).parent = ODA
CIZ = resim_mat('cizim', os.path.join(DOK, 'cizim.png')) if not AILE else BEYAZ
bpy.ops.mesh.primitive_plane_add(size=1, location=(0,0,0), rotation=(math.pi/2,0,0)); bpy.context.object.scale = (7.2,8.8,1); KAG = son(CIZ, False); KAG.parent = ODA
BANT = mat('bant', '#F26B2A', 0, .6); kb = kutu(BANT, (1.6,.05,.55), (0,-.05,4.35), (0,.08,0), bev=0); kb.parent = KAG
# pencere karı ve ışık telleri
KAR = []; km = mat('kar', '#FFFFFF', 0, .9, em='#FFFFFF', guc=1.1)
for i in range(46):
    r = random.uniform(.05,.13); o = kure(km, r, seg=8); o.parent = ODA; KAR.append((o, random.uniform(1.2,9.2), random.uniform(0,12), random.uniform(1.1,2.2), random.uniform(0,6)))
AMP = ['#FFC76B', '#FF7A3C', '#FFE2A8', '#FF9C94']; HAL = [hale_mat(f'h{i}', c, .75) for i, c in enumerate(AMP)]; AMPM = [mat(f'a{i}', c, 0, .4, em=c, guc=4) for i, c in enumerate(AMP)]
DISK = []
def ampul(ata, p, i, R=1.15, r=.17):
    kure(AMPM[i%4], r, p, seg=14).parent = ata; bpy.ops.mesh.primitive_circle_add(vertices=32, radius=1, fill_type='NGON'); d = bpy.context.object; d.data.materials.append(HAL[i%4][0]); d.scale = (R,)*3; d.location = Vector(p) + Vector((0,-.25,0)); d.rotation_euler = (math.pi/2,0,0); d.parent = ata; d.visible_diffuse = d.visible_glossy = d.visible_shadow = False; DISK.append(d)
def tel(ata, x0, x1, z0, sark, n, y):
    K = mat('tel', '#22301F', 0, .7); pts = []
    for i in range(n*4+1):
        u = i/(n*4); pts.append((x0+(x1-x0)*u, y, z0 - sark*(1-(2*((u*3)%1)-1)**2)))
    boru(K, pts, .05, kapak=False).parent = ata
    for i in range(n): p = pts[i*4+2]; ampul(ata, (p[0], y-.1, p[2]-.25), i)
tel(ODA, -16, 16, 25, 2.4, 22, YD-.3); tel(ODA, -16, 16, 7.9, 1.6, 20, YD-.3)

# ---------- SABAH (salon, ağaç, aile)
SAB = bos('sabah'); DS = mat('duvar_s', '#E9DCCB', 0, .9); HALI = mat('hali', '#C9502A', 0, .95); HB = mat('hali2', '#F6E7D0', 0, .95)
kutu(AH, (90,60,1), (0,-9,-.5), bev=.1).parent = SAB; kutu(DS, (90,.5,60), (0,YD+.3,20), bev=0).parent = SAB; kutu(CER, (90,.4,1.6), (0,YD,.8), bev=.1).parent = SAB
koni(HB, 10.4, 10.4, .1, (0,-2.5,.05), v=96).parent = SAB; koni(HALI, 9.6, 9.6, .16, (0,-2.5,.07), v=96).parent = SAB; koni(HB, 6.6, 6.6, .2, (0,-2.5,.07), v=96).parent = SAB; koni(HALI, 6.1, 6.1, .24, (0,-2.5,.07), v=96).parent = SAB
pencere(SAB, -6.2, 14.5, 7, 11, YD-.1, gok_mat('gunduz', '#A9D2F2', '#FFE9C9', 1.25))
AG = bos('agac', SAB, (1.6,5.2,0)); YES = [mat('yes1', '#2C7A4B', 0, .75), mat('yes2', '#35905A', 0, .75)]; GOV = mat('govde', '#6B4128', 0, .8); SM = bpy.data.objects
g = [koni(GOV, .7, .6, 2.5, (0,0,1.2))]; KATL = [(4.9,1.8,5.2),(4.1,4.6,4.8),(3.2,7.4,4.3),(2.2,10.0,3.8)]
for q, (R, z, h) in enumerate(KATL):
    n = 72; pr = []
    v = [(0,0,z+h)]; 
    for u, k in ((.35,0),(.7,0),(1.,1),(.93,2)):
        for i in range(n): a = 2*math.pi*i/n; w = abs(math.sin(a*6+q)); rr = R*u*(1-.0*k) + (.28*w if k else 0); v.append((rr*math.cos(a), rr*math.sin(a), z + h*(1-u**.85) - (.35*w if k == 1 else (.1 if k == 2 else 0))))
    f = [(0, 1+i, 1+(i+1)%n) for i in range(n)] + [(1+r*n+i, 1+(r+1)*n+i, 1+(r+1)*n+(i+1)%n, 1+r*n+(i+1)%n) for r in range(3) for i in range(n)] + [tuple(1+3*n+i for i in range(n))]
    me = bpy.data.meshes.new('kat'); me.from_pydata(v, [], f); me.update(); o = bpy.data.objects.new('kat', me); sc.collection.objects.link(o); me.materials.append(YES[q%2]); me.shade_smooth(); g.append(o)
birles(g, 'agac_g', AG)
SUS = [baski(f'sus{i}', c, None, .25) for i, c in enumerate(['#F26B2A','#E5484D','#FFC53D','#F7F5F0'])]; k = 0
for q, (R, z, h) in enumerate(KATL):
    for i in range(9 - q):
        a = -math.pi/2 + (i-(8-q)/2)*(math.pi*.98/(9-q)); u = .72 + .16*(i%2); rr = R*u + .12; p = (rr*math.cos(a), rr*math.sin(a), z + h*(1-u**.85)); k += 1
        if k % 2: ampul(AG, p, k, .75, .15)
        else: kure(SUS[k//2%4], .42, (p[0],p[1],p[2]-.1), seg=24).parent = AG
YM = baski('tepe', '#FFB01F', None, .25, em='#FFA020'); YM.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .7; TEPE = yildiz(YM, 1.35, .7, (0,0,0), .48); TEPE.parent = AG; TEPE.location = (0,0,14.4)
def paket(s, loc, rot, a, b):
    A = bos('paket', SAB, loc); A.rotation_euler.z = rot; ma, mb = mat('pk', a, 0, .5), mat('pk2', b, 0, .35)
    g = [kutu(ma, s, (0,0,s[2]/2), bev=.1), kutu(mb, (s[0]*.18,s[1]*1.02,s[2]*1.02), (0,0,s[2]/2), bev=.03), kutu(mb, (s[0]*1.02,s[1]*.18,s[2]*1.02), (0,0,s[2]/2), bev=.03)]
    for q in (-1, 1): g.append(kure(mb, .5, (q*.45,0,s[2]+.3), (1,.45,.6), (0,q*-.5,0), seg=24))
    birles(g, None, A); return A
P1 = paket((3.4,3,2.4), (-4.4,-2.2,0), .25, '#F7F5F0', '#F26B2A'); P2 = paket((3.6,3,1.9), (4.6,-2.4,0), -.2, '#2F6FB5', '#FFC53D'); paket((2.6,2.6,2.6), (5.6,2.4,0), .5, '#E5484D', '#F7F5F0'); paket((2.4,2.4,1.7), (-2.2,2.2,0), .1, '#35905A', '#FFC53D')

TEN = mat('ten', '#F3BE98', 0, .55, Subsurface_Weight=0.)
def kisi(ad, boy, kiyafet, kiyafet2, sac, tip):
    """Tahta oyuncak gibi yuvarlak hatlı karakter. boy: ölçek"""
    A = bos(ad, SAB); G = mat(ad+'k', kiyafet, 0, .8); G2 = mat(ad+'k2', kiyafet2, 0, .8); S = mat(ad+'s', sac, 0, .55); g = []
    g.append(torna(G, [(0,.0),(1.45,0),(1.62,.25),(1.6,1.2),(1.42,2.6),(1.05,3.7),(.6,4.25),(0,4.35)]))
    for z in (.95, 1.75): g.append(torna(G2, [(1.64-(z-.95)*.07,z-.14),(1.67-(z-.95)*.07,z),(1.62-(z-.95)*.08,z+.14)]))
    for s in (-1, 1): g.append(kure(G2, .5, (s*.65,-.75,.22), (1,1.5,.55), seg=24))
    birles(g, ad+'_g', A); B = bos(ad+'_bas', A, (0,0,5.35)); g = [kure(TEN, 1.5, (0,0,0), (1,.95,.97), seg=56)]
    for s in (-1, 1): g += [kure(SIYAH, .155, (s*.52,-1.37,.08), (1,.5,1.25), seg=20), kure(BEYAZ, .05, (s*.52+.05,-1.45,.17), seg=10), kure(PEMBE, .26, (s*.86,-1.14,-.36), (1,.35,.7), (0,0,s*.62), seg=20), kure(TEN, .3, (s*1.48,0,-.05), (.55,1,1), seg=20)]
    g += [kure(TEN, .15, (0,-1.47,-.16), seg=16)]
    g.append(boru(AGIZ, [(-.42+i*.07, -1.32-.09*(1-((i-6)/6)**2), -.52-.22*(1-((i-6)/6)**2)) for i in range(13)], .05))
    if tip == 'ada': g.append(kure(AGIZ, .3, (0,-1.24,-.62), (1,.5,.72), seg=24))
    # saç: başı saran kabuk
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.62, segments=56, ring_count=36); h = bpy.context.object; bm = bmesh.new(); bm.from_mesh(h.data)
    def sil(c):
        on = -c.y; ust = c.z
        if tip == 'baba': return ust < .15 + .62*max(0,on)/1.6 - .55*max(0,-on)/1.6 or (on > .5 and ust < .82+.12*math.sin(c.x*4))
        if on > .35: return ust < .78 + .16*abs(c.x) - (.95 if abs(c.x) > 1.12 else 0)
        return ust < (-.75 if tip == 'ada' else -1.25)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if sil(v.co)], context='VERTS'); bm.to_mesh(h.data); bm.free(); h.data.materials.append(S); h.data.shade_smooth(); md = h.modifiers.new('s', 'SOLIDIFY'); md.thickness = .16; md.offset = 1; bpy.ops.object.modifier_apply(modifier='s'); g.append(h)
    if tip == 'ada':
        for s in (-1, 1): g += [kure(S, .72, (s*1.35,.1,1.28), seg=32), torna_hal(s)]
    if tip == 'anne': g += [kure(S, .85, (0,.75,1.65), seg=32), kure(S, .62, (-1.3,.35,-1.2), (.7,.9,1.5), seg=24), kure(S, .62, (1.3,.35,-1.2), (.7,.9,1.5), seg=24)]
    if tip == 'baba': g.append(kure(S, .42, (0,-.98,-1.04), (1.25,.62,.5), seg=28))
    birles(g, ad+'_b', B); K = {}
    for s in (-1, 1): K[s] = birles([boru(G, [(0,0,0),(s*.35,0,-.9),(s*.5,-.1,-1.75)], .38), kure(TEN, .42, (s*.53,-.12,-2.05), seg=24)], f'{ad}_kol{s}', A, (s*1.05,0,3.65))
    A.scale = (boy,)*3; return A, B, K
def torna_hal(s):
    bpy.ops.mesh.primitive_torus_add(major_radius=.34, minor_radius=.13, location=(s*1.12,.08,.98), rotation=(0,s*.8,0)); return son(SUS[0])
ANNE = kisi('anne', 1.42, '#E5484D', '#F7F5F0', '#5A3423', 'anne'); BABA = kisi('baba', 1.55, '#2F6FB5', '#F7F5F0', '#33231B', 'baba'); ADA = kisi('ada', 1.0, '#FFC53D', '#F26B2A', '#6B3F25', 'ada')

# ---------- ışık
def alan(ad, loc, hedef, w, h, renk):
    l = bpy.data.lights.new(ad, 'AREA'); l.shape = 'RECTANGLE'; l.size = w; l.size_y = h; l.color = srgb(renk)[:3]; o = bpy.data.objects.new(ad, l); sc.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(hedef)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return l
IS = dict(ana=alan('ana', (-16,-20,20), (0,0,5), 12, 14, '#FFD3A0'), ay=alan('ay', (18,2,20), (0,0,4), 6, 14, '#8FB0FF'), dolgu=alan('dolgu', (14,-24,8), (0,0,5), 18, 18, '#FFC9A0'), duv=alan('duv', (0,2,1), (0,YD,16), 26, 3, '#FF9A5C'))
nk = bpy.data.lights.new('nokta', 'POINT'); nk.shadow_soft_size = 1.2; nk.color = srgb('#FFB866')[:3]; NOK = bpy.data.objects.new('nokta', nk); sc.collection.objects.link(NOK)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']

# ---------- kamera
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam
cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.lens = 50; cd.clip_end = 500
def kamera(h, H, az, el):
    d = H/(24/50); a, e = math.radians(az), math.radians(el); y = Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))
    cam.location = Vector(h)+y*d; cam.rotation_euler = (-y).to_track_quat('-Z','Y').to_euler()
def ara(t, Y):
    for a, b in zip(Y, Y[1:]):
        if t <= b[0]: u = ys((t-a[0])/(b[0]-a[0])); return [p+(q-p)*u for p, q in zip(a[1:], b[1:])]
    return list(Y[-1][1:])
#          t, hedef x,y,z, görüş yüksekliği, azimut, yükselti   (metin üstte: hedefi ürünün üstünde tut)
YOL = dict(yazici=[(0,0,0,9.4,21,-16,8),(4,0,0,10.4,27,-5,8)],
           canavar=[(0,-3.6,8,14.3,16,3,1),(1.4,-3.3,7,13.8,17,1,3),(3.2,-.6,0,7.6,20,-4,8),(6.5,-.4,0,7.2,17.5,8,7)],
           lamba=[(0,0,0,5.2,19,-20,12),(5,0,0,5.0,17,10,8)],
           ejder=[(0,-.4,-2,3.4,14.5,-26,24),(5,.2,-1.2,3.4,17,-4,33)],
           litofan=[(0,0,0,6.4,19,18,8),(5.5,0,0,6.2,15.5,-6,5)],
           sabah=[(0,-4.2,-3,4.7,8.2,-12,12),(1.2,-3.6,-3,4.8,9,-7,12),(2.9,0,-1.5,9.2,19,4,9),(4.6,0,0,10.3,27.5,-3,8),(8,0,0,10.4,28.5,5,8)])
SAHNE = ['yazici','canavar','lamba','ejder','litofan','sabah']
def nozul(z, t, R=1.6, goster=True, y=0):
    gorunur(NZ, goster); NZ.location = (R*math.cos(t*5), y+.5+R*.6*math.sin(t*7.3), z+1.42)
def isik(ana, ay, dolgu, duv, bg, nokta=0, npos=(0,-2,3), bgc='#2A3355'):
    for k, v in dict(ana=ana, ay=ay, dolgu=dolgu, duv=duv).items(): IS[k].energy = v
    BG.inputs[0].default_value = srgb(bgc); BG.inputs[1].default_value = bg; nk.energy = nokta; NOK.location = npos

def kol(K, s, a, one=0): K[s].rotation_euler = (one, 0, -0) if a is None else (one, -s*a, 0)
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]][-1]; u = t-T[ad]; sc.frame_set(i+1)
    gece = ad != 'sabah'; IS['ana'].color = srgb('#FFD3A0' if gece else '#FFEBD2')[:3]; IS['dolgu'].color = srgb('#FFC9A0' if gece else '#FFE9DA')[:3]; gorunur(ODA, gece); gorunur(SAB, not gece)
    for A, s in ((YAZ,('yazici',)), (CAN,('yazici','canavar','sabah')), (LAM,('lamba','sabah')), (EJ,('ejder','sabah')), (LIT,('litofan','sabah'))): gorunur(A, ad in s)
    gorunur(NZ, False); kesG = {k: 999 for k in KESIM}
    CAN.location = (0,0,0); CAN.scale = (1,1,1); CAN.rotation_euler = (0,0,0); LAM.location = LIT.location = (0,0,0); LAM.scale = LIT.scale = (1,1,1); LAM.rotation_euler = LIT.rotation_euler = (0,0,0); LYE.default_value = 0; LITE.default_value = 0; LITB.default_value = (.9,.87,.8,1)
    for s in (-1, 1): KOL[s].rotation_euler = (0,0,0)
    KAG.location = (-3.7, YD-.12, 13.0); KAG.rotation_euler = (0,.05,0)
    for q, (o, x, z0, hz, f) in enumerate(KAR): o.location = (x+.35*math.sin(t*.9+f), YD-.35, 21.3-((z0+t*hz) % 11.8))
    for q, (_, g) in enumerate(HAL): g.default_value = .62 + .3*math.sin(t*2.1+q*1.6)
    for q, m in enumerate(AMPM): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.4 + 1.8*math.sin(t*2.1+q*1.6)
    isik(3200, 3200, 1000, 520, .6)
    if ad == 'yazici':
        L_ = 2.32 + 3.2 + u*.42; CAN.location = (0, .3+1.1*math.sin(u*4.4), 2.32); CAN.scale = (.95,)*3; TAB.location.y = 1.1*math.sin(u*4.4); kesG['canavar'] = L_
        KOP.location.z = L_+1.42; YK.location.x = 1.5*math.sin(u*6.1); MAK.rotation_euler.x = u*.8
        isik(2500, 3400, 800, 460, .55, 320, (1.5*math.sin(u*6.1), -2.4, L_+.4))
    elif ad == 'canavar':
        b = 1.5; p = cl((u-b)/2.0); z = 8.2*p; kesG['canavar'] = z if p < 1 else 999
        if p <= 0: gorunur(CAN, False)
        if 0 < p < 1: nozul(z, u, 1.5)
        elif p >= 1: nozul(8.2+ 14*ys((u-3.5)/.6), u, 1.5, u < 4.2)
        h = u-3.9
        if h > 0:                                  # canlanır: çömel, zıpla, el salla
            zip_ = [(0,.22,'c'),(.22,.75,'z'),(.75,.95,'c')]; y = 0; e = 0
            for a, b_, q in zip_:
                if a <= h < b_: v = (h-a)/(b_-a); e = .13*math.sin(math.pi*v) if q == 'c' else -.06*math.sin(math.pi*v); y = 2.2*math.sin(math.pi*v) if q == 'z' else 0
            CAN.location.z = y; CAN.scale = (1+e*.7, 1+e*.7, 1-e)
            KOL[1].rotation_euler.y = -(.35+.45*math.sin(h*11))*ys(h/.4)+.2; KOL[-1].rotation_euler.y = .3*ys(h/.4)*math.sin(h*5.5); CAN.rotation_euler = (0, .07*math.sin(h*5.5), .12*math.sin(h*2.7))
    elif ad == 'lamba':
        p = cl(u/1.7); z = 6.6*p; kesG['lamba'] = z if p < 1 else 999; nozul(z if p < 1 else 6.6+14*ys((u-1.7)/.6), u, 3.0, u < 2.4)
        a = ys((u-2.35)/.18) * (1 if not 2.62 < u < 2.7 else .35); LYE.default_value = 2.3*a; LAM.rotation_euler.z = .1*math.sin(u*.8)
        isik(3200-2500*a, 3200-1300*a, 1000-700*a, 500-250*a, .5-.24*a, 1500*a, (0,-3.4,3.4))
    elif ad == 'ejder':
        p = cl(u/1.5); z = 3.6*p; kesG['ejder'] = z if p < 1 else 999; w_ = max(0, u-1.7); ejder_poz(.6+w_*1.0*ys(w_/.8) if w_ else .6, .72, -1.9-.22*w_, -5.2-.25*w_, 1.0); nozul(z if p < 1 else 3.6+16*ys((u-1.5)/.5), u, 2.6, u < 2.1)
        isik(4600, 4000, 1700, 620, .8)
    elif ad == 'litofan':
        p = cl(u/1.6); z = 8.2*p; kesG['litofan'] = z if p < 1 else 999; nozul(z if p < 1 else 8.2+14*ys((u-1.6)/.6), u, 2.4, u < 2.3)
        a = ys((u-2.5)/.9); LITE.default_value = 1.25*a; LITB.default_value = tuple(x+(y-x)*a for x, y in zip((.9,.87,.8,1), (.12,.08,.05,1))); isik(3200-3050*a, 3200-1200*a, 1000-930*a, 500-250*a, .5-.38*a, 260*a, (0,-5,1.0))
    else:
        isik(5600, 0, 1700, 300, .62, 160, (1.6,-1,6), '#DDE6F5')
        LAM.location = (-4.4,-2.3,2.4); LAM.scale = (.42,)*3; LAM.rotation_euler.z = .22; LYE.default_value = 1.7
        LIT.location = (4.6,-2.6,1.9); LIT.scale = (.43,)*3; LIT.rotation_euler.z = -.25; LITE.default_value = 1.0; LITB.default_value = (.12,.08,.05,1)
        ejder_poz(.6+u*.9, .42, -3.0, -6.9, .1)
        zp = abs(math.sin(math.pi*u/.62)); yv = 1.5*zp*ys(u/.4); A, B, K = ADA; A.location = (0,-1.6,.15+yv); ez = .08*(1-zp); A.scale = (1.12*(1+ez), 1.12*(1+ez), 1.12*(1-ez)); B.rotation_euler = (.12, .08*math.sin(u*5), 0)
        for s in (-1, 1): K[s].rotation_euler = (.0, -s*(2.65+.1*math.sin(u*10)), 0)
        CAN.location = (0,-1.7, A.location.z + 1.12*(1-ez)*7.35 - .1); CAN.scale = (.5,)*3; CAN.rotation_euler = (0, .1*math.sin(u*5), 0)
        for s in (-1, 1): KOL[s].rotation_euler.y = -s*.3*math.sin(u*10)
        A, B, K = ANNE; A.location = (5.0,2.0,.1); A.rotation_euler = (0,.03*math.sin(u*3),-.35); B.rotation_euler = (.12, .1*math.sin(u*3), -.12); K[-1].rotation_euler = (-1.25-.12*math.sin(u*12),0,.75); K[1].rotation_euler = (-1.25-.12*math.sin(u*12+math.pi*.0),0,-.75)
        A, B, K = BABA; A.location = (-5.0,2.0,.1); A.rotation_euler = (0,.03*math.sin(u*3+1),.35); B.rotation_euler = (.14, -.09*math.sin(u*3), .12); K[1].rotation_euler = (0,-2.5-.18*math.sin(u*9),0); K[-1].rotation_euler = (-.5,.25,0)
        TEPE.rotation_euler.z = .5*math.sin(u*1.2)
    for k, v in kesG.items(): kes(k, v)
    hx, hy, hz, H, az, el = ara(u, YOL[ad]); kamera((hx,hy,hz), H, az, el)
    if ad in ('canavar',) and u < 0: pass
    for d in DISK: d.rotation_euler = (math.pi/2, 0, math.radians(az))
    bpy.context.view_layer.update()

import addon_utils; addon_utils.enable('cycles')
sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = 8; c.use_adaptive_sampling = True; c.adaptive_threshold = .08
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 10
c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; sc.render.use_persistent_data = True
sc.render.resolution_x, sc.render.resolution_y = 720, 1280; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 96
sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.view_settings.exposure = 0

sc.render.resolution_percentage = int(os.environ.get('YB_OLCEK', 100))   # deneme için küçült
if AILE:                                           # litofanın içindeki "fotoğraf"
    durum(int((T['sabah']+4)*FPS)); 
    for A in (CAN, LAM, EJ, LIT, SAB): gorunur(A, False)
    for A in (ANNE, BABA, ADA): gorunur(A[0], True)
    gorunur(SAB, False); gorunur(AG, True); AG.location = (0,7,0)
    for A in (ANNE, BABA, ADA): gorunur(A[0], True)
    ANNE[0].location = (2.7,1.4,0); BABA[0].location = (-2.8,1.4,-.4); ADA[0].location = (0,-1.4,-.2); ADA[0].scale = (1.05,)*3
    ANNE[0].rotation_euler = (0,-.10,-.15); BABA[0].rotation_euler = (0,.10,.15); ADA[1].rotation_euler = (0,.1,0); ANNE[1].rotation_euler = BABA[1].rotation_euler = (.1,0,0)
    for A in (ANNE, BABA, ADA):
        for q in (-1, 1): A[2][q].rotation_euler = (-.3,0,0)
    bpy.context.view_layer.update(); isik(7000,1200,1500,0,.55,0,(0,0,0),'#B8B8B8'); kamera((0,0,6.7), 12.6, 0, 2); sc.render.resolution_x = sc.render.resolution_y = 900; c.samples = 32
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'BW'; sc.render.filepath = os.path.join(DOK, 'aile.png'); bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(sc.render.filepath); a = np.array(im.pixels[:]).reshape(-1, 4); a[:, :3] = np.clip((a[:, :3]-np.percentile(a[:,0],1))/(np.percentile(a[:,0],99)-np.percentile(a[:,0],1)), 0, 1)
    im.pixels = a.ravel(); im.filepath_raw = sc.render.filepath; im.file_format = 'PNG'; im.save()
else:
    os.makedirs(OUT, exist_ok=True)
    for i in ([int(k) for k in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(N)):
        y = os.path.join(OUT, f'{i:05d}.jpg')
        if len(sys.argv) <= 3 and os.path.exists(y): continue
        durum(i); sc.render.filepath = y; bpy.ops.render.render(write_still=True)
