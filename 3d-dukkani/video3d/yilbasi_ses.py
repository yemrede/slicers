# Yılbaşı filminin anlatım + müzik karışımı. Cümleleri sahnelere yerleştirir, konuşurken müziği kısar.
# Kullanım: python3 yilbasi_ses.py   (marka/anlatim-yilbasi.mp3 + marka/muzik-yilbasi.wav -> marka/ses-yilbasi.wav)
# Anlatım: ElevenLabs eleven_v4, "Elif - Gentle and Melodic" sesi.
import subprocess, os
import numpy as np
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'marka'); SR = 48000; N = 38*SR
def oku(f, k, af='anull'):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',os.path.join(M,f),'-af',af,'-ac',str(k),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,k).astype(float)
ses = oku('anlatim-yilbasi.mp3', 1, 'highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120')[:,0]
muz = np.zeros((N,2)); m = oku('muzik-yilbasi.wav', 2)[:N]; muz[:len(m)] = m
# (kaynakta başlangıç, bitiş, filmde yeri)
C = [(0,4.5,.3),(5.25,9.7,5.2),(10.27,14.05,11.0),(14.45,17.3,16.1),(17.7,19.95,20.75),(20.35,22.72,23.1),(23.06,24.6,26.45),(24.85,27.35,29.7),(27.69,29.76,34.45)]
an = np.zeros(N); acik = np.zeros(N)
for a, b, t in C:
    s = ses[int(a*SR):int(b*SR)].copy(); f = int(.04*SR); s[:f] *= np.linspace(0,1,f); s[-f:] *= np.linspace(1,0,f)
    i = int(t*SR); an[i:i+len(s)] += s; acik[max(0,i-int(.15*SR)):i+len(s)] = 1
k = int(.35*SR); z = np.convolve(np.pad(acik,(k,k),'edge')[::48], np.ones(k//48)/(k//48), 'same'); z = np.interp(np.arange(N), np.arange(len(z))*48-k, z)
an *= 10**(-17/20)/np.sqrt((an[np.abs(an)>.01]**2).mean())
mix = muz*(1-z*.6)[:,None] + an[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar',str(SR),os.path.join(M,'ses-yilbasi.wav')],input=mix.astype(np.float32).tobytes(),check=True)
r = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9)
for a,b,t in C: q=slice(int(t*SR),int((t+b-a)*SR)); print(f'{t:5.2f}-{t+b-a:5.2f}  ses {r(an[q]):.1f} dB  müzik {r((muz*(1-z*.6)[:,None])[q]):.1f} dB')
