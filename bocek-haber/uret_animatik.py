#!/usr/bin/env python3
"""Böcek Haber – Bölüm 1 "Hafif Yağmur" taslak videosu (animatik).

Görseller ve sesler ElevenLabs ile üretildi; bu betik onları 9:16 bir
taslak videoda birleştirir: Ken Burns hareketi, yağmur katmanı, sarsıntı,
haber bantları, altyazılar ve prosedürel ses efektleri (yağmur, gök
gürültüsü, jenerik, damla patlaması).

Kullanım:  python3 uret_animatik.py   ->  cikti/bocek_haber_b1_taslak.mp4
"""
import os
import random
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

KOK = os.path.dirname(os.path.abspath(__file__))
G = lambda n: os.path.join(KOK, "gorsel", n)
S = lambda n: os.path.join(KOK, "ses", n)
CIKTI = os.path.join(KOK, "cikti")
os.makedirs(CIKTI, exist_ok=True)

W, H, FPS, SR = 1080, 1920, 24, 44100
FONT_B = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FONT_M = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
f = lambda p, s: ImageFont.truetype(p, s)

# ---------------------------------------------------------------- görseller
studyo = Image.open(G("studyo.png")).convert("RGB")      # 1280x720
saha = Image.open(G("saha.png")).convert("RGB")          # 1280x720
sheet = Image.open(G("karakterler.png")).convert("RGB")  # 1280x720


def crop_fill(img, box, size):
    return img.crop(box).resize(size, Image.LANCZOS)


# Karakter sayfasından kırpmalar (9:16)
VIZIR_KUTU = (560, 20, 940, 696)
SANIYE_KUTU = (900, 50, 1280, 720)
SABRI_KUTU = (335, 30, 605, 510)


def kenburns(src, t, dur, box0, box1):
    """src üzerinde box0'dan box1'e yumuşak geçişle kırp, WxH döndür."""
    k = min(max(t / dur, 0), 1)
    k = k * k * (3 - 2 * k)
    b = [a + (c - a) * k for a, c in zip(box0, box1)]
    return src.crop(tuple(b)).resize((W, H), Image.BILINEAR)


# ---------------------------------------------------------------- ağız animasyonu
# Kaynak görsel koordinatlarında ağız ayarları (1280x720 görseller).
#   ac   : kapalı ağız; çene ses şiddetine göre aşağı iner, açıklık koyu çizilir
#   kapa : zaten açık bağıran ağız; sessizken alt çene yukarı kalkıp ağzı daraltır
AGIZ = {
    "necdet": dict(mod="ac", cx=565, cy=268, hw=26, dmax=12, hj=30),
    "sabri_saha": dict(mod="kapa", x0=390, x1=515, cx=452, ymid=248, yb=300, hj=14, cmax=20),
    "vizir": dict(mod="ac", cx=757, cy=172, hw=24, dmax=10, hj=12),
    "saniye": dict(mod="ac", cx=1080, cy=275, hw=16, dmax=8, hj=14),
    "sabri": dict(mod="ac", cx=489, cy=254, hw=19, dmax=10, hj=16),
}


def _dikey_kaydir(arr, x0, x1, y0, y1, D):
    """arr[y0:y1, x0:x1] bölgesinde her pikseli kaynak y - D'den (bilineer) al."""
    ys = np.arange(y0, y1, dtype=np.float32)[:, None]
    xs = np.arange(x0, x1)[None, :]
    src = np.clip(ys - D, 0, arr.shape[0] - 1)
    a = np.floor(src).astype(int)
    b = np.minimum(a + 1, arr.shape[0] - 1)
    w = (src - a)[..., None]
    xs_b = np.broadcast_to(xs, a.shape)
    return arr[a, xs_b] * (1 - w) + arr[b, xs_b] * w


