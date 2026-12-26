# Karne Kupası: Anahtar Evi temasının kutlama düzeni (marimba + pizzicato + üflemeli fanfar + parmak şıklatma), efektler ve anlatım.
# Kullanım: python3 kupa_ses.py   (marka/anlatim-kupa.mp3 -> marka/ses-kupa.wav)   Anlatım: ElevenLabs eleven_v4, "Elif - Gentle and Melodic"
import subprocess, os
import numpy as np
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'marka'); SR = 48000; SURE = 26.0; N = int(SR*SURE); rng = np.random.default_rng(7)
hz = lambda m: 440*2**((m-69)/12); T = lambda d: np.arange(int(SR*d))/SR; MU = np.zeros((2,N)); FX = np.zeros((2,N)); t = np.arange(N)/SR
def ek(H, s, t0, g=1., pan=0.):
    i = int(t0*SR); j = min(N, i+len(s))
    if 0 <= i < N: H[0,i:j] += s[:j-i]*g*np.sqrt((1-pan)/2); H[1,i:j] += s[:j-i]*g*np.sqrt((1+pan)/2)
def bant(x, lo, hi): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(F/(1+(lo/np.maximum(f,1))**6)/(1+(f/hi)**6), len(x))
def mar(m, d=.9): x = T(d); f = hz(m); return (np.sin(2*np.pi*f*x)*np.exp(-x*5)+.3*np.sin(2*np.pi*f*3.98*x)*np.exp(-x*15)+.1*np.sin(2*np.pi*f*9.9*x)*np.exp(-x*40))*np.minimum(1,x/.002)*np.minimum(1,(d-x)/.05)
def pizz(m, d=.6): x = T(d); f = hz(m); return sum(np.sin(2*np.pi*f*k*x)/k*np.exp(-x*(5+3*k)) for k in range(1,7))*np.minimum(1,x/.003)*np.minimum(1,(d-x)/.05)
def bas(m, d=.42): x = T(d); f = hz(m); return (np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)+.12*np.sin(6*np.pi*f*x))*np.exp(-x*4)*np.minimum(1,x/.005)*np.minimum(1,(d-x)/.05)
def yay(m, d): x = T(d); f = hz(m); return sum(np.sin(2*np.pi*f*k*q*x)/k**1.6 for k in range(1,6) for q in (.997,1.003))*np.minimum(1,x/.25)*np.minimum(1,(d-x)/.25)
def sik(t0, g): x = T(.12); ek(MU, bant(rng.standard_normal(len(x)), 1400, 4200)*np.exp(-x*55)*np.minimum(1,x/.001), t0, g, .25)
def vur(t0, g): x = T(.22); ek(MU, np.sin(2*np.pi*(52*x+38*(1-np.exp(-x*32))/32*1.6))*np.exp(-x*15), t0, g)
def sel(t0, g): x = T(.05); ek(MU, bant(rng.standard_normal(len(x)), 6000, 14000)*np.exp(-x*70), t0, g, -.3)
# 1) arayış (0-4.2): kararsız, durup dinleyen pizzicato
for q, m in ((.10,57),(.35,60),(.60,63),(1.0,56),(1.25,59),(1.5,62),(1.85,57),(2.1,60),(2.35,63)): ek(MU, pizz(m), q, .26, -.15); ek(MU, mar(m+12,.5), q, .10, .2)
for k in range(10): sel(.1+k*.25, .10)
for k, m in enumerate((67,72,76,79,84)): ek(MU, mar(m, 1.1), 2.0+k*.07, .17, -.3+.15*k)              # bulundu!
for k, m in enumerate((67,69,71,72,74,76,77,79)): ek(MU, mar(m), 3.9+k*.0625, .06+.012*k, -.3+.08*k)
# 2) ana bölüm: 120 vuruş, do majör, dört ölçülük döngü
V = .5; q0 = 4.4; AK = [(48,(60,64,67)),(45,(57,60,64)),(41,(57,60,65)),(43,(59,62,67))]
EZ = [(0,76),(.5,79),(1.5,84),(2,83),(2.5,79),(3.5,76),(4,72),(4.5,76),(5.5,81),(6,79),(6.5,76),(8,77),(8.5,81),(9.5,84),(10,81),(10.5,77),(11.5,79),(12,74),(12.5,79),(13.5,83),(14,86),(15,83)]
for o in range(11):
    b, A = AK[o%4]; q = q0+o*4*V
    if q > 23.2: break
    for r_, m in ((0,b),(1.5,b),(2,b+7),(3,b+12)): ek(MU, bas(m-0), q+r_*V, .30)
    for r_ in (.5,1,1.5,2.5,3,3.5): [ek(MU, pizz(m, .35), q+r_*V, .075, p) for m, p in zip(A, (-.5,-.35,-.2))]
    for m in A: ek(MU, yay(m, 4*V+.2), q, .012 if o < 6 else .02, .4)
    for r_ in range(4):
        vur(q+r_*V, .42 if r_%2 == 0 else .2); sel(q+(r_+.5)*V, .13); sel(q+r_*V, .06)
        if r_%2: sik(q+r_*V, .55)
for tur in range(3):
    for b, m in EZ:
        q = q0+tur*8+b*V
        if q < 23.9 and not (13.2 <= q < 15.2 and b*2 % 2): ek(MU, mar(m, 1.0), q, .20, .12); ek(MU, mar(m-12, .8), q, .07, -.2)
