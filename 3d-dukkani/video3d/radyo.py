"""Dedemin Radyosu: kırılan radyo düğmesini torunu basar, ninesinin kaseti yeniden çalar (Blender/Cycles).
Kullanım: python radyo.py <doku_klasörü> foto                  -> duvardaki eski fotoğraf (foto.png)
          python radyo.py <doku_klasörü> <kare_klasörü> [kare,kare,...]
Doku klasörü: outfit800.ttf, foto.png.  RD_OLCEK: deneme için render yüzdesi.
"""
from ortak import *
OUT = sys.argv[2]; FOTO = OUT == 'foto'
FPS = 24
T = dict(oda=0, kirik=4.6, olcu=10.6, baski=15.4, tak=21.2, kaset=27, yuz=30, dans=33, son=41.5)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]
random.seed(11)

SIYAH = mat('siyah', '#18181B', 0, .22, Coat_Weight=.6); BEYAZ = mat('beyaz', '#F7F4EC', 0, .4); PEMBE = mat('yanak', '#F59A8C', 0, .6); AGIZ = mat('agiz', '#A33A3A', 0, .6)
KROM = mat('krom', '#C9CCD2', 1, .24); KOYU = mat('koyu', '#26231F', .1, .5); TEN = mat('ten', '#F3BE98', 0, .55); TEN2 = mat('ten2', '#EBB792', 0, .6); TUR = mat('tur', '#F26B2A', 0, .3, Coat_Weight=.5)
ALTIN = mat('altin', '#C79A4B', .8, .35); GOZYASI = mat('gozyasi', '#E8F4FF', 0, .05, Transmission_Weight=.75, IOR=1.33)
def tor(m, R, r, loc=(0,0,0), rot=(0,0,0), seg=48):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=seg, minor_segments=10, location=loc, rotation=rot); return son(m)
DIK = (math.pi/2, 0, 0)
def ahsap(ad, a, b, olc=(.12,1.6,1)):
    m = mat(ad, a, 0, .45); nt = m.node_tree; nn = nt.nodes.new; tc = nn('ShaderNodeTexCoord'); mp = nn('ShaderNodeMapping'); mp.inputs['Scale'].default_value = olc; no = nn('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.1; no.inputs['Detail'].default_value = 5
    cr = nn('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = srgb(a); cr.color_ramp.elements[0].position = .3; cr.color_ramp.elements[1].color = srgb(b); cr.color_ramp.elements[1].position = .72
    for x, y in ((tc.outputs['Object'], mp.inputs[0]), (mp.outputs[0], no.inputs['Vector']), (no.outputs[0], cr.inputs[0]), (cr.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color'])): nt.links.new(x, y)
    return m

# ---------- KARAKTERLER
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
        if tip == 'genc': return ust < .15 + .62*max(0,on)/1.6 - .55*max(0,-on)/1.6 or (on > .5 and ust < .82+.12*math.sin(c.x*4))
        if on > .35: return ust < .78 + .16*abs(c.x) - (.95 if abs(c.x) > 1.12 else 0)
        return ust < (-.7 if tip == 'deniz' else -.4)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if sil(v.co)], context='VERTS'); bm.to_mesh(h.data); bm.free(); h.data.materials.append(S); h.data.shade_smooth(); md = h.modifiers.new('s', 'SOLIDIFY'); md.thickness = .16; md.offset = 1; bpy.ops.object.modifier_apply(modifier='s'); g.append(h)
    if tip == 'deniz': g += [tor(TUR, .3, .12, (0,1.45,.75), (1.0,0,0)), kure(S, .62, (0,2.1,.35), (.8,.85,1.35), (.5,0,0), seg=28)]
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
    K = {}
    for s in (-1, 1): K[s] = birles([boru(G, [(0,0,0),(s*.35,0,-.9),(s*.5,-.1,-1.75)], .38), kure(ten, .42, (s*.53,-.12,-2.05), seg=24)], f'{ad}_kol{s}', A, (s*1.05,0,3.65))
    A.scale = (boy,)*3; return A, B, K, Y
def yuz(P, goz='acik', agiz='gul'):
    for k, o in P[3].items(): o.hide_render = k not in (goz, agiz)
DEDE = insan('dede', 1.1, '#7C5A3C', '#5E4430', '#EFEDE6', 'dede', TEN2); DENIZ = insan('deniz', .82, '#2FA39A', '#F7E3B0', '#5A3423', 'deniz')
if FOTO: NINE = insan('nine', 1.0, '#C94F4F', '#F7F5F0', '#4A2E20', 'nine'); GENC = insan('genc', 1.12, '#3C4A66', '#2A3550', '#2B1E17', 'genc')
def yon(P, v): P[0].rotation_euler.z = math.atan2(v[0], -v[1])
def dans_poz(P1, P2, m, a, t, gap, kalk=0., boy2=1.):
    """İki kişi yüz yüze, el ele; m merkez, a açı."""
    d = Vector((math.cos(a), math.sin(a), 0)); sal = .07*math.sin(t*math.pi*2/1.5)
    P1[0].location = Vector(m) - d*gap*.5; P2[0].location = Vector(m) + d*gap*.5 + Vector((0,0,kalk)); yon(P1, d); yon(P2, -d)
    P1[0].rotation_euler.y = sal; P2[0].rotation_euler.y = -sal
    for q in (-1, 1): P1[2][q].rotation_euler = (-1.12-.1*q*math.sin(t*math.pi*2/1.5), -q*.05, 0); P2[2][q].rotation_euler = (-1.95+.1*q*math.sin(t*math.pi*2/1.5), -q*.05, 0)

# ---------- ODA
SAL = bos('salon'); YD = 9; ZEM = ahsap('zemin', '#6B4630', '#94643F'); CEV = ahsap('ceviz', '#4A2C1C', '#7A4A2E', (.5,.5,3)); MAS = ahsap('masa', '#5A3724', '#8A5636')
DUV = mat('duvar', '#B7A98F', 0, .9); DUV2 = mat('duvar2', '#C4B79E', 0, .9); LAMB = mat('lambri', '#D8CDB8', 0, .7); HALI = mat('hali', '#8E3B32', 0, .95); HB = mat('hali2', '#E6D3AE', 0, .95)
kutu(ZEM, (80,50,1), (0,-6,-.5), bev=.1).parent = SAL; kutu(DUV, (80,.5,60), (0,YD+.3,20), bev=0).parent = SAL
birles([kutu(DUV2, (.95,.06,50), (x,YD+.03,26), bev=0) for x in np.arange(-19,20,1.9)], 'serit', SAL); birles([kutu(LAMB, (80,.3,4.2), (0,YD-.02,2.1), bev=.05), kutu(LAMB, (80,.6,.35), (0,YD-.15,4.35), bev=.1)] + [kutu(LAMB, (2.7,.16,2.9), (x,YD-.2,2.2), bev=.07) for x in np.arange(-19.2,20,3.2)], 'lambri', SAL)
for r, z, m in ((9.2,.05,HB),(8.6,.08,HALI),(6.4,.1,HB),(6.0,.12,HALI),(2.6,.14,HB),(2.2,.16,HALI)): koni(m, r, r, .1, (0,-3.5,z), v=96).parent = SAL
def gok_mat():
    m = mat('gok', '#000000', 0, .9); nt = m.node_tree; ge = nt.nodes.new('ShaderNodeNewGeometry'); s = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 7; mr.inputs['From Max'].default_value = 18
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; p = nt.nodes['Principled BSDF']
    for a, b in ((ge.outputs['Position'], s.inputs[0]), (s.outputs[2], mr.inputs['Value']), (mr.outputs[0], mx.inputs[0]), (mx.outputs[2], p.inputs['Emission Color'])): nt.links.new(a, b)
    return m, mx.inputs[6], mx.inputs[7], p.inputs['Emission Strength']
GOK, GALT, GUST, GGUC = gok_mat(); CER = mat('cerceve', '#E9E4D8', 0, .5); PX, PZ, PW, PH = -6.6, 12.2, 6.0, 9.5; y = YD-.1
birles([kutu(CER, (PW+1,.8,.6), (PX,y,PZ-PH/2-.2)), kutu(CER, (PW+1,.8,.6), (PX,y,PZ+PH/2+.2)), kutu(CER, (.6,.7,PH+.3), (PX-PW/2-.2,y,PZ)), kutu(CER, (.6,.7,PH+.3), (PX+PW/2+.2,y,PZ)), kutu(CER, (.26,.5,PH), (PX,y,PZ), bev=.05), kutu(CER, (PW,.42,.24), (PX,y,PZ), bev=.05), kutu(CER, (PW+2,1.5,.35), (PX,y-.4,PZ-PH/2-.65))], 'pencere', SAL)
bpy.ops.mesh.primitive_plane_add(size=1, location=(PX,y-.02,PZ), rotation=DIK); bpy.context.object.scale = (PW,PH,1); son(GOK, False).parent = SAL
PER = mat('perde', '#D9C7A6', 0, .9)
for s in (-1, 1):                                  # perde: dalgalı kumaş
    v = [(PX+s*(PW/2+.6)+ (i/40-.5)*2.6, YD-.9-.28*math.sin(i*1.15), z) for z in (4.6, 18.4) for i in range(41)]; f = [(i, i+1, i+42, i+41) for i in range(40)]
    me = bpy.data.meshes.new('per'); me.from_pydata(v, [], f); me.update(); me.shade_smooth(); me.materials.append(PER); o = bpy.data.objects.new('perde', me); sc.collection.objects.link(o); o.parent = SAL
boru(ALTIN, [(PX-5.2,YD-.9,18.4),(PX+5.2,YD-.9,18.4)], .16).parent = SAL
ym = mat('yagmur', '#CFE0F5', 0, .3, em='#BFD4F2', guc=.55); YAG = []
for i in range(60): o = boru(ym, [(0,0,0),(-.03,0,random.uniform(.35,.8))], .018, kapak=False); o.parent = SAL; YAG.append((o, random.uniform(-PW/2,PW/2), random.uniform(0,PH), random.uniform(9,14)))
def koltuk(ad, renk, x, rz):
    A = bos(ad, SAL, (x,2.9,0)); m = mat(ad, renk, 0, .95); A.rotation_euler.z = rz
    birles([kutu(m, (4.6,4.4,1.5), (0,0,1.25), bev=.35), kutu(m, (4.0,3.9,.7), (0,-.3,2.1), bev=.3), kutu(m, (4.9,1.3,6.6), (0,2.1,4.4), (-.1,0,0), bev=.55)] + [kutu(m, (1.0,4.5,3.2), (s*2.35,-.1,2.1), bev=.45) for s in (-1, 1)] + [koni(CEV, .16, .24, .6, (sx*2.0,sy*1.8,.3)) for sx in (-1,1) for sy in (-1,1)], ad+'_g', A); return A
KOL1 = koltuk('kol_dede', '#4F6B5C', -3.75, .3); KOL2 = koltuk('kol_nine', '#A9685C', 3.75, -.3)
SAL_ = mat('sal', '#F0E3C8', 0, .95)               # ninenin şalı: boş koltuğun sırtında
v = [];
for i in range(25):
    x = (i/24-.5)*3.0
    for z, yy in ((3.3,1.08),(5.4,1.24),(7.3,1.38),(7.92,1.62),(8.02,2.2),(7.9,2.9),(6.2,3.2)): v.append((x+.05*math.sin(z*3), yy-.07*math.sin(i*1.3)-.04, z+.05*math.sin(i*1.3+1)+(.35*abs(x) if z == 3.3 else 0)))
f = [(i*7+k, i*7+k+1, i*7+k+8, i*7+k+7) for i in range(24) for k in range(6)]; me = bpy.data.meshes.new('sal'); me.from_pydata(v, [], f); me.update(); me.shade_smooth(); me.materials.append(SAL_); o = bpy.data.objects.new('sal', me); sc.collection.objects.link(o); md = o.modifiers.new('s','SOLIDIFY'); md.thickness = .07; md = o.modifiers.new('b','SUBSURF'); md.levels = md.render_levels = 2; o.parent = KOL2
for i in range(0, 25, 2): x = (i/24-.5)*3.0; boru(SAL_, [(x,1.0,3.3+.35*abs(x)),(x+.03,.96,2.85+.35*abs(x))], .035, kapak=False).parent = KOL2
SEH = bos('sehpa', SAL, (0,-1.2,0)); birles([koni(MAS, 2.75, 2.75, .3, (0,0,2.05), v=72), koni(MAS, .35, .5, 1.9, (0,0,.95)), koni(MAS, 1.3, .6, .25, (0,0,.2))], 'sehpa_g', SEH); SEHZ = 2.2
LMB = mat('abajur', '#F3E2BC', 0, .8, em='#FFC777', guc=0); LMBE = LMB.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
birles([boru(ALTIN, [(7.6,6.2,.2),(7.6,6.2,11.2)], .12), koni(ALTIN, 1.1, .9, .25, (7.6,6.2,.15)), koni(LMB, 1.9, 1.15, 2.4, (7.6,6.2,12))], 'lambader', SAL)
# fotoğraf çerçevesi
FX, FZ = 1.35, 12.3; FM = mat('foto', '#C8B28A', 0, .6)
if not FOTO and os.path.exists(os.path.join(DOK, 'foto.png')):
    FM = mat('foto', '#FFFFFF', 0, .5); nt = FM.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(DOK, 'foto.png')); nt.links.new(t.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color'])
CR = bos('foto_c', SAL, (FX,YD-.25,FZ)); FW, FH = 3.9, 4.9
birles([kutu(CEV, (FW+1.1,.35,.5), (0,0,s*(FH/2+.3)), bev=.12) for s in (-1, 1)] + [kutu(CEV, (.5,.34,FH+1.05), (s*(FW/2+.3),0,0), bev=.12) for s in (-1, 1)] + [kutu(BEYAZ, (FW+.3,.1,FH+.3), (0,.08,0), bev=0)], 'foto_cer', CR)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0,0,0), rotation=DIK); bpy.context.object.scale = (FW-.35,FH-.35,1); o = son(FM, False); o.parent = CR; o.location = (0,0,0)

