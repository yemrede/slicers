"""Bilgi videosu (8 Ocak): vazo modu. Aynı vazo normal 33,7 g, spiral 8,4 g; nozul tek duvarı sarmal çizer, sonra kesit, su damlası ve kuru çiçek."""
from studyo import *
N = 725; YS = yukle(os.path.join(G, 'vazo_spiral.gcode')); YN = yukle(os.path.join(G, 'vazo_normal.gcode')); H = {'dis','ic','kati','ust','dolgu'}
SP, ESK = pla('sp', '#F26B2A', 'yol'); SPK = pla('spk', '#F26B2A'); NR = pla('nr', '#1F8F83'); NRI = pla('nri', '#FFC24A')
T1, T2 = Terazi('t1', (-2.95,0,0), 5.6), Terazi('t2', (2.95,0,0), 5.6); V1, V2 = bos('V1'), bos('V2'); ag(YS, H, SP, ad='vs').parent = V1; vn = ag(YN, {'dis','ust','kati'}, NR, ad='vn'); vn.parent = V2
C1, C2 = bos('C1'), bos('C2'); K_ = [((0,-1),0)]; ag(YS, H, SPK, kesme=K_, ad='ks').parent = C1; ag(YN, H, {t: (NRI if t in ('dolgu','ic') else NR) for t in H}, kesme=K_, ad='kn').parent = C2
TB = tabla(8.4, 8.4); NZ = nozul_yap(); L = [a[3]-np.array([110,110,0]) for a in YS if a[0] in H]; u_ = []; top = 0.
for p in L: d = np.r_[0, np.cumsum(np.hypot(*np.diff(p[:,:2], axis=0).T))]; u_.append(d+top); top += d[-1]
PP = np.vstack(L); UU = np.concatenate(u_)/top; AA = np.arctan2(PP[:,1], PP[:,0])
def uc(z, a):                                                  # z yüksekliğinde a açısındaki takım yolu noktası
    s = np.where(np.abs(PP[:,2]-z) < .12)[0]
    if not len(s): s = np.array([np.argmin(np.abs(PP[:,2]-z))])
    j = s[np.argmin(np.abs((AA[s]-a+PI) % (2*PI)-PI))]; return PP[j]*.1, UU[j]
SU = mat('su', '#BFE6FA', 0, .06, em='#7FC4EA', guc=.35, Coat_Weight=1.0); rng = np.random.default_rng(4); DM = []
for k in range(9): a = -PI/2+rng.uniform(-1.1, 1.1); DM.append((kure(SU, .11+.05*rng.random(), sc_=(1,1,1.25), seg=20), a, rng.uniform(18, 58), rng.random()*1.2))
DP = np.vstack([a[3] for a in YS if a[0] == 'dis'])-np.array([110,110,0]); DA = np.arctan2(DP[:,1], DP[:,0])
def dis(z, a): s = np.where(np.abs(DP[:,2]-z) < .25)[0]; return DP[s[np.argmin(np.abs((DA[s]-a+PI) % (2*PI)-PI))]]*.1
CC = bos('cc'); DAL = mat('dal', '#A98B5A', 0, .9); g = []
for k in range(15):
    a = rng.uniform(0, 2*PI); e = rng.uniform(.15, 1); h = rng.uniform(11.4, 14.2)-e*1.3; x, y = 2.9*e*math.cos(a), 2.0*e*math.sin(a); g.append(boru(DAL, [(x*.05,y*.05,.5),(x*.3,y*.3,8),(x*.62,y*.62,(h+9)/2),(x,y,h)], .045, seg=6)); c = ['#E9C9A0','#D98B6A','#F3E3C2','#B5654A'][k%4]; m = mat('ck'+c, c, 0, .95)
    if k%3 == 0: g += [kure(m, .2*(1-.09*q), (x*(1+.02*q),y*(1+.02*q),h+q*.24), (1,1,1.5), seg=10) for q in range(-3,6)]
    elif k%3 == 1: g += [kure(m, .44, (x,y,h), (1,1,.8), seg=16)]+[kure(m, .16, (x+.42*math.cos(q),y+.42*math.sin(q),h+.05), seg=10) for q in np.linspace(0, 2*PI, 9)[:-1]]
    else: g += [kure(m, .13, (x+rng.uniform(-.5,.5),y+rng.uniform(-.4,.4),h+rng.uniform(-.6,.6)), seg=10) for q in range(12)]
cg = birles(g, 'cicek', CC)
def goster(o, v): gorunur(o, v)
def durum(i):
    t = i/FPS; a_ = t < 8.45; b_ = 8.45 <= t < 16.55; c_ = 16.55 <= t < 20.25; d_ = t >= 20.25
    goster(T1.o, a_); goster(T2.o, a_); V1.children[0].hide_render = c_; vn.hide_render = not a_; goster(C1, c_); goster(C2, c_); TB.hide_render = not b_; NZ.hide_render = not (b_ and t < 13.9); ESK.default_value = 2
    for o, *_ in DM: o.hide_render = True
    cg.hide_render = t < 24.55; T1.yaz(8.4); T2.yaz(33.7); V1.rotation_euler = V2.rotation_euler = (0,0,0)
    if a_:
        d = ys((t-2.3)/.9); T2.o.location = (2.95+7*(1-d),0,0); V1.location = (-2.95,.25,UST); V2.location = (2.95+7*(1-d),.25,UST); V1.rotation_euler = V2.rotation_euler = (0,0,.3*t); kamera((-2.95*(1-d),0,4.85), 23.6+.6*d-.4*ys((t-3)/5), -7+11*t/8.5, 12, 5.6)
    elif b_:
        V1.location = (0,0,0); q = (t-8.6)/5.0; z = 1.2+88.4*max(0, min(1, .30+.70*q)); p, e = uc(min(z, 89.6), -PI/2+(t-8.45)*2*PI*1.15)
        if q < 1: ESK.default_value = e; NZ.location = (p[0],p[1],p[2])
        else: k = t-13.6; NZ.location = (p[0]+2*k,p[1]+2*k,p[2]+6*k)
        kamera((0,0,5.0), 20.5-1.2*ys((t-13.6)/1.2), -16+30*(t-8.45)/8.1, 14-3*ys((t-13.6)/1.2), 5.6)
    elif c_: u = (t-16.55)/3.7; C1.location = (-2.9,0,0); C2.location = (2.9,0,0); kamera((0,0,4.7), 22.0-.8*u, -8+13*u, 24, 6)
    else:
        V1.location = (0,0,0); V1.rotation_euler = (0,0,0); u = t-20.25; k = ys((t-24.5)/.9)
        for o, a, z, g0 in DM:
            q = u-.9-g0; o.hide_render = q < 0 or t > 25.2
            if q >= 0: zz = max(1.2, z-6.5*q**1.4); p = dis(zz, a); o.location = p*1.012; o.scale = (min(1,q/.4)*(1-ys((t-24.6)/.5)),)*3
        CC.location = (0,0,9*(1-geri((t-24.55)/.75))); kamera((0,0,4.9+5.9*k), 20.0+4.6*k, -10+4.0*u, 10, 5.6)
    nokta_('v1', V1.location+Vector((0,0,9.3))); nokta_('v2', V2.location+Vector((0,0,9.3))); nokta_('c1', (-2.9-2.35,0,5.4)); nokta_('c2', (2.9+2.4,0,5.4)); nokta_('duv', (1.0,-2.3,3.2))
if __name__ == '__main__': cek(durum, N)
