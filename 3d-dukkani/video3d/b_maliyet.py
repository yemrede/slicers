"""Bilgi videosu (3 Ocak): bu saksı kaç TL? Terazide gerçek takım yolundan saksı; yanında oranları gerçek maliyet kulesi (0,1 birim = 1 TL)."""
from studyo import *
N = 734; Y = yukle(os.path.join(G, 'saksi.gcode')); T = Terazi('tz', (-1.5,1.6,0), 8.0); SK = pla('sk', '#1F8F83'); P = bos('pt', T.o, (0,.2,UST)); ag(Y, {'dis','ic','kati','ust','dolgu'}, SK, ad='sak').parent = P
K = bos('kl', None, (2.75,-3.6,0)); BL = []; z = .22; kutu(INK, (3.0,2.6,.22), (0,0,.11), bev=.08).parent = K
for ad, h, c, t in (('fil',2.72,'#F26B2A',5.95),('ele',.09,'#FFC24A',10.95),('mak',.62,'#1F6F66',13.6),('fire',.34,'#D8392B',17.3)):
    o = kutu(mat('b'+ad, c, 0, .4, Coat_Weight=.3), (2.5,2.1,h), (0,0,0), bev=min(.12, h*.4)); o.parent = K; BL.append((ad, o, h, z, t)); z += h
UZ = z; SF = mat('sf', '#8D877C', 0, .8); HY = [(ad, kutu(SF, (2.5,2.1,h), (0,0,0), bev=.12), h, z0, t) for ad, h, z0, t in (('emek',1.25,UZ+.12,24.2),('kar',1.25,UZ+1.49,24.85))]
SF.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .38
for _, o, *r in HY: o.parent = K
def durum(i):
    t = i/FPS; T.yaz(34.3); P.rotation_euler = (0,0,.35*t*.5)
    d = ys((t-4.7)/1.1); K.location.x = 2.75+7*(1-ys((t-4.9)/.8))
    for ad, o, h, z0, a in BL+HY:
        q = t-a; o.hide_render = q < 0; k = min(1., q/.38) if q > 0 else 0; dz = 2.4*(1-k*k); s = 1.; r = q-.38
        if 0 < r < .4: s = 1-.10*math.sin(r/.4*PI)*(h > .2)
        o.location = (0,0,z0+h/2*s+dz); o.scale = (1+(1-s)*.35,1+(1-s)*.35,s)
    v = ys((t-19.3)/.8)-ys((t-23.6)/.8); K.rotation_euler = (0,0,-.12+.05*math.sin(t*.5))
    a = (Vector((-1.5,1.6,2.95)), 19.8-.8*ys(t/4.7), -8+10*t/4.7); b = (Vector((.95,-1.4,3.0+.2*ys((t-23.6)/1))), 17.4-1.2*v+.2*ys((t-23.6)/1), 6+.32*(t-5)); h_ = a[0].lerp(b[0], d); kamera(tuple(h_), a[1]+(b[1]-a[1])*d, a[2]+(b[2]-a[2])*d, 13, 5.6)
    for ad, o, h, z0, _ in BL+HY: nokta_(ad, K.matrix_world @ Vector((-1.25,-1.05,z0+h/2)))
    nokta_('ust', K.matrix_world @ Vector((0,-1.05,UZ))); nokta_('lcd', T.o.location+Vector((0,-3.3,.55)))
if __name__ == '__main__': cek(durum, N)