def agiz(img, ad, o):
    """img'nin kopyasında karakterin ağzını o (0..1) kadar açar."""
    if o <= 0.02 and AGIZ[ad]["mod"] == "ac":
        return img
    c = AGIZ[ad]
    arr = np.asarray(img).astype(np.float32)
    out = arr.copy()
    if c["mod"] == "ac":
        d = c["dmax"] * o
        cx, cy, hw, hj = c["cx"], c["cy"], c["hw"], c["hj"]
        x0, x1 = int(cx - 1.3 * hw), int(cx + 1.3 * hw) + 1
        y0, y1 = int(cy), int(cy + d + hj + 2)
        xs = np.arange(x0, x1, dtype=np.float32)[None, :]
        ys = np.arange(y0, y1, dtype=np.float32)[:, None]
        fx = np.clip(1 - ((xs - cx) / (1.3 * hw)) ** 2, 0, 1) ** 1.8
        gap = d * fx                                   # her sütunda açıklık yüksekliği
        g = np.clip(1 - (ys - cy - gap) / hj, 0, 1)
        D = gap * g
        src = np.maximum(cy, ys - D)                   # ağız çizgisinin üstü asla kopyalanmaz
        ai = np.floor(src).astype(int)
        bi = np.minimum(ai + 1, arr.shape[0] - 1)
        w = (src - ai)[..., None]
        xb = np.broadcast_to(np.arange(x0, x1)[None, :], ai.shape)
        bolge = arr[ai, xb] * (1 - w) + arr[bi, xb] * w
        # ağız içi: üstte koyu, altta dil rengi; alt kenar yumuşatılmış
        icy = (ys - cy) / np.maximum(gap, 1e-3)
        ic = np.stack([22 + 95 * icy ** 2, 6 + 32 * icy ** 2, 9 + 34 * icy ** 2], -1)
        kapsama = np.clip(cy + gap - ys, 0, 1) * (gap > 0.6)
        kapsama = kapsama * np.clip(fx * 2.5, 0, 1)
        bolge = bolge * (1 - kapsama[..., None]) + ic * kapsama[..., None]
        out[y0:y1, x0:x1] = bolge
        return Image.fromarray(out.clip(0, 255).astype(np.uint8))
    # mod == "kapa"
    cmax = c["cmax"] * (1 - o)
    x0, x1, cx = c["x0"], c["x1"], c["cx"]
    ymid, yb, hj = c["ymid"], c["yb"], c["hj"]
    y0, y1 = ymid, int(yb + hj + cmax + 2)
    xs = np.arange(x0, x1, dtype=np.float32)[None, :]
    ys = np.arange(y0, y1, dtype=np.float32)[:, None]
    fx = np.cos(np.clip((xs - cx) / ((x1 - x0) / 2), -1, 1) * np.pi / 2) ** 2
    g = np.clip((ys - ymid) / 4, 0, 1) * np.clip(1 - (ys - yb) / hj, 0, 1)
    out[y0:y1, x0:x1] = _dikey_kaydir(arr, x0, x1, y0, y1, -cmax * fx * g)
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


ZARF = {}   # karakter -> kare başına ağız açıklığı (0..1)


def acik(ad, t):
    z = ZARF.get(ad)
    if z is None:
        return 0.0
    i = int(t * FPS)
    return float(z[i]) if 0 <= i < len(z) else 0.0


def sabri_tint(img):
    img = ImageEnhance.Color(img).enhance(0.55)
    return Image.blend(img, Image.new("RGB", img.size, (40, 70, 120)), 0.25)


def box916(cx, cy, w, img):
    h = w * 16 / 9
    x0 = min(max(cx - w / 2, 0), img.width - w)
    y0 = min(max(cy - h / 2, 0), img.height - h)
    return (x0, y0, x0 + w, y0 + h)


# ---------------------------------------------------------------- katmanlar
rng = random.Random(7)


def yagmur(frame, n, yogunluk=1.0, renk=(200, 215, 235, 150)):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    r = random.Random(n)
    for _ in range(int(140 * yogunluk)):
        x, y = r.randint(-100, W), r.randint(-200, H)
        L = r.randint(40, 110)
        d.line((x, y, x + L * 0.18, y + L), fill=renk, width=r.choice((2, 3)))
    frame.paste(lay, (0, 0), lay)
    return frame


def sarsinti(frame, guc, n):
    if guc <= 0:
        return frame
    r = random.Random(n * 31)
    dx, dy = r.randint(-guc, guc), r.randint(-guc, guc)
    out = Image.new("RGB", (W, H))
    out.paste(frame.resize((W + 2 * guc, H + 2 * guc)), (-guc + dx, -guc + dy))
    return out


def logo(d):
    d.rounded_rectangle((40, 60, 420, 150), 14, fill=(200, 20, 30))
    d.text((70, 78), "BÖCEK HABER", font=f(FONT_B, 46), fill="white")
    d.rounded_rectangle((430, 72, 600, 138), 12, fill=(15, 20, 35))
    d.text((452, 84), "HAVA", font=f(FONT_B, 38), fill=(255, 210, 0))


