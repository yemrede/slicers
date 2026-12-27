# YATAY (16:9) kart şablonu — sablon_kart.py'den türetildi (20 Ara).
#  Tam ekran video, üst-sol başlık + hap, karaoke altyazı alt orta, logo ALT ORTA, opsiyonel bölüm kartı
#  heads: "code": "6823", "reveal": <ham zaman> -> sağ üstte şifre kutuları (reveal'e kadar "?")
#  "table": {"from","until","l1","l2","items":[[no,ad,kod],...]} -> tam ekran tablo.  JOBS=3 -> paralel render
#  spec'e ek: "card": {"until": t, "l1": "...", "l2": "..."} , "lufs": -16
# Kart şablonu v2 (20 Ara kullanıcı kararı, referans: McQueen videosu):
#  - Üst sol: Anton başlık, 1. satır beyaz, 2. satır turuncu-sarı; altında turuncu çerçeveli koyu hap (pill).
#  - Ortada beyaz çerçeveli, köşeleri yuvarlak video kartı (4:3), arka plan videonun bulanık-mor hali.
#  - Kart altında karaoke altyazı (aktif kelime sarı). Logo ALT ORTADA. Kapanış cümlesi/CTA YOK.
# Kullanım: python3 sablon_kart.py spec.json
# spec: {"voice": mp3, "words": json [{text,start,end}] (ham ses zamanları), "tempo": 1.0,
#        "music": mp3, "src": {"a": mp4, ...}, "out": mp4,
#        "shots": [{"s": "a", "t": 12.0, "crop": [x,y,w] (opsiyonel), "end": <ham ses zamanı>, "eq": "..."}],
#        "heads": [{"from": <ham ses zamanı>, "l1": "GTA 6", "l2": "ŞİMŞEK McQUEEN", "pill": "SADECE 2.600$", "red": false}],
#        "sfx": [{"t": <ham ses zamanı>, "type": "kaching|shot|ding|beep"}], "tail": 0.5}
import sys, os, json, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import engine as e

W, H, FPS = 1920, 1080, 30
CW, CHT = W, H
CAP_Y = 815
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
    x = 56
    f1 = fit_font(d, h["l1"], A, int(78 * sc), 1100)
    d.text((x, 40), h["l1"], font=f1, fill=WHITE, stroke_width=4, stroke_fill=(0, 0, 0))
    b1 = d.textbbox((x, 40), h["l1"], font=f1)
    f2 = fit_font(d, h["l2"], A, int(104 * sc), 1100)
    y2 = b1[3] + 4 - d.textbbox((0, 0), h["l2"], font=f2)[1]
    d.text((x, y2), h["l2"], font=f2, fill=RED if h.get("red") else ORANGE, stroke_width=5, stroke_fill=(0, 0, 0))
    yp = d.textbbox((x, y2), h["l2"], font=f2)[3] + 16
    if h.get("pill"):
        fp = e.font(e.FONT_BLACK, 32); pw = d.textbbox((0, 0), h["pill"], font=fp)[2]
        d.rounded_rectangle([x, yp, x + pw + 44, yp + 56], 28, fill=(32, 16, 30), outline=ORANGE, width=4)
        d.text((x + 22, yp + 9), h["pill"], font=fp, fill=WHITE)
    if h.get("badge"):
        fb = A(64); bw = d.textbbox((0, 0), h["badge"], font=fb)[2]
        d.rounded_rectangle([W - bw - 120, 40, W - 56, 150], 24, fill=ORANGE)
        d.text((W - bw - 88, 46), h["badge"], font=fb, fill=(20, 10, 20))

