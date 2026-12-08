# -*- coding: utf-8 -*-
"""把 pNN.txt 拼成各节的英文工作稿 工程文件/work/src/sNN.tex（供译者对照与 check_terms 使用）。"""
import io, os, re

PROJ = r"C:/Users/admin/Desktop/数译发布/wt_sy0258/08_source_code/SY02-58_几何Langlands笔记Ran空间上的范畴"
PDF = os.path.join(PROJ, "工程文件", "work", "src", "pdfpage")
OUT = os.path.join(PROJ, "工程文件", "work", "src")

SPEC = {
    1: ((1, 5), None, "2. A Ran version"),
    2: ((5, 10), "2. A Ran version", "3. Ran versions of the Whittaker"),
    3: ((10, 11), "3. Ran versions of the Whittaker", "4. Ran versions of the reduced"),
    4: ((11, 15), "4. Ran versions of the reduced", "5. Monoidal structures over the Ran"),
    5: ((15, 18), "5. Monoidal structures over the Ran", "6. Reduced vs. non-reduced"),
    6: ((18, 19), "6. Reduced vs. non-reduced", None),
}

LIG = {"\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi", "\ufb04": "ffl"}


def clean(t):
    for k, v in LIG.items():
        t = t.replace(k, v)
    t = t.replace("\u00a0", " ")
    out = []
    for line in t.splitlines():
        s = line.strip()
        if re.fullmatch(r"\d{1,3}", s):
            continue
        if s in ("DENNIS GAITSGORY", "CATEGORIES OVER THE RAN SPACE"):
            continue
        out.append(re.sub(r"[ \t]{2,}", " ", s))
    return "\n".join(out).strip()


def build(nn):
    (a, b), start, end = SPEC[nn]
    pages = []
    for pg in range(a, b + 1):
        pages.append(io.open(os.path.join(PDF, "p%02d.txt" % pg), encoding="utf-8").read())
    blocks = []
    for pg, raw in zip(range(a, b + 1), pages):
        blocks.append((pg, clean(raw)))
    if start:
        # 删掉第一节内属于上一节的部分
        i = blocks[0][1].find(start)
        if i < 0:
            raise SystemExit("s%02d 首页找不到起始标记 %r" % (nn, start))
        blocks[0] = (blocks[0][0], blocks[0][1][i:])
    if end:
        j = blocks[-1][1].find(end)
        if j < 0:
            raise SystemExit("s%02d 末页找不到结束标记 %r" % (nn, end))
        blocks[-1] = (blocks[-1][0], blocks[-1][1][:j])
    body = []
    for pg, t in blocks:
        body.append("%% ======== 底本第 %d 页 ========\n%s" % (pg, t))
    txt = "\n\n".join(body) + "\n"
    io.open(os.path.join(OUT, "s%02d.tex" % nn), "w", encoding="utf-8", newline="\n").write(txt)
    return len(txt)


if __name__ == "__main__":
    for nn in SPEC:
        print("s%02d %d chars" % (nn, build(nn)))
