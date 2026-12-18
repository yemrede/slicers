# Seslendirmesiz "Lucia'yı terk et" shorts'u: kart format + yazılar + sayaç + müzik.
# Kullanım: python3 build.py <kaynak_dizin> <cikti_dizin>   (kaynak: a.mp4, c.mp4, music.mp3)
import sys, os, subprocess, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import engine as e
from PIL import Image, ImageDraw
S, O = sys.argv[1], sys.argv[2]
W, H, FPS = 1080, 1920, 30
VW, VH, VY = 1080, 705, 640
# (src, start, dur, (cropx, cropy, cropw), top, bottom, badge, bottom_color)
R, Y, Wt = (255, 60, 60), e.YELLOW, (255, 255, 255)
shots = [
 ("c", 1.2, 3.4, (240, 60, 1440), "OYUNCULAR LUCIA'YI|HAPİSTEN ALMIYOR", "PEKİ OYUN NE YAPIYOR?", None, Y),
 ("c", 284.6, 4.0, (280, 190, 1360), "SAAT 14:20|LUCIA ARIYOR", "\"GEL AL BENİ!\"", 1, Wt),
 ("c", 289.7, 4.2, (280, 190, 1360), "GİTMEZSEN|TEKRAR ARIYOR", "\"HÂLÂ BEKLİYORUM...\"", 2, Wt),
 ("c", 425.6, 3.8, (0, 220, 1180), "SONRA|MESAJ ATIYOR", "BİR TANE DEĞİL...", 3, Wt),
 ("c", 430.6, 3.4, (150, 0, 1250), "AMA SEN|CEVAP VEREMİYORSUN", "SADECE OKUYORSUN", 3, Wt),
 ("a", 215.6, 2.6, (0, 0, 1650), "VE SON MESAJI:", "\"İYİ HAYATLAR, JAY.\"", 3, R),
 ("c", 474.6, 2.4, (0, 150, 1050), "ONSUZ|DEVAM EDERSEN", "...", 4, Wt),
 ("a", 220.0, 2.0, (240, 70, 1440), "ONSUZ|DEVAM EDERSEN", "GÖREV BAŞARISIZ!", 4, R),
 ("c", 479.2, 4.4, (380, 320, 1163), "BÖLÜM 2 İSE|ONSUZ AÇILMIYOR", "YANİ ONU ALMAK ZORUNDASIN", None, Y),
 ("c", 470.2, 5.2, (260, 338, 1135), "SEN NE YAPTIN?", "HEMEN ALDIN MI?|YORUMLARA YAZ!", None, Y, 4.0),
]
fT = e.font(e.FONT_BLACK, 104)
def draw_text(d, y, s, f, fill, maxw=W - 70):
    ff = f; w = e.text_w(d, s, ff)
    if w > maxw:
        ff = e.font(e.FONT_BLACK, int(f.size * maxw / w)); w = e.text_w(d, s, ff)
    d.text(((W - w) // 2, y), s, font=ff, fill=fill, stroke_width=10, stroke_fill=(0, 0, 0))
bg = Image.new("RGB", (W, H), (14, 12, 22)); gd = ImageDraw.Draw(bg)
for y in range(H):
    k = abs(y - H / 2) / (H / 2); c = int(14 + 18 * (1 - k)); gd.line([(0, y), (W, y)], fill=(c + 14, c, c + 10))
logo = e._logo()
bg.paste(logo, (40, 50), logo)
fBadge = e.font(e.FONT_BLACK, 52)
out = O + "/v_noaudio.mp4"
ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
t = 0.0; marks = []
for si, (src, st, dur, (cx, cy, cw), top, bot, badge, bcol, *mx) in enumerate(shots):
    n = int(round(dur * FPS)); ch = round(cw * VH / VW)
    vf = f"fps={FPS},crop={cw}:{ch}:{cx}:{cy},scale={VW}:{VH}"
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", str(st), "-i", f"{S}/{src}.mp4", "-t", str(mx[0] if mx else dur + 0.2), "-vf", vf, "-an",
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
        lines = top.split("|"); y = VY - 50 - 120 * len(lines)
        for li, l in enumerate(lines):
            draw_text(d, y + li * 120, l, fT, Wt if (li < len(lines) - 1 or len(lines) == 1) else Y)
        if badge:
            s = f"ADIM {badge}/4"; bw = e.text_w(d, s, fBadge) + 60; bx = (W - bw) // 2; by = y - 110
            d.rounded_rectangle([bx, by, bx + bw, by + 78], 39, fill=(225, 30, 45))
            d.text((bx + 30, by + 8), s, font=fBadge, fill=(255, 255, 255))
        k = min(1, lt / 0.12); sc = 1.25 - 0.25 * k
        fb = e.font(e.FONT_BLACK, int(92 * sc))
        for bi, bl in enumerate(bot.split("|")):
            draw_text(d, VY + VH + 70 + bi * 115, bl, fb, bcol)
        ff.stdin.write(fr.tobytes())
    p.stdout.close(); p.wait()
    marks.append([t, n / FPS, src, st]); t += n / FPS
ff.stdin.close(); ff.wait()
json.dump(marks, open(O + "/marks.json", "w"))
print("video", t)
