#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""从 PROGRESS.md 生成第一卷施工计划 reports/plan-vol1.md。"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROGRESS = ROOT / "PROGRESS.md"
OUT = ROOT / "reports" / "plan-vol1.md"

TITLES = {
    1: "一些高等代数",
    2: "导出代数几何基础",
    3: "预栈上的拟凝聚层",
    4: "概形上的 Ind-凝聚层",
    5: "Ind-凝聚层作为对应范畴上的函子",
    6: "QCoh 与 IndCoh 的相互作用",
    7: "对应 (∞,2)-范畴",
    8: "对应范畴的延拓定理",
    9: "对应范畴上的（对称）幺半结构",
    10: "2-范畴基础",
    11: "(∞,2)-范畴的直化与 Yoneda",
    12: "(∞,2)-范畴中的伴随",
}


def sec_file(ch: int, sec: str) -> str:
    if sec == "INTRO":
        return f"src/vol1/ch{ch:02d}/sec-{ch:02d}-intro.tex"
    if sec in ("A", "B"):
        return f"src/vol1/ch{ch:02d}/sec-{ch:02d}-{sec}.tex"
    return f"src/vol1/ch{ch:02d}/sec-{ch:02d}-{sec[1:]}.tex"


def parse_units() -> dict[int, list[dict]]:
    text = PROGRESS.read_text(encoding="utf-8")
    units: dict[int, list[dict]] = {}
    for line in text.splitlines():
        m = re.match(r"\|\s*V1-C(\d+)-(INTRO|S\d+|A|B)\s*\|(.*)$", line)
        if not m:
            continue
        ch = int(m.group(1))
        sec = m.group(2)
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        # 单元 章 节 标题 PDF页 页数 状态 备注
        title = cols[3] if len(cols) > 3 else ""
        pages = cols[4] if len(cols) > 4 else ""
        units.setdefault(ch, []).append(
            {"unit": cols[0], "ch": ch, "sec": sec, "title": title, "pages": pages}
        )
    return units


def page_span(units: list[dict]) -> str:
    starts = [int(u["pages"].split("–")[0]) for u in units]
    ends = [int(u["pages"].split("–")[1]) for u in units]
    return f"{min(starts)}–{max(ends)}"


def assignments(units: dict[int, list[dict]]) -> list[dict]:
    out: list[dict] = []
    for ch in range(1, 13):
        us = units[ch]
        if ch == 1:
            groups = [("ch01a", us[:4]), ("ch01b", us[4:8]), ("ch01c", us[8:])]
        elif ch == 7:
            groups = [("ch07a", us[:3]), ("ch07b", us[3:])]
        else:
            groups = [(f"ch{ch:02d}", us)]
        for code, g in groups:
            sections_before = sum(1 for u in us[: us.index(g[0])] if u["sec"] != "INTRO")
            out.append(
                {
                    "code": code,
                    "ch": ch,
                    "units": g,
                    "pages": page_span(g),
                    "offset": sections_before,
                    "check": (
                        f"python tools/check_chapter.py ch{ch:02d} --tag {code} "
                        f"--units {','.join(u['sec'] for u in g)} --offset {sections_before}"
                    ),
                }
            )
    return out


