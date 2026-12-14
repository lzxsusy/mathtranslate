# -*- coding: utf-8 -*-
"""从 结构图.tsv + 译稿 chunks 生成 资料卡/02-命题.tsv 与 资料卡/03-条款索引.md。
中文陈述从 chunks 的对应 \\label 环境里取（若译稿已有该块）；找不到时保留英文摘要并标记。
用法: python tools/make_5sets.py
"""
import os, re, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WRK = os.path.join(ROOT, "工程文件", "work")
OUT = os.path.join(ROOT, "资料卡")
CH = os.path.join(ROOT, "源码", "chunks")

rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(WRK, "结构图.tsv"), encoding="utf-8")]
body = rows[1:]

# 译稿里的 label -> 中文陈述
zh = {}
for fn in sorted(os.listdir(CH)):
    if not re.match(r"c\d+\.tex$", fn):
        continue
    lines = open(os.path.join(CH, fn), encoding="utf-8", errors="replace").read().split("\n")
    for i, ln in enumerate(lines):
        m = re.search(r"\\label\{([^}]+)\}", ln)
        if not m:
            continue
        lab = m.group(1)
        if lab in zh:
            continue
        win = "\n".join(lines[i:i + 14])
        win = re.sub(r"\\begin\{[^}]+\}(\[[^\]]*\])?", "", win)
        win = re.sub(r"\\end\{[^}]+\}", "", win)
        win = re.sub(r"\\label\{[^}]+\}", "", win)
        win = re.sub(r"\$[^$]*\$", "⟨式⟩", win)
        win = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", "", win)
        win = re.sub(r"[{}\\:]", "", win)
        win = re.sub(r"\s+", " ", win).strip()
        if win:
            zh[lab] = win[:140]

# aux: label -> 编号；反转为 编号 -> label
aux = os.path.join(ROOT, "源码", "main.aux")
num2lab = {}
if os.path.exists(aux):
    for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([0-9.]+)\}", open(aux, encoding="utf-8", errors="replace").read()):
        num2lab.setdefault(m.group(2), m.group(1))

def clean(s):
    return re.sub(r"\s+", " ", s).strip().replace("|", "/")

types = {"定理", "命题", "引理", "推论", "定义", "构造", "猜想", "断言", "问题", "警告"}
props = [r for r in body if r[1] in types]

with open(os.path.join(OUT, "02-命题.tsv"), "w", encoding="utf-8", newline="\n") as f:
    f.write("编号\t类型\t底本页\t陈述要点（中文）\t证明状态\tlabel\n")
    for r in props:
        lab = r[2]
        lab = num2lab.get(lab, lab)
        txt = zh.get(lab) or ("（英文摘要）" + clean(r[5])[:110])
        st = "引用/略" if r[1] == "定义" else "见原文"
        f.write("\t".join([r[0], r[1], r[3] or "?", txt[:140], st, lab]) + "\n")

by_sec = collections.OrderedDict()
for r in body:
    by_sec.setdefault(r[6] or "（未归节）", []).append(r)

with open(os.path.join(OUT, "03-条款索引.md"), "w", encoding="utf-8") as f:
    f.write("# 03 条款索引 · SY02-180\n\n")
    f.write("> 由 `tools/make_5sets.py` 从 `工程文件/work/结构图.tsv`（底本 PDF 文本层）与译稿 chunks 生成；页码为底本印刷页。\n")
    f.write("> 用途：逐条核对译文是否漏译/错编号；施工手交接时对照。\n\n")
    f.write("共 %d 条，其中编号定理类 %d 条。\n\n" % (len(body), len(props)))
    for sec, rs in by_sec.items():
        f.write("## %s\n\n| 编号 | 类型 | 页 | 要点 |\n|---|---|---:|---|\n" % sec)
        for r in rs:
            lab = num2lab.get(r[2], r[2])
            txt = zh.get(lab) or clean(r[5])[:80]
            f.write("| %s | %s | %s | %s |\n" % (r[0] or "—", r[1], r[3] or "—", txt[:90]))
        f.write("\n")

print("props:", len(props), "zh-covered:", sum(1 for r in props if r[2] in zh), "sections:", len(by_sec))
