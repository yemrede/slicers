# Yapabilirim: özgün ezgi (sol majör; merak ve oyun: pizzicato + klarnet, doruk piyano + çelesta), vitrin, kalem, yazıcı, devrilme, anlatım.   python3 yapabilirim_ses.py
from ses_ortak import *
MU, DU, FX, t, N = kur(47.8)
EZ = [(0,67,.5),(.5,71,.5),(1,74,1),(2,79,1.5),(3.5,78,.5),(4,76,1),(5,72,1),(6,74,2),(8,72,.5),(8.5,76,.5),(9,79,1),(10,83,1),(11,81,1),(12,79,1),(13,78,1),(14,79,2)]
AK = [(43,59,62,67),(48,60,64,67),(45,60,64,69),(50,60,66,69)]
CE = lambda m, d: cele(m, 1.5); PI_ = lambda m, d: piyano(m, 2.4); KL = klarnet; KU = lambda m, d: kutu(m, 2.2)
def yuru(H, t0, V, n, g=.15, o0=0):                              # dört vuruşluk hafif yürüyüş
    for o in range(n):
        A = AK[(o+o0) % 4]
        for b in range(4): ek(H, pizz(A[0]+(0,0,7,0)[b], .5), t0+(4*o+b)*V, g*(1 if b % 2 == 0 else .5), -.2); [ek(H, pizz(m, .3), t0+(4*o+b+.5)*V, g*.34, .3) for m in A[1:]]
for q, m in ((.1,79),(.45,83),(.8,86),(1.3,83),(1.9,79)): ek(MU, kutu(m), q, .10, .2)                                   # vitrin
yuru(MU, 0.0, .36, 3, .10); 
for q, m in ((4.6,67),(5.3,66),(6.2,64),(7.3,62)): ek(MU, piyano(m, 3.0), q, .13, -.1)                                # sıkılan çocuk
for m in (40,47,55,59): ek(MU, yayli(m, 4.2, .9), 4.5, .009, .1)
for q, m in ((9.0,74),(9.3,79),(9.6,83),(10.3,86)): ek(MU, cele(m, 1.6), q, .09, .1)                                   # fikir
yuru(MU, 10.9, .30, 7, .15); ezgi(MU, KL, EZ, 10.9, .30, .030, -.1); ezgi(MU, CE, EZ, 10.9+16*.30, .30, .10, .15, b1=11); ezgi(MU, KL, EZ, 10.9+16*.30, .30, .020, -.2, b1=11)
for q, m in ((19.2,74),(19.45,76),(19.7,78)): ek(MU, pizz(m, .4), q, .12, .1)                                            # yalpalama
for q, m in ((21.3,67),(22.1,66),(22.9,64)): ek(MU, piyano(m, 3.0), q, .13, -.1)
for m in (40,52,55,59): ek(MU, yayli(m, 3.6, 1.0), 21.0, .009, .1)
for q, m in ((24.5,67),(25.1,69),(25.7,71),(26.3,74)): ek(MU, piyano(m, 2.6), q, .13)                                    # yeni fikir
for m in (48,55,60,64): ek(MU, yayli(m, 2.8, .8), 24.4, .009, .1)
yuru(MU, 26.8, .28, 2, .15, 2); ezgi(MU, KL, EZ, 26.8, .28, .032, -.1, b0=8)
B0, V2 = 29.1, .46                                                                                                 # ayakta duruyor: doruk
ezgi(DU, PI_, EZ, B0, V2, .17); ezgi(DU, KU, EZ, B0, V2, .10, .2, 12); ezgi(DU, lambda m, d: yayli(m, d*1.05, .12), EZ, B0+2*V2, V2, .022, .1, b0=2)
for o in range(4): A = AK[(0,1,2,3)[o]]; ek(DU, piyano(A[0], 2.6), B0+4*o*V2, .13, -.2); [ek(DU, yayli(m, 4*V2*1.05, .4), B0+4*o*V2, .008, .1) for m in A[1:]]; [ek(DU, pizz(A[0]+12, .5), B0+(4*o+b)*V2, .09, -.1) for b in (1,2,3)]
for q, m in ((37.0,71),(37.5,74),(38.0,79),(38.6,83)): ek(MU, kutu(m), q, .10, .2)
for m in (43,55,59,62): ek(MU, yayli(m, 3.2, .8), 36.6, .009, .1)
for k, m in enumerate((67,71,74,79,83)): ek(MU, piyano(m, 3.2), 39.9+k*.42, .11, -.1+.05*k)                               # kapanış
for m in (43,50,59,62,67): ek(MU, yayli(m, 4.6, 1.2), 39.7, .008, .1); ek(MU, yayli(m, 3.4, .8), 44.2, .007, .1)
for q, m in ((44.6,79),(45.1,83),(45.6,86),(46.1,91)): ek(MU, kutu(m), q, .09, .2)
# efektler
def kalem(t0, n, g=.045):
    for k in range(n): x = T(.15); ek(FX, bant(rng.standard_normal(len(x)), 1800, 5200)*np.sin(np.pi*x/.15)**2, t0+k*.21, g, .2)
zil_(.08, .05, 91); tik(.25, .05, 900); tik(.38, .05, 850)                                                            # dükkân zili, cama değen eller
for k in range(4): adim(2.3+k*.39, .05, 260)
vis(4.3, .3, .03); motor(4.55, 1.2, .006); tik(5.9, .08, 420); vis(6.7, .7, .025, 300, 1200)                          # araba köşeye, iç çekiş
zil_(9.8, .07, 91); kalem(11.0, 9); tik(13.45, .06, 1200)
motor(13.7, 4.2, .012); zil_(18.0, .06, 88); vis(17.9, .5, .03)
for k in range(5): tik(19.15+k*.17, .06+.01*k, 700)                                                                   # tekerlekler takırdar
vis(19.95, .4, .04); x = T(.2); ek(FX, np.sin(2*np.pi*130*x)*np.exp(-x*22), 20.37, .30); tik(20.37, .20, 420); tik(20.62, .09, 500); tik(20.80, .05, 560)
vis(24.1, .3, .025); tik(25.95, .07, 1300); kalem(26.9, 8)
for k in range(5): tik(29.02+k*.13, .055, 760-20*k)
tik(29.80, .10, 420); zil_(30.35, .08, 91); vis(30.3, .5, .05); [zil_(30.45+.11*k, .045, 86+k*2) for k in range(6)]
vis(31.55, .45, .05); [tik(31.95+k*.27, .035, 1900) for k in range(6)]; zil_(32.0, .05, 95)                               # alkış
vis(33.6, .3, .03); zil_(33.75, .04, 91); vis(39.45, .4, .04)
C = [(0,3.74,.2),(4.48,8.05,4.85),(8.78,11.72,9.25),(12.03,14.45,14.0),(14.78,16.55,16.65),(16.87,18.15,20.0),(18.61,19.85,21.75),(20.40,22.42,24.6),(22.72,23.88,27.0),(24.24,26.2,29.4),(26.44,27.3,32.0),(27.77,30.55,34.0),(30.76,32.33,37.15),(32.64,34.14,40.2),(34.32,36.15,42.0),(36.54,38.48,44.5)]
bitir('yapabilirim', C, (11,19), (30,36.4), [(0,1),(4.3,1),(4.6,2),(9,1),(10.9,0),(19,0),(21,3),(24.4,2),(26.8,1),(29,1),(37,3),(39.4,5),(47,5)], son=1.0, kontrol=((18.4,20),(31.4,31.9),(43.8,44.4),(46.5,47.5)))