def main() -> None:
    units = parse_units()
    total = sum(len(v) for v in units.values())
    pages = sum(int(u["pages"].split("–")[1]) - int(u["pages"].split("–")[0]) + 1 for v in units.values() for u in v)

    lines = [
        "# 第一卷施工计划（DAG I 中译）",
        "",
        f"- 工期：2026-11-26 18:00 — 2026-11-27 06:00（06:00 硬停）",
        f"- 范围：{len(units)} 章 / {total} 个单元 / {pages} 页（按 PROGRESS.md 单元页范围计）",
        "- 目标：src/vol1 全部单元逐段对应；`main.tex` 编译出 build/vol1.pdf；PROGRESS 全绿；卡片与缺口登记完成。",
        "",
        "## 0. 总原则",
        "",
        "1. 数学内容以 `original/vol1.pdf` 正文为准；文字层公式/交换图乱码一律渲图核对，不许猜。",
        "2. 逐段对应、不省略、不留空定理、不用「略」占位；原文错误照译 + 译者注，不静默修正。",
        "3. 术语按 `TERMINOLOGY.md` 冻结表；表外词按「本表 > 香蕉空间 > nLab > 保持英文」，新词只进 §9 待议区（由 lead 统一改）并登记。",
        "4. 每个 subagent 只写自己章目录 `src/vol1/chMM/` 与自己代号的 reports 文件；不改 main.tex / preamble.tex / TERMINOLOGY.md / PROGRESS.md。",
        "5. 每章/每组译完必须 `python tools/check_chapter.py ...` 0 error；再抽 2–3 页渲图目检。",
        "",
        "## 1. 章节与任务分配",
        "",
        "| 代号 | 章 | 标题 | PDF 页 | 单元数 | 输出目录 |",
        "|---|---|---|---|---|---|",
    ]
    for a in assignments(units):
        ch = a["ch"]
        lines.append(
            f"| {a['code']} | {ch} | {TITLES[ch]} | {a['pages']} | {len(a['units'])} | src/vol1/ch{ch:02d}/ |"
        )
    lines += [
        "| front-a | 卷首 | 前言/致谢/引言/第一篇导言 | 8–43 | 4 块 | src/vol1/ |",
        "| front-b | 卷首 | 第二/三篇导言、附录导言 | 206–463 | 3 块 | src/vol1/ |",
        "",
        "## 2. 逐单元明细",
        "",
        "| 单元 | PDF 页 | 输出文件 |",
        "|---|---|---|",
    ]
    for a in assignments(units):
        for u in a["units"]:
            lines.append(f"| {u['unit']} | {u['pages']} | {sec_file(u['ch'], u['sec'])} |")
    lines += [
        "",
        "## 3. 每手自检命令",
        "",
        "```bash",
        "cd C:/Users/admin/Downloads/DAG-数译",
        "PY=C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe",
    ]
    for a in assignments(units):
        lines.append(f"# {a['code']}")
        lines.append(a["check"])
    lines += [
        "# front-a",
        "python tools/check_chapter.py front --tag front-a --files frontmatter.tex,part1-intro.tex",
        "# front-b",
        "python tools/check_chapter.py front --tag front-b --files part2-intro.tex,part3-intro.tex,appendix-intro.tex",
        "```",
        "",
        "## 4. 并发波次（保持 5 个在飞，完成一个补一个）",
        "",
        "| 波次 | 代号 |",
        "|---|---|",
        "| A | ch01a, ch02, ch03, ch04, front-a |",
        "| B | ch05, ch06, ch07a, ch01b, front-b |",
        "| C | ch07b, ch08, ch09, ch10, ch01c |",
        "| D | ch11, ch12（+ 返工/补译） |",
        "",
        "## 5. 里程碑",
        "",
        "| 时间 | 事项 |",
        "|---|---|",
        "| 18:00–18:30 | 基础设施、preamble、wrapper、plan、字体编译通过 |",
        "| 18:30–23:30 | 主体翻译（4 波，17 手） |",
        "| 23:30–01:30 | 合卷、term_check、编号/交叉引用、缺字、目录/索引 |",
        "| 01:30–04:30 | 返工：partial/报错/术语偏离/数学核对 |",
        "| 04:30–05:30 | 整卷 PDF 3 遍、页数/书签/目录检查、errata 汇总 |",
        "| 05:30–06:00 | final report + PROGRESS 全绿 + 中文汇报 |",
        "",
        "## 6. 风险与回退",
        "",
        "- **subagent 失败/超时**：同章换手重派一次；仍失败由 lead 自己补，未完成单元标 partial 并写明页段。",
        "- **编译冲突**：每手用独立 `--tag` 与 `build/checks/<tag>/`；不并发编译 `main.tex`。",
        "- **写冲突**：subagent 不碰 PROGRESS.md；写 `reports/progress-<tag>.tsv` 片段，lead 合并。",
        "- **nLab 卡冲突**：各写各 slug；不跑 `nlab_card.py index`，lead 最后统一 check --strict + index。",
        "- **时间不足**：优先整卷覆盖（每节至少完整译文），其次术语/版式打磨；06:00 硬停。",
        "",
    ]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"写入 {OUT}（{len(lines)} 行）")
    for a in assignments(units):
        print(a["code"], a["pages"], len(a["units"]), a["offset"])


if __name__ == "__main__":
    main()
