"""Bilgi videosu (31 Aralık): destekler neden yapışır? Kollarını açmış robot, gerçek takım yolundan destekler; 0 ile 0,2 mm boşluk yakın planda."""
from studyo import *
N = 694; tabla(10.5, 8.6); Y = yukle(os.path.join(G, 'robot.gcode')); mr = (110,110)
z_ = np.vstack([a[3] for a in Y if a[0] == 'dis']); mr = ((z_[:,0].min()+z_[:,0].max())/2, (z_[:,1].min()+z_[:,1].max())/2+.6)
Y = [('destek',)+tuple(a[1:]) if a[0] == 'arayuz' and 16 < float(np.max(a[1])) < 16.4 else a for a in Y]
TRN = pla('trn', '#F26B2A'); DST = pla('dst', '#A9AEB0', rough=.5); ARY = mat('ary', '#A9AEB0', 0, .5); ARC = ARY.node_tree.nodes['Principled BSDF'].inputs['Base Color']
R = bos('rob'); ag(Y, {'dis','ic','kati','ust'}, TRN, mr, ad='robg').parent = R
for s in (-1, 1): kure(SIYAH, .17, (s*.44,-.955,3.65), (1,.4,1), seg=28).parent = R; kure(BEYAZ, .05, (s*.44-.05,-1.02,3.72), (1,.4,1), seg=12).parent = R
D = [ag(Y, {'destek','arayuz'}, {'destek':DST,'arayuz':ARY}, mr, kesme=[((-s,0),-20)], ad=f'des{s}') for s in (-1, 1)]
def zb(o, f): v = np.empty(len(o.data.vertices)*3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1,3); v = v[(v[:,0] > 2.3)&(v[:,0] < 2.75)&(v[:,2] > 1.5)&(v[:,2] < 1.9)&(np.abs(v[:,1]) < .3)]; return float(f(v[:,2]))
ELZ = zb(R.children[0], np.min); DSZ = zb(D[1], np.max); OF = ELZ-DSZ; print('el', ELZ, 'destek', DSZ, flush=True)
KZ = mat('kz', '#FF3B22', 0, .5, em='#FF3B22', guc=2.2); KZL = kutu(KZ, (.9,.02,.014), (2.55,-.46,ELZ), bev=.008)
HB = ELZ; ys2 = lambda u, a, b: ys((u-a)/(b-a))
def durum(i):
    t = i/FPS; sar = math.exp(-3*max(0,t-2.75))*math.sin(t*34)*(2.75 < t < 4.2)*.045; hop = max(0, math.sin((t-23.75)/.5*PI))*.32*(23.75 < t < 24.25)
    R.location = (0,0,hop); R.rotation_euler = (0, sar, 0); bos_ = ys2(t, 13.75, 14.7); dz = OF-.022*bos_
    q = ys2(t, 23.35, 24.0); d = max(0, t-23.35)
    for s, o in zip((-1,1), D): o.location = (s*.35*q, -1.9*q, dz); o.rotation_euler = (0, sar, 0); 
    c = ys2(t, 18.6, 19.3)*(1-ys2(t, 22.2, 22.5)); a_, b_ = srgb('#A9AEB0'), srgb('#FFC24A'); ARC.default_value = tuple(x+(y-x)*c for x, y in zip(a_, b_)); g = ys2(t, 9.7, 10.2)*(1-ys2(t, 12.3, 12.9)); KZL.hide_render = g < .02; GUC(KZ).default_value = 2.4*g*(.75+.25*math.sin(t*9)); KZL.location.z = -.004
    if t < 5.55: u = t/5.55; kamera((0,0,2.45), 13.2-1.0*u, -20+26*u, 13, 5.6)
    elif t < 22.35:
        hx, hy, hz_, H, az, el, fs = ara(t, [(5.55,.2,0,2.4,12.1,6,10,5.6),(7.1,2.5,-.4,1.74,1.7,14,4,9),(11.6,2.52,-.4,1.73,1.3,20,4,9),(13.0,2.55,-.4,1.71,.52,16,2.5,11),(18.2,2.6,-.4,1.71,.5,20,2.5,11),(19.4,2.6,-.4,1.685,.56,18,3,11),(22.35,2.63,-.4,1.685,.54,14,3,11)]); kamera((hx,hy,hz_), H, az, el, fs)
    else: u = (t-22.35)/6.6; kamera((0,0,2.35), 13.8-.8*u, 16-26*u, 11, 5.6)
    nokta_('ust', (2.45,-.45,HB)); nokta_('alt', (2.45,-.45,HB-.022*bos_)); nokta_('a3', (2.6,-.45,HB-.022)); nokta_('a0', (2.6,-.45,HB-.082))
if __name__ == '__main__': cek(durum, N)
