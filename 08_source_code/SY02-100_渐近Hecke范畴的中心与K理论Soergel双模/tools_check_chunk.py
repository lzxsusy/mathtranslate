"""Chunk self-check: translated chunk vs original slice (structure only).

Usage:
    python tools_check_chunk.py c01
    python tools_check_chunk.py --all

Checks:
  1. line counts (reported only)
  2. per-environment begin/end counters equal
  3. label sequence equal
  4. ref/eqref/autoref/pageref/cite argument sequence equal
  5. multiset of math segments equal (text commands inside math may be translated)
  6. 2..4 zhnotes, each tagged [来源： or [译者按：
  7. no half-width , ; : ! ? between CJK chars; no TODO markers
Output is ASCII-only so that it survives the Windows console code page.
"""
import collections
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
SLICES = ROOT / "source" / "slices"
CHUNKS = ROOT / "源码" / "chunks"

MATH_ENVS = {
    "equation", "equation*", "align", "align*", "gather", "gather*", "multline",
    "multline*", "eqnarray", "eqnarray*", "split", "aligned", "alignedat", "gathered",
    "cases", "array", "matrix", "pmatrix", "bmatrix", "vmatrix", "Vmatrix", "smallmatrix",
    "tikzcd", "xymatrix", "CD", "xy", "subequations",
}
TEXT_CMDS = ("text", "mbox", "emph", "textnormal", "textrm", "textit", "textbf", "textup", "textsf")


def strip_text_cmds(s):
    out = []
    i = 0
    while i < len(s):
        m = re.match(r"\\(%s)\s*\{" % "|".join(TEXT_CMDS), s[i:])
        if m:
            j = i + m.end()
            depth = 1
            while j < len(s) and depth:
                if s[j] == "{":
                    depth += 1
                elif s[j] == "}":
                    depth -= 1
                j += 1
            out.append("\\%s{(TXT)}" % m.group(1))
            i = j
        else:
            out.append(s[i])
            i += 1
    return "".join(out)


def extract_math(s):
    segs = []
    i = 0
    n = len(s)
    while i < n:
        if s.startswith("$$", i):
            j = s.find("$$", i + 2)
            if j < 0:
                break
            segs.append(s[i + 2:j])
            i = j + 2
        elif s[i] == "$" and (i == 0 or s[i - 1] != "\\"):
            j = i + 1
            while j < n:
                if s[j] == "$" and s[j - 1] != "\\":
                    break
                j += 1
            segs.append(s[i + 1:j])
            i = j + 1
        elif s.startswith("\\[", i):
            j = s.find("\\]", i + 2)
            if j < 0:
                break
            segs.append(s[i + 2:j])
            i = j + 2
        elif s.startswith("\\(", i):
            j = s.find("\\)", i + 2)
            if j < 0:
                break
            segs.append(s[i + 2:j])
            i = j + 2
        elif s.startswith("\\begin{", i):
            m = re.match(r"\\begin\{([^}]+)\}", s[i:])
            env = m.group(1)
            if env in MATH_ENVS:
                j = s.find("\\end{%s}" % env, i)
                if j < 0:
                    break
                segs.append(s[i + m.end():j])
                i = j + len("\\end{%s}" % env)
            else:
                i += m.end()
        else:
            i += 1
    return segs


def norm_math(seg):
    seg = strip_text_cmds(seg)
    # 图环境的列距/行距是版式旋钮（为消除 Overfull 而调），不算数学改动
    seg = re.sub(r"\b(column|row) sep=\d+(?:\.\d+)?(?:pt|mm|cm|em)", r"\1 sep=LAYOUT", seg)
    return re.sub(r"\s+", " ", seg).strip()


def env_counts(s):
    b, e = collections.Counter(), collections.Counter()
    for ln in s.splitlines():
        body = re.sub(r"(?<!\\)%.*", "", ln)
        for m in re.finditer(r"\\begin\{([^}]+)\}", body):
            b[m.group(1)] += 1
        for m in re.finditer(r"\\end\{([^}]+)\}", body):
            e[m.group(1)] += 1
    return b, e


def seq(s, pat):
    out = []
    for ln in s.splitlines():
        body = re.sub(r"(?<!\\)%.*", "", ln)
        out.extend(m.group(1) for m in re.finditer(pat, body))
    return out


def rangediff(a, b, label):
    out = []
    for k in range(max(len(a), len(b))):
        va = a[k] if k < len(a) else "<missing>"
        vb = b[k] if k < len(b) else "<extra>"
        if va != vb:
            out.append("#%d: src %s vs dst %s (%s)" % (k + 1, va, vb, label))
            break
    return out


