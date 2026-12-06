# -*- coding: utf-8 -*-
"""术语一致性检查（SY02-55）。

检查三类问题：
1. 术语表里的词，若英文出现在原文各节（工程文件/work/src/sNN.tex），则译稿必须至少出现一次。
2. 异译黑名单（work/异译黑名单.tsv）中列出的错误译法，译稿中出现次数必须为 0。
3. 输出每个术语的使用统计到 work/术语使用统计.txt。

用法：python 工程文件/tools/check_terms.py [--verbose]
退出码 0 表示无违规。
"""
import argparse
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHUNKS = os.path.join(ROOT, "源码", "chunks")
SRC = os.path.join(ROOT, "工程文件", "work", "src")
GLOSS = os.path.join(ROOT, "工程文件", "work", "glossary.tsv")
BLACK = os.path.join(ROOT, "工程文件", "work", "异译黑名单.tsv")
STAT = os.path.join(ROOT, "工程文件", "work", "术语使用统计.txt")
FILES = ["s%02d.tex" % i for i in range(1, 13)] + ["refs.tex"]


def read_texts(folder):
    out = {}
    for f in FILES:
        p = os.path.join(folder, f)
        if not os.path.exists(p):
            continue
        out[f] = io.open(p, encoding="utf-8").read()
    return out


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def find(hay, needle):
    """宽松匹配：忽略大小写与空白差异。"""
    pat = r"\s*".join(re.escape(x) for x in needle.split())
    return re.findall(pat, hay, flags=re.I)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    gloss = []
    for line in io.open(GLOSS, encoding="utf-8"):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"):
            continue
        cols = line.split("\t")
        if len(cols) >= 2 and cols[0].strip():
            gloss.append({"en": norm(cols[0]), "zh": cols[1].strip(),
                          "level": cols[2].strip() if len(cols) > 2 else "", "note": cols[3].strip() if len(cols) > 3 else ""})

    zh_text = read_texts(CHUNKS)
    src_text = read_texts(SRC)
    all_zh = "\n".join(zh_text.values())
    all_src = "\n".join(src_text.values())
    # 底本为在版期刊：英文原文切片只留本机，仓库检出物里没有，此时跳过「原文缺失」一项
    HAVE_SRC = bool(src_text)

    bad = 0
    lines = ["# 术语使用统计（%s）" % "check_terms.py", "",
             "| 英文 | 中文 | 原文出现 | 译文出现 | 结论 |", "|---|---|---:|---:|---|"]
    for g in gloss:
        in_src = len(find(all_src, g["en"]))
        in_zh = len(find(all_zh, g["zh"])) if g["zh"] else 0
        verdict = "跳过（原文未出现）"
        if in_src:
            if in_zh:
                verdict = "ok"
            else:
                verdict = "缺失" if HAVE_SRC else "原文未入库"
                bad += 1
        lines.append("| %s | %s | %d | %d | %s |" % (g["en"], g["zh"], in_src, in_zh, verdict))
        if args.verbose:
            print("%-40s %-20s src=%-4d zh=%-4d %s" % (g["en"][:40], g["zh"][:20], in_src, in_zh, verdict))

    # 异译黑名单
    bl = []
    if os.path.exists(BLACK):
        for line in io.open(BLACK, encoding="utf-8"):
            line = line.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            cols = line.split("\t")
            if len(cols) >= 2 and cols[0].strip() and cols[1].strip():
                bl.append((norm(cols[0]), cols[1].strip(), cols[2].strip() if len(cols) > 2 else ""))
    bl_hits = []
    for en, wrong, note in bl:
        n = len(find(all_zh, wrong))
        if n:
            bl_hits.append((en, wrong, n, note))
            bad += n
    lines += ["", "## 异译黑名单", "", "| 英文 | 错误译法 | 出现次数 | 说明 |", "|---|---|---:|---|"]
    for en, wrong, note in bl:
        n = len(find(all_zh, wrong))
        lines.append("| %s | %s | %d | %s |" % (en, wrong, n, note))
    if not bl:
        lines.append("| （无黑名单文件） | | | |")

    io.open(STAT, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")

    if not HAVE_SRC:
        print("[注] 本机无英文原文切片（底本为在版期刊，原文不入库），「原文缺失」一项按 0 计；异译黑名单仍照查。")
    print("术语 %d 条；缺失 %d 条；异译命中 %d 处" % (len(gloss), bad - sum(h[2] for h in bl_hits), sum(h[2] for h in bl_hits)))
    for en, wrong, n, note in bl_hits:
        print("  [异译] %s → %s 出现 %d 次（%s）" % (en, wrong, n, note))
    for g in gloss:
        if len(find(all_src, g["en"])) and not len(find(all_zh, g["zh"])):
            print("  [缺失] %s → %s" % (g["en"], g["zh"]))
    print("统计写入 %s" % STAT)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