def alt_bant(d, ust, alt=None, canli=False):
    y = 1500
    d.rectangle((0, y, W, y + 110), fill=(200, 20, 30))
    x = 40
    if canli:
        d.rounded_rectangle((30, y + 22, 200, y + 88), 10, fill="white")
        d.text((52, y + 30), "CANLI", font=f(FONT_B, 42), fill=(200, 20, 30))
        x = 230
    d.text((x, y + 26), ust, font=f(FONT_B, 54), fill="white")
    if alt:
        d.rectangle((0, y + 110, W, y + 180), fill=(15, 20, 35))
        d.text((40, y + 122), alt, font=f(FONT_M, 40), fill=(230, 230, 240))


def ortala(d, y, text, font, fill="white", stroke=8, stroke_fill="black"):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)


def altyazi(d, text):
    font = f(FONT_B, 62)
    satirlar, s = [], ""
    for k in text.split():
        if d.textlength((s + " " + k).strip(), font=font) > W - 140:
            satirlar.append(s)
            s = k
        else:
            s = (s + " " + k).strip()
    satirlar.append(s)
    y = 1230 - 80 * (len(satirlar) - 1)
    for line in satirlar:
        ortala(d, y, line, font, fill=(255, 232, 60))
        y += 80


def baslik_kutu(d, y, text, size=96, bg=(255, 220, 0), fg=(20, 20, 20)):
    font = f(FONT_B, size)
    w = d.textlength(text, font=font)
    d.rounded_rectangle(((W - w) / 2 - 40, y - 20, (W + w) / 2 + 40, y + size + 30), 22, fill=bg)
    d.text(((W - w) / 2, y), text, font=font, fill=fg)


# ---------------------------------------------------------------- zaman çizelgesi
# Ses klipleri: (dosya, kaynak_bas, kaynak_bit, hedef_bas)  – kelime zaman damgalarından
SURUM = os.environ.get("SURUM", "sinirli")   # "sinirli" ya da "sakin"

if SURUM == "sakin":
    # Sahne sınırları: 1|2|3|4A|4B|5|6|kar|yüz|kart|son
    B = [0, 5.0, 9.0, 16.0, 21.5, 25.5, 30.0, 34.0, 35.8, 37.2, 40.0]
    HAFIF_YAZI, DAMLA_YAZI = 3.0, 13.3
    KLIPLER = [
        ("necdet.mp3", 0.05, 4.20, 0.70), ("sabri.mp3", 0.12, 3.05, 5.25),
        ("necdet.mp3", 4.68, 7.90, 9.30), ("sabri.mp3", 3.22, 5.98, 12.70),
        ("vizir.mp3", 0.12, 5.10, 16.40), ("saniye.mp3", 0.12, 3.40, 21.90),
        ("necdet.mp3", 8.04, 12.07, 25.80), ("sabri.mp3", 6.50, 9.80, 30.30),
        ("necdet.mp3", 12.14, 13.50, 34.10),
    ]
    ALTYAZI = [
        (0.70, 4.9, "İyi akşamlar. Yarın İstanbul'da... hafif yağmur bekleniyor."),
        (5.25, 8.3, "NECDET BEY! Burada durum hiç hafif değil!"),
        (9.30, 12.6, "Sabri, damla büyüklüğü hakkında bilgi verebilir misin?"),
        (12.70, 15.6, "Benden büyük Necdet Bey! BENDEN BÜYÜK!"),
        (16.40, 21.5, "Nem yüzde doksan kardeşim. Hayatımın en güzel günü."),
        (21.90, 25.4, "Ben iki gün önce dizimden anlamıştım evladım."),
        (25.80, 29.9, "Gördüğünüz gibi hava gayet güzel. Şemsiyenizi almayı unutmayın."),
        (30.30, 33.7, "Necdet Bey... ben ne zaman stüdyoya döneceğim?"),
        (34.10, 35.6, "Yarın kar var Sabri."),
    ]
    PATLAMALAR = [7.9, 13.4, 15.0]
    ETIKET = {"vizir": "Sivrisinek · Nem sever", "saniye": "Dizleri meteorolojiden doğru",
              "necdet5": "Hava gayet güzel"}
