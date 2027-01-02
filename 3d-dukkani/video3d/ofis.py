"""Gri Masalar: gri ofisteki tek renkli masa; Kemal Bey'den Derya'ya, ondan yeni gelene geçen kalem ve kilim motifli kalemlik (Blender/Cycles).
Kullanım: python ofis.py <doku_klasörü> <kare_klasörü> [kare,...]      Doku: outfit800.ttf, kilim.png, not2.png (masalar_doku.js). Ürün: tutsuluk.py
"""
from tutsuluk import *
T = dict(giris=0, kose=3.75, bitti=9.2, uzat1=11.85, cay=15.5, cuma=19.2, bos_=22.0, kutu=24.0, nott=27.6, renk=31.2, yeni=34.4, uzat2=39.2, sabah=42.4, iseb=45.9, emekli=47.4, gri=48.6, urun=50.3, son=53.0)
N = int(round(T['son']*FPS)); SAHNE = list(T)[:-1]
DER = insan('derya', 1.0, '#E9A23B', '#FFF1DC', '#3A251A', 'anne'); KEM = insan('kemal', 1.06, '#5B7893', '#3E5268', '#DAD7D0', 'dede', TEN2); GEN = insan('genc_', .97, '#6FA58C', '#F1E3CB', '#2B1D16', 'kerem')
G1 = insan('gr1', 1.0, '#8B9098', '#A9ADB4', '#55585E', 'genc', TEN2); G2 = insan('gr2', .98, '#9CA1A8', '#B6BAC0', '#6B6E74', 'anne')
U1 = urun('u1'); U2 = urun('u2')
# ---------- OFİS: her şey gri; renklendir(k) ile ısınır
OFS, DV = oda('ofis', '#A4A9B1', yer=mat('hali_g', '#777C85', 0, .98), y=14.0); HL = bpy.data.materials['hali_g']; MS = mat('masa_g', '#B4B8BF', 0, .55); SN = mat('sand_g', '#6C7179', 0, .8); MK = mat('monitor', '#4A4E55', .1, .45); EKR = mat('ekran', '#DCE8FF', 0, .6, em='#DDE8F5', guc=.8)
RK = [(DV, '#A4A9B1', '#E6C79F'), (HL, '#777C85', '#A8684A'), (MS, '#B4B8BF', '#D2A274'), (SN, '#6C7179', '#2F7F78')]; RK = [(RNK(m), srgb(a), srgb(b)) for m, a, b in RK]
def renklendir(k): [setattr(r, 'default_value', tuple(p+(q-p)*k for p, q in zip(a, b))) for r, a, b in RK]
def masa_g(): return [kutu(MS, (6.2,3.6,.35), (0,0,2.3), bev=.08)]+[kutu(MS, (.25,3.3,2.2), (s*2.85,0,1.1), bev=.05) for s in (-1, 1)]
def ekran_g(x=0, y=0, z=2.475, d=0.): return [uygula(o, (0,0,d), (x,y,z)) for o in (kutu(MK, (2.7,.18,1.75), (0,0,1.5), bev=.06), kutu(MK, (.3,.2,.8), (0,.1,.5), bev=.04), koni(MK, .6, .6, .08, (0,.1,.04)))]
def sandalye(): return [kutu(SN, (2.7,.4,2.8), (0,0,3.9), bev=.18), kutu(SN, (2.8,2.4,.4), (0,-1.1,2.0), bev=.16), koni(MK, .14, .14, 1.7, (0,-1,1.0)), koni(MK, 1.1, .9, .15, (0,-1,.1))]
SR = birles(masa_g()+ekran_g(.9, .2)+[koni(SN, .26, .28, .6, (-1.9,-.8,2.78)), kutu(mat('kagit_g', '#C9CCD1', 0, .9), (1.3,1.7,.16), (-.9,-.6,2.56), (0,0,.2), bev=.02)]+[uygula(o, (0,0,0), (0,2.9,0)) for o in sandalye()], 'sira0', OFS); SIR = [SR]
for x, y in ((4.9,2.0),(-4.9,7.6),(4.9,7.6),(-4.9,-3.6),(4.9,-3.6)): o = SR.copy(); sc.collection.objects.link(o); o.location = (x,y,0); SIR.append(o)
SR.location = (-4.9,2.0,0); GRG = gok_mat('grig', '#C4CBD5', '#AEB8C6', .95, 7, 15)[0]; PNC = bos('pnc', OFS); pencere(PNC, 0, 11.2, 6.0, 5.0, GRG, y=13.9, kar=False)
ANA = bos('ana_masa'); birles(masa_g(), 'ana_m', ANA); MT = 2.475; EKN = bos('ana_ekran', ANA); birles(ekran_g(), 'ana_e', EKN); EKN.location = (0,0,0); SAN = birles(sandalye(), 'ana_s', ANA, (0,3.3,0))
LMB = bos('m_lamba'); AMP = mat('ampul', '#FFE9C0', 0, .5, em='#FFD08A', guc=5); birles([koni(KOYU, .6, .6, .16, (0,0,.08)), boru(KROM, [(0,0,.1),(.25,0,1.9),(-.35,-.05,3.0)], .06), koni(TUR, .75, .35, .8, (-.5,-.08,3.0), (0,.4,0)), kure(AMP, .26, (-.6,-.1,2.72), seg=16)], 'lmb_g', LMB)
# duvarda ve yerde beliren kilim desenleri
DM = {c: mat(f'dm{k}', c, 0, .85) for k, c in enumerate((K_KRM, K_KRE, K_SYH))}; DES = []; rr = random.Random(9)
for q, (x, z, n_, h) in enumerate(((0,15.4,7,.17),(-4.6,13.2,7,.17),(4.6,13.2,7,.17),(-4.6,8.6,6,.17),(4.6,8.6,6,.17),(-7.6,10.9,5,.17),(7.6,10.9,5,.17),(-2.9,16.2,3,.17),(2.9,16.2,3,.17),(0,7.1,4,.17),(-7.6,6.4,4,.17),(7.6,6.4,4,.17),(-2.4,7.0,2,.17),(2.4,7.0,2,.17))):
    R = {c: [] for c in DM}; motif(R, 0, 0, n_, h, (K_KRM, K_KRE, K_SYH)); o = birles([kareler(DM[c], R[c], -.05-.03*k, 0) for k, c in enumerate(DM) if R[c]], f'des{q}', None); o.location = (x,13.98,z); DES.append((o, math.hypot(x, z-6)))
