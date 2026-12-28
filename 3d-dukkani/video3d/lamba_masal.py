"""Masalsı yılbaşı lambaları (tasarım görseli): isik (ismi duvara yazan ev) | kitap (açılır kış masalı) | balon | ay (aya merdiven). 1 birim = 1 cm.
Kullanım: python lamba_masal.py <yazı tipi .ttf> <çıktı.png> <İsim> <tasarım>      RD_OLCEK, RD_ORNEK      Yardımcılar lamba_salon.py'den gelir.
"""
import os, sys
S3 = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lamba_salon.py')).read(); exec(S3[S3.index('YT, CIK'):S3.index("if TUR == 'halka'")])
from mathutils import geometry
import bmesh
daire = lambda cx, cz, a, b, n=72: [(cx+a*math.cos(t), cz+b*math.sin(t)) for t in [2*PI*k/n for k in range(n)]]
def konsol(k, a): kutu(ahsap('mese', k, a, (.03,.5,.5)), (150,62,3), (0,-9,-1.5), .25)
def duvar(c, y=20.5):
    m = mat('duvar', c, .92); nt = m.node_tree; nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .5; nz.inputs['Detail'].default_value = 9; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .3; bp.inputs['Distance'].default_value = .5; tc = nt.nodes.new('ShaderNodeTexCoord')
    nt.links.new(tc.outputs['Object'], nz.inputs[0]); nt.links.new(nz.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal']); kutu(m, (300,1,200), (0,y+.5,40), 0)
def yazi_egri(s, boy, yt=None):                                       # yazının dış hatları, çokgen listesi (delik açmak için)
    cu = bpy.data.curves.new('ye', 'FONT'); cu.body = s; cu.font = bpy.data.fonts.load(yt or YT, check_existing=True); cu.size = boy; cu.space_character = 1.08; cu.align_x = 'CENTER'; o = bpy.data.objects.new('ye', cu); COL.objects.link(o); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.convert(target='CURVE'); L = []
    for sp in bpy.context.object.data.splines:
        B = sp.bezier_points; P = []
        for i in range(len(B)): a, b = B[i], B[(i+1)%len(B)]; P += [(q.x, q.y) for q in geometry.interpolate_bezier(a.co, a.handle_right, b.handle_left, b.co, 7)[:-1]]
        L.append(P)
    bpy.data.objects.remove(bpy.context.object); return L
def yazi3(s, boy, m, yer, rot=(PI/2,0,0), der=.06, sar=None):
    cu = bpy.data.curves.new('y3', 'FONT'); cu.body = s; cu.font = bpy.data.fonts.load(YT, check_existing=True); cu.size = boy; cu.space_character = 1.08; cu.extrude = der; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.materials.append(m); o = bpy.data.objects.new('y3', cu); COL.objects.link(o)
    if not sar: o.location = yer; o.rotation_euler = rot; return o
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm, faces=bm.faces)
    for _ in range(4): bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > .3], cuts=1); bmesh.ops.triangulate(bm, faces=bm.faces)
    bm.to_mesh(me)
    for v in me.vertices: r = sar(v.co.y)+v.co.z; a = v.co.x/sar(0); v.co = (r*math.sin(a), -r*math.cos(a), v.co.y)
    o = bpy.data.objects.new('y3', me); COL.objects.link(o); o.location = yer; return o
def yld5(r, cx=0, cz=0, ic=.5, d=0, n=5): return [(cx+(r if k%2 == 0 else r*ic)*math.sin(k*PI/n+d), cz+(r if k%2 == 0 else r*ic)*math.cos(k*PI/n+d)) for k in range(2*n)]
def bulut(L, m):                                              # yumuşak bulut: birleşik küreler
    mb = bpy.data.metaballs.new('b'); mb.resolution = mb.render_resolution = .18; mb.threshold = .3; o = bpy.data.objects.new('b', mb); COL.objects.link(o); mb.materials.append(m)
    for x, y, z, r in L: e = mb.elements.new(); e.co = (x,y,z); e.radius = r*1.45
