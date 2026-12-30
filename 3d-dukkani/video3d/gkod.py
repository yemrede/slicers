"""G-kodundaki takım yolunu gerçek ekstrüzyon çizgileri olarak 3B ağa çevirir (bilgi videoları). 1 sahne birimi = 10 mm.
yukle(dosya) -> [(tür, z, yükseklik, Nx2 nokta, genişlik)]; ag(yollar, tür süzgeci, kesme) -> tek nesne."""
from film import *
TUR_ = {'External perimeter':'dis','Overhang perimeter':'dis','Perimeter':'ic','Internal infill':'dolgu','Solid infill':'kati','Top solid infill':'ust','Bridge infill':'kati','Gap fill':'ic','Support material':'destek','Support material interface':'arayuz'}
def yukle(f, tol=.025):
    x = y = z = e = 0.; h = .2; w = .45; tur = None; Y = []; cur = []; zs = []; rel = False
    def bitir():
        nonlocal cur, zs
        if len(cur) > 1 and tur: Y.append((tur, np.array(zs), h, sade(np.array(cur), np.array(zs), tol), w))
        cur, zs = [], []
    def sade(P, Z, t):                                          # aynı doğrultudaki ara noktaları atar
        k = [0]
        for i in range(1, len(P)-1):
            a, b, c = P[k[-1]], P[i], P[i+1]; d = c-a; L = np.hypot(*d)
            if L < 1e-6 or abs((b-a)[0]*d[1]-(b-a)[1]*d[0])/L > t or np.hypot(*(c-a)) > 6: k.append(i)
        k.append(len(P)-1); return np.column_stack([P[k], Z[k]])
    for s in open(f):
        if s[0] == ';':
            if s.startswith(';TYPE:'): bitir(); tur = TUR_.get(s[6:].strip())
            elif s.startswith(';WIDTH:'): bitir(); w = float(s[7:])
            elif s.startswith(';HEIGHT:'): h = float(s[8:])
            elif s.startswith(';LAYER_CHANGE'): pass
            continue
        if s.startswith('M83'): rel = True
        if s.startswith('G92'): e = 0.; continue
        if not s.startswith('G1 '): continue
        nx, ny, ne = x, y, None
        for q in s.split(';')[0].split()[1:]:
            v = q[1:]
            if q[0] == 'X': nx = float(v)
            elif q[0] == 'Y': ny = float(v)
            elif q[0] == 'Z': z = float(v)
            elif q[0] == 'E': ne = float(v)
        d = 0 if ne is None else (ne if rel else ne-e); hareket = nx != x or ny != y
        if hareket and d > 1e-7:
            if not cur: cur, zs = [(x, y)], [z]
            cur.append((nx, ny)); zs.append(z)
        elif hareket: bitir()
        if ne is not None: e = ne
        x, y = nx, ny
    bitir(); return Y
KES8 = [(-.5,-.18),(-.5,.18),(-.3,.5),(.3,.5),(.5,.18),(.5,-.18),(.3,-.5),(-.3,-.5)]
def kirp(P, k):                                                 # yolu düzlemle keser: n.p <= c kalır
    n, c = np.array(k[0], float), k[1]; s = P[:,:len(n)]@n-c; R = []; cur = []
    for i in range(len(P)):
        if i and (s[i-1] <= 0) != (s[i] <= 0): q = P[i-1]+(P[i]-P[i-1])*(s[i-1]/(s[i-1]-s[i])); cur.append(q); 
        if i and s[i-1] <= 0 and s[i] > 0: R.append(np.array(cur)); cur = []
        if s[i] <= 0: cur.append(P[i])
    if len(cur) > 1: R.append(np.array(cur))
    return [r for r in R if len(r) > 1]
