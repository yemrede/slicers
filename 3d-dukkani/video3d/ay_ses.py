# Aya Merdiven: özgün ninni (sol majör, 3/4), kar, saat çanı, havai fişek ve anlatım.   python3 ay_ses.py  (marka/anlatim-ay.mp3 -> marka/ses-ay.wav)
from ses_ortak import *
MU, DU, FX, t, N = kur(50.5)
EZ = [(0,74,2),(2,71,1),(3,72,2),(5,69,1),(6,71,1),(7,74,1),(8,79,1),(9,78,3),(12,76,2),(14,74,1),(15,72,1),(16,71,1),(17,69,1),(18,71,2),(20,69,1),(21,67,3)]
AK = [(43,55,59,62),(45,57,60,64),(43,55,59,62),(38,57,62,66),(48,60,64,67),(45,57,60,64),(38,54,60,66),(43,55,59,67)]
KU = lambda m, d: kutu(m, 2.4); PI_ = lambda m, d: piyano(m, 2.6); CE = lambda m, d: cele(m, 1.8)
# 1) pencerede bekleyiş, 2) nöbet
for q, m in ((.2,71),(1.3,74),(2.5,69),(3.4,71),(4.3,67),(5.3,72),(6.3,71)): ek(MU, piyano(m, 3.2), q, .10, -.1)
for q, m in ((.9,83),(2.0,86),(3.0,81)): ek(MU, kutu(m), q, .05, .3)
for m in (43,50,59): ek(MU, yayli(m, 4.2, 1.2), 0, .009, .1)
for m in (48,55,64): ek(MU, yayli(m, 3.6, 1.0), 3.8, .010, .1)
# 3) soru ve çizim, 4) baskı: vals canlanır
vals(MU, AK, 7.2, .40, 6, .15, .07, .008); ezgi(MU, CE, EZ, 7.2, .40, .09, .15, 12, b1=18)
vals(MU, AK, 14.4, .32, 9, .2, .09, .008); ezgi(MU, CE, EZ, 14.4, .32, .10, .1, 12); ezgi(MU, klarnet, EZ, 14.4, .32, .024, -.3); ezgi(MU, CE, EZ, 14.4+24*.32, .32, .09, .1, 12, b1=3)
for k in range(12): ek(MU, cele((62,67,71,74)[k%4]+12*(1+k//4), 1.2), 22.6+k*.07, .035, -.5+.08*k)
# 5) gece yarısı: ninni müzik kutusunda
ezgi(MU, KU, EZ, 24.6, .5, .13, .1, 12, b1=9)
for A, q in ((AK[0],24.6),(AK[1],26.1),(AK[2],27.6)): [ek(MU, yayli(m, 1.7, .5), q, .009, .1) for m in A]
# 6) sokak: yorgun adımlar, pencere görünür
for q, m in ((29.5,64),(30.3,67),(31.0,62)): ek(MU, piyano(m, 2.6), q, .11, -.1)
for m in (43,50,59,62,67): ek(MU, yayli(m, 3.0, 1.7), 31.3, .012, .1)
for k, m in enumerate((67,71,74,79,83,86)): ek(MU, cele(m+12, 2.4), 32.0+k*.11, .07, -.4+.15*k)
for q, m in ((32.9,79),(33.5,78),(34.0,74)): ek(MU, piyano(m, 2.4), q, .13)
# 7) "Senin": ninni piyanoda, sarılınca bütün çalgılar
B0, V = 34.7, .46
ezgi(DU, PI_, EZ, B0, V, .16); vals(DU, AK, B0, V, 8, .12, .05, .010); ezgi(DU, lambda m, d: yayli(m, d*1.05, .12), EZ, B0+9*V, V, .022, .1, b0=9); ezgi(DU, KU, EZ, B0+9*V, V, .09, .25, 12, b0=9)
E1 = B0+24*V; ezgi(DU, PI_, EZ, E1, .44, .15, b1=9); vals(DU, AK, E1, .44, 3, .12, .05, .010); ezgi(DU, KU, EZ, E1, .44, .08, .25, 12, b1=9)
for m in (43,55,59,62,67): ek(DU, yayli(m, 2.6, .5), 49.3-1.5, .008, .2)
# efektler
ruz = bant(rng.standard_normal((2,N)), 200, 800); acik_ = np.clip(t/.3,0,1)*np.clip((4.1-t)/.3,0,1)+np.clip((t-29.3)/.3,0,1)*np.clip((34.7-t)/.4,0,1); FX += ruz*(.022+.012*np.sin(2*np.pi*.23*t))*acik_
for k in range(6): tik(4.2+k*.5, .035, 2100)                                            # koridor saati
tik(13.0, .08, 900)
for k in range(15): x = T(.15); ek(FX, bant(rng.standard_normal(len(x)), 1800, 5200)*np.sin(np.pi*x/.15)**2, 14.35+k*.21, .045, .2)        # kalem
motor(18.4, 4.5, .012); tik(23.05, .12, 1200)
for k in range(3): ek(FX, can(55, 3.6), 23.75+k*1.55, .075, -.3)                       # gece yarısı
for b in range(2):
    for k in range(3): patla(23.6+.5+.75*k+2.2*b, .11)
for k in range(3): kar_adim(29.5+k*.476, .16)
vis(34.6, .4, .03); vis(39.8, .5, .05); vis(40.3, .4, .04)
C = [(0,2.95,.4),(3.8,6.3,4.2),(6.85,10.6,7.4),(11.1,13.38,11.7),(13.8,17.25,14.6),(17.55,20.35,18.9),(20.9,22.5,24.0),(22.63,24.0,25.9),(24.48,27.08,30.0),(27.58,29.12,35.0),(29.6,30.72,37.2),(30.86,31.98,38.6),(32.5,35.45,43.2),(36.05,37.95,46.9)]
bitir('ay', C, (14.5,23), (39.5,45), [(0,3),(3.9,2),(7,0),(23.4,0),(24.2,3),(29.2,3),(31.8,3),(34.5,1)], kontrol=((26.8,29.4),(32.6,34.6),(41,43),(48.8,50.4)))