def cam3(m, x, y, z, s, kat=3, km=None):                      # yuvarlak katlı küçük çam
    for k in range(kat): bpy.ops.mesh.primitive_cone_add(radius1=(1.0-.24*k)*s, radius2=.05*s, depth=1.5*s, location=(x,y,z+(1.0+.72*k)*s), vertices=40); o = bpy.context.object; o.data.materials.append(m if k < kat-1 or not km else km); bpy.ops.object.shade_smooth()
    silindir(CEV, .16*s, .5*s, (x,y,z+.2*s))
def hediye(x, y, z, b, c, k, r=0): kutu(mat('h'+c, c, .6), (b,b,b*.8), (x,y,z+b*.4), .05, rot=(0,0,r)); kutu(mat('hk'+k, k, .4), (b*.2,b*1.03,b*.83), (x,y,z+b*.4), .02, rot=(0,0,r)); kutu(mat('hk'+k, k, .4), (b*1.03,b*.2,b*.83), (x,y,z+b*.4), .02, rot=(0,0,r))
KRML, YSL, TER, LAC = mat('k2', '#F4ECDD', .7), mat('ysl', '#3F5B4B', .65), mat('ter', '#C4623E', .6), mat('lac', '#2C3E5C', .6)
poz = .35; ACI = ((-6,-66,15), (0,0,10.2), 90)
if TUR == 'isik':                                            # arka duvarı şablon olan ev: içindeki tek LED, ismi ve karı duvara yansıtır
    konsol('#5B3E2B', '#7E5B41'); duvar('#8E9A96', 15.5); random.seed(21); W_, D, H_, T_ = 4.4, 6.0, 5.6, 4.6; z = 1.2; L_ = Vector((0,.4,4.3)); yp = D/2; olc = (15.5-L_.y)/(yp-L_.y); oval(12, 9, z, bev=.15, r=1.2)
    pl = lambda X, Z: (L_.x+(X-L_.x)/olc, L_.z+(Z-L_.z)/olc)                       # duvardaki noktadan şablondaki noktaya
    ad = yazi_egri(AD, 12.0, os.path.join(DOK, 'outfit800.ttf')); gx = max(x for P in ad for x, y in P)-min(x for P in ad for x, y in P); s = min(1, 27/gx); D_ = [[pl(x*s, 21.5+y*s) for x, y in P] for P in ad]; dolu = [(0,25.5,max(9,gx*s/2+1.5),6.5)]; kn = []
    ic_ = lambda X, Z: (lambda p: abs(p[0]) < W_-.55 and p[1] > z+.5 and p[1] < z+H_+T_*(1-abs(p[0])/W_)-.75)(pl(X, Z))
    for _ in range(5000):
        r = random.choice((.45,.6,.8,1.3,1.9)) if len(kn) < 90 else .4; X, Z = random.uniform(-26,26), random.uniform(9,33)
        if not ic_(X, Z) or any(abs(X-a) < b+r+.4 and abs(Z-c) < d+r+.3 for a, c, b, d in dolu) or any((X-a)**2+(Z-c)**2 < (r+q+1.0)**2 for a, c, q in kn) or len(kn) > 120: continue
        kn.append((X,Z,r)); D_.append([pl(a, c) for a, c in (yld5(r*1.15, X, Z, .42, random.random(), 6) if r > 1 else daire(X, Z, r*.6, r*.6, 16))])
    B = lambda e=0: [(-W_+e,z-.05),(W_-e,z-.05),(W_-e,z+H_),(0,z+H_+T_-e),(-W_+e,z+H_)]; dik = lambda x0, x1, z0, z1: [(x0,z0),(x1,z0),(x1,z1),(x0,z1)]; EV = mat('ev', '#EFE6D6', .6, eks='Z', lh=.08)
    kap = [(-.85,z),(.85,z),(.85,z+2.3)]+[(.85*math.cos(t), z+2.3+.85*math.sin(t)) for t in [PI*k/20 for k in range(1,20)]]+[(-.85,z+2.3)]; dl = [kap]+[dik(a*2.6-.75,a*2.6+.75,z+2.1,z+4.0) for a in (-1,1)]+[daire(0, z+6.7, .95, .95, 40)]
    egri('on', EV, [B()]+dl, .5, -D/2, .04); egri('sablon', EV, [B()]+D_, .03, yp, .002); [kutu(EV, (.5,D,H_), (a*(W_-.25),0,z+H_/2), .04) for a in (-1,1)]; egri('ic', mat('icm', '#FFE9C4', .6, '#FFBE66', 1.5), [B(.55)], .1, -D/2+.55, .01)
    egri('cati', TER, [[(-W_-.8,z+H_-.95),(-W_-.8,z+H_-.35),(0,z+H_+T_+.75),(W_+.8,z+H_-.35),(W_+.8,z+H_-.95),(0,z+H_+T_)]], D+.9, 0, .1); kutu(TER, (1.1,1.1,2.4), (2.4,-.4,z+H_+3.2), .06)
    for a in (-1,1): cizgi(CEV, [(a*2.6,-D/2-.1,z+2.1),(a*2.6,-D/2-.1,z+4.0)], .07); cizgi(CEV, [(a*2.6-.75,-D/2-.1,z+3.05),(a*2.6+.75,-D/2-.1,z+3.05)], .07)
    cam3(YSL, -5.1, -2.8, z, 1.15); cam3(YSL, 5.0, -2.9, z, .85); isik(tuple(L_), 42000, '#FFC98A', .025); isik((-40,-40,30), 5000, '#A9BCE0', 24, 'AREA', (0,0,8)); isik((30,-40,24), 3000, '#FFD2A0', 18, 'AREA', (0,0,6)); GOK = ('#7F93BC', .06); ACI = ((-7,-70,17), (0,0,15.5), 74); poz = .3
    for x, zz, w_, c in ((17.5,.8,10,'#A5563A'),(17.0,2.3,9,'#E4D8C2')): kutu(mat('kt'+c, c, .75), (w_,8,1.4), (x,4,zz), .1, rot=(0,0,.06))
