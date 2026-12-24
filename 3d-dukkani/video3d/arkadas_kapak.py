"""Ada'nın Yeni Arkadaşı kapak görseli: python arkadas_kapak.py <doku_klasörü> <çıktı_klasörü> [ölçek%]
Çıktı: sahne.png (1080x1920) ve kalp.png (başlıktaki i noktası, saydam). Sonra arkadas_kapak.js yazıyı ekler."""
import sys, os
kod = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arkadas.py'), encoding='utf8').read().split('\nfor i in ([int(k)')[0]
OLC = int(sys.argv[3]) if len(sys.argv) > 3 else 100
exec(kod)
durum(int(40*FPS)); goster(SIN, ADA[0], KER[0], RB, CN); gorunur(YH, False); gorunur(CIFT, True)
MOD['kapak'] = dict(ana=(5000,'#FFD3A0'), dolgu=(1500,'#FFE6CE'), arka=(6200,'#FFC98E'), bg=(.42,'#CFC4C4'), gok=('#FFE3AE','#BFDDF2',1.4)); mod('kapak')
for P, loc, rz, by, bz in ((ADA, (-1.5,.35,2.78), .12, .13, .16), (KER, (1.42,-.35,2.72), -.12, -.15, -.18)):
    P[0].location = loc; P[0].rotation_euler = (0,0,rz); P[1].rotation_euler = (.08,by,bz)
    for q in (-1, 1): P[2][q].rotation_euler = (-.35, -q*.1, 0)
yuz(ADA, 'mutlu', 'gul'); yuz(KER, 'acik', 'gul')
S = 1.66; oyuncak(RB, 1.3, DY-.4, TOP, RS*S, -.04); oyuncak(CN, 1.3-1.6*S, DY-.4, TOP, CS*S, .04); CK[1].rotation_euler = (0,.856,0); RK[-1].rotation_euler = (0,0,0); RK[1].rotation_euler = (0,-.75,0)
CIFT.location.x = .1; CIFT.location.z = 10.9; CIFT.scale = (.84,)*3
for o in list(PK.children): gorunur(o, o.location.x > 5)
# havada süzülen basılmış kalpler ve yıldızlar
def sekil(m, pts, der=.22):
    cu = bpy.data.curves.new('s', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = der; cu.bevel_depth = .09; cu.bevel_resolution = 4; sp = cu.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u = True
    for q, a in zip(sp.points, pts): q.co = (*a, 0, 1)
    o = bpy.data.objects.new('s', cu); sc.collection.objects.link(o); cu.materials.append(m); return o
KP = [(.0625*16*math.sin(a)**3, .0625*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))) for a in np.concatenate([np.linspace(.42, math.pi-.3, 36), np.linspace(math.pi+.3, 2*math.pi-.42, 36)])]   # sivri uçlar atlanır
YP = [((1.0 if k%2 == 0 else .52)*math.sin(k*math.pi/5), (1.0 if k%2 == 0 else .52)*math.cos(k*math.pi/5)) for k in range(10)]
TM = mat('s_tur', '#F2701F', 0, .3, em='#F2701F', guc=.2, Coat_Weight=.5); SM_ = mat('s_sari', '#FFC24A', 0, .35, em='#FFB648', guc=.25); YM = mat('s_yes', '#2FBFA3', 0, .35, em='#2FBFA3', guc=.15)
for m, p, (x, y_, z), s, rz, ry in ((TM,KP,(-3.9,-2,6.6),.36,.25,.3),(SM_,YP,(-4.05,-1.4,8.9),.34,-.2,.3),(YM,KP,(-3.75,-1,11.0),.27,-.25,.2),(YM,YP,(3.95,-2,6.5),.34,.2,-.3),(TM,KP,(4.0,-1.4,8.8),.38,-.22,-.3),(SM_,YP,(3.8,-1,11.1),.28,.3,-.2)):
    o = sekil(m, p); o.location = (x,y_,z); o.scale = (s*1.2,)*3; o.rotation_euler = Euler((math.pi/2, rz, ry), 'XYZ')
for o, *_ in ZER: o.hide_render = o.location.y < 3.2
nk.energy = 130; NOK.location = (0,-7.5,7.5); nk.color = srgb('#FFC98A')[:3]
kamera((0,-1.5,6.04), 23.5, 0, 3, 5.6, (0,-2.6,5))
c.samples = 96 if OLC == 100 else 24; c.adaptive_threshold = .02; c.denoising_quality = 'HIGH'; c.denoising_prefilter = 'ACCURATE'
sc.render.image_settings.file_format = 'PNG'; sc.render.resolution_percentage = OLC
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.filepath = os.path.join(OUT, 'sahne.png'); bpy.ops.render.render(write_still=True)
# başlıktaki kalp
for o in sc.objects:
    if o.type in ('MESH', 'CURVE'): o.hide_render = True
o = sekil(TM, KP, .3); o.location = (0,0,5); o.rotation_euler = (math.pi/2-.1, .12, .25); nk.energy = 0; kamera((0,0,5), 2.5, 0, 0); cd.clip_start = .01
IS['ana'].energy = 2700; IS['dolgu'].energy = 900; IS['arka'].energy = 1500; sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'
sc.render.resolution_x = sc.render.resolution_y = 400; sc.render.filepath = os.path.join(OUT, 'kalp.png'); bpy.ops.render.render(write_still=True)