else:
    B = [0, 5.0, 9.8, 19.0, 25.4, 31.0, 35.8, 40.4, 42.7, 44.2, 47.0]
    HAFIF_YAZI, DAMLA_YAZI = 3.0, 15.0
    KLIPLER = [
        ("necdet_sinirli.mp3", 0.06, 4.12, 0.70),
        ("sabri_sinirli.mp3", 0.14, 4.16, 5.20),
        ("necdet_sinirli.mp3", 4.22, 8.58, 10.00),
        ("sabri_sinirli.mp3", 4.37, 8.38, 14.60),
        ("vizir_sinirli.mp3", 0.14, 6.22, 19.20),
        ("saniye_sinirli.mp3", 0.14, 5.26, 25.60),
        ("necdet_sinirli.mp3", 8.78, 13.15, 31.20),
        ("sabri_sinirli.mp3", 8.60, 12.86, 35.95),
        ("necdet_sinirli.mp3", 13.17, 15.20, 40.55),
    ]
    ALTYAZI = [
        (0.70, 4.9, "İyi akşamlar. Yarın İstanbul'da... hafif yağmur bekleniyor."),
        (5.20, 9.4, "NECDET BEY! Ne hafifi?! Burada kıyamet kopuyor, kıyamet!"),
        (10.00, 14.4, "Sabri! Damla büyüklüğü diyorum, damla büyüklüğü! Bağırma, net konuş!"),
        (14.60, 18.8, "Benden büyük Necdet Bey, BENDEN BÜYÜK! Sen orada çayını içiyorsun!"),
        (19.20, 25.3, "Ne yağmuru kardeşim, ne yağmuru?! Nem yüzde doksan, bana yetmez! Ben yüzde yüz isterim!"),
        (25.60, 30.9, "Ben iki gün önce söyledim! Dizim sızlıyordu! Kimse dinlemiyor ki beni!"),
        (31.20, 35.7, "Gördüğünüz gibi hava gayet güzel. Şemsiyenizi alın, beni de bir daha aramayın!"),
        (35.95, 40.3, "Necdet Bey... ben ne zaman stüdyoya döneceğim ya?! On yıldır sahadayım!"),
        (40.55, 42.7, "Yarın kar var Sabri. KAR!"),
    ]
    PATLAMALAR = [8.9, 15.6, 17.3]
    ETIKET = {"vizir": "Sivrisinek · Nem yetmiyor", "saniye": "Kimse dinlemiyor",
              "necdet5": "Sabrı tükendi"}
TOPLAM = B[-1]


