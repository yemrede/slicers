# Film seslerinin ortak çalgıları, efektleri ve son karışımı (degnek_ses.py'den süzüldü). Film betiği: from ses_ortak import *; MU, DU, FX, t, N = kur(sure); ...; bitir(...)
import subprocess, os
import numpy as np
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'marka'); SR = 48000; SURE = 0; N = 0; rng = np.random.default_rng(4)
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
def kur(sure):                                     # filmin uzunluğu: müzik, doruk ve efekt kanalları
    global SURE, N, MU, DU, FX, t
    SURE = sure; N = int(SR*sure); MU, DU, FX = (np.zeros((2,N)) for _ in range(3)); t = np.arange(N)/SR; return MU, DU, FX, t, N
def kutu(m, d=2.2):                                # müzik kutusu
    x = T(d); f = hz(m); return (np.sin(2*np.pi*f*x)*np.exp(-x*2.2)+.35*np.sin(2*np.pi*f*3.93*x)*np.exp(-x*7)+.16*np.sin(2*np.pi*f*9.2*x)*np.exp(-x*16))*np.minimum(1,x/.002)*np.minimum(1,(d-x)/.1)
def klarnet(m, d):                                 # canavarın çalgısı: sıcak, tek harmonikli
    x = T(d); f = hz(m); v = 2*np.pi*np.cumsum(f*(1+.004*np.sin(2*np.pi*5*x)*np.minimum(1,x/.3)))/SR; return (np.sin(v)+.38*np.sin(3*v)+.16*np.sin(5*v)+.08*np.sin(2*v))*np.minimum(1,x/.05)*np.minimum(1,(d-x)/.09)
def pizz(m, d=.7): x = T(d); f = hz(m); return sum(np.sin(2*np.pi*f*k*x)/k*np.exp(-x*(5+3*k)) for k in range(1,6))*np.minimum(1,x/.003)
sus = lambda a, b, d=.5: np.clip((t-a)/.05,0,1)*np.clip((b-t)/d,0,1)
def cele(m, d=1.6): x = T(d); f = hz(m); return sum(a*np.sin(2*np.pi*f*k*x)*np.exp(-x*e) for k, a, e in ((1,1,2.6),(2,.5,4),(3,.12,7),(4.0,.2,9)))*np.minimum(1,x/.003)*np.minimum(1,(d-x)/.1)          # çelesta
def tik(t0, g=.35, f=1500): x = T(.09); ek(FX, rng.standard_normal(len(x))*np.exp(-x/.0025), t0, g*.8); ek(FX, np.sin(2*np.pi*f*x)*np.exp(-x/.012)+.8*np.sin(2*np.pi*230*x)*np.exp(-x/.022), t0+.004, g)
def vis(t0, d=.3, g=.05, a=600, b=2600): x = T(d); ek(FX, bant(rng.standard_normal(len(x)), a, b)*np.sin(np.pi*x/d)**2, t0, g)
def gok(t0, g, d=3.2):                                       # gök gürültüsü
    x = T(d); n1 = bant(rng.standard_normal(len(x)), 28, 170); z = np.exp(-x*1.25)*(.55+.45*np.sin(2*np.pi*3.1*x+1)*np.exp(-x*.4)); ek(FX, n1/np.abs(n1).max()*z*np.minimum(1,x/.03), t0, g); c = T(.5); ek(FX, bant(rng.standard_normal(len(c)), 300, 3500)*np.exp(-c*9), t0, g*.09)
def motor(t0, d, g): x = T(d); f = 320+100*np.sign(np.sin(2*np.pi*1.7*x))+55*np.sin(2*np.pi*.9*x); ek(FX, (np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR))*np.minimum(1,x/.3)*np.minimum(1,(d-x)/.4)*(.7+.3*np.sin(2*np.pi*13*x)), t0, g)
def yanki(H):
    for d, g in ((.029,.2),(.043,.17),(.079,.13),(.127,.1),(.193,.08),(.31,.06)): k = int(d*SR); H[:,k:] += H[:,:-k]*g
rms = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9); al = lambda H, a, b: H[..., int(a*SR):int(b*SR)]

def ezgi(H, f, EZ, t0, V, g, pan=.1, okt=0, uz=1., b0=0, b1=999):          # EZ: (vuruş, nota, uzunluk)
    for b, m, d in EZ:
        if b0 <= b < b1: ek(H, f(m+okt, max(.3, d*V*uz)), t0+(b-b0)*V, g, pan)