# ---------- RADYO (yerel birim: 7 geniş, 4 yüksek)
RAD = bos('radyo', None, (0,-1.2,SEHZ)); RO = .62; RAD.scale = (RO,)*3; KREM = mat('krem', '#DCCFB2', 0, .5); IZG = mat('izgara', '#3A342D', .4, .5); CAM_ = mat('cam', '#1B1712', 0, .12, em='#FFB24D', guc=0); CAME = CAM_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
DX, DY, DZ = 2.5, -1.14, 1.8
g = [kutu(CEV, (7,2,4), (0,0,2), bev=.28), kutu(KREM, (6.45,.2,3.45), (0,-1.0,2), bev=.08), koni(KOYU, 1.12, 1.12, .1, (-1.98,-1.12,1.62), DIK, 64), tor(KROM, 1.14, .07, (-1.98,-1.16,1.62), DIK, 64), kure(IZG, .3, (-1.98,-1.14,1.62), (1,.4,1))]
g += [tor(IZG, r, .035, (-1.98,-1.17,1.62), DIK, 48) for r in (.42,.56,.7,.84,.98)]
g += [kutu(KOYU, (2.75,.12,1.85), (.52,-1.08,1.62), bev=.05), kutu(KROM, (6.05,.06,.72), (0,-1.09,3.2), bev=.03)]
g += [kutu(KREM, (.62,.7,.24), (-1.6+.75*i,-.55,4.08), bev=.06) for i in range(5)] + [tor(KROM, .66, .04, (DX,-1.11,DZ), DIK, 48)]
g += [boru(KROM, [(-2.9,.2,3.9),(-2.9,.2,4.75),(-2.6,.2,4.95),(2.6,.2,4.95),(2.9,.2,4.75),(2.9,.2,3.9)], .11), boru(KROM, [(3.1,.7,3.9),(3.7,.7,6.6)], .05), kutu(CEV, (5.0,.3,.3), (0,.2,4.95), bev=.12)]
g += [kutu(KOYU, (.38,.12,.2), (DX-.45+.45*i,-1.12,.72), bev=.04) for i in range(3)] + [kutu(KOYU, (.7,1.4,.14), (s*2.5,0,-.02), bev=.04) for s in (-1, 1)]
birles(g, 'radyo_g', RAD); kutu(CAM_, (5.85,.06,.56), (0,-1.13,3.2), bev=.02).parent = RAD
IBR = mat('ibre', '#D8342B', 0, .4, em='#FF4A3A', guc=.2); IB = kutu(IBR, (.06,.05,.52), (0,0,0), bev=0); IB.parent = RAD; IB.location = (.9,-1.17,3.2)
YZI = mat('kadran_y', '#EAD9AE', 0, .6, em='#FFE2A0', guc=.0); YZIE = YZI.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
birles([yazi(YZI, s, .24, .02, (-2.5+i*1.0,-1.165,3.02), 0) for i, s in enumerate(['88','92','96','100','104','108'])] + [kutu(YZI, (.025,.02,.16 if i%5 == 0 else .09), (-2.6+i*.208,-1.165,3.38), bev=0) for i in range(26)], 'kadran_y', RAD)
kos = mat('koyu_y', '#5A5044', 0, .7); yazi(kos, 'SES', .2, .02, (DX,-1.11,.98), 0).parent = RAD
# kaset
KS = bos('kaset', RAD, (.52,-1.15,1.62)); KBG = mat('kaset_g', '#4A4640', 0, .4); ETK = mat('etiket', '#FBF3DC', 0, .8); MUR = mat('murekkep', '#2C4C8C', 0, .8)
birles([kutu(KBG, (2.4,.06,1.5), (0,0,0), bev=.03), kutu(ETK, (2.15,.03,1.02), (0,-.04,.12), bev=.01), kutu(KBG, (1.55,.03,.42), (0,-.06,-.06), bev=.01), kutu(TUR, (2.15,.03,.07), (0,-.045,.24), bev=0), yazi(MUR, 'Bizim Şarkımız', .235, .01, (0,-.06,.36), 0)], 'kaset_gv', KS); MAKR = []
for s in (-1, 1):
    o = birles([tor(BEYAZ, .145, .04, (0,0,0), DIK, 24)] + [kutu(BEYAZ, (.05,.04,.1), (.1*math.sin(a),0,.1*math.cos(a)), (0,a,0), bev=0) for a in np.arange(6)*math.pi/3], f'makara{s}', KS); o.location = (s*.5,-.09,-.06); MAKR.append(o)
