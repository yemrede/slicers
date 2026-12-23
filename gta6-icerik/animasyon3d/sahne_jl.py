"""Jason & Lucia 3D ornek sahnesi (hayran yorumu). karakter.py ciktisini kullanir.
Kullanim: python sahne_jl.py <kar.blend> <cikti_dizini> <kareler> [olcek%] [ornek] [n/r]"""
import sys, os
BL = sys.argv.pop(1); HERE = os.path.dirname(os.path.abspath(__file__)); _s = open(os.path.join(HERE, 'sahne.py')).read()
def _seg(a, b): i = _s.index(a); return _s[i:_s.index(b, i)]
exec(_seg('import bpy', '# ---------- malzemeler')); bpy.ops.wm.open_mainfile(filepath=BL); scn = bpy.context.scene; COL = scn.collection
BLACK = mat('siyah', '#0B0B0F', .25, coat=.5)
exec(_seg('def bill_mat', 'def keys')); exec(_seg('def text(', '# ---------- cevre'))
R = random.Random(11); PI = math.pi

# ================= iskelet =================
class Rig:
    def __init__(s, n):
        s.n = n; s.o = bpy.data.objects[n + '_rig']; ox = s.o.location.x; s.o.location = (0, 0, 0); s.B = s.o.data.bones; s.rest = {b.name: b.matrix_local.copy() for b in s.B}
        s.order = [b for b in s.B]; s.h = {b.name: b.head_local.copy() for b in s.B}; s.mesh = [o for o in bpy.data.objects if o.name.split('.')[0].split('_')[0] == n and o != s.o]
        s.keys = {}
        for o in s.mesh:
            if o.type == 'MESH' and o.data.shape_keys:
                for k in o.data.shape_keys.key_blocks: s.keys.setdefault(k.name.split('faceunits01_')[-1].lstrip('!').split('/')[-1], []).append(k)
        for pb in s.o.pose.bones: pb.rotation_mode = 'QUATERNION'
        s.pony = [(bpy.data.objects[x], M.Translation((-ox, 0, 0)) @ bpy.data.objects[x].matrix_world) for x in ('Lucia_kuyruk', 'Lucia_percem')] if n == 'Lucia' else []
        for o, m in s.pony: o.parent = None; o.matrix_world = m
        s.hand = {}
        for c in 'lr':
            f = (s.h['middle_01_' + c] - s.h['hand_' + c]).normalized(); a = (s.h['index_01_' + c] - s.h['pinky_01_' + c]).normalized(); p = f.cross(a).normalized()
            if p.z > 0: p = -p
            s.hand[c] = (f, p)
    def face(s, **kw):
        for k, v in s.keys.items():
            if k[:1].islower() and any(k.startswith(p) for p in ('brow', 'cheek', 'eye', 'jaw', 'mouth', 'nose', 'tongue')):
                val = kw.get(k, kw.get(k.replace('Left', '').replace('Right', ''), 0.))
                for b in v: b.value = val
    def pose(s, pos=(0, 0, 0), yaw=0., hip=(0, 0, 0), hrot=(0, 0, 0), spine=(0, 0, 0), neck=(0, 0, 0), head=(0, 0, 0), hands=None, feet=None, curl=None, shrug=0., pony=(0, 0, 0), W=None):
        """Karakter uzayi: -Y onu, Z yukari. hands['l'|'r']=(bilek, parmak_yonu, avuc_yonu[, dirsek_ipucu]); feet=(dx,dy,dz,pitch,yaw) bagil"""
        P = {}; rest = s.rest; h0 = s.h; hands = hands or {}; feet = feet or {}; curl = curl if isinstance(curl, dict) else {'l': curl, 'r': curl} if curl else {}
        def dflt(b): return P[b.parent.name] @ rest[b.parent.name].inverted() @ rest[b.name] if b.parent else rest[b.name].copy()
        def rot(M0, R3, piv): return M.Translation(piv) @ R3.to_4x4() @ M.Translation(-piv) @ M0
        def fr(d, n): d = d.normalized(); n = (n - d * n.dot(d)).normalized(); return M((d, n, d.cross(n))).transposed()
        E3 = lambda e: Euler(e).to_matrix()
        for b in s.order:
            n = b.name; D = dflt(b)
            if n == 'pelvis': D = M.Translation(V(hip)) @ rot(D, E3(hrot), D.translation)
            elif n.startswith('spine'): D = rot(D, E3([x / 3 for x in spine]), D.translation)
            elif n == 'neck_01': D = rot(D, E3(neck), D.translation)
            elif n == 'head': D = rot(D, E3(head), D.translation)
            elif n.startswith('clavicle'): D = rot(D, E3((0, (-1 if n[-1] == 'l' else 1) * shrug, 0)), D.translation)
            elif n[:-2] in ('upperarm', 'thigh'):
                c = n[-1]; arm = n[0] == 'u'; mid, end = ('lowerarm_', 'hand_') if arm else ('calf_', 'foot_'); r0, r1, r2 = h0[n], h0[mid + c], h0[end + c]
                l1, l2 = (r1 - r0).length, (r2 - r1).length; A = D.translation; sx = 1 if c == 'l' else -1
                if arm:
                    hd = hands.get(c)
                    if hd is None: hd = (V((sx * .30, -.04, h0['hand_l'].z * 0 + .86)), V((sx * .1, -.15, -1)), V((-sx, 0, 0)))
                    T = V(hd[0]); hint = V(hd[3]) if len(hd) > 3 else V((sx * .55, .75, -.55)); rh = V((0, 1, 0))
                else:
                    fx = feet.get(c, (0, 0, 0, 0, 0)); T = r2 + V(fx[:3]); hint = V((sx * .12 + math.sin(-fx[4]) * -1 * 0, -1, 0)); rh = V((0, -1, 0))
                d = T - A; Ln = min(d.length, (l1 + l2) * .998); d.normalize(); T = A + d * Ln; a = (l1 * l1 - l2 * l2 + Ln * Ln) / (2 * Ln); hh = math.sqrt(max(0, l1 * l1 - a * a))
                pv = (hint - d * hint.dot(d)).normalized(); El = A + d * a + pv * hh; nT = d.cross(pv); rd = (r2 - r0).normalized(); rp = (rh - rd * rh.dot(rd)).normalized(); nR = rd.cross(rp)
                R1 = fr(El - A, nT) @ fr(r1 - r0, nR).transposed(); R2 = fr(T - El, nT) @ fr(r2 - r1, nR).transposed()
                D = M.Translation(A) @ R1.to_4x4() @ M.Translation(-r0) @ rest[n]
                if arm:
                    f0, p0 = s.hand[c]; f1, p1 = V(hd[1]).normalized(), V(hd[2]); p1 = (p1 - f1 * p1.dot(f1)).normalized(); RH = M((f1, p1, f1.cross(p1))).transposed() @ M((f0, p0, f0.cross(p0))).transposed().transposed()
                    ax = (T - El).normalized(); q = (RH @ R2.transposed()).to_quaternion(); tw = 2 * math.atan2(V((q.x, q.y, q.z)).dot(ax), q.w); tw = (tw + PI) % (2 * PI) - PI; R2 = M.Rotation(tw * .6, 3, ax) @ R2; s._e = (T, RH, f1, p1)
                    P['~' + c] = s._e
                else: P['~f' + c] = (T, fx)
                P['~m' + c + n[0]] = M.Translation(El) @ R2.to_4x4() @ M.Translation(-r1) @ rest[mid + c]
            elif n[:-2] == 'lowerarm': D = P['~m' + n[-1] + 'u']
            elif n[:-2] == 'calf': D = P['~m' + n[-1] + 't']
            elif n[:-2] == 'hand': T, RH, _, _ = P['~' + n[-1]]; D = M.Translation(T) @ RH.to_4x4() @ M.Translation(-h0[n]) @ rest[n]
            elif n[:-2] == 'foot': T, fx = P['~f' + n[-1]]; D = M.Translation(T) @ (M.Rotation(fx[4], 4, 'Z') @ M.Rotation(fx[3], 4, 'X')) @ M.Translation(-h0[n]) @ rest[n]
            elif n[:-2] == 'ball': fx = P['~f' + n[-1]][1]; D = rot(D, M.Rotation(-min(0, fx[3]) * .0 - max(0, fx[3]) * .8, 3, 'X'), D.translation)
            elif '_0' in n and n[-2] == '_':
                c = n[-1]; cu = curl.get(c, .25); fn = n.split('_')[0]; j = int(n[-3]); T, RH, f1, p1 = P['~' + c]
                if fn == 'thumb':
                    k = cu if not isinstance(cu, dict) else cu.get('thumb', .3); dd = (D.to_3x3() @ V((0, 1, 0))).normalized(); tgt = (p1 + f1 * .3).normalized(); ax = dd.cross(tgt)
                    if ax.length > .01: D = rot(D, M.Rotation(k * (.45 if j == 1 else .5), 3, ax.normalized()), D.translation)
                else:
                    k = cu if not isinstance(cu, dict) else cu.get(fn, .3); ax = f1.cross(p1).normalized(); D = rot(D, M.Rotation(k * (1.25, 1.45, .9)[j - 1], 3, ax), D.translation)
                    if j == 1 and k < .08: D = rot(D, M.Rotation({'index': .16, 'middle': .03, 'ring': -.09, 'pinky': -.24}[fn] * (1 if RH.determinant() > 0 else 1) * (1 if (f1.cross(p1)).dot(D.translation - T) != 0 else 1) * s._sp(c, f1, p1, P), 3, p1), D.translation)
            P[n] = D
        W = W if W is not None else M.Translation(V(pos)) @ M.Rotation(yaw, 4, 'Z'); s.o.matrix_world = W; s.P = P; s.W = W
        for b in s.order: s.o.pose.bones[b.name].matrix_basis = dflt(b).inverted() @ P[b.name]
        HB = W @ P['head'] @ rest['head'].inverted()
        for i, (o, m) in enumerate(s.pony): o.matrix_world = HB @ m @ (Euler(pony).to_matrix().to_4x4() if i == 0 else M())
    def _sp(s, c, f1, p1, P): return 1. if c == 'r' else -1.
    def grip(s, c, along=.055, off=.032): T, RH, f1, p1 = s.P['~' + c]; return s.W, T + f1 * along + p1 * off, f1, p1
    def vis(s, on):
        s.o.hide_render = not on
        for o in s.mesh: o.hide_render = not on
        for o, _ in s.pony: o.hide_render = not on
    def at(s, bone): return s.W @ s.P[bone].translation

