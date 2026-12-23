"""Blender (bpy) filmlerinin ortak yardımcıları: malzeme, geometri, baskı görünümü. yilbasi.py kendi kopyasını taşır."""
import bpy, bmesh, sys, os, json, math, random
import numpy as np
from mathutils import Vector, Matrix, Euler
DOK = sys.argv[1]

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

