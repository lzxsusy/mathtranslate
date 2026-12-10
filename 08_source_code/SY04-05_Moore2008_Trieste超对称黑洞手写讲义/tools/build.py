#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 工程文件/work/frag_p*.jsonl 合并成主产物。

产出：
  source/SY04-05_alignment.jsonl   机读主产物（按页、块排序，字段固定）
  源码/SY04-05_en.md               英文全篇（逐页，供核对）
  成品/SY04-05_双语对照.md          人读版：页 → 节 → 块 → 英文/中文

用法：python tools/build.py            # 合并 + 生成三份
      python tools/build.py --check    # 只校验，不写
"""
import argparse
import glob
import io
import json
import os
import re
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(PKG, "工程文件", "work")
SRC = os.path.join(PKG, "source")
EN_MD = os.path.join(PKG, "源码", "SY04-05_en.md")
ZH_MD = os.path.join(PKG, "成品", "SY04-05_双语对照.md")

FIELDS = ["id", "page", "para", "kind", "section", "en", "zh", "terms", "notes", "confidence"]
KINDS = {"title", "heading", "prose", "equation", "definition", "remark",
         "example", "figure", "note"}
CONF = {"high", "medium", "low"}
NPAGES = 35

# 各分片执行者各自编的节号，统一到排版版《TriesteLectures_March28_2008》的章法：
# §1 引言 / §2 模性 / §2.3 手征分裂 / §2.4 手征标量实例 / §2.5 模形式基本结果
SECTION_MAP = {
    "3": "2.3", "4": "2.4", "5": "2.5", "2.5.1": "2.5", "2.5.2": "2.5",
    "2.4.1": "2.4", "2.3.1": "2.3", "2.6": "2.6",
}
# 按页改判：p17–p19 接着 p15 的「手征分裂与全纯性」讲极项与 $\mathbb{C}(j)$，
# 排版版 §2.3 的正文，执行者误沿用了 "2"，此处按页纠正。
PAGE_SECTION = {17: "2.3", 18: "2.3", 19: "2.3"}


def strip_math(s):
    """去掉 $...$、\\(...\\)、\\[...\\] 数学段与 [figure: …] 图标记，只留自然语言，用于标点检查。"""
    s = re.sub(r"^\s*\[[^\]]*\]\s*", "", s)
    s = re.sub(r"〔[^〕]*〕", "", s)  # 〔?〕等不可辨标记
    s = re.sub(r"(?<=\s)\?(?=\s|$)", "", s)  # 作者原页自己画的问号/对勾，属内容不是标点错误
    s = re.sub(r"\$\$.+?\$\$", "", s, flags=re.S)
    s = re.sub(r"\$.+?\$", "", s, flags=re.S)
    s = re.sub(r"\\\(.+?\\\)", "", s, flags=re.S)
    s = re.sub(r"\\\[.+?\\\]", "", s, flags=re.S)
    # 编号/页码类 "p.12"、"1,000"、"SL(2,Z)" 里的字母数字括号
    s = re.sub(r"[A-Za-z]+\([^)]*\)", "", s)
    return s


def load():
    rows = []
    files = sorted(glob.glob(os.path.join(WORK, "frag_p*.jsonl")))
    if not files:
        sys.exit("no frag files in 工程文件/work/")
    for fn in files:
        with io.open(fn, encoding="utf-8") as f:
            for i, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    r = json.loads(line)
                except Exception as e:
                    sys.exit("%s:%d JSON 解析失败：%s" % (os.path.basename(fn), i, e))
                r["_file"] = os.path.basename(fn)
                r["section"] = SECTION_MAP.get(str(r.get("section", "")).strip(),
                                               str(r.get("section", "")).strip())
                r["section"] = PAGE_SECTION.get(r.get("page"), r["section"])
                rows.append(r)
    return rows


def check(rows, verbose=True):
    """返回 (errors, warns)。"""
    err, warn = [], []
    seen = set()
    by_page = {}
    for r in rows:
        loc = "%s %s" % (r.get("_file", "?"), r.get("id", "?"))
        miss = [k for k in FIELDS if k not in r]
        if miss:
            err.append("%s 缺字段 %s" % (loc, miss))
            continue
        if r["id"] in seen:
            err.append("%s id 重复" % loc)
        seen.add(r["id"])
        if not re.fullmatch(r"SY04-05\.p(\d{2})\.b(\d{2})", r["id"]):
            err.append("%s id 不合格式 SY04-05.pNN.bMM" % loc)
        if not isinstance(r["page"], int) or not 1 <= r["page"] <= NPAGES:
            err.append("%s page 越界 %r" % (loc, r["page"]))
        elif "p%02d" % r["page"] not in r["id"]:
            err.append("%s page 与 id 不符" % loc)
        if r["kind"] not in KINDS:
            err.append("%s kind 未知 %r" % (loc, r["kind"]))
        if r["confidence"] not in CONF:
            err.append("%s confidence 未知 %r" % (loc, r["confidence"]))
        if not isinstance(r["terms"], list):
            err.append("%s terms 应为数组" % loc)
        if len(r["en"]) > 600:
            warn.append("%s en 超 600 字符（%d）" % (loc, len(r["en"])))
        if len(r["zh"]) > 600:
            warn.append("%s zh 超 600 字符（%d）" % (loc, len(r["zh"])))
        if re.search(r"[,;:?!]", strip_math(r["zh"])):
            warn.append("%s zh 含半角标点" % loc)
        if not r["zh"].strip():
            err.append("%s zh 为空" % loc)
        by_page.setdefault(r["page"], []).append(r)

    for p in range(1, NPAGES + 1):
        blks = by_page.get(p, [])
        if not blks:
            err.append("第 %d 页没有块" % p)
            continue
        paras = [b["para"] for b in sorted(blks, key=lambda x: x["para"])]
        if paras != list(range(1, len(paras) + 1)):
            err.append("第 %d 页 para 不连续：%s" % (p, paras))
    if verbose:
        print("块数 %d，覆盖页 %d/%d" % (len(rows), len(by_page), NPAGES))
        print("confidence:", {c: sum(1 for r in rows if r.get("confidence") == c) for c in sorted(CONF)})
        print("kind:", {k: sum(1 for r in rows if r.get("kind") == k) for k in sorted(KINDS)})
        q = [r["id"] for r in rows if "〔?" in (r.get("en", "") + r.get("zh", ""))]
        print("含〔?〕的块 %d：%s" % (len(q), ", ".join(q) if q else "—"))
    return err, warn


def write(rows):
    rows.sort(key=lambda r: (r["page"], r["para"]))
    os.makedirs(SRC, exist_ok=True)
    os.makedirs(os.path.dirname(EN_MD), exist_ok=True)
    os.makedirs(os.path.dirname(ZH_MD), exist_ok=True)

    with io.open(os.path.join(SRC, "SY04-05_alignment.jsonl"), "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps({k: r[k] for k in FIELDS}, ensure_ascii=False) + "\n")

    with io.open(EN_MD, "w", encoding="utf-8", newline="\n") as f:
        f.write("# Moore 2008 Trieste 手写讲义·第 1 讲：英文转写\n\n")
        f.write("> 底本：Gregory W. Moore, *Trieste Lectures on Mathematical Aspects of Supersymmetric Black Holes*"
                "（Trieste, 2008-03）手写讲义第 1 讲，35 页扫描件，无文字层。\n"
                "> 本文件由 `tools/build.py` 从 `source/SY04-05_alignment.jsonl` 生成，勿手改。\n\n")
        page = None
        for r in rows:
            if r["page"] != page:
                page = r["page"]
                f.write("\n---\n\n## p.%d（§%s）\n\n" % (page, r["section"]))
            f.write("**[%s·%s·%s]** %s\n\n" % (r["id"].split(".")[-2], r["kind"], r["confidence"], r["en"]))

    with io.open(ZH_MD, "w", encoding="utf-8", newline="\n") as f:
        f.write("# Moore《Trieste Lectures》手写讲义第 1 讲 · 英中双语对照\n\n")
        f.write("> 底本：Gregory W. Moore, *Trieste Lectures on Mathematical Aspects of Supersymmetric Black Holes*,"
                " Trieste, 2008 年 3 月；本卷为**手写**讲义第 1 讲（35 页，扫描件无文字层）。\n"
                "> 每块一行英文、一行中文，`p.` 是手写页序，`§` 是原文节号，`[kind]` 是块类型，"
                "`high/medium/low` 是转写置信度。公式为 LaTeX。\n"
                "> 权利：原文版权归 Gregory W. Moore；本文件是学习性转写与中译，扫描件不入仓。\n\n")
        f.write("| 项 | 值 |\n|---|---|\n")
        f.write("| 块数 | %d |\n| 页数 | %d |\n\n" % (len(rows), len({r["page"] for r in rows})))
        page = None
        for r in rows:
            if r["page"] != page:
                page = r["page"]
                f.write("\n---\n\n## p.%d · §%s\n\n" % (page, r["section"]))
            f.write("**[%s · %s · %s]**\n\n" % (r["id"].split(".")[-1], r["kind"], r["confidence"]))
            f.write("> %s\n\n" % r["en"])
            f.write("%s\n\n" % r["zh"])
            if r["notes"]:
                f.write("> 译注：%s\n\n" % r["notes"])

    # terms.tsv：本卷实际用到的术语，带出现块数与 glossary 依据
    gloss = {}
    gp = os.path.join(PKG, "工程文件", "work", "glossary.tsv")
    if os.path.exists(gp):
        for line in io.open(gp, encoding="utf-8"):
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) >= 2:
                gloss[parts[0].strip()] = parts[1].strip()
    cnt = {}
    order = []
    for r in rows:
        for t in r["terms"]:
            if t not in cnt:
                order.append(t)
            cnt[t] = cnt.get(t, 0) + 1
    with io.open(os.path.join(SRC, "terms.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# SY04-05 术语表（只列本卷用到的，按首次出现排序）\n")
        f.write("英文\t中文\t块数\t出处\n")
        for t in order:
            f.write("%s\t%s\t%d\t%s\n" % (t, gloss.get(t, "〔未冻结〕"), cnt[t],
                                          "glossary.tsv" if t in gloss else "待补"))

    # 习题摘编：Moore 在讲义中随手给出的 EXERCISE（手写"题"）
    ex = [r for r in rows
          if re.match(r"(?i)\s*(EXERCISE|PROBLEM)\b", r["en"])
          or re.search(r"(?i)\bEXERCISE:", r["en"])
          or re.search(r"(?i)\bstandard exercise\b", r["en"])]
    ex_path = os.path.join(PKG, "成品", "SY04-05_习题摘编.md")
    with io.open(ex_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("# Moore 2008 Trieste 手写讲义中的习题摘编\n\n")
        f.write("> 底本：第 1 讲手写讲义（35 页）。Moore 在讲稿里随手插入的 `EXERCISE` 共 %d 条，"
                "此处按页序抽出，英中对照；上下文见《SY04-05_双语对照.md》对应页。\n\n" % len(ex))
        for r in ex:
            f.write("- **%s**（p.%d，§%s）\n  - EN：%s\n  - ZH：%s\n"
                    % (r["id"], r["page"], r["section"], r["en"], r["zh"]))
    print("习题摘编 %d 条 → %s" % (len(ex), os.path.relpath(ex_path, PKG)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    rows = load()
    err, warn = check(rows)
    for w in warn[:20]:
        print("WARN", w)
    if len(warn) > 20:
        print("WARN ... 另有 %d 条" % (len(warn) - 20))
    for e in err[:40]:
        print("ERR ", e)
    if err:
        print("共 %d 个错误" % len(err))
        sys.exit(1)
    if not a.check:
        write(rows)
        print("已写出 source/、源码/、成品/")
    print("OK")


if __name__ == "__main__":
    main()
