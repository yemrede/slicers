# Işığı Saklayan Değnek: özgün müzik (karanlık -> merak -> sönük -> parıltı -> fırtına -> cesaret), efektler ve anlatım.
# Kullanım: python3 degnek_ses.py   (marka/anlatim-degnek.mp3 -> marka/ses-degnek.wav)   Anlatım: ElevenLabs eleven_v4, "Elif - Gentle and Melodic"
import subprocess, os
import numpy as np
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'marka'); SR = 48000; SURE = 53.0; N = int(SR*SURE); rng = np.random.default_rng(4)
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
def cele(m, d=1.6): x = T(d); f = hz(m); return sum(a*np.sin(2*np.pi*f*k*x)*np.exp(-x*e) for k, a, e in ((1,1,2.6),(2,.5,4),(3,.12,7),(4.0,.2,9)))*np.minimum(1,x/.003)*np.minimum(1,(d-x)/.1)          # çelesta
# özgün ezgi (la minör -> do majör, 3/4; vuruş, nota, uzunluk) ve ölçü akorları
EZ = [(0,69,1),(1,72,1),(2,76,1),(3,74,2),(5,72,1),(6,71,1),(7,74,1),(8,77,1),(9,76,3),(12,72,1),(13,76,1),(14,79,1),(15,81,2),(17,79,1),(18,77,1),(19,76,1),(20,74,1),(21,72,3)]
AK = [(45,57,60,64),(43,59,62,67),(41,57,60,65),(48,60,64,67),(45,57,60,64),(41,57,60,65),(43,59,62,65),(48,60,64,67)]
def ezgi(H, f, t0, V, b0, b1, g, pan=.1, okt=0, uz=1.):
    for b, m, d in EZ:
        if b0 <= b < b1: ek(H, f(m+okt, max(.3, d*V*uz)), t0+(b-b0)*V, g, pan)
# 1) karanlık: alçak yaylı, seyrek çelesta
for q, m in ((.2,69),(1.0,72),(1.8,71),(3.0,68),(3.7,64)): ek(MU, cele(m+12, 2.2), q, .055, .3); ek(MU, piyano(m, 3), q, .07, -.1)
for m in (45,52,57): ek(MU, yayli(m, 4.6, 1.0), 0, .012, .1)
# 2) büyücü: ezgi çelestada, pizzicato vals
V = .36; q0 = 4.4
for o in range(3):
    A = AK[o]; q = q0+o*3*V; ek(MU, pizz(A[0]), q, .17, -.2); [ek(MU, pizz(A[1+k]+12*0, .5), q+k*V, .075, .3) for k in (1, 2)]; [ek(MU, yayli(m, 3*V*1.05, .25), q, .007, .3) for m in A[1:]]
ezgi(MU, cele, q0, V, 0, 9, .12, .1, 12)
for k, m in enumerate((76,75,74,68)): ek(MU, klarnet(m-12, .34), 8.55+k*.3, .035, .1)                          # dal yanmadı
# 3) çiz ve bas: vals canlanır
V = .3; q0 = 10.0
for o in range(12):
    A = AK[o%8]; q = q0+o*3*V
    if q > 20.4: break
    ek(MU, pizz(A[0]), q, .2, -.2); [ek(MU, pizz(A[1+k], .5), q+k*V, .09, .3) for k in (1, 2)]; [ek(MU, yayli(m, 3*V*1.05, .2), q, .007, .3) for m in A[1:]]
