# Pıtır'ın Yaması: özgün ninni (yalnız müzik kutusu -> sessizlik -> piyano -> tüm çalgılarla vals), efektler ve anlatım.
# Kullanım: python3 pitir_ses.py   (marka/anlatim-pitir.mp3 -> marka/ses-pitir.wav)   Anlatım: ElevenLabs eleven_v4, "Elif - Gentle and Melodic"
import subprocess, os
import numpy as np
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'marka'); SR = 48000; SURE = 54.5; N = int(SR*SURE); rng = np.random.default_rng(4)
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
# ninni (fa majör, 3/4): (vuruş, nota, uzunluk) ve ölçü akorları
EZ = [(0,72,2),(2,69,1),(3,70,2),(5,67,1),(6,69,1),(7,65,1),(8,67,1),(9,65,3),(12,74,2),(14,72,1),(15,70,2),(17,69,1),(18,67,1),(19,69,1),(20,64,1),(21,65,3)]
AK = [(41,57,60),(43,58,62),(48,53,57),(41,57,60),(46,58,62),(43,58,62),(48,58,64),(41,57,60)]
def ezgi(H, f, t0, V, b0, b1, g, pan=.1, okt=0, uz=1.):
    for b, m, d in EZ:
        if b0 <= b < b1: ek(H, f(m+okt, max(.3, d*V*uz)), t0+(b-b0)*V, g, pan)
sus = lambda a, b, d=.5: np.clip((t-a)/.05,0,1)*np.clip((b-t)/d,0,1)
# 1) gece: tek müzik kutusu; otobüs: alçak yaylılar
ezgi(MU, lambda m, d: kutu(m, 3), .4, .78, 0, 6, .15, .1, 12)
for q, A, d in ((.4,(41,57),2.4),(2.75,(43,58),2.2),(5.0,(38,53,57),2.4),(7.3,(46,53,58),2.8)):
    for m in A: ek(MU, yayli(m+(12 if m < 50 else 0), d, .8), q, .012, .25)
for q, m in ((5.2,69),(6.0,65),(7.4,74),(8.2,70),(9.0,69)): ek(MU, piyano(m, 3), q, .1, -.15)
# 2) fotoğraf ve model: umutlu, yükselen; 19.0'da kesilir
for o, A in enumerate(((41,57,60),(43,58,62),(46,58,62),(48,58,64),(48,60,64))):
    for k in range(3): ek(MU, pizz(A[0] if k == 0 else A[k]), 10.2+(o*3+k)*.58, .16, -.25)
