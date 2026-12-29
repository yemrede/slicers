"""Filmlerin ortak oyuncu kadrosu: karakterler (insan), canavar, robot, yazıcı, çevre yardımcıları. radyo.py/yilbasi.py kendi kopyalarını taşır."""
from ortak import *
SIYAH = mat('siyah', '#18181B', 0, .22, Coat_Weight=.6); BEYAZ = mat('beyaz', '#F7F4EC', 0, .4); PEMBE = mat('yanak', '#F59A8C', 0, .6); AGIZ = mat('agiz', '#A33A3A', 0, .6)
KROM = mat('krom', '#C9CCD2', 1, .24); KOYU = mat('koyu', '#26231F', .1, .5); TEN = mat('ten', '#F3BE98', 0, .55); TEN2 = mat('ten2', '#EBB792', 0, .6); TUR = mat('tur', '#F26B2A', 0, .3, Coat_Weight=.5)
ALTIN = mat('altin', '#C79A4B', .8, .35)
def tor(m, R, r, loc=(0,0,0), rot=(0,0,0), seg=48):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=seg, minor_segments=10, location=loc, rotation=rot); return son(m)
DIK = (math.pi/2, 0, 0)
def ahsap(ad, a, b, olc=(.12,1.6,1)):
    m = mat(ad, a, 0, .45); nt = m.node_tree; nn = nt.nodes.new; tc = nn('ShaderNodeTexCoord'); mp = nn('ShaderNodeMapping'); mp.inputs['Scale'].default_value = olc; no = nn('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.1; no.inputs['Detail'].default_value = 5
    cr = nn('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = srgb(a); cr.color_ramp.elements[0].position = .3; cr.color_ramp.elements[1].color = srgb(b); cr.color_ramp.elements[1].position = .72
    for x, y in ((tc.outputs['Object'], mp.inputs[0]), (mp.outputs[0], no.inputs['Vector']), (no.outputs[0], cr.inputs[0]), (cr.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color'])): nt.links.new(x, y)
    return m

# ---------- karakterler
def insan(ad, boy, kiyafet, kiyafet2, sac, tip, ten=TEN):
    """Yuvarlak hatlı oyuncak karakter; yüz ifadeleri ayrı nesneler: A['yuz'] sözlüğü döner."""
    A = bos(ad); G = mat(ad+'k', kiyafet, 0, .85); G2 = mat(ad+'k2', kiyafet2, 0, .8); S = mat(ad+'s', sac, 0, .6); g = []
    g.append(torna(G, [(0,.0),(1.45,0),(1.62,.25),(1.6,1.2),(1.42,2.6),(1.05,3.7),(.6,4.25),(0,4.35)]))
    if tip in ('dede', 'genc'):                    # hırka: ön açıklığı, gömlek, düğmeler
        g.append(kure(BEYAZ, .62, (0,-.62,3.72), (.8,.75,1.0), seg=24))
        g += [kure(ALTIN, .1, (0,-1.62+.12*q,1.0+.75*q), (1,.5,1), seg=12) for q in range(3)]
        g.append(torna(G2, [(1.63,.12),(1.67,.28),(1.64,.46)]))
    else:
        for z in ((.55, .95) if tip == 'nine' else (.95, 1.75)): g.append(torna(G2, [(1.655-(z-.55)*.05,z-.12),(1.69-(z-.55)*.05,z),(1.645-(z-.55)*.06,z+.12)]))
    for s in (-1, 1): g.append(kure(G2 if tip != 'dede' else KOYU, .5, (s*.65,-.75,.22), (1,1.5,.55), seg=24))
    birles(g, ad+'_g', A); B = bos(ad+'_bas', A, (0,0,5.35)); g = [kure(ten, 1.5, (0,0,0), (1,.95,.97), seg=56)]
    for s in (-1, 1): g += [kure(PEMBE, .26, (s*.86,-1.14,-.36), (1,.35,.7), (0,0,s*.62), seg=20), kure(ten, .3 if tip != 'dede' else .37, (s*1.48,0,-.05), (.55,1,1.1), seg=20)]
    g.append(kure(ten, .15 if tip != 'dede' else .25, (0,-1.47,-.14), (1,1,.9), seg=20))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.6, segments=56, ring_count=36); h = bpy.context.object; bm = bmesh.new(); bm.from_mesh(h.data)
    def sil(c):
        on = -c.y; ust = c.z
        if tip == 'dede': return ust > .62 or ust < -.85 or on > .25+.1*math.sin(ust*6)
        if tip in ('genc','kerem'): return ust < .15 + .62*max(0,on)/1.6 - .55*max(0,-on)/1.6 or (on > .5 and ust < .82+.12*math.sin(c.x*4))
        if on > .35: return ust < .78 + .16*abs(c.x) - (.95 if abs(c.x) > 1.12 else 0)
        return ust < (-.75 if tip in ('deniz','ada') else (-1.25 if tip == 'anne' else -.4))
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if sil(v.co)], context='VERTS'); bm.to_mesh(h.data); bm.free(); h.data.materials.append(S); h.data.shade_smooth(); md = h.modifiers.new('s', 'SOLIDIFY'); md.thickness = .16; md.offset = 1; bpy.ops.object.modifier_apply(modifier='s'); g.append(h)
    if tip == 'deniz': g += [tor(TUR, .3, .12, (0,1.45,.75), (1.0,0,0)), kure(S, .62, (0,2.1,.35), (.8,.85,1.35), (.5,0,0), seg=28)]
    if tip == 'ada':
        for s in (-1, 1): g += [kure(S, .72, (s*1.35,.1,1.28), seg=32), tor(TUR, .34, .13, (s*1.12,.08,.98), (0,s*.8,0))]
    if tip == 'anne': g += [kure(S, .85, (0,.75,1.65), seg=32), kure(S, .62, (-1.3,.35,-1.2), (.7,.9,1.5), seg=24), kure(S, .62, (1.3,.35,-1.2), (.7,.9,1.5), seg=24)]
    if tip == 'nine': g += [kure(S, .8, (0,1.1,1.25), seg=32), kure(TUR, .26, (1.18,-.62,1.18), (1,1,1), seg=16)]
    if tip == 'dede':
        for s in (-1, 1):
            g += [kure(S, .3, (s*.3,-1.45,-.4), (1.35,.6,.62), (0,s*.32,0), seg=20), kure(S, .3, (s*.72,-1.34,-.52), (.8,.5,.45), (0,s*.6,0), seg=16)]
            g += [boru(S, [(s*.3,-1.42,.62),(s*.55,-1.38,.7),(s*.8,-1.24,.6)], .085), tor(ALTIN, .37, .035, (s*.52,-1.52,.06), (math.pi/2,0,s*.16), 32), boru(ALTIN, [(s*.88,-1.44,.1),(s*1.32,-.8,.12),(s*1.5,-.1,.1)], .03)]
        g.append(boru(ALTIN, [(-.16,-1.58,.1),(0,-1.61,.14),(.16,-1.58,.1)], .03))
    birles(g, ad+'_b', B); Y = {}
    Y['acik'] = birles([kure(SIYAH, .165, (s*.52,-1.37,.05), (1,.5,1.25), seg=20) for s in (-1, 1)] + [kure(BEYAZ, .055, (s*.52+.05,-1.46,.14), seg=10) for s in (-1, 1)], ad+'_acik', B)
    Y['kapali'] = birles([boru(SIYAH, [(s*.52-.2+.05*i, -1.4-.03*math.sin(math.pi*i/8), .06-.11*math.sin(math.pi*i/8)) for i in range(9)], .035) for s in (-1, 1)], ad+'_kapali', B)
    Y['mutlu'] = birles([boru(SIYAH, [(s*.52-.21+.0525*i, -1.4-.03*math.sin(math.pi*i/8), -.03+.17*math.sin(math.pi*i/8)) for i in range(9)], .042) for s in (-1, 1)], ad+'_mutlu', B)
    zz = -.74 if tip == 'dede' else -.52; d = .02 if tip != 'dede' else .12
    Y['gul'] = birles([boru(AGIZ, [(-.42+i*.07, -1.32-.09*(1-((i-6)/6)**2)+d, zz-.22*(1-((i-6)/6)**2)) for i in range(13)], .055)], ad+'_gul', B)
    Y['uz'] = birles([boru(AGIZ, [(-.24+i*.04, -1.36-.05*(1-((i-6)/6)**2)+d, zz-.14+.1*(1-((i-6)/6)**2)) for i in range(13)], .05)], ad+'_uz', B)
    Y['saskin'] = birles([kure(SIYAH, .235, (s*.52,-1.33,.07), (1,.5,1.22), seg=24) for s in (-1, 1)] + [kure(BEYAZ, .085, (s*.52+.07,-1.45,.2), seg=12) for s in (-1, 1)] + [kure(BEYAZ, .04, (s*.52-.08,-1.45,-.04), seg=10) for s in (-1, 1)], ad+'_saskin', B)
    Y['o'] = kure(AGIZ, .13, (0,-1.36,-.62), (1,.5,1.15), seg=20); Y['o'].parent = B
    Y['konus'] = kure(AGIZ, .3, (0,-1.24,-.6), (1,.5,.68), seg=24); Y['konus'].parent = B
    KSM = mat(ad+'kas', sac, 0, .6); Y['kas_uz'] = birles([boru(KSM, [(s*.3,-1.36,.56),(s*.52,-1.36,.5),(s*.74,-1.26,.38)], .05) for s in (-1, 1)], ad+'_kasuz', B)
    Y['duz'] = birles([boru(AGIZ, [(-.20+i*.05, -1.37-.03*(1-((i-4)/4)**2)+d, zz-.10-.03*(1-((i-4)/4)**2)) for i in range(9)], .05)], ad+'_duz', B)
    Y['kas_kiz'] = birles([boru(KSM, [(s*.26,-1.40,.40),(s*.50,-1.38,.50),(s*.76,-1.26,.56)], .06) for s in (-1, 1)], ad+'_kaskiz', B)
    K = {}
    for s in (-1, 1): K[s] = birles([boru(G, [(0,0,0),(s*.35,0,-.9),(s*.5,-.1,-1.75)], .38), kure(ten, .42, (s*.53,-.12,-2.05), seg=24)], f'{ad}_kol{s}', A, (s*1.05,0,3.65))
    A.scale = (boy,)*3; return A, B, K, Y
def yuz(P, goz='acik', agiz='gul', kas=None):
    for k, o in P[3].items(): o.hide_render = k not in (goz, agiz, kas)
def yon(P, v): P[0].rotation_euler.z = math.atan2(v[0], -v[1])
# ---------- canavar
def canavar(ad, grup):
    A = bos(ad); G = baski(ad+'g', '#2FBFA3', grup); B = baski(ad+'b', '#F26B2A', grup); W = baski(ad+'w', '#FFFFFF', grup, lh=.1); K = baski(ad+'k', '#1B1B1F', grup, .2); S = baski(ad+'s', '#8FE3CF', grup)
    g = [kure(G, 2.35, (0,0,3.55), (1.02,.86,1.14), seg=64), kure(S, 1.4, (0,-.92,1.95), (1,.74,.66))]
    for s in (-1, 1):
        g += [koni(G, .62, .56, 1.5, (s*.95,0,.95)), kure(G, .85, (s*1.02,-.28,.42), (1,1.3,.5)), koni(B, .52, .06, 1.7, (s*1.45,0,6.45), (0,s*.42,0))]
        g += [kure(S, .3, (s*1.75,-1.02,4.35), (1,.45,1)), kure(S, .2, (s*1.98,-.75,3.7), (1,.6,1))]
    g += [kure(W, 1.0, (0,-1.55,4.55), (1,.62,1), seg=48), kure(K, .5, (.05,-2.0,4.55), (1,.45,1)), kure(W, .15, (.24,-2.24,4.74), seg=16)]
    yz = lambda x, z: -2.02*math.sqrt(max(0, 1-(x/2.4)**2-((z-3.55)/2.68)**2))
    ag = [(x, 3.34-.42*(1-(x/1.05)**2)) for x in np.linspace(-1.05, 1.05, 25)]
    g += [boru(K, [(x, yz(x,z)-.05, z) for x, z in ag], .085)]
    g += [kutu(W, (.27,.16,.3), (x, yz(x,2.88)-.07, 2.86), bev=.04) for x in (-.36, .36)]
    birles(g, ad+'_govde', A); A['kol'] = 1
    for s in (-1, 1):
        k = birles([boru(G, [(0,0,0), (s*.75,-.1,.35), (s*1.25,-.15,1.25)], .36), kure(G, .5, (s*1.3,-.15,1.5))], f'{ad}_kol{s}', A, (s*2.15, 0, 3.75))
    return A
# ---------- robot (Kerem'in çizimi)
def robot(ad, grup):
    A = bos(ad); G = baski(ad+'g', '#F26B2A', grup, .32); B = baski(ad+'b', '#FFE3C2', grup, .4); T = baski(ad+'t', '#2FBFA3', grup, .3); W = baski(ad+'w', '#FFFFFF', grup, lh=.1); K = baski(ad+'k', '#1B1B1F', grup, .2)
    g = [kutu(G, (3.5,2.3,3.0), (0,0,3.3), bev=.45), kutu(B, (2.2,.3,1.6), (0,-1.1,3.35), bev=.12), kure(T, .2, (-.55,-1.25,3.65), (1,.5,1), seg=16), kure(T, .2, (0,-1.25,3.65), (1,.5,1), seg=16), kure(T, .2, (.55,-1.25,3.65), (1,.5,1), seg=16), koni(G, .5, .5, .6, (0,0,5.0)),
         kutu(G, (4.5,3.0,3.2), (0,0,6.6), bev=.6), koni(G, .16, .16, 1.0, (0,0,8.6)), kure(T, .48, (0,0,9.25), seg=28), boru(K, [(-.62+i*.103, -1.53, 5.72-.24*(1-((i-6)/6)**2)) for i in range(13)], .085)]
    for s in (-1, 1): g += [koni(G, .5, .5, 1.6, (s*.85,0,1.2)), kutu(G, (1.35,1.9,.75), (s*.95,-.25,.38), bev=.25), kure(W, .82, (s*1.02,-1.42,6.95), (1,.45,1), seg=36), kure(K, .4, (s*1.02+.03,-1.73,6.9), (1,.4,1), seg=24), kure(W, .13, (s*1.02+.17,-1.9,7.07), seg=12), koni(T, .42, .42, .45, (s*2.4,0,6.6), (0,math.pi/2,0))]
    birles(g, ad+'_govde', A); K_ = {}
    for s in (-1, 1): K_[s] = birles([kure(G, .52, (0,0,0), seg=24), boru(G, [(0,0,0),(s*1.0,-.1,-.05),(s*1.9,-.15,0)], .32), kure(T, .5, (s*2.05,-.15,0), seg=24)], f'{ad}_kol{s}', A, (s*1.75,0,4.1))
    return A, K_
# ---------- yazıcı
YAZ = bos('yazici'); GV = mat('y_govde', '#2B2B30', .2, .42); EK = mat('y_ekran', '#0E1A1A', 0, .2, em='#5CE0C8', guc=1.6); PEI = mat('y_pei', '#3A342C', .5, .5)
birles([kutu(GV, (13,12,1.5), (0,0,.95), bev=.35), kutu(TUR, (13.05,.2,.22), (0,-5.95,1.35), bev=.05), kutu(EK, (2.8,.12,.75), (4.1,-6.02,.85), bev=.04), kutu(GV, (1.1,1.5,18.5), (-6,1.2,10.4), bev=.25), kutu(GV, (1.1,1.5,18.5), (6,1.2,10.4), bev=.25), kutu(GV, (13.1,1.5,1.1), (0,1.2,19.8), bev=.25)]
       + [koni(KROM, .2, .2, 17, (s*5.2,1.0,10.5)) for s in (-1, 1)] + [kutu(GV, (1.2,1.2,.4), (sx*5.2,sy*4.6,.2)) for sx in (-1,1) for sy in (-1,1)], 'y_sabit', YAZ)
TAB = birles([kutu(PEI, (10.2,10,.3), (0,0,2.15), bev=.08), kutu(KROM, (9,8.6,.25), (0,0,1.9), bev=.05)], 'y_tabla', YAZ)
KOP = birles([kutu(KROM, (11.6,.8,.7), (0,.8,0), bev=.1), kutu(GV, (1.3,1.9,1.5), (-6,1,0)), kutu(GV, (1.3,1.9,1.5), (6,1,0))], 'y_kopru', YAZ)
SICAK = mat('y_sicak', '#FFB35C', 0, .4, em='#FF8A2A', guc=5)
YK = birles([kutu(TUR, (2.1,1.9,2.2), (0,-.5,.5), bev=.3), koni(GV, .62, .62, .16, (0,-1.5,.55), DIK), koni(KROM, .2, .55, .7, (0,-.5,-1.0)), kure(SICAK, .13, (0,-.5,-1.36), seg=16)], 'y_kafa', KOP)
def alan(ad, loc, hedef, w, h):
    l = bpy.data.lights.new(ad, 'AREA'); l.shape = 'RECTANGLE'; l.size = w; l.size_y = h; o = bpy.data.objects.new(ad, l); sc.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(hedef)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return l