# mil ve kırık parçalar
birles([koni(KROM, .17, .17, .42, (0,-.18,0), DIK, 24), kutu(KROM, (.3,.4,.05), (0,-.18,.15), bev=.01), koni(KOYU, .24, .24, .08, (0,.02,0), DIK, 24)], 'mil', RAD, (DX,DY,DZ))
KRK = birles([kutu(SIYAH, (.16,.26,.13), (.27*math.cos(a),-.1-.04*math.sin(a*3),.27*math.sin(a)), (.2,-a,.25*math.sin(a*2)), bev=.02) for a in (2.4,3.0,3.6,4.2,4.9)] + [boru(SIYAH, [(-.3,.03,-.1),(-.48,.03,-.22),(-.5,.03,-.38),(-.66,.03,-.5)], .013, kapak=False)], 'kirik', RAD, (DX,DY,DZ))

# ---------- DÜĞME (basılan parça) ve çizimi
DGM = bos('dugme'); Dt = baski('dgm', '#F26B2A', 'dugme', .3, lh=.055); Dt.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .4; Db = baski('dgm_b', '#FFF6E6', 'dugme', .4, lh=.055)
birles([torna(Dt, [(.2,0),(.6,0),(.62,.05),(.6,.3),(.55,.62),(.5,.68),(0,.68)])] + [boru(Dt, [(.615*math.cos(a),.615*math.sin(a),.08),(.565*math.cos(a),.565*math.sin(a),.58)], .035) for a in np.arange(24)*math.pi/12] + [kutu(Db, (.09,.36,.05), (0,.32,.69), bev=.015)], 'dugme_g', DGM)
DOL = koni(mat('dolgu_t', '#E8652A', 0, .55), .585, .57, .02, (0,0,0), v=48); DOL.name = 'dolgu'
HM = baski('holo', '#000000', 'holo', .5, em='#FF7A2E'); HM.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 3.2; HOL = bos('holo')
birles([tor(HM, r, .011, (0,0,z), seg=64) for r, z in ((.62,.03),(.6,.3),(.55,.62),(.5,.68),(.2,0),(.2,.4))] + [boru(HM, [(.62*math.cos(a),.62*math.sin(a),.03),(.6*math.cos(a),.6*math.sin(a),.3),(.55*math.cos(a),.55*math.sin(a),.62),(.5*math.cos(a),.5*math.sin(a),.68)], .008, kapak=False) for a in np.arange(24)*math.pi/12] + [boru(HM, [(-.045,.14,.69),(-.045,.5,.69),(.045,.5,.69),(.045,.14,.69),(-.045,.14,.69)], .009, kapak=False)], 'holo_g', HOL)
OLM = mat('olcu', '#FF9A5C', 0, .5, em='#FF9A5C', guc=2.6)