for k, m in enumerate((60,64,67,72,76,79,84)): ek(MU, mar(m, 2.0), 24.0+k*.045, .16, -.4+.13*k)
for m in (48,60,64,67): ek(MU, yay(m, 1.9), 24.0, .02, .2)
ek(MU, bas(36, 1.4), 24.0, .4); vur(24.0, .5)
def pirinc(m, d): x = T(d); f = hz(m)*(1+.004*np.sin(2*np.pi*5.2*x)*np.minimum(1,x/.3)); p = 2*np.pi*np.cumsum(f)/SR; z = np.minimum(1,x/.035)*np.minimum(1,(d-x)/.08); return sum(np.sin(k*p)/k**1.25*np.minimum(1,x/(.02*k))*np.exp(-x*.35*k) for k in range(1,8))*z
for q, d, A in ((4.9,.16,(67,)),(5.1,.16,(67,)),(5.3,.9,(60,67,72,76)),(16.9,.16,(67,)),(17.1,.16,(67,)),(17.3,1.3,(60,67,72,76))):      # kupa fanfarı
    for m in A: ek(MU, pirinc(m, d), q, .085, .15)
# efektler
def vis(t0, d=.3, g=.06, a=500, b=2600): x = T(d); ek(FX, bant(rng.standard_normal(len(x)), a, b)*np.sin(np.pi*x/d)**2, t0, g)
def tak(t0, g=.3, f=300): x = T(.1); ek(FX, np.sin(2*np.pi*f*x)*np.exp(-x*45)+.4*rng.standard_normal(len(x))*np.exp(-x*300), t0, g)
def pirilti(t0, g, n=9): [ek(FX, np.sin(2*np.pi*rng.uniform(2600,6200)*T(.5))*np.exp(-T(.5)*11)*np.minimum(1,T(.5)/.002), t0+k*.055, g*(1-k/n*.6), rng.uniform(-.7,.7)) for k in range(n)]
for k in range(6): tak(1.0+k*.083, .10, 160)                 # kutu titrer
vis(1.55,.55,.12); vis(2.05,.35,.06,900,3500)                # kapak, soru işareti
tak(4.45,.3,140); vis(4.8,.6,.13,500,3200)                   # kupa fırlar
x = T(.25); ek(FX, bant(rng.standard_normal(len(x)),300,5000)*np.exp(-x*22), 4.95, .5); pirilti(5.15,.05); pirilti(6.0,.025)
for a in (1.25,2.65): vis(8.8+a,.6,.13,500,3000); pirilti(8.8+a+.45,.03,5)
x = T(3.1); f = 330+110*np.sign(np.sin(2*np.pi*1.9*x))+60*np.sin(2*np.pi*.9*x); ek(FX, (np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR))*np.minimum(1,x/.2)*np.minimum(1,(3.1-x)/.2)*(.7+.3*np.sin(2*np.pi*13*x)), 13.0, .02); tak(16.2,.2,900)
pirilti(17.3,.05,12)
alk = np.zeros(int(3.6*SR))                                  # hafif aile alkışı
for q in np.arange(.1,3.4,.052): z = T(.05); c = bant(rng.standard_normal(len(z)),900+rng.uniform(0,500),3600)*np.exp(-z*95); i = int((q+rng.uniform(0,.05))*SR); alk[i:i+len(c)] += c*rng.uniform(.4,1)
ek(FX, alk*np.minimum(1,np.arange(len(alk))/SR/.4)*np.minimum(1,(3.6-np.arange(len(alk))/SR)/1.2), 16.9, .16)
for d, g in ((.029,.14),(.043,.11),(.079,.08),(.127,.05)): k = int(d*SR); MU[:,k:] += MU[:,:-k]*g
MU *= 10**(-19/20)/np.sqrt((MU[:,int(5*SR):int(20*SR)]**2).mean()); q = int(.7*SR); MU[:,-q:] *= np.linspace(1,0,q)**1.3
# anlatım: (kaynakta başlangıç, bitiş, videoda yeri); konuşurken müzik kısılır
ses = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',os.path.join(M,'anlatim-kupa.mp3'),'-af','highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
C = [(.0,2.80,.35),(3.94,6.18,4.95),(6.91,8.98,9.15),(9.54,12.26,13.3),(12.94,16.16,17.1),(16.70,19.80,20.75),(20.46,22.04,24.05)]
an = np.zeros(N); acik = np.zeros(N)
for a, b, q in C:
    x = ses[int(a*SR):int(b*SR)].copy(); x *= .08/np.sqrt((x[np.abs(x)>.01]**2).mean()); f = int(.03*SR); x[:f] *= np.linspace(0,1,f); x[-f:] *= np.linspace(1,0,f); i = int(q*SR); an[i:i+len(x)] += x; acik[max(0,i-int(.12*SR)):i+len(x)] = 1
k = 250; z = np.convolve(np.pad(acik[::48],(k,k),'edge'), np.ones(k)/k, 'same')[k:-k]; z = np.interp(np.arange(N), np.arange(len(z))*48, z); an *= 10**(-15/20)/np.sqrt((an[np.abs(an)>.01]**2).mean())
rms = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9)
for a, b, q in C: i, j = int(q*SR), int((q+b-a)*SR); print(f'{q:5.2f}-{q+b-a:5.2f} ses {rms(an[i:j]):.1f}  müzik {rms((MU*(1-z*.6))[:,i:j]):.1f}  efekt {rms((FX*(1-z*.5))[:,i:j]):.1f}')
mix = MU*(1-z*.6)+FX*.8*(1-z*.5)+an
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar',str(SR),os.path.join(M,'ses-kupa.wav')],input=np.tanh(mix).T.astype(np.float32).tobytes(),check=True)
