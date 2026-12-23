"""3D animasyon ornegi (Blender/bpy, Cycles). Ozgun karakterler, kodla modellenir.
Kullanim: python sahne.py <cikti_dizini> <kareler: 0,30,60 | a-b> [olcek%] [ornek] [adim/kalan]
"""
import bpy, bmesh, math, sys, os, random
from mathutils import Vector as V, Matrix as M, Euler

FPS = 24
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, '..', 'fonts', 'Anton-Regular.ttf')
OUT = sys.argv[1]
SC = int(sys.argv[3]) if len(sys.argv) > 3 else 100
SPP = int(sys.argv[4]) if len(sys.argv) > 4 else 24

bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
COL = scn.collection


# ---------- yardimcilar ----------
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ss(a, b, x):
    x = cl((x - a) / (b - a)); return x * x * (3 - 2 * x)
def mix(a, b, k): return a + (b - a) * k
def mv(a, b, k): return V(a).lerp(V(b), k)
def pop(t, t0, d=.45):
    x = (t - t0) / d
    if x <= 0: return 0.
    if x >= 1: return 1.
    return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c) + (1,)

def mat(name, col, rough=.5, metal=0., emit=0., sss=0., coat=0., alpha=1., trans=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    c = lin(col) if isinstance(col, str) else col
    b.inputs['Base Color'].default_value = c
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emit
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = (.05, .02, .012)
        b.inputs['Subsurface Scale'].default_value = 1.
    if coat:
        b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .08
    if trans: b.inputs['Transmission Weight'].default_value = trans
    b.inputs['Alpha'].default_value = alpha
    return m

def bsdf(m): return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')

def obj(name, bm, m, parent=None, smooth=True, sub=0, bevel=0.):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for x in (m if isinstance(m, (list, tuple)) else [m]): me.materials.append(x)
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = bpy.data.objects.new(name, me); COL.objects.link(o)
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3; b.limit_method = 'ANGLE'
        w = o.modifiers.new('w', 'WEIGHTED_NORMAL')
    if sub:
        s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = sub
    if parent: o.parent = parent
    return o

def empty(name, parent=None):
    o = bpy.data.objects.new(name, None); COL.objects.link(o)
    if parent: o.parent = parent
    return o

def add_ell(bm, c, r, seg=24, rot=None):
    mt = M.Translation(V(c)) @ (rot.to_matrix().to_4x4() if rot else M()) @ M.Diagonal((*r, 1))
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(8, seg // 2), radius=1, matrix=mt)

def add_cap(bm, a, b, r1, r2=None, seg=16):
    a, b = V(a), V(b); r2 = r2 or r1; d = b - a
    q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
    bmesh.ops.create_cone(bm, cap_ends=False, segments=seg, radius1=r1, radius2=r2, depth=d.length,
                          matrix=M.Translation((a + b) / 2) @ q)
    add_ell(bm, a, (r1,) * 3, seg); add_ell(bm, b, (r2,) * 3, seg)

def add_box(bm, c, s, rot=None):
    bmesh.ops.create_cube(bm, size=1, matrix=M.Translation(V(c)) @ (rot.to_matrix().to_4x4() if rot else M()) @ M.Diagonal((*s, 1)))

def ell(name, c, r, m, p=None, rot=None, seg=28):
    bm = bmesh.new(); add_ell(bm, c, r, seg, rot); return obj(name, bm, m, p)
def box(name, c, s, m, p=None, bevel=.0, rot=None):
    bm = bmesh.new(); add_box(bm, c, s, rot); return obj(name, bm, m, p, smooth=bool(bevel), bevel=bevel)
def cap(name, a, b, r, m, p=None, r2=None):
    bm = bmesh.new(); add_cap(bm, a, b, r, r2); return obj(name, bm, m, p)

def lathe(name, prof, m, p=None, seg=28):
    """prof: (z, rx, ry, yoff)"""
    bm = bmesh.new(); rings = []
    for z, rx, ry, yo in prof:
        rings.append([bm.verts.new((rx * math.cos(a), yo + ry * math.sin(a), z)) for a in [2 * math.pi * i / seg for i in range(seg)]])
    for A, B in zip(rings, rings[1:]):
        for i in range(seg): bm.faces.new((A[i], A[(i + 1) % seg], B[(i + 1) % seg], B[i]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    return obj(name, bm, m, p, sub=1)

def limb(name, r1, r2, m, seg=20):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=False, segments=seg, radius1=r1, radius2=r2, depth=1, matrix=M.Translation((0, 0, .5)))
    return obj(name, bm, m)

def place(o, a, b, world):
    k = world.to_scale().y
    a, b = world @ V(a), world @ V(b); d = b - a
    o.matrix_world = M.Translation(a) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ M.Diagonal((k, k, d.length, 1))

def show(o, on):
    for x in [o] + list(o.children_recursive):
        if not x.name.startswith('kes'): x.hide_render = not on


# ---------- malzemeler ----------
SKIN1 = mat('ten1', '#E39C6B', .48, sss=.25)
SKIN2 = mat('ten2', '#C98556', .46, sss=.22)
WHITE = mat('goz', '#F7F7F2', .12, coat=.6)
BLACK = mat('siyah', '#0B0B0F', .25, coat=.5)
IRIS1 = mat('iris1', '#1F8FC4', .2, coat=1); IRIS2 = mat('iris2', '#4A2A12', .2, coat=1)
GLINT = mat('parlak', '#FFFFFF', emit=4)
MOUTH = mat('agiz', '#4A0E14', .6); TEETH = mat('dis', '#FFFDF3', .25); TONGUE = mat('dil', '#D9535F', .4)
HAIR1 = mat('sac1', '#4B2A17', .55); HAIR2 = mat('sac2', '#17110F', .4)
CAPM = mat('sapka', '#FF5A2A', .6); DENIM = mat('kot', '#274C77', .8); SHOE = mat('ayakkabi', '#F4F1EA', .45)
SOLE = mat('taban', '#FF3D7F', .5); KHAKI = mat('haki', '#E8D3A2', .75); LOAF = mat('mokasen', '#5B2C17', .3, coat=.5)
PINK = mat('polo', '#FF5FA2', .7); GOLD = mat('altin', '#FFC53A', .18, metal=1)
SWEAT = mat('ter', '#CFF3FF', .05, trans=.8)

def hawaii():
    m = mat('hawaii', '#0FA7A0', .7); nt = m.node_tree; b = bsdf(m)
    tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 9
    ra = nt.nodes.new('ShaderNodeValToRGB'); e = ra.color_ramp.elements
    ra.color_ramp.interpolation = 'CONSTANT'
    e[0].position = 0; e[0].color = lin('#FFD23F'); e[1].position = .16; e[1].color = lin('#FF4F8B')
    x = e.new(.40); x.color = lin('#0FA7A0')
    nt.links.new(tc.outputs['Object'], vo.inputs['Vector']); nt.links.new(vo.outputs['Distance'], ra.inputs['Fac'])
    nt.links.new(ra.outputs['Color'], b.inputs['Base Color']); return m
HAWAII = hawaii()


# ---------- karakter ----------
class Char:
    def __init__(s, n, fat, skin, iris, shirt, pants, shoe, sole):
        s.n = n; s.fat = fat
        s.root = empty(n + '_kok'); s.body = empty(n + '_govde', s.root); s.head = empty(n + '_kafa', s.body)
        f = fat
        # govde: bel -> omuz
        prof = [(.64, .17 + .05 * f, .13 + .04 * f, 0), (.70, .195 + .07 * f, .15 + .07 * f, -.01 * f),
                (.86, .20 + .11 * f, .155 + .13 * f, -.05 * f), (1.02, .225 + .06 * f, .16 + .07 * f, -.02 * f),
                (1.13, .225 + .03 * f, .145 + .03 * f, 0), (1.20, .17, .115, .01), (1.235, .09, .08, .015)]
        lathe(n + '_tors', prof, shirt, s.body)
        lathe(n + '_kalca', [(.56, .13, .10, 0), (.60, .175 + .05 * f, .135 + .04 * f, 0), (.70, .19 + .062 * f, .146 + .062 * f, -.01 * f), (.73, .15, .11, 0)], pants, s.body)
        cap(n + '_boyun', (0, .015, 1.18), (0, .01, 1.32), .078 + .02 * f, skin, s.body)
        # yaka
        for sx in (-1, 1):
            box(n + '_yaka', (sx * .062, -.085, 1.215), (.085, .018, .075), shirt, s.body, .008, Euler((.55, 0, sx * -.55)))
        # kafa agi
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=32, radius=1)
        for v in bm.verts:
            x, y, z = v.co
            k = 1 - (.20 - .22 * f) * cl(-z) ** 1.3            # cene
            k *= 1 + .07 * f * math.exp(-((z + .35) / .3) ** 2)  # yanak
            y2 = y * (.94 + .04 * f)
            if y < 0 and z < -.45: y2 -= .06 * (-z - .45)       # cene cikintisi
            v.co = (x * .275 * k, y2 * .272, z * .315)
        s.skull = obj(n + '_kafatasi', bm, skin, s.head)
        for sx in (-1, 1):
            ell(n + '_kulak', (sx * .283, .015, -.01), (.035, .055, .075), skin, s.head, Euler((0, sx * -.2, sx * .3)))
        ell(n + '_burun', (0, -.285, -.045), (.042 + .016 * f, .058, .045 + .008 * f), skin, s.head)
        s.eyes = []
        for sx in (-1, 1):
            e = empty(n + '_goz', s.head); e.location = (sx * .098, -.208, .045)
            ell(n + '_ak', (0, 0, 0), (.076,) * 3, WHITE, e)
            piv = empty(n + '_bakis', e)
            ell(n + '_iris', (0, -.066, 0), (.036, .016, .036), iris, piv)
            ell(n + '_bebek', (0, -.077, 0), (.019, .008, .019), BLACK, piv)
            ell(n + '_pir', (-.013, -.083, .015), (.0075, .004, .0075), GLINT, piv)
            def lid(up):
                bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=18, radius=.0835)
                bmesh.ops.delete(bm, geom=[v for v in bm.verts if (v.co.z < -.001 if up else v.co.z > .001)], context='VERTS')
                o = obj(n + '_kapak', bm, skin, e); so = o.modifiers.new('k', 'SOLIDIFY'); so.thickness = .008; return o
            up, lo = lid(True), lid(False)
            bm = bmesh.new()
            pts = [V((x, -.008 * (1 - (x / .07) ** 2), .018 * (1 - (x / .075) ** 2))) for x in (-.07, -.035, 0, .035, .07)]
            for a, b in zip(pts, pts[1:]): add_cap(bm, a, b, .0165 if f else .0135)
            br = obj(n + '_kas', bm, HAIR2 if f else HAIR1, s.head)
            s.eyes.append((sx, piv, up, lo, br))
        # agiz
        s.mm = bpy.data.meshes.new(n + '_agiz'); s.mo = bpy.data.objects.new(n + '_agiz', s.mm); COL.objects.link(s.mo); s.mo.parent = s.head
        for m in (MOUTH, TEETH, TONGUE, skin): s.mm.materials.append(m)
        # uzuvlar
        s.L = {}
        for sx in (-1, 1):
            q = {}
            q['ua'] = limb(n + 'ua', .062 + .012 * f, .050 + .006 * f, skin); q['fa'] = limb(n + 'fa', .050 + .006 * f, .038 + .004 * f, skin)
            q['sl'] = limb(n + 'sl', .083 + .016 * f, .088 + .018 * f, shirt)
            q['sh'] = ell(n + 'omuz', (0, 0, 0), (.084 + .016 * f,) * 3, shirt); q['el'] = ell(n + 'dirsek', (0, 0, 0), (.050 + .006 * f,) * 3, skin)
            q['th'] = limb(n + 'th', .098 + .016 * f, .080 + .006 * f, pants); q['ca'] = limb(n + 'ca', .080 + .006 * f, .070 + .006 * f, pants)
            q['kn'] = ell(n + 'diz', (0, 0, 0), (.080 + .006 * f,) * 3, pants); q['hp'] = ell(n + 'hp', (0, 0, 0), (.098 + .016 * f,) * 3, pants)
            sh = empty(n + '_ayak'); q['ft'] = sh
            ell('ay', (0, -.055, .062), (.066, .135, .058), shoe, sh); ell('ay2', (0, .03, .09), (.06, .07, .065), shoe, sh)
            ell('tb', (0, -.055, .022), (.073, .145, .024), sole, sh)
            for kind in ('acik', 'yumruk'):
                h = empty(n + '_el_' + kind); bm = bmesh.new()   # +Z parmak yonu, -Y avuc ici
                add_ell(bm, (0, 0, .05), (.048, .024, .056), 20)
                for i, fx in enumerate((-.034, -.0115, .0115, .034)):
                    ln = (.064, .078, .076, .060)[i]
                    if kind == 'acik':
                        add_cap(bm, (fx, 0, .085), (fx * 1.55, -.008, .09 + ln), .0145, .0125, 10)
                    else:
                        add_cap(bm, (fx, -.004, .088), (fx, -.045, .080), .0160, .0150, 10); add_cap(bm, (fx, -.045, .080), (fx, -.040, .045), .0150, .0140, 10)
                if kind == 'acik': add_cap(bm, (-sx * .036, 0, .035), (-sx * .083, -.012, .078), .0165, .0135, 10)
                else: add_cap(bm, (-sx * .040, -.01, .040), (-sx * .012, -.056, .062), .0165, .014, 10)
                obj('el', bm, skin, h); q[kind] = h
            s.L[sx] = q

    def mouth(s, op, smile, w=.085):
        """op 0-1 acikllik, smile -1..1"""
        n = 15; up = []; lo = []; zc = -.150
        w = w * (1 + .25 * max(0, smile) - .15 * op * (smile < .2))
        for i in range(n):
            u = -1 + 2 * i / (n - 1); c = 1 - u * u
            base = zc + smile * .035 * (u * u - .5)
            up.append((u * w, base + op * .018 * c + .004 * c)); lo.append((u * w, base - op * .082 * c ** .7 - .004 * c))
        vs = []; fs = []; ms = []
        def pt(x, z, off):
            ok, loc, _, _ = s.skull.ray_cast(V((x, -1, z)), V((0, 1, 0)))
            return (x, (loc.y if ok else -.2) - off, z)
        def strip(A, B, mi, off, seg=5):
            st = len(vs);
            for j in range(seg + 1):
                for (xa, za), (xb, zb) in zip(A, B): vs.append(pt(mix(xa, xb, j / seg), mix(za, zb, j / seg), off))
            for j in range(seg):
                for i in range(n - 1):
                    a = st + j * n + i; fs.append((a, a + 1, a + n + 1, a + n)); ms.append(mi)
        strip(up, lo, 0, .004)
        if op > .15:
            strip([(x * .9, z - .001) for x, z in up], [(x * .9, max(z - .020, l[1])) for (x, z), l in zip(up, lo)], 1, .0065, 2)
            strip([(x * .55, z + (op * .032) * (1 - (x / w) ** 2)) for x, z in lo], [(x * .55, z + .002) for x, z in lo], 2, .0065, 2)
        s.mm.clear_geometry(); s.mm.from_pydata(vs, [], fs)
        s.mm.polygons.foreach_set('material_index', ms); s.mm.polygons.foreach_set('use_smooth', [True] * len(fs)); s.mm.update()

    def pose(s, pos=(0, 0, 0), yaw=0., bob=0., lean=(0, 0, 0), head=(0, 0, 0), hands=None, grip=None, palms=None, feet=None,
             look=(0, 0), blink=0., wide=0., brow=(0, 0), op=0., smile=.3, squash=1., seated=False, scale=1.):
        """yaw: 0 = -Y'ye bakar. hands[sx]=(x,y,z) govde uzayinda; feet[sx]=(x,y,z,pitch)"""
        s.root.matrix_world = M.Translation(V(pos)) @ M.Rotation(yaw, 4, 'Z') @ M.Scale(scale, 4)
        B = M.Translation((0, 0, .66 + bob)) @ Euler(lean).to_matrix().to_4x4() @ M.Diagonal((1 / math.sqrt(squash), 1 / math.sqrt(squash), squash, 1)) @ M.Translation((0, 0, -.66))
        s.body.matrix_local = B
        s.head.matrix_local = M.Translation((0, 0, 1.30)) @ Euler(head).to_matrix().to_4x4() @ M.Translation((0, -.02, .245))
        for sx, piv, up, lo, br in s.eyes:
            piv.rotation_euler = (look[1], 0, look[0])
            up.rotation_euler = (mix(-.62 - .40 * wide, .95, blink), 0, 0); lo.rotation_euler = (mix(.80 + .2 * wide, -.10, blink), 0, 0)
            zb = .148 + .026 * brow[0]
            hit = s.skull.ray_cast(V((sx * .1, -1, zb)), V((0, 1, 0))); br.location = (sx * .100, (hit[1].y if hit[0] else -.22) - .006, zb); br.rotation_euler = (0, sx * brow[1], sx * .28)
        s.mouth(op, smile)
        W = s.root.matrix_world; WB = W @ B
        hands = hands or {}; grip = grip or {}; feet = feet or {}; palms = palms or {}
        for sx, q in s.L.items():
            f = s.fat
            sh = V((sx * (.215 + .035 * f), .005, 1.135)); ha = V(hands.get(sx, (sx * .33, -.04, .72)))
            l1, l2 = .235, .235; d = ha - sh; L = min(d.length, l1 + l2 - .004); d.normalize(); ha = sh + d * L
            a = (l1 * l1 - l2 * l2 + L * L) / (2 * L); h = math.sqrt(max(0, l1 * l1 - a * a))
            hint = V((sx * .7, .55, -.75)); hint = (hint - d * hint.dot(d)).normalized(); el = sh + d * a + hint * h
            place(q['ua'], sh, el, WB); place(q['fa'], el, ha, WB); place(q['sl'], sh, sh.lerp(el, .72), WB)
            q['sh'].matrix_world = WB @ M.Translation(sh); q['el'].matrix_world = WB @ M.Translation(el)
            fd = (ha - el).normalized(); fd = V(palms[sx][1]).normalized() if sx in palms and palms[sx][1] else fd
            pn = V(palms[sx][0]) if sx in palms else V((-sx, 0, 0)); pn = (pn - fd * pn.dot(fd)).normalized()
            R = M((fd.cross(-pn) * -1, -pn, fd)).transposed()
            if R.determinant() < 0: R = M((fd.cross(-pn), -pn, fd)).transposed()
            HM = WB @ M.Translation(ha - fd * .012) @ R.to_4x4() @ M.Scale(1.12, 4); s.L[sx]['HM'] = HM
            g = grip.get(sx, False)
            q['acik'].matrix_world = HM; q['yumruk'].matrix_world = HM; show(q['acik'], not g); show(q['yumruk'], g)
            # bacak
            hp = B @ V((sx * (.095 + .03 * f), 0, .64)); fx = feet.get(sx, (sx * (.12 + .03 * f), 0, 0, 0)); an = V(fx[:3]) + V((0, .02, .10))
            d = an - hp; l = .30; L = min(d.length, 2 * l - .003); d.normalize(); h = math.sqrt(max(0, l * l - L * L / 4))
            hint = V((sx * .12, -1, .1)); hint = (hint - d * hint.dot(d)).normalized(); kn = hp + d * L / 2 + hint * h; an2 = hp + d * L
            place(q['th'], hp, kn, W); place(q['ca'], kn, an2, W); q['kn'].matrix_world = W @ M.Translation(kn); q['hp'].matrix_world = W @ M.Translation(hp)
            q['ft'].matrix_world = W @ M.Translation(an2 - V((0, .02, .10))) @ M.Rotation(fx[3], 4, 'X')
            for k in ('th', 'ca', 'kn', 'hp', 'ft'): show(q[k], not seated)

    def visible(s, on):
        for o in [s.root] + list(s.root.children_recursive): o.hide_render = not on
        for q in s.L.values():
            for k, o in q.items():
                if k != 'HM' and not on: show(o, False)
                elif k != 'HM' and k not in ('acik', 'yumruk', 'th', 'ca', 'kn', 'hp', 'ft'): show(o, True)


def hero():
    c = Char('kaan', 0., SKIN1, IRIS1, HAWAII, DENIM, SHOE, SOLE); h = c.head
    # sac: sapkanin altindan gorunen kisim + percem
    bm = bmesh.new()
    add_ell(bm, (0, .035, .05), (.288, .262, .262), 32)
    for i in range(7):
        x = -.15 + .05 * i; add_cap(bm, (x, -.225 + .5 * x * x, .215), (x + (i % 3 - 1) * .022, -.268 + 1.1 * x * x, .160 + .016 * (i % 2)), .033, .008, 10)
    for sx in (-1, 1): add_cap(bm, (sx * .272, -.055, .06), (sx * .270, -.075, -.055), .022, .010, 10)
    obj('sac', bm, HAIR1, h)
    # ters sapka
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=24, radius=1)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -.02], context='VERTS')
    for v in bm.verts: v.co = (v.co.x * .306, v.co.y * .306 + .02, v.co.z * .200 + .185)
    o = obj('sapka', bm, CAPM, h); o.modifiers.new('k', 'SOLIDIFY').thickness = .014; o.rotation_euler = (-.10, 0, 0)
    ell('sapka_dugme', (0, -.005, .386), (.022, .022, .012), CAPM, h)
    bm = bmesh.new(); add_ell(bm, (0, .345, .180), (.185, .165, .014), 32); o = obj('siper', bm, CAPM, h); o.rotation_euler = (-.10, 0, 0)
    bm = bmesh.new(); pts = [V((.090 * math.cos(a), -.075 + .085 * math.sin(a) * .9, 1.185 + .04 * math.sin(a))) for a in [math.pi + i * math.pi / 14 for i in range(15)]]
    for a, b in zip(pts, pts[1:]): add_cap(bm, a, b, .009, None, 8)
    obj('kolye', bm, GOLD, c.body)
    return c

