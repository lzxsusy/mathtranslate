# -*- coding: utf-8 -*-
"""glc5 复核：把卡里**作为定理引用**的编号逐个对回 main.aux。

只检查「定理/命题/引理/推论/断言/猜想 + 编号」这种写法；
「注 X.Y.Z」「§X.Y.Z」是原文段落号或未加 label 的 remark，aux 里没有，不算错。
外部文献编号（[GLC1]/[GLC2] 等）列在 EXTERNAL。

用法：
  python tools/audit_numbers.py
  python tools/audit_numbers.py --project ../../08_source_code/SY02-77_...
"""
import argparse, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_PROJECT = os.path.join(ROOT, "..", "..", "08_source_code",
                               "SY02-79_几何Langlands猜想V_重数一定理")
EXTERNAL = {"4.5.7", "4.5.5", "3.1.8", "4.2.8", "3.1.5", "17.1.2", "1.6.2", "1.7.2", "4.2.5", "21.2.7", "24.8.6", "16.1.2", "16.4.2", "3.5.2", "10.2.2", "7.3.2"}
WORDS = "定理|命题|引理|推论|断言|猜想"


def aux_numbers(project: str):
    p = os.path.join(project, "源码", "main.aux")
    txt = open(p, encoding="utf-8", errors="replace").read()
    return {m[1] for m in re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", txt)}


def pdftext_numbers(project: str):
    """底本里以英文定理词开头的编号（含未加 label 的 remark/lemma）。"""
    d = os.path.join(project, "工程文件", "work", "pdftext")
    out = set()
    if not os.path.isdir(d):
        return out
    pat = re.compile(r"(?:Theorem|Proposition|Lemma|Corollary|Remark|Assertion|Conjecture)\s+([0-9]+(?:\.[0-9]+){1,2})")
    for f in glob.glob(os.path.join(d, "p*.txt")):
        try:
            t = open(f, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        out |= set(pat.findall(t))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=DEFAULT_PROJECT)
    a = ap.parse_args()
    nums = aux_numbers(a.project) | pdftext_numbers(a.project)
    bad = 0
    files = sorted(glob.glob(os.path.join(ROOT, "cards", "**", "*.json"), recursive=True))
    for p in files:
        c = json.load(open(p, encoding="utf-8"))
        blob = json.dumps(c, ensure_ascii=False)
        unknown = []
        for m in re.finditer(r"(%s)\s*([0-9]+(?:\.[0-9]+){1,2})" % WORDS, blob):
            n = m.group(2)
            if n not in nums and n not in EXTERNAL:
                unknown.append(f"{m.group(1)} {n}")
        if unknown:
            bad += 1
            print(f"✗ {os.path.basename(p)}: {sorted(set(unknown))}")
        q = c.get("quote") or ""
        if q and not (12 <= len(q) <= 120):
            bad += 1
            print(f"✗ {os.path.basename(p)}: quote 长度 {len(q)}")
    print(f"\n{len(files)} 张，{bad} 张有硬问题")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
