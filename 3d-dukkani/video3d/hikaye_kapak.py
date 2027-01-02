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
elif AD == 'sehir':                                          # balkonda kar yağdıran baba kız
    m.durum(k('yagdir', 3.05)); m.kamera((.2,-1.5,m.B1+4.5), 14.6, 2, 0, 20)
elif AD == 'tren':                                           # rayın başında iki çocuk
    m.durum(k('cocuk', 4.3)); m.gorunur(m.RAY, False); m.gorunur(m.VAG, False); [setattr(o, 'hide_render', True) for o in m.DMN]; m.serbest(m.TRN, (-.15,-3.0,1.15), (0,0,-.12), 1.0); m.suru(0); m.kamera((0,-1.8,2.95), 12.6, 0, 5, 18)
elif AD == 'kulak':                                          # Masal ile Minnoş, ikisinin de kulağında mor cihaz
    m.durum(k('saril', 2.3)); m.gorunur(m.ANN[0], False); m.yuz(m.MAS, 'mutlu', 'gul'); m.kamera((.25,-1,4.6), 12.6, 1, 3, 16)
elif AD == 'at':                                             # tahtanın iki yanında dede ve torun
    m.durum(k('otur_', 4.75)); m.dede(0, (.06,0,.05), (-.55,-.55), 'mutlu', 'gul'); m.kamera((0,-1.8,4.4), 15.2, 0, 7, 18)
elif AD == 'yapabilirim':                                    # Deniz, Üçgöz'ü havaya kaldırmış
    m.durum(k('kaldir', 1.30)); [setattr(o, 'hide_render', True) for o in m.YLD]; m.gorunur(m.ANN[0], False); m.otur(m.DNZ, -.35, -2.3, 0, (-.06,.08,.06), (-1.0,-2.75), z=.1, kz=.42); h = m.el_yer(m.DNZ, 1); m.din(h+m.Vector((.05,-.05,.12)), (0,.10,.0), .56, True); m.yuz(m.DNZ, 'mutlu', 'gul'); m.kamera((.25,-1.5,4.55), 13.0, 0, 2, 16)
elif AD == 'masalar':                                        # iki masa, ortada kalbe dönen duman
    m.durum(k('iki', 2.9)); m.otur(m.ZEY, -2.55, -1.6, 0, (-.05,.06,.42), (-1.0,-1.0), rz=.18, z=.1); m.otur(m.ANS, 2.6, -1.6, 0, (-.05,-.06,-.42), (-1.0,-1.0), rz=-.18, z=.05)
    for U, x in ((m.U1,-2.2), (m.U2,2.25)): U['kok'].location.x = x; U['kok'].scale = (.30,)*3
    m.bpy.context.view_layer.update(); [m.kalp_ciz(S, tuple(m.uc(U)), (0,6.95), 1.06, s, 3, 1, 1., .17, tas=1) for S, s, U in ((m.K1,-1,m.U1), (m.K2,1,m.U2))]; [setattr(o.location, 'z', o.location.z-3.3) for o in m.IKI.children if o.type == 'MESH' and o.dimensions.x < .3]; m.kamera((0,-3,4.35), 16.6, 0, 3, 40)
elif AD == 'ofis':                                           # gri sıraların ortasında tek kırmızı köşe ve Kemal Bey
    m.durum(k('kose', 4.6)); [m.gorunur(o, True) for o in m.SIR]; m.gorunur(m.EKN, False); m.gorunur(m.LMB, False); m.gorunur(m.PNC, False); m.koy(m.U1, (-.05,-5.7,m.MT), 0, .46); m.otur(m.KEM, 0, -1.9, 0, (-.02,.05,.06), (-.9,-.9), z=.35); m.yuz(m.KEM, 'mutlu', 'gul'); m.kamera((0,-3,3.6), 14.2, 0, 7, 24)
else:                                                        # suçüstü: tablada Pamuk, tepesinde spagetti
    m.durum(k('yaka', .95)); m.POK.rotation_euler = (0,.14,0); [setattr(o, 'hide_render', n != 'acik') for n, o in m.POL.items()]; m.kamera((.1,-6.0,4.45), 8.6, 0, 7, 10)
m.uret_kapak()
