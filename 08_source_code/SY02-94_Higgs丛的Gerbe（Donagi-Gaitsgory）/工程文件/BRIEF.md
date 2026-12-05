# BRIEF —— SY02-94《Higgs 丛的 Gerbe》

## 一、项目身份

| 项 | 内容 |
|---|---|
| 编号 | SY02-94（主题域 SY02 几何朗兰兹；Hitchin 纤维的 gerbe 结构） |
| 原名 | *The Gerbe of Higgs Bundles* |
| 作者 | Ron Donagi（Penn）、Dennis Gaitsgory（Chicago） |
| 底本 | arXiv:math/0005132v3 [math.AG]，2002-04-04；**48 PDF 页**，印刷页 = PDF 页（1–48） |
| 中译名 | 《Higgs 丛的 Gerbe》 |
| 权利状态 | arXiv 预印本（作者自存）；本库发布源码、工程文件与资料卡，成品 PDF 入库 `deliverable/` |
| 语言 | 英文 → 简体中文 |

## 二、这篇讲什么

本文给出 **cameral cover 版本的"abelianization"**：固定一个 cameral 覆盖 $\tilde X\to X$ 之后，所有以它为 cameral 覆盖的 Higgs 丛构成一个**范畴**，而这个范畴是一个 **$T_{\tilde X}$-gerbe**（$T_{\tilde X}$ 是 $X$ 上某个阿贝尔群层）；文章精确描述该 gerbe 的类。推论：固定 cameral 覆盖的 Higgs 丛的同构类集合是 $H^1(X,T_{\tilde X})$ 的 torsor，后者是**广义 Prym 簇**（连通分支为阿贝尔簇或退化阿贝尔簇）。这为 Hitchin 系统纤维的"几何 Langlands 对偶 = 对偶群一侧的对应纤维"提供了范畴层面的精确陈述。

结构（18 节 + 三部分）：

- **§0 引论**：0.1 abelianization（Higgs 丛 ↔ cameral 覆盖）；0.2 结果概览（主定理）；0.3 例子与应用；0.4 历史；0.5 记号（连通约化群 $G$）。
- **Part I 主结果**：§1 正则中心化子；§2 Higgs 丛与 cameral 覆盖（2.1、2.3、2.4、2.7 开性、2.8、2.10 纤维）；§3 Gerbe；§4 "Higgs$_{\tilde X}$ 是 gerbe"（定理 4.4）；§5 分歧；§6 主定理。
- **Part II 基本例子**：§7 普遍例子 $G/N$（定理 7.3）；§8 简单情形（8.1 无分歧、8.2 $SL(2)$、8.3 $PGL(2)$）；§9 $GL(n)$ 的谱覆盖 vs cameral 覆盖。
- **Part III $G/N$ 上的基本结构**：§10 $G/N$ 的结构；§11 中心化子的群概形（定理 11.6、11.8）；§12–§16 前述定理的证明（12 证 11.6；13 证 11.8；14 证 4.4；15 证 7.3；16 证 6.4）。
- **§17 取值于 $K$ 的 Higgs 丛**：17.3 定义、17.5 定理、17.7 Hitchin 映射、17.10 变体。
- **§18 椭圆纤维化**：18.9 椭圆纤维情形。

**这篇的价值**：SY02 里把"对偶"从**阿贝尔簇层面对偶**提升到 **gerbe 层面对偶**的关键论文；cameral cover、$G/N$ 上的群概形、椭圆纤维化都是后续（Donagi–Pantev、Ngô）论证的零件。篇幅长，但 Part I + Part II 是全篇骨架。

## 三、体例硬要求

