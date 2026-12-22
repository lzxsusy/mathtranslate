#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""WIT-2018-MINI-INFO-THEORY 译稿自动审计。

用法（在工程根目录）：
  python -X utf8 tools/audit_translation.py --orig-tex <original.tex> --orig-aux <orig_build.aux>

原文是 arXiv:1805.11965v5 的 e-print（gzip 解压后是单个 original.tex）；orig_build.aux
由把 original.tex 用 XeLaTeX 编译至少两遍得到。原始文件不入库，只作审计输入。

检查不依赖模型自评：标签、文献引用、题注、脚注、显示公式、编号、字形、回译词汇
全部由脚本从源文件现算。任何硬红灯都会使退出码非零。
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "源码"
CH = SRC / "chapters"
REPORT = ROOT / "工程文件" / "reports" / "audit_report.json"

BODY = [
    "10_ch1.tex",
    "11_ch2.tex",
    "12_ch3.tex",
    "12a_ch3_1_2.tex",
    "12b_ch3_3_4.tex",
    "12c_ch3_5.tex",
    "12d_ch3_6_8.tex",
    "13_ch4.tex",
    "13a_ch4_1.tex",
    "13b_ch4_2a.tex",
    "13c_ch4_2b.tex",
    "13d_ch4_3.tex",
]
ALL_TEX = BODY + ["00_title.tex", "01_editorial.tex", "20_appA.tex", "21_appB.tex", "22_references.tex"]
HAN = re.compile(r"[\u3400-\u9fff]")

DISPLAY_PAT = re.compile(
    r"\\be(?![A-Za-z])(.*?)\\ee(?![A-Za-z])"
    r"|\\begin\{(equation\*?|align\*?|eqnarray\*?|gather\*?|multline\*?|displaymath)\}"
    r"(.*?)(?:\\end\{\2\}|\\ee)"
    r"|\$\$(.*?)\$\$",
    re.S,
)


def read(path: Path, enc: str = "utf-8") -> str:
    return path.read_text(encoding=enc, errors="replace")


def strip_comments(s: str) -> str:
    return re.sub(r"(?<!\\)%[^\n]*", "", s)


def strip_notes(s: str) -> str:
    for env in ("yizhu", "jiaokan"):
        s = re.sub(r"\\begin\{" + env + r"\}.*?\\end\{" + env + r"\}", "", s, flags=re.S)
    return s


def canon_display(x: str) -> str:
    """只做等价的书写归一：空白、原稿的 \\zut/\\zotimes 宏、单字符上下标花括号、句末标点。"""
    x = re.sub(r"\s+", "", x)
    x = re.sub(r"\\zut(?![A-Za-z])", lambda m: "{[N]}", x)
    x = re.sub(r"\\zotimes(?![A-Za-z])", lambda m: "{\\otimes N}", x)
    x = re.sub(r"([_^])\{([A-Za-z0-9]+)\}", lambda m: m.group(1) + m.group(2), x)
    return x.rstrip(".,;:")


def display_chunks(s: str) -> list[str]:
    out = []
    for m in DISPLAY_PAT.finditer(s):
        for g in (1, 3, 4):
            if m.group(g) is not None:
                out.append(canon_display(m.group(g)))
                break
    return out


def aux_map(path: Path) -> dict[str, tuple[str, str]]:
    s = read(path, "latin-1")
    return {
        m.group(1): (m.group(2), m.group(3))
        for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{(\d+)\}", s)
    }


