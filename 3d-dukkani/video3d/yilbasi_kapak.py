"""Her Şey Bir Çizimle Başladı (yılbaşı filmi) kapağı: python yilbasi_kapak.py <doku_klasörü> <çıktı_klasörü> [ölçek%]
Çıktı: sahne.png (1080x1920) ve goz.png (başlıktaki i noktası: canavarın gözü, saydam). Sonra yilbasi_kapak.js yazıyı ekler."""
import sys, os
kod = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yilbasi.py'), encoding='utf8').read().split('\nif AILE:')[0]
OLC = int(sys.argv[3]) if len(sys.argv) > 3 else 100
exec(kod); os.makedirs(OUT, exist_ok=True)
durum(int(29*FPS))
for A in (SAB, LAM, EJ, LIT, YAZ, NZ): gorunur(A, False)
for A in (ODA, CAN, ANNE[0], BABA[0], ADA[0], P1, P2): gorunur(A, True)
# pencere sağa, ay görünür yere; çizim tabelanın solunda, açıkta
for o in ODA.children:
    if o.name.startswith('pencere') or any(m and m.name.startswith('gece') for m in o.data.materials): o.location.x += 2.3
AY.name = 'ay'
for o in ODA.children:
    if any(m and m.name == 'ay' for m in o.data.materials): o.location = (-2.3, 0, -6.4)
for o, *_ in KAR: o.location.x += 2.3
KAG.location = (-5.75, YD-.12, 13.6); KAG.scale = (.57,)*3; KAG.rotation_euler = (0,-.05,0)
TOP = 3.15; kutu(AH, (15,5,.7), (0,-4.2,TOP-.35), bev=.15); kutu(AH, (13.6,4.2,3), (0,-4.2,1.2), bev=.1)
for P, loc, boy, rz, b in ((BABA, (-3.4,1.2,2.5), 1.12, .16, (.1,.12,.12)), (ANNE, (3.4,1.2,2.45), 1.1, -.16, (.1,-.13,-.12)), (ADA, (0,-.7,2.1), .92, 0, (.06,.06,0))):
    A, B, K = P; A.location = loc; A.scale = (boy,)*3; A.rotation_euler = (0,0,rz); B.rotation_euler = b
    for q in (-1, 1): K[q].rotation_euler = (-.55, -q*.1, 0)
for q in (-1, 1): ADA[2][q].rotation_euler = (-1.0, q*.25, 0)
CAN.location = (0,-3.7,TOP); CAN.scale = (.37,)*3; CAN.rotation_euler = (0,0,.06); KOL[1].rotation_euler = (0,-.25,0); KOL[-1].rotation_euler = (0,.25,0)
for P, x, rz in ((P1,-4.05,.22), (P2,4.0,-.2)): P.location = (x,-4.0,TOP); P.scale = (.62,)*3; P.rotation_euler = (0,0,rz)
me = bpy.data.objects['ada_b'].data; bm = bmesh.new(); bm.from_mesh(me)      # açık ağız yerine gülümseme
bmesh.ops.delete(bm, geom=[v for v in bm.verts if abs((v.co.x/.3)**2+((v.co.y+1.24)/.15)**2+((v.co.z+.62)/.216)**2-1) < .02 and all(me.materials[f.material_index].name.startswith('agiz') for f in v.link_faces)], context='VERTS'); bm.to_mesh(me); bm.free()
# havada süzülen basılmış yıldızlar ve kalpler
def sekil(m, pts, der=.22):
    cu = bpy.data.curves.new('s', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = der; cu.bevel_depth = .09; cu.bevel_resolution = 4; sp = cu.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u = True
    for q, a in zip(sp.points, pts): q.co = (*a, 0, 1)
    o = bpy.data.objects.new('s', cu); sc.collection.objects.link(o); cu.materials.append(m); return o
KP = [(.0625*16*math.sin(a)**3, .0625*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))) for a in np.concatenate([np.linspace(.42, math.pi-.3, 36), np.linspace(math.pi+.3, 2*math.pi-.42, 36)])]
YP = [((1.0 if k%2 == 0 else .52)*math.sin(k*math.pi/5), (1.0 if k%2 == 0 else .52)*math.cos(k*math.pi/5)) for k in range(10)]
TM = mat('s_tur', '#F2701F', 0, .3, em='#F2701F', guc=.2, Coat_Weight=.5); SM_ = mat('s_sari', '#FFC24A', 0, .35, em='#FFB648', guc=.35); YM_ = mat('s_yes', '#2FBFA3', 0, .35, em='#2FBFA3', guc=.15)
for m, p, (x, y_, z), s, rz, ry in ((SM_,YP,(0,1,11.0),.46,-.12,.15),(YM_,KP,(-1.75,0,11.3),.24,-.25,.2),(TM,KP,(1.75,0,11.25),.22,.25,-.2),(TM,YP,(-5.3,-2,7.2),.3,.25,.3),(SM_,YP,(5.4,-1,9.9),.3,.3,-.2),(TM,KP,(5.3,-2,7.0),.32,-.22,-.3)):
    o = sekil(m, p); o.location = (x,y_,z); o.scale = (s*1.2,)*3; o.rotation_euler = Euler((math.pi/2, rz, ry), 'XYZ')
isik(4600, 3000, 1700, 1300, .6, 260, (0,-7.5,7.2)); nk.color = srgb('#FFC98A')[:3]
kamera((0,-1.5,6.04), 23.5, 0, 3)
for d in DISK: d.rotation_euler = (math.pi/2,0,0)
c.samples = 96 if OLC == 100 else 24; c.adaptive_threshold = .02; c.denoising_quality = 'HIGH'; c.denoising_prefilter = 'ACCURATE'
sc.render.image_settings.file_format = 'PNG'; sc.render.resolution_percentage = OLC
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.filepath = os.path.join(OUT, 'sahne.png'); bpy.ops.render.render(write_still=True)
# başlıktaki göz
for o in sc.objects:
    if o.type in ('MESH', 'CURVE'): o.hide_render = True
GZ = mat('gz', '#2FBFA3', 0, .35, em='#2FBFA3', guc=.25)
kure(GZ, 1.0, (0,.3,5), (1,.6,1), seg=64); kure(BEYAZ, .78, (0,-.25,5), (1,.55,1), seg=64); kure(SIYAH, .42, (.08,-.6,5), (1,.4,1), seg=48); kure(BEYAZ, .13, (.24,-.8,5.17), seg=24)
kamera((0,0,5), 2.3, 0, 0); cd.clip_start = .01; isik(4200, 0, 2600, 0, .9)
sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'
sc.render.resolution_x = sc.render.resolution_y = 400; sc.render.filepath = os.path.join(OUT, 'goz.png'); bpy.ops.render.render(write_still=True)
