# Takip kartının sesleri: iniş, kalp (iki küçük pıt + parıltı), düğme (tık + iki nota). python3 takip_ses.py -> marka/ses-takip.wav
import numpy as np, wave, os
SR = 48000; N = int(SR*4); T = lambda d: np.arange(int(SR*d))/SR
H = np.zeros(N)
def ek(s, t0, g): i = int(t0*SR); H[i:i+len(s)] += s[:N-i]*g
def zil(f, d=.9): x = T(d); return (np.sin(2*np.pi*f*x)*np.exp(-x*5)+.3*np.sin(2*np.pi*f*3.93*x)*np.exp(-x*12))*np.minimum(1, x/.003)
def pop(f0, f1, d=.11): x = T(d); return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*x/d)/SR)*np.exp(-x*22)*np.minimum(1, x/.002)
for ad, B, F in (('ses-takip.wav', .95, 2.0), ('ses-takip-kisa.wav', .7, 1.4)):
    H[:] = 0
    ek(pop(260, 520, .16), .12, .10); ek(pop(380, 900), B, .20); ek(pop(480, 1100), B+.12, .13)
    for k, f in enumerate((1568, 2093, 2637)): ek(zil(f, .8), B+.07+k*.07, .030)
    ek(pop(900, 500, .05), F, .16); ek(zil(1046.5), F+.04, .055); ek(zil(1568), F+.16, .055)
    with wave.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'marka', ad), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(H, -1, 1)*32767).astype('<i2').tobytes())
    print('tepe', abs(H).max())
