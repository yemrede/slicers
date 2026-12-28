"""Sade yılbaşı lambası alternatifleri (tasarım görseli): kardan | yildiz | sus | ev; hem çocuk hem yetişkin için: geyik | hilal | sokak | orman. Dekor ve yardımcılar lamba_sade.py'den gelir. 1 birim = 1 cm.
Kullanım: python lamba_alternatif.py <outfit800.ttf klasörü> <çıktı.png> <gece|gunduz> <İSİM> <tasarım adı>      RD_OLCEK, RD_ORNEK
"""
import os, sys
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lamba_sade.py')).read(); TUR = sys.argv[5]; sys.argv = sys.argv[:5]
exec(SRC[SRC.index('import bpy'):SRC.index('# ---------- çam')])
def isikli(ad, z0, h, ust='#FFA83A', guc=1.05, dal=0):      # içten aydınlanan yüzey: aşağısı daha parlak, kenarı daha koyu
    m = mat(ad, '#FFF3DF', .45, eks='Z', lh=.1, yari=.3); nt = m.node_tree; b = nt.nodes['Principled BSDF']; ge = nt.nodes.new('ShaderNodeNewGeometry'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = z0; mr.inputs['From Max'].default_value = z0+h
    cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = srgb('#FFD27A'); e[1].color = srgb(ust); lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .35; ms = nt.nodes.new('ShaderNodeMapRange'); ms.inputs['To Min'].default_value = guc if G else .10; ms.inputs['To Max'].default_value = guc*.28 if G else .02
    for x, y in ((ge.outputs['Position'], sp.inputs[0]), (sp.outputs['Z'], mr.inputs['Value']), (mr.outputs[0], cr.inputs[0]), (cr.outputs[0], b.inputs['Emission Color']), (lw.outputs['Facing'], ms.inputs['Value']), (ms.outputs[0], b.inputs['Emission Strength'])): nt.links.new(x, y)
    return m
def taban(renk, w=12.6, d=9.6, h=3.4):
    kutu(mat('taban', renk, .5, eks='Z'), (w,d,h), (0,0,h/2), .55, 8); cu = bpy.data.curves.new('isim', 'FONT'); cu.body = ISIM; cu.font = bpy.data.fonts.load(os.path.join(DOK, 'outfit800.ttf')); cu.size = 2.8; cu.space_character = 1.12; cu.extrude = .16; cu.bevel_depth = .04; cu.bevel_resolution = 3; cu.align_x = 'CENTER'
    cu.materials.append(mat('isimk', '#FFF6E6', .5, '#FFD9A0', .42 if G else 0)); o = bpy.data.objects.new('isim', cu); COL.objects.link(o); o.rotation_euler = (PI/2,0,0); o.location = (0,-d/2-.1,.68); bpy.context.view_layer.update(); s = min(1, (w-1.8)/o.dimensions.x); o.scale = (s,s,1); return h
def cizgi(m, P, r):
    cu = bpy.data.curves.new('cz', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 5; cu.use_fill_caps = True; s = cu.splines.new('POLY'); s.points.add(len(P)-1)
    for p, q in zip(s.points, P): p.co = (*q, 1)
    cu.materials.append(m); o = bpy.data.objects.new('cz', cu); COL.objects.link(o); return o
def halka(m, R_, r, yer, rot=(0,0,0), olc=(1,1,1)): bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, location=yer, rotation=rot, major_segments=72, minor_segments=20); o = bpy.context.object; o.scale = olc; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
KOYU = mat('koyu', '#33291F', .5); TURUN = mat('turuncu', '#F26B2A', .45); ALTIN = mat('altin', '#E3B04B', .28); ALTIN.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .7
if TUR == 'kardan':
    z = taban('#C93A2B'); M = isikli('kr', z, 12, guc=1.0); kure(M, 4.5, (0,0,z+3.7), (1,1,.95)); kure(M, 3.05, (0,0,z+9.7))
    halka(TURUN, 2.55, .55, (0,0,z+7.35), olc=(1,1,1.0)); kutu(TURUN, (1.2,.5,3.0), (1.5,-3.75,z+6.15), .2, rot=(-.5,-.12,0))
    S = mat('sapka', '#1F5A45', .5, eks='Z'); silindir(S, 2.75, .4, (0,0,z+12.0), bev=.15); silindir(S, 1.85, 2.5, (0,0,z+13.3), bev=.2); silindir(mat('serit', '#F26B2A', .5), 1.9, .55, (0,0,z+12.5), bev=.05)
    for a in (-1,1): kure(KOYU, .3, (a*1.0,-2.78,z+10.35))
    bpy.ops.mesh.primitive_cone_add(radius1=.42, radius2=.06, depth=1.9, location=(0,-3.75,z+9.65), rotation=(PI/2,0,0), vertices=40); bpy.context.object.data.materials.append(TURUN); bpy.ops.object.shade_smooth()
    cizgi(KOYU, [(1.05*math.sin(t), -math.sqrt(3.05**2-(1.05*math.sin(t))**2-(.45+.55*math.cos(t))**2)-.02, z+9.25-.55*math.cos(t)) for t in [-1.1+2.2*k/20 for k in range(21)]], .1)
    for dz in (4.9, 3.2): kure(KOYU, .33, (0,-math.sqrt(4.5**2-((dz-3.7)/.95)**2)-.02,z+dz))
elif TUR == 'yildiz':
    z = taban('#27406E', d=8.2); R_ = 6.9; P0 = [((R_ if k%2 == 0 else R_*.53)*math.sin(k*PI/5), (R_ if k%2 == 0 else R_*.53)*math.cos(k*PI/5)) for k in range(10)]; P = []        # köşeleri yuvarlatılmış yıldız
    for k in range(10):
        a, b_, c_ = Vector(P0[k-1]), Vector(P0[k]), Vector(P0[(k+1)%10]); f = .36 if k%2 == 0 else .2; p, q = b_.lerp(a, f), b_.lerp(c_, f); P += [tuple((1-t)**2*p+2*t*(1-t)*b_+t*t*q) for t in [j/10 for j in range(11)]]
    zc = z-min(y for x, y in P)-.12; o = egri('yl', isikli('ym', z, 12, guc=.95), [P], 4.2, 0, .9); o.data.bevel_resolution = 10; o.location.z = zc
    y = -2.13
    for a in (-1,1): cizgi(KOYU, [(a*1.65+.72*math.cos(t), y, zc+.55-.5*math.sin(t)) for t in [PI*k/20 for k in range(21)]], .13)
    cizgi(KOYU, [(.62*math.cos(t), y, zc-.75-.45*math.sin(t)) for t in [PI*k/20 for k in range(21)]], .13); YN = mat('yanak', '#F58A5B', .6, '#F0703A', .5 if G else 0)
    for a in (-1,1): silindir(YN, .5, .14, (a*2.65,y+.02,zc-.55), (PI/2,0,0), .05)
elif TUR == 'sus':
    z = taban('#1F5A45', d=9.6); R_ = 5.7; zc = z+5.3; nz, na = 120, 288; V = []; Y = []
    for i in range(nz+1):
        t = PI*(.02+.96*i/nz); r = R_*math.sin(t)
        for k in range(na): a = 2*PI*k/na; q = r*(1+.05*math.sin(t)*abs(math.cos(8*a+2.6*t))); V.append((q*math.cos(a), q*math.sin(a), zc+R_*math.cos(t)))
    for i in range(nz):
        for k in range(na): Y.append(((i+1)*na+k, (i+1)*na+(k+1)%na, i*na+(k+1)%na, i*na+k))
    m = bpy.data.meshes.new('top'); m.from_pydata(V, [], Y); m.update(); [setattr(p, 'use_smooth', True) for p in m.polygons]; o = bpy.data.objects.new('top', m); COL.objects.link(o); m.materials.append(isikli('sm', z, 11.5, guc=1.0))
    halka(mat('yuva', '#1F5A45', .5), 2.9, .45, (0,0,z+.2)); silindir(ALTIN, 1.35, 1.5, (0,0,zc+R_+.45), bev=.15); halka(ALTIN, .95, .2, (0,0,zc+R_+2.0), (PI/2,0,0))
    for a in range(12): kure(ALTIN, .2, (1.36*math.cos(a*PI/6), 1.36*math.sin(a*PI/6), zc+R_-.15))
elif TUR == 'ev':
    z = taban('#1F5A45', d=9.6); W_, D, H_, T_ = 4.1, 6.2, 6.2, 4.3; DV = mat('duvar_', '#C93A2B', .5, eks='Z'); IC = isikli('ic', z, 11, '#FFC25A', 1.7)
    dik = lambda x0, x1, z0, z1: [(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
    kap = [(-.95,z),(.95,z),(.95,z+2.7)]+[(.95*math.cos(t), z+2.7+.95*math.sin(t)) for t in [PI*k/20 for k in range(1,20)]]+[(-.95,z+2.7)]
    dl = [dik(a*2.55-.8,a*2.55+.8,z+2.2,z+4.2) for a in (-1,1)]+[[(1.05*math.cos(t), z+7.0+1.05*math.sin(t)) for t in [2*PI*k/48 for k in range(48)]]]
    B = lambda e=0: [(-W_+e,z-.05),(W_-e,z-.05),(W_-e,z+H_),(0,z+H_+T_-e),(-W_+e,z+H_)]
    egri('on', DV, [B()]+[kap]+dl, .6, -D/2, .05); egri('arka', DV, [B()], .6, D/2, .05); [kutu(DV, (.6,D,H_), (a*(W_-.3),0,z+H_/2), .05) for a in (-1,1)]; egri('ic', IC, [B(.55)], D-.9, .1, .02)
    for a in (-1,1): cizgi(KATB, [(a*2.55,-D/2-.12,z+2.2),(a*2.55,-D/2-.12,z+4.2)], .1); cizgi(KATB, [(a*2.55-.8,-D/2-.12,z+3.2),(a*2.55+.8,-D/2-.12,z+3.2)], .1); kutu(KAR, (2.1,.7,.4), (a*2.55,-D/2-.4,z+2.05), .15)
    cizgi(KATB, [(0,-D/2-.12,z+5.95),(0,-D/2-.12,z+8.05)], .1); cizgi(KATB, [(-1.05,-D/2-.12,z+7.0),(1.05,-D/2-.12,z+7.0)], .1)
    uz = 5.6; k_ = math.atan2(T_, W_); egri('cati', KAR, [[(-W_-1.0,z+H_-1.05),(-W_-1.0,z+H_-.15),(0,z+H_+T_+1.1),(W_+1.0,z+H_-.15),(W_+1.0,z+H_-1.05),(0,z+H_+T_)]], D+1.8, 0, .3)
    kutu(DV, (1.2,1.2,2.6), (2.2,1.0,z+H_+3.6), .08); kutu(KAR, (1.5,1.5,.5), (2.2,1.0,z+H_+5.0), .2)
daire = lambda cx, cz, a, b, n=72, d=0.: [(cx+a*math.cos(t)*math.cos(d)-b*math.sin(t)*math.sin(d), cz+a*math.cos(t)*math.sin(d)+b*math.sin(t)*math.cos(d)) for t in [2*PI*k/n for k in range(n)]]
def camp(x, z0, s): P = [(0,3.9),(.8,2.6),(.42,2.6),(1.2,1.4),(.65,1.4),(1.6,.1),(.2,.1),(.2,-.8)]; P = P+[(-a, c) for a, c in P[:0:-1]]; return [(x+a*s, z0+c*s) for a, c in P]
if TUR == 'geyik':
    z = taban('#1F5A45', d=8.6); zc = z+6.0; o = egri('ay', isikli('ay', z, 12, guc=1.0), [daire(0, zc, 6.3, 6.3, 160)], 2.2, 1.2, .35); o.data.bevel_resolution = 6
    A_ = isikli('kr', z, 12, '#FFC46A', 1.35)
    for x, h, r_ in ((-3.2,9.6,.85),(-1.4,10.6,.45),(4.3,7.7,.6),(-4.6,7.3,.45)): egri('krt', A_, [daire(x, z+h, r_, r_)], .16, .1, .03)
    K = mat('geyik', '#5B3320', .5, eks='Z'); Y_ = -.75; k_ = .62; X = lambda P: [(-.35+a*k_, z+.55+c*k_) for a, c in P]
    govde = [(-3.0,5.6),(-3.35,6.5),(-2.7,7.2),(-1.2,7.35),(.6,7.2),(1.7,7.7),(2.25,9.2),(2.6,10.5),(3.2,11.2),(4.1,11.2),(5.3,10.45),(5.45,9.95),(5.0,9.7),(3.9,9.75),(3.55,9.0),(3.3,7.4),(2.75,5.8),(2.0,5.0),(.4,4.75),(-1.4,4.95)]
    def yumusak(P, n=2):
        for _ in range(n): P = [q for i in range(len(P)) for q in ((.75*P[i][0]+.25*P[(i+1)%len(P)][0], .75*P[i][1]+.25*P[(i+1)%len(P)][1]), (.25*P[i][0]+.75*P[(i+1)%len(P)][0], .25*P[i][1]+.75*P[(i+1)%len(P)][1]))]
        return P
    egri('g', K, [X(yumusak(govde))], .9, Y_, .12)
    for a, b_, y in ((-2.75,-3.05,.0),(-1.75,-1.6,.12),(1.55,1.45,.12),(2.45,2.7,.0)): egri('b', K, [X([(a-.5,6.0),(a+.55,5.6),(b_+.27,2.6),(b_+.3,-.6),(b_-.25,-.6),(b_-.22,2.6)])], .5, Y_+y, .08)
    egri('kl', K, [X(yumusak([(3.0,10.9),(1.7,11.5),(1.5,11.2),(2.8,10.3)]))], .4, Y_, .08); egri('ky', K, [X(yumusak([(-3.0,6.9),(-3.9,6.6),(-3.9,5.9),(-3.1,6.1)]))], .5, Y_, .08)
    for dal, r_ in (([(3.3,11.0),(3.0,12.3),(2.2,13.4),(1.9,14.8),(2.3,15.8)], .17),([(2.75,12.7),(3.4,13.4),(3.6,14.4)], .14),([(1.98,14.2),(1.0,14.9),(.8,15.6)], .13),([(3.6,11.0),(4.3,12.1),(4.5,13.3),(5.2,14.3),(5.3,15.2)], .17),([(4.42,12.9),(4.0,13.7),(4.2,14.6)], .13)): cizgi(K, [(a, Y_-.05, c) for a, c in X(dal)], r_)
    kure(TURUN, .27, (-.35+5.45*k_, Y_, z+.55+10.2*k_))
    kutu(KAR, (11.4,3.4,.7), (0,-.2,z+.12), .3); CM = mat('cm', '#1F5A45', .5, eks='Z'); egri('c1', CM, [camp(4.7, z+.6, 1.15)], .6, -1.0, .06); egri('c2', CM, [camp(-4.7, z+.6, .85)], .6, -1.0, .06)
elif TUR == 'hilal':
    z = taban('#27406E', d=8.2); R_ = 6.0; zc = z+5.7; d_, r2 = 2.75, 4.75; al = .55; xk = (R_**2-r2**2+d_**2)/(2*d_); t1 = math.acos(xk/R_); t2 = math.acos((xk-d_)/r2)     # iki dairenin farkı: hilal
    P = [(R_*math.cos(t), R_*math.sin(t)) for t in [t1+(2*PI-2*t1)*k/120 for k in range(121)]]+[(d_+r2*math.cos(t), r2*math.sin(t)) for t in [-t2-(2*PI-2*t2)*k/110 for k in range(1,110)]]; P = [(a*math.cos(al)-b_*math.sin(al), a*math.sin(al)+b_*math.cos(al)) for a, b_ in P]
    o = egri('hl', isikli('hm', z, 12, guc=1.0), [P], 2.6, 0, .32); o.location.z = zc; o.data.bevel_resolution = 6
    u = Vector((R_*math.cos(t1+al), R_*math.sin(t1+al))); SP = mat('spk', '#C93A2B', .5, eks='Z'); n_ = Vector((math.cos(t1+al+.25), math.sin(t1+al+.25))); q0 = Vector((u.x, 0, zc+u.y))
    def koni_(m, a, b_, r1, r2_): v = b_-a; bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2_, depth=v.length, location=(a+b_)/2, rotation=v.to_track_quat('Z','Y').to_euler(), vertices=56); bpy.context.object.data.materials.append(m); bpy.ops.object.shade_smooth()
    sa = math.radians(113); yon = Vector((math.cos(sa),0,math.sin(sa))); a0 = Vector((0,0,zc))+yon*(R_-.05); a1 = a0+yon*2.5; koni_(SP, a0, a1, 1.7, .62); kure(SP, .64, a1); a2 = a1+Vector((-1.45,0,-.35)); koni_(SP, a1, a2, .62, .22); kure(KAR, .52, a2); halka(KAR, 1.6, .42, a0, yon.to_track_quat('Z','Y').to_euler())
    sx, sz = u.x-.1, zc+.9; o = egri('ys', YLD, [[((1.35 if k%2 == 0 else .68)*math.sin(k*PI/5), (1.35 if k%2 == 0 else .68)*math.cos(k*PI/5)) for k in range(10)]], .6, 0, .15); o.location = (sx,0,sz); cizgi(ALTIN, [(sx,0,sz+1.3),(sx,0,zc+u.y-.4)], .06)
    kutu(KAR, (7.2,3.6,.8), (-.6,0,z+.1), .35)
elif TUR == 'sokak':
    z = taban('#1F5A45', w=16.4, d=8.6); IC = isikli('ic', z, 12, '#FFC25A', 1.6); D = 4.6; dik = lambda x0, x1, z0, z1: [(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
    for cx, w, h, t, renk, tur_ in ((-4.9,2.2,5.6,2.3,'#C93A2B',0),(0,2.45,7.6,2.8,'#F4EDDF',1),(4.95,2.2,6.3,2.0,'#2F6F8F',2)):
        M = mat('d'+renk, renk, .5, eks='Z'); B = lambda e: [(cx-w+e,z-.05),(cx+w-e,z-.05),(cx+w-e,z+h),(cx,z+h+t-e),(cx-w+e,z+h)]
        kp = cx+(-1.0 if tur_ == 0 else 0 if tur_ == 1 else 1.0); kap = [(kp-.6,z+.1),(kp+.6,z+.1),(kp+.6,z+1.9)]+[(kp+.6*math.cos(q), z+1.9+.6*math.sin(q)) for q in [PI*k/16 for k in range(1,16)]]+[(kp-.6,z+1.9)]
        dl = [kap]+[dik(cx+a-.5,cx+a+.5,zz,zz+1.3) for zz in ([3.4] if h < 6 else [3.5,5.5] if h > 7 else [3.9]) for zz in [z+zz] for a in (-1.05,1.05)]+([dik(cx+1.05-.5,cx+1.55,z+1.1,z+2.4)] if tur_ == 0 else [dik(cx-1.55,cx-.55,z+1.1,z+2.4)] if tur_ == 2 else [])+[daire(cx, z+h+.35, .55, .55, 40)]
        egri('on', M, [B(0)]+dl, .5, -D/2, .05); egri('ar', M, [B(0)], .5, D/2, .05); [kutu(M, (.5,D,h), (cx+a*(w-.25),0,z+h/2), .05) for a in (-1,1)]; egri('ic', IC, [B(.45)], D-.8, .1, .02)
        for q in dl[1:-1]: x0, z0 = q[0]; cizgi(KATB if tur_ != 1 else M, [(x0+.5,-D/2-.1,z0),(x0+.5,-D/2-.1,z0+1.3)], .07); kutu(KAR, (1.25,.45,.25), (x0+.5,-D/2-.3,z0-.08), .1)
        e = .5; egri('ct', KAR, [[(cx-w-e,z+h-e*t/w-.1),(cx-w-e,z+h-e*t/w+.5),(cx,z+h+t+.7),(cx+w+e,z+h-e*t/w+.5),(cx+w+e,z+h-e*t/w-.1),(cx,z+h+t)]], D+1.0, 0, .2)
    CM = mat('cm', '#2F7A5C', .5, eks='Z')
    for x, s in ((-2.45,.72),(2.5,.6)): egri('c', CM, [camp(x, z+.55, s)], .7, -3.1, .06)
elif TUR == 'orman':
    z = taban('#1F5A45', d=11.4, w=12.6); R_ = 5.2; zc = z+5.6; kure(isikli('or', z, 11, guc=1.0), R_, (0,0,zc)); CM = mat('cm', '#1F5A45', .5, eks='Z'); silindir(CM, 5.35, .9, (0,0,z+.35), bev=.2); silindir(KAR, 5.0, .5, (0,0,z+.85), bev=.2)
    n = 13; bo = [1.25,.8,1.05,.7,1.35,.85,1.0,.72,1.2,.78,1.1,.9,.75]
    for k in range(n):                                         # küreyi çevreleyen çam tacı: her çam teğet yönde duran ince levha
        a = -PI/2+2*PI*(k-.35)/n; o = egri('c', CM, [camp(0, .75, bo[k])], .45, 0, .05); o.rotation_euler = (PI/2,0,a+PI/2); o.location = (5.0*math.cos(a), 5.0*math.sin(a), z+.55)
    S = isikli('ks', z, 11, '#FFD890', 1.7); random.seed(8); kn = []
    while len(kn) < 26:
        a, b_ = random.uniform(-PI, 0), random.uniform(-.05, 1.2); v = Vector((math.cos(a)*math.cos(b_), math.sin(a)*math.cos(b_), math.sin(b_)))
        if all((v-w_).length > .24 for w_ in kn): kn.append(v); kure(S, random.uniform(.13,.26), v*(R_+.02)+Vector((0,0,zc)))
    silindir(ALTIN, .9, .6, (0,0,zc+R_+.1), bev=.12); o = egri('ys', YLD, [[((1.3 if k%2 == 0 else .65)*math.sin(k*PI/5), (1.3 if k%2 == 0 else .65)*math.cos(k*PI/5)) for k in range(10)]], .6, 0, .15); o.location = (0,0,zc+R_+1.55)
if G: isik((0,-8.0,7.5), 55, '#FFB765', 2.0); isik((0,7,7), 150, '#FFB05A', 2.0); [isik((x,-3,6), 60, '#FFB05A', 1.5) for x in (-8,8)]
exec(SRC[SRC.index('# ---------- ortam'):])
