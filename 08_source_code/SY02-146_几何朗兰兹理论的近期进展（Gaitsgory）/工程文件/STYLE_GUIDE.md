# STYLE_GUIDE · SY02-146

> 本书（讲义）的文体、术语、公式与译注约定。通用规则见 `01_corpus_zh/数语规范/README.md` 与 `04_playbook/01_数学文献翻译纪律.md` §5；本文件只写差异与冻结项。

## 一、文体

1. 用数学工作者的中文：主谓完整、少用「我们」堆叠、不逐词硬译。原文的 `we`/`one` 在不致歧义处译为无主句或「我们」。
2. 长句按论证切分：原文一个句子含三层以上从属时，允许拆成 2–3 句，但不得改变量词、条件与因果方向。
3. 原文的口语与作者自嘲（如「冒着说出有争议言论的风险」「只是时间问题」）保留，不改成公文体。
4. 拉丁词与汉字之间加一个半角空格（`Galois 群`、`Hecke 函子`、`D-模`）；单字母记号紧贴（`t-结构`）。
5. 定理体正体（`\theoremstyle{definition}`），不模拟英文斜体。

## 二、冻结术语（与 `work/glossary.tsv` 一致）

| 英文 | 中文 | 说明 |
|---|---|---|
| geometric Langlands theory | 几何朗兰兹理论 | 作者行文中的 `geometric Langlands` 一律「几何朗兰兹」 |
| best hope | 最佳希望 | Beilinson–Drinfeld 的专名；首现括注 `（best hope）` |
| Hecke eigensheaf | Hecke 特征层 | 本库既有译法 |
| spherical Hecke algebra | 球 Hecke 代数 | |
| geometric Satake equivalence | 几何 Satake 等价 | |
| perverse sheaf | 反常层 | 本库既有译法 |
| D-module | D-模 | |
| local system | 局部系统 | |
| de Rham local system | de Rham 局部系统 | 三分法（Betti/de Rham/Dolbeault）保留英文 |
| quasi-coherent sheaf | 拟凝聚层 | |
| ind-completion | ind-完备化 | |
| compactly generated | 紧生成 | |
| perfect complex | 完美复形 | |
| coherent | 凝聚 | 与「相干」区分 |
| conical Zariski-closed | 锥形 Zariski 闭 | |
| locally complete intersection | 局部完全交 | |
| global nilpotent cone | 整体幂零锥 | |
| Arthur parameter | Arthur 参数 | |
| tempered | 缓增 | tempered representation = 缓增表示 |
| Whittaker | Whittaker | 不译 |
| oper / opers | oper / opers | 不译；首现「opers」 |
| 1-affine | 1-仿射 | |
| sheaf of categories | 范畴的层 | |
| prestack | 预叠 | |
| stack | 叠 | |
| ind-scheme | ind-概形 | |
| gauge transformation | 规范变换 | |
| critical level | 临界水平 | level = 水平，不译「层」 |
| integral level | 整水平 | |

## 三、公式与记号

1. 原底本的宏（`\cG`、`\cg`、`\Bun`、`\LocSys`、`\QCoh`、`\IndCoh`、`\Dmod`、`\Rep`、`\Ran`、`\Whit`、`\sotimes` 等）一律沿用，不另造。
2. `\check G` 统一读作「对偶群 $\check G$」；`G` 与 $\check G$ 不混。
3. `\fL_{E,d}` 保留为 Laumon 层记号；`\on{Av}` 统一为 `\mathrm{Av}`（`\mathcal{Av}` 的 v 不在 Euler Script 字体中）。
4. 公式编号、`\label`、`\eqref` 原样；不新增、不删除编号公式。
5. 底本页锚 `\srcpage{N}` 用 PDF 页序；N 为该页正文起始处。

## 四、译注

- 本工程正文未新增解释性长注；底本自带的 22 条脚注全部照译（其中 1 条为作者自嘲，1 条为技术说明）。
- 术语裁决、原文笔误、存疑读法统一放进 `资料卡/04-术语文献勘误.md`，不散落在正文。
- 不把英文原文整段抄进译注；引文不超过一句。

## 五、排版

- `ctex`，`fontset=windows`，`linespread=1.0`；`\raggedbottom`。
- 页眉只放作者名，不放单位（amsart 的 `\author` 会被页眉复用）。
- 目录深度 1（只列 4 节）。
