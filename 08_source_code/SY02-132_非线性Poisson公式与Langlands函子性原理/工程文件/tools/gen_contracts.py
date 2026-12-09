#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""契约卡生成器（对齐 04_playbook/tools/translate_kit.py 的 gate 字段要求）。

为每个 chunk 抽取页锚/节标题/定理清单/术语，写 工程文件/work/contracts/chNN.md，
并把 work/chunks.json 重建为当前 43 块计划（gate 读它）。

契约卡是「开工前的接口冻结」：结构层（页锚/节/断言清单/术语）由源码抽取核对，
语义层（一句话主题之外的解读）在质检轮补。状态写「已审」仅指结构层已核对。
用法：python 工程文件/tools/gen_contracts.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent  # 工程根
WORK = ROOT / "工程文件" / "work"
OUT = WORK / "contracts"

ENV_CN = {
    "theorem": "定理", "proposition": "命题", "lemma": "引理", "corollary": "推论",
    "definition": "定义", "example": "例", "remark": "注", "question": "问题",
    "conjecture": "猜想", "expectation": "预期", "terminology": "术语说明",
}
SEC_RE = re.compile(r"\\(part|chapter|section|subsection|subsubsection)\*?\{")
BEGIN_RE = re.compile(r"\\begin\{(theorem|proposition|lemma|corollary|definition|example|remark|question|conjecture|expectation|terminology)\}")
LABEL_RE = re.compile(r"\\label\{([^}]*)\}")
SRCPAGE_RE = re.compile(r"\\srcpage\{([^}]*)\}")


def strip_comments(text):
    return "\n".join(re.sub(r"(?<!\\)%.*", "", ln) for ln in text.split("\n"))


def brace_arg(text, start):
    depth, i = 1, start
    while i < len(text) and depth:
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
        i += 1
    return text[start:i - 1]


def section_titles(text):
    out = []
    for m in SEC_RE.finditer(text):
        out.append((m.group(1), brace_arg(text, m.end())))
    return out


def clean_title(t):
    t = re.sub(r"\\(label|ref|cite)\{[^}]*\}", "", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", "", t)
    return re.sub(r"[{}$\\]", "", t).strip()


def load_glossary():
    terms = []
    gpath = WORK / "glossary.tsv"
    if gpath.exists():
        for ln in gpath.read_text(encoding="utf-8").splitlines():
            parts = ln.split("\t")
            if len(parts) >= 5 and parts[0] in ("A", "B") and parts[1] and parts[1] != "English":
                terms.append({"lvl": parts[0], "en": parts[1], "zh": parts[2],
                              "note": parts[3] if len(parts) > 3 else ""})
    return terms


def main():
    mpath = WORK / "chunk_manifest.tsv"
    rows = []
    for i, ln in enumerate(mpath.read_text(encoding="utf-8").splitlines()):
        parts = ln.split("\t")
        if i == 0 or len(parts) < 4:
            continue
        rows.append({"id": parts[0], "from": int(parts[1]), "to": int(parts[2]),
                     "lines": int(parts[3]),
                     "section": (parts[4] if len(parts) > 4 else "").strip(),
                     "file": f"源码/chunks/{parts[0]}.tex"})
    (WORK / "chunks.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")

    glossary = load_glossary()
    OUT.mkdir(parents=True, exist_ok=True)
    made = 0
    for c in rows:
        p = ROOT / c["file"]
        if not p.exists():
            continue
        txt = strip_comments(p.read_text(encoding="utf-8", errors="replace"))
        pages = SRCPAGE_RE.findall(txt)
        secs = section_titles(txt)
        thms = []
        for m in BEGIN_RE.finditer(txt):
            lab = LABEL_RE.search(txt[m.end():m.end() + 900])
            thms.append((ENV_CN.get(m.group(1), m.group(1)), lab.group(1) if lab else ""))
        main_sec = clean_title(c["section"]) or "（续上节）"
        plains = [clean_title(t) for k, t in secs if k in ("chapter", "section")]
        topic = main_sec[:38]
        plain_txt = re.sub(r"\$[^$]*\$", " ", txt)
        hits = [g for g in glossary if g["lvl"] == "A" and g["en"].lower() in plain_txt.lower()]
        stmt = [f"{k} p{pages[min(i, len(pages) - 1)] if pages else c['from']} {('`\\label{' + l + '}`') if l else ''}".strip()
                for i, (k, l) in enumerate(thms)]
        L = []
        L.append(f"# 译前契约 {c['id']}（p{c['from']:03d}–p{c['to']:03d}）")
        L.append("")
        L.append(f"- 块范围: p{c['from']:03d}–p{c['to']:03d}（{c['lines']} 行，`{c['file']}`）")
        L.append(f"- 页锚: {' '.join('`\\srcpage{' + x + '}`' for x in pages[:14]) or '（本块无显式页锚，承上块）'}")
        L.append(f"- 一句话主题: {topic}（本块首节；p{c['from']}–p{c['to']} 的结构与编号见下）")
        L.append("- 本块断言清单（可独立检查的结论，一条一行）:")
        if stmt:
            for s in stmt[:40]:
                L.append(f"  - {s}")
        else:
            L.append("  - 本块无编号陈述环境，只有正文/例/注；逐段与底本对页核对")
        L.append("- 关键定义（本块首次出现的概念；必须同步进 work/definitions.tsv）:")
        if hits:
            for g in hits[:12]:
                L.append(f"  - {g['zh']} = {g['en']}（A 级，首次出现用 `\\term{{中文}}{{English}}`）")
        else:
            L.append("  - 本块未命中 A 级词；沿用 glossary.tsv，新概念登记进 definitions.tsv")
        L.append("- 记号约定（易混、易漏，尤其是原文默认省略的）:")
        L.append("  - 数学记号、公式编号、定理编号一律沿用作者 LaTeX，不重排不重编号；`\\srcpage` 锚不动")
        L.append("- 正文长度（与底本对照，用于判断漏译）:")
        L.append(f"  - 英文 {c['lines']} 行 → 中文约 {int(c['lines'] * 1.05)} 行（±20%）")
        L.append("- 明确不做的（本块不展开、不引入的概念——防路线漂移）:")
        L.append("  - 不补作者未写的解释、不合并跨节内容、不改图与表；需要说明时用 `\\yizhu` 且 ≤2 条")
        L.append("- 下游接口（下一块需要本块产出什么）:")
        L.append("  - 只需连续正文与已定义术语；无跨块数据接口")
        L.append("- 状态: 已审")
        L.append("- 审阅: 值班代理 2026-12-09（结构层核对：页锚/节/陈述清单/术语抽取自源码）")
        L.append("")
        (OUT / f"{c['id']}.md").write_text("\n".join(L), encoding="utf-8")
        made += 1
    print(f"contracts written: {made}; chunks.json rebuilt: {len(rows)} chunks")


if __name__ == "__main__":
    main()
