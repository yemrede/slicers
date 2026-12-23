"""Jason ve Lucia'nin 3D hayran yorumu: MakeHuman/MPFB taban modeli (CC0 varliklar) + ozel yuz, kiyafet, kumas.
Kullanim: python karakter.py <varlik_dizini> <cikti.blend>   (MPFB eklentisi kurulu olmali)
Varliklar: files.makehumancommunity.org CC0 paketleri (makehuman_system_assets, hair01, shirts01, pants01, shoes01, skins01-03, eyebrows01, eyelashes01, faceunits01)."""
import bpy, bmesh, sys, os, glob, math, addon_utils
from mathutils import Vector as V
DATA, OUT = sys.argv[1], sys.argv[2]
bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable('bl_ext.user_default.mpfb', default_set=True)
from bl_ext.user_default.mpfb.services.humanservice import HumanService as HS
from bl_ext.user_default.mpfb.services.targetservice import TargetService as TS
from bl_ext.user_default.mpfb.services.faceservice import FaceService as FS
from bl_ext.user_default.mpfb.services.locationservice import LocationService as LS
TD = LS.get_mpfb_data('targets')

def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c) + (1,)
def tex(kind, name, pat):
    f = sorted(glob.glob(os.path.join(DATA, kind, name, pat))); return f[0] if f else None
def newmat(name, img=None, col='#FFFFFF', tint=0., rough=.6, sss=0., alpha=False, nrm=None, bright=1., sat=1., coat=0., nstr=.6):
    """img dokusu; tint: duz renge karisim"""
    m = bpy.data.materials.new(name); m.use_fake_user = True; m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Roughness'].default_value = rough; b.inputs['Base Color'].default_value = lin(col); b.inputs['Coat Weight'].default_value = coat
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.02, .008, .004); b.inputs['Subsurface Scale'].default_value = 1
    if img:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img, check_existing=True)
        h = nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = sat; h.inputs['Value'].default_value = bright
        x = nt.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = tint; x.inputs[7].default_value = lin(col)
        nt.links.new(t.outputs[0], h.inputs['Color']); nt.links.new(h.outputs[0], x.inputs[6]); nt.links.new(x.outputs[2], b.inputs['Base Color'])
        if alpha: nt.links.new(t.outputs[1], b.inputs['Alpha'])
    if nrm:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(nrm, check_existing=True); t.image.colorspace_settings.name = 'Non-Color'
        n = nt.nodes.new('ShaderNodeNormalMap'); n.inputs[0].default_value = nstr; nt.links.new(t.outputs[0], n.inputs[1]); nt.links.new(n.outputs[0], b.inputs['Normal'])
    return m
def setm(o, m): o.data.materials.clear(); o.data.materials.append(m); o.data.polygons.foreach_set('material_index', [0] * len(o.data.polygons)); return o
def asset(b, kind, name, typ, m, new):
    f = tex(kind, name, '*.mhclo'); o = HS.add_mhclo_asset(f, b, asset_type=typ, subdiv_levels=0, material_type='NONE', import_subrig=False); o.name = new; setm(o, m)
    o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); return o
def palm_pattern(m, base, leaf):
    """koyu petrol zemin ustune palmiye/yaprak lekesi"""
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); tc = nt.nodes.new('ShaderNodeTexCoord')
    vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 11; nt.links.new(tc.outputs['Object'], vo.inputs['Vector'])
    no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 34; no.inputs['Distortion'].default_value = 1.4; nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
    def mth(op, a, c):
        n = nt.nodes.new('ShaderNodeMath'); n.operation = op; nt.links.new(a, n.inputs[0])
        if isinstance(c, float): n.inputs[1].default_value = c
        else: nt.links.new(c, n.inputs[1])
        return n.outputs[0]
    f = mth('MULTIPLY', mth('LESS_THAN', vo.outputs['Distance'], .36), mth('GREATER_THAN', no.outputs[0], .53))
    x = nt.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = lin(base); x.inputs[7].default_value = lin(leaf); nt.links.new(f, x.inputs[0]); nt.links.new(x.outputs[2], b.inputs['Base Color'])

