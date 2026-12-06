# SY02-117 交接（HANDOFF）

## 状态
**已完成，待发布。** 底本 64 页，成品 66 页；13 块（12 章 + 参考文献）全部译完并通过逐块自查、`translate_kit.py gate` 与 `check`。全工程未做任何 git 操作。

## 成品
- 路径：`成品/SY02-117_膜瞬子与Taub-NUT空间.pdf`
- 页数：**66**
- 字节：**726,882**
- sha256 前 16 位：**`fff5cdb094919e48`**
- sha256 全值：`fff5cdb094919e482aa0c42feb881ce41bee6216a5c3189dcb290f67cccc1890`
- 编译：xelatex 三遍（MiKTeX `C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64`），三遍均 exit 0
  - `error 0 | Overfull hbox 0 | Overfull vbox 0 | Missing character 0 | 未定义引用 0`，`main.log` 中 `Warning` 计数 **0**
  - Overfull 历史：`\textheight` 加 1pt 后两处 `Overfull \vbox`（0.95172pt 在 ch04、0.36395pt 在 ch11）归零；`\raggedbottom` 同时启用
  - hyperref 曾报 3 条 `Token not allowed in a PDF string`（标题含 `$T$`、`$M$`），改用 `\texorpdfstring` 后归零

## 质检（原文结论）
```
gate  → ✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔

check → 检查文件: 13 个 chunk，100,374 字符
        环境数: 原文 0 个定理/定义类标记，译文 0 个
          [提示] 译注密度 1.1 条/千字（正常）
        路线注: 0 条，缺页码 0 条
        译注: 38 条，其中缺来源标记 0 条
        术语表条目: 183，未在译文中出现的: 35
        全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。
```
逐块自制检查（`工程文件/work/check_chunk.py`）：13 块全 PASS，合计正文汉字 **30,345**，译注 **38** 条（正文块每块 3 条、参考文献 2 条）。
- 环境数 0/0 是本文体例所致：原底本**不使用** `theorem/lemma/proposition` 环境，章节内用 `{\it ...}` 行内小标题，故该项无对照，不构成偏离。

## 目录结构（发布相关）
- `源码/main.tex`：前导区（`article` + `cite` + `amsmath/amsthm/amssymb/graphicx/slashed` + `ctex`(Fandol) + `hyperref`）、原文全部 `\def`、8 张图的 `\graphicspath`＋`\DeclareGraphicsRule`、`\zhnote`（蓝色脚注）、中文 `\contentsname/\abstractname/\refname/\proofname` 与 `\@setdate`（全在 `\AtBeginDocument{}` 内）、标题页（`CERN-TH-PH/2009-019` + 中文标题 + 作者 + 摘要 + 目录）、13 条 `\input{chunks/...}`。
- `源码/chunks/ch01.tex`–`ch12.tex` + `refs.tex`：按节分块（ch01 §1+2.1+2.2 / ch02 §2.3 / ch03 §2.4+2.4.1 / ch04 §2.5–2.5.4 / ch05 §3+3.1+3.1.1+3.2 / ch06 3.2.1+§3.3+3.3.1+3.3.2 / ch07 3.3.3–3.3.5 / ch08 3.3.6+3.3.7 / ch09 §3.4+3.4.1 / ch10 3.4.2+3.4.3+致谢 / ch11 附录 A / ch12 附录 B / refs 参考文献 32 条）。
- `源码/figs/Fig1..8`：由 arXiv 源的 EPS 用 `epstopdf` 转出 `.pdf`，并各留一份同内容 `.eps`，故正文 `\includegraphics[width=…]{FigN.eps}` 一字未改。
- `工程文件/work/`：`通读笔记.md`（含开工前阅读确认）、`疑点清单.tsv`（18 条）、`glossary.tsv`（183 条）、`definitions.tsv`（15 条）、`chunks.json`（13 块）、`contracts/*.md`（13 份）、`译前契约.md`、`pages/`、`src_chunks/`、`check_chunk.py`、`split_src.py`、`gen_workfiles.py`、`gen_contracts.py`。
- `资料卡/` 五件套、`版权与署名.md`、`工程文件/BRIEF.md`、`03_translations_meta/SY02-117/投稿信息.md`。

## 重建
```bash
cd 08_source_code/SY02-117_膜瞬子与Taub-NUT空间
python tools_build_main.py        # xelatex 三遍 + 统计 log
python tools_finalize.py          # 拷成品 + 页数/字节/sha256/汉字数
python ../../04_playbook/tools/translate_kit.py gate  .   # 在工程根跑
python ../../04_playbook/tools/translate_kit.py check .
```
单块自查：`cd 工程文件/work && python check_chunk.py ch07`。

## 已知偏差（均有理由，未擅改）
1. **页数 64 → 66**：目录单独起页、`\parskip=\baselineskip` 的中文行距、`\textheight` 加 1pt，以及 8 张图与脚注的中文化重排；正文内容与公式编号序列与原文完全一致（`\numberwithin{equation}{section}` 沿用原文）。
2. **欧拉/花体字体替换**：原文前导区用 `\font\teneurm=eurm10`、`eusm10`、`cmmib10` 三族并配 `\newfam`，xelatex+MiKTeX 下缺这些 TFM。改为 `\def\eurm#1{\mathfrak{#1}}`、`\def\eusm#1{\mathcal{#1}}`、`\def\f{\mathbf{f}}`——字形语义等价、数学内容零改动，已在 `资料卡/04-术语文献勘误.md` 第四节记录。
3. **参考文献 32 条不译**：条目保留英文原文（作者/题名/期刊/卷页/arXiv 号逐字），仅订正 `Duke Mathh. J.` → `Duke Math. J.` 一处拼写，另有 2 条 `\zhnote` 说明体例；条数 32（派工单曾写 30，以原文为准）。
4. **原文笔误一律照录**（共 18 条，见 `疑点清单.tsv` 与资料卡 04）：如 §2.4 的 `U(1)^p`（应为 $k$）、附录 B 的 `X^-` 漏反斜杠、§3.4 的 `$y_\rho<s_\lambda<y_{\rho}+1$`、附录 A 的 `H=\prod_{1}^{n}`、`lefftmost`、`Duke Mathh.` 等。译文只加译注，不改数学。
5. **术语统一 5 组**（定稿阶段）：`fivebrane` 五膜（弃「五维膜」）、`triholomorphic` 三全纯（弃「三重全纯」）、`one-form` 一形式（弃「一次形式」）、`slab` 膜板（弃「片」）、`monodromy` 单值性（补「性」）。依据与全文清点见资料卡 04。
6. **图 2 图注残缺**：原文图注末句在「交截矩阵的对角元为」后即断，arXiv 源与 PDF 一致，非抽取错误；照残缺译出并加译注，未补写。

## 遗留与建议
- `check` 提示「183 条术语中 35 条未在译文中出现」，属登记冗余（术语表按全局口径整体登记），不删。
- 本机 Ghostscript 缺 Adobe-GB1 CMap，`convert_file`（PDF→PNG）会把中文渲染丢失——**这是渲染器缺陷，不是 PDF 缺陷**；目检请用 `latex_look`（或用装了 poppler-data 的 `pdftoppm`）。
- `source/`（底本 PDF 与 arXiv e-print 解压件）仅本机留存，**不要上传**；`build/` 下的 `*.aux/*.log/*.out/*.toc` 不入库。
- 若日后投稿 mathtranslations，`源码/` 可直接编译，需 TeX Live 2023+ / MiKTeX（含 `cite`、`xy` 未用但保留、`ctex`+Fandol）。
