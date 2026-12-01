# 边界条件、D-模与共形块的量子 Langlands 对偶

**卡片**：36 张（概念 20、猜想 5、勘误 5、推导 3、例子 2、注记 1）

**底本**：Edward Frenkel & Davide Gaiotto,
*Quantum Langlands dualities of boundary conditions, D-modules, and conformal blocks*,
arXiv:1805.00203v2（2020-04-02，87 页）；刊 *Communications in Number Theory and Physics* **14** (2020) 199–313。

**中译注本**：[`08_source_code/SY02-67_…（Frenkel–Gaiotto）`](../../08_source_code/SY02-67_%E8%BE%B9%E7%95%8C%E6%9D%A1%E4%BB%B6%E3%80%81D-%E6%A8%A1%E4%B8%8E%E5%85%B1%E5%BD%A2%E5%9D%97%E7%9A%84%E9%87%8F%E5%AD%90%20Langlands%20%E5%AF%B9%E5%81%B6%EF%BC%88Frenkel%E2%80%93Gaiotto%EF%BC%89/deliverable/)（86 页；27 块逐块对齐，48 条译注）。

本集 36 张卡，全部 `dev` + `rewritten`：每张都对过 arXiv 原文页（`pages` 为**原文印刷页**），引文逐字取自底本文本层；尚未走双盲复核，故不标 `reviewed`/`published`。

## 目录

| 文件 | 用途 |
|---|---|
| `README.md` | 本文件：卡片清单与统计 |
| `META.json` | 底本元数据 |
| `SCHEMA.md` | 本集局部 schema 约定 |
| `cards/` | 卡片 JSON（按 type 分目录） |
| `index.jsonl` | 检索索引（id/type/title/track/summary/question/related/pages/status/path） |
| `terms.tsv` | 术语对照：英文 / 中文 / 原文首见页 / 备注（247 条） |
| `tools/build_index.py` | 重建 `index.jsonl` |
| `tools/build_readme.py` | 重建本 README 的清单部分 |

## 覆盖范围

- **框架**：4 维拓扑扭超对称规范场论 → 3 维边界条件 → 2 维接合（junction）→ 接合处顶点代数；共形块与紧化函子（§1–§2）。
- **对偶**：量子 Langlands 对偶把 `Bun_G` 上的扭 D-模与 `Bun_{^L G}` 上的膜、共形块对起来；对偶群胚 `G^G_κ`（§3–§4）。
- **构造**：一族核顶点代数 `Y_κ(G)`、`N_{p,q}`/`D_{p,q}` 边界条件、从接合到扭 D-模的局部化函子（§5–§6）。
- **例子**：U(1)（SQED，§7）、SU(2)（整体形式、自旋修正，§8）、一般单群（§9）。
- **展望**：其他对偶核、临界/有理水平、自旋细化、存在性判据（§10–§11）。


## 卡片清单

### A · 框架与接合顶点代数（§1–§2）

| id | 标题 | 类型 | 原文页 |
|---|---|---|---|
| `fg20/concept/boundary-line-category` | 边界线范畴 $\mathcal C(T,B)$ | 概念 | p8、p9、p14 |
| `fg20/concept/junction-term` | 接合（junction）：原文用词、译名取舍与接合顶点代数 | 概念 | p7、p9、p10 |
| `fg20/concept/junction-vertex-algebra` | 接合顶点代数 $V^G_\kappa(B_1\!\to\! B_2)$ | 概念 | p9、p12、p24 |
| `fg20/concept/self-spin` | 自旋结构：spin-ribbon 范畴、自旋顶点代数与 Spin_H 细化 | 概念 | p14、p15、p56、p62 |
| `fg20/conjecture/hom-coinvariants` | Hom–余不变量猜想（接合顶点代数版） | 猜想 | p11 |
| `fg20/conjecture/meta` | 接合无关性猜想（Conjecture 2.2） | 猜想 | p11、p26、p29 |
| `fg20/deriv/framework` | 论证链一：从边界条件经接合顶点代数到对偶函子（§1–§4） | 推导 | p1、p9、p11、p14、p29、p31 |

### B · 量子对偶与函数（§3–§4）

| id | 标题 | 类型 | 原文页 |
|---|---|---|---|
| `fg20/concept/compactification-functor` | 紧化函子 $F^G_{\kappa,B}$ 与紧化映射 | 概念 | p15、p17、p29 |
| `fg20/concept/conformal-block` | 共形块与余不变量空间 | 概念 | p10、p11、p27 |
| `fg20/concept/duality-groupoid` | 量子对偶群胚 $G^{G}_{\kappa}$ | 概念 | p1、p20、p21、p30、p31、p45、p79 |
| `fg20/concept/hecke-eigensheaf` | Hecke 特征层（Hecke eigensheaf） | 概念 | p2、p54、p55 |
| `fg20/concept/npq-definition` | $N_{p,q}$ 与 $D_{p,q}$：边界条件的编号 | 概念 | p22、p23、p62 |
| `fg20/concept/qgl-duality` | 量子几何 Langlands 对偶与对偶群胚 | 概念 | p1、p20、p29 |
| `fg20/concept/twisted-d-module` | twisted $D$-模与 twist 参数 $\kappa$ | 概念 | p1、p8、p15、p31、p35、p40、p48、p54、p80 |
| `fg20/conjecture/qgl-functors` | 量子几何 Langlands 对偶函子猜想 | 猜想 | p29、p30 |