# ================= nesneler =================
def pistol(name):
    e = empty(name); g = mat(name + 'm', '#5A6472', .28, metal=.9); d = mat(name + 'k', '#1B1D24', .5)
    box('g1', (0, -.075, .052), (.026, .190, .032), g, e, .005); box('g2', (0, -.060, .028), (.024, .150, .020), d, e, .004); box('g3', (0, .010, -.022), (.027, .044, .100), d, e, .008, Euler((-.22, 0, 0)))
    box('g5', (0, -.162, .072), (.004, .008, .008), d, e); box('g6', (0, .012, .072), (.014, .008, .008), d, e); cap('g4', (0, -.150, .052), (0, -.174, .052), .0065, BLACK, e)
    bm = bmesh.new(); P = [V((0, -.048 + .022 * math.cos(a), .002 + .020 * math.sin(a))) for a in [PI + i * PI / 8 for i in range(9)]]
    for a, b in zip(P, P[1:]): add_cap(bm, a, b, .0035, None, 6)
    obj('g7', bm, d, e); return e
def gun_to(gun, r, c, tilt=0., on=True):
    show(gun, on)
    if not on: return
    W, p, f, n = r.grip(c); sx = 1 if c == 'l' else -1; up = f.cross(n) * sx if (f.cross(n) * sx).dot(r.P['index_01_' + c].translation - r.P['pinky_01_' + c].translation) > 0 else -f.cross(n) * sx
    y = -f; x = y.cross(up).normalized(); R3 = M((x, y, up)).transposed(); gun.matrix_world = W @ M.Translation(p + up * .012) @ R3.to_4x4() @ M.Rotation(tilt, 4, 'X')

