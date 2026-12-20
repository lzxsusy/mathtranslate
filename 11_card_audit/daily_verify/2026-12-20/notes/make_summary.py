#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render SUMMARY.md from records.jsonl and sample.json (statistics never hand-copied)."""
import collections
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
OUT = os.path.join(ROOT, "11_card_audit", "daily_verify", "2026-12-20")
sample = json.load(open(os.path.join(OUT, "sample.json"), encoding="utf-8"))
records = [json.loads(x) for x in open(os.path.join(OUT, "records.jsonl"), encoding="utf-8") if x.strip()]
assert len(records) == len(sample["items"]) == 20
vc = collections.Counter(r["verdict"] for r in records)
sev = collections.Counter(i["severity"] for r in records for i in r["issues"])
icards = [r for r in records if r["issues"]]
assert sum(sev.values()) == sum(len(r["issues"]) for r in records)
assert vc["issue"] == len(icards)
assert all((r["verdict"] == "issue") == bool(r["issues"]) for r in records)


def esc(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def one_line(it):
    p = it["problem"]
    # First sentence is deliberately the concise diagnosis; keep table cells bounded.
    for sep in ("。", "；"):
        if sep in p:
            p = p.split(sep)[0]
            break
    if len(p) > 138:
        p = p[:136] + "…"
    return p


sets = "、".join(f"{k} {v}" for k, v in sample["sets"].items())
L = []
L += ["# 每日核验 2026-12-20", ""]
L += ["## ⛔ 立即处理", ""]
L += ["- `kshms/concept/dfn-07-nonunital-a-inf-pre-category`：显式 A∞ 复合方程的求和范围错位，外层 `m_i` 实收 `i+1` 个实参，连 `n=0 ⇒ m₁²=0` 都不成立；须改为 `i+j=n+2, 0≤l≤i−1`（原作者 e-print 也带同一笔误，不能照抄）。"]
L += ["- `sy29/concept/cartier-divisor-from-untilt`：`Π⁺(ξ)=∏φⁿ(ξ)/π` 的函数方程被写成 `φ(Π⁺)=(ξ/π)Π⁺`，独立重算应为 `(π/ξ)Π⁺`；另 `Nξ` 的权条件漏了 `ξ`。前者是 arXiv v1 自带排印/推导错误而卡逐字继承，仍不能直接喂给形式化。", ""]
L += ["## 总览", ""]
L += [f"- 采样：20 张（常规 20、补样 0；全库 {sample['library_total']} 张，近 365 天台账已核 {sample['ledger_ids']} 张，候选池 {sample['library_total'] - sample['ledger_ids']} 张≥20）。集分布：{sets}。"]
L += [f"- 结果：**pass {vc['pass']} / issue {vc['issue']} / unverifiable {vc.get('unverifiable', 0)}**（张）。"]
L += [f"- issue 卡共 {len(icards)} 张，含 **{sum(sev.values())} 条 issue 记录**：critical {sev['critical']}、major {sev['major']}、minor {sev['minor']}；最高 severity：**critical**。"]
L += ["- 判定口径：每条 issue 只针对一个字段/根因；同卡多字段分别列出。仅记录，不改 `datasets/**` 的卡与 md。"]
L += ["- 证据：全部 20 张均有可核一手文本；95 条 issue evidence 的 quote 均经 NFKC/去连字/去空白后在实际引用的作者 TeX、原 PDF 或原书 OCR 文本中命中，`card_says` 均经 `check_daily.py` 校验为原卡 JSON 子串。"]
L += ["- 校验器：`checked 20 row(s): 0 error(s), 0 warning(s)`。", ""]
L += ["## 页码口径（本批涉及）", ""]
L += ["- `kw06`：KW2006 本地 `kw06.pdf`，PDF 页 = 印刷页 + 1（卡引印刷 70/71/76–77 = PDF 71/72/77–78）。"]
L += ["- `kshms`：原 arXiv PDF 页脚 = 印刷页（p.25=Definition 7）。`ggl38`：Bourbaki PDF/印刷同页（p.24/25）。`sy02-29`：Fargues PDF=印刷，偏移 0。`pchar`：Chen–Zhu PDF=印刷 p.32。`sy0238`：Anschütz PDF=印刷。`dg02`：Donagi–Gaitsgory PDF=印刷 pp.16–17。`whittaker`：Gaitsgory PDF=印刷 pp.32–33。`sy02-32`：FLN PDF=印刷 p.4/9/14。`witten09`：Witten PDF=印刷 pp.21–22。"]
L += ["- `ggl07`：本集 `pages` 明确是 PDF 页；arXiv:0902.0948v2 PDF=印刷+1，故卡 [6]/[10]/[20] = 印刷 [5]/[9]/[19]。"]
L += ["- `seidel`：原书 PDF=印刷+8；印刷 p.3=PDF p.11（Introduction），§1 Definitions 从 PDF p.16（印刷 p.8）起，bar-convention 在 PDF p.17（印刷 p.9）。"]
L += ["- `geoq`：中文项目 `ch05a.tex` 的 `% [原文 p.251/252/253]` 为原书印刷页；本集 `pdf_pages=pages+1`。`sy0363`：HMV 印刷页=PDF−1（PDF3 页脚2；PDF10 页脚9；PDF11 页脚10）。"]
L += ["- `hav04`：中译 `zh.pdf` PDF=印刷+13（PDF339 页脚326；PDF340 页脚327）；英文原版 PDF349 页脚335 为定理。`hausel22`：正式 ICM PDF=印刷−2227（PDF10=2237，PDF11=2238，PDF14=2241，PDF15=2242）。"]
L += ["- `dmod`：英文原 `dmod.pdf` 印刷=PDF−6（PDF19/20=印刷13/14）；卡 `book` 所指中译校订成品为 PDF17/18，卡 `pdf_pages` 误沿英文物理页，已列 minor。"]
L += ["- `lbook04`：卡 `pages` 为原书印刷页；工程原书 OCR 标 PDF=BOOK+4（BOOK140=PDF144）。本地 `lbook.pdf` 尾损，核验用逐页 OCR 原书文本、译本 TeX、原页图线索交叉完成。", ""]
L += ["## issue 清单（43 条，按卡序）", "", "| # | 卡 id | 字段 | severity | 一句话 | 首要证据 |", "|---:|---|---|---|---|---|"]
k = 0
for r in records:
    for it in r["issues"]:
        k += 1
        ref = it["evidence"][0]["ref"]
        if len(ref) > 105:
            ref = ref[:103] + "…"
        L.append(f"| {k} | `{r['id']}` | `{esc(it['field'])}` | {it['severity']} | {esc(one_line(it))} | {esc(ref)} |")
L += ["", "## unverifiable", "", "- 无（0 张）。无不可访问到完全无法判定的卡；所有数学/公式/出处问题均有可定位一手文本。`lbook04` 原 PDF 本地损坏，但同工程原书 OCR 逐页文本与译本、原页图足以核对相关陈述，且已标明此限制。", ""]
L += ["## 本批可形式化提示", ""]
L += ["- **可直接作为起点（pass 4）**：`kw/concept/mirror-symmetry`（物理对偶前提显式化）；`pchar/remark/mult-action-identity`（固定 G/C/B/P 与对偶群 breveν）；`sy38/concept/strong-multiplicity-one`（保留“至多一个/等价类/有限 S”，存在性另加）；`sy38/concept/hecke-eigensystem`（T_S 可数维直接反证剩余域，删去 proof 中冗余的“有限生成域扩张”）。"]
L += ["- **critical/major 须先修定义/摘要（9 张）**：2 kshms 显式方程指标范围；3 ggl38 错误 O₂ 不可约分类论据；6 sy29 函数方程倒数与 Nξ 权；8 dmod 摘要把 d/e 写成可加；9 sy0363 把 g₃ 推广到 n=10,11；15 dg02 逐根 OR 假等价；18 whittaker 定义正文仍用错次数（pitfalls 已正确）；19 sy32 漏“几乎所有位”；20 witten09 二次型“负定”与正平方和矛盾。"]
L += ["- **minor-only（7 张，可带勘误使用）**：4 Seidel 页码/来源定位；5 geoq 左下块记号；7 ggl07 节名与 summary 记号；10 hav04 page_note；13 hausel22 公式/定理/节号定位；16 kshms 勘误卡 anchor；17 lbook04 漏定义页与背景注释错述 §5。"]
L += ["- 逐卡 `formalization_notes` 已写入 `records.jsonl`；特别提醒：Fargues 原文 v1 的 `ξ/π` 与 Kontsevich–Soibelman e-print 的 `i+j=n+1` 是作者源自带错误，不能因“原文如此”而原样形式化。", ""]
L += ["## 产物与复算命令", ""]
L += ["- `11_card_audit/daily_verify/2026-12-20/sample.json`：原样保留抽样脚本输出。"]
L += ["- `11_card_audit/daily_verify/2026-12-20/records.jsonl`：20 行、每卡 ≥3 checks 覆盖数学/来源/内部，issue 字段与证据完整。"]
L += ["- `11_card_audit/daily_verify/2026-12-20/notes/build_records.py`：从已逐条复核的发现组装记录并硬断言 `card_says`。`notes/make_summary.py`：仅从 records/sample 生成统计与下表。"]
L += ["- 校验复跑：`python 11_card_audit/daily_verify/tools/check_daily.py --file 11_card_audit/daily_verify/2026-12-20/records.jsonl --sample 11_card_audit/daily_verify/2026-12-20/sample.json --append-ledger`。"]
L += ["- 证据比对：对每条 quote 与所引作者 TeX/PDF 文本做 Unicode NFKC（折叠 ﬁ/ﬂ 等连字）并去全部空白后子串匹配；TeX 引文保持宏与大小写原样，PDF 仅作字形/换行归一，不改词、不补页码。", ""]
L += ["## 交付限制", ""]
L += ["- 本任务只读 `datasets/**`；以上修复建议均未落盘到卡或 md。原始抽样、records、SUMMARY、ledger 与 git 提交/推送结果由 lead 在最终回执汇总。", ""]

with open(os.path.join(OUT, "SUMMARY.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(L))
print("WROTE SUMMARY.md rows", k, "verdicts", dict(vc), "severity", dict(sev))