# ---------- ELLER (yakın plan); başlangıç noktası tutulan şeyin merkezi
def el(ad, kol_m, ten, mod):
    A = bos(ad, RAD, (DX,DY,DZ)); g = [kure(ten, .62, (1.42,-.45,-.12), (1.1,.75,.95)), boru(kol_m, [(2.15,-.62,-.42),(3.4,-1.0,-1.1),(7,-2.2,-3.0)], .62), tor(kol_m, .56, .16, (2.12,-.61,-.4), (0,math.pi/2+.42,-.28))]
    if mod == 'tut':
        for q, y_ in enumerate((-.12,-.42,-.7)): g.append(boru(ten, [(1.3,y_-.12,.32),(.86,y_-.08,.74),(.36,y_,.8-.02*q),(.02-.04*q,y_+.02,.72)], .16))
        g.append(boru(ten, [(1.3,-.5,-.45),(.85,-.45,-.76),(.3,-.38,-.8)], .185))
    else:
        g.append(boru(ten, [(1.3,-.5,.12),(.75,-.55,.12),(.1,-.5,.0)], .165)); g += [boru(ten, [(1.2,-.75,-.02-.24*q),(.72,-.85,-.05-.22*q),(.8,-.6,-.12-.2*q)], .16) for q in range(3)]; g.append(boru(ten, [(1.25,-.3,.35),(.85,-.45,.42),(.6,-.55,.3)], .17))
    birles(g, ad+'_g', A); return A
KD = bpy.data.materials['dedek']; KN = bpy.data.materials['denizk']
EL_D = el('el_dede', KD, TEN2, 'tut'); EL_P = el('el_dede_p', KD, TEN2, 'dokun'); EL_N = el('el_deniz', KN, TEN, 'tut')
# kumpas: çeneler x ekseninde kapanır
KMP = bos('kumpas', RAD, (DX,DY-.3,DZ)); LCD = mat('lcd', '#B9C7A8', 0, .3, em='#C9D8B4', guc=.35); LY = mat('lcd_y', '#1E241A', 0, .6)
def cene(s):
    me = bpy.data.meshes.new('c'); p = [(0,.0),(0,-.55),(s*-.12,-.62),(s*-.5,.55),(s*-.5,.95),(0,.95)]; v = [(x,y_,z) for y_ in (-.06,.06) for x, z in p]; n = len(p)
    me.from_pydata(v, [], [tuple(range(n)), tuple(range(2*n-1,n-1,-1))] + [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]); me.update(); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('c', me); sc.collection.objects.link(o); me.materials.append(KROM); return o
