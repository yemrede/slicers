# Ada'nın Yeni Arkadaşı: özgün müzik (tek başına müzik kutusu -> sessizlik -> ikinci çalgının katıldığı düet), efektler ve anlatım.
# Kullanım: python3 arkadas_ses.py   (marka/anlatim-arkadas.mp3 -> marka/ses-arkadas.wav)   Anlatım: ElevenLabs eleven_v4, "Elif - Gentle and Melodic"
import subprocess, os
import numpy as np
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'marka'); SR = 48000; SURE = 46.0; N = int(SR*SURE); rng = np.random.default_rng(4)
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
# robotun ezgisi (do majör, 8 ölçü 3/4 değil 4/4; vuruş .5 sn): (vuruş, nota, uzunluk)
EZ = [(0,76,1),(1,79,1),(2,84,1.5),(3.5,83,.5),(4,81,1),(5,79,1),(6,76,2),(8,77,1),(9,81,1),(10,79,1.5),(11.5,76,.5),(12,74,3)]
IK = [(0,67,2),(2,72,2),(4,69,2),(6,72,2),(8,69,2),(10,71,2),(12,71,1),(13,67,1),(14,65,2)]    # ikinci ses
AK = [(48,55,64),(45,52,60),(41,53,57),(43,50,59)]
# 1) yalnız: ezgi yavaş, seyrek, tek çalgı (0-13.4)
for b, m, d in EZ: ek(MU, kutu(m, 3), .5+b*.82, .15, .15)
for k, m in enumerate((45,41,48,43)): ek(MU, piyano(m, 4), .5+k*3.28, .1, -.2); ek(MU, yayli(m+12, 3.4, 1.2), .5+k*3.28, .007, .3)
# 2) gece, basım: umutlu tıkırtı (13.6-20)
for o in range(4):
    a = AK[o]
    for k in range(4):
        q = 13.7+o*1.6+k*.4; ek(MU, pizz(a[0] if k%2 == 0 else a[1]), q, .16, -.3); ek(MU, kutu((a[1]+12, a[2]+12, a[1]+24, a[2]+12)[k], 1.4), q+.2, .07, .3)
for b, m, d in EZ[:8]: ek(MU, kutu(m, 2), 13.7+b*.8 if b < 8 else 0, .1, .1)
# 3) sabah: ezginin ilk notaları, sonra sessizlik (23.0-26.7)
for q, m in ((20.4,76),(21.0,79),(21.6,84),(22.5,83)): ek(MU, kutu(m, 2.5), q, .12, .1)
env = np.clip((23.3-t)/.7, 0, 1)*np.clip((t-.1)/.4, 0, 1); MU *= env
# 4) gülümseme: akor açılır; 29.2'den sonra düet, 34.4 tüm çalgılar
for k, m in enumerate((60,64,67,72,76)): ek(DU, kutu(m+12, 3.5), 26.72+k*.07, .12, -.4+.2*k); ek(DU, yayli(m, 2.9, .5), 26.75, .010, .4-.2*k)
ek(DU, piyano(48, 3), 26.72, .2)
B0, V = 29.2, .5
for r_ in range(2):
    q0 = B0+r_*16*V-(0 if r_ == 0 else 0)
    for b, m, d in EZ: ek(DU, kutu(m, 2), q0+b*V, .15, .25); (ek(DU, yayli(m, d*V*1.1, .08), q0+b*V, .024, .1) if q0+b*V > 34 else None)
    for b, m, d in IK:
        if q0+b*V >= 31.9: ek(DU, klarnet(m, d*V*.98), q0+b*V, .05, -.35)
    for o in range(4):
        a = AK[o]
        for k in range(4):
            q = q0+(o*4+k)*V
            if q > B0+1.9: ek(DU, pizz(a[0] if k%2 == 0 else a[1]), q, .2, -.2); ek(DU, piyano(a[2], .7), q+V/2, .04, .3)
        if q0+o*4*V > 34:
            for m in a: ek(DU, yayli(m+12, 4*V*1.05, .3), q0+o*4*V, .012, .4)
