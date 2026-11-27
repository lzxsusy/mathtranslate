# -*- coding: utf-8 -*-
"""Crop key regions from source page images for CORR card verification."""
from PIL import Image
import os

BASE = r"C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-49_几何Satake讨论班讲义\工程文件\work\pages"
OUT = os.path.join(BASE, "corr")

jobs = [
    ("p003.png", (300, 160, 1120, 250), "c_p003_uniformizer.png", 4),
    ("p010.png", (520, 1270, 1000, 1360), "c_p010_x2.png", 5),
    ("p012.png", (210, 1430, 900, 1550), "c_p012_gr.png", 4),
    ("p015.png", (150, 900, 1150, 1300), "c_p015_ih.png", 3),
]

os.makedirs(OUT, exist_ok=True)
for src, box, name, scale in jobs:
    im = Image.open(os.path.join(BASE, src)).convert("RGB")
    w, h = im.size
    x0, y0, x1, y1 = box
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(w, x1), min(h, y1)
    crop = im.crop((x0, y0, x1, y1))
    crop = crop.resize((crop.width * scale, crop.height * scale), Image.LANCZOS)
    p = os.path.join(OUT, name)
    crop.save(p)
    print(name, src, crop.size)
