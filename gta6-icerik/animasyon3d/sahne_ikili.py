"""Ozgun cizgi film ikilisi Kaan & Mira, gun batimi caddesinde (Felipe orneginin tarzi).
Kullanim: python sahne_ikili.py <cikti_dizini> <kareler> [olcek%] [ornek] [n/r]"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); _s = open(os.path.join(HERE, 'sahne.py')).read()
def _seg(a, b): i = _s.index(a); return _s[i:_s.index(b, i)]
exec(_s[:_s.index('def hero():')]); exec(_seg('# ---------- tabanca', 'world()\nK, F'))
PI = math.pi
def gs(x, c, w): return math.exp(-((x - c) / w) ** 2)
def tubes(name, paths, m, parent, seg=10):
    """paths: [(noktalar, yaricaplar)] -> uclari kapali tup"""
    bm = bmesh.new()
    for P, Rr in paths:
        P = [V(p) for p in P]; prev = None; n = len(P); x = None
        for i, p in enumerate(P):
            d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); x = (x - d * x.dot(d)).normalized() if x else d.orthogonal().normalized(); y = d.cross(x); r = Rr[i]
            ring = [bm.verts.new(p + x * r * math.cos(2 * PI * k / seg) + y * r * math.sin(2 * PI * k / seg)) for k in range(seg)]
            if prev:
                for k in range(seg): bm.faces.new((prev[k], prev[(k + 1) % seg], ring[(k + 1) % seg], ring[k]))
            else: bm.faces.new(ring[::-1])
            prev = ring
        bm.faces.new(prev)
    return obj(name, bm, m, parent)
def ring(c, r, rx=0., n=28, sq=1.):
    return [V(c) + Euler((rx, 0, 0)).to_matrix() @ V((r * math.cos(a), r * sq * math.sin(a), 0)) for a in [2 * PI * i / n for i in range(n + 1)]]

# ---- malzemeler ----
TJ = mat('tenJ', '#F0B78E', .5, sss=.22); TL = mat('tenL', '#F3C3A0', .48, sss=.22); IRB = mat('irisB', '#2E8C7A', .25, coat=1)
HJ = mat('sacJ', '#1D1C26', .62); HL = mat('sacL', '#C2502A', .42, coat=.25); BRW = mat('kasJL', '#3A2018', .6); LASH = mat('kirpik', '#0C0809', .4)
WH = mat('tisort_k', '#FF6A4D', .8); BK = mat('tisort_m', '#FFC53D', .8); JN = mat('pant_k', '#39425A', .8); JM = mat('pant_m', '#1FA39A', .8); CAPM = mat('sapka', '#1E7FD6', .6); CAPB = mat('siper', '#14406F', .6); FRM = mat('cerceve', '#5B2A86', .3, coat=1); LIP = mat('dudak', '#D9776A', .4); SNK = mat('ayk_g', '#4A4B52', .7); RUB = mat('ayk_b', '#F1EBDD', .5)
SIL = mat('gumus', '#C9CED8', .25, metal=1); GD = mat('altinL', '#FFBE3A', .2, metal=1)
def streak(m, sc, st, v=(1, 1, 1)):
    nt = m.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = v; no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = sc; no.inputs['Detail'].default_value = 4
    bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = st; bu.inputs['Distance'].default_value = .02; nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], no.inputs[0]); nt.links.new(no.outputs[0], bu.inputs['Height']); nt.links.new(bu.outputs[0], bsdf(m).inputs['Normal'])
streak(HJ, 26, .8, (2.2, 1, .7)); streak(JN, 60, .25)
def setattr_(o, name, f): at = o.data.attributes.new(name, 'FLOAT', 'POINT'); at.data.foreach_set('value', [f(v.co) for v in o.data.vertices])

HZ = 1.625                                  # kafa merkezi (govde uzayi)
class Chibi(Char):
    def __init__(s, n, girl):
        s.n = n; s.fat = 0.; s.girl = girl; s.jn = JM if girl else JN; g = girl; skin = TL if g else TJ; face = skin; shirt = BK if g else WH
        s.root = empty(n + '_kok'); s.body = empty(n + '_govde', s.root); s.head = empty(n + '_kafa', s.body); s.eyes = []; s.E = []
        w = .86 if g else 1.06
        prof = [(.62, .165, .125, 0), (.72, .182 * (.92 if g else 1), .135, 0), (.84, .185 * (.90 if g else 1.05), .138, 0), (.98, .212, .152 + .018 * g, -.012 * g), (1.09, .218, .145, 0), (1.16, .185, .125, .005), (1.215, .10, .085, .01)]
        prof = [(z, a * w, b * (.95 if g else 1.05), c) for z, a, b, c in prof]; lathe(n + '_tors', prof, skin, s.body, 40)
        # atlet: ten uzerinde maskeyle kabaran kabuk
        def at_z(z):
            for A_, B_ in zip(prof, prof[1:]):
                if A_[0] <= z <= B_[0]: k = (z - A_[0]) / (B_[0] - A_[0]); return [mix(a, b, k) for a, b in zip(A_, B_)]
            return prof[-1] if z > prof[-1][0] else prof[0]
        z0 = .66; bm = bmesh.new(); rows = []; NS, NR = 96, 60
        for j in range(NR + 1):
            z = mix(z0, 1.205, j / NR); _, a, b, c = at_z(z); r_ = []
            for i in range(NS):
                an = 2 * PI * i / NS; x, y = math.cos(an), math.sin(an); X = a * x
                neck = 1.075 + (X / .115) ** 2 * .09 if y < 0 else 1.13 + (X / .115) ** 2 * .06; arm = 9
                d = min(neck - z, arm - z); o_ = mix(-.012, .022, ss(-.012, .012, d)) + (.010 * (1 - j / NR) if not g else 0); r_.append(bm.verts.new(((a + o_) * x, c + (b + o_) * y, z)))
            rows.append(r_)
        for A_, B_ in zip(rows, rows[1:]):
            for i in range(NS): bm.faces.new((A_[i], A_[(i + 1) % NS], B_[(i + 1) % NS], B_[i]))
        o = obj(n + '_tisort', bm, shirt, s.body).modifiers.new('y', 'SMOOTH'); o.iterations = 5; o.factor = .5
        lathe(n + '_kalca', [(.54, .13, .10, 0), (.58, .185 * w ** .5, .138, 0), (.665, .190 * w ** .6, .142, 0), (.715, .178 * w ** .7, .134, 0), (.72, .15, .11, 0)], s.jn, s.body, 40)
        tubes(n + '_kemer', [([V((p.x * 1.0, p.y * .74, p.z)) for p in ring((0, 0, .712), .184 * w ** .7)], [.011] * 29)], s.jn, s.body)
        cap(n + '_boyun', (0, .015, 1.15), (0, .01, 1.30), .074 if g else .092, skin, s.body)
        # --- kafa ---
        s.D = (.455, .405, .445) if g else (.440, .400, .470)
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=96, v_segments=64, radius=1)
        for v in bm.verts: v.co = s.hp(v.co)
        s.skull = obj(n + '_kafatasi', bm, face, s.head)
        for sx in (-1, 1):
            ell(n + '_kulak', (sx * s.D[0] * 1.0, .03, -.055), (.055, .050, .088), skin, s.head, Euler((0, sx * .15, sx * .35)))
            ell(n + '_kulak2', (sx * s.D[0] * 1.035, .005, -.055), (.030, .030, .055), mat('kulak_ic', '#B86F48' if g else '#CF8A60', .6), s.head, Euler((0, sx * .15, sx * .35)))
        yn = s.surf(0, -.115); ell(n + '_burun', (0, yn - .004, -.115), (.030, .030, .024) if g else (.040, .036, .030), face if g else TJ, s.head)
        ex, ez, er = (.205, .010, 1.) if g else (.205, .020, .94)
        for sx in (-1, 1):
            y = s.surf(sx * ex, ez); e = empty(n + '_goz', s.head); e.location = (sx * ex, y + .074, ez); e.rotation_euler = (0, 0, sx * .30); e.scale = (er * 1.02, 1., er * 1.10)
            ell(n + '_ak', (0, 0, 0), (.108,) * 3, WHITE, e, seg=40); pv = empty(n + '_bakis', e)
            ell(n + '_iris', (0, -.074, 0), (.071, .0385, .071), IRB, pv, seg=36); ell(n + '_bebek', (0, -.084, .002), (.050, .0325, .050), BLACK, pv, seg=32)
            ell(n + '_pir', (.024, -.1125, .030), (.0165, .006, .0165), GLINT, pv); ell(n + '_pir2', (-.022, -.113, -.026), (.008, .004, .008), GLINT, pv)
            def lid(up):
                bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=26, radius=.1125); bmesh.ops.delete(bm, geom=[v for v in bm.verts if (v.co.z < -.001 if up else v.co.z > .001)], context='VERTS')
                o = obj(n + '_kapak', bm, skin, e); o.modifiers.new('k', 'SOLIDIFY').thickness = .006
                if up:
                    P = [V((.1135 * math.cos(a), .1135 * math.sin(a), 0)) for a in [PI + i * PI / 24 for i in range(25)]]; tubes(n + '_kirpik', [(P, [(.0105 if g else .0065) * (.5 + .5 * math.sin(PI * i / 24)) for i in range(25)])], LASH, o)
                    if g:
                        L_ = []
                        for k, a in enumerate((.10, .27, .46)): b_ = -a if sx > 0 else PI + a; p = V((.112 * math.cos(b_), .112 * math.sin(b_), 0)); d = V((sx * (.050 - .006 * k), -.020 - .006 * k, .024 + .010 * k)); L_.append(([p, p + d * .55, p + d + V((0, 0, .010))], [.0095, .0065, .0015]))
                        tubes(n + '_kirpik2', L_, LASH, o, 8)
                return o
            up, lo = lid(True), lid(False); W_ = .115 if g else .125
            P = [V((sx * mix(-W_, W_, i / 12), 0, .030 * math.sin(PI * min(1, (i / 12) * .92 + .05)) ** 1.1)) for i in range(13)]; rr = [(.020 if g else .024) * (1 - .10 * (i / 12) - .78 * max(0, (i / 12 - .55) / .45) ** 1.6) for i in range(13)]; rr[0] *= .75
            br = empty(n + '_kas', s.head); bo = tubes(n + '_kasm', [(P, rr)], BRW, br, 12); bo.scale = (1, .5, 1); s.E.append((sx, pv, up, lo, br))
        s.hair()
        # agiz
        s.mm = bpy.data.meshes.new(n + '_agiz'); s.mo = bpy.data.objects.new(n + '_agiz', s.mm); COL.objects.link(s.mo); s.mo.parent = s.head
        for m in (MOUTH, TEETH, TONGUE, LIP): s.mm.materials.append(m)
        # uzuvlar
        s.L = {}; k = .92 if g else 1.12
        for sx in (-1, 1):
            q = {}; q['ua'] = limb(n + 'ua', .060 * k, .050 * k, skin); q['fa'] = limb(n + 'fa', .050 * k, .040 * k, skin); q['sl'] = limb(n + 'sl', .070 * k, .074 * k, shirt); q['sh'] = ell(n + 'omuz', (0, 0, 0), (.071 * k,) * 3, shirt); q['el'] = ell(n + 'dirsek', (0, 0, 0), (.050 * k,) * 3, skin)
            q['th'] = limb(n + 'th', .100, .084, s.jn); q['ca'] = limb(n + 'ca', .084, .086, s.jn); q['kn'] = ell(n + 'diz', (0, 0, 0), (.084,) * 3, s.jn); q['hp'] = ell(n + 'hp', (0, 0, 0), (.100,) * 3, s.jn)
            sh = empty(n + '_ayak'); q['ft'] = sh; ell('ay', (0, -.045, .066), (.074, .135, .056), SNK, sh); ell('ay2', (0, .03, .098), (.068, .076, .070), SNK, sh); ell('ay3', (0, -.128, .054), (.064, .062, .044), RUB, sh); ell('tb', (0, -.050, .024), (.082, .150, .026), RUB, sh); tubes('pc', [([V((p.x, p.y, .118 + .010 * abs(p.y) / .09)) for p in ring((0, .02, 0), .086)], [.017] * 29)], s.jn, sh)
            tubes('bag', [([(-.034, -.075 - .026 * j, .121 - .010 * j), (0, -.080 - .026 * j, .130 - .010 * j), (.034, -.075 - .026 * j, .121 - .010 * j)], [.0065] * 3) for j in range(3)], RUB, sh, 8)
            for kind in ('acik', 'yumruk'):
                h = empty(n + '_el_' + kind); bm = bmesh.new(); add_ell(bm, (0, 0, .05), (.048, .026, .056), 20)
                for i, fx in enumerate((-.034, -.0115, .0115, .034)):
                    ln = (.056, .068, .066, .052)[i]
                    if kind == 'acik': add_cap(bm, (fx, 0, .085), (fx * 1.75, -.008, .09 + ln), .0165, .0145, 12)
                    else: add_cap(bm, (fx, -.004, .088), (fx, -.045, .080), .0170, .0160, 12); add_cap(bm, (fx, -.045, .080), (fx, -.040, .045), .0160, .0150, 12)
                if kind == 'acik': add_cap(bm, (-sx * .036, 0, .035), (-sx * .090, -.012, .076), .0185, .0155, 12)
                else: add_cap(bm, (-sx * .040, -.01, .040), (-sx * .012, -.056, .062), .0185, .016, 12)
                obj('el', bm, skin, h); q[kind] = h
            s.L[sx] = q
    def hp(s, c):
        """birim kure -> yuvarlak kose cizgi film kafasi"""
        c = V(c); q = 2.1 if s.girl else 2.25; r = (abs(c.x) ** q + abs(c.y) ** q + abs(c.z) ** q) ** (1 / q); x, y, z = c / r; D = s.D
        k = 1 - (.16 if s.girl else .10) * cl((-z - .25) / .75) ** 1.4 - .05 * cl(z) ** 2; k *= 1 + .045 * gs(z, -.42, .32)
        return V((x * D[0] * k, y * D[1] * (1 - .06 * cl(-z) ** 2), z * D[2]))
    def surf(s, x, z):
        ok, l, _, _ = s.skull.ray_cast(V((x, -2, z)), V((0, 1, 0))); return l.y if ok else -.3
    def shell(s, name, line, th, m, groove=None, seg=(200, 120)):
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg[0], v_segments=seg[1], radius=1)
        for v in bm.verts:
            c = v.co.copy(); p = s.hp(c); ph = abs(math.atan2(c.x, -c.y)); d = p.z / s.D[2] - line(ph, c.x); k = ss(-.03, .075, d); nrm = V((c.x, c.y, c.z)).normalized(); v.co = p + nrm * (mix(-.022, th, k) + (groove(p) * k if groove else 0))
        return obj(name, bm, m, s.head)
    def hair(s):
        h = s.head; n = s.n; rr = random.Random(12)
        def seg_line(P):
            def f(ph, x=0):
                for (a, u), (b, v) in zip(P, P[1:]):
                    if a <= ph <= b: return mix(u, v, ss(a, b, ph))
                return P[-1][1]
            return f
        if not s.girl:            # sapka + altindan gorunen kisa sac
            s.shell(n + '_sac', seg_line([(0, .62), (.95, .60), (1.12, .10), (1.36, .0), (1.52, .16), (1.78, .12), (1.95, -.25), (PI, -.42)]), .026, HJ)
            s.shell(n + '_sapka', seg_line([(0, .56), (.9, .50), (1.6, .34), (PI, .20)]), .060, CAPM, lambda p: -.006 * gs(math.sin(3 * math.atan2(p.x, -p.y)), 0, .10))
            ell(n + '_dugme2', (0, 0, .53), (.035, .035, .020), CAPB, h); ell(n + '_siper', (0, -.40, .270), (.30, .27, .024), CAPB, h, Euler((.16, 0, 0)))
            return
        fr = seg_line([(0, .44), (.35, .47), (.80, .36), (1.10, .0), (1.32, -.30), (1.48, .05), (1.75, .05), (1.98, -.30), (PI, -.55)])
        s.shell(n + '_sac', lambda ph, x: fr(ph) + .018 * math.sin(ph * 16), .046, HL, lambda p: .009 * math.sin(p.x * 46 + 3 * p.z))
        s.tail = empty(n + '_topuzlar', h)
        for sx in (-1, 1):        # cift topuz: sarmal tutam
            c = V((sx * .315, .06, .415)); ell(n + '_topuz', c, (.125,) * 3, HL, s.tail)
            P = [c + V((.118 * math.sin(a / 11.5 * PI) * math.cos(a * 2.2), .118 * math.sin(a / 11.5 * PI) * math.sin(a * 2.2), .118 * math.cos(a / 11.5 * PI))) for a in [i * 11.5 / 90 for i in range(91)]]; tubes(n + '_sarma', [(P, [.030] * 91)], HL, s.tail, 10)
            y = s.surf(sx * .205, .01) - .052; M_ = Euler((0, 0, sx * .26)).to_matrix(); tubes(n + '_gozluk', [([V((sx * .205, y, .008)) + M_ @ V((.138 * math.cos(a), 0, .138 * math.sin(a))) for a in [2 * PI * i / 40 for i in range(41)]], [.0105] * 41)], FRM, h)
        y = s.surf(0, .03) - .050; tubes(n + '_kopru', [([(-.072, y + .012, .035), (0, y - .004, .050), (.072, y + .012, .035)], [.0095] * 3)], FRM, h)
    def mouth(s, op, smile, w=.085):
        n = 17; up = []; lo = []; zc = -.250; g = s.girl; w = (.074 if g else .082) * (1 + .55 * max(0, smile) * (.35 + op)); vs = []; fs = []; ms = []
        for i in range(n): u = -1 + 2 * i / (n - 1); c = 1 - u * u; b = zc + smile * .030 * (u * u - .5); t_ = .0045 * c ** .5 + .0012; up.append((u * w, b + op * .016 * c + t_)); lo.append((u * w, b - op * .115 * c ** .7 - t_))
        def pt(x, z, off): return (x, s.surf(x, z) - off, z)
        def strip(A_, B_, mi, off, seg=6):
            st = len(vs)
            for j in range(seg + 1):
                for (xa, za), (xb, zb) in zip(A_, B_): vs.append(pt(mix(xa, xb, j / seg), mix(za, zb, j / seg), off))
            for j in range(seg):
                for i in range(n - 1): a = st + j * n + i; fs.append((a, a + 1, a + n + 1, a + n)); ms.append(mi)
        if g:
            C = [max(0, 1 - (x / w) ** 2) for x, _ in up]; hw = 1.04; U = [(x * hw, z + .017 * c ** .7 * (1 - .28 * gs(x, 0, .014))) for (x, z), c in zip(up, C)]; O = [(x * hw, z - .022 * c ** .7) for (x, z), c in zip(lo, C)]; strip(U, O, 3, .003, 8)
        strip(up, lo, 0, .0055)
        if op > .15: strip([(x * .9, z - .001) for x, z in up], [(x * .9, max(z - .026, l[1])) for (x, z), l in zip(up, lo)], 1, .0085, 2); strip([(x * .55, z + (op * .045) * (1 - (x / w) ** 2)) for x, z in lo], [(x * .55, z + .002) for x, z in lo], 2, .0085, 2)
        s.mm.clear_geometry(); s.mm.from_pydata(vs, [], fs); s.mm.polygons.foreach_set('material_index', ms); s.mm.polygons.foreach_set('use_smooth', [True] * len(fs)); s.mm.update()
    def pose(s, *a, head=(0, 0, 0), look=(0, 0), blink=0., wide=0., brow=(0, 0), wink=0., tail=(0, 0, 0), sq=1., **k):
        super().pose(*a, head=head, **k); s.head.matrix_local = M.Translation((0, 0, 1.24)) @ Euler(head).to_matrix().to_4x4() @ M.Diagonal((1 / math.sqrt(sq), 1 / math.sqrt(sq), sq, 1)) @ M.Translation((0, -.02, HZ - 1.24)); b0 = -.05 if s.girl else -.08; op0 = -.62
        for sx, pv, up, lo, br in s.E:
            bl = max(blink, wink if sx == 1 else 0); pv.rotation_euler = (look[1], 0, look[0] - sx * .24); up.rotation_euler = (mix(op0 - .35 * wide, .75, bl), 0, 0); lo.rotation_euler = (mix(1.25, .60, bl), 0, 0)
            zb = (.190 if s.girl else .178) + .030 * brow[0] - .03 * (bl if wink else 0); x = sx * .200; br.location = (x, s.surf(x, zb) - .008, zb); br.rotation_euler = (0, sx * (b0 + brow[1]), sx * .42)
        if s.girl: s.tail.rotation_euler = tail
    def visible(s, on): super().visible(on)

world(); K = Chibi('kaan', False); L = Chibi('mira', True)
BILLS = money(90)
# ustu acik araba
_n = len(WHEELS); CAR = car()
for o in list(CAR['e'].children):
    if o.name.startswith('tavan') or o.name.startswith('direk') and o.data.vertices[0].co.y > -.2: o.data.materials.clear(); bpy.data.objects.remove(o)
    elif o.name.startswith('direk') or o.name.startswith('on_cam'):
        for v in o.data.vertices: v.co.z = .90 + (v.co.z - .90) * .52
    elif o.name.startswith('plaka_y'): o.data.body = 'GTA 6'
show(CAR['kurdele'], False); tubes('camust', [([(-.72, -.335, 1.285), (.72, -.335, 1.285)], [.022, .022])], bpy.data.materials['krom'], CAR['e'])
GM = mat('altin_yazi', '#FFB400', .7); KO = mat('kontur', '#3A0A5C', .7); PK = mat('pembe', '#FF1F78', .7)
def big(name, t_, size, m): t = text(name, t_, size, m, .05); k = text(name + 'k', t_, size, KO, .05, t); k.location = (0, 0, -.045); k.data.offset = .035; t.visible_shadow = k.visible_shadow = False; return t
T5, T67 = big('t5', '5', .95, PK), big('t67', '67.000$', .60, GM)
exec(_seg('# ---------- isik ve kamera', 'HF = math.pi')); exec(_seg('def setcar', 'def frame(t)'))
T_ = [1.86, 2.84, 5.48, 7.80]

def walk(t, sp=1.0, ph0=0.):
    ph = t * 5.2 + ph0
    def ft(sx, p): s = math.sin(p); l = max(0, math.cos(p)); return (sx * .105, -.17 * s, .085 * l, -.45 * l * (1 if s < 0 else .2) + .22 * max(0, s) * (1 - l))
    return math.sin(ph), {1: ft(1, ph), -1: ft(-1, ph + PI)}, .016 * math.cos(2 * ph) - .014
def jump(u, f, h): x = abs(math.sin(u * f)); return h * x, 1 + .05 * (x - .5)

def frame(t):
    for o in (T5, T67, CAR['e']): show(o, False)
    for b in BILLS: b[0].hide_render = True
    K.visible(True); L.visible(True)
    if t < T_[0]:                                 # A: ikili gun batiminda yuruyor
        u = t; y = 1.5 - .80 * u; s1, f1, b1 = walk(u); s2, f2, b2 = walk(u, 1, .5 + PI)
        K.pose((.53, y, 0), -.10, bob=b1, lean=(.03, 0, .06 * s1), head=(-.01, .05 * s1, .05 - .04 * s1), hands={-1: (-.36, -.25, 1.10 + .02 * math.sin(u * 9)), 1: (.33, .02 + .17 * s1, .73)}, grip={1: True}, palms={-1: ((0, -1, .1), (-.25, -.1, 1)), 1: ((-1, 0, 0), None)}, feet=f1, look=(0, .02), blink=.8 * blinkf(t, (.7,)), op=0, smile=.8)
        L.pose((-.54, y + .02, 0), .12, bob=b2, lean=(.02, .03 * s2, -.07 * s2), head=(-.02, .06 * s2, -.04 + .04 * s2), hands={-1: (-.235, -.105, .735), 1: (.32, .02 + .17 * s2, .74)}, palms={-1: ((.9, .5, 0), (.65, -.55, -.5)), 1: ((-1, 0, 0), None)}, feet=f2, blink=blinkf(t, (1.2,)), op=0, smile=.75, tail=(.06 * math.cos(10.4 * u), .10 * s2, .05 * s2))
        z = ss(0, 1.9, u); cam((.16 - .22 * z, y - 4.55 + .62 * z, .88 + .22 * z), (-.02, y, 1.10), 37, (0, y - .3, 1.5), 3.4, roll=.015 * math.sin(t * 1.6))
    elif t < T_[1]:                               # B: sakin silme
        u = t - T_[0]; L.visible(False); k = pop(u, .0, .30); sh = math.sin((u - .25) * 14) * ss(.2, .32, u) * (1 - ss(.75, .95, u))
        K.pose((0, 0, 0), .06, lean=(.05 * k, 0, 0), head=(.05, .02 * sh, .16 * sh), hands={1: mv((.33, 0, .75), (.29, -.39, 1.11), k), -1: (-.33, .0, .74)}, grip={-1: True}, palms={1: ((0, -1, 0), (.10, -.12, 1)), -1: ((1, 0, 0), None)}, brow=(-.45 * ss(0, .25, u), -.10), blink=.10 + .8 * blinkf(t, (2.66,)), op=0, smile=-.95, sq=1 + .05 * math.exp(-u * 9) * math.sin(u * 30))
        cam((.05 - .05 * u, -2.35 + .22 * u, 1.55), (.035, 0, 1.44), 36, (0, -.38, 1.6), 3., roll=-.03 + .03 * u)
    elif t < T_[2]:                               # C: Mira, bes
        u = t - T_[1]; K.visible(False); wk = 1 - ss(.85, 1.2, u); s, f, b = walk(u * 1.05); f = {k: tuple(mix((k * .115, 0, 0, 0)[i], v[i], wk) for i in range(4)) for k, v in f.items()}; k = ss(1.15, 1.52, u); sw = math.sin(u * 2.6); pp = pop(t, 4.42, .4)
        L.pose((0, .75 * max(0, 1 - u / 1.15) ** 1.2, 0), .08 - .06 * k, bob=b * wk, lean=(-.02 * k, .02 * sw, -.07 * s * wk), head=(-.03, .05 * sw * (1 - wk) + .05 * s * wk, .06 * s * wk - .06 * k), hands={-1: (-.235, -.105, .735), 1: mv((.32, .02 + .17 * s * wk, .74), (.56, -.25, 1.18 + .012 * math.sin(u * 9)), k)}, palms={-1: ((.9, .5, 0), (.65, -.55, -.5)), 1: ((0, -1, 0), (.12, -.05, 1)) if k > .4 else ((-1, 0, 0), None)}, feet=f, brow=(.55 * k, .08 * k), blink=blinkf(t, (3.3, 4.3)), wink=ss(4.92, 5.0, t) * (1 - ss(5.22, 5.32, t)), op=.45 * k, smile=mix(.6, 1., k), tail=(.07 * math.cos(u * 10) * wk, .09 * sw + .08 * s * wk, 0))
        show(T5, pp > .01); T5.matrix_world = M.Translation((-.50, -.25, 2.30 + .02 * math.sin(u * 5))) @ Euler((PI / 2, 0, .30 * math.sin(u * 2.4))).to_matrix().to_4x4() @ M.Scale(max(.01, pp) * .72, 4)
        z = ss(0, 2.6, u); cam((-.28 + .30 * z, -3.30 + .22 * z, 1.45), (.03, 0, 1.42), 36, (0, -.35, 1.6), 3.2, roll=.02 * math.sin(u * 1.4))
    elif t < T_[3]:                               # D: para yagmuru
        u = t - T_[2]; k = ss(0, .30, u); j1, q1 = jump(u, 6.6, .085 * k); j2, q2 = jump(u + .22, 6.6, .10 * k); a = .05 * math.sin(u * 6.6)
        K.pose((.56, .06, j1), -.10, lean=(-.05, 0, a), head=(-.07, a, 0), hands={1: mv((.33, 0, .8), (.60, -.10, 1.29 + a), k), -1: mv((-.33, 0, .8), (-.52, -.24, 1.17 - a), k)}, grip={1: True}, palms={1: ((-1, 0, 0), (.25, -.1, 1)), -1: ((.3, -.6, .8), (-.8, -.3, .5))}, look=(0, -.12), brow=(1.1, .22), wide=.6 * k, op=.85 * k, smile=.9, blink=blinkf(t, (7.0,)), sq=q1)
        L.pose((-.56, 0, j2), .10, lean=(-.05, 0, -a), head=(-.07, -a, 0), hands={1: mv((.33, 0, .8), (.50, -.25, 1.15 + a), k), -1: mv((-.33, 0, .8), (-.58, -.12, 1.27 - a), k)}, palms={1: ((-.3, -.6, .8), (.8, -.3, .5)), -1: ((0, -1, .1), (-.35, -.05, 1))}, look=(0, -.12), brow=(1.0, .16), wide=.4 * k, op=.95 * k, smile=1., blink=blinkf(t, (6.4,)), sq=q2, tail=(-.10 * math.cos(u * 13.2), .08 * math.sin(u * 6.6), 0))
        for o, x, y, z0, v, ph, wv in BILLS:
            z = 4.1 - v * 1.25 * (u + .75) + z0 - .4; z = z if z > .02 else z % 3.4; x *= 1.35; o.matrix_world = M.Translation((x + .12 * math.sin(wv * u + ph), y, z)) @ Euler((ph + wv * 1.3 * u, .6 * math.sin(wv * u + ph), ph * 2 + u * 1.5)).to_matrix().to_4x4() @ M.Scale(1.35, 4)
            o.hide_render = y < .35 and (z > 2.05 or 1.12 < z and abs(x) < 1.05)
        s = pop(t, 6.05, .45); show(T67, s > .01); T67.matrix_world = M.Translation((0, -.45, 2.58 + .02 * math.sin(u * 6))) @ Euler((PI / 2, 0, .09 * math.sin(u * 4))).to_matrix().to_4x4() @ M.Scale(max(.01, s) * 1.08, 4)
        cam((.12 * math.sin(u), -5.05 + .34 * u, 1.25), (0, 0, 1.50), 37, (0, -.3, 1.6), 4., roll=.018 * math.sin(u * 3))
    else:                                         # E: ustu acik arabayla gun batimi
        u = t - T_[3]; y = 34 - 10.5 * u; bmp = .012 * math.sin(u * 19) + .008 * math.sin(u * 31); show(CAR['e'], True); show(CAR['kurdele'], False); setcar(y, 1.9, .04 * math.sin(u * 3), roll=.012 * math.sin(u * 5), pitch=bmp, dist=10.5 * u); W = CAR['e'].matrix_world; yw = .04 * math.sin(u * 3)
        K.pose(W @ V((.40, .10, .30)), yw, lean=(-.04, 0, .04 * math.sin(u * 5)), head=(.03 * math.sin(u * 10.5), .05 * math.sin(u * 5.2), -.10 + .12 * math.sin(u * 2)), hands={-1: (-.12, -.44, .98), 1: (.14, -.44, .98)}, grip={-1: True, 1: True}, palms={1: ((0, 0, -1), None), -1: ((0, 0, -1), None)}, brow=(.1, .06), op=0, smile=.8, blink=blinkf(t, (8.9,)), seated=True, scale=.74)
        L.pose(W @ V((-.40, .10, .30)), yw, lean=(-.05, 0, -.05 * math.sin(u * 5)), head=(-.05 + .03 * math.sin(u * 10.5), -.06 * math.sin(u * 5.2), .10), hands={-1: (-.56, -.08, 1.26 + .06 * math.sin(u * 11)), 1: (.24, -.38, .92)}, palms={-1: ((0, -1, 0), (-.30 + .3 * math.sin(u * 11), -.05, 1)), 1: ((0, 0, -1), (0, -1, 0))}, brow=(.8, .12), op=.80, smile=1., blink=blinkf(t, (9.4,)), seated=True, scale=.74, tail=(-.55 + .10 * math.sin(u * 15), .10 * math.sin(u * 11), .06 * math.sin(u * 13)))
        for i, (o, bx, yy, z0, v, ph, wv) in enumerate(BILLS[:50]): q = (u * .75 + i / 50) % 1.; o.hide_render = False; o.matrix_world = M.Translation(W @ V((bx * (.4 + 1.5 * q), .9 + 7 * q, 1.15 + 1.1 * q + .5 * math.sin(ph) * q))) @ Euler((ph + wv * 2 * u, wv * u, ph * 2)).to_matrix().to_4x4() @ M.Scale(1.15, 4)
        z = ss(0, 2.2, u); cam((1.9 + mix(1.75, .55, z), y - mix(6.6, 4.9, z), mix(.80, 1.45, z)), (1.95, y - .5, mix(1.05, 1.16, z)), 36, W @ V((0, -.2, 1.5)), 4.5, roll=.03 * math.sin(u * 2), key=1.6)

exec(_s[_s.index('# ---------- render'):])
