# Dedemin Radyosu: özgün müzik (hüzünlü piyano -> sessizlik -> kasetten vals), efektler ve anlatım karışımı.
# Kullanım: python3 radyo_ses.py   (marka/anlatim-radyo.mp3 -> marka/ses-radyo.wav)   Anlatım: ElevenLabs eleven_v4, "Elif - Gentle and Melodic"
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
MU = np.zeros((2,N)); KA = np.zeros((2,N)); FX = np.zeros((2,N))
# 1) hüzünlü giriş, 0-21 sn: aynı valsin yavaş ve eksik hali (la minör)
for t0, n in ((0,(45,60,64)),(2.6,(41,57,60)),(5.2,(38,57,62)),(7.8,(40,56,59)),(10.6,(45,60,64)),(13.0,(41,57,60)),(15.4,(36,55,60)),(18.0,(43,55,59))):
    for k, m in enumerate(n): ek(MU, piyano(m, 3.4), t0+k*.42, .12 if k else .15, (k-1)*.25)
for t0, m in ((.9,76),(2.2,72),(3.5,77),(4.4,76),(6.1,74),(8.7,71),(11.5,76),(12.4,72),(13.9,77),(14.8,79),(16.3,76),(17.2,79),(18.9,74),(19.8,71)): ek(MU, piyano(m, 3), t0, .1, .2)
for t0, n in ((10.6,(57,64)),(13.0,(53,60)),(15.4,(55,64)),(18.0,(55,62))):
    for m in n: ek(MU, yayli(m, 2.7, .9), t0, .009, .3)
MU *= np.clip((21.0-np.arange(N)/SR)/.9, 0, 1)
# 2) kaset: vals, 27.45'ten itibaren; ölçü 1.5 sn (do majör)
V0 = 27.45; B = .5; AK = [(48,60,64,67),(45,60,64,69),(41,60,65,69),(43,59,62,67)]*4
EZ = [[(0,76,2),(2,79,1)],[(0,72,2),(2,76,1)],[(0,77,1),(1,76,1),(2,72,1)],[(0,74,3)],[(0,76,2),(2,79,1)],[(0,84,2),(2,83,1)],[(0,81,1),(1,79,1),(2,77,1)],[(0,79,3)],[(0,84,2),(2,83,1)],[(0,81,2),(2,79,1)],[(0,77,1),(1,79,1),(2,81,1)],[(0,79,2),(2,74,1)],[(0,72,3)]]
for o in range(12):
    t0 = V0+o*3*B; a = AK[o] if o < 11 else AK[0]; a = AK[0] if o == 11 else a
    ek(KA, piyano(a[0]-0, 1.5), t0, .3); ek(KA, yayli(a[0], .45, .02), t0, .02)
    for k in (1, 2):
        for m in a[1:]: ek(KA, akordeon(m, .24), t0+k*B, .011, .35); ek(KA, piyano(m, .6), t0+k*B, .05, -.3)
    for b, m, d in EZ[o if o < 11 else 12]: ek(KA, yayli(m, d*B*1.06, .07), t0+b*B, .034, -.1); ek(KA, piyano(m, 1.6), t0+b*B, .1, .1); (ek(KA, yayli(m-12, d*B*1.06, .1), t0+b*B, .02, .4), ek(KA, yayli(m+3 if (m+3)%12 in (0,2,4,5,7,9,11) else m+4, d*B*1.05, .1), t0+b*B, .012, -.5)) if o >= 4 else None
