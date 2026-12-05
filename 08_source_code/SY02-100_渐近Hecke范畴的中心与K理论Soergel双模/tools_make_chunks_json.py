# -*- coding: utf-8 -*-
"""生成 work/chunks.json（flat list，字段与 translate_kit 兼容：id/from/to）。

额外字段：paper, source_file, lines, theme, chars, tokens, labels, refs, cites。
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
WORK = ROOT / "工程文件" / "work"
SLICES = ROOT / "source" / "slices"

# id -> (paper, source file, line range, from page, to page, theme)
META = [
    ("c01", "一篇", "source/tex_a/lusztig.tex", "57-152", 1, 5, "引言：Lusztig 猜想与本文结果"),
    ("c02", "一篇", "source/tex_a/lusztig.tex", "153-270", 6, 9, "渐近 Hecke 范畴的构造"),
    ("c03", "一篇", "source/tex_a/lusztig.tex", "271-355", 10, 12, "中心的一般理论：多融合、Drinfeld 中心、H-归约"),
    ("c04", "一篇", "source/tex_a/lusztig.tex", "356-456", 13, 15, "有限 Weyl 群与例外胞的中心"),
    ("c05", "一篇", "source/tex_a/lusztig.tex", "457-597", 16, 18, "二面体情形：代数、A_n 融合规则、伴随部分"),
    ("c06", "一篇", "source/tex_a/lusztig.tex", "598-717", 19, 21, "二面体情形：渐近 Hecke 范畴与 A_n 融合规则中心"),
    ("c07", "一篇", "source/tex_a/lusztig.tex", "718-858", 22, 24, "二面体情形：Ad(C_n) 的中心"),
    ("c08", "一篇", "source/tex_a/lusztig.tex", "859-965", 25, 27, "H_3 与 H_4 型"),
    ("c09", "一篇", "source/tex_a/lusztig.tex", "966-1123", 28, 34, "无限 Coxeter 群的例子"),
    ("d01", "二篇", "source/tex_b/Inhalt/intro.tex", "1-104", 35, 38, "引言"),
    ("d02", "二篇", "source/tex_b/Inhalt/equivariantkmotives.tex", "1-101", 39, 41, "等变 K-理论与 K-动元的预备"),
    ("d03", "二篇", "source/tex_b/Inhalt/stratifiedkmotives.tex", "1-147", 42, 45, "分层等变 K-动元"),
    ("d04", "二篇", "source/tex_b/Inhalt/flagvariety.tex", "1-117", 46, 48, "K-理论 Soergel 双模（前半）"),
    ("d05", "二篇", "source/tex_b/Inhalt/flagvariety.tex", "118-230", 49, 50, "K-理论 Soergel 双模（后半）"),
    ("d06", "二篇", "source/tex_b/Inhalt/kmotivesonflagvarieties.tex", "1-39", 51, 54, "用 K-动元描述 K-理论 Soergel 双模"),
]


def stats(path: pathlib.Path):
    s = path.read_text(encoding="utf-8", errors="replace")
    body = re.sub(r"(?<!\\)%.*", "", s)
    return dict(
        chars=len(body),
        tokens=len(body) // 2,
        labels=re.findall(r"\\label\{([^}]+)\}", s),
        refs=re.findall(r"\\(?:ref|eqref|autoref|pageref|Cref|cref)\{([^}]+)\}", s),
        cites=re.findall(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}", s),
    )


def main():
    out = []
    for cid, paper, src, lines, a, b, theme in META:
        st = stats(SLICES / f"{cid}.tex")
        out.append(
            dict(
                id=cid,
                from_=None,
            )
        )
        out[-1] = {
            "id": cid,
            "paper": paper,
            "source_file": src,
            "lines": lines,
            "from": a,
            "to": b,
            "theme": theme,
            "chars": st["chars"],
            "tokens": st["tokens"],
            "labels": st["labels"],
            "refs": st["refs"],
            "cites": st["cites"],
        }
    (WORK / "chunks.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("chunks:", len(out))
    for c in out:
        print(" ", c["id"], "p%d-%d" % (c["from"], c["to"]), c["chars"], "chars,",
              len(c["labels"]), "labels,", len(c["refs"]), "refs,", len(c["cites"]), "cites")


if __name__ == "__main__":
    main()
