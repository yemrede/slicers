"""3B bilgi videolarının modelleri (mm). Kullanım: python bilgi_model.py <font_klasörü> <stl_klasörü>
robot: kolları açık robot (destek ister) · saksi: köşeli saksı · aski: kulaklık askısı (dik ve yan) · altlik: yuvarlak bardak altlığı · vazo: burgulu vazo (dolu gövde; vazo modu bunun dışını basar)."""
from ortak import *
C = sys.argv[2]; os.makedirs(C, exist_ok=True); M = mat('m', '#FFFFFF')
def yaz_stl(L, ad, rot=None):
    o = birles(L, ad)
    if rot: o.data.transform(Euler(rot).to_matrix().to_4x4())
    v = np.array([p.co for p in o.data.vertices]); o.data.transform(Matrix.Translation((0,0,-v[:,2].min()))); me = o.data; me.calc_loop_triangles()
    V = np.array([p.co for p in me.vertices], np.float32); F = np.array([t.vertices[:] for t in me.loop_triangles]); T = V[F]; n = np.cross(T[:,1]-T[:,0], T[:,2]-T[:,0]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
    d = np.zeros(len(F), dtype=[('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]); d['n'] = n; d['v'] = T
    with open(os.path.join(C, ad+'.stl'), 'wb') as f: f.write(b'\0'*80+np.uint32(len(F)).tobytes()+d.tobytes())
    print(ad, V.min(0).round(1), V.max(0).round(1), len(F))
def kesit(R, Z, n, don=0.):                                   # R(a, z) yarıçapıyla kapalı gövde; Z: yükseklikler
    A = np.linspace(0, 2*np.pi, n, endpoint=False); v = [(R(a, z)*math.cos(a+don*z), R(a, z)*math.sin(a+don*z), z) for z in Z for a in A]; k = len(Z); f = [(i*n+j, i*n+(j+1)%n, (i+1)*n+(j+1)%n, (i+1)*n+j) for i in range(k-1) for j in range(n)]
    v += [(0,0,Z[0]), (0,0,Z[-1])]; f += [((j+1)%n, j, k*n) for j in range(n)]+[((k-1)*n+j, (k-1)*n+(j+1)%n, k*n+1) for j in range(n)]
    me = bpy.data.meshes.new('k'); me.from_pydata(v, [], f); o = bpy.data.objects.new('k', me); sc.collection.objects.link(o); me.materials.append(M); return o
def cevrik(o):                                                # içi boşaltmak için yüzleri ters çevirir (iç kabuk)
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); return o
# robot: gövde, kafa, iki yana açık kollar
yaz_stl([kutu(M, (18,14,17), (0,0,17.5), bev=3), kutu(M, (20,16,15), (0,0,35), bev=4), kutu(M, (7.5,10,10), (-5,0,5), bev=1.6), kutu(M, (7.5,10,10), (5,0,5), bev=1.6), koni(M, 1.3, 1.3, 6, (0,0,44), v=24), kure(M, 2.6, (0,0,48), seg=24)]
        + [kutu(M, (18,7,6), (s*16,0,21), bev=.9) for s in (-1,1)] + [kutu(M, (8.4,8.4,8.4), (s*25.5,0,21.4), bev=1.6) for s in (-1,1)]
        + [koni(M, 2.6, 2.6, 2.4, (s*4.4,-8,36.5), (math.pi/2,0,0), v=32) for s in (-1,1)], 'robot')
# saksı: 10 köşeli, yukarı açılan gövde; duvar 2,4 mm
R = lambda a, z: (25+9*(z/62)**.8)*(1+.035*abs(math.cos(5*a)))
yaz_stl([kesit(R, [62*i/40 for i in range(41)], 120), cevrik(kesit(lambda a, z: R(a, z)-2.6, [3]+[3+59.02*i/40 for i in range(1, 41)], 120))], 'saksi')
# askı: duvara vidalanan kulaklık askısı (yan profil, 22 mm geniş)
P_ = [(0,0),(6,0),(6,34),(34,34),(38,37),(40,43),(38,49),(33.5,50),(33,46),(34.4,42.5),(31,40),(6,40),(6,70),(0,70)]
def profil(P, w):
    me = bpy.data.meshes.new('pr'); o = bpy.data.objects.new('pr', me); sc.collection.objects.link(o); bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x,-w/2,z)) for x, z in P]); r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0,w,0), verts=[q for q in r['geom'] if isinstance(q, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.to_mesh(me); bm.free(); me.materials.append(M); return o
yaz_stl([profil(P_, 22)], 'aski_dik'); yaz_stl([profil(P_, 22)], 'aski_yan', (math.pi/2,0,0))
# altlık: 80 mm çap, 5 mm
yaz_stl([torna(M, [(0,0),(39,0),(40,1),(40,4.2),(39.2,5),(0,5)], 120)], 'altlik')
# vazo: burgulu, 8 dilimli, 90 mm
RV = lambda a, z: (17+9*math.sin(math.pi*(z/90)*.86+.35))*(1+.07*math.cos(8*a))
yaz_stl([kesit(RV, [90*i/90 for i in range(91)], 192, .012)], 'vazo')
# içi boş vazo: 2 mm duvar, 2 mm taban (normal baskı karşılaştırması)
yaz_stl([kesit(RV, [90*i/90 for i in range(91)], 192, .012), cevrik(kesit(lambda a, z: RV(a, z)-2, [2]+[2+88.02*i/88 for i in range(1, 89)], 192, .012))], 'vazo_bos')
