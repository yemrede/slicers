# Seslendirmesiz "Jason striptizci" shorts'u: kart format + yazılar + ADIM sayacı.
# Kullanım: python3 build.py <kaynak_dizin> <cikti_dizin>   (kaynak: n.mp4 [Neon Six 720p], w.mp4 [Willzyyy 360p])
import sys, os, subprocess, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import engine as e
from PIL import Image, ImageDraw
S, O = sys.argv[1], sys.argv[2]
W, H, FPS = 1080, 1920, 30
VW, VH, VY = 1080, 705, 640
R, Y, Wt = (255, 60, 60), e.YELLOW, (255, 255, 255)
CN = (160, 46, 960)   # n: siyah bantlar dışı
CW = (20, 6, 536)     # w: sağ üst kanal logosu dışı
HOOK = "GTA 6'DA JASON|STRİPTİZCİ OLDU"
shots = [
 dict(s="w", t=760.0, d=2.6, c=CW, top=HOOK, bot="VE BU SENİN SEÇİMİN!", bc=Y),
 dict(s="n", t=12.5, d=2.6, c=CN, top="VICKI'NİN PLANI", bot="PATRONUNUN KULÜBÜ: DELIGHTS"),
 dict(s="n", t=17.0, d=3.0, c=CN, top="VICKI'NİN PLANI", bot="ŞİFRE ONDA, SOYGUN SİZDE"),
 dict(s="n", t=3.0, d=3.2, c=CN, top="AMA BU GECE|KADINLAR GECESİ", bot="JASON İÇERİ ALINMIYOR", b=1),
 dict(s="n", t=133.6, d=2.6, c=CN, top="AMA BU GECE|KADINLAR GECESİ", bot="ÇİTTEN TIRMANIYOR", b=1, eq="eq=gamma=1.25:contrast=1.1"),
 dict(s="n", t=250.0, d=3.4, c=CN, top="ERKEK DANSÇILARIN|ODASI", bot="\"BİRİ EKSİK, SAHNEYE SEN ÇIK!\"", b=2),
 dict(s="n", t=254.2, d=2.8, c=CN, top="ERKEK DANSÇILARIN|ODASI", bot="YARDIM ET / ETME?", b=2, bc=Y),
 dict(s="n", t=381.0, d=2.8, c=CN, top="YARDIM ETMEZSEN", bot="SAHNEYE PATRON FRANKIE ÇIKIYOR", b=3),
 dict(s="n", t=384.0, d=2.8, c=CN, top="YARDIM ETMEZSEN", bot="JASON: \"BU BİR SOYGUN!\"", b=3, bc=R),
 dict(s="w", t=770.0, d=3.2, c=CW, top="YARDIM EDERSEN", bot="JASON POLİS KOSTÜMÜYLE SAHNEDE", b=4),
 dict(s="w", t=799.0, d=3.0, c=CW, top="YARDIM EDERSEN", bot="...VE SOYUNUYOR!", b=4, bc=Y),
 dict(s="w", t=1216.0, d=3.0, c=CW, top="SONRA DA", bot="KIYAFET ALMAN GEREKİYOR", b=4),
 dict(s="n", t=690.0, d=3.6, c=CN, top="PEKİ ÖDÜL?", bot="İKİ YOLDA DA AYNI: 10.000$", bc=Y),
 dict(s="w", t=784.0, d=4.6, c=CW, top="SEN NE YAPARDIN?", bot="SAHNEYE ÇIKAR MIYDIN?|YORUMLARA YAZ!", bc=Y),
]
# Sesli versiyon (3. argüman "sesli"): çekim sınırları ses_yemre.mp3 kelime zamanlarına göre
if len(sys.argv) > 3 and sys.argv[3] == "sesli":
    B = [0, 5.4, 9.3, 10.8, 14.36, 15.84, 20.36, 21.84, 23.44, 26.05, 29.76, 30.96, 33.52, 37.04, 40.6]
    shots[5]["t"] = 249.7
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
    vf = f"fps={FPS},crop={cw}:{ch}:{cx}:{cy}," + (sh["eq"] + "," if "eq" in sh else "") + f"scale={VW}:{VH}:flags=lanczos"
    if sh["s"] == "w": vf += ",unsharp=5:5:0.8"
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", str(sh["t"]), "-i", f"{S}/{sh['s']}.mp4", "-t", str(sh["d"] + 0.2), "-vf", vf, "-an",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    last = None
    for i in range(n):
        b = p.stdout.read(VW * VH * 3)
        if len(b) == VW * VH * 3: last = Image.frombytes("RGB", (VW, VH), b)
        fr = bg.copy()
        if last: fr.paste(last, (0, VY))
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
        k = min(1, lt / 0.12); fb = e.font(e.FONT_BLACK, int(92 * (1.25 - 0.25 * k)))
        for bi, bl in enumerate(sh["bot"].split("|")):
            draw_text(d, VY + VH + 70 + bi * 115, bl, fb, sh.get("bc", Wt))
        ff.stdin.write(fr.tobytes())
    p.stdout.close(); p.wait()
    marks.append([t, n / FPS, sh["s"], sh["t"]]); t += n / FPS
ff.stdin.close(); ff.wait()
json.dump(marks, open(O + "/marks.json", "w"))
print("video", t)
