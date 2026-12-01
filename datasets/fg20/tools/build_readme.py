# -*- coding: utf-8 -*-
"""从 index.jsonl 生成 datasets/fg20/README.md（卡片清单 + 统计）。

用法：python datasets/fg20/tools/build_readme.py
"""
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SET_DIR = os.path.dirname(HERE)
INDEX = os.path.join(SET_DIR, "index.jsonl")
OUT = os.path.join(SET_DIR, "README.md")

TRACK = {
    "A": "A · 框架与接合顶点代数（§1–§2）",
    "B": "B · 量子对偶与函数（§3–§4）",
    "C": "C · 核与构造（§5–§6）",
    "D": "D · 具体理论：U(1)/SU(2)/一般群（§7–§9）",
    "E": "E · 其他对偶核与展望（§10–§11）",
}
TYPE_ZH = {
    "concept": "概念",
    "conjecture": "猜想",
    "derivation": "推导",
    "example": "例子",
    "correction": "勘误",
    "remark": "注记",
}
HEAD = """# 边界条件、D-模与共形块的量子 Langlands 对偶

**底本**：Edward Frenkel & Davide Gaiotto,
*Quantum Langlands dualities of boundary conditions, D-modules, and conformal blocks*,
arXiv:1805.00203v2（2020-04-02，87 页）；刊 *Communications in Number Theory and Physics* **14** (2020) 199–313。

**中译注本**：[`08_source_code/SY02-67_…（Frenkel–Gaiotto）`](../../08_source_code/SY02-67_%E8%BE%B9%E7%95%8C%E6%9D%A1%E4%BB%B6%E3%80%81D-%E6%A8%A1%E4%B8%8E%E5%85%B1%E5%BD%A2%E5%9D%97%E7%9A%84%E9%87%8F%E5%AD%90%20Langlands%20%E5%AF%B9%E5%81%B6%EF%BC%88Frenkel%E2%80%93Gaiotto%EF%BC%89/deliverable/)（86 页；27 块逐块对齐，48 条译注）。

本集 {n} 张卡，全部 `dev` + `rewritten`：每张都对过 arXiv 原文页（`pages` 为**原文印刷页**），引文逐字取自底本文本层；尚未走双盲复核，故不标 `reviewed`/`published`。

## 目录

| 文件 | 用途 |
|---|---|
| `README.md` | 本文件：卡片清单与统计 |
| `META.json` | 底本元数据 |
| `SCHEMA.md` | 本集局部 schema 约定 |
| `cards/` | 卡片 JSON（按 type 分目录） |
| `index.jsonl` | 检索索引（id/type/title/track/summary/question/related/pages/status/path） |
| `terms.tsv` | 术语对照：英文 / 中文 / 原文首见页 / 备注（{nterm} 条） |
| `tools/build_index.py` | 重建 `index.jsonl` |
| `tools/build_readme.py` | 重建本 README 的清单部分 |

## 覆盖范围

{cover}

## 卡片清单

{cards}

## 与邻近数据集的关系

- [`frenkel09`](../frenkel09/)：Frenkel 的 Bourbaki 报告（Séminaire Bourbaki 1010），讲规范场论与 Langlands 对偶的宏观图景；本集是它的「量子化 + 顶点代数」细部。
- [`qlc`](../qlc/)：Gaitsgory《Quantum Langlands Correspondence》笔记（量子 Langlands 对应的函子形式）；本集的猜想 4.1 与 qGL 函子群胚把它与本文框架对上。
- [`ggl*`](../) 系列：GGL 未刊文汉化；其中 ggl16（Frenkel–Witten）、ggl28（Beilinson–Drinfeld）与本集 §5 的核顶点代数、§7–§9 的 U(1)/SU(2) 分析相邻。
"""

COVER = """- **框架**：4 维拓扑扭超对称规范场论 → 3 维边界条件 → 2 维接合（junction）→ 接合处顶点代数；共形块与紧化函子（§1–§2）。
- **对偶**：量子 Langlands 对偶把 `Bun_G` 上的扭 D-模与 `Bun_{^L G}` 上的膜、共形块对起来；对偶群胚 `G^G_κ`（§3–§4）。
- **构造**：一族核顶点代数 `Y_κ(G)`、`N_{p,q}`/`D_{p,q}` 边界条件、从接合到扭 D-模的局部化函子（§5–§6）。
- **例子**：U(1)（SQED，§7）、SU(2)（整体形式、自旋修正，§8）、一般单群（§9）。
- **展望**：其他对偶核、临界/有理水平、自旋细化、存在性判据（§10–§11）。
"""


def main() -> int:
    rows = [json.loads(l) for l in io.open(INDEX, encoding="utf-8") if l.strip()]
    counts = {}
    for r in rows:
        counts[r["type"]] = counts.get(r["type"], 0) + 1
    stat = "、".join("%s %d" % (TYPE_ZH.get(k, k), v) for k, v in sorted(counts.items()))
    nterm = 0
    p = os.path.join(SET_DIR, "terms.tsv")
    if os.path.isfile(p):
        nterm = sum(1 for _ in io.open(p, encoding="utf-8")) - 1

    by_track = {}
    for r in rows:
        by_track.setdefault(r["track"], []).append(r)

    blocks = []
    for t in sorted(by_track):
        blocks.append("### %s\n" % TRACK.get(t, t))
        blocks.append("| id | 标题 | 类型 | 原文页 |")
        blocks.append("|---|---|---|---|")
        for r in by_track[t]:
            pages = "、".join("p%d" % p for p in r["pages"]) or "—"
            blocks.append("| `%s` | %s | %s | %s |" % (r["id"], r["title"], TYPE_ZH.get(r["type"], r["type"]), pages))
        blocks.append("")

    body = HEAD.format(n=len(rows), nterm=nterm, cover=COVER, cards="\n".join(blocks))
    title = "# 边界条件、D-模与共形块的量子 Langlands 对偶\n\n**卡片**：%d 张（%s）\n\n" % (len(rows), stat)
    text = body.replace("# 边界条件、D-模与共形块的量子 Langlands 对偶\n\n", title, 1)
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("README.md: %d 张（%s），术语 %d 条" % (len(rows), stat, nterm))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
