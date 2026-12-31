# Kart şablonu v2 (20 Ara kullanıcı kararı, referans: McQueen videosu):
#  - Üst sol: Anton başlık, 1. satır beyaz, 2. satır turuncu-sarı; altında turuncu çerçeveli koyu hap (pill).
#  - Ortada beyaz çerçeveli, köşeleri yuvarlak video kartı (4:3), arka plan videonun bulanık-mor hali.
#  - Kart altında karaoke altyazı (aktif kelime sarı). Logo ALT ORTADA. Kapanış cümlesi/CTA YOK.
# Kullanım: python3 sablon_kart.py spec.json
# spec: {"voice": mp3, "words": json [{text,start,end}] (ham ses zamanları), "tempo": 1.0,
#        "music": mp3, "src": {"a": mp4, ...}, "out": mp4,
#        "shots": [{"s": "a", "t": 12.0, "crop": [x,y,w] (opsiyonel), "end": <ham ses zamanı>, "eq": "..."}],
#        shot "zoom": [x,y,w,h] (opsiyonel): kaynağın bu bölgesi (örn. yıldızlar) kartın sağ üstünde büyütülür
#        "heads": [{"from": <ham ses zamanı>, "l1": "GTA 6", "l2": "ŞİMŞEK McQUEEN", "pill": "SADECE 2.600$", "red": false}],
#        "sfx": [{"t": <ham ses zamanı>, "type": "kaching|shot|ding|beep"}], "tail": 0.5}
import sys, os, json, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import engine as e

W, H, FPS = 1080, 1920, 30
CX, CY, CW, CHT, CR = 8, 740, 1064, 798, 34          # kart
CAP_Y = 1588
ORANGE = (247, 170, 40); YEL = e.YELLOW; WHITE = (255, 255, 255); RED = (235, 40, 50)
ANTON = os.path.join(ROOT, "fonts", "Anton-Regular.ttf")
A = lambda s: ImageFont.truetype(ANTON, s)

def tr_up(s):
    return s.replace("i", "İ").replace("ı", "I").upper()

def load_logo(w=190):
    lg = Image.open(os.environ.get("LOGO", os.path.join(ROOT, "artozlab_logo.png"))).convert("RGBA")
    return lg.resize((w, round(lg.height * w / lg.width)), Image.LANCZOS)

def fit_font(d, s, maker, size, maxw):
    f = maker(size); w = d.textbbox((0, 0), s, font=f)[2]
    if w > maxw: f = maker(int(size * maxw / w))
    return f

def draw_head(d, h, k):
    sc = 1.12 - 0.12 * k
    x = 40
    f1 = fit_font(d, h["l1"], A, int(150 * sc), W - 80)
    d.text((x, 240), h["l1"], font=f1, fill=WHITE, stroke_width=4, stroke_fill=(0, 0, 0))
    f2 = fit_font(d, h["l2"], A, int(185 * sc), W - 80)
    b1 = d.textbbox((x, 240), h["l1"], font=f1)
    while True:  # l2, l1 ile çakışmasın
        b2 = d.textbbox((0, 0), h["l2"], font=f2)
        y2 = 640 - 26 - (b2[3])  # l2 alt kenarı pill'in üstünde
        if y2 + b2[1] >= b1[3] + 14 or f2.size < 60: break
        f2 = A(f2.size - 4)
    d.text((x, y2), h["l2"], font=f2, fill=tuple(h["col"]) if h.get("col") else RED if h.get("red") else ORANGE, stroke_width=4, stroke_fill=(0, 0, 0))
    if h.get("pill"):
        fp = e.font(e.FONT_BLACK, 44); pw = d.textbbox((0, 0), h["pill"], font=fp)[2]
        d.rounded_rectangle([x, 640, x + pw + 56, 640 + 76], 38, fill=(32, 16, 30), outline=ORANGE, width=5)
        d.text((x + 28, 652), h["pill"], font=fp, fill=WHITE)