YOLL = duzlem(resim_mat('yolluk', os.path.join(DOK, 'kilim.png'), .95), 5.2, 13, (0,4.5,.04), None, (0,0,0))
# ---------- KEMAL BEY'İN EVİ
EVK, _ = oda('evk', '#D8AE80'); KL, _k = kilim('kl', 5.6, 7.3, EVK, (.9,YD-.02,9.2)); masa(EVK, 12, 4.4, (0,-5.2,0)); SKS = bos('saksi', EVK, (-3.1,-4.6,MT)); YPR = mat('yaprak', '#4E8C5A', 0, .7); birles([koni(mat('saksi_', '#C9673F', 0, .8), .5, .7, .95, (0,0,.48))]+[kure(YPR, .34, (.62*math.cos(a)*b,.62*math.sin(a)*b,1.25+.75*(1-b)+.1*math.sin(5*a)), (.55,.55,1.35), (.5*math.sin(a),-.5*math.cos(a),0), 18) for b in (1,.45) for a in [2*PI*k/7+b for k in range(7)]], 'sks', SKS)
# ---------- EŞYALAR: kalem, ataş, çay, kutu, not
def kalem_(ad, c): A = bos(ad); birles([koni(c, .15, .15, 1.9, (0,0,0), v=20), koni(KROM, .03, .15, .34, (0,0,-1.12), v=16), koni(KROM, .15, .12, .16, (0,0,1.03), v=16), kutu(KROM, (.08,.07,.9), (0,-.18,.55), bev=.02)], ad+'g', A); return A
KLM = kalem_('kalem', TUR); KLB = kalem_('kalem_b', mat('kb', '#3A4048', 0, .4))
def atas(U, ad): A = bos(ad, U['kok'], (-2.55,0,1.32)); birles([uygula(boru(mat(f'{ad}{k}', c, .35, .35), [(-.34,-.1,0),(.30,-.1,0),(.38,0,0),(.30,.1,0),(-.24,.1,0),(-.30,.03,0),(-.24,-.04,0),(.2,-.04,0)], .035, 6), (.25*math.sin(k*2),.3*math.cos(k*3),k*1.3), (.55*math.cos(k*1.9),.62*math.sin(k*1.9),.04*(k%3)-.12)) for k, c in enumerate(('#F26B2A','#C9CCD2','#1F8F83','#C9CCD2','#FFC24A','#C9CCD2','#A31A26'))], ad+'g', A); return A
A1, A2 = atas(U1, 'at1'), atas(U2, 'at2')
def cay(ad): A = bos(ad); birles([koni(mat('cam_', '#C7E0E8', 0, .1), .30, .38, 1.0, (0,0,.58)), koni(mat('cay_', '#B2461C', 0, .2), .32, .375, .72, (0,0,.56)), koni(BEYAZ, .68, .74, .1, (0,0,.05))], ad+'g', A); return A
C1, C2 = cay('cay1'), cay('cay2')
KTN = mat('karton', '#B98A58', 0, .95); KUR = mat('kurdele', K_KRM, 0, .6); KUT = bos('kutu'); kx, ky, kh = 2.2, 1.25, 1.95
birles([kutu(KTN, (2*kx,.1,kh), (0,s*ky,kh/2), bev=.02) for s in (-1, 1)]+[kutu(KTN, (.1,2*ky,kh), (s*kx,0,kh/2), bev=.02) for s in (-1, 1)]+[kutu(KTN, (2*kx,2*ky,.1), (0,0,.05), bev=.02), kutu(KUR, (.42,.05,kh), (0,-ky-.06,kh/2), bev=.01)], 'kutu_g', KUT); KPK = []
FYK = bos('fiyonk', KUT, (0,0,kh+.1)); birles([kutu(KUR, (.42,2*ky+.2,.06), (0,0,0), bev=.01)]+[uygula(tor(KUR, .42, .11, seg=28), (PI/2,0,0), (s*.48,0,.28)) for s in (-1, 1)]+[kure(KUR, .2, (0,0,.14), seg=16)], 'fyk_g', FYK)
for s, e in ((-1,'x'),(1,'x'),(-1,'y'),(1,'y')):
    a = bos(f'kpk{s}{e}', KUT, (s*kx,0,kh) if e == 'x' else (0,s*ky,kh)); kutu(KTN, (kx,2*ky,.07) if e == 'x' else (2*kx,ky,.07), (-s*kx/2,0,0) if e == 'x' else (0,-s*ky/2,.05), bev=.02).parent = a; KPK.append((a, s, e))