def suspicious_english_runs(s: str) -> list[str]:
    """在中文正文（已去注释/注框/公式/命令）中找连续 ≥6 个英文词的残留。"""
    s = strip_comments(strip_notes(s))
    s = re.sub(r"\\begin\{[^}]+\}.*?\\end\{[^}]+\}", " ", s, flags=re.S)
    s = re.sub(r"\$\$.*?\$\$", " ", s, flags=re.S)
    s = re.sub(r"\$.*?\$", " ", s, flags=re.S)
    s = re.sub(r"\\[A-Za-z]+\*?(?:\[[^\]]*\])?(?:\{[^{}]*\})?", " ", s)
    runs = re.findall(r"[A-Za-z]{2,}(?:[\s,;:()\-]+[A-Za-z]{2,}){5,}", s)
    return [" ".join(x.split())[:140] for x in runs]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--orig-tex", type=Path, default=None)
    ap.add_argument("--orig-aux", type=Path, default=None)
    args = ap.parse_args()

    body = "\n".join(read(CH / f) for f in BODY)
    full_tex = "\n".join(read(CH / f) for f in ALL_TEX)
    body_clean = strip_comments(body)
    body_nonotes = strip_notes(body_clean)
    report: dict = {}
    fails: list[str] = []

    # ---------- 内部结构 ----------
    labels_body = re.findall(r"\\label\{([^}]+)\}", body_clean)
    bib_keys = re.findall(r"\\bibitem\{([^}]+)\}", read(CH / "22_references.tex"))
    footnotes = len(re.findall(r"\\footnote\{", body_clean))
    full_tex_clean = strip_comments(full_tex)
    yizhu = len(re.findall(r"\\begin\{yizhu\}", full_tex_clean))
    jiaokan = len(re.findall(r"\\begin\{jiaokan\}", full_tex_clean))
    report["structure"] = {
        "body_files": len(BODY),
        "labels_in_body": len(labels_body),
        "labels_unique": len(set(labels_body)),
        "footnotes": footnotes,
        "yizhu_notes": yizhu,
        "jiaokan_notes": jiaokan,
        "bibitems": len(bib_keys),
        "bibitems_unique": len(set(bib_keys)),
        "han_chars_body": len(HAN.findall(body_nonotes)),
        "han_chars_notes": len(HAN.findall(body_clean)) - len(HAN.findall(body_nonotes)),
        "han_chars_all_tex": len(HAN.findall(strip_comments(full_tex))),
    }
    if len(labels_body) != len(set(labels_body)):
        fails.append("正文存在重复 label")
    if footnotes != 11:
        fails.append(f"脚注数 {footnotes} != 11")
    if (yizhu, jiaokan) != (3, 4):
        fails.append(f"注框数 ({yizhu},{jiaokan}) != (3,4)")
    if len(bib_keys) != 18 or len(set(bib_keys)) != 18:
        fails.append("参考文献 bibitem 数不为 18 或不唯一")

    # ---------- 版式/编译日志 ----------
    log = read(SRC / "main.log") if (SRC / "main.log").exists() else ""
    diagnostics = {
        "log_present": bool(log),
        "overfull_hbox": len(re.findall(r"^Overfull \\hbox", log, re.M)),
        "underfull_hbox": len(re.findall(r"^Underfull \\hbox", log, re.M)),
        "missing_character": len(re.findall(r"Missing character:", log)),
        "undefined_control_sequence": len(re.findall(r"Undefined control sequence", log)),
        "latex_warnings": len(re.findall(r"LaTeX Warning:", log)),
        "fancyhdr_warnings": len(re.findall(r"Package fancyhdr Warning:", log)),
        "rerun_warnings": len(re.findall(r"Rerun to get", log)),
    }
    report["diagnostics"] = diagnostics
    for k in ("overfull_hbox", "missing_character", "undefined_control_sequence", "latex_warnings", "fancyhdr_warnings", "rerun_warnings"):
        if diagnostics[k]:
            fails.append(f"编译诊断 {k}={diagnostics[k]}")

    # ---------- 原稿对账 ----------
    if args.orig_tex:
        raw = read(args.orig_tex)
        if r"\begin{document}" in raw and r"\end{document}" in raw:
            raw_doc = raw[raw.index(r"\begin{document}"): raw.index(r"\end{document}")]
        else:
            raw_doc = raw
        # 只取正文（引言到致谢），不含原始 titlepage/TOC/紧接的文献表。
        if r"\section{Introduction}" in raw_doc:
            raw_body = raw_doc[raw_doc.index(r"\section{Introduction}"):]
            for cut in (r"\vskip1cm", r"\bibliographystyle"):
                if cut in raw_body:
                    raw_body = raw_body[:raw_body.index(cut)]
        else:
            raw_body = raw_doc
        raw_clean = strip_comments(raw_body)
        labels_o = re.findall(r"\\label\{([^}]+)\}", raw_clean)
        cites_o = [x.strip() for g in re.findall(r"\\cite\{([^}]+)\}", raw_clean) for x in g.split(",")]
        cites_t = [x.strip() for g in re.findall(r"\\cite\{([^}]+)\}", body_clean) for x in g.split(",")]
        foot_o = len(re.findall(r"\\footnote\{", raw_clean))
        disp_o = display_chunks(raw_clean)
        disp_t = display_chunks(body_clean)
        co, ct = collections.Counter(disp_o), collections.Counter(disp_t)
        missing_disp = list((co - ct).elements())
        extra_disp = list((ct - co).elements())
        raw_bib = re.findall(r"\\bibitem\{([^}]+)\}", read(args.orig_tex))
        report["against_original"] = {
            "original_labels": len(labels_o),
            "original_labels_unique": len(set(labels_o)),
            "extra_labels_in_body": sorted(set(labels_body) - set(labels_o)),
            "original_cite_commands": len(re.findall(r"\\cite\{([^}]+)\}", raw_clean)),
            "citation_keys_equal": collections.Counter(cites_o) == collections.Counter(cites_t),
            "citation_keys_original": len(cites_o),
            "citation_keys_translation": len(cites_t),
            "original_footnotes": foot_o,
            "footnotes_equal": foot_o == footnotes,
            "display_chunks_original": len(disp_o),
            "display_chunks_translation": len(disp_t),
            "display_missing_or_changed": len(missing_disp),
            "display_extra_intentional": len(extra_disp),
            "display_extra_preview": [x[:160] for x in extra_disp[:5]],
            "bibkeys_order_equal": raw_bib == bib_keys,
            "bibkeys_original": len(raw_bib),
        }
        report["against_original"]["missing_labels"] = sorted(set(labels_o) - set(labels_body))
        ao = report["against_original"]
        if ao["missing_labels"]:
            fails.append(f"缺少原文 labels: {ao['missing_labels'][:5]}")
        if ao["extra_labels_in_body"]:
            fails.append(f"正文多出 labels: {ao['extra_labels_in_body'][:5]}")
        if not ao["citation_keys_equal"]:
            fails.append("cite key 多重集不一致")
        if not ao["footnotes_equal"]:
            fails.append("脚注数与原稿不一致")
        if missing_disp:
            fails.append(f"显示公式缺失或改动 {len(missing_disp)} 个")
        if not ao["bibkeys_order_equal"]:
            fails.append("bibitem 顺序/键与原稿不一致")
        if extra_disp:
            # 本工程唯一允许的额外显示式：把原稿的一句行内不等式改为无编号显示式
            ok = len(extra_disp) == 1 and r"\widehatN=NN'" in extra_disp[0] and "2^{-N'S_{\\mathrm{cl}}" in extra_disp[0]
            ao["extra_display_is_intentional"] = ok
            if not ok:
                fails.append("出现了非预期的额外显示公式")
        else:
            ao["extra_display_is_intentional"] = True

    if args.orig_aux:
        ao_map = aux_map(args.orig_aux)
        at_map = aux_map(SRC / "main.aux")
        mism = []
        for k, v in ao_map.items():
            if k not in at_map:
                mism.append([k, "missing", list(v)])
            elif at_map[k][0] != v[0]:
                mism.append([k, "number", list(v), list(at_map[k])])
        report["numbering"] = {
            "original_aux_entries": len(ao_map),
            "translated_aux_entries": len(at_map),
            "mismatches": len(mism),
            "examples": mism[:10],
        }
        if mism:
            fails.append(f"原/译编号 {len(mism)} 处不一致")

    # ---------- 语体/残留 ----------
    runs = []
    for f in BODY:
        runs += [(f, r) for r in suspicious_english_runs(read(CH / f))]
    report["language"] = {
        "suspicious_english_runs": len(runs),
        "suspicious_examples": runs[:10],
    }
    # 只查一组在简体中文译稿中不应用的繁体/异体字；命中仅提示人工看，不直接判错。
    trad = "個們來說時會為這來裏裡麼將對應從無數學點線體實際間關係與並發現義譯註證據給覺讓還樣嗎雖權價錢內兩寫畫備週確認識語詞讀聽見觀結論爲於後"
    trad_hits = {}
    for ch in dict.fromkeys(trad):
        n = body_clean.count(ch)
        if n:
            trad_hits[ch] = n
    report["language"]["traditional_char_ge_hits"] = trad_hits
    if runs:
        fails.append(f"中文正文疑有 {len(runs)} 段未译英文")
    if trad_hits:
        fails.append(f"正文命中繁体/异体字候选: {trad_hits}")

    # ---------- 来源卫生（黑名单关键词只以码位保存在脚本中，报告不回显原文） ----------
    bad_terms = [
        bytes.fromhex("e79fa5e4b98e").decode(),      # 代码位构造，避免在审计脚本中出现字面词
        bytes.fromhex("e799bee5baa6e799bee7a791").decode(),
        bytes.fromhex("e7ae80e4b9a6").decode(),
        bytes.fromhex("e585ace4bca1e58fb7").decode(),
        bytes.fromhex("e58d9ae5aea2").decode(),
        "zhihu", "baike", "csdn", "jianshu",
    ]
    bad_hits = []
    text_ext = {".md", ".tex", ".tsv", ".py", ".json", ".txt", ".sha256"}
    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in text_ext:
            continue
        if p.resolve() == Path(__file__).resolve():
            continue
        if any(part in {"build", "__pycache__"} for part in p.parts):
            continue
        t = read(p)
        for term in bad_terms:
            if term.lower() in t.lower():
                bad_hits.append({"file": str(p.relative_to(ROOT)), "term_len": len(term)})
    report["hygiene"] = {"blacklist_hits": len(bad_hits), "hits": bad_hits[:10]}
    if bad_hits:
        fails.append(f"来源黑名单命中 {len(bad_hits)} 处")

    # ---------- PDF ----------
    pdf = SRC / "main.pdf"
    if pdf.exists():
        try:
            from pypdf import PdfReader
            report["pdf"] = {"pages": len(PdfReader(str(pdf)).pages), "bytes": pdf.stat().st_size}
        except Exception as exc:  # pypdf 缺失不应掩盖内容闸门，但记录警告
            report["pdf"] = {"error": repr(exc)}

    report["hard_failures"] = fails
    report["status"] = "PASS" if not fails else "FAIL"
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
