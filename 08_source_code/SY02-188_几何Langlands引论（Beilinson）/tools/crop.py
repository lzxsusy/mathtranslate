# -*- coding: utf-8 -*-
"""裁切扫描页局部（便于辨认手写标题/公式）。用法: python crop.py 页面号 fx0 fy0 fx1 fy1 [放大倍数]"""
import sys
from PIL import Image

n = int(sys.argv[1])
x0, y0, x1, y1 = map(float, sys.argv[2:6])
scale = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
src = r"D:/C-Offload/Users/admin/Downloads/_audit/mathtranslate/08_source_code/SY02-188_几何Langlands引论（Beilinson）/工程文件/work/png/pg-%03d.png" % (n - 1)
im = Image.open(src).convert("L")
W, H = im.size
box = (int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H))
c = im.crop(box)
if scale != 1.0:
    c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS)
out = r"D:/C-Offload/Users/admin/Downloads/_audit/mathtranslate/08_source_code/SY02-188_几何Langlands引论（Beilinson）/工程文件/work/crop.png"
c.save(out)
print(out, c.size)
