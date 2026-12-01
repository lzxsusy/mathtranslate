#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成几何 Langlands 术语规范 v2（表、Markdown、冻结表、香蕉对照、迁移映射）。

数据源：analysis/glossary_v2_data.tsv（人工裁定）
语料统计：analysis/terms_all.tsv（build_terms.py 生成）
"""
from __future__ import annotations

import csv
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "analysis" / "glossary_v2_data.tsv"
TERMS = ROOT / "analysis" / "terms_all.tsv"
NORM = ROOT / "01_corpus_zh" / "数语规范"
CLEAN = NORM / "_清洁"
FROZEN_OLD = ROOT / "01_corpus_zh" / "terms_frozen_几何Langlands主干.tsv"
FROZEN_NEW = ROOT / "01_corpus_zh" / "terms_frozen_几何Langlands_v2.tsv"
OUT_TSV = NORM / "几何Langlands术语表_v2.tsv"
OUT_MD = NORM / "几何Langlands术语表_v2.md"
OUT_BANANA = NORM / "术语对照_香蕉空间_v2.tsv"


def norm_en(s: str) -> str:
    s = (s or "").strip()
    s = s.replace("–", "-").replace("—", "-").replace("−", "-")
    s = re.sub(r"\s+", " ", s)
    return s.casefold()


def norm_zh(s: str) -> str:
    s = (s or "").strip()
    s = s.replace("–", "-").replace("—", "-").replace("−", "-")
    s = s.replace("（", "(").replace("）", ")")
    return re.sub(r"\s+", "", s)


def clean(s: str) -> str:
    return re.sub(r"[\t\r\n]+", " ", str(s or "")).strip()


def read_data() -> list[dict]:
    with DATA.open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    assert rows, "empty data"
    seen = set()
    for r in rows:
        key = norm_en(r["en"])
        if key in seen:
            raise SystemExit(f"duplicate en: {r['en']}")
        seen.add(key)
    return rows


def read_corpus() -> dict[str, Counter]:
    groups: dict[str, Counter] = defaultdict(Counter)
    with TERMS.open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            groups[norm_en(r["foreign"])][clean(r["zh"])] += 1
    return groups


def variants_for(en: str, zh: str, corpus: dict[str, Counter]) -> str:
    c = corpus.get(norm_en(en), Counter())
    items = [(k, v) for k, v in c.items() if k and norm_zh(k) != norm_zh(zh)]
    items.sort(key=lambda kv: (-kv[1], kv[0]))
    if not items:
        return "—"
    return "；".join(f"{k}×{v}" for k, v in items[:6])


def level_of(status: str) -> str:
    # A = 原文页码锚定；本表没有逐条页码，故只用 B（外部权威）与 I（本库定案）。
    return "B" if status == "香蕉采用" else "I"


def write_tsv(rows: list[dict], corpus: dict[str, Counter]) -> None:
    header = ["英文", "中文", "状态", "等级", "香蕉空间依据", "旧译变体（词条数）", "理由", "章节"]
    with OUT_TSV.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        for r in rows:
            w.writerow([
                clean(r["en"]), clean(r["zh"]), clean(r["status"]), level_of(r["status"]),
                clean(r["banana"]), variants_for(r["en"], r["zh"], corpus),
                clean(r["reason"]), clean(r["section"]),
            ])
    print(f"write {OUT_TSV.relative_to(ROOT)}")


def write_md(rows: list[dict], corpus: dict[str, Counter]) -> None:
    by_section: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_section[r["section"]].append(r)
    lines = [
        "# 几何 Langlands 术语表 v2",
        "",
        "> 2026-12-01 定稿草案。英文 → 中文，附香蕉空间依据、旧译变体与裁定理由。",
        "> 机器可读版：`几何Langlands术语表_v2.tsv`；冻结表：`01_corpus_zh/terms_frozen_几何Langlands_v2.tsv`。",
        "",
        "## 口径",
        "",
        "- 香蕉空间有专条或稳定正文用词、且无歧义者，采用香蕉空间。",
        "- 香蕉译名与常用义冲突（如 shtuka=块）、或本库已 28/28 统一且香蕉列为又译者，保留本库写法并写明理由。",
        "- 无通行中译者保留英文；新拟必须能回译、无语义碰撞。",
        "- 等级：B=外部权威（香蕉空间专条/正文），I=本库定案。",
        "",
    ]
    for section, items in by_section.items():
        lines += [f"## {section}", "", "| 英文 | 中文 | 状态 | 香蕉空间依据 | 旧译变体 | 理由 | 等级 |",
                  "|---|---|---|---|---|---|---|"]
        for r in items:
            v = variants_for(r["en"], r["zh"], corpus).replace("|", "\\|")
            lines.append(
                f"| {r['en']} | {r['zh']} | {r['status']} | {r['banana']} | {v} | {r['reason']} | {level_of(r['status'])} |"
            )
        lines.append("")
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"write {OUT_MD.relative_to(ROOT)}")


def write_frozen(rows: list[dict]) -> None:
    old_en = set()
    if FROZEN_OLD.exists():
        with FROZEN_OLD.open(encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                old_en.add(norm_en(r.get("英文", "")))
    added = 0
    with FROZEN_NEW.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["英文", "中文", "等级", "依据", "首次出现", "备注"])
        for r in rows:
            if norm_en(r["en"]) in old_en:
                continue
            w.writerow([
                clean(r["en"]), clean(r["zh"]), level_of(r["status"]),
                f"几何 Langlands 术语规范 v2；香蕉空间：{clean(r['banana'])}",
                "—",
                f"{clean(r['status'])}；{clean(r['section'])}；见 几何Langlands术语表_v2.tsv",
            ])
            added += 1
    print(f"write {FROZEN_NEW.relative_to(ROOT)}（新增 {added} 条；已在主干表中者不重复）")


def update_old_frozen(rows: list[dict]) -> int:
    if not FROZEN_OLD.exists():
        return 0
    with FROZEN_OLD.open(encoding="utf-8-sig") as fh:
        lines = fh.read().splitlines()
    if not lines:
        return 0
    header = lines[0].split("\t")
    idx = {name: i for i, name in enumerate(header)}
    canon = {norm_en(r["en"]): r for r in rows}
    changed = 0
    spacing = 0
    out = [lines[0]]
    for line in lines[1:]:
        cells = line.split("\t")
        if len(cells) < 6:
            out.append(line)
            continue
        en = cells[idx.get("英文", 0)].strip()
        r = canon.get(norm_en(en))
        if not r:
            out.append(line)
            continue
        new_zh = r["zh"].strip()
        old_zh = cells[idx.get("中文", 1)].strip()
        if old_zh == new_zh:
            out.append(line)
            continue
        cells[idx.get("中文", 1)] = new_zh
        if norm_zh(old_zh) == norm_zh(new_zh):
            # 仅空格/全半角括号差异：规范写法，不需要在备注里制造噪声。
            spacing += 1
            out.append("\t".join(cells))
            continue
        note_i = idx.get("备注", 5)
        note = cells[note_i].strip()
        tag = f"v2 统一为「{new_zh}」"
        if tag not in note:
            cells[note_i] = f"{note}；{tag}" if note else tag
        out.append("\t".join(cells))
        changed += 1
    FROZEN_OLD.write_text("\ufeff" + "\n".join(out) + "\n", encoding="utf-8")
    print(f"update {FROZEN_OLD.relative_to(ROOT)}（语义 {changed} 条；空格 {spacing} 条）")
    return changed + spacing


def write_banana(rows: list[dict]) -> None:
    def relation(r: dict) -> str:
        s, b = r["status"], r["banana"]
        if s == "香蕉采用":
            return "采用" if "无专条" not in b else "正文用词"
        if s == "保留英文":
            return "分歧（保留原文）"
        if s == "新拟":
            return "无专条"
        if "无专条" in b:
            return "无专条"
        if "又译" in b or "作「" in b or "弃" in b:
            return "分歧（本库保留）"
        return "一致"

    with OUT_BANANA.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["英文", "新定译名", "香蕉空间依据", "关系", "说明"])
        for r in rows:
            w.writerow([clean(r["en"]), clean(r["zh"]), clean(r["banana"]), relation(r), clean(r["reason"])])
    print(f"write {OUT_BANANA.relative_to(ROOT)}")


GLOBAL_MAP = [
    ("几何朗兰兹对应", "几何 Langlands 对应"),
    ("几何朗兰兹纲领", "几何 Langlands 纲领"),
    ("几何朗兰兹猜想", "几何 Langlands 猜想"),
    ("几何朗兰兹程序", "几何 Langlands 纲领"),
    ("几何朗兰兹", "几何 Langlands"),
    ("几何 Langlands 程序", "几何 Langlands 纲领"),
    ("Langlands 程序", "Langlands 纲领"),
    ("局部朗兰兹对应", "局部 Langlands 对应"),
    ("整体朗兰兹对应", "整体 Langlands 对应"),
    ("局部朗兰兹", "局部 Langlands"),
    ("整体朗兰兹", "整体 Langlands"),
    ("朗兰兹对应", "Langlands 对应"),
    ("朗兰兹纲领", "Langlands 纲领"),
    ("朗兰兹猜想", "Langlands 猜想"),
    ("朗兰兹参数", "Langlands 参数"),
    ("朗兰兹", "Langlands"),
    ("伽罗瓦表示", "Galois 表示"),
    ("伽罗瓦", "Galois"),
    ("希格斯丛", "Higgs 丛"),
    ("希格斯场", "Higgs 场"),
    ("希格斯", "Higgs"),
    ("希钦纤维化", "Hitchin 纤维化"),
    ("希钦模空间", "Hitchin 模空间"),
    ("希钦映射", "Hitchin 映射"),
    ("希钦", "Hitchin"),
    ("志村簇", "Shimura 簇"),
    ("志村", "Shimura"),
    ("博雷尔子群", "Borel 子群"),
    ("博雷尔", "Borel"),
    ("列维子群", "Levi 子群"),
    ("列维型子群", "Levi 型子群"),
    ("列维", "Levi"),
    ("赫克代数", "Hecke 代数"),
    ("赫克算子", "Hecke 算子"),
    ("赫克", "Hecke"),
    ("外尔群", "Weyl 群"),
    ("外尔费米子", "Weyl 费米子"),
    ("外尔", "Weyl"),
    ("韦伊", "Weil"),
    ("挠子（torsor）", "torsor"),
    ("挠子叠", "torsor 叠"),
    (r"re:(?<!译作“)挠子(?!群|（|叠)", "torsor"),
    ("shtuka（不译）", "shtuka"),
    ("shtuka（保留原词）", "shtuka"),
    ("shtuka（不译，首现括注「带 Frobenius 撕扯结构的 G-丛」）", "shtuka"),
    ("shtuka（不译；首现括注「带 Frobenius 撕扯结构的 $G$-丛」）", "shtuka"),
    ("Shtuka（不译）", "shtuka"),
    ("局部 Shtuka", "局部 shtuka"),
    ("affinoid（不译）", "affinoid"),
    ("affinoid（保留英文）", "affinoid"),
    ("untilt（不译）", "untilt"),
    ("untilt（保留英文）", "untilt"),
    ("gerbe（不译）", "gerbe"),
    ("gerbe（保留英文）", "gerbe"),
    ("p-进", "p 进"),
    ("本征层", "特征层"),
    (r"re:(?<!覆叠)(?<!覆盖)无分歧(?!点|二重覆盖|覆盖|覆叠|分支)", "非分歧"),
    ("摩天楼层", "摩天层"),
    ("抛孔子群", "parahoric 子群"),
    ("抛孔", "parahoric"),
    ("仿射 Grassmann 簇", "仿射 Grassmann 形"),
    ("仿射 Grassmann 流形", "仿射 Grassmann 形"),
    ("圈群", "环路群"),
    ("球 Hecke 代数", "球面 Hecke 代数"),
    ("球 Hecke 范畴", "球面 Hecke 范畴"),
    ("模栈", "模叠"),
    ("商栈", "商叠"),
    ("分类栈", "分类叠"),
    ("局部 Hecke 栈", "局部 Hecke 叠"),
    ("Hecke 栈", "Hecke 叠"),
    ("栈", "叠"),
    ("几何Langlands", "几何 Langlands"),
]

PADIC_MAP = [
    ("完满空间", "完全胚空间"),
    ("完满域", "完全胚域"),
    ("完满环", "完全胚环"),
    ("完满解析", "完全胚解析"),
    ("完满", "完全胚"),
    ("局部空间菱形", "局部空间钻石"),
    ("空间菱形", "空间钻石"),
    (r"re:(?<!Hodge )菱形(?!算子|原理|示意图|图表|交换图|图)", "钻石"),
    ("倾斜等价", "斜置等价"),
    (r"re:倾斜(?!层|模|对象|丛|复形)", "斜置"),
    ("解析 adic 空间", "解析进制空间"),
    ("adic 空间", "进制空间"),
    ("adic 谱", "进制谱"),
]


def write_map(path: Path, rows: list[tuple[str, str]], comment: str) -> None:
    lines = [f"# {comment}", "# 变体\t应作（term_migrate.py 用；re: 前缀为正则）"]
    for a, b in rows:
        lines.append(f"{a}\t{b}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"write {path.relative_to(ROOT)}（{len(rows)} 条）")


def main() -> None:
    rows = read_data()
    corpus = read_corpus()
    NORM.mkdir(parents=True, exist_ok=True)
    CLEAN.mkdir(parents=True, exist_ok=True)

    write_tsv(rows, corpus)
    write_md(rows, corpus)
    changed = update_old_frozen(rows)
    write_frozen(rows)
    write_banana(rows)
    write_map(CLEAN / "map_global_GL.tsv", GLOBAL_MAP, "几何 Langlands 全局术语迁移（所有 SY02 工程）")
    write_map(CLEAN / "map_padic_GL.tsv", PADIC_MAP, "p 进几何定向迁移（仅 SY02-26/29/31/41；05/16/28 只跑完满→完全胚）")

    stats = {
        "rows": len(rows),
        "by_section": dict(Counter(r["section"] for r in rows)),
        "by_status": dict(Counter(r["status"] for r in rows)),
        "by_level": dict(Counter(level_of(r["status"]) for r in rows)),
        "old_frozen_updated": changed,
        "banana_adopted": sum(1 for r in rows if r["status"] == "香蕉采用"),
        "kept_repo": sum(1 for r in rows if r["status"] == "本库沿用"),
        "kept_english": sum(1 for r in rows if r["status"] == "保留英文"),
        "new_coined": sum(1 for r in rows if r["status"] == "新拟"),
    }
    (ROOT / "analysis" / "glossary_v2_stats.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(stats, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
