"""Salon için yılbaşı lambaları (tasarım görseli): halka | uclu | fener | yildiz. Krem, ceviz ve pirinç tonları; isim tabana ince pirinç kakma. 1 birim = 1 cm.
Kullanım: python lamba_salon.py <yazı tipi .ttf> <çıktı.png> <İsim> <tasarım>      RD_OLCEK, RD_ORNEK      Yardımcılar lamba_sade.py ve lamba_alternatif.py'den gelir.
"""
import os, sys
YT, CIK, AD, TUR = sys.argv[1:5]; BU = os.path.dirname(os.path.abspath(__file__)); sys.argv = [sys.argv[0], os.path.dirname(YT), CIK, 'gece', AD]
S1 = open(os.path.join(BU, 'lamba_sade.py')).read(); S2 = open(os.path.join(BU, 'lamba_alternatif.py')).read()
exec(S1[S1.index('import bpy'):S1.index('# ---------- çam')]); exec(S2[S2.index('def isikli'):S2.index("if TUR == 'kardan'")])
KREM = mat('krem', '#EDE4D3', .62, eks='Z', lh=.08); PIR = mat('pirinc', '#C9A25E', .3); PIR.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .9
def ahsap(ad, k, a, olc=(.06,.9,.9)):
    m = mat(ad, k, .42); nt = m.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = olc; nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.2; nz.inputs['Detail'].default_value = 8; nz.inputs['Distortion'].default_value = .5; cr = nt.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].color = srgb(k); cr.color_ramp.elements[1].color = srgb(a); cr.color_ramp.elements[0].position = .32; cr.color_ramp.elements[1].position = .68
    for x, y in ((tc.outputs['Object'], mp.inputs[0]), (mp.outputs[0], nz.inputs[0]), (nz.outputs[0], cr.inputs[0]), (cr.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color'])): nt.links.new(x, y)
    return m
CEV = ahsap('ceviz', '#4A2E1E', '#75503A')
def oval(w, d, h, m=CEV, z0=0., bev=.18, r=None):                                    # köşeleri yuvarlak ince taban
    r = r or d/2-.01; P = [(sx*(w/2-r)+r*math.cos(t), sy*(d/2-r)+r*math.sin(t)) for sx, sy, a in ((1,1,0),(-1,1,PI/2),(-1,-1,PI),(1,-1,3*PI/2)) for t in [a+PI/2*k/20 for k in range(21)]]
    o = egri('tb', m, [P], h, 0, bev); o.rotation_euler = (0,0,0); o.location = (0,0,z0+h/2); return h
ISM = mat('ismr', '#F0D9A6', .4, '#F0C983', .22)
def isim(y, z, boy, m=ISM):
    cu = bpy.data.curves.new('isim', 'FONT'); cu.body = AD; cu.font = bpy.data.fonts.load(YT); cu.size = boy; cu.space_character = 1.12; cu.extrude = .05; cu.bevel_depth = .012; cu.align_x = 'CENTER'; cu.materials.append(m); o = bpy.data.objects.new('isim', cu); COL.objects.link(o); o.rotation_euler = (PI/2,0,0); o.location = (0,y-.03,z)
def donel(m, pr, yer=(0,0,0), n=96, oluk=0, der=0., bur=0.):                         # döndürme profili; oluk: dikey yiv sayısı, bur: burulma
    V = []; Y = []; H = max(z for r, z in pr)
    for r, z in pr:
        for k in range(n): a = 2*PI*k/n; q = r*(1+der*math.cos(oluk*a+bur*z/H)) if oluk else r; V.append((q*math.cos(a), q*math.sin(a), z))
    for i in range(len(pr)-1):
        for k in range(n): Y.append((i*n+k, i*n+(k+1)%n, (i+1)*n+(k+1)%n, (i+1)*n+k))
    me = bpy.data.meshes.new('d'); me.from_pydata(V, [], Y); me.update(); [setattr(p, 'use_smooth', True) for p in me.polygons]; o = bpy.data.objects.new('d', me); COL.objects.link(o); o.location = yer; me.materials.append(m); return o
def camp(x, z0, s, w=1.): P = [(0,4.6),(.62,3.1),(.34,3.1),(.95,1.75),(.52,1.75),(1.25,.3),(.13,.3),(.13,-.9)]; P = P+[(-a, c) for a, c in P[:0:-1]]; return [(x+a*s*w, z0+c*s) for a, c in P]
GVD = [(-3.0,5.6),(-3.35,6.5),(-2.7,7.2),(-1.2,7.35),(.6,7.2),(1.7,7.7),(2.25,9.2),(2.6,10.5),(3.2,11.2),(4.1,11.2),(5.3,10.45),(5.45,9.95),(5.0,9.7),(3.9,9.75),(3.55,9.0),(3.3,7.4),(2.75,5.8),(2.0,5.0),(.4,4.75),(-1.4,4.95)]
BYZ = (([(3.3,11.0),(3.0,12.3),(2.2,13.4),(1.9,14.8),(2.3,15.8)], .24),([(2.75,12.7),(3.4,13.4),(3.6,14.4)], .2),([(1.98,14.2),(1.0,14.9),(.8,15.6)], .18),([(3.6,11.0),(4.3,12.1),(4.5,13.3),(5.2,14.3),(5.3,15.2)], .24),([(4.42,12.9),(4.0,13.7),(4.2,14.6)], .18))
AYK = ((-2.75,-3.05),(-1.75,-1.6),(1.55,1.45),(2.45,2.7)); KLK = [(3.0,10.9),(1.7,11.5),(1.5,11.2),(2.8,10.3)]
def yum(P, n=2):
    for _ in range(n): P = [q for i in range(len(P)) for q in ((.75*P[i][0]+.25*P[(i+1)%len(P)][0], .75*P[i][1]+.25*P[(i+1)%len(P)][1]), (.25*P[i][0]+.75*P[(i+1)%len(P)][0], .25*P[i][1]+.75*P[(i+1)%len(P)][1]))]
    return P
bacak = lambda a, b: [(a-.5,6.0),(a+.55,5.6),(b+.27,2.6),(b+.3,-.6),(b-.25,-.6),(b-.22,2.6)]
def geyik(m, x, z, k, y, kal=.4):
    X = lambda P: [(x+a*k, z+c*k) for a, c in P]; egri('g', m, [X(yum(GVD))], kal, y, .05); egri('k', m, [X(yum(KLK))], kal*.6, y, .03)
    for j, (a, b) in enumerate(AYK): egri('b', m, [X(bacak(a, b))], kal*.6, y+(.05 if j in (1,2) else 0), .03)
    for d, r in BYZ: cizgi(m, [(a, y, c) for a, c in X(d)], r*k)
if TUR == 'halka':                                          # ışıklı halka içinde kış manzarası
    h = oval(13.5, 5.6, 2.1); isim(-2.98, .55, 1.7); R_ = 8.3; zc = h+R_-.45; o = egri('hal', KREM, [daire_ := [(R_*math.cos(t), zc+R_*math.sin(t)) for t in [2*PI*k/200 for k in range(200)]], [((R_-.75)*math.cos(t), zc+(R_-.75)*math.sin(t)) for t in [2*PI*k/200 for k in range(200)]]], 3.4, 0, .12)
    egri('led', mat('led', '#FFF1DA', .4, '#FFC476', 3.2), [[((R_-.74)*math.cos(t), zc+(R_-.74)*math.sin(t)) for t in [2*PI*k/200 for k in range(200)]], [((R_-.95)*math.cos(t), zc+(R_-.95)*math.sin(t)) for t in [2*PI*k/200 for k in range(200)]]], 1.5, 0, .02)
    def zemin(m, y, kal, f): r = R_-.9; X_ = [-r+2*r*k/160 for k in range(161)]; U = [(x, zc+f(x)) for x in X_ if x*x+f(x)**2 < r*r*.995]; a0 = math.atan2(U[-1][1]-zc, U[-1][0]); a1 = math.atan2(U[0][1]-zc, U[0][0]); a1 = a1-2*PI if a1 > 0 else a1; egri('z', m, [U+[(r*math.cos(t), zc+r*math.sin(t)) for t in [a0+(a1-a0)*k/60 for k in range(61)]]], kal, y, .04)
    T1, T2, T3 = mat('t1', '#D8CDB8', .7), mat('t2', '#A9AE97', .7), mat('t3', '#5E6B56', .65)
    zemin(T1, .85, .35, lambda x: -2.5+.9*math.sin(x*.42+.9)); zemin(T2, .25, .35, lambda x: -3.7+.6*math.sin(x*.5+3.0)); zemin(KREM, -.45, .5, lambda x: -4.8+.35*math.sin(x*.55+.4))
    for x, z, s in ((-4.3,-2.2,.62),(-3.0,-1.7,.5),(3.4,-3.1,.55),(4.9,-2.7,.7)): egri('c', T1, [camp(x, zc+z, s)], .3, .8, .03)
    for x, z, s in ((-5.4,-3.6,.85),(-2.3,-3.5,.62),(2.6,-3.6,.7)): egri('c', T2, [camp(x, zc+z, s)], .3, .2, .03)
    for x, z, s, y in ((-3.9,-4.5,1.25,-.45),(4.1,-4.6,1.5,-.45),(5.75,-4.2,.85,-.1)): egri('c', T3, [camp(x, zc+z, s)], .3, y, .03)
    geyik(CEV, -.2, zc-4.95, .43, -.5, .4); isik((0,-.6,zc+4.6), 45, '#FFC27C', 1.6)
elif TUR == 'uclu':                                         # üç heykelsi çam, ortak taban
    h = oval(17.5, 8.2, 2.0); isim(-4.28, .5, 1.7)
    def agac(m, x, y, H, r, n, der, bur): N = 90; donel(m, [((r*(1-i/N)**.86+.10)*(1-.10*math.exp(-i/3.)), H*i/N) for i in range(N+1)]+[(0,H+.05)], (x,y,h), 280, n, der, bur)
    agac(isikli('u1', h, 19, '#EE8F30', 1.0), -2.3, .9, 18.5, 3.5, 20, .055, 1.6); agac(isikli('u2', h, 13, '#EE8F30', 1.0), 3.3, .3, 12.8, 2.7, 18, .055, -1.4); agac(PIR, .95, -2.1, 7.6, 1.55, 16, .055, 1.2)
    isik((0,-5,6), 25, '#FFC27C', 2)
elif TUR == 'fener':                                        # litofan silindir: orman, ay ve geyik; kalın yer koyu görünür
    from PIL import Image, ImageDraw, ImageFilter
    R_, H_ = 4.7, 15.5; PX = 130; w, hh = int(2*PI*R_*PX), int(H_*PX); im = Image.new('L', (w,hh), 236); random.seed(5); kx = w/(2*PI*R_)
    ox = lambda x: x*PX+w/2; oz = lambda z: hh-z*PX
    d = ImageDraw.Draw(im); d.ellipse([ox(1.5)-1.75*PX, oz(11.6)-1.75*PX, ox(1.5)+1.75*PX, oz(11.6)+1.75*PX], fill=255)
    for ton, taban_, s0, s1, ad_, bl in ((192,5.2,.75,1.15,30,7),(142,3.7,.95,1.55,24,3),(84,2.0,1.2,2.0,16,1)):
        k_ = Image.new('L', (w,hh), 0); q = ImageDraw.Draw(k_); per = 2*PI*R_; f = lambda x: taban_+.45*math.sin(2*PI*2*x/per+ton)+.25*math.sin(2*PI*5*x/per+ton*2)
        q.polygon([(0,hh)]+[(i*w/300, oz(f(i*w/300/PX-w/2/PX))) for i in range(301)]+[(w,hh)], fill=255)
        for j in range(ad_):
            x = -per/2+per*(j+random.uniform(.15,.85))/ad_; s = random.uniform(s0, s1)
            if ton == 84 and abs(x+.1) < 2.3: continue
            if ton == 142 and abs(x-.6) < 1.7: s *= .5
            for dx in (0,per,-per): q.polygon([(ox(a+dx), oz(c)) for a, c in camp(x, f(x)+.1, s*.95, .95)], fill=255)
        im.paste(ton, (0,0), k_.filter(ImageFilter.GaussianBlur(bl)))
    k_ = Image.new('L', (w,hh), 0); q = ImageDraw.Draw(k_); X = lambda P: [(ox(-.3+a*.36), oz(2.35+c*.36)) for a, c in P]; q.polygon(X(yum(GVD,3)), fill=255); q.polygon(X(yum(KLK)), fill=255); [q.polygon(X(bacak(a,b)), fill=255) for a, b in AYK]; [q.line(X(dl), fill=255, width=int(r*.36*2*PX), joint='curve') for dl, r in BYZ]; im.paste(52, (0,0), k_.filter(ImageFilter.GaussianBlur(1)))
    yol = CIK+'.doku.png'; im.save(yol); img = bpy.data.images.load(yol); img.colorspace_settings.name = 'Non-Color'
    h = 2.4; N = 192; V = []; Y = []; UV = []
    for i in range(2): V += [(R_*math.sin(2*PI*k/N), -R_*math.cos(2*PI*k/N), h+i*H_) for k in range(N+1)]
    Y = [(k, k+1, N+1+k+1, N+1+k) for k in range(N)]; me = bpy.data.meshes.new('f'); me.from_pydata(V, [], Y); uv = me.uv_layers.new()
    for p in me.polygons:
        p.use_smooth = True
        for li in p.loop_indices: v = me.loops[li].vertex_index; uv.data[li].uv = (((v%(N+1))/N+.5), v//(N+1))
    m = mat('lit', '#F6EDDD', .55, eks='Z', lh=.08); nt = m.node_tree; b = nt.nodes['Principled BSDF']; tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img; cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = .15; e[0].color = srgb('#5A2E10'); e[1].color = srgb('#FFE2AC'); q = e.new(.55); q.color = srgb('#D98A3A'); q = e.new(.85); q.color = srgb('#FFC574')
    nt.links.new(tx.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs['Emission Color']); nt.links.new(cr.outputs[0], b.inputs['Base Color']); b.inputs['Emission Strength'].default_value = 1.15; o = bpy.data.objects.new('f', me); COL.objects.link(o); me.materials.append(m)
    silindir(CEV, 5.3, h, (0,0,h/2), bev=.2); silindir(PIR, 4.95, .16, (0,0,h+.05), bev=.03); halka(KREM, 4.62, .2, (0,0,h+H_)); isik((0,0,h+H_+1.0), 18, '#FFC27C', 1.5)
    cu = bpy.data.curves.new('isim', 'FONT'); cu.body = AD; cu.font = bpy.data.fonts.load(YT); cu.size = 1.8; cu.space_character = 1.12; cu.extrude = .05; cu.align_x = 'CENTER'; cu.materials.append(ISM); o = bpy.data.objects.new('isim', cu); COL.objects.link(o); o.rotation_euler = (PI/2,0,0); o.location = (0,-5.34,.62); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    for v in me.vertices: a = v.co.x/5.3; r = 5.3+v.co.z; v.co = (r*math.sin(a), -r*math.cos(a), v.co.y+.62)       # ismi silindire sar
    COL.objects.link(bpy.data.objects.new('isim', me))
elif TUR == 'yildiz':                                       # fasetli kış yıldızı, pirinç ayak
    import bmesh
    h = 2.0; kutu(CEV, (8.4,8.4,h), (0,0,h/2), .25); isim(-4.2, .5, 1.7); silindir(PIR, .2, 8.0, (0,0,h+4.0)); silindir(PIR, .75, .3, (0,0,h+.1), bev=.08); zc = h+11.3
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=2.9); bm.faces.ensure_lookup_table(); V = []; Y = []
    for f in list(bm.faces):
        c = f.calc_center_median().normalized(); n = len(V); V += [tuple(v.co) for v in f.verts]+[tuple(c*6.4)]; Y += [(n,n+1,n+3),(n+1,n+2,n+3),(n+2,n,n+3)]
    me = bpy.data.meshes.new('y'); me.from_pydata(V, [], Y); me.update(); o = bpy.data.objects.new('y', me); COL.objects.link(o); o.location = (0,0,zc); o.rotation_euler = (.31,.12,.25)
    m = mat('ym', '#F6EDDD', .55, yari=.2); nt = m.node_tree; b = nt.nodes['Principled BSDF']; tc = nt.nodes.new('ShaderNodeTexCoord'); vm = nt.nodes.new('ShaderNodeVectorMath'); vm.operation = 'LENGTH'; mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 2.3; mr.inputs['From Max'].default_value = 6.4; cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = srgb('#FFDC9E'); e[1].color = srgb('#7E4116'); q = e.new(.45); q.color = srgb('#E79C49')
    for x, y in ((tc.outputs['Object'], vm.inputs[0]), (vm.outputs['Value'], mr.inputs['Value']), (mr.outputs[0], cr.inputs[0]), (cr.outputs[0], b.inputs['Emission Color'])): nt.links.new(x, y)
    b.inputs['Emission Strength'].default_value = 1.0; me.materials.append(m); isik((0,-8,zc), 25, '#FFC27C', 2)
# ---------- salon: meşe konsol, sıvalı duvar, vazoda kuru dallar, kitaplar
MESE = ahsap('mese', '#8A6544', '#B08A63', (.03,.5,.5)); kutu(MESE, (150,34,3), (0,3,-1.5), .25); DUV = mat('duvar', '#CFC4B3', .92); nt = DUV.node_tree; nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .5; nz.inputs['Detail'].default_value = 9; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .35; bp.inputs['Distance'].default_value = .5; tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], nz.inputs[0]); nt.links.new(nz.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal']); kutu(DUV, (300,1,200), (0,20.5,40), 0)
SER = mat('seramik', '#E6DDCD', .75); vz = donel(SER, [(0,0),(2.6,.02),(3.1,.5),(3.9,3.0),(4.0,5.2),(3.1,8.2),(1.6,10.2),(1.35,11.6),(1.6,12.2),(1.35,12.2),(1.1,11.4),(1.3,9.5)], (15.5,9.5,0)); md = vz.modifiers.new('s', 'SUBSURF'); md.levels = md.render_levels = 2; random.seed(12); DAL = mat('dal', '#6E5440', .8); COT = mat('cot', '#F2EADC', .85)
for k in range(9):
    a = random.uniform(-1.0,1.0); b_ = random.uniform(-.5,.5); L = random.uniform(13,21); P = [(15.5+a*t*t*7+.3*math.sin(t*9+k), 9.5+b_*t*4, 11+L*t) for t in [j/14 for j in range(15)]]; cizgi(DAL, P, .09)
    for j in range(5,15): x, y, z = P[j]; s = random.choice((-1,1)); q = (x+s*random.uniform(.4,1.1), y+random.uniform(-.5,.5), z+random.uniform(.2,.8)); cizgi(DAL, [(x,y,z), q], .04); kure(COT, random.uniform(.26,.46), q)
for z, w_, c, r in ((.75,13,'#7C8571',.05),(2.1,11.5,'#D9CBB4',-.07)): kutu(mat('kt'+c, c, .75), (w_,9,1.3), (-16.5,8.0,z), .1, rot=(0,0,r)); kutu(mat('ky', '#F1EADC', .9), (w_-.3,8.8,1.0), (-16.4,7.85,z), .02, rot=(0,0,r))
silindir(mat('mumk', '#B9674A', .7), 1.9, 2.6, (-16.2,7.6,4.05), bev=.25)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#AAB4C8'); w.node_tree.nodes['Background'].inputs[1].default_value = .10
isik((-48,-26,36), 10500, '#D8DEEE', 26, 'AREA', (0,4,8)); isik((34,-40,30), 4200, '#FFD9AE', 22, 'AREA', (0,0,8)); isik((0,11,9), 900, '#FFB45E', 2.5)      # pencere, dolgu, lambanın duvara vuran ışığı
cam_ = bpy.data.cameras.new('c'); C = bpy.data.objects.new('c', cam_); COL.objects.link(C); sc.camera = C; yer, hed = (-6,-66,15), (0,0,10.2); C.location = yer; C.rotation_euler = (Vector(hed)-Vector(yer)).to_track_quat('-Z','Y').to_euler(); cam_.lens = 90; cam_.sensor_width = 36; cam_.sensor_fit = 'HORIZONTAL'; cam_.dof.use_dof = True; cam_.dof.focus_distance = 63.5; cam_.dof.aperture_fstop = .09
sc.render.engine = 'CYCLES'; c = sc.cycles; c.samples = int(os.environ.get('RD_ORNEK', 72)); c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.max_bounces = 8; c.sample_clamp_indirect = 3; c.caustics_reflective = c.caustics_refractive = False
sc.render.resolution_x, sc.render.resolution_y = 1080, 1350; sc.render.resolution_percentage = int(os.environ.get('RD_OLCEK', 100)); sc.view_settings.view_transform = 'AgX'; sc.view_settings.exposure = .35; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = CIK; bpy.ops.render.render(write_still=True)
