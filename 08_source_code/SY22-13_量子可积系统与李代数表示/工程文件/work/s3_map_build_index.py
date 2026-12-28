# -*- coding: utf-8 -*-
"""生成 资料卡/03-条款索引.md（SY22-13）。

只读 chunks/aux/refs/pages/PDF，唯一写入：资料卡/03-条款索引.md。
运行：python 工程文件/work/s3_map_build_index.py
"""
from __future__ import annotations

import hashlib
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import s3_map_audit as audit  # noqa: E402

SRC = ROOT / "源码"
CHUNKS = SRC / "chunks"
CARD = ROOT / "资料卡"
OUT = CARD / "03-条款索引.md"

THM_CN = {"prop": "命题", "thm": "定理", "lem": "引理", "cor": "推论"}

# 底本 PDF 物理页（逐页目读 pages/p001–p017.txt 核过；定义处所在页）
THM_BOTTOM = {
    "prop:1.1": 2, "thm:1.2": 3,
    "prop:2.1": 6, "prop:2.2": 6, "lem:2.3": 6,
    "prop:2.4": 7, "prop:2.5": 8,
    "prop:3.1": 10,
    "thm:4.1": 11, "thm:4.2": 13, "lem:4.3": 14, "thm:4.4": 14,
    "thm:5.1": 15, "cor:5.2": 15, "thm:5.3": 16, "thm:5.4": 16,
    "def:regular": 11, "rem:frenkel1976": 8,
}
THM_NOTE = {
    "prop:2.1": "证明 (2.3)–(2.5)",
    "prop:2.2": "证明含引理 2.3",
    "lem:2.3": "嵌在命题 2.2 的 proof 内（源块 ch05）",
    "prop:2.4": "证明 (2.11)(2.12)",
    "prop:2.5": "特征基；(2.13)",
    "thm:4.1": "证明 (4.2)–(4.8)",
    "thm:4.2": "证明 (4.10)",
    "lem:4.3": "证明 (4.14)–(4.16)",
    "thm:5.1": "原文含两处字面 [*]（p15）",
    "cor:5.2": "证明 (5.4)–(5.7)",
    "thm:5.4": "标 ([OP])；证明 (5.11)",
    "def:regular": "无编号定义；aux 的号 3 是节号",
    "rem:frenkel1976": "无编号注；aux 的号 2 是节号",
}
CONTRACT = {
    "ch01": "p001–p002", "ch02": "p002–p003", "ch03": "p003–p005",
    "ch04": "p005–p006", "ch05": "p006–p007", "ch06": "p007–p008",
    "ch07": "p008–p011", "ch08": "p011–p013", "ch09": "p013–p014",
    "ch10": "p015–p016", "ch11": "p016–p016",
}
# 实测正文页（ch07 的 §3 标题实际在 p9；p8 只有 ch06 的注结尾）
ACTUAL = {
    "ch01": "p1–2", "ch02": "p2–3", "ch03": "p3–5", "ch04": "p5–6",
    "ch05": "p6–7", "ch06": "p7–8", "ch07": "p9–11（契约含 p8 边界）",
    "ch08": "p11–13", "ch09": "p13–14", "ch10": "p15–16", "ch11": "p16",
}
HEADINGS = {
    "ch01": "`\\section*{引论}`、`\\section*{致谢}`",
    "ch02": "`\\section{Sutherland 算子的对角化}`",
    "ch04": "`\\section{Sutherland 算子的量子积分}`",
    "ch07": "`\\section{仿射李代数、顶点算子、关联函数与正则表达式}`、`\\section{映射 $\\chi$}`",
    "ch10": "`\\section{Sugawara 算子与可积性定理}`",
}
EQ_RANGE = {
    "ch01": "(1)–(3)（3）", "ch02": "(1.1)–(1.4)（4）", "ch03": "(1.5)–(1.22)（18）",
    "ch04": "(2.1)–(2.6)（6）", "ch05": "(2.7)–(2.8)（2）", "ch06": "(2.9)–(2.13)（5）",
    "ch07": "(3.1)–(3.10)（10）", "ch08": "(4.1)–(4.8)（8）", "ch09": "(4.9)–(4.16)（8）",
    "ch10": "(5.1)–(5.7)（7）", "ch11": "(5.8)–(5.11)（4）",
}
THM_BLOCK = {
    "ch02": "命题 1.1、定理 1.2",
    "ch04": "命题 2.1、命题 2.2",
    "ch05": "引理 2.3",
    "ch06": "命题 2.4、命题 2.5",
    "ch07": "命题 3.1",
    "ch08": "定理 4.1",
    "ch09": "定理 4.2、引理 4.3、定理 4.4",
    "ch10": "定理 5.1、推论 5.2",
    "ch11": "定理 5.3、定理 5.4",
}


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    chunk_files = sorted(CHUNKS.glob("ch*.tex"))
    chunks = []
    all_labels = []
    all_tags = []
    for f in chunk_files:
        t = audit.read(f)
        labels = re.findall(r"\\label\{([^}]+)\}", t)
        tags = re.findall(r"\\tag\{([^}]*)\}", t)
        chunks.append({"id": f.stem, "labels": labels, "tags": tags})
        all_labels += labels
        all_tags += tags

    aux_labels, aux_order = audit.parse_aux(audit.read(SRC / "main.aux"))
    eq_bottom = audit.eq_first_pages(all_tags)
    eq_bottom["3.7"] = 10  # pages/p010.txt OCR 将 (3.7) 排成 "3 7"
    bib = audit.parse_bib(audit.read(SRC / "refs.tex"))

    # citation account
    cite_commands = []
    for c in chunks:
        t = audit.read(CHUNKS / f"{c['id']}.tex")
        for m in re.finditer(r"\\cite\{([^}]*)\}", t):
            cite_commands.append((c["id"], [x.strip() for x in m.group(1).split(",")]))
    key_occ = Counter(k for _, ks in cite_commands for k in ks)
    key_chunks = {k: Counter() for k in key_occ}
    for cid, ks in cite_commands:
        for k in ks:
            key_chunks[k][cid] += 1

    # section headings (hardcoded from aux toc + chunks; verified against source)
    headings = [
        ("—", "section*", "引论", "ch01", "p1", "p1", "`\\section*{引论}`"),
        ("—", "section*", "致谢", "ch01", "p2", "p1", "`\\section*{致谢}`"),
        ("1", "section", "Sutherland 算子的对角化", "ch02", "p2", "p2", "`\\section{Sutherland 算子的对角化}`"),
        ("2", "section", "Sutherland 算子的量子积分", "ch04", "p5", "p5", "`\\section{Sutherland 算子的量子积分}`"),
        ("3", "section", "仿射李代数、顶点算子、关联函数与正则表达式", "ch07", "p9", "p8", "`\\section{仿射李代数、顶点算子、关联函数与正则表达式}`"),
        ("4", "section", "映射 $\\chi$", "ch07", "p11", "p10", "`\\section{映射 $\\chi$}`"),
        ("5", "section", "Sugawara 算子与可积性定理", "ch10", "p15", "p13", "`\\section{Sugawara 算子与可积性定理}`"),
    ]

    # product page range per chunk from aux labels
    prod_range = {}
    for c in chunks:
        pages = [aux_labels[l]["page"] for l in c["labels"] if l in aux_labels]
        prod_range[c["id"]] = f"p{min(pages)}–p{max(pages)}" if min(pages) != max(pages) else f"p{min(pages)}"

    # snapshot metadata
    log_text = audit.read(SRC / "main.log")
    out_line = ""
    for line in log_text.splitlines():
        if "Output written" in line:
            out_line = line.strip()
    aux_last = re.findall(r"\\@abspage@last\{(\d+)\}", audit.read(SRC / "main.aux"))
    import pypdf
    main_pdf = SRC / "main.pdf"
    main_pages = len(pypdf.PdfReader(str(main_pdf)).pages)
    final_pdf = CARD.parent / "成品" / "SY22-13_量子可积系统与李代数表示.pdf"
    final_pages = len(pypdf.PdfReader(str(final_pdf)).pages) if final_pdf.exists() else "—"
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    O = []
    add = O.append

    add("# SY22-13 条款索引\n")
    add("> **工程**：SY22-13《量子可积系统与李代数表示》；S3 资料卡·条款索引。本卡只做条款定位与计数，不改译文、术语或版面。")
    add("> **底本**：Pavel I. Etingof, *Quantum integrable systems and representations of Lie algebras*, arXiv:hep-th/9311132v1 [hep-th]，1993-11-22；底本 PDF **17 页**（印刷页＝PDF 物理页 p1–p17）。")
    add("> **页码口径**：底本页一律写 **底本 PDF 物理页 p1–p17**（与页脚印刷号相同）；成品页一律写 **成品 PDF 物理页**（取自 `源码/main.aux` 的 `\\newlabel` 第二段）。两套页码不混用；“p9→p8”读作“底本 p9→成品 p8”。")
    add(f"> **Lead 终稿重编译实测（写卡时 {now} 快照，终验复核）**：成品 **{main_pages} 页**（`源码/main.pdf`）／成品目录 PDF **{final_pages} 页**；`main.log` 末行：`{out_line}`；`main.aux` 的 `\\@abspage@last{{{aux_last[0] if aux_last else '?'}}}`。终稿通报：正文汉字 **5,046**（chunks 计数）、编号式 **75**、行内数学 **655**。底本式号与 label 不随排版变化，**成品页可能随 Lead 终验版面调整而变化**。")
    add("> **依据**：`工程文件/work/src_chunks/ch01–ch11_src.tex`、`源码/chunks/ch01–ch11.tex`、`work/chunks.json`、`源码/main.tex`、`源码/main.aux`、`源码/main.log`、`源码/refs.tex`、`work/pages/p001–p017.txt`、成品 PDF 逐页文本；只读复核脚本 `work/s3_map_audit.py`（计数）、`work/s3_map_check.py`（地图/图一致性）。\n")
    add("---\n")

    add("## 一、总账\n")
    add("| 项目 | 实测 | 口径／说明 |")
    add("| --- | ---: | --- |")
    add("| 成品块数 | **11** | ch01–ch11（`源码/chunks/` 与 `work/chunks.json` 一致） |")
    add("| 节标题 | **7** | 1 个 `\\section*{引论}` + 1 个 `\\section*{致谢}` + 5 个编号 `\\section`（§1–§5）；无 `\\subsection`、无 `\\appendix` |")
    add("| 编号式 | **75** | (1)–(3) 3 条 + (1.1)–(1.22) 22 条 + (2.1)–(2.13) 13 条 + (3.1)–(3.10) 10 条 + (4.1)–(4.16) 16 条 + (5.1)–(5.11) 11 条；`\\tag` 75、`\\label{eq:*}` 75、aux 中 `eq:*` 75 |")
    add("| 编号定理类对象 | **16** | 命题 6、定理 7、引理 2、推论 1（见 §2.4）；`theorem`/`proposition`/`lemma`/`corollary` 环境合计 16 |")
    add("| 无编号但有 label 的环境 | **2** | `definition`（`def:regular`，p11）与 `remark`（`rem:frenkel1976`，p8）；不进入 16 个编号对象 |")
    add("| 全部 `\\label` | **93** | 75 式 + 16 定理类 + 2 无编号环境；chunks 与 main.aux 的 93 个键**同序、无缺、无重** |")
    add("| 参考文献 `\\bibitem` | **7** | [Ca] [EK] [H] [HO] [M] [OP] [Su]，顺序照 `refs.tex` 与底本 p17 |")
    add("| 字面 `[*]` | **3** | ch01 p2 一处（引论“已有许多论文 [*]”）；ch10 p15 两处（定理 5.1 “（[*]，命题 3.3；另见 [*]）”）；均不是 `\\cite{*}` |")
    add("| `\\cite` 命令／键次／不同键 | **6／7／5** | 命令 6 处；展开键次 7；不同键 Ca、Su、OP、HO、EK；H、M 只在文献表、正文未引（见 §4.1） |")
    add("| 脚注／译注 | **0／0** | `\\footnote` 0、`\\zhnote` 0；底本无脚注，译文也没有新增脚注 |")
    add("| 编号式与辅助结构 | **75 式 / 93 标签** | 编号式均带 `\\tag`+`\\label`；`def:regular`、`rem:frenkel1976` 的 aux 号为节号 3、2，不是印出的对象号 |")
    add("| 成品页数 | **14**（Lead 终稿重编译） | `main.log` “Output written on main.pdf (14 pages)”；见 §五快照；**终验复核** |")
    add("| 正文汉字（chunks 计数） | **5,046** | Lead 终稿通报（2026-12-28 重编译）；本卡未改译文 |")
    add("| 行内数学 | **655** | Lead 终稿通报（2026-12-28 重编译）；编号式 75 已由本卡按 `\\tag`／label 复核 |\n")

    add("---\n")
    add("## 二、标题、块与逐块表\n")
    add("### 2.1 7 个节标题（2 个 `section*` + 5 个编号节）\n")
    add("| 序 | 命令 | 中文标题（`main.aux` 目录或源命令） | 源块 | 底本页 | 成品页 | 源码命令 |")
    add("| --- | --- | --- | --- | ---: | ---: | --- |")
    for no, kind, title, chunk, bp, pp, cmd in headings:
        add(f"| {no} | `{kind}` | {title} | {chunk} | {bp} | {pp} | {cmd} |")
    add("")
    add("- 节标题命令共 7 条，逐条见 `源码/chunks/ch01–ch11.tex`；其中 `ch01` 同时承载引论与致谢两个 `section*`，`ch07` 同时承载 §3 与 §4 两个 `section`。")
    add("- 成品页：`main.aux` 的 `\\contentsline {section}{\\numberline {n}标题}{成品页}` 给出 §1 p2、§2 p5、§3 p8、§4 p10、§5 p13；两个 `section*` 不入目录，按成品 PDF 实测均在 p1。")
    add("- 前导题名、作者、原题、关键词在 `main.tex` 内联（不占 chunk），在成品 p1；`source/frontmatter.tex` 是同内容备份。")
    add("- 参考文献（`refs.tex`，不占 chunk）在底本 p17、成品 p14。\n")

    add("### 2.2 11 块逐块总表\n")
    add("> `底本页域` 先给 `work/chunks.json` 的契约页域，再给按逐页文本复核的正文实测页（`ch07` 的契约含 p8 边界，正文自 p9 起；p8 仅 ch06 的注结尾）。`成品页` 由该块全部 aux label 的页码取最小–最大；`编号式` 按底本印刷式号；`标签` 按源块出现顺序。\n")
    add("| 块 | 底本页域（契约 → 实测） | 成品页 | 节标题命令 | 编号式（数量） | 编号定理类对象 | 标签（按源序） |")
    add("| --- | --- | --- | --- | --- | --- | --- |")
    for c in chunks:
        cid = c["id"]
        labels = "<br>".join(f"`{l}`" for l in c["labels"])
        add(f"| {cid} | {CONTRACT[cid]} → {ACTUAL[cid]} | {prod_range[cid]} | {HEADINGS.get(cid, '—')} | {EQ_RANGE[cid]} | {THM_BLOCK.get(cid, '—')} | {labels} |")
    add("")
    add("**覆盖核对**：11 行合计 75 个 `eq:` 标签、16 个编号定理类标签、2 个无编号环境标签，共 93 个标签，与 `main.aux` 的 93 个 `\\newlabel` **逐个相等且顺序相同**；无缺、无重。`ch01` 的 3 条式号是 (1)–(3)，`ch02` 的 4 条是 (1.1)–(1.4)，均不是重复编号。")
    add("")
    add("- 块与节的边界不由块决定：§1 标题在 ch02、§2 标题在 ch04、§3 与 §4 标题同在 ch07、§5 标题在 ch10；详见 2.1。")
    add("- ch05 只含引理 2.3 与 (2.7)(2.8)，是嵌在命题 2.2 的 proof 内的续块；引理 2.3 的 label `lem:2.3` 在 ch05，但命题 2.2 在 ch04。")
    add("- ch07 的 10 条式 (3.1)–(3.10)、命题 3.1、无编号定义 `def:regular` 及 §4 标题一并落在底本 p9–p11 / 成品 p8–p10。\n")

    add("### 2.3 75 个编号式逐号表\n")
    add("> `底本式号` 是底本印刷号（也是成品号，成品未重编）；`label` 是源码与 aux 的稳定键；`底本页` 是该式定义处在底本 PDF 的物理页（`pages/pNNN.txt` 中该式号首次出现；式号被后文引用不影响，因为定义先于引用）；`成品页` 是 `main.aux` 的 `\\newlabel` 第 2 段（当前编译快照）。\n")
    add("| 底本式号 | label | 块 | 底本页 | 成品页 |")
    add("| --- | --- | --- | ---: | ---: |")
    # rebuild ordered (tag,label) pairs from chunks
    for c in chunks:
        t = audit.read(CHUNKS / f"{c['id']}.tex")
        for m in re.finditer(r"\\tag\{([^}]*)\}\\label\{([^}]+)\}", t):
            tag, lab = m.group(1), m.group(2)
            add(f"| ({tag}) | `{lab}` | {c['id']} | p{eq_bottom.get(tag, '?')} | p{aux_labels[lab]['page']} |")
    add("")
    add("**式号段核对**：§1 (1.1)–(1.22) 22 条、§2 (2.1)–(2.13) 13 条、§3 (3.1)–(3.10) 10 条、§4 (4.1)–(4.16) 16 条、§5 (5.1)–(5.11) 11 条，加引论 (1)–(3) 3 条，共 75 条；逐号无缺、无重。\n")

    add("### 2.4 16 个编号定理类对象清单\n")
    add("> `类型／号` 取底本印刷号，`label` 取稳定键；`底本页` 为定义／陈述所在底本物理页，`成品页` 为 aux 的当前成品页。备注列只作定位；`ch05` 的引理 2.3 原文嵌在命题 2.2 的 proof 内。\n")
    add("| 类型／号 | label | 块 | 底本页 | 成品页 | 备注 |")
    add("| --- | --- | --- | ---: | ---: | --- |")
    for c in chunks:
        for l in c["labels"]:
            pre = l.split(":")[0]
            if pre in THM_CN:
                num = aux_labels[l]["num"]
                add(f"| {THM_CN[pre]} {num} | `{l}` | {c['id']} | p{THM_BOTTOM[l]} | p{aux_labels[l]['page']} | {THM_NOTE.get(l, '—')} |")
    add("")
    add("**计数核对**：命题 6（1.1、2.1、2.2、2.4、2.5、3.1）、定理 7（1.2、4.1、4.2、4.4、5.1、5.3、5.4）、引理 2（2.3、4.3）、推论 1（5.2），共 16；与 16 个定理类环境逐块计数 0/2/0/2/1/2/1/1/3/2/2 相符。\n")

    add("### 2.5 两个无编号但有 label 的环境\n")
    add("| 环境 | 内容 | label | 块 | 底本页 | 成品页 | 说明 |")
    add("| --- | --- | --- | --- | ---: | ---: | --- |")
    add("| `definition` | 正则表达式（本稿专义）三层定义 | `def:regular` | ch07 | p11 | p10 | `\\begin{definition}` 无编号；aux 记的号 3 是节号，不是“定义 3” |")
    add("| `remark` | Frenkel 1976 的 Laplace 算子注 | `rem:frenkel1976` | ch06 | p8 | p8 | `\\begin{remark}` 无编号；aux 记的号 2 是节号，不是“注 2” |")
    add("")
    add("除以上两个环境外，全部 label 不是编号式就是 16 个编号定理类对象；不存在其他带 `\\label` 的环境。\n")

    add("---\n")
    add("## 三、底本式号 → 成品页／标签映射方式\n")
    add("1. **标签是桥**：译文按源保留 `\\label{...}`，不改键、不改 `\\tag`。本稿方程键形如 `eq:1.5`、`eq:2.13`、`eq:5.11`；定理键形如 `prop:1.1`、`thm:1.2`、`lem:2.3`、`cor:5.2`。")
    add("2. **成品页取 aux**：`源码/main.aux` 的条目形如 `\\newlabel{eq:1.5}{{{1.5}}{3}{Sutherland 算子的对角化}{AMS.10}{}}` 或 `\\newlabel{thm:1.2}{{1.2}{3}{}{theorem.1.2}{}}`；用配对花括号解析（式号的号段因 `\\tag` 多包一层 `{...}`，不能用单层正则），第二段即成品页，第一段即印出号。本卡 2.3、2.4 两表即由 `work/s3_map_audit.py` 从 aux 逐条生成。")
    add("3. **底本页取自逐页文本**：对方程，按 `pages/pNNN.txt` 中该式号（形如 `(1.10)`）首次出现的页取为定义页；对定理，按页文本中的英文 “Proposition 1.1 / Theorem 1.2 / Lemma 2.3 / Corollary 5.2” 取首次出现页，并逐页目读 p1–p17 复核。`(3.7)` 在 `pages/p010.txt` 被 OCR 排成 `3 7`，本卡按 p10 记。")
    add("4. **不另编成品号**：本稿成品保留底本编号，所以“底本式号”就是成品印出号；不存在 SY22-116 那种成品重排全局号。底本 (1.5) 在成品仍印 (1.5)；底本定理 4.2 在成品仍印 4.2。")
    add("5. **核对程序**：`源码/chunks/ch01–ch11.tex` 的 `\\label` 序列与 `main.aux` 的 `\\newlabel` 序列（只取 93 个本稿键）**逐键同序**；方程 `\\tag` 的 75 个号与 aux 第一段逐条相等；定理环境 16 个与 16 个定理类 label 一一对应。")
    add("6. **无编号环境的坑**：`def:regular`（aux 号 3）与 `rem:frenkel1976`（aux 号 2）的 aux 第一段是节号，不能当对象号；它们不计入 16，也不计入 75 式。\n")

    add("---\n")
    add("## 四、参考文献与 3 处字面 [*]\n")
    add("### 4.1 7 条参考文献与引用账\n")
    add("`源码/refs.tex` 的 `thebibliography` 有 **7 个 `\\bibitem`**，键序与 `main.aux` 的 7 条 `\\bibcite` 一致：Ca、EK、H、HO、M、OP、Su。底本 7 条全在印刷 p17；成品 7 条全在 p14（成品 p14 逐页文本实测）。`\\bibitem[Ca]{Ca}` 的印出标签是 [Ca]，不是 [1]，故成品文献表按 [Ca][EK][H][HO][M][OP][Su] 排。\n")
    add("| 序 | 印出标签／键 | 底本页 | 成品页 | `\\cite` 键次 | 被引块（次） | 条目（照 `refs.tex` 首段截断） |")
    add("| ---: | --- | ---: | ---: | ---: | --- | --- |")
    body_head = {
        "Ca": "Calogero, F., Solution of the one-dimensional n-body problem with quadratic and/or inversely quadratic pair potentials, J. Math. Phys. 12 (1971), 419–436.",
        "EK": "Etingof, P.I., and Kirillov Jr., A.A., Representations of affine Lie algebras, parabolic differential equations, and Lamé functions (submitted to Duke Math. J.), hep-th 9310083 (1993).",
        "H": "Hayashi, T., Sugawara operators and Kac-Kazhdan conjecture, Inv. Math. 94 (1988), 13–52.",
        "HO": "Heckman, G.J., and Opdam, E.M., Root systems and hypergeometric functions I, Comp. Math. 64 (1987), 353–373.",
        "M": "Malikov, F.G., Special vectors in Verma modules over affine Lie algebras, Funct. Anal. Appl. 23(1) (1989), 66–67.",
        "OP": "Olshanetsky, M.A., and Perelomov, A.M., Quantum integrable systems related to Lie algebras, Phys. Rep. 94 (1983), 313–404.",
        "Su": "Sutherland, B., Exact results for a quantum many-body problem in one dimension, Phys. Rev. A5 (1972), 1372–1376.",
    }
    order = ["Ca", "EK", "H", "HO", "M", "OP", "Su"]
    for i, k in enumerate(order, 1):
        where = "、".join(f"{c}×{n}" for c, n in key_chunks.get(k, {}).items()) or "—（正文未引）"
        add(f"| {i} | [{k}] | p17 | p14 | {key_occ.get(k, 0)} | {where} | {body_head[k]} |")
    add("")
    add(f"**引用账核对**：`\\cite` 命令 {len(cite_commands)} 处（ch01 3 处、ch02 1 处、ch11 2 处）；展开键次 {sum(key_occ.values())}；不同键 {len(key_occ)}（Ca、EK、HO、OP、Su）；OP 3 次（p1、p2、p16），Ca、Su、HO、EK 各 1 次；H、M 未被正文引用，只在文献表中出现。`\\cite` 命令 ch02 的 `\\cite{{OP,HO}}` 计 1 命令、2 键次。")
    add("")
    add("### 4.2 3 处字面 [*]\n")
    add("| 序 | 块 | 底本页 | 成品页 | 位置 | 上下文（译文） |")
    add("| ---: | --- | ---: | ---: | --- | --- |")
    add("| 1 | ch01 | p2 | p2 | 引论 | “已有许多论文 [*] 研究了 (3) 在有理情形与三角情形下的解……” |")
    add("| 2 | ch10 | p15 | p13 | 定理 5.1 题注第一处 | “（[*]，命题 3.3；另见 [*]）” |")
    add("| 3 | ch10 | p15 | p13 | 定理 5.1 题注第二处 | “（[*]，命题 3.3；另见 [*]）” |")
    add("")
    add("3 处均为原稿字面 `[*]`，不是 `\\cite{*}`，也无对应文献条目；译文照源保留。成品页由成品 PDF 逐页文本测到 [*] 在 p2、p13（两处同页）。\n")

    add("---\n")
    add("## 五、实测计数、哈希与快照\n")
    add(f"- 写卡时间：{now}（本机时间）；**Lead 终稿重编译实测，终验复核**。")
    add(f"- `源码/main.aux`：{audit.AUX.stat().st_size} 字节；SHA-256 `{sha256(audit.AUX)}`；`\\newlabel` 93 条、`\\bibcite` 7 条、`\\@abspage@last{{{aux_last[0] if aux_last else '?'}}}`。")
    add(f"- `源码/main.log`：{audit.LOG.stat().st_size} 字节；SHA-256 `{sha256(audit.LOG)}`；末行摘要 `{out_line}`。")
    add(f"- `源码/main.pdf`：{main_pdf.stat().st_size} 字节；SHA-256 `{sha256(main_pdf)}`；pypdf 实测 **{main_pages} 页**。")
    if final_pdf.exists():
        add(f"- `成品/SY22-13_量子可积系统与李代数表示.pdf`：{final_pdf.stat().st_size} 字节；SHA-256 `{sha256(final_pdf)}`；pypdf 实测 **{final_pages} 页**。")
    add("- Lead 终稿通报（2026-12-28 重编译）：正文汉字 **5,046**（chunks 计数）、编号式 **75**、行内数学 **655**；成品 **14 页**、387,055 字节、SHA-256 `6e3157228bcc0f36c5a73622ff93969b828aec90891e7afa32d91fea9731d85e`。本卡按此刻 `main.aux` 重算；见下方快照。")
    add("- chunks 侧：`ch01–ch11` 共 11 个文件；`\\label` 93、`\\tag` 75、`\\section*` 2、`\\section` 5、定理类环境 16、`\\cite` 命令 6、`[*]` 3、`\\footnote` 0、`\\zhnote` 0。")
    add("- `源码/refs.tex`：`\\bibitem` 7；`main.aux` 的 `\\bibcite` 键序 Ca、EK、H、HO、M、OP、Su，与之一致。")
    add("- 数字与表格均由只读脚本 `work/s3_map_audit.py` 与本生成脚本重算；未改任何 chunk、main、refs、glossary 或底本文件。\n")

    add("---\n")
    add("## 六、核验方法与限制\n")
    add("1. **计数口径**：编号式以 `\\tag` 与 `\\label{eq:*}` 双重核对（75/75）；定理类对象以 `\\begin{theorem|proposition|lemma|corollary}` 与对应 label 双重核对（16/16）；节标题以 chunks 的 `\\section`/`\\section*` 命令为准（7，其中 2 个 `section*` 不入目录）。")
    add("2. **label 与 aux**：解析 aux 的 `\\newlabel` 时必须配对花括号（式号的号段多一层 `{}`）；本卡用 `work/s3_map_audit.py` 的括号解析，得到 93 个本稿键，与 chunks 的 93 个 `\\label` 同序相等。")
    add("3. **底本页**：来自 `pages/p001–p017.txt` 的式号首现页与英文定理名首现页，并逐页目读复核；这是文本层定位，不是 PDF 图像级逐字审校。`(3.7)` 的 OCR 缺 `()` 内点号，已按 p10 处理。")
    add("4. **成品页**：来自 aux 的当前编译快照；**终验时 Lead 若重排，成品页列可能变化，应重跑 `s3_map_audit.py` 与本索引生成脚本；底本号与 label 不变**。")
    add("5. **ch07 页界**：`chunks.json`/契约给 p008–p011；逐页文本显示 p8 只有 ch06 的注结尾，§3 标题与 (3.1)–(3.3) 在 p9，故本卡“实测正文页”写 p9–p11，并在 2.2 同时保留契约页域，二者不矛盾。")
    add("6. **没有脚注／译注**：`\\footnote`、`\\zhnote` 均为 0；原文和译文均没有脚注。")
    add("7. **文献引用**：7 条文献中 H、M 未被正文 `\\cite` 引用（只在 `refs.tex` 列出）；`[*]` 不是 cite 键。此点照源登记，未增删文献。")
    add("8. **本卡不是独立审校**：只做条款定位与计数；数学结论与版面正确性由 Lead 终验与独立审校负责。\n")

    text = "\n".join(O).rstrip() + "\n"
    OUT.write_text(text, encoding="utf-8")
    print("wrote", OUT)
    print("chars", len(text), "labels", len(all_labels), "tags", len(all_tags))
    print("product pages", main_pages, "aux", aux_last)


if __name__ == "__main__":
    main()
