"""Finalden Once 5 Sey: Kaan & Mira (ozgun ikili), 37 sn / 888 kare. Mira anlatici, agzi sese uyar.
Kullanim: python sahne_finalden.py <cikti_dizini> <kareler> [olcek%] [ornek] [n/r]"""
import os, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); _i = open(os.path.join(HERE, 'sahne_ikili.py')).read()
exec(_i[:_i.index('def frame(t):')])
bpy.data.objects['tabela'].data.body = 'NEON'
# ---- ses zarfi -> agiz ----
_a = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', os.path.join(HERE, '../referans_paketi/final_oncesi/ses_nil_raw.mp3'), '-ac', '1', '-ar', '24000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
_e = np.array([np.sqrt(np.mean(_a[max(0, i * 1000 - 500):i * 1000 + 700] ** 2)) if i * 1000 < len(_a) else 0 for i in range(900)]); _e /= np.percentile(_e, 95)
def talk(t): i = min(899, int(round(t * 24))); return float(np.clip((_e[i] - .12) * .95, 0, .85))
# ---- esyalar ----
RED = mat('kirmizi', '#E8132B', .25, coat=1); DKB = mat('lacivert', '#27315E', .45, metal=.3); YEL = mat('sari', '#FFC21F', .5); GRN = mat('yesil', '#19C964', .45); GRY = mat('gri', '#5A5470', .6)
LR = mat('isik_k', '#FF2A2A', emit=6); LG = mat('isik_y', '#2BFF7A', emit=7); WOOD = mat('ahsap', '#B5683A', .5, coat=.3); PIG = mat('kumbara', '#FF86B4', .3, coat=.8, sss=.1); PIG2 = mat('kumbara2', '#E85C93', .35, coat=.6); PAP = mat('kagit', '#FBF4E2', .7); TEAL = mat('disket', '#12A5B5', .4, coat=.4)
def put(o, p, s=1., rx=0., rz=0., ry=0.): o.matrix_world = M.Translation(p) @ Euler((rx, ry, rz)).to_matrix().to_4x4() @ M.Scale(max(.001, s), 4)
def lab(s, size, m, p, loc, ext=.012): t = text('yz', s, size, m, ext, p); t.location = loc; t.rotation_euler = (PI / 2, 0, 0); t.data.bevel_depth = 0; return t
BTN = empty('dugme'); lathe('b1', [(0, .30, .30, 0), (.10, .30, .30, 0), (.14, .22, .22, 0), (.62, .20, .20, 0), (.68, .29, .29, 0), (.78, .29, .29, 0)], DKB, BTN, 40)
lathe('b2', [(.775, .235, .235, 0), (.80, .235, .235, 0)], YEL, BTN, 40); BDOME = ell('b3', (0, 0, .80), (.19, .19, .11), RED, BTN); lab('SON GÖREV', .15, YEL, BTN, (0, -.31, .72), .006)
SAFE = empty('kasa'); box('k1', (0, 0, .36), (.94, .62, .68), DKB, SAFE, .05); box('k2', (0, -.315, .36), (.76, .04, .52), GRY, SAFE, .025); box('k3', (0, 0, .705), (.60, .11, .02), BLACK, SAFE); tubes('k4', [([V((p.x, -.36, .36 + p.y)) for p in ring((0, 0, 0), .13)], [.02] * 29)], GOLD, SAFE)
for a in (0, PI / 3, 2 * PI / 3): cap('k5', (-.13 * math.cos(a), -.36, .36 - .13 * math.sin(a)), (.13 * math.cos(a), -.36, .36 + .13 * math.sin(a)), .014, GOLD, SAFE)
SL = [ell('k6', (.29, -.35, .52), (.035, .02, .035), m, SAFE) for m in (LR, LG)]
DSK = empty('disket'); box('d1', (0, 0, 0), (.52, .06, .52), TEAL, DSK, .02); box('d2', (0, -.032, .155), (.28, .02, .19), SIL, DSK, .008); box('d3', (.06, -.040, .155), (.06, .02, .13), BLACK, DSK); box('d4', (0, -.032, -.10), (.42, .02, .25), PAP, DSK, .008); lab('KAYIT', .22, KO, DSK, (0, -.046, -.10), .006)
TBL = empty('masa'); box('m1', (0, 0, .60), (1.5, .56, .07), WOOD, TBL, .025); [cap('m2', (sx * .64, sy * .18, .58), (sx * .68, sy * .20, 0), .035, WOOD, TBL) for sx in (-1, 1) for sy in (-1, 1)]
STK = []
for i in range(15):
    e = empty('deste'); box('s1', (0, 0, .05), (.25, .125, .095), mat('para_y', '#3FAE68', .7) if i == 0 else bpy.data.materials['para_y'], e, .008); box('s2', (0, 0, .05), (.07, .130, .100), PAP, e, .004); STK.append((e, (i % 5 - 2) * .275, ((i // 5) % 2) * .15 - .09 if i < 10 else -.02, 0 if i < 10 else .098, i))
def heart(name, m):
    bm = bmesh.new(); P = [(.0175 * 16 * math.sin(a) ** 3, .0175 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in [2 * PI * i / 48 for i in range(48)]]; rows = []
    for y, k in ((-.075, .62), (-.055, .88), (0, 1.), (.055, .88), (.075, .62)): rows.append([bm.verts.new((x * k, y, z * k)) for x, z in P])
    for a, b in zip(rows, rows[1:]):
        for i in range(48): bm.faces.new((a[i], a[(i + 1) % 48], b[(i + 1) % 48], b[i]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj(name, bm, m)
HR = [(heart('kalp0', GRY), heart('kalp1', PK)) for _ in range(4)]
MAG = empty('buyutec'); tubes('bu1', [([V((p.x, 0, p.y + .30)) for p in ring((0, 0, 0), .155)], [.022] * 29)], GOLD, MAG); cap('bu2', (0, 0, -.05), (0, 0, .14), .026, WOOD, MAG); tubes('bu3', [([(-.09, -.01, .34), (-.07, -.01, .38), (-.03, -.01, .41)], [.008, .010, .006])], GLINT, MAG)
BRD = empty('pano'); box('p1', (0, .03, 0), (2.06, .07, 1.06), DKB, BRD, .05); box('p2', (0, -.01, 0), (1.92, .03, .92), PAP, BRD, .03); lab('SUÇ PROFİLİ', .30, KO, BRD, (0, -.035, .28))
QM = lab('? ? ?', .42, PK, BRD, (0, -.035, -.12), .006)
def stamp(s, m, z):
    e = empty('damga', BRD); e.location = (0, -.04, z); lab(s, .29, m, e, (-.17, 0, 0), .002); bm = bmesh.new(); add_cap(bm, (.70, 0, 0), (.76, 0, -.075), .024, .024, 10); add_cap(bm, (.76, 0, -.075), (.88, 0, .095), .024, .024, 10); obj('tik', bm, m, e); return e
ST1, ST2 = stamp('PROFESSIONAL', GRN, .02), stamp('HARDENED', mat('turuncu', '#FF8A00', .5), -.27)
PGY = empty('domuz'); ell('g1', (0, 0, .56), (.47, .50, .42), PIG, PGY, seg=40); ell('g2', (0, -.47, .55), (.17, .10, .13), PIG2, PGY); box('g3', (0, .0, .965), (.26, .07, .04), BLACK, PGY, .01)
for sx in (-1, 1):
    ell('g4', (sx * .06, -.565, .55), (.025, .02, .038), BLACK, PGY); ell('g5', (sx * .20, -.40, .73), (.052, .035, .066), BLACK, PGY); ell('g6', (sx * .20 + .014, -.432, .755), (.016, .01, .018), GLINT, PGY); ell('g7', (sx * .27, -.20, .945), (.10, .04, .12), PIG2, PGY, Euler((.3, sx * .5, 0)))
    for y in (-.24, .24): cap('g8', (sx * .24, y, .30), (sx * .25, y, .07), .095, PIG2, PGY)
COIN = []
for i in range(16):
    e = empty('sikke'); lathe('c1', [(-.016, .10, .10, 0), (-.012, .115, .115, 0), (.012, .115, .115, 0), (.016, .10, .10, 0)], GOLD, e, 28); COIN.append(e)
TW = mat('yazi_b', '#FFFFFF', .6, emit=.35); KD = mat('kontur_k', '#12032A', .7)
TX = {k: big('x' + str(i), k, .60, m) for i, (k, m) in enumerate({'150.000$': GM, 'TEKRAR YOK!': TW, 'HOT TOGETHER': TW, '2.000.000$': GM, 'CEP = 0': TW}.items())}
for o in list(TX.values()) + [T5]:      # koyu kontur: kaydirilmis kopyalar (offset'in sivri uclari olmadan)
    for c in list(o.children): bpy.data.objects.remove(c)
    o.data.extrude = .022; o.data.bevel_depth = .004; o.data.space_character = 1.10; kd = o.data.copy(); kd.materials.clear(); kd.materials.append(KD); kd.bevel_depth = 0
    for a in range(12): c = bpy.data.objects.new('kontur', kd); COL.objects.link(c); c.parent = o; c.location = (.030 * math.cos(a * PI / 6), .030 * math.sin(a * PI / 6) - .006, -.05); c.visible_shadow = False
PROPS = [T5, T67, CAR['e'], BTN, SAFE, DSK, TBL, MAG, BRD, PGY] + [x[0] for x in STK] + [x for h in HR for x in h] + COIN + list(TX.values())
def tx(k, t, t0, p, s=1.): q = pop(t, t0, .4); show(TX[k], q > .01); put(TX[k], V(p) + V((0, 0, .02 * math.sin(t * 5))), q * s, PI / 2, .08 * math.sin(t * 3.2))
REST = {-1: (-.33, .0, .74), 1: (.33, .0, .74)}; RP = {-1: ((1, 0, 0), None), 1: ((-1, 0, 0), None)}; STOP = ((0, -1, 0), (.10, -.12, 1))
BK_ = [x * 2.7 + 1.3 + .5 * math.sin(x * 5) for x in range(15)]; BM_ = [x * 2.3 + .75 + .5 * math.sin(x * 3) for x in range(17)]
def H(a=None, b=None, k=1.): return {-1: mv(REST[-1], a or REST[-1], k), 1: mv(REST[1], b or REST[1], k)}
def kaan(t, pos, yaw=0., **k):
    w = math.sin(t * 2.4 + 1); d = dict(bob=.006 * math.sin(t * 4.2), lean=(0, .015 * w, 0), head=(0, .03 * w, 0), hands=REST, palms=RP, blink=blinkf(t, BK_), op=0, smile=.5); d.update(k); K.pose(pos, yaw, **d)
def mira(t, pos, yaw=0., **k):
    w = math.sin(t * 2.7); o = talk(t); d = dict(bob=.006 * math.sin(t * 4.6), lean=(0, .02 * w, 0), head=(-.03 - .05 * o, .04 * w, 0), hands=REST, palms=RP, brow=(.25 + .4 * o, .05), blink=blinkf(t, BM_), op=o, smile=.55); d.update(k); L.pose(pos, yaw, **d)
C_ = [0, 3.60, 6.92, 10.64, 12.60, 16.28, 22.36, 28.56, 33.38, 34.92, 37.0]

def frame(t):
    for o in PROPS: show(o, False)
    for b in BILLS: b[0].hide_render = True
    K.visible(True); L.visible(True); n = max(i for i, c in enumerate(C_) if t >= c - 1e-6); n = min(n, 9); u = t - C_[n]; d = C_[n + 1] - C_[n]; z = ss(0, d, u); w = math.sin(t * 2.6)
    if n == 0:                       # Kaan dugmeye uzanir, Mira durdurur
        show(BTN, True); put(BTN, (0, -.52, 0)); k = ss(.1, 1.7, u); st = pop(t, 2.30, .35); r_ = ss(2.35, 2.6, t); push = .035 * math.sin(t * 22) * k * (1 - r_)
        kaan(t, (.56, .02, 0), -.18, lean=(.10 * k * (1 - r_), 0, -.06 * r_), head=(.08 * k * (1 - r_) - .06 * r_, .04 * w, -.18), hands={-1: mv((-.33, 0, .74), (-.47, -.40, 1.02 + push), k * (1 - r_)) + V((-.02, -.10, .40)) * r_, 1: REST[1]}, palms={-1: ((0, -.2, -1), (-.3, -1, .1)) if r_ < .5 else STOP, 1: RP[1]}, smile=mix(.9, -.7, r_), look=(-.10, .12 * (1 - r_)), brow=(.2 + .8 * r_, .0 + .16 * r_), wide=.7 * r_, op=.35 * r_)
        mira(t, (-.56, .02, 0), .15, hands=H(None, (.44, -.40, 1.06), st), palms={-1: RP[-1], 1: STOP if st > .3 else RP[1]}, brow=(-.2 * st, -.10 * st), smile=.1, head=(-.02, .04 * w, .20 - .12 * st)); cam((.25 - .3 * z, -4.95 + .75 * z, 1.35), (0, 0, 1.26), 37, (0, -.3, 1.5), 4.)
    elif n == 1:                     # bes sey
        K.visible(True); k = ss(.1, .45, u); q = pop(t, 3.92, .4); show(T5, q > .01); put(T5, (-.52, -.25, 2.42 + .02 * math.sin(u * 5)), q * .78, PI / 2, .3 * math.sin(u * 2.4))
        mira(t, (-.12, 0, 0), .02, hands=H(None, (.55, -.25, 1.18 + .012 * math.sin(u * 9)), k), palms={-1: RP[-1], 1: ((0, -1, 0), (.12, -.05, 1)) if k > .4 else RP[1]}); kaan(t, (.92, 1.5, 0), -.2, smile=-.6, brow=(.9, .2), wide=.5, look=(-.1, 0), head=(0, .05 * w, -.2)); cam((-.3 + .4 * z, -3.75 + .5 * z, 1.5), (.02, 0, 1.52), 36, (-.1, -.35, 1.6), 3.2)
    elif n == 2:                     # disket kasaya
        show(SAFE, True); put(SAFE, (0, -.62, 0)); show(DSK, True); k = ss(9.62, 10.22, t); sh = .02 * math.sin(max(0, t - 10.24) * 40) * math.exp(-max(0, t - 10.24) * 8) if t > 10.24 else 0; b = 1.18 + .015 * math.sin(u * 4); zz = mix(b, .62, k * k); put(DSK, (-.12 + .12 * ss(9.1, 9.6, t), -.62, zz), 1., 0, .12 * math.sin(u * 2) * (1 - k)); on = t > 10.26; show(SL[0], not on); show(SL[1], on); SAFE.location.x += sh
        x0 = -.12 + .12 * ss(9.1, 9.6, t); hz = mix(b, .92, k); mira(t, (-.12, .06, 0), 0, lean=(.06 + .08 * k, .015 * w, 0), hands={-1: (x0 + .12 - .29, -.60 if k < .9 else -.52, hz), 1: (x0 + .12 + .29, -.60 if k < .9 else -.52, hz)}, palms={-1: ((1, 0, 0), (.1, -.7, .7)), 1: ((-1, 0, 0), (-.1, -.7, .7))}, look=(0, .10 * k)); kaan(t, (.80, .75, 0), -.2, smile=.7, look=(-.12, .08), head=(.03, .04 * w, -.18), hands=H(None, (.36, -.28, 1.12), ss(10.2, 10.45, t)), grip={1: True})
        cam((-.35 + .4 * z, -4.55 + .55 * z, 1.40), (.10, 0, 1.22), 37, (0, -.4, 1.4), 4.)
    elif n == 3:                     # tekrar yok
        L.visible(False); hs = .30 * math.sin(u * 9) * ss(.1, .3, u) * (1 - ss(1.5, 1.8, u)); k = pop(u, .05, .3); kaan(t, (0, 0, 0), 0, head=(.03, .02 * w, hs), hands=H((-.34, -.36, 1.10), (.34, -.36, 1.10), k), palms={-1: ((0, -1, 0), (.55, -.1, 1)), 1: ((0, -1, 0), (-.55, -.1, 1))}, brow=(-.3, -.08), smile=-.8); tx('TEKRAR YOK!', t, 11.12, (0, -.1, 2.44), .72); cam((.12 - .12 * z, -3.45 + .25 * z, 1.55), (0, 0, 1.62), 36, (0, -.35, 1.6), 3.2, roll=.02 - .03 * z)
    elif n == 4:                     # 150.000$
        show(TBL, True); put(TBL, (0, -.66, 0)); k = ss(.15, .55, u); j = ss(14.6, 14.9, t)
        for o, x, y, h, i in STK:
            t0 = 14.50 + i * .045; q = (t - t0) / .32
            if q > 0: show(o, True); q = min(1, q); put(o, (x, -.66 + y, .637 + h + 1.6 * (1 - q) ** 2 + (.05 * math.sin(PI * min(1, (t - t0 - .32) / .16)) if t0 + .32 < t < t0 + .48 else 0)), 1, 0, .12 * math.sin(i * 2.3))
        hp_ = abs(math.sin((t - 14.7) * 6)) * .06 * j * (1 - ss(15.7, 16.1, t))
        kaan(t, (.58, 0, hp_), -.08, hands={-1: mv((-.44, -.20, .92), (-.46, -.24, 1.24), j) if k > .5 else mv(REST[-1], (-.44, -.20, .92), k), 1: mv(REST[1], mv((.48, -.20, .92), (.44, -.24, 1.24), j), k)}, palms={-1: ((0, -.3, 1), (-.8, -.6, .1)) if j < .5 else STOP, 1: ((0, -.3, 1), (.8, -.6, .1)) if j < .5 else STOP}, smile=mix(-.8, 1., j), op=.7 * j, brow=(1., .2), wide=.5 * j, look=(0, .15), head=(.04, .08 * math.sin(u * 5), -.05)); mira(t, (-.58, 0, 0), .10, hands=H(None, (.42, -.34, 1.10), ss(.6, .9, u)), palms={-1: RP[-1], 1: ((0, -.4, 1), (.4, -1, .2))}, head=(-.02, .04 * w, .12))
        tx('150.000$', t, 14.66, (0, -.2, 2.52), .92); cam((-.25 + .3 * z, -5.1 + .45 * z, 1.42), (0, 0, 1.42), 37, (0, -.3, 1.5), 4.)
    elif n == 5:                     # kalp gostergesi 4/4
        full = pop(t, 19.44, .4); g_ = ss(20.1, 20.4, t)
        for i, (a, b) in enumerate(HR):
            q = pop(t, 16.55 + i * .09, .35); q2 = pop(t, (17.3, 18.0, 18.7, 19.44)[i], .35); p = (-.78 + .52 * i, -.15, 2.50 + .02 * math.sin(t * 4 + i) + .22 * g_); beat = 1 + .10 * max(0, math.sin(t * 7)) * (t > 19.6); show(a, q > .01 and q2 < .3); put(a, p, q * .86); show(b, q2 > .01); put(b, (p[0], p[1] - .02, p[2]), q2 * .92 * beat)
        k = ss(19.3, 19.65, t); a = .04 * math.sin(t * 7) * k; nr = ss(16.4, 19.3, t)
        kaan(t, (mix(.74, .53, nr), 0, 0), -.10 - .12 * nr, head=(-.05, a, mix(.10, -.16, nr)), hands=H((-.44, -.30, 1.16 + a), None, k), palms={-1: STOP, 1: RP[1]}, look=(-.10 * nr, -.06), smile=mix(.1, .95, nr), op=.3 * k, brow=(.7, .15)); mira(t, (mix(-.74, -.53, nr), 0, 0), .10 + .12 * nr, head=(-.05, -a, mix(-.05, .14, nr)), hands=H(None, (.44, -.30, 1.16 - a), k), palms={-1: RP[-1], 1: STOP}, smile=.8)
        tx('HOT TOGETHER', t, 21.20, (0, -.2, 2.30), .70); cam((.3 - .4 * z, -5.05 + .55 * z, 1.45), (0, 0, 1.50), 37, (0, -.3, 1.5), 4.)
    elif n == 6:                     # suc profili panosu
        q = pop(t, 22.45, .45); show(BRD, True); put(BRD, (0, .25, mix(3.6, 2.76, min(1.05, q))), .98, .06, .03 * math.sin(t * 1.7)); 
        for s_, t0, z0 in ((ST1, 25.62, .02), (ST2, 27.30, -.27)): v = ss(0, .14, t - t0); show(s_, t > t0); s_.scale = (mix(2.2, 1, v),) * 3; s_.location = (0, -.04 - .5 * (1 - v), z0); s_.rotation_euler = (0, -.03, 0)
        show(QM, t < 25.62); QM.scale = (1 + .06 * math.sin(t * 6),) * 3; ok = ss(25.6, 25.9, t); a = .05 * math.sin(t * 6) * ok; show(MAG, True)
        kaan(t, (.58, 0, 0), -.10, head=(-.10, .05 * w, -.10 + .10 * math.sin(t * 1.6)), hands={-1: (-.24 + .03 * math.sin(t * 1.6), -.55, 1.27), 1: mv(REST[1], (.40, -.26, 1.15 + a), ok)}, grip={-1: True, 1: True}, palms={-1: ((1, 0, 0), (0, -.6, .6)), 1: ((-1, 0, 0), (.2, -.1, 1))}, look=(-.05, -.16), brow=(mix(-.2, .8, ok), .05), smile=mix(0, 1, ok), op=.4 * ok); put(MAG, K.L[-1]['HM'] @ V((0, -.03, .062)), 1., 0, 0, .15)
        mira(t, (-.56, 0, 0), .10, hands=H((-.50, -.18, 1.36), None, ss(23.2, 23.6, t)), palms={-1: ((0, -1, .2), (-.1, .1, 1)), 1: RP[1]}, head=(-.06, .04 * w, .06)); cam((-.28 + .4 * z, -5.35 + .4 * z, 1.45), (0, 0, 1.62), 36, (0, -.2, 1.6), 4.5)
    elif n in (7, 9):                # dev kumbara
        end = n == 9; show(PGY, True); wob = .03 * math.sin(t * 13) * (t > 30.4); sc = 1 + (.10 * ss(30.6, 33, t)) + .02 * math.sin(t * 13) * (t > 30.4); put(PGY, (0, -.72, 0), sc * pop(t, 28.62, .45), 0, wob)
        for i, o in enumerate(COIN):
            q = ((t - 30.4) * 1.05 + i / 16) % 1; on = t > 30.4 + .02 * i; show(o, on and q < .98); put(o, (.10 * math.sin(i * 2.4) * (1 - q), -.72, mix(3.5, 1.02 * sc, q ** 1.5)), .9, PI / 2 * (1 - q * .2) + t * 5 + i, i + t * 3)
        j, sq = jump(t, 6.6, .10) if end or t > 31.8 else (0, 1); j2, sq2 = jump(t + .2, 6.6, .11) if end or t > 31.8 else (0, 1); k = ss(31.75, 32.1, t); a = .05 * math.sin(t * 6.6)
        kaan(t, (.80, 0, j), -.14, head=(-.04, a, -.14), hands=H((-.36, -.26, 1.16), (.46, -.14, 1.30 + a), k), grip={1: True}, palms={-1: STOP, 1: ((-1, 0, 0), (.2, -.1, 1))}, look=(-.12, .05), brow=(1., .2), wide=.6 * k, op=.8 * k, smile=mix(.5, .95, k), sq=sq); mira(t, (-.80, 0, j2), .14, head=(-.05, -a, .10), hands=H((-.46, -.14, 1.30 - a), (.36, -.30, 1.08), max(k, 0)), palms={-1: ((0, -1, .1), (-.3, -.05, 1)), 1: STOP}, smile=.9, sq=sq2)
        tx('2.000.000$', t, 31.86, (0, -1.0, 2.46), .76); cam((.2 - .3 * z, (-5.55 if not end else -5.2) + .4 * z, 1.42), (0, 0, 1.46), 37, (0, -.4, 1.4), 4.5)
        if end:
            for o, x, y, z0, v, ph, wv in BILLS[:70]:
                zb = 4.1 - v * 1.25 * (u + .5) + z0 - .4; zb = zb if zb > .02 else zb % 3.4; x *= 1.35; o.matrix_world = M.Translation((x + .12 * math.sin(wv * u + ph), y + .3, zb)) @ Euler((ph + wv * 1.3 * u, .6 * math.sin(wv * u + ph), ph * 2 + u * 1.5)).to_matrix().to_4x4() @ M.Scale(1.35, 4); o.hide_render = y + .3 < .5 and (zb > 2.2 or 1. < zb)
    else:                            # cepteki para sayilmiyor
        L.visible(False); k = ss(.05, .35, u); no = ss(34.1, 34.3, t); show(COIN[0], k > .3); kaan(t, (0, 0, 0), .05, head=(.06, .05 * math.sin(u * 5), .12 * no * math.sin(u * 12)), hands={-1: mv(REST[-1], (-.34, -.40, 1.06), k), 1: mv(REST[1], (.42, -.28, 1.02), no)}, palms={-1: ((0, -.35, 1), (.1, -1, .15)), 1: ((0, -.3, 1), (.8, -.6, .1))}, look=(-.12 * (1 - no), .16 * (1 - no)), smile=mix(.5, -.9, no), brow=(.3 + .6 * no, .20), op=0); p = K.L[-1]['HM'] @ V((0, -.02, .10)); put(COIN[0], p + V((0, -.02, .15 + .03 * math.sin(u * 6))), .95, PI / 2, t * 4); tx('CEP = 0', t, 34.16, (0, -.1, 2.44), .85); cam((-.15 + .2 * z, -3.35 + .2 * z, 1.52), (0, 0, 1.58), 36, (0, -.35, 1.6), 3.2)

exec(_s[_s.index('# ---------- render'):])
