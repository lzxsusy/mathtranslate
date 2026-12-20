# SY02-222 终校排版与质量门记录（2026-12-20，Lead）

## 1. 终稿实测

- 工程：SY02-222《带框 BPS 态的几何工程》（arXiv:1301.3065v2，119 页英文底本）。
- 译文：22/22 块；正文 44,298 汉字（去 `%` 注释后按 U+4E00–U+9FFF 计数，不含题名、摘要、导读、参考文献；含章节标题、脚注、图题）。
- 成品：`成品/SY02-222_带框BPS态的几何工程.pdf`，**133 页、1,345,484 字节、sha256 `da656a263d17ee6407aaec4e2e58b8b13c93c1383ff95c97d6959b1f1c01b250`**；与 `源码/main.pdf` 逐字节相同。
- 末次 xelatex 连续三遍（各遍退出码 0；命令在 `源码/` 下执行 `xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex`，每遍日志另存 `_final_pass1.log`–`_final_pass3.log`，输出记录 `_final_pass1.txt`–`_final_pass3.txt`，均为临时构建产物不入仓）：
  - **0 error**
  - **0 Overfull hbox**
  - **0 Overfull vbox**
  - **0 Underfull hbox**
  - **0 Underfull vbox**
  - **0 Missing character**
  - 0 undefined control sequence、0 未定义引用／文献键、无 Rerun 警告；三遍均 `Output written on main.pdf (133 pages).`

## 2. 排版问题与逐项处置

1. **作者页眉超长**：首轮 Overfull 110.51538pt「while \output is active」来自 amsart 页眉排出全部五位作者。改为 `\author[W.-y. Chuang et al.]{…}`（并校正作者 Yan Soibelman 拼写），不删作者页题名全名；该类警告清零。
2. **中文行文 Underfull hbox 7 条**：正文排比与长行内公式造成 `badness 1127–10000`，位置在 ch03、ch09(2)、ch10、ch12、ch18、ch22。Lead 在 `\begin{document}` 后设 `\raggedright`（中文正文左齐、右侧自然不齐），属正常中文排版方案；7 条全消失，不设 `\hbadness`/`\vbadness` 阈值隐藏。
3. **超宽显示公式 25 条**：短页眉修正后、11pt 正文下检测到 25 条 Overfull hbox，分布于 ch05(2)、ch06(1)、ch07(3)、ch08(3)、ch09(2)、ch10(1)、ch12(2)、ch14(1)、ch15(1)、ch16(3)、ch17(1)、ch21(3)、ch22(2)。Lead 只在这些显示外包裹局部分组 `{\footnotesize … }`（缩为约 9pt），不改公式、不改编号/label/引用、不删项；24 条随即消除，余 ch21 的 Ext 复形显示 `eq:extcomplexB` 仍超 5.80608pt，改该处为局部 `{\scriptsize … }`（约 7pt）后清零。最终无任何 Overfull hbox/vbox。
4. 以上仅改排版 token：main 的 `\author[短页眉]`、`\raggedright`；各块的 `{\footnotesize … }`/`{\scriptsize … }` 包裹及 `% SY02-222 排版` 注记。机械对账 `work/qa/mech_check.py` 将 `footnotesize`/`scriptsize` 列为允许的排版命令，其余控制序列、环境、label/ref/eqref/cite、数学片段仍逐块全等（22/22 OK）。

## 3. 目检

- `latex_look` 编译/复用终稿并渲染检查：第 1 页（题名、作者、中文摘要、导读起始）、第 118 页（附录 D，含全稿唯一改用 `\scriptsize` 的 Ext 复形 (D.4)）、第 119 页（附录 D 续表与公式 (D.5)–(D.8)）。三页图面均无裁切、重叠、缺字；第 118 页缩小公式仍清晰可读，未越版心；第 1、119 页与排版修正前逐像素一致（仅文字校订未改该页版式）。
- 终稿非阻断性排版提示（不是质量门）：amsart 的 abstract 顺序提示、mathpazo T1/TU 字形回退字体提示、`!h` 浮动体降级、amsmath `\over` 兼容提示，以及 fontspec 关于脚本语言的通用提示。无 error、无 Overfull/Underfull、无 Missing character；此前旧稿的 110.51538pt 页眉溢出一并消失。

## 4. 工具门禁（最终文本）

- `translate_kit gate`：✓ 通过（通读笔记齐、疑点未解=0、术语与定义已登记、22/22 契约已审、通读早于落笔）。
- `translate_kit contract --check`：✓ 22/22 已填已审。
- `translate_kit check`：exit 0；`work/check_report.md` 记录 chunks 22、译注 0（缺来源 0）、问题 0；stdout 记录见 `work/check_stdout.txt`（黑名单 0、引用闭合、无残留标记；其定理环境计数启发式为原文 3/译文 2，未报为问题；实际文本环境逐块相同：defi 5、prop 1、coro 1、conj 1、itemize 9、figure 7）。
- `mech_check.py`：22/22 OK，正文 44,298 汉字；详见 `work/qa/mech_report.md`。
- 独立 QA：qa222a（ch01–08）S0/G3/A6；G-01/G-02 经 Lead 复核 TERMS T2128/T2129 及 SY02-219 冻结合同为「消没轮」，不采纳为缺陷，G-03 与 A-01/02/03/04/06 已修，A-05 按审校建议维持；qa222b（ch09–16）S0/G3/A3 全修；qa222c（ch17–22）S0/G1/A4 全修。三份报告及 Lead 回填见 `work/qa/`。

## 5. 终稿哈希说明

PDF 由 xelatex 写入编译时间戳，重复编译会在字节数相同的情况下改变 sha256。上列为交付成品与 `源码/main.pdf` 同步后的最终哈希；若日后重编译，请以新生成 PDF 实测哈希为准并保留版本记录。
