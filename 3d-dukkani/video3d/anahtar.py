"""Anahtar Evi: dağınık girişten isimli anahtar askısına (Blender/Cycles). Sorun -> çözüm -> kişiye özel -> baskı -> kapanış.
Kullanım: python anahtar.py <doku_klasörü> <kare_klasörü> [kare,kare,...]      RD_OLCEK: deneme için render yüzdesi.
Tasarım özgündür. Askı yatık basılır: yerel x sağ, y yukarı, z tabladan yukarı (duvarda öne bakar).
"""
from karakter import *
OUT = sys.argv[2]; FPS = 24; PI = math.pi
T = dict(sorun=0, cozum=4.2, isim=8.8, baski=13.4, son=17.4, bit=23.0); N = int(round(T['bit']*FPS)); SAHNE = list(T)[:-1]
KREM = '#FFF6E6'; INK = '#2E2D2B'
def plaka(m, P, h, z0=0., bev=.07):                           # xy çokgenini z yönünde kalınlaştırır
    me = bpy.data.meshes.new('p'); o = bpy.data.objects.new('p', me); sc.collection.objects.link(o); bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x,y,z0)) for x, y in P]); f.normal_update()
    if f.normal.z > 0: f.normal_flip()
    r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0,0,h), verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if bev: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if min(v.co.z for v in e.verts) > z0+h*.5 or abs(e.verts[0].co.z-e.verts[1].co.z) > h*.5], offset=bev, segments=3, profile=.5, affect='EDGES')
    bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(40)); return o
def yaz(m, s, boy, x, y, z, h=.12):                           # xy düzleminde kabartma yazı
    cu = bpy.data.curves.new('y', 'FONT'); cu.body = s; cu.font = bpy.data.fonts.load(os.path.join(DOK, 'outfit800.ttf'), check_existing=True); cu.size = boy; cu.space_character = 1.06; cu.extrude = h/2; cu.bevel_depth = .012; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    o = bpy.data.objects.new('y', cu); sc.collection.objects.link(o); o.location = (x,y,z+h/2); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.convert(target='MESH'); o = son(None, True, 35); o.data.materials.clear(); o.data.materials.append(m); return o
def pla(ad, col):                                             # üst yüzeyde çapraz baskı çizgisi
    m = mat(ad, col, 0, .42, Coat_Weight=.2); nt = m.node_tree; L = nt.links; nn = nt.nodes.new; tc = nn('ShaderNodeTexCoord'); mp = nn('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0,0,PI/4); wv = nn('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 5.2; bu = nn('ShaderNodeBump'); bu.inputs['Strength'].default_value = .22; bu.inputs['Distance'].default_value = .012
    L.new(tc.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], wv.inputs['Vector']); L.new(wv.outputs['Fac'], bu.inputs['Height']); L.new(bu.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal']); return m
def kalp(s, cx, cy):                                         # sık noktalar ayıklanır, pah bozulmasın
    P = []
    for k in range(400):
        a = 2*PI*k/400; q = (cx+s*math.sin(a)**3, cy+s*.0625*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)))
        if not P or (math.dist(q, P[-1]) > .16*s and (k < 200 or math.dist(q, P[0]) > .10*s)): P.append(q)
    return P
