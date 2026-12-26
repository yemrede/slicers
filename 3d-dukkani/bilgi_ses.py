# Bilgi Reels'i sesi: anlatım + kısık müzik (marka/muzik.wav) + sahne geçiş efektleri. Kullanım: python3 bilgi_ses.py <anlatım.mp3> <çıktı.wav> <süre> <geçiş_sn,...>
import sys, os, subprocess
import numpy as np
SR = 48000; A, C, S, G = sys.argv[1], sys.argv[2], float(sys.argv[3]), [float(x) for x in sys.argv[4].split(',')]; N = int(SR*S); rng = np.random.default_rng(3)
def oku(f, af=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,*(['-af',af] if af else []),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
s = oku(A, 'highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120')[:N]; s = np.pad(s, (0, N-len(s))); s *= 10**(-15/20)/np.sqrt((s[np.abs(s)>.01]**2).mean())
m = oku(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'marka', 'muzik.wav')); m = np.tile(m, N//len(m)+1)[:N]; m *= 10**(-28/20)/np.sqrt((m**2).mean()); q = int(.9*SR); m[-q:] *= np.linspace(1, 0, q)
fx = np.zeros(N)
for g in G:
    x = np.arange(int(.32*SR))/SR; w = rng.standard_normal(len(x)); F = np.fft.rfft(w); f = np.fft.rfftfreq(len(w), 1/SR); w = np.fft.irfft(F/(1+(600/np.maximum(f,1))**4)/(1+(f/3800)**4), len(w))*np.sin(np.pi*x/.32)**2
    i = max(0, int((g-.08)*SR)); j = min(N, i+len(w)); fx[i:j] += w[:j-i]*.16; x = np.arange(int(.12*SR))/SR; p = np.sin(2*np.pi*(520+900*x)*x)*np.exp(-x*32)*.10; i = int((g+.32)*SR); j = min(N, i+len(p)); fx[i:j] += p[:j-i]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aformat=channel_layouts=stereo','-ar',str(SR),C],input=np.tanh(s+m+fx).astype(np.float32).tobytes(),check=True)
