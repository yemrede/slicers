# Pati'nin Tekerlekleri: özgün müzik (karda yalnız piyano -> umut -> sessizlik -> koşu), efektler ve anlatım.
# Kullanım: python3 pati_ses.py   (marka/anlatim-pati.mp3 -> marka/ses-pati.wav)   Anlatım: ElevenLabs eleven_v4, "Elif - Gentle and Melodic"
import subprocess, os
import numpy as np
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'marka'); SR = 48000; SURE = 52.5; N = int(SR*SURE); rng = np.random.default_rng(4)
hz = lambda m: 440*2**((m-69)/12); T = lambda d: np.arange(int(SR*d))/SR
def ek(H, s, t0, g=1., pan=0.):
    i = int(t0*SR); s = s[max(0,-i):]; i = max(0, i); j = min(N, i+len(s))
    if i < N: H[0,i:j] += s[:j-i]*g*np.sqrt((1-pan)/2); H[1,i:j] += s[:j-i]*g*np.sqrt((1+pan)/2)
def bant(x, lo=None, hi=None):                     # FFT süzgeci
    F = np.fft.rfft(x, axis=-1); f = np.fft.rfftfreq(x.shape[-1], 1/SR); w = np.ones_like(f)
    if lo: w *= 1/(1+(lo/np.maximum(f,1))**6)
    if hi: w *= 1/(1+(f/hi)**6)
    return np.fft.irfft(F*w, x.shape[-1], axis=-1)
def piyano(m, d=2.6):
    t = T(d); f = hz(m); return sum(a*np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(.8+.55*k)) for k, a in ((1,1),(2,.42),(3,.2),(4,.09),(5,.04)))*np.minimum(1, t/.005)*np.minimum(1, (d-t)/.1)
def yayli(m, d, at=.12):
    t = T(d); f = hz(m); v = 1+.004*np.sin(2*np.pi*5.3*t)*np.minimum(1, t/.35); return sum(np.sin(2*np.pi*np.cumsum(f*k*v*dd)/SR)/k**1.5 for k in range(1, 7) for dd in (.997, 1.003))*np.minimum(1, t/at)*np.minimum(1, (d-t)/.15)
def akordeon(m, d):
    t = T(d); f = hz(m); return sum(np.sin(2*np.pi*f*k*dd*t)/k**1.1 for k in (1,2,3,4,5,6) for dd in (1, 1.006))*np.minimum(1, t/.04)*np.minimum(1, (d-t)/.08)*(1+.12*np.sin(2*np.pi*6*t))
MU = np.zeros((2,N)); DU = np.zeros((2,N)); FX = np.zeros((2,N)); t = np.arange(N)/SR
def kutu(m, d=2.2):                                # müzik kutusu
    x = T(d); f = hz(m); return (np.sin(2*np.pi*f*x)*np.exp(-x*2.2)+.35*np.sin(2*np.pi*f*3.93*x)*np.exp(-x*7)+.16*np.sin(2*np.pi*f*9.2*x)*np.exp(-x*16))*np.minimum(1,x/.002)*np.minimum(1,(d-x)/.1)
def klarnet(m, d):                                 # canavarın çalgısı: sıcak, tek harmonikli
    x = T(d); f = hz(m); v = 2*np.pi*np.cumsum(f*(1+.004*np.sin(2*np.pi*5*x)*np.minimum(1,x/.3)))/SR; return (np.sin(v)+.38*np.sin(3*v)+.16*np.sin(5*v)+.08*np.sin(2*v))*np.minimum(1,x/.05)*np.minimum(1,(d-x)/.09)
def pizz(m, d=.7): x = T(d); f = hz(m); return sum(np.sin(2*np.pi*f*k*x)/k*np.exp(-x*(5+3*k)) for k in range(1,6))*np.minimum(1,x/.003)
sus = lambda a, b, d=.5: np.clip((t-a)/.05,0,1)*np.clip((b-t)/d,0,1)
# ana ezgi (re majör, 4/4; vuruş, nota, uzunluk) ve ölçü akorları
EZ = [(0,69,1),(1,74,1),(2,78,1.5),(3.5,76,.5),(4,74,1),(5,71,1),(6,74,2),(8,71,1),(9,74,1),(10,79,1.5),(11.5,78,.5),(12,76,1),(13,73,1),(14,76,2),
      (16,78,1),(17,81,1),(18,83,1.5),(19.5,81,.5),(20,79,1),(21,78,1),(22,74,2),(24,76,1),(25,78,.5),(25.5,79,.5),(26,78,1),(27,76,1),(28,74,4)]