KX = [-2.19,-.73,.73,2.19]; KY = -1.45; TH = .34              # kanca yerleri, gövde kalınlığı
def aski(ad, col, baslik, isimler):
    A = bos(ad); E_ = bos(ad+'_e', A); K = pla(ad+'k', KREM); R = pla(ad+'r', col); D = mat(ad+'d', INK, 0, .45)
    alt = birles([plaka(K, [(-3,-2.35),(3,-2.35),(3,1.3),(-3,1.3)], TH, bev=.1), plaka(K, [(1.5,1.3),(2.25,1.3),(2.25,3.35),(1.5,3.35)], TH*.8)], ad+'_alt', E_)
    cati = birles([plaka(R, [(-3.75,1.0),(3.75,1.0),(0,3.9)], .3, TH*.55, .12)], ad+'_cati', E_); ust = [plaka(K, kalp(.62, 0, 2.05), .16, TH*.55+.28, .02), yaz(D, baslik, .86, 0, .36, TH, .06)]
    for x, s in zip(KX, isimler): ust += [plaka(R, [(x+.64*a, -.68+.29*b) for a, b in ((-1,-1),(1,-1),(1,1),(-1,1))], .1, TH, .04), yaz(mat(ad+s, '#FFFFFF', 0, .45), s, .42, x, -.69, TH+.09, .07), boru(R, [(x,KY,TH-.05),(x,KY-.02,TH+.42),(x,KY+.06,TH+.62),(x,KY+.3,TH+.72)], .13)]
    birles(ust, ad+'_ust', E_); return A, alt, cati, E_
AS = [aski('a1', '#F26B2A', 'Yuvamız', ['Anne','Baba','Ada','Can']), aski('a2', '#1F9E8C', 'Kaya Ailesi', ['Elif','Mert','Ece','Nil']), aski('a3', '#4B6CC9', 'Bizim Ev', ['Nine','Dede','Efe','Duru'])]
def as_yer(A, loc, rz=0., s=1.): A[0].location = loc; A[0].rotation_euler = Euler((PI/2,0,rz)); A[0].scale = (s,)*3
# ---------- anahtar: halkanın tepesi (0,0,0); aşağı sarkar, xz düzleminde
GUM = mat('gumus', '#D5D8DD', 1, .26); PRN = mat('pirinc', '#D9AE57', 1, .28)
def anahtar(ad, met, col, tip):
    A = bos(ad); P = mat(ad+'p', col, 0, .4, Coat_Weight=.4)
    g = [tor(KROM, .3, .035, (0,0,-.3), DIK, 40), tor(met, .27, .1, (0,0,-.86), DIK, 40), kutu(met, (.17,.1,1.25), (0,0,-1.72), bev=.03), kutu(met, (.12,.1,.2), (0,0,-1.12), bev=.03)]+[kutu(met, (.2,.09,.13), (.15,0,-1.85-.2*k), bev=.02) for k in range(3)]
    if tip == 0: e = [plaka(P, kalp(.34,0,0), .13, 0, .015)]
    elif tip == 1: e = [koni(P, .3, .3, .13, (0,0,.06))]
    elif tip == 2: e = [plaka(P, [((.36 if k%2 == 0 else .19)*math.sin(k*PI/5), (.36 if k%2 == 0 else .19)*math.cos(k*PI/5)) for k in range(10)], .13, 0, .03)]
    else: e = [plaka(P, [(-.26,-.28),(.26,-.28),(.26,.08),(0,.32),(-.26,.08)], .13, 0, .03)]
    e = birles(e); e.rotation_euler = (PI/2,0,.0); bpy.ops.object.select_all(action='DESELECT'); e.select_set(True); bpy.context.view_layer.objects.active = e; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); e.data.transform(Matrix.Translation((-.36,-.12,-1.0)) @ Matrix.Rotation(.5, 4, 'Y')); g += [e, boru(KROM, [(-.2,-.06,-.52),(-.3,-.1,-.72)], .025, 6)]
    birles(g, ad+'_g', A); return A
AN = [anahtar('k0', PRN, '#E4506B', 0), anahtar('k1', GUM, '#3E8FD0', 1), anahtar('k2', PRN, '#F2B22F', 2), anahtar('k3', GUM, '#2FA67E', 3)]
def ank(i, x, y, z, s=1.):                                    # i. kancanın dünya yeri (askı x,y,z'de, ölçek s)
    return Vector((x+KX[i]*s, y-(TH+.4)*s, z+(KY+.115)*s))