def human(name, macro, targets, skin, eye, brow, lash, browcol):
    d = TS.get_default_macro_info_dict(); r = macro.pop('race'); d.update(macro); d['race'] = r
    b = HS.create_human(macro_detail_dict=d); b.name = name
    for t, w in targets.items():
        p = os.path.join(TD, t + '.target.gz')
        if not os.path.exists(p): print('HEDEF YOK', t); continue
        TS.load_target(b, p, weight=w)
    rig = HS.add_builtin_rig(b, 'game_engine'); rig.name = name + '_rig'
    setm(b, skin)
    asset(b, 'eyes', 'high-poly', 'Eyes', newmat(name + '_goz', os.path.join(DATA, 'eyes/materials', eye + '_eye.png'), rough=.12, alpha=True, coat=.6), name + '_goz')
    asset(b, 'eyebrows', brow, 'Eyebrows', newmat(name + '_kas', tex('eyebrows', brow, '*.png'), browcol, 1., alpha=True), name + '_kas')
    asset(b, 'eyelashes', lash, 'Eyelashes', newmat(name + '_kirpik', tex('eyelashes', lash, '*.png'), '#201612', 1., alpha=True), name + '_kirpik')
    asset(b, 'teeth', 'teeth_base', 'Teeth', newmat(name + '_dis', tex('teeth', 'teeth_base', '*.png'), rough=.25, alpha=True, bright=1.15), name + '_dis')
    asset(b, 'tongue', 'tongue01', 'Tongue', newmat(name + '_dil', tex('tongue', 'tongue01', '*.png'), rough=.4), name + '_dil')
    return b, rig

def cut(o, fn):
    """fn(dunya_koordinati)->True ise sil (sekil anahtarlarini duzlestirir)"""
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if fn(v.co)], context='VERTS'); bm.to_mesh(o.data); bm.free()

def stubble(m, dens, col, zc):
    """cene/ust dudak/kafa icin kirli sakal: nesne uzayinda maske"""
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); src = b.inputs['Base Color'].links[0].from_socket
    at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'sakal'
    no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 900; tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
    ra = nt.nodes.new('ShaderNodeMapRange'); ra.inputs[1].default_value = .35; ra.inputs[2].default_value = .62; ra.inputs[3].default_value = .35; nt.links.new(no.outputs[0], ra.inputs[0])
    mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; nt.links.new(at.outputs['Fac'], mu.inputs[0]); nt.links.new(ra.outputs[0], mu.inputs[1])
    x = nt.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[7].default_value = lin(col); nt.links.new(mu.outputs[0], x.inputs[0]); nt.links.new(src, x.inputs[6]); nt.links.new(x.outputs[2], b.inputs['Base Color'])

def finish(b):
    FS.load_targets(b, load_microsoft_visemes=False, load_arkit_faceunits=True)
    try: FS.interpolate_targets(b)
    except Exception as e: print('INTERP', e)

def bone_parent(o, rig, bone):
    """nesneyi (dunya koordinatinda modellenmis) kemige agirlikla bagla"""
    vg = o.vertex_groups.new(name=bone); vg.add(range(len(o.data.vertices)), 1., 'REPLACE'); o.parent = rig
    a = o.modifiers.new('arm', 'ARMATURE'); a.object = rig

def tube(name, paths, rad, m, seg=6):
    """paths: nokta listeleri; rad(i,n)->yaricap"""
    bm = bmesh.new()
    for P in paths:
        prev = None; n = len(P)
        for i, p in enumerate(P):
            d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); q = d.to_track_quat('Z', 'Y'); r = rad(i, n)
            ring = [bm.verts.new(p + q @ V((r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), 0))) for k in range(seg)]
            if prev:
                for k in range(seg): bm.faces.new((prev[k], prev[(k + 1) % seg], ring[(k + 1) % seg], ring[k]))
            else: bm.faces.new(ring[::-1])
            prev = ring
        bm.faces.new(prev)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.materials.append(m)
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o

def coords(b):
    """hedefler uygulanmis govde koordinatlari"""
    dg = bpy.context.evaluated_depsgraph_get(); k = b.data.shape_keys.key_blocks; base = k[0].data; n = len(base); import numpy as np
    A = np.empty(n * 3); base.foreach_get('co', A); R = A.copy()
    for x in list(k)[1:]:
        if x.value: B = np.empty(n * 3); x.data.foreach_get('co', B); R += (B - A) * x.value
    return R.reshape(-1, 3)