def felipe():
    c = Char('felipe', 1., SKIN2, IRIS2, PINK, KHAKI, LOAF, LOAF); h = c.head
    bm = bmesh.new()
    for sx in (-1, 1):
        for i in range(5):
            a = .15 + i * .32; add_ell(bm, (sx * .268 * math.cos(a), .02 + .262 * math.sin(a), .035 + .012 * (i % 2)), (.045, .05, .085), 14)
    obj('yansac', bm, HAIR2, h)
    bm = bmesh.new()   # tepede uc tel + biyik
    for i, x in enumerate((-.04, 0, .04)): add_cap(bm, (x, 0, .305), (x * 2.2 + .015, -.03, .385), .008, .004, 8)
    for sx in (-1, 1):
        P = [(sx * .012, -.300, -.098), (sx * .060, -.292, -.100), (sx * .108, -.258, -.118), (sx * .135, -.232, -.098)]
        for (a, b), (r1, r2) in zip(zip(P, P[1:]), ((.027, .025), (.025, .016), (.016, .006))): add_cap(bm, a, b, r1, r2, 12)
    obj('biyik', bm, HAIR2, h)
    bm = bmesh.new(); pts = [V((.125 * math.cos(a), -.05 + .115 * math.sin(a), 1.215 + .085 * math.sin(a))) for a in [math.pi + i * math.pi / 16 for i in range(17)]]
    for a, b in zip(pts, pts[1:]): add_cap(bm, a, b, .013, None, 8)
    add_ell(bm, (0, -.178, 1.12), (.032, .012, .032), 16); obj('zincir', bm, GOLD, c.body)
    c.sweat = [ell('ter', (0, 0, 0), (.013, .010, .020), SWEAT, h) for _ in range(4)]
    return c


