"""Kilim motifli masaüstü tütsülük ve kalemlik (satıştaki ürün, fotoğraflardan modellendi), tütsü dumanı ve duvar kilimi.
from tutsuluk import *  ->  U = urun('ad'): U['kok'], U['cubuk'], U['kalem'], U['rulo'], U['kor'] (kor parlaklığı); yerel boy 9.6, ön yüz -y, taban z=0.
"""
from film import *
K_KRM, K_KRE, K_KAH, K_SYH = '#A31A26', '#F3EADB', '#8F5F42', '#2A2321'
def yay(cx, cz, r, a0, a1, n=10): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*k/n)), cz+r*math.sin(math.radians(a0+(a1-a0)*k/n))) for k in range(n+1)]
def profil(m, P, y0, y1, bev=.05): return uygula(plaka(m, P, y1-y0, 0, bev), DIK, (0,y1,0))      # xz çokgenini y0..y1 arasında uzatır
def kareler(m, R, y0, y1):                                    # xz dikdörtgenlerinden tek ağ (motif kabartması)
    v, f = [], []
    for x0, z0, x1, z1 in R:
        q = len(v); v += [(x,y,z) for y in (y0,y1) for x, z in ((x0,z0),(x1,z0),(x1,z1),(x0,z1))]; f += [tuple(q+i for i in t) for t in ((0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0))]
    me = bpy.data.meshes.new('kr'); me.from_pydata(v, [], f); me.materials.append(m); me.update(); o = bpy.data.objects.new('kr', me); sc.collection.objects.link(o); return o
def satir(cx, cz, n, h): return [(cx-(n-abs(j)+.5)*h, cz+(j-.5)*h, cx+(n-abs(j)+.5)*h, cz+(j+.5)*h) for j in range(-n, n+1)]
def motif(R, cx, cz, n, h, renk):                             # iç içe basamaklı baklava; R: renk -> dikdörtgenler
    for k, c in enumerate(renk):
        if n-2*k >= 0: R[c] += satir(cx, cz, n-2*k, h)