def draw_code(d, h, t, T):
    """Sağ üstte şifre kutuları; reveal anına kadar soru işareti."""
    code = h["code"]; n = len(code); tr = T(h["reveal"]); on = t >= tr
    k = min(1, max(0, (t - tr) / 0.15)) if on else 1
    tw, th, gap = (104, 136, 12) if n <= 4 else (84, 112, 8)
    y = 176; xr = W - 56; x0 = xr - (n * tw + (n - 1) * gap)
    f = A(int((100 if n <= 4 else 82) * ((1.25 - 0.25 * k) if on else 1)))
    d.rounded_rectangle([x0 - 18, y - 6, xr + 18, y + th + 74], 26, fill=(20, 10, 24), outline=ORANGE if on else (120, 110, 130), width=5)
    fl = e.font(e.FONT_BLACK, 34); lb = "ŞİFRE"; lw = d.textbbox((0, 0), lb, font=fl)[2]
    d.text(((x0 + xr - lw) // 2, y + 4), lb, font=fl, fill=WHITE)
    for i, c in enumerate(code):
        x = x0 + i * (tw + gap); yy = y + 54
        d.rounded_rectangle([x, yy, x + tw, yy + th], 16, fill=ORANGE if on else (70, 60, 80))
        d.text((x + tw / 2, yy + th / 2), c if on else "?", font=f, fill=(20, 10, 20) if on else (200, 195, 210), anchor="mm")

def draw_table(fr, tb):
    fr = Image.blend(fr.filter(ImageFilter.GaussianBlur(14)), Image.new("RGB", (W, H), (22, 10, 30)), 0.78); d = ImageDraw.Draw(fr)
    f1, f2 = A(86), e.font(e.FONT_BLACK, 34)
    d.text((W / 2, 74), tb["l1"], font=f1, fill=ORANGE, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    d.text((W / 2, 146), tb["l2"], font=f2, fill=WHITE, anchor="mm")
    it = tb["items"]; rows = (len(it) + 1) // 2; rh = 90; fn, fc = e.font(e.FONT_BLACK, 38), A(58)
    for i, (no, ad, kod) in enumerate(it):
        x = 90 + (i // rows) * 890; y = 190 + (i % rows) * (rh + 6)
        d.rounded_rectangle([x, y, x + 850, y + rh], 18, fill=(48, 26, 60))
        d.text((x + 46, y + rh / 2), str(no), font=fn, fill=ORANGE, anchor="mm")
        fa = fit_font(d, ad, lambda z: e.font(e.FONT_BLACK, z), 38, 540)
        d.text((x + 88, y + rh / 2), ad, font=fa, fill=WHITE, anchor="lm")
        d.text((x + 822, y + rh / 2), kod, font=fc, fill=YEL, anchor="rm")
    return fr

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
    if not os.environ.get("PART"): subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", sp["voice"], "-af", f"atempo={tempo}", "-ar", "44100", vo], check=True)
    # altyazı parçaları: en fazla 3 kelime, cümle sonunda kır
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or w["text"].rstrip('"').endswith((".", "!", "?", ":", ",")):
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    # kart maskesi
    logo = load_logo(150); LX, LY = (W - logo.width) // 2, H - logo.height - 24
    grad = Image.new("L", (1, H)); [grad.putpixel((0, y), int(170 * max(0, 1 - y / 380))) for y in range(H)]
    shade = Image.new("RGBA", (W, H), (10, 4, 16, 255)); shade.putalpha(grad.resize((W, H)))
    grad2 = Image.new("L", (1, H)); [grad2.putpixel((0, y), int(190 * max(0, (y - 760) / 320))) for y in range(H)]
    shade2 = Image.new("RGBA", (W, H), (10, 4, 16, 255)); shade2.putalpha(grad2.resize((W, H)))
    card = sp.get("card")
    # paralel render: JOBS=n ana süreç n parça başlatır, PART=k/n yalnız kendi planlarını çizer
    jobs = int(os.environ.get("JOBS", "1")); part = os.environ.get("PART"); NS = len(sp["shots"]); lo, hi_ = 0, NS; vout = "_v.mp4"
    if part:
        pk, pn = map(int, part.split("/")); ends = [T(s["end"]) for s in sp["shots"]]
        cutp = [0] + [next(i + 1 for i, x in enumerate(ends) if x >= ends[-1] * j / pn) for j in range(1, pn)] + [NS]
        lo, hi_ = cutp[pk], cutp[pk + 1]; vout = f"_v{pk}.mp4"
    elif jobs > 1:
        ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), spec_path], env={**os.environ, "PART": f"{k}/{jobs}"}) for k in range(jobs) if str(k) in os.environ.get("ONLY", "0123456789")]  # ONLY=2 -> yalnız o parça yenilenir
        assert not any([p.wait() for p in ps]), "parça render hatası"
        open(os.path.join(O, "_l.txt"), "w").write("".join(f"file '_v{k}.mp4'\n" for k in range(jobs)))
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(O, "_l.txt"), "-c", "copy", os.path.join(O, "_v.mp4")], check=True)
        lo = hi_ = NS; vout = "_bos.mp4"
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error" if hi_ > lo else "quiet", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-threads", "2" if part else "0", os.path.join(O, vout)], stdin=subprocess.PIPE)
    t0 = 0.0; cuts = []
    heads = sorted(sp["heads"], key=lambda h: h["from"])
    for si, sh in enumerate(sp["shots"]):
        t1 = T(sh["end"]); n = int(round(t1 * FPS)) - int(round(t0 * FPS))
        if not lo <= si < hi_:
            if si > 0: cuts.append(t0)
            t0 = t1; continue
        src = sp["src"][sh["s"]]
        crop = sh.get("crop")
        vf = f"fps={FPS},"
        if crop:
            x, y, cw = crop; ch = round(cw * CHT / CW); vf += f"crop={cw}:{ch}:{x}:{y},"
        vf += (sh["eq"] + "," if sh.get("eq") else "") + f"scale={CW}:{CHT}:force_original_aspect_ratio=increase:flags=lanczos,crop={CW}:{CHT}"
        p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", str(sh["t"]), "-i", src, "-t", str(n / FPS + 0.3), "-vf", vf, "-an",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        last = None
        for i in range(n):
            t = t0 + i / FPS
            b = p.stdout.read(CW * CHT * 3)
            if len(b) == CW * CHT * 3: last = Image.frombytes("RGB", (CW, CHT), b)
            fr = (last or Image.new("RGB", (CW, CHT))).convert("RGBA")
            fr.alpha_composite(shade); fr.alpha_composite(shade2); fr = fr.convert("RGB")
            d = ImageDraw.Draw(fr)
            if card and t < T(card["until"]):
                fr = Image.blend(fr.filter(ImageFilter.GaussianBlur(12)), Image.new("RGB", (W, H), (26, 12, 34)), 0.6); d = ImageDraw.Draw(fr)
                kk = min(1, t / 0.25); f1 = A(int(110 * (1.15 - 0.15 * kk))); f2 = A(int(150 * (1.15 - 0.15 * kk)))
                for txt, f_, y_, col in ((card["l1"], f1, 330, WHITE), (card["l2"], f2, 470, ORANGE)):
                    tw = d.textbbox((0, 0), txt, font=f_)[2]; d.text(((W - tw) // 2, y_), txt, font=f_, fill=col, stroke_width=6, stroke_fill=(0, 0, 0))
                fr = fr.convert("RGBA"); fr.alpha_composite(logo, (LX, LY)); ff.stdin.write(fr.convert("RGB").tobytes()); continue
            if si > 0 and i < 3:
                fr = Image.blend(fr, Image.new("RGB", (W, H), WHITE), 0.45 * (1 - i / 3)); d = ImageDraw.Draw(fr)
            tb = sp.get("table")
            if tb and T(tb["from"]) <= t < T(tb["until"]):
                fr = draw_table(fr, tb).convert("RGBA"); fr.alpha_composite(logo, (LX, H - logo.height - 6)); ff.stdin.write(fr.convert("RGB").tobytes()); continue
            # başlık
            hi = max([j for j, h in enumerate(heads) if T(h["from"]) <= t + 1e-6] or [0]); h = heads[hi]
            draw_head(d, h, min(1, (t - T(h["from"])) / 0.15) if hi > 0 or t > 0.15 else min(1, t / 0.15))
            if h.get("code"): draw_code(d, h, t, T)
            # ilerleme çubuğu
            d.rectangle([0, 0, int(W * t / total), 7], fill=ORANGE)
            # altyazı
            c = next((c for j, c in enumerate(chunks) if c[0]["s"] <= t < (chunks[j + 1][0]["s"] if j + 1 < len(chunks) else c[-1]["e"] + 0.4)), None)
            if c:
                ws = [tr_up(x["text"].strip('"')) for x in c]
                k = min(1, (t - c[0]["s"]) / 0.1); f = e.font(e.FONT_BLACK, int(70 * (1.1 - 0.1 * k)))
                spc = d.textbbox((0, 0), " ", font=f)[2]; wl = [d.textbbox((0, 0), x, font=f)[2] for x in ws]
                tot = sum(wl) + spc * (len(wl) - 1)
                if tot > W - 400:
                    f = e.font(e.FONT_BLACK, int(f.size * (W - 400) / tot)); spc = d.textbbox((0, 0), " ", font=f)[2]
                    wl = [d.textbbox((0, 0), x, font=f)[2] for x in ws]; tot = sum(wl) + spc * (len(wl) - 1)
                x = (W - tot) // 2
                for wtxt, wd, tok in zip(ws, wl, c):
                    act = tok["s"] <= t < tok["e"] + 0.05
                    d.text((x, CAP_Y), wtxt, font=f, fill=YEL if act else WHITE, stroke_width=9, stroke_fill=(0, 0, 0))
                    x += wd + spc
            fr = fr.convert("RGBA"); fr.alpha_composite(logo, (LX, LY))
            ff.stdin.write(fr.convert("RGB").tobytes())
        p.stdout.close(); p.wait()
        if si > 0: cuts.append(t0)
        t0 = t1
    # kuyruk
    ff.stdin.close(); ff.wait()
    if part: return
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
          f"[2:a]aformat=channel_layouts=stereo[s];[v][md][s]amix=inputs=3:normalize=0,atrim=0:{total},loudnorm=I={sp.get('lufs', -14)}:TP=-1.5:LRA=11[a]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", sp["music"], "-i", vo, "-i", os.path.join(O, "_sfx.wav"), "-i", os.path.join(O, "_v.mp4"),
                    "-filter_complex", fc, "-map", "3:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sp["out"]], check=True)
    print("OUT", sp["out"], round(total, 2))

if __name__ == "__main__":
    main(sys.argv[1])
