# -*- coding: utf-8 -*-
"""把校对勘误表（work/reports/校对_r*.tsv）机械应用到 源码/chunks/。
用法:
  python tools/apply_errata.py            # 干跑：只报告每条能否命中
  python tools/apply_errata.py --apply    # 应用（先备份到 work/backup_chunks_校对/）
TSV 列: file  line  old  new  type  why
"""
import argparse, csv, glob, os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REP = os.path.join(ROOT, "工程文件", "work", "reports")
CH = os.path.join(ROOT, "源码", "chunks")
BAK = os.path.join(ROOT, "工程文件", "work", "backup_chunks_校对")

def load():
    rows = []
    for p in sorted(glob.glob(os.path.join(REP, "校对_r*.tsv"))):
        with open(p, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                if not r.get("file"):
                    continue
                r["_src"] = os.path.basename(p)
                rows.append(r)
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    rows = load()
    print("条目:", len(rows))
    texts = {}
    ok = bad = 0
    plan = []
    for r in rows:
        f = r["file"].strip()
        p = os.path.join(CH, f + ".tex")
        if p not in texts:
            texts[p] = open(p, encoding="utf-8").read()
        old, new = r["old"], r["new"]
        n = texts[p].count(old)
        if n != 1:
            bad += 1
            print("✗ %s %s 命中 %d 次: %s" % (r["_src"], f, n, old[:60]))
            continue
        ok += 1
        plan.append((p, f, old, new, r.get("type", ""), r.get("why", "")))
        texts[p] = texts[p].replace(old, new, 1)
    print("可应用 %d / 失败 %d" % (ok, bad))
    if not args.apply:
        return 0 if bad == 0 else 1
    os.makedirs(BAK, exist_ok=True)
    touched = sorted({p for p, *_ in plan})
    for p in touched:
        dst = os.path.join(BAK, os.path.basename(p))
        if not os.path.exists(dst):
            shutil.copy2(p, dst)
    for p in touched:
        open(p, "w", encoding="utf-8", newline="\n").write(texts[p])
    # 记录应用日志
    log = os.path.join(REP, "校对_应用日志.tsv")
    with open(log, "w", encoding="utf-8", newline="\n") as f:
        f.write("file\ttype\twhy\told\tnew\n")
        for p, f2, old, new, typ, why in plan:
            f.write("\t".join([f2, typ, why.replace("\t", " "), old, new]) + "\n")
    print("已应用 %d 条，涉及 %d 个文件；备份在 %s" % (len(plan), len(touched), BAK))
    return 0

if __name__ == "__main__":
    sys.exit(main())