def as_an(i, loc, ry=0., rx=0., s=1., rz=0.): AN[i].location = loc; AN[i].rotation_euler = (rx,ry,rz); AN[i].scale = (s,)*3
# ---------- masa üstü dağınıklığı
AH = ahsap('ahsap', '#B98055', '#DDB184', (.35,2.2,1)); MAS = bos('masa'); kutu(AH, (40,30,1), (0,0,-.5), bev=.1).parent = MAS
def esya(ad, g): o = bos(ad); birles(g, ad+'_g', o); return o
KAG = mat('kagit', '#FBF6EA', 0, .85); LAC = mat('lac', '#34507E', 0, .6); HAR = mat('hardal', '#E9A72E', 0, .95); HAR2 = mat('hardal2', '#FFF1DC', 0, .95); PMB = mat('pembe', '#F0A3A0', 0, .7); YSL = mat('yesil', '#5FA886', 0, .7)
ZARF = esya('zarf', [plaka(KAG, [(-1.9,-1.25),(1.9,-1.25),(1.9,1.25),(-1.9,1.25)], .07, 0, .02), boru(mat('ziz','#D8CDB8',0,.9), [(-1.85,1.2,.075),(0,-.1,.08),(1.85,1.2,.075)], .025, 6), koni(mat('muhur','#D9534A',0,.5), .25, .25, .06, (0,-.1,.1))])
KITAP = esya('kitap', [kutu(LAC, (3.1,4.2,.12), (0,0,.08), bev=.04), kutu(KAG, (2.95,4.05,.42), (.05,0,.33), bev=.03), kutu(LAC, (3.1,4.2,.12), (0,0,.6), bev=.04), kutu(PMB, (2.0,.7,.03), (0,.9,.67), bev=.01)])
prof = [(1.85,.05),(1.98,.2),(1.98,.75),(1.84,.9),(1.8,.95),(1.72,1.5),(1.35,2.15),(.7,2.5),(0,2.58)]
SAPKA = esya('sapka', [torna(HAR, prof), tor(HAR2, 1.9, .16, (0,0,.3)), tor(HAR2, 1.92, .16, (0,0,.6)), kure(HAR2, .55, (0,0,2.85), seg=28)]+[boru(HAR2, [(math.cos(a)*r*1.012, math.sin(a)*r*1.012, z+.01) for r, z in prof[4:8]], .045, 6, False) for a in [2*PI*k/18 for k in range(18)]])
GOZ = esya('gozluk', [tor(SIYAH, .62, .08, (s*.78,0,.12), (0,0,0), 40) for s in (-1, 1)]+[boru(SIYAH, [(-.2,.1,.14),(0,.18,.16),(.2,.1,.14)], .07)]+[boru(SIYAH, [(s*1.38,.15,.14),(s*1.45,1.2,.14),(s*1.25,2.3,.1)], .06) for s in (-1, 1)])
TEL = esya('telefon', [kutu(KOYU, (1.6,3.2,.2), (0,0,.1), bev=.09), kutu(mat('ekran', '#16324A', 0, .15, em='#2B5F87', guc=.35), (1.42,2.95,.02), (0,0,.205), bev=0)])
FIN = esya('fincan', [torna(YSL, [(0,.02),(.7,.02),(.85,.2),(1.0,1.3),(1.02,1.35),(.95,1.33),(.8,.25),(0,.2)]), koni(mat('cay', '#7B3F1E', 0, .15), .93, .93, .02, (0,0,1.1)), tor(YSL, .42, .1, (1.15,0,.75), DIK), torna(KAG, [(0,.0),(1.2,.0),(1.7,.14),(1.68,.17),(1.1,.05),(0,.05)])])
PARA = esya('para', [koni(PRN if k%2 else GUM, .27, .27, .06, (x,y,.03+.0*k)) for k, (x, y) in enumerate(((0,0),(.62,.2),(.3,-.55),(-.7,.35)))])
FIS = esya('fis', [plaka(BEYAZ, [(-.7,-1.5),(.7,-1.5),(.7,1.5),(-.7,1.5)], .02, 0, 0)]+[kutu(KOYU, (w,.05,.01), (-.5+w/2,1.1-.3*k,.026), bev=0) for k, w in enumerate((1.0,.7,.85,.6,.9,.5,.75))])
KAL = esya('kalem', [koni(TUR, .1, .1, 2.6, (0,0,.1), (0,PI/2,0), 6), koni(TEN, .1, .02, .35, (1.47,0,.1), (0,PI/2,0), 6), koni(PMB, .1, .1, .2, (-1.4,0,.1), (0,PI/2,0), 12)])
# ---------- giriş duvarı
EV = bos('ev'); DUV = mat('duvar', '#BCD0C2', 0, .92); CER = mat('cer', '#F6F1E6', 0, .5); ZEM = ahsap('zemin', '#A9754A', '#C99763')
kutu(DUV, (60,.5,40), (0,.25,6), bev=0).parent = EV
KON = bos('konsol', EV); birles([kutu(AH, (12,3.0,.4), (0,-1.6,-6.2), bev=.12), kutu(AH, (11,2.4,1.5), (0,-1.5,-7.2), bev=.1), kutu(CER, (4.6,.1,1.0), (-2.6,-2.75,-7.2), bev=.05), kutu(CER, (4.6,.1,1.0), (2.6,-2.75,-7.2), bev=.05), kure(TUR, .14, (-2.6,-2.9,-7.2), seg=16), kure(TUR, .14, (2.6,-2.9,-7.2), seg=16)], 'konsol_g', KON)
YAP = mat('yaprak', '#4F9462', 0, .6); random.seed(3); yp = []
for k in range(16):
    a = k*2.4; e = .35+.75*(k/16); yp.append(kure(YAP, .8, (4.1+math.cos(a)*e*.95, -1.6+math.sin(a)*e*.8, -4.05+1.3*(1-e*.7)+.05*(k%3)), (.32,.12,1.05), (0,0,0), seg=16)); 
    q = yp[-1]; c_ = Vector((4.1,-1.6,-4.6)); d = (sum((v.co for v in q.data.vertices), Vector())/len(q.data.vertices))-c_; mt = Matrix.Translation(c_+d) @ Vector((0,0,1)).rotation_difference(d.normalized()).to_matrix().to_4x4() @ Matrix.Translation(-(c_+d)); q.data.transform(mt)
