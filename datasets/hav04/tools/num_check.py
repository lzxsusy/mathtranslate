# -*- coding: utf-8 -*-
"""数字、量词、方向词抽查（L0 §4.2）。
按节内段序对中英段做粗对齐，抽取数字多重集比较；同时抽检量词/方向词对。
输出 工程文件/数字量词抽查.tsv 与 工程文件/alignment_gaps.tsv。
"""
import os, re, json, collections, random, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = r"C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-82_调和分析迹公式与志村簇（Clay 4）"
ZH = os.path.join(SRC, "源码", "chapters")
EN = os.path.join(SRC, "源码en")
OUT = os.path.join(ROOT, "工程文件")

CH = {
    "p01a": 1, "p01b": 1, "p01c": 1, "p01d": 1, "p01e": 1, "p01f": 1,
    "p02a": 2, "p02b": 2, "p08": 8,
}


def read(p):
    return open(p, encoding="utf-8").read()


def sections(t):
    """返回 [(标题, 正文)]，正文不含 \section 行。"""
    out, cur, buf = [], None, []
    for line in t.split("\n"):
        m = re.match(r"\\section\{(.*)\}\s*$", line)
        if m:
            if cur is not None:
                out.append((cur, "\n".join(buf)))
            cur, buf = m.group(1), []
        else:
            buf.append(line)
    if cur is not None:
        out.append((cur, "\n".join(buf)))
    return out


def paras(s):
    s = re.sub(r"\\begin\{(thebibliography|figure|table)\}.*?\\end\{\1\}", "", s, flags=re.S)
    # 公式环境/行间公式并回所在段，避免被空行切成独立段
    s = re.sub(r"\\\[.*?\\\]", " [EQ] ", s, flags=re.S)
    s = re.sub(r"\\begin\{(equation\*?|align\*?|gather\*?|eqnarray\*?|multline\*?)\}.*?\\end\{\1\}", " [EQ] ", s, flags=re.S)
    ps = re.split(r"\n\s*\n", s)
    out = []
    for p in ps:
        p = p.strip()
        if not p:
            continue
        # 整段是标题/环境起始则单列
        out.append(p)
    return out


NUM = re.compile(r"(?<![A-Za-z\\])(\d+(?:\.\d+)?)(?![A-Za-z])")


def nums(s):
    s = re.sub(r"\\cite(\[[^\]]*\])?\{[^}]*\}", "", s)
    s = re.sub(r"\\(label|ref|eqref|tag)\{[^}]*\}", "", s)
    return collections.Counter(NUM.findall(s))


def main():
    rows, gaps = [], []
    stats = collections.Counter()
    random.seed(20261203)
    for f, tr in CH.items():
        zs, es = sections(read(os.path.join(ZH, f + ".tex"))), sections(read(os.path.join(EN, f + ".tex")))
        for k in range(min(len(zs), len(es))):
            zp, ep = paras(zs[k][1]), paras(es[k][1])
            if len(zp) != len(ep):
                gaps.append((f, k + 1, zs[k][0][:40], len(zp), len(ep), min(len(zp), len(ep))))
            for i in range(min(len(zp), len(ep))):
                zn, en = nums(zp[i]), nums(ep[i])
                # 英文数词归一
                en2 = collections.Counter(en)
                wordmap = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5",
                           "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10"}
                for w, d in wordmap.items():
                    n = len(re.findall(r"\b" + w + r"\b", ep[i], re.I))
                    if n:
                        en2[d] += n
                flag = "OK" if zn == en2 else "NUM_DIFF"
                if flag != "OK":
                    rows.append((f, k + 1, i + 1, tr, "；".join(f"{x}×{c}" for x, c in sorted(zn.items())),
                                 "；".join(f"{x}×{c}" for x, c in sorted(en2.items())), flag,
                                 re.sub(r"\s+", " ", zp[i])[:160], re.sub(r"\s+", " ", ep[i])[:160]))
                    stats["num_diff"] += 1
                stats["paras"] += 1
    # 抽样量词/方向词对：从对齐段里随机抽 40 段
    sample = []
    for f, tr in CH.items():
        zs, es = sections(read(os.path.join(ZH, f + ".tex"))), sections(read(os.path.join(EN, f + ".tex")))
        for k in range(min(len(zs), len(es))):
            zp, ep = paras(zs[k][1]), paras(es[k][1])
            for i in range(min(len(zp), len(ep))):
                sample.append((f, k + 1, i + 1, tr, zp[i], ep[i]))
    random.shuffle(sample)
    sample = sample[:40]
    with open(os.path.join(OUT, "数字量词抽查.tsv"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("file\tsection\tpara\ttrack\tzh_nums\ten_nums\tflag\tzh_excerpt\ten_excerpt\n")
        for r in rows:
            fh.write("\t".join(str(x) for x in r) + "\n")
    with open(os.path.join(OUT, "对齐抽样_量词方向.tsv"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("file\tsection\tpara\ttrack\tzh_excerpt\ten_excerpt\n")
        for f, k, i, tr, zp, ep in sample:
            fh.write("\t".join([f, str(k), str(i), str(tr), re.sub(r"\s+", " ", zp)[:300], re.sub(r"\s+", " ", ep)[:300]]) + "\n")
    with open(os.path.join(OUT, "alignment_gaps.tsv"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("file\tsection\ttitle\tzh_paras\ten_paras\tpaired\n")
        for r in gaps:
            fh.write("\t".join(str(x) for x in r) + "\n")
    print("paras", stats["paras"], "num_diff", stats["num_diff"], "gaps", len(gaps))
    return 0


if __name__ == "__main__":
    sys.exit(main())
