# Babam da Çocukmuş: özgün ezgi (fa majör; önce yorgun piyano, sonra "çuf çuf" ritimli klarnet), oyuncak tren, saat, anlatım.   python3 tren_ses.py
from ses_ortak import *
MU, DU, FX, t, N = kur(47.3)
EZ = [(0,72,1),(1,77,1),(2,81,1),(3,79,.5),(3.5,77,.5),(4,74,1),(5,77,1),(6,72,2),(8,70,1),(9,74,1),(10,79,1),(11,77,.5),(11.5,76,.5),(12,72,1),(13,76,1),(14,77,2)]
AK = [(41,57,60,65),(46,58,62,65),(48,58,64,67),(41,57,60,65)]
CE = lambda m, d: cele(m, 1.5); PI_ = lambda m, d: piyano(m, 2.4); KL = klarnet; KU = lambda m, d: kutu(m, 2.2)
def raylar(H, t0, V, n, g=.15, o0=0):                            # dört vuruşluk tren eşliği
    for o in range(n):
        A = AK[(o+o0) % 4]
        for b in range(4): ek(H, pizz(A[0]+(0,7,12,7)[b]-(0 if b else 0), .5), t0+(4*o+b)*V, g, -.2); [ek(H, pizz(m, .3), t0+(4*o+b+.5)*V, g*.36, .3) for m in A[1:]]
for q, m in ((.2,65),(1.0,64),(1.8,62),(2.6,60)): ek(MU, piyano(m, 3.2), q, .13, -.1)
for m in (41,48,56): ek(MU, yayli(m, 3.2, .9), .1, .010, .1)
for q, m in ((3.6,72),(4.2,77),(4.8,81),(5.6,79)): ek(MU, kutu(m), q, .11, .2)                                        # tavan arası
for k in range(9): ek(MU, cele((65,69,72,77)[k%4]+12*(1+k//4), 1.4), 4.4+k*.1, .035, -.4+.1*k)
for m in (46,53,62): ek(MU, yayli(m, 3.4, .9), 3.5, .009, .1)
for q, m in ((7.2,69),(7.9,68),(8.9,72),(9.6,77),(10.3,74)): ek(MU, piyano(m, 2.8), q, .12)
for m in (46,53,58,62): ek(MU, yayli(m, 3.0, .7), 8.6, .010, .1)
raylar(MU, 11.4, .30, 8, .15); ezgi(MU, KL, EZ, 11.4, .30, .030, -.1); ezgi(MU, CE, EZ, 11.4+16*.30, .30, .10, .15); ezgi(MU, KL, EZ, 11.4+16*.30, .30, .020, -.2, b1=14)
for q, m in ((20.9,72),(21.6,77),(22.3,81),(23.2,79)): ek(MU, kutu(m), q, .10, .2)                                      # kapı önü
for m in (41,53,60): ek(MU, yayli(m, 3.0, .9), 20.8, .009, .1)
for q, m in ((24.2,65),(25.2,69),(26.0,72),(26.9,77)): ek(MU, piyano(m, 3.0), q, .13)
for m in (46,53,58,65): ek(MU, yayli(m, 3.6, 1.6), 24.6, .011, .1)
V = .27                                                                                                         # çuf çuf: tren temposu
raylar(MU, 29.4, V, 7, .17); ezgi(MU, KL, EZ, 29.4, V, .036, -.1); ezgi(MU, CE, EZ, 29.4, V, .09, .2, 12); ezgi(MU, PI_, EZ, 29.4+16*V, V, .13, b1=12); ezgi(MU, CE, EZ, 29.4+16*V, V, .08, .2, 12, b1=12)
B0, V2 = 37.1, .50                                                                                                 # bir çocukla tanıştım: tema ağır ve sıcak
ezgi(DU, PI_, EZ, B0, V2, .17); ezgi(DU, KU, EZ, B0, V2, .11, .2, 12); ezgi(DU, lambda m, d: yayli(m, d*1.05, .12), EZ, B0+4*V2, V2, .022, .1, b0=4)
for o in range(4): A = AK[o]; ek(DU, piyano(A[0], 2.8), B0+4*o*V2, .12, -.2); [ek(DU, yayli(m, 4*V2*1.05, .4), B0+4*o*V2, .008, .1) for m in A[1:]]
for q, m in ((45.1,77),(45.5,81),(45.9,84)): ek(DU, kutu(m), q, .10, .2)
# efektler
for k in range(6): tik(.3+k*.5, .04, 2100)
def islik(t0, g=.03, d=.5): x = T(d); f = 1+.012*np.sin(2*np.pi*6*x); z = np.minimum(1,x/.05)*np.minimum(1,(d-x)/.12); ek(FX, sum(np.sin(2*np.pi*np.cumsum(h*f)/SR) for h in (784,988,1175))*z/2, t0, g, .1)      # oyuncak tren düdüğü
def cuf(t0, g=.06): x = T(.13); ek(FX, bant(rng.standard_normal(len(x)), 500, 3200)*np.exp(-x*26)*np.minimum(1,x/.006), t0, g)
tik(3.5, .10, 300); vis(4.2, .8, .03); tik(8.2, .08, 700); vis(8.7, .4, .03); tik(12.4, .12, 1500)
for k in range(9): x = T(.15); ek(FX, bant(rng.standard_normal(len(x)), 1800, 5200)*np.sin(np.pi*x/.15)**2, 13.5+k*.21, .045, .2)       # kalem
motor(16.05, 3.3, .012); tik(19.35, .12, 1200); vis(19.6, .9, .03)
for k in range(9): tik(20.8+k*.21, .045, 520)                                                                              # raysız tekerlek tıkırtısı
adim(22.9, .07, 240); adim(23.15, .07, 240); tik(23.85, .14, 260)
x = T(.18); ek(FX, np.sin(2*np.pi*95*x)*np.exp(-x*24), 26.5, .30); tik(26.5, .08, 200)                                     # çanta yere
islik(29.55, .035, .28); islik(29.95, .035, .5)
for k in range(28): cuf(29.7+k*V, .075 if k % 4 == 0 else .042)
islik(36.4, .022, .4); zil_(39.05, .07, 96); vis(38.9, .5, .05); [zil_(39.2+.12*k, .04, 89+k*2) for k in range(5)]
for k in range(9): cuf(40.0+k*.42, .022)
C = [(0,1.85,.4),(3.25,6.1,3.6),(6.98,8.35,7.25),(8.75,10.9,9.2),(11.58,14.5,11.7),(14.9,18.05,16.2),(18.6,21.2,21.0),(21.8,24.4,24.4),(24.9,28.25,28.35),(28.72,32.98,32.45),(33.58,36.95,37.4),(36.92,39.9,42.4)]
bitir('tren', C, (11.5,20.5), (38.5,42.3), [(0,2),(3.2,3),(11,2),(11.6,0),(20.6,0),(20.9,3),(28.9,2),(29.4,0)], son=1.0, kontrol=((18.0,19.4),(31.8,32.4),(41,42.3),(45.6,47)))