# ---------- tabanca, para, anahtar ----------
def pistol():
    e = empty('tabanca'); g = mat('metal', '#2B2F3A', .3, metal=.8); k = mat('kabza', '#FF5A2A', .5)
    box('g1', (0, -.10, .055), (.040, .25, .055), g, e, .010); box('g2', (0, -.085, .020), (.034, .19, .03), g, e, .008)
    box('g3', (0, .005, -.035), (.036, .055, .125), k, e, .012, Euler((-.22, 0, 0)))
    ell('g4', (0, -.228, .057), (.013, .006, .013), BLACK, e); return e

def bill_mat():
    m = mat('para', '#4FBF6A', .6); nt = m.node_tree; b = bsdf(m)
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    def mth(op, a, bv=None):
        n = nt.nodes.new('ShaderNodeMath'); n.operation = op; nt.links.new(a, n.inputs[0])
        if bv is not None:
            if isinstance(bv, (int, float)): n.inputs[1].default_value = bv
            else: nt.links.new(bv, n.inputs[1])
        return n.outputs[0]
    ax, ay = mth('ABSOLUTE', sep.outputs[0]), mth('ABSOLUTE', sep.outputs[1])
    edge = mth('MAXIMUM', mth('GREATER_THAN', ax, .098), mth('GREATER_THAN', ay, .043))
    r = mth('SQRT', mth('ADD', mth('POWER', sep.outputs[0], 2.), mth('POWER', sep.outputs[1], 2.)))
    f = mth('MAXIMUM', edge, mth('LESS_THAN', r, .030))
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(f, mx.inputs[0])
    mx.inputs[6].default_value = lin('#3FAE5C'); mx.inputs[7].default_value = lin('#D9F5CF'); nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    return m