def kapak(a, a2): [setattr(o, 'rotation_euler', (0,s*3.9*a2,0) if e == 'x' else (-s*4.0*a,0,0)) for o, s, e in KPK]
TAS = bos('tasima'); birles([kutu(KTN, (4.0,.12,1.6), (0,s*1.1,.8), bev=.02) for s in (-1, 1)]+[kutu(KTN, (.12,2.2,1.6), (s*1.95,0,.8), bev=.02) for s in (-1, 1)]+[kutu(KTN, (3.9,2.2,.12), (0,0,.06), bev=.02)], 'tas_g', TAS)
NG, NE = 3.96, 3.0; NM = resim_mat('notm', os.path.join(DOK, 'not2.png'), .9); nt_ = NM.node_tree; mx_ = nt_.nodes.new('ShaderNodeMix'); mx_.data_type = 'RGBA'; mx_.inputs[7].default_value = srgb('#F3E9D2'); ge_ = nt_.nodes.new('ShaderNodeNewGeometry'); tx_ = [n for n in nt_.nodes if n.type == 'TEX_IMAGE'][0]; [nt_.links.new(a, b) for a, b in ((ge_.outputs['Backfacing'], mx_.inputs[0]), (tx_.outputs[0], mx_.inputs[6]), (mx_.outputs[2], RNK(NM)))]
bpy.ops.mesh.primitive_grid_add(x_subdivisions=2, y_subdivisions=80, size=1); NOT = bpy.context.object; NOT.data.materials.append(NM); NOT.data.shade_smooth(); NV = np.array([v.co[:] for v in NOT.data.vertices])
def not_ac(p):
    s = (.5-NV[:,1])*NE; L_ = NE*p; r = .17+.05*(1-p); a = np.maximum(0, s-L_)/r; V = np.stack([NV[:,0]*NG, NE/2-np.where(s < L_, s, L_+r*np.sin(a)*np.maximum(.4, 1-a*.03)), np.where(s < L_, .01, .01+r*(1-np.cos(a)*np.maximum(.4, 1-a*.03)))], 1); NOT.data.vertices.foreach_set('co', V.reshape(-1).astype(np.float32)); NOT.data.update()
