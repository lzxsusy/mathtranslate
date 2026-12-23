# SY02-225 · K 理论 Donaldson 不变量的路径积分推导（Kim–Manschot–Moore–Tao–Zhang）

Heeyeon Kim、Jan Manschot、Gregory W. Moore、Runkai Tao、Xinyu Zhang，*Path Integral Derivations Of K-Theoretic Donaldson Invariants*，arXiv:2509.23042v1 [hep-th]（底本载 2025-09-27，201 个 PDF 页）的中文译注终稿 v1.0（2026-12-23）。工程号 SY02-225；队列题名沿用《K 理论 Donaldson 不变量的路径积分推导》。

## 内容

本文从五维 $\mathcal N=1$、$\mathrm{SU}(2)$ 超对称 Yang–Mills 理论在 $X\times S^1$ 上的路径积分出发（$X$ 为闭光滑四维流形），沿 $X$ 作部分拓扑扭曲，把配分函数 $Z^J_{\boldsymbol\mu,\boldsymbol n_I}(R)$ 的 $R$-展开系数识别为 Witten 指标，即瞬子模空间上 Dirac 算子的 $L^2$-指标（K 理论 Donaldson 不变量的特殊情形）。作者讨论五维理论的整体反常及其由耦合到瞬子数整体对称性的线丛抵消，给出 $b_2^+(X)>0$ 的低能四维库仑分支 $U$-平面积分；对环面 $X$ 另用等变局域化得到同一穿墙公式。正文给出 $\mathbb{CP}^2$ 等 $b_2^+=1$ 情形的显式 $U$-平面积分，$b_2^+>1$ 时用 Seiberg–Witten 贡献写出完整配分函数，并与 Göttsche–Kool–Nakajima–Yoshioka–Williams 的代数曲面结果比较；还讨论圆周取特殊值时的 $E_1$ 超共形场论、$\mathbb{CP}^2$ 等变局域化的数值展开，以及作者明言尚未解决的围道谜题。附录 A–M 汇集旋量约定、模形式、Seiberg–Witten 解、多对数、$\mathbb{CP}^2$ 的 GNY→$U$-平面求值、尖点展开、单极子方程、环面几何、瞬子配分函数、五维 $\mathrm{SU}(2)$ Nekrasov 配分函数的极点/留数约化、$\Omega$-背景 SQM 与 Donaldson $\mu$-映射。

## 状态与质量（终稿 v1.0，2026-12-23）

