# -*- coding: utf-8 -*-
"""B1 final pass: add ~250 CJK."""
import re, pathlib

W = pathlib.Path(r"C:\Users\admin\Desktop\数译发布\gitee_shuyi\datasets\encyclopedia\pages\work\survey-v2")
p = W / "s0-guide.md"
t = p.read_text(encoding="utf-8")

BLOCK = """### 0.4.2 读后自检：五个问题

读完本文，你应该能不看原文回答下面五个问题；答不上来的那个，就是该回去重读的节。

1. 主定理两端分别是什么范畴，右端为什么要加「幂零」？
2. 定理 2.11 允许哪些底域与系数域？数域为什么不行？
3. 五部曲的哪一步负责「Galois → 自守」方向，哪一步负责反方向？
4. KW06 的物理推导与 2024 年五部曲各自证明了什么、没有证明什么？
5. §5.1 的状态盘上，还有哪三格是空白？

"""

anchor = "### 0.5 记号、引用与页码约定\n"
assert anchor in t
t = t.replace(anchor, BLOCK + anchor, 1)
p.write_text(t, encoding="utf-8")
print("CJK:", len(re.findall(r"[\u4e00-\u9fff]", t)), "chars:", len(t))