elif TUR == 'kitap':                                         # sayfalarından kış köyü yükselen açık kitap
    konsol('#6B4A33', '#8F6A4C'); duvar('#4E6157'); D = 15.0; f = lambda x: 1.0+1.75*(1-math.exp(-abs(x)*1.1))-.0105*x*x
    egri('kapak', TER, [[(-13.4,0),(13.4,0),(13.4,.42),(.9,.42),(.6,.7),(-.6,.7),(-.9,.42),(-13.4,.42)]], D+1.1, 0, .08); X_ = [12.4*k/60 for k in range(61)]; SY = mat('sayfa', '#F6EEDD', .75, eks='Z', lh=.13)
    for a in (-1,1): egri('sayfa', SY, [[(a*x, f(x)) for x in X_]+[(a*(12.4+.35),.45),(a*.12,.45)]], D, 0, .03)
    K1, K2, K3 = isikli('k1', 2, 14, '#E9A050', .55), isikli('k2', 2, 10, '#E9A050', .5), mat('k3', '#F6EEDD', .7, '#FFC57C', .10)
    cizgi(PIR, [(4,5.6,3),(4,5.6,12.2)], .09); egri('ay', isikli('aym', 10, 9, '#FFC777', 1.0), [daire(4.0, 14.6, 2.7, 2.7, 80)], .3, 5.6, .05)
    dag = lambda P, y, m: egri('dag', m, [[(P[0][0],1.4)]+P+[(P[-1][0],1.4)]], .3, y, .03); dag([(-10.5,4.5),(-8.6,8.2),(-7.2,6.9),(-3.8,14.2),(-1.6,10.2),(-.2,11.6),(2.6,7.6),(4.4,9.6),(7.6,5.8),(9.2,7.4),(10.8,4.2)], 4.6, K1); KR = mat('kr', '#FFFDF6', .7, '#FFE3B4', .5); egri('zr', KR, [[(-3.8,14.25),(-5.05,11.4),(-4.4,11.8),(-3.9,11.1),(-3.3,11.9),(-2.5,11.7)]], .36, 4.55, .03)
    tp = lambda a, b, c, d: [(x, a+b*math.sin(x*c+d)) for x in [-10.4+20.8*k/60 for k in range(61)]]; g2 = tp(4.6,.6,.5,.7); dag(g2, 2.4, K2)
    for x, s in ((-8.6,.95),(-7.0,.7),(-1.6,.8),(3.9,.72),(8.6,1.0),(7.2,.66)): egri('c', K2, [camp(x, 4.5+.6*math.sin(x*.5+.7), s)], .28, 2.3, .03)
    CK = mat('ck', '#4A3423', .7); PN = mat('pn', '#FFE9C4', .5, '#FFB84F', 3.0)
    def evcik(x, z, w, h, t, y, m, c):
        egri('e', m, [[(x-w,z),(x+w,z),(x+w,z+h),(x,z+h+t),(x-w,z+h)]], .7, y, .03); egri('ct', c, [[(x-w-.35,z+h-.42),(x-w-.35,z+h-.05),(x,z+h+t+.4),(x+w+.35,z+h-.05),(x+w+.35,z+h-.42),(x,z+h+t)]], 1.0, y, .04)
        for a in (-.45,.45): egri('p', PN, [[(x+a*w-.22,z+h*.45),(x+a*w+.22,z+h*.45),(x+a*w+.22,z+h*.45+.62),(x+a*w-.22,z+h*.45+.62)]], .08, y-.37, .01)
        egri('p', PN, [daire(x, z+h+t*.32, .2, .2, 20)], .08, y-.37, .01)
    evcik(-4.4, 4.2, 1.35, 2.3, 1.5, .9, TER, KR); evcik(1.1, 4.0, 1.2, 3.1, 1.6, .9, LAC, KR); evcik(5.9, 4.2, 1.3, 2.1, 1.4, .9, YSL, KR); egri('kule', KRML, [[(-1.9,4),(-.75,4),(-.75,7.6),(-1.32,10.2),(-1.9,7.6)]], .7, 1.2, .03); egri('saat', PN, [daire(-1.32, 7.0, .34, .34, 30)], .08, .82, .01)
    dag(tp(4.7,.35,.55,2.2), -.4, K3); [egri('c', YSL, [camp(x, z, s)], .3, -.75, .03) for x, z, s in ((-9.1,4.5,.95),(9.2,4.6,.85),(-7.7,4.3,.6))]; geyik(CEV, 3.4, 5.0, .17, -.75, .25)
    dag([(x, 4.55+.2*math.sin(x*.5+.3)) for x in [-9.6+19.2*k/60 for k in range(61)]], -3.0, K3); ek = ''
    son_ = [c for c in AD.lower().replace('i̇','i') if c in 'aeıioöuü'][-1]; ek = "'"+('n' if AD[-1].lower() in 'aeıioöuü' else '')+{'a':'ı','ı':'ı','e':'i','i':'i','o':'u','u':'u','ö':'ü','ü':'ü'}[son_]+'n'; yazi3(AD+ek+' Kış Masalı', 1.7, mat('yk', '#5A3522', .5), (0,-3.22,3.6))
    [isik((x,3.5,5), 90, '#FFB45E', .8) for x in (-6,0,6)]; [isik((x,.2,4.5), 40, '#FFB45E', .8) for x in (-6,0,6)]; isik((0,-2,5.2), 14, '#FFC27C', .8); isik((0,12,12), 900, '#FFB968', 3); isik((-44,-30,36), 14000, '#C9D3EA', 24, 'AREA', (0,0,8)); isik((32,-40,30), 4200, '#FFD9AE', 20, 'AREA', (0,0,6)); GOK = ('#93A0B8', .09); ACI = ((-8,-64,25), (.2,0,8.4), 78); poz = .65
    for a in range(16): t = 2*PI*a/16; kure(KRML, .28, (-15.5+1.2*math.cos(t), 9+1.2*math.sin(t), 4.6+.3*math.sin(a*5)))
    donel(mat('kupa', '#E4D8C2', .6), [(0,0),(1.9,.02),(2.1,.4),(2.15,4.3),(1.95,4.35),(1.9,3.7),(0,3.7)], (-15.5,9,0))