def vals(H, AK, t0, V, n, bas=.18, pz=.08, yl=.008, o0=0):                  # 3/4 eşlik: bas, iki pizzicato, tutulan yaylı
    for o in range(n):
        A = AK[(o+o0) % len(AK)]; q = t0+o*3*V; ek(H, pizz(A[0]), q, bas, -.2); [ek(H, pizz(A[1+k % (len(A)-1)], .5), q+k*V, pz, .3) for k in (1, 2)]; [ek(H, yayli(m, 3*V*1.05, .22), q, yl, .3) for m in A[1:]]
def adim(t0, g=.05, f=300): tik(t0, g, f)
def kar_adim(t0, g=.09): x = T(.26); ek(FX, bant(rng.standard_normal(len(x)), 700, 3800)*np.sin(np.pi*x/.26)**1.5*(.6+.4*np.sin(2*np.pi*31*x)), t0, g)
def patla(t0, g=.2):                                        # uzak havai fişek
    x = T(1.6); n1 = bant(rng.standard_normal(len(x)), 40, 420); ek(FX, n1/np.abs(n1).max()*np.exp(-x*5), t0, g); c = T(1.2); ek(FX, bant(rng.standard_normal(len(c)), 2500, 7000)*(rng.random(len(c)) > .985)*np.exp(-c*2.2), t0+.18, g*.5, .3)
def can(m, d=4.): x = T(d); f = hz(m); return sum(a*np.sin(2*np.pi*f*k*x)*np.exp(-x*e) for k, a, e in ((.5,.5,.5),(1,1,.8),(1.19,.5,1.1),(1.5,.35,1.4),(2,.45,1.7),(2.74,.25,2.4),(3.76,.15,3.2)))*np.minimum(1,x/.004)*np.minimum(1,(d-x)/.2)
def zil_(t0, g=.05, m=96): ek(FX, cele(m, 1.4), t0, g, .2)
def bitir(ad, C, orta, doruk, zarf, son=1.3, kontrol=()):   # orta/doruk: seviye ölçülen aralıklar; zarf: müzik kazancı [(sn, dB)]; C: (kaynak baş, son, filmdeki yer)
    mu, du = MU, DU; yanki(mu); yanki(du); mu *= 10**((-22.0-rms(al(mu,*orta)))/20); du *= 10**((-17.6-rms(al(du,*doruk)))/20); mz = mu*10**(np.interp(t, *zip(*zarf))/20)+du
    ses = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',os.path.join(M,f'anlatim-{ad}.mp3'),'-af','highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    an = np.zeros(N); acik = np.zeros(N)
    for a, b, q in C:
        s = ses[int(a*SR):int(b*SR)].copy(); s *= .08/np.sqrt((s[np.abs(s)>.01]**2).mean()); f = int(.04*SR); s[:f] *= np.linspace(0,1,f); s[-f:] *= np.linspace(1,0,f); i = int(q*SR); an[i:i+len(s)] += s; acik[max(0,i-int(.15*SR)):i+len(s)] = 1
    k = 350; z = np.convolve(np.pad(acik[::48],(k,k),'edge'), np.ones(k)/k, 'same')[k:-k]; z = np.interp(np.arange(N), np.arange(len(z))*48, z); an *= 10**(-17/20)/np.sqrt((an[np.abs(an)>.01]**2).mean())
    mix = mz*(1-z*.6) + FX*(1-z*.35) + an; f = np.ones(N); q = int(son*SR); f[-q:] = np.linspace(1,0,q)**1.4; mix *= f; mix = np.tanh(mix*1.05)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','volume=2.5dB,alimiter=limit=0.84:level=false','-ar',str(SR),os.path.join(M,f'ses-{ad}.wav')],input=mix.T.astype(np.float32).tobytes(),check=True)
    for (a, b, q), (_, _, q2) in zip(C, C[1:]+[(0,0,SURE)]): assert q+b-a <= q2+.01, ('anlatım çakışıyor', q)
    for a, b, q in C: print(f'{q:5.2f}-{q+b-a:5.2f} ses {rms(al(an,q,q+b-a)):.1f}  müzik {rms(al(mz*(1-z*.6),q,q+b-a)):.1f}  efekt {rms(al(FX,q,q+b-a)):.1f}')
    for a, b in kontrol: print(f'{a}-{b} toplam {rms(al(mix,a,b)):.1f}')