birles([cene(1), kutu(KROM, (5.6,.1,.4), (2.2,0,1.15), bev=.02)] + [kutu(KOYU, (.02,.02,.16 if i%5 else .26), (.9+i*.11,-.06,1.1), bev=0) for i in range(36)], 'kumpas_s', KMP)
KMS = birles([cene(-1), kutu(KOYU, (1.75,.3,.78), (.95,-.05,1.2), bev=.06), kutu(LCD, (1.05,.05,.42), (.78,-.2,1.27), bev=.02), yazi(LY, 'mm', .15, .02, (1.16,-.235,1.15), 0), kutu(TUR, (.16,.05,.16), (1.55,-.2,1.3), bev=.03)], 'kumpas_h', KMP)
SAY = [yazi(LY, q, .36, .02, (.68,-.235,1.15), 0) for q in ('21.4','15.8','10.7','7.2','6.0')]
for o in SAY: o.parent = KMP
EL_K = bos('el_kumpas', KMP); o = el('ek', KN, TEN, 'tut'); o.parent = EL_K; o.location = (2.0,-.35,.95); o.scale = (.85,)*3

# ---------- YAZICI
YAZ = bos('yazici'); GV = mat('y_govde', '#2B2B30', .2, .42); EK = mat('y_ekran', '#0E1A1A', 0, .2, em='#5CE0C8', guc=1.6); PEI = mat('y_pei', '#3A342C', .5, .5)
birles([kutu(GV, (13,12,1.5), (0,0,.95), bev=.35), kutu(TUR, (13.05,.2,.22), (0,-5.95,1.35), bev=.05), kutu(EK, (2.8,.12,.75), (4.1,-6.02,.85), bev=.04), kutu(GV, (1.1,1.5,18.5), (-6,1.2,10.4), bev=.25), kutu(GV, (1.1,1.5,18.5), (6,1.2,10.4), bev=.25), kutu(GV, (13.1,1.5,1.1), (0,1.2,19.8), bev=.25)]
       + [koni(KROM, .2, .2, 17, (s*5.2,1.0,10.5)) for s in (-1, 1)] + [kutu(GV, (1.2,1.2,.4), (sx*5.2,sy*4.6,.2)) for sx in (-1,1) for sy in (-1,1)], 'y_sabit', YAZ)
TAB = birles([kutu(PEI, (10.2,10,.3), (0,0,2.15), bev=.08), kutu(KROM, (9,8.6,.25), (0,0,1.9), bev=.05)], 'y_tabla', YAZ)
KOP = birles([kutu(KROM, (11.6,.8,.7), (0,.8,0), bev=.1), kutu(GV, (1.3,1.9,1.5), (-6,1,0)), kutu(GV, (1.3,1.9,1.5), (6,1,0))], 'y_kopru', YAZ)
SICAK = mat('y_sicak', '#FFB35C', 0, .4, em='#FF8A2A', guc=5)
YK = birles([kutu(TUR, (2.1,1.9,2.2), (0,-.5,.5), bev=.3), koni(GV, .62, .62, .16, (0,-1.5,.55), DIK), koni(KROM, .2, .55, .7, (0,-.5,-1.0)), kure(SICAK, .13, (0,-.5,-1.36), seg=16)], 'y_kafa', KOP)
YMA = bos('y_masa', None, (0,-6.5,0)); birles([kutu(MAS, (6.6,5.2,.35), (0,0,2.3), bev=.1)] + [koni(MAS, .16, .22, 2.2, (sx*2.8,sy*2.1,1.1)) for sx in (-1,1) for sy in (-1,1)], 'y_masa_g', YMA)
# toz zerreleri (güneş ışığında)
ZM = mat('zerre', '#FFE9B8', 0, .9, em='#FFDFA0', guc=1.6); ZER = []
for i in range(70): o = kure(ZM, random.uniform(.016,.038), seg=10); ZER.append((o, random.uniform(-7,7), random.uniform(-3.5,7), random.uniform(1,16), random.uniform(0,6), random.uniform(.15,.5)))
DAM = kure(GOZYASI, .1, (0,0,0), (.9,.7,1.25), seg=20); DAM.parent = DEDE[1]

# ---------- ışık
def alan(ad, loc, hedef, w, h):
    l = bpy.data.lights.new(ad, 'AREA'); l.shape = 'RECTANGLE'; l.size = w; l.size_y = h; o = bpy.data.objects.new(ad, l); sc.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(hedef)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return l
IS = dict(ana=alan('ana', (-17,-13,17), (0,0,4), 9, 12), dolgu=alan('dolgu', (13,-22,9), (0,0,5), 18, 18), arka=alan('arka', (-9,7.5,16), (0,-3,3), 5, 8))
nk = bpy.data.lights.new('nokta', 'POINT'); nk.shadow_soft_size = .8; NOK = bpy.data.objects.new('nokta', nk); sc.collection.objects.link(NOK)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes['Background']
MOD = {  # (enerji, renk): ana, dolgu, arka | nokta | fon | gökyüzü alt, üst, güç | abajur
 'kasvet': dict(ana=(5600,'#C3D2EA'), dolgu=(2300,'#B4C0D8'), arka=(2300,'#B7CCF0'), bg=(.62,'#7F8DAA'), gok=('#93A6BF','#6B7F9E',.85), lmb=0),
 'gece': dict(ana=(1700,'#8AA2DC'), dolgu=(1500,'#98A6D6'), arka=(2900,'#7C99E6'), bg=(.38,'#5267A0'), gok=('#2C437A','#14224A',.8), lmb=.0),
 'sabah': dict(ana=(4900,'#FFE4C0'), dolgu=(1700,'#FFF0E0'), arka=(2600,'#FFDDAC'), bg=(.58,'#E0DEDC'), gok=('#FFE3B4','#BFD9EC',1.5), lmb=0),
 'altin': dict(ana=(6000,'#FFD19A'), dolgu=(2000,'#FFEBD6'), arka=(4800,'#FFC988'), bg=(.6,'#EADFD6'), gok=('#FFD58E','#FFEBC4',2.0), lmb=1.6)}
