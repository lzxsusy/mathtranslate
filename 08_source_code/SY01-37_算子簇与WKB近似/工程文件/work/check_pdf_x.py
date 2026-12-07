# -*- coding: utf-8 -*-
import io
import fitz

doc = fitz.open(r"C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\_ch06a_test.pdf")
out = io.open(r"C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\工程文件\work\pdf_lines.txt", "w", encoding="utf-8")
for pno in range(doc.page_count):
    page = doc[pno]
    d = page.get_text("dict")
    out.write(u"=== page %d\n" % (pno + 1))
    for b in d["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            txt = "".join(s["text"] for s in l["spans"]).strip()
            if not txt:
                continue
            out.write(u"x0=%6.1f  %s\n" % (l["bbox"][0], txt[:40]))
out.close()
print("done")