AK = [(38,62,66,69),(35,62,66,71),(43,62,67,71),(45,61,64,69),(38,62,66,69),(43,62,67,71),(45,61,64,69),(38,62,66,69)]
def ezgi(H, f, t0, V, b0, b1, g, pan=.1, okt=0, uz=1.):
    for b, m, d in EZ:
        if b0 <= b < b1: ek(H, f(m+okt, max(.3, d*V*uz)), t0+(b-b0)*V, g, pan)
# 1) kar: seyrek piyano, alçak yaylı
for q, m in ((.2,62),(1.0,65),(1.8,69),(3.0,67),(3.8,65),(4.4,62)): ek(MU, piyano(m, 3.2), q, .13, -.1); ek(MU, kutu(m+24, 2.4), q+.02, .03, .3)
for q, A, d in ((.1,(38,57,62),2.7),(2.6,(34,58,62),2.7)):
    for m in A: ek(MU, yayli(m+(12 if m < 40 else 0), d, .9), q, .011, .2)
# 2) söz: ezgi ilk kez, yumuşak
V = .62; ezgi(MU, lambda m, d: piyano(m, 2.8), 5.2, V, 0, 8, .16)
for o in range(2): [ek(MU, yayli(m, 4*V*1.05, .5), 5.2+o*4*V, .009, .3) for m in AK[o][1:]]; ek(MU, piyano(AK[o][0], 3), 5.2+o*4*V, .15, -.2)
# 3) ölç, çiz, bas: neşeli pizzicato + ksilofon
V = .4; q0 = 10.2
for o in range(7):
    A = AK[o%8]; q = q0+o*4*V
    for k in range(4): ek(MU, pizz(A[0] if k%2 == 0 else A[1+k//2]), q+k*V, .17, -.25); ek(MU, pizz(A[2+k%2]+12, .4), q+(k+.5)*V, .06, .35)
    if o > 1: [ek(MU, yayli(m, 4*V*1.03, .4), q, .006, .3) for m in A[1:]]
ezgi(MU, lambda m, d: kutu(m, 1.8), q0, V, 0, 28, .085, .2, 12)
for k in range(14): ek(MU, kutu((62,66,69,74)[k%4]+12*(1+k//5), 1.2), 20.5+k*.09, .03, -.5+.07*k)
# 4) ilk deneme: iki temkinli nota, sonra susar; vazgeçmedi: piyano döner
for k, m in enumerate((50,57,50,57)): ek(MU, pizz(m), 22.4+k*.45, .15, -.2)
for q, m in ((25.3,57),(26.9,62),(27.5,66),(28.1,69),(28.7,71),(29.3,74),(29.9,76),(30.4,78)): ek(MU, piyano(m, 2.4), q, .12, .05)
for m in (57,61,64): ek(MU, yayli(m, 4.0, 1.4), 27.2, .008, .2)
# 5) adım: tek tek, her adıma bir nota
for q, m in ((31.2,62),(31.95,69),(32.7,66),(33.7,71),(34.45,74),(34.7,78),(34.9,81)): ek(MU, kutu(m+12, 2.4), q, .1, .15); ek(MU, piyano(m, 2.4), q, .11, -.1)
for m in (57,62,64): ek(MU, yayli(m, 4.0, 2.4), 31.2, .010, .25)
# 6) koşu ve kapanış: bütün çalgılar
B0, V = 35.2, .345
ezgi(DU, lambda m, d: piyano(m, 2), B0, V, 0, 32, .2); ezgi(DU, lambda m, d: kutu(m, 2), B0, V, 0, 32, .1, .3, 12); ezgi(DU, lambda m, d: yayli(m, d*1.05, .07), B0, V, 0, 32, .024, .1); ezgi(DU, klarnet, B0, V, 8, 32, .035, -.4)
for o in range(8):
    A = AK[o]; q = B0+o*4*V
    for k in range(4):
        ek(DU, pizz(A[0]+(7 if k == 2 else 0)), q+k*V, .24, -.1); ek(DU, pizz(A[1+k%3]+12), q+(k+.5)*V, .11, .35); ek(DU, piyano(A[1+k%3], .7), q+(k+.5)*V, .05, .25)
        x = T(.05); ek(DU, bant(rng.standard_normal(len(x)), 5000, 12000)*np.exp(-x*70), q+(k+.5)*V, .05, .4)
        if k%2 == 0: x = T(.16); ek(DU, np.sin(2*np.pi*np.cumsum(58+70*np.exp(-x*45))/SR)*np.exp(-x*20), q+k*V, .28)
    [ek(DU, yayli(m, 4*V*1.05, .2), q, .012, .4) for m in A[1:]]
ezgi(DU, lambda m, d: piyano(m, 3.2), 46.35, .5, 24, 29, .17); ezgi(DU, lambda m, d: kutu(m, 3), 46.35, .5, 24, 29, .07, .2, 12)
for A, q, d in ((AK[6],46.35,2.0),(AK[7],48.35,4.1)): [ek(DU, yayli(m, d, .5), q, .011, .3) for m in A[1:]]; ek(DU, piyano(A[0], 4), q, .18, -.2)
# efektler
def tik(t0, g=.35, f=1500): x = T(.09); ek(FX, rng.standard_normal(len(x))*np.exp(-x/.0025), t0, g*.8); ek(FX, np.sin(2*np.pi*f*x)*np.exp(-x/.012)+.8*np.sin(2*np.pi*230*x)*np.exp(-x/.022), t0+.004, g)
rz = bant(rng.standard_normal((2,N)), 200, 900); FX += rz*(.022+.012*np.sin(2*np.pi*.23*t))*np.clip(t/.5,0,1)*np.clip((5.1-t)/.4,0,1)                 # rüzgâr
def gicir(t0, g=.06, d=.13): x = T(d); ek(FX, bant(rng.standard_normal(len(x)), 1200, 5200)*np.sin(np.pi*x/d)**1.4*(.6+.4*np.sin(2*np.pi*70*x)), t0, g, rng.uniform(-.3,.3))  # karda adım
def hav(t0, f=520, g=.09, d=.13): x = T(d); f_ = f*(1+.55*np.sin(np.pi*np.minimum(1,x/d*1.2))); v = 2*np.pi*np.cumsum(f_)/SR; s = sum(np.sin(k*v)/k for k in range(1,7)); s = s+.35*bant(rng.standard_normal(len(x)), 500, 3000); ek(FX, s*np.sin(np.pi*x/d)**.7, t0, g)
def inilti(t0, d=.5, g=.02, f=900): x = T(d); ek(FX, np.sin(2*np.pi*np.cumsum(f*(1.12-.3*x/d+.02*np.sin(2*np.pi*9*x)))/SR)*np.sin(np.pi*x/d), t0, g)
inilti(1.0+3.0, .45); 
for k in range(4): gicir(1.75+k*.36, .055)
for k in range(8): tik(10.35+k*.14, .05, 2600)                                                                                              # mezura
for k in range(11): x = T(.15); ek(FX, bant(rng.standard_normal(len(x)), 1800, 5200)*np.sin(np.pi*x/.15)**2, 12.55+k*.19, .045, .2)       # kalem
def motor(t0, d, g): x = T(d); f = 320+100*np.sign(np.sin(2*np.pi*1.7*x))+55*np.sin(2*np.pi*.9*x); ek(FX, (np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR))*np.minimum(1,x/.3)*np.minimum(1,(d-x)/.4)*(.7+.3*np.sin(2*np.pi*13*x)), t0, g)
motor(14.9, 5.2, .012); tik(20.3, .12, 1200)
for k in range(5): tik(22.75+k*.28, .06, 900)                                                                                                # yerde patiler
x = T(.35); ek(FX, np.sin(2*np.pi*np.cumsum(70+60*np.exp(-x*30))/SR)*np.exp(-x*13), 24.5, .32); tik(24.52, .2, 700); inilti(24.95, .4, .022)
for k in range(9): tik(28.75+k*.135, .07, 1800+60*k)                                                                                       # vida
tik(30.15, .22, 1500)
for q in (32.0,32.35,33.75,34.05,34.5,34.75,34.95): gicir(q, .075)
for k in range(26): gicir(35.25+k*.192, .05 if k%2 else .065, .1)
FX += bant(rng.standard_normal((2,N)), 700, 2600)*.012*sus(35.2, 40.2, .5)                                                                    # tekerlek karda
hav(34.95, 540, .06); hav(36.6); hav(36.85, 570); hav(39.3, 560, .08); hav(44.55, 540, .06); hav(46.2, 580, .06)
def yanki(H):
    for d, g in ((.029,.2),(.043,.17),(.079,.13),(.127,.1),(.193,.08),(.31,.06)): k = int(d*SR); H[:,k:] += H[:,:-k]*g
rms = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9); al = lambda H, a, b: H[..., int(a*SR):int(b*SR)]
yanki(MU); yanki(DU); MU *= 10**((-22.0-rms(al(MU,10.5,21)))/20); DU *= 10**((-17.6-rms(al(DU,35.4,40)))/20); mz = MU*10**(np.interp(t, [0,9.8,10.4,30.8,31.2], [4,4,0,0,4])/20)+DU
# anlatım: (kaynakta başlangıç, bitiş, filmde yeri)
ses = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',os.path.join(M,'anlatim-pati.mp3'),'-af','highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
C = [(0,1.88,.5),(2.08,3.66,2.75),(4.95,6.2,5.4),(6.26,9.15,6.85),(10.02,11.5,10.4),(11.78,12.6,12.8),(12.82,13.75,14.95),(14.2,16.97,16.1),(16.98,19.76,19.0),(20.3,21.3,22.6),(21.42,22.4,24.8),(22.94,24.52,26.8),(24.6,26.55,28.7),(26.95,29.02,31.15),(29.6,30.66,33.75),(31.16,33.0,40.45),(33.06,35.58,42.65),(35.95,38.03,48.55)]
an = np.zeros(N); acik = np.zeros(N)
for a, b, q in C:
    s = ses[int(a*SR):int(b*SR)].copy(); s *= .08/np.sqrt((s[np.abs(s)>.01]**2).mean()); f = int(.04*SR); s[:f] *= np.linspace(0,1,f); s[-f:] *= np.linspace(1,0,f); i = int(q*SR); an[i:i+len(s)] += s; acik[max(0,i-int(.15*SR)):i+len(s)] = 1
k = 350; z = np.convolve(np.pad(acik[::48],(k,k),'edge'), np.ones(k)/k, 'same')[k:-k]; z = np.interp(np.arange(N), np.arange(len(z))*48, z)
an *= 10**(-17/20)/np.sqrt((an[np.abs(an)>.01]**2).mean())
mix = mz*(1-z*.6) + FX*(1-z*.35) + an; f = np.ones(N); q = int(1.3*SR); f[-q:] = np.linspace(1,0,q)**1.4; mix *= f; mix = np.tanh(mix*1.05)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=2.5dB,alimiter=limit=0.84:level=false','-ar',str(SR),os.path.join(M,'ses-pati.wav')],input=mix.T.astype(np.float32).tobytes(),check=True)
for a, b, q in C: print(f'{q:5.2f}-{q+b-a:5.2f} ses {rms(al(an,q,q+b-a)):.1f}  müzik {rms(al(mz*(1-z*.6),q,q+b-a)):.1f}  efekt {rms(al(FX,q,q+b-a)):.1f}')
for a, b in ((9.7,10.4),(23.7,24.4),(26,26.8),(35.4,40.2),(45.3,48.4)): print(f'{a}-{b} toplam {rms(al(mix,a,b)):.1f}')
