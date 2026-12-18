# Kapak: python3 cover.py <lucia_frame.png> <failed_frame.png> <out.jpg>
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import engine as e
from PIL import Image, ImageDraw, ImageEnhance
W, H = 1080, 1920
a = Image.open(sys.argv[1]).convert("RGB"); b = Image.open(sys.argv[2]).convert("RGB")
# Lucia: yüz + telefon ahizesi görünsün (üst 1150 px)
TH = 1150; cw = round(1080 * W / TH); x0 = 500
top = a.crop((x0, 0, x0 + cw, 1080)).resize((W, TH), Image.LANCZOS)
top = ImageEnhance.Color(top).enhance(1.15); top = ImageEnhance.Brightness(top).enhance(1.08)
BH = H - TH
bw = round(1080 * W / BH); bot = b.crop((1920 - bw, 0, 1920, 1080)).resize((W, BH), Image.LANCZOS)
bot = ImageEnhance.Brightness(bot).enhance(0.65)
c = Image.new("RGB", (W, H)); c.paste(top, (0, 0)); c.paste(bot, (0, TH))
d = ImageDraw.Draw(c)
d.rectangle([0, TH - 10, W, TH + 12], fill=e.YELLOW)
def T(y, s, size, fill, box=None):
    f = e.font(e.FONT_BLACK, size); w = e.text_w(d, s, f)
    if w > W - 60: f = e.font(e.FONT_BLACK, int(size * (W - 60) / w)); w = e.text_w(d, s, f)
    if box: d.rounded_rectangle([(W - w) // 2 - 28, y - 10, (W + w) // 2 + 28, y + f.size + 22], 24, fill=box)
    d.text(((W - w) // 2, y), s, font=f, fill=fill, stroke_width=0 if box else 12, stroke_fill=(0, 0, 0))
# kırmızı daire telefon ahizesine + ok
CX, CY, R = 215, 650, 165
for k in range(12): d.ellipse([CX - R - k, CY - R - k, CX + R + k, CY + R + k], outline=(255, 40, 40))
d.line([(560, 960), (390, 780)], fill=(255, 40, 40), width=26)
d.polygon([(355, 742), (445, 770), (385, 830)], fill=(255, 40, 40))
T(TH + 90, "LUCIA'YI", 150, (255, 255, 255))
T(TH + 270, "TERK ETTİM", 160, (255, 255, 255), box=(225, 30, 45))
T(TH + 490, "OYUN NE YAPTI?", 100, e.YELLOW)
lg = e._logo(); c.paste(lg, (40, 40), lg)
c.save(sys.argv[3], quality=93)
