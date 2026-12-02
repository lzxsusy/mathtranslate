#!/usr/bin/env python3
"""外部引用/文献表核对：五篇 GLC 工程。

只读；输出 Markdown/TSV 报告。检查：
- 正文 \\cite 键是否都有 \\bibitem（80 用 coeffs.bbl）
- 译文是否漏掉原文的 cite 键 / 多出原文没有的键
- 文献表是否有未被引用的条目
"""
from __future__ import annotations
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ["SY02-76", "SY02-77", "SY02-78", "SY02-79", "SY02-80"]

def strip_comments(s: str) -> str:
    out=[]
    for line in s.splitlines():
        # remove unescaped % comments
        i=0; cut=len(line)
        while i < len(line):
            if line[i]=='%' and (i==0 or line[i-1]!='\\'):
                cut=i; break
            i+=1
        out.append(line[:cut])
    return "\n".join(out)

def keys(pat: str, s: str) -> set[str]:
    out=set()
    for grp in re.findall(pat, s):
        for k in grp.split(','):
            k=k.strip()
            if k: out.add(k)
    return out

def read(p: Path) -> str:
    return strip_comments(p.read_text(encoding='utf-8', errors='ignore'))

def main() -> int:
    rows=[]; details=[]
    for pid in PROJECTS:
        d=next((ROOT/'08_source_code').glob(pid+'_*'))
        src=d/'源码'
        chunk_text="\n".join(read(p) for p in sorted((src/'chunks').glob('*.tex')))
        orig=read(src/'original.tex') if (src/'original.tex').exists() else ''
        bbl=read(src/'coeffs.bbl') if (src/'coeffs.bbl').exists() else ''
        cites=keys(r'\\cite[a-zA-Z]*\{([^}]*)\}', chunk_text)
        bib=keys(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}', chunk_text+bbl)
        ocites=keys(r'\\cite[a-zA-Z]*\{([^}]*)\}', orig)
        undef=sorted(cites-bib); dropped=sorted(ocites-cites); extra=sorted(cites-ocites); unused=sorted(bib-cites)
        rows.append((pid,len(cites),len(bib),len(undef),len(unused),len(ocites),len(dropped),len(extra)))
        details.append((pid,undef,dropped,extra,unused))
    out=[ "# 五篇 GLC 外部引用/文献表核对（2026-12-02）","",
          "| 工程 | 正文 cite 键 | 文献表 bibitem | 未定义 | 未被引用 | 原文 cite 键 | 漏引 | 多引 |",
          "|---|---:|---:|---:|---:|---:|---:|---:|" ]
    out += [f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} |" for r in rows]
    out += ["", "## 明细", ""]
    for pid,undef,dropped,extra,unused in details:
        out.append(f"### {pid}")
        out.append(f"- 未定义：{', '.join(undef) if undef else '无'}")
        out.append(f"- 原文有、译文漏：{', '.join(dropped) if dropped else '无'}")
        out.append(f"- 译文多出：{', '.join(extra) if extra else '无'}")
        out.append(f"- 文献表未引用：{', '.join(unused[:20]) + (' …' if len(unused)>20 else '') if unused else '无'}")
        out.append("")
    report=ROOT/'analysis/citation_audit_2026-12-02.md'
    report.write_text("\n".join(out), encoding='utf-8')
    print("\n".join(out[:12]))
    print(f"\n[written] {report}")
    return 0 if all(r[3]==0 and r[6]==0 for r in rows) else 1

if __name__=='__main__': sys.exit(main())
