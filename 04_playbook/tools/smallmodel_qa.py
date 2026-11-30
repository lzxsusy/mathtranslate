#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""smallmodel_qa.py — 本地小模型初译稿的机器验收。

只做「对照层」检查，不评价文笔，不替代人工校对。检查项：
  1. 空输出 / 控制字符 / 截断
  2. $ 配对与公式数量
  3. 中文字数覆盖率（对照原文）
  4. 术语黑名单（本项目已确认的错误译法）
  5. 英文残留（连续 >=3 个英文词，人名/专名白名单除外）

用法：
  python smallmodel_qa.py --pairs pairs.jsonl
  python smallmodel_qa.py --pairs pairs.jsonl --json qa.json --md qa.md

pairs.jsonl 每行一个对象：
  {"id": "p01", "page": 1, "src": "英文原文……", "out": "模型初译……"}

退出码：0 = 无硬红灯；1 = 至少一条硬红灯。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

# ---- 本项目已确认的错误译法：出现即黄灯，>=3 次升级为红灯 ----
BLACKLIST = {
    "特征簇": "character variety → 表示簇/特征簇（按术语表）",
    "动机非交换": "motivic nonabelian → 动机性非阿贝尔",
    "动机非阿贝尔": "motivic nonabelian → 动机性非阿贝尔",
    "非交换霍奇": "nonabelian Hodge → 非阿贝尔霍奇",
    "λ-连接": "λ-connection → λ-联络",
    "λ- 连接": "λ-connection → λ-联络",
    "S-等价": "S-equivalence → S-等价（仅当术语表如此定）",
    "抛物级别": "parabolic level → 抛物层级",
    "权重分层": "weight filtration → 权滤过",
    "全纯多尔博": "holomorphic Dolbeault → 全纯 Dolbeault",
}

# 英文残留白名单：人名、机构、固定专名（允许留在中文里）
ALLOW = {
    "Higgs", "Hodge", "Langlands", "Hecke", "Prym", "Kummer", "Bogomolov",
    "Gieseker", "Narasimhan", "Seshadri", "Deligne", "Hitchin", "Mochizuki",
    "Donagi", "Pantev", "Gaitsgory", "Drinfeld", "Laumon", "Beauville",
    "Ramanan", "Goldman", "Millson", "Kapustin", "Witten", "Hausel",
    "Thaddeus", "Simpson", "SYZ", "BNR", "DPS", "DOLL", "CNRS", "YMSC",
    "SL", "PSL", "GL", "PGL", "Tsinghua", "Chern",
}

TRUNC_END = "，、；：,;:（(【[《“‘=+-−⊗⊕→←≅⊂⊃"