ezgi(MU, lambda m, d: kutu(m, 2), 10.2, .58, 0, 9, .09, .2, 12)
for k in range(26): ek(MU, kutu((65,67,69,72,74)[k%5]+12*(1+k//10), 1.5), 15.0+k*.115, .035+.0012*k, -.6+.048*k)
for m in (58,62,65,72,77): ek(MU, kutu(m+12, 2.6), 18.0, .07, .02*(m-65)); ek(MU, yayli(m, 1.0, .3), 18.0, .007)
MU *= 1-np.clip((t-18.9)/.35,0,1)*(t < 24)       # sırtı boş: müzik susar
ek(MU, piyano(38, 3.5), 22.5, .16)
# 3) hatıra: piyano ninni; Claude: aynı ezgi, dikişler nota olur
ezgi(MU, lambda m, d: piyano(m, 2.6), 24.1, .43, 0, 9, .2)
for o in range(3): ek(MU, piyano(AK[o][0], 2.4), 24.1+o*1.29, .16, -.2); [ek(MU, yayli(m, 1.4, .3), 24.1+o*1.29, .010, .3) for m in AK[o][1:]]
for o in range(11):
    A = AK[(o+3)%8]; q = 27.97+o*1.1
    for k in range(3): ek(MU, pizz(A[0] if k == 0 else A[k]), q+k*.367, .15, -.2)
    if o < 10: [ek(MU, yayli(m, 1.15, .3), q, .006, .35) for m in A[1:]]
for i in range(22): ek(MU, kutu((65,67,69,72,74,77,79,81)[(i*3)%8]+12, 1.2), 30.5+i/14, .07, -.4+.036*i)
ezgi(MU, lambda m, d: kutu(m, 1.8), 34.6, .367, 12, 24, .1, .2, 12)
# 4) sabah: seyrek; yama: neredeyse sessiz; sarılma: tüm çalgılar
for q, m in ((39.6,72),(40.6,69),(41.4,70),(42.3,67),(43.8,69),(44.5,65)): ek(MU, kutu(m+12, 2.6), q, .11, .1)
for m in (65,69): ek(MU, yayli(m, 3.6, 1.0), 39.6, .006, .2)
B0, V = 45.4, .375
ezgi(DU, lambda m, d: piyano(m, 2), B0, V, 0, 24, .2); ezgi(DU, lambda m, d: kutu(m, 2), B0, V, 0, 24, .1, .3, 12); ezgi(DU, lambda m, d: yayli(m, d*1.05, .07), B0, V, 0, 24, .022, .1); ezgi(DU, klarnet, B0, V, 9, 24, .04, -.4, -5+5)
for o in range(8):
    A = AK[o]; q = B0+o*3*V; ek(DU, pizz(A[0]), q, .26, -.1); ek(DU, piyano(A[0], 1.6), q, .12, -.2)
    for k in (1, 2): ek(DU, pizz(A[k]), q+k*V, .13, .3); ek(DU, piyano(A[k], .7), q+k*V, .05, .3)
    for m in A[1:]: ek(DU, yayli(m, 3*V*1.05, .2), q, .012, .4)
# efektler
def tik(t0, g=.35, f=1500): x = T(.09); ek(FX, rng.standard_normal(len(x))*np.exp(-x/.0025), t0, g*.8); ek(FX, np.sin(2*np.pi*f*x)*np.exp(-x/.012)+.8*np.sin(2*np.pi*230*x)*np.exp(-x/.022), t0+.004, g)
g_ = bant(rng.standard_normal((2,N)), 40, 260); v = np.clip((t-6.5)/3.5,0,1); FX += g_*(.05+.13*v)*np.clip((t-4.6)/.05,0,1)*np.clip((10.0-t)/1.5,0,1)*(1+.5*np.sin(2*np.pi*(17+9*v)*t))     # otobüs
hs = bant(rng.standard_normal((2,N)), 2500, 9000); FX += hs*.05*np.clip((t-6.3)/.02,0,1)*np.exp(-np.clip(t-6.3,0,9)*5)                                          # kapı havası
FX += hs*.006*np.clip((t-11.7)/.2,0,1)*np.clip((13.0-t)/.2,0,1); tik(13.05, .16, 2300); tik(14.7, .2, 1200)
for k in range(8): tik(19.4+k*.6, .028, 2400 if k%2 else 1900)     # sessizlikte saat
for k in range(12): FX += 0; x = T(.16); ek(FX, bant(rng.standard_normal(len(x)), 1500, 5000)*np.sin(np.pi*x/.16)**2, 24.1+k*.238, .035, .2)          # ip
rk = np.random.default_rng(2); q = 27.7
while q < 29.25: tik(q, rk.uniform(.05,.09), rk.uniform(1500,2100)); q += rk.uniform(.045,.085)
tik(33.6, .3)                                        # yama yerine oturur
def motor(t0, d, g): x = T(d); f = 320+100*np.sign(np.sin(2*np.pi*1.7*x))+55*np.sin(2*np.pi*.9*x); ek(FX, (np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR))*np.minimum(1,x/.3)*np.minimum(1,(d-x)/.4)*(.7+.3*np.sin(2*np.pi*13*x)), t0, g)
motor(34.6, 3.3, .012)
kus = lambda t0, f0: ek(FX, np.sin(2*np.pi*np.cumsum(f0+500*np.sin(2*np.pi*14*T(.16)))/SR)*np.sin(np.pi*T(.16)/.16), t0, .012, .6)
for q, f in ((39.5,3600),(39.75,3900),(40.9,3500),(42.6,3700),(42.85,4000),(44.6,3600),(48.8,3800)): kus(q, f)
def yanki(H):
    for d, g in ((.029,.2),(.043,.17),(.079,.13),(.127,.1),(.193,.08),(.31,.06)): k = int(d*SR); H[:,k:] += H[:,:-k]*g
rms0 = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9); yanki(MU); yanki(DU)
MU *= 10**((-22.0-rms0(MU[:, int(24*SR):int(38*SR)]))/20); DU *= 10**((-18.3-rms0(DU[:, int(46*SR):int(53*SR)]))/20); MU *= 10**(np.interp(t, [0,23.5,24.3,27.2,28,45.4], [4.5,4.5,0,0,3.5,4.5])/20); mz = MU+DU
# 4) anlatım: (kaynakta başlangıç, bitiş, filmde yeri)
ses = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',os.path.join(M,'anlatim-pitir.mp3'),'-af','highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
C = [(0,2.45,.55),(2.88,4.74,5.0),(4.74,7.05,7.05),(7.44,9.6,10.6),(9.88,12.8,14.85),(13.06,14.4,19.55),(14.6,16.2,21.3),(17.36,19.1,24.6),(19.24,20.5,27.95),(20.5,21.35,30.45),(21.6,23.2,35.2),(23.56,24.95,41.3),(25.28,27.12,45.6),(27.46,30.51,50.5)]
an = np.zeros(N); acik = np.zeros(N)
for a, b, q in C:
    s = ses[int(a*SR):int(b*SR)].copy(); s *= .08/np.sqrt((s[np.abs(s)>.01]**2).mean()); f = int(.04*SR); s[:f] *= np.linspace(0,1,f); s[-f:] *= np.linspace(1,0,f); i = int(q*SR); an[i:i+len(s)] += s; acik[max(0,i-int(.15*SR)):i+len(s)] = 1
k = 350; z = np.convolve(np.pad(acik[::48],(k,k),'edge'), np.ones(k)/k, 'same')[k:-k]; z = np.interp(np.arange(N), np.arange(len(z))*48, z)
an *= 10**(-17/20)/np.sqrt((an[np.abs(an)>.01]**2).mean()); rms = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9)
al = lambda H, a, b: H[..., int(a*SR):int(b*SR)]
mix = mz*(1-z*.55) + FX + an; f = np.ones(N); q = int(1.3*SR); f[-q:] = np.linspace(1,0,q)**1.4; mix *= f; mix = np.tanh(mix*1.05)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=2.5dB,alimiter=limit=0.84:level=false','-ar',str(SR),os.path.join(M,'ses-pitir.wav')],input=mix.T.astype(np.float32).tobytes(),check=True)
for a, b, q in C: print(f'{q:5.2f}-{q+b-a:5.2f} ses {rms(al(an,q,q+b-a)):.1f}  müzik {rms(al(mz*(1-z*.55),q,q+b-a)):.1f}  efekt {rms(al(FX,q,q+b-a)):.1f}')
for a, b in ((3.2,4.8),(12.9,14.6),(17.9,18.9),(19,19.5),(23,24),(31.4,34.4),(43.6,45.3),(47.7,50)): print(f'{a}-{b} toplam {rms(al(mix,a,b)):.1f}')