birles(yp, 'bitki', KON); birles([torna(CER, [(0,0),(.62,0),(.85,1.25),(.9,1.3),(.78,1.28),(.6,.9),(0,.9)])], 'saksi', KON, (4.1,-1.6,-6.0))
KP = bos('kapi', EV); birles([kutu(CER, (.7,.5,26), (-6.6,-.15,3), bev=.1), kutu(mat('kapim', '#E9A98B', 0, .6), (5,.3,26), (-9.4,-.05,3), bev=.05)], 'kapi_g', KP); kure(ALTIN, .3, (-7.6,-.45,-2.5), seg=20).parent = KP
# ---------- ışık, kamera
IS = dict(ana=alan('ana', (-10,-14,15), (0,0,0), 8, 10), dolgu=alan('dolgu', (13,-18,7), (0,0,0), 16, 16), ust=alan('ust', (2,-3,18), (0,0,0), 10, 10))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']; BG.inputs[0].default_value = srgb('#FFF3E2'); BG.inputs[1].default_value = .55
def isik(a, d, u, bg): IS['ana'].energy = a; IS['dolgu'].energy = d; IS['ust'].energy = u; IS['ana'].color = srgb('#FFE2BE')[:3]; IS['dolgu'].color = srgb('#E6EDFF')[:3]; BG.inputs[1].default_value = bg
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.lens = 50; cd.clip_end = 500; cd.dof.use_dof = True
def kamera(h, H, az, el, f=16):
    d = H/.48; a, e = math.radians(az), math.radians(el); y = Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e))); cam.location = Vector(h)+y*d; cam.rotation_euler = (-y).to_track_quat('-Z','Y').to_euler(); cd.dof.focus_distance = d; cd.dof.aperture_fstop = f