### C · 核与构造（§5–§6）

| id | 标题 | 类型 | 原文页 |
|---|---|---|---|
| `fg20/concept/brane` | 膜（A-膜 / B-膜）与 4d 边界条件的对应 | 概念 | p40、p41、p42、p44、p45 |
| `fg20/concept/brane-term` | 膜（brane）：译名取舍、三复结构类型与原文用词 | 概念 | p40、p41、p42 |
| `fg20/concept/coset-term` | 陪集（coset）：顶点代数意义与「同名异义」的两处 coset | 概念 | p50、p66、p69、p71、p72 |
| `fg20/concept/kernel-vertex-algebra` | 核顶点代数 $X_{p,q}(G)$ 与 $Y_{\kappa}(G)$ | 概念 | p31、p35、p36、p37、p38、p39、p79、p80、p81、p84 |
| `fg20/concept/lacing-number` | 编织数（lacing number） | 概念 | p20、p38、p79、p83、p84 |
| `fg20/concept/localization-functor` | 局部化函子 $\Delta_\kappa$ 与紧化函子 | 概念 | p45、p47、p48、p49、p50、p51、p52、p53 |
| `fg20/concept/skyscraper-term` | 摩天层（skyscraper sheaf）：定义、与零膜的对偶及用词 | 概念 | p44、p49 |
| `fg20/conjecture/hom-coinvariants-v` | Hom–余不变量猜想（$V^G_\kappa$ 版） | 猜想 | p26、p27 |
| `fg20/conjecture/two-junctions` | 双接合自然同构猜想 | 猜想 | p51、p52 |
| `fg20/deriv/kernel-construction` | 论证链二：对偶函子的核与局部化实现（§4.4–§6.5） | 推导 | p31、p34、p35、p40、p47、p50、p53 |

### D · 具体理论：U(1)/SU(2)/一般群（§7–§9）

| id | 标题 | 类型 | 原文页 |
|---|---|---|---|
| `fg20/concept/discrete-theta` | 离散 $\theta$ 角与线缺陷的格 | 概念 | p75、p76、p77、p78 |
| `fg20/concept/overall-form` | 整体形式（global form）：$SU(2)$ 与 $SO(3)$ | 概念 | p3、p22、p23、p69、p70 |
| `fg20/deriv/examples` | 论证链三：U(1)、SU(2)/SO(3) 与一般群的逐级验证（§7–§10） | 推导 | p56、p64、p68、p71、p75、p76、p79 |
| `fg20/example/su2-variants` | SU(2)/SO(3) 接合变体：整体形式只差一个简单辅助顶点代数 | 例子 | p64、p66、p67、p70、p71、p73、p74 |
| `fg20/example/u1` | U(1) 情形：基本接合、自由费米子扩张与 $\mathrm{D}_\kappa$ 的紧化像 | 例子 | p56、p57、p59、p60、p61 |

### E · 其他对偶核与展望（§10–§11）

| id | 标题 | 类型 | 原文页 |
|---|---|---|---|
| `fg20/correction/kappa-consistency` | $\ka/(q\ka-1)$ 与 $\ka/(1-q\ka)$ 是两个量：核扭变与函子源层级差一个负号（订正译注 19） | 勘误 | p31、p37、p38 |
| `fg20/correction/lacing-subscript` | $\tso(5)$ 漏水平下标：式 (8.10) 应为 $(\sVir_{1+2\ka^{-1}}\times \tso(5)_1)_e$ | 勘误 | p72、p73 |
| `fg20/correction/missing-parens` | 四处括号不配对：多一右括号、$\on{Ob}(\cdot)$ 吞括号、$g(B)$ 与 $\Bun_{g(G)}$ 缺右括号 | 勘误 | p25、p27、p31、p32 |
| `fg20/correction/p-in-z` | 「$p\cdot \Z$」应为「$p\in \Z$」：Conjecture 4.1 里 $g=T^n$ 的整数参数条件 | 勘误 | p30、p35 |
| `fg20/correction/x-pq-typo` | 带限定语的主语写错：$X_{0,0}(G)$ 应为 $X_{p,q}(G)$ | 勘误 | p35、p36 |
| `fg20/remark/errata-index` | 48 条译注的类型总表与立卡口径：只对 5 项实质问题立卡 | 注记 | p12、p16、p30、p40、p60 |


## 与邻近数据集的关系

- [`frenkel09`](../frenkel09/)：Frenkel 的 Bourbaki 报告（Séminaire Bourbaki 1010），讲规范场论与 Langlands 对偶的宏观图景；本集是它的「量子化 + 顶点代数」细部。
- [`qlc`](../qlc/)：Gaitsgory《Quantum Langlands Correspondence》笔记（量子 Langlands 对应的函子形式）；本集的猜想 4.1 与 qGL 函子群胚把它与本文框架对上。
- [`ggl*`](../) 系列：GGL 未刊文汉化；其中 ggl16（Frenkel–Witten）、ggl28（Beilinson–Drinfeld）与本集 §5 的核顶点代数、§7–§9 的 U(1)/SU(2) 分析相邻。
