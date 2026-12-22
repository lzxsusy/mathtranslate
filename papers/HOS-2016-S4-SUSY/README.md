# HOS-2016-S4-SUSY：《S^4 上的 N=2 超对称规范理论》中文译注本 v1.0

> Kazuo Hosomichi, *$\mathcal N=2$ SUSY gauge theories on $S^4$*,
> arXiv:1608.02962v3（2016）的**全文中文译注本**。原书 32 页；成品 **34 页**，
> A4，XeLaTeX ×3，全部公式/引用/标签与原稿一致，自动审计 **PASS**。

## 三分钟上手

| 想要 | 打开 |
|---|---|
| **读成品** | [`deliverables/HOS-2016-S4-SUSY_中文译注本_v1.0.pdf`](deliverables/HOS-2016-S4-SUSY_中文译注本_v1.0.pdf) |
| 一页说明 | [`00_说明.md`](00_说明.md) |
| 底本与哈希 | [`工程文件/底本说明.md`](工程文件/底本说明.md) |
| 术语（51 条） | [`工程文件/术语表.tsv`](工程文件/术语表.tsv)；成品附录 A |
| 疑点（10 条） | [`工程文件/疑点清单.tsv`](工程文件/疑点清单.tsv)；正文 3 条蓝色校记 |
| 审校与机器验证 | [`工程文件/reports/审校报告.md`](工程文件/reports/审校报告.md)、[`工程文件/reports/audit_report.json`](工程文件/reports/audit_report.json) |
| 交付详情 | [`工程文件/交付报告.md`](工程文件/交付报告.md) |

**成品指纹**：34 页，**649,442 字节**，SHA-256
`1af955742dce8d39d2c49ea7ce679e9d6195dc9bfdf3dfd3d1e240e78b415370`
（同名 `.sha256` 可复核）。

## 底本

- 作者：Kazuo Hosomichi（国立台湾大学物理系）。
- 标题：*$\mathcal N=2$ SUSY gauge theories on $S^4$*。
- arXiv：**1608.02962v3** [hep-th]，v3 2016-10-15；期刊 DOI `10.1088/1751-8121/aa7775`。
- 体裁：Pestun–Zabzine 主编 *Localization techniques in quantum field theories* 的综述章，32 页。
- 用户提供 PDF：572,156 字节，SHA-256 `fe33416db93148844f355e3fac3db0937915911c57ac0a3632d84aaaf9419715`。
- 原稿 PDF/TeX 源不入库；只保留译文、参考文献派生文件 `源码/HO.bbl` 与一幅原图。

## 成品结构

封面；译校说明；目录；正文 **§1 引言**、**§2 理论的构造**（2.1--2.4）、
**§3 配分函数**（3.1--3.4）、**§4 超对称可观测量**（4.1--4.3，含插图与致谢）；
附录 A 术语 51 条；附录 B 校记索引；参考文献 82 条原序。

## 验证摘要

| 项 | 结果 |
|---|---|
| 覆盖 | 原书 §1--§4 全文、致谢、82 条文献；无脚注（原书即 0 条）；一段链锯箭图插图保留 |
| 公式/编号 | 原稿 50 个 label 全在；aux 编号 50/50 一致；107 个显示公式块规范化后 **107/107 一致** |
| 引用 | 79 个 `\cite` ＋ 3 个 `\volcite`，展开后 134 个 citation key 多重集一致 |
| 文献 | 82 个 bibitem 键及顺序一致 |
| 规模 | 正文汉字 **12,518**（不含注框）；注框 448；全 `.tex` 汉字 14,195 |
| 编译 | XeLaTeX ×3 exit 0；Overfull **0**、Underfull **0**、Missing **0**、Undefined **0**、warning **0** |
| 自动审计 | `tools/audit_translation.py …` → **PASS**，hard_failures=[] |
| 独立审校 | 三席逐段；A **0**、B **1**（已修“超伴随”→超对称伙伴/超伴子）、C 已采纳或说明；A/B open=0 |
| 目检 | `latex_look` 渲染封面与公式页 PDF p.1、p.8，无溢出、无缺字、无重叠 |

原书疑点在蓝色校记中列明并照录：§2 共 5 处记号/引用疑点，§3 共 2 处公式疑点，
§4 共 2 类测度/迹内平方疑点；英文拼写小误按显然词义译出并登记疑点清单，不改公式。

## 复现

```powershell
cd papers/HOS-2016-S4-SUSY
python -X utf8 tools\build_appendix.py
cd 源码
xelatex -interaction=nonstopmode -halt-on-error main.tex   # ×3
cd ..
python -X utf8 tools\audit_translation.py --orig-tex <解压后的HO.tex> --orig-aux <编译后的HO.aux>
```

源/原稿只在仓库外 scratch；原稿 PDF、完整 TeX 源、页图不入库。排版依赖 XeLaTeX、
ctex/Fandol、amsmath/amssymb、graphicx、tcolorbox、fancyhdr、hyperref、cite。

## 边界

- 非官方中文译注本；原文版权归 Kazuo Hosomichi。译文与校记供学术研读。
- 公式内的 `\text{where}`、`\text{or}`、`\text{constant}` 等说明性词作为原公式的一部分
  原样保留，以保证公式逐字符与源一致；正文叙述均已译中文。
- 参考文献 82 条保持英文原貌。原书 0 条脚注；本稿新增 0 条独立译注、3 条校记。
- 属于 `papers/` 独立专目，不并入 `08_source_code` SY 统计，不改仓根统计与站点。