def loft(name, secs, m, parent, cap_=True, closed=False, sub=0):
    bm = bmesh.new(); rings = [[bm.verts.new(p) for p in s] for s in secs]; n = len(secs[0])
    for A, B in zip(rings, rings[1:]):
        for i in range(n if closed else n - 1): bm.faces.new((A[i], A[(i + 1) % n], B[(i + 1) % n], B[i]))
    if cap_: bm.faces.new(rings[-1]); bm.faces.new(rings[0][::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj(name, bm, m, parent, bevel=.02 if not sub else 0, sub=sub)
def boat(name, hullc, strip, deckc, police=False):
    e = empty(name); H = mat(name + 'g', hullc, .18, metal=.1, coat=1); ST = mat(name + 's', strip, .25, coat=1); D = mat(name + 'd', deckc, .35, coat=.6); W = mat(name + 'w', '#F2EEE4', .5); G = mat(name + 'c', '#A9E3F5', .03, alpha=.16); CH = mat(name + 'k', '#E6EBF2', .12, metal=1); DK = mat(name + 'x', '#15161C', .5)
    ys = [-3.7, -3.2, -2.4, -1.2, 0, 1.4, 2.7]; w = [.05, .48, .84, 1.06, 1.12, 1.12, 1.06]; kl = [.62, .18, -.12, -.30, -.36, -.36, -.34]; gu = [1.02, .98, .92, .86, .80, .76, .74]
    def sec(i, k=1.): y, a, z0, z1 = ys[i], w[i] * k, kl[i], gu[i]; return [V(p) for p in ((-a, y, z1), (-a * .96, y, mix(z0, z1, .55)), (-a * .72, y, mix(z0, z1, .22)), (0, y, z0), (a * .72, y, mix(z0, z1, .22)), (a * .96, y, mix(z0, z1, .55)), (a, y, z1))]
    loft(name + '_govde', [sec(i) for i in range(7)], H, e)
    for sx in (-1, 1):
        loft(name + '_serit', [[V((sx * (w[i] + .015), ys[i], gu[i] - .05)), V((sx * (w[i] * .985 + .015), ys[i], gu[i] - .20))] for i in range(7)], ST, e, False)
        bm = bmesh.new(); Q = [V((sx * w[i], ys[i], gu[i] + .015)) for i in range(7)]
        for a, b in zip(Q, Q[1:]): add_cap(bm, a, b, .035, None, 8)
        obj(name + '_kupeste', bm, CH if police else ST, e)
    loft(name + '_on', [[V((-w[i] * .96, ys[i], gu[i] + .005)), V((0, ys[i], gu[i] + .07)), V((w[i] * .96, ys[i], gu[i] + .005))] for i in range(5)], D, e, False)
    for j in range(-4, 5): box(name + '_cita', (j * .20, -1.6 + abs(j) * .16, .965), (.010, 1.9 - abs(j) * .3, .012), W, e, rot=Euler((-.055, 0, 0)))
    box(name + '_ic', (0, 1.4, .42), (1.9, 2.4, .05), W, e); box(name + '_panel', (0, .02, .92), (1.7, .28, .34), DK, e, .05)
    gl = [[V((-.92, .10, 1.02)), V((0, -.28, 1.04)), V((.92, .10, 1.02))], [V((-.82, .34, 1.40)), V((0, .02, 1.46)), V((.82, .34, 1.40))]]; loft(name + '_cam', gl, G, e, False)
    bm = bmesh.new()
    for a, b in zip(gl[1], gl[1][1:]): add_cap(bm, a, b, .018, None, 8)
    for a, b in zip(*gl): add_cap(bm, a, b, .016, None, 8)
    obj(name + '_cerceve', bm, CH, e)
    wh = bmesh.new(); Q = [V((.42 + .17 * math.cos(a), .30 + .05 * math.sin(a), 1.02 + .16 * math.sin(a))) for a in [i * PI / 10 for i in range(21)]]
    for a, b in zip(Q, Q[1:]): add_cap(wh, a, b, .014, None, 8)
    add_cap(wh, (.42, .30, 1.02), (.42, .14, .96), .02, None, 8); add_cap(wh, (.26, .30, 1.02), (.58, .30, 1.02), .010, None, 6); obj(name + '_dumen', wh, DK, e)
    box(name + '_motor', (0, 2.95, .72), (.52, .46, .62), DK, e, .09); box(name + '_motor2', (0, 2.95, .20), (.16, .22, .8), DK, e, .04)
    for x in (-.45, .45): box(name + '_koltuk', (x, 1.75, .72), (.62, .55, .50), W, e, .09)
    if police:
        LB = [mat('mavi', '#1450FF', emit=1.), mat('kirmizi', '#FF1524', emit=1.)]
        box(name + '_kabin', (0, .95, 1.62), (1.6, 1.5, .10), W, e, .04)
        for sx in (-1, 1):
            for y in (.35, 1.6): cap(name + '_d', (sx * .74, y, .8), (sx * .72, y, 1.60), .03, W, e)
            box(name + '_isik', (sx * .30, .9, 1.75), (.48, .22, .15), LB[sx > 0], e, .03)
            t = text(name + '_y', 'POLICE', .34, mat(name + 't%d' % sx, '#16306E', .4), .004, e); t.location = (sx * 1.13, .9, .46); t.rotation_euler = (PI / 2, 0, sx * PI / 2)
        e['p'] = 1; return e, LB
    return e
def heli():
    e = empty('heli'); H = mat('h1', '#2E3F78', .3, coat=.8); G = mat('h2', '#BFE9FF', .05, metal=.3); D = mat('h3', '#14172A', .5)
    ell('hg', (0, 0, 0), (.95, 1.7, .95), H, e); ell('hc', (0, -.62, .10), (.80, 1.22, .74), G, e); cap('hk', (0, 1.2, .25), (0, 5.2, .75), .30, H, e, .10); box('hf', (0, 5.2, 1.15), (.08, .6, 1.2), H, e, .03); box('hd', (0, .1, 1.05), (.35, .5, .4), D, e, .05)
    for sx in (-1, 1):
        cap('hs', (sx * .8, -1.4, -1.35), (sx * .8, 1.3, -1.35), .05, D, e)
        for y in (-.7, .7): cap('hs2', (sx * .8, y, -1.35), (sx * .45, y, -.7), .04, D, e)
    r = empty('hr', e); r.location = (0, .1, 1.32)
    for k in range(4): box('hp', (2.6 * math.cos(k * PI / 2), 2.6 * math.sin(k * PI / 2), 0), (5.2 if k % 2 == 0 else .22, .22 if k % 2 == 0 else 5.2, .03), D, r)
    b = mat('hb', '#3A3560', .5, alpha=.10); bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=48, radius=5.2); obj('hdisk', bm, b, r)
    for x, c in ((-.3, '#1450FF'), (.3, '#FF1524')): ell('hl', (x, -.6, -.92), (.14, .14, .1), mat('hl' + c, c, emit=12), e)
    return e, r
def case():
    e = empty('canta'); S = mat('cn', '#8E97A8', .3, metal=.7); D = mat('cnk', '#23252E', .55); B = bill_mat(); F = mat('cni', '#2B1E3A', .9)
    box('c1', (0, 0, .055), (.56, .40, .11), S, e, .025); box('c2', (0, 0, .112), (.51, .35, .012), F, e)
    lid = empty('ckapak', e); lid.location = (0, .20, .115); box('c3', (0, -.20, .035), (.56, .40, .07), S, lid, .02); box('c4', (0, -.20, -.002), (.51, .35, .012), F, lid)
    for x in (-.17, .17): box('ck', (x, -.205, .10), (.05, .02, .05), D, e, .004)
    cap('ch', (-.075, -.245, .075), (.075, -.245, .075), .014, D, e)
    for x in (-.07, .07): cap('ch2', (x, -.20, .075), (x, -.245, .075), .010, D, e)
    M_ = empty('desteler', e); BN = mat('bant', '#F4E9C8', .7)
    for i in range(4):
        for j in range(3):
            for k in range(2):
                o = box('dst', (0, 0, 0), (.112, .052 * 2, .030), B, M_); o.location = (-.185 + i * .123, -.11 + j * .112, .133 + k * .031); box('dsb', (-.185 + i * .123, -.11 + j * .112, .133 + k * .031), (.026, .106, .032), BN, M_)
    return e, lid, M_

# ================= cevre =================
def world():
    w = bpy.data.worlds.new('gok'); scn.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); N = nt.nodes.new; Lk = nt.links.new
    tc = N('ShaderNodeTexCoord'); sp = N('ShaderNodeSeparateXYZ'); ra = N('ShaderNodeValToRGB'); bg = N('ShaderNodeBackground'); ou = N('ShaderNodeOutputWorld'); e = ra.color_ramp.elements
    e[0].position = 0; e[0].color = lin('#FFE48A'); e[1].position = .8; e[1].color = lin('#1F7FB8')
    for p, c in ((.05, '#FFD79A'), (.12, '#F7C9B0'), (.22, '#9AD8D2'), (.42, '#4FB4CF')): e.new(p).color = lin(c)
    Lk(tc.outputs['Generated'], sp.inputs[0]); Lk(sp.outputs[2], ra.inputs[0]); Lk(ra.outputs[0], bg.inputs[0]); Lk(bg.outputs[0], ou.inputs[0]); bg.inputs[1].default_value = 1.0
    # deniz: gorseldeki gibi acik renk lekeli
    SEA = mat('deniz', '#3FA9A8', .10, metal=.0, coat=.0); nt = SEA.node_tree; N = nt.nodes.new; Lk = nt.links.new; b = bsdf(SEA); tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.55, 1.5, 1); Lk(tc.outputs['Object'], mp.inputs[0]); s_mp = mp
    n1 = N('ShaderNodeTexNoise'); n1.noise_dimensions = '4D'; n1.inputs['Scale'].default_value = .55; n1.inputs['Distortion'].default_value = 1.6; n1.inputs['Detail'].default_value = 3; Lk(mp.outputs[0], n1.inputs['Vector'])
    ra = N('ShaderNodeValToRGB'); ra.color_ramp.interpolation = 'EASE'; e = ra.color_ramp.elements; e[0].position = .40; e[0].color = lin('#2B8C98'); e[1].position = .62; e[1].color = lin('#E6F7D8'); x = e.new(.50); x.color = lin('#58C3B4'); x = e.new(.565); x.color = lin('#7FD6BE'); x = e.new(.585); x.color = lin('#DDF5D2'); Lk(n1.outputs[0], ra.inputs[0]); Lk(ra.outputs[0], b.inputs['Base Color'])
    n2 = N('ShaderNodeTexNoise'); n2.noise_dimensions = '4D'; n2.inputs['Scale'].default_value = 1.3; n2.inputs['Detail'].default_value = 4; Lk(mp.outputs[0], n2.inputs['Vector']); bu = N('ShaderNodeBump'); bu.inputs['Strength'].default_value = .35; Lk(n2.outputs[0], bu.inputs['Height']); Lk(bu.outputs[0], b.inputs['Normal'])
    box('deniz', (0, 100, -1.05), (900, 900, .1), SEA)
    # bina malzemesi: pencere izgarasi
    def bmat(i, wall, win):
        m = mat('bina%d' % i, wall, .75); nt = m.node_tree; N = nt.nodes.new; Lk = nt.links.new; tc = N('ShaderNodeTexCoord'); sp = N('ShaderNodeSeparateXYZ'); Lk(tc.outputs['Object'], sp.inputs[0])
        def mm(op, a, c=None):
            n = N('ShaderNodeMath'); n.operation = op
            for k, v in enumerate((a, c)):
                if v is None: continue
                if isinstance(v, (int, float)): n.inputs[k].default_value = v
                else: Lk(v, n.inputs[k])
            return n.outputs[0]
        hx = mm('ADD', sp.outputs[0], sp.outputs[1]); a = mm('GREATER_THAN', mm('FRACT', mm('MULTIPLY', hx, .30)), .38); c = mm('GREATER_THAN', mm('FRACT', mm('MULTIPLY', sp.outputs[2], .28)), .45); f = mm('MULTIPLY', a, c)
        x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = lin(wall); x.inputs[7].default_value = lin(win); Lk(f, x.inputs[0]); Lk(x.outputs[2], bsdf(m).inputs['Base Color']); return m
    BM = [bmat(0, '#F6C3A8', '#B58FC0'), bmat(1, '#F3AFA0', '#9C7FC2'), bmat(2, '#E9A0B4', '#8A79C4'), bmat(3, '#FBD9B4', '#C795B4'), bmat(4, '#C99BCB', '#7C74BE')]; HZ = [bmat(5, '#D9B6CF', '#B9A3D4'), bmat(6, '#EFC7C4', '#CDA9CC')]
    TOP = mat('cati', '#FFE6C6', .7)
    x = -170
    while x < 190:
        wd = R.uniform(11, 20); hh = R.uniform(16, 40) + 46 * math.exp(-((x - 48) / 34) ** 2) * R.uniform(.4, 1.) + 30 * math.exp(-((x + 22) / 16) ** 2) * R.uniform(.3, 1); y = R.uniform(150, 175); m = BM[R.randrange(5)]
        o = box('b', (0, 0, 0), (wd, 14, hh), m); o.location = (x + wd / 2, y, hh / 2 - 1); box('bt', (x + wd / 2, y, hh - .6), (wd + .8, 14.8, .9), TOP)
        if R.random() < .5: o = box('b2', (0, 0, 0), (wd * .55, 9, 7), m); o.location = (x + wd / 2, y, hh + 2)
        if R.random() < .7: h2 = hh * R.uniform(.8, 1.5); o = box('b3', (0, 0, 0), (wd * .8, 12, h2), HZ[R.randrange(2)]); o.location = (x + wd * R.uniform(.2, 1), y + 45, h2 / 2 - 1)
        x += wd + R.uniform(.5, 5)
    GR = mat('yesil', '#5B8FA8', .9); SA = mat('kum', '#F4C9A0', .9); LF2 = mat('cali', '#4E7FA6', .8)
    box('sahil', (0, 146, -.6), (420, 12, 1.2), SA)
    bm = bmesh.new()
    for i in range(130): xx = R.uniform(-170, 190); add_ell(bm, (xx, 143 + R.uniform(0, 4), 1.2), (R.uniform(2, 4.5), 2.2, R.uniform(1.4, 3.2)), 10)
    obj('calilar', bm, LF2)
    # kopru
    KP = mat('kopru', '#D9A7B8', .8); box('kp', (-70, 118, 6.2), (170, 4, 1.4), KP); box('kp2', (-70, 116, 7.3), (170, .5, .9), KP)
    for i in range(12): box('kpa', (-150 + i * 14.5, 118, 2.4), (2.4, 3.2, 7.4), KP)
    # ada + palmiyeler
    bm = bmesh.new(); add_ell(bm, (-19, 40, -1.4), (13, 9, 1.5), 32); obj('ada', bm, SA); bm = bmesh.new()
    for i in range(34): a = R.uniform(0, 6.28); r = R.uniform(.1, .8); add_ell(bm, (-20 + 10 * r * math.cos(a), 41 + 6 * r * math.sin(a), .6), (R.uniform(.9, 2), R.uniform(.9, 1.8), R.uniform(.7, 1.6)), 10)
    obj('adacali', bm, LF2)
    TR = mat('govde_p', '#7B5B8C', .9); LF = mat('yaprak', '#3E6E9A', .6); bt, bl = bmesh.new(), bmesh.new(); H = 6.2; N_ = 16; P = [V((.9 * (i / N_) ** 2, 0, H * i / N_)) for i in range(N_ + 1)]
    for i, (a, b_) in enumerate(zip(P, P[1:])): r = .20 - .07 * i / N_; bmesh.ops.create_cone(bt, cap_ends=True, segments=12, radius1=r * .92, radius2=r * 1.12, depth=(b_ - a).length, matrix=M.Translation((a + b_) / 2) @ (b_ - a).to_track_quat('Z', 'Y').to_matrix().to_4x4())
    for k in range(15):
        a0 = k * 2 * PI / 15 + (k % 2) * .1; up = .75 if k % 2 else .25; dirv = V((math.cos(a0), math.sin(a0), 0)); side = V((-math.sin(a0), math.cos(a0), 0)); L_ = 2.6; n = 18; C = []
        for i in range(n + 1): u = i / n; C.append(P[-1] + dirv * L_ * u * (1 - .15 * u) + V((0, 0, up * u * 1.6 - 2.3 * u * u)))
        for i in range(1, n):
            u = i / n; ln = .66 * math.sin(PI * min(1, u * .92 + .08)) ** .6
            for sg in (-1, 1): a, b_ = C[i], C[i + 1]; tip = a + side * sg * ln + (C[i + 1] - C[i]) * 1.8 + V((0, 0, -.22 * ln)); bl.faces.new([bl.verts.new(p) for p in (a, b_, tip)])
        for a, b_ in zip(C, C[1:]): add_cap(bl, a, b_, .022, .018, 5)
    t0, l0 = obj('ptr', bt, TR), obj('plf', bl, LF, smooth=False); PL = [(-14.5, 33, 1.5), (-10.8, 36, 1.25), (-20, 38, 1.6), (-25, 36, 1.3), (-8.5, 41, 1.0), (13, 44, 1.2)] + [(R.uniform(-150, 180), 140, R.uniform(1.0, 1.6)) for _ in range(44)]
    for k, (px, py, sc) in enumerate(PL):
        mt = M.Translation((px, py, -.2)) @ M.Rotation(R.uniform(0, 6.28), 4, 'Z') @ M.Scale(sc, 4)
        for src in (t0, l0):
            o = src if k == 0 else bpy.data.objects.new('p', src.data)
            if k: COL.objects.link(o)
            o.matrix_world = mt
    bm = bmesh.new(); add_ell(bm, (13, 46, -1.4), (7, 5, 1.2), 24); obj('ada2', bm, SA)
    return n1, n2