t = np.arange(N)/SR; ac = np.clip((t-32.6)/1.6, 0, 1); dar = bant(KA.mean(0), 420, 2600); KA = np.stack([dar, dar])*1.5*(1-ac) + KA*ac   # radyodan odaya açılma
KA *= np.clip((t-27.4)/1.2, 0, 1)
gur = bant(rng.standard_normal(N), 700, 5200); cit = np.zeros(N); 
for q in rng.uniform(27.1, 42, 170): i = int(q*SR); s = rng.standard_normal(70)*np.exp(-np.arange(70)/14); cit[i:i+70] += s[:max(0, min(70, N-i))]*rng.uniform(.1,.5)
ciz = gur*np.clip((t-27.12)/.05, 0, 1)*(.05*np.exp(-np.clip(t-27.12,0,None)/.5)+.006*np.clip((34-t)/3, 0, 1)); FX += ciz + bant(cit, 900, 7000)*.16*np.clip((36-t)/6, 0, 1)
# 3) efektler
yag = bant(rng.standard_normal((2,N)), 500, 6500)*.012*np.clip((21.2-t)/.6, 0, 1)*(1+.25*np.sin(2*np.pi*.23*t)); FX += yag
for q in rng.uniform(0, 20.5, 90): s = np.sin(2*np.pi*rng.uniform(1400,3200)*T(.03))*np.exp(-T(.03)/.005); ek(FX, s, q, rng.uniform(.006,.02), rng.uniform(-.8,.8))
def tik(t0, g=.35, f=1500): x = T(.09); ek(FX, rng.standard_normal(len(x))*np.exp(-x/.0025), t0, g*.8); ek(FX, np.sin(2*np.pi*f*x)*np.exp(-x/.012)+.8*np.sin(2*np.pi*230*x)*np.exp(-x/.022), t0+.004, g)
tik(11.9, .12, 2600); tik(22.77, .5); tik(27.12, .22, 900)
for k in range(6): tik(25.75+k*.17, .05+.012*k, 2100)   # düğme dönerken tırtık
def motor(t0, d, g): x = T(d); f = 320+100*np.sign(np.sin(2*np.pi*1.7*x))+55*np.sin(2*np.pi*.9*x); ek(FX, (np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR))*np.minimum(1,x/.3)*np.minimum(1,(d-x)/.4)*(.7+.3*np.sin(2*np.pi*13*x)), t0, g)
motor(15.4, 4.1, .016)
for k, m in enumerate((79,83,86,91)): x = T(1.2); ek(FX, np.sin(2*np.pi*hz(m+12)*x)*np.exp(-x/.25), 12.65+k*.13, .035, -.4+.27*k)   # çizim parıltısı
for k in range(6): tik(21.3+k, .035, 2400 if k%2 else 1900)   # sessizlikte duvar saati
for q in (34.05, 34.42): x = T(.12); ek(FX, np.sin(2*np.pi*(150-300*x)*x)*np.exp(-x/.03), q, .12)
kus = lambda t0, f0: ek(FX, np.sin(2*np.pi*np.cumsum(f0+500*np.sin(2*np.pi*14*T(.16)))/SR)*np.sin(np.pi*T(.16)/.16), t0, .012, .6)
for q, f in ((21.5,3600),(21.75,3900),(22.0,3500),(24.95,3700),(25.2,4000)): kus(q, f)
mz = MU*1.15 + KA*.95
for d, g in ((.029,.2),(.043,.17),(.079,.13),(.127,.1),(.193,.07),(.31,.05)): k = int(d*SR); mz[:,k:] += mz[:,:-k]*g; FX[:,k:] += FX[:,:-k]*g*.35
# 4) anlatım: (kaynakta başlangıç, bitiş, filmde yeri)
ses = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',os.path.join(M,'anlatim-radyo.mp3'),'-af','highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
C = [(0,3.0,.45),(3.66,7.8,5.1),(8.54,10.9,11.0),(11.56,13.95,16.3),(14.38,15.85,23.7),(16.46,18.95,27.75),(19.44,22.92,34.6),(23.33,26.56,41.95)]
an = np.zeros(N); acik = np.zeros(N)
for a, b, q in C:
    s = ses[int(a*SR):int(b*SR)].copy(); s *= .08/np.sqrt((s[np.abs(s)>.01]**2).mean()); f = int(.04*SR); s[:f] *= np.linspace(0,1,f); s[-f:] *= np.linspace(1,0,f); i = int(q*SR); an[i:i+len(s)] += s; acik[max(0,i-int(.15*SR)):i+len(s)] = 1
k = 350; z = np.convolve(np.pad(acik[::48],(k,k),'edge'), np.ones(k)/k, 'same')[k:-k]; z = np.interp(np.arange(N), np.arange(len(z))*48, z)
an *= 10**(-17/20)/np.sqrt((an[np.abs(an)>.01]**2).mean()); rms = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9)
al = lambda H, a, b: H[..., int(a*SR):int(b*SR)]
mz[:, :int(21*SR)] *= 10**((-23-rms(al(mz,1,20)))/20); mz[:, int(27*SR):int(32.6*SR)] *= 1; g2 = 10**((-18-rms(al(mz,35,41)))/20); mz[:, int(27*SR):] *= g2
mix = mz*(1-z*.55) + FX + an; f = np.ones(N); q = int(1.3*SR); f[-q:] = np.linspace(1,0,q)**1.4; mix *= f; mix = np.tanh(mix*1.05)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=2.5dB,alimiter=limit=0.84:level=false','-ar',str(SR),os.path.join(M,'ses-radyo.wav')],input=mix.T.astype(np.float32).tobytes(),check=True)
for a, b, q in C: print(f'{q:5.2f}-{q+b-a:5.2f} ses {rms(al(an,q,q+b-a)):.1f}  müzik {rms(al(mz*(1-z*.55),q,q+b-a)):.1f}  efekt {rms(al(FX,q,q+b-a)):.1f}')
for a, b in ((3.5,5),(9.3,10.9),(21.3,22.6),(25.3,27),(30.5,32.5),(33,34.4),(38.5,41.5)): print(f'{a}-{b} toplam {rms(al(mix,a,b)):.1f}')
