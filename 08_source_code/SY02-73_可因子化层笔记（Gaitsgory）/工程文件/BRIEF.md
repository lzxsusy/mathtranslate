# BRIEF · SY02-73 可因子化层笔记（Gaitsgory 2008）

## 底本

| 项 | 内容 |
| --- | --- |
| 题名 | Notes on Factorizable Sheaves |
| 作者 | Dennis Gaitsgory |
| 日期 | February 26, 2008（页脚） |
| 页数 | 20 页 |
| 编号 | 无 arXiv、无 DOI、未刊 |
| 来源 | 同仓 `Gaitsgory_QuantumLanglandsCorrespondence.zip` 内的 `Gaitsgory_NotesOnFactorizableSheaves.pdf` |
| 自注 | 首页：「This is a preliminary version. Imprecisions are likely.」 |

## 成品

| 项 | 内容 |
| --- | --- |
| 文件 | `deliverable/SY02-73_可因子化层笔记_译注本.pdf` |
| 页数 | 27 页（前置 i–vi：扉页、目录、内容提要 ii、译者说明 iii–vi；正文 1–21） |
| 编译 | MiKTeX xelatex，两遍，0 error / 0 Overfull / 0 Underfull |
| 源码 | `源码/main.tex`、`preamble.tex`、`front/{preface,translator}.tex`、`chunks/ch-a1-01…ch-a7-01, ch-refs.tex` |

## 结构（照底本）

1. 从 Hopf 代数到可因子化层（1.1–1.11；定理-构造 1.3、命题 1.5、定理-构造 1.7、命题 1.8、定义 1.10、定理 1.11）
2. 交换情形（2.1–2.10；引理 2.2、2.3 Bar 复形、引理 2.4、2.5 模、命题 2.8、2.9 可因子化层、2.10）
3. 扭化情形：预备知识（3.1–3.5；gerbe、Ger、Drinfeld 双化、定理 3.5）
4. 扭化情形：构造（4.1–4.10；4.1–4.2 模型、4.3–4.7 构造 $\Om_{A,\mathbb L,M}$、注 4.8、4.9–4.10 芯化）
5. 量子群（5.1–5.6；Lusztig / Kac–De Concini 两版本、小量子群、量子 Frobenius）
6. 附着于量子群的可因子化层（6.1–6.10；命题 6.5、6.7、6.10 及其证明、Cor 6.8）
7. 量子 Frobenius 的几何化身（7.1–7.9；引理 7.2、7.4、命题 7.6、7.8、7.9）

## 约定

1. **编号一律照底本**：节 1–7、条号写成「1.1.」「5.5.」这样的段首编号；定理类用环境手写编号（定理-构造 1.3、引理 2.4、命题 6.5……）；公式用底本的**节内编号** (1.1)、(2.1)、(4.1)、(5.1)–(5.6)、(6.1)–(6.5)、(7.1)，通过 `\tag` 强制，不随全篇连续计数。
2. **页锚**：正文外侧的浅灰方括号 `[n]` 是底本页码，页脚页码是本译本页码，两者不同。
3. **两套量子群记号必须区分**：底本有 Kac–De Concini 版 $\KDq$ 与 Lusztig 版 $\Lq$（前者是后者的子代数），译文分别写作 KDU/LU，德文尖角体只用于代数本身。
4. **$\Lambda$、$\Lambda^{\mathrm{cl}}$、$\Lambda^{\mathrm{neg}}$ 不可混用**：$\Lambda^{\mathrm{cl}}$ 是量子 Frobenius 对应的子格（§5.6）。
5. **上标 $\pm\frac12$**：底本记作 $U^{\frac{-}{2},\frac{+}{2}}_{q}$，排版后横线与加号几乎不可辨，译本写作 $U^{-\frac12,+\frac12}_{q}$，含义不变。

## 校勘（4 条）

1. §5.2：「the subquotient … is symmetric」一句的指代在底本中略含混，译文按上下文补出「作为辫幺半范畴的」。
2. §5.5：底本交换图表中 $u_q^-$ 与 $u_q^+$ 的箭头方向未标死，译文按前文「同样是 Verdier 对偶」补齐。
3. §6.10 第二段：底本「$\sigma_1$、$\sigma_2$」与上文「$\sigma$」的对应关系未明写，译文加译注说明。
4. §7.9 末段：底本「the action of the entire $U_{cl}$」一句后文中断，译文照原样停在此处并加译注。

## 与库内其他工程的关系

- **SY02-71《量子朗兰兹对应》**（同作者，2007）：那篇讲 Whittaker 范畴与 KL 范畴的对偶，本篇讲量子群一侧的层论实现；两篇的「量子」指同一件事的两个侧面。
- **SY02-74《一个广义消失猜想》**（同作者，2010）：那篇的消失猜想正是本篇 §1.11 与 §6.6 所依赖的「迹」框架的强化版。
- **[BFS]（Bezrukavnikov–Finkelberg–Schechtman,《Factorizable sheaves and quantum groups》）**：本篇是其几何化的短证明路线，正文多处与之对照。

## 术语

见 `工程文件/work/术语表.tsv`（30 条，制表符分隔，UTF-8）。
