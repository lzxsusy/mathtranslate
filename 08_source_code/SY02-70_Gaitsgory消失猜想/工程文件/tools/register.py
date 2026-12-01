# -*- coding: utf-8 -*-
import json, io, os, shutil

BASE = r"C:\Users\admin\Desktop\数译发布\shuyi"
PROJ = os.path.join(BASE, "translations", "SY02-70")
PDF_SRC = os.path.join(PROJ, "源码", "main.pdf")
PDF_DST = os.path.join(PROJ, "成品", "SY02-70_Gaitsgory消失猜想_中文译注本.pdf")

os.makedirs(os.path.dirname(PDF_DST), exist_ok=True)
shutil.copyfile(PDF_SRC, PDF_DST)
print("成品 PDF:", PDF_DST, os.path.getsize(PDF_DST))

# ---- catalog.json ----
cj = os.path.join(BASE, "catalog.json")
data = json.load(io.open(cj, encoding="utf-8"))
data = [x for x in data if x.get("id") != "SY02-70"]
entry = {
    "id": "SY02-70",
    "theme": "02",
    "cn": "几何朗兰兹对应中的一个消失猜想",
    "orig": "On a vanishing conjecture appearing in the geometric Langlands correspondence",
    "author": "Dennis Gaitsgory",
    "pdf": PDF_DST,
    "proj": PROJ,
    "kind": "译本",
    "tier": "A",
    "note": "arXiv:math/0204081v2（60 页）英文研究论文全文中译；中译注本 70 页、译注 29 条、"
            "术语表 60 条、五件套资料卡齐备。翻译策略为保留原文宏与 \\ssec 结构使定理编号自动一致，"
            "公式全部回页图核对。",
    "ok": True,
    "pages": 70,
    "first_text": "几何朗兰兹对应中的一个消失猜想 导读写本 Dennis Gaitsgory 著 "
                  "底本：arXiv:math/0204081v2（2003 年 10 月 24 日，60 页）",
}
data.append(entry)
io.open(cj, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=1))
print("catalog.json 条目数:", len(data))

# ---- CATALOG.md ----
cm = os.path.join(BASE, "CATALOG.md")
s = io.open(cm, encoding="utf-8").read()

old_hdr = "# 全库索引（84 部 / 10,383 页）"
new_hdr = "# 全库索引（87 部 / 10,641 页）"
assert old_hdr in s, "header not found"
s = s.replace(old_hdr, new_hdr)

old_02 = "### 02 几何朗兰兹与电磁对偶（8 部 / 1005 页）"
new_02 = "### 02 几何朗兰兹与电磁对偶（9 部 / 1075 页）"
assert old_02 in s, "theme02 not found"
s = s.replace(old_02, new_02)

anchor = "| SY02-08 | 圈群的 Langlands 对应 | Langlands Correspondence for Loop Groups | 327 | C |\n"
row = ("| SY02-70 | 几何朗兰兹对应中的一个消失猜想 | On a vanishing conjecture appearing in the "
       "geometric Langlands correspondence | 70 | A |\n")
assert anchor in s, "SY02-08 row not found"
s = s.replace(anchor, anchor + row)

io.open(cm, "w", encoding="utf-8").write(s)
print("CATALOG.md 已更新")