def dock():
    e = empty('iskele'); WM = []
    for i, c in enumerate(('#9C7B8E', '#8A6C86', '#AD8C98', '#7D6280')):
        m = mat('tahta%d' % i, c, .75); nt = m.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2, 26, 26); no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 2.2; no.inputs['Detail'].default_value = 5
        x = nt.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = .75; x.inputs[6].default_value = lin(c); ra = nt.nodes.new('ShaderNodeValToRGB'); ra.color_ramp.elements[0].position = .35; ra.color_ramp.elements[0].color = (.32, .24, .38, 1); ra.color_ramp.elements[1].position = .55
        nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], no.inputs['Vector']); nt.links.new(no.outputs[0], ra.inputs[0]); nt.links.new(ra.outputs[0], x.inputs[7]); nt.links.new(x.outputs[2], bsdf(m).inputs['Base Color']); WM.append(m)
    y = -7.
    while y < 5.2: o = box('t', (0, 0, 0), (5.4, .235, .07), WM[R.randrange(4)], e, .010); o.location = (R.uniform(-.05, .05), y, -.035 + R.uniform(-.004, .004)); y += .252
    PO = mat('kazik', '#6E5276', .8); RP = mat('halat', '#D8BE9A', .9)
    for sx in (-1, 1):
        box('kr', (sx * 2.45, -1, -.16), (.16, 12.4, .20), PO, e, .01)
        for yy in (-5, -1.7, 1.6, 4.9):
            bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=.17, radius2=.155, depth=2.2, matrix=M.Translation((sx * 2.72, yy, -.45))); obj('kz', bm, PO, e, bevel=.02); bm = bmesh.new()
            for k in range(4): Q = [V((sx * 2.72 + .178 * math.cos(a), yy + .178 * math.sin(a), .30 + .035 * k + .006 * math.sin(a))) for a in [i * PI / 8 for i in range(17)]]; [add_cap(bm, a, b_, .018, None, 6) for a, b_ in zip(Q, Q[1:])]
            obj('hl', bm, RP, e)
    box('kasa', (0, -.62, .28), (1.0, .66, .56), WM[2], None, .02); return e