EL = kol_on('el_not', bpy.data.materials['deryak'], TEN, [(.25,-.35,.12),(1.1,-1.7,.75),(1.9,-3.6,1.6)]); S1, S2 = Serit('d1'), Serit('d2')
YAS = [kure(mat('gozyasi', '#CFE9FF', 0, .05, em='#BFE2FF', guc=.4), .08, (0,0,0), (1,.6,1.25), seg=14)]; YAS[0].parent = DER[1]; YAS[0].location = (.80,-1.17,-.45)
MOD['ofis'] = dict(ana=(2500,'#DDE4EE'), dolgu=(1500,'#D3DBE8'), arka=(1500,'#E6ECF5'), bg=(.50,'#C3CBD8'))
#        t, hedef x,y,z, görüş yüksekliği, azimut, yükselti, f
U_ = [(0,-.1,-3,4.1,14.2,0,7,16)]
YOL = dict(giris=[(0,0,2,5.4,17.0,-7,10,40),(3.75,0,1,4.9,14.4,0,7,40)],
           kose=[(0,-.35,-5.4,2.95,5.4,16,10,6),(1.6,-.35,-5.4,2.95,4.8,12,9,6),(1.601,0,-3,4.1,12.4,-2,8,14),(5.45,0,-3,4.1,11.0,-8,8,14)],
           bitti=[(0,.0,-2.4,3.9,9.8,8,6,10),(2.65,0,-2.4,4.0,8.8,4,5,10)],
           uzat1=U_+[(3.65,0,-3,4.1,13.2,0,7,16)], uzat2=U_+[(3.2,0,-3,4.1,13.2,0,7,16)],
           cay=[(0,0,-2.4,4.6,13.6,-5,6,12),(3.7,0,-2.4,4.7,12.8,-2,5,12)],
           cuma=[(0,0,-2.4,4.1,14.6,4,5,16),(2.8,.1,-2.4,4.1,13.8,1,5,16)],
           bos_=[(0,0,-4,3.9,10.2,-10,9,16),(2.0,0,-4,3.7,8.6,-6,8,16)],
           kutu=[(0,0,-4.2,4.0,12.4,-8,9,14),(3.6,0,-4.2,4.2,10.2,-2,12,14)],
           nott=[(0,0,-5.35,2.5,8.0,0,72,10),(3.6,0,-5.3,2.5,7.6,0,74,10)],
           renk=[(0,0,-3,3.9,10.0,0,6,30),(.7,0,-3,4.1,10.4,0,6,40),(2.5,0,0,5.3,18.4,0,5,60),(3.2,0,0,5.4,18.8,0,5,60)],
           yeni=[(0,-.1,-2.6,4.2,14.6,8,6,16),(2.6,-.3,-2.6,4.2,13.2,4,5,12),(4.8,-1.1,-2.6,4.2,9.6,2,4,10)],
           sabah=[(0,0,-4.2,3.9,11.8,10,9,14),(3.5,0,-4.2,4.0,10.2,4,9,14)],
           iseb=[(0,0,-3.4,3.8,9.6,-8,7,12),(1.5,0,-3.4,3.8,9.0,-4,7,12)],
           emekli=[(0,0,-3.4,3.9,10.0,8,7,12),(1.2,0,-3.4,3.9,9.5,5,7,12)],
           gri=[(0,0,-5,3.3,8.6,-6,10,12),(1.7,0,-5,3.2,7.4,2,9,12)],
           urun=[(0,.05,-5.2,3.75,9.4,30,13,14),(2.7,.05,-5.2,3.7,8.6,16,10,14)])
