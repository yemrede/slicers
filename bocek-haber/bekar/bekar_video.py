#!/usr/bin/env python3
"""Bekar böcek – 8 saniyelik dikey video.

"Ben ne zaman evlenecem ya... ne zaman... neeee zaaamaaan!"
Görsel: bekar.png (9:16, ElevenLabs). Ses: bekar_ses.mp3 (ElevenLabs, Serhat Topcu).
Ağız, sesin şiddetine göre açılıp kapanır (../uret_animatik.py içindeki agiz()).

Kullanım:  python3 bekar_video.py  ->  bekar_8sn.mp4
Deneme:    DENEME=1 python3 bekar_video.py   (bekar.png yokken stüdyo görseliyle)
"""
import os
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw

BURADA = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(BURADA))
import uret_animatik as u  # noqa: E402

W, H, FPS, SR, TOPLAM = u.W, u.H, u.FPS, u.SR, 8.0
SES_BAS = 0.9                       # repliğin videoda başladığı an
UZUN_BAS = SES_BAS + 3.68           # "neeee zaaamaaan" başlangıcı

if os.environ.get("DENEME"):
    gorsel = u.studyo.crop(u.box916(566, 330, 400, u.studyo)).resize((720, 1280))
    ol = 720 / 400
    x0, y0 = u.box916(566, 330, 400, u.studyo)[:2]
    AGIZ = dict(mod="ac", cx=(565 - x0) * ol, cy=(268 - y0) * ol, hw=26 * ol, dmax=12 * ol, hj=30 * ol)
    CIKTI = os.path.join(BURADA, "bekar_deneme.mp4")
else:
    gorsel = Image.open(os.path.join(BURADA, "bekar.png")).convert("RGB")
    # Ağız konumu bekar.png üretildikten sonra ölçülüp yazılacak (görsel koordinatları).
    AGIZ = dict(mod="ac", cx=0, cy=0, hw=0, dmax=0, hj=0)
    CIKTI = os.path.join(BURADA, "bekar_8sn.mp4")
u.AGIZ["bekar"] = AGIZ
GW, GH = gorsel.size


def zarf():
    x = u.mp3_oku(os.path.join(BURADA, "bekar_ses.mp3"))
    iz = np.zeros(int(TOPLAM * SR), np.float32)
    i = int(SES_BAS * SR)
    iz[i:i + len(x)] = x[: len(iz) - i]
    adim = SR // FPS
    n = len(iz) // adim
    rms = np.sqrt((iz[: n * adim].reshape(n, adim) ** 2).mean(1) + 1e-10)
    o = np.clip((20 * np.log10(rms) + 42) / 22, 0, 1) ** 0.8
    z = np.zeros_like(o)
    for k in range(n):
        z[k] = max(o[k], (z[k - 1] if k else 0) * 0.5)
    return iz, z


def ses(konusma):
    N = len(konusma)
    t = np.arange(N) / SR
    nr = np.random.default_rng(5)
    # oda + televizyon uğultusu
    mix = nr.standard_normal(N).astype(np.float32) * 0.01
    mix += (0.02 * np.sin(2 * np.pi * 60 * t)).astype(np.float32)
    # televizyondan uzak düğün ezgisi (boğuk, kısık)
    notalar = [392, 440, 494, 523, 494, 440, 392, 440]
    for k, fr in enumerate(notalar * 3):
        a = int(k * 0.32 * SR)
        n = int(0.3 * SR)
        if a + n > N:
            break
        tt = np.arange(n) / SR
        mix[a:a + n] += (np.sign(np.sin(2 * np.pi * fr * tt)) * 0.025 * np.exp(-tt * 3)).astype(np.float32)
    # sonda hüzünlü "vah vah" trombonu
    for k, fr in enumerate([311, 293, 277, 262]):
        a = int((6.75 + k * 0.28) * SR)
        n = int((0.28 if k < 3 else 0.6) * SR)
        if a + n > N:
            n = N - a
        tt = np.arange(n) / SR
        vib = 1 + 0.01 * np.sin(2 * np.pi * 6 * tt) * (k == 3)
        saw = 2 * ((fr * vib * tt) % 1) - 1
        mix[a:a + n] += (saw * 0.12 * np.minimum(1, tt * 30) * np.exp(-tt * 1.2)).astype(np.float32)
    mix += konusma
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    yol = os.path.join(BURADA, "_mix.wav")
    with wave.open(yol, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    return yol


def kutu(t):
    """Yavaş yakınlaşma; uzun "neeee zamaaan"da yüze sert yaklaşma."""
    k = min(t / TOPLAM, 1)
    zoom = 1.0 + 0.12 * k
    if t > UZUN_BAS:
        zoom += 0.35 * min((t - UZUN_BAS) / 0.5, 1)
    cx = GW / 2 + (AGIZ["cx"] - GW / 2) * (zoom - 1) / 0.5
    cy = GH / 2 + (AGIZ["cy"] - GH / 2) * (zoom - 1) / 0.5
    w, h = GW / zoom, GH / zoom
    x0 = min(max(cx - w / 2, 0), GW - w)
    y0 = min(max(cy - h / 2, 0), GH - h)
    return (x0, y0, x0 + w, y0 + h)


ALTYAZI = [
    (SES_BAS, SES_BAS + 2.2, "Ben ne zaman evlenecem ya..."),
    (SES_BAS + 2.3, SES_BAS + 3.6, "ne zaman..."),
    (UZUN_BAS, UZUN_BAS + 2.3, "NEEEE ZAAAAMAAAAN!"),
]


def kare(t, n, z):
    o = float(z[min(int(t * FPS), len(z) - 1)])
    fr = u.agiz(gorsel, "bekar", o).crop(kutu(t)).resize((W, H), Image.BILINEAR)
    if t > UZUN_BAS and t < UZUN_BAS + 1.9:
        fr = u.sarsinti(fr, 6, n)
    d = ImageDraw.Draw(fr)
    for a, b, txt in ALTYAZI:
        if a <= t < b:
            if txt.isupper():
                u.baslik_kutu(d, 1250, txt, size=70, bg=(255, 220, 0), fg=(20, 20, 20))
            else:
                u.altyazi(d, txt)
    return fr


def main():
    konusma, z = zarf()
    wav = ses(konusma)
    p = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", wav, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", CIKTI],
        stdin=subprocess.PIPE)
    for n in range(int(TOPLAM * FPS)):
        p.stdin.write(kare(n / FPS, n, z).convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    os.remove(wav)
    print(CIKTI)


if __name__ == "__main__":
    main()
