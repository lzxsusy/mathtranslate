# c06 术语提案（第 6 章 李代数与余交换余代数）

冻结表（`TERMINOLOGY.md`）已有：operad 算畴、co-operad 余算畴、co-algebra over a co-operad
余算畴上的余代数、ind-nilpotent co-algebra ind-幂零余代数、Lie algebra 李代数、
universal envelope 李代数的泛包络、Koszul duality Koszul 对偶、symmetric sequence 对称序列、
composition monoidal structure 复合幺半结构、filtered object 滤过对象、graded object 分次对象、
non-negatively filtered 非负滤过、monad 单子、cocommutative bialgebra 余交换双代数、
augmented associative algebra 增广结合代数、co-unit 余单位、bimodule 双模、
Chevalley functor Chevalley 函子。下表只列**冻结表未收**、本章新出现的词。

| # | 原文 | 本章译名 | 理由 / 出现处 | 建议入表 |
| --- | --- | --- | --- | --- |
| 1 | loop functor (Ω) | 环路函子 | 书名同名构造；`\Omega_{\mathcal{P}}`、`\Omega_{\mathrm{Lie}}`，S01 §1.6–§1.7、S04 §4.3、S06 全节 | 是 |
| 2 | co-free co-algebra | 余自由余代数 | 对偶于自由代数；`cofree_{\mathcal{Q}}`，S02 §2.4、S04 §4.2 | 是 |
| 3 | cofree^{fake} (fake co-free) | 伪余自由余代数 | DAG 自造：`cofree^{\mathrm{fake}}_{\mathcal{Q}} := \res^{\star\to*}\circ\cofree^{\mathrm{ind-nilp}}_{\mathcal{Q}}`；「fake」译「伪」，S02 §2.4–§2.9、S04 §4.2 | 是（并见缺口 G-033） |
| 4 | primitive elements | 本原元 | `\Prim`（本原元空间）、`\Prim^{\mathrm{enh}}`；S02 §2.8–§2.11、S04 §4.4 | 是 |
| 5 | co-primitive (coPrim) | 余本原 | `\coPrim_{\mathcal{P}}` 是 `\Prim_{\mathcal{Q}}` 的对偶（S01 §1.8、S02 §2.4、附录 A 标题「余本原元的计算」） | 是 |
| 6 | symmetric co-algebra | 对称余代数 | `\Sym := \cofree^{\mathrm{fake}}_{\Cocom^{\mathrm{aug}}}`，S04 §4.2 | 是 |
| 7 | coinvariants | 余不变量 | `\coinv(\mathfrak{h},-)`，S07 §7.3–§7.4 | 是 |
| 8 | co-semi-simplicial object | 余半单纯对象 | 区别于「余单纯」（cosimplicial，冻结表已收）；`(O)^{\Delta^{\mathrm{op}}}` 的截面，S07 §7.2、§7.4 | 是 |
| 9 | tautological functor / tautologically | 平凡函子 / 平凡地（按定义） | 不译「同义反复」：DAG 中 tautological 指「按定义即得」，与逻辑学的同义反复无关；全文统一（S01/S02/S04/S05/S06/S07/A/C） | 是 |
| 10 | enhanced (B^{enh}, Chev^{enh}) | 加强版（保留上标 enh） | DAG 自造提升：`B^{\mathrm{enh}}`、`\Chev^{\mathrm{enh}}`、`(U^{\mathrm{Hopf}})^{\mathrm{Fil}}`；S02 §2.1–§2.3、S04 §4.1、S05 §5.1 | 是（并见缺口 G-034） |
| 11 | augmentation ideal | 增广理想 | 脚注 2（p256）：`\oblv_{\mathcal{P}}` 在增广代数解释下对应取增广理想 | 是 |
| 12 | Bar construction with module | 带模 Bar 构造 | `\BarC^{\bullet}_{\text{with module}}`，S07 §7.2.7 | 是 |
| 13 | associated graded (ass-gr) | 相伴分次 | 记号 `\assgr` 保持英文，正文首次出现给中文；S01 §1.5、§1.8、S05 §5.2 | 否（记号） |
| 14 | with module / with comodule | 带模 / 带余模 | 说明性短语，按字面译；S07 §7.2.7 | 否 |

## 写法约定（本章内统一，供后续章节沿用）

- 算畴记号：一般算畴 `\mathcal{P}`、`\mathcal{Q}`；具名算畴 `\mathrm{Assoc}^{\mathrm{aug}}`、
  `\mathrm{Com}^{\mathrm{aug}}`、`\mathrm{Lie}`、`\mathrm{Coassoc}^{\mathrm{aug}}`、
  `\mathrm{Cocom}^{\mathrm{aug}}`。
- 对偶函子：`\Chev^{\mathrm{enh}}` / `\coChev^{\mathrm{enh}}`；`\BarC^{\mathrm{enh}}` / `\coBar^{\mathrm{enh}}`。
  注意 `\Bar` 在本工程已被预定义为重音宏，一律用 `\BarC`。
- 稳定化/环路：`\Sigma_{\mathcal{P}}` 悬挂、`\Omega_{\mathcal{P}}` 环路、`\coPrim_{\mathcal{P}}` 余本原。
- 堆叠/星号运算：附录 A 中 `\mathcal{N}\star^{\mathcal{Q}}A`（⋆ 带上标 𝒬）、
  `\coBar^{n}_{*}`（下标 ∗）——按源书区分 ⋆ 与 ∗，不可混用。
- 人名保持英文：Koszul、Chevalley、Hopf、Bar、Yoneda、Kan、Rees、PBW。