def money(n):
    m = bill_mat(); me = None; L = []; R = random.Random(7)
    for i in range(n):
        if me is None:
            bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=10, y_segments=2, size=1)
            for v in bm.verts: v.co = (v.co.x * .112, v.co.y * .052, .022 * math.sin(v.co.x * 3))
            o = obj('para', bm, m); me = o.data
        else: o = bpy.data.objects.new('para', me); COL.objects.link(o)
        L.append((o, R.uniform(-1.05, 1.05), R.uniform(-.7, 1.1), R.uniform(0, 2.9), R.uniform(1.1, 1.7), R.uniform(0, 6), R.uniform(2, 5)))
    return L

def keys():
    e = empty('anahtar'); bm = bmesh.new()
    pts = [V((.035 * math.cos(a), 0, .035 * math.sin(a))) for a in [i * math.pi / 8 for i in range(17)]]
    for a, b in zip(pts, pts[1:]): add_cap(bm, a, b, .006, None, 8)
    add_cap(bm, (0, 0, -.035), (0, 0, -.13), .012, None, 8); add_box(bm, (.018, 0, -.115), (.03, .012, .015)); add_box(bm, (.018, 0, -.09), (.03, .012, .012))
    obj('ank', bm, GOLD, e); ell('ank2', (-.03, 0, .075), (.03, .012, .03), mat('ankk', '#FF2F6D', .3, coat=1), e); return e


