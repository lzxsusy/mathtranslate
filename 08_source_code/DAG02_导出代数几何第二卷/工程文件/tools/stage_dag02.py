# -*- coding: utf-8 -*-
"""用 SY02-51 的打包结果改成 DAG02（与已在仓的 DAG01 同构），并生成 nLab 卡目录。"""
import csv, io, json, os, shutil, sys, glob

REPO = r"C:/Users/admin/Desktop/数译发布/gitee_shuyi"
SRC = r"C:/Users/admin/Downloads/DAG-数译"
DUP = os.path.join(REPO, "08_source_code", "SY02-51_导出代数几何两卷（Gaitsgory–Rozenblyum）")
DST = os.path.join(REPO, "08_source_code", "DAG02_导出代数几何第二卷")

# 1) 去掉 SY02-51 目录与登记行
if os.path.isdir(DUP):
    shutil.rmtree(DUP)
reg = os.path.join(REPO, "RELEASE_REGISTER.csv")
rows = list(csv.reader(io.open(reg, encoding="utf-8-sig")))
head, body = rows[0], [r for r in rows[1:] if r and r[0] not in ("SY02-51", "DAG02")]
io.open(reg, "w", encoding="utf-8-sig", newline="").write("")
with io.open(reg, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(head); w.writerows(body)

# 2) 目录
for sub in ("工程文件/reports", "工程文件/tools", "源码/src", "成品", "资料卡"):
    os.makedirs(os.path.join(DST, sub), exist_ok=True)

def cp(a, b):
    os.makedirs(os.path.dirname(b), exist_ok=True); shutil.copy2(a, b)

for f in ("BRIEF.md", "TERMINOLOGY.md", "PROGRESS.md"):
    cp(os.path.join(SRC, f), os.path.join(DST, "工程文件", f))

pats = ["AGENT_BRIEF_VOL2.md", "plan-vol2.md", "errata-vol2.tsv", "errata-c0*.tsv",
        "errata-back.tsv", "errata-lead.tsv", "errata-summary.md", "check-all-vol2.txt",
        "progress-c0*.tsv", "progress-vol2*.tsv", "vol2-*.md", "term-proposals-*.md",
        "term-vol2-appendix.md", "back-report.md", "back-progress.tsv"]
seen = set()
for p in pats:
    for f in glob.glob(os.path.join(SRC, "reports", p)):
        if os.path.basename(f) in seen: continue
        seen.add(os.path.basename(f))
        cp(f, os.path.join(DST, "工程文件", "reports", os.path.basename(f)))
print("reports", len(seen))

n = 0
for f in glob.glob(os.path.join(SRC, "tools", "*.py")):
    cp(f, os.path.join(DST, "工程文件", "tools", os.path.basename(f))); n += 1
print("tools", n)

# 源码
cp(os.path.join(SRC, "main-vol2.tex"), os.path.join(DST, "源码", "main-vol2.tex"))
n = 0
for root, _, files in os.walk(os.path.join(SRC, "src", "vol2")):
    for f in files:
        if f.endswith(".tex"):
            rel = os.path.relpath(os.path.join(root, f), SRC)
            cp(os.path.join(root, f), os.path.join(DST, "源码", rel)); n += 1
print("tex", n)

# 成品
cp(os.path.join(SRC, "build", "vol2.pdf"), os.path.join(DST, "成品", "vol2.pdf"))

# 3) nLab 卡（vol2 使用的）
cards_src = r"C:/Users/admin/Downloads/无穷范畴参考资料/cards"
dst_cards = os.path.join(REPO, "07_refs_nlab", "cards-dag-vol2")
os.makedirs(os.path.join(dst_cards, "cards"), exist_ok=True)
idx = [("file", "slug", "title_zh", "used_in")]
man = [("slug", "title_zh", "used_in", "status")]
cnt = 0
for f in sorted(glob.glob(os.path.join(cards_src, "*.json"))):
    d = json.load(io.open(f, encoding="utf-8"))
    u = d.get("used_in", "")
    us = u if isinstance(u, str) else "; ".join(u)
    if "vol2" not in us and "第二卷" not in us:
        continue
    name = os.path.basename(f)
    cp(f, os.path.join(dst_cards, "cards", name)); cnt += 1
    idx.append(("cards/" + name, d.get("nlab_slug") or d.get("slug") or name[:-5],
                d.get("title_zh", ""), us))
    man.append((d.get("nlab_slug") or d.get("slug") or name[:-5], d.get("title_zh", ""),
                us, d.get("status", "reviewed")))
print("cards", cnt)

def tsv(path, rows):
    with io.open(path, "w", encoding="utf-8", newline="") as fh:
        for r in rows:
            fh.write("\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in r) + "\n")

tsv(os.path.join(dst_cards, "INDEX.tsv"), idx)
tsv(os.path.join(dst_cards, "MANIFEST.tsv"), man)
io.open(os.path.join(dst_cards, "README.md"), "w", encoding="utf-8").write(
"""# DAG 第二卷 nLab 资料卡

《导出代数几何》第二卷翻译/校对期间查证 nLab 条目所留的资料卡（%d 张）。
源库：本机 `无穷范畴参考资料/cards/`；每张卡含定义、关键点、原文摘录、
References（英文原样）、对应冻结术语与使用位置。

- `cards/*.json`：资料卡（schema 见源库 tools/nlab_card.py）
- `MANIFEST.tsv`：slug / 中文标题 / 使用位置 / 状态
- `INDEX.tsv`：文件路径索引

校验：在源库运行 `python tools/nlab_card.py check --strict`（本卷收卷时 0 error / 0 todo）。
""" % cnt)
print("done")
