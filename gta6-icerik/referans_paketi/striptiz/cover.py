# Kapak: python3 cover.py <w_frame.png (640x360)> <n_frame.png (1280x720)> <out.jpg>
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import engine as e
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
W, H, TH = 1080, 1920, 1150
a = Image.open(sys.argv[1]).convert("RGB"); b = Image.open(sys.argv[2]).convert("RGB")
top = a.crop((50, 0, 332, 300)).resize((W, TH), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 120, 2))
top = ImageEnhance.Color(top).enhance(1.2); top = ImageEnhance.Brightness(top).enhance(1.1)
BH = H - TH; bw = round(630 * W / BH)
bot = b.crop(((1280 - bw) // 2, 46, (1280 + bw) // 2, 676)).resize((W, BH), Image.LANCZOS)
bot = ImageEnhance.Brightness(bot).enhance(0.6)
c = Image.new("RGB", (W, H)); c.paste(top, (0, 0)); c.paste(bot, (0, TH))
d = ImageDraw.Draw(c); d.rectangle([0, TH - 10, W, TH + 12], fill=e.YELLOW)
def T(y, s, size, fill, box=None):
    f = e.font(e.FONT_BLACK, size); w = e.text_w(d, s, f)
    if w > W - 60: f = e.font(e.FONT_BLACK, int(size * (W - 60) / w)); w = e.text_w(d, s, f)
    if box: d.rounded_rectangle([(W - w) // 2 - 28, y - 10, (W + w) // 2 + 28, y + f.size + 22], 24, fill=box)
    d.text(((W - w) // 2, y), s, font=f, fill=fill, stroke_width=0 if box else 12, stroke_fill=(0, 0, 0))
CX, CY, R = 536, 400, 190
for k in range(12): d.ellipse([CX - R - k, CY - R - k, CX + R + k, CY + R + k], outline=(255, 40, 40))
d.line([(980, 120), (770, 300)], fill=(255, 40, 40), width=26)
d.polygon([(735, 335), (750, 250), (815, 315)], fill=(255, 40, 40))
T(TH + 90, "JASON", 160, (255, 255, 255))
T(TH + 280, "STRİPTİZCİ OLDU", 150, (255, 255, 255), box=(225, 30, 45))
T(TH + 470, "BU TAMAMEN", 100, e.YELLOW)
T(TH + 600, "SENİN SEÇİMİN!", 100, e.YELLOW)
lg = e._logo(); c.paste(lg, (40, 40), lg)
c.save(sys.argv[3], quality=93)
