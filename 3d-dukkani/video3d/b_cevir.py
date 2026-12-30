"""Bilgi videosu (6 Ocak): aynı askı, iki yatış. Dik (destekli) 43 dk / 10,3 g, yan 19 dk / 8,2 g; yük altında katman ayrılması."""
from studyo import *
N = 720; YD_ = yukle(os.path.join(G, 'aski_dik.gcode')); YY = yukle(os.path.join(G, 'aski_yan.gcode')); GV = {'dis','ic','dolgu','kati','ust'}
def orta(Y): v = np.vstack([a[3] for a in Y if a[0] == 'dis']); return ((v[:,0].min()+v[:,0].max())/2, (v[:,1].min()+v[:,1].max())/2), v
mD, vD = orta(YD_); mY, vY = orta(YY); print('dik', np.ptp(vD, 0).round(1), 'yan', np.ptp(vY, 0).round(1), flush=True)
TR = pla('tr', '#F26B2A'); TR2 = pla('tr2', '#1F8F83'); DS = pla('ds', '#A9AEB0', rough=.5); DSC = DS.node_tree.nodes['Principled BSDF'].inputs['Base Color']; KIR = 4.12
A = bos('A', None, (-2.95,0,0)); tA = tabla(5.4, 5.6); tA.parent = A; Aa = bos('Aa', A); ag(YD_, GV, TR, mD, z1=KIR*10, ad='dA').parent = Aa; ag(YD_, GV, TR, mD, z0=KIR*10+.001, kesme=[((-1,0),8)], ad='dU').parent = Aa; Ab = ag(YD_, GV, TR, mD, z0=KIR*10+.001, kesme=[((1,0),-8)], ad='dB'); Ab.parent = A
Ds = ag(YD_, {'destek','arayuz'}, DS, mD, ad='ds'); Ds.parent = A
B = bos('B', None, (2.95,0,0)); tB = tabla(5.4, 7.8); tB.parent = B; Bm = bos('Bm', B); ag(YY, GV, TR2, mY, ad='yB').parent = Bm
AG = mat('agr', '#3A3936', .6, .35)
def agirlik(ad): o = bos(ad); birles([tor(AG, .42, .09, (0,0,1.05), (PI/2,0,0)), koni(AG, .85, .95, 1.3, (0,0,-.1), v=48), kutu(BYZ, (.9,.04,.5), (0,-.9,-.1), bev=.02)], ad+'g', o); return o
DV = mat('dv', '#EFE7D8', 0, .8); DVR = []
for k in (A, B): o = birles([kutu(DV, (.5,4.4,9.4), (-2.24,0,3.5), bev=.1), koni(MTL, .42, .42, .12, (-1.33,0,6.2), (0,PI/2,0), v=32), kutu(INK, (.02,.09,.5), (-1.262,0,6.2), bev=.005)], 'dvr'+k.name, k); DVR.append(o)
W1, W2 = agirlik('w1'), agirlik('w2')
def durum(i):
    t = i/FPS; f3 = t >= 21.45
    gorunur(A, True); gorunur(B, True); tA.hide_render = tB.hide_render = f3; Ds.hide_render = f3; DVR[0].hide_render = DVR[1].hide_render = not f3; W1.children[0].hide_render = W2.children[0].hide_render = not f3
    A.rotation_euler = B.rotation_euler = (0,0,0); Aa.location = (0,0,0); Aa.rotation_euler = (0,0,0); Bm.rotation_euler = (0,0,0); Bm.location = (0,0,0)
    s = ys((t-12.9)/.4)*(1-ys((t-14.5)/.4)); a_, b_ = srgb('#A9AEB0'), srgb('#FFC24A'); DSC.default_value = tuple(x+(y-x)*s for x, y in zip(a_, b_))
    if not f3:
        A.location = (-2.95,0,0); B.location = (2.95,0,0)
        if t < 10.6: u = t/10.6; kamera((0,0,2.9), 21.6-1.0*u, -9+15*u, 30-6*ys((t-7.7)/2), 6)
        elif t < 14.85: u = (t-10.6)/4.25; kamera((-2.7,0,2.7), 16.4-1.4*u, 22+12*u, 15, 5.6)
        elif t < 17.55:
            u = (t-14.85)/2.7; q = 1-ys((t-14.95)/.75); Bm.rotation_euler = (-PI/2*q,0,0); Bm.location = (0,0,3.5*q+1.2*math.sin(PI*q)); kamera((3.0,0,1.6), 15.6-1.0*u, -16+14*u, 30, 5.6)
        else: u = (t-17.55)/3.9; kamera((0,0,2.7), 21.2-.6*u, 7-12*u, 32, 6)
    else:                                                      # yük denemesi: ikisi de duvardaki gibi dik durur
        u = t-21.45; A.location = (-2.7,0,2.2); B.location = (2.7-.0,0,2.2); Bm.rotation_euler = (-PI/2,0,0); Bm.location = (0,0,3.5)
        in_ = ys(u/.7); k = max(0, t-23.6); dus = min(k*k*7, 9.) if k > 0 else 0; sal = .02*math.sin(t*5)
        wx = 1.0; W1.location = (-2.7+wx, -3.2*min(k*1.6,1), 2.2+3.85-1.2+2.5*(1-in_)-dus); W2.location = (2.7+wx, 0, 2.2+3.85-1.2+2.5*(1-in_)); W1.rotation_euler = W2.rotation_euler = (0,sal,0)
        ge_ = .05*ys((t-23.1)/.5); Aa.location = (.5*min(k*2,1)+.02*(ge_ > 0), -3.2*min(k*1.6,1), -ge_-dus); Aa.rotation_euler = (0, .03*ys((t-23.1)/.5)+min(k*1.3,.9), 0); kamera((-.25,0,4.3), 19.4-.5*ys(u/4), -14+3.0*u, 7, 6)
    nokta_('kol', A.matrix_world @ Vector((.6,-1.1,2.4))); nokta_('kirik', A.matrix_world @ Vector((-1.4,-1.1,KIR))); nokta_('dik', A.matrix_world @ Vector((0,0,7.3))); nokta_('yan', B.matrix_world @ Vector((0,0,2.4)))
if __name__ == '__main__': cek(durum, N)