def ag(Y, turler, m, mer=(110,110), kesme=None, ad='gk', z0=-1, z1=1e9, sis=1.02, olc=.1, seyrek=1):
    """seçilen türleri sweep edilmiş çizgi olarak birleştirir. m: malzeme ya da {tür: malzeme}; kesme: [((nx,ny),c)] mm (model merkezine göre)"""
    V, F, MI, YL = [], [], [], []; nv = 0; yol = 0.; ms = m if isinstance(m, dict) else {t: m for t in turler}; ml = list(dict.fromkeys(ms.values())); K = np.array(KES8); q8 = len(K)
    for tur, _, h, P, w in Y:
        if tur not in turler or not z0 <= P[0,2] <= z1: continue
        P = P-np.array([mer[0], mer[1], 0]); L = [P]
        for k in (kesme or []): L = [r for p in L for r in kirp(p, k)]
        for p in L:
            d = np.diff(p[:,:2], axis=0); l = np.hypot(d[:,0], d[:,1]); ok = np.r_[True, l > 1e-5]; p = p[ok]
            if len(p) < 2: continue
            d = np.diff(p[:,:2], axis=0); d /= np.hypot(d[:,0], d[:,1])[:,None]; kap = np.allclose(p[0], p[-1], atol=.02) and len(p) > 3
            a = np.vstack([d[-1:] if kap else d[:1], d]); b = np.vstack([d, d[:1] if kap else d[-1:]]); t = a+b; g = np.hypot(t[:,0], t[:,1]); ters = g < .35; t[ters] = b[ters]; g = np.hypot(t[:,0], t[:,1]); t /= g[:,None]
            uz = np.clip(1/np.maximum((t*b).sum(1), .5), 1, 1.6); nn = np.column_stack([-t[:,1], t[:,0]])*uz[:,None]
            hh = h*sis; ww = w*sis; r = np.empty((len(p), q8, 3)); r[:,:,:2] = p[:,None,:2]+nn[:,None,:]*(K[None,:,0:1]*ww); r[:,:,2] = p[:,None,2]-h/2+K[None,:,1]*hh; V.append(r.reshape(-1,3)); n = len(p); yy = yol+np.r_[0, np.cumsum(np.hypot(*np.diff(p[:,:2], axis=0).T))]; yol = yy[-1]; YL.append(np.repeat(yy, q8))
            i = np.arange(n-1)[:,None]*q8+nv; j = np.arange(q8)[None]; j2 = (j+1) % q8; f = np.stack([i+j, i+j2, i+q8+j2, i+q8+j], -1).reshape(-1,4); F.append(f); c = 0
            uc = [[nv+0,nv+1,nv+2,nv+3],[nv+0,nv+3,nv+4,nv+7],[nv+4,nv+5,nv+6,nv+7]]; e = nv+(n-1)*q8; F.append(np.array(uc)[:,::-1]); F.append(np.array(uc)-nv+e); c = 6
            MI.append(np.full(len(f)+c, ml.index(ms[tur]), np.int32)); nv += n*q8
    V = np.vstack(V)*olc; F = np.vstack(F); me = bpy.data.meshes.new(ad); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.astype(np.int32).ravel())
    me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, 4, dtype=np.int32)); me.update(calc_edges=True)
    for x in ml: me.materials.append(x)
    me.polygons.foreach_set('material_index', np.concatenate(MI)); at_ = me.attributes.new('yol', 'FLOAT', 'POINT'); at_.data.foreach_set('value', (np.concatenate(YL)/yol).astype(np.float32)); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(50)); o = bpy.data.objects.new(ad, me); sc.collection.objects.link(o); return o

def pla(ad, col, kes=None, rough=.36, seffaf=0.):               # filament malzemesi; kes: 'z' (dünya yüksekliği) ya da 'yol' (takım yolu oranı) -> (malzeme, eşik)
    m = mat(ad, col, 0, rough, Coat_Weight=.18, Coat_Roughness=.3); nt = m.node_tree; L = nt.links; nn = nt.nodes.new; p = nt.nodes['Principled BSDF']
    if not kes: return m
    gt = nn('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 999
    if kes == 'z': ge = nn('ShaderNodeNewGeometry'); s = nn('ShaderNodeSeparateXYZ'); L.new(ge.outputs['Position'], s.inputs[0]); L.new(s.outputs[2], gt.inputs[0])
    else: a = nn('ShaderNodeAttribute'); a.attribute_name = 'yol'; L.new(a.outputs['Fac'], gt.inputs[0])
    tr = nn('ShaderNodeBsdfTransparent'); mx = nn('ShaderNodeMixShader'); L.new(gt.outputs[0], mx.inputs[0]); L.new(p.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], nt.nodes['Material Output'].inputs[0]); return m, gt.inputs[1]
