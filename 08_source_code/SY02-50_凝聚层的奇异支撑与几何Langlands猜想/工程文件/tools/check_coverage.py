"""check_coverage.py -- 对照底本编号，检查译本 section 是否漏译条目。

用法：python 工程文件/tools/check_coverage.py [--bundles DIR] [--sections DIR]
底本编号来源：AG_work/pages/pNNN.txt 的每页文本；编号形式如 4.2.6. / Theorem 4.2.6 /
Definition 4.2.6 / Proposition 4.2.6 / Corollary 4.2.6 / Lemma 4.2.6 / Remark 4.2.6 / Example 4.2.6 /
Conjecture 4.2.6 / Question 4.2.6。
译本编号来源：sections/*.tex 中 \numthm{4.2.6} 与 \textbf{4.2.6.}
"""
import argparse
import os
import re
import sys

LABEL = re.compile(r"^\s*(\d+\.\d+\.\d+)\.", re.M)
THM = re.compile(
    r"^(?:Theorem|Proposition|Lemma|Corollary|Definition|Remark|Example|Construction|Question|Conjecture)\s+(\d+\.\d+\.\d+)\.", re.M
)
TEX_NUM = re.compile(r"\\numthm\{([\d.]+)\}")
TEX_PARA = re.compile(r"\\textbf\{(\d+\.\d+\.\d+)\.\}")

SECTIONS = {
    "s01-intro": range(3, 17),
    "s02-quasismooth": range(16, 22),
    "s03-support": range(22, 33),
    "s04-indcoherent": range(33, 41),
    "s05-gci-koszul": range(41, 53),
    "s06-pointwise": range(53, 59),
    "s07-functorial": range(59, 75),
    "s08-stacks": range(75, 85),
    "s09-gci-stacks": range(85, 91),
    "s10-locsys": range(91, 102),
    "s11-global-nilpotent": range(102, 105),
    "s12-satake": range(105, 119),
    "s13-eisenstein": range(119, 126),
    "sA-actions": range(126, 129),
    "sB-maps": range(129, 134),
    "sC-thomason": range(134, 135),
    "sD-finite-generation": range(135, 136),
    "sE-e2": range(136, 139),
    "sF-hochschild": range(139, 147),
    "sG-hochschild-lie": range(147, 153),
    "sH-other": range(153, 159),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", default=os.path.join("AG_work", "pages"))
    ap.add_argument("--sections", default=os.path.join("源码", "sections"))
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    missing_total = 0
    for name, pages in SECTIONS.items():
        tex_path = os.path.join(a.sections, name + ".tex")
        labels = set()
        for p in pages:
            fp = os.path.join(a.pages, "p%03d.txt" % p)
            if not os.path.exists(fp):
                continue
            txt = open(fp, encoding="utf-8", errors="replace").read()
            labels |= set(LABEL.findall(txt))
            labels |= set(THM.findall(txt))
        if not labels:
            continue
        if not os.path.exists(tex_path):
            print("%-24s MISSING FILE  (%d labels)" % (name, len(labels)))
            missing_total += len(labels)
            continue
        tex = open(tex_path, encoding="utf-8", errors="replace").read()
        have = set(TEX_NUM.findall(tex)) | set(TEX_PARA.findall(tex))
        miss = sorted(labels - have, key=lambda s: [int(x) for x in s.split(".")])
        if miss:
            print("%-24s %3d/%3d 缺: %s" % (name, len(miss), len(labels), ", ".join(miss)))
            missing_total += len(miss)
        elif not a.quiet:
            print("%-24s %3d/%3d OK" % (name, 0, len(labels)))
    print("---- 缺号合计:", missing_total)
    return 0


if __name__ == "__main__":
    sys.exit(main())