# ---------- araba ('80 tarzi, ozgun) ----------
def car():
    e = empty('araba')
    P = mat('kaporta', '#C8102E', .22, metal=.25, coat=1); CH = mat('krom', '#E9EDF2', .1, metal=1); DK = mat('koyu', '#101014', .6)
    CREAM = mat('krem', '#F3E3C2', .5); TI = mat('lastik', '#111114', .75); HL = mat('far', '#FFF1C9', emit=9); TL = mat('stop', '#FF1F2F', emit=5)
    GL = mat('cam', '#BFE8FF', .02, alpha=.05); SG = mat('sinyal', '#FF8A1E', emit=2)
    def hull(name, prof, w, m, bev, taper=0.):
        bm = bmesh.new(); A = []; B = []
        for y, z in prof:
            ww = w - taper * max(0, z - .84); A.append(bm.verts.new((-ww, y, z))); B.append(bm.verts.new((ww, y, z)))
        k = len(prof); bm.faces.new(A); bm.faces.new(B[::-1])
        for i in range(k): bm.faces.new((A[i], B[i], B[(i + 1) % k], A[(i + 1) % k]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj(name, bm, m, e, bevel=bev)
    body = hull('govde', [(-2.42, .34), (2.42, .36), (2.44, .80), (2.30, .865), (1.25, .90), (-.95, .90), (-2.30, .81), (-2.45, .74)], .93, P, .045)
    for y in (-1.45, 1.42):
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=40, radius1=.405, radius2=.405, depth=3, matrix=M.Translation((0, y, .34)) @ M.Rotation(math.pi / 2, 4, 'Y'))
        c = obj('kes', bm, DK, e); c.hide_render = True
        bo = body.modifiers.new('k', 'BOOLEAN'); bo.object = c; bo.operation = 'DIFFERENCE'; bo.solver = 'EXACT'
        body.modifiers.move(len(body.modifiers) - 1, 0)
        box('kuyu', (0, y, .45), (1.45, .84, .55), DK, e)
    # kabin
    hull('tavan', [(-.30, 1.60), (1.02, 1.60), (1.10, 1.65), (.95, 1.685), (-.18, 1.685), (-.36, 1.64)], .74, P, .03)
    for sx in (-1, 1):
        for a, b, r in (((sx * .86, -.98, .88), (sx * .72, -.32, 1.63), .030), ((sx * .87, 1.62, .88), (sx * .72, 1.06, 1.63), .055), ((sx * .88, .42, .88), (sx * .73, .40, 1.63), .032)):
            cap('direk', a, b, r, P, e)
        box('serit', (sx * .935, 0, .62), (.02, 4.3, .035), CH, e, .008); box('esik', (sx * .915, 0, .38), (.03, 2.2, .05), CH, e, .01)
        box('kol1', (sx * .945, .12, .77), (.025, .16, .028), CH, e, .01)
        cap('ayna_d', (sx * .90, -.72, .93), (sx * 1.02, -.74, .99), .016, CH, e); box('ayna', (sx * 1.06, -.74, 1.01), (.15, .09, .10), P, e, .025)
        for y in (-1.45, 1.42):
            w = empty('teker', e); w.location = (sx * .80, y, .335)
            bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=.335, radius2=.335, depth=.24, matrix=M.Rotation(math.pi / 2, 4, 'Y')); obj('ls', bm, TI, w, bevel=.03)
            bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=.262, radius2=.262, depth=.02, matrix=M.Translation((sx * .125, 0, 0)) @ M.Rotation(math.pi / 2, 4, 'Y')); obj('bt', bm, mat('beyaz_bant', '#F5F2EA', .5), w)
            bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=.225, radius2=.225, depth=.03, matrix=M.Translation((sx * .13, 0, 0)) @ M.Rotation(math.pi / 2, 4, 'Y')); obj('jt', bm, DK, w)
            bm = bmesh.new()
            for i in range(10):
                a = i * math.pi / 5; add_cap(bm, (sx * .148, .05 * math.cos(a), .05 * math.sin(a)), (sx * .142, .205 * math.cos(a), .205 * math.sin(a)), .016, None, 8)
            add_ell(bm, (sx * .15, 0, 0), (.03, .06, .06), 16); obj('jn', bm, CH, w); e['t'] = 1
            WHEELS.append(w)
        for i, x in enumerate((.60, .80)): box('far', (sx * x, -2.445, .655), (.165, .05, .125), HL, e, .015)
        box('farc', (sx * .70, -2.425, .655), (.42, .05, .165), CH, e, .015); box('sny', (sx * .70, -2.45, .545), (.36, .04, .04), SG, e, .01)
        box('stop', (sx * .62, 2.44, .66), (.46, .05, .13), TL, e, .015)
    box('izgara', (0, -2.44, .655), (.88, .04, .165), DK, e, .01)
    for i in range(11): box('iz', (-.40 + .08 * i, -2.462, .655), (.018, .02, .15), CH, e)
    for y in (-2.50, 2.50): box('tampon', (0, y, .43), (1.90, .13, .14), CH, e, .04)
    box('plaka', (0, -2.575, .43), (.52, .02, .13), mat('plk', '#FFFFFF', .4), e, .008)
    t = text('plaka_y', 'HEDİYE', .115, mat('plky', '#D6006E', .5), .003, e); t.location = (0, -2.59, .43); t.rotation_euler = (math.pi / 2, 0, 0)
    bm = bmesh.new(); v = [bm.verts.new(p) for p in ((-.83, -.96, .90), (.83, -.96, .90), (.70, -.34, 1.62), (-.70, -.34, 1.62))]; bm.faces.new(v); obj('on_cam', bm, GL, e, False)
    for x in (-.40, .40): box('koltuk', (x, .32, 1.0), (.54, .17, .55), CREAM, e, .06, Euler((-.15, 0, 0)))
    box('konsol', (0, -.72, .91), (1.5, .30, .09), DK, e, .03)
    bm = bmesh.new(); pts = [V((.17 * math.cos(a), 0, .17 * math.sin(a))) for a in [i * math.pi / 12 for i in range(25)]]
    for a, b in zip(pts, pts[1:]): add_cap(bm, a, b, .014, None, 8)
    add_cap(bm, (-.16, 0, 0), (.16, 0, 0), .014, None, 8); w = obj('direksiyon', bm, CREAM, e); w.location = (.38, -.46, 1.02); w.rotation_euler = (-.4, 0, 0)
    # hediye kurdelesi
    rb = empty('kurdele', e); RM = mat('krd', '#FFC928', .25, coat=.8)
    box('k1', (0, .33, 1.702), (.16, 1.42, .015), RM, rb, .004); box('k2', (0, .33, 1.706), (1.50, .16, .015), RM, rb, .004)
    for sx in (-1, 1):
        bm = bmesh.new(); n = 20; w0 = .10; prev = None
        for i in range(n + 1):
            a = i / n * 2 * math.pi; r = .5 - .5 * math.cos(a); p = V((sx * .36 * r, 0, .15 * math.sin(a) + .10 * r)); ww = .05 + w0 * r * .8
            q = (bm.verts.new(p + V((0, -ww, 0))), bm.verts.new(p + V((0, ww, 0))))
            if prev: bm.faces.new((prev[0], q[0], q[1], prev[1]))
            prev = q
        o = obj('fy', bm, RM, rb); o.location = (0, .33, 1.76); o.modifiers.new('k', 'SOLIDIFY').thickness = .012
    ell('dg', (0, .33, 1.78), (.075, .08, .065), RM, rb)
    e2 = {'e': e, 'kurdele': rb, 'dir': w}; return e2
WHEELS = []

def text(name, s, size, m, ext, parent=None):
    c = bpy.data.curves.new(name, 'FONT'); c.body = s; c.font = bpy.data.fonts.load(FONT, check_existing=True); c.size = size
    c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = ext; c.bevel_depth = min(.012, ext * .3); c.materials.append(m)
    o = bpy.data.objects.new(name, c); COL.objects.link(o)
    if parent: o.parent = parent
    return o