- **全译**：49/49 块完成，覆盖作者源 `K-DW.tex` 正文 §1–§10 与附录 A–M；203 条参考文献保持英文原貌（`源码/refs.tex`）。正文去 `%` 注释后的 U+4E00–U+9FFF 汉字 **58,244**（不含题名、摘要、导读与参考文献）。
- **交付二进制**：`成品/SY02-225_K理论Donaldson不变量的路径积分推导.pdf`，**186 页、1,557,479 字节、sha256 `a76f37b28c2c509efc6986737445cacc6854616dec1f14b40f067b41c2e7c7cf`**，与 `源码/main.pdf` 逐字节相同。底本 201 页 → 成品 186 页（版式为 amsart/A4，中文 windows 字集，非逐页影印）。
- **编译门**：MiKTeX XeTeX 4.18 / xelatex；自干净 aux 启动共四轮，均 exit 0。冷首轮为交叉引用尚未稳定时的 182 页（4 条临时 Overfull vbox、1533 条未定义引用提示，均随 aux 建立消失）；**第 2–4 轮（日志 `latex_final_pass1..3.log`、`latex_delivered.log`）均 186 页且：0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Underfull hbox / 0 Underfull vbox / 0 Missing character / 0 undefined reference or citation**；第 3、4 轮 `Rerun to get cross-references right` 计数为 0，页数与字节数稳定（PDF 元数据时间戳使逐次哈希可变，以最终交付文件哈希为准）；其后 `latex_look` 用已稳定 aux 复核两遍（同为 186 页、各项全零），最终交付文件即该次输出。冷首轮日志 `latex_cold_pass1.log` 如实留档。非阻断类提示仅剩字体形状替换与 hyperref PDF 书签提示，详见 `工程文件/work/qa/`。
- **中文字体修复**：本机 MiKTeX 下原 `ctex` 的 `fontset=fandol` 经 fontspec 载入后 PDF 内没有 CJK 字族（pdftotext 无汉字、渲染为空白），且 `esint/mathrsfs` 与 fontspec 的 `legacymaths` 在 amsart 摘要小字号下触发 `\scriptfont 8 undefined`。Lead 改为 `\usepackage[no-math]{fontspec}` + `fontset=windows`（系统宋体/黑体/楷体），去掉未被正文使用的 `escript/esint/mathrsfs` 载入；最终 `pdffonts` 实测嵌入 SimSun、SimHei、KaiTi，`pdftotext` 可检索中文，并目检终稿页。详见 `工程文件/work/qa/qa_final_layout.md`。
- **版式清零**：首轮完整稿曾有 116 条 Overfull hbox（去重后 102 处展示式）、1 条 Overfull vbox 和 1 处 Missing character。Lead 对 102 处展示式按超出量加局部字号组（small/footnotesize/scriptsize/tiny），对少量仍略超者仅在组内收紧数学算子间距（`\thinmuskip/\medmuskip/\thickmuskip`，不改符号），两张 $\mathbb{CP}^2$ 等变表局部 footnotesize/small；`ch31:L144` 作者源数学模式里的 U+2019 弯引号在 cmr10 缺字，按同义改 ASCII 撇号 `'`；并加宽版心高度 12pt 消除满页 1–3pt 的垂直溢出。**未改任何数学内容、未改阈值命令**；最终日志所有盒溢出/缺字/未定义引用清零。允许的排版命令已在 `mech_check.py` 中注释列名（仅字号组、`\mbox`、三处数学间距赋值），并对唯一一处公式内说明语与 U+2019→`'` 作书面规范化。
- **机械对账**：`工程文件/work/qa/mech_check.py` **49/49 OK**（`mech_report.md`，`TOTAL_ZH 58244 ALL_OK True`）：逐块 `\label`、`\ref/\eqref`、`\cite` 键、`\begin/\end` 环境、控制序列（忽略已列名的纯排版 token）与行内/行间数学片段多重集匹配作者源 216–9316 行。允许的书面规范化仅两处：① `ch31` 数学内 `’`→`'`；② `ch12` 公式 `\text{(supersymmetric completion)}` 按术语表译作 `\text{（超对称完备化）}`。公式非全量数值/符号独立验算。
- **工具门（如实）**：
  - `translate_kit contract --check` ✓ exit 0：49/49 契约已填已审。
  - `translate_kit gate` **✗ exit 1**：唯一失败项为「通读笔记的修改时间晚于最早的 chunks/*.tex」。事实：`通读笔记.md` CreationTime 2026-12-22 12:02:45 早于最早 `ch01.tex` 12:07:02，但该笔记在译中（12:19:38）又补充修订过，LastWriteTime 变晚；未篡改时间戳，如实记录为机械闸门未过，不据此否定先通读后落笔（通读笔记、术语冻结 12:03:36 均早于首块落盘）。
  - `translate_kit check` **exit 1**：仅一条 `[路线偏离] 环境数: 原文 14 个定理/定义类标记，译文 0 个`。经核为工具用 PDF 逐页文本行首英文关键词 `Definition/Remark/example/Claim` 计数的误报：作者源 `K-DW.tex` 并无 `\begin{theorem|definition|…}` 定理环境（实际 0 个）；14 个命中是普通行文（如 "Definition 1: Integration Over Formal R-Expansion"、"Remark"、"example of…"），译文均译为「定义 1」「评注/备注」「例/断言」等中文行文，未漏译、未降级定理。其余统计：49 chunk、417,083 字符、译注 0、缺来源 0、路线注 0；原始输出 `work/qa/check_stdout.txt`。
  - `tools/check_delivery.py` ✓（`work/qa/check_delivery.txt`，交付完整）。
- **独立语义 QA**：7 名审校子代理只审不译，逐块对照原文摘录/作者源与译文；全部完成，报告 `work/qa/qa_report_ch01_07.md`、`_ch08_14`、`_ch15_21`、`_ch22_28`、`_ch29_35`、`_ch36_42`、`_ch43_49.md`，另有 `work/qa/qa_disposition_lead.md`。合计 **S=0、G=32、A=70**。Lead 回改：**30 条 G 已关闭**（统一术语与修正误译/病句，含 compact deformation、supersymmetric completion、万有联络、旋量丛、环路空间、闭链、对偶标架、普适形式/耦合、完整配分函数、奇异对偶、ch34/ch38/ch45/ch46/ch48 等句法修正）；剩余 **2 条 G 经 Lead 裁决**：全书沿用作者源大量使用的标准缩写 `SW`=Seiberg–Witten（不是误译；首现全称与缩写对应，记入 glossary/资料卡 04），`ch35` 数学记号 `$u$` 属作者源小写，按数学符号照录不改，两处均在处置表说明。**A 级 70 条中 7 条顺手采纳**（ch01 旋量丛括注、ch03 配分函数词尾、deck transformation 统一覆叠变换、ch07 chamber=腔室、ch14 拉氏量断词、ch25/ch28 引入非 BPS 模、ch27 对应关系），其余 63 条为不阻断可读性建议，原样留档不改结论。
- **资料卡五件套（终稿 v1.0）**：`资料卡/00-速览.md`（112 行，17 条带原文页码的核心结论、20 行记号速查表、阅读路线）；`01-概念.tsv`（52 条 C01–C52，6 列，全部带真实 p.N）；`02-命题.tsv`（42 条 P01–P42，6 列，全部带真实 p.N，区分已推导/定义/对照/研究提议/作者自述谜题等）；`03-条款索引.md`（169 条：正文 106 + 附录 63，三行式标题/主题/关键定位，另参考文献边界 1 条，共 170 款目）；`04-术语文献勘误.md`（25 项术语硬约束、14 条关键文献仅据 `refs.tex`/作者源、疑点 E01–E64：待核 54/仅登记 10，汇总 49 份 handoff 并去重）。结构自检：01/02 字段数 6×94 全通过、id 唯一、页码列 94/94 含 p.N；未联网外部查证。
- **口径与细节**：p.N 一律为底本 PDF 第 N 页（`work/pages/pNNN.txt` 与 `pages.json`）；印刷页脚 = PDF 页 − 4。正文汉字为去 `%` 注释后的 U+4E00–U+9FFF 计数。`glossary.tsv` 409 条（410 行含表头）、`definitions.tsv` 22 条、`疑点清单.tsv` 18 行（含表头）。作者源疑点与 handoff 中的疑似笔误均只登记照录，不改公式。
- **诚实边界**：Lead 通读为既有 `通读笔记.md`（2026-12-22 由原 Lead 完成，今日续做未重读全文入主上下文）；49 块由多轮子译手各读本块后翻译；独立 QA 为子代理逐段对读与抽检，不是全量逐式数值/符号证明，也未联网核对被引文献原文。作者源 `K-DW.tex` 9,320 行、201 页英文，译文公式极密。

## 目录

- `成品/SY02-225_K理论Donaldson不变量的路径积分推导.pdf`（186 页，1,557,479 字节）。
- `源码/main.tex`（amsart+A4+ctex 中文 windows 字集；沿用作者数学宏与按节公式编号，`fontspec[no-math]`）、`chunks/ch01–ch49.tex`、`refs.tex`（作者 `thebibliography` 203 条原貌）、`front/摘要.tex`、`front/导读.tex`、`figures/`（6 幅原图：5d-4d.png、FUNDAMENTALDOMAIN2bb.pdf、fundgamma04.pdf、fundgammaFRCG.pdf、fundgammaFRv3.pdf、UplaneMonodromy.pdf）。
- `工程文件/BRIEF.md`、`STATUS.md`、`HANDOFF.md`；`工程文件/work/`：`术语冻结.md`、`glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`chunks.json`（49 块）、`contracts/`（49 份已审译前契约）、`handoff/`（49 份，含 Lead/复核员补建的 ch40–43）、`通读笔记.md`、`qa/`（7 份独立语义 QA 报告、处置表、机械对账脚本/报告、版式脚本/最终日志、`check_delivery.txt`、`check_stdout.txt`、`contract_check_stdout.txt`、`qa_final_layout.md`）、`tools_prepare.py`、`tools_make_contracts.py`。
- `资料卡/` 五件套；`版权与署名.md`；仓内元数据 `03_translations_meta/SY02-225/投稿信息.md`。底本 PDF、作者源与下载包、`pages/`、`fulltext.txt`、`pages.json`、`excerpts/`、构建产物按 `.gitignore` L4/临时不入库。

## 术语

正文 wall-crossing=**穿墙**；topological twisting=**拓扑扭曲**；K-theoretic Donaldson invariants=**K 理论 Donaldson 不变量**；U-plane (integral)=**U-平面（积分）**；instanton=**瞬子**；Seiberg–Witten=**Seiberg–Witten**（正文沿用作者标准缩写 SW 时与全称对应）；monodromy=**单值变换**、single-valuedness=**单值性**；prepotential=**预势**；moduli space=**模空间**；Coulomb branch=**库仑分支**；prepotential=**预势**；mock modular/Jacobi form=**mock 模形式/Jacobi 形式**；wall of marginal stability=**边缘稳定墙**；localization=**局域化**；equivariant parameter=**等变参数**；fixed point locus=**不动点轨迹**；Hilbert scheme=**Hilbert 概形**；Abstruse Duality=**深奥对偶**（首现括注 Abstruse Duality）；Heaviside step function=**Heaviside 阶跃函数**；toric Kähler surface=**环面 Kähler 曲面**；fan/cone=**扇/锥**；residue reduction=**留数约化**；Donaldson μ-map=**Donaldson μ-映射**；plethystic exponential 保留 plethystic；cycle=**闭链**；duality frame=**对偶标架**；deck transformation=**覆叠变换**；universal connection/bundle=**万有联络/万有丛**；compact deformation=**由紧算子给出的形变**；full partition function=**完整配分函数**；strange duality=**奇异对偶**（首现括注 Strange duality）；fermion determinant 中 loop space=**环路空间**。完整 409 条及异译裁定见 `工程文件/work/glossary.tsv` 与 `资料卡/04`。

## 复现

在 `源码/` 下连续运行 `xelatex main.tex` 至少四遍（MiKTeX XeTeX；ctex、fontspec、amsmath/mathtools/amssymb/amsfonts/amsthm、dsfont、slashed、xcolor、tikz/tikz-cd、xy、graphicx、enumerate、hyperref 等；**字体使用 ctex `fontset=windows`，需本机有 SimSun/SimHei/KaiTi 等 Windows 中文字体**）。不运行 BibTeX：参考文献已原样存为 `refs.tex`。首次编译因交叉引用/目录需 2–3 轮稳定，以第 3、4 轮日志全零为准。L4 底本/作者源/页文本/摘录仅本地留存，不入库。

## 流程如实记录与已知限制

- 12-22 首日：Lead 通读并冻结术语、生成 49 块契约与 main/refs/导读摘要；子译手完成 ch01–ch37、ch39 全套及 ch38 半成品、ch40–43 译文（缺 handoff）；12-22 12:22 前会话结束，工程留在「进行中」。
- 12-23 续做：Lead 按 STATUS/HANDOFF 缺口派 tr-ch38 补全重校（旧稿 L21/L22/L49/L83 已修，最终 272 行/1273 汉字），派 tr-ch44–49 新译（ch44 247/643、ch45 514/540、ch46 312/879、ch47 216/233、ch48 195/632、ch49 36/163 汉字）；派复核员补建 ch40–43 handoff；Lead 修 ch41 一处多出的 `$\Delta$`、ch42 一处丢失的等价关系式、ch43 两处公式内空白；做版式清零与字体修复；7 组独立语义 QA；资料卡 01/02 与 00/03/04 分别由两名资料卡员成卡；Lead 统稿回改并验收。
- 已知限制：非逐式独立验算；ch45–ch49 公式占比高、汉字偏少为原文体裁如此；`translate_kit gate` 的 mtime 次序与 `check` 的定理环境启发式两处红旗已如实披露原因，未篡改日志或时间戳；`ch35` 的 `$u$` 小写与全书 SW 缩写按作者源/库内惯例裁定保留。
- 版权归原作者（Heeyeon Kim、Jan Manschot、Gregory W. Moore、Runkai Tao、Xinyu Zhang）；中文译文、导读、术语表、资料卡、审校与工程记录由数译仓库 SY02-225 工程整理，仅供学习研究，不作商业使用；原作者或出版方要求即撤下。