T = {}
# ---------------- JASON ----------------
sk = newmat('J_ten', tex('skins', 'middleage_caucasian_male', '*.png'), '#F2C9A4', .55, .5, .10, bright=1.0, sat=1.05)
J, JR = human('Jason', dict(gender=1., age=.55, muscle=.78, weight=.46, proportions=.75, height=.62, cupsize=.5, firmness=.5, race=dict(asian=0., caucasian=1., african=0.)),
              {'head/head-square': .55, 'head/head-rectangular': .25, 'chin/chin-width-incr': .55, 'chin/chin-prominent-incr': .30, 'chin/chin-bones-incr': .55, 'chin/chin-height-incr': .15,
               'nose/nose-scale-vert-incr': .15, 'nose/nose-width2-incr': .25, 'nose/nose-hump-incr': .20, 'eyebrows/eyebrows-trans-down': .45, 'mouth/mouth-scale-horiz-incr': .15, 'neck/neck-scale-horiz-incr': .35,
               'cheek/l-cheek-bones-incr': .35, 'cheek/r-cheek-bones-incr': .35, 'forehead/forehead-nubian-incr': .0},
              sk, 'grey', 'eyebrow012', 'eyelashes02', '#3A2718')
import numpy as np
C = coords(J); hb = JR.data.bones['head']; hz = hb.head_local.z; top = C[[v.index for v in J.data.vertices if any(g.group == J.vertex_groups['body'].index for g in v.groups)]][:, 2].max()
body = np.zeros(len(C), bool); gi = J.vertex_groups['body'].index
for v in J.data.vertices: body[v.index] = any(g.group == gi for g in v.groups)
hh = top - hz; ey = bpy.data.objects['Jason_goz']; E3 = np.array([v.co for v in ey.data.vertices]); eyez = E3[:, 2].mean(); eyey = E3[:, 1].min(); H = top - eyez
def sm(a, b, x): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
X, Y, Z = C[:, 0], C[:, 1], C[:, 2]; yb = Y - eyey   # yb: yuzden geriye mesafe
# sac cizgisi: onde alnin ustu, yanda kulak onu, arkada ense
line = eyez + H * (.60 - .55 * sm(.045, .10, yb) - .62 * sm(.10, .17, yb))
ear = (np.abs(X) > .073) & (yb > .075) & (yb < .125) & (Z < eyez + .022) & (Z > eyez - .06)
scalp = body & (Z > line) & ~ear
vg = J.vertex_groups.new(name='sac_alani')
for i in np.nonzero(scalp)[0]: vg.add([int(i)], float(np.clip((Z[i] - line[i]) / .012, .25, 1)), 'REPLACE')
vl = J.vertex_groups.new(name='sac_boy')
for i in np.nonzero(scalp)[0]: vl.add([int(i)], float(.38 + .62 * sm(eyez + H * .35, eyez + H * .85, Z[i])), 'REPLACE')
hm = bpy.data.materials.new('J_sac'); hm.use_nodes = True; nt = hm.node_tree; nt.nodes.clear(); ph = nt.nodes.new('ShaderNodeBsdfHairPrincipled'); ou = nt.nodes.new('ShaderNodeOutputMaterial')
ph.parametrization = 'COLOR'; ph.inputs['Color'].default_value = lin('#170C06'); ph.inputs['Roughness'].default_value = .45; nt.links.new(ph.outputs[0], ou.inputs[0]); J.data.materials.append(hm)
pm = J.modifiers.new('sac', 'PARTICLE_SYSTEM'); ps = J.particle_systems[-1]; st = ps.settings; st.type = 'HAIR'; st.count = 3600; st.hair_length = .021; st.hair_step = 3
st.use_advanced_hair = True; st.normal_factor = .0022; st.tangent_factor = 0; st.object_align_factor = (0, -.0030, .0004); st.factor_random = .0007; st.child_type = 'INTERPOLATED'; st.rendered_child_count = 14; st.child_length = 1
st.roughness_1 = .003; st.roughness_endpoint = .004; st.root_radius = .22; st.tip_radius = .06; st.radius_scale = .0022 / .22 * .05; st.material = len(J.data.materials)
st.render_step = 3; st.display_step = 2; ps.vertex_group_density = 'sac_alani'; ps.vertex_group_length = 'sac_boy'
# kirli sakal + sac dibi golgesi
mouthz = eyez - H * .62
bear = sm(.115, .06, yb) * 0 + (1 - sm(.075, .105, yb)) * (1 - sm(eyez - H * .42, eyez - H * .30, Z)) * sm(eyez - H * 1.28, eyez - H * 1.05, Z)
lip = np.exp(-((Z - mouthz) / .0085) ** 2) * np.exp(-(X / .024) ** 2) * (yb < .03); bear = bear * (1 - .95 * np.clip(lip * 1.5, 0, 1))
at = J.data.attributes.new('sakal', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.where(body, np.maximum(bear * .80, scalp * .97), 0).astype('f4')); stubble(J.data.materials[0], 1, '#3B2A20', 0)
asset(J, 'clothes', 'elvs_crude_t-shirt_male', 'Clothes', newmat('J_tisort', None, '#F1EEE8', rough=.85), 'Jason_tisort')
te = bpy.data.objects['Jason_tisort']; tz = [v.co.z for v in te.data.vertices]; t0 = min(tz)
for i, v in enumerate(te.data.vertices):
    k = max(0, 1 - (v.co.z - t0) / .16); d = V((v.normal.x, v.normal.y, 0)) * (.002 + .014 * k) + V((0, 0, -.05 * k * k))
    v.co += d
    for kb in (te.data.shape_keys.key_blocks if te.data.shape_keys else []): kb.data[i].co += d