# ---------- cevre ----------
def world():
    R = random.Random(3)
    w = bpy.data.worlds.new('gok'); scn.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); ra = nt.nodes.new('ShaderNodeValToRGB')
    bg = nt.nodes.new('ShaderNodeBackground'); ou = nt.nodes.new('ShaderNodeOutputWorld')
    e = ra.color_ramp.elements; e[0].position = 0; e[0].color = lin('#FF9A3C'); e[1].position = .75; e[1].color = lin('#2A1B6B')
    for p, c in ((.06, '#FF6B4A'), (.16, '#FF4F8B'), (.34, '#A23CB4')): e.new(p).color = lin(c)
    nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs[2], ra.inputs[0]); nt.links.new(ra.outputs[0], bg.inputs[0]); nt.links.new(bg.outputs[0], ou.inputs[0])
    bg.inputs[1].default_value = 1.15
    # gunes diski (retro)
    o = ell('gunes', (7, 210, 21), (27, .5, 27), mat('gns', '#FF9A2E', emit=1.5), seg=64)
    RD = mat('asfalt', '#26232F', .32); SW = mat('kaldirim', '#C98F8B', .7); LN = mat('cizgi', '#FFD23F', .5, emit=.25); SA = mat('kum', '#F0B98A', .9)
    SEA = mat('deniz', '#1A5FA0', .12, metal=.35); nt = SEA.node_tree; no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.6; bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .5
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], no.inputs['Vector']); nt.links.new(no.outputs[0], bu.inputs['Height']); nt.links.new(bu.outputs[0], bsdf(SEA).inputs['Normal'])
    box('yol', (0, 60, -.05), (9, 300, .1), RD); box('deniz', (120, 60, -.30), (200, 400, .1), SEA); box('deniz2', (0, 260, -.28), (400, 100, .1), SEA)
    box('kum', (11, 60, -.14), (12, 300, .2), SA); box('kald', (5.5, 60, .03), (2.2, 300, .18), SW, bevel=.03); box('kald2', (-6.2, 60, .03), (3.6, 300, .18), SW, bevel=.03)
    bm = bmesh.new()
    for i in range(70): add_box(bm, (0, -70 + 4 * i, .003), (.14, 2.0, .012))
    obj('cizgi', bm, LN, smooth=False)
    # binalar
    pal = ['#FF9EC4', '#7FE0D6', '#FFE09A', '#B79CFF', '#FFB38A', '#8FD0FF']; neon = ['#FF2F92', '#18E5FF', '#FFD23F', '#A64DFF']
    NM = [mat('neon' + c, c, emit=7) for c in neon]; WN = mat('pencere', '#FFD58A', .3, emit=1.6); WD = mat('pencere2', '#28305E', .1, coat=1)
    y = -40
    for i in range(20):
        wd = R.uniform(7, 9.5); hh = R.uniform(6.5, 15); x = -8 - 4; bmm = mat('bina%d' % i, pal[i % 6], .8)
        box('b', (x, y, hh / 2), (8, wd, hh), bmm, bevel=.12); box('bt', (x, y, hh + .15), (8.4, wd + .3, .3), mat('sac%d' % i, '#FFF6EA', .7), bevel=.05)
        box('fin', (x + 4.1, y, hh / 2 + .8), (.35, .8, hh + 1.6), mat('fin%d' % i, '#FFF6EA', .7), bevel=.06)
        n1, n2 = NM[i % 4], NM[(i + 1) % 4]
        box('nn', (x + 4.32, y, hh / 2 + .8), (.08, .10, hh + .9), n1)
        for k in range(1, int(hh // 3) + 1): box('ns', (x + 4.05, y, k * 3 - .15), (.10, wd - .3, .07), n2 if k % 2 else n1)
        a, b = bmesh.new(), bmesh.new()
        for k in range(int(hh // 3)):
            for j in range(4):
                yy = y - wd / 2 + wd * (j + .5) / 4 + (-.35 if j == 1 else .35 if j == 2 else 0); add_box(a if R.random() < .55 else b, (x + 4.0, yy, k * 3 + 1.75), (.08, 1.15, 1.35))
        obj('pn', a, WN, smooth=False); obj('pn2', b, WD, smooth=False); y += wd + .8
    # palmiyeler (ornekli)
    TR = mat('govde_p', '#8A5A3A', .9); LF = mat('yaprak', '#1E8A5B', .55); bsdf(LF).inputs['Subsurface Weight'].default_value = .0
    bt, bl = bmesh.new(), bmesh.new(); H = 6.2; N = 16; P = [V((.9 * (i / N) ** 2, 0, H * i / N)) for i in range(N + 1)]
    for i, (a, b) in enumerate(zip(P, P[1:])):
        r = .20 - .07 * i / N; bmesh.ops.create_cone(bt, cap_ends=True, segments=12, radius1=r * .92, radius2=r * 1.12, depth=(b - a).length, matrix=M.Translation((a + b) / 2) @ (b - a).to_track_quat('Z', 'Y').to_matrix().to_4x4())
    for k in range(3): add_ell(bt, P[-1] + V((.16 * math.cos(k * 2.1), .16 * math.sin(k * 2.1), -.12)), (.13,) * 3, 12)
    for k in range(13):
        a0 = k * 2 * math.pi / 13 + (k % 2) * .1; up = .75 if k % 2 else .25; dirv = V((math.cos(a0), math.sin(a0), 0)); side = V((-math.sin(a0), math.cos(a0), 0)); L = 2.5; n = 16; C = []
        for i in range(n + 1): u = i / n; C.append(P[-1] + dirv * L * u * (1 - .15 * u) + V((0, 0, up * u * 1.6 - 2.3 * u * u)))
        for i in range(1, n):
            u = i / n; ln = .62 * math.sin(math.pi * min(1, u * .92 + .08)) ** .6
            for sg in (-1, 1):
                a, b = C[i], C[i + 1]; tip = a + side * sg * ln + (C[i + 1] - C[i]) * 1.8 + V((0, 0, -.22 * ln)); bl.faces.new([bl.verts.new(p) for p in (a, b, tip)])
        for a, b in zip(C, C[1:]): add_cap(bl, a, b, .022, .018, 5)
    t0, l0 = obj('ptr', bt, TR), obj('plf', bl, LF, smooth=False)
    k = 0
    for side, x in ((1, 5.6), (-1, -5.3)):
        for i in range(17):
            yy = -38 + i * 9 + (4 if side < 0 else 0)
            mt = M.Translation((x + R.uniform(-.2, .2), yy, .1)) @ M.Rotation(R.uniform(0, 6.28), 4, 'Z') @ M.Scale(R.uniform(.85, 1.2), 4)
            for src in (t0, l0):
                o = src if k < 2 else bpy.data.objects.new('p', src.data)
                if k >= 2: COL.objects.link(o)
                o.matrix_world = mt; k += 1
    # neon tabela
    s = text('tabela', 'VICE', 1.5, NM[0], .06); s.location = (-7.75, 9.0, 4.4); s.rotation_euler = (math.pi / 2, 0, math.radians(62))
    s = text('tabela2', 'MOTEL', .95, NM[1], .05); s.location = (-7.7, 9.0, 3.1); s.rotation_euler = (math.pi / 2, 0, math.radians(62))

world()
K, F = hero(), felipe()
GUN = pistol(); BILLS = money(80); KEY = keys(); CAR = car()
GM = mat('altin_yazi', '#F07800', .35, coat=1)
TXT = text('t20', '20.000$', .62, GM, .05)
_k = text('t20k', '20.000$', .62, mat('kontur', '#5A0F6E', .4, coat=1), .05, TXT); _k.location = (0, 0, -.045); _k.data.offset = .035

# ---------- isik ve kamera ----------
def area(name, col, e, size):
    l = bpy.data.lights.new(name, 'AREA'); l.color = lin(col)[:3]; l.energy = e; l.size = size; o = bpy.data.objects.new(name, l); COL.objects.link(o); return o
KEYL = area('ana', '#FFE3C4', 150, 1.6); RIM1 = area('kenar1', '#FF4FA0', 260, 1.2); RIM2 = area('kenar2', '#28D7FF', 200, 1.2)
su = bpy.data.lights.new('gun', 'SUN'); su.color = lin('#FFB070')[:3]; su.energy = 2.6; su.angle = .06; so = bpy.data.objects.new('gun', su); COL.objects.link(so); so.rotation_euler = (math.radians(-68), 0, math.radians(-14))
cd = bpy.data.cameras.new('kam'); CAM = bpy.data.objects.new('kam', cd); COL.objects.link(CAM); scn.camera = CAM; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36
cd.dof.use_dof = True

def aim(o, p, t, roll=0.):
    p, t = V(p), V(t); o.matrix_world = M.Translation(p) @ (t - p).to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ M.Rotation(roll, 4, 'Z')
def cam(p, t, lens=40, foc=None, fst=2.8, roll=0., key=1.):
    aim(CAM, p, t, roll); cd.lens = lens; cd.dof.focus_distance = (V(foc or t) - V(p)).length; cd.dof.aperture_fstop = fst
    f = V(foc or t); d = (V(p) - f); d.z = 0; d.normalize(); s = V((-d.y, d.x, 0))
    aim(KEYL, f + d * 2.0 - s * 1.5 + V((0, 0, 1.6)), f); aim(RIM1, f - d * 1.7 - s * 1.7 + V((0, 0, .9)), f); aim(RIM2, f - d * 1.5 + s * 1.9 + V((0, 0, .7)), f)
    KEYL.data.energy = 230 * key

def gun_in(ch, sx, on=True):
    show(GUN, on)
    if on:
        hm = ch.L[sx]['HM']; fw = (hm.to_3x3() @ V((0, 0, 1))).normalized(); up = V((0, 0, 1)); up = (up - fw * up.dot(fw)).normalized()
        R = M(((-fw).cross(up), -fw, up)).transposed(); GUN.matrix_world = M.Translation(hm @ V((0, -.030, .062)) + up * .03) @ R.to_4x4() @ M.Scale(1.25, 4)

def blinkf(t, times):
    return max([0.] + [1 - abs(t - x) / .09 for x in times if abs(t - x) < .09])

HF = math.pi / 2   # +X'e bakis: yaw
def setcar(y, x=0., yaw=0., roll=0., pitch=0., dist=0.):
    CAR['e'].matrix_world = M.Translation((x, y, 0)) @ M.Rotation(yaw, 4, 'Z') @ M.Translation((0, 0, .35)) @ Euler((pitch, roll, 0)).to_matrix().to_4x4() @ M.Translation((0, 0, -.35))
    for w in WHEELS: w.rotation_euler = (dist / .335, 0, 0)

def frame(t):
    show(TXT, False); show(KEY, False); show(GUN, False); show(CAR['e'], False)
    for b in BILLS: b[0].hide_render = True
    K.visible(True); F.visible(True); w = 2 * math.pi
    if t < 2.1:                                   # A: kahraman yuruyerek gelir
        F.visible(False); ph = t * 1.75 * w / 1.0 / 2 * 1.0; sp = 1.15; y = 2.6 - sp * t
        s1 = math.sin(ph); st = .20
        def foot(sx, p):
            s = math.sin(p); lift = max(0, math.cos(p)); return (sx * .085, -st * s, .10 * lift, -.45 * lift * (1 if s < 0 else .2) + .25 * max(0, s) * (1 - lift))
        up = ss(1.15, 1.6, t)
        hr = mv((-.31, .02 - .20 * s1, .75), (-.17, -.40, 1.06), up); hl = V((.31, .02 + .20 * s1, .75))
        K.pose((0, y, 0), 0, bob=.018 * math.cos(2 * ph) - .015, lean=(.05, 0, .07 * s1), head=(-.02, .05 * s1, -.05 * s1), hands={-1: hr, 1: hl}, grip={1: True, -1: True},
               palms={1: ((-1, 0, 0), None), -1: ((1, 0, 0), None)}, feet={1: foot(1, ph), -1: foot(-1, ph + math.pi)}, blink=mix(.22, .30, up) + .7 * blinkf(t, (.55,)), brow=(-.35 * up, -.32 * up - .1), op=0, smile=.35)
        gun_in(K, -1, up > .05); cy = y - 2.55 + .35 * ss(0, 2.1, t)
        cam((.30 - .15 * t, cy, .78 + .10 * t), (.02, y, 1.13), 33, (0, y - .25, 1.45), 2.4, roll=.03 * math.sin(t * 1.4))
    elif t < 3.42:                                # B: Felipe korkuyor
        u = t - 2.1; tr = .007 * math.sin(t * 58); jump = math.exp(-u * 6) * .06 * abs(math.sin(u * 16))
        F.pose((1.10, 0, jump), -HF, lean=(-.10, 0, tr), head=(.02 + tr, tr * 2, .06 * math.sin(t * 9)), hands={1: (.36 + tr, -.16, 1.42 - tr), -1: (-.36 + tr, -.16, 1.43 + tr)},
               palms={1: ((0, -1, 0), (.12, 0, 1)), -1: ((0, -1, 0), (-.12, 0, 1))}, look=(.05 * math.sin(t * 20), .06), wide=1, brow=(1.3, .38), op=.75 + .2 * math.sin(t * 34), smile=-.7, squash=1 - .05 * math.exp(-u * 7))
        for i, d in enumerate(F.sweat):
            k = (u * 1.3 + i * .27) % 1; d.location = ((-1) ** i * (.17 + .03 * i), -.20 + .02 * i - .10 * k, .20 - .30 * k + .06 * math.sin(k * 3)); d.scale = (1.3,) * 3
        K.pose((-.35, .27, 0), HF - .16, lean=(.03, 0, 0), hands={-1: (-.10, -.44, 1.17 + .004 * math.sin(t * 9)), 1: (.30, .0, .75)}, grip={1: True, -1: True}, palms={-1: ((1, 0, 0), (0, -1, 0))}); gun_in(K, -1)
        cam((-1.15 + .22 * ss(0, 1.3, u), -.42 + .06 * u, 1.56), (1.05, .05, 1.30), 36, (.85, 0, 1.45), 2.2, roll=-.05)
    elif t < 5.0:                                 # C: para yagmuru
        u = t - 3.42; F.visible(False); b = .035 * abs(math.sin(u * 7.5)); k = ss(0, .28, u); sw = .05 * math.sin(u * 7.5)
        K.pose((0, 0, b), 0, lean=(-.06, 0, sw), head=(-.16 - .05 * math.sin(u * 7), sw, 0), hands={1: mv((.25, -.3, 1.0), (.42, -.14, 1.40 + sw), k), -1: mv((-.3, -.1, .8), (-.42, -.14, 1.40 - sw), k)},
               palms={1: ((-.3, -.5, .9), (.8, -.2, .6)), -1: ((.3, -.5, .9), (-.8, -.2, .6))}, look=(0, -.12), brow=(1.0, .05), wide=.35, op=.95 * k, smile=.95, blink=blinkf(t, (4.55,)))
        for o, x, y, z0, v, ph, wv in BILLS:
            z = 3.3 - v * 1.35 * (u + .9) + z0 - .4; z = z if z > .02 else z % 3.1
            o.hide_render = y < -.35 and z > 1.8; o.matrix_world = M.Translation((x + .12 * math.sin(wv * u + ph), y, z)) @ Euler((ph + wv * 1.3 * u, .6 * math.sin(wv * u + ph), ph * 2 + u * 1.5)).to_matrix().to_4x4() @ M.Scale(1.25, 4)
        s = pop(u, .06, .5); show(TXT, s > .01); TXT.matrix_world = M.Translation((0, -.75, 2.14 + .02 * math.sin(u * 6))) @ Euler((math.pi / 2, 0, .10 * math.sin(u * 4))).to_matrix().to_4x4() @ M.Scale(max(.01, s) * .72, 4)
        cam((.12 * math.sin(u), -3.35 + .28 * u, 1.18), (0, 0, 1.50), 37, (0, -.2, 1.5), 3.2, roll=.02 * math.sin(u * 3))
    elif t < 6.15:                                # D: birak gitsin
        u = t - 5.0; k = ss(.12, .55, u); r = ss(.35, .8, u)
        K.pose((-.62, 0, 0), HF - .35, lean=(.02, 0, .10 * k), head=(0, .10 * k, -.10 + .25 * math.sin(u * 5) * .3), hands={-1: mv((-.10, -.44, 1.17), (-.33, -.05, .74), k), 1: mv((.30, 0, .75), (.24, -.30, 1.22 + .05 * math.sin(u * 14)), k)},
               grip={-1: True, 1: False}, palms={1: ((0, -1, 0), (.2, -.25, 1)), -1: ((1, 0, 0), None)}, look=(.18, 0), blink=.22 + .6 * blinkf(t, (5.5,)), brow=(.2, .1), op=.15, smile=.6); gun_in(K, -1)
        F.pose((.66, 0, 0), -HF + .35, bob=-.03 * r, lean=(-.08 + .16 * r, 0, 0), head=(-.05 + .10 * r, .04 * math.sin(u * 8), 0), hands={1: mv((.36, -.16, 1.42), (.10, -.27, 1.08), r), -1: mv((-.36, -.16, 1.42), (-.14, -.24, 1.62), r)},
               palms={1: ((0, 1, 0), (-1, 0, .1)) if r > .5 else ((0, -1, 0), (0, 0, 1)), -1: ((0, 1, 0), (.8, 0, .4)) if r > .5 else ((0, -1, 0), (0, 0, 1))}, look=(-.15, .02), wide=1 - r, blink=.75 * r * (u > .5), brow=(1.1, .30), op=mix(.6, .35, r), smile=mix(-.6, .7, r), squash=1 - .04 * r)
        for d in F.sweat: d.scale = (.001,) * 3
        cam((.10 * u, -3.55 + .14 * u, 1.32), (0.02, 0, 1.12), 34, (0, -.1, 1.3), 3.5)
    elif t < 8.1:                                 # E: araba gelir
        u = t - 6.15; a = 1 - (1 - cl(u / .75)) ** 3; x = mix(9.5, .10, a); st = math.exp(-max(0, u - .55) * 5) * math.sin(max(0, u - .55) * 16)
        show(CAR['e'], True); setcar(2.9, x, HF * -1 + .75 * ss(.1, .75, u), roll=0, pitch=.045 * st, dist=(9.5 - x))
        g = ss(.55, .85, u); hop = .10 * abs(math.sin((u - .5) * 9)) * (u > .5) * math.exp(-(u - .5) * 1.2)
        F.pose((.88, .0, hop), -.30 - .25 * g, lean=(-.04, 0, -.12 * g), head=(-.03, .10 * g, .15 * g), hands={1: mv((.36, -.1, .8), (.30, -.30, .98), g), -1: mv((-.36, -.1, .8), (-.45, .06, 1.42 + .03 * math.sin(u * 12)), g)},
               palms={-1: ((0, -.6, .8), (-.9, .2, .5)), 1: ((-1, 0, 0), None)}, look=(.25, 0), blink=blinkf(t, (7.3,)), brow=(.9, .08), wide=.1, op=.8 * g, smile=1.)
        sh = ss(.45, .8, u); kt = cl((u - .85) / .6); catch = ss(.85, 1.35, u)
        K.pose((-.88, .0, .05 * abs(math.sin((u - 1.45) * 10)) * (u > 1.45)), .25 + .55 * (1 - sh) * 0 - .12, lean=(-.06 * sh, 0, 0), head=(-.02, -.05, .45 * sh - .30 * catch), hands={1: mv((.33, -.08, .76), (.30, -.30, 1.50), catch), -1: mv((-.31, 0, .75), (-.36, -.18, 1.12), sh)},
               grip={1: kt >= 1}, palms={1: ((0, -1, 0), (.1, 0, 1)), -1: ((0, -1, .2), (-.5, -.1, .9))}, look=(.30 * sh, -.05), wide=sh, brow=(1.3 * sh, .05), op=.95 * sh, smile=mix(.2, .85, ss(1.3, 1.5, u)))
        if u > .85:
            show(KEY, True); hm = K.L[1]['HM'].translation + V((0, -.05, .10))
            p = mv((.50, -.20, 1.05), hm, kt) + V((0, 0, .75 * 4 * kt * (1 - kt) * .8)); KEY.matrix_world = M.Translation(p) @ Euler((0, (1 - kt) * 14, 0)).to_matrix().to_4x4() @ M.Scale(1.5, 4)
        z = ss(0, 1.95, u); cam((-.15 + .25 * z, -4.75 + .45 * z, 1.60), (0, .5, 1.04), 34, (0, 0, 1.35), 4.0, roll=.012 * math.sin(u * 30) * math.exp(-abs(u - .7) * 6))
    else:                                         # F: gun batiminda surus
        u = t - 8.1; F.visible(False); y = 34 - 10.5 * u; bmp = .012 * math.sin(u * 19) + .008 * math.sin(u * 31)
        show(CAR['e'], True); show(CAR['kurdele'], False); setcar(y, 1.9, .04 * math.sin(u * 3), roll=.012 * math.sin(u * 5), pitch=bmp, dist=10.5 * u)
        W = CAR['e'].matrix_world
        K.pose(W @ V((.38, .10, .15)), .04 * math.sin(u * 3), lean=(-.06, 0, .05 * math.sin(u * 5)), head=(.04 + .06 * math.sin(u * 10.5), .08 * math.sin(u * 5.2), .22 * ss(.5, .9, u)), hands={-1: (-.13, -.40, .98), 1: (.44, -.10, 1.10 + .10 * math.sin(u * 9))},
               grip={-1: True}, palms={1: ((0, -1, 0), (.35, -.2, 1)), -1: ((0, 0, -1), None)}, look=(.10 * ss(.5, .9, u), 0), blink=.10 + .9 * blinkf(t, (9.0,)), brow=(.5, .05), op=.55, smile=1., seated=True, scale=.80)
        z = ss(0, 1.9, u); cam((1.9 + mix(1.7, .62, z), y - mix(6.6, 5.1, z), mix(.70, 1.25, z)), (1.98, y - .8, mix(1.0, 1.02, z)), 36, W @ V((.38, -.6, 1.2)), 4.5, roll=.03 * math.sin(u * 2), key=1.6)

# ---------- render ----------
scn.render.engine = 'CYCLES'; c = scn.cycles; c.device = 'CPU'; c.samples = SPP; c.use_adaptive_sampling = True; c.adaptive_threshold = .05
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 3; c.transparent_max_bounces = 4
c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
scn.render.use_persistent_data = True; scn.render.resolution_x = 1080; scn.render.resolution_y = 1920; scn.render.resolution_percentage = SC
scn.render.fps = FPS; scn.render.image_settings.file_format = 'PNG'
scn.view_settings.view_transform = 'AgX'
try: scn.view_settings.look = 'AgX - Punchy'
except Exception as ex: print(ex)
scn.view_settings.exposure = .45

if __name__ == '__main__':
    a = sys.argv[2]
    fr = list(range(int(a.split('-')[0]), int(a.split('-')[1]))) if '-' in a else [int(x) for x in a.split(',')]
    if len(sys.argv) > 5:
        n, r = map(int, sys.argv[5].split('/')); fr = fr[r::n]
    os.makedirs(OUT, exist_ok=True)
    for f in fr:
        p = os.path.join(OUT, f'{f:04d}.png')
        if os.path.exists(p): continue
        frame(f / FPS); scn.render.filepath = p; bpy.ops.render.render(write_still=True); print('KARE', f, flush=True)