elif TUR == 'balon':                                         # yeni yıla uçan sıcak hava balonu
    konsol('#A98360', '#C7A27C'); duvar('#C9A48F'); zc = 17.3; R_ = 6.4; h = 1.5; oval(13, 9, h, bev=.15); BL = mat('bl', '#FBF6EC', .85, '#FFE2BC', .06); bulut([(-3.9,.3,2.5,1.5),(-2.2,-.6,2.9,1.9),(0,.2,3.2,2.2),(2.3,-.5,2.8,1.8),(4.0,.4,2.4,1.4),(.8,-1.8,2.3,1.5),(-1.2,1.4,2.6,1.7)], BL); silindir(PIR, .13, 5.0, (0,0,5.2))
    pr = []
    for k in range(91): t = PI*(.015+.80*k/90); r = R_*math.sin(t); z_ = R_*1.02*math.cos(t); a = max(0, (t/PI-.55)/.265); pr.append((r*(1-.10*a*a)+.02, z_-1.9*a*a))
    pr = pr[::-1]; zmin = pr[0][1]; n = 288; V = []; Y = []; bm_ = isikli('b1', zc+zmin, 15, '#F3A44C', .95); bt = mat('b2', '#D98154', .5, '#E0662A', .55)
    for r, z_ in pr: V += [((r*(.955+.06*abs(math.cos(8*(2*PI*k/n)))))*math.cos(2*PI*k/n), (r*(.955+.06*abs(math.cos(8*(2*PI*k/n)))))*math.sin(2*PI*k/n), z_) for k in range(n)]
    for i in range(len(pr)-1): Y += [(i*n+k, i*n+(k+1)%n, (i+1)*n+(k+1)%n, (i+1)*n+k) for k in range(n)]
    me = bpy.data.meshes.new('bl'); me.from_pydata(V, [], Y); me.update(); me.materials.append(bm_); me.materials.append(bt)
    for i, p in enumerate(me.polygons): z_ = pr[i//n][1]; p.use_smooth = True; p.material_index = 1 if (z_ < -4.6 or z_ > 5.1) else 0
    o = bpy.data.objects.new('bl', me); COL.objects.link(o); o.location = (0,0,zc); yazi3(AD, 4.6, mat('ya', '#7A3B1F', .5), (0,0,zc+.2), sar=lambda y: math.sqrt(max(1, R_**2-(y+.2)**2))+.10, der=.10); silindir(TER, .7, .3, (0,0,zc+R_*1.02), bev=.1)
    zb = 6.3; rb = pr[0][0]; SP = mat('sepet', '#9A6A41', .8, eks='Z', lh=.42); donel(SP, [(0,0),(1.35,0),(1.6,2.1),(1.72,2.2),(1.6,2.35),(1.42,2.25),(1.3,1.5),(0,1.5)], (0,0,zb), 96, 24, .02); halka(CEV, 1.6, .13, (0,0,zb+2.25))
    for a in range(8): t = 2*PI*a/8+.2; cizgi(PIR, [(1.55*math.cos(t),1.55*math.sin(t),zb+2.2),(rb*math.cos(t),rb*math.sin(t),zc+zmin+.1)], .035)
    cam3(YSL, -.45, .1, zb+1.7, 1.0); hediye(.65, -.45, zb+2.0, .95, '#F4ECDD', '#C4623E', .4); [kure(mat('kt'+str(k), c, .8), .27, (1.62*math.cos(t), 1.62*math.sin(t), zb+.7), (.8,.8,1.5)) for k, (t, c) in enumerate(((-.5,'#D9CBB4'),(-2.6,'#D9CBB4')))]
    for x, y, s in ((-4.9,-1.8,.95),(4.9,-1.6,.8),(-3.6,-2.9,.6)): cam3(YSL, x, y, h, s)
    isik((0,0,zb+4.6), 60, '#FFB45E', .8); isik((0,12,16), 700, '#FFC78C', 3); isik((-44,-34,38), 15000, '#E3E2EA', 26, 'AREA', (0,0,12)); isik((32,-40,30), 5500, '#FFD9AE', 20, 'AREA', (0,0,10)); GOK = ('#C9B8AE', .12); ACI = ((-6,-74,15), (0,0,12.8), 86)
    bulut([(-19,16,33,2.0),(-16.5,16,33.6,2.6),(-14,16,33,1.9)], BL); bulut([(15,16,27,1.7),(17.2,16,27.7,2.3),(19.6,16,27,1.7)], BL)
else:                                                         # aya merdiven dayayıp yıldızı asan çocuk
    konsol('#4A3325', '#6A4A36'); duvar('#37475F'); h = 1.7; oval(17.5, 9.5, h, bev=.18); yazi3(AD, 1.9, ISM, (0,-4.98,.85)); R_ = 6.3; zc = h+7.0; xm = 1.6; BL = mat('bl', '#EFE8DC', .85, '#FFE2BC', .04); bulut([(-1.9,-.3,2.2,1.5),(.3,-1.3,2.3,1.7),(2.8,-1.5,2.2,1.6),(5.2,-.5,2.3,1.6),(6.6,.6,2.0,1.1),(3.2,1.6,2.3,1.7),(0,1.5,2.2,1.6)], BL)
    m = mat('ay', '#FFF3DF', .8); nt = m.node_tree; b = nt.nodes['Principled BSDF']; tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .24; nz.inputs['Detail'].default_value = 7; nz.inputs['Roughness'].default_value = .55; cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = .38; e[0].color = srgb('#C98B45'); e[1].position = .62; e[1].color = srgb('#FFE0A6'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = .5; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .35
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .3; mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 1.1; mr.inputs['To Max'].default_value = .35
    for x, y in ((tc.outputs['Object'], nz.inputs[0]), (tc.outputs['Object'], vo.inputs[0]), (nz.outputs[0], cr.inputs[0]), (cr.outputs[0], b.inputs['Emission Color']), (vo.outputs['Distance'], bp.inputs['Height']), (bp.outputs[0], b.inputs['Normal']), (lw.outputs['Facing'], mr.inputs['Value']), (mr.outputs[0], b.inputs['Emission Strength'])): nt.links.new(x, y)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=R_, location=(xm,.6,zc), segments=128, ring_count=64); bpy.context.object.data.materials.append(m); bpy.ops.object.shade_smooth()
    A, Bn = Vector((-6.9,-1.6,h)), Vector((-2.75,-1.1,h+11.6)); yn = (Bn-A).normalized()                       # merdiven
    for dy in (-.62,.62): cizgi(CEV, [tuple(A+Vector((0,dy,0))), tuple(Bn+yn*.9+Vector((0,dy,0)))], .16)
    for k in range(1,11): p = A+(Bn-A)*(k/10.4); cizgi(CEV, [tuple(p+Vector((0,-.62,0))), tuple(p+Vector((0,.62,0)))], .12)
    p = A+(Bn-A)*.62; TEN = mat('ten', '#E9B48E', .6); SAC = mat('sac', '#4A2E1E', .8); YG = Vector((.0,0,0)); g = p+Vector((-.35,0,1.35))               # çocuk: mont, bere, atkı
    donel(TER, [(0,-.1),(.95,0),(1.0,.25),(.78,1.3),(.52,2.1),(0,2.2)], tuple(g), 48); kure(TEN, .82, tuple(g+Vector((.1,-.14,2.75)))); kure(SAC, .82, tuple(g+Vector((-.16,.16,2.85))), (1,1,.95)); [kure(KOYU, .085, tuple(g+Vector((.1,-.14,2.75))+Vector((a,b_,.02)).normalized()*.81)) for a, b_ in ((-.02,-1),(.75,-.7))]; kure(mat('yn', '#DE8064', .7), .14, tuple(g+Vector((.1,-.14,2.52))+Vector((.12,-1,0)).normalized()*.74), (1,.4,.8)); kure(YSL, .88, tuple(g+Vector((0,0,3.08))), (1,1,.72)); halka(KRML, .78, .2, tuple(g+Vector((.02,0,3.05))), (0,.12,0)); kure(KRML, .3, tuple(g+Vector((-.1,0,3.85)))); halka(KRML, .5, .22, tuple(g+Vector((.02,0,2.1)))); kutu(KRML, (.3,.45,1.1), tuple(g+Vector((-.72,-.2,1.6))), .08, rot=(0,.35,0))
    for dy, q in ((-.3,.52),(.3,.62)): bb = A+(Bn-A)*(q-.04); cizgi(LAC, [tuple(g+Vector((.1,dy,.15))), tuple(bb+Vector((-.25,dy,.75))), tuple(bb+Vector((-.1,dy,.2)))], .27); kure(CEV, .33, tuple(bb+Vector((.05,dy,.16))), (1.3,.9,.7))
    yz = Vector((-1.0,-1.5,h+13.9)); ku = g+Vector((.35,-.45,1.75)); cizgi(TER, [tuple(ku), tuple((ku+yz)/2+Vector((-.25,0,-.1))), tuple(yz+Vector((-.75,0,-.65)))], .24); kure(TEN, .25, tuple(yz+Vector((-.68,0,-.55)))); cizgi(TER, [tuple(g+Vector((.35,.4,1.7))), tuple(A+(Bn-A)*.86+Vector((-.1,.5,0)))], .24)
    o = egri('ys', mat('ysm', '#FFE9B0', .4, '#FFB83E', 2.4), [yld5(1.25, ic=.5, d=.2)], .5, 0, .14); o.location = tuple(yz+Vector((.25,0,.1)))
    KD = mat('kedi', '#33291F', .7); kx = -4.0; ky = -2.6; donel(KD, [(0,0),(.75,.02),(.8,.4),(.55,1.2),(.36,1.6),(0,1.65)], (kx,ky,h), 40); kure(KD, .52, (kx+.08,ky,h+2.0)); [koni for koni in ()]                                          # aşağıda bekleyen kedi
    for a in (-.26,.26): bpy.ops.mesh.primitive_cone_add(radius1=.2, radius2=.02, depth=.45, location=(kx+a+.02,ky,h+2.5), vertices=20); bpy.context.object.data.materials.append(KD)
    cizgi(KD, [(kx+.6,ky+.1,h+.2),(kx+1.15,ky,h+.25),(kx+1.4,ky-.1,h+.65),(kx+1.3,ky-.1,h+1.1)], .13); halka(TER, .36, .09, (kx+.03,ky,h+1.58))
    isik((0,12,12), 1100, '#FFB968', 3); isik((-9,-9,h+13), 260, '#FFD09A', 2.0); isik((-6,-10,h+3), 90, '#FFD09A', 2.0); isik((-42,-34,36), 13000, '#B9C8EA', 24, 'AREA', (0,0,9)); isik((32,-40,28), 3600, '#FFD2A0', 20, 'AREA', (0,0,7)); GOK = ('#7F93BC', .08); ACI = ((-9,-66,14), (-.2,0,9.4), 96)
    random.seed(3); YD = mat('yd', '#F0D9A6', .4, '#F0C983', .5)
    for k, (x, z) in enumerate(((-15,25),(-9,29),(12,28),(17,21),(4,31),(-18,16),(14,14))): o = egri('dy', YD, [yld5(random.uniform(.45,.85), d=random.random())], .2, 0, .04); o.location = (x,20.2,z)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = srgb(GOK[0]); w.node_tree.nodes['Background'].inputs[1].default_value = GOK[1]
cam_ = bpy.data.cameras.new('c'); C = bpy.data.objects.new('c', cam_); COL.objects.link(C); sc.camera = C; yer, hed = ACI[0], ACI[1]; C.location = yer; C.rotation_euler = (Vector(hed)-Vector(yer)).to_track_quat('-Z','Y').to_euler(); cam_.lens = ACI[2]; cam_.sensor_width = 36; cam_.sensor_fit = 'HORIZONTAL'; cam_.dof.use_dof = True; cam_.dof.focus_distance = (Vector((0,-2,8))-Vector(yer)).length; cam_.dof.aperture_fstop = .5 if TUR == 'isik' else .12
sc.view_settings.exposure = poz; exec(S3[S3.index("sc.render.engine = 'CYCLES'"):].replace("sc.view_settings.exposure = .35; ", ""))