def ara(t, Y):
    for a, b in zip(Y, Y[1:]):
        if t <= b[0]: u = ys((t-a[0])/(b[0]-a[0])); return [p+(q-p)*u for p, q in zip(a[1:], b[1:])]
    return list(Y[-1][1:])
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f
YOL = dict(sorun=[(0,.1,.9,.3,16.5,-6,62,16),(4.2,0,.6,.3,14.5,4,58,16)],
           cozum=[(0,0,0,.7,17.0,-13,5,16),(4.6,0,0,1.05,15.0,3,3,16)],
           isim=[(0,0,-4,1.7,14.0,-7,4,16),(4.6,0,-4,1.75,13.4,7,4,16)],
           baski=[(0,0,0,3.4,16,-20,34,16),(2.4,0,0,3.6,16.5,-4,38,16),(4.0,0,.2,3.8,17.5,8,42,16)],
           son=[(0,0,0,.75,15.8,-9,4,16),(5.6,0,0,.35,17.8,4,4,16)])
MSO = [ZARF, KITAP, SAPKA, GOZ, TEL, FIN, PARA, FIS, KAL]
HEP = MSO+[MAS, EV, YAZ]+[a[0] for a in AS]+AN
def goster(*L):
    for o in HEP: gorunur(o, False)
    for o in L: gorunur(o, True)
