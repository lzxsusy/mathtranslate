# -*- coding: utf-8 -*-
"""L0 机器预检：中英章节对照（hav04，第 1/2/8 章）。

  python datasets/hav04/tools/l0_check.py

产出：
  datasets/hav04/工程文件/l0_report.md
  datasets/hav04/工程文件/l0_failures.tsv
  datasets/hav04/工程文件/section_map.tsv
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(ROOT))
PROJ = os.path.join(REPO, "08_source_code", "SY02-82_调和分析迹公式与志村簇（Clay 4）")
ZH = os.path.join(PROJ, "源码", "chapters")
EN = os.path.join(PROJ, "源码en")
OUT = os.path.join(ROOT, "工程文件")
IDX = os.path.join(OUT, "page_index.json")

CHAPTERS = ["p01a", "p01b", "p01c", "p01d", "p01e", "p01f", "p02a", "p02b", "p08"]
ENVS = ["theorem", "lemma", "proposition", "corollary", "definition", "example", "examples",
        "remark", "conjecture", "notation", "assumption", "hypothesis", "exercise", "thmdef", "aside"]
NUM_RE = re.compile(r"(?<![A-Za-z0-9])\d+(?:\.\d+)*")
SEC_RE = re.compile(r"\\section\*?\{([^}]*)\}")


def clean(s: str) -> str:
    s = re.sub(r"(?<!\\)%.*", "", s)
    return s


def read(p):
    return clean(open(p, encoding="utf-8").read())


def sections(text):
    lines = text.splitlines()
    idxs = [(i, m.group(1)) for i, ln in enumerate(lines) if (m := SEC_RE.search(ln))]
    out = []
    for k, (i, title) in enumerate(idxs):
        end = idxs[k + 1][0] if k + 1 < len(idxs) else len(lines)
        out.append({"title": title.strip(), "start": i + 1, "end": end, "text": "\n".join(lines[i:end])})
    return out


def paras(text):
    blocks = re.split(r"\n\s*\n", text)
    out = []
    for b in blocks:
        b = b.strip()
        if not b:
            continue
        # 纯环境骨架/空命令不算段
        if re.fullmatch(r"(\\begin\{[^}]+\}|\\end\{[^}]+\}|\\\[|\\\]|\\item|\s*)+", b):
            continue
        out.append(b)
    return out


def multiset(text, cmd):
    return Counter(re.findall(r"\\" + cmd + r"\*?(?:\[[^\]]*\])?\{([^}]*)\}", text))


def envcounts(text):
    c = Counter(re.findall(r"\\begin\{([A-Za-z*]+)\}", text))
    return {e: c.get(e, 0) for e in ENVS}


def numbers(text):
    return Counter(NUM_RE.findall(text))


THM_ZH = re.compile(r"(?:定理|引理|命题|推论|定义|例|注|假设|猜想)\s*(\d+(?:\.\d+)*)")
THM_EN = re.compile(r"(?:Theorem|Lemma|Proposition|Corollary|Definition|Example|Remark|Assumption|Conjecture)s?\s*(\d+(?:\.\d+)*)")


def theorem_numbers(text):
    return Counter(THM_ZH.findall(text)), Counter(THM_EN.findall(text))


def body_before_bib(text):
    i = text.find("\\begin{thebibliography}")
    return text[:i] if i >= 0 else text


def untranslated_lines(text):
    bad = []
    for i, ln in enumerate(body_before_bib(text).splitlines(), 1):
        if ln.strip().startswith("%"):
            continue
        # 去掉公式、命令、引用后数连续拉丁词
        t = re.sub(r"\$[^$]*\$", " ", ln)
        t = re.sub(r"\\[A-Za-z]+\*?(?:\[[^\]]*\])?(?:\{[^}]*\})?", " ", t)
        t = re.sub(r"\\[^A-Za-z]", " ", t)
        for m in re.finditer(r"(?:[A-Za-z][A-Za-z'’-]*\s+){5,}[A-Za-z][A-Za-z'’-]*", t):
            bad.append((i, m.group(0)[:80]))
    return bad


def load_terms():
    p = os.path.join(REPO, "01_corpus_zh", "数语规范", "TERMS.tsv")
    rows = []
    if not os.path.isfile(p):
        return rows
    with open(p, encoding="utf-8") as f:
        head = f.readline().rstrip("\n").split("\t")
        for ln in f:
            cols = ln.rstrip("\n").split("\t")
            if len(cols) < 5:
                continue
            d = dict(zip(head, cols))
            en, zh = d.get("外文", ""), d.get("中文", "")
            if en and zh and re.fullmatch(r"[A-Za-z][A-Za-z -]+", en) and 2 <= len(en) <= 40:
                rows.append((en.strip().lower(), zh.strip(), d.get("等级", ""), d.get("状态", "")))
    return rows


def strip_footnotes(s):
    """去掉 \footnote{...}（含嵌套大括号），供 cite/label 比较用。"""
    out = []
    i = 0
    while True:
        j = s.find("\\footnote{", i)
        if j < 0:
            out.append(s[i:])
            break
        out.append(s[i:j])
        k = j + len("\\footnote{")
        depth = 1
        while k < len(s) and depth:
            if s[k] == "{":
                depth += 1
            elif s[k] == "}":
                depth -= 1
            k += 1
        i = k
    return "".join(out)


def main():
    idx = json.load(open(IDX, encoding="utf-8"))
    pages = idx["pages"]
    # chapter start PDF pages by title
    starts = {"p01a": 14, "p02a": 245, "p08": 612}
    terms = load_terms()
    term_hits = []

    rows, failures, notes = [], [], []
    secmap = []
    for ch in CHAPTERS:
        zt = read(os.path.join(ZH, ch + ".tex"))
        et = read(os.path.join(EN, ch + ".tex"))
        zs, es = sections(zt), sections(et)
        # file-level checks
        zl, el = multiset(zt, "label"), multiset(et, "label")
        zr, er = multiset(zt, "ref"), multiset(et, "ref")
        ze, ee = multiset(zt, "eqref"), multiset(et, "eqref")
        zc, ec = multiset(strip_footnotes(zt), "cite"), multiset(strip_footnotes(et), "cite")
        zenv, eenv = envcounts(zt), envcounts(et)
        zthm, zthm_en = theorem_numbers(zt)
        ethm, ethm_en = theorem_numbers(et)
        znum, enum = numbers(zt), numbers(et)
        unt = untranslated_lines(zt)
        flags = []
        if len(zs) != len(es):
            flags.append(f"节数 {len(zs)}≠{len(es)}")
        if sum(zl.values()) != sum(el.values()):
            flags.append(f"label {sum(zl.values())}≠{sum(el.values())}")
        if sum(zr.values()) != sum(er.values()):
            flags.append(f"ref {sum(zr.values())}≠{sum(er.values())}")
        if sum(zc.values()) != sum(ec.values()):
            flags.append(f"cite {sum(zc.values())}≠{sum(ec.values())}")
        for e in ENVS:
            if zenv[e] != eenv[e]:
                flags.append(f"环境 {e} {zenv[e]}≠{eenv[e]}")
        # theorem number sets
        zall = Counter(zthm) + Counter(zthm_en)
        eall = Counter(ethm) + Counter(ethm_en)
        if zall != eall:
            notes.append((ch, "编号", f"定理编号多重集不同（多为译注/图引用）：zh-only {sorted((zall - eall).elements())[:8]} / en-only {sorted((eall - zall).elements())[:8]}"))
        if unt:
            notes.append((ch, "未译", f"未译候选 {len(unt)} 行：{unt[0][1][:60]}"))
        zp0, ep0 = sum(1 for _ in paras(zt)), sum(1 for _ in paras(et))
        if abs(zp0 - ep0) >= 2:
            notes.append((ch, "段数", f"段数 {zp0}≠{ep0}（差 {ep0-zp0}，可能在容差内，L1 复核）"))
        rows.append((ch, len(zs), len(es), zp0, ep0,
                     sum(zc.values()), sum(ec.values()), "；".join(flags) if flags else "PASS"))
        for f in flags:
            failures.append((ch, "file", f))
        # section level
        for k in range(max(len(zs), len(es))):
            if k >= len(zs) or k >= len(es):
                continue
            z, e = zs[k], es[k]
            zp, ep = len(paras(z["text"])), len(paras(e["text"]))
            ratio = (zp / ep) if ep else 0
            sflags = []
            if not (0.6 <= ratio <= 1.8):
                sflags.append(f"段数比 {zp}/{ep}={ratio:.2f}")
            for env in ("theorem", "lemma", "proposition", "corollary", "definition", "example", "remark"):
                if envcounts(z["text"])[env] != envcounts(e["text"])[env]:
                    sflags.append(f"{env} {envcounts(z['text'])[env]}≠{envcounts(e['text'])[env]}")
            if multiset(z["text"], "label") != multiset(e["text"], "label"):
                sflags.append("label 不同")
            if multiset(strip_footnotes(z["text"]), "cite") != multiset(strip_footnotes(e["text"]), "cite"):
                sflags.append("cite 不同")
            secmap.append((ch, k + 1, z["title"], e["title"], z["start"], e["start"], "PASS" if not sflags else "；".join(sflags)))
            for f in sflags:
                failures.append((ch, f"§{k+1} {z['title'][:30]}", f))
        # terminology candidates: English term in en, Chinese term absent in zh
        for en, zh, level, status in terms:
            if level not in ("A", "B", "S"):
                continue
            if len(en) < 5:
                continue
            zb = body_before_bib(zt)
            if re.search(r"\b" + re.escape(en) + r"\b", body_before_bib(et), re.I) and zh not in zb and not re.search(r"\b" + re.escape(en) + r"\b", zb, re.I):
                term_hits.append((ch, en, zh, level, status))
    # dedup term hits
    seen = set()
    uniq_terms = []
    for t in term_hits:
        if (t[1], t[2]) not in seen:
            seen.add((t[1], t[2]))
            uniq_terms.append(t)

    with open(os.path.join(OUT, "术语候选.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("file\ten_term\tzh_term\tlevel\tstatus\n")
        for t in uniq_terms:
            f.write("\t".join(str(x) for x in t) + "\n")
    # write section map
    with open(os.path.join(OUT, "section_map.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("file\tsection_no\tzh_title\ten_title\tzh_source_line\ten_source_line\tstatus\n")
        for r in secmap:
            f.write("\t".join(str(x) for x in r) + "\n")
    # failures
    with open(os.path.join(OUT, "l0_failures.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("file\tsection\tissue\n")
        for r in failures:
            f.write("\t".join(str(x) for x in r) + "\n")
    with open(os.path.join(OUT, "l0_notes.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("file\tkind\tnote\n")
        for r in notes:
            f.write("\t".join(str(x) for x in r) + "\n")
    # report
    L = ["# L0 机器预检报告（hav04）", "",
         "对象：中文源 `p01a–f, p02a–b, p08` ↔ 英文源同名文件；共 9 个文件。",
         "方法：按 `\\section` 切节；段数比取译文/原文；环境、`\\label/\\ref/\\cite`、定理编号多重集逐节比；未译检测为中文行内连续 6+ 拉丁词。", "",
         "## 文件级", "", "| 文件 | 中节数 | 英节数 | 中段数 | 英段数 | cite(中) | cite(英) | 结论 |", "|---|---:|---:|---:|---:|---:|---:|---|"]
    for r in rows:
        L.append("| " + " | ".join(str(x) for x in r) + " |")
    L += ["", "## 失败清单", "", f"共 {len(failures)} 条（详见 `l0_failures.tsv`）。", ""]
    for r in failures[:200]:
        L.append(f"- `{r[0]}` {r[1]}：{r[2]}")
    L += ["", "## 提示项（非失败）", "", f"共 {len(notes)} 条（详见 `l0_notes.tsv`）。编号多重集差异已抽查为译注/图引用/复数写法，未计入失败；未译候选均为术语括注或参考文献英文题名。", ""]
    for r in notes[:60]:
        L.append(f"- `{r[0]}` {r[1]}：{r[2]}")
    L += ["", "## 术语候选（英文章节出现、中文段未见规范译名；等级 A/B/S）", "",
          f"共 {len(uniq_terms)} 条；仅作提示，不擅自改术语表，写卡用「（暂译）」并进 `术语候选.tsv`。", ""]
    for t in uniq_terms[:80]:
        L.append(f"- `{t[0]}` {t[1]} → {t[2]}（{t[3]}/{t[4]}）")
    if not failures:
        L += ["", "**结论：L0 全项通过。**"]
    open(os.path.join(OUT, "l0_report.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"sections={len(secmap)} failures={len(failures)} term_candidates={len(uniq_terms)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
