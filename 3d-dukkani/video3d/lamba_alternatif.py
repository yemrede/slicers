"""Sade yılbaşı lambası alternatifleri (tasarım görseli): kardan | yildiz | sus | ev. Dekor ve yardımcılar lamba_sade.py'den gelir. 1 birim = 1 cm.
Kullanım: python lamba_alternatif.py <outfit800.ttf klasörü> <çıktı.png> <gece|gunduz> <İSİM> <kardan|yildiz|sus|ev>      RD_OLCEK, RD_ORNEK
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
else:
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
if G: isik((0,-8.0,7.5), 55, '#FFB765', 2.0); isik((0,7,7), 150, '#FFB05A', 2.0); [isik((x,-3,6), 60, '#FFB05A', 1.5) for x in (-8,8)]
exec(SRC[SRC.index('# ---------- ortam'):])
