# Kapak: python3 cover.py <b_frame.png (1920x1080, FOR SALE tabelası)> <a_frame.png (1920x1080, Belville menüsü)> <out.jpg>
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import engine as e
from PIL import Image, ImageDraw, ImageEnhance
W, H, TH = 1080, 1920, 1150
a = Image.open(sys.argv[1]).convert("RGB"); b = Image.open(sys.argv[2]).convert("RGB")
top = a.crop((230, 0, 1245, 1080)).resize((W, TH), Image.LANCZOS)
top = ImageEnhance.Color(top).enhance(1.25); top = ImageEnhance.Contrast(top).enhance(1.08)
BH = H - TH; bw = round(1080 * W / BH)
bot = b.crop((0, 0, min(1920, bw), 1080)).resize((W, BH), Image.LANCZOS)
bot = ImageEnhance.Brightness(bot).enhance(0.28)
c = Image.new("RGB", (W, H)); c.paste(top, (0, 0)); c.paste(bot, (0, TH))
d = ImageDraw.Draw(c); d.rectangle([0, TH - 10, W, TH + 12], fill=e.YELLOW)
def T(y, s, size, fill, box=None):
    f = e.font(e.FONT_BLACK, size); w = e.text_w(d, s, f)
    if w > W - 60: f = e.font(e.FONT_BLACK, int(size * (W - 60) / w)); w = e.text_w(d, s, f)
    if box: d.rounded_rectangle([(W - w) // 2 - 28, y - 10, (W + w) // 2 + 28, y + f.size + 22], 24, fill=box)
    d.text(((W - w) // 2, y), s, font=f, fill=fill, stroke_width=0 if box else 12, stroke_fill=(0, 0, 0))
CX, CY, R = 522, 372, 135
for k in range(12): d.ellipse([CX - R - k, CY - R - k, CX + R + k, CY + R + k], outline=(255, 40, 40))
d.line([(960, 120), (720, 300)], fill=(255, 40, 40), width=26)
d.polygon([(680, 330), (700, 245), (765, 312)], fill=(255, 40, 40))
T(TH + 90, "GTA 6'DA EV", 150, e.YELLOW)
T(TH + 280, "ALINIYOR!", 160, (255, 255, 255), box=(225, 30, 45))
T(TH + 520, "AMA BİR ŞARTI VAR...", 90, (255, 255, 255))
lg = e._logo(); c.paste(lg, (40, 40), lg)
c.save(sys.argv[3], quality=93)