def koy(o, x, y, z, rz, rx=0., ry=0., s=1.): o.location = (x,y,z); o.rotation_euler = (rx,ry,rz); o.scale = (s,)*3
def kaldir(u, a, d): return math.sin(PI*cl((u-a)/d))          # kalk ve yerine in
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]
    for A in AS: A[0].scale = (1,)*3; A[3].location = (0,0,0); [setattr(o, 'scale', (1,)*3) for o in A[3].children]
    if ad == 'sorun':
        isik(2300, 1000, 900, .5); goster(MAS, *MSO, AN[0]); z1 = kaldir(u, .7, .95); z2 = kaldir(u, 1.55, .95); z3 = ys((u-2.45)/.5); tt = .05*math.sin(u*30)*(.2 < u < .6)
        koy(FIN, -3.1, 3.7, 0, .4); koy(TEL, 3.3, 3.3, 0, -.35); koy(FIS, -3.4, -1.0, .03, .45); koy(GOZ, -2.6, -3.7, 0, .5); koy(PARA, 3.4, -.7, 0, .3); koy(KAL, .7, -4.3, 0, .35)
        koy(ZARF, -1.2, 1.7, .05+1.9*z1, .25+.2*z1, .55*z1, .2*z1); koy(KITAP, 2.6, -2.9, 1.7*z2, -.3-.25*z2, .5*z2, -.25*z2); koy(SAPKA, .15, -.35+3.5*z3, 7.5*z3+.03, tt, .06-.5*z3, tt)
        q = cl((u-2.85)/.4); zp = 1.1*math.sin(PI*q)*(q < 1); k2 = ys((u-3.75)/.45); gorunur(AN[0], u > 2.55); as_an(0, (-.75+.2*k2,.35+.4*k2,.16+zp+7*k2), 0, -PI/2+.9*k2, 1.15, -.75+2.5*k2)
        AN[0].rotation_euler = Euler((-PI/2+.9*k2,0,-.75+.15*math.sin(PI*q)+2.5*k2)); 
    elif ad == 'cozum':
        isik(2300, 1100, 700, .5); goster(EV, AS[0][0], *AN); gorunur(KP, False); s = geri((u-.05)/.55) if u < .6 else 1; as_yer(AS[0], (0,-.02,.4), 0, max(.02, s))
        for k in range(4):
            a = .75+.55*k; q = cl((u-a)/.55); h = ank(k, 0, -.02, .4); e = ys(q); b0 = Vector((-5.5+1.2*k,-7,-7.5)); yer = b0.lerp(h, e)+Vector((0,-1.4*math.sin(PI*q),2.6*math.sin(PI*q))); dt = max(0, u-a-.55); sal = .5*math.exp(-dt*1.9)*math.cos(dt*8.5)*(q >= 1)
            as_an(k, yer, sal if q >= 1 else .5+(1-e)*5, (1-e)*.8, 1.05); gorunur(AN[k], u > a)
    elif ad == 'isim':
        isik(2300, 1100, 700, .5); q1 = cl((u-1.35)/.6); q2 = cl((u-2.85)/.6); v = 2 if q2 > .5 else 1 if q1 > .5 else 0; q = q2 if u > 2.6 else q1; r = PI*ys(q); r = r if r < PI/2 else r-PI; goster(EV, AS[v][0]); gorunur(KON, False); gorunur(KP, False); as_yer(AS[v], (0,-4,.4+.12*math.sin(u*2.2)), r+.10*math.sin(u*1.3), 1)
    elif ad == 'baski':
        isik(2000, 1300, 900, .5); goster(EV, MAS, YAZ, AS[0][0]); gorunur(KON, False); gorunur(KP, False); EV_Y = 9; EV.location = (0,EV_Y,0); p = cl(.04+u/3.3); ty = 1.1*math.sin(u*4.4)*(p < 1); TAB.location.y = ty; sz = 1.18; A = AS[0]; A[0].location = (0,ty-.9,2.31); A[0].rotation_euler = (0,0,0); A[0].scale = (sz,)*3
        a, b, c_ = cl(p/.42), cl((p-.42)/.18), cl((p-.60)/.40); al, ca = A[1], A[2]; us = [o for o in A[3].children if o.name.startswith('a1_ust')][0]; al.scale.z = max(.03, a); gorunur(ca, p > .42); ca.scale.z = .56+.44*b; gorunur(us, p > .60); us.scale.z = (.34+.03)/1.06+(1-.35)*c_ if c_ < 1 else 1
        L_ = 2.31+sz*(TH*a if p < .42 else .34+.15*b if p < .6 else .49+.57*c_); KOP.location.z = L_+1.42+4.5*ys((u-3.35)/.6); YK.location.x = 3.2*math.sin(u*6.1)*(p < 1)
    else:
        isik(2300, 1100, 700, .5); goster(EV, AS[0][0], *AN); as_yer(AS[0], (0,-.02,.4))
        for k in range(4): dt = max(0, u-.1-.12*k); as_an(k, ank(k, 0, -.02, .4), .20*math.exp(-dt*.7)*math.sin(dt*6.5), 0, 1.05)
    if ad != 'baski': EV.location = (0,0,0)
    hx, hy, hz, H, az, el, f = ara(u, YOL[ad]); kamera((hx,hy,hz), H, az, el, f); bpy.context.view_layer.update()

import addon_utils; addon_utils.enable('cycles')
sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = 12; c.use_adaptive_sampling = True; c.adaptive_threshold = .07
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transparent_max_bounces = 8
c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; sc.render.use_persistent_data = True; sc.view_settings.view_transform = 'Khronos PBR Neutral'
sc.render.resolution_x, sc.render.resolution_y = 720, 1280; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 96
sc.render.resolution_percentage = int(os.environ.get('RD_OLCEK', 100)); os.makedirs(OUT, exist_ok=True)
if __name__ == '__main__':
    for i in ([int(k) for k in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(N)):
        y = os.path.join(OUT, f'{i:05d}.jpg')
        if len(sys.argv) <= 3 and os.path.exists(y): continue
        durum(i); sc.render.filepath = y; bpy.ops.render.render(write_still=True)
