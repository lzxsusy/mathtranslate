# STYLE GUIDE：WIT-2018-MINI-INFO-THEORY

> 本书只写对《数学文献翻译纪律》v2.1 与 WIT-2021 讲义体例的**具体化与差异**；
> 总则仍以仓根 `04_playbook/01_数学文献翻译纪律.md` 为准。

## 一、语体

- 目标为“数学／物理工作者的中文”：一句一个逻辑重心，主动句为主，避免“被……所”
  “进行……的讨论”“对于……而言”等翻译腔。
- 英文人名保留拉丁字母（Shannon、von Neumann、Holevo、Kraus、Schur--Weyl、Young、
  Borel--Weil--Bott、Riemann--Roch）；首次出现可在术语表括注通行音译，正文不再混用。
- 学术名词第一次出现即用冻结译名（见 `术语表.tsv`）；“entropy”译“熵”，不写“信息熵”
  除非原文明确 information entropy（原文没有此词）。
- 拉丁字母／数字与汉字之间留半角空格（`Shannon 熵`、`$k$ 维`、`第 3 节`）；
  中文标点用全角；公式内部不加句末标点，句末标点置于公式之后。

## 二、标题与人名

- 标题：*A Mini-Introduction To Information Theory* →《信息论小引》。
- 小节标题按原书语义译，不逐字硬翻：
  Basic Ingredients → 基本构件；More On Quantum Information Theory → 量子信息论续论；
  Generalized Measurements → 广义测量；Quantum Channels → 量子信道；
  Encoding Classical Information In A Quantum State → 用量子态编码经典信息。
- 人名所有格与首字母大写在中文行文中按其常见写法：Shannon 熵、von Neumann 熵、
  Kullback--Liebler（底本拼法照录）；Kraus 算子、Holevo 信息。

## 三、公式、编号、引用

1. 数学公式是底本记号的逐符号搬运：上下标、$\Tr$、$\H_A$、$\neg_A$、$\ra/\la$、$|i\ra\neg_A$
   等宏沿用原稿；不得把 $\rho_A$ 与 $\rho_{AB}$ 混写，不省 $\sqrt{p_i}$ 的根号。
2. 节号、公式号与原书一致：`\numberwithin{equation}{section}`；标签沿用原稿
   （如 `\label{Fourty2}`、`\label{number3}`），不重命名、不改编号顺序。
3. 原稿 189 个 label 全部保留；`\ref`/`\eqref` 只改显示语言环境，不改目标。
4. 显示公式若原稿是行内式，译文可按中文版式改为显示式，但**不增加编号**；
   本稿唯一此例是 §4.2 的
   $2^{-N'S_{\rm cl}(R^{[N]}||S^{[N]})}\ge 2^{-N' S(\rho^{\otimes N}||\sigma^{\otimes N})}=2^{-\widehat N S(\rho||\sigma)}$
   （原稿行内，译文无编号显示式），语义完全相同。
5. 句末标点从原稿公式内移到中文句读位置，属排印规范化，不改变公式内容。

## 四、注体

- **原稿脚注**：仍排在页脚，11 条全部译出，不删并、不改编号（由 \LaTeX 自动）。
- **译注**（橙色框，编号“译注 x.y”）：术语、概念、记号或体例的必要说明。
  每条末尾用灰小字 `[依据：A 级或通行依据]`；无外部依据只能写“上下文推断”。
- **校记**（蓝色框，编号“校记 x.y”）：只记底本疑似笔误、脱文或记号不一致；
  **正文永远照底本排印**，校记中写“疑应为/按上下文应为”，并说明对结论是否有影响。
- 三类文字在版式上可辨：正文墨黑；脚注页脚小字；译注橙框；校记蓝灰框。
- 本稿共 3 条译注、4 条校记；不多造“批注”，不把个人观点写进正文。

## 五、原文锚

- `\srcp{n}` 在每节首段行首制造灰色小标〔原书 p.$n$〕，$n$ 为 arXiv PDF 印刷页码；
  不再单独占行（避免“标题下孤立小字”）。
- 完整页码映射见 `工程文件/底本对应表.tsv`；PDF 页序 = 印刷页 + 1（封面、目录各一物理页）。

## 六、术语与附录

- 单一真值 `工程文件/术语表.tsv`（列：english、chinese、section、evidence、note）。
  每行依据必填，形式为 `A：原书 §/式…`；不引入 B 级社区源（本文为信息论，结论皆可回原书）。
- `源码/chapters/20_appA.tex` 由 `tools/build_appendix.py` 生成；禁止手改生成物。
- `源码/chapters/21_appB.tex` 的注号与 `tools/audit_translation.py` 的计数互相校验。

## 七、编译与验收

- 引擎 XeLaTeX（MiKTeX），`ctex` + `fontset=fandol`，A4，11pt，连续三遍。
- 判据：Overfull 0、Missing character 0、Undefined control sequence 0、LaTeX Warning 0；
  Underfull 仅允许并如实报告 1 条（编辑说明首行长拉丁书名造成的轻微松行）。
- 自动审计必须 `PASS`；独立审校 A/B open = 0；目检 PDF 关键页并留报告。