def kare(t, n):
    d = None
    if t < B[1]:                                  # SAHNE 1 – stüdyo
        st = agiz(studyo, "necdet", acik("necdet", t))
        fr = kenburns(st, t, B[1], box916(570, 320, 420, studyo), box916(566, 285, 270, studyo))
        d = ImageDraw.Draw(fr)
        logo(d)
        alt_bant(d, "NECDET KABUK", "Spiker")
        if t > HAFIF_YAZI:
            baslik_kutu(d, 330, '"HAFİF" YAĞMUR')
    elif t < B[2]:                                # SAHNE 2 – saha
        lt = t - B[1]
        sh = agiz(saha, "sabri_saha", acik("sabri", t))
        fr = kenburns(sh, lt, B[2] - B[1], box916(430, 380, 400, saha), box916(470, 330, 340, saha))
        fr = yagmur(fr, n, 1.3)
        fr = sarsinti(fr, sars_guc(t), n)
        d = ImageDraw.Draw(fr)
        logo(d)
        alt_bant(d, "KADIKÖY", "Muhabir: Sabri Altıbacak", canli=True)
    elif t < B[3]:                                # SAHNE 3 – bölünmüş ekran
        lt = t - B[2]
        ust = agiz(studyo, "necdet", acik("necdet", t)).crop((335, 70, 795, 479)).resize((W, 960), Image.BILINEAR)
        k = lt / (B[3] - B[2])
        sx = 120 + 60 * k
        alt = agiz(saha, "sabri_saha", acik("sabri", t)).crop((sx, 40, sx + 790, 40 + 702)).resize((W, 960), Image.BILINEAR)
        alt = yagmur(alt.resize((W, H)), n, 1.2).resize((W, 960))
        alt = sarsinti(alt.resize((W, H)), sars_guc(t), n).resize((W, 960))
        fr = Image.new("RGB", (W, H))
        fr.paste(ust, (0, 0))
        fr.paste(alt, (0, 960))
        d = ImageDraw.Draw(fr)
        d.rectangle((0, 952, W, 968), fill=(200, 20, 30))
        logo(d)
        if t > DAMLA_YAZI:
            baslik_kutu(d, 1560, "DAMLA ÇAPI: 1 SABRİ", size=78, bg=(200, 20, 30), fg=(255, 255, 255))
    elif t < B[4]:                                # SAHNE 4A – Vızır
        lt = t - B[3]
        src = agiz(sheet, "vizir", acik("vizir", t)).crop(VIZIR_KUTU)
        fr = kenburns(src, lt, B[4] - B[3], (20, 10, 360, 614), (80, 50, 280, 406))
        fr = yagmur(fr, n, 0.6, (190, 205, 230, 110))
        d = ImageDraw.Draw(fr)
        logo(d)
        alt_bant(d, "VIZIR", ETIKET["vizir"])
    elif t < B[5]:                                # SAHNE 4B – Saniye Teyze
        lt = t - B[4]
        src = agiz(sheet, "saniye", acik("saniye", t)).crop(SANIYE_KUTU)
        fr = kenburns(src, lt, B[5] - B[4], (20, 0, 357, 599), (65, 60, 285, 451))
        fr = yagmur(fr, n, 0.5, (190, 205, 230, 110))
        d = ImageDraw.Draw(fr)
        logo(d)
        alt_bant(d, "SANİYE TEYZE", ETIKET["saniye"])
    elif t < B[6]:                                # SAHNE 5 – stüdyo kapanış
        lt = t - B[5]
        st = agiz(studyo, "necdet", acik("necdet", t))
        fr = kenburns(st, lt, B[6] - B[5], box916(568, 300, 330, studyo), box916(566, 280, 240, studyo))
        d = ImageDraw.Draw(fr)
        logo(d)
        alt_bant(d, "NECDET KABUK", ETIKET["necdet5"])
    elif t < B[7]:                                # SAHNE 6 – Sabri hüzünlü
        lt = t - B[6]
        src = sabri_tint(agiz(sheet, "sabri", acik("sabri", t)).crop(SABRI_KUTU))
        fr = kenburns(src, lt, B[7] - B[6], (10, 0, 260, 444), (50, 60, 220, 362))
        fr = yagmur(fr, n, 0.5, (170, 190, 220, 100))
        d = ImageDraw.Draw(fr)
    elif t < B[8]:                                # stüdyo – "Yarın kar var Sabri."
        fr = crop_fill(agiz(studyo, "necdet", acik("necdet", t)), box916(565, 250, 260, studyo), (W, H))
        d = ImageDraw.Draw(fr)
    elif t < B[9]:                                # Sabri'nin yüzü – sessizlik
        lt = t - B[8]
        fr = kenburns(sabri_tint(sheet.crop(SABRI_KUTU)), lt, B[9] - B[8], (50, 20, 220, 322), (70, 40, 200, 271))
        d = ImageDraw.Draw(fr)
    else:                                         # kapanış kartı
        fr = Image.new("RGB", (W, H), (8, 10, 18))
        d = ImageDraw.Draw(fr)
        baslik_kutu(d, 760, "YARIN: KAR", size=120, bg=(235, 245, 255), fg=(10, 30, 70))
        ortala(d, 980, "Sabri'yi takip et", f(FONT_B, 64), stroke=0)
        d.rounded_rectangle((140, 1180, W - 140, 1260), 14, fill=(30, 36, 55))
        ortala(d, 1196, "İSTANBUL · YARIN · 9° / 14° · yağmurlu", f(FONT_M, 40), stroke=0)
        ortala(d, 1290, "(örnek değer – gerçek tahmin için MGM)", f(FONT_M, 30), fill=(150, 150, 170), stroke=0)
    for bas, bit, txt in ALTYAZI:
        if bas <= t < bit:
            altyazi(d, txt)
    return fr


def sars_guc(t):
    g = 0
    for p in PATLAMALAR:
        if 0 <= t - p < 0.45:
            g = max(g, int(26 * (1 - (t - p) / 0.45)))
    return g


# ---------------------------------------------------------------- ses
def mp3_oku(yol):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", yol, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def zarf(n, a, r):
    e = np.ones(n, np.float32)
    a, r = int(a * SR), int(r * SR)
    e[:a] = np.linspace(0, 1, a)
    e[-r:] = np.linspace(1, 0, r)
    return e


