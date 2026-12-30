"""Bilgi videosu (7 Ocak): üst yüzeyde delikler. Bardak altlığı gerçek takım yolu; dolgudan uzak yerlerde ilk üst katman sarkar ve kopar, 5. katmanda yüzey kapanır."""
from studyo import *
from mathutils.kdtree import KDTree
N = 677; Y = yukle(os.path.join(G, 'altlik5.gcode')); zz = sorted({round(float(a[3][0,2]), 2) for a in Y}); ust = zz[-5:]; print('katman', len(zz), ust, sorted({a[0] for a in Y}), flush=True); tabla(10.4, 10.4)
GV = pla('gv', '#F26B2A'); DL = pla('dl', '#FFC24A'); RK = ['#F26B2A','#F47A3C','#F26B2A','#F47A3C','#F26B2A']; H = {'dis','ic','kati','ust','dolgu'}
dol = np.vstack([np.vstack([u[:2]+(v-u)[:2]*np.linspace(0, 1, max(2, int(np.hypot(*(v-u)[:2])/.5)))[:,None] for u, v in zip(a[3][:-1], a[3][1:])]) for a in Y if a[0] == 'dolgu' and ust[0]-.6 < a[3][0,2] < ust[0]+.01]); KD = KDTree(len(dol)); [KD.insert((x, y, 0), i) for i, (x, y) in enumerate(dol)]; KD.balance()
def ince(Y_):                                                  # düz çizgileri 0,8 mm parçalara böler (sarkma için)
    R = []
    for a in Y_:
        p = a[3]; q = [p[:1]]
        for u, v in zip(p[:-1], p[1:]): n = max(1, int(np.hypot(*(v-u)[:2])/.8)); q.append(u+(v-u)*(np.arange(1, n+1)/n)[:,None])
        R.append((a[0], a[1], a[2], np.vstack(q), a[4]))
    return R
rng = np.random.default_rng(5)
def katman(n, sark, kop):                                      # n. üst katman; dolguya uzaklıkla sarkar, uzaktaki bazı parçalar kopar
    L = [a for a in ince([a for a in Y if abs(a[3][0,2]-ust[n]) < .02]) if a[0] != 'dolgu']; R = []
    for a in L:
        p = a[3].copy(); d = np.array([KD.find((x, y, 0))[2] for x, y in p[:,:2]]) if a[0] not in ('dis','ic') else np.zeros(len(p)); p[:,2] -= sark*np.clip(d-.5, 0, 3.2)**1.5/3.2; g = d < (kop+.55*np.sin(p[:,0]*1.3+p[:,1]*.9)); s = []
        for x, ok in zip(p, g):
            if ok: s.append(x)
            elif len(s) > 1: R.append((a[0], a[1], a[2], np.array(s), a[4])); s = []
            else: s = []
        if len(s) > 1: R.append((a[0], a[1], a[2], np.array(s), a[4]))
    return R
alt = [a for a in Y if a[3][0,2] < ust[0]-.02]; AL = bos('alt'); ag(alt, H, {t: (DL if t == 'dolgu' else GV) for t in H}, ad='altg').parent = AL
SR = [(1.5,2.55),(.75,3.6),(.35,99),(.12,99),(0,99)]; UK = []
for n, (s, k) in enumerate(SR): o = ag(katman(n, s, k), H-{'dolgu'}, pla(f'u{n}', RK[n]), ad=f'ust{n}'); UK.append(o)
TM = [0, 15.3, 16.3, 17.3, 18.3]
def durum(i):
    t = i/FPS; ac = ys((t-5.7)/.9)*(1-ys((t-9.0)/.8))
    for n, o in enumerate(UK):
        if n == 0: o.location = (0,0,2.6*ac); o.rotation_euler = (.16*ac,0,0); continue
        q = (t-TM[n]+.45)/.6; o.hide_render = q < 0; o.location = (0,0,2.2*(1-ys(q))**2)
    x, y, z, Hh, az, el, fs = ara(t, [(0,0,0,.8,16.8,-14,48,5.6),(3.0,0,0,.7,14.6,-2,52,5.6),(5.6,0,0,.7,14.8,2,46,5.6),(6.8,0,0,1.9,15.6,8,30,5.6),(8.9,0,0,1.9,15.2,14,30,5.6),(10.0,.6,-.6,.45,4.6,20,34,9),(12.4,.7,-.6,.45,3.8,27,32,9),(14.6,0,0,1.5,15.6,18,38,5.6),(18.9,0,0,1.0,15.0,4,44,5.6),(20.9,0,0,.8,14.4,-6,50,5.6),(28.3,0,0,.9,15.4,-24,46,5.6)]); kamera((x,y,z), Hh, az, el, fs)
    nokta_('del', (1.13,-.58,.40)); nokta_('ust', (2.2,-2.2,.55+2.6*ac)); nokta_('dol', (1.6,-1.9,.42)); nokta_('orta', (0,-1.5,.5))
if __name__ == '__main__': cek(durum, N)