N1, N2 = world(); dock(); CRATE = bpy.data.objects['kasa']
J, L = Rig('Jason'), Rig('Lucia'); print('YUZ', [k for k in J.keys if k[:3] in ('bro', 'jaw')])
GJ, GL_ = pistol('tab1'), pistol('tab2'); BILLS = money(70); CASE, LID, WADS = case()
BT = boat('surat', '#0E5563', '#F2EEE4', '#8E4A2B'); PB, PLB = boat('polis', '#F1F3F7', '#2B4FA0', '#DDE3EC', True); HL, HR = heli()
GM = mat('altin_yazi', '#FFBE00', .6); bsdf(GM).inputs['Emission Color'].default_value = lin('#FF9A00'); bsdf(GM).inputs['Emission Strength'].default_value = .10; KO = mat('kontur', '#5A1E7A', .4, coat=1); PK = mat('pembe_yazi', '#FF3D8B', .3, coat=1)
def big(name, s, size, m):
    t = text(name, s, size, m, .05); k = text(name + 'k', s, size, KO, .05, t); k.location = (0, 0, -.05); k.data.offset = .03; return t
T5, T67 = big('t5', '5', .95, PK), big('t67', '67.000$', .50, GM)
for _t in (T5, T67): _t.visible_shadow = False; _t.children[0].visible_shadow = False
for _b in BILLS: _b[0].visible_shadow = False
FOAM = mat('kopuk', '#FFFFFF', .7, emit=.25)
def spray(n, seed):
    rr = random.Random(seed); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); o0 = obj('kpk', bm, FOAM); L_ = []
    for i in range(n):
        o = o0 if i == 0 else bpy.data.objects.new('kpk', o0.data)
        if i: COL.objects.link(o)
        L_.append((o, rr.random(), rr.choice((-1, 1)), rr.uniform(.4, 1.), rr.uniform(.4, 1.), rr.uniform(.5, 1.2)))
    return L_