HEP = [DER[0], KEM[0], GEN[0], G1[0], G2[0], YAZ, U1['kok'], U2['kok'], OFS, ANA, LMB, EVK, KLM, KLB, C1, C2, KUT, TAS, NOT, EL, YOLL, S1.o, S2.o]+SIR+[d[0] for d in DES]
goster = gosterici(HEP, [KLM, KLB])
def koy(U, yer, rz=0., s=.36, tutsu=False, kalem=True, rulo=False, kor=0.):
    serbest(U['kok'], yer, (0,0,rz), s); gorunur(U['cubuk'], tutsu); gorunur(A1 if U is U1 else A2, not tutsu and not rulo); gorunur(U['kalem'], kalem); gorunur(U['rulo'], rulo); U['kor'].default_value = kor
def duman(S, p, t, h=5., w=.45, guc=.9, f=0.): p = Vector(p); S.o.hide_render = False; S.koy(yukselen(p, h, t, f, .55*h/5), (.035+w*V_**.8)*(h/5), p.y-.02, t, guc, 1.)
def kol(P, s, a, yan=0., don=0.): P[2][s].rotation_euler = (a, yan, don)
def ofis(k, *L, on=False, ekr=(2.1,-5.0,.35), san=False):       # ortak ofis kurulumu; on: kameraya yakın sıralar da görünsün
    kar_mod('ofis', 'gunduz', k); renklendir(k); goster(OFS, *(SIR if on else SIR[:4]), *L); [gorunur(o, False) for o in SIR[4:]] if not on else None; gorunur(SAN, san)
    if ANA in L: ANA.location = (0,-5.2,0); EKN.location = (ekr[0], ekr[1]+5.2, 0); EKN.rotation_euler = (0,0,ekr[2])