def mod(a, b=None, u=0.):
    A, B = MOD[a], MOD[b or a]; m = lambda x, y_: x+(y_-x)*u; r = lambda x, y_: [m(p, q) for p, q in zip(srgb(x), srgb(y_))]
    for k in IS: IS[k].energy = m(A[k][0], B[k][0]); IS[k].color = r(A[k][1], B[k][1])[:3]
    BG.inputs[1].default_value = m(A['bg'][0], B['bg'][0]); BG.inputs[0].default_value = r(A['bg'][1], B['bg'][1]); GALT.default_value = r(A['gok'][0], B['gok'][0]); GUST.default_value = r(A['gok'][1], B['gok'][1]); GGUC.default_value = m(A['gok'][2], B['gok'][2]); LMBE.default_value = m(A['lmb'], B['lmb'])

# ---------- kamera
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); sc.camera = cam
cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.lens = 50; cd.clip_end = 500; cd.dof.use_dof = True
def kamera(h, H, az, el, f=None, odak=None):
    d = H/(24/50); a, e = math.radians(az), math.radians(el); y = Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))
    cam.location = Vector(h)+y*d; cam.rotation_euler = (-y).to_track_quat('-Z','Y').to_euler(); cd.dof.focus_distance = max(.1, (Vector(odak or h)-cam.location).dot(-y)); cd.dof.aperture_fstop = f or 64
def ara(t, Y):
    for a, b in zip(Y, Y[1:]):
        if t <= b[0]: u = ys((t-a[0])/(b[0]-a[0])); return [p+(q-p)*u for p, q in zip(a[1:], b[1:])]
    return list(Y[-1][1:])
def rn(x, y_, z): return (x*RO, -1.2+y_*RO, SEHZ+z*RO)          # radyo yerelinden odaya
kx, ky, kz = rn(DX, DY, DZ); cx_, cy_, cz_ = rn(.52, -1.15, 1.62)
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f    (alt yazı altta: özne ekranın üst yarısında)
YOL = dict(oda=[(0,.1,0,6.6,24,-9,9,60),(5,0,0,5.6,19.5,-2,7,60)],
           kirik=[(0,kx-.35,ky,kz-.35,4.4,-24,10,3.2),(3.3,kx-.3,ky,kz-.3,3.7,-15,8,3.2),(5.4,FX,YD-.4,FZ-1.4,9.6,-3,-2,3.2),(7,FX,YD-.4,FZ-1.3,9.0,-1,-2,3.2)],
           olcu=[(0,kx+.1,ky,kz-.35,4.6,-20,12,3.5),(1.7,kx+.1,ky,kz-.3,4.1,-12,10,3.5),(2.6,.5,-4,4.0,5.2,-6,12,3.5),(5,.5,-4,4.0,4.4,8,14,3.5)],
           baski=[(0,0,-6.4,3.75,3.6,-14,14,2.6),(1.8,0,-6.4,3.9,4.2,-8,12,2.6),(4.0,-.7,-5,4.9,15.5,5,7,2.4),(6,-.8,-5,5.0,15.0,8,7,2.4)],
           tak=[(0,kx-.1,ky,kz-.35,4.8,-26,11,3.4),(2,kx-.1,ky,kz-.3,4.0,-17,9,3.4),(6,kx-.25,ky,kz-.3,4.3,-8,7,3.4)],
           kaset=[(0,cx_+.3,cy_,cz_+.2,4.8,-14,8,3.4),(3.0,cx_-.05,cy_,cz_+.1,3.4,2,6,3.4)],
           yuz=[(0,-3.1,1.5,6.2,8.8,12,3,3.2),(3.1,-3.35,1.5,6.35,7.5,6,2,3.2)],
           dans=[(0,.6,-4,5.2,21.5,8,8,60),(2.2,0,-4,5.4,19,3,7,60),(5.6,0,-4,5.7,19,-4,7,60),(8.2,.5,-2,7.4,20.5,0,4,60)])

DV = np.linspace(0, 6.4, 400); DH = np.array([ys(x/.9)*ys((6.4-x)/1.5)*(1+1.7*math.exp(-((x-4.3)/.6)**2)) for x in DV]).cumsum(); DH = (DH-DH[0])/(DH[-1]-DH[0])   # dans dönüşü: sırtın göründüğü an hızlı geçer
def otur(P, kok, u=0.):
    A = P[0]; A.location = kok.location + Vector((0,0,1.15)); p = Vector((0,-.35,0)); p.rotate(Euler((0,0,kok.rotation_euler.z))); A.location += p; A.rotation_euler = (.0,0,kok.rotation_euler.z); A.location.z += .02*math.sin(u*1.7)
def goster(*L):
    for o in (DEDE[0], DENIZ[0], EL_D, EL_P, EL_N, KMP, YAZ, YMA, DGM, HOL): gorunur(o, o in L)