for m in (48,55,64,72,76,84): ek(DU, piyano(m, 1.6), 45.2-0*m, .06); ek(DU, kutu(m, 1.6), 45.2, .04)
# efektler
def tik(t0, g=.35, f=1500): x = T(.09); ek(FX, rng.standard_normal(len(x))*np.exp(-x/.0025), t0, g*.8); ek(FX, np.sin(2*np.pi*f*x)*np.exp(-x/.012)+.8*np.sin(2*np.pi*230*x)*np.exp(-x/.022), t0+.004, g)
def tok(t0, g=.2, f=420): x = T(.14); ek(FX, np.sin(2*np.pi*f*x)*np.exp(-x/.02)+.5*np.sin(2*np.pi*f*2.6*x)*np.exp(-x/.009), t0, g)
cz = bant(rng.standard_normal(N), 1800, 6500)*np.abs(np.sin(2*np.pi*10.5/2/np.pi*(t-8.6)))**.6; FX += cz*.05*np.clip((t-8.6)/.1,0,1)*np.clip((11.3-t)/.1,0,1); FX += cz*.018*np.clip((t-5.3)/.2,0,1)*np.clip((8.5-t)/.1,0,1)
ugul = bant(rng.standard_normal((2,N)), 250, 900); syl = np.interp(t, np.arange(430)*.11, rng.uniform(0,1,430)); FX += ugul*syl*.035*np.clip((8.5-t)/.8,0,1)*np.clip(t/.5,0,1)     # sınıf uğultusu
def motor(t0, d, g): x = T(d); f = 320+100*np.sign(np.sin(2*np.pi*1.7*x))+55*np.sin(2*np.pi*.9*x); ek(FX, (np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR))*np.minimum(1,x/.3)*np.minimum(1,(d-x)/.4)*(.7+.3*np.sin(2*np.pi*13*x)), t0, g)
motor(13.6, 4.4, .013)
for k in range(5): tok(20.5+k*.52, .05, 160)         # adımlar
for k in range(8): tik(23.0+k*.5, .03, 2400 if k%2 else 1900)   # sessizlikte saat
for k in range(1,5): tok(29.2+2.5*k/4, .16, 520)     # canavar zıplayarak gelir
tik(31.95, .4)
kus = lambda t0, f0: ek(FX, np.sin(2*np.pi*np.cumsum(f0+500*np.sin(2*np.pi*14*T(.16)))/SR)*np.sin(np.pi*T(.16)/.16), t0, .012, .6)
for q, f in ((20.3,3600),(20.55,3900),(22.2,3500),(24.1,3700),(24.35,4000),(25.6,3600),(39.6,3800)): kus(q, f)
MU *= 1; mz = MU*1.1 + DU
for d, g in ((.029,.2),(.043,.17),(.079,.13),(.127,.1),(.193,.08),(.31,.06)): k = int(d*SR); mz[:,k:] += mz[:,:-k]*g; FX[:,k:] += FX[:,:-k]*g*.35
# 4) anlatım: (kaynakta başlangıç, bitiş, filmde yeri)
ses = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',os.path.join(M,'anlatim-arkadas.mp3'),'-af','highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
C = [(0,3.9,.45),(4.8,6.55,5.9),(7.76,9.95,9.0),(10.42,11.45,12.05),(12.5,13.85,13.95),(14.05,16.15,15.6),(17.08,19.35,20.75),(20.26,21.6,27.35),(22.52,25.0,29.8),(25.92,28.45,34.7),(29.28,29.95,37.3),(30.87,33.12,41.9)]
an = np.zeros(N); acik = np.zeros(N)
for a, b, q in C:
    s = ses[int(a*SR):int(b*SR)].copy(); s *= .08/np.sqrt((s[np.abs(s)>.01]**2).mean()); f = int(.04*SR); s[:f] *= np.linspace(0,1,f); s[-f:] *= np.linspace(1,0,f); i = int(q*SR); an[i:i+len(s)] += s; acik[max(0,i-int(.15*SR)):i+len(s)] = 1
k = 350; z = np.convolve(np.pad(acik[::48],(k,k),'edge'), np.ones(k)/k, 'same')[k:-k]; z = np.interp(np.arange(N), np.arange(len(z))*48, z)
an *= 10**(-17/20)/np.sqrt((an[np.abs(an)>.01]**2).mean()); rms = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9)
al = lambda H, a, b: H[..., int(a*SR):int(b*SR)]
mz[:, :int(24.5*SR)] *= 10**((-22.5-rms(al(mz,1,20)))/20); mz[:, int(24.5*SR):] *= 10**((-18.5-rms(al(mz,35,41)))/20)
mix = mz*(1-z*.55) + FX + an; f = np.ones(N); q = int(1.3*SR); f[-q:] = np.linspace(1,0,q)**1.4; mix *= f; mix = np.tanh(mix*1.05)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=2.5dB,alimiter=limit=0.84:level=false','-ar',str(SR),os.path.join(M,'ses-arkadas.wav')],input=mix.T.astype(np.float32).tobytes(),check=True)
for a, b, q in C: print(f'{q:5.2f}-{q+b-a:5.2f} ses {rms(al(an,q,q+b-a)):.1f}  müzik {rms(al(mz*(1-z*.55),q,q+b-a)):.1f}  efekt {rms(al(FX,q,q+b-a)):.1f}')
for a, b in ((4.4,5.8),(8,9),(17.8,20.5),(23.4,26.6),(26.8,27.3),(32.4,34.4),(38,41.5)): print(f'{a}-{b} toplam {rms(al(mix,a,b)):.1f}')