def durum(i):
    t = i/FPS; ad = [s for s in SAHNE if t >= T[s]-1e-6][-1]; u = t-T[ad]; sc.frame_set(i+1); nk.energy = 0; f = None; kr = kirpik(t); kp = kirpik(t, 1.3); hx, hy, hz_, H, az, el_, fs = ara(u, YOL[ad]); nk.color = srgb('#FFD9A8')[:3]; RNK(bpy.data.materials['deryak']).default_value = srgb('#E9A23B' if t < T['yeni'] else '#3C8C86')
    ko = lambda a, b, h=3.3: 'konus' if a < u < b and (u*h) % 1 < .55 else 'gul'; YAS[0].hide_render = True
    def acik(P, g='gul', k=None, mut=False): yuz(P, 'mutlu' if mut else ('kapali' if (kr if P is not KEM else kp) else 'acik'), g, k)
    if ad == 'giris':
        ofis(0, DER[0], G1[0], G2[0], on=True); y = 8.6-7.4*cl(u/3.4); ad_ = math.sin(u*7.5); otur(DER, 0, y, t, (-.04,.04*ad_,.40*math.sin(u*1.7)), (-.25+.35*ad_,-.25-.35*ad_), z=.07*abs(ad_)); DER[0].rotation_euler.y = .03*ad_; acik(DER, 'gul' if u < 1.4 else 'duz'); otur(G1, -4.9, 4.4, t, (.22,0,0), (-.9,-.9), z=-.3); yuz(G1, 'acik', 'duz'); otur(G2, 4.9, 4.4, t, (.22,0,0), (-.9,-.9), z=-.3); yuz(G2, 'acik', 'duz')
    elif ad == 'kose':
        ofis(0, ANA, KEM[0], U1['kok'], LMB); koy(U1, (-.9,-5.5,MT)); serbest(LMB, (-3.9+1.2,-4.3,MT), (0,0,.2), .85); otur(KEM, .15, -1.9, t, (.20-.14*ys((u-2.9)/.6),0,.05+.06*math.sin(u*1.3)), (-.95+.06*math.sin(u*6),-.95), z=-.1); acik(KEM, 'gul', None, u > 3.5); gorunur(KEM[0], False) if u <= 1.6 else None; nk.energy = 260; NOK.location = (-1.2,-7.4,6.2)
    elif ad == 'bitti':
        ofis(0, ANA, DER[0], KLB); e = ys((u-1.5)/.5); sl = .22*math.sin(u*24)*(.45 < u < 1.35); otur(DER, -.3, -1.9, t, (.24-.10*e,.05*e,-.30*(1-e)+.55*e), (-.9,-1.55+.1*sl), z=-.05); kol(DER, 1, -1.50+sl*.5, .25, -.35); elde(KLB, DER, 1, (1.5,.5+sl*2,0), .95, (0,-.35,-2.15)); acik(DER, 'uz' if u < 2.0 else 'duz', 'kas_uz'); nk.energy = 130; nk.color = srgb('#E4ECF8')[:3]; NOK.location = (1.5,-7.5,6.0)
    elif ad in ('uzat1', 'uzat2'):
        b = ad == 'uzat1'; V, A_ = (KEM, DER) if b else (DER, GEN); ofis(0 if b else .8, ANA, V[0], A_[0], U1['kok'], KLM, ekr=(2.55,-4.7,.45)); koy(U1, (-.15,-5.9,MT), 0, .33); s0, s1 = (.55, 1.25) if b else (.25, .95); e = ys((u-s0)/(s1-s0)); sz = (1.95,2.7) if b else (1.7,2.5)
        otur(V, 2.0, -2.0, t, (.04,-.05,-.35-.1*e), (-.6-.95*e,-.7), rz=-.62, z=-.05); otur(A_, -2.15, -2.3, t, (-.02,.05,.35), (-.5,-.55-.85*ys((u-s0-.35)/.6)), rz=.62, z=-.05 if b else 0); elde(KLM, V, -1, (1.45,.15,0), 1.0, (0,-.35,-2.2)); gorunur(KLM, e > .05)
        acik(V, ko(*sz, 3.6), None, u > sz[1] or (not b and .2 < u < 1.5)); acik(A_, 'gul' if u > .9 else 'duz', None, u > sz[1]-.3); nk.energy = 230; NOK.location = (0,-7.6,6.4)
    elif ad == 'cay':
        ofis(.12, ANA, KEM[0], DER[0], C1, C2, U1['kok']); koy(U1, (0,-5.6,MT), 0, .33); gorunur(EKN, False); g = .06*math.sin(u*8)*(u > .8); otur(KEM, 2.0, -1.9, t, (-.05+g,-.05,-.38), (-.8,-.8), rz=-.3, z=.0+abs(g)*.5); otur(DER, -2.0, -1.9, t, (-.05-g,.05,.38), (-.8,-.8), rz=.3, z=.0+abs(g)*.5); acik(KEM, 'gul', None, True); acik(DER, 'gul', None, True)
        serbest(C1, (-2.45,-5.0,MT), s=1.0); serbest(C2, (2.35,-5.0,MT), s=1.0); duman(S1, (-2.45,-5.0,MT+1.05), t, 2.6, .30, .55); duman(S2, (2.35,-5.0,MT+1.05), t, 2.6, .30, .55, 2.); nk.energy = 280; NOK.location = (0,-7.4,6.6)
    elif ad == 'cuma':
        ofis(.05, KEM[0], DER[0], TAS, U1['kok']); g = ys((u-1.9)/.9); x = 1.75+4.9*g; ad_ = math.sin(u*9)*(g > .02); bz = 2.35+.06*abs(ad_)
        otur(KEM, x, -2.0, t, (.02,0,-.42*(1-g)+.3*g), (-1.05,-1.05), rz=-.12+.75*g, z=.06*abs(ad_)); q = KEM[0].rotation_euler.z; d_ = Vector((math.sin(q)*2.1, -math.cos(q)*2.1, 0)); serbest(TAS, (x+d_.x,-2.0+d_.y,bz), (0,0,q), .72); koy(U1, (x+d_.x,-2.0+d_.y,bz+.62), q, .25); acik(KEM, 'gul', None, .3 < u < 1.9)
        otur(DER, -2.3, -2.1, t, (-.02,.05,.42+.1*g), (-.4,-.4), rz=.28, z=-.02); kol(DER, 1, -.95-.1*math.sin(u*2), -.1, -.35); acik(DER, 'gul' if u < 1.5 else 'uz', None if u < 1.5 else 'kas_uz'); YAS[0].hide_render = u < 1.2; nk.energy = 120; NOK.location = (0,-7.6,6.6)
    elif ad == 'bos_':
        ofis(0, ANA, LMB, san=True, ekr=(1.5,-4.9,.25)); serbest(LMB, (-2.3,-4.6,MT), (0,0,.2), .85); k = 1-ys((u-.75)/.25); AMP.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .15+4.85*k; nk.energy = 300*k; NOK.location = (-2.4,-6.2,4.6); IS['ana'].energy *= .78; IS['dolgu'].energy *= .85
    elif ad in ('kutu', 'sabah'):
        b = ad == 'kutu'; P = DER if b else GEN; ofis(0 if b else .8, ANA, KUT, P[0], U1['kok']); gorunur(EKN, False); serbest(KUT, (0,-5.2,MT)); a = ys((u-(1.9 if b else 1.45))/.5); a2 = ys((u-(2.2 if b else 1.75))/.45); gorunur(FYK, a < .02); kapak(a, a2); yk = ys((u-(2.55 if b else 2.1))/.8); koy(U1, (0,-5.2,MT+.12+1.25*yk), kalem=not b, rulo=b); gorunur(U1['kok'], False) if a < .3 else None; U1['rulo'].location = (3.2,-.1,2.6-1.2*(1-yk)); U1['kalem'].location.z = .5-1.6*(1-yk)
        g = ys(u/.9); otur(P, -3.2*(1-g), -1.9, t, (.18,.03*math.sin(u*2),.25*(1-g)), (-.6-.6*a*(1-a2)-.3*g,)*2, z=.95+.06*abs(math.sin(u*9))*(u < .9)+(.10*abs(math.sin(u*8)) if not b and u > 2.9 else 0), kz=-.1); yuz(P, 'mutlu' if (not b and u > 2.6) else ('saskin' if u > .8 else 'acik'), 'o' if .9 < u < 1.7 else 'gul'); nk.energy = 90+200*a2; NOK.location = (0,-7.0,5.8); U1['rulo'].rotation_euler = (.03,.10,0)
    elif ad == 'nott':
        ofis(.05, ANA, U1['kok'], NOT, EL); IS['ana'].energy *= .85; gorunur(EKN, False); koy(U1, (-.1,-3.5,MT), s=.34, kalem=False); gorunur(A1, False); p = .10+.90*ys((u-.15)/.95); NOT.location = (0,-5.72,MT+.01); not_ac(p); g = ys((u-1.2)/.5); EL.location = (1.35+.55*g, -5.72+NE/2-NE*p-.15-.35*g, MT+.42); nk.energy = 90; NOK.location = (-3.5,-7.5,6.5)
    elif ad == 'renk':
        k = ys((u-.55)/1.3); ofis(k, ANA, DER[0], U1['kok'], YOLL, *[d[0] for d in DES], ekr=(2.2,-4.9,.35)); z0 = ys((u-.1)/.35); koy(U1, (-.5,-5.5,MT+.9*(1-z0))); otur(DER, 0, -1.9, t, (.10-.18*ys((u-1.0)/.6),0,.25*math.sin(max(0,u-1.0)*1.8)), (-.9,-.9), z=-.05); acik(DER, 'gul', None, u > .9); nk.energy = 160+160*k; NOK.location = (-.5,-7.4,6.2)
        for o, r in DES: q = geri((u-.75-r*.085)/.45) if u > .75+r*.085 else 0; o.scale = (max(.001,q),1,max(.001,q)); o.hide_render = q < .01
        q = ys((u-.7)/1.2); YOLL.scale = (5.2,max(.01,13*q),1); YOLL.location = (0,-2.0+6.5*q,.04)
    elif ad == 'yeni':
        ofis(.8, ANA, DER[0], GEN[0], U1['kok'], ekr=(2.55,-4.7,.45)); koy(U1, (-.15,-5.9,MT), 0, .33); g = ys((u-.2)/1.7); ad_ = math.sin(u*8)*(g < .98); otur(GEN, -5.4+3.25*g, -2.3, t, (.10,.04,.38), (-.55+.08*math.sin(u*5),-.55-.08*math.sin(u*5)), rz=.95-.33*g, z=.06*abs(ad_)); yuz(GEN, 'kapali' if kr else 'acik', ko(3.2, 4.15, 3.6) if u > 3.15 else 'duz', 'kas_uz')
        otur(DER, 2.0, -2.0, t, (.22-.18*ys((u-2.9)/.5),0,-.45*ys((u-2.7)/.5)), (-.9+.06*math.sin(u*7)*(u < 2.7),-.9), rz=-.25-.37*ys((u-2.7)/.5), z=-.05); yuz(DER, 'kapali' if kp else 'acik', 'gul'); nk.energy = 220; NOK.location = (-.5,-7.6,6.4); f = (-2.0,-2.6,4.5)
    elif ad == 'iseb': ofis(.8, ANA, GEN[0], U1['kok'], ekr=(2.3,-4.7,.4)); koy(U1, (-.6,-5.6,MT)); otur(GEN, .1, -1.9, t, (.05,.06*math.sin(u*3),.1), (-.95,-.95), z=-.02); acik(GEN, 'gul', None, True); nk.energy = 220; NOK.location = (0,-7.5,6.2)
    elif ad == 'emekli': mod('yuva'); IS['ana'].energy *= 1.2; goster(EVK, KEM[0], U2['kok'], C2); koy(U2, (-.3,-5.6,MT), tutsu=True, kor=6); bpy.context.view_layer.update(); duman(S1, uc(U2), t, 5.4, .42, .85); serbest(C2, (2.6,-5.2,MT), s=.95); otur(KEM, .7, -1.9, t, (-.04,.05*math.sin(u*2.4),.12), (-.9,-.9), z=-.02); acik(KEM, 'gul', None, True); nk.energy = 190; NOK.location = (1.5,-7.5,6.2)
    elif ad == 'gri':
        k = ys((u-.55)/.6); ofis(k, ANA, U1['kok'], san=True, ekr=(1.9,-4.6,.35)); q = geri((u-.3)/.45) if u > .3 else 0; koy(U1, (-.75,-5.6,MT+1.6*(1-min(1,q))), 0, .36); gorunur(U1['kok'], False) if u < .3 else None; nk.energy = 260*k; NOK.location = (-.8,-7.5,6.0)
    else: mod('yuva'); goster(EVK, U2['kok']); koy(U2, (0,-5.2,MT), s=.42, tutsu=True, kor=6); gorunur(SKS, False); bpy.context.view_layer.update(); duman(S1, uc(U2), t, 6.0, .45, .95); nk.energy = 190; nk.color = srgb('#FFE7C8')[:3]; NOK.location = (3.5,-9.5,6.0)
    kamera((hx,hy,hz_), H, az, el_, fs, f)
if __name__ == '__main__': uret(durum, N)
