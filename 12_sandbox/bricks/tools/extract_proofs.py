# -*- coding: utf-8 -*-
"""D14：把 DAG 两卷的 proof 环境抽成「证明积木」（kind=proof），供后续「缺口填空/证明装配」用。"""
import json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"C:\Users\admin\Desktop\02_数译出版\数译发布\gitee_shuyi"
OUTDIR = os.path.join(ROOT, "12_sandbox", "bricks", "data")
ENVS = r"(?:theorem|definition|lemma|proposition|corollary|conjecture|construction|example|remark)"
for pkg, dirname, out in [("DAG01", "DAG01_导出代数几何第一卷", "dag01.proofs.jsonl"),
                          ("DAG02", "DAG02_导出代数几何第二卷", "dag02.proofs.jsonl")]:
    base = os.path.join(ROOT, "08_source_code", dirname)
    src = os.path.join(base, "源码", "src")
    rows = []
    for dp, _, fsx in os.walk(src):
        for fn in fsx:
            if not fn.endswith(".tex"):
                continue
            path = os.path.join(dp, fn)
            rel = os.path.relpath(path, src).replace("\\", "/")
            if rel in ("main.tex", "preamble.tex"):
                continue
            t = open(path, encoding="utf-8", errors="replace").read()
            head = t[:400]
            mm = re.search(r"source:\s*[^\n]*?p\.\s*(\d+)", head)
            orig = int(mm.group(1)) if mm else 0
            bm = re.search(r"ch\d+|appendix[^/.]*|front|back", rel)
            block = bm.group(0) if bm else rel[:-4].replace("/", "-")
            for m in re.finditer(r"\\begin\{proof\}(.*?)\\end\{proof\}", t, re.S):
                body = re.sub(r"\s+", " ", m.group(1)).strip()
                if len(body) < 10:
                    continue
                before = t[:m.start()]
                nm = None
                for pat in (r"\\begin\{" + ENVS + r"\}\s*\[([^\]]*)\]", r"\\pnum\{([^}]*)\}"):
                    hits = list(re.finditer(pat, before))
                    if hits:
                        cand = hits[-1]
                        if nm is None or cand.start() > nm[0]:
                            nm = (cand.start(), cand.group(1))
                num = nm[1].strip() if nm else ""
                seq = len(rows) + 1
                bid = "%s:%s:pf%s" % (pkg, block, num) if num else "%s:%s:pf-%04d" % (pkg, block, seq)
                if any(r["brick_id"] == bid for r in rows):
                    bid += "-%d" % seq
                rows.append({
                    "brick_id": bid, "kind": "proof",
                    "work": {"pkg": pkg, "title": "导出代数几何 " + ("第一卷" if pkg == "DAG01" else "第二卷"),
                             "path": "08_source_code/" + dirname},
                    "loc": {"block": block, "number": num, "label": "", "tex_file": rel,
                            "line": t[:m.start()].count("\n") + 1, "source_page_range": ("原书 p.%d" % orig) if orig else ""},
                    "statement_zh": body,
                    "hypotheses_zh": "", "proof_skeleton_zh": "", "role_zh": "",
                    "deps": [], "quote_original": "",
                    "anchors": {"orig_page": orig, "product_pdf_page": 0,
                                "translation_anchor": "%s::%d" % (rel, t[:m.start()].count("\n") + 1)},
                    "status": "raw", "kind_source": "env",
                    "provenance": {"tool": "extract_proofs.py", "date": "2026-12-25", "source": rel},
                })
    with open(os.path.join(OUTDIR, out), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(pkg, "proofs", len(rows), "orig_page hit", sum(1 for r in rows if r["anchors"]["orig_page"]))
