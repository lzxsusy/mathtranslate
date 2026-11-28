# -*- coding: utf-8 -*-
"""下载《Langlands 补充文献》到桌面目录：GLC II-V / KW2007 / MV / Frenkel讲义 / 陈麟论文 / LNY / Berkeley / Diamonds"""
import os, sys, time, urllib.request, urllib.error

ROOT = r"C:\Users\admin\Desktop\Langlands-补充文献"

ITEMS = [
    ("P0-证明链/GLC-II_KacMoody-localization-and-FLE.pdf",
     "https://people.mpim-bonn.mpg.de/gaitsgde/GLC/Loc.pdf", "GLC II"),
    ("P0-证明链/GLC-III_Compatibility-with-parabolic-induction.pdf",
     "https://people.mpim-bonn.mpg.de/gaitsgde/GLC/Eis.pdf", "GLC III"),
    ("P0-证明链/GLC-IV_Ambidexterity.pdf",
     "https://people.mpim-bonn.mpg.de/gaitsgde/GLC/ambidex.pdf", "GLC IV"),
    ("P0-证明链/GLC-V_The-multiplicity-one-theorem.pdf",
     "https://people.mpim-bonn.mpg.de/gaitsgde/GLC/multone.pdf", "GLC V"),
    ("P0-证明链/Kapustin-Witten-2007_Electric-Magnetic-Duality-and-Geometric-Langlands.pdf",
     "https://arxiv.org/pdf/hep-th/0604151", "Kapustin-Witten 2007"),
    ("P1-补充/Mirkovic-Vilonen_Geometric-Langlands-duality-and-reps-of-algebraic-groups.pdf",
     "https://arxiv.org/pdf/math/0401222", "Mirkovic-Vilonen"),
    ("P1-补充/Frenkel_Lectures-on-the-Langlands-Program-and-CFT.pdf",
     "https://arxiv.org/pdf/hep-th/0512172", "Frenkel lectures"),
    ("P1-补充/Chen-Lin-2021_Nearby-Cycles-and-Dualities-in-Geometric-Langlands_thesis.pdf",
     "https://windshower.github.io/linchen/papers/dissertation.pdf", "陈麟博士论文"),
    ("P1-补充/Li-Nadler-Yun-2024_Functions-on-the-commuting-stack.pdf",
     "https://arxiv.org/pdf/2301.02618", "Li-Nadler-Yun 2024"),
    ("P2-前置/Scholze-Weinstein_Berkeley-Lectures-on-p-adic-Geometry.pdf",
     "https://www.math.uni-bonn.de/people/scholze/Berkeley.pdf", "Berkeley lectures"),
    ("P2-前置/Scholze_Etale-cohomology-of-diamonds.pdf",
     "https://arxiv.org/pdf/1709.07343", "Diamonds"),
]

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36"
log = []

def fetch(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
        n = 0
        while True:
            chunk = r.read(65536)
            if not chunk:
                break
            f.write(chunk)
            n += len(chunk)
        return n

for rel, url, name in ITEMS:
    dest = os.path.join(ROOT, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    ok = False
    err = ""
    for attempt in range(3):
        try:
            size = fetch(url, dest)
            with open(dest, "rb") as f:
                head = f.read(5)
            if head != b"%PDF-":
                raise ValueError("not a PDF: %r" % head)
            ok = True
            break
        except Exception as e:
            err = "%s: %s" % (type(e).__name__, e)
            time.sleep(3)
    pages = ""
    if ok:
        try:
            import pymupdf
            pages = pymupdf.open(dest).page_count
        except Exception:
            pages = "?"
    log.append((rel, url, size if ok else 0, pages, "OK" if ok else "FAIL " + err))
    print("%-6s %6s p  %-8s %s" % ("OK" if ok else "FAIL", pages, size if ok else "-", name), flush=True)

with open(os.path.join(ROOT, "_download_log.tsv"), "w", encoding="utf-8") as f:
    f.write("file\turl\tbytes\tpages\tstatus\n")
    for row in log:
        f.write("\t".join(str(x) for x in row) + "\n")
print("DONE", sum(1 for r in log if r[4].startswith("OK")), "/", len(log))
