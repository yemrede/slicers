# "GTA 6'da artık EV ALINIYOR" — yemre sesli kart format shorts. Çekim sınırları ses kelime zamanlarına göre (ses 1.15x hızlandırıldı).
# Kullanım: python3 build.py <kaynak_dizin> <cikti_dizin>   (a.mp4 = YT MKl4KynIn30, b.mp4 = YT FfONMH4IV4g; ikisi de 1080p, logosuz)
import sys, os, subprocess, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import engine as e
from PIL import Image, ImageDraw
S, O = sys.argv[1], sys.argv[2]
W, H, FPS = 1080, 1920, 30
VW, VH, VY = 1080, 705, 640
R, Y, Wt = (255, 60, 60), e.YELLOW, (255, 255, 255)
C = (133, 0, 1654)          # tam yükseklik, ortadan
CM = (0, 60, 1500)          # menü: sol taraf
HOOK = "GTA 6'DA ARTIK|EV ALINIYOR!"
RAW = [0, 3.64, 5.12, 10.48, 14.52, 17.84, 20.64, 22.48, 24.4, 29.28, 31.12, 32.96, 35.96, 42.04, 45.0, 49.24, 53.7]
B = [x / 1.15 for x in RAW]
shots = [
 dict(s="b", t=0.5, c=C, top=HOOK, bot="AL, DÖŞE, SAT"),
 dict(s="b", t=6.0, c=C, top=HOOK, bot="AMA BİR ŞARTI VAR...", bc=Y),
 dict(s="a", t=6.0, c=CM, top="HOMESTEAD MODU|EMLAK SEKMESİ", bot="13 EV · $5.500'DEN BAŞLIYOR", b=1),
 dict(s="a", t=14.5, c=CM, top="HOMESTEAD MODU|EMLAK SEKMESİ", bot="STAR ISLAND MALİKANESİ: $150.000", b=1, bc=Y),
 dict(s="a", t=94.5, c=CM, top="BELVILLE EVİ", bot="$27.500", b=2, bc=Y),
 dict(s="b", t=60.0, c=C, top="BELVILLE EVİ", bot="ANDY'NİN EVİ!", b=2),
 dict(s="a", t=102.5, c=CM, top="BELVILLE EVİ", bot="PARA BANKADAN ÇEKİLİYOR", b=2),
 dict(s="a", t=121.0, c=C, top="BELVILLE EVİ", bot="PARK YERİ SENİN", b=2),
 dict(s="a", t=150.0, c=C, top="İÇERİYİ DÖŞE", bot="400+ EŞYA", b=3, bc=Y),
 dict(s="b", t=84.0, c=C, top="İÇERİYİ DÖŞE", bot="İSTEDİĞİN YERE KOY", b=3),
 dict(s="b", t=163.0, c=C, top="İÇERİYİ DÖŞE", bot="KÖPEK BİLE VAR!", b=3),
 dict(s="a", t=54.5, c=CM, top="BIKTIN MI?", bot="SAT → PARA GERİ", b=3, bc=Y),
 dict(s="a", t=322.0, c=C, top="ŞART ŞU:", bot="SADECE RESMİ OLMAYAN|PC SÜRÜMÜNDE", b=4, bc=R),
 dict(s="b", t=54.0, c=C, top="KONSOLDA EV YOK", bot="SADECE 8 GARAJ", b=4),
 dict(s="a", t=383.0, c=C, top="DİKKAT!", bot="SAHTE \"GTA 6 PC\" DOSYALARI|ŞİFRENİ ÇALIYOR", b=4, bc=R, warn=1),
 dict(s="a", t=86.5, c=CM, top="SEN NE YAPARDIN?", bot="İLK HANGİ EVİ ALIRDIN?|YORUMLARA YAZ!", bc=Y),
]
for i, sh in enumerate(shots):
    sh["d"] = round(B[i + 1] * FPS) / FPS - round(B[i] * FPS) / FPS
fT = e.font(e.FONT_BLACK, 104)
def draw_text(d, y, s, f, fill, maxw=W - 70):
    ff = f; w = e.text_w(d, s, ff)
    if w > maxw:
        ff = e.font(e.FONT_BLACK, int(f.size * maxw / w)); w = e.text_w(d, s, ff)
    d.text(((W - w) // 2, y), s, font=ff, fill=fill, stroke_width=10, stroke_fill=(0, 0, 0))
bg = Image.new("RGB", (W, H)); gd = ImageDraw.Draw(bg)
for y in range(H):
    k = abs(y - H / 2) / (H / 2); c = int(14 + 18 * (1 - k)); gd.line([(0, y), (W, y)], fill=(c + 16, c, c + 20))
logo = e._logo(); bg.paste(logo, (40, 50), logo)
fBadge = e.font(e.FONT_BLACK, 52)
ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", O + "/v_noaudio.mp4"], stdin=subprocess.PIPE)
t = 0.0; marks = []
for si, sh in enumerate(shots):
    cx, cy, cw = sh["c"]; ch = round(cw * VH / VW); n = int(round(sh["d"] * FPS))
    vf = f"fps={FPS},crop={cw}:{ch}:{cx}:{cy},scale={VW}:{VH}:flags=lanczos"
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", str(sh["t"]), "-i", f"{S}/{sh['s']}.mp4", "-t", str(sh["d"] + 0.2), "-vf", vf, "-an",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    last = None
    for i in range(n):
        b = p.stdout.read(VW * VH * 3)
        if len(b) == VW * VH * 3: last = Image.frombytes("RGB", (VW, VH), b)
        fr = bg.copy()
        if last:
            im = last
            if sh.get("warn"): im = Image.blend(im, Image.new("RGB", (VW, VH), (200, 0, 0)), 0.28 + 0.1 * ((i // 8) % 2))
            fr.paste(im, (0, VY))
        d = ImageDraw.Draw(fr); lt = i / FPS
        if si > 0 and lt < 0.08:
            fr = Image.blend(fr, Image.new("RGB", (W, H), (255, 255, 255)), 0.5 * (1 - lt / 0.08)); d = ImageDraw.Draw(fr)
        lines = sh["top"].split("|"); y = VY - 50 - 120 * len(lines)
        for li, l in enumerate(lines):
            draw_text(d, y + li * 120, l, fT, Wt if (li < len(lines) - 1 or len(lines) == 1) else Y)
        if sh.get("b"):
            s = f"ADIM {sh['b']}/4"; bw = e.text_w(d, s, fBadge) + 60; bx = (W - bw) // 2; by = y - 110
            d.rounded_rectangle([bx, by, bx + bw, by + 78], 39, fill=(225, 30, 45))
            d.text((bx + 30, by + 8), s, font=fBadge, fill=(255, 255, 255))
        k = min(1, lt / 0.12); fb = e.font(e.FONT_BLACK, int(88 * (1.25 - 0.25 * k)))
        for bi, bl in enumerate(sh["bot"].split("|")):
            draw_text(d, VY + VH + 70 + bi * 115, bl, fb, sh.get("bc", Wt))
        ff.stdin.write(fr.tobytes())
    p.stdout.close(); p.wait()
    marks.append([t, n / FPS, sh["s"], sh["t"]]); t += n / FPS
ff.stdin.close(); ff.wait()
json.dump(marks, open(O + "/marks.json", "w"))
print("video", t)
