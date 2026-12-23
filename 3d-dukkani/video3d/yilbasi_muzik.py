# Yılbaşı filminin özgün müziği ve ses efektleri (müzik kutusu + ninni -> sabah coşkusu). Tamamı sentez.
# Kullanım: python3 yilbasi_muzik.py <çıktı.wav>
import sys, wave, numpy as np
SR = 44100; SURE = 38.0; N = int(SR*SURE); rng = np.random.default_rng(3); L = np.zeros(N); R = np.zeros(N)
hz = lambda m: 440*2**((m-69)/12)
def ek(s, t0, g=1., pan=0.):
    i = int(t0*SR); j = min(N, i+len(s))
    if 0 <= i < N: L[i:j] += s[:j-i]*g*np.sqrt((1-pan)/2); R[i:j] += s[:j-i]*g*np.sqrt((1+pan)/2)
def T(d): return np.arange(int(SR*d))/SR
def kutu(m, d=1.6):                               # müzik kutusu
    t = T(d); f = hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t/.5)+.35*np.sin(2*np.pi*f*3.01*t)*np.exp(-t/.14)+.16*np.sin(2*np.pi*f*5.4*t)*np.exp(-t/.05))*np.minimum(1, t/.002)
def piyano(m, d=2.2):
    t = T(d); f = hz(m); return sum(a*np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(.9+.55*k)) for k, a in ((1,1),(2,.45),(3,.22),(4,.1),(5,.05)))*np.minimum(1, t/.004)
def yayli(m, d):
    t = T(d); f = hz(m); v = 1+.003*np.sin(2*np.pi*5.1*t); s = sum(np.sin(2*np.pi*np.cumsum(f*k*v*dd)/SR)/k**1.6 for k in range(1, 6) for dd in (.997, 1.003)); return s*np.minimum(1, t/.7)*np.minimum(1, (d-t)/.7)
def cingirak(d=.09):
    t = T(d); return np.diff(rng.standard_normal(len(t)+1))*np.exp(-t/.025)
B = 60/90; OL = 3*B                               # 3/4'lük, 90 BPM: ölçü 2 sn
AK = [[48,55,64],[45,52,60],[41,53,60],[43,55,59],[48,55,64],[52,55,59],[41,53,57],[43,50,59]]
EZ = [[(0,76,2),(2,79,1)],[(0,72,2),(2,76,1)],[(0,77,1),(1,76,1),(2,72,1)],[(0,74,3)],[(0,76,2),(2,79,1)],[(0,83,2),(2,79,1)],[(0,81,1),(1,79,1),(2,77,1)],[(0,74,2),(2,71,1)]]
SAB = 13                                          # 26. sn: sabah
for o in range(19):
    a = AK[o%8]; t0 = o*OL; dolu = o >= SAB
    if o == 18: a = AK[0]
    ek(piyano(a[0]), t0, .16 if o else .1)
    for k, m in ((1,a[1]),(2,a[2])): ek(piyano(m, 1.4), t0+k*B, .085)
    if o >= 2 and o < 18:
        for b, m, d in EZ[o%8]: ek(kutu(m, 1.8), t0+b*B, .17, .15); (ek(kutu(m+12, 1.2), t0+b*B, .06, -.3) if o >= 7 else None)
    if o >= 5:
        for m in a: ek(yayli(m+12, OL*1.25), t0-.1, .012 if not dolu else .026, .3 if m%2 else -.3)
    if dolu and o < 18:
        for k in range(6): ek(cingirak(), t0+k*B/2, .07 if k%2 == 0 else .04, .35)
        t = T(.35); ek(np.sin(2*np.pi*np.cumsum(48+60*np.exp(-t/.035))/SR)*np.exp(-t/.12), t0, .3)
        for b, m, d in EZ[o%8]: ek(piyano(m, 1.6), t0+b*B, .1)
if True:
    for k, m in enumerate((72,76,79,84,88)): ek(kutu(m, 2.5), 36+k*.09, .13, -.4+.2*k)
# --- efektler
def yazici(t0, d, g=.02):                         # yumuşak step motor mırıltısı
    t = T(d); f = 330+110*np.sign(np.sin(2*np.pi*1.7*t))+60*np.sin(2*np.pi*.9*t); s = np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sin(4*np.pi*np.cumsum(f)/SR); ek(s*np.minimum(1, t/.2)*np.minimum(1, (d-t)/.2)*(.7+.3*np.sin(2*np.pi*13*t)), t0, g)
for t0, d in ((0,3.9),(5.5,2.0),(10.5,1.7),(15.5,1.5),(20.5,1.6)): yazici(t0, d)
def pirilti(t0, g=.07):
    for k, m in enumerate((88,91,95,100,103)): ek(kutu(m, 1.0), t0+k*.055, g, -.5+.25*k)
for t0 in (7.55, 23.1, 26.05): pirilti(t0)
def tik(t0): t = T(.05); ek(rng.standard_normal(len(t))*np.exp(-t/.004), t0, .22); ek(np.sin(2*np.pi*1800*t)*np.exp(-t/.008), t0+.03, .16)
tik(12.85); tik(23.0); pirilti(12.95, .06)
def hop(t0, f0=320, f1=720): t = T(.2); ek(np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*t/.2)/SR)*np.sin(np.pi*t/.2), t0, .12)
hop(8.12); hop(17.25, 260, 520)
def gecis(t0): t = T(.5); n = np.cumsum(rng.standard_normal(len(t))); n -= np.convolve(n, np.ones(400)/400, 'same'); ek(n/np.abs(n).max()*np.sin(np.pi*t/.5)**2, t0-.25, .07)
for t0 in (4, 10.5, 15.5, 20.5, 26, 34): gecis(t0)
# basit yankı
for s in (L, R):
    for d, g in ((.031,.22),(.047,.18),(.083,.14),(.131,.1),(.211,.07)): k = int(d*SR); s[k:] += s[:-k]*g
m = np.stack([L, R], 1); m = np.tanh(m*1.5); m *= .84/np.abs(m).max()
f = np.ones(N); q = int(1.6*SR); f[-q:] = np.linspace(1, 0, q)**1.5; m *= f[:, None]
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes()); w.close()
