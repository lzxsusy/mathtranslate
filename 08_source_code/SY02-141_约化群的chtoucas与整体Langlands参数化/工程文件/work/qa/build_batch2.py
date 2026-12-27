#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SY02-141 第二班装配编译 + 质量门统计（Lead，2026-12-27）。

从干净 aux 起 xelatex 三遍；统计并写 build_report_batch2.md。
本班范围：前班 ch01–ch08（引言）+ 本班 ch09–ch16（§1–§3）。仍为阶段稿，不冒充全译。
"""
import hashlib
import re
import shutil
import subprocess
import time
from pathlib import Path

PROJ = Path(__file__).resolve().parents[3]
SRC = PROJ / "源码"
QA = PROJ / "工程文件" / "work" / "qa"
OUT = PROJ / "成品"
PDFNAME = "SY02-141_约化群的chtoucas与整体Langlands参数化_§1-§3阶段稿.pdf"


def run():
    aux = ["main.aux", "main.log", "main.toc", "main.out", "main.bbl", "main.blg", "main.pdf"]
    for name in aux:
        p = SRC / name
        if p.exists():
            p.unlink()
    for p in SRC.glob("main_smoke.*"):
        p.unlink()
    results = []
    for i in range(1, 4):
        t0 = time.time()
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "main.tex"], cwd=str(SRC), capture_output=True)
        dt = round(time.time() - t0, 1)
        log = (SRC / "main.log").read_bytes().decode("utf-8", "replace") if (SRC / "main.log").exists() else ""
        results.append(dict(pass_=i, rc=r.returncode, sec=dt, loglen=len(log)))
        print("pass", i, "rc", r.returncode, "sec", dt, "loglen", len(log))
    log = (SRC / "main.log").read_bytes().decode("utf-8", "replace")
    errs = re.findall(r"^! .*", log, re.M)
    overfull_h = re.findall(r"^Overfull \\hbox.*", log, re.M)
    overfull_v = re.findall(r"^Overfull \\vbox.*", log, re.M)
    underfull_h = re.findall(r"^Underfull \\hbox.*", log, re.M)
    underfull_v = re.findall(r"^Underfull \\vbox.*", log, re.M)
    missing = re.findall(r"Missing character:.*", log)
    undef_ref = re.findall(r"LaTeX Warning: Reference .* undefined.*", log)
    undef_cite = re.findall(r"LaTeX Warning: Citation .* undefined.*", log)
    undef_ctl = re.findall(r"LaTeX Warning: Control sequence .* undefined.*", log)
    rerun = re.findall(r"Label\(s\) may have changed|Rerun to get", log)
    pages = None
    pdf = SRC / "main.pdf"
    try:
        from pypdf import PdfReader
        pages = len(PdfReader(str(pdf)).pages)
    except Exception as exc:
        print("pypdf err", exc)
    cjks = {}
    tot = 0
    for p in sorted((SRC / "chunks").glob("ch*.tex")):
        t = p.read_text(encoding="utf-8", errors="replace")
        t = re.sub(r"(?<!\\)%.*", "", t)
        c = len(re.findall(r"[\u4e00-\u9fff]", t))
        cjks[p.stem] = c
        tot += c
    OUT.mkdir(parents=True, exist_ok=True)
    outpdf = OUT / PDFNAME
    if pdf.exists():
        shutil.copy2(pdf, outpdf)
    rep = ["# SY02-141 装配编译 / 质量门报告（§1–§3 阶段稿）\n"]
    rep.append("- 日期：2026-12-27（Asia/Shanghai）")
    rep.append("- 范围：前班引言 p1–p40（ch01–ch08）+ 本班 §1–§3 p41–p64（ch09–ch16）；**不是全译**。")
    rep.append(f"- 编译：xelatex 三遍（先清 main.aux/main.log/main.toc/main.out/main.pdf）；rc={[r['rc'] for r in results]}，耗时={[r['sec'] for r in results]} s")
    rep.append(f"- 成品：{outpdf}")
    rep.append(f"- 成品 PDF 页数：{pages}")
    if outpdf.exists():
        b = outpdf.read_bytes()
        rep.append(f"- 成品字节：{len(b)}；sha256：{hashlib.sha256(b).hexdigest()}")
    rep.append(f"- 最终一轮 log：error={len(errs)} / Overfull hbox={len(overfull_h)} / Overfull vbox={len(overfull_v)} / Underfull hbox={len(underfull_h)} / Underfull vbox={len(underfull_v)} / Missing character={len(missing)} / undefined ref={len(undef_ref)} / undefined cite={len(undef_cite)} / undefined control={len(undef_ctl)} / rerun={len(rerun)}")
    rep.append(f"- 正文汉字（去 % 注释，chunks ch01–ch16）：{tot}；分块：" + "，".join(f"{k} {v}" for k, v in cjks.items()))
    rep.append(f"- 本班新增（ch09–ch16）汉字：{sum(v for k, v in cjks.items() if int(k[2:]) >= 9)}")
    rep.append("\n## error / overfull / missing / undefined 样例（最多各 12 行）\n")
    for title, arr in [("error", errs), ("Overfull hbox", overfull_h), ("Overfull vbox", overfull_v),
                       ("Underfull hbox", underfull_h), ("Underfull vbox", underfull_v),
                       ("Missing character", missing), ("undefined ref", undef_ref),
                       ("undefined cite", undef_cite), ("undefined control", undef_ctl)]:
        if arr:
            rep.append(f"### {title} ({len(arr)})")
            rep.extend("    " + x[:300] for x in arr[:12])
    # 不同悬空 label 清单及是否为尚未翻译的后文章节引用
    refnames = []
    for x in undef_ref:
        m = re.search(r"Reference `([^']+)'", x)
        if m and m.group(1) not in refnames:
            refnames.append(m.group(1))
    if refnames:
        rep.append("\n## 未定义引用的不同 label（" + str(len(refnames)) + "）\n")
        rep.append("、".join(refnames))
    rep.append("\n## 说明")
    rep.append("- 本阶段含引言与 §1–§3（源行 2079–3242；p64 的 §3 证明/末注已译）；§4–§16 与文献表未译，指向后文的引用仍会显示 ??。")
    rep.append("- 本报告由 工程文件/work/qa/build_batch2.py 生成；不调 TeX 诊断阈值。")
    QA.mkdir(parents=True, exist_ok=True)
    (QA / "build_report_batch2.md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    (QA / "build_console_batch2.txt").write_text("\n".join(f"rc={r['rc']} sec={r['sec']}" for r in results), encoding="utf-8")
    print("\n".join(rep[:10]))
    print("ERR", len(errs), "OH", len(overfull_h), "OV", len(overfull_v), "UH", len(underfull_h), "UV", len(underfull_v),
          "MISS", len(missing), "UREF", len(undef_ref), "UCITE", len(undef_cite), "UCTL", len(undef_ctl),
          "RERUN", len(rerun), "PAGES", pages, "CJK", tot)


if __name__ == "__main__":
    run()
