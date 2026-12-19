# yemre sesi + kısılmış müzik + SFX (kasa sesi 27.500$, uyarı bip) -> GTA6_Ev_Aliniyor.mp4
# Kullanım: python3 mix.py <music.mp3> <ses.mp3> <cikti_dizin>
import sys, json, subprocess, wave, numpy as np
MU, VO, O = sys.argv[1], sys.argv[2], sys.argv[3]
M = json.load(open(O + "/marks.json")); total = M[-1][0] + M[-1][1]
SR = 44100; buf = np.zeros(int((total + 1) * SR))
def add(t, x, g=1.0):
    i = int(t * SR); buf[i:i + len(x)] += g * x[:len(buf) - i]
def tone(fs, d, decay=6.0):
    tt = np.arange(int(d * SR)) / SR
    return sum(np.sin(2 * np.pi * f * tt) for f in fs) / len(fs) * np.exp(-decay * tt)
def kaching():
    return np.concatenate([tone([2093, 3136], 0.08, 30), tone([2637, 3951, 5274], 0.6, 6)])
def beep():
    b = tone([880], 0.15, 2); return np.concatenate([b, np.zeros(int(0.08 * SR)), b])
st = [m[0] for m in M]
add(st[4] + 0.1, kaching(), 0.3)
add(st[11] + 0.1, kaching(), 0.3)
add(st[14] + 0.05, beep(), 0.25)
buf = np.clip(buf, -1, 1)
with wave.open(O + "/sfx.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((buf * 32767).astype(np.int16).tobytes())
fc = (f"[0:a]aresample=44100,aformat=channel_layouts=stereo,aloop=loop=-1:size=2e9,atrim=0:{total},afade=t=out:st={total-1.5}:d=1.5,volume=0.32[m];"
      f"[1:a]aresample=44100,aformat=channel_layouts=stereo,adelay=100|100,apad,asplit=2[v][vk];"
      f"[m][vk]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[md];"
      f"[2:a]aformat=channel_layouts=stereo[s];[v][md][s]amix=inputs=3:normalize=0,atrim=0:{total},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", MU, "-i", VO, "-i", O + "/sfx.wav", "-i", O + "/v_noaudio.mp4", "-filter_complex", fc,
                "-map", "3:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart",
                O + "/GTA6_Ev_Aliniyor.mp4"], check=True)
print("ok", total)
