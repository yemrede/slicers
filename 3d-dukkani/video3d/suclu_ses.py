# Suçlu Kim?: muzip dedektif ezgisi (re minör, pizzicato ve klarnet), gece sesleri, mırlama, anlatım.   python3 suclu_ses.py
from ses_ortak import *
MU, DU, FX, t, N = kur(45.6)
PZ = lambda m, d: pizz(m, .6); KL = lambda m, d: klarnet(m, d); CE = lambda m, d: cele(m, 1.4); PI_ = lambda m, d: piyano(m, 2.)
def yuru(H, t0, V, n, g=.2, kok=(50,50,43,45)):                                                                             # parmak ucunda yürüyen bas
    for b in range(n): k = kok[(b//4) % 4]; ek(H, pizz(k+(0,7,12,7)[b % 4]-(12 if b % 4 == 0 else 0)*0, .5), t0+b*V, g, -.15); (ek(H, pizz(k+15, .3), t0+(b+.5)*V, g*.35, .3) if b % 2 else None)
MZ = [(0,74,.5),(.5,73,.5),(1,74,.5),(2,69,1),(3.5,68,.5),(4,69,.5),(5,65,1),(6.5,64,.5),(7,65,.5),(8,67,.5),(8.5,66,.5),(9,67,.5),(10,70,1),(11.5,69,.5),(12,67,.5),(12.5,65,.5),(13,64,.5),(14,61,1)]
MJ = [(0,74,1),(1,78,.5),(1.5,81,.5),(2,83,1),(3,81,1),(4,79,1),(5,76,.5),(5.5,79,.5),(6,78,2),(8,76,1),(9,79,.5),(9.5,83,.5),(10,81,1),(11,78,1),(12,76,1),(13,73,1),(14,74,2)]
yuru(MU, .1, .30, 34); ezgi(MU, KL, MZ, .1, .30, .034, .1); ezgi(MU, KL, MZ, 4.9, .30, .034, .1); ezgi(MU, PZ, MZ, 4.9, .30, .12, .3, 12)
for q, m in ((10.35,62),(10.62,65),(10.9,69)): ek(MU, piyano(m, 1.4), q, .16)                                                  # kasket: ta-da
yuru(MU, 11.2, .36, 16, .18); ezgi(MU, KL, MZ, 11.2, .36, .030, .1); 
for k, m in enumerate((50,49,48,47,46)): ek(MU, yayli(m, 1.1, .3), 17.4+k*.7, .045, -.1); ek(MU, yayli(m+6, 1.1, .3), 17.4+k*.7, .028, .2)      # gölge
for k in range(16): ek(MU, pizz(62+(k % 2), .2), 19.3+k*.105, .03+.006*k, .2)
ek(MU, piyano(38, 2.), 21.12, .2); [ek(MU, piyano(m, 2.), 21.12, .14) for m in (62,66,69,74)]
AK = [(38,57,62,66),(43,55,59,62),(40,55,59,64),(45,57,61,64)]
def neseli(H, t0, V, n, g=.16): [ (ek(H, pizz(A[0], .5), t0+(4*o+b)*V, g, -.2) if b % 2 == 0 else [ek(H, pizz(m, .35), t0+(4*o+b)*V, g*.42, .3) for m in A[1:]]) for o in range(n) for A in (AK[o % 4],) for b in range(4)]
neseli(MU, 22.0, .34, 9); ezgi(MU, CE, MJ, 22.0, .34, .10, .1); ezgi(MU, KL, MJ, 22.0+16*.34, .34, .030, .1); ezgi(MU, CE, MJ, 22.0+16*.34, .34, .07, .3, 12, b1=16)
neseli(DU, 34.4, .40, 7, .13); ezgi(DU, lambda m, d: kutu(m, 2.2), MJ, 34.4, .40, .13, .15, 12); ezgi(DU, PI_, MJ, 40.8, .40, .15, b1=9); ezgi(DU, KL, MJ, 40.8, .40, .022, .2, b1=9)
for m in (50,57,62,66,74): ek(DU, yayli(m, 1.6, .2), 44.0, .008, .1)
motor(.0, 3.6, .010); vis(3.9, .3, .05); tik(10.55, .15, 420); tik(13.15, .10, 1500); motor(14.3, 6.6, .008)
for k in range(6): tik(17.5+k*.6, .07, 2300)                                                                               # saat
for k in range(5): tik(18.4+k*.42, .05, 180)                                                                               # pati
x = T(.5); ek(FX, rng.standard_normal(len(x))*np.exp(-x*22), 21.12, .16); zil_(21.2, .05, 98)                                          # flaş
def miyav(t0, g=.05): x = T(.62); f = 620+260*np.sin(np.pi*np.minimum(1,x/.5))-120*x; p = 2*np.pi*np.cumsum(f)/SR; ek(FX, (np.sin(p)+.45*np.sin(2*p)+.3*np.sin(3*p)+.12*np.sin(4*p))*np.sin(np.pi*x/.62)**.7, t0, g, .05)
def mir(t0, d, g=.03): x = T(d); n = bant(rng.standard_normal(len(x)), 60, 420); ek(FX, n/np.abs(n).max()*(.35+.65*(.5+.5*np.sin(2*np.pi*25*x))**2)*(.65+.35*np.sin(2*np.pi*.75*x))*np.minimum(1,x/.4)*np.minimum(1,(d-x)/.5), t0, g)
miyav(22.75); mir(23.7, 3.2, .10); motor(27.05, 2.8, .012); tik(30.0, .10, 1200); vis(31.5, 1.2, .03); tik(32.8, .16, 300); mir(38.2, 2.6, .11); miyav(44.2, .035)
C = [(0,2.85,.3),(3.8,5.9,4.1),(6.25,7.5,6.35),(7.7,9.7,7.85),(10.5,11.95,10.55),(11.95,13.45,12.15),(13.85,16.35,14.5),(16.98,18.08,17.6),(18.3,19.65,19.2),(20.25,21.7,21.2),(22.0,25.0,23.75),(25.55,28.98,27.2),(29.4,31.68,31.2),(32.03,34.38,34.5),(34.68,36.68,37.4),(37.1,39.2,41.2)]
bitir('suclu', C, (.5,9.5), (35,43), [(0,0),(17.2,0),(17.6,2),(21,2),(22,0)], son=.9, kontrol=((16.9,17.6),(20.6,21.2),(39.5,41),(43.4,45.4)))