def cjk_count(s: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", s))


def math_spans(s: str) -> list[str]:
    """抓 $...$ 与 $$...$$ 内的公式片段（简化处理）。"""
    return re.findall(r"\${1,2}[^$]*\${1,2}", s)


def english_runs(s: str) -> list[str]:
    """连续 >=3 个英文单词的片段，去掉数学与白名单专名后仍剩下的。"""
    s2 = re.sub(r"\$[^$]*\$", " ", s)
    s2 = re.sub(r"\\[A-Za-z]+", " ", s2)
    runs = re.findall(r"[A-Za-z][A-Za-z'\-]*(?:\s+[A-Za-z][A-Za-z'\-]*){2,}", s2)
    out = []
    for r in runs:
        words = r.split()
        keep = [w for w in words if w.strip(".,;:()[]") not in ALLOW]
        if len(keep) >= 3:
            out.append(" ".join(words))
    return out


def check(rec: dict) -> list[dict]:
    """返回问题列表：{level: hard|warn, code, detail}"""
    src = rec.get("src", "") or ""
    out = rec.get("out", "") or ""
    issues: list[dict] = []

    def add(level: str, code: str, detail: str) -> None:
        issues.append({"level": level, "code": code, "detail": detail})

    if not out.strip():
        add("hard", "empty", "输出为空")
        return issues

    # 控制字符（PDF 抽取常见 U+0012 之类）
    ctrl = [c for c in out if unicodedata.category(c) == "Cc" and c not in "\n\t\r"]
    if ctrl:
        add("hard", "ctrl", f"控制字符 {len(ctrl)} 个，首个 U+{ord(ctrl[0]):04X}")

    # $ 配对
    if out.count("$") % 2:
        add("hard", "dollar", f"$ 数量为奇数（{out.count('$')}）")

    # 公式数量：输出不应少于原文的 60%
    sm = int(rec.get("math_expected", len(math_spans(src))))
    om = len(math_spans(out))
    if sm and om < sm * 0.6:
        add("warn" if om else "hard", "math", f"公式 {om}/{sm}")

    # 中文字数覆盖率
    sc, oc = cjk_count(src), cjk_count(out)
    src_words = len(re.findall(r"[A-Za-z][A-Za-z'\-]*", src))
    src_is_cjk = sc > 0.10 * max(len(re.sub(r"\s+", "", src)), 1)
    if src_is_cjk:
        # 原文已是中文：按中文字数比
        ratio = oc / max(sc, 1)
        low_hard, low_warn, high_warn = 0.60, 0.80, 1.30
        cover = f"{oc}/{sc}（中文字数）"
    else:
        # 英文原文：按「中文字数 / 英文词数」比，数学文本常见 1.2–2.2
        ratio = oc / max(src_words, 1)
        low_hard, low_warn, high_warn = 0.80, 1.00, 2.60
        cover = f"{oc}/{src_words}（中文字/英文词）"
    if sc or src_words:
        if ratio < low_hard:
            add("hard", "coverage", f"覆盖 {ratio:.2f}：{cover}")
        elif ratio < low_warn:
            add("warn", "coverage", f"覆盖偏低 {ratio:.2f}：{cover}")
        elif ratio > high_warn:
            add("warn", "padding", f"覆盖偏高 {ratio:.2f}，疑增写：{cover}")

    # 截断：末字符停在标点/公式中间
    tail = out.rstrip()
    if tail and (tail[-1] in TRUNC_END or tail.endswith("$$") or tail.endswith("\\(")):
        add("hard", "trunc", f"末尾停在「{tail[-1]}」")

    # 术语黑名单
    hits = [(bad, why) for bad, why in BLACKLIST.items() for _ in range(out.count(bad))]
    if hits:
        detail = "；".join(sorted({f"{b}（{w}）" for b, w in hits}))
        add("hard" if len(hits) >= 3 else "warn", "term", f"{len(hits)} 处：{detail}")

    # 英文残留
    runs = english_runs(out)
    if runs:
        add("warn", "english", f"{len(runs)} 处 ≥3 词：{runs[0][:60]}")

    return issues


def verdict(issues: list[dict]) -> str:
    if any(i["level"] == "hard" for i in issues):
        return "RED"
    if any(i["level"] == "warn" for i in issues):
        return "YELLOW"
    return "GREEN"


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", required=True, help="pairs.jsonl")
    ap.add_argument("--json", dest="json_out", help="写 JSON 报告")
    ap.add_argument("--md", dest="md_out", help="写 Markdown 报告")
    args = ap.parse_args(argv)

    rows = []
    for line in Path(args.pairs).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        issues = check(rec)
        src = rec.get("src", "") or ""
        out = rec.get("out", "") or ""
        sc, oc = cjk_count(src), cjk_count(out)
        words = len(re.findall(r"[A-Za-z][A-Za-z'\-]*", src))
        rows.append({
            "id": rec.get("id", "?"),
            "page": rec.get("page"),
            "cjk_src": sc,
            "cjk_out": oc,
            "words_src": words,
            "math_src": len(math_spans(src)),
            "math_out": len(math_spans(out)),
            "verdict": verdict(issues),
            "issues": issues,
        })

    hard = sum(1 for r in rows if r["verdict"] == "RED")
    warn = sum(1 for r in rows if r["verdict"] == "YELLOW")
    green = sum(1 for r in rows if r["verdict"] == "GREEN")
    summary = {"total": len(rows), "green": green, "yellow": warn, "red": hard}

    if args.json_out:
        Path(args.json_out).write_text(
            json.dumps({"summary": summary, "rows": rows}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    if args.md_out:
        lines = [
            "# 小模型初译稿机器验收",
            "",
            f"- 总段数：{len(rows)}；GREEN {green} / YELLOW {warn} / RED {hard}",
            "",
            "| id | 页 | 中文覆盖 | 公式 | 判定 | 问题 |",
            "|---|---|---|---|---|---|",
        ]
        for r in rows:
            cov = f'{r["cjk_out"]}/{r["words_src"]}' if r["words_src"] else f'{r["cjk_out"]}/{r["cjk_src"]}'
            math = f'{r["math_out"]}/{r["math_src"]}'
            iss = "；".join(f'{i["code"]}: {i["detail"]}' for i in r["issues"]) or "—"
            lines.append(f'| {r["id"]} | {r["page"]} | {cov} | {math} | {r["verdict"]} | {iss} |')
        Path(args.md_out).write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps(summary, ensure_ascii=False))
    for r in rows:
        print(f'{r["id"]:>6}  {r["verdict"]:<6}  cjk={r["cjk_out"]}/{r["cjk_src"]}  math={r["math_out"]}/{r["math_src"]}')
        for i in r["issues"]:
            print(f'        [{i["level"]}] {i["code"]}: {i["detail"]}')

    return 1 if hard else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
