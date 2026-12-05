# -*- coding: utf-8 -*-
"""生成 SY02-88 封面 cover-zh.png（1754x2480，150dpi A4）。"""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1754, 2480
img = Image.new("RGB", (W, H), (14, 39, 64))
d = ImageDraw.Draw(img, "RGBA")

# 纵向渐变
top = (10, 30, 50); bot = (27, 67, 102)
for y in range(H):
    t = y / (H - 1)
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# 淡色线条装饰：同心椭圆 + 正弦曲线
deco = Image.new("RGBA", (W, H), (0, 0, 0, 0))
dd = ImageDraw.Draw(deco)
random.seed(88)
for cx, cy, r in [(430, 2050, 330), (430, 2050, 250), (430, 2050, 170),
                  (1450, 1800, 300), (1450, 1800, 220)]:
    for k in range(3):
        dd.ellipse([cx - r - 12 * k, cy - r - 12 * k, cx + r + 12 * k, cy + r + 12 * k],
                   outline=(255, 255, 255, 26), width=2)
for base in (700, 1600, 2300):
    pts = [(x, base + 60 * math.sin(x / 260.0 + base / 900.0)) for x in range(-50, W + 50, 8)]
    dd.line(pts, fill=(255, 255, 255, 22), width=2)
# 右侧罗盘状细线
cx, cy = 1500, 1150
for ang in range(0, 360, 30):
    x = cx + 260 * math.cos(math.radians(ang)); y = cy + 260 * math.sin(math.radians(ang))
    dd.line([(cx, cy), (x, y)], fill=(255, 255, 255, 18), width=1)
dd.ellipse([cx - 260, cy - 260, cx + 260, cy + 260], outline=(255, 255, 255, 20), width=2)
img = Image.alpha_composite(img.convert("RGBA"), deco).convert("RGB")
d = ImageDraw.Draw(img)

SERIF = "C:/Windows/Fonts/NotoSerifSC-VF.ttf"
HEI = "C:/Windows/Fonts/simhei.ttf"

def serif(size, bold=False):
    f = ImageFont.truetype(SERIF, size)
    if bold:
        try:
            f.set_variation_by_name("Bold")
        except Exception:
            pass
    return f

def center(text, y, font, fill, tracking=0):
    if tracking <= 0:
        w = d.textlength(text, font=font)
        d.text(((W - w) / 2, y), text, font=font, fill=fill)
        return
    widths = [d.textlength(ch, font=font) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = (W - total) / 2
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=font, fill=fill)
        x += w + tracking

GOLD = (198, 160, 86)
WHITE = (245, 248, 252)
GREY = (196, 210, 225)

# 顶部细饰线
d.line([(150, 250), (W - 150, 250)], fill=(*GOLD, 255), width=3)
center("IMS LECTURE NOTES \u00b7 数译", 285, serif(38, True), GREY, 2)

# 主标题
center("内窥之后", 640, serif(220, True), WHITE, 8)

# 副标题
center("迹公式、Beyond Endoscopy 与", 960, serif(76), GREY)
center("Braverman–Kazhdan 提案", 1060, serif(76), GREY)

# 作者
center("Julia Gordon   \u00b7   S. Ali Altug   \u00b7   Zhilin Luo", 1210, serif(52), (222, 232, 242))

# 金色分隔与版本说明
d.line([(300, 1400), (W - 300, 1400)], fill=(*GOLD, 255), width=3)
center("中 文 选 译 本", 1460, serif(86, True), WHITE, 14)
d.line([(300, 1620), (W - 300, 1620)], fill=(*GOLD, 255), width=3)

# 底部署名
center("选译自 On the Langlands Program: Endoscopy and Beyond", 2040, serif(44), GREY)
center("自守形式 \u00b7 迹公式 \u00b7 内窥之后", 2200, serif(46), GREY, 4)

# 底部小饰线
d.line([(150, 2280), (W - 150, 2280)], fill=(*GOLD, 200), width=2)

img.save("源码/cover-zh.png", dpi=(150, 150))
print("saved", img.size)