def tirtik(ad, col):                                          # ürünün tırtıklı (fuzzy) yan yüzü, üstler düz katman izli
    m = mat(ad, col, 0, .62); nt = m.node_tree; L = nt.links; nn = nt.nodes.new; p = nt.nodes['Principled BSDF']; tc = nn('ShaderNodeTexCoord'); mp = nn('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2.2,2.2,13); no = nn('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 2.4; no.inputs['Detail'].default_value = 3
    bu = nn('ShaderNodeBump'); bu.inputs['Distance'].default_value = .10; ge = nn('ShaderNodeNewGeometry'); s = nn('ShaderNodeSeparateXYZ'); mr = nn('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .86; mr.inputs['From Max'].default_value = .97; mr.inputs['To Min'].default_value = .85; mr.inputs['To Max'].default_value = .05
    for a, b in ((tc.outputs['Object'], mp.inputs[0]), (mp.outputs[0], no.inputs['Vector']), (no.outputs[0], bu.inputs['Height']), (ge.outputs['True Normal'], s.inputs[0]), (s.outputs[2], mr.inputs['Value']), (mr.outputs[0], bu.inputs['Strength']), (bu.outputs[0], p.inputs['Normal'])): L.new(a, b)
    return m
def oy(o, kesen):                                             # boolean çıkarma
    md = o.modifiers.new('b', 'BOOLEAN'); md.object = kesen; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'; bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(kesen); o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(40)); return o
def urun(ad):
    A = bos(ad); TR = tirtik(ad+'_t', K_KAH); DZ = baski(ad+'_d', K_KAH, None, .5, lh=.07); M = {c: baski(f'{ad}_m{k}', c, None, .5, lh=.05) for k, c in enumerate((K_KRE, K_KAH, K_SYH))}; KR = baski(ad+'_k', K_KRM, None, .42, lh=.07)
    L_ = profil(TR, [(1.2,0),(1.2,4.6)]+yay(-.05,3.65,.95,90,180)+yay(-1.9,2.25,.9,0,-90)+yay(-3.9,.85,.5,90,180)+yay(-3.9,.5,.5,180,270), -2.0, 2.0, .06)
    oy(L_, kure(DZ, 1, (-2.55,0,1.42), (1.28,1.5,.62), seg=48)); g = [L_, tor(DZ, 1, .05, (0,0,0), seg=64), koni(DZ, .34, .24, .42, (-2.55,0,.98), v=32), tor(DZ, .27, .035, (-2.55,0,1.02), seg=28)]
    uygula(g[1]); g[1].data.transform(Matrix.Translation((-2.55,0,1.36)) @ Matrix.Diagonal((1.27,1.48,1,1)))
    kn = lambda r, e: [(1.2,0)]+yay(5.2-r+e,r-e,r,-90,0)+yay(5.2-r+e,4.6-r+e,r,0,90)+[(1.2,4.6+e)]
    H = profil(DZ, kn(.55,0), -1.86, 1.86, .03); g.append(oy(H, kutu(DZ, (2.9,2.9,4.6), (3.2,0,2.75), bev=.06)))
    g += [profil(KR, kn(.55,.05), y0, y1, .04) for y0, y1 in ((-2.06,-1.84),(1.84,2.06))]; R = {c: [] for c in M}; UC = (K_KRE, K_KAH, K_SYH); X = 3.42
    for z in (.92,2.3,3.68): motif(R, X, z, 6, .1, UC); motif(R, 1.98, z+.0, 4, .078, UC); motif(R, 4.78, z-.12, 4, .078, UC)
    for z in (1.61,2.99): R[K_KAH] += satir(X, z, 1, .11); motif(R, 2.50, z-.02, 3, .085, (K_KAH, K_SYH)); motif(R, 4.34, z-.06, 3, .085, (K_KAH, K_SYH)); R[K_KAH] += satir(1.84, z, 1, .085)+satir(4.95, z-.10, 1, .085)
    for x, z in ((2.72,4.30),(4.22,4.24),(2.72,.30),(4.22,.26)): R[K_KAH] += satir(x, z, 1, .085)
    for c, k in zip(UC, (.07,.10,.13)): g.append(kareler(M[c], R[c], -2.06-k, -2.0))
    g.append(kareler(M[K_KRE], [(1.14+.13*[0,1,2,1][j % 4]-.13, j*.2875, 1.14+.13*[0,1,2,1][j % 4]+.13, (j+1)*.2875+.001) for j in range(16)], -2.14, -2.0))
    # sağ yüz: aynı motif, x ekseni y'ye döner
    g.append(kutu(KR, (.06,2.9,3.5), (5.22,0,2.3), bev=.02)); R2 = {c: [] for c in M}
    for z in (.98,2.3,3.62): motif(R2, 0, z, 5, .1, UC)
    for z in (1.64,2.96): R2[K_KAH] += satir(0, z, 1, .1); motif(R2, -.98, z, 3, .09, (K_KAH, K_SYH)); motif(R2, .98, z, 3, .09, (K_KAH, K_SYH))
    for c, k in zip(UC, (.05,.08,.11)): o = kareler(M[c], R2[c], -k, .02); o.data.transform(Matrix.Translation((5.25,0,0)) @ Matrix.Rotation(PI/2, 4, 'Z')); g.append(o)
    birles(g, ad+'_g', A); C = bos(ad+'_cubuk', A, (-2.55,0,1.0)); KOR = mat(ad+'_kor', '#5A4A42', 0, .9, em='#FF6A24', guc=0); birles([koni(mat(ad+'_cb', '#D9A860', 0, .7), .045, .045, 1.3, (0,0,.65), v=12), koni(mat(ad+'_tt', '#8A5A2E', 0, .95), .085, .085, 2.9, (0,0,2.6), v=16), koni(KOR, .088, .08, .16, (0,0,4.1), v=16), kure(KOR, .085, (0,0,4.18), seg=14)], ad+'_cb', C); C.rotation_euler = (.02,-.07,0)
    KL = bos(ad+'_kalem', A, (3.2,0,.5)); BY, SY = mat(ad+'_by', '#F2EFE8', 0, .3), mat(ad+'_sy', '#1D1D20', 0, .35)
    for x, y, c, rx, ry, h in ((-.75,.25,BY,.05,-.14,6.2),(-.05,-.35,SY,-.04,-.03,6.0),(.55,.35,SY,.05,.16,5.8)): o = birles([koni(c, .2, .2, h, (0,0,h/2), v=24), koni(KROM if c is SY else c, .2, .17, .22, (0,0,h+.1), v=24), kutu(KROM if c is SY else c, (.09,.06,1.5), (0,-.25,h-.7), bev=.02), kutu(KROM if c is SY else c, (.09,.2,.1), (0,-.18,h+.02), bev=.02)], 'kal', KL, (x,y,0)); o.rotation_euler = (rx,ry,0)
    RL = bos(ad+'_rulo', A, (3.2,-.1,2.6)); KG = mat(ad+'_kg', '#FBF4E2', 0, .85); birles([koni(KG, .34, .34, 4.2, (0,0,1.6), v=32), tor(mat(ad+'_ip', K_KRM, 0, .8), .35, .05, (0,0,2.2), seg=28), kure(mat(ad+'_ip2', K_KRM, 0, .8), .13, (0,-.38,2.2), seg=14)], ad+'_rl', RL); RL.rotation_euler = (.03,.10,0)
    return dict(kok=A, cubuk=C, kalem=KL, rulo=RL, kor=GUC(KOR))
def uc(U): return U['cubuk'].matrix_world @ Vector((0,0,4.2)) # tütsünün yanan ucu (dünya)
# ---------- duman: kameraya dönük, kenarları yumuşak şerit (xz düzleminde)
def duman_mat(ad, renk='#EAF0FF'):                            # u: enine (-1..1), v: boyuna; dönen: (güç, kayma, büyüme)
    m = bpy.data.materials.new(ad); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); nn = nt.nodes.new; L = nt.links
    def M(op, a, b=None, c=None):
        q = nn('ShaderNodeMath'); q.operation = op
        for i, x in enumerate((a, b, c)):
            if x is None: continue
            if isinstance(x, (int, float)): q.inputs[i].default_value = x
            else: L.new(x, q.inputs[i])
        return q
    uv = nn('ShaderNodeUVMap'); s = nn('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0], s.inputs[0]); u, v = s.outputs[0], s.outputs[1]
    ke = M('POWER', M('SUBTRACT', 1, M('MULTIPLY', M('SUBTRACT', M('MULTIPLY', u, 2).outputs[0], 1).outputs[0], M('SUBTRACT', M('MULTIPLY', u, 2).outputs[0], 1).outputs[0]).outputs[0]).outputs[0], 1.8)
    ky = M('SUBTRACT', M('MULTIPLY', v, 5).outputs[0], 0.); cx = nn('ShaderNodeCombineXYZ'); L.new(M('MULTIPLY', u, 2.3).outputs[0], cx.inputs[0]); L.new(ky.outputs[0], cx.inputs[1]); no = nn('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1.5; no.inputs['Detail'].default_value = 2; L.new(cx.outputs[0], no.inputs['Vector'])
    nz = M('MULTIPLY_ADD', no.outputs[0], 1.7, -.15); so = nn('ShaderNodeMapRange'); so.interpolation_type = 'SMOOTHSTEP'; L.new(v, so.inputs['Value']); so.inputs['From Min'].default_value = .5; so.inputs['From Max'].default_value = 1; so.inputs['To Min'].default_value = 1; so.inputs['To Max'].default_value = 0
    bu = nn('ShaderNodeMapRange'); bu.interpolation_type = 'SMOOTHSTEP'; df = M('SUBTRACT', 1.1, v); L.new(df.outputs[0], bu.inputs['Value']); bu.inputs['From Min'].default_value = 0; bu.inputs['From Max'].default_value = .1; bu.inputs['To Min'].default_value = 0; bu.inputs['To Max'].default_value = 1
    g = M('MULTIPLY', M('MULTIPLY', ke.outputs[0], nz.outputs[0]).outputs[0], M('MULTIPLY', so.outputs[0], bu.outputs[0]).outputs[0]); g2 = M('MULTIPLY', g.outputs[0], 1.)
    em = nn('ShaderNodeEmission'); em.inputs[0].default_value = srgb(renk); em.inputs[1].default_value = 1.; tr = nn('ShaderNodeBsdfTransparent'); mx = nn('ShaderNodeMixShader'); cl_ = M('MINIMUM', g2.outputs[0], .92); o = nn('ShaderNodeOutputMaterial'); L.new(cl_.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0])
    return m, g2.inputs[1], ky.inputs[1], df.inputs[0], so.inputs['To Max'], em.inputs[1]
class Serit:
    K, E = 90, 7
    def __init__(s, ad, son_=0.):                             # son_: üst ucun sönmeden kalan gücü (kalp için 1)
        s.m, s.g, s.kay, s.b, t_, s.em = duman_mat(ad); t_.default_value = son_; s.us = t_; K, E = s.K, s.E; me = bpy.data.meshes.new(ad); f = [(i*E+j, i*E+j+1, (i+1)*E+j+1, (i+1)*E+j) for i in range(K-1) for j in range(E-1)]; me.from_pydata([(0,0,0)]*(K*E), [], f); me.materials.append(s.m); l = me.uv_layers.new(name='UVMap')
        for p in me.polygons:
            for li in p.loop_indices: q = me.loops[li].vertex_index; l.data[li].uv = (q % E/(E-1), q//E/(K-1))
        s.o = duz(bpy.data.objects.new(ad, me)); sc.collection.objects.link(s.o)
    def koy(s, P, w, y, t, guc=1., bu=1.):                    # P: (K,2) merkez çizgi, w: yarı en
        P = np.asarray(P, float); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True)+1e-9; n = np.stack([-d[:,1], d[:,0]], 1); e = np.linspace(-1, 1, s.E); V = np.zeros((s.K, s.E, 3)); V[:,:,0] = P[:,0:1]+n[:,0:1]*e[None]*np.asarray(w)[:,None]; V[:,:,2] = P[:,1:2]+n[:,1:2]*e[None]*np.asarray(w)[:,None]; V[:,:,1] = y
        s.o.data.vertices.foreach_set('co', V.reshape(-1).astype(np.float32)); s.o.data.update(); s.g.default_value = guc; s.kay.default_value = t*1.1; s.b.default_value = 1.1*bu; s.o.hide_render = guc < .01 or bu < .01
V_ = np.linspace(0, 1, Serit.K)
def yukselen(p, h, t, f=0., sal=.5, egim=0.):                 # uçtan salınarak yükselen merkez çizgi
    a = sal*V_**1.25; x = a*np.sin(V_*6.5-t*1.9+f)+.35*a*np.sin(V_*13-t*2.7+2*f); return np.stack([p[0]+x-x[0]+egim*V_**1.5, p[2]+V_*h], 1)
def kalp(c, r, s):                                            # yarım kalp: alttan üste (s=±1)
    a = PI*(1-V_); return np.stack([c[0]+s*r*np.sin(a)**3, c[1]+r*.0625*(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a))*1.05], 1)
# ---------- duvar kilimi
def kilim(ad, w, h, ata, loc, hayal=False):                   # hayal: saydamlıktan beliren; ikinci değer görünürlük girdisi
    A = bos(ad, ata, loc); m = resim_mat(ad+'m', os.path.join(DOK, 'kilim.png'), .95); nt = m.node_tree; L = nt.links; nn = nt.nodes.new; p = nt.nodes['Principled BSDF']; tc = nn('ShaderNodeTexCoord'); mp = nn('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (60,160,1); wv = nn('ShaderNodeTexChecker'); wv.inputs['Scale'].default_value = 1; bu = nn('ShaderNodeBump'); bu.inputs['Strength'].default_value = .35; bu.inputs['Distance'].default_value = .02
    for a, b in ((tc.outputs['UV'], mp.inputs[0]), (mp.outputs[0], wv.inputs['Vector']), (wv.outputs['Fac'], bu.inputs['Height']), (bu.outputs[0], p.inputs['Normal'])): L.new(a, b)
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=40, y_subdivisions=40, size=1, rotation=DIK); o = bpy.context.object; o.scale = (w,h,1); o = son(m)
    for v in o.data.vertices: v.co.y = .05*math.sin(v.co.x*2.6+1)*(.4+.6*(.5-v.co.z/h))-.05
    o.data.update(); o.parent = A; gr = [boru(mat(ad+'s', K_KRE, 0, .95), [(x,-.06,-h/2+.03),(x+.03*math.sin(x*9),-.08,-h/2-.42)], .035, 6, False) for x in np.linspace(-w/2+.1, w/2-.1, 22)]; sk = birles(gr, ad+'_sacak', A); AHK = mat(ad+'ah', '#8A5A3C', 0, .5) if hayal else AH; ck = birles([koni(AHK, .1, .1, w+.9, (0,-.05,h/2+.05), (0,PI/2,0), v=18), kure(AHK, .18, (-w/2-.45,-.05,h/2+.05), seg=16), kure(AHK, .18, (w/2+.45,-.05,h/2+.05), seg=16)], ad+'_cub', A); gi = None
    if hayal:
        gs = []
        for q in (m, sk.data.materials[0], AHK):
            t_ = q.node_tree; pr = t_.nodes['Principled BSDF']; pr.inputs['Alpha'].default_value = 0; gs.append(pr.inputs['Alpha'])
        gi = gs
    return A, gi
