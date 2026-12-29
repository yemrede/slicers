"""Hikâye filmlerinin kapak sahnesi: python hikaye_kapak.py <doku_klasörü> <çıktı_klasörü> <film>   (RD_OLCEK: deneme yüzdesi)
Çıktı: sahne.png (1080x1920). Sonra hikaye_kapak.js başlığı ve seri tabelasını ekler."""
import sys, os, importlib, math
AD = sys.argv.pop(3); os.environ['KAPAK'] = '1'; m = importlib.import_module(AD); m.uret(None, 0); T = m.T; k = lambda s, u: int((T[s]+u)*m.FPS)
if AD == 'ay':                                               # ay lambası, uyuyan Defne, havai fişek
    m.durum(k('gece', 2.3)); m.kamera((.1,0,4.15), 14.2, 2, 3, 20)
elif AD == 'isim':                                           # duvarda iki isim, ev, Mert ve Nil
    m.durum(k('bebek', 3.3)); m.gorunur(m.BSK, False); m.gorunur(m.BEB, False); m.otur(m.MERT, -2.2, -1.6, 0, (-.04,.06,.12), (-.4,-.4), rz=.12, z=.55); m.yuz(m.MERT, 'mutlu', 'gul'); m.kamera((-.2,-1,5.0), 14.8, 0, 3, 20)
    for o, a, z, q in m.LK:                                  # isimler tabelanın altına iner
        if z == m.NZ: o.location.z -= 1.35
        elif 6.5 < z < 9.4: o.hide_render = True
elif AD == 'kurabiye':                                       # babaanne, Duru ve ilk yıldız
    m.durum(k('duru', 2.75)); m.serbest(m.ILK, (-.05,-4.3,2.45), (1.35,0,.08), .95); m.ta(m.NINE, 1.45, -2.4, 0, bas=(.04,-.08,-.10), k=(-1.1,-.5), rz=-.15, z=.1); m.yuz(m.NINE, 'mutlu', 'gul'); m.ta(m.DUR, -1.6, -2.8, 0, bas=(0,.08,.14), k=(-.6,-1.1), rz=.15, z=.15); m.yuz(m.DUR, 'mutlu', 'gul'); m.kamera((0,-3,4.15), 13.4, 0, 4, 10)
else:                                                        # suçüstü: tablada Pamuk, tepesinde spagetti
    m.durum(k('yaka', .95)); m.POK.rotation_euler = (0,.14,0); [setattr(o, 'hide_render', n != 'acik') for n, o in m.POL.items()]; m.kamera((.1,-6.0,4.45), 8.6, 0, 7, 10)
m.uret_kapak()
