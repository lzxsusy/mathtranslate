#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""prep_source.py — SY02-55 施工准备：页文/页图、源切分、页锚、条目表、编号映射。

产出（工程根 = 08_source_code/SY02-55_.../）：
    work/pages/pNNN.png            PDF 页面图（150 dpi，超 400KB 降 120dpi）
    work/src/pdfpage/pNNN.txt      单页文本层
    work/src/pdftext.txt           全书文本层
    work/src/s01.tex … s12.tex     英文章节切片（已插 \\srcpage、已消 \\label/\\ref/\\cite）
    work/src/refs.tex              参考文献切片
    work/labels.tsv                标签 → 类型/编号
    work/条目总表.tsv              类型/编号/页/文件/行号
    work/sections.json             给 check_sections.py（页表 + 类型序列 + 计数）
"""
import argparse
import json
import re
import sys
from pathlib import Path

import fitz

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ENV2TYPE = {
    "thm": "Theorem", "prop": "Proposition", "propconstr": "Proposition-Construction",
    "lem": "Lemma", "lemconstr": "Lemma-Construction", "cor": "Corollary",
    "defn": "Definition", "conj": "Conjecture", "rem": "Remark", "ax": "Axiom",
    "qthm": "Quasi-Theorem", "qlem": "Quasi-Lemma", "qprop": "Quasi-Proposition",
    "corconj": "Corollary-of-Conjecture", "quest": "Question", "claim": "Claim",
}
REF_MACROS = {
    "thmref": "定理", "lemref": "引理", "propref": "命题", "corref": "推论",
    "conjref": "猜想", "remref": "注", "qthmref": "准定理", "questref": "问题",
    "secref": "节", "propconstrref": "命题—构造", "lemconstrref": "引理—构造",
}
TYPE_WORD = {
    "Theorem": "定理", "Proposition": "命题", "Lemma": "引理", "Corollary": "推论",
    "Definition": "定义", "Conjecture": "猜想", "Remark": "注",
    "Quasi-Theorem": "准定理", "Quasi-Lemma": "准引理", "Quasi-Proposition": "准命题",
    "Proposition-Construction": "命题—构造", "Lemma-Construction": "引理—构造",
    "Corollary-of-Conjecture": "猜想推论", "Question": "问题", "Claim": "断言",
    "Axiom": "公理",
}
CITE_LOC = [
    (r"\bSect\.?\s*", "第 "), (r"\bSec\.?\s*", "第 "), (r"\bCh\.?\s*", "第 "),
    (r"\bChap\.?\s*", "第 "), (r"\bPart\s*", "第 "), (r"\bVol\.?\s*", "第 "),
    (r"\bTheorem\s*", "定理 "), (r"\bThm\.?\s*", "定理 "),
    (r"\bCorollary\s*", "推论 "), (r"\bCor\.?\s*", "推论 "),
    (r"\bProposition\s*", "命题 "), (r"\bLemma\s*", "引理 "),
    (r"\bDef\.?\s*", "定义 "), (r"\bEq\.?\s*", "式 "), (r"\bExample\s*", "例 "),
    (r"\bloc\.\s*cit\.", "同前引"), (r"\bop\.\s*cit\.", "前引"), (r"\bibid\.", "同上"),
]
SECTION_TITLES = [
    "Introduction", "A roadmap to the contents", "The theory of singular support",
    "Statement of the categorical geometric Langlands conjecture", "The Hecke action",
    "The Whittaker model", "Parabolic induction", "The degenerate Whittaker model",
    "The extended Whittaker model", "The gluing procedure",
    "Compatibility with Kac-Moody localization and opers",
    "The proof modulo the conjectures",
]


def norm_words(s):
    s = s.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff").replace("ﬃ", "ffi")
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def build_index(text):
    out, idx = [], []
    for i, ch in enumerate(text):
        c = ch.lower()
        if c.isascii() and c.isalnum():
            out.append(c)
            idx.append(i)
    return "".join(out), idx


def clean_locator(opt):
    s = opt
    for pat, rep in CITE_LOC:
        s = re.sub(pat, rep, s)
    return s


def subst_refs(text, label_map, stats):
    # \cite[opt]{key} / \cite{key}
    def cite_opt(m):
        opt, key = m.group(1), m.group(2)
        stats["cite"] += 1
        return f"［{key}，{clean_locator(opt)}］"

    text = re.sub(r"\\cite\[([^\]]*)\]\{([^}]*)\}", cite_opt, text)
    text = re.sub(r"\\cite\{([^}]*)\}",
                  lambda m: (stats.__setitem__("cite", stats["cite"] + 1),
                             f"［{m.group(1)}］")[1], text)
    # 带类型词的参考宏
    for mac, word in REF_MACROS.items():
        def rep(m, word=word, mac=mac):
            lab = m.group(1)
            t = label_map.get(lab)
            if not t:
                stats["miss"].append(f"{mac}:{lab}")
                return f"{word}〔?{lab}〕"
            kind, num = t
            if mac == "secref":
                return "引言" if num == "0" else f"第 {num} 节"
            return f"{word} {num}"
        text = re.sub(r"\\" + mac + r"\{([^}]*)\}", rep, text)
    # \eqref
    def eqrep(m):
        lab = m.group(1)
        t = label_map.get(lab)
        stats["eqref"] += 1
        if not t:
            stats["miss"].append(f"eqref:{lab}")
            return "式〔?〕"
        return f"式 ({t[1]})"

    text = re.sub(r"\\eqref\{([^}]*)\}", eqrep, text)
    # 裸 \ref
    def bare(m):
        lab = m.group(1)
        t = label_map.get(lab)
        stats["ref"] += 1
        if not t:
            stats["miss"].append(f"ref:{lab}")
            return "〔?〕"
        kind, num = t
        if kind == "Section":
            return "引言" if num == "0" else f"第 {num} 节"
        if kind == "Equation":
            return f"({num})"
        return f"{TYPE_WORD.get(kind, kind)} {num}"

    text = re.sub(r"\\ref\{([^}]*)\}", bare, text)
    # 删 label
    text = re.sub(r"\\label\{[^}]*\}", "", text)
    return text



def math_mask(lines):
    """标记每行是否位于行间公式内，以及公式起始行（1-based）。"""
    n = len(lines)
    in_math = [False] * (n + 2)
    mstart = [0] * (n + 2)
    depth = 0
    start = 0
    dd_open = False
    dd_start = 0
    for i, ln in enumerate(lines, 1):
        s = re.sub(r"(?<!\\)%.*$", "", ln)
        opens = len(re.findall(r"\\begin\{(?:equation|multline|align|gather|eqnarray)\*?\}", s)) \
            + len(re.findall(r"(?<!\\)\\\[", s))
        closes = len(re.findall(r"\\end\{(?:equation|multline|align|gather|eqnarray)\*?\}", s)) \
            + len(re.findall(r"(?<!\\)\\\]", s))
        if depth > 0 or dd_open:
            in_math[i] = True
            mstart[i] = start if depth > 0 else dd_start
        if opens > closes and depth == 0:
            start = i
        depth += opens - closes
        if depth < 0:
            depth = 0
        nd = len(re.findall(r"(?<!\\)\$\$", s))
        if nd % 2 == 1:
            if not dd_open:
                dd_open = True
                dd_start = i
            else:
                dd_open = False
    return in_math, mstart

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--src", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    root = Path(args.out)
    W = root / "工程文件/work"
    (W / "pages").mkdir(parents=True, exist_ok=True)
    (W / "src/pdfpage").mkdir(parents=True, exist_ok=True)

    doc = fitz.open(args.pdf)
    n_pdf = doc.page_count
    print(f"PDF 共 {n_pdf} 页")

    pdf_text = []
    for i in range(n_pdf):
        t = doc[i].get_text("text")
        pdf_text.append(t)
        (W / "src/pdfpage" / f"p{i+1:03d}.txt").write_text(t, encoding="utf-8")
        png = W / "pages" / f"p{i+1:03d}.png"
        if not png.exists():
            pix = doc[i].get_pixmap(dpi=150)
            pix.save(str(png))
            if png.stat().st_size > 400 * 1024:
                doc[i].get_pixmap(dpi=120).save(str(png))
    (W / "src/pdftext.txt").write_text(
        "".join(f"===== PDF PAGE {i+1} =====\n{t}" for i, t in enumerate(pdf_text)),
        encoding="utf-8")
    print("页图与页文本完成")

    npages = [norm_words(t) for t in pdf_text]
    starts = {1: 1}
    for sec in range(2, 13):
        key = f"{sec - 1} {norm_words(SECTION_TITLES[sec - 1])}"
        cands = [i + 1 for i in range(n_pdf) if key in npages[i]]
        later = [p for p in cands if p >= starts[sec - 1]]
        starts[sec] = later[0] if later else (cands[0] if cands else None)
        print(f"  §{sec - 1:2d} {SECTION_TITLES[sec - 1][:38]!r:42s} -> p.{starts[sec]}")
    s12 = starts[12]
    ref_page = next((i + 1 for i in range(s12 - 1, n_pdf) if "references" in npages[i]), n_pdf)
    print(f"  References -> p.{ref_page}")
    starts[13] = ref_page

    # ---------- 读 TeX ----------
    src = Path(args.src).read_text(encoding="utf-8", errors="replace")
    lines = src.splitlines()
    sec_lines = [i for i, ln in enumerate(lines, 1) if re.match(r"\\section\*?\{", ln)]
    assert len(sec_lines) == 12, sec_lines
    bib_line = next(i for i, ln in enumerate(lines, 1)
                    if ln.strip().startswith(r"\begin{thebibliography}"))
    slices = {}
    for k, st in enumerate(sec_lines):
        en = sec_lines[k + 1] - 1 if k + 1 < len(sec_lines) else bib_line - 1
        slices[k + 1] = (st, en)

    # ---------- 编号模拟 ----------
    lab_re = re.compile(r"\\label\{([^}]*)\}")
    cur = {"sec": 0, "sub": 0, "subsub": 0, "eq": 0}
    target = None
    label_map, items = {}, []
    cur_sec = 0
    for i, ln in enumerate(lines, 1):
        s = re.sub(r"(?<!\\)%.*$", "", ln)
        _map_labels = True
        if re.match(r"\\section\*?\{", s):
            cur_sec += 1
            if s.startswith(r"\section*"):
                cur["eq"] = 0
                target = ("Section", "0")
            else:
                cur["sec"] += 1
                cur["sub"] = cur["subsub"] = 0
                cur["eq"] = 0
                target = ("Section", str(cur["sec"]))
        elif re.match(r"\\ssec\b", s):
            cur["sub"] += 1
            cur["subsub"] = 0
            target = ("Subsection", f"{cur['sec']}.{cur['sub']}")
        elif re.match(r"\\sssec\b", s):
            cur["subsub"] += 1
            target = ("Subsubsection", f"{cur['sec']}.{cur['sub']}.{cur['subsub']}")
        else:
            m = re.search(r"\\begin\{(" + "|".join(ENV2TYPE) + r")\}", s)
            if m:
                cur["subsub"] += 1
                num = f"{cur['sec']}.{cur['sub']}.{cur['subsub']}"
                target = (ENV2TYPE[m.group(1)], num)
                items.append({"sec": cur_sec, "type": ENV2TYPE[m.group(1)],
                              "num": num, "line": i})
            elif re.search(r"\\begin\{(equation|multline)\}", s):
                cur["eq"] += 1
                target = ("Equation", f"{cur['sec']}.{cur['eq']}")
        for m in lab_re.finditer(ln):
            if target:
                label_map[m.group(1)] = target
    print(f"编号条目 {len(items)} 个；标签 {len(label_map)} 个")

    # ---------- 页锚定位 ----------
    def page_head(p):
        rows = pdf_text[p - 1].splitlines()
        while rows:
            r = rows[0].strip()
            if (not r or re.fullmatch(r"\d+", r) or re.fullmatch(r"\d+(\.\d+)*\.?", r)
                    or re.fullmatch(r"\(\d+\)", r)
                    or "GEOMETRIC LANGLANDS CONJECTURE" in r.upper()
                    or "DENNIS GAITSGORY" in r.upper() or "arXiv" in r):
                rows.pop(0)
            else:
                break
        return " ".join(rows[:6])

    norm_all, idx_all = build_index(src)

    def locate(phrase, from_char):
        words = norm_words(phrase).split()
        if not words:
            return None
        for k in range(min(len(words), 14), 2, -1):
            key = "".join(words[:k])
            if len(key) < 12:
                continue
            pos = norm_all.find(key)
            while pos >= 0:
                if idx_all[pos] >= from_char:
                    return idx_all[pos]
                pos = norm_all.find(key, pos + 1)
        return None

    off_file = W / "page_offsets.json"
    if off_file.exists():
        off = json.loads(off_file.read_text(encoding="utf-8"))
        page_char = {int(k): v for k, v in off.items()}
        print(f"页首定位：用词级对齐结果（{len(page_char)} 页）")
    else:
        page_char, cursor = {}, 0
        for p in range(1, n_pdf + 1):
            c = locate(page_head(p), cursor)
            page_char[p] = c
            if c is not None:
                cursor = c
        known = sorted((p, c) for p, c in page_char.items() if c is not None)
        for p in range(1, n_pdf + 1):
            if page_char[p] is None:
                prev = max([c for pp, c in known if pp < p], default=0)
                nxt = min([c for pp, c in known if pp > p], default=len(src))
                page_char[p] = int((prev + nxt) / 2)
        print(f"页首定位：命中 {len(known)}/{n_pdf}")

    line_of_char = [1] * (len(src) + 2)
    ln = 1
    for i, ch in enumerate(src):
        line_of_char[i] = ln
        if ch == "\n":
            ln += 1
    line_of_char[len(src)] = ln

    # ---------- 生成切片 ----------
    in_math, mstart = math_mask(lines)
    stats = {"cite": 0, "eqref": 0, "ref": 0, "miss": []}
    meta, total_miss = [], 0
    for sec in range(1, 13):
        a, b = slices[sec]
        p_start = starts[sec]
        p_end = starts[sec + 1] if sec < 12 else ref_page
        anchor_at = {}
        prev = a - 1
        for p in range(p_start, p_end + 1):
            tl = line_of_char[min(page_char[p], len(src) - 1)]
            guard = 0
            while tl > a and in_math[tl] and guard < 300:
                tl = mstart[tl] if 0 < mstart[tl] < tl else tl - 1
                guard += 1
            if tl < prev:
                tl = prev
            prev = tl
            if tl < a:
                anchor_at.setdefault(a, []).append(p)
            elif tl > b:
                anchor_at.setdefault(b + 1, []).append(p)
            else:
                anchor_at.setdefault(tl, []).append(p)
        out, emitted = [], []
        for lineno in range(a, b + 1):
            for p in anchor_at.get(lineno, []):
                if p not in emitted:
                    out.append(f"\\srcpage{{{p}}}")
                    emitted.append(p)
            out.append(lines[lineno - 1])
        for p in anchor_at.get(b + 1, []):
            if p not in emitted:
                out.append(f"\\srcpage{{{p}}}")
                emitted.append(p)
        # 若 \srcpage 落在行间公式内，上移到公式开始之前
        oim, oms = math_mask(out)
        k = 0
        guard = 0
        while k < len(out) and guard < 50:
            if re.fullmatch(r"\\srcpage\{\d+\}", out[k].strip()) and oim[k + 1]:
                st = oms[k + 1] if oms[k + 1] else k
                if 0 < st <= k + 1:
                    mv = out.pop(k)
                    out.insert(st - 1, mv)
                    oim, oms = math_mask(out)
                    guard += 1
                    continue
            k += 1
        # \srcpage 放到 \section 之后
        if len(out) >= 2 and out[0].startswith("\\srcpage") and out[1].startswith("\\section"):
            out[0], out[1] = out[1], out[0]
        missing = [p for p in range(p_start, p_end + 1) if p not in emitted]
        total_miss += len(missing)
        text = "\n".join(out) + "\n"
        text = subst_refs(text, label_map, stats)
        (W / "src" / f"s{sec:02d}.tex").write_text(text, encoding="utf-8")
        secitems = [it for it in items if it["sec"] == sec]
        n_eq = len(re.findall(r"\\begin\{(?:equation|multline)\}", lines[a - 1:b].__str__()))
        blk = "\n".join(lines[a - 1:b])
        meta.append({
            "sec": sec, "printed": sec - 1,
            "pages": list(range(p_start, p_end + 1)),
            "n_pages": p_end - p_start + 1,
            "chars": len(text),
            "n_items": len(secitems),
            "by_type": {t: sum(1 for x in secitems if x["type"] == t)
                        for t in sorted({x["type"] for x in secitems})},
            "eq": len(re.findall(r"\\begin\{(?:equation|multline)\}", blk)),
            "ssec": len(re.findall(r"^\s*\\ssec\b", blk, re.M)),
            "sssec": len(re.findall(r"^\s*\\sssec\b", blk, re.M)),
            "missing_anchor": missing, "range": [a, b],
            "seq": [[it["type"], it["num"]] for it in secitems],
        })
        print(f"  s{sec:02d}: 行{a}-{b} 页{p_start}-{p_end} 条目{len(secitems)} "
              f"锚{len(emitted)} eq{meta[-1]['eq']} ssec{meta[-1]['ssec']} 缺{missing}")

    ra, rb = bib_line, len(lines)
    (W / "src/refs.tex").write_text("\n".join(lines[ra - 1:rb]) + "\n", encoding="utf-8")

    with open(W / "labels.tsv", "w", encoding="utf-8", newline="") as f:
        f.write("label\tkind\tnumber\n")
        for k, v in sorted(label_map.items()):
            f.write(f"{k}\t{v[0]}\t{v[1]}\n")

    (W / "sections.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1),
                                     encoding="utf-8")

    with open(W / "条目总表.tsv", "w", encoding="utf-8", newline="") as f:
        f.write("节\t类型\t编号\tPDF页\t源文件\t源行号\n")
        for it in items:
            pg = max([p for p in range(1, n_pdf + 1)
                      if line_of_char[min(page_char[p], len(src) - 1)] <= it["line"]],
                     default=1)
            f.write(f"{it['sec']}\t{it['type']}\t{it['num']}\t{pg}\t"
                    f"src/s{it['sec']:02d}.tex\t{it['line']}\n")

    print(f"引用替换：cite {stats['cite']} eqref {stats['eqref']} ref {stats['ref']} "
          f"未解析 {len(stats['miss'])} {stats['miss'][:8]}")
    print(f"页锚缺失合计 {total_miss}")
    print("完成")


if __name__ == "__main__":
    main()
