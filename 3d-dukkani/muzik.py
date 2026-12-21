# 3D Dükkanı özgün arka plan müziği (lo-fi, 100 BPM, ~38 sn döngü)
# Kullanım: python3 3d-dukkani/muzik.py  -> marka/muzik.wav
# Tamamen burada sentezlenir; örnek (sample) ya da hazır müzik kullanılmaz.
import os
import wave
import numpy as np

SR = 44100
BPM = 100
BEAT = 60 / BPM
BAR = BEAT * 4
BARS = 16
N = int(SR * BAR * BARS)
rng = np.random.default_rng(7)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def env(n, a, r):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a) if a > 0 else np.ones(n)
    return e * np.exp(-t / r)


L = np.zeros(N)
R = np.zeros(N)


def add(sig, start, pan=0.0, gain=1.0):
    i = int(start * SR)
    j = min(N, i + len(sig))
    if i >= N:
        return
    s = sig[: j - i] * gain
    L[i:j] += s * (1 - pan) / 2 * 2 ** 0.5
    R[i:j] += s * (1 + pan) / 2 * 2 ** 0.5


# Akorlar: Cmaj7 – Am7 – Fmaj7 – G6 (MIDI)
CHORDS = [[48, 55, 59, 64], [45, 52, 55, 60], [41, 48, 52, 57], [43, 50, 52, 59]]

for bar in range(BARS):
    ch = CHORDS[bar % 4]
    t0 = bar * BAR
    # Pad: yumuşak, hafif detune sinüsler
    n = int(SR * BAR * 1.05)
    t = np.arange(n) / SR
    pad = np.zeros(n)
    for m in ch:
        for d in (-0.15, 0.15):
            pad += np.sin(2 * np.pi * hz(m + 12) * (1 + d / 100) * t)
    e = np.minimum(1, t / 0.4) * np.minimum(1, (BAR * 1.05 - t) / 0.4)
    add(pad * e, t0, gain=0.035)
    # Bas: 1. ve 3. vuruş
    for b in (0, 2):
        n = int(SR * BEAT * 1.8)
        t = np.arange(n) / SR
        bass = np.sin(2 * np.pi * hz(ch[0] - 12) * t) + 0.3 * np.sin(2 * np.pi * hz(ch[0]) * t)
        add(bass * env(n, 0.01, 0.45), t0 + b * BEAT, gain=0.22)
    # Arpej: sekizlik notalar, akor tonları bir oktav yukarıda
    if bar >= 2:
        notes = [ch[1], ch[2], ch[3], ch[2] + 12, ch[3] + 12, ch[2] + 12, ch[3], ch[2]]
        for k, m in enumerate(notes):
            n = int(SR * 0.5)
            t = np.arange(n) / SR
            f = hz(m + 12)
            tri = 2 / np.pi * np.arcsin(np.sin(2 * np.pi * f * t))
            add(tri * env(n, 0.004, 0.16), t0 + k * BEAT / 2, pan=0.35 if k % 2 else -0.35, gain=0.07)
    # Davul
    if bar >= 1:
        for b in range(4):
            tb = t0 + b * BEAT
            if b in (0, 2):  # kick
                n = int(SR * 0.4)
                t = np.arange(n) / SR
                f = 50 + 70 * np.exp(-t / 0.04)
                ph = 2 * np.pi * np.cumsum(f) / SR
                add(np.sin(ph) * env(n, 0.001, 0.12), tb, gain=0.45)
            else:  # snare
                n = int(SR * 0.25)
                noise = rng.standard_normal(n)
                noise = noise - np.convolve(noise, np.ones(6) / 6, 'same')
                t = np.arange(n) / SR
                tone = np.sin(2 * np.pi * 190 * t)
                add((noise * 0.6 + tone * 0.4) * env(n, 0.001, 0.07), tb, gain=0.16)
            for h in (0, 0.5):  # hi-hat
                n = int(SR * 0.06)
                hat = np.diff(rng.standard_normal(n + 1))
                add(hat * env(n, 0.0005, 0.015), tb + h * BEAT, pan=0.2, gain=0.05 if h else 0.035)

mix = np.stack([L, R], 1)
mix = np.tanh(mix * 1.4) / np.tanh(1.4)  # hafif doygunluk
mix /= np.abs(mix).max() / 0.89
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'marka', 'muzik.wav')
with wave.open(out, 'wb') as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('üretildi:', out, f'({N / SR:.1f} sn)')