sh = newmat('J_gomlek', None, '#1F5568', rough=.75); palm_pattern(sh, '#1D4F63', '#5FA3AE')
g = asset(J, 'clothes', 'namuhekam_male_polo_shirt', 'Clothes', sh, 'Jason_gomlek')
bm = bmesh.new(); bm.from_mesh(g.data); zs = [v.co.z for v in bm.verts]; z0, z1 = min(zs), max(zs); ym = JR.data.bones['spine_03'].head_local.y
bm.verts.ensure_lookup_table(); bm.normal_update(); lay = [l for l in bm.verts.layers.shape.values()]
fr = lambda v: v.co.y < ym - .02
ff = {f for f in bm.faces if all(v.co.y < ym - .02 for v in f.verts)}
sl = .038 / (z1 - z0)
for sx in (-1, 1):   # kenar cizgisi duz olsun diye duzlemle kes
    ge = list(ff); ed = {e for f in ff for e in f.edges}; ve = {v for f in ff for v in f.verts}
    q = bmesh.ops.bisect_plane(bm, geom=ge + list(ed) + list(ve), plane_co=(sx * .090, 0, z0), plane_no=V((sx, 0, sl)).normalized(), dist=1e-5)
    ff = {f for f in bm.faces if f.is_valid and all(v.co.y < ym - .02 for v in f.verts)}
dl = [f for f in ff if abs(f.calc_center_median().x) < .090 - sl * (f.calc_center_median().z - z0)]
bmesh.ops.delete(bm, geom=dl, context='FACES'); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bm.normal_update()
for v in bm.verts:
    k = max(0, 1 - (v.co.z - z0) / (z1 - z0 - .10)); n = v.normal.copy(); n.z = 0
    e = math.exp(-((abs(v.co.x) - .07) / .05) ** 2) if fr(v) else 0
    d = n * (.007 + .016 * k + .016 * e) + V((math.copysign(.012 * k, v.co.x), -.010 * e * k, -.055 * k ** 2)); v.co += d
    for l in lay: v[l] = v[l] + d
