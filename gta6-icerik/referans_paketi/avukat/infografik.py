# Türkçe bilgi görseli (IG 1080x1350): python3 infografik.py <kare_dizini> <out.jpg>
# Kareler (Maxemilio Gaming KoRwy6yQNjo, 1920x1080): f39.5 (hero), f38.5 (oyun içi "Get in dumpster" istemi), f60 (konteyner içi ofis)
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import engine as e
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
F = sys.argv[1]; W, H = 1080, 1350
RED, Y, WT, GR = (235, 40, 55), e.YELLOW, (255, 255, 255), (200, 200, 215)
c = Image.new("RGB", (W, H), (16, 12, 24)); d = ImageDraw.Draw(c)
for y in range(H):
    k = y / H; d.line([(0, y), (W, y)], fill=(int(16 + 22 * k), int(12 + 4 * k), int(24 + 26 * k)))
def im(name, box, size, bright=1.0):
    i = Image.open(f"{F}/{name}.png").convert("RGB").crop(box).resize(size, Image.LANCZOS)
    i = ImageEnhance.Color(i).enhance(1.15)
    return ImageEnhance.Brightness(i).enhance(bright) if bright != 1 else i
import math
def palm(L, bx, by, h, lean, col):
    dd = ImageDraw.Draw(L); pts = []
    for i in range(41):
        t = i / 40; pts.append((bx + lean * h * t * t, by - h * t))
    for i in range(40):
        w = 34 - 20 * i / 40; dd.line([pts[i], pts[i + 1]], fill=col, width=int(w))
    tx, ty = pts[-1]
    for ang in range(-170, 10, 22):
        a = math.radians(ang); fl = h * 0.42; poly = []; back = []
        for j in range(25):
            t = j / 24; r = fl * t; droop = fl * 0.55 * t * t
            x = tx + r * math.cos(a); y = ty + r * math.sin(a) + droop
            wid = 26 * math.sin(math.pi * t) + 2
            nx, ny = -math.sin(a), math.cos(a)
            poly.append((x + nx * wid, y + ny * wid)); back.append((x - nx * wid * 0.3, y - ny * wid * 0.3))
        dd.polygon(poly + back[::-1], fill=col)
    dd.ellipse([tx - 22, ty - 22, tx + 22, ty + 22], fill=col)
L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gl = ImageDraw.Draw(L)
for r in range(420, 0, -6):
    gl.ellipse([900 - r, 1240 - r, 900 + r, 1240 + r], fill=(255, 90, 120, int(30 * (1 - r / 420))))
palm(L, 980, 1420, 820, 0.18, (205, 50, 140, 95))
palm(L, 830, 1420, 560, -0.25, (160, 40, 150, 80))
palm(L, 90, 1420, 640, -0.12, (150, 40, 140, 70))
L = L.filter(ImageFilter.GaussianBlur(1.5))
c = Image.alpha_composite(c.convert("RGBA"), L).convert("RGB"); d = ImageDraw.Draw(c)
# hero
hero = im("f39.5", (330, 150, 1630, 897), (W, 560))
fade = Image.new("L", (W, 560), 255); fd = ImageDraw.Draw(fade)
for y in range(400, 560): fd.line([(0, y), (W, y)], fill=int(255 * (560 - y) / 160))
c.paste(hero, (0, 0), fade); d = ImageDraw.Draw(c)
lg = e._logo(); c.paste(lg, (30, 30), lg)
def T(x, y, s, size, fill, font=e.FONT_BLACK, stroke=0, center=False, maxw=W - 80):
    f = e.font(font, size); w = e.text_w(d, s, f)
    if w > maxw: f = e.font(font, int(size * maxw / w)); w = e.text_w(d, s, f)
    if center: x = (W - w) // 2
    d.text((x, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0)); return f.size
def wrap(x, y, s, size, fill, maxw, lh):
    f = e.font(e.FONT_BOLD, size); words = s.split(); line = ""
    for wd in words:
        t = (line + " " + wd).strip()
        if e.text_w(d, t, f) > maxw: d.text((x, y), line, font=f, fill=fill); y += lh; line = wd
        else: line = t
    d.text((x, y), line, font=f, fill=fill); return y + lh
T(0, 515, "ARANMA SEVİYESİNİ NASIL SİLERSİN?", 42, Y, stroke=6, center=True)
T(0, 568, "ÇÖP KONTEYNERİ", 100, WT, stroke=10, center=True)
T(0, 672, "AVUKATI", 100, RED, stroke=10, center=True)
d.line([(40, 795), (W - 40, 795)], fill=(90, 70, 110), width=2)
steps = [
 ("01", "İLK KARŞILAŞMA", "Little Cuba'daki ara sokakta yeşil konteynerin yanından geç, içinden sana seslenir."),
 ("02", "ONA YARDIM ET", "İstediğini ver, sonra konuşmada \"Hukuki tavsiye\" seçeneğini seç."),
 ("03", "POLİS PEŞİNDEYKEN", "Aranırken şehirdeki başka bir konteynerden \"Buraya!\" diye seslenir."),
 ("04", "İÇERİ GİR VE BEKLE", "Konteynerin içindeki \"ofiste\" yıldızlar sönene kadar bekle. 6 yıldızda bile çalışıyor!"),
]
th1 = im("f38.5", (300, 60, 1820, 915), (410, 231)); th2 = im("f60", (0, 0, 1920, 1080), (410, 231), 1.6)
for row, th in enumerate([th1, th2]):
    y0 = 828 + row * 256
    c.paste(th, (40, y0)); d.rectangle([40, y0, 450, y0 + 231], outline=(255, 255, 255), width=2)
    for k in range(2):
        n, head, body = steps[row * 2 + k]; yy = y0 + k * 122 - 2
        d.text((475, yy), n, font=e.font(e.FONT_BLACK, 34), fill=RED)
        d.text((535, yy), head, font=e.font(e.FONT_BLACK, 34), fill=WT)
        wrap(535, yy + 42, body, 23, GR, W - 570, 28)
c.save(sys.argv[2], quality=94)