SP1, SP2 = spray(420, 4), spray(160, 5)
def wake(name):
    bm = bmesh.new(); rr = random.Random(9)
    for sx in (-1, 1):
        pr = None
        for i in range(90):
            y = -2.6 + i * .28; k = i / 89; a = sx * (.55 + .26 * (y + 2.6)); w_ = (.10 + .42 * k ** .6) * (1 + .5 * math.sin(i * 1.7) * rr.uniform(.4, 1)); q = (bm.verts.new((a - w_, y, 0)), bm.verts.new((a + w_ * .8, y, 0)))
            if pr: bm.faces.new((pr[0], pr[1], q[1], q[0]))
            pr = q
    pr = None
    for i in range(70):
        y = 2.9 + i * .3; w_ = .75 + .02 * i + .18 * math.sin(i * 2.1) * rr.random(); q = (bm.verts.new((-w_, y, .004)), bm.verts.new((w_, y, .004)))
        if pr: bm.faces.new((pr[0], pr[1], q[1], q[0]))
        pr = q
    m = mat(name + 'm', '#FFFFFF', .8); nt = m.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 3.2; no.inputs['Detail'].default_value = 6; ra = nt.nodes.new('ShaderNodeMapRange'); ra.inputs[1].default_value = .42; ra.inputs[2].default_value = .58
    mp = nt.nodes.new('ShaderNodeMapping'); mp.name = 'kay'; nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], no.inputs[0]); nt.links.new(no.outputs[0], ra.inputs[0]); nt.links.new(ra.outputs[0], bsdf(m).inputs['Alpha']); return obj(name, bm, m, smooth=False), mp
WK1, WK2 = wake('iz1'), wake('iz2')
def do_wake(w, W, v, t, on=True):
    w[0].hide_render = not on; p = W.translation; w[0].matrix_world = M.Translation((p.x, p.y, -.985)) @ M.Rotation(W.to_euler().z, 4, 'Z'); w[1].inputs[1].default_value = (0, -v * t, 0)
def do_spray(S, W, t, amp, on=True):
    for o, ph, sx, a, b_, c in S:
        o.hide_render = not on
        if not on: continue
        k = (ph + t * 1.7 * c) % 1; y = -1.6 + 5.2 * k * b_ + 1.2 * ph; x = sx * (.75 + 1.9 * k * a * amp); z = -.15 + 1.25 * amp * a * k * (1 - k) * 2.6; q = W @ V((x, y, 0)); o.matrix_world = M.Translation((q.x, q.y, -1. + max(0, z))) @ M.Scale((.016 + .045 * k * c) * (1 - k) ** .4 * 1.15 + .002, 4)

# ================= isik / kamera =================
def area(name, col, e, size):
    l = bpy.data.lights.new(name, 'AREA'); l.color = lin(col)[:3]; l.energy = e; l.size = size; o = bpy.data.objects.new(name, l); COL.objects.link(o); return o
KEYL, RIM1, RIM2 = area('ana', '#FFE9D0', 100, 1.6), area('kenar1', '#FF6FB5', 200, 1.2), area('kenar2', '#FFD98A', 160, 1.2)
su = bpy.data.lights.new('gun', 'SUN'); su.color = lin('#FFD2A0')[:3]; su.energy = 3.6; su.angle = .04; so = bpy.data.objects.new('gun', su); COL.objects.link(so); so.rotation_euler = (math.radians(58), 0, math.radians(-52))
cd = bpy.data.cameras.new('kam'); CAM = bpy.data.objects.new('kam', cd); COL.objects.link(CAM); scn.camera = CAM; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36; cd.dof.use_dof = True; cd.clip_end = 2000
exec(_seg('def aim(', 'def gun_in')); exec(_seg('def blinkf', 'HF = '))
def cam2(*a, key=1., **k): cam(*a, key=.42 * key, **k); RIM1.data.energy = 50; RIM2.data.energy = 60

def walkfeet(ph, st, lift=.09):
    r = {}
    for c, p in (('l', ph), ('r', ph + PI)):
        s, k = math.sin(p), max(0, math.cos(p)); r[c] = (0, -st * s, lift * k, .55 * k * (1 if s < 0 else .15) - .22 * max(0, s) * (1 - k), 0)
    return r
def aimhands(fwd=(0, -1, 0), h=1.42, rch=.50, x=.0):
    f = V(fwd).normalized(); g = V((x, 0, h)) + f * rch; side = f.cross(V((0, 0, 1))).normalized()   # side: karakterin sagi (-X)
    r = (g + side * .012, f, -side, (-.5, .25, -1)); l = (g - side * .034 + V((0, 0, -.030)) + f * .012, (f + side * .55 + V((0, 0, .05))), (side - f * .5), (.6, .2, -1)); return {'r': r, 'l': l}
GUNC = {'r': {'index': .42, 'middle': .95, 'ring': 1., 'pinky': 1., 'thumb': .6}, 'l': {'index': .85, 'middle': .85, 'ring': .85, 'pinky': .85, 'thumb': .3}}
FIVE = {'index': 0., 'middle': 0., 'ring': 0., 'pinky': 0., 'thumb': -.35}
T0 = [1.86, 2.84, 5.48, 7.80]