def dugme_yer(kok, loc, rot, s): kok.parent = None; kok.location = loc; kok.rotation_euler = rot; kok.scale = (s,)*3
def dugme_tak(u=0., cik=0.): dugme_yer(DGM, rn(DX, DY-.06-cik, DZ), (math.pi/2, u, 0), RO)
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); kG = {k: 999 for k in KESIM}; mod('kasvet'); nk.energy = 0; nk.color = srgb('#FFB866')[:3]
    CAME.default_value = 0; YZIE.default_value = 0; IB.location.x = .9; gorunur(KRK, ad in ('oda','kirik','olcu')); DAM.hide_render = True; f = None
    DOL.hide_render = True
    for P in (DEDE, DENIZ):
        P[1].rotation_euler = (0,0,0); P[0].rotation_euler = (0,0,0)
        for q in (-1, 1): P[2][q].rotation_euler = (0,0,0)
    yag = ad in ('oda','kirik','olcu','baski')
    for q, (o, x, z0, hz) in enumerate(YAG): o.hide_render = not yag; o.location = (PX+x, YD-.35, PZ+PH/2-.8-((z0+t*hz) % (PH-.8)))
    zer = ad == 'dans'
    for q, (o, x, y_, z, fz, h) in enumerate(ZER): o.hide_render = not zer; o.location = (x+.5*math.sin(t*h+fz), y_+.4*math.cos(t*h*.8+fz), 1+((z-1+t*h*.5) % 15))
    kirp = (t % 3.4) < .12
    if ad == 'oda':
        goster(DEDE[0]); otur(DEDE, KOL1, t); b = ys((u-1.9)/1.1); DEDE[1].rotation_euler = (.34-.2*b, 0, .05+.62*b); yuz(DEDE, 'kapali' if kirp or 1.75 < u < 1.95 else 'acik', 'uz')
        for q in (-1, 1): DEDE[2][q].rotation_euler = (-.75, -q*.06, 0)
    elif ad == 'kirik':
        goster(EL_P, DEDE[0]); otur(DEDE, KOL1, t); yuz(DEDE, 'acik', 'uz'); a = ys((u-.5)/1.2)-ys((u-2.5)/1.0); tt = .02*math.sin(u*31)*a
        EL_P.location = (DX+.02+4.2*(1-a)+tt, DY-.12-.5*(1-a), DZ+.02-2.2*(1-a)+tt)
        if u > 3.7: gorunur(EL_P, False)
    elif ad == 'olcu':
        goster(KMP, HOL, DGM); a = ys(u/.8)-ys((u-1.95)/.6); ka = ys((u-.75)/.45); KMP.location = (DX+4.6*(1-a), DY-.32-.5*(1-a), DZ+2.0*(1-a)); g_ = .17+.55*(1-ka); KMP.children  # çeneler mili sıkar
        bpy.data.objects['kumpas_s'].location.x = -g_; KMS.location.x = g_; sn = min(4, int(ka*4.4)) if ka < .97 else 4
        for q, o in enumerate(SAY): o.location.x = g_; o.hide_render = q != sn or u > 2.6
        EL_K.location.x = g_
        if u > 2.6: gorunur(KMP, False)
        z0 = 3.55; s = 1.55; p = ys((u-2.0)/1.2); h = ys((u-3.4)/1.0); r = (.95+.05*math.sin(u*2), .0, u*1.3); merk = Vector((.5,-4,z0+.45))
        dugme_yer(HOL, merk, r, s); dugme_yer(DGM, merk, r, s); kG['holo'] = z0-1+2.6*p if p < 1 else 999; kG['dugme'] = z0-1+2.6*h if h < 1 else 999
        if p <= 0: gorunur(HOL, False)
        if h <= 0: gorunur(DGM, False)
        if h >= 1: gorunur(HOL, False)
        nk.energy = 160*p; NOK.location = (.5,-5.6,4.2)
    elif ad == 'baski':
        mod('gece'); goster(YAZ, YMA, DGM, DENIZ[0], DEDE[0]); ks = .33; b0 = 2.48; YAZ.scale = (ks,)*3; YAZ.location = (0,-6.5,b0); YAZ.rotation_euler = (0,0,0); by = b0+2.3*ks; sd = 1.25
        p = cl(.18+u/4.9); L_ = by+.72*sd*p; ty = .9*math.sin(u*4.6); TAB.location.y = ty; dugme_yer(DGM, (0,-6.5+ty*ks,by), (0,0,.6), sd); kG['dugme'] = L_ if p < 1 else 999; DOL.hide_render = p >= 1; DOL.location = (0,-6.5+ty*ks,L_-.015); DOL.scale = (sd*(1-.12*p),)*2+(1,)
        kalk = 5*ys((u-4.1)/.8); KOP.location.z = (L_-b0)/ks+1.42+kalk; YK.location.x = 1.5*math.sin(u*6.1)*(1 if p < 1 else 0)
        nk.energy = 105; nk.color = srgb('#FFDDB4')[:3]; NOK.location = (.5*math.sin(u*6.1),-7.4,L_+.75)
        A, B, K, Y = DENIZ; A.location = (1.55,-2.9,.9); A.rotation_euler = (.0,.03*math.sin(u*1.4),-.28); B.rotation_euler = (.2+.03*math.sin(u*2), .1, -.12); yuz(DENIZ, 'kapali' if (u % 2.3) < .1 else 'acik', 'gul')
        for q in (-1, 1): K[q].rotation_euler = (-1.0, q*.3, 0)
        otur(DEDE, KOL1, t); DEDE[1].rotation_euler = (.42+.04*math.sin(u*1.9), .2, .1); yuz(DEDE, 'kapali', 'uz'); f = (.3,-5.6+2.0*ys((u-1.8)/1.8),4.4)
    elif ad == 'tak':
        mod('sabah'); goster(DGM, EL_N, EL_D); a = ys(u/1.35); it = ys((u-1.35)/.22); c_ = 1.15*(1-it)+.0; R = 4.4*(1-a)
        sek = -.06*math.sin(cl((u-1.57)/.25)*math.pi); dugme_tak(0, 0); DGM.location = rn(DX+R, DY-.06-c_-.6*(1-a)+sek, DZ-1.9*(1-a))
        k = ys((u-1.95)/.7); EL_N.location = (DX+R+4.6*k, DY-.3-c_-.6*(1-a)-.9*k, DZ-1.9*(1-a)-2.2*k); gorunur(EL_N, u < 2.7)
        g2 = ys((u-2.7)/1.1); gorunur(EL_D, u > 2.7); dn = ys((u-4.5)/1.1); tt = .035*math.sin(u*33)*(1-dn*.7)*g2; EL_D.location = (DX+4.8*(1-g2)+tt*.5, DY-.3-.7*(1-g2), DZ-2.4*(1-g2)+tt); EL_D.rotation_euler = (0, .95*dn, 0); DGM.rotation_euler = (math.pi/2, .95*dn, 0) if u > 2.7 else DGM.rotation_euler
    elif ad == 'kaset':
        a = ys((u-.15)/.25)*(1 if not .5 < u < .6 else .3); mod('sabah', 'altin', .35*a); goster(DGM); dugme_tak(.95); CAME.default_value = 1.5*a; YZIE.default_value = 1.6*a
        nk.energy = 26*a; NOK.location = rn(0, -2.2, 3.6)
        for o in MAKR: o.rotation_euler.y = 2.6*max(0, u-.45)
    elif ad == 'yuz':
        a = ys(u/3); mod('sabah', 'altin', .35+.4*a); goster(DEDE[0], DGM); dugme_tak(.95); CAME.default_value = 1.5; YZIE.default_value = 1.6; otur(DEDE, KOL1, t); g_ = ys((u-1.5)/.5); DEDE[1].rotation_euler = (.2-.16*ys(u/1.2), .05*math.sin(u*4.2)*g_, .32)
        yuz(DEDE, 'kapali' if .55 < u < .68 or 1.0 < u < 1.1 else ('mutlu' if u > 1.75 else 'acik'), 'gul' if u > 1.45 else 'uz')
        for q in (-1, 1): DEDE[2][q].rotation_euler = (-.75, -q*.06, 0)
        d = cl((u-1.0)/1.9); DAM.hide_render = u < .9; x = .66+.1*d; z = -.12-.62*d; DAM.location = (x, -math.sqrt(max(0,1.5**2-x*x-(z/.97)**2))*.95-.06-.03*(d < .5), z); s_ = ys((u-.9)/.3); DAM.scale = (s_,)*3
    else:
        mod('altin'); goster(DEDE[0], DENIZ[0], DGM); dugme_tak(.95); CAME.default_value = 1.5; YZIE.default_value = 1.6; yuz(DEDE, 'mutlu', 'gul'); yuz(DENIZ, 'mutlu' if u > 1.9 or (u % 1.7) < .1 else 'acik', 'gul')
        k = ys((u-1.0)/.9); v = max(0, u-1.9); a = -.32-2*math.pi*float(np.interp(v, DV, DH)); m = (0,-5.2,.12)
        dans_poz(DEDE, DENIZ, m, a, u, 3.0, .3)
        if k < 1:                                   # dede elini uzatır, Deniz sekerek gelir
            A, B, K, Y = DENIZ; son_ = A.location.copy(); bas_ = Vector((4.9,-6.0,.12)); A.location = bas_.lerp(son_, k); A.location.z += .55*abs(math.sin(k*math.pi*2)); e = ys(u/.7)
            DEDE[2][-1].rotation_euler = (-1.12*k-.05, 0, 0); DEDE[2][1].rotation_euler = (-1.45*e*(1-k)-1.12*k, 0, 0)
            for q in (-1, 1): K[q].rotation_euler = (-1.95*ys((k-.35)/.65), 0, 0)
        for P in (DEDE, DENIZ): P[1].rotation_euler = (.16 if P is DEDE else -.2, .07*math.sin(u*math.pi*2/1.5), 0)
        for o in MAKR: o.rotation_euler.y = 2.6*t
    for k, v in kG.items(): kes(k, v)
    hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); kamera((hx,hy,hz_), H, az, el_, fs, f); bpy.context.view_layer.update()

