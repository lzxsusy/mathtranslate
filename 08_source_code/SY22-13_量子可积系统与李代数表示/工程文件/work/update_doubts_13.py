# -*- coding: utf-8 -*-
"""Lead 专用：补登 y20 并把 y19 的底本页订正为 p7（不排序、不改其他行）。"""
import io

P = r"D:\数译发布\gitee_shuyi\08_source_code\SY22-13_量子可积系统与李代数表示\工程文件\work\疑点清单.tsv"
rows = [ln.rstrip("\r\n") for ln in io.open(P, encoding="utf-8") if ln.strip()]
out = []
has20 = False
for ln in rows:
    c = ln.split("\t")
    # y13–y18 初稿首列误把编号与位置合并；补回独立「位置」列，保持 11 列。
    if len(c) == 10 and c[0].split(" ", 1)[0] in {"y13", "y14", "y15", "y16", "y17", "y18"}:
        cid, loc = c[0].split(" ", 1)
        c = [cid, loc] + c[1:]
        ln = "\t".join(c)
    if c[0] == "y19":
        c[1] = "p7 式(2.7) 后"
        ln = "\t".join(c)
    if c[0] == "y20":
        has20 = True
    out.append(ln)
if not has20:
    out.append("\t".join([
        "y20", "p2–3 §1 V_mu 定义", "V_mu 定义中 (\\prod_{j=1}^m\\xi_j)^{\\mu}",
        "笔误", "上限 m 疑应为 N：p 有 N-1 个变量，后续按 gl_N 表示处理",
        "逐行对读 ch02_src.tex:40–48、原稿 9311132.tex:163 与 PDF p2–3",
        "原稿确作小写 m；照源保留，不擅改为 N", "I｜原书 p2–3；ch02_src.tex 行 43；原稿行 163",
        "已解", "原稿笔误（疑似）", "照源保留；S3 勘误登记 E09"
    ]))
io.open(P, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("rows", len(out) - 1)
