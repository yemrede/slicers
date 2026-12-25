"""Işığı Saklayan Değnek kapak görseli: python degnek_kapak.py <doku_klasörü> <çıktı_klasörü> [ölçek%]
Çıktı: sahne.png (1080x1920). Sonra degnek_kapak.js başlığı ve seri tabelasını ekler."""
import sys, os
kod = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'degnek.py'), encoding='utf8').read().split('\nfor i in ([int(k)')[0]
OLC = int(sys.argv[3]) if len(sys.argv) > 3 else 100
exec(kod)
durum(int(39.0*FPS)); goster(ODA, CAN[0], DGN, HAL); oda_renk('#7F95C4','#3F6FB5'); KOM.location = (30,0,0); PEN.location = (2.5,0,.5); mod('karan'); IS['arka'].energy = 3200
elde(DGN, CAN, 1, boy=1.2); otur(CAN, -.45, -5.2, 0, (-.04,.06,.16), (-.5,-1.45), rz=.05); CAN[2][1].rotation_euler = (-1.5,.0,.2); yuz(CAN, 'saskin', 'konus')
kamera((.2,-5.4,3.55), 9.3, 0, 5, 7, (0,-6.4,4)); bpy.context.view_layer.update()
q = DGN.matrix_world @ Vector((1.7,0,0)); bk = (cam.location-q).normalized(); PAR.location = q+Vector((-.15,-.8,0)); gl.energy = 260; gl.color = srgb('#D4FFDD')[:3]; DGE.default_value = 1.6; HAL.location = q-bk*.6; HAL.rotation_euler = cam.rotation_euler; HAL.scale = (3.1,3.1,1); HG.default_value = .42
bpy.context.view_layer.update()
c.samples = 96 if OLC == 100 else 24; c.adaptive_threshold = .02; c.denoising_quality = 'HIGH'; c.denoising_prefilter = 'ACCURATE'
sc.render.image_settings.file_format = 'PNG'; sc.render.resolution_percentage = OLC
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.filepath = os.path.join(OUT, 'sahne.png'); bpy.ops.render.render(write_still=True)
