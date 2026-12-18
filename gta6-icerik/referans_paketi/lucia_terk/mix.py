# Müzik + sentez SFX (telefon zili, mesaj bildirimi, başarısız vuruşu) -> final mp4
# Kullanım: python3 mix.py <music.mp3> <cikti_dizin>
import sys, json, subprocess, wave, numpy as np
MU, O = sys.argv[1], sys.argv[2]
M = json.load(open(O + "/marks.json")); total = M[-1][0] + M[-1][1]
SR = 44100; buf = np.zeros(int((total + 1) * SR))
def add(t, x, g=1.0):
    i = int(t * SR); buf[i:i + len(x)] += g * x[:len(buf) - i]
def tone(fs, d, decay=6.0):
    tt = np.arange(int(d * SR)) / SR
    return sum(np.sin(2 * np.pi * f * tt) for f in fs) / len(fs) * np.exp(-decay * tt)
def ring():  # klasik telefon zili: 2 kısa çift ton
    tt = np.arange(int(0.4 * SR)) / SR
    r = (np.sin(2 * np.pi * 440 * tt) + np.sin(2 * np.pi * 480 * tt)) / 2 * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 20 * tt)))
    r *= np.minimum(1, (0.4 - tt) * 40)
    return np.concatenate([r, np.zeros(int(0.2 * SR)), r])
def ding():
    return np.concatenate([tone([1318.5, 2637], 0.18, 14), tone([1760, 3520], 0.45, 9)])
def fail():
    tt = np.arange(int(1.2 * SR)) / SR
    return np.sin(2 * np.pi * (110 - 40 * tt) * tt) * np.exp(-3 * tt) + 0.4 * np.random.default_rng(1).standard_normal(len(tt)) * np.exp(-12 * tt)
st = [m[0] for m in M]
add(st[1] + 0.1, ring(), 0.30); add(st[2] + 0.1, ring(), 0.30)
add(st[3] + 0.15, ding(), 0.35); add(st[3] + 1.6, ding(), 0.30); add(st[5] + 0.1, ding(), 0.40)
add(st[7], fail(), 0.55)
buf = np.clip(buf, -1, 1)
with wave.open(O + "/sfx.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((buf * 32767).astype(np.int16).tobytes())
fc = (f"[0:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{total},afade=t=out:st={total-1.5}:d=1.5,volume=0.55[m];"
      f"[1:a]aformat=channel_layouts=stereo[s];[m][s]amix=inputs=2:normalize=0,atrim=0:{total},loudnorm=I=-15:TP=-1.5:LRA=11[a]")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", MU, "-i", O + "/sfx.wav", "-i", O + "/v_noaudio.mp4", "-filter_complex", fc,
                "-map", "2:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart",
                O + "/GTA6_Lucia_Terk.mp4"], check=True)
print("ok", total)
