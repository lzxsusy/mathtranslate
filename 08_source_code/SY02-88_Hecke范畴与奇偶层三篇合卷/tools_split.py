"""SY02-88：把三篇底本 TeX 源按节切成源码/源文/<id>.tex（原样、不改数学）。

用法: python tools_split.py
输出: 源码/源文/*.tex 与 工程文件/work/块清单.tsv
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "source")
OUT = os.path.join(ROOT, "源码", "源文")

FILES = {
    "w": os.path.join(SRC, "1801.00896", "main.tex"),
    "e": os.path.join(SRC, "2305.08278", "SoergelRescalings.tex"),
    "m": os.path.join(SRC, "2608.19830", "article_miemietz_arxiv.tex"),
}

# id, paper, first line, last line, first page, last page (合卷 PDF 页)
SEG = [
    ("w01", "w", 579, 781, 1, 3),
    ("w02", "w", 782, 933, 4, 5),
    ("w03", "w", 934, 1105, 6, 7),
    ("w04", "w", 1106, 1294, 8, 9),
    ("w05", "w", 1295, 1536, 10, 12),
    ("w06", "w", 1537, 1965, 13, 16),
    ("w07", "w", 1966, 2309, 16, 17),
    ("w08", "w", 2310, 2606, 18, 21),
    ("w09", "w", 2607, 2870, 21, 23),
    ("w10", "w", 2871, 3034, 24, 25),
    ("w11", "w", 3035, 3184, 26, 30),
    ("e01", "e", 376, 419, 31, 32),
    ("e02", "e", 420, 450, 32, 33),
    ("e03", "e", 451, 507, 33, 34),
    ("e04", "e", 508, 575, 34, 37),
    ("m01", "m", 321, 490, 38, 43),
    ("m02", "m", 491, 676, 44, 48),
    ("m03", "m", 677, 772, 49, 50),
    ("m04", "m", 773, 973, 51, 54),
]


def read_tex(path):
    raw = open(path, "rb").read()
    try:
        t = raw.decode("utf-8")
    except UnicodeDecodeError:
        t = raw.decode("latin1")
    return t.replace("\r\n", "\n").replace("\r", "\n")


def main():
    os.makedirs(OUT, exist_ok=True)
    lines = {}
    for k, p in FILES.items():
        lines[k] = read_tex(p).split("\n")
        print(k, len(lines[k]), "lines")
    rows = ["id\tpaper\tlines\tpages\tsrc"]
    for cid, paper, a, b, p0, p1 in SEG:
        body = "\n".join(lines[paper][a - 1:b])
        if not body.endswith("\n"):
            body += "\n"
        open(os.path.join(OUT, cid + ".tex"), "w", encoding="utf-8", newline="\n").write(body)
        rows.append(f"{cid}\t{paper}\t{a}-{b}\tp{p0:03d}-p{p1:03d}\t{os.path.basename(FILES[paper])}")
        print(cid, f"{a}-{b}", f"p{p0}-p{p1}", len(body), "chars")
    with open(os.path.join(ROOT, "工程文件", "work", "块清单.tsv"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(rows) + "\n")
    # 对账：拼回去必须等于原文件（逐行）
    for paper in FILES:
        segs = [s for s in SEG if s[1] == paper]
        rebuilt = []
        cur = 1
        for cid, _, a, b, _, _ in segs:
            rebuilt.extend(lines[paper][cur - 1:a - 1])
            rebuilt.extend(lines[paper][a - 1:b])
            cur = b + 1
        rebuilt.extend(lines[paper][cur - 1:])
        ok = rebuilt == lines[paper]
        print(paper, "reconcile:", "OK" if ok else "MISMATCH", len(rebuilt), len(lines[paper]))


if __name__ == "__main__":
    main()