def main(spec_path):
    sp = json.load(open(spec_path))
    tempo = sp.get("tempo", 1.0)
    T = lambda x: x / tempo
    words = json.load(open(sp["words"]))
    for w in words: w["s"], w["e"] = T(w["start"]), T(w["end"])
    total = T(sp["shots"][-1]["end"]) + sp.get("tail", 0.5)
    O = os.path.dirname(os.path.abspath(sp["out"])); os.makedirs(O, exist_ok=True)
    # sesi tempo ile hazırla
    vo = os.path.join(O, "_vo.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", sp["voice"], "-af", f"atempo={tempo}", "-ar", "44100", vo], check=True)
    # altyazı parçaları: en fazla 3 kelime, cümle sonunda kır
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or w["text"].rstrip('"').endswith((".", "!", "?", ":", ",")):
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    # kart maskesi
    mask = Image.new("L", (CW, CHT), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, CW - 1, CHT - 1], CR, fill=255)
    logo = load_logo(); LX, LY = (W - logo.width) // 2, H - logo.height - 34
    fcap = e.font(e.FONT_BLACK, 80)
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", os.path.join(O, "_v.mp4")], stdin=subprocess.PIPE)
    t0 = 0.0; cuts = []
    heads = sorted(sp["heads"], key=lambda h: h["from"])
    for si, sh in enumerate(sp["shots"]):
        t1 = T(sh["end"]); n = int(round(t1 * FPS)) - int(round(t0 * FPS))
        src = sp["src"][sh["s"]]
        crop = sh.get("crop")
        vf = f"fps={FPS},"
        if crop:
            x, y, cw = crop; ch = round(cw * CHT / CW); vf += f"crop={cw}:{ch}:{x}:{y},"
        vf += (sh["eq"] + "," if sh.get("eq") else "") + f"scale={CW}:{CHT}:force_original_aspect_ratio=increase:flags=lanczos,crop={CW}:{CHT}"
        p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", str(sh["t"]), "-i", src, "-t", str(n / FPS + 0.3), "-vf", vf, "-an",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        zp = None; zim = None
        if sh.get("zoom"):
            zx, zy, zw, zh = sh["zoom"]; ZW = sh.get("zw", 640); ZH = round(ZW * zh / zw)
            zp = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", str(sh["t"]), "-i", src, "-t", str(n / FPS + 0.3), "-vf",
                                   f"fps={FPS},crop={zw}:{zh}:{zx}:{zy},scale={ZW}:{ZH}:flags=lanczos", "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
            zm = Image.new("L", (ZW, ZH), 0); ImageDraw.Draw(zm).rounded_rectangle([0, 0, ZW - 1, ZH - 1], 22, fill=255)
        last = None
        for i in range(n):
            t = t0 + i / FPS
            b = p.stdout.read(CW * CHT * 3)
            if len(b) == CW * CHT * 3: last = Image.frombytes("RGB", (CW, CHT), b)
            fg = last or Image.new("RGB", (CW, CHT))
            small = fg.resize((CW // 10, CHT // 10)); bw = int(H * small.width / small.height)
            bg = small.resize((bw // 10, H // 10)).crop(((bw // 10 - W // 10) // 2, 0, (bw // 10 - W // 10) // 2 + W // 10, H // 10))
            bg = bg.filter(ImageFilter.GaussianBlur(2)).resize((W, H))
            fr = Image.blend(bg, Image.new("RGB", (W, H), (26, 12, 34)), 0.72)
            d = ImageDraw.Draw(fr)
            d.rounded_rectangle([CX - 4, CY + 12, CX + CW + 4, CY + CHT + 22], CR + 4, fill=(8, 4, 12))
            fr.paste(fg, (CX, CY), mask)
            d.rounded_rectangle([CX, CY, CX + CW - 1, CY + CHT - 1], CR, outline=WHITE, width=3)
            if zp:
                zb = zp.stdout.read(ZW * ZH * 3)
                if len(zb) == ZW * ZH * 3: zim = Image.frombytes("RGB", (ZW, ZH), zb)
                if zim:
                    zx0, zy0 = CX + CW - ZW - 24, CY + 24
                    fr.paste(zim, (zx0, zy0), zm)
                    d.rounded_rectangle([zx0 - 4, zy0 - 4, zx0 + ZW + 3, zy0 + ZH + 3], 26, outline=ORANGE, width=6)
            if si > 0 and i < 3:
                fr = Image.blend(fr, Image.new("RGB", (W, H), WHITE), 0.45 * (1 - i / 3)); d = ImageDraw.Draw(fr)
            # başlık
            hi = max([j for j, h in enumerate(heads) if T(h["from"]) <= t + 1e-6] or [0]); h = heads[hi]
            draw_head(d, h, min(1, (t - T(h["from"])) / 0.15) if hi > 0 or t > 0.15 else min(1, t / 0.15))
            # ilerleme çubuğu
            d.rectangle([0, 0, int(W * t / total), 9], fill=ORANGE)
            # altyazı
            c = next((c for j, c in enumerate(chunks) if c[0]["s"] <= t < (chunks[j + 1][0]["s"] if j + 1 < len(chunks) else c[-1]["e"] + 0.4)), None)
            if c:
                ws = [tr_up(x["text"].strip('"')) for x in c]
                k = min(1, (t - c[0]["s"]) / 0.1); f = e.font(e.FONT_BLACK, int(80 * (1.1 - 0.1 * k)))
                spc = d.textbbox((0, 0), " ", font=f)[2]; wl = [d.textbbox((0, 0), x, font=f)[2] for x in ws]
                tot = sum(wl) + spc * (len(wl) - 1)
                if tot > W - 80:
                    f = e.font(e.FONT_BLACK, int(f.size * (W - 80) / tot)); spc = d.textbbox((0, 0), " ", font=f)[2]
                    wl = [d.textbbox((0, 0), x, font=f)[2] for x in ws]; tot = sum(wl) + spc * (len(wl) - 1)
                x = (W - tot) // 2
                for wtxt, wd, tok in zip(ws, wl, c):
                    act = tok["s"] <= t < tok["e"] + 0.05
                    d.text((x, CAP_Y), wtxt, font=f, fill=YEL if act else WHITE, stroke_width=9, stroke_fill=(0, 0, 0))
                    x += wd + spc
            fr = fr.convert("RGBA"); fr.alpha_composite(logo, (LX, LY))
            ff.stdin.write(fr.convert("RGB").tobytes())
        p.stdout.close(); p.wait()
        if zp: zp.stdout.close(); zp.wait()
        if si > 0: cuts.append(t0)
        t0 = t1
    # kuyruk
    ff.stdin.close(); ff.wait()
    # SFX
    SR = 44100; buf = np.zeros(int((total + 1) * SR))
    def add(t, x, g):
        i = int(t * SR); buf[i:i + len(x)] += g * x[:len(buf) - i]
    def tone(fs, dd, dec):
        tt = np.arange(int(dd * SR)) / SR; return sum(np.sin(2 * np.pi * f_ * tt) for f_ in fs) / len(fs) * np.exp(-dec * tt)
    lib = {"kaching": lambda: np.concatenate([tone([2093, 3136], 0.08, 30), tone([2637, 3951, 5274], 0.6, 6)]),
           "ding": lambda: np.concatenate([tone([1318.5, 2637], 0.18, 14), tone([1760, 3520], 0.45, 9)]),
           "beep": lambda: np.concatenate([tone([880], 0.15, 2), np.zeros(int(0.08 * SR)), tone([880], 0.15, 2)]),
           "shot": lambda: (lambda tt: np.random.default_rng(2).standard_normal(len(tt)) * np.exp(-14 * tt) + np.sin(2 * np.pi * 70 * tt) * np.exp(-8 * tt))(np.arange(int(0.5 * SR)) / SR),
           "boom": lambda: (lambda tt: np.sin(2 * np.pi * (60 - 25 * tt) * tt) * np.exp(-3 * tt) + 0.3 * np.random.default_rng(5).standard_normal(len(tt)) * np.exp(-9 * tt))(np.arange(int(1.4 * SR)) / SR)}
    wh = (lambda tt: np.random.default_rng(9).standard_normal(len(tt)) * np.sin(np.pi * tt / 0.35) ** 2)(np.arange(int(0.35 * SR)) / SR)
    for c in cuts: add(max(0, c - 0.15), wh, 0.05)
    for s in sp.get("sfx", []): add(T(s["t"]), lib[s["type"]](), s.get("g", 0.3))
    buf = np.clip(buf, -1, 1)
    with wave.open(os.path.join(O, "_sfx.wav"), "wb") as w_:
        w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((buf * 32767).astype(np.int16).tobytes())
    fc = (f"[0:a]aresample=44100,aformat=channel_layouts=stereo,aloop=loop=-1:size=2e9,atrim=0:{total},afade=t=out:st={total-1.2}:d=1.2,volume={sp.get('music_vol', 0.32)}[m];"
          f"[1:a]aformat=channel_layouts=stereo,adelay=80|80,apad,asplit=2[v][vk];"
          f"[m][vk]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[md];"
          f"[2:a]aformat=channel_layouts=stereo[s];[v][md][s]amix=inputs=3:normalize=0,atrim=0:{total},loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", sp["music"], "-i", vo, "-i", os.path.join(O, "_sfx.wav"), "-i", os.path.join(O, "_v.mp4"),
                    "-filter_complex", fc, "-map", "3:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sp["out"]], check=True)
    print("OUT", sp["out"], round(total, 2))

if __name__ == "__main__":
    main(sys.argv[1])
