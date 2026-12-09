"""Makes /img/christmas-special-og.jpg (1200x630 social/preview image for /christmas/ pages)."""
import os, random
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GF = "/usr/share/fonts/truetype/google-fonts/"
def F(b, s): return ImageFont.truetype(GF + ("Poppins-Bold.ttf" if b else "Poppins-Medium.ttf"), s)
W, H = 1200, 630
im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
for y in range(H):
    t = y / H; d.line((0, y, W, y), fill=(int(18 + 60 * t), int(58 - 10 * t), int(42 + 10 * t)))
r = random.Random(7)
for _ in range(70):
    x, y, s = r.randint(0, W), r.randint(0, H), r.randint(2, 6); d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 255, 255))
def tree(x, y, s):
    for k in range(3):
        w = s * (1 - k * 0.25); top = y - s * 0.55 * (k + 1)
        d.polygon([(x - w / 2, top + s * 0.6), (x + w / 2, top + s * 0.6), (x, top - s * 0.1)], fill=(31, 138, 76))
    d.rectangle((x - s * 0.08, y + s * 0.05, x + s * 0.08, y + s * 0.25), fill=(110, 60, 20))
    d.regular_polygon((x, y - s * 1.78, s * 0.1), 5, fill=(252, 196, 46))
tree(1030, 470, 230); tree(890, 520, 140)
d.rectangle((0, H - 70, W, H), fill=(244, 248, 255))
d.rounded_rectangle((60, 70, 470, 130), radius=30, fill=(252, 196, 46)); d.text((265, 100), "FREE • NO ADS", font=F(True, 34), fill=(58, 42, 0), anchor="mm")
d.text((60, 160), "Christmas Special", font=F(True, 92), fill=(255, 255, 255))
d.text((62, 285), "Games & audio stories", font=F(True, 58), fill=(255, 215, 94))
d.text((62, 360), "for kids ages 5–10", font=F(True, 58), fill=(255, 215, 94))
d.text((62, 455), "Read-along stories • Sleigh game • 12 Days of Science", font=F(False, 30), fill=(255, 255, 255))
d.text((60, H - 35), "BodhiCubs  •  Free learning for kids  •  bodhicubs.com/christmas", font=F(True, 30), fill=(23, 59, 96), anchor="lm")
im.save(os.path.join(ROOT, "img", "christmas-special-og.jpg"), quality=88)
print("ok")