bm.to_mesh(g.data); bm.free(); so = g.modifiers.new('k', 'SOLIDIFY'); so.thickness = .004; so.offset = 1
pn = newmat('J_pantolon', None, '#A98A57', rough=.85, nrm=tex('clothes', 'cortu_cargo_pants', '*orm*.png'))
asset(J, 'clothes', 'cortu_cargo_pants', 'Clothes', pn, 'Jason_pantolon')
asset(J, 'clothes', 'shoes05', 'Shoes', newmat('J_ayk', tex('clothes', 'shoes05', '*diffuse*.png'), rough=.6), 'Jason_ayakkabi')
hd = JR.data.bones['hand_l']; el = JR.data.bones['lowerarm_l']; wr = hd.head_local; ax = (wr - el.head_local).normalized(); q = ax.to_track_quat('Z', 'Y'); c0 = wr - ax * .022
ring = [c0 + q @ V((.033 * math.cos(i / 12 * math.pi), .031 * math.sin(i / 12 * math.pi), 0)) for i in range(25)]
w = tube('Jason_saat', [ring], lambda i, n: .0075, newmat('J_saat', None, '#8E9AA6', rough=.25), 8); next(n for n in w.data.materials[0].node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Metallic'].default_value = 1
up = V((0, -.35, 1)); up = (up - ax * up.dot(ax)).normalized(); f = tube('Jason_kadran', [[c0 + up * .030, c0 + up * .041]], lambda i, n: .019, newmat('J_kadran', None, '#12202B', rough=.15, coat=1), 24)
bone_parent(w, JR, 'lowerarm_l'); bone_parent(f, JR, 'lowerarm_l')
finish(J)
# ---------------- LUCIA ----------------
sk = newmat('L_ten', tex('skins', 'middleage_caucasian_female', '*.png'), '#D79A6C', .85, .45, .10, sat=1.05)
L, LR = human('Lucia', dict(gender=0., age=.50, muscle=.52, weight=.45, proportions=.75, height=.52, cupsize=.5, firmness=.6, race=dict(asian=.12, caucasian=.68, african=.20)),
              {'head/head-oval': .4, 'cheek/l-cheek-bones-incr': .55, 'cheek/r-cheek-bones-incr': .55, 'chin/chin-bones-incr': .2, 'mouth/mouth-upperlip-volume-incr': .45, 'mouth/mouth-lowerlip-volume-incr': .45,
               'nose/nose-width2-incr': .15, 'nose/nose-scale-horiz-decr': .1, 'eyes/l-eye-scale-incr': .2, 'eyes/r-eye-scale-incr': .2}, sk, 'brown', 'eyebrow008', 'eyelashes01', '#1E130E')
hair = newmat('L_sac', tex('hair', 'ponytail01', '*diffuse*.png') or tex('hair', 'ponytail01', '*.png'), '#4A3024', 1., .6, alpha=True, bright=.8)
lh = asset(L, 'hair', 'ponytail01', 'Hair', hair, 'Lucia_sac')
E3 = np.array([v.co for v in bpy.data.objects['Lucia_goz'].data.vertices]); ez, ef = E3[:, 2].mean(), E3[:, 1].min(); HC = np.array([v.co for v in lh.data.vertices]); ht = HC[:, 2].max()
print('LSAC', ez, ef, ht, HC[:, 1].max())
cut(lh, lambda c: c.y > ef + .168 and c.z < ez + .02 or c.z < ez - .075)
import random; R = random.Random(5); root = V((0, ef + .165, ez + .075)); paths = []
hs = newmat('L_sac2', None, '#2A1A14', rough=.42)
def lock(p0, dirs, L0, amp, fr, ph, n=26):
    P = []; p = V(p0); d = V(dirs).normalized(); s1 = d.cross(V((0, 0, 1))); s1 = s1.normalized() if s1.length > .01 else V((1, 0, 0))
    for i in range(n):
        u = i / (n - 1); P.append(p + s1 * amp * u ** .6 * math.sin(fr * u * 6.28 + ph) + V((0, 1, 0)) * amp * u ** .6 * math.cos(fr * u * 6.28 + ph)); d = (d + V((0, .0, -.16))).normalized(); p = p + d * L0 / n
    return P
def strands(name, guides, child, spread, rad, m, pivot):
    """tarak halinde sac telleri (Cycles hair); pivot bosuna bagli, sallanabilir"""
    PS = []; n = None
    for G in guides:
        n = len(G)
        for c in range(child):
            a = R.uniform(0, 6.28); k = math.sqrt(R.random()); o1 = V((math.cos(a), math.sin(a) * .8, math.sin(a) * .6)) * k * spread; fr = R.uniform(.82, 1.)
            for i, p in enumerate(G): u = i / (n - 1); q = G[int(i * fr)]; PS.append(q + o1 * (.35 + .9 * math.sin(math.pi * min(1, u * 1.1) * .75)) + V((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))) * .0006)
    hc = bpy.data.hair_curves.new(name); hc.add_curves([n] * (len(PS) // n)); flat = [c for p in PS for c in (p - pivot)]
    hc.attributes['position'].data.foreach_set('vector', flat)
    ra = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); ra.data.foreach_set('value', [rad * (1 - .75 * ((i % n) / (n - 1)) ** 2) for i in range(len(PS))])
    hc.materials.append(m); o = bpy.data.objects.new(name, hc); bpy.context.scene.collection.objects.link(o)
    o.parent = LR; o.parent_type = 'BONE'; o.parent_bone = 'head'; bpy.context.view_layer.update(); o.matrix_world = __import__('mathutils').Matrix.Translation(pivot); return o
hs = bpy.data.materials.new('L_sac2'); hs.use_fake_user = True; hs.use_nodes = True; nt = hs.node_tree; nt.nodes.clear(); ph = nt.nodes.new('ShaderNodeBsdfHairPrincipled'); ou = nt.nodes.new('ShaderNodeOutputMaterial')
ph.parametrization = 'COLOR'; ph.inputs['Color'].default_value = lin('#120906'); ph.inputs['Roughness'].default_value = .4; nt.links.new(ph.outputs[0], ou.inputs[0])
for i in range(130):
    a = R.uniform(0, 6.28); k = math.sqrt(R.random()); paths.append(lock(root + V((.012 * k * math.cos(a), 0, .012 * k * math.sin(a))), (.55 * k * math.cos(a), .75, .50 + .5 * k * math.sin(a)), R.uniform(.27, .40), R.uniform(.007, .016), R.uniform(1.4, 2.4), R.uniform(0, 6.28)))
strands('Lucia_kuyruk', paths, 26, .013, .00042, hs, root)
fl = []
for sx in (-1, 1):
    for i in range(3): fl.append(lock((sx * (.060 + .003 * i), ef + .046 + .008 * i, ez + .040 - .008 * i), (sx * .28, -.12, -.9), R.uniform(.09, .14), R.uniform(.003, .007), R.uniform(1.2, 1.8), R.uniform(0, 6.28), 20))
strands('Lucia_percem', fl, 16, .0028, .00036, hs, V((0, ef, ez)))
bd = tube('Lucia_toka', [[root + V((.017 * math.cos(i / 8 * math.pi), .004, .017 * math.sin(i / 8 * math.pi))) for i in range(17)]], lambda i, n: .006, newmat('L_toka', None, '#15151A'), 8); bone_parent(bd, LR, 'head')
asset(L, 'clothes', 'toigo_camisole_top', 'Clothes', newmat('L_atlet', None, '#2B2D36', rough=.8), 'Lucia_atlet'); bpy.data.objects['Lucia_atlet'].modifiers.new('k', 'SOLIDIFY').thickness = .003
asset(L, 'clothes', 'cortu_jeans_shorts', 'Clothes', newmat('L_sort', tex('clothes', 'cortu_jeans_shorts', '*iffuse*.png') or tex('clothes', 'cortu_jeans_shorts', '*.png'), '#A9D2F2', .5, .8, bright=3.2), 'Lucia_sort')
asset(L, 'clothes', 'shoes05', 'Shoes', newmat('L_ayk', tex('clothes', 'shoes05', '*diffuse*.png'), rough=.6), 'Lucia_ayakkabi')
CL = coords(L); nk = LR.data.bones['neck_01'].head_local; gl = L.vertex_groups['body'].index; bl = np.zeros(len(CL), bool)
for v in L.data.vertices: bl[v.index] = any(g.group == gl for g in v.groups)
CB = CL[bl]; P = []
for i in range(41):
    a = -math.pi * .5 + (i / 40 - .5) * math.pi * 1.5; x = .058 * math.cos(a); z = nk.z + .012 - .062 * max(0, -math.sin(a)) ** 1.5 + .012 * max(0, math.sin(a)); m = (np.abs(CB[:, 0] - x) < .012) & (np.abs(CB[:, 2] - z) < .014) & (CB[:, 1] < nk.y + .03 if math.sin(a) < .3 else CB[:, 1] > nk.y - .03)
    if m.any(): P.append(V((x, CB[m][:, 1].min() - .003, z)))
gm = newmat('L_altin', None, '#E8B04A', rough=.2); next(n for n in gm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Metallic'].default_value = 1
if len(P) > 5: bone_parent(tube('Lucia_kolye', [P], lambda i, n: .0017, gm, 6), LR, 'spine_03')
finish(L)
LR.location.x = 1.1
for o in bpy.data.objects:
    if o.type == 'MESH' and '-v' in sys.argv: print('OBJ', o.name, len(o.data.vertices), [m.type for m in o.modifiers], tuple(round(x, 2) for x in o.dimensions), len(o.data.shape_keys.key_blocks) if o.data.shape_keys else 0, o.parent and o.parent.name)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('KAYIT')