ezgi(MU, cele, q0, V, 0, 24, .10, .1, 12); ezgi(MU, cele, q0+24*V, V, 0, 9, .10, .1, 12); ezgi(MU, lambda m, d: klarnet(m, d), q0+12*V, V, 12, 24, .028, -.3)
for k in range(12): ek(MU, cele((60,64,67,72)[k%4]+12*(1+k//4), 1.2), 19.4+k*.08, .035, -.5+.08*k)
# 4) sönük: tek tek inen notalar; şarj: yükselen bekleyiş
for q, m in ((21.0,72),(21.5,76)): ek(MU, cele(m+12), q, .07, .1)
for q, m in ((22.6,69),(23.3,68),(24.1,64)): ek(MU, piyano(m, 2.6), q, .13, -.1)
for q, m in ((25.4,57),(26.1,60),(26.8,64),(27.5,65),(28.2,67),(28.8,71),(29.2,74)): ek(MU, piyano(m, 2.4), q, .12, .05)
for m in (55,59,62): ek(MU, yayli(m, 2.6, 1.8), 27.0, .012, .2)
# 5) parladı: parıltı sağanağı ve ezgi
for k in range(22): ek(MU, cele((60,64,67,71,74)[k%5]+12*(1+k//5), 1.8), 29.65+k*.045, .045, -.6+.055*k)
for A, q in ((AK[3],29.7),(AK[5],31.1)): [ek(MU, yayli(m+12*(k > 1), 1.6, .12), q, .016, .3) for k, m in enumerate(A)]; ek(MU, piyano(A[0], 3), q, .2, -.2)
ezgi(MU, lambda m, d: piyano(m, 2), 30.3, .24, 12, 21, .13); ezgi(MU, cele, 30.3, .24, 12, 21, .1, .2, 12)
# 6) fırtına: gergin yaylı; koridor: adım adım cesaret
for m in (45,46,57): ek(MU, yayli(m, 3.9, .5), 32.4, .011, -.1)
for k in range(9): ek(MU, pizz(45+(k%2)*7+(k//4)*2), 36.3+k*.345*1.0, .15, -.15)
for q, m in ((36.9,69),(37.6,72),(38.2,76),(38.7,77),(39.2,79),(39.7,83)): ek(MU, piyano(m, 2.2), q, .11, .1); ek(MU, cele(m+12), q, .05, .2)
for m in (57,60,64): ek(MU, yayli(m, 3.4, 2.4), 37.0, .010, .2)
# 7) paylaşılan ışık ve kapanış: bütün çalgılar
B0, V = 40.3, .4
ezgi(DU, lambda m, d: piyano(m, 2.4), B0, V, 0, 24, .19); ezgi(DU, cele, B0, V, 0, 24, .1, .25, 12); ezgi(DU, lambda m, d: yayli(m, d*1.05, .1), B0, V, 0, 24, .022, .1); ezgi(DU, klarnet, B0, V, 12, 24, .025, -.4)
for o in range(8):
    A = AK[o]; q = B0+o*3*V; ek(DU, piyano(A[0], 2.6), q, .17, -.2); [ek(DU, pizz(A[1+k]), q+k*V, .1, .3) for k in (1, 2)]; [ek(DU, yayli(m, 3*V*1.06, .3), q, .013, .35) for m in A[1:]]
for m in (48,60,64,67,72): ek(DU, yayli(m, 3.1, .4), 49.9, .010, .2)
for k, m in enumerate((72,76,79,84,88)): ek(DU, cele(m+12, 3), 49.9+k*.12, .06, -.3+.15*k)
# efektler
def tik(t0, g=.35, f=1500): x = T(.09); ek(FX, rng.standard_normal(len(x))*np.exp(-x/.0025), t0, g*.8); ek(FX, np.sin(2*np.pi*f*x)*np.exp(-x/.012)+.8*np.sin(2*np.pi*230*x)*np.exp(-x/.022), t0+.004, g)
def vis(t0, d=.3, g=.05, a=600, b=2600): x = T(d); ek(FX, bant(rng.standard_normal(len(x)), a, b)*np.sin(np.pi*x/d)**2, t0, g)
def gok(t0, g, d=3.2):                                       # gök gürültüsü
    x = T(d); n1 = bant(rng.standard_normal(len(x)), 28, 170); z = np.exp(-x*1.25)*(.55+.45*np.sin(2*np.pi*3.1*x+1)*np.exp(-x*.4)); ek(FX, n1/np.abs(n1).max()*z*np.minimum(1,x/.03), t0, g); c = T(.5); ek(FX, bant(rng.standard_normal(len(c)), 300, 3500)*np.exp(-c*9), t0, g*.09)
ruz = bant(rng.standard_normal((2,N)), 180, 700); FX += ruz*(.02+.01*np.sin(2*np.pi*.21*t))*(np.clip(t/.4,0,1)*np.clip((4.4-t)/.3,0,1)+np.clip((t-32.4)/.3,0,1)*np.clip((40.4-t)/.6,0,1))
vis(1.7,.35,.03); vis(3.35,.5,.06)                                                                                     # yorgan
for k in range(5): vis(7.05+k*.37,.24,.07,500,2200)                                                                    # dalı sallar
for k in range(12): x = T(.15); ek(FX, bant(rng.standard_normal(len(x)), 1800, 5200)*np.sin(np.pi*x/.15)**2, 10.05+k*.2, .045, .2)        # kalem
def motor(t0, d, g): x = T(d); f = 320+100*np.sign(np.sin(2*np.pi*1.7*x))+55*np.sin(2*np.pi*.9*x); ek(FX, (np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR))*np.minimum(1,x/.3)*np.minimum(1,(d-x)/.4)*(.7+.3*np.sin(2*np.pi*13*x)), t0, g)
motor(13.3, 5.2, .012); tik(18.6, .12, 1200)
tik(22.1, .3, 1300); tik(29.63, .3, 1300)                                                                              # lamba düğmesi
gok(32.65, .5); gok(34.8, .3); gok(37.95, .22)
for k in range(11): tik(36.35+k*.345, .05, 300)                                                                        # çıplak ayak
def yanki(H):
    for d, g in ((.029,.2),(.043,.17),(.079,.13),(.127,.1),(.193,.08),(.31,.06)): k = int(d*SR); H[:,k:] += H[:,:-k]*g
rms = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9); al = lambda H, a, b: H[..., int(a*SR):int(b*SR)]
yanki(MU); yanki(DU); MU *= 10**((-22.0-rms(al(MU,10.5,20)))/20); DU *= 10**((-17.6-rms(al(DU,40.5,46)))/20); mz = MU*10**(np.interp(t, [0,4,4.6,20.6,21.2,29.4,29.8,32.2,32.6,40], [3,3,0,0,2,2,-2.5,-2.5,2,2])/20)+DU
# anlatım: (kaynakta başlangıç, bitiş, filmde yeri)
ses = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',os.path.join(M,'anlatim-degnek.mp3'),'-af','highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
C = [(0,2.72,.45),(3.9,5.56,4.8),(5.82,8.04,7.3),(8.8,10.86,10.4),(11.56,14.02,13.6),(14.7,15.92,16.4),(16.04,17.74,17.8),(18.6,19.75,21.15),(20.14,21.46,23.0),(22.32,23.56,25.6),(23.82,25.76,27.1),(26.58,28.02,33.3),(28.32,29.5,35.0),(30.32,32.6,36.95),(33.42,34.7,41.0),(34.82,37.14,42.9),(37.86,39.24,47.0),(40.08,43.08,48.75)]
an = np.zeros(N); acik = np.zeros(N)
for a, b, q in C:
    s = ses[int(a*SR):int(b*SR)].copy(); s *= .08/np.sqrt((s[np.abs(s)>.01]**2).mean()); f = int(.04*SR); s[:f] *= np.linspace(0,1,f); s[-f:] *= np.linspace(1,0,f); i = int(q*SR); an[i:i+len(s)] += s; acik[max(0,i-int(.15*SR)):i+len(s)] = 1
k = 350; z = np.convolve(np.pad(acik[::48],(k,k),'edge'), np.ones(k)/k, 'same')[k:-k]; z = np.interp(np.arange(N), np.arange(len(z))*48, z)
an *= 10**(-17/20)/np.sqrt((an[np.abs(an)>.01]**2).mean())
mix = mz*(1-z*.6) + FX*(1-z*.35) + an; f = np.ones(N); q = int(1.3*SR); f[-q:] = np.linspace(1,0,q)**1.4; mix *= f; mix = np.tanh(mix*1.05)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=2.5dB,alimiter=limit=0.84:level=false','-ar',str(SR),os.path.join(M,'ses-degnek.wav')],input=mix.T.astype(np.float32).tobytes(),check=True)
for a, b, q in C: print(f'{q:5.2f}-{q+b-a:5.2f} ses {rms(al(an,q,q+b-a)):.1f}  müzik {rms(al(mz*(1-z*.6),q,q+b-a)):.1f}  efekt {rms(al(FX,q,q+b-a)):.1f}')
for a, b in ((3.4,4.6),(19.6,21),(29.6,32.4),(32.6,33.3),(45.4,46.9)): print(f'{a}-{b} toplam {rms(al(mix,a,b)):.1f}')