def ses_uret():
    N = int(TOPLAM * SR)
    mix = np.zeros(N, np.float32)
    nr = np.random.default_rng(3)

    def ekle(sig, t0, g=1.0):
        i = int(t0 * SR)
        j = min(N, i + len(sig))
        mix[i:j] += sig[: j - i] * g

    # haber jeneriği (0–1.4 sn): parlak akor arpeji
    tt = np.arange(int(0.35 * SR)) / SR
    for k, fr in enumerate([523.25, 659.25, 783.99, 1046.5]):
        ton = (np.sin(2 * np.pi * fr * tt) + 0.3 * np.sin(4 * np.pi * fr * tt)) * np.exp(-tt * 6)
        ekle(ton.astype(np.float32), 0.05 + k * 0.12, 0.22)

    # yağmur: filtrelenmiş gürültü (saha sahnelerinde güçlü, röportajlarda hafif)
    beyaz = nr.standard_normal(N).astype(np.float32)
    kalin = np.convolve(beyaz, np.ones(6) / 6, mode="same")
    yag = (kalin - np.convolve(kalin, np.ones(60) / 60, mode="same")) * 0.9
    seviye = np.zeros(N, np.float32)
    for a, b, g in [(B[1], B[2], 0.55), (B[2], B[3], 0.35), (B[3], B[5], 0.15), (B[6], B[7], 0.12)]:
        seviye[int(a * SR):int(b * SR)] = g
    seviye = np.convolve(seviye, np.ones(4410) / 4410, mode="same")
    mix += yag * seviye

    # gök gürültüsü: alçak geçirgen kahverengi gürültü patlaması
    def gok(sure, guc):
        n = int(sure * SR)
        br = np.cumsum(nr.standard_normal(n)).astype(np.float32)
        br -= np.convolve(br, np.ones(2000) / 2000, mode="same")
        br /= np.abs(br).max() + 1e-6
        env = np.exp(-np.linspace(0, 4, n)) * np.minimum(1, np.linspace(0, 12, n))
        return br * env * guc

    ekle(gok(3.0, 0.8), B[1])
    ekle(gok(2.5, 0.5), B[2] + 2.0)

    # damla patlaması: düşen tonlu "bloop" + gürültü sıçraması
    def damla():
        n = int(0.5 * SR)
        tt = np.arange(n) / SR
        fr = 420 * np.exp(-tt * 9) + 60
        blop = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 7)
        spl = nr.standard_normal(n) * np.exp(-tt * 14) * 0.6
        return ((blop + spl) * 0.8).astype(np.float32)

    for p in PATLAMALAR:
        ekle(damla(), p)

    # dramatik alt ton: Sabri'nin hüzünlü anında düşük pad
    tt = np.arange(int(4.0 * SR)) / SR
    pad = sum(np.sin(2 * np.pi * fr * tt) for fr in (110, 130.8, 164.8)) / 3
    ekle((pad * zarf(len(tt), 0.8, 1.2) * 0.12).astype(np.float32), B[6])

    # konuşmalar
    for dosya, a, b, t0 in KLIPLER:
        x = mp3_oku(S(dosya))[int(a * SR):int(b * SR)]
        x = x * zarf(len(x), 0.01, 0.06)
        ekle(x, t0, 1.0)

    mix /= max(1.0, np.abs(mix).max() / 0.95)
    yol = os.path.join(CIKTI, "ses_mix.wav")
    with wave.open(yol, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    return yol


# ---------------------------------------------------------------- çıktı
def zarf_hesapla():
    """Her karakterin konuşmasından kare başına ağız açıklığı çıkarır."""
    N = int(TOPLAM * SR)
    izler = {}
    for dosya, a, b, t0 in KLIPLER:
        ad = dosya.split("_")[0].split(".")[0]
        iz = izler.setdefault(ad, np.zeros(N, np.float32))
        x = mp3_oku(S(dosya))[int(a * SR):int(b * SR)]
        i = int(t0 * SR)
        iz[i:i + len(x)] += x[: N - i]
    adim = SR // FPS
    for ad, iz in izler.items():
        n = len(iz) // adim
        rms = np.sqrt((iz[: n * adim].reshape(n, adim) ** 2).mean(1) + 1e-10)
        db = 20 * np.log10(rms)
        o = np.clip((db + 42) / 22, 0, 1) ** 0.8
        z = np.zeros_like(o)
        for k in range(n):
            z[k] = max(o[k], (z[k - 1] if k else 0) * 0.5)
        ZARF[ad] = z


def main():
    zarf_hesapla()
    wav = ses_uret()
    out = os.path.join(CIKTI, f"bocek_haber_b1_{SURUM}.mp4")
    p = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out],
        stdin=subprocess.PIPE)
    toplam = int(TOPLAM * FPS)
    for n in range(toplam):
        p.stdin.write(kare(n / FPS, n).convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    print(out)


if __name__ == "__main__":
    main()
