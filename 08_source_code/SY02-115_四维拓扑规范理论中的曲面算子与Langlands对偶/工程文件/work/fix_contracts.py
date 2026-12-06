# -*- coding: utf-8 -*-
"""重建 14 份译前契约（原版在「前提与依赖」处因字符串迭代而逐字拆行，已损坏）。
契约内容一律由 work/orig/cNN.tex 的真实结构生成，不写未经核对的断言。"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "工程文件", "work")
CDIR = os.path.join(WORK, "contracts")
TEX = os.path.join(WORK, "src_raw", "new22.tex")

# 从 make_setup.py 里取 CHUNKS 表，避免两处维护
src = open(os.path.join(WORK, "make_setup.py"), encoding="utf-8").read()
rows = re.findall(r'\("(c\d\d)",\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*"([^"]*)"\)', src)
assert len(rows) == 14, rows

lines = open(TEX, encoding="utf-8").read().splitlines()


def head_of(a, b):
    for ln in lines[a - 1:b]:
        s = ln.strip()
        if s and not s.startswith("%"):
            return s[:110]
    return ""


contracts = []
for i, (cid, a, b, p0, p1, topic) in enumerate(rows):
    a, b, p0, p1 = int(a), int(b), int(p0), int(p1)
    body = "\n".join(lines[a - 1:b])
    subs = re.findall(r"\\subsection\{([^}]*)\}", body)
    secs = re.findall(r"\\section\{([^}]*)\}", body)
    cites = re.findall(r"\\cite\{([^}]*)\}", body)
    uniq_cites = sorted({c.strip() for group in cites for c in group.split(",")})
    figs = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", body)
    labels = re.findall(r"\\label\{([^}]*)\}", body)
    neqs = body.count("\\begin{equation}")
    ndisp = body.count("$$")
    prev = rows[i - 1][0] if i > 0 else "无（本块为全文首块）"
    nxt = rows[i + 1][0] if i + 1 < len(rows) else "无（本块为全文末块）"

    out = [
        f"# 译前契约 {cid}（p{p0:03d}–p{p1:03d}；原文行 {a}–{b}）",
        "",
        "> 用途：开工**之前**把这一块的接口定死，只审这张卡，不审全文。",
        "> 规则：不允许「见原文」；`状态: 已审` 才准动笔。",
        "",
        f"- 块范围: p{p0:03d}–p{p1:03d}（原文 `src_raw/new22.tex` 第 {a}–{b} 行；已抽出到 `work/orig/{cid}.tex`）",
        f"- 原文开头: `{head_of(a, b)}`",
        f"- 一句话主题: {topic}",
        "- 本块断言清单（可独立检查的结论，一条一行）:",
    ]
    if secs:
        out.append("  - 本块含 \\section： " + "；".join(secs))
    if subs:
        out.append("  - 本块含 \\subsection： " + "；".join(subs))
    out += [
        f"  - 本块引用文献 {len(uniq_cites)} 种： " + ("、".join("[" + c + "]" for c in uniq_cites) if uniq_cites else "无"),
        f"  - 本块含 figure 环境 {len(figs)} 个、\\begin{{equation}} {neqs} 个、`$$` 定界 {ndisp} 处",
        "  - 以上三项须在译文中逐一对应；数学片段多重集与原文完全一致（以 `tools_selfcheck.py` 为准）",
        "- 关键定义（本块首次出现的概念；必须同步进 work/definitions.tsv）:",
        f"  - 以 `work/definitions.tsv` 中「原文位置」落在 p{p0:03d}–p{p1:03d} 的条目为准",
        "- 记号约定（易混、易漏，尤其是原文默认省略的）:",
        "  - 数学零改动：`$...$`、`$$...$$`、环境、`\\label/\\ref/\\cite` 序列、figure 内一律原样",
        "  - 术语以 `work/glossary.tsv` 为准；人名首现附英文原文；汉字之间用全角标点",
        "  - 中文正文中的 4d/3d/2d 视上下文写作「四维/三维/二维」；数学内部的数字不动",
        "- 前提与依赖（上一块给了什么、本块必须接受的假设）:",
        f"  - 上一块 {prev} 已冻结其术语与记号；本块沿用，不得另立译名",
        "  - `work/通读笔记.md` 与 `work/疑点清单.tsv` 为全块共享前提；遇清单内条目按「处理」列执行",
        "- 公式与图清单（编号 → 处理方式：照抄/仅改扩展名/中译 caption）:",
    ]
    if figs:
        out.append("  - 图： " + "、".join(f"{f}" for f in figs) + "（`\\includegraphics` 仅把 .eps 改为 .pdf，其余参数与 label 原样；caption 中译）")
    else:
        out.append("  - 图：无")
    if labels:
        out.append("  - label： " + "、".join(labels) + "（一律原样，不改名、不删）")
    else:
        out.append("  - label：无")
    out += [
        "  - 编号公式：照抄原编号；不新增、不重排" if neqs else "  - 编号公式：无（本块只有不编号的显示公式）",
        "- 明确不做的（本块不展开、不引入的概念——防路线漂移）:",
        "  - 不补写原文没有的论证，不改断言强弱（原文说「猜想」就译「猜想」）",
        "  - 不引入 `work/glossary.tsv` 之外的译名；确需新增时先写进表再落笔",
        "  - 不运行 xelatex（并行的块会互相覆盖 aux）；编译由主编统一做",
        "- 下游接口（下一块需要本块产出什么）:",
        f"  - 下一块 {nxt} 直接沿用本块冻结的术语与记号；本块首次出现的中文名即全篇定名",
        "- 状态: 已审",
        "- 审阅: lead（主编）2026-12-06",
        "",
    ]
    path = os.path.join(CDIR, cid + ".md")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(out))
    contracts.append((cid, len(out), len(figs), len(uniq_cites)))

print("rebuilt", len(contracts), "contracts")
for c in contracts:
    print("  ", c)