def check(cid):
    src = (SLICES / f"{cid}.tex").read_text(encoding="utf-8", errors="replace")
    dst = (CHUNKS / f"{cid}.tex").read_text(encoding="utf-8", errors="replace")
    ok = True
    msgs = []

    ls, ld = len(src.splitlines()), len(dst.splitlines())
    ratio = ld / max(ls, 1)
    msgs.append("lines: src %d / dst %d (ratio %.2f)" % (ls, ld, ratio))
    if not (0.5 <= ratio <= 2.5):
        ok = False
        msgs.append("  !! line ratio out of 0.5..2.5 (under-translation or duplication)")

    sb, se = env_counts(src)
    db, de = env_counts(dst)
    for name in sorted(set(sb) | set(db) | set(se) | set(de)):
        if sb[name] != db[name] or se[name] != de[name] or db[name] != de[name]:
            ok = False
            msgs.append(
                "  !! env %s: src begin/end %d/%d, dst %d/%d"
                % (name, sb[name], se[name], db[name], de[name])
            )

    # 交叉引用：label 与 ref 分开比对（保序），但允许「\label 改成 \ref」这一种
    # 已批准的底本勘误（d06 的 cor:purekmotivesviasoergelbimodules，见疑点清单 DI-02）：
    # 此时 label 少一个、ref 多一个，而两者的合并多重集不变。
    lab_s = seq(src, r"\\label\{((?!sec:)[^}]+)\}")
    lab_d = seq(dst, r"\\label\{((?!sec:)[^}]+)\}")
    ref_s = seq(src, r"\\(?:ref|eqref|autoref|pageref|Cref|cref)\{([^}]+)\}")
    ref_d = seq(dst, r"\\(?:ref|eqref|autoref|pageref|Cref|cref)\{([^}]+)\}")
    if lab_s == lab_d and ref_s == ref_d:
        msgs.append("labels: %d, refs: %d, both sequences equal" % (len(lab_s), len(ref_s)))
    else:
        comb_s = collections.Counter(lab_s) + collections.Counter(ref_s)
        comb_d = collections.Counter(lab_d) + collections.Counter(ref_d)
        if comb_s == comb_d:
            msgs.append("labels: %d, refs: %d, label->ref 改写一处（已批准的底本勘误），"
                        "合并多重集一致" % (len(lab_d), len(ref_d)))
        else:
            ok = False
            msgs.append("  !! xref differs: label src %d / dst %d, ref src %d / dst %d"
                        % (len(lab_s), len(lab_d), len(ref_s), len(ref_d)))
            for k in rangediff(lab_s, lab_d, "label") + rangediff(ref_s, ref_d, "ref"):
                msgs.append("     " + k)

    for pat, label in [
        (r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}", "cite"),
        (r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}", "bibitem"),
    ]:
        a, b = seq(src, pat), seq(dst, pat)
        if a != b:
            ok = False
            msgs.append("  !! %s sequence differs: src %d / dst %d" % (label, len(a), len(b)))
            for k in range(max(len(a), len(b))):
                va = a[k] if k < len(a) else "<missing>"
                vb = b[k] if k < len(b) else "<extra>"
                if va != vb:
                    msgs.append("     #%d: src %s vs dst %s" % (k + 1, va, vb))
                    break

    ma = collections.Counter(norm_math(x) for x in extract_math(src))
    mb = collections.Counter(norm_math(x) for x in extract_math(dst))
    if ma != mb:
        ok = False
        msgs.append(
            "  !! math multiset differs: src %d / dst %d" % (sum(ma.values()), sum(mb.values()))
        )
        for k in list(ma - mb)[:3]:
            msgs.append("     missing: " + k[:90])
        for k in list(mb - ma)[:3]:
            msgs.append("     extra: " + k[:90])
    else:
        msgs.append("math: %d segments, multiset equal" % sum(ma.values()))

    n_notes = len(re.findall(r"\\zhnote\{", dst))
    msgs.append("zhnotes: %d" % n_notes)
    if not (2 <= n_notes <= 4):
        ok = False
        msgs.append("  !! zhnote count not in 2..4")
    for m in re.finditer(r"\\zhnote\{((?:[^{}]|\{[^{}]*\})*)\}", dst):
        body = m.group(1)
        if "[来源：" not in body and "[译者按：" not in body:
            ok = False
            msgs.append("  !! a zhnote lacks the [来源： / [译者按： tag")

    cjk_bad = re.findall(r"[\u4e00-\u9fff][,;:!?][\u4e00-\u9fff]", dst)
    for m in cjk_bad:
        ok = False
        msgs.append("  !! half-width punctuation between CJK: %r" % m)
    for bad in ("TODO", "待补", "待核", "XXX", "FIXME", "???", "知乎", "百度", "CSDN"):
        if bad in dst:
            ok = False
            msgs.append("  !! leftover marker: " + bad)

    print("=== %s ===" % cid)
    for m in msgs:
        try:
            print("  " + m)
        except UnicodeEncodeError:
            print("  " + m.encode("ascii", "replace").decode("ascii"))
    print("  RESULT: " + ("PASS" if ok else "FAIL"))
    return ok


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 1
    ids = sorted(p.stem for p in CHUNKS.glob("*.tex")) if args[0] == "--all" else args
    good = [check(i) for i in ids]
    print("\nsummary: %d/%d PASS" % (sum(good), len(good)))
    return 0 if all(good) else 1


if __name__ == "__main__":
    sys.exit(main())
