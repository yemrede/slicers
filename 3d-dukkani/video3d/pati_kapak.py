"""Pati'nin Tekerlekleri kapak görseli: python pati_kapak.py <doku_klasörü> <çıktı_klasörü> [ölçek%]
Çıktı: sahne.png (1080x1920). Sonra pati_kapak.js başlığı ve seri tabelasını ekler."""
import sys, os
kod = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pati.py'), encoding='utf8').read().split('\nfor i in ([int(k)')[0]
OLC = int(sys.argv[3]) if len(sys.argv) > 3 else 100
exec(kod)
durum(int(47.5*FPS)); goster(PRK, PT, MERT[0], IZ, TANE, dis=True)
MOD['kapak'] = dict(ana=(4300,'#FFCF92'), dolgu=(700,'#C9D8FF'), arka=(4600,'#FFB870'), bg=(.55,'#A9BFEE'), gok=('#FFE3AE','#BFDDF2',1.6)); mod('kapak')
s = .98; pati(.72, -1.9, -.34, s=s, egim=.1, on=(-.95,.75), bas=(-.14,.1,.26), goz='acik', dil=True, kuyruk=.5, kulak=.5, yurutec=True, don=.4, **ASK)
otur(MERT, -2.3, 1.9, 0, (.12,.1,.1), (0,0), -1.05, .2); MERT[2][-1].rotation_euler = (0,2.0,0); MERT[2][1].rotation_euler = (0,-2.0,0); yuz(MERT, 'mutlu', 'konus')
gorunur(IZ, False)
kamera((0,-1.5,1.75), 13.2, 0, 5, 4.5, (0,-2.9,2)); R_ = Matrix.Rotation(-.34, 3, 'Z')
KAR_[:] = [3.3, (0,0), [tuple(PT.location+R_ @ Vector(p)*s)[:2] for p in ((-.5,-1.2,0),(.5,-.8,0),(1.7,.9,0),(-1.7,.9,0))]]; FR *= .7; tane_ciz(*KAR_); bpy.context.view_layer.update()
c.samples = 96 if OLC == 100 else 24; c.adaptive_threshold = .02; c.denoising_quality = 'HIGH'; c.denoising_prefilter = 'ACCURATE'
sc.render.image_settings.file_format = 'PNG'; sc.render.resolution_percentage = OLC
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.filepath = os.path.join(OUT, 'sahne.png'); bpy.ops.render.render(write_still=True)
