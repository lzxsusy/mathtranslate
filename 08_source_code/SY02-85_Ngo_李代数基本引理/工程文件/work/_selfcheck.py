# -*- coding: utf-8 -*-
import io, os, re, glob
from collections import Counter

base = os.getcwd()
proj = os.path.abspath(os.path.join(base, ".."))
ok = True

def chk(cond, msg):
    global ok
    print(("PASS  " if cond else "FAIL  ") + msg)
    if not cond:
        ok = False

for name in ("BRIEF.md", "STYLE_GUIDE.md"):
    p = os.path.join(proj, name)
    chk(os.path.isfile(p) and os.path.getsize(p) > 5000, "%s 存在且 >5KB" % name)

contracts = sorted(glob.glob(os.path.join(base, "contracts", "ch*.md")))
chk(len(contracts) == 17, "contracts 数量 = 17（实际 %d）" % len(contracts))
need = ["## 1. 范围", "## 2. 对应节", "## 3. 必须译出的定义", "## 4. 术语", "## 5. 已知陷阱", "## 6. 交付检查清单", "## 7. 状态"]
bad = []
for i, p in enumerate(contracts, 1):
    t = io.open(p, encoding="utf-8").read()
    if any(s not in t for s in need) or ("p%d" % (12 * (i - 1) + 1)) not in t:
        bad.append(os.path.basename(p))
chk(not bad, "17 份契约七节齐全且起始页正确%s" % ("" if not bad else "（异常：%s）" % bad))

gl = io.open(os.path.join(base, "glossary.tsv"), encoding="utf-8").read().splitlines()
chk(gl[0].split("\t") == ["french", "english", "chinese", "status", "first_page", "note"], "glossary 表头正确")
rows = [l.split("\t") for l in gl[1:]]
chk(150 <= len(rows) <= 250, "glossary 数据行在 150–250（实际 %d）" % len(rows))
chk(all(len(r) == 6 for r in rows), "glossary 每行 6 列")
chk(all(r[3] in "AIBD" for r in rows), "status 只用 A/I/B/D")
chk(all(r[4].isdigit() for r in rows), "first_page 全为数字")
print("      status 分布:", dict(Counter(r[3] for r in rows)))
dup = [k for k, v in Counter(r[0].lower() for r in rows).items() if v > 1]
chk(not dup, "无重复 french 条目")

dq = io.open(os.path.join(base, "疑点清单.tsv"), encoding="utf-8").read().splitlines()
chk(dq[0].split("\t") == ["page_fr", "page_pdf", "原文", "疑点类型", "已查来源", "处理建议", "状态"], "疑点表头正确")
qrows = [l.split("\t") for l in dq[1:]]
chk(40 <= len(qrows) <= 70, "疑点条数在 40–70（实际 %d）" % len(qrows))
chk(all(len(r) == 7 for r in qrows), "疑点每行 7 列")
chk(all(r[6] in ("已解", "待核") for r in qrows), "状态只用 已解/待核")
n_open = sum(1 for r in qrows if r[6] not in ("已解", "待核"))
chk(n_open == 0, "未解决 = 0")
chk(all("核验路径" in r[5] for r in qrows if r[6] == "待核"), "每条待核都有核验路径")
print("      已解 %d / 待核 %d" % (sum(1 for r in qrows if r[6] == "已解"), sum(1 for r in qrows if r[6] == "待核")))
print("      疑点类型:", dict(Counter(r[3] for r in qrows)))

td = io.open(os.path.join(base, "通读笔记.md"), encoding="utf-8").read()
counts, cur = {}, None
for ln in td.split("\n"):
    m = re.match(r"\*\*§([\d.]+)", ln)
    if m:
        cur = m.group(1)
        counts[cur] = 0
    elif ln.startswith("- 卡点：") and cur:
        counts[cur] += 1
chk(len(counts) == 71, "通读笔记 71 个编号小节（实际 %d）" % len(counts))
chk(all(3 <= v <= 8 for v in counts.values()), "每节卡点 3–8 条（min %d, max %d）" % (min(counts.values()), max(counts.values())))
chk(sum(counts.values()) >= 200, "卡点总数 >= 200（实际 %d）" % sum(counts.values()))
chk("形式化" in td and "暂时不能形式化" in td, "含形式化可行性分级")

chk(len(glob.glob(os.path.join(base, "pages", "p*.txt"))) == 197, "pages 197 页")
chk(os.path.getsize(os.path.join(base, "fulltext.txt")) > 500000, "fulltext.txt > 500KB")
print()
print("ALL OK" if ok else "SOME CHECKS FAILED")