def frame(t):
    for o in (GJ, GL_, CASE, BT, PB, HL, T5, T67): show(o, False)
    CRATE.hide_render = True
    for b in BILLS: b[0].hide_render = True
    N1.inputs['W'].default_value = t * .10; N2.inputs['W'].default_value = t * .5; HR.rotation_euler = (0, 0, t * 19); J.vis(True); L.vis(True); do_spray(SP1, M(), 0, 0, False); do_spray(SP2, M(), 0, 0, False); do_wake(WK1, M(), 0, 0, False); do_wake(WK2, M(), 0, 0, False)
    bl = int(t * 9) % 2; bsdf(PLB[0]).inputs['Emission Strength'].default_value = 22 if bl else 1.; bsdf(PLB[1]).inputs['Emission Strength'].default_value = 1. if bl else 22; CASE.matrix_world = M()
    def police(x, y, yaw, amp=.8, z=-1.0):
        show(PB, True); PB.matrix_world = M.Translation((x, y, z + .05 * math.sin(t * 7))) @ M.Rotation(yaw, 4, 'Z') @ M.Rotation(-.07, 4, 'X') @ M.Scale(1.5, 4); do_spray(SP2, PB.matrix_world, t, amp); do_wake(WK2, PB.matrix_world, 5, t)
    def helic(x, y, z, yaw, s=1.6): show(HL, True); HL.matrix_world = M.Translation((x, y, z)) @ M.Rotation(yaw, 4, 'Z') @ M.Rotation(.16, 4, 'X') @ M.Rotation(.05 * math.sin(t * 3), 4, 'Y') @ M.Scale(s, 4)
    if t < T0[0]:                                   # A: kapak gorseli pozu, iskelede yuruyus
        u = t; ph = u * 5.0; sp = .62; y = 1.0 - sp * u; s = math.sin(ph); bob = -.030 + .012 * math.cos(2 * ph)
        J.pose((.33, y, 0), -.10, (0, 0, bob), (0, 0, .06 * s), (.07, 0, .10 - .03 * s), (0, 0, .10), (.06, 0, .08), hands=aimhands((-.30, -1, -.06 + .006 * math.sin(u * 4)), J.h['clavicle_l'].z - .035, .47, -.02), feet=walkfeet(ph, .20), curl=GUNC)
        J.face(browDown=.75, eyeSquint=.35, eyeBlink=blinkf(t, (.62,)), mouthPress=.3); gun_to(GJ, J, 'r')
        sw = math.sin(ph + .7); L.pose((-.36, y + .12, 0), .16, (0, 0, bob), (0, 0, -.07 * sw), (.05, 0, .06 * sw), (0, 0, -.05), (.05, 0, -.10 + .05 * math.sin(u * 1.5)),
               hands={'r': (V((-.30, -.02 - .13 * sw, .84)), (-.12, -.30 - .15 * sw, -1), (1, -.15, 0)), 'l': (V((.29, .02 + .06 * sw, .86)), (.05, -.05, -1), (-1, 0, 0))}, feet=walkfeet(ph + .7 + PI, .18), curl={'r': GUNC['r'], 'l': .85}, pony=(.10 * math.cos(2 * ph), .16 * sw, 0))
        L.face(browDown=.45, eyeSquint=.2, mouthPress=.2, eyeBlink=blinkf(t, (1.2,))); gun_to(GL_, L, 'r')
        show(CASE, True); W, p, f, n = L.grip('l', .06, .03); CASE.matrix_world = W @ M.Translation(p + V((0, 0, -.250))) @ M.Rotation(PI / 2, 4, 'Z') @ M.Rotation(PI / 2, 4, 'X') @ M.Translation((0, 0, -.055)) @ M.Rotation(PI, 4, 'Z'); LID.rotation_euler = (0, 0, 0)
        helic(-9 + 3.4 * u, 34, 11.4 + .3 * math.sin(u * 2), -1.2); police(13 - 5.5 * u, 24, -PI / 2, 1.)
        z = ss(0, 1.9, u); cam2((.10 - .16 * z, y - 3.25 + .50 * z, 1.12 + .12 * z), (0, y, 1.24), 38, (.1, y - .3, 1.4), 3.6, roll=.012 * math.sin(u * 2))
    elif t < T0[1]:                                 # B: Jason, sakin silme
        u = t - T0[0]; L.vis(False); k = ss(.0, .22, u); sh = math.sin((u - .25) * 13) * ss(.2, .35, u) * (1 - ss(.72, .95, u))
        J.pose((0, 0, 0), .10, (0, 0, -.01), (0, 0, 0), (.05, 0, .06), (.02, 0, -.05 + .10 * sh), (.03, .02 * sh, -.06 + .16 * sh), shrug=0, hands={'l': (mv((.30, -.20, 1.05), (.135, -.46, 1.37), k) + V((.012 * sh, 0, 0)), (.06, -.10, 1), (.0, -1, -.05), (.7, .3, -1)), 'r': (V((-.33, -.02, .86)), (-.1, -.2, -1), (1, 0, 0))}, curl={'l': mix(.4, .02, k), 'r': GUNC['r']})
        J.face(browDown=.95, eyeSquint=.30, eyeBlink=blinkf(t, (2.62,)), mouthPress=.45, mouthFrown=.35, noseSneer=.2); gun_to(GJ, J, 'r')
        helic(4 - 4 * u, 40, 13.5, -1.3); hz = J.at('head').z
        cam2((.06 - .05 * u, -1.52 + .12 * u, hz + .03), (.060, 0, hz - .025), 40, (0, -.10, hz + .06), 2.6, roll=-.03 + .02 * u)
    elif t < T0[2]:                                 # C: Lucia, bes parmak
        u = t - T0[1]; J.vis(False); k = ss(1.10, 1.50, u); sw = math.sin(u * 2.2); pp = pop(t, 4.40, .4)
        wk = 1 - ss(.95, 1.35, u); ph = u * 6.2; fw = walkfeet(ph, .19 * wk, .09 * wk); fw = {c_: (a_, b_, d_, e_ * wk, 0) for c_, (a_, b_, d_, e_, _) in fw.items()}; sr = math.sin(ph) * wk
        L.pose((0, .62 * max(0, 1 - u / 1.25) ** 1.3, 0), .16 - .10 * k, (.012 * sw + .012 * sr, 0, -.012 - .014 * wk), (0, .02 * sw, -.09 * sr), (0, .03 * sw, -.10 + .06 * k + .08 * sr), (0, 0, -.02), (.0, .05 * sw + .07 * k, -.08 * k), hands={'l': (mv((.31, -.04 + .13 * sr, .88), (.255, -.36, 1.30 + .01 * math.sin(u * 9)), k), (mv((.1, -.2, -1), (.10, -.08, 1), k)), (mv((-1, 0, 0), (0, -1, 0), k)), (.7, .35, -1)), 'r': (V((-.30, -.03 - .12 * sr, .85)), (-.1, -.2, -1), (1, 0, 0))}, feet=fw, curl={'l': FIVE if k > .3 else .3, 'r': GUNC['r']}, pony=(.05 * math.sin(u * 3) + .08 * wk * math.cos(2 * ph), .10 * sw + .16 * sr, 0))
        sm = ss(.9, 1.5, u); L.face(mouthSmileLeft=.75 * sm, mouthSmileRight=.45 * sm, browOuterUpLeft=.7 * k, browInnerUp=.25 * k, eyeSquint=.25 * sm, cheekSquint=.3 * sm, eyeBlink=blinkf(t, (3.35, 5.05))); gun_to(GL_, L, 'r')
        show(T5, pp > .01); T5.matrix_world = M.Translation((-.27, .25, 1.79 + .02 * math.sin(u * 5))) @ Euler((PI / 2, 0, .25 * math.sin(u * 2.4))).to_matrix().to_4x4() @ M.Scale(max(.01, pp) * .55, 4)
        police(-16 + 5 * u, 30, PI / 2, .8); hz = L.at('head').z; z = ss(0, 2.6, u); cam2((-.34 + .34 * z, -1.95 + .28 * z, hz + .02), (.01, 0, hz + .015), 40, (.05, -.12, hz), 2.8, roll=.02 * math.sin(u * 1.3))
    elif t < T0[3]:                                 # D: canta acilir
        u = t - T0[2]; op = pop(u, .10, .5); CRATE.hide_render = False; show(CASE, True); CASE.matrix_world = M.Translation((0, -.66, .56)) @ M.Scale(1.35, 4); LID.rotation_euler = (-2.25 * op, 0, 0); g = ss(.25, .7, u); b = math.sin(u * 7) * .5 + .5
        LIDS = LID; J.pose((.29, .30, 0), .12, (0, 0, -.02 + .02 * b * g), (0, 0, 0), (.12 - .10 * g, 0, -.06), (.06, 0, 0), (mix(.22, .02, g), 0, -.10 * g - .06), hands={'r': (mv((-.24, -.30, 1.02), (-.20, -.33, 1.20 + .04 * (1 - b)), g), mv((0, -1, -.2), (.15, -.35, 1), g), mv((.2, 0, -1), (.9, .1, .1), g)), 'l': (mv((.30, -.2, 1.0), (.37, -.24, 1.42 + .05 * b), g), mv((.1, -1, -.2), (.35, -.15, 1), g), mv((-.6, 0, -1), (-.4, -1, 0), g))}, curl={'l': mix(.3, .05, g), 'r': mix(.3, .95, g)})
        J.face(jawOpen=.42 * g, mouthSmile=.85 * g, browInnerUp=.8 * g, browOuterUp=.8 * g, eyeWide=.6 * g, eyeBlink=blinkf(t, (7.2,)))
        L.pose((-.29, .30, 0), -.14, (0, 0, -.02 + .02 * (1 - b) * g), (0, 0, 0), (.10 - .10 * g, 0, .06), (.06, 0, 0), (mix(.2, .0, g), 0, .16 * g), hands={'l': (mv((.22, -.30, .98), (.16, -.30, 1.13 + .04 * b), g), mv((0, -1, -.2), (-.15, -.35, 1), g), mv((-.2, 0, -1), (-.9, .1, .1), g)), 'r': (mv((-.30, -.2, 1.0), (-.36, -.20, 1.40 + .05 * (1 - b)), g), mv((-.1, -1, -.2), (-.35, -.15, 1), g), mv((.6, 0, -1), (.4, -1, 0), g))}, curl={'r': mix(.3, .05, g), 'l': mix(.3, .95, g)}, pony=(.12 * math.sin(u * 7), 0, 0))
        L.face(jawOpen=.38 * g, mouthSmile=.9 * g, browInnerUp=.7 * g, browOuterUp=.7 * g, eyeWide=.5 * g, cheekSquint=.3 * g, eyeBlink=blinkf(t, (6.7,)))
        for i, (o, x, yy, z0, v, ph, wv) in enumerate(BILLS):
            d = (i % 35) / 35 * 1.5; q = u - .28 - d * .8
            if q < 0: continue
            q %= 1.45
            vz = 2.7 + .9 * v; z = .98 + vz * q * (1 - .22 * q) - 1.05 * q * q
            if z < .05: continue
            o.hide_render = False; o.matrix_world = M.Translation((x * (.10 + .95 * q) + .08 * math.sin(wv * q + ph), -.62 + (yy - .2) * (.1 + .8 * q), z)) @ Euler((ph + wv * 1.5 * q, .7 * math.sin(wv * q + ph), ph * 2 + q * 2)).to_matrix().to_4x4()
            if (o.matrix_world.translation - V((0, -3.3, 1.35))).length < 1.25 or (o.matrix_world.translation.y < -.45 and 1.35 < z < 1.78 and .12 < abs(o.matrix_world.translation.x) < .62): o.hide_render = True
            q3 = o.matrix_world.translation
            if q3.y < 0 and abs(q3.x) < .62 and 1.80 < z < 2.32 or q3.y < .28 and .08 < abs(q3.x) < .52 and 1.18 < z < 1.95: o.hide_render = True
        s = pop(t, 6.10, .45); show(T67, s > .01); T67.matrix_world = M.Translation((0, -.20, 2.12 + .015 * math.sin(u * 6))) @ Euler((PI / 2, 0, .08 * math.sin(u * 3.5))).to_matrix().to_4x4() @ M.Scale(max(.01, s) * .86, 4)
        z = ss(0, 2.3, u); cam2((.10 - .2 * z, -3.10 + .28 * z, 1.72 - .08 * z), (0, 0, 1.36), 36, (0, .1, 1.5), 3.6, roll=.015 * math.sin(u * 3))
    else:                                           # E: surat teknesiyle kacis
        u = t - T0[3]; v = 9.; y = 6 - v * u; x = 9.5 + .5 * math.sin(u * 1.5); hop = .10 * abs(math.sin(u * 5.2)); pit = -.055 - .035 * math.sin(u * 5.2 + .6); rl = .07 * math.sin(u * 2.4)
        W = M.Translation((x, y, -.92 + hop)) @ M.Rotation(.06 * math.sin(u * 1.5), 4, 'Z') @ M.Rotation(rl, 4, 'Y') @ M.Rotation(pit, 4, 'X'); show(BT, True); BT.matrix_world = W; do_spray(SP1, W, t, 1.15); do_wake(WK1, W, 9, t)
        J.pose(W=W @ M.Translation((.42, .78, .45)), hip=(0, 0, -.09), spine=(.10, 0, 0), head=(.0, .03 * math.sin(u * 5), -.10), hands={'r': (V((-.17, -.40, .60)), (.15, -.8, .5), (.2, -.4, -1)), 'l': (V((.17, -.40, .60)), (-.15, -.8, .5), (-.2, -.4, -1))}, feet={'l': (.05, -.12, 0, 0, 0), 'r': (-.05, .10, 0, 0, 0)}, curl=.8)
        J.face(browDown=.35, mouthSmile=.7, eyeSquint=.3, jawOpen=.10, eyeBlink=blinkf(t, (8.7,)))
        c = ss(.1, .5, u); L.pose(W=W @ M.Translation((-.45, .80, .45)) @ M.Rotation(-.12, 4, 'Z'), hip=(0, 0, -.07), spine=(.04, .05 * math.sin(u * 5), .1), head=(-.02, .04 * math.sin(u * 5), .20 * c), hands={'r': (mv((-.34, -.2, 1.1), (-.36, -.08, 1.72 + .03 * math.sin(u * 10)), c), (-.1, -.05, 1), (.4, -1, 0)), 'l': (V((.25, -.42, .72)), (0, -1, 0), (0, 0, -1))}, feet={'l': (.05, -.12, 0, 0, 0), 'r': (-.05, .10, 0, 0, 0)}, curl={'r': GUNC['r'], 'l': .7}, pony=(.55 + .12 * math.sin(u * 13), .10 * math.sin(u * 9), 0))
        L.face(jawOpen=.45 * c, mouthSmile=.95, browOuterUp=.5, cheekSquint=.4, eyeSquint=.2, eyeBlink=blinkf(t, (9.2,))); gun_to(GL_, L, 'r')
        police(x - 3.6 + .5 * math.sin(u * 2), y + 13.5 - 1.0 * u, .05, 1.2, -.95); helic(x + 3.4 - .5 * u, y + 24 - 2 * u, 9.6 - .6 * u, .15, 1.25)
        for i, (o, bx, yy, z0, vv, ph, wv) in enumerate(BILLS[:46]):
            q = (u * .8 + i / 46) % 1.; p = W @ V((bx * (.3 + 1.6 * q), 1.9 + 7 * q, 1.0 + .9 * q + .5 * math.sin(ph) * q)); o.hide_render = False; o.matrix_world = M.Translation(p) @ Euler((ph + wv * 2 * u, wv * u, ph * 2)).to_matrix().to_4x4() @ M.Scale(1.1, 4)
        z = ss(0, 2.2, u); cam2((x + mix(2.3, 1.0, z), y - mix(4.9, 3.7, z), mix(1.15, 1.75, z)), (x + .02, y + .75, mix(1.0, 1.16, z)), mix(38, 47, z), (x, y + .8, 1.2), 5., roll=.03 * math.sin(u * 2.2), key=2.2)

exec(_seg('# ---------- render', "if __name__")); scn.view_settings.exposure = .85; c.transparent_max_bounces = 8

exec(_s[_s.index("if __name__"):])
