# -*- coding: utf-8 -*-
"""逐块自检：源块 vs 译块，比较数学/环境/标签/引用序列，统计汉字。

用法:
  python check_chunk.py src.tex out.tex [--zhnote-min 2]

输出 PASS 或差异清单。退出码 0/1。
"""
import re
import sys
import unicodedata
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CJK = re.compile(r"[\u4e00-\u9fff]")
BAD_PUNCT = re.compile(r"[\u4e00-\u9fff][,;:!?][\u4e00-\u9fff]")
LEFTOVER = re.compile(r"TODO|FIXME|待补|待核|XXX|\?\?\?|待译")


TEXTCMD = re.compile(r"\\(text|mbox|emph)\{[^{}]*\}")


def norm_math(s):
    """\\text/\\mbox/\\emph 内的人话允许翻译，比较时统一掩码。"""
    return TEXTCMD.sub(lambda m: "\\\\%s{<TEXT>}" % m.group(1), s)


def math_spans(txt):
    """抽取所有数学片段（含定界符），空白归一化。"""
    out = []
    i, n = 0, len(txt)
    while i < n:
        c = txt[i]
        if c == "\\":
            if txt.startswith("\\[", i):
                j = txt.find("\\]", i + 2)
                if j < 0:
                    out.append("UNCLOSED-\\[")
                    break
                out.append(txt[i:j + 2])
                i = j + 2
                continue
            if txt.startswith("\\bd", i) and not txt.startswith("\\bd{", i):
                j = txt.find("\\ed", i + 3)
                if j < 0:
                    out.append("UNCLOSED-\\bd")
                    break
                out.append(txt[i:j + 3])
                i = j + 3
                continue
            m = re.match(r"\\begin\{(equation\*?|align\*?|displaymath|gather\*?|multline\*?)\}", txt[i:])
            if m:
                env = m.group(1)
                j = txt.find("\\end{%s}" % env, i)
                if j < 0:
                    out.append("UNCLOSED-" + env)
                    break
                out.append(txt[i:j + len("\\end{%s}" % env)])
                i = j + len("\\end{%s}" % env)
                continue
            if txt.startswith("\\(", i):
                j = txt.find("\\)", i + 2)
                if j >= 0:
                    out.append(txt[i:j + 2])
                    i = j + 2
                    continue
            i += 2
            continue
        if c == "$":
            if txt.startswith("$$", i):
                j = txt.find("$$", i + 2)
                if j < 0:
                    out.append("UNCLOSED-$$")
                    break
                out.append(txt[i:j + 2])
                i = j + 2
                continue
            j = i + 1
            while j < n:
                if txt[j] == "\\":
                    j += 2
                    continue
                if txt[j] == "$":
                    break
                j += 1
            if j >= n:
                out.append("UNCLOSED-$")
                break
            out.append(txt[i:j + 1])
            i = j + 1
            continue
        i += 1
    return [norm_math(re.sub(r"\s+", " ", s).strip()) for s in out]


def envs(txt):
    return Counter(re.findall(r"\\begin\{([A-Za-z*]+)\}", txt))


def seq(txt, pat):
    return re.findall(pat, txt)


def report(fails, name, msg):
    fails.append("[%s] %s" % (name, msg))


def main():
    src, out = sys.argv[1], sys.argv[2]
    zmin = 2
    if "--zhnote-min" in sys.argv:
        zmin = int(sys.argv[sys.argv.index("--zhnote-min") + 1])
    s = open(src, encoding="utf-8").read()
    t = open(out, encoding="utf-8").read()
    fails = []

    ms, mt = math_spans(s), math_spans(t)
    if Counter(ms) != Counter(mt):
        only_s = Counter(ms) - Counter(mt)
        only_t = Counter(mt) - Counter(ms)
        report(fails, "数学", "缺失 %d 处 / 多出 %d 处" % (sum(only_s.values()), sum(only_t.values())))
        for x, c in list(only_s.items())[:4]:
            report(fails, "数学-缺", repr(x[:90]))
        for x, c in list(only_t.items())[:4]:
            report(fails, "数学-多", repr(x[:90]))
        # 多处重复时也允许：按出现次数对齐检查

    es, et = envs(s), envs(t)
    if es != et:
        for k in sorted(set(es) | set(et)):
            if es.get(k, 0) != et.get(k, 0):
                report(fails, "环境", "%s: 源 %d / 译 %d" % (k, es.get(k, 0), et.get(k, 0)))

    for pat, label in [(r"\\label\{([^}]*)\}", "label"),
                       (r"\\(?:ref|eqref|pageref)\{([^}]*)\}", "ref"),
                       (r"\\cite\s*\{([^}]*)\}", "cite")]:
        a, b = seq(s, pat), seq(t, pat)
        if a != b:
            report(fails, label, "序列不一致：源 %d 条 / 译 %d 条" % (len(a), len(b)))
            for k in range(min(len(a), len(b))):
                if a[k] != b[k]:
                    report(fails, label, "首个差异 #%d: 源 %r / 译 %r" % (k, a[k], b[k]))
                    break
            if len(a) != len(b):
                report(fails, label, "源尾 %r / 译尾 %r" % (a[-3:], b[-3:]))

    for ch, nm in [("$", "行内美元"), ("\\[", "\\["), ("\\]", "\\]"), ("\\bd", "\\bd"), ("\\ed", "\\ed")]:
        cs, ct = s.count(ch), t.count(ch)
        if cs != ct:
            report(fails, "计数", "%s: 源 %d / 译 %d" % (nm, cs, ct))

    if BAD_PUNCT.search(t):
        for m in BAD_PUNCT.finditer(t):
            report(fails, "标点", "汉字间半角标点: %r" % t[max(0, m.start() - 8):m.end() + 8])
    if LEFTOVER.search(t):
        report(fails, "残留", "残留标记: %r" % LEFTOVER.search(t).group(0))

    zn = re.findall(r"\\zhnote\{", t)
    if len(zn) < zmin:
        report(fails, "译注", "仅 %d 条，少于 %d" % (len(zn), zmin))
    # 译注来源
    for m in re.finditer(r"\\zhnote\{(.+?)\}\s*%?", t, re.S):
        body = m.group(1)
        if ("[来源：" not in body) and ("[译者按" not in body) and ("\\cite" not in body):
            report(fails, "译注", "缺来源标记: %r" % body[:50])

    n_cjk = len(CJK.findall(t))
    n_line = t.count("\n") + 1
    print("源行数 %d / 译行数 %d；汉字 %d 个；译注 %d 条；数学片段 %d 处"
          % (s.count("\n") + 1, n_line, n_cjk, len(zn), len(mt)))
    if fails:
        print("发现 %d 类问题：" % len(fails))
        for f in fails:
            print("  ✗ " + f)
        return 1
    print("PASS：数学/环境/label-ref-cite/标点/译注 全部一致")
    return 0


if __name__ == "__main__":
    sys.exit(main())