import addon_utils; addon_utils.enable('cycles')
sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = 12; c.use_adaptive_sampling = True; c.adaptive_threshold = .07
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 64
c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; sc.render.use_persistent_data = True
sc.render.resolution_x, sc.render.resolution_y = 720, 1280; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 96; sc.view_settings.view_transform = 'Khronos PBR Neutral'
sc.render.resolution_percentage = int(os.environ.get('RD_OLCEK', 100))
if FOTO:
    durum(0); mod('sabah')
    for o in (SAL, RAD, DEDE[0], DENIZ[0], YAZ, YMA, DGM, HOL): gorunur(o, False)
    for o, *_ in ZER: o.hide_render = True
    FON = mat('fon', '#B9A98C', 0, .9); kutu(FON, (80,.5,60), (0,8,20), bev=0); kutu(FON, (80,40,1), (0,-6,-.5), bev=0)
    for P in (NINE, GENC): gorunur(P[0], True); yuz(P, 'mutlu', 'gul')
    dans_poz(GENC, NINE, (0,-3,0), -.32, .38, 3.35)
    for q in (-1, 1): GENC[2][q].rotation_euler = (-1.35, 0, 0); NINE[2][q].rotation_euler = (-1.6, 0, 0)
    GENC[1].rotation_euler = (.1,0,-.35); NINE[1].rotation_euler = (-.08,0,.35)
    bpy.context.view_layer.update(); kamera((0,-3,4.3), 10.4, 0, 3); sc.render.resolution_x, sc.render.resolution_y = 740, 950; c.samples = 48; y = os.path.join(DOK, 'foto.png'); sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = y; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(y); W, H = im.size; a = np.array(im.pixels[:]).reshape(H, W, 4); g = a[..., :3] @ np.array([.3,.59,.11]); g = np.clip((g-np.percentile(g,1))/(np.percentile(g,99)-np.percentile(g,1)), 0, 1)
    yy, xx = np.mgrid[0:H, 0:W]; vin = 1-.45*np.clip(((xx/W-.5)**2+(yy/H-.5)**2)*2, 0, 1)**1.2; g = (.12+.83*g)*vin; a[..., :3] = np.stack([g*1.0+.03, g*.86+.015, g*.64], -1).clip(0, 1); im.pixels = a.ravel(); im.filepath_raw = y; im.file_format = 'PNG'; im.save()
else:
    os.makedirs(OUT, exist_ok=True)
    for i in ([int(k) for k in sys.argv[3].split(',')] if len(sys.argv) > 3 else range(N)):
        y = os.path.join(OUT, f'{i:05d}.jpg')
        if len(sys.argv) <= 3 and os.path.exists(y): continue
        durum(i); sc.render.filepath = y; bpy.ops.render.render(write_still=True)
