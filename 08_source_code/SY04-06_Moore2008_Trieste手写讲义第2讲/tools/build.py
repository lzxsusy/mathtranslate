#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""合并分片 → 语料 / 英文稿 / 双语稿 / 术语表 / 习题摘编，并做结构自检。

一个包里所有可变的元信息都在 `工程文件/work/meta.json`：
    {"id": "SY04-06", "pages": 27, "title_en": "...", "lecture": "第 2 讲", ...}

用法：
    python tools/build.py --check   只查不写（CI/提交前用）
    python tools/build.py           查过就写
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
OUT_EN = os.path.join(PKG, "源码")
OUT_ZH = os.path.join(PKG, "成品")
META = os.path.join(WORK, "meta.json")

FIELDS = ["id", "page", "para", "kind", "section", "en", "zh", "terms", "notes", "confidence"]
KINDS = {"title", "heading", "prose", "equation", "definition", "remark",
         "example", "figure", "note"}
CONF = {"high", "medium", "low"}

# 各分片执行者各自编的节号 → 本卷统一的章法；留空表示原样保留
SECTION_MAP = {}
PAGE_SECTION = {}

META_DATA = json.load(io.open(META, encoding="utf-8"))
PROJ = META_DATA["id"]
NPAGES = int(META_DATA["pages"])


def strip_math(s):
    """去掉 $...$、\\(...\\)、\\[...\\] 数学段、[figure: …] 图标记与 〔?〕，只留自然语言。"""
    s = re.sub(r"^\s*\[[^\]]*\]\s*", "", s)
    s = re.sub(r"〔[^〕]*〕", "", s)
    s = re.sub(r"(?<=\s)\?(?=\s|$)", "", s)  # 作者原页自己画的问号
    s = re.sub(r"\$\$.+?\$\$", "", s, flags=re.S)
    s = re.sub(r"\$.+?\$", "", s, flags=re.S)
    s = re.sub(r"\\\(.+?\\\)", "", s, flags=re.S)
    s = re.sub(r"\\\[.+?\\\]", "", s, flags=re.S)
    s = re.sub(r"\[[^\]]*\]", "", s)  # 行内 [figure: …] 之类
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
    rows.sort(key=lambda r: (r.get("page", 0), r.get("para", 0)))
    return rows


def check(rows):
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
        if not re.fullmatch(r"%s\.p(\d{2})\.b(\d{2})" % re.escape(PROJ), r["id"]):
            err.append("%s id 不合格式 %s.pNN.bMM" % (loc, PROJ))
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
    return err, warn


def write(rows):
    os.makedirs(SRC, exist_ok=True)
    os.makedirs(OUT_EN, exist_ok=True)
    os.makedirs(OUT_ZH, exist_ok=True)
    align = os.path.join(SRC, "%s_alignment.jsonl" % PROJ)
    with io.open(align, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps({k: r[k] for k in FIELDS}, ensure_ascii=False) + "\n")

    src_note = META_DATA.get("src_note", "")
    en_md = os.path.join(OUT_EN, "%s_en.md" % PROJ)
    with io.open(en_md, "w", encoding="utf-8", newline="\n") as f:
        f.write("# %s　英文转写\n\n" % META_DATA.get("title_en", PROJ))
        f.write("> 底本：%s\n> 本文件由 `tools/build.py` 从 `source/%s_alignment.jsonl` 生成，勿手改。\n\n"
                % (src_note, PROJ))
        page = None
        for r in rows:
            if r["page"] != page:
                page = r["page"]
                f.write("\n---\n\n## p.%d（§%s）\n\n" % (page, r["section"]))
            f.write("**[%s·%s·%s]** %s\n\n" % (r["id"].split(".")[-2], r["kind"],
                                              r["confidence"], r["en"]))

    zh_md = os.path.join(OUT_ZH, "%s_双语对照.md" % PROJ)
    with io.open(zh_md, "w", encoding="utf-8", newline="\n") as f:
        f.write("# %s　英中双语对照\n\n" % META_DATA.get("title_zh", PROJ))
        f.write("> 底本：%s\n" % src_note)
        f.write("> 每块一行英文、一行中文；`p.` 是手写页序，`§` 是原文节号，"
                "`[kind]` 是块类型，`high/medium/low` 是转写置信度；公式为 LaTeX。\n")
        f.write("> 权利：原文版权归作者；本文件是学习性转写与中译，扫描件不入仓。\n\n")
        f.write("| 项 | 值 |\n|---|---|\n")
        f.write("| 块数 | %d |\n| 页数 | %d |\n\n" % (len(rows), len({r["page"] for r in rows})))
        page = None
        for r in rows:
            if r["page"] != page:
                page = r["page"]
                f.write("\n---\n\n## p.%d · §%s\n\n" % (page, r["section"]))
            f.write("**[%s · %s · %s]**\n\n> %s\n\n%s\n\n"
                    % (r["id"].split(".")[-1], r["kind"], r["confidence"], r["en"], r["zh"]))
            if r["notes"]:
                f.write("> 译注：%s\n\n" % r["notes"])

    gloss = {}
    gp = os.path.join(WORK, "glossary.tsv")
    if os.path.exists(gp):
        for line in io.open(gp, encoding="utf-8"):
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) >= 2:
                gloss[parts[0].strip()] = parts[1].strip()
    cnt, order = {}, []
    for r in rows:
        for t in r["terms"]:
            if t not in cnt:
                order.append(t)
            cnt[t] = cnt.get(t, 0) + 1
    with io.open(os.path.join(SRC, "terms.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("# %s 术语表（只列本卷用到的，按首次出现排序）\n" % PROJ)
        f.write("英文\t中文\t块数\t出处\n")
        for t in order:
            f.write("%s\t%s\t%d\t%s\n" % (t, gloss.get(t, "〔未冻结〕"), cnt[t],
                                          "glossary.tsv" if t in gloss else "待补"))

    ex = [r for r in rows
          if re.match(r"(?i)\s*(EXERCISE|PROBLEM)\b", r["en"])
          or re.search(r"(?i)\bEXERCISE:", r["en"])
          or re.search(r"(?i)\bstandard exercise\b", r["en"])]
    ex_path = os.path.join(OUT_ZH, "%s_习题摘编.md" % PROJ)
    with io.open(ex_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("# %s　手稿中的练习摘编\n\n" % META_DATA.get("title_zh", PROJ))
        f.write("> Moore 在讲稿里随手插入的 `EXERCISE` 共 %d 条，按页序抽出；上下文见双语对照对应页。\n\n" % len(ex))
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
    if len(err) > 40:
        print("ERR ... 另有 %d 条" % (len(err) - 40))
    if err:
        print("共 %d 个错误" % len(err))
        sys.exit(1)
    print("块数 %d，覆盖页 %d/%d" % (len(rows), len({r['page'] for r in rows}), NPAGES))
    if not a.check:
        write(rows)
        print("已写出 source/、源码/、成品/")


if __name__ == "__main__":
    main()