1. 节号沿用原文（`\section` 0–18，`\subsection` 按原文 0.1–0.5、2.x … 17.x）。标题保留编号；Part I–III 用 `\part`。
2. **定理、命题、引理、推论编号一律沿用原文**（Theorem 4.4、Proposition 2.9、Lemma 11.2 …），用 `thm/prop/lem/cor` 环境，`\label` 与原文编号对应；证明随文。
3. 公式编号沿用原文（分节编号或全文编号，以原文为准）。
4. **每页至少一个 `\ysrc{印刷页}`**（印刷页 = PDF 页 = 1–48）。
5. 原文脚注以「原注：」起首；补注「译者注：」，用 `\tn{}`。
6. 术语表 ≥80 条（cameral cover / gerbe / torsor / regular centralizer / group-scheme / Prym / abelianization / ramification / band …），冻结后落笔。
7. 参考文献照录英文原题；编号与原文一致。
8. 交换图：原文有若干 cd 图，一律 `tikz-cd` 或 `amscd` 重画，编号照原文（如 (2.1)）。
9. **旧资料集**：先查 `datasets/` 下有无同篇旧集（按 arXiv 号 `0005132` 与标题检索）；若有则保留原样、新集 `dg02` 与之互链并在 `NOTES.md` 记口径差异（照 `datasets/kp08` 对 `ggl19` 的做法）；若无则新集独立。

## 四、开工顺序（纪律 §1.0）

1. 通读 `工程文件/work/底本_full.txt` 全文（48 页，一句不跳；**这是硬指标**）。
2. `工程文件/work/通读笔记.md`（三句话主旨 / Part I–III 的论证地图 / 体裁与引用 / 阅读顺序）。
3. `工程文件/work/疑点清单.tsv`（六类三态，未解=0 才开译）。
4. `工程文件/work/术语表.tsv` 冻结。
5. 先译 §0–§2 作样板（含定理 2.x 与 cameral 定义），编译通过后再推进。
6. 卡片在正文定稿后做。

## 五、目录与产物

```
SY02-94_Higgs丛的Gerbe（Donagi-Gaitsgory）/
├── README.md / 版权与署名.md
├── 源码/{main.tex,preamble.tex,front/{preface.tex,translator.tex},chunks/ch-*.tex}
├── 工程文件/{BRIEF.md,STATUS.md,build.bat,lint.py,work/*,reports/*}
└── deliverable/SY02-94_Higgs丛的Gerbe_译注本.pdf
```

## 六、资料卡（`datasets/dg02/`）

- 结构照 `datasets/kp08`（README/MAP/NOTES/SCHEMA/cards/index.jsonl/tools）。
- 数量 **≥30 张**（概念 ≥24、推导 ≥6）。优先覆盖：abelianization 思想、Higgs 丛与 cameral 覆盖、正则中心化子、$T_{\tilde X}$ 层、gerbe 的定义与 band、定理 4.4、分歧与 ramification 条件、主定理（H^1 torsor）、广义 Prym、$G/N$ 普遍例子、$SL(2)$ 与 $PGL(2)$ 情形、$GL(n)$ 谱覆盖 vs cameral 覆盖、$K$-值 Higgs 丛、Hitchin 映射、椭圆纤维化。
- 每卡：`sources` 印刷页 + 逐字英文 quote + `anchor` 指向 `源码/chunks/xxx.tex:L行号`；`status: dev`；`rights: rewritten`。
- 校验：`python tools/card_spec_check.py --set dg02 --strict` → 0 hard error；`check_quotes.py` 引文逐字命中。

## 七、验收标准

1. xelatex 三遍 0 error / 0 undefined / 0 缺字；Overfull >3pt 入报告。
2. 成品页数与 48 页相符（±5；定理环境与脚注允许增页，README 记映射）。
3. lint 0 问题；`\ysrc` 覆盖 1–48 每页至少一次；术语表 ≥80；疑点未解=0。
4. `dg02` 过 `--strict`；index.jsonl 行数 = 卡数。
5. 不改 `RELEASE_REGISTER.csv`、不动其他目录。

## 八、禁止

- 黑名单来源禁用；nLab/Stacks/ProofWiki 仅作 B 级交叉。
- 禁止边读边译、禁止意译压缩、禁止编造出处。
- 本篇篇幅长，**禁止为赶进度跳节**：Part III 的证明节可压缩叙述（仍须逐段译出，不得整节略过）。
