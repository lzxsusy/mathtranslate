<!-- 数译综述 v1.0.1；status: draft；本文件随数据集以 CC0 提供，引用/转述请标注来源。 -->

---
id: page/geometric-langlands
title: 几何 Langlands 纲领：综述与导航
aliases:
  - 几何 Langlands 纲领
  - 几何 Langlands 对应
  - geometric Langlands correspondence
  - geometric Langlands program
  - 几何朗兰兹纲领
kind: topic
status: reviewed
version: 2.0.7
reviewed_by:
  - lead
reviewed_on: 2026-11-29
related:
  - page/kapustin-witten
  - page/langlands-program
entries:
  - geometry/geometric-langlands
  - geometry/bun-n
  - geometry/local-system
  - geometry/hecke-eigensheaf
  - geometry/hecke-correspondence
  - geometry/perverse-sheaf
  - geometry/verdier-duality
  - geometry/geometric-satake
  - geometry/geometric-class-field-theory
  - geometry/picard-variety
  - geometry/abel-jacobi
  - geometry/affine-grassmannian
  - algebra/langlands-correspondence
  - algebra/hecke-operator
parents:
  - page/langlands-program
order: 20
note: 本页是 v2.0.7 长篇综述与导航（2026-11-29 根据盲审清单 B 逐条核原文后的勘误版：按 de Rham/Betti 分开自守范畴、修正 GL₁ 维数与「单值/纤维求值」术语、把 Hitchin 纤维化放回 Higgs 侧、补 SU(2)↔SO(3) 与粗 Langlands 函子的伴随关系；全部改动列在附录 F「勘误与正负对照」；状态 reviewed）。v2.0.5 已含 Ben-Zvi 综述的三幅艺术插图（绘者 Elliot Kienzle，画廊 https://chessapig.github.io/art/langlands）：§1.3 Mellin 变换、§2.2 Bun_G 的尖点分层、§2.4 Hitchin 纤维化与整体幂零锥；图注均标 BZ26 图号、版权与撤下声明；v2.0.7 将绘者 Elliot Kienzle 的官方图说（Mellin 谱分解、Bun_G 分层、Hitchin 纤维化与 Whittaker 层「白色麦田」）译入图注并给出画廊锚点。叙事底本：D. Ben-Zvi, *What is the Geometric Langlands Correspondence about?*（AMS Current Events Bulletin / arXiv:2605.23167v1，2026）；证明底本：P. Scholze, *Geometric Langlands*（Séminaire Bourbaki n°1252，2026）中译；技术底本：陈麟《几何 Langlands 理论导论》中译、Laumon 2002 Bourbaki 906 中译；物理侧底本：Kapustin–Witten 2006 中译、Witten 2008 中译、Frenkel 2009 Bourbaki 中译。概念旁的资料卡宏（card 宏，ID 见附录 D）指向资料卡，〔…〕标记指向仓库内文献页，简称与页码基准见 §0.5 与附录 C。
compiled_from:
  - id: bzg/concept/glc-overview
    hash: 6c1bc851d5ef9680
  - id: bzg/concept/function-field-langlands
    hash: eb1ae20d005e8400
  - id: bzg/concept/dual-group
    hash: acecc49879b9cd59
  - id: bzg/concept/spectral-theorem
    hash: b168dd203ef466c9
  - id: bzg/concept/categorical-fourier
    hash: d870a0bbfc284c81
  - id: glc1/concept/automorphic-category
    hash: 0027e535325ed187
  - id: glc/concept/global-langlands-functor
    hash: 8b261e1a71005460
  - id: bzg/concept/picard-jacobian
    hash: d86f80e10edc7740
  - id: bzg/concept/gl1-derham-glc
    hash: d8bfe4c35304ca06
  - id: bzg/concept/hecke-operators
    hash: e1bcc38b820d840a
  - id: glc/concept/hecke-eigensheaf-general
    hash: 1c22e4d4c6d9a856
  - id: bzg/concept/geometric-satake
    hash: 9b0126994dad3174
  - id: glc/concept/categorical-langlands-conjecture
    hash: 71b556e7095a05f2
  - id: glc/concept/restricted-spectral-stack
    hash: bf9365933f0dc1ff
  - id: glc/concept/betti-spectral-stack
    hash: d3a45f5b88fe89bf
  - id: glc/concept/derham-betti-elliptic-mismatch
    hash: 6853dd4bc586c42e
  - id: glc1/concept/indcoherent-nilpotent-support
    hash: 75e6ccf06e6f65fb
  - id: glc/concept/ind-coherent-sheaves
    hash: 84200c42b45cf873
  - id: glc/concept/nilpotent-singular-support
    hash: 16301899c74097c2
  - id: glc/concept/global-nilpotent-cone
    hash: be87ac7c535bdea0
  - id: glc/concept/hecke-lisse-sheaves
    hash: 8065015c78cbfcc2
  - id: glc1/conjecture/glc-conjecture
    hash: 2e2194ff919d7462
  - id: glc/concept/cuspidal-de-rham
    hash: dc88d9612f99fe6a
  - id: bzg/concept/proof-map
    hash: 01adb36b3ba9ce15
  - id: bzg/concept/spectral-action
    hash: 7590b70185bde34f
  - id: bzg/concept/indicoh-nilpotent-support
    hash: d01b06368addfcf2
  - id: glc/concept/categorical-trace
    hash: a4168e0234986863
  - id: glc/concept/frobenius-twisted-trace
    hash: 297cfa292caf9cb9
  - id: glc/concept/whittaker-conservativity
    hash: 21fbeb31a3294d17
  - id: glc/concept/whittaker-equivalence
    hash: f2e53b95e14697a6
  - id: glc/concept/eisenstein-compatibility
    hash: d7817a8fbd9050c4
  - id: glc/concept/eisenstein-reduction
    hash: 71a15484ac5378e5
  - id: bzg/concept/kac-moody-opers
    hash: b37ea1e4f8dfe1ea
  - id: glc/concept/factorization-fle
    hash: e9fad9232bb3d196
  - id: glc/concept/double-adjunction
    hash: c3a3432f8062a212
  - id: glc/concept/cuspidal-conservativity
    hash: 6c6dcb4f6c6b6c3a
  - id: glc/concept/km-whittaker-duality
    hash: ad2d54df09900faf
  - id: glc/concept/hecke-eigensheaf-oper
    hash: 10635db8ef6a86de
  - id: kw/concept/n4-sym-theory
    hash: 3a9f8474feadd130
  - id: kw/concept/s-duality
    hash: 8983d95c392cbb6a
  - id: kw/concept/gno-dual-group
    hash: f156ff415dbe3325
  - id: kw/concept/topological-twist
    hash: a9626753c6a29ecf
  - id: kw/deriv/canonical-parameter
    hash: ab11ca0ed3863598
  - id: kw/concept/hitchin-moduli
    hash: 6a8a51170e4cdce6
  - id: kw/concept/hyperkahler-manifold
    hash: 0b628f23ce3558c5
  - id: kw/concept/hitchin-fibration
    hash: 4543030964441bbe
  - id: kw/concept/mirror-symmetry
    hash: 3d18be442536ba2d
  - id: kw/concept/thooft-operator
    hash: b9fd773d2b238b5e
  - id: kw/concept/affine-grassmannian
    hash: 1e0a3d7c35fd25e1
  - id: kw/concept/eigenbrane
    hash: 7f218dc33a2039cc
  - id: kw/concept/hecke-eigensheaf
    hash: addf72b1edc83cf4
  - id: frenkel09/concept/gauge-theory-langlands-bridge
    hash: 02109b38e00859e7
  - id: frenkel09/deriv/sdual-to-triangle
    hash: ae3effbf59a6f0a2
  - id: kw/concept/canonical-coisotropic-brane
    hash: da606cf13a86dc29
  - id: bzg/concept/physics-s-duality
    hash: 773465dec83b165c
  - id: glc/concept/restricted-local-systems
    hash: 9c2074e3d23700dd
  - id: bzg/concept/dolbeault-glc
    hash: f4fbb04b04a1caf8
  - id: bzg/concept/quantum-glc
    hash: 4315092844a790d1
  - id: bzg/concept/ramified-glc
    hash: 2940629c63020211
  - id: bzg/concept/local-langlands
    hash: badf3ee7fe401de0
  - id: bzg/concept/relative-langlands
    hash: ff38cdbe6273be0f
  - id: glc/concept/fundamental-local-equivalence
    hash: 29669f59f6752165
---

## §0 导读：这块石碑怎么读

**本节回答**：这份长综述写给谁、怎么读、读完能拿到什么；以及一个必须先说清的诚实边界——哪些已经是定理，哪些还只是猜想。

### 0.1 一句话，三句话，一块石碑

**一句话**：几何 Langlands 纲领断言，一条曲线上的「自守侧」与「谱侧」是同一个范畴的两种写法；2024 年，这个断言在特征 0 的曲线上被证明了（〔SCH26 定理 2.11 p.18〕；〔CL23 主定理 p.76〕）。

**三句话**：
1. 它是数论 Langlands 纲领的**几何类比**，不是它的特例——把数域换成曲线、Galois 表示换成局部系统、自守表示换成层（§1）；
2. 它的现代陈述是一个**范畴等价**：`DMod(Bun_G) ≃ IndCoh_Nilp(LocSys_Ĝ)`，右端的「幂零」不是技术噪声（§2）；
3. 它的证明是 2024 年的五篇论文（GLC I–V），主线是「搬到函数域 → 造谱作用 → Whittaker 与 Eisenstein 归纳 → 尖点收口」（§3）；而它的物理直觉来自 2006 年的 Kapustin–Witten 电磁对偶（§4）。

这块「石碑」的比喻是全文的骨架：数论、函数域、复曲线三个世界共用一套「Galois 侧 ↔ 自守侧」的语法；几何 Langlands 是把这套语法刻到曲线与层上的那一版铭文。§1 讲石碑本身，§2 讲铭文的现代写法，§3 讲铭文是怎么被读出来的，§4 讲它在物理世界的投影，§5 讲还有哪些字没读出来。

### 0.1.1 为什么值得读一篇这么长的综述

几何 Langlands 纲领的现代证明本身是五篇论文：GLC I 43 页、II 448 页、III 330 页、IV 64 页、V 62 页，合计 947 页；它们又建立在 Arinkin–Gaitsgory、Ben-Zvi–Nadler、Gaitsgory、Raskin 等人二十年积累的导出代数几何与 D-模机器上。直接读原始论文，初学者往往在「第 2 页就不知道右侧的叠是哪一种」上卡住。

本文做三件事：把 947 页压成一条可复述的逻辑链（§3）；把每个对象在「它是什么、为什么要它」的层面钉死（§2）；把物理直觉与数学定理的边界画清楚（§4）。附录 C 给出每句话的源文件路径与页码基准，方便你回到原文。

与 Ben-Zvi 2026 综述（BZ26，34 页）的分工：BZ26 是「用直觉换准确」的导览（作者自述 "I consistently err on the side of intuition over precision"），适合先建立图像；本文在它之上补四样东西：现代陈述的逐项定义与边界（§2）、五部曲的十步证明地图（§3）、物理侧的逐节对应与限度（§4）、以及可核验的引用（每条到编号或页）。

本文的取舍：宁可少讲一个定理，也要把主定理的每个假设与两处易混点写清楚；宁可多给一条出处，也不写一句无法回原文检查的话。§3 只给证明的逻辑骨架与关键输入，完整技术细节请沿附录 C 的源文件进入。

### 0.1.2 本文不做什么

不重复 BZ26 的叙事（§1 只保留最小历史与石碑结构）；不给出五部曲的全部技术证明（§3 只到「每一步输入什么、输出什么」）；不把物理推导翻译成数学证明（§4 明确画出边界）；不替代原始文献（附录 C 是入口，不是替代品）。

### 0.2 三个入口

不同读者不必从头读到尾。按你的目的选一条：

| 你的目的 | 读哪里 | 大约用时 | 可以跳过 |
|---|---|---|---|
| 知道「这是什么、证了没有」 | 0.1 → §1.1（三栏表）→ §2.5（主定理五版本）→ §5.1（状态盘） | 15 分钟 | §3 的全部细节 |
| 能向别人讲清楚、判断文献 | §1 → §2 → §4.6（物理词典大表）→ §5 | 半天 | §3.4–§3.8 的技术步骤 |
| 想进入这个方向做研究 | 全文；§3 按「十步」精读；附录 C 当书架 | 一周以上 | 无（但 §3 可先读 3.2–3.3） |

如果你只有十分钟，读 **0.1 + 1.1 + 2.5 + 5.1** 四段即可；如果你要验证本文的某句话，附录 C 给出每一条引用的源文件路径与页码基准。

### 0.2.1 读前须知：三件事

如果只懂「层与导出范畴的入门课」，读本文前只需先认三样东西；不熟也没关系，§2 会展开，这里先给最小版本，免得第一章就被符号拦住。

1. **`Bun_G` 不是流形，是叠**。它参数化曲线 `X` 上 `G`-丛的同构类；每个丛有自同构群，所以它是模叠，且不拟紧（可以跑到 `X` 的尖点或退化处）。本文的动作几乎都发生在它上面的层范畴里，而不是在 `Bun_G` 的点集上（§2.2）。
2. **Hecke 函子不是「一个算子」，是沿对应关系的拉回-推前**。对每个点 `x∈X` 与 `Ĝ` 的表示 `V`，有一个 Hecke 对应 `Hck_{V,x}`：两个 `Bun_G` 的拷贝通过「在 `x` 处修改丛」联系起来；Hecke 特征层就是使这些对应作用等于「乘一个局部系统」的层（§1.6、§3.1）。
3. **IndCoh 与 QCoh 在奇异叠上不同**。在光滑情形两者一致；一旦底叠带奇点（`LocSys_Ĝ` 正是），QCoh 就丢失信息，必须用 IndCoh 并加上幂零奇异支撑条件。最小例子（与 §2.4 用同一个）：取 `Y=Spec k[ε]`，`ε` 的度数是 −1；`k∈Coh(Y)` 但 `k∉Perf(Y)`，因为 `k` 作为 `k[ε]`-模没有有限长的自由分解——于是 `Perf⊊Coh`，且 `IndCoh` 与 `QCoh` 也有实质差别（§2.4、附录 B）。

### 0.2.2 三条不要做的事

- **不要把 §4 的物理推导当证明**：KW06 是启发式推导，2024 年五部曲才是证明；§4.10 会给出物理未覆盖的三处接缝（Kac–Moody 局部化的非拓扑性、分歧、相对版本）。
- **不要混淆「特征值」与「特征层」**：几何 Langlands 要分解的是整个层范畴，不是挑出特征向量；点层的像是 Hecke 特征层（§2.6 详述）。
- **不要期待数域版本已被证明**：定理 2.11 只覆盖曲线；数域连第一步「把自守形式提升为拟凝聚层」都失效（〔SCH26 注 1.9 p.10〕）。

### 0.3 全景地图

```mermaid
flowchart LR
    A["数论 Langlands\n（罗塞塔石碑）"] --> B["几何化：曲线 + 层\n§1"]
    B --> C["现代陈述\n两侧范畴等价 §2"]
    C --> D["2024 五部曲\n证明轮廓 §3"]
    C --> E["规范场论解释\n电磁对偶/镜像 §4"]
    D --> F["现状与展望\n未读的字 §5"]
    E --> F
```

五节各回答一个问题，互不替代：

- **§1 罗塞塔石碑**：这个纲领从哪来？「几何」到底换了什么？
- **§2 现代陈述**：精确的命题是什么？每个符号、每个假设、每处微妙在哪里？
- **§3 2024 五部曲**：这个命题怎么被证明的？五篇论文各自负责哪一块？
- **§4 物理侧**：为什么物理学家早在 2006 年就「知道」它该成立？物理图像与数学定理的边界在哪？
- **§5 现状与展望**：证完意味着什么？还有哪些真正的开放问题？

### 0.3.1 五节之间的依赖关系

§2 依赖 §1 建立的语言，但不依赖 §1 的任何细节；§3 依赖 §2 的陈述（尤其主定理的五个版本）；§4 与 §3 平行——物理侧回答「为什么该信」，不是证明链条上的一步；§5 依赖前三节，也可以独立阅读。合理的读法：先读 §1、§2，再决定走 §3（数学证明）还是 §4（物理直觉）；两条路在 §5 汇合。这也是为什么 §0.2 的三个入口可以跳读而不散架。

### 0.4 诚实声明：哪些是定理，哪些不是

这是本文最重要的约定。综述最容易犯的错，是把「物理推导」「专家共识」「类比」写成「定理」。本文的立场：

**已经证明的**（截至 2026 年，以源文件为准）：
- 特征 0、de Rham/Betti/étale 三情形：范畴等价成立（〔SCH26 定理 2.11 p.18〕）；
- 函数域、`F_q` 上：`A_c(Bun_G(F_q)) ≅ Γ(LocSys′, ω)`（〔SCH26 定理 1.7 p.8〕）；
- 特征 `p` 充分大：在开闭子叠 `LocSys′` 上成立（〔SCH26 定理 2.12 p.18〕）。

**尚未证明的**：
- 数域情形（问题 1.2 的那一步就失效，〔SCH26 注 1.9 p.10〕）；
- 局部几何 Langlands（〔CL23 猜想 1.4.1 p.10〕）、量子 Langlands（〔CL23 猜想 1.5.1 p.11〕）；
- Dolbeault 版的完整陈述、分歧情形的完整图景、一般特征 `p`。

**物理侧的地位**：Kapustin–Witten（2006）给出的是**推导/预言**，不是证明（§4.1、§4.9 会反复强调）；2024 年五部曲才是数学证明。物理图像的价值在于「猜对了对象与定理」，而不是替代证明。

凡本文出现「编者按：……」的地方，都是没有单一源文件可核的判断——能核的都已核掉，核不掉的会写明依据或标「作者判断」。引用规则是分层的：源文献有编号的给定理/猜想/定义编号；BZ26 这类没有编号定理的综述给「§ + 页码」；其余给节 + 页。请把这两条当作阅读时的过滤器。

### 0.4.1 三个常见的过度简化

- **「几何 Langlands = 对每个局部系统造一个 Hecke 特征层」**：这是 1990 年代的猜想形态，只覆盖「点」的像；2024 年证明的是范畴等价，Hecke 特征层只是点层在该等价下的像（§2.6 第 4 条）。
- **「五部曲证的是数域 Langlands」**：不是。它证的是曲线上的几何版本；数域版本仍是猜想，而几何情形之所以可证，恰恰因为函数域有 Frobenius、曲线有几何工具（§1.1、§5.1）。
- **「物理推导已经证明了 Langlands 对偶」**：没有。物理给出「为什么这个陈述该成立」的机制与可检验预言；数学证明是另一条独立的路（§4.10）。

### 0.4.2 读后自检：五个问题

读完本文，你应该能不看原文回答下面五个问题；答不上来的那个，就是该回去重读的节。

1. 主定理两端分别是什么范畴，右端为什么要加「幂零」？
2. 定理 2.11 允许哪些底域与系数域？数域为什么不行？
3. 五部曲的哪一步负责「Galois → 自守」方向，哪一步负责反方向？
4. KW06 的物理推导与 2024 年五部曲各自证明了什么、没有证明什么？
5. §5.1 的状态盘上，还有哪三格是空白？

### 0.5 记号、引用与页码约定

- **术语**：全文服从随稿冻结的术语表（附录 B）；对偶群统一写 `Ĝ`；禁用「本征值/朗兰兹/希钦/韦伊」，分别写「特征值/Langlands/Hitchin/Weil」。
- **引用格式**：`〔简称 编号/节, 页码〕`，例如 `〔SCH26 定理 2.11 p.18〕`、`〔CL23 定义 1.1.3 p.6〕`、`〔BZ26 §2.5 p.13〕`；多源用分号隔开。
- **页码基准**（附录 C 给出完整对照）：
  - BZ26：`工程文件/full.txt` 的 `===== PAGE n =====` 标记，`n` 即原文页；
  - SCH26：引用**原文印刷页**（p.1–56）；中译注本 45 页，页对照见 `资料卡/03-条款索引.md`，不要拿 PDF 页冒充原文页；
  - CL23：引用**原书页**（英文原版 `glc2023.pdf`，85 页，PDF 页 = 书页）；中译注本 110 页的印刷页码不同（= PDF 页 − 5），按编号检索；
  - KW06：中译注本引用原文印刷页（§ 节号 + 页）；
  - W08：原文 PDF 页（p.1–15）；F09：印刷页记作 `1010–NN`，正文引用写 `p.NN`（例：`〔F09 §5.2, p.17〕`）。
- **「五部曲」**：是本文对 2024 年 GLC I–V 五篇论文的合称（编者用语，见附录 B），不是作者们的自称。

### 0.5.1 符号速查

| 记号 | 含义 | 首次出现 |
|---|---|---|
| `k`, `X` | 底域（char 0 或 p）、光滑射影连通曲线 | §2.2 |
| `G`, `Ĝ` | 约化群、Langlands 对偶群 | §1.2 |
| `Bun_G` | `X` 上 `G`-丛模叠 | §2.2 |
| `LocSys_Ĝ` | `X` 上 `Ĝ`-局部系统的导出叠 | §2.3 |
| `LocSys′` | char p 情形下的开闭子叠 | §2.5 |
| `DMod`, `D(Bun_G)` | D-模（导出）范畴 | §2.2 |
| `IndCoh_Nilp` | 带幂零奇异支撑的 Ind-凝聚层范畴 | §2.4 |
| `D_Nilp(Bun_G)` | 自守侧对应的子范畴 | §3.4 |
| `Gr_G`, `Op_Ĝ` | 仿射 Grassmann 簇、oper 叠 | §3.8 |
| `Whit(G)`, `KL(G)` | Whittaker 范畴、临界层 Kac–Moody 表示范畴 | §3.6、§3.8 |

### 0.5.2 三步核验引用法

本文的引用不是装饰。想验证某句话：(1) 查附录 C 的简称表，确认「SCH26 / CL23 / BZ26 / …」指向哪份源文件、页码基准是什么；(2) 按编号回到源文件（例如 `〔SCH26 定理 2.11 p.18〕` 就去 SCH26 原文 p.18 找 Theorem 2.11）；(3) 若只有节 + 页（BZ26 属此类），按该节起始页往后读两页通常能定位。遇到「编者按」或「作者判断」，那是本文自己的综合；遇到编号对不上，以源文件为准。

### 0.6 与本仓库其他页面的关系

本页是「导航页面」，不是孤立的长文。相邻页面：

- `kapustin-witten.md`：物理侧专页（Kapustin–Witten 论文的逐节导航）；本文 §4 是它的综述化版本。
- `langlands-program.md`：数论侧总页；本文 §1 只取几何 Langlands 需要的部分，完整数论背景请从该页进入。
- 各中译工程（`08_source_code/` 下 SY02-10、SY02-45、SY02-33、SY02-37、SY05-25 等）：本文所有引用的一手来源，附录 C 给路径。

### 0.6.1 按身份选读

- 做表示论或算术的人：§1 → §2 → §5.3.1–§5.3.3；跳过 §4 的规范场论细节，把 §4.6 的表当词典查。
- 做代数几何或导出范畴的人：§2 → §3，重点看 §3.4（`D_Nilp` 为什么必需）、§3.5（谱作用）、§3.9（尖点收口）。
- 做数学物理的人：§4 → §1.5 → §5.2 的问题四、八，再回 §2.5 看定理的精确形式。
- 只想判断「这条新闻是否可信」的人：0.1 + §2.5 + §5.1，十五分钟。

### 0.7 版本

- 本页版本：v2.0.1（2026-11-28；同日 2.0.0 首发后按独立审稿意见修订：扩写导读、统一简称与页码规范、补全二级文献表、修复附录 D 公式）。底本：BZ26（Ben-Zvi 2026 综述）、SCH26（Scholze Bourbaki 1252）、CL23（陈麟讲义）、KW06（Kapustin–Witten）、W08（Witten 2008）、F09（Frenkel 2009）、LAU02（Laumon Bourbaki 906）。
- 反馈与勘误：请在本页 issue 或仓库 PR 中注明行号与源文件页码；引用编号与原文不符者，一律以原文为准并优先修正。
- 本页与工作目录里 README 与 briefs 的版本由工作目录统一维护；正式页只保留读者需要的版本与底本信息。

## §1 罗塞塔石碑：三个世界与同一张密码表

**本节回答**：几何 Langlands 究竟在 Langlands 纲领的哪一栏上工作？把「数域」换成「代数闭域上的曲线」时，一共换掉了哪些东西、哪些东西被保留了下来？为什么这不是「数论 Langlands 的复化」，而是一次把域、表示与函数同时重写的整体翻译？读完本节，你应当能用自己的话复述三栏对照表，说明几何化必须同时做三件对象替换外加测度替换，并且在 GL₁ 这个唯一能完整算出的情形里把对应写成可验证的公式。

### 1.1 一块石碑，三种语言

结论先行：几何 Langlands 是 Weil「罗塞塔石碑」第三栏的现代形态。它并不试图把数论结果「搬到 C 上」，而是把 Langlands 对应里的三个位置——底域、Galois 侧对象、自守侧对象——同时替换为代数几何对象，使得「谱分解」变成「范畴分解」。

这块石碑的比喻出自 Weil：Langlands 纲领在不同场景下的 incarnation，其翻译「通常按照 Weil 的罗塞塔石碑进行，它有三栏：一、数域的原始设定；二、有限域 $\mathbb{F}_q$ 上函数域这一相近但更易处理的设定，等价地，$\mathbb{F}_q$ 上的光滑射影曲线 $X$；三、代数闭域上光滑射影曲线的几何设定，例如在 $\mathbb{C}$ 上，它们等价于 Riemann 面」〔SCH26 §1 p.1〕。下表把这三栏并排摆开，每一行是同一个「语法位置」在三种语言里的对应物。

| 位置 | 第一栏：数域 | 第二栏：$\mathbb{F}_q$ 上曲线 | 第三栏：代数闭域上曲线 |
|---|---|---|---|
| 底座 | 整体域 $F$（如 $\mathbb{Q}$） | 函数域 $\mathbb{F}_q(X)$ | 曲线 $X/k$，$k$ 代数闭（$k=\mathbb{C}$ 或 $\overline{\mathbb{F}}_q$） |
| Galois 侧 | $\mathrm{Gal}(\overline{F}/F)$ 的 $\ell$-进表示 | $\mathrm{Gal}(\overline{\mathbb{F}}_q(X))$ 的表示，等价于 $\overline{\mathbb{Q}}_\ell$-局部系统 | 局部系统 $\pi_1(X)\to \hat G$，或带平坦联络的 $\hat G$-丛 |
| 自守侧 | $G(\mathbb{A}_F)$ 的自守表示 | 函数空间 $A(\mathrm{Bun}_G(\mathbb{F}_q))$ 上的 Hecke 作用 | 层范畴 $D(\mathrm{Bun}_G)$ |
| 算子 | 局部 Hecke 算子 $T_p$ | Hecke 代数 $T_x=\mathbb{C}[G(\mathcal{O}_x)\backslash G(F_x)/G(\mathcal{O}_x)]\cong \mathcal{O}(\hat G/\mathrm{ad}\,\hat G)$ | Hecke 函子 $\mathrm{Hck}_x$ |
| 分析/周期 | L-函数的 Euler 积 | 同左（此时已是定理的对象） | L-函数缺席，代之以周期与整体截面 |
| 状态 | 猜想（$\mathrm{GL}_1$ 即类域论） | $\mathrm{GL}_n$ 已是定理 | 未分歧、特征 0 情形已是定理 |

这张表之所以有力量，是因为三栏共享的语法不只是「Hecke 特征值 ↔ Galois 参数」这一句口号，而是一整套局部-整体原则：自守侧有局部 Hecke 算子，Galois 侧有局部 Frobenius 共轭类，两边都装配成整体对象之后再比较。Weil 猜想本身就是石碑的一次成功应用〔F09 p.4〕：它把「ζ 函数 ↔ Frobenius 特征值」这条语法在函数域上兑现，Deligne 的证明顺带给了几何 Langlands 第一套工具。理解这一点，就不会把三栏对照当成修辞练习——它是逐栏可检验的数学命题，只是每栏的检验难度差别巨大。

三栏不是同一个定理的三种写法，每换一栏都要付出代价。第一栏到第二栏丢掉了 archimedean 位与 Hodge 结构；第二栏到第三栏丢掉了 Frobenius 与有限性——第三栏没有「取 Frobenius 迹把层变成函数」这一步，换来的是代数几何与六函子形式化。Weil 本人提醒过这种翻译的脆弱：各栏之间「意义差别极大，没有任何东西让我事先准备好……我只找到了字典的碎片」〔F09 p.4〕。因此「同一张密码表」指的是对应关系的语法相同——都是「Hecke 特征值 ↔ Galois 参数」——而不是数值相同。

顺带一提，Langlands 本人的原表述其实只涉及左边两栏：数域与函数域，函数域版本的 $\mathrm{GL}_n$ 对应是 $n$ 维 Galois 表示〔F09 p.2〕。第三栏是后来者——Beilinson、Drinfeld、Laumon、Gaitsgory 等人——加上去的；加它的动机不是「更一般」，而是「代数几何更丰富、Hecke 算子有更好的几何模型」。这个动机决定了本综述的重点：我们关心第三栏内部的结构，以及它如何反过来解释第二栏。

第二栏值得当作证据，因为它已经兑现。Drinfeld 从 1970 年代起研究 $\mathbb{F}_q$ 上曲线的 Langlands 纲领，并把它推进到 $\overline{\mathbb{F}}_q$〔SCH26 §1 p.2〕；对 $\mathrm{GL}_2$ 由 Drinfeld 完成，对一般 $\mathrm{GL}_n$ 由 V. Lafforgue 于 2002 年完成（编者按：Lafforgue 2002 的 $\mathrm{GL}_n$ 函数域定理是本领域共识，SCH26 该页只述及 Drinfeld 的开端，未列此条目）。2024 年证明的第三栏定理又能反向翻译回第二栏，回答函数域 Langlands 纲领里一些最基本的问题〔SCH26 §1 p.2；SCH26 定理 1.7 p.8〕；Lafforgue 2018 的函数域工作则把几何与算术两条线重新接上〔SCH26 注 2.9 p.17〕。

```mermaid
flowchart LR
    C1["第一栏\n数域 F"] --> C2["第二栏\nF_q 上曲线 X"]
    C2 --> C3["第三栏\n代数闭域上曲线 X"]
    C1 --- G1["Galois 表示"]
    C2 --- G2["Q_ℓ-局部系统"]
    C3 --- G3["π₁(X) → Ĝ 局部系统"]
    C1 --- A1["自守表示"]
    C2 --- A2["A(Bun_G(F_q))"]
    C3 --- A3["层范畴 D(Bun_G)"]
```

这三栏之间只有类比，没有函子：不存在一个从第一栏自动通往第三栏的构造。真正被证明的对应都是具体的、逐栏的定理，这正是下一小节要回顾的「最小 Langlands」。

{{card:bzg/concept/glc-overview}}

{{card:bzg/concept/function-field-langlands}}

### 1.2 Langlands 纲领最小回顾：为几何读者写

结论先行：在数域上，Langlands 纲领要回答的问题是「带 Hecke 作用的向量空间 $A(M/\Gamma)$ 长什么样」；答案的候选形式是一个谱定理——把自守函数写成「谱参数空间上的整体截面」。要让这句话有意义，需要先有对偶群 $\hat G$，而 $\hat G$ 完全由 $G$ 的根数据取对偶得到。

设 $G$ 是 $\mathbb{Q}$ 上的约化群，$\mathbb{A}_F$ 是整体域 $F$ 的 adele 环。一个自守表示可以操作地定义为 $G(\mathbb{A}_F)$ 在 $L^2(G(F)\backslash G(\mathbb{A}_F))$ 中出现的不可约子商；每个这样的表示是局部 Hecke 代数的一族特征值，即一个特征 $\psi: T\to \mathbb{C}$，其中 $T$ 是由所有局部 Hecke 算子生成的交换代数。Langlands 纲领的中心问题正是描述 $A(M/\Gamma)$ 及其上的 $T$-作用〔SCH26 问题 1.2 p.3〕。他的工具是谱分解：连续谱由 Eisenstein 级数给出，离散谱分解为不可约自守表示，其中有一部分「residue of Eisenstein series」，真正新的部分称为尖点表示〔SCH26 §1 p.3–4〕。

对偶群从哪里来？把 $G$ 的根数据 $(X^*(T),X_*(T),\Phi,\Phi^\vee)$ 的「根与余根、特征与余特征」对调，得到的根数据定义了 $\hat G$。这一步完全是代数操作，但它的结果决定了全部算术：$\mathrm{GL}_n$ 与 $\mathrm{SO}_{2n}$ 自对偶，$\mathrm{SL}_n$ 与 $\mathrm{PGL}_n$ 互换，奇数维正交群与辛群互换〔BZ26 §1.4.1 p.7〕。对偶群第一次出现是在 L-函数里：对每个表示 $r:\hat G\to \mathrm{GL}_N$，自守表示 $\pi$ 的 L-函数 $L(s,\pi,r)$ 与 Galois 表示 $\sigma:\mathrm{Gal}(\overline{F}/F)\to \hat G$ 的 L-函数 $L(s,\sigma\circ r)$ 应当相等。函子性可以一句话概括：自守表示沿 L-同态变换。

L-函数是这套对应的度量衡。一个自守 L-函数在收敛域内是 Euler 积 $\prod_p L_p(s,\pi_p)$，每个局部因子由 $\pi_p$ 的 Satake 参数（即 $\hat G$ 中的一个共轭类）决定，猜想要求它解析延拓并满足函数方程。几何侧没有 Euler 积，所以在几何 Langlands 的文献里 L-函数「显著缺席」，取而代之的是周期与整体截面：Eisenstein 周期、Whittaker 周期、Kac–Moody 周期分别对应三种谱侧测量〔BZ26 §5.2 p.22〕。这是第三栏与第一栏最大的不同——对应不通过 L-函数表述，而通过「层与截面」表述。

谱定理还可以分成三个层次来记。第一层是支持：哪些 $\hat G$-局部系统会出现，这由 Hecke 特征值系统到 $\mathrm{Spec}(T)$ 的映射给出。第二层是重数：每个局部系统出现多少次，这由对偶复形 $\omega$ 在谱叠上的纤维决定。第三层是具体对象：在谱叠的每一点上，对应的自守对象到底是什么。对一般 $G$，数域情形连第一层都只有猜想（$\mathrm{GL}_1$ 即类域论，$\mathrm{GL}_2$ 已有大量已证情形）；几何情形第一、二层由谱作用与范畴等价回答，第三层才是「Hecke 特征层」的内容。分层记住可以避免把「存在对应」误读成「已经算出了对应」。

还有一个方向上的区分值得提前建立。Langlands 猜想通常拆成两个方向：Ramanujan 方向说的是自守侧自身的解析性质（特征值的绝对值界），互反方向说的是自守表示必须来自某个 Galois 参数。几何版本同样有这个二分：自守侧的「解析性质」变成层的几何性质（例如奇异支撑落在整体幂零锥内），互反方向变成「谱作用的存在性与完备性」。把它记成一句话：Ramanujan 方向约束自守侧，互反方向连接两侧；几何 Langlands 主定理主要是在证互反方向的范畴版本〔SCH26 注 1.3 p.5；注 1.4 p.5〕。

谱定理的精确形式体现了「同一张密码表」。Langlands 学派最深的猜想（现在通常称为「猜想 1.5」型陈述）说，存在定义在 $\mathbb{C}$ 上、参数化 $\mathrm{Spec}(\mathbb{Z})$ 上 $\hat G$-局部系统的叠 $\mathrm{LocSys}_{\hat G}$，带一个到 $\mathrm{Spec}(T)$ 的映射，并且有 $T$-等变同构 $A(M/\Gamma)\cong \Gamma(\mathrm{LocSys}_{\hat G},\omega)$〔SCH26 猜想 1.5 p.6〕。这个猜想可以拆成两步：先把 $A(M/\Gamma)$ 提升为 $\mathrm{LocSys}_{\hat G}$ 上的拟凝聚层（「自守到 Galois」方向），再验证这个层就是对偶复形（给出重数）。注意它现在还是一个「猜想的模板」，因为连「$\hat G$-局部系统」在 $\mathrm{Spec}(\mathbb{Z})$ 上该取什么定义都不清楚〔SCH26 注 1.6 p.6–7〕。

几何读者熟悉的入口是有限维谱定理的范畴化版本。给一个有限维向量空间 $V$ 与一个自同态 $H$，就等价于给 $\mathbb{C}_t$（即 $\mathbb{A}^1_t$；BZ26 用 $\mathbb{C}_t$ 记 $t$-轴）上的一个代数族，即一个拟凝聚层；这就是代数谱定理给出的范畴等价 $\{V,H\}\leftrightarrow \mathrm{QCoh}(\mathbb{A}^1_t)$〔BZ26 §1.3 p.4〕。再往前走一步：$\mathbb{Z}$ 的表示范畴等价于 $\mathbb{C}^\times_t$ 上的拟凝聚层，这就是 Betti Mellin 变换；在 de Rham 侧是 $\mathbb{C}^\times_z$ 上的 D-模与 $\mathrm{QCoh}(\mathbb{C}_s/\mathbb{Z})$ 的等价〔BZ26 §1.3.2–1.3.3 p.5–6〕。这些玩具模型说明「谱侧」就是「特征值取值的空间」，而 $\hat G$ 在几何侧的登场方式，正是把这个「特征值空间」从 $\mathbb{C}^\times$ 升级为一个局部系统叠。

![BZ26 Figure 1：Mellin 变换的视觉隐喻](../assets/bz26-fig1-mellin.jpg)

*图 1-1（BZ26 Figure 1）：**绘者官方图说**——左边是 $\mathrm{Loc}(\mathbb{C}^\times)$，局部系统画成 $\mathbb{C}^\times$ 上的覆叠；右边是谱侧 $\mathrm{QCoh}(\mathbb{C}^\times)$。层上的 Mellin 变换是两个范畴之间的等价，绘者把它画成字面意义的「谱分解」：每个局部系统被拆成它的各个「光谱」；对应有限覆叠的局部系统在谱映射下被送到单点；摩天层扮演「白光」，它分解到每一种光谱各一份。读图时把「颜色」换成「局部系统的单值/谱参数」，就是 §2 里 Hecke 特征值的几何版本。这是视觉隐喻，不是证明。图源：Ben-Zvi, arXiv:2605.23167v1, Figure 1；绘者 Elliot Kienzle 的官方图说见 <https://chessapig.github.io/art/langlands#slide=1mellin>；版权归原作者与绘者，按引用与教学用途使用，权利人通知即撤。*

在几何设定里，对偶群通过两条定理出现。第一条是几何 Satake：球 Hecke 范畴 $\mathrm{Sph}_G=\mathrm{Shv}(\mathrm{Gr}_G)^{L^+G}$ 作为对称单子范畴等价于 $\mathrm{Rep}(\hat G)$〔SCH26 定理 2.4 p.14；BZ26 §3.3 p.16〕。第二条是谱作用：$\bigotimes_{x\in X}\mathrm{Sph}_x$ 在层范畴上的作用经过 $\mathrm{QCoh}(\mathrm{LocSys}_{\hat G})$ 分解，于是「Hecke 联合特征值」被替换为「$\hat G$-局部系统」〔SCH26 定理 2.7 p.16；BZ26 §3.5 p.17〕。换句话说，$\hat G$ 不是从数论里搬来的装饰，它就是 Hecke 算子族的谱空间；几何 Langlands 的「现代陈述」就是把「$A(M/\Gamma)$ 的谱分解」升级为「$D(\mathrm{Bun}_G)$ 在 $\mathrm{LocSys}_{\hat G}$ 上的分解」。

{{card:bzg/concept/dual-group}}

{{card:bzg/concept/spectral-theorem}}

### 1.3 几何化：同时换掉三样东西

结论先行：几何化不是把底域 $\mathbb{F}_q$ 换成 $\mathbb{C}$，而是同时替换三件东西：域换成曲线、Galois 表示换成局部系统、自守函数换成层；此外还有一件容易被忽略的第四替换——测度与积分换成六函子与半密度扭转。四件替换必须一起做，只做其中任何一件都得不到几何 Langlands。

第一件，底座。把整体域换成代数闭域 $k$ 上的光滑射影曲线 $X$（亏格 $g$ 固定）。此时没有 Frobenius，也就没有「取迹变函数」的捷径；但曲线上的代数几何极其丰富，特别是有模空间。第二件，Galois 侧。把 $\mathrm{Gal}(\overline{F}/F)$ 的表示换成局部系统，即 $\pi_1(X)\to \hat G$ 的表示，或者等价的、在 de Rham 版本里换成带平坦联络的 $\hat G$-丛；后者让 $\hat G$-局部系统成为 $\mathrm{Bun}_{\hat G}$ 上带额外结构的对象，从而可以用代数几何操作〔SCH26 §4 p.23–25；BZ26 §2.3 p.11〕。第三件，自守侧。把函数空间 $A(\mathrm{Bun}_G(\mathbb{F}_q))$ 换成 $\mathrm{Bun}_G$ 上的层范畴 $D(\mathrm{Bun}_G)$：$\mathrm{Bun}_G$ 是 $X$ 上 $G$-丛的模叠，$D(\mathrm{Bun}_G)$ 可以是 D-模、Betti 层或 étale 层，具体取哪种正是下一节要对照的三版本。

自守侧还有一个选择必须交代：能不能只用半稳定丛的模空间？答案是不能。$\mathrm{Bun}_G$ 不是簇而是叠（每个点带自同构群），不拟紧，按度数有无穷多个分支，并有一条条「尾巴」——逐次线丛扩张构成的非紧方向，行为类似模曲线的尖点；取半稳定部分会得到奇异商，而且这个商不被 Hecke 算子保持，所以主定理必须用完整的 $\mathrm{Bun}_G$〔BZ26 §2.2.2 p.9–10〕。这些尾巴不是技术噪音：它们按 Levi 子群分层，最不紧的部分纤维化到 $\mathrm{Bun}_T$，正是 Eisenstein 级数的几何影子，也是 §3 按 Levi 归纳的出发点。判断一个几何 Langlands 陈述是否可靠，一个快速检查就是看它有没有把这条尾巴处理对。

第三件替换为什么必须升级到「范畴」而不是「向量空间」？因为第二栏的 Hecke 算子在第三栏变成了函子：点 $x$ 处修改丛给出 Hecke 对应，两个投影把层拉回再推前，得到一个从 $D(\mathrm{Bun}_G)$ 到自身的函子。函子之间要比较自然变换、要复合、要有结合约束，所以「对角化 Hecke 算子」这句话只能理解为「把一个范畴分解到谱叠上」，而不能理解为「逐项等于某个数」。这正是几何 Langlands 陈述必然是范畴等价的原因。它的极端重要性有定量证据：取 Frobenius 迹确实能回到函数，$D(\mathrm{Bun}_G)$ 的迹同构于 $A_c(\mathrm{Bun}_G(\mathbb{F}_q))$〔SCH26 定理 2.2 p.12〕，但层范畴比函数空间大得多，这个同构远不是恒真的〔SCH26 注 2.3 p.13〕。

第四件替换是测度。数域上的 $L^2$ 内积需要 Haar 测度与积分；曲线上的层范畴没有测度，取而代之的是六函子形式化：拉回、推前、张量、内 Hom、对偶、紧支撑推前。现代写法把六函子打包成一个从对应范畴出发的松对称单子函子 $D:\mathrm{Corr}(\mathrm{Sch}^{\mathrm{ft}}_k)\to \mathrm{PrL}_e$，取值在 $e$-线性可表 $(\infty,1)$-范畴里〔SCH26 §2 p.11；注 3.2 p.20–21〕。此外由于 $\mathrm{Bun}_G$ 不是 1-仿射的，$D(\mathrm{Bun}_G)$ 上的函子要按平方根 gerbe 做半密度扭转才自然，这一扭转在陈述里通常被省略，但在证明中必须一直带着〔GLC I §1；SCH26 注 3.1 p.20〕。作为对照，「积分变推前、乘法变张量积、算子变函子」这张表在 BZ26 §2.1 p.8 给得非常干脆：向量空间换成范畴、Hilbert 空间换导出范畴、函数换层。

这里有一个容易被忽略的技术点：几何 Langlands 同时使用两个域。底域 $k$ 是曲线所在的域，系数域 $e$ 是层或 D-模的系数域；de Rham 情形两者相同（都是 $\mathbb{C}$），函数域情形则是 $k=\mathbb{F}_q$ 而 $e=\overline{\mathbb{Q}}_\ell$，两个域绝不可混〔SCH26 注 2.1 p.11〕。同一个猜想因此有三种写法：de Rham 用 D-模（$k=\mathbb{C}$），Betti 用 $\mathbb{C}$-系数层（$k=\mathbb{C}$），étale 用 $\overline{\mathbb{Q}}_\ell$-进层（任意代数闭 $k$）。三种写法共享一个「公共核心」——点集与形变理论相同，相干层由有限多个摩天层搭成——但不是逐字相同的猜想〔BZ26 §5.1.1 p.22〕。§2.3 会把这张三版本对照表补全。

Galois 侧的「Fourier 变换」也随之升级。经典情形下 Fourier 变换把平移变成乘法；曲线情形下它变成 Fourier–Mukai 核：在 $\mathrm{Pic}$ 上它是 Abel–Jacobi 诱导的 Fourier–Mukai 变换，在一般 $G$ 上是「六函子意义下的积分核」〔BZ26 §2.4.1 p.13〕。这一点是理解主定理的一把钥匙：几何 Langlands 等价本身就是这种核变换的全局版本。

{{card:bzg/concept/categorical-fourier}}

{{card:glc1/concept/automorphic-category}}

### 1.4 历史小传：从 1967 到 2026

结论先行：几何 Langlands 的想法在 1990 年代就已成形，但要等到 2024 年才在特征 0、未分歧情形被证明，原因不在想法，而在基础设施：导出代数几何、六函子形式化、IndCoh 与奇异支撑、Kac–Moody 局部化，这四样齐了之后定理才可能。

（1）1967：Langlands 提出函子性猜想与「自守表示 ↔ Galois 表示」的对应（编者按：1967 年致 Weil 信这一史料底本未载，年代依通行说法），后来发展成「描述 $A(M/\Gamma)$ 及其 $T$-作用」的中心问题与谱猜想模板〔SCH26 问题 1.2 p.3；猜想 1.5 p.6〕。为什么此时可能：Harish-Chandra 的表示论、Selberg 迹公式与 Hecke 理论已经就位；但完全没有 $X_{\mathbb{F}_q}$ 这一层，几何化无从谈起。

（2）1970 年代–1980 年代：Drinfeld 研究 $\mathbb{F}_q$ 上曲线的 Langlands 纲领，1983 年的一步是直接构造 $\mathrm{Bun}_G$ 上的 $\ell$-进层，再用 Grothendieck 的层–函数字典取 Frobenius 迹得到自守函数〔SCH26 §1 p.9–10〕。这一步的意义是：层的模空间第一次被当作自守侧。为什么此时可能：étale 上同调与 Weil 猜想的证明带来了 $\ell$-进层与六函子的第一套完整工具箱；Laumon 1987 还注意到整体幂零锥与奇异支撑必须进入定义〔SCH26 §2 p.12〕。

（3）1990 年代：Beilinson–Drinfeld 提出几何 Langlands 猜想〔BZ26 §2.5 p.13〕，并引入因子化结构、Kac–Moody 局部化作为「从谱侧造自守侧」的机器〔BZ26 §3.2 p.15；SCH26 §2 p.19〕；2002 年 Laumon 的 Bourbaki 报告（n° 906）系统整理了当时的几何 Langlands〔LAU02〕。为什么此时可能：D-模与六函子的语言已经成熟，仿射 Grassmann 的几何开始被理解；但还缺导出代数几何。

（4）2000 年代：Frenkel–Gaitsgory–Vilonen 与 Gaitsgory 对 $\mathrm{GL}_n$ 构造出 Hecke 特征层，几何 Langlands 第一次有了大量具体对象〔BZ26 p.2（前言）〕；Mirković–Vilonen 证明几何 Satake 定理〔SCH26 定理 2.4 p.14〕；物理侧的 Kapustin–Witten 与 Witten 报告、以及 F09 报告把 S-对偶的解释带了进来。为什么此时可能：仿射 Grassmann 的奇点理论与 perverse 层理论成熟，「特征层」可以真正构造出来了。

（5）2010 年代：Arinkin–Gaitsgory 用 IndCoh 与奇异支撑修正了谱侧（2015），Ben-Zvi–Nadler 在 Betti 设定、AGKRRV 在 étale 设定建立谱作用〔BZ26 §5.1 p.21–22；SCH26 §2 p.17〕；Hausel–Thaddeus 与 Donagi–Pantev（DP12，Donagi–Pantev 2012）发现对偶群的 Hitchin 系统一般纤维构成互为对偶的阿贝尔簇族，Dolbeault 版本由此成形〔BZ26 §4.1 p.18–19；DP12〕。为什么此时可能：导出代数几何（Gaitsgory–Rozenblyum 的 ambidexterity）与微局部层论提供了「允许哪些奇异支撑」的判据。

（6）2024–2026：五篇论文证明特征 0 的未分歧几何 Langlands 猜想，并推出正特征与函数域版本〔SCH26 定理 2.11 p.18；定理 2.12 p.18；定理 1.7 p.8〕。五篇均于 2024 年提交（I、II 在 5 月，III–V 在 9 月；据 SCH26 参考文献表，五篇依次引作 2025b/2024/2024/2024/2026）：I 为 arXiv:2405.03599v3（构造函子），II 为 arXiv:2405.03648（Kac–Moody 局部化与基本局部等价 FLE），III 为 arXiv:2409.07051（与抛物归纳相容），IV 为 arXiv:2409.08670（ambidexterity），V 为 arXiv:2409.09856v3（重数一定理）。为什么此时可能：Whittaker 系数的保守性（Færgeman–Raskin 2025）、Kac–Moody 局部化的完整书写（2024）、$\mathrm{LocSys}_{\hat G}$ 几何的细致分析，加上导出 Satake 与 IndCoh，五件基础设施同时到位。

五篇论文的分工也值得先记住，否则读 §3 会失去坐标。GLC I 构造「自守到谱」方向的 Langlands 函子〔GLC I 定理 1.6.2〕，给出其唯一刻画〔GLC I 定理 1.6.5〕，并证明 $L_G$（de Rham 版）及其受限版本、Betti 版本及其受限版本四者等价〔GLC I 定理 3.5.6〕；GLC II 处理临界水平的 Kac–Moody 局部化与基本局部等价（FLE）；GLC III 证明与 Eisenstein 级数、抛物归纳相容；GLC IV 处理 ambidexterity（左右伴随的一致性）；GLC V 收尾，证明不可约局部系统对应的 Hecke 特征层重数为 1（重数一定理）。本节不需要这些细节，只需要记住：定理不是一次证明的，而是按「函数域 → 特征 0 → 正特征、按 Levi 归纳、最后在尖点处收口」的顺序拼起来的。

编者按：把这段历史读成「想法早就有了，只是没证」是不准确的。1990 年代的猜想陈述里，$\mathrm{IndCoh}_{\mathrm{Nilp}}$、奇异支撑、因子化这些词都还没有确定含义；真正卡住的是技术基础设施，而不是数学直觉。这也是为什么本综述花整整一节（§2.4）解释 IndCoh 与幂零支撑：它是陈述的一部分，不是证明的装饰。

{{card:glc/concept/global-langlands-functor}}

### 1.5 GL₁ 与几何类域论

结论先行：$\mathrm{GL}_1$ 是唯一一个「$\mathrm{QCoh}$ 就够、不需要 IndCoh 与幂零支撑」的玩具模型；它的对应就是几何类域论，而且是一条定理。把这条定理写成公式，可以看清几何 Langlands 三个版本之间的差别从何而来。

底数侧先算清楚。对曲线 $X$，$\mathrm{Bun}_{\mathbb{G}_m}=\mathrm{Pic}(X)$，并且 $\mathrm{Pic}(X)\cong \mathbb{Z}\times \mathrm{Jac}(X)$，其中 $\mathrm{Jac}(X)$ 是复维 $g$ 的阿贝尔簇（作为实拓扑群是 $2g$ 维环面 $(S^1)^{2g}$）〔BZ26 §2.2.1 p.9〕。严格说，作为叠 $\mathrm{Bun}_{\mathbb{G}_m}$ 还带有 $\mathbb{G}_m$ 的自同构；$\mathbb{Z}\times\mathrm{Jac}(X)$ 是其忽略自同构后的粗化/刚性化层面，BZ26 指出在 Jacobian 情形忽略这同一个 $\mathbb{C}^\times$ 是无害的〔BZ26 §2.2.2 p.9–10〕。Abel–Jacobi 映射把 $\mathrm{Jac}(X)$ 与 $\pi_1(X)$ 的交换化连起来；这就是「度」与「单值」之间的桥梁。

几何类域论（Deligne）说：每个秩一局部系统 $\sigma$，在 $\mathrm{Pic}_{X/k}$ 上存在本质上唯一的 Hecke 特征层 $\mathrm{Aut}_\sigma$，且 $\mathrm{Aut}_\sigma$ 本身是局部系统〔CL23 定理 1.1.5 p.7〕。用范畴的话说，$\mathrm{Aut}_\sigma$ 是 $D(\mathrm{Pic})$ 中的对象，满足 Hecke 特征性：对每个点 $x$，把 Hecke 对应的拉回作用在 $\mathrm{Aut}_\sigma$ 上，得到 $\sigma_x\boxtimes \mathrm{Aut}_\sigma$，其中 $\sigma_x$ 是 $\sigma$ 在点 $x$ 处的**纤维（求值）**：谱作用把表示 $V$ 送到 $\mathrm{Loc}_{\hat G}$ 上的局部常值族，其在局部系统 $E$ 处的纤维为 $(V)_E|_x$〔BZ26 §3.2 p.15–16 脚注 7；SCH26 定理 2.7 p.16〕。这个「特征性 + 相容性」正是 Hecke 特征层的定义模板〔CL23 定义 1.1.3 p.6〕，后面 $1.6$ 会把 $\sigma_x$ 换成整个 $\hat G$-局部系统。

两个等价形式值得并排记住。其一，$D(\mathrm{Pic})\cong \mathrm{QCoh}(\mathrm{LocSys}_{\mathbb{G}_m})$，这是 $\mathrm{GL}_1$ 的主定理；其二，在这个等价下，$\mathrm{Aut}_\sigma$ 对应到 $\mathrm{LocSys}_{\mathbb{G}_m}$ 上 $\sigma$ 处的摩天层（skyscraper），也就是说「特征层」在谱侧就是「取一个点」〔BZ26 §2.4 p.12〕。Abel–Jacobi 相容性是这条对应最漂亮的部分：$\mathrm{Loc}(\mathrm{Jac}(X))=\mathrm{Rep}(\mathbb{Z}^{2g})$ 与 $\mathrm{QCoh}((\mathbb{C}^\times)^{2g})$ 的等价把 $\mathrm{Jac}$ 上秩一局部系统送到 $X$ 上对应局部系统处的摩天层〔BZ26 §2.4 p.12〕。

可算片段：取 $X$ 为椭圆曲线（$g=1$）。Betti 侧，$\mathrm{LocSys}_{\mathbb{G}_m}(X)=\mathrm{Hom}(\pi_1(X),\mathbb{C}^\times)\cong (\mathbb{C}^\times)^2$，因为 $\pi_1(X)\cong \mathbb{Z}^2$；de Rham 侧，$\mathrm{LocSys}^{\mathrm{dR}}_{\mathbb{G}_m}(X)$ 是椭圆曲线上的一个 $\mathbb{C}$-丛，即 Serre 讨论过的非仿射曲面〔BZ26 §2.3 p.11〕。两侧拓扑上都是「2 维」，但一侧仿射、一侧非仿射，代数结构不同。Laumon–Rothstein 证明 $D\mathrm{Mod}(\mathrm{Jac}(X))\cong \mathrm{QCoh}(\mathrm{LocSys}^{\mathrm{dR}}_{\mathbb{G}_m}(X))$，它正是 Mukai 对偶阿贝尔簇上导出 Fourier 变换的增强版〔BZ26 §2.4.1 p.12–13〕。这个例子把「Betti 与 de Rham 的几何 Langlands 不是同一个猜想」摆在了明处，也是 §2.3 三版本对照表的动机。

把 $g=1$ 的例子再往前推一步，可以看见「特征值 = 纤维求值」是怎么落地的。$\pi_1(X)$ 的两个生成元 $a,b$ 满足 $aba^{-1}b^{-1}=1$，所以 Betti 侧的一个 $\sigma$ 由一对数 $(s,t)\in(\mathbb{C}^\times)^2$ 给出。Abel–Jacobi 把 $\pi_1(\mathrm{Jac}(X))$ 送到 $\pi_1(X)$ 的交换化，于是 $\mathrm{Aut}_\sigma$ 是 $\mathrm{Jac}(X)$ 上的秩一局部系统，其单值由 $(s,t)$ 决定；在 Fourier–Mukai 变换下，它对应到 $\mathrm{QCoh}((\mathbb{C}^\times)^2)$ 中 $(s,t)$ 处的摩天层。此时 Hecke 函子在谱侧化为一维乘法：乘以 $\sigma$ 在 $x$ 处的纤维求值。一个范畴等价的整个内容，在这个玩具例子里就是「局部系统 ↔ 摩天层，Hecke 作用 ↔ 乘法」这两行字。

为什么 $\mathrm{GL}_1$ 特殊？因为 $\hat G=\mathbb{G}_m$ 的幂零锥是零截面，$\mathrm{LocSys}_{\mathbb{G}_m}$ 是光滑的，「幂零奇异支撑」条件自动退化为「允许全部拟凝聚层」；更精确的说法是 $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\mathbb{G}_m})=\mathrm{Ind}\,\mathrm{Perf}=\mathrm{QCoh}$。对一般 $G$，$\mathrm{LocSys}_{\hat G}$ 非光滑，$\mathrm{IndCoh}_{\mathrm{Nilp}}$ 严格大于 $\mathrm{QCoh}$，这才是 §2.4 要处理的核心技术困难。

{{card:bzg/concept/picard-jacobian}}

{{card:bzg/concept/gl1-derham-glc}}

### 1.6 从 GL₁ 到一般 G：Hecke 对应与 Hecke 特征层

结论先行：从 $\mathrm{GL}_1$ 走到一般 $G$，唯一真正改变的是 Hecke 结构——从一族交换的算子变成带因子化结构的非交换范畴；「Hecke 特征层」的定义几乎逐字照抄，但谱参数从「一个数」升级为「一个 $\hat G$-局部系统」，被分解的对象从「函数空间」升级为「整个层范畴」。

先把 Hecke 对应写下来。固定点 $x\in X$，Hecke 叠 $\mathrm{Hck}_{G,x}$ 参数化三元组 $(E,E',\beta)$，其中 $E,E'$ 是 $X$ 上的 $G$-丛，$\beta$ 是它们在 $X\setminus\{x\}$ 上的同构；两个投影 $p_1,p_2:\mathrm{Hck}_{G,x}\to \mathrm{Bun}_G$ 分别取 $E'$ 与 $E$。对一个表示 $V$ 的 $\hat G$，几何 Satake 给它一个仿射 Grassmann 上的 perverse 层，卷积再推前就得到 Hecke 函子 $\mathrm{Hck}_x^V:D(\mathrm{Bun}_G)\to D(\mathrm{Bun}_G)$〔BZ26 §3.1 p.14–15；SCH26 定理 2.4 p.14〕。

Hecke 特征层的定义可以操作地写成：$D(\mathrm{Bun}_G)$ 中的对象 $F$ 称为以 $\hat G$-局部系统 $\sigma$ 为特征值的 Hecke 特征层，如果对每个 $x\in X$ 与每个 $V\in\mathrm{Rep}(\hat G)$ 都有 $\mathrm{Hck}_x^V(F)\cong F\boxtimes V_{\sigma_x}$，并且这些同构在 $x$ 变动时满足相容性（与 Hecke 函子的复合、与因子化结构相容）〔CL23 定义 1.1.3 p.6〕。相容性不是自动的：只逐点要求同构，得到的是「逐点特征层」，它未必来自一个整体的 $\sigma$；相容性条件正是把逐点数据粘成整体局部系统的胶水，也是几何 Langlands 与「逐点版本」的分界线。

把相容性写具体一点：对有限点集 $\{x_1,\dots,x_n\}$，把 $n$ 个 Hecke 对应做纤维积，得到参数化「在这些点同时修改」的 Hecke 叠；Hecke 函子的复合对应这个叠上的卷积。特征层的相容性要求：$F$ 上那些逐点同构在叠的层面拼成一个整体同构，并且与 $n$ 个点的所有顺序、以及点碰撞时的退化相容。这正是 Beilinson–Drinfeld 因子化结构在层范畴上的影子〔BZ26 §3.2 p.15〕。在证明里这一条压力最大，因为它要求 Hecke 函子的复合在谱侧被「同一组」局部系统的张量积表示，而这一点最终由几何 Satake 与谱作用定理保证〔SCH26 定理 2.7 p.16〕。

两个升级因此同时发生。第一，谱参数从数变成局部系统：在数域上 Hecke 特征值是复数，在几何上特征值是 $\hat G$-局部系统这一整个对象，它的「特征值」只有在每个点 $x$ 处才化成一个数（或一个表示）。第二，被分解的对象从函数空间变成层范畴：函数空间只需说明「哪些特征值出现、重数多少」，层范畴还要求说明「每个特征值处的对象是什么、它们如何随 $\sigma$ 变化」，这正是范畴等价多出来的信息。

自然的猜想是逐点版本：每个几何不可约 $\hat G$-局部系统都应当存在本质上唯一的 Hecke 特征层〔CL23 猜想 1.2.3 p.8〕。这个猜想漂亮、直观，但它不是几何 Langlands 主定理；主定理断言的是整个范畴的等价，而逐点存在性只是它的一小部分。二者的差别是 §2.6 第九条辨析的主题。

交换性从哪里来？这是整套机器最反直觉的一步。仿射 Grassmann 满足 $\mathrm{Gr}_G\simeq \Omega^2 BG$，因此它带 $E_2$（双环）结构：在同一点连续修改两次，可以换成在邻近点 $x,y$ 各修改一次再让 $y$ 绕 $x$ 走一圈，于是 $T_1\circ T_2$ 可以形变到 $T_2\circ T_1$〔BZ26 §3.2 p.15〕。这就是 Beilinson–Drinfeld 因子化结构的几何来源，也是球 Hecke 范畴 $\mathrm{Sph}_G$ 成为对称单子范畴的原因。再叠加几何 Satake $\mathrm{Sph}_G\cong \mathrm{Rep}(\hat G)$〔SCH26 定理 2.4 p.14〕，就得到「$\mathrm{LocSys}_{\hat G}$ 是 Hecke 算子族的谱空间」这个结论〔SCH26 定理 2.7 p.16〕，而对偶群 $\hat G$ 也在这一步被「重新发明」：它是球 Hecke 范畴的 Tannaka 对偶，而不是外部输入〔BZ26 §3.4 p.16〕。

一般 $G$ 的困难不在定义，而在证明：要证明的是范畴等价，需要先造出「自守到谱」的函子、再证明它与 Hecke 作用、Eisenstein 级数、常数项、对偶全部相容，最后在尖点处收口。这是 §3 的内容；本节只需记住接口：Hecke 特征层是「点」，范畴等价是「面」，几何 Langlands 要证的是「面」。

{{card:bzg/concept/hecke-operators}}

{{card:glc/concept/hecke-eigensheaf-general}}

{{card:bzg/concept/geometric-satake}}

### 1.7 小结与易错点

三句话总结本节。第一，罗塞塔石碑是同一张密码表的三种语言，几何 Langlands 是第三栏；三栏之间只有类比，没有函子，能证明的是逐栏的具体定理。第二，几何化同时做四件替换：域→曲线、Galois 表示→局部系统、自守函数→层范畴、测度→六函子与半密度；只做其中一件会得到似是而非的「复化版本」。第三，替换之后 Hecke 算子变成函子，对应必须范畴化，而 $\hat G$ 恰好是 Hecke 范畴的谱，于是现代陈述长成了 $\mathrm{LocSys}_{\hat G}$ 上的层范畴等价。

如果只记三件事：其一，三栏是同一张密码表的三种语言，逐栏证明、不可互推；其二，几何化是四件替换一起做，其中「函数 → 层」是核心；其三，Hecke 特征层是「点」，主定理是「面」，几何 Langlands 的强度在于后者。若要把本节压缩成一张检查表：看到任何一个「几何 Langlands 陈述」，先问它用的是哪个底域、哪种层论、谱侧用 $\mathrm{QCoh}$ 还是 $\mathrm{IndCoh}_{\mathrm{Nilp}}$、归一化把哪个对象送到哪个对象——四个问题答完，陈述就还原了。

```mermaid
flowchart TB
    A["Weil 石碑三栏\n数域 / F_q 曲线 / 代数闭域曲线"] --> B1["替换一：底座\n域 → k 上光滑射影曲线 X"]
    A --> B2["替换二：Galois 侧\nGalois 表示 → π₁(X) → Ĝ 局部系统"]
    A --> B3["替换三：自守侧\n函数 / 表示 → 层范畴 D(Bun_G)"]
    A --> B4["替换四：测度\n积分 → 六函子 + 半密度扭转"]
    B1 --> C["算子升级：Hecke 算子 → Hecke 函子"]
    B2 --> C
    B3 --> C
    B4 --> C
    C --> D["现代陈述（§2）\nD(Bun_G) ≃ IndCoh_Nilp(LocSys_Ĝ)"]
```

下一节把这张路线图上的两个演员正式介绍出来：自守侧的 $\mathrm{Bun}_G$ 与 $D(\mathrm{Bun}_G)$，谱侧的 $\mathrm{LocSys}_{\hat G}$ 与 $\mathrm{IndCoh}_{\mathrm{Nilp}}$，并把它们之间的谱定理写成定理。

> **易错点 / 常见误解**
>
> 1. **石碑是类比，不是定理。** 三栏之间不存在一个把第一栏翻译成第三栏的函子；每一栏的对应都要单独陈述、单独证明，第三栏的定理不能自动给出第二栏的定理。〔SCH26 §1 p.1〕
> 2. **几何 Langlands 不是数论 Langlands 的复化。** 它换掉的不只是底域，还有对象类型（表示→层）、算子类型（算子→函子）与整套分析工具（测度→六函子）；数域情形甚至没有 $X_{\mathbb{F}_q}$ 这一步，第一栏到第三栏的直译在第一步就失效。〔SCH26 注 1.9 p.10〕
> 3. **函数域那一栏早已是定理，不是「未来工作」。** 对 $\mathrm{GL}_n$，第二栏由 Drinfeld 与 Lafforgue 完成；第三栏的 2024 定理还能反过来回答第二栏的问题，这才是它值得投入上千页证明的原因。〔SCH26 定理 1.7 p.8〕
> 4. **$\mathrm{GL}_1$ 不需要 IndCoh 或幂零奇异支撑。** $\mathrm{LocSys}_{\mathbb{G}_m}$ 光滑，$\mathrm{IndCoh}_{\mathrm{Nilp}}=\mathrm{QCoh}$；把 $\mathrm{GL}_1$ 讲成需要幂零支撑会掩盖一般 $G$ 的真正困难，也会让人误以为主定理的技术复杂度是人为的。〔SCH26 注 6.1 p.34–35〕
> 5. **「几何」不只是把 $\mathbb{F}_q$ 换成 $\mathbb{C}$。** 若只换底域而不把函数换成层、不把求和换成推前拉回，得到的只是函数域情形的复化，不是几何 Langlands；判断一个陈述是不是几何 Langlands，要看它是否在层范畴上做范畴等价。〔BZ26 §2.1 p.8〕
> 6. **Hecke 特征层不是 Hecke 特征向量。** 前者是层范畴中的一个对象，后者是一个数（或一个表示的特征）；把两者混为一谈会把范畴等价误读成「逐点对应」，从而低估主定理的强度。〔CL23 定义 1.1.3 p.6〕
> 7. **自守层不是自守表示。** $D(\mathrm{Bun}_G)$ 比 $A(\mathrm{Bun}_G(\mathbb{F}_q))$ 大得多，取 Frobenius 迹只是其中一条退回函数的路；主定理不是「每个自守表示对应一个局部系统」。〔SCH26 注 2.3 p.13〕
> 8. **de Rham、Betti、étale 三个版本不是同一个猜想的三种记法。** 它们在特征 0 时被证明等价，但等价本身需要 Riemann–Hilbert 与「公共核心」的论证；逐字搬用会出错，例如 $g=1$、$G=\mathbb{G}_m$ 时 Betti 侧是 $(\mathbb{C}^\times)^2$ 而 de Rham 侧是椭圆曲线上的 $\mathbb{C}$-丛，两者不同构。引用主定理时必须说清用的是哪个版本。〔BZ26 §2.3 p.11；SCH26 定理 2.11 p.18〕

## §2 现代陈述：谱定理、两个模空间与幂零支撑

**本节回答**：几何 Langlands 主定理的精确陈述是什么？它为什么必须是一个范畴等价，而不能是「每个自守表示对应一个局部系统」这样的函数等式？陈述里出现的两座模空间——自守侧的 $\mathrm{Bun}_G$ 与谱侧的 $\mathrm{LocSys}_{\hat G}$——各有什么几何性质？为什么谱侧用的不是拟凝聚层，而是带幂零奇异支撑的 IndCoh？三个层论版本、五个陈述版本之间如何对照？本节按「陈述的形状 → 自守侧 → 谱侧 → 为什么需要 IndCoh$_{\mathrm{Nilp}}$ → 主定理与归一化 → 十二处辨析 → 最小例子 → 小结」的顺序展开，读完应当能独立写出主定理并指出每一处技术条件的作用。

### 2.1 陈述的形状：谱定理，不是函数等式

结论先行：几何 Langlands 主定理是一个 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性的 $(\infty,1)$-范畴等价 $D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，并且这个等价把结构层送到 Whittaker 层。它不是「自守表示与局部系统一一对应」的函数等式，而是一条谱定理：把自守侧的整个层范畴线性化到谱叠上。

先看数域版本的形状。Langlands 的谱猜想说 $A(M/\Gamma)\cong \Gamma(\mathrm{LocSys}_{\hat G},\omega)$，左边是带 $T$-作用的向量空间，右边是谱叠上的整体截面〔SCH26 猜想 1.5 p.6〕。这是一个向量空间同构：它回答「哪些特征值出现、重数多少」，但不回答「每个特征值处的对象是什么」。几何版本要做两件事：第一，把「向量空间」换成「层范畴」；第二，把「整体截面」换成「沿谱叠的分解」，即把每个自守层写成谱叠上各点纤维的「直积分」。于是陈述从「同构」变成「范畴等价」，从「函数」变成「算子/函子」。

这一步在记号上还要再跨一档：数域情形的 $A(M/\Gamma)$ 是「带 $T$-作用的向量空间」，几何情形的左边是「带 Hecke 作用的层范畴」。$T$ 是交换代数，它的模有特征值；Hecke 是单子范畴/函子，它的「模」只能被描述成谱叠上的拟凝聚层。BZ26 把这一步概括为「用范畴代替 Hilbert 空间、用同调代数代替线性代数」〔BZ26 §2.1 p.8〕。不理解这句话，就会把主定理误读成「一个很大的向量空间被分解」。

为什么必须范畴化？因为第二栏的 Hecke 算子在第三栏变成函子：点 $x$ 处修改丛给出 Hecke 对应，两个投影的拉回–推前复合得到 $\mathrm{Hck}_x^V:D(\mathrm{Bun}_G)\to D(\mathrm{Bun}_G)$。函子没有「特征值」，只有「在谱侧变成张量积」这种结构；要比较两个函子，需要自然变换；要比较所有 Hecke 函子的复合，需要单子范畴。这就是为什么主定理只能写成范畴等价：它是「所有 Hecke 函子同时被对角化」的精确含义。

把「对角化」写成定理的是谱作用（spectral action）。几何 Satake 定理把每个点的球 Hecke 范畴等同于对偶群的表示范畴 $\mathrm{Rep}(\hat G)\simeq \mathrm{Perv}_{Gr_G}$〔SCH26 定理 2.4 p.14〕；沿曲线把这些表示范畴因子化地组织起来，就得到 $\mathrm{LocSys}_{\hat G}$ 上的拟凝聚层，而它在 $D(\mathrm{Bun}_G)$ 上的作用经过 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$ 分解〔SCH26 定理 2.7 p.16；BZ26 §3.5 p.17〕。主定理中的「线性」正是与这个作用相容：$L_G$ 不仅给出范畴等价，还要求对每个 $\mathcal{F}\in D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$ 有 $L_G(\mathcal{F}\star A)\cong \mathcal{F}\otimes L_G(A)$。这条相容性把函子钉死到相差一个可逆的 $D_{\mathrm{qc}}$-线性自同构，因此几何陈述比数域情形的向量空间同构刚性得多〔SCH26 注 9.4 p.42〕。

三件套的对照可以排成一张表，把「谱定理—Fourier 变换—非阿贝尔对偶」放在同一行里读〔BZ26 §1.1–1.2 p.3–4；§2.1 p.8〕：

| | 有限维/算子谱定理 | Fourier 变换 | 几何 Langlands |
|---|---|---|---|
| 被分解的对象 | 向量空间 + 自伴算子 | $L^2(\mathbb{R})$ 上的平移 | $D(\mathrm{Bun}_G)$ 上的 Hecke 作用 |
| 分解方式 | 投影值测度、直积分 | 积分核 | 谱作用（$\mathrm{QCoh}(\mathrm{LocSys}_{\hat G})$ 作用） |
| 谱空间 | $\mathbb{R}$（特征值） | $\mathbb{R}$（频率） | $\mathrm{LocSys}_{\hat G}$（局部系统叠） |
| 谱侧对象 | 可测 Hilbert 场 | 函数 | $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ |
| 归一化 | 谱测度 | 白光 $\delta_0$ | Whittaker 层 $\leftrightarrow$ 结构层 |

表里最容易被跳过的是最后一行。谱定理要成为「定理」而不只是「等价」，必须指定哪个对象对应哪个对象；在 Fourier 变换里这个选择是白光（$\delta_0$ 的变换是常函数 $1$），在几何 Langlands 里是 Whittaker 层对应结构层〔SCH26 猜想 2.10 p.17–18；BZ26 §5.4 p.23–24〕。没有归一化，等价可以差一个整体自同构，陈述就不完整。

这里还有一个措辞要点：主定理的正式表述不是「存在范畴等价」，而是「存在 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性的 $(\infty,1)$-范畴等价」〔SCH26 猜想 2.10 p.17–18〕。$D_{\mathrm{qc}}$-线性把两侧的作用范畴固定在等价里：自守侧的 Hecke 作用与谱侧的张量积作用必须一一对应；$(\infty,1)$ 则提醒所有构造只到相干同伦为止。这两个修饰词不是技术装饰，去掉之后陈述会弱到无法用于计算。

最后交代几个函子的名字，避免读文献时混淆：$L_G$ 是 Langlands 函子（自守 → 谱），de Rham 情形其定义域是完整的 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$、靶是 $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$〔GLC I §0.1.2–0.1.4〕。粗 Langlands 函子 $L_G^{\mathrm{coarse}}$ **不是**「$L_G$ 的右伴随」：它一方面由 $\Psi_{\mathrm{Nilp},\{0\}}\circ L_G\simeq L_G^{\mathrm{coarse}}$ 给出（$\Psi$ 是忘记幂零支撑的粗化函子），另一方面是谱作用温度化函子 $L^L_{G,\mathrm{temp}}:\mathrm{QCoh}(\mathrm{LocSys}_{\hat G})\to D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)_{\mathrm{temp}}$ 的右伴随〔GLC I §1.4.5〕。$L_G$ 自己的右伴随是另一个函子 $L_G^R$，在 ambidexterity（GLC IV）里出现；$\mathrm{CT}$ 与 $\mathrm{Eis}$ 是常数项与 Eisenstein 函子，它们构成第二组伴随 $\mathrm{Eis}\dashv\mathrm{CT}$。主定理的「与 Eisenstein/常数项相容」指的就是这两组伴随在等价下互相对应；写证明地图时把这几组箭头摆清楚，比记住三十个定理编号有用得多〔SCH26 定义 9.2 p.42；定理 10.1 p.47〕。

最后要区分「点」与「面」。点层是 Hecke 特征层：对某个 $\hat G$-局部系统 $\sigma$，$F$ 满足 $\mathrm{Hck}_x^V(F)\cong F\boxtimes V_{\sigma_x}$，这是 §1.6 定义的对象。一般层不是特征层，它可以写成特征层的「直积分」；主定理的强度正在于它同时覆盖点层与一般层：谱侧的 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 里既有对应点层的摩天层，也有对应一般层的「分布」。BZ26 用一句话概括这种关系：$\mathrm{Bun}_G$ 上的层是「$G$ 的表示的 $\mathbb{C}$-类比」——把曲线换成一个点时，$\mathrm{Bun}_G$ 变成带 $G$ 作用的点，层就退化成 $G$ 的线性表示〔BZ26 §2.5 p.14〕。

{{card:glc/concept/categorical-langlands-conjecture}}

### 2.2 自守侧：Bun_G 与 D(Bun_G)

结论先行：自守侧是 $X$ 上 $G$-丛的模叠 $\mathrm{Bun}_G$ 及其层范畴 $D(\mathrm{Bun}_G)$。$\mathrm{Bun}_G$ 是光滑 Artin 叠但不拟紧、按度数有无穷多分支；$D(\mathrm{Bun}_G)$ 是它上面的 D-模（或 Betti/étale 层）导出范畴，按平方根 gerbe 做半密度扭转；它自对偶、紧生成，取 Frobenius 迹可以退回函数空间。

定义要写全。设 $X$ 是 $k$ 上光滑射影连通曲线，$G$ 是 $k$ 上约化群。$\mathrm{Bun}_G$ 是 $S$-点取值为 $X\times_k S$ 上 $G$-丛的群胚的叠；它是光滑 Artin 叠，局部维数为 $(g-1)\dim G$〔SCH26 §2 p.12〕。把六函子形式化从概形沿下降延拓到 Artin 叠，就得到 $(\infty,1)$-范畴 $D(\mathrm{Bun}_G)$；这里的 $D$ 可以是 de Rham（D-模）、Betti（$\mathbb{C}$-系数层）或 étale（$\overline{\mathbb{Q}}_\ell$-进层），三种取法对应 §2.3 的三个版本。

自守侧最重要的额外结构是 Hecke 对应，它是「在一点上修改丛」的几何化。固定 $x\in X$，Hecke 叠 $\mathrm{Hck}_{G,x}$ 的 $S$-点由三元组 $(E,E',\alpha)$ 组成，其中 $E,E'$ 是 $X\times S$ 上的 $G$-丛、$\alpha$ 是它们在挖去 $\{x\}\times S$ 之后的同构；两个投影 $p,h:\mathrm{Hck}_{G,x}\to \mathrm{Bun}_G$ 分别取 $E$ 与 $E'$，Hecke 函子的作用为 $H_x^V(F):=h_!(p^*F\otimes V)$（球 Hecke 情形用 $Gr_G$ 上的核）。§1.6 的 Hecke 特征层就是满足 $H_x^V(F)\cong V\otimes F$ 的对象。Hecke 叠不是有限型，这正是 Hecke 函子不保持紧对象的几何原因，也解释了为什么紧性论证必须绕道谱投影子与 Ind-完备化〔BZ26 §3.1 p.14–15；CL23 定义 1.1.3 p.6〕。

$\mathrm{Bun}_G$ 的几何性质决定了陈述的技术形态，值得逐条记住。（a）它不拟紧：按 $\deg$ 有无穷多分支，且存在逐次线丛扩张构成的「尾巴」，类似模曲线的尖点〔BZ26 §2.2.2 p.9–10〕。（b）它不是簇而是叠：每个点带自同构群（自同构群是 $G$ 的中心化子），这使层范畴必须用导出/叠的语言。

![BZ26 Figure 2：Bun_G 的尖点与分层](../assets/bz26-fig2-bung-cusps.jpg)

*图 2-1（BZ26 Figure 2）：**绘者官方图说**——$\mathrm{Bun}_G$ 的分层：Codim 0 是主分层，Codim 1 出现 Levi 尾巴，Codim 2 继续退化，每一层的边界由上一层构成。它强调 $\mathrm{Bun}_G$ 的「泪滴」整体形状与非拟紧性：最外层并不封闭，尖点方向可以无限逃逸，这正是 (a) 中「尾巴」的视觉对应。示意画，不是精确的几何定理。图源：Ben-Zvi, arXiv:2605.23167v1, Figure 2；绘者 Elliot Kienzle 的官方图说见 <https://chessapig.github.io/art/langlands#slide=3bun-g>；版权归原作者与绘者，按引用与教学用途使用，权利人通知即撤。*

为什么不能只用普通范畴？因为 Hecke 函子只有在同调意义下才有正确的复合与交换性：$\mathrm{Hck}$ 上的卷积只是「相干同伦意义下的」乘法，取同伦不变量之后才得到严格结合的结构。这正是导出范畴与 $(\infty,1)$-范畴进入陈述的原因；六函子形式化必须整体搬运，不是偏好，而是使「修改丛」的复合能够结合。（c）它有按 Levi 子群的分层，最不紧的部分纤维化到 $\mathrm{Bun}_T$，这些分层正是 Eisenstein 级数的几何来源，也是 §3 按 Levi 归纳的对象。

关于亏格的提醒：定理 2.11 与 2.12 的**陈述本身不限亏格**；证明的关键步骤有额外假设——§4 的局部系统几何排除 $\mathbb{P}^1$ 并要求 $g\ge 1$，§9 的 Whittaker 显式化要求 $g\ge2$，§12 的尖点收口至少要求 $g\ge2$ 且排除 $g=2$、$G=A_1$ 的情形〔据 SCH26 §4 p.23、§9 p.41–42、§12 p.52 转述〕。引用定理时若底曲线亏格不满足，应说明是特例或退化情形。（d）它虽然不紧，但光滑：光滑性保证 $D(\mathrm{Bun}_G)$ 自对偶，且与六函子形式化中 $(^!, ^*)$ 的选取无关〔SCH26 注 3.1 p.20〕——这一点与谱侧形成鲜明对比，谱侧的 $\mathrm{LocSys}_{\hat G}$ 并不光滑。

自对偶性值得单独说：$\mathrm{Bun}_G$ 光滑使 Verdier 对偶把 $!$-函子与 $*$-函子互换，于是 $D(\mathrm{Bun}_G)$ 在其对偶范畴中实现为自身；主定理因此在 de Rham、Betti、étale 三个设定中保持同一形状——自守侧的范畴不依赖于形式化的技术选择〔SCH26 注 3.1 p.20〕。

顺便说明 $\mathrm{Bun}_G$ 为什么光滑：曲线上一阶形变由 $H^1(X,\mathrm{ad}\,P)$ 给出，阻碍类落在 $H^2(X,\mathrm{ad}\,P)$；而 $X$ 的几何维数是 $1$、上同调维数也是 $1$，故 $H^2=0$，每个点都光滑（这是几何 Langlands 只能活在曲线上的技术根源之一：底空间必须一维，$H^{2}$ 才自动为零。）。这也是为什么 §1 的三栏里第二栏是函数域、第三栏是代数闭域上的曲线——两者都保证了光滑性。

$D(\mathrm{Bun}_G)$ 的结构也要交代。它紧生成；紧对象由各分层上的紧对象拼出，但不等于「所有相干层」，讨论紧性必须在 $\mathrm{Ind}$-完备化的框架里做。Hecke 函子由 Hecke 叠上的核给出，而这个核在 $\mathrm{Bun}_G\times \mathrm{Bun}_G$ 上并不紧，所以 Hecke 函子并不保持紧对象；这正是需要 Beilinson 谱投影子 $P:D(\mathrm{Bun}_G)\to D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$ 的原因之一：$P$ 保持紧对象，但本身不是伴随函子〔SCH26 注 7.1 p.36–37〕。另外，$D(\mathrm{Bun}_G)$ 的自然对象不是普通 D-模，而是按平方根 gerbe 扭曲的 D-模 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$；这个半密度扭转在陈述中通常省略，但它决定了两侧的中心特征如何匹配〔GLC I 定理 1.6.2；SCH26 注 3.1 p.20〕。

具体地说，取 $\Theta$ 为 $X$ 上的 theta 特征，满足 $\Theta^{\otimes 2}\cong \Omega^1_X$；自守侧真正的范畴是按 $\Theta$ 的平方根 gerbe 扭曲的 D-模 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$，而记号 $D(\mathrm{Bun}_G)$ 是它的简写〔GLC I 定理 1.6.2〕。写陈述与归一化时都必须还原这个扭转，否则中心特征会差一个平方根，Whittaker 归一化也会错位。

两个基本例子。$G=\mathrm{GL}_n$ 时 $\mathrm{Bun}_{G}$ 按度数分解为 $\mathbb{Z}$ 个连通分支，每个分支局部有限型但**不**拟紧（存在由逐次扩张形成的无穷「尾巴」，Harder–Narasimhan 分层让丛逃向无穷）〔BZ26 §2.2.2 p.9–10〕；$G=\mathbb{G}_m$ 时 $\mathrm{Bun}_{\mathbb{G}_m}=\mathrm{Pic}(X)\cong \mathbb{Z}\times \mathrm{Jac}(X)$，是最简单也是唯一可以完整算出的情形（§2.7）。为什么必须用完整的 $\mathrm{Bun}_G$ 而不能只取半稳定部分？因为半稳定商是奇异的，而且不被 Hecke 算子保持；完整的 $\mathrm{Bun}_G$ 虽然不紧，但光滑、有分层，恰好让层论可以工作〔BZ26 §2.2.2 p.9–10〕。

「$D(\mathrm{Bun}_G)$ 是自守函数空间的范畴化」这句话有定理支撑：在 étale 设定下，取 Frobenius 迹的自然映射 $\mathrm{tr}(\mathrm{Fr}|D(\mathrm{Bun}_G))\to A_c(\mathrm{Bun}_G(\mathbb{F}_q))$ 是同构，而且定义 $D(\mathrm{Bun}_G)$ 的关键一步正是「只取幂零奇异支撑的层」〔SCH26 定理 2.2 p.12〕。但不要把这句话读反：层范畴比函数空间大得多，取迹只是其中一条退回函数的路，绝大多数层没有经典函数对应〔SCH26 注 2.3 p.13〕。

{{card:glc1/concept/automorphic-category}}

### 2.3 谱侧：LocSys_Ĝ 的三个版本

结论先行：谱侧是 $\hat G$-局部系统的模叠，它有三种互不相同但（特征 0 时）等价的化身：Betti 的 $\mathrm{Map}(X_{\mathrm{top}},B\hat G)$、de Rham 的平坦 $\hat G$-丛、étale 的 $\overline{\mathbb{Q}}_\ell$-局部系统。三种化身都是导出叠、都不光滑（底叠局部完全交），因此谱侧不能用 $\mathrm{QCoh}$，必须用 $\mathrm{IndCoh}$ 加奇异支撑——这是 §2.4 的全部动机。

Betti 版本最直观。$\mathrm{LocSys}^{\mathrm{Betti}}_{\hat G}(X):=\mathrm{Map}(X_{\mathrm{top}},B\hat G)$，即从 $X$ 的拓扑基本群到 $\hat G$ 的表示，模去共轭；刚性化之后它分类同态 $\pi_1(X)\to \hat G$。亏格 $g$ 时它是「$2g$ 个元素 $A_i,B_i$ 满足 $\prod[A_i,B_i]=1$，再模 $\hat G$-共轭」的叠；$G=\mathrm{GL}_1$ 时它就是 $(\mathbb{C}^\times)^{2g}$；亏格 $1$、$G=\mathrm{GL}_n$ 时它是「交换矩阵组」的模叠〔BZ26 §2.3 p.11〕。注意它是叠而不是概形：共轭作用有稳定化子，必须保留这些自同构。

「刚性化」指的是固定一个基点、取真正的同态，而不是「同态模共轭」；不刚性化时每个表示带有共轭自同构群，这正是叠的稳定化子，也是不能把 $\mathrm{LocSys}$ 当成概形的原因。Betti 版本的好处是只依赖拓扑，因此可以在任意系数环上定义，并直接对接 $\pi_1$ 的表示论。

de Rham 版本是代数几何版本：$\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}(X)$ 分类带平坦联络的 $\hat G$-丛。它有一个很有用的结构：它是 $\mathrm{Bun}_{\hat G}$ 的某个拟紧开子集上的仿射丛（具体说是扭化余切丛），因此在 de Rham 设定里可以做代数几何，而不只是拓扑〔BZ26 §2.3 p.11〕。

更精确地说，它是 $\mathrm{Bun}_{\hat G}$ 的拟紧开子集（半稳定部分）上的仿射丛，纤维是一阶形变空间 $\mathrm{Hom}(\cdot,\hat{\mathfrak g})$；这个描述让 Hitchin 纤维化可以在谱侧退化，也是整体幂零锥在谱侧出现的地方〔BZ26 §4.1 p.18–19〕。Riemann–Hilbert 对应把 de Rham 版本的复点与 Betti 版本的点联系起来，但它只识别复点、不识别代数结构：$g=1$、$G=\mathbb{G}_m$ 时 Betti 侧是 $(\mathbb{C}^\times)^2$，de Rham 侧是椭圆曲线上的 $\mathbb{C}$-丛（Serre 的非仿射曲面），两者不能混为一谈〔BZ26 §2.3 p.11；SCH26 注 6.1 p.34–35〕。

étale 版本并不专属正特征：它在特征 0 也是定理 2.11 的一部分，正特征则由定理 2.12 覆盖〔SCH26 定理 2.11 p.18；定理 2.12 p.18〕。它是 $\overline{\mathbb{Q}}_\ell$-进局部系统的叠，底域 $k$ 可以是任意代数闭域，系数域 $e=\overline{\mathbb{Q}}_\ell$ 与 $k$ 不同〔SCH26 注 2.1 p.11〕。在正特征情形，证明只能得到一个开闭子叠 $\mathrm{LocSys}'_{\hat G}\subset \mathrm{LocSys}_{\hat G}$，其补集的出现不是因为猜想本身有问题，而是因为混合特征下 étale 层的奇异支撑理论尚不完整〔SCH26 定理 2.12 p.18；§2 p.18〕。另有一个技术修正「受限变差」（restricted variation），是 étale 情形为处理奇异支撑而定制的局部系统叠（AGKRRV 2020b）；它与正特征的 $\mathrm{LocSys}'$ 不是一回事，见 {{card:glc/concept/restricted-spectral-stack}}。

三版本的关系可以精确表述：在 $\mathbb{C}$ 上，Betti 与 de Rham 共享「有限秩局部系统」这个核心，Riemann–Hilbert 在核心上给出等价；étale 版本的点与形变理论在形式邻域意义下与它们一致（阿贝尔群情形完全相等），但整体上略大〔BZ26 §5.1.1 p.22〕。三设定在特征 0 的等价由谁给出，两处文献的归属不同：SCH26 §2 p.18 把它归给 GR 2025b（用 Riemann–Hilbert）；BZ26 §5.1.1 p.22 则把 Betti 与 de Rham 的等价归给 AGKRRV 2020（经共同 étale 核）。本页并列不裁断；在 GLC I 内部，这一步写成 $L_G$ 及其受限版本、Betti 及其受限版本四者等价〔GLC I 定理 3.5.6〕。AGKRRV 2020b 的其余贡献是 étale 设定下的谱作用与幂零奇异支撑。

关键的技术转折在这里：三个版本的谱叠都不光滑。

顺便解释「谱侧」这个名字：它来自谱定理。$\mathrm{LocSys}_{\hat G}$ 的参数空间类比「特征值的集合」，而 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$ 的拟凝聚层类比「谱测度」；「谱」不是某个算子的谱，而是整个参数化的对偶空间。BZ26 把 A 侧称为「问题」、B 侧称为「答案」，正是这个意思：自守侧提出 Hecke 特征值的问题，谱侧给出参数化的答案〔BZ26 §1.4.3 p.7–8〕。Betti 版本里 $\prod[A_i,B_i]=1$ 是二次方程，解空间在单位附近局部是完全交；de Rham 版本同样有奇点；étale 版本有更严重的正特征问题〔SCH26 §4 p.23–25〕。一个非光滑叠上的拟凝聚层范畴 $\mathrm{QCoh}$ 无法容纳「整体截面/分布」这类对象，主定理的右端必须换成 $\mathrm{IndCoh}_{\mathrm{Nilp}}$。

谱叠的奇点具体长什么样？以 Betti 版本为例，$\mathrm{LocSys}^{\mathrm{Betti}}_{\hat G}(X)$ 在平凡局部系统附近的切复形是 $H^0(X,\hat{\mathfrak g})\to H^1(X,\hat{\mathfrak g})$（共轭作用与基本关系 $\prod[A_i,B_i]=1$ 的微分），$g\ge 2$ 时它不是准同构，故叠非光滑、只是局部完全交〔SCH26 §4 p.23–25〕。奇点只出现在「带非平凡自同构的局部系统」附近，一般点仍然光滑；这解释了为什么 $\mathrm{IndCoh}$ 与 $\mathrm{QCoh}$ 只在那些层上有差别。这正是下一小节的内容。

对初学者还有一条实用建议：先用 Betti 版本建立直觉。Betti 侧不需要 D-模、不需要 Kac–Moody 局部化，谱作用由 Nadler–Yun 从拓扑构造；de Rham 版本多出来的全部困难（正则奇点、半密度、Kac–Moody）在 Betti 侧都可以先绕开。等 Betti 版本的陈述熟悉之后，再把每个符号换成 de Rham 的对应物，理解成本会低很多〔SCH26 §2 p.17；BZ26 §5.1 p.21〕。

下表把三版本与五个陈述版本先对齐，细节在 §2.5 展开：

| 版本 | 底域 $k$ | 系数/层论 | 谱侧 | 对应定理 |
|---|---|---|---|---|
| de Rham | 特征 0（$\mathbb{C}$） | D-模 | $\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}$ | 定理 2.11 p.18 |
| Betti | 特征 0（$\mathbb{C}$） | $\mathbb{C}$-系数层 | $\mathrm{LocSys}^{\mathrm{Betti}}_{\hat G}$ | 定理 2.11 p.18 |
| étale | 特征 0（定理 2.11）；正特征另有定理 2.12 | $\overline{\mathbb{Q}}_\ell$-进层 | $\mathrm{LocSys}^{\mathrm{ét}}_{\hat G}$（特征 0 用定理 2.11；受限变差修正见 AGKRRV 2020b） | 定理 2.11 p.18 |
| 正特征 | $\mathrm{char}\,k=p\gg 0$ | étale | $\mathrm{LocSys}'_{\hat G}$ | 定理 2.12 p.18 |
| 函数域 | $k=\mathbb{F}_q$ | 函数空间 | $\mathrm{LocSys}'_{\hat G}$ | 定理 1.7 p.8 |

{{card:glc/concept/betti-spectral-stack}}

{{card:glc/concept/derham-betti-elliptic-mismatch}}

### 2.4 为什么是 IndCoh_Nilp：三个范畴与整体幂零锥

结论先行：谱侧的正确范畴不是 $\mathrm{QCoh}(\mathrm{LocSys}_{\hat G})$，而是带幂零奇异支撑的 $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$。原因有三层：$\mathrm{LocSys}_{\hat G}$ 非光滑使 $\mathrm{IndCoh}$ 严格大于 $\mathrm{QCoh}$；自守侧的紧支撑缺失要求谱侧允许「分布」；Eisenstein 相容性要求这个范畴由所有 Levi 的谱 Eis 像生成。三层叠加，$\mathrm{IndCoh}_{\mathrm{Nilp}}$ 是唯一正确答案。

先分清三个范畴。$\mathrm{QCoh}(Y)$ 是拟凝聚层；$\mathrm{IndCoh}(Y)$ 是相干层的 Ind-完备化，在 $Y$ 光滑时与 $\mathrm{QCoh}$ 一致，在 $Y$ 奇异时严格更大（它允许「代数广义函数」）；$\mathrm{IndCoh}_{\mathrm{Nilp}}(Y)\subset \mathrm{IndCoh}(Y)$ 是奇异支撑落在某个锥 $\mathrm{Nilp}\subset T^*Y$ 内的子范畴〔CL23 第 10 章 p.53–55；SCH26 注 2.13 p.19〕。小例子最能说明差别：取 $Y=\mathrm{Spec}\,k[\varepsilon]$，$\varepsilon$ 的度数是 $-1$，则 $k\in \mathrm{Coh}(Y)$ 但 $k\notin \mathrm{Perf}(Y)$，因为 $k$ 作为 $k[\varepsilon]$-模没有有限长度的自由分解；于是 $\mathrm{Perf}\subsetneq \mathrm{Coh}$，$\mathrm{IndCoh}(Y)\neq \mathrm{QCoh}(Y)$〔CL23 第 10 章 p.53–55〕。反过来，当奇异支撑限制在零截面时，$\mathrm{Coh}_0\simeq \mathrm{Perf}$、$\mathrm{IndCoh}_0\simeq \mathrm{QCoh}$；这个事实在 $\mathrm{GL}_1$ 情形会用到。

为什么 $k\notin \mathrm{Perf}$？$\mathrm{Perf}(Y)$ 的对象是完美复形，而 $k$ 作为 $k[\varepsilon]$-模需要无穷长的自由分解（$\varepsilon$ 的度数 $-1$ 使相关 Ext 群无限维），所以它相干但不完美；$\mathrm{Coh}_0\simeq \mathrm{Perf}$ 说的正是「奇异支撑落在零截面时，相干与完美重合」〔CL23 第 10 章 p.53–55〕。$\mathrm{IndCoh}(Y)$ 是 $\mathrm{Coh}(Y)$ 的 Ind-完备化，它与 $\mathrm{QCoh}(Y)$ 的差别正好来自这些非完美相干层。

「奇异支撑」是什么，需要给一个可操作的图像。对 $Y$ 上的相干层 $F$，奇异支撑 $\mathrm{SS}(F)\subset T^*Y$ 是微局部意义下「$F$ 在余切方向上的传播方向」的集合；它总是锥，且包含零截面。它和微分方程的特征簇是同一件事：D-模的特征簇、层论中的奇异支撑、以及 Hitchin 纤维化里的整体幂零锥，是同一现象的三种语言〔BZ26 §4.2 p.19–20〕。谱侧要用的锥 $\mathrm{Nilp}\subset T^*\mathrm{LocSys}_{\hat G}$ 是「整体幂零锥」，它的自然栖息地其实是 Higgs 侧：Hitchin 纤维化定义在 $\mathrm{Higgs}_{\hat G}=T^*\mathrm{Bun}_{\hat G}$ 上，$\mathrm{Nilp}=\mathrm{Hitch}^{-1}(0)$ 是其中的整体幂零锥（零截面 $\mathrm{Bun}_{\hat G}$ 是它的一个不可约分量）；$\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}$ 通过 $\mathbb{C}^\times$-退化极限落入 $\mathrm{Higgs}_{\hat G}$，锥沿此退化被搬到 $T^*\mathrm{LocSys}_{\hat G}$〔BZ26 §4.1 p.18–19〕。

![BZ26 Figure 3：Hitchin 纤维化](../assets/bz26-fig3-hitchin-fibration.jpg)

*图 2-2（BZ26 Figure 3）：**绘者官方图说**（The Hitchin fibration and the Whittaker sheaf）——① $\mathrm{Bun}_G$ 出现在 Hitchin 模空间内部；② $\mathrm{Bun}_G$ 住在幂零锥里，但不是整个幂零锥；③ $\mathrm{Bun}_G$「接近」一个环面：Hitchin 纤维化附近的纤维是环面；④ Whittaker 层支撑在 Hitchin 截面上，它不与 $\mathrm{Bun}_G$ 相交，而与幂零锥的另一个不可约分量相交；⑤ Whittaker 层在几何 Langlands 的谱分解中扮演「白色」——所以绘者把它画成一片白色麦田（Whittaker 的字面意是「白色田野」，white field）。这张图解释了为什么 §2.4 说幂零支撑落在谱侧、§3.2 说 Whittaker 层是最「白」（最尖）的层。示意画，不是精确的几何定理。图源：Ben-Zvi, arXiv:2605.23167v1, Figure 3；绘者 Elliot Kienzle 的官方图说见 <https://chessapig.github.io/art/langlands#slide=2hitchin>；版权归原作者与绘者，按引用与教学用途使用，权利人通知即撤。*

还有一处术语陷阱：Betti 自守侧也有一个叫「幂零支撑」的条件（作用在 $\mathrm{Bun}_G$ 的层上），它与谱侧的幂零奇异支撑只是名字相似、内容无关；BZ26 用「remarkably, not closely related」提醒读者不要合并〔BZ26 §5.1 p.22 脚注〕。辨析「幂零」时必须说清是哪一侧。

为什么必须加「幂零」这个限制？可以从三个角度理解。（i）自守侧：$\mathrm{Bun}_G$ 不紧，层的支撑可以「跑到无穷远」，在谱侧对应奇异支撑可以落在环面方向；但 AG15 的精细分析表明，正确的自守范畴只允许幂零方向上的奇异，环面方向上的奇异会让迹不收敛（$\mathrm{GL}_1$ 是最典型的反例）〔BZ26 §5.1 p.21–22〕。（ii）紧支撑：$D(\mathrm{Bun}_G)$ 缺少紧支撑，对偶地谱侧缺少光滑性；$\mathrm{IndCoh}$ 正是「允许分布」的层论，而幂零支撑限制把分布限制在物理上应该出现的波前集内。

整体幂零锥在经典群情形可以写得更具体。$G=\mathrm{GL}_n$ 时，$\mathrm{LocSys}_{\hat G}$ 是秩 $n$ 局部系统的叠，Hitchin 映射把它送到特征多项式系数的空间；零纤维由「特征多项式恒为零」的局部系统组成，其上的幂零锥就是「Higgs 场特征值全为零」的那部分。$G=\mathbb{G}_m$ 时特征多项式只有一个常数项，零纤维退化为零截面，$\mathrm{IndCoh}_{\mathrm{Nilp}}=\mathrm{QCoh}$——这与 §2.7 的计算一致。对单连通单群，$\mathrm{Nilp}$ 的维数恰为 $\dim\mathrm{LocSys}$ 的一半，是真正的「半维」对象；「整体」二字也由此而来：它不是某个纤维里的幂零锥，而是全局嵌在余切丛里。（iii）Eisenstein：主定理要与 Eisenstein 级数相容，而 Eisenstein 函子 $\mathrm{Eis}^P_!$ 保持紧对象、谱侧相应操作不保持紧对象，所以必须用 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 才能在两侧同时说清〔SCH26 注 10.2 p.48〕。

三个条件的等价给出了这个范畴的自守刻画。定理（AGKRRV 2020b 定理 14.4.4）说：对 $A\in D(\mathrm{Bun}_G)$，以下三条等价——（a）$A$ 的奇异支撑在整体幂零锥内；（b）$A$ 是 Hecke-lisse 的；（c）$A$ 属于 $\mathrm{Ind}\,D^{\mathrm{prim}}(\mathrm{Bun}_G)$〔SCH26 定理 3.4 p.21〕。这里「Hecke-lisse」指在 Hecke 作用下生成的子范畴足够小（只有有限多个 Hecke 自同构的模），正是「在谱侧只有一个有限维纤维」的自守对偶。第三条给出 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)=\mathrm{Ind}\,D^{\mathrm{prim}}(\mathrm{Bun}_G)$，这是 §2.6 第六条辨析的出处〔SCH26 注 7.1 p.36–37〕。

Eisenstein 相容性还给出 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 的一条生成描述：它由所有 Levi 子群的谱 Eisenstein 像 $\mathrm{Eis}^{\mathrm{spec}}_P(\mathrm{Perf})$ 生成〔CL23 第 10 章 p.53–55〕。这条描述在证明中比抽象定义更实用，因为它把谱侧对象与自守侧的抛物归纳直接对应，也是 §3 按 Levi 归纳的出发点。

最后必须纠正一个常见写法：「$\mathrm{QCoh}(\mathrm{LocSys}_{\hat G})\simeq D(\mathrm{Bun}_G)$」是错的。更精确的说法是：$D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，而 $\mathrm{QCoh}$ 只是当 $\mathrm{LocSys}$ 光滑、幂零锥退化为零截面时的特例（例如 $\mathrm{GL}_1$）。对一般 $G$，$\mathrm{IndCoh}_{\mathrm{Nilp}}$ 严格大于 $\mathrm{QCoh}$，被多出来的部分正是「非紧支撑的自守层」的谱对应物。忽略这一点会把主定理误读成「$D(\mathrm{Bun}_G)$ 是 $\mathrm{LocSys}_{\hat G}$ 上拟凝聚层的范畴」，从而丢掉整个 §2.4 的技术内容。

{{card:glc1/concept/indcoherent-nilpotent-support}}

{{card:glc/concept/ind-coherent-sheaves}}

{{card:glc/concept/nilpotent-singular-support}}

{{card:glc/concept/global-nilpotent-cone}}

{{card:glc/concept/hecke-lisse-sheaves}}

### 2.5 主定理：五个版本、归一化与假设

结论先行：主定理有五个面孔——de Rham、Betti、étale（特征 0 的三个版本）、正特征（$\mathrm{LocSys}'$）、函数域（取迹的向量空间版本）。它们共享同一句陈述 $D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，差别只在底域、系数域与正特征的 $\mathrm{LocSys}'$ 修正；归一化统一由「结构层 $\leftrightarrow$ Whittaker 层」给出。

版本一（de Rham，特征 0）。设 $k$ 特征 0，$G$ 约化（SCH26 定理 2.11 对任意特征 0 的 $k$ 成立；下面引 CL23 主定理时取 $k=\mathbb{C}$ 的表述）。Langlands 函子 $L_G:D\mathrm{Mod}(\mathrm{Bun}_G)\to \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}^{\mathrm{dR}}_{\hat G})$ 是 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性的 $(\infty,1)$-范畴等价，并且与导出 Satake、Eisenstein 函子、常数项、Verdier 对偶相容〔CL23 主定理 p.76；SCH26 猜想 2.10 p.17–18〕。它正是 2024 年五部曲证明的定理在 de Rham 情形的样子〔SCH26 定理 2.11 p.18〕。CL23 的主定理还给出了函子的具体构造：先取粗 Langlands 函子 $L_G^0$（其刻画由广义消失定理给出），再经重整化提升 $L_G^0=\Psi\circ L_G$，其中 $\Psi:\mathrm{IndCoh}_{\mathrm{Nilp}}\to \mathrm{QCoh}$ 是「忘记幂零支撑」的函子，最后与 Eisenstein/常数项比对〔CL23 主定理 p.76；定理 9.3.2 p.50〕。

版本二（Betti，特征 0）。同样的陈述，右侧换成 $\mathrm{LocSys}^{\mathrm{Betti}}_{\hat G}$，自守侧取 Betti 层范畴；Betti 设定下定理 2.11 取 $D(\mathrm{Bun}_G)=D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$〔SCH26 §2 p.17〕。Betti 版本的特殊之处在于谱作用几乎是形式化的：它只需要 Hecke 作用的结构，不需要 Kac–Moody 局部化〔SCH26 §2 p.17；BZ26 §5.1 p.21〕。Betti 与 de Rham 的等价通过 Riemann–Hilbert 与「公共核心」实现〔BZ26 §5.1.1 p.22〕；GLC I 定理 3.5.6 把这一步写成 $L_G$（de Rham 版）及其受限版本、Betti 版本及其受限版本四者等价。

Betti 版本的自守侧还有一个额外好处：$D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$ 就是 $D(\mathrm{Bun}_G)$ 中幂零的部分，而谱作用定理在 Betti 设定下可以写成「正合幺半函子 $\mathrm{Rep}(\hat G^I)\to \mathrm{End}(C)$」的形式，直接对接 $\pi_1$ 的表示；这使 Betti 侧成为三个版本中最容易被独立验证的一个〔SCH26 定理 5.1 p.26；推论 5.3 p.28〕。

版本三（étale，特征 0）。右侧换成 étale $\overline{\mathbb{Q}}_\ell$-进局部系统的叠；这是定理 2.11 在特征 0 的第三个设定，不需要 $\mathrm{LocSys}'$ 修正〔SCH26 定理 2.11 p.18〕。étale 情形另有一个技术修正「受限变差」（restricted variation），用于处理 étale 层的奇异支撑；开闭子叠 $\mathrm{LocSys}'$ 只出现在正特征的定理 2.12，两者不可混〔SCH26 定理 2.12 p.18；§2 p.18〕。三个版本在特征 0 都已证明；三者的等价是真正的定理，而不是记号约定——其归属见 §2.3 的两处不同说法：SCH26 §2 p.18 归 GR 2025b，BZ26 §5.1.1 p.22 归 AGKRRV 2020（经共同 étale 核），本页并列不裁断。

版本四（正特征）。若 $\mathrm{char}\,k=p$ 大于某个只依赖 $G$ 的常数，并且 $p$ 不是 $G$ 的挠素数，则存在开闭子叠 $\mathrm{LocSys}'_{\hat G}\subset \mathrm{LocSys}_{\hat G}$ 与 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性等价 $D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}'_{\hat G})$〔SCH26 定理 2.12 p.18〕。证明策略是把 $X$ 提升到 Witt 向量环 $W(k)$ 上的曲线，用特征 0 的一般纤维推出特殊纤维；$\mathrm{LocSys}'$ 的出现是混合特征 étale 奇异支撑的缺陷造成的，人们预期 $\mathrm{LocSys}'=\mathrm{LocSys}$，目前只对 $\mathrm{SL}_n$ 知道〔SCH26 §2 p.18〕。

版本五（函数域）。取定理 2.12 中等价的 Frobenius 迹，得到 $T$-等变同构 $A_c(\mathrm{Bun}_G(\mathbb{F}_q))\cong \Gamma(\mathrm{LocSys}'_{\hat G},\omega)$〔SCH26 定理 1.7 p.8；§2 p.19〕。这个版本最接近数域 Langlands 的形状：左边是函数空间，右边是谱叠上的整体截面。它也说明为什么几何定理能回答函数域问题：几何陈述更强，取迹之后自动得到函数域陈述，但「取迹是满的」本身需要定理 2.2 与 §8 的精细计算〔SCH26 定理 2.2 p.12；§8 p.38–40〕。

与五部曲之前的表述相比，2024 年的工作没有改变猜想的形状，改变的是「等价」这一侧的证明：猜想 2.10 已经写明了 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性、归一化（结构层 $\mapsto$ Whittaker 层）与唯一性；2024 年补上的是函子 $L_G$ 的具体构造、它与 Satake、Eisenstein、常数项、Verdier 对偶的相容性，以及等价性的证明〔SCH26 猜想 2.10 p.17–18；注 9.4 p.42；定理 2.11 p.18；CL23 主定理 p.76〕。所以引用时应写「定理」或「已证明的猜想」，不要写成「猜想」。

五个版本的对照：

| 版本 | 底域 | 自守侧 | 谱侧 | 归一化 |
|---|---|---|---|---|
| de Rham | 特征 0 | $D\mathrm{Mod}(\mathrm{Bun}_G)$ | $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}^{\mathrm{dR}}_{\hat G})$ | 结构层 $\mapsto$ Whit |
| Betti | 特征 0 | $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$ | $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}^{\mathrm{Betti}}_{\hat G})$ | 结构层 $\mapsto$ Whit |
| étale | 特征 0 | étale 层 | $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}^{\mathrm{ét}}_{\hat G})$（特征 0 用定理 2.11；受限变差修正见 AGKRRV 2020b） | 结构层 $\mapsto$ Whit |
| 正特征 | $p\gg 0$ | étale 层 | $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}'_{\hat G})$ | 结构层 $\mapsto$ Whit |
| 函数域 | $\mathbb{F}_q$ | 函数空间 | $\Gamma(\mathrm{LocSys}'_{\hat G},\omega)$ | Poincaré 级数 $\leftrightarrow$ 典范截面 |

归一化是陈述的一部分。猜想 2.10 明确要求等价把结构层送到 Whittaker 层〔SCH26 猜想 2.10 p.17–18〕；Whittaker 层的定义是 Poincaré 级数的直接类比：取 $\mathrm{Bun}^\Theta_U$ 到 $\mathrm{Bun}_G$ 的对应，从 $\mathbb{A}^1$ 上的指数局部系统（de Rham 情形是指数 D-模，étale 情形是 Artin–Schreier 层）拉回，再取 $!$-推前〔SCH26 猜想 2.10 p.17–18〕。函数域版本有对应的显式归一化：$\omega$ 的典范截面（$\mathrm{LocSys}$ 的余切复形行列式平凡给出）对应 Poincaré 级数，其中 $2\rho(\Theta)$ 扭转保证每个单根的根空间是 $\Omega^1_X$ 而不是 $\mathcal{O}_X$，再用 Serre 对偶 $H^1(X,\Omega^1_X)\cong \mathbb{F}_q$ 与单位根得到 Whittaker 特征〔SCH26 注 1.8 p.9〕。归一化的唯一性由注 9.4 给出：由于函子保余极限，它由生成对象上的值唯一决定〔SCH26 注 9.4 p.42〕。

归一化由 Whittaker 层承担，因为它是白光角色的非阿贝尔版本。Fourier 变换里白光是 $\delta_0$，其变换是常函数 $1$；非阿贝尔对偶里「常函数」的角色由整体截面/总积分扮演，而通向整体截面的正是 Whittaker 周期——物理上对应 Nahm 极边界条件〔BZ26 §5.4 p.23–24〕。归一化把「Whittaker 周期 = 整体截面」翻译成「谱侧结构层 $\mapsto$ 自守侧的 Whittaker 层」：结构层是谱侧最典范的对象，Whittaker 层是自守侧最接近「常函数」的对象〔SCH26 猜想 2.10 p.17–18〕。

GLC I 的贡献正是把「自守到谱」的函子造出来并证明归一化对：构造 Langlands 函子 $L_G$〔GLC I 定理 1.6.2〕，给出其唯一刻画〔GLC I 定理 1.6.5〕，并证明 $L_G$（de Rham 版）及其受限版本、Betti 版本及其受限版本四者等价〔GLC I 定理 3.5.6〕，并证明 Hecke 特征层的结构定理〔GLC I 定理 6.1.3〕。这些结果合起来给出主定理的「函子 + 归一化」部分；剩下的「等价」由后续四篇补齐。

假设表也要写清：

| 条件 | 内容 | 出处 |
|---|---|---|
| 底域 | $k$ 代数闭；定理 2.11：$k$ 特征 0（de Rham/Betti/étale 三设定）；定理 2.12：$\mathrm{char}\,k=p\gg0$ | 定理 2.11 p.18；定理 2.12 p.18 |
| $G$ | $k$ 上约化；$k$ 代数闭故自动分裂 | SCH26 §2 p.11 |
| 群假设 | 函数域版本假设 $G/\mathbb{F}_q$ 分裂、单连通（SCH26 假设 1.1 原文未要求半单）；几何陈述取约化群（据 CL23 的几何陈述） | SCH26 假设 1.1 p.3；CL23 主定理 p.76 |
| 正特征 | $p$ 大于只依赖 $G$ 的常数，且 $p$ 非 $G$ 的挠素数 | 定理 2.12 p.18 脚注 |
| 归一化 | 需要 Theta 特征 $\Theta$（$\Theta^{\otimes 2}=\Omega^1_X$）与单位根选择 | SCH26 注 1.8 p.9 |

最后提醒：主定理的陈述里没有「$L$-函数」，也没有「函数方程」。

定理 2.11 与 2.12 的证明依赖三个要素：Whittaker 系数的保守性（检测所有 tempered 层、尤其尖点层）、Kac–Moody 局部化（从 oper 造自守对象，只在 D-模设定存在，负责 Galois→automorphic 方向）、以及 $\mathrm{LocSys}_{\hat G}$ 的几何（最终论证用 D-模设定下可手算的分析；与数域不同，几何情形的不可约局部系统轨迹连通，可连续插值）〔SCH26 §2 p.19〕。这三要素是证明工具，不属于陈述内容。几何 Langlands 不通过 L-函数表述，而通过周期与截面；这既是它与数域 Langlands 最大的形式差别，也是它能在范畴层面被证明的原因之一〔BZ26 §5.2 p.22〕。

{{card:glc1/conjecture/glc-conjecture}}

### 2.6 十二处微妙辨析

结论先行：主定理的陈述看似一句话，实际上每一处技术条件都对应一个常见误读。下面十二条按「常见误读 → 正确读法」排列，每条都给出处；读完之后应当能把主定理的每个符号都解释清楚。

**（1）半密度扭转不是装饰。** 常见误读：主定理就是 $D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，两侧都是「普通」层范畴，半密度扭转可以忽略。正确读法：自守侧的自然对象是按平方根 gerbe 扭曲的 D-模 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$，这个扭转把 $\hat G$ 的中心特征与自守侧的中心特征对齐；省略它会让陈述在中心元作用下差一个特征，归一化也随之不成立。陈述里的「$D(\mathrm{Bun}_G)$」是简写，完整写法必须带上扭转〔GLC I 定理 1.6.2；SCH26 注 3.1 p.20〕。

**（2）两套「不可约」约定不同。** 常见误读：「不可约 $\hat G$-局部系统」就是「不可约表示」，所以逐点对应只处理不可约对象。正确读法：谱侧的「不可约」是局部系统作为代数叠对象的不可约性，而自守侧的「不可约」是不可约自守表示/单层；两套约定在尖点处才吻合。更关键的是，主定理覆盖所有对象，不只是不可约对象：可约局部系统仍是 $\mathrm{LocSys}_{\hat G}$ 中的一个参数点，对应的 Hecke 特征层在谱侧是更一般的对象，不必是摩天层；可约性与「尖点/非尖点」的关系需要更细的局部–整体分析，本页不展开。把主定理读成「不可约 ↔ 不可约」会丢掉 Eisenstein 现象〔CL23 猜想 1.3.1 p.8；SCH26 注 12.1 p.53〕。

**（3）$\mathrm{LocSys}'$ 不是临时补丁。** 常见误读：定理 2.12 里的 $\mathrm{LocSys}'$ 只是为了表述方便，真定理当然是 $\mathrm{LocSys}'=\mathrm{LocSys}$。正确读法：$\mathrm{LocSys}'$ 是证明中真实出现的开闭子叠，其补集来自混合特征 étale 奇异支撑理论的缺陷；人们确实预期相等，但目前只对 $\mathrm{SL}_n$ 证明。引用正特征定理时必须写 $\mathrm{LocSys}'$，不能悄悄换成 $\mathrm{LocSys}$〔SCH26 定理 2.12 p.18；§2 p.18〕。

**（4）函子方向是自守 → 谱。** 常见误读：Langlands 函子把局部系统变成自守层，所以 $L_G:\mathrm{LocSys}\to \mathrm{Bun}$。正确读法：$L_G:D(\mathrm{Bun}_G)\to \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ 是从自守侧到谱侧；反向的「构造自守层」由它的右伴随（粗 Langlands 函子）与 Kac–Moody 局部化提供。方向搞反会把「谱作用是作用在自守侧」与「函子从自守侧出发」两件事混在一起，也会误读 GLC I 的结论〔GLC I 定理 1.6.2；SCH26 定义 9.2 p.42〕。

**（5）「处处重数一」与「整体截面重数一」不同。** 常见误读：GLC V 证明了每个不可约局部系统恰好对应一个 Hecke 特征层，所以「处处重数一」。正确读法：de Rham 情形下 $\mathrm{LocSys}_{\hat G}$ 的整体截面极少，正确的表述是把「处处重数一」化为「整体截面上重数一」；不可约局部系统构成的子叠甚至可能连通，不能逐点分离。这是几何情形与数域情形最微妙的差别之一〔SCH26 注 12.1 p.53〕。

**（6）紧对象与 Ind-完备化。** 常见误读：$D(\mathrm{Bun}_G)$ 与 $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ 都紧生成，所以随便取 Ind-完备化即可。正确读法：$D_{\mathrm{Nilp}}(\mathrm{Bun}_G)=\mathrm{Ind}\,D^{\mathrm{prim}}(\mathrm{Bun}_G)$，紧对象是 $\mathrm{prim}$ 部分的 Ind-完备化；Beilinson 谱投影子 $P$ 保持紧对象但不是伴随函子；而 Eisenstein 函子保持紧对象、谱侧对应操作不保持，这正是必须用 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 的原因〔SCH26 注 7.1 p.36–37；注 10.2 p.48〕。

**（7）$\mathrm{Bun}_G$ 光滑而 $\mathrm{LocSys}_{\hat G}$ 非光滑。** 常见误读：两侧都是模叠，所以对称地可以用 $\mathrm{QCoh}$。正确读法：$\mathrm{Bun}_G$ 光滑（这正是 $D(\mathrm{Bun}_G)$ 自对偶、与六函子选取无关的原因），$\mathrm{LocSys}_{\hat G}$ 非光滑（局部完全交），所以谱侧必须用 $\mathrm{IndCoh}$ 与奇异支撑。这个不对称是整篇文章的技术核心，也是 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 出现的根本原因〔SCH26 注 3.1 p.20；§4 p.23–25〕。

**（8）特征值不是特征层。** 常见误读：Hecke 算子的「特征值」就是局部系统的特征值，所以主定理是关于特征值的定理。正确读法：数域情形的 Hecke 特征值是复数；几何情形的「特征值」是一个对象（Hecke 特征层），只在每个点 $x$ 才化为一个表示或数。主定理是范畴层面的陈述，把「每个对象都处于某个特征值」精确化为「范畴分解到谱叠上」〔CL23 定义 1.1.3 p.6〕。

**（9）数域情形第一步就失效。** 常见误读：几何 Langlands 是数域 Langlands 的推广，取 $\mathbb{C}$ 代替 $\mathbb{Q}$ 就得到数域情形。正确读法：数域情形缺失的是 $X_{\mathbb{F}_q}$ 这一步——没有曲线、没有 Hecke 对应的几何模型、没有「取 Frobenius 迹」；注 1.9 明确说这条策略在第一步就无法修复。真正能借几何 Langlands 框架处理数域问题的是局部情形：Fargues–Fontaine 曲线上的几何化给出 $p$-进局部 Langlands，twistor-$\mathbb{P}^1$ 给出 archimedean 情形〔SCH26 注 1.9 p.10；注 2.13 p.19〕。

**（10）几何 Langlands 不是函数域 Langlands 的「细化」。** 常见误读：取 Frobenius 迹就回到函数域 Langlands，所以几何版本只是函数域版本的加强。正确读法：定理 2.2 说 $D(\mathrm{Bun}_G)$ 的迹同构于函数空间，但这是一个「取迹」映射，不是等价；几何陈述是范畴的，取迹丢掉大量信息；反过来从几何定理推出函数域定理（定理 1.7）需要额外证明迹的正确性，这是 §8 的内容。二者是不同层次的陈述，不是同一个陈述的两种写法〔SCH26 定理 2.2 p.12；定理 1.7 p.8；例 8.1 p.38〕。

**（11）Whittaker 层不是「函数」。** 常见误读：Whittaker 层就是 Whittaker 函数/级数在层论里的版本，所以它等于那个 Poincaré 级数。正确读法：Whittaker 层是 $\mathrm{Bun}_G$ 上的一个层，构造时用了 $\mathrm{Bun}^\Theta_U$ 上的指数局部系统与 $!$-推前；只有在函数域并取 Frobenius 迹之后，它才化为 Poincaré 级数。层与函数之间隔着「取迹」这一步，不能把两者当成同一对象〔SCH26 注 1.8 p.9；猜想 2.10 p.17–18〕。

**（12）主定理不自动推出函子性。** 常见误读：既然 $D(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ 已经是对偶，Langlands 函子性（内窥、转移）应该自动得到。正确读法：主定理是固定对偶群 $\hat G$ 的情形；函子性要把不同 $G$ 的范畴联系起来，需要额外的「谱侧对应」与「自守侧转移」，那是内窥纲领的内容。把主定理当成函子性的证明会高估它——BZ26 开篇就提醒，这一定理的直接推论很少〔BZ26 摘要 p.1；SCH26 注 2.9 p.17〕。

### 2.7 最小可计算例子：G_m 与尖点

结论先行：$G=\mathbb{G}_m$ 是唯一能把主定理两侧都写出来的情形；此时 $\hat G=\mathbb{G}_m$，幂零锥退化为零截面，$\mathrm{IndCoh}_{\mathrm{Nilp}}=\mathrm{QCoh}$，主定理退化为经典的 Fourier–Mukai 等价。把它算一遍，可以看到「谱参数 = 点 $x$ 处的纤维求值」这句话的精确含义。

底数侧：$\mathrm{Bun}_{\mathbb{G}_m}=\mathrm{Pic}(X)\cong \mathbb{Z}\times \mathrm{Jac}(X)$，$\mathrm{Jac}(X)$ 是 $g$ 维阿贝尔簇〔BZ26 §2.2.1 p.9〕。谱侧（Betti）：$\mathrm{LocSys}_{\mathbb{G}_m}(X)=\mathrm{Hom}(\pi_1(X),\mathbb{C}^\times)\cong (\mathbb{C}^\times)^{2g}$；de Rham 侧则是 $\mathrm{Jac}(X)$ 上的一个 $\mathbb{C}^{g}$-丛（纤维是 $H^{0}(X,\Omega^{1}_{X})$）；$g=1$ 时它就是 BZ26 所说的 Serre 复曲面（$\mathbb{C}$-丛 over 椭圆曲线，复维 $2$）〔BZ26 §2.3 p.11；SCH26 注 6.1 p.34–35〕。

先做维度检查。左侧 $D\mathrm{Mod}(\mathrm{Pic}(X))$ 的「参数数目」是 $2g$：$g$ 个来自 $\mathrm{Jac}(X)$ 的模，$g$ 个来自平坦联络的模（D-模的特征簇方向）。右侧 $\mathrm{LocSys}_{\mathbb{G}_m}$ 的维数是 $2g$（Betti 版本是 $2g$ 维环面）。两边维数吻合，这是 Fourier–Mukai 等价存在的第一层理由；Laumon–Rothstein 把它变成了定理：$D\mathrm{Mod}(\mathrm{Jac}(X))\cong \mathrm{QCoh}(\mathrm{LocSys}^{\mathrm{dR}}_{\mathbb{G}_m}(X))$，即 Mukai 对偶阿贝尔簇上导出 Fourier 变换的增强版〔BZ26 §2.4.1 p.12–13〕。

再做特征层计算。对每个 $\sigma\in \mathrm{Hom}(\pi_1(X),\mathbb{C}^\times)$，几何类域论给出 $\mathrm{Pic}(X)$ 上的秩一局部系统 $\mathrm{Aut}_\sigma$，其单值由 Abel–Jacobi 映射 $\pi_1(\mathrm{Jac}(X))\to \pi_1(X)^{\mathrm{ab}}$ 与 $\sigma$ 复合得到〔CL23 定理 1.1.5 p.7；BZ26 §2.4 p.12〕。Hecke 特征性在这里就是：对每个 $x$，Hecke 函子作用在 $\mathrm{Aut}_\sigma$ 上等于乘以 $\sigma$ 在 $x$ 处的纤维求值。在 Fourier–Mukai 变换下，$\mathrm{Aut}_\sigma$ 对应到 $\mathrm{LocSys}_{\mathbb{G}_m}$ 上 $\sigma$ 处的摩天层；于是「Hecke 对角化」在谱侧就是「摩天层是 $\mathrm{QCoh}$ 的秩一对象」。这就是 §1.5 那个玩具例子的范畴版本，也是主定理在 $g=1$ 时的全部内容。

为什么 $\mathrm{GL}_1$ 情形 $\mathrm{IndCoh}_{\mathrm{Nilp}}=\mathrm{QCoh}$？因为 $\hat G=\mathbb{G}_m$ 的幂零锥只有零元：$\hat{\mathfrak g}=\mathbb{C}$ 上唯一的幂零元是 $0$，所以整体幂零锥是零截面；奇异支撑限制在零截面等价于「局部自由」，其 Ind-完备化就是 $\mathrm{QCoh}$（$\mathrm{Ind}\,\mathrm{Perf}=\mathrm{QCoh}$）〔CL23 第 10 章 p.53–55〕。对一般 $G$，$\mathrm{Nilp}$ 有正维数，$\mathrm{IndCoh}_{\mathrm{Nilp}}$ 才严格大于 $\mathrm{QCoh}$。

再用 $g=1$ 检验计数：$\mathrm{Bun}_{\mathbb{G}_m}=\mathbb{Z}\times X$，$\mathrm{LocSys}_{\mathbb{G}_m}=(\mathbb{C}^\times)^2$，两侧参数数都是 $2$；一般 $g$ 时是 $g+g=2g$。这个计数不是证明，但它解释了为什么 Fourier–Mukai 核只需要在参数之间做线性对偶：等价在维数上必须先「可能」。

再看尖点。主定理的「尖点部分」有一个漂亮的独立陈述：存在 t-正合的等价 $D\mathrm{Mod}_{\mathrm{coh}}(\mathrm{Bun}_G)_{\mathrm{cusp}}\cong \mathrm{Coh}(\mathrm{LocSys}^{\mathrm{irr}}_{\hat G})$，其逆函子把 $\sigma$ 处的摩天层送到 $\mathrm{Aut}_\sigma$〔CL23 猜想 1.3.1 p.8〕。这个陈述是主定理的「点层切片」：它只描述那些「在谱侧只有一个点」的自守对象，即真正的 Hecke 特征层。主定理比它强的地方在于它还描述了非尖点部分（Eisenstein 系列）以及它们如何拼起来；但如果你只想验证「特征层存在」，尖点版本是成本最低的入口。

尖点版本的证明思路也值得知道：它把 $D\mathrm{Mod}_{\mathrm{coh}}(\mathrm{Bun}_G)$ 的尖点子范畴通过「平均函子」投影到谱叠上，再用消失定理证明投影在度数足够大时为零，从而得到 t-正合性。这条路线不依赖五部曲的全部机器，是历史上先被猜出、后被证明的部分；主定理证明的「尖点收尾」一步（§3）用的正是这套技术，只是把 $\mathrm{Coh}$ 换成 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 并处理非尖点贡献〔CL23 猜想 1.3.1 p.8；定理 9.3.2 p.50〕。

最后把 $g=1$ 的数值摆出来：$X$ 为椭圆曲线时，$\mathrm{Jac}(X)\cong X$，$\pi_1(X)=\mathbb{Z}^2$，$\mathrm{LocSys}_{\mathbb{G}_m}(X)=(\mathbb{C}^\times)^2$，$\mathrm{Aut}_\sigma$ 的「特征值」是一对 $(s,t)\in(\mathbb{C}^\times)^2$。三组数——$\mathrm{Pic}$ 的度数、$X$ 上的两个单值、$\mathrm{Jac}$ 的两个周期——在 Abel–Jacobi 与 Fourier–Mukai 下互相转换。

再往下一步：$\mathrm{Rep}(\mathbb{Z}^{2g})$（即 $\mathbb{Z}^{2g}$-分次的向量空间范畴）经 Fourier–Mukai 与 $\mathrm{QCoh}((\mathbb{C}^\times)^{2g})$ 等价，Fourier–Mukai 把度数方向的平移变成与一个坐标的特征相乘，把联络方向的平移变成与另一个坐标的特征相乘；于是「Hecke 对角化」在谱侧就是「分次结构」。$g=1$ 时两个坐标 $(s,t)$ 分别是绕 $X$ 两个基本圈的单值，$\mathrm{Aut}_{(s,t)}$ 在度数为 $d$ 的分支上的单值通过 Abel–Jacobi 映射由 $(s,t)$ 与 $d$ 决定〔CL23 定理 1.1.5 p.7〕。这是能完全手算的对应，也是检验归一化是否正确的最快方式。

Fourier–Mukai 核在这里可以具体写：$\mathrm{Pic}(X)\times\mathrm{LocSys}_{\mathbb{G}_m}(X)$ 上的核是「普遍局部系统」——在点 $(\mathcal{L},\sigma)$ 处的纤维是 $\sigma$ 沿 $\mathcal{L}$ 的平移。$g=1$ 时这个核就是椭圆曲线上的 Poincaré 线丛配上平坦联络；于是 $D\mathrm{Mod}(X)\to\mathrm{QCoh}((\mathbb{C}^\times)^2)$ 的积分变换就是「沿 $(\mathbb{C}^\times)^2$ 做 Fourier 变换」。这也是为什么 §2.4 的「谱作用 = 张量积」在最简单情形可以完全手算：核的几何就是平移。这是整篇综述里唯一一个不需要任何导出代数几何就能完全写出的例子，也是检验任何陈述是否正确的最快试金石。

{{card:glc/concept/cuspidal-de-rham}}

### 2.8 小结与易错点

三句话总结本节。第一，主定理是 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性的范畴等价 $D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，归一化把结构层送到 Whittaker 层；它不是逐点对应，而是谱定理。第二，两个模空间不对称：$\mathrm{Bun}_G$ 光滑但不紧，$\mathrm{LocSys}_{\hat G}$ 非光滑，所以自守侧用完整层范畴、谱侧用 IndCoh 加幂零奇异支撑。第三，主定理有五个面孔，差别在底域、系数域与正特征的 $\mathrm{LocSys}'$ 修正；三个层论版本在特征 0 等价，正特征与函数域版本由取迹得到。

把这三句话翻译成技术问题：第一句要求把 $D(\mathrm{Bun}_G)$ 的紧生成与谱侧的 IndCoh 对齐；第二句要求证明谱叠的局部完全交结构足以承载奇异支撑；第三句要求证明三个层论版本之间的转移与取迹交换。§3 的五部曲正是围绕这三个问题组织的，其中第一步（把问题搬到函数域）与最后一步（在尖点处收口）分别对应前两句里最难的部分。

读本节的三条建议。第一，先记形状再记条件：$D(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ 是骨架，$\mathrm{LocSys}'$、半密度扭转、$(\infty,1)$ 是骨架上的关节；先画骨架，再装关节。第二，把每个技术条件与一个具体例子挂钩：$\mathrm{LocSys}'$ 对应正特征，$\mathrm{IndCoh}$ 对应 $k[\varepsilon]$，半密度对应 $\mathbb{G}_m$ 的中心。第三，遇到「处处重数一」这类措辞先问「在哪一侧、在哪个意义下」，因为 §2.6 的十二条辨析几乎都源于这类省略〔SCH26 注 12.1 p.53〕。

最后给一个自检方法：读完本节后，遮住每个定理的编号，只看陈述，问自己「这个符号属于哪一侧、底域是什么、层论是什么、归一化在哪里」；四个问题都能答上来，说明陈述真的读懂了，而不是记住了名字。这也是审校时最可能抽查的四件事。

```mermaid
flowchart LR
    subgraph AUT["自守侧"]
        B["Bun_G\n光滑 Artin 叠，不拟紧"]
        D["D(Bun_G)\nD-模 / Betti / étale"]
        DN["D_Nilp(Bun_G)\n= Ind D^prim"]
        B --- D
        D --- DN
    end
    subgraph SPEC["谱侧"]
        L["LocSys_Ĝ\n非光滑，局部完全交"]
        Q["QCoh(LocSys_Ĝ)\n只够 GL₁"]
        I["IndCoh_Nilp(LocSys_Ĝ)\n一般 G 的正解"]
        L --- Q
        L --- I
    end
    D -- "L_G" --> I
    I -- "L_G^R（右伴随）" --> D
    DN -. "幂零支撑" .- I
    Q -. "光滑时相等" .- I
```

下一节的接口只有一句：陈述已经固定，接下来证明它——五部曲的第一步是把问题搬到函数域，最后一步是在尖点处收口。§3 按 SCH26 的十步论证地图展开，回答五篇论文各证了哪一块，不再重复本节陈述。

> **易错点 / 常见误解**
>
> 1. **主定理不是「每个自守表示对应一个局部系统」。** 它是范畴等价，覆盖所有层（包括非特征层与非紧支撑层）；逐点对应只是它的点层切片，尖点版本的猜想就是这个切片。〔CL23 猜想 1.3.1 p.8；SCH26 猜想 2.10 p.17–18〕
> 2. **右端不是 $\mathrm{QCoh}$。** 一般 $G$ 的谱叠非光滑，必须用 $\mathrm{IndCoh}_{\mathrm{Nilp}}$；写成 $\mathrm{QCoh}$ 只在 $\mathrm{GL}_1$ 等幂零锥退化的情形成立。〔SCH26 定理 3.4 p.21；CL23 第 10 章 p.53–55〕
> 3. **归一化不是可选项。** 「结构层 $\mapsto$ Whittaker 层」是陈述的一部分，它把等价钉死；没有它，等价只定义到相差一个自同构。〔SCH26 猜想 2.10 p.17–18；注 9.4 p.42〕
> 4. **三个层论版本不可互相替代地引用。** de Rham 与 Betti 在 $g=1$、$G=\mathbb{G}_m$ 时几何对象已经不同构；特征 0 的等价是定理，不是定义。〔BZ26 §2.3 p.11；SCH26 定理 2.11 p.18〕
> 5. **正特征定理写的是 $\mathrm{LocSys}'$。** 不能悄悄替换成 $\mathrm{LocSys}$；$\mathrm{LocSys}'=\mathrm{LocSys}$ 目前只对 $\mathrm{SL}_n$ 已知。〔SCH26 定理 2.12 p.18〕
> 6. **半密度扭转与紧对象的技术条件不能略。** 省略半密度扭转会破坏中心特征匹配；忽略 $D_{\mathrm{Nilp}}=\mathrm{Ind}\,D^{\mathrm{prim}}$ 会把紧对象与 Ind-完备化混为一谈。〔GLC I §1；SCH26 注 7.1 p.36–37〕
> 7. **函数域版本是取迹的推论，不是几何陈述的全部。** 迹映射丢信息；从几何定理到函数域定理（定理 1.7）需要证明迹的正确性，这是独立的一步。〔SCH26 定理 2.2 p.12；定理 1.7 p.8〕

## §3 2024 五部曲：证明的轮廓

**本节回答**：上一节把主定理固定为 $D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$；本节回答它是怎么被证明的——2024 年那组论文各证了哪一块、彼此怎样咬合？SCH26 的十步论证地图上，每一步用哪台机器、哪一步背后是外部大定理？为什么证明不是「对每个局部系统造一个特征层」，而是「先选定正确的子范畴，再用两个构造源生成整个层范畴，最后只在尖点处做一次刚性收口」？三根支柱——Whittaker 层、Kac–Moody 局部化、谱作用与 $D_{\mathrm{Nilp}}$——各撑住哪一段，抽掉哪根会塌？读完本节，你应当能默写十步地图、指出三处「先信一次」的外部输入，并说清五篇论文各自不可替代的位置。

结论先行：**证明是一台范畴机器，不是一串逐点构造。** 它先把自守侧的层范畴改造成正确的子范畴 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$，再把 Hecke 作用对角化为谱叠上的作用，然后用两个构造源——Eisenstein 级数与 Kac–Moody 局部化——生成整个范畴，最后把剩下的尖点部分归约成一条「重数一」的刚性陈述。理解这条流水线，比记住任何单个定理编号都重要：编号会变，流水线的形状不会。

### 3.1 五篇论文速览与依赖结构

结论先行：五部曲不是五篇并列的论文，而是一条有方向的流水线——第 I 篇给骨架与一个方向，第 II 篇给唯一的局部构造引擎，第 III 篇把 Eisenstein 侧与谱侧对齐、把问题归约到尖点，第 IV 篇给出尖点收口所需的双伴随并处理经典群，第 V 篇收口重数一；char $p$ 论文再把特征 $0$ 的结论退化到正特征。

「五部曲」是本文（编者）对 2024 年五篇预印本的合称，文献里常写作 GLC I–V，并非原作者使用的术语。同一套证明在 BZ26 的两种记账里分别被写成「三篇论文加一部两卷本专著」〔BZ26 p.2〕与「五篇论文序列」〔BZ26 p.26〕：三篇短文是 I、IV、V，两卷本对应 II、III 两篇长文。两种记账指同一组论文，不是两套证明，页数与编号也不必逐篇一一对应；以下按 arXiv 五篇组织，因为 SCH26 的十步地图按这个版本编排。

| 编号 | arXiv | 页数 | 核心产出 | 在十步中的位置 |
|---|---|---|---|---|
| I | 2405.03599v3 | 43 | 构造 Langlands 函子 $L_G$（一个方向），并把 de Rham / Betti / 受限各版本归一到同一个猜想〔GLC I 定理 1.6.2；定理 3.5.6〕 | 步 7 的骨架 |
| II | 2405.03648 | 448 | 临界水平的基本局部等价（FLE）与 Kac–Moody 局部化，以及它与整体函子的交互〔SCH26 定理 11.4 p.51〕 | 步 9 |
| III | 2409.07051 | 330 | 与抛物诱导、常数项的相容性；在 Eisenstein 生成的子范畴上为等价〔SCH26 定理 10.1 p.47〕 | 步 8 |
| IV | 2409.08670 | 64 | ambidexterity：尖点限制的左右伴随相同；归约到「一般位置 oper 结构空间可缩」，经典群由 BKS 收口〔CL23 定理 16.8.1 p.81；注 16.9.2 p.82〕 | 步 10 的一半 |
| V | 2409.09856v3 | 62 | 重数一定理：不可约局部系统对应的 Hecke 特征层唯一〔SCH26 §12 p.52–53；注 12.1 p.53〕 | 步 10 |
| char $p$ | 2508.02237 | 77 | 把特征 $0$ 的等价退化为特征 $p$ 的 $\mathrm{LocSys}'$ 版本〔SCH26 定理 2.12 p.18〕 | 定理 2.11 之后的补丁 |

{{card:bzg/concept/proof-map}}

五篇的分工不是按页数切的，而是按 CL23 的「五部件」切的。CL23 把主定理的证明拆成五块：粗 Langlands 函子 $L_G^0$ 的构造与刻画、从粗函子到 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 的重整化提升、Eisenstein 与常数项的相容性、Eisenstein 生成子范畴上的归纳、以及尖点收尾〔CL23 §16 p.76–83〕。第 I 篇对应第一块并统一四个形式版本；第 II 篇对应第三块的常数项侧与第五块的 oper 几何；第 III 篇对应第三、四块；第 IV 篇对应第五块的 (c)(d)(e) 三步；第 V 篇收第五块最后的尾。换句话说，五篇论文的边界大体就是五部件的边界，只是第 II 篇同时跨了两块——这也是它 448 页的原因之一。这个对照值得记住，因为它把「为什么需要五篇」变成一个可检查的问题：任何一篇若真能被省掉，它负责的那一块就必然在别处被重新证一遍。

另需交代 char $p$ 论文的位置：它不在五部件里，而是定理 2.11 之后的一层补丁。CL23 的五部件表只覆盖特征 $0$；特征 $p$ 的结论要另走「提升到 $W(k)$、由一般纤维退化」的路线，其代价是出现 $\mathrm{LocSys}'$〔SCH26 定理 2.12 p.18〕。这也是为什么 3.10 节的边界矩阵把特征 $p$ 单列一行，而不是并进「已证」一栏。

读这张表还有两个提醒。其一，第 I 篇的四版本等价不是附带结果：de Rham、Betti、étale 以及受限与非受限版本之间，只有通过这一篇的等价才能互相搬运；「证明可以只在 de Rham 做、其余版本免费得到」这句话的代价，就是这一篇 43 页〔GLC I 定理 3.5.6〕。其二，第 IV 篇最短（64 页），却承担尖点收口的核心输入——篇幅与重要性在这条链上完全不成比例，这也是为什么不能用页数估计一篇论文的分量。

依赖关系要分两层读。第一层是**语言依赖**：第 I 篇提供全套词汇——函子 $L_G$、Hecke 特征层、de Rham 与 Betti 四版本等价〔GLC I 定理 3.5.6〕——其余四篇都在第 I 篇的语言里补全。第 I 篇构造的是「自守侧 $\to$ 谱侧」的一个方向，并给出它的唯一刻画〔GLC I 定理 1.6.5〕；要变成等价，还必须补上反方向的构造与像的刻画，这正是 II–V 分担的部分。第二层是**技术依赖**：第 III 篇的主要定理用第 II 篇的 Kac–Moody 局部化〔据 SCH26 §10 p.48 与 CL23 §16 p.77–80 的转述〕；第 V 篇的尖点收口需要第 IV 篇「左右伴随相同」这条输入〔SCH26 §12 p.52〕。arXiv 编号顺序（I、II 在 5 月，III–V 在 9 月）不等于逻辑顺序：逻辑上 I 最先、V 最后，中间三篇是三个彼此独立的补丁。

页数本身就是一个信号。按 arXiv 摘要页数计，五篇合计约 950 页，加上 char $p$ 论文约 1024 页；其中 II 与 III 占去四分之三。这不是一篇文章的体量，而是一台把 2015 年以来所有技术积累装进去的机器：AG15 的幂零支撑（2015）、Ben-Zvi–Nadler 与 Nadler–Yun 的 Betti 谱作用（2018、2019）、AGKRRV 的限制变差与 Frobenius 迹（2020、2021）、Heyer–Mann 的 ambidexterity 形式化（2024）、Kuppel 的 prim 刻画（2024）。五部曲的贡献不是发明其中任何一件，而是把它们装配成一条闭环。

### 3.2 十步论证地图

结论先行：SCH26 的十步不是十篇论文的摘要，而是十个「被引用的定理」组成的依赖链：每一步的输出是下一步的输入，三根支柱分别插在步 4–5、步 7、步 9。下面逐步给编号与原文印刷页；凡是本报告只转述、未核原文内部编号的地方，一律标「据 SCH26」。

**第 1 步 · 数域 $\to$ 函数域（§1，p.2–10）**。起点是数域版中心问题：描述带 Hecke 代数 $\mathbb{T}$ 作用的向量空间 $\mathcal{A}(M/\Gamma)$〔SCH26 问题 1.2 p.3；假设 1.1 p.3〕。Scholze 接着指出，$\mathbb{T}$ 的局部因子由 Satake 同构识别为 $\mathcal{O}(\hat G/_{\mathrm{ad}}\hat G)$〔SCH26 p.4–5〕，于是「Hecke 特征值」就是「对偶群里的共轭类」。但这条路线在数域本身走不通：注 1.9 明说这一策略在第一步就无可挽回地失效，因为不存在 $X_{\overline{\mathbb{F}}_q}$ 的类比〔SCH26 注 1.9 p.10〕。整条证明因此住在函数域与几何世界里，这一步是前提而非论证。

**第 2 步 · 陈述猜想（§1–§2，p.5–18）**。数域版猜想说 $\mathcal{A}(M/\Gamma)$ 可提升为 $\mathrm{LocSys}_{\hat G}$ 上的拟凝聚层，且该层就是对偶复形〔SCH26 猜想 1.5 p.6〕；但它卡在两个未定义的概念上——$\hat G$-局部系统是什么、$\mathrm{LocSys}_{\hat G}$ 是哪种叠〔SCH26 注 1.6 p.6–7〕。几何版把这两个位置换掉：$D(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，$D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$-线性，归一化把结构层送到 Whittaker 层〔SCH26 猜想 2.10 p.17〕。归一化不是装饰：它把这个等价钉死到相差唯一同构〔SCH26 注 9.4 p.42〕。

**第 3 步 · 自守侧范畴化（§2，p.11–19）**。定理 2.2 说明层范畴确实是函数空间的范畴化：$\mathrm{tr}(\mathrm{Fr}\mid D(\mathrm{Bun}_G))\cong\mathcal{A}_c(\mathrm{Bun}_G(\mathbb{F}_q))$〔SCH26 定理 2.2 p.12〕。注意它的关键前提——$D(\mathrm{Bun}_G)$ 必须取带幂零奇异支撑的层，这是 Laumon 1987 第 6 节的洞见〔SCH26 §2 p.12〕，也是第 4 步的伏笔。同一步给出谱作用的存在：$D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$ 作用在 $D(\mathrm{Bun}_G)$ 上并细化 Hecke 作用〔SCH26 定理 2.7 p.16〕。注 2.8 点明其含义：自守形式空间从 $\mathbb{T}$-模提升为 $\mathrm{LocSys}_{\hat G}$ 上的模，这就已经是「自守 $\to$ Galois」方向〔SCH26 注 2.8 p.16〕。这一步的分量在注 2.3 里有一句提纲挈领的话：几何 Langlands 用范畴做代数，最终证出的是 Arthur–Ramanujan 这类具体数论陈述〔SCH26 注 2.3 p.13〕；Raskin 2025 已宣布与 Gaitsgory、V. Lafforgue 合作的推论，即函数域情形的 Arthur–Ramanujan〔SCH26 §1 p.9〕。换句话说，第 3 步不是「准备」，而是把「函数空间的范畴化」单独证掉。

**第 4 步 · 选对子范畴（§3，p.19–23）**。先说要选什么：de Rham 情形自守侧取的是**完整**的 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$——SCH26 明说这里「不取 (ind-)holonomic 子范畴」〔SCH26 §3 p.23〕；需要取子范畴的是 Betti/étale 情形，那里正确的自守范畴是 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)\subset D(\mathrm{Bun}_G)$〔SCH26 §2 p.17；§3 p.22〕。定理 3.4 给出子范畴的三重刻画：幂零奇异支撑 $\iff$ Hecke-lisse $\iff$ 属于 $\mathrm{Ind}\,D(\mathrm{Bun}_G)^{\mathrm{prim}}$，并把这个全子范畴记作 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$〔SCH26 定理 3.4 p.21〕。证明路线不对称：(2)$\Rightarrow$(1) 是 AGKRRV 2020b 的定理 14.4.4，(2)$\Rightarrow$(3) 要等第 6 步的投影子〔据 SCH26 定理 3.4 p.21 转述〕。同一步的注 3.1–3.3 交代六函子形式化的两套约定：作者自承对 $(-^!, -_*)$ 那一套「只有表面理解」，本报告改用 $(-^*, -_!)$ 以便与 D-模六函子相容，但这个选择对 GLC 等价不重要〔SCH26 注 3.1–3.3 p.20–21〕。值得单独记下的是三种刻画各自服务于谁：几何学家用 (1)，因为奇异支撑是 Hitchin 系统的语言；表示论学家用 (2)，因为它把问题化成 Hecke 算子在 $X$ 方向的局部常值性；形式化学家用 (3)，因为 prim 是六函子里不需要额外几何输入的那个定义。三种语言能互相翻译，才是这一步被称为「选对子范畴」而不是「定义一个子范畴」的原因。

**第 5 步 · 谱作用的三种强度（§4–§5，p.23–33）**。Betti 情形：给出 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G}^{\mathrm{Betti}})$ 作用，等价于给出关于 $I$ 函子式的幺半正合函子 $\mathrm{Rep}(\hat G^I)\to\mathrm{End}(\mathcal{C})^{B\pi_1^I}$〔SCH26 定理 5.1 p.26〕，而 $D_{\mathrm{Nilp}}$ 上的作用由此得到〔SCH26 推论 5.3 p.28〕。de Rham 情形难得多的：定理 5.9 说 $D(\mathrm{Bun}_G)$ 作为 $\mathrm{LocSys}^{\mathrm{dR,Gest}}_{\hat G}$ 上的范畴层支撑在子空间 $\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}\hookrightarrow\mathrm{LocSys}^{\mathrm{dR,Gest}}_{\hat G}$ 上，等价地，$D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$ 的作用经过 Verdier 商分解〔SCH26 定理 5.9 p.32〕。这一步是分水岭：Betti 与 étale 的谱作用「本质上是形式废话」，de Rham 的谱作用用到了 Kac–Moody 局部化，因而是非平凡定理〔SCH26 注 2.9 p.17〕。三种强度还各有一句技术注脚：命题 5.8 说 $D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$ 满足 1-affine 性，这是把谱作用写成范畴层的前提〔SCH26 命题 5.8 p.31〕；注 5.10 解释 de Rham 情形为什么不能指望更强的结论——取 lisse 对象的函子不与基变换交换，所以「沿 $X^I$ 局部常值」这种精确刻画在 de Rham 没有对应物；注 5.11 则承认，至今不知道如何用生成元与关系把 $\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}$ 从 $\mathrm{LocSys}^{\mathrm{dR,Gest}}_{\hat G}$ 里切出来〔SCH26 注 5.10–5.11 p.32–33〕。

**第 6 步 · 投影子与 Frobenius 迹（§7–§8，p.35–40）**。注 7.1 造出 Beilinson 谱投影子 $P:D(\mathrm{Bun}_G)\to D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$，它是谱局部化的拉回，且不是包含的伴随〔SCH26 注 7.1 p.36〕。例 8.1 把范畴迹还原成循环 Bar 复形：对 $\mathcal{C}=D(A)$，$\mathrm{tr}(F\mid\mathcal{C})$ 由 $[\cdots\to A\otimes A\otimes A\to A\otimes A\to A]$ 计算〔SCH26 例 8.1 p.38〕。定理 8.2 是本章的枢纽：$\mathrm{tr}(\mathrm{Frob}\mid D_{\mathrm{Nilp}}(\mathrm{Bun}_G))\cong\mathcal{A}_c(\mathrm{Bun}_G(\mathbb{F}_q))$〔SCH26 定理 8.2 p.39〕。注 8.3 交代另一半：谱侧的 Frobenius 迹用 Gaitsgory–Rozenblyum 2017 的 IndCoh 机器算，直接得多〔SCH26 注 8.3 p.40〕。

**第 7 步 · Whittaker 层与 Langlands 函子（§9，p.40–45）**。粗 Langlands 函子 $L_G^{\mathrm{coarse}}:D_{\mathrm{Nilp}}(\mathrm{Bun}_G)\to D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$ 定义为谱作用的右伴随〔SCH26 定义 9.2 p.42〕；定理 9.3 说它存在唯一的保余极限提升 $L_G:D_{\mathrm{Nilp}}(\mathrm{Bun}_G)\to\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，且把紧对象送到最终余连通对象〔SCH26 定理 9.3 p.42〕。核心技术是几何 Casselman–Shalika：$D_{\mathrm{qc}}(*/\hat G)\to D^!(LU^{\Theta}\backslash^{\psi}\mathrm{Gr}^{\Theta}_G)$，$V\mapsto\mathrm{Sat}(V)\star\Delta$ 是范畴等价〔SCH26 定理 9.6 p.44〕，由此 $\mathrm{Whit}(G)\cong D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$，Poincaré 函子 ${\mathrm{Poinc}}_!$ 与之相容〔SCH26 推论 9.7 p.45〕。顺带说一句注 9.5 的技术背景：投影 $[\mathrm{Gr}_G]_D\to[*]_D$ 是 1-étale 但非 1-proper，所以层范畴层面拉回有好左伴随、没有好右伴随；正确的「层范畴」是把左伴随施于单位范畴层，得 $D^!(\mathrm{Gr}_G)=\mathrm{colim}_!D(\mathrm{Gr}_{G,\le\mu})$〔SCH26 注 9.5 p.43〕。这条注解释了为什么定理 9.6 的两侧都带 $!$：不是记号偏好，而是没有更好的选择。

**第 8 步 · Eisenstein 与第二伴随（§10，p.45–49）**。定理 10.1 断言常数项 $\mathrm{CT}^{P^-}_!$ 是 Eisenstein 函子 $\mathrm{Eis}^P_!$ 的右伴随，而且这条伴随关系在核的 $(\infty,2)$-范畴层面就成立〔SCH26 定理 10.1 p.47〕，来源是 Drinfeld–Gaitsgory 2016。注 10.2 解释为什么这一步逼出 $\mathrm{IndCoh}_{\mathrm{Nilp}}$：$\mathrm{Eis}^P_!$ 保紧对象，而 $D_{\mathrm{qc}}$ 上的谱对应物不保〔SCH26 注 10.2 p.48〕。秩归纳要求把 $G$ 的尖点部分与真 Levi 部分分开，第二伴随正是让「Eisenstein 生成」这句范畴陈述可用的函子性。

**第 9 步 · Kac–Moody 局部化与 opers（§11，p.49–52）**。定义 11.1 引入 $\mathrm{Op}^{\mathrm{monfree}}_{\hat G}$：形式圆盘上带平坦联络的 $\hat G$-丛（全平凡，由中心点处一个挠子决定）加去心圆盘上的 oper 结构〔SCH26 定义 11.1 p.50〕。定理 11.4 是五部曲中与第 II 篇对应的一步：临界水平 Kac–Moody 表示范畴 $\mathrm{KL}(G)_{\mathrm{crit}}$ 等价于 $\mathrm{IndCoh}^*(\mathrm{Op}^{\mathrm{monfree}}_{\hat G})_{\mathrm{Ran}}$，并与 $L_G$、$\mathrm{Loc}_G$、$\mathrm{Poinc}^{\mathrm{spec}}$ 构成交换图〔SCH26 定理 11.4 p.51〕。注 11.5 说明它的用法：给一个带 oper 结构的局部系统，就能造出 $\mathrm{Bun}_G$ 上一个 D-模，且它正是该系统的 Hecke 特征层〔SCH26 注 11.5 p.51〕。补一句注 11.2 的技术内容：映射 $f:*/LG\to*/(LG)_{\mathrm{dR}}$ 把 $f_{1\sharp}\mathbf{1}$ 变成 $*/(LG)_{\mathrm{dR}}$ 上的范畴层，其底范畴 $*/(LG)^{\wedge}$ 就是 Kac–Moody 表示；取球向量（$L^+G$-不变量）后得到 $D_{\mathrm{qc}}(*/(L^+G\subset LG)^{\wedge})$〔SCH26 注 11.2 p.50〕。这段交代了为什么第 9 步的「自守侧」是表示范畴而非层范畴：它本来就是 $\mathrm{Bun}_G$ 上 D-模的局部模型。

**第 10 步 · 尖点收口（§12，p.52–53）**。Eisenstein 侧（第 III 篇）与 Kac–Moody 侧（第 II、IV 篇）都已与谱侧相容，剩下常数项函子的核，即尖点部分。收口路线是：尖点函子 $\mathbb{L}^{\mathrm{cusp}}_G$ 保守（Færgeman–Raskin 2025）$\Rightarrow$ 左右伴随相同 $\Rightarrow$ 单子 $A_{\hat G}$ 自对偶 $\Rightarrow$ $A_{\hat G}$ 是局部系统 $\Rightarrow$ 由 BKS 的连通性得 $A_{\hat G}\cong\mathcal{O}$ 的若干拷贝 $\Rightarrow$ 重数一〔SCH26 §12 p.52–53〕。注 12.1 交代为什么把「处处重数一」化为「整体截面层重数一」：de Rham 情形 $\mathrm{LocSys}$ 的整体截面极少，只有后者适合在自守侧计算〔SCH26 注 12.1 p.53〕。

{{card:bzg/concept/spectral-action}}

三根支柱到这里就位了，值得单独点名，因为它们是「抽掉就塌」的三处。

**支柱一：Whittaker 层（最尖、最刚性）。** 它同时承担三件事——归一化（结构层 $\mapsto$ Whittaker 层）、几何 Casselman–Shalika（Whittaker 侧就是 $\mathrm{Rep}(\hat G)$ 侧）、保守性（Whittaker 系数为零则对象为零）。抽掉它，等价只能定义到相差自同构，尖点形式也没有可用的检测器。

**支柱二：Kac–Moody 局部化（唯一的构造来源）。** 它是「从谱数据造自守对象」的唯一一般程序，且只在 D-模设定存在〔SCH26 §2 p.19；BZ26 §5.5 p.25〕。抽掉它，「Galois $\to$ 自守」方向没有构造，秩归纳里「由 opers 生成」的那一半不存在。

**支柱三：谱作用与 $D_{\mathrm{Nilp}}$（把几何变成可计算函子）。** 抽掉它，Hecke 作用无法对角化，定理 2.2 与定理 8.2 的迹都不可算，整个「范畴做代数」的框架落空。

```mermaid
flowchart TD
    S1["1 数域 → 函数域<br/>问题 1.2 p.3；注 1.9 p.10"] --> S2["2 陈述猜想<br/>猜想 1.5 p.6；猜想 2.10 p.17"]
    S2 --> S3["3 自守侧范畴化 + 谱作用<br/>定理 2.2 p.12；定理 2.7 p.16"]
    S3 --> S4["4 选对子范畴<br/>定理 3.4 p.21"]
    S4 --> S5["5 谱作用的三种强度<br/>定理 5.1 p.26；推论 5.3 p.28；定理 5.9 p.32"]
    S5 --> S6["6 投影子 + Frobenius 迹<br/>注 7.1 p.36；例 8.1 p.38；定理 8.2 p.39"]
    S6 --> S7["7 Whittaker 与 L_G<br/>定义 9.2；定理 9.3、9.6；推论 9.7"]
    S7 --> S8["8 Eisenstein 第二伴随<br/>定理 10.1 p.47"]
    S8 --> S9["9 KM 局部化与 opers<br/>定义 11.1 p.50；定理 11.4 p.51"]
    S9 --> S10["10 尖点收口 §12 p.52–53"]
    P1["支柱一：Whittaker 层"] -.-> S7
    P2["支柱二：Kac–Moody 局部化"] -.-> S9
    P3["支柱三：谱作用 / D_Nilp"] -.-> S4
    P3 -.-> S5
```

图的读法：实线是依赖，虚线是三根支柱插入的位置。注意支柱三插了两次——它既是步 4 的判据（$D_{\mathrm{Nilp}}$ 的刻画），又是步 5 的对象（谱作用）；这不是重复，而是同一件事在两个层面的出现。另一点图上没有画：第 10 步之外还有一条回到第 2 步的边——对定理 2.12 取 Frobenius 迹得定理 1.7〔SCH26 §2 p.19〕，它经第 6 步的定理 8.2 落地。整条链因此是闭环，而非单向流水线；BZ26 把它形容为「包围并攻占」而不是「沿测地线直取」〔BZ26 §6 p.26〕。

### 3.3 自守侧层范畴与谱作用

结论先行：$D(\mathrm{Bun}_G)$ 能被「谱分解」，是因为它作为范畴自对偶，而且带一个交换代数的模结构；谱作用给出主定理的一半（自守 $\to$ Galois），另一半（Galois $\to$ 自守）才是 2024 年工作的重心。

先说自对偶。在核 $(\infty,2)$-范畴 $\mathcal{K}_D$ 中，$D(\mathrm{Bun}_G)$ 的对偶是它自己，自对偶数据由单位 $\Delta_!\mathbb{Q}_\ell:\mathbf{1}\to D(\mathrm{Bun}_G)\otimes_{\mathcal{K}_D}D(\mathrm{Bun}_G)$ 与余单位 $\pi_!\Delta^*$ 给出〔SCH26 §7 p.37〕。为什么光滑性就够：$\mathrm{Bun}_G$ 是光滑 Artin 叠，任何态射的 $f^*$ 与 $f^!$ 只差一个平移，Verdier 对偶直接把范畴送到自身的对偶，两种六函子形式化在紧对象层没有差别〔SCH26 注 3.3 p.21〕。这不是技术细节：没有自对偶，就定义不了范畴迹（第 6 步），也无法在 §12 对尖点函子取对偶。

再说谱作用。定理 2.7 给出 $D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})$ 在 $D(\mathrm{Bun}_G)$ 上的作用，并细化 Hecke 作用〔SCH26 定理 2.7 p.16〕。把它翻译成一句人话：每个自守层都沿谱叠分解，分解的「坐标」是 $\hat G$-局部系统。注 2.8 说得更准确——自守形式空间从 $\mathbb{T}$-模提升为 $\mathrm{LocSys}_{\hat G}$ 上的模，这已经是「自守 $\to$ Galois」方向〔SCH26 注 2.8 p.16〕。为什么只是「半壁」：它承诺「自守对象沿谱叠分解」，却不承诺「每个局部系统都出现、且出现的对象唯一」。后者需要反方向，即 Galois $\to$ 自守；历史上这一方向靠逐个参数构造（opers $\to$ Hecke 特征层），2024 年升级成「两个构造源生成整个范畴」。

强度是有层次的，这一点最容易被忽略。Betti 与 étale 情形，谱作用几乎由 Hecke 作用形式地给出〔SCH26 定理 5.1 p.26；推论 5.3 p.28〕；de Rham 情形，作用的存在需要 Kac–Moody 局部化，且只以「支撑性」的形式出现——$D(\mathrm{Bun}_G)$ 支撑在 $\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}$ 上〔SCH26 定理 5.9 p.32〕。这就是为什么整条证明最后落在 de Rham：它最难，但也最丰富——只有它同时拥有 D-模、opers 与 Kac–Moody 表示论。

还有一处微妙：严格成立谱分解的是子范畴 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$，不是整个 $D(\mathrm{Bun}_G)$〔SCH26 推论 5.3 p.28〕。这与 §2 里「把 $\mathrm{QCoh}$ 换成 $\mathrm{IndCoh}_{\mathrm{Nilp}}$」是同一件事的两面：陈述层面对应到 $\mathrm{IndCoh}_{\mathrm{Nilp}}$，证明层面则先把自守侧缩到 $D_{\mathrm{Nilp}}$。两侧的「削」是配套的。

把自对偶与谱作用放在一起看，$D(\mathrm{Bun}_G)$ 的行为确实像一个「范畴 Hilbert 空间」：自对偶给内积式的配对，谱作用给乘法算子，Hecke 算子就是这些乘法算子的一族可交换实现〔BZ26 §5.1 p.21〕。BZ26 用这个比喻解释为什么朴素谱侧必须换成 $\mathrm{IndCoh}$：非紧性与尖点增长条件让某些「特征向量」只能以广义函数的形式存在，而 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 正是「波前集幂零的广义函数」的范畴〔BZ26 §5.1 p.21–22〕。比喻之后严格地说：这不是定理，而是一条把三个技术选择（自对偶、$\mathrm{IndCoh}$、幂零支撑）串起来的启发式；把它当证明，就会犯 3.10 节末要点名的那个错误。

### 3.4 $D_{\mathrm{Nilp}}$ 与 ambidexterity

结论先行：主定理在 de Rham 情形定义在完整的 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$ 上；在 Betti/étale 情形，正确的自守范畴取 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$，这个子范畴有三种等价刻画；六函子形式化与 ambidexterity 的作用，是让这三种刻画可以互相翻译——把「几何条件」（奇异支撑）换成可计算的「Hecke 条件」（沿曲线局部常值）。

为什么 Betti/étale 情形缩小范畴不会漏掉对象，可以给一个直观理由（严格地说，这不构成证明）：Eisenstein 级数给出连续谱，若允许全 $D(\mathrm{Bun}_G)$，谱侧就必须承载连续族的「广义函数」，而 $\mathrm{QCoh}$ 只承载多项式型对象，两边不可能等价。定理 3.4 把该留的部分精确地切出来：$A\in D(\mathrm{Bun}_G)$ 满足以下三条之一（在 $p$ 对 $G$ 充分大且非挠时三者等价）——(1) 幂零奇异支撑，即奇异支撑落在 $T^*\mathrm{Bun}_G=\mathrm{Higgs}_G$ 的幂零锥（Hitchin 零纤维）里；(2) Hecke-lisse，即对所有 $V\in\mathrm{Rep}(\hat G)$，$T_V(A)\in D(\mathrm{Bun}_G\times X)$ 沿 $X$ 局部常值；(3) $A\in\mathrm{Ind}\,D(\mathrm{Bun}_G)^{\mathrm{prim}}$〔SCH26 定理 3.4 p.21〕。

三条各有用处。条件 (1) 是几何的，连接 Hitchin 系统与微局部理论；条件 (2) 是可算的，它只说 Hecke 作用没有在 $X$ 方向产生非平凡变化；条件 (3) 是形式的，prim 指在 $*$-拉回下稳定的对象，属于六函子形式化的语言。证明路线也不对称：(1)$\Rightarrow$(2) 用奇异支撑对光滑拉回与固有前推的良好性（Nadler–Yun 2019 的定理 5.2.1、6.1.1）；(3)$\Rightarrow$(2) 先用 Heyer–Mann 2024 的引理 4.4.18(ii) 把 prim 对象归约到紧对象，再用「固有 $X$ 上 prim $\iff$ 可对偶」（推论 4.5.18）把 $p_!(B\otimes T_V(A))$ 压成局部系统；(2)$\Rightarrow$(1) 则是 AGKRRV 2020b 的定理 14.4.4；(2)$\Rightarrow$(3) 要等第 6 步的投影子〔据 SCH26 定理 3.4 p.21 转述〕。

{{card:bzg/concept/indicoh-nilpotent-support}}

六函子形式化的角色常被误解。注 3.1–3.3 交代的是「用哪套约定」：作者选择 $(-^*, -_!)$ 而不是 AGKRRV 2020b 的 $(-^!, -_*)$，理由是前者与 D-模六函子相容；两套在紧对象层只差 Verdier 对偶，而 $\mathrm{Bun}_G$ 光滑，所以 $D(\mathrm{Bun}_G)$ 与选择无关〔SCH26 注 3.1–3.3 p.20–21〕。作者甚至自承对另一套「只有表面理解」——这句话值得记住：§3 读起来抽象，是因为形式化被当成黑箱用，真正要的是那三条刻画。

ambidexterity 一词在这里第一次出现，但它的用处在 §12。字面意思是「左右伴随同时存在且相同」；在 §3 它已经是条件 (3) 的技术基础（prim 的稳定性），在 §12 它是尖点收口的枢纽：尖点函子的左伴随与右伴随同构，才能把单子的平凡性化成可算的自对偶问题〔SCH26 §12 p.52；CL23 定理 16.8.1 p.81〕。最后给一个反例说明 (2)$\ne$(3)：Betti 情形下 $D_{\mathrm{Nilp}}$ 仍刻画 Hecke-lisse 层，却不蕴含 prim；玩具模型是 $S^1$ 上的 $D(*/\mathbb{Z})\subset D(S^1)$——$\mathbb{G}_m$ 的结构层是紧对象，但它的茎是无穷维的，不是 prim〔据 SCH26 §3 p.21 转述〕。为什么 Betti 与 étale 有这样的差别？至少可以指出一条线索（以下是一种直观解释）：Betti 情形下 BZN 隔离出的正确范畴正是 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$，它是 $D(\mathrm{Bun}_G)$ 的真全子范畴〔SCH26 §2 p.17；§3 p.22〕；在该子范畴上幂零奇异支撑与 Hecke-lisse 等价，故 Hecke-lisse 不再额外筛选，而 prim 是更强的有限性条件——$S^1$ 的例子说明，一个对象可以在每点都有无穷维茎却不违反 Hecke-lisse。étale 与 de Rham 情形多了 Frobenius 或 D-模结构，局部系统与茎的对应更紧，两条件才重新对上；定理 3.4 要求 $p$ 充分大且非挠，正是为了让 étale 的六函子形式化与 $\mathrm{Ind}\,D^{\mathrm{prim}}$ 的刻画能兼容。

### 3.5 Beilinson 谱投影子与 Frobenius 迹

结论先行：$P:D(\mathrm{Bun}_G)\to D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$ 是一个「谱局部化」，它既证明 $D_{\mathrm{Nilp}}$ 由 prim 对象归纳生成，又让范畴迹可算；由此定理 8.2 把 $\mathrm{tr}(\mathrm{Frob}\mid D_{\mathrm{Nilp}})$ 算成 $\mathcal{A}_c$，主定理才回到函数层面（定理 1.7）。

构造的骨架是：$D(\mathrm{Bun}_G)$ 是 $D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$ 上的模；沿 $i:\mathrm{LocSys}^{\mathrm{ét}}_{\hat G}\times_{\mathrm{Gest}(D(e))}[*]_D\hookrightarrow\mathrm{LocSys}^{\mathrm{ét,Gest}}_{\hat G}$ 把作用局部化，就得到 Hecke 局部化 $D(\mathrm{Bun}_G)^{\mathrm{Hecke}}$，它恰好是 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$；投影子定义为 $P:=i^*$〔SCH26 §7 p.35–36〕。$i$ 是 1-étale 且 1-proper（截断意义下），容许 $!$-函子性，$i^*$ 还有截面 $i_!$〔SCH26 命题 5.8 p.31〕。注 7.1 提醒不要把它想成开或闭浸入：$P$ 不是包含 $i_!$ 任一侧的伴随，应当把 $i$ 想成「局部闭，甚至更怪」〔SCH26 注 7.1 p.36〕。

投影子带来两个副产品。第一，自对偶性下降：$D(\mathrm{Bun}_G)$ 的自对偶数据经 $P$ 作用后给 $D_{\mathrm{Nilp}}$ 一个自对偶结构；包含 $D_{\mathrm{Nilp}}\subset D(\mathrm{Bun}_G)$ 保紧对象，结合 AGKRRV 2020b §4 得 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)=\mathrm{Ind}\,D(\mathrm{Bun}_G)^{\mathrm{prim}}$（Kuppel 2024）〔SCH26 §7 p.37〕。第二，「神奇自对偶」被解释了：prim 对象取伴随会得到一个反自等价，这正是自对偶的来源。第三，造 Hecke 特征层的通用配方：对一个 $\hat G$-局部系统 $\varphi$，用 $D_{\mathrm{qc}}(\mathrm{LocSys})$ 中的 $i_!$（摩天楼层）作用并投影到 $\varphi$ 的 Hecke 特征空间；作者提醒「并不清楚这样能否得到非零对象」〔SCH26 §7 p.37–38〕——这个提醒很重要，它说明投影子给的是「框架」，非零性要靠 §9 的 Whittaker 层来保证。

然后是迹。对称幺半范畴里对偶对象 $V$ 的自同态 $f$ 的迹是 $\mathbf{1}\to V\otimes V^*\xrightarrow{f\otimes\mathrm{id}}V\otimes V^*\to\mathbf{1}$；对可对偶可表现范畴 $\mathcal{C}$ 与自函子 $F$，范畴迹 $\mathrm{tr}(F\mid\mathcal{C})\in\mathrm{End}_{\mathrm{PrL}_e}(\mathbf{1})=D(e)$，紧生成蕴含可对偶（Efimov 2025 把 K-理论推广到这里）〔SCH26 §8 p.38〕。例 8.1 是最具体的计算：$\mathcal{C}=D(A)$ 时，迹由循环 Bar 复形 $[\cdots\to A\otimes A\otimes A\to A\otimes A\to A]$ 计算，微分是 $a\otimes b\mapsto ab-ba$、$a\otimes b\otimes c\mapsto ab\otimes c-a\otimes bc+ca\otimes b$；$F=\mathrm{id}$ 时这就是 Hochschild 同调。紧对象 $X$ 带上 $\alpha:X\to F(X)$ 给出迹里的一个类 $[X,\alpha]$，在几何情形它被送到 $x\mapsto\mathrm{tr}(\mathrm{Frob}_x\mid F_x)$〔SCH26 例 8.1 p.38〕。

{{card:glc/concept/categorical-trace}}

定理 8.2 就是这套机器的产出：$\mathrm{tr}(\mathrm{Frob}\mid D_{\mathrm{Nilp}}(\mathrm{Bun}_G))\cong\mathcal{A}_c(\mathrm{Bun}_G(\mathbb{F}_q))$〔SCH26 定理 8.2 p.39〕。证明分两半。容易的一半：$\mathrm{tr}(\mathrm{Frob}\mid D(\mathrm{Bun}_G))=\mathcal{A}_c(\mathrm{Bun}_G(\mathbb{F}_q))$，用自对偶数据与不动点 $\mathrm{Bun}_G^{\mathrm{Frob}=\mathrm{id}}=\mathrm{Bun}_G(\mathbb{F}_q)$ 即可。难的一半：由 prim 刻画，$D_{\mathrm{Nilp}}\to D(\mathrm{Bun}_G)$ 在 $\mathcal{K}_D$ 中有右伴随，于是诱导迹映射，要证它是同构；这用到 shtuka 上同调——需证 $\mathrm{tr}(\mathrm{Frob}\circ H_V\mid D(\mathrm{Bun}_G\times X^I))\in\mathrm{Ind}\,\mathrm{Lisse}(X)^{\otimes I}$，其中 $H_V$ 来自 Hecke 对应，它与 Frobenius 图像取纤维积恰好是 shtuka 空间（带 $I$ 条极点的 Frobenius 同构），而 Xue 2025 证明 shtuka 紧支撑上同调是 $X^I$ 上的 ind-lisse 层〔据 SCH26 定理 8.2 p.39 的证明提示转述〕。

{{card:glc/concept/frobenius-twisted-trace}}

为什么这一步不可省，一句话：定理 2.12 是范畴等价，定理 1.7 是向量空间同构；没有定理 8.2，「几何 Langlands 推出函数域 Langlands」这句话是空的。注 8.3 补充了另一半账：谱侧的 Frobenius 迹另有算法，用 Gaitsgory–Rozenblyum 2017 的 IndCoh 机器，比自守侧直接得多〔SCH26 注 8.3 p.40〕。

还有一个容易被跳过的点：投影子 $P$ 不是伴随，这不是缺陷而是信息。若 $i$ 是开或闭浸入，$i^*$ 会自动有左右伴随，$D_{\mathrm{Nilp}}$ 就会是 $D(\mathrm{Bun}_G)$ 的「直和项」；但实际情形更像局部闭，$P$ 只保余极限、不保极限，于是 $D_{\mathrm{Nilp}}$ 的补集不是另一个子范畴，而是必须以 $\mathrm{IndCoh}$ 的方式「重整化」进来。这正是 §2 里「等价不是 $\mathrm{QCoh}$ 而是 $\mathrm{IndCoh}_{\mathrm{Nilp}}$」在证明内部的回声：两边都必须做重整化，只不过一边在谱侧、一边在自守侧。

### 3.6 Whittaker 层与 Langlands 函子

结论先行：Whittaker 层是把「归一化」从一个约定变成定理的关键对象；几何 Casselman–Shalika 定理说 Whittaker 侧就是 $\mathrm{Rep}(\hat G)$ 侧，Langlands 函子因此在紧对象上被唯一钉死。

构造可以写得相当具体。取 $\Theta$ 为 $\Omega_X$ 的平方根，用 $2\rho(\Theta)$ 扭 Borel 得 $B^{\Theta}$ 与单幂根 $U^{\Theta}$；各单根投影 $U^{\Theta}\to\Omega_X$ 求和得 $\psi:U^{\Theta}\to\Omega_X$，过分类空间并用 Serre 对偶 $H^1(X,\Omega_X)=k$ 得 $\psi:\mathrm{Bun}_{U^{\Theta}}\to\mathbb{A}^1$。取 $\mathbb{A}^1$ 上的指数局部系统 $\exp$（D-模里是方程 $\partial_t f=f$ 的解；étale 里是 Artin–Schreier 层），Whittaker 层定义为 $\mathcal{W}_\psi=p_!\psi^*\exp\in D(\mathrm{Bun}_G)$〔SCH26 §9 p.41〕。注 9.1 说它不依赖 $\psi$ 的系数与 $\exp$ 的选取〔SCH26 注 9.1 p.41〕。Betti 情形没有指数局部系统，需添入野 Betti 层（Scholze 2025）或指数动机（Fresán–Jossen 2025）——这是「三版本等价」要付的代价之一。为什么 Betti 要付这个代价：$\mathbb{A}^1$ 上没有非平凡的有限秩局部系统，指数映射在 Betti 世界里根本不存在；D-模与 étale 情形则有 $\exp$（后者是 Artin–Schreier 层）。这正是第 I 篇要证四版本等价的技术原因之一——每个版本都有自己缺的东西，而缺口不能互相替代。

一个真正算得出来的例子：$G=\mathrm{SL}_2$ 时，$\mathrm{Bun}_{U^{\Theta}}$ 分类扩张 $0\to\Theta\to E\to\Theta^{-1}\to0$，扩张类落在 $H^1(X,\Theta^2)=k$；$g\ge2$ 时 $\Theta$ 丰沛，滤过被迫是 Harder–Narasimhan 滤过，于是 $p:\mathrm{Bun}_{U^{\Theta}}\to\mathrm{Bun}_G$ 经 $\mathrm{Bun}_{U^{\Theta}}/T\to\mathrm{Bun}_G$ 分解，第二段是局部闭浸入〔SCH26 §9 p.41–42〕。这就是「$g\ge2$ 时 Whittaker 层极其显式」的确切含义，也是 §12 能算出 $\mathrm{End}(\mathcal{W}_i)=k$ 的原因。

{{card:glc/concept/whittaker-conservativity}}

Langlands 函子的构造是「先取右伴随、再提升」。粗函子 $L_G^{\mathrm{coarse}}$ 是谱作用的右伴随〔SCH26 定义 9.2 p.42〕；定理 9.3 断言存在唯一的保余极限提升 $L_G:D_{\mathrm{Nilp}}(\mathrm{Bun}_G)\to\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$，使 $L_G^{\mathrm{coarse}}=\Psi\circ L_G$（$\Psi$ 是遗忘函子），并把紧对象送到最终余连通对象〔SCH26 定理 9.3 p.42〕。为什么唯一：所有函子保余极限，故由紧对象决定；而 $\Psi$ 在紧对象的像上是等价，提升只能有一个〔SCH26 注 9.4 p.42〕。这一步把「等价」从陈述变成「唯一确定的函子」，刚性来自归一化。归一化之所以有这种刚性，是因为 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 紧生成，而 $D_{\mathrm{Nilp}}$ 的紧对象在 $L_G^{\mathrm{coarse}}$ 下的像「最终余连通」——两者相差的只是无穷连通的误差项，不影响紧对象之间的映射。换句话说，定理 9.3 的证明不需要构造 $L_G$，只需要验证粗函子在紧对象上「落对了位置」；构造的活由 Whittaker 层与几何 Casselman–Shalika 干。这也是为什么第 7 步的标题是「Whittaker 层与 Langlands 函子」：函数的存在性由抽象论证保证，唯一性由归一化钉死，而可计算性由 Whittaker 层提供。

几何 Casselman–Shalika 是技术核心。定理 9.6 说 $D_{\mathrm{qc}}(*/\hat G)\to D^!(LU^{\Theta}\backslash^{\psi}\mathrm{Gr}^{\Theta}_G)$、$V\mapsto\mathrm{Sat}(V)\star\Delta$ 是范畴等价〔SCH26 定理 9.6 p.44〕；局部上它来自 Iwasawa 分解 $LG=LB\cdot L^+G$ 给出的分层，只有支配的 $\mu$ 的层片承载 $\psi$-等变层，而 $\mu=0$ 给出基对象 $\Delta$〔据 SCH26 §9 p.43–44 转述〕。推论 9.7 把它整体化：$\mathrm{Whit}(G):=\mathrm{colim}_I D^!(LU^{\Theta}\backslash^{\psi}\mathrm{Gr}^{\Theta}_{G,X^I})$，则 $D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$ 作用其上且 $\Delta$ 给出等价 $\mathrm{Whit}(G)\cong D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$；Poincaré 函子 ${\mathrm{Poinc}}_!:\mathrm{Whit}(G)\to D(\mathrm{Bun}_G)$ 是 $D_{\mathrm{qc}}(*/\hat G)_{\mathrm{Ran}}$-线性的，等于 $A\mapsto A\star\mathcal{W}_\psi$〔SCH26 推论 9.7 p.45〕。

{{card:glc/concept/whittaker-equivalence}}

这一步的意义可以用 CL23 的说法概括：几何 Casselman–Shalika 等价对齐了 Whittaker 与 $\mathrm{Rep}(\hat G)$，而 FLE 对齐了 Kac–Moody 与 opers——两个「巧合」构成证明的两条腿〔CL23 §16 p.76–83〕。BZ26 的比喻更形象：$\delta_0$ 的 Fourier 变换是常数函数 $1$；非阿贝尔情形里「白光」由 Whittaker 周期扮演，而归一化就是把 $\mathcal{W}$ 送到 $\mathcal{O}_{\mathrm{LocSys}}$〔BZ26 §5.4 p.23–24〕。保守性（Færgeman–Raskin 2025）也在这里登场：Whittaker 系数函子在温和部分上保守，即系数全为零则对象为零〔SCH26 §12 p.52；CL23 定理 16.7.1 p.81〕。它是 §12 的引擎，本节先记下，第 3.9 节再用。

### 3.7 Eisenstein 与第二伴随

结论先行：Eisenstein 级数是「从真 Levi 造 $G$ 上对象」的唯一函子性构造，第二伴随定理说它的常数项对偶恰好是右伴随；这把秩归纳从一句口号变成可用的归纳假设，也第二次解释了为什么必须用 $\mathrm{IndCoh}_{\mathrm{Nilp}}$。

经典对照值得先摆出来。上半平面上的 Eisenstein 级数有两种写法：$\sum_{\gamma\in\mathrm{SL}_2(\mathbb{Z})/B(\mathbb{Z})}\mathrm{Im}(\gamma\tau)^s$，或从 $T(\mathbb{Z})\backslash T(\mathbb{R})/\{\pm1\}\cong\mathbb{R}_{>0}$ 上的函数 $y\mapsto|y|^s$ 拉到 Borel 对应再沿纤维求和。叠论版本把「沿纤维求和」写成 $!$-前推：$\mathrm{Eis}_!=q_!p^*$，常数项 $\mathrm{CT}_!=p_!q^*$，其中 $p:\mathrm{Bun}_B\to\mathrm{Bun}_G$、$q:\mathrm{Bun}_B\to\mathrm{Bun}_T$；一般 Levi $M$ 同理〔SCH26 §10 p.46〕。两个函子互为伴随并不是形式废话：它的单位与余单位要用 Bruhat 胞与 Vinberg 幺半群显式构造。

定理 10.1 是这一步的主定理：$\mathrm{CT}^{P^-}_!$ 是 $\mathrm{Eis}^P_!$ 的右伴随，而且这条伴随关系在核的 $(\infty,2)$-范畴层面就成立〔SCH26 定理 10.1 p.47〕，来源是 Drinfeld–Gaitsgory 2016。单位来自核映射 $\Delta_{\mathrm{Bun}_M,!}\mathbf{1}\to f_!\mathbf{1}$，其中 $f:\mathrm{Bun}_P\times_{\mathrm{Bun}_G}\mathrm{Bun}_{P^-}\to\mathrm{Bun}_M\times\mathrm{Bun}_M$；它又来自开 Bruhat 胞 $*/M\hookrightarrow*/P\times_{*/G}*/P^-$ 诱导的开嵌入 $j:\mathrm{Bun}_M\to\mathrm{Bun}_P\times_{\mathrm{Bun}_G}\mathrm{Bun}_{P^-}$，把 $f_!$ 作用于 $j_!\mathbf{1}\to\mathbf{1}$。余单位则用 $\mathbb{A}^1/\mathbb{G}_m$ 上的一族 $\tilde G$（一般纤维 $G$、特殊纤维 $P\times_MP^-$，也来自 Vinberg 幺半群）作双曲局部化〔据 SCH26 §10 p.46–47 转述〕。

与 Hecke 作用的相容性是第 III 篇的内容。自守侧 Eisenstein 与谱侧 Eisenstein 在 Langlands 函子下差一个扭才交换，而第 III 篇的主要定理说，取右伴随后的图表确实交换；证明用 Whittaker 范畴对谱作用的描述，加几何 Casselman–Shalika 与常数项相容，最后归结到 Kac–Moody 局部化〔SCH26 §10 p.48；CL23 §16 p.77–80〕。CL23 把这条写成方形 (16.1) 与常数项方形 (16.2)，并指出 CT 侧要用 Kac–Moody–Whittaker 对偶〔CL23 §16 p.79〕。CL23 把这个机制写得更细：引理 16.3.1 造出一个幂零核 $H_1\to H_2$ 及其 Ran 版本 $\mathrm{Ran}_{x,c}$ 与对合 $\mathrm{inv}^+$，用它们把 Eisenstein 与常数项的复合化成半无限范畴 $\mathrm{SI}_{P^-}\simeq\mathrm{QCoh}^!(\cdots)$ 上的恒等（即 (16.4) 式）〔CL23 §16 p.79〕；常数项一侧则用 Kac–Moody–Whittaker 对偶：$\mathrm{KL}_{G,\mathrm{crit}}\simeq\mathrm{IndCoh}(\mathrm{Op}^{\mathrm{unr}}_{\hat G})$、$\mathrm{KL}_{M,\mathrm{crit}}\simeq\mathrm{IndCoh}(\mathrm{Op}^{\mathrm{unr}}_{\hat M})$，局部函子 $r_P^{\mathrm{KM}}:M\mapsto C^{\infty/2}(\mathfrak{u}((t)),M)$ 的谱对应物由 $\mathrm{SI}_{P^-}^{\mathrm{spec}}$ 的单位对象给出〔CL23 §16 p.78–79〕。

{{card:glc/concept/eisenstein-compatibility}}

{{card:glc/concept/eisenstein-reduction}}

注 10.2 是「为什么需要 $\mathrm{IndCoh}_{\mathrm{Nilp}}$」在证明层面的第二个答案：$\mathrm{Eis}^P_!$ 保紧对象，而 $D_{\mathrm{qc}}$ 上的谱对应物不保（真前推保凝聚复形但不保完美复形）；此时奇异支撑的方向必须沿 $P$ 的单幂根幂零，于是目标范畴只能是 $\mathrm{IndCoh}_{\mathrm{Nilp}}$〔SCH26 注 10.2 p.48〕。§2 讲的是陈述为什么需要它，这里讲的是证明为什么绕不开它——两处理由不同，但指向同一件事。

归纳的用法是这样的：设真 Levi 子群上的 Langlands 等价已成立，则 $L_G$ 在 Eisenstein 生成的子范畴上是等价〔CL23 (16.5) p.80〕；于是整体问题归约到尖点部分。这一句看起来是标准归纳，实际上是整条证明的分水岭：它把「一般 $G$」化成了「尖点 + 真 Levi」，从而把全部困难压进 §12 的一小段。

### 3.8 Kac–Moody 局部化与 opers

结论先行：定理 11.4 把临界水平的 Kac–Moody 表示范畴等同于去心圆盘上 opers 的 $\mathrm{IndCoh}$，并让它与 Langlands 函子交换；这是「从谱数据造自守对象」的唯一一般程序，也就是 Galois $\to$ 自守方向的引擎。

先说 oper 是什么。粗略地说，一个 $\hat G$-oper 是 de Rham $\hat G$-局部系统，连同把底层 $\hat G$-丛约化到 $\hat U^{\Theta}$ 的结构，使得联络在 $\hat T$-丛上有典范形状〔SCH26 §11 p.50〕。$G=\mathrm{SL}_2$ 时它可以写成显式的东西：$E$ 是扩张 $0\to\Theta\to E\to\Theta^{-1}\to0$，联络诱导 $\Theta\to\Theta^{-1}\otimes\Omega^1=\Theta$ 的恒等映射；局部取 $E=\Theta^{-1}\oplus\Theta$ 的平凡化，联络形如 $\partial_t+\begin{pmatrix}0&1\\ q(t)&0\end{pmatrix}$，$q$ 是一个二次微分（这是把 Beilinson–Drinfeld 的标准局部形式按上述 $\Theta$-扭写出来的计算，不是 SCH26 的原文）。于是「opers」不是抽象概念，而是「带循环向量的联络」——$q$ 就是那个循环向量。

定义 11.1 把 oper 搬到形式圆盘上：$\mathrm{Op}^{\mathrm{monfree}}_{\hat G}$ 由形式圆盘 $\mathrm{Spec}(k[[t]])$ 上带平坦联络的 $\hat G$-丛与去心圆盘 $\mathrm{Spec}(k((t)))$ 上的 oper 结构组成〔SCH26 定义 11.1 p.50〕。形式圆盘上带平坦联络的 $\hat G$-丛全都平凡，由中心点处一个 $\hat G$-挠子给出；但这个叠在 Ind/Pro 意义下极度无限型，谱侧范畴必须取 $\mathrm{IndCoh}^*$，其正确 IndCoh 定义本身不平凡。自守侧的对偶物是临界层 Kac–Moody 表示 $\mathrm{KL}(G)$；有限维类比对 $*/\hat G$ 上的 $\mathrm{QCoh}$，Kac–Moody 用 $*/(LG)^{\wedge}$，而球向量（$L^+G$-不变量）给出 $D_{\mathrm{qc}}(*/(L^+G\subset LG)^{\wedge})$〔SCH26 注 11.2 p.50〕。

{{card:bzg/concept/kac-moody-opers}}

定理 11.4 是五部曲里第 II 篇的落点：$\mathrm{KL}(G)_{\mathrm{crit}}\xrightarrow{\ \mathrm{FLE}_G\ }\mathrm{IndCoh}^*(\mathrm{Op}^{\mathrm{monfree}}_{\hat G})_{\mathrm{Ran}}$ 是等价，且与 $L_G$、$\mathrm{Loc}_G$、$\mathrm{Poinc}^{\mathrm{spec}}$ 构成交换图〔SCH26 定理 11.4 p.51〕。它的来源是 ABCCFGLRR 2024 的定理 0.1.2（该编号见 SCH26 定理 11.4 的归属说明），建立在 Feigin–Frenkel 1992 与 Beilinson–Drinfeld 1996 之上；CL23 的定理 15.2.1 是它的非 Ran 版本〔CL23 定理 15.2.1 p.73〕。注 11.3 给出这条等价的正确读法：几何局部 Langlands 应当是 $(\infty,2)$-等价，把 $*/(LG)_{\mathrm{dR}}$ 上的范畴层与去心圆盘上 $\hat G$-局部系统叠上的 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 版拟凝聚范畴层对应，表示对应局部 opers 叠上的层范畴，取球向量对应「无单值 opers」〔SCH26 注 11.3 p.50〕。

{{card:glc/concept/factorization-fle}}

用法由注 11.5 给出：给一个带 oper 结构的 $\hat G$-局部系统，在右下角造出对象，用 FLE 搬回自守侧，再用 $\mathrm{Loc}_G$ 落到 $\mathrm{Bun}_G$ 上，得到的 D-模正是该局部系统的 Hecke 特征层〔SCH26 注 11.5 p.51〕。这就是「构造整体自守对象的程序」——一句话概括第 9 步的全部作用。

为什么不可替代，BZ26 说得很清楚：这个操作涉及不能积分到群的表示（例如 $\mathfrak{g}$ 作用在 $U\mathfrak{g}$ 上），因此只在 D-模设定存在，拓扑世界没有对应物；物理上它依赖复结构，是共形场论而非拓扑场论〔BZ26 §5.5 p.25〕。这句话对全节都有约束力：它也解释了为什么 §4 的物理图像可以解释「为什么该有这个对应」，却不能替代这里任何一步——物理侧没有 Kac–Moody 局部化这种东西。顺带一提 Feigin–Frenkel：临界水平 Kac–Moody 代数的中心同构于 opers 上的函数，这就是「表示论参数 = Langlands 参数」的来源。再补一句 Drinfeld–Sokolov 约化，因为它是 FLE 证明里的具体计算：$\Psi(M)=C^{\infty/2}(\mathfrak{n}((t)),M\otimes k_\chi)$ 把临界表示送到 $\mathrm{IndCoh}(\mathrm{Op}^{\mathrm{unr}}_{\hat G})$，对 Frenkel–Gaitsgory 的阿贝尔 t-结构它是 t-正合的，并与球面几何 Satake 相容；Whittaker 版则给出 $\hat{\mathfrak{g}}_{\mathrm{crit}}$-$\mathrm{Mod}^{\mathrm{Whit}}\simeq\mathrm{IndCoh}(\mathrm{Op}_{\hat G}(D^\times))$〔CL23 定理 15.2.1 p.73〕。另有一个常被引用的数值检查：把水平写成 $\kappa=\kappa_{G,\mathrm{crit}}+c\,\kappa_{\mathrm{Kil},G}$，则对偶水平是 $\check\kappa=\kappa_{\hat G,\mathrm{crit}}+c^{-1}\kappa_{\mathrm{Kil},\hat G}$，$c\to0$ 的边界值正是临界 FLE 的参数〔CL23 §15.4 p.74〕。这条公式说明「临界」不是人为选点，而是对偶下的不动边界。

### 3.9 尖点收口与重数一定理

结论先行：到 §12 时，Eisenstein 方向与 Kac–Moody 方向都已与谱侧相容，唯一剩下的问题是尖点部分；它被归约成「某个完美复形 $A_{\hat G}$ 是不是结构层」的刚性计算，再由 Færgeman–Raskin 的保守性与 BKS 的连通性解决。

设定先写清楚。尖点函子是 $\mathbb{L}^{\mathrm{cusp}}_G:D(\mathrm{Bun}_G)\otimes_{D_{\mathrm{qc}}(\mathrm{LocSys}_{\hat G})}D_{\mathrm{qc}}(\mathrm{LocSys}^{\mathrm{irred}}_{\hat G})\to D_{\mathrm{qc}}(\mathrm{LocSys}^{\mathrm{irred}}_{\hat G})$，即把自守侧张量到不可约局部系统的开子空间上〔SCH26 §12 p.52〕。Eisenstein 部分已由第 III、IV 篇处理，剩下的是常数项函子的核——这正是「尖点」的函子化定义。

收口是一条四步链。第一步：证 $\mathbb{L}^{\mathrm{cusp}}_G$ 有左伴随 $(\mathbb{L}^{\mathrm{cusp}}_G)^L$ 与右伴随 $(\mathbb{L}^{\mathrm{cusp}}_G)^R$ 且两者同构。源与靶都自对偶，故对偶函子反向；只要证它「差同一扭」既是左也是右伴随——与 Whittaker 系数相容给出右伴随，与 Kac–Moody 局部化相容给出左伴随〔SCH26 §12 p.52；CL23 定理 16.8.1 p.81〕。第二步：只需证 $\mathbb{L}^{\mathrm{cusp}}_G\circ(\mathbb{L}^{\mathrm{cusp}}_G)^R\cong\mathrm{id}$。由 $D_{\mathrm{qc}}(\mathrm{LocSys}^{\mathrm{irred}})$-线性且有左伴随，这个复合由与某完美复形 $A_{\hat G}$ 张量给出；问题化成 $A_{\hat G}\cong\mathcal{O}$。第三步：由与 Kac–Moody 局部化的联系，$A_{\hat G}$ 由 oper 结构空间的同调给出；已证 $A_{\hat G}$ 连通、$H^0$ 以一般 oper 结构空间的连通分支自由生成；左右伴随相同给出 $A_{\hat G}$ 自对偶，连通性把它压成 $0$ 次向量丛，带联络则压成 $\mathrm{LocSys}^{\mathrm{irred}}_{\hat G}$ 上的局部系统〔SCH26 §12 p.52–53〕。第四步：BKS 2022 断言经典群的一般 oper 结构空间非空连通，于是覆盖平凡、$A_{\hat G}\cong\mathcal{O}^{\oplus n}$；数值秩 $n=1$ 由 $\Gamma(\mathrm{LocSys}_{\hat G},\mathcal{O})=k$、$\Gamma(\mathrm{LocSys}_{\hat G},A_G)\cong\mathrm{End}(\mathcal{W}_i)$ 与 $\mathrm{End}(\mathcal{W}_i)=k$ 得到〔CL23 §16 p.82–83；注 16.9.2 p.82〕。

{{card:glc/concept/double-adjunction}}

{{card:glc/concept/cuspidal-conservativity}}

核心输入是 Færgeman–Raskin 2025 的保守性（「尖点形式自动缓增」）。它的证明大意是：Whittaker 系数等于 $T^*\mathrm{Bun}_G$ 在正则幂零轨道处的微茎（精确版见 Nadler–Taylor 2025），而层论微局部性质说缓增层在该处的微茎消失则完全消失；可归约到受限变差部分，即幂零奇异支撑层，于是微茎消失给出更强的支撑约束，与缓增性矛盾〔据 SCH26 §12 p.52 转述〕。这条定理的分量在 SCH26 里被列为三要素之一〔SCH26 注 2.13 p.19〕：没有它，尖点函子的保守性没有着落，「重数一」也就无从谈起。

{{card:glc/concept/km-whittaker-duality}}

注 12.1 是本节最值得记住的技术判断：de Rham 情形 $\mathrm{LocSys}$ 只有极少的整体截面，于是把「处处重数一」化为「整体截面层重数一」；只有后者适合在自守侧计算〔SCH26 注 12.1 p.53〕。与算术 Langlands 的对照也在这里：算术中尖点形式及其 $L$-参数构成离散谱，几何中即便不可约 $\hat G$-局部系统的轨迹也连通、构成连续族，正是这种「连续谱」结构使插值论证可行〔SCH26 注 2.13 p.19〕。

数值秩那一步有一个值得点名的「巧合」：几何 Casselman–Shalika 等价对齐了 Whittaker 与 $\mathrm{Rep}(\hat G)$，FLE 对齐了 Kac–Moody 与 opers；两条腿在 §12 合并成一次初等计算——在 Drinfeld 紧化的开分层 $\mathring A_{\min}\simeq\mathbb{G}_m^{r(G)}\times BU_i$ 上，$\mathcal{W}_i$ 限制为洁净指数对象 $\chi_{\mathrm{glob}}^! E$，$BU_i$ 只贡献单位对象，于是 $\mathrm{End}(\mathcal{W}_i)=k$ 归约成 $\mathbb{G}_m^{r(G)}$ 上的初等计算〔CL23 §16 p.82–83〕。还有一类情形必须点明：上面的论证一般在 $g\ge2$ 且排除 $g=2,G=A_1$ 的范围内进行，例外情形与「其余尖点部分」可以手工处理；中心不连通时结论本质相同，只需在 $A_{\hat G}$ 上加一个额外的扭〔据 SCH26 §12 p.53 转述〕。换句话说，尖点收口不是一条对所有 $G$ 一视同仁的论证，而是「一般情形用连通性、例外情形用手算」的两段式；它被放在最后，是因为前面所有部件必须先到位，手算才有对象可算。

至此特征 $0$ 的定理 2.11 完成；特征 $p$ 的定理 2.12 再由把曲线提升到 $W(k)$ 上的退化论证得到〔SCH26 定理 2.11–2.12 p.18〕。

### 3.10 旧 Laumon–FGV 路线与证明边界矩阵

结论先行：2024 年路线与 1987–2001 年路线不是同一条路的不同技术版本，而是目标不同——旧路线逐个局部系统造特征层，新路线整体证范畴等价；因此新路线能处理旧路线结构上够不到的参数，而旧路线的工具（opers、Whittaker 周期）被吸收为三根支柱中的两根。

旧路线的成绩单要先摆正。Drinfeld 1983 构造了 $\mathrm{Bun}_G$ 上的 $\ell$-进层，再经层–函数字典取迹，这是几何 Langlands 的起点〔SCH26 §1 p.9–10〕。Laumon 1987 处理了函数域版，并且已经预见「必须取带幂零奇异支撑的层」〔SCH26 §2 p.12〕。Frenkel–Gaitsgory–Vilonen 2001 对 $\mathrm{GL}(n)$ 构造了 Hecke 特征层〔BZ26 p.2〕。Beilinson–Drinfeld 1996 用 Kac–Moody 局部化从 opers 写出显式 D-模，并证明它们是特征层、特征值为对应 oper〔BZ26 §5.5 p.25；SCH26 §2 p.19〕。值得强调的是 Beilinson–Drinfeld 的贡献不是「又造了一批特征层」，而是给出了一个从 opers 到 D-模的函子式配方（Whittaker 化加 Kac–Moody 局部化），这正是第 9 步定理 11.4 的前身〔SCH26 注 11.5 p.51；BZ26 §5.5 p.25〕。旧路线缺的不是构造，而是「生成的完备性」：它没有说明这样造出的对象是否张成整个范畴。

旧路线卡在哪，可以列三条（编者按：以下是对上述文献路线的综合判断，非原文论断）。第一，opers 只是 $\mathrm{LocSys}$ 的半维子簇：任一不可约局部系统只在有限多点外有 oper 结构（$\mathrm{GL}_n$ 是 Deligne 的经典结果，一般情形见 Ari16），而选择空间对经典群可缩（BKS22）——但这些是「造点」，不是「造函子」。第二，逐点构造给不出函子性与归一化，也无法证明「所有对象都被生成」；它只能对参数空间的一个子集交作业。第三，一般 $G$、非不可约参数、正特征与分歧情形没有统一处理，每个情形都要另起炉灶。

新路线的三个差别正好对应三条卡点。目标改成范畴等价，于是必须先选定 $D_{\mathrm{Nilp}}$ 并证明谱作用；生成方式改成「两个构造源生成整个范畴」（Eisenstein 加 Kac–Moody 局部化），而不是逐个参数造；收口改成「保守性 + 双伴随 + 连通性」的刚性论证，不再构造对象。这也是为什么第 3.1 节的依赖表里，II 与 III 的页数占了四分之三：它们补的正是旧路线缺的「函子性」与「生成性」。

把证明的边界排成矩阵，比任何文字都清楚：

| 情形 | 状态 | 结果 / 障碍 | 依据 |
|---|---|---|---|
| 特征 $0$，de Rham | 已证 | $D(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ | 〔SCH26 定理 2.11 p.18〕 |
| 特征 $0$，Betti / étale | 已证 | 由第 I 篇的四版本等价归到 de Rham | 〔SCH26 定理 2.11 p.18；GLC I 定理 3.5.6〕 |
| 特征 $p$，$p$ 充分大且非挠 | 已证，但带 $\mathrm{LocSys}'$ | 开闭子叠上的等价 | 〔SCH26 定理 2.12 p.18〕 |
| $\mathrm{LocSys}'=\mathrm{LocSys}$ | 未知 | 仅 $G=\mathrm{SL}_n$ 已知 | 〔SCH26 §2 p.18〕 |
| 数域 | 完全开放 | 策略在第一步失效，无 $X_{\overline{\mathbb{F}}_q}$ 的类比 | 〔SCH26 注 1.9 p.10〕 |
| 分歧（ramified） | 开放 | 五部曲与 CL23 都只处理非分歧 | 〔BZ26 §6.0.1 p.26〕 |
| 局部（loop group） | 开放 | 五部曲不含；第 II 篇只把 Kac–Moody 局部化当工具 | 〔CL23 猜想 1.4.1 p.10〕 |
| 量子 | 开放 | 只在 $\kappa$ 公式层面有形式陈述 | 〔CL23 猜想 1.5.1 p.11；CL23 §15.4 p.74〕 |
| Dolbeault | 一般位置已证，整体开放 | 一般位置由 DP12（Donagi–Pantev 2012）处理 | 〔BZ26 §4.1 p.18；§6.0.4 p.27〕 |
| 数域局部 / $p$ 进 | 另立框架 | Fargues–Fontaine 曲线上的解释 | 〔SCH26 注 2.13 p.19〕 |

{{card:glc/concept/hecke-eigensheaf-oper}}

三处「先信一次」的外部输入要分清性质。其一，五部曲整体（定理 2.11 与定理 2.12）本身：对读者而言它是结论级的大定理，本文只能给轮廓，它的证明就是 II–V 那 900 余页。其二，Færgeman–Raskin 2025 的保守性（JAMS 38(4) 919–995）：这是输入级的，§12 的尖点收口直接引用〔SCH26 §12 p.52〕。其三，ABCCFGLRR 2024 的定理 0.1.2（FLE 与 Kac–Moody 局部化）：也是输入级的，第 9 步与第 10 步的构造都从它出发〔SCH26 定理 11.4 p.51〕。

必须强调：这不是条件性证明。三处输入都是已发表或已张贴的定理，它们的证明不在五部曲正文里，但不构成假设。把它们称「先信一次」，只是说综述读者无法在阅读本节时复核它们——这与「假设黎曼猜想」性质完全不同。另一方面，定理 2.12 的语境也常被误读：它只说存在开闭子叠 $\mathrm{LocSys}'$ 使等价成立，并没说 $\mathrm{LocSys}'=\mathrm{LocSys}$；后者的已知情形只有 $\mathrm{SL}_n$〔SCH26 §2 p.18〕。混合特征下 étale 奇异支撑理论的微妙之处，正是 $\mathrm{LocSys}'$ 出现的原因〔SCH26 注 2.13 p.19〕。

读矩阵要横竖两个方向看。横着看，同一行里「特征 $0$」与「特征 $p$」不是并列的两套证明：后者是把曲线提升到 $W(k)$、用一般纤维的结果退化得到的〔SCH26 定理 2.12 p.18〕。竖着看，每一行的障碍性质不同——数域的障碍是「没有几何对象」，分歧的障碍是「局部系统在穿孔处带单值」，局部的障碍是「群是圈群、范畴是表示范畴而非层范畴」，量子的障碍是「水平不再取临界值，对偶群与水平同时变化」。把障碍分类比把结论分类有用，因为前者告诉你下一步该造什么机器。

### 3.11 小结与接口

三句话总结本节。第一，证明是一台范畴机器：选定 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$、对角化 Hecke 作用、用 Eisenstein 与 Kac–Moody 两个构造源生成整个范畴，最后在尖点处用「保守性 + 双伴随 + 连通性」收口。第二，三根支柱各有不可替代的位置：Whittaker 层提供归一化与检测器，Kac–Moody 局部化提供唯一的构造，谱作用与 $D_{\mathrm{Nilp}}$ 提供可计算性；三处外部输入（五部曲整体、Færgeman–Raskin 2025、ABCCFGLRR 2024）性质各异，但都不是假设。第三，证明的形状比任何单个定理编号都稳定：从数域的失效（注 1.9）到尖点的收口（注 12.1），十步地图解释的不是「谁先谁后」，而是「没有这一步，下一步的输入从哪来」。

如果只记一件事，记这个：证明的每一步都在把「几何问题」换成「可计算的函子问题」——奇异支撑换成 Hecke-lisse，谱作用换成右伴随，Eisenstein 换成第二伴随，opers 换成 Kac–Moody 表示，最后的重数一换成一次 $\mathrm{End}(\mathcal{W}_i)$ 的计算。这条「换」的链条就是 §3 的全部内容；至于每一步换得对不对，读者可以按 3.2 的十步逐条回到原文核对。

给下一节的接口只有一句：证明讲完了，物理侧要回答的是另一件事——为什么物理学家在 2006 年就猜到了它。§4 从 Kapustin–Witten 的电磁对偶与 Hitchin 系统的镜像对称出发，说明几何 Langlands 的主定理在物理侧对应哪个陈述；本节已经埋好两处接缝：Kac–Moody 局部化的「只在 D-模存在、依赖复结构」（BZ26 §5.5 p.25）对应物理上的共形场论而非拓扑场论；而 §12 的「连续谱」现象（注 2.13 p.19）对应谱侧非紧、需要广义函数的物理图像。

> **易错点 / 常见误解**
>
> 1. **五部曲不是五个并列的证明。** 它们是一条流水线上的五段，逻辑顺序是 I $\to$ II $\to$ III $\to$ IV $\to$ V；把五篇当五个独立结果并列，会看不出每一步的输入从哪来。〔SCH26 定理 2.11 p.18；BZ26 p.2〕
> 2. **「先信一次」不等于条件性证明。** 外部输入都是已发表/已张贴的定理；称它们为输入，只是说综述读者无法当场复核，而不是说五部曲建立在假设上。〔SCH26 定理 11.4 p.51；§12 p.52〕
> 3. **特征 $p$ 没有完全证完。** 定理 2.12 给的是开闭子叠 $\mathrm{LocSys}'$，等号只对 $\mathrm{SL}_n$ 已知；而且要求 $p$ 充分大且不是 $G$ 的挠素数。〔SCH26 定理 2.12 p.18〕
> 4. **新路线不是「更快地逐点造特征层」。** 它不逐点构造：先证范畴等价，特征层只是谱侧结构层在归一化下的像。逐点构造属于旧路线（Laumon/FGV），结构上够不到一般参数。〔BZ26 §5.5 p.26〕
> 5. **Kac–Moody 局部化不是纯技术工具。** 它是「Galois $\to$ 自守」方向的唯一构造来源，且只在 D-模设定存在；把它当地基的一部分而不是支柱，就无法解释为什么 de Rham 是主战场。〔SCH26 定理 11.4 p.51；BZ26 §5.5 p.25〕
> 6. **$D_{\mathrm{Nilp}}$ 不是「为了技术方便挑的子范畴」。** 主定理对全 $D(\mathrm{Bun}_G)$ 不成立；削减是陈述的一部分，三种刻画（奇异支撑 / Hecke-lisse / prim）是三种语言里同一件事。〔SCH26 定理 3.4 p.21〕
> 7. **定理 8.2 不是定理 2.2 的重复。** 前者是 $D_{\mathrm{Nilp}}$ 上的迹、后者是 $D(\mathrm{Bun}_G)$ 上的迹；正是子范畴那一条让范畴等价能回到函数层面（定理 1.7）。〔SCH26 定理 2.2 p.12；定理 8.2 p.39〕
> 8. **尖点收口不是「再补一个技术引理」。** 它把「处处重数一」化成「整体截面层重数一」，是整条证明里唯一的刚性收尾；Færgeman–Raskin 的保守性是它的全部内容。〔SCH26 §12 p.52–53；注 12.1 p.53〕
> 9. **opers 不是 $\mathrm{LocSys}$ 的全部。** opers 只是半维子簇，一般位置才存在；把「每个局部系统都是 oper」当成前提，会误读 Beilinson–Drinfeld 定理的适用范围。〔BZ26 §5.5 p.26〕
> 10. **不要把 §3 当成「五篇论文摘要」来读。** 十步地图的每一步都是一个被引用的定理加一句用途说明；读它的正确方式是追问「这一步的输出下一步怎么用」，而不是记住结论本身。〔SCH26 §1 p.1–§12 p.53〕

## §4 罗塞塔石碑的物理侧：规范场论与镜像对称

**本节回答**：几何 Langlands 在物理上是从哪来的？为什么物理学家在 2006 年就能猜到一个 2024 年才被证明的陈述？4d 规范场论究竟怎样「生产」出自守侧的 $D$-模、谱侧的局部系统与 Hecke 特征层？物理预言与数学定理之间是什么关系——它能替代证明吗，边界又在哪里？读完本节，你应当能画出「扭化 → 紧化 → 二维镜像对称 → 膜与线算子 → Hecke 特征层」这条链，指出每个环节的物理机制与数学对象，并说清物理直觉在这里为什么是「猜定理的机器」而不是证明。

结论先行：**物理侧的价值不在于给出一份证明，而在于 2006 年就给出了几何 Langlands 主定理的「正确形状」。** 它把自守侧的 $D$-模、谱侧的 Ĝ-局部系统、以及连接两者的 Hecke 算子同时放进一台 4d 规范场论的机器：4d 电磁对偶在紧化后变成二维镜像对称，二维的膜是边界条件，线算子的作用就是 Hecke 修改，而「特征值」正是谱侧的局部系统。数学家用十八年把这条链翻译成代数几何；物理学家用一次 $S$-对偶把它猜了出来〔KW06 §1, p.2–5；F09 §4, p.11〕。

### 4.1 为什么物理能猜出数学

结论先行：几何 Langlands 的物理推导是**先猜出定理的形状，再让数学去证它**，而不是用物理论证数学。KW06 在 2006 年给出的是一条完整的推导链：每个环节在物理上都高度可信，但没有一个环节是定理；2024 年五部曲给出的才是证明〔SCH26 定理 2.11, p.18〕。理解这个时间差与方法论地位，是读整节的前提。

先看时间差。KW06 是 Kapustin 与 Witten 在 2006 年的长文，它把「电磁对偶」当成一台机器，用它在二维面上生产出几何 Langlands 所需的 Hecke 特征层，并明确说明这件事在数学上还没有被证明；五部曲要等到 2024 年〔KW06 §1, p.2–5；SCH26 定理 2.11, p.18〕。W08 在 2008 年补厚了镜像对称与 Hitchin 系统那一侧，F09 在 2009 年从数学侧把 Weil 石碑的四栏并排摆开——数论、$\mathbb{F}_q$ 上的曲线、黎曼面、量子物理，并说明「正是这一范畴等价被 Kapustin 与 Witten 联系到了 4d 超 Yang–Mills 的 $S$-对偶」〔F09 §4, p.11〕。

KW06 自己在引言里把全文压成六个想法，它们正好构成 §4 的骨架〔KW06 §1, p.2–5〕。第一，把 4d $N=4$ 超对称 Yang–Mills 的某个扭化版本变成一族四维拓扑场论，做法形式上类似从 $N=2$ 理论得到 Donaldson 理论。第二，在黎曼面 $C$ 上紧化，低能处得到靶空间为 Hitchin 模空间 $\mathcal{M}_H$ 的一族二维拓扑 sigma 模型；在参数的某个特殊值处，四维 $S$-对偶表现为二维镜像对称。第三，Wilson 与 't Hooft 线算子是拓扑算子，它们不作用于 Hilbert 空间中的态，而作用于二维模型中的膜：把一个膜映成另一个膜。第四，电特征膜与 $\pi_1(C)\to \hat G_{\mathbb C}$ 的同态之间存在自然对应。第五，'t Hooft 算子自然地对应几何 Hecke 算子——但作用在 Higgs 丛而非普通 $G$-丛上。第六，还需要一个想法才能与几何 Langlands 的通常表述接上：$\mathcal{M}_H$ 上的典范余各向同性膜把「磁特征膜」翻译成 $C$ 上全纯 $G$-丛模空间上的 $D$-模。

这里有三个必须醒目写下的提醒，它们决定了物理侧在整个论证中的地位。**第一，物理推导不是数学证明。** 上面每一步都是「物理上可信」的论证：物理学家相信 $S$-对偶，相信拓扑扭化的上同调就是物理态空间，相信 $A$-膜与 $D$-模的翻译；这些都是有强证据的物理陈述，不是定理。**第二，KW06 只做非分歧情形。** 文中明确说自己只考虑了几何 Langlands 对应的非分歧情形，把分歧与更一般的边界条件留给后续工作。**第三，二维共形场论的作用没有被阐明。** KW06 在引言里自陈的第二处空白是：他们未能说明二维共形场论在几何 Langlands 中的用处；而五部曲里最关键的一台机器——Kac–Moody 局部化——恰恰是共形场论的〔KW06 §1, p.2–5；BZ26 §5.5 p.25–26〕。

还有第四条更技术性的提醒，值得单独记住：**§12 是物理推导的诚实度指标。** 前面各节说的膜都活在「有效二维理论」里；要把它们装回四维规范理论，必须给出保持超对称的边界条件。KW06 §12 做这件事时发现：三类膜对应三类边界条件，而点对应可约 Higgs 丛时两种装法可能给出不同的零膜，装回四维本身并不唯一〔KW06 §12, p.207–222〕。所以读到 §11 觉得「对应看起来是严格的」是一种错觉——它是有效理论的严格，不是四维量子场论的严格。

那么物理在这里的方法论地位是什么？一句话：**它是启发式机器，不是证明机器。** 输入是少数几条物理原理（超对称、拓扑扭化、$S$-对偶），输出是一个数学上可陈述的对应；物理负责猜出「自守侧应该是什么范畴、谱侧应该是什么、Hecke 算子应该怎么作用」，数学负责把每一步的「物理可信」换成「定理」。反过来，物理也从数学拿走东西：F09 指出，Hecke 特征性可以由 Wilson 函子的相容性自然解释〔F09 §3, p.11〕；BZ26 则用物理的 Whittaker 周期来解释谱作用的归一化〔BZ26 §5.4 p.23–24〕。这种双向借用，正是「罗塞塔石碑」这个比喻在物理栏上的含义。

### 4.2 舞台：4d $N=4$ 超对称 Yang–Mills 与 $S$-对偶

结论先行：舞台是四维 $N=4$ 超对称 Yang–Mills 理论，它是四维可能的最大超对称理论，场内容与相互作用只由规范群 $G$ 和复耦合 $\tau=\theta/2\pi+4\pi i/g^{2}$ 决定；而它的电磁对偶恰好把 $G$ 换成 Langlands 对偶群 Ĝ、把 $\tau$ 送到 $-1/(n_g\tau)$。换句话说，**对偶群不是数学家为 Langlands 纲领发明的新对象，而是物理里 GNO 磁对偶早就写下的那个群**〔KW06 §2, p.6–15；§1, p.2–5〕。

先看场内容。$N=4$ 超 Yang–Mills 可由十维超 Yang–Mills 紧化到四维得到，含一个规范场、四个 Weyl 费米子与六个标量；标量在 R-对称群 $\mathrm{Spin}(6)\cong \mathrm{SU}(4)$ 的向量表示里。超对称达到最大，因此理论是共形的，$\beta$ 函数为零，耦合不跑动——这使「改变耦合」成为一个有意义的整体操作，而不是随能标漂移的参数〔KW06 §2, p.6–15〕。经典作用量除动力学项外只允许一个拓扑项，于是物理参数只有两个：规范耦合 $e$ 与 $\theta$ 角；把它们合成复耦合

$$\tau=\frac{\theta}{2\pi}+\frac{4\pi i}{e^{2}} .$$

$\theta$ 角的周期性（$\theta\sim\theta+2\pi$）给出一个基本对称性 $\tau\mapsto\tau+1$；它属于一个更大的群 $SL(2,\mathbb{Z})$ 作用，其中生成元 $S$ 就是电磁对偶〔KW06 §2, p.6–15；F09 §4, p.12〕。

$S$-对偶的精确陈述是：规范群为 $G$、复耦合为 $\tau$ 的理论等价于规范群为 Ĝ、复耦合为

$$\hat\tau=-\frac{1}{n_g\tau}$$

的理论，其中 $n_g$ 是 lace 数：单 lace（$A,D,E$ 型）取 $1$，$B_n,C_n,F_4$ 取 $2$，$G_2$ 取 $3$〔KW06 §2, p.6–15；F09 §4, p.12〕。对单 lace 群，配合 $\tau\mapsto\tau+1$ 就得到整个 $SL(2,\mathbb{Z})$；非单 lace 群的情形里 $S$ 与 $T$ 生成的是某个 Hecke 型子群。这一点值得停一下：$S$-对偶是一个**强–弱对偶**，它把弱耦合的理论换成强耦合的理论；而它交换的不是「同一个群的两个耦合」，是**两个不同的群**。

那个「不同的群」就是 Langlands 对偶群。物理上它最早出现在 GNO（Goddard–Nuyts–Olive）1976 年的观察里：在规范理论中，电荷取值于规范群的权格，而磁荷取值于**某个对偶群的权格**；由此 Montonen 与 Olive 猜想，基于群 $G$ 的理论等价于耦合常数取倒数、群换为对偶群的理论〔KW06 §1, p.2–5〕。GNO 的对偶群与 Langlands 对偶群是同一个群：对 $SU(N)$ 它是 $PSU(N)$，对 $Sp(k)$ 它是 $SO(2k+1)$，$SO(2k)$ 与 $E_8$ 自对偶〔KW06 §2, p.6–15；W08 §2, p.2〕。Atiyah 在 1977 年向 Witten 指出 Langlands 纲领与量子场论有关，正是这条线索的后话〔KW06 §1, p.2–5〕。

这里有一个概念上的转折，值得单独说明，因为它是 KW06 全部工作的起点。GNO 与 Montonen–Olive 谈论的是**态**：给定一个规范理论，它的粒子谱里同时有电荷与磁荷，对偶把两者互换。KW06 的新意在于把 GNO 对偶重新解释为关于**算子**的陈述：Wilson 线算子按 $G$ 的表示分类，'t Hooft 线算子按 Ĝ 的表示分类，$S$-对偶把这两族算子互换，而算子作用在二维的膜上——于是「对偶」从「两个理论的粒子谱相同」变成「两个理论作用于同一批膜的方式相同」。同一个 GNO 对偶，在数学上就是 Langlands 对偶群，在物理上就是 $S$-对偶，在二维就是镜像对称；三句话说的是同一个群论事实〔KW06 §1, p.2–5；§6, p.78–102〕。

一个可手算的核验能让「强–弱对偶」变得具体。取 $G=SU(2)$、$\theta=0$，则 $\tau=4\pi i/g^{2}$，$S$ 作用给 $\hat\tau=-1/\tau=i g^{2}/(4\pi)$；把它写成 $4\pi i/\hat g^{2}$ 即得 $\hat g=4\pi/g$。于是 $g^{2}=4\pi$ 是自偶点：$W$ 玻色子的质量 $m_W=gv$ 与磁单极子的质量 $m_{\text{mon}}=(4\pi/g)v$ 在此相等，都等于 $\sqrt{4\pi}\,v$〔KW06 §2, p.6–15〕。（这里 $SU(2)$ 的 Langlands 对偶群是 $SO(3)=PSU(2)$，所以 $G$ 与 $\hat G$ 在 Lie 代数层面相同、整体形式不同〔KW06 §1, p.2–5；§2, p.6–15〕。）Montonen–Olive 猜想说的就是这件事：在自对偶点上，「基本」粒子与「拓扑」粒子无法区分，因此 $G$ 与 Ĝ 的理论应当是同一个理论。

把这一节的物理量翻译成数学量，得到第一张小表（§4.6 会给出完整的四列大表）：

| 物理量 | 数学对象 |
| --- | --- |
| 规范群 $G$ | 自守侧的群 |
| 对偶群 Ĝ | Langlands 对偶群 $\hat G$ |
| 复耦合 $\tau$ | 一个参数（不是理论的身份标签，见 4.3） |
| 电荷格 $\Lambda_w(G)$ | $G$ 的权格，即表示论数据 |
| 磁荷格 $\Lambda_w(\hat G)$ | Ĝ 的权格，即 GNO 磁荷 |
| Wilson 线 $W_R$ | Hecke 算子的一支（张量积式） |
| 't Hooft 线 $T(^{\hat L}w)$ | Hecke 算子的另一支（修改式） |
| $S$-对偶 | 几何 Langlands 对应的物理核心 |

{{card:kw/concept/n4-sym-theory}}

{{card:kw/concept/s-duality}}

{{card:kw/concept/gno-dual-group}}

### 4.3 旋钮：拓扑扭化与典范参数 $\Psi$

结论先行：要把 $N=4$ 超 Yang–Mills 变成拓扑场论，需要**扭化**：把 Lorentz 群对角地嵌进 Lorentz 群与 R-对称群的乘积，使一个超荷成为标量，从而可以取上同调。扭化之后得到的不是「一个」理论，而是一整族四维拓扑场论，其标签是典范参数 $\Psi$——**$\Psi$ 不是耦合常数，而是这个族的「理论身份标签」**：$\tau$ 与扭化参数 $t$ 只是它的坐标，只有 $\Psi$ 决定拓扑观测量〔KW06 §3, p.16–37〕。

先说明为什么需要一族。构造拓扑场论要找超荷 $Q$ 使 $Q^{2}=0$ 且能动张量是 $Q$ 的交换子，这样所有观测量与度规无关。但 $N=4$ 的超代数里没有在 $\mathrm{Spin}(4)$ 下不变的超荷；扭化的办法是改变 $\mathrm{Spin}(4)$ 在超代数上的作用：取 $\mathrm{Spin}(4)\times \mathrm{Spin}(6)_R$ 的对角子群，再找不变元〔KW06 §3, p.16–37；F09 §4, p.13〕。$N=4$ 有三种本质不同的扭化，前两种是 Donaldson–Witten 型的（Vafa–Witten 研究过），第三种才是与几何 Langlands 有关的；这一种里独立的反交换超荷有两个，记作 $Q_\ell$ 与 $Q_r$，任何线性组合

$$Q=uQ_\ell+vQ_r$$

都满足要求，于是拓扑场论被一族参数 $t=v/u\in \mathbb{CP}^{1}$ 标号（$t$ 与 $-t$ 给出同一个理论，来自经典作用量的 $U(1)$ 对称性）〔KW06 §3, p.16–37；F09 §4, p.13〕。

关键观察是：族参数 $t$ 并不是独立的。理论的作用量可以写成

$$\mathcal{I}=\delta_t V+\frac{i\Psi}{4\pi}\int_M \mathrm{Tr}\,F\wedge F ,$$

其中拓扑项的系数由 $\tau$ 与 $t$ 的某个组合给出，定义为**典范参数**

$$\Psi=\mathrm{Re}\,\tau+i\,\mathrm{Im}\,\tau\cdot\frac{t-t^{-1}}{t+t^{-1}} .$$

因此任何拓扑观测量只依赖 $\Psi$，而 $\tau$ 与 $t$ 的其余信息都是描述上的冗余〔KW06 §3, p.16–37〕。这就是「$\Psi$ 不是耦合常数」的确切含义：耦合 $\tau$ 属于四维理论，$\Psi$ 属于扭化后的拓扑场论；同一个 $\Psi$ 可以由不同的 $(\tau,t)$ 实现。

$\Psi$ 的变换律把这一点讲得更清楚。$S$-对偶诱导 $\Psi\mapsto(a\Psi+b)/(c\Psi+d)$，与它对 $\tau$ 的作用同形；具体地，$T:\tau\mapsto\tau+1$ 给 $\Psi\mapsto\Psi+1$，而 $S:\tau\mapsto-1/(n_g\tau)$ 给 $\Psi\mapsto-1/(n_g\Psi)$。此外，若四维流形带一个反转定向的对称性，则它把 $\Psi$ 送到 $-\Psi$（同时把 $t$ 送到 $1/t$、把 $\tau$ 送到 $-\bar\tau$）。所以 $\Psi$ 的取值空间是整个 $\mathbb{CP}^{1}$，而不是上半平面〔KW06 §3, p.16–37〕。

几个特殊值值得记住，它们每一个都在后面有用。$t=\pm1$ 时 $\Psi=\mathrm{Re}\,\tau=\theta/2\pi$，于是任何**实**的 $\Psi$ 都能用 $t=1$、调 $\theta$ 角实现；$|t|=1$ 时 $\Psi$ 总是实的。$t=\pm i$ 时分母为零，$\Psi=\infty$，**与 $\tau$ 完全无关**——在这个点上，强耦合与弱耦合同样地不可见，这本身就是一个值得玩味的物理事实。反解式 $t^{2}=-(\Psi-\bar\tau)/(\Psi-\tau)$ 还给出：固定 $\Psi$、令 $\mathrm{Im}\,\tau\to\infty$（弱耦合极限），则 $t\to\pm1$。也就是说，**任何一个 $\Psi$ 都可以在任意弱的耦合下实现**，弱耦合极限并不等于「只有一个理论」〔KW06 §3, p.16–37〕。

最后记住两个端点的物理身份，§4.6 以后会反复用到：$\Psi=0$（$t=1$、$\theta=0$）是 't Hooft 算子与 Hecke 修正的一侧；$\Psi=\infty$（$t=\pm i$）是 Wilson 算子与平坦 $G_{\mathbb{C}}$ 联络的一侧。中间的有理值 $\Psi=-n/m$ 上存在混合的 Wilson–'t Hooft 算子，这正是「$\Psi$ 是旋钮」的直观内容〔KW06 §3, p.16–37；§6, p.78–102〕。

为什么 KW 需要第三种扭化，而不是前两种？因为只有这一种扭化后的拓扑扇区里，BPS 条件才恰好是 Hitchin 方程，而前两种给出的是 Donaldson 型的方程；换句话说，「选哪个超荷」等价于「选哪类几何」，而几何 Langlands 要的是 Hitchin 那类。这也解释了为什么 $N=4$ 的超对称必须是最大的：只有四个超荷里留下两个互相反交换的标量超荷，才能让它们的任意线性组合都定义拓扑场论，从而得到一个 $\mathbb{CP}^{1}$ 族而不是一个孤立的理论〔KW06 §3, p.16–37；F09 §4, p.13〕。用一句话概括本节：**扭化把「电磁对偶」从一个只对特定 $\tau$ 成立的陈述，变成了一整族理论上的对称性；而这族理论的身份由 $\Psi$ 而不是 $\tau$ 决定**。

{{card:kw/concept/topological-twist}}

{{card:kw/deriv/canonical-parameter}}

### 4.4 紧化到黎曼面 $C$：Hitchin 模空间

结论先行：把四维理论放在 $M=\Sigma\times C$ 上、并把 $C$ 缩到很小，低能有效理论是 $\Sigma$ 上的二维拓扑 sigma 模型，其靶空间是 $C$ 上 Higgs 丛的模空间——**Hitchin 模空间 $\mathcal{M}_H$**。它是超凯勒流形，三个复结构 $I,J,K$ 把同一个点分别读成 Higgs 丛、平坦 $G_{\mathbb{C}}$-丛、以及第三种极化；Hitchin 纤维化使它成为一个完全可积系统〔KW06 §4, p.38–55；W08 §2, p.2–3〕。

紧化的设置是：四维流形取乘积 $M=\Sigma\times C$，其中 $C$ 是亏格 $g>1$ 的紧闭定向黎曼面（它就是几何 Langlands 里的代数曲线），$\Sigma$ 是带边界的黎曼面，可以简单取成半平面。让 $C$ 的尺度趋于零，四维拓扑场论在低能处约化为 $\Sigma$ 上的二维拓扑场论；此前的工作已把这个二维理论认成靶空间为 $\mathcal{M}_H(G)$ 的扭化拓扑 sigma 模型〔KW06 §4, p.38–55；F09 §4, p.14〕。

$\mathcal{M}_H$ 的定义本身是分析学的：取 $C$ 上 $G$-丛的一个联络 $A$ 与一个取值在 $\mathrm{ad}(E)\otimes K_C$ 的 Higgs 场 $\varphi$，要求它们满足 **Hitchin 方程**

$$F-\varphi\wedge\varphi=0,\qquad D\varphi=D\star\varphi=0 .$$

这些方程在超对称里出现的方式与 Donaldson 理论中的方程完全平行：它们正是 $N=4$ 理论扭化后 BPS 条件的二维残余〔W08 式 (2.1), p.2；KW06 §4, p.38–55〕。方程的解有两种读法：在复结构 $J$ 里，$\mathcal{A}=A+i\varphi$ 是全纯的平坦联络，于是 $\mathcal{M}_H$ 参数化同态 $\pi_1(C)\to G_{\mathbb{C}}$；在复结构 $I$ 里，$\bar\partial_A$ 与 $\varphi$ 一起给 $C$ 上一个全纯 $G_{\mathbb{C}}$-丛与一个 Higgs 场，于是 $\mathcal{M}_H$ 是半稳定 Higgs 丛的模空间。第三种复结构 $K=IJ$ 没有这么初等的描述，但它在镜像对称里扮演主角〔KW06 §4, p.38–55；W08 §2, p.2–3〕。

超凯勒结构还有一个对 §4.5 至关重要的细节：$\mathcal{M}_H$ 上有一整族 $\mathbb{CP}^{1}$ 的复结构 $I_w$，$w=-i$ 对应 $J$，$w=1$ 对应 $K$；这族复结构正是四维扭化族的二维影子——4d 的旋钮 $\Psi$ 在二维变成「在靶空间上选哪个复结构」。此外，辛形式 $\Omega_J=\omega_K+i\omega_I$ 不依赖 $C$ 的复结构，而 $\Omega_I=\omega_J+i\omega_K$ 依赖；这一个不对称，是后面「镜像对称与 $C$ 的复结构无关」的技术来源〔KW06 §4, p.38–55；W08 §2, p.2–3〕。

维数可以手算，而且值得手算：对 $g>1$，

$$\dim_{\mathbb{C}}\mathcal{M}_H=(2g-2)\dim G .$$

取 $g=2$、$G=SU(2)$ 得 $\dim_{\mathbb{C}}\mathcal{M}_H=2\cdot 3=6$；它的 Hitchin 基是 $B=H^{0}(C,K_C^{2})$，维数 $3g-3=3$，恰为总数的一半〔KW06 §4, p.38–55〕。一般地 Hitchin 纤维化是

$$\pi:\mathcal{M}_H\longrightarrow B=\bigoplus_{i=1}^{\ell}H^{0}\bigl(C,K_C^{d_i}\bigr),\qquad d_i=\text{（第 }i\text{ 个指数）}+1,$$

它把 Higgs 丛送到 $\varphi$ 的特征多项式；一般纤维是复环面（阿贝尔簇的扭子），在 $\Omega_I$ 下是 Lagrangian 的，因此 $\mathcal{M}_H$ 是一个完全可积的 Hamilton 系统〔KW06 §4, p.38–55；W08 §3, p.3–5〕。$\dim B=\tfrac12\dim\mathcal{M}_H$ 这半个维数差，就是镜像对称中「纤维对偶」能发生的地方。

这里必须插一句诚实的提醒，它决定了二维图像的地位。$\mathcal{M}_H$ 并不光滑：在可约解（残余规范对称性连续的）附近它有奇点，而一个以 $\mathcal{M}_H$ 为靶空间的二维 sigma 模型在奇点处并不能真正定义。W08 把这一点讲得很清楚：二维 sigma 模型是对四维理论的**近似**，在 $\mathcal{M}_H$ 的光滑点附近这个近似足够用，任何涉及奇点的问题都必须回到四维理论去回答——而四维 $N=4$ 理论的场空间是仿射空间，没有这类奇点。所以「紧化到二维」不是把问题变小，而是把问题换到一个更容易看出对应的地方；真正严格的陈述永远在四维里〔W08 §6, p.10–14〕。

$\mathcal{M}_H$ 与自守侧的关系是本节的伏笔。准确的说法不是「$\mathcal{M}_H$ 等于 $\mathrm{Bun}_G$」，而是：$\mathcal{M}_H$ 在复结构 $I$ 中包含余切丛 $T^{*}M_{\mathrm{st}}$ 作为 Zariski 开集（$M_{\mathrm{st}}$ 是稳定 $G$-丛的模空间），而 $\varphi=0$ 的截面把它嵌进 $\mathcal{M}_H$；换言之，$\mathcal{M}_H$ 「几乎」就是 $T^{*}\mathrm{Bun}_G$。BZ26 对此给了一个更接近物理的读法：$T^{*}\mathrm{Bun}_G$ 的模空间解释正是 Higgs 丛，Hitchin 映射是 Lagrangian 纤维化，其纤维是谱曲线的 Picard 群，而零纤维（整体幂零锥）含 $\mathrm{Bun}_G$ 作为一个分量——于是 Hitchin 纤维化把 $\mathrm{Bun}_G$ 实现为「Picard 群退化」的一个分量，离阿贝尔簇只差一步〔W08 §3.1, p.4–5；BZ26 §4.1 p.18–19〕。这句话为什么重要？因为 §4.9 的 c.c. 膜正是靠「$\mathcal{M}_H$ 几乎等于 $T^{*}\mathrm{Bun}_G$」才把 A-膜翻译成 $\mathrm{Bun}_G$ 上的 $D$-模。

物理上紧化还带来两个后果，它们是后面所有内容的入口。第一，四维的线算子（Wilson 与 't Hooft）在二维变成作用在膜上的算子——不是作用在态上，而是作用在「理论/边界条件」上。第二，四维的边界条件在二维变成膜：膜就是二维 sigma 模型的边界条件，也就是一个被允许的「开弦端点」〔KW06 §4, p.38–55；§6, p.78–102〕。

{{card:kw/concept/hitchin-moduli}}

{{card:kw/concept/hyperkahler-manifold}}

{{card:kw/concept/hitchin-fibration}}

### 4.5 二维层面：$S$-对偶变成镜像对称

结论先行：四维的 $S$-对偶在紧化后不是「另一个对偶」，而是**恰好变成二维的镜像对称**：$G$ 理论的 $B$-模型（复结构 $J$）与 Ĝ 理论的 $A$-模型（复结构 $K$）等价。这是整条链的枢纽——物理里早就存在一个与 Langlands 对偶同构的对偶，而这个对偶在二维可以被精确定义〔KW06 §5, p.56–77；F09 §5, p.14–15〕。

陈述如下：把四维 $S$-对偶作用在紧化后的理论族上，得到二维 sigma 模型的等价

$$B\text{-模型}\bigl(\mathcal{M}_H(G),J\bigr)\;\simeq\;A\text{-模型}\bigl(\mathcal{M}_H(\hat G),K\bigr),$$

即 $G$ 理论在复结构 $J$ 下的 $B$-模型等价于 Ĝ 理论在复结构 $K$ 下的 $A$-模型。这里 $J$ 是「平坦 $G_{\mathbb{C}}$-联络」的复结构，$K=IJ$ 是第三种极化〔KW06 §5, p.56–77；F09 §5, p.14–15〕。注意它的精确性：等号两边是同一个二维理论的两个描述，不是「两个相似的理论」；而且实现它的正是 4d 的同一个 $S$-对偶——不是一个新发明的对偶。这一点常被概括为：**4d 电磁对偶 = 2d 镜像对称 = 数学的 Langlands 对偶**，三者是同一件事在三个层次上的名字。

为什么这不是普通意义（Calabi–Yau 意义）的镜像对称？因为 $\mathcal{M}_H$ 是超凯勒且非紧的，不是 CY 三维流形；这里的镜像对称的具体内容是 **SYZ 图像**：两侧的 Hitchin 纤维化有同一个基 $B$（通过不变双线性型把 Cartan 子代数与其对偶认同，$\mathfrak{h}\cong\mathfrak{h}^{*}$，因而 $B$ 与 $\hat B$ 被认同），一般纤维 $F_b$ 与 $\hat F_b$ 是互为对偶的环面，镜像对称就是**沿着 Hitchin 纤维做纤维方向的 $T$-对偶**，再加上基上的一个映射 $\Xi:B\to\hat B$（单 lace 群时 $\Xi$ 是恒等）〔F09 §5.1, p.15–17；W08 §3, p.3–5〕。

还要注意陈述的两种等价写法，免得在文献里看花眼。KW06 写的是 $B(J)\simeq A(K)$：$G$ 理论取复结构 $J$ 的 $B$-模型，Ĝ 理论取复结构 $K$ 的 $A$-模型。F09 写的是 $A$-模型$(\mathcal{M}_H(G),\omega_K)\simeq B$-模型$(Y(\hat G),J)$：$G$ 理论取 $\omega_K$ 的 $A$-模型，Ĝ 理论取 $J$ 的 $B$-模型。两句是同一件事的两种取向，差一个 $S$-对偶（它同时交换 $G$ 与 Ĝ 并交换 $A$ 与 $B$ 的标签）。读文献时先确认「哪一侧是 $A$、哪个群是 $G$」，否则很容易把对偶说反〔KW06 §5, p.56–77；F09 §5, p.14–15〕。

这里可以真的算一个例子。取 $G=SL_2$、$g=2$：Higgs 场 $\varphi$ 的特征多项式给出谱曲线 $C_\eta\subset T^{*}C$，它是 $C$ 的二重覆盖，分歧点就是二次微分的零点，共 $4g-4=4$ 个。由 Riemann–Hurwitz，$g(C_\eta)=n^{2}(g-1)+1=5$；Hitchin 纤维是迹零的 Picard 群，即 Prym 簇，维数 $g(C_\eta)-g(C)=5-2=3$——正好是 $\tfrac12\dim_{\mathbb{C}}\mathcal{M}_H=\tfrac12\cdot6=3$。镜像对称在纤维上就是把这两个三维环面（互为对偶的环面）做 $T$-对偶〔F09 §5.1, p.15–17；W08 §3, p.3–5〕。

这个镜像对称还有一层结构上的解释，对理解「为什么是一族理论」很关键：$A$-模型与 $B$-模型并不是两个孤立的东西，而是同一个 $\mathbb{CP}^{1}$ 族广义复几何的两个端点。用 $\mathrm{Re}\,\Omega$ 与 $\mathrm{Im}\,\Omega$ 的线性组合连续变形，就从 $A$-模型走到 $B$-模型；在中间的参数上得到的是「量子几何 Langlands」，而几何 Langlands 对应的是其中两个特殊端点（$\Psi=0$ 与 $\Psi=\infty$），中间参数给出量子几何 Langlands〔W08 §1, p.1–2；§2, p.2–3；KW06 §5, p.56–77〕。用一句话概括本节：**$S$-对偶在二维变成镜像对称这一事实，是全部物理推导的支点；它把「4d 的一个对称性」翻译成「2d 的一个范畴等价」，而后者正是几何 Langlands 需要的形状。**

{{card:kw/concept/mirror-symmetry}}

### 4.6 翻译词典：四列大表

结论先行：物理侧的全部内容可以压成一张四列的表：4d/2d 物理对象、它在自守侧（$\mathrm{Bun}_G$）的化身、它在谱侧（$\mathrm{LocSys}_{\hat G}$）的化身、以及数学名字。**读这张表的正确方式是把它当成「同一台机器的不同投影」，而不是十四行逐条同构的字典**〔KW06 §6–§11；F09 §5.3, p.18–19〕。

| 物理对象（4d 或 2d） | 自守侧：$\mathrm{Bun}_G$ 上 | 谱侧：$\mathrm{LocSys}_{\hat G}$ 上 | 数学名 |
| --- | --- | --- | --- |
| 规范群 $G$ 与对偶群 Ĝ | 叠 $\mathrm{Bun}_G$ | 叠 $\mathrm{LocSys}_{\hat G}$ | Langlands 对偶 |
| 电荷格 / 磁荷格 | $G$ 的权格 $\Lambda_w(G)$ | Ĝ 的权格 $\Lambda_w(\hat G)$ | GNO 对偶 |
| 电磁对偶（$S$-对偶） | Hecke 作用与 Ĝ 侧交换 | 谱侧对象不变 | 几何 Langlands 对应 |
| Wilson 线 $W_R(S)$ | Hecke 算子 $H_{R,x}$（张量积式） | 与 $(E_V)_x$ 张量 | Hecke 函子（电侧） |
| 't Hooft 线 $T(^{\hat L}w)$ | 沿 $x$ 的丛修改（Hecke 对应） | 由 Ĝ 表示 $^{\hat L}R$ 标号 | Hecke 函子（磁侧） |
| 本征膜 $B$ | Hecke 特征层 $\mathcal{F}$ | 局部系统 $E$（特征值） | Hecke 特征层 |
| 零膜（电特征膜）$B_x$ | 摩天楼层 $\mathcal{O}_x$ 加 Hecke 修正 | 平坦 Ĝ-丛 $E$ | 0-膜 |
| F 型膜（磁特征膜） | Hecke 特征层 | Hitchin 纤维 $F_b$ 加平坦 $U(1)$ | 谱侧支集 |
| $A$-膜（$\mathcal{M}_H(G)$ 的 $K$） | $D$-模（经 c.c. 膜翻译） | 其 $S$-对偶像是 $B$-膜 | $A$-模型膜 |
| $B$-膜（$\mathcal{M}_H(\hat G)$ 的 $J$） | 其 $S$-对偶像是 $A$-膜 | 相干层 | $B$-模型膜 / 凝聚层 |
| c.c. 膜 $B_{cc}$ | $D$-模层（开弦 BRST） | 微分算子层 | 量子化 / 翻译器 |
| Hitchin 模空间 $\mathcal{M}_H$（三个复结构 $I,J,K$） | $A$-膜经 c.c. 膜量子化后给出 $D(\mathrm{Bun}_G)$ | $J$ 复结构下即平坦 Ĝ-丛，谱侧 | 超凯勒模空间 / 可积系统 |
| 单极子冒泡 | Hecke 对应的紧化 | — | $\mathrm{Gr}_G$ 的 Schubert 闭链 |
| 离散通量 $(e,m)$ | 中心 $Z$ 的离散数据 | $\pi_1(G_{\mathrm{ad}})$ | 中心与通量 |

表据 KW06 §6 p.78–102、§9 p.123–147、§11 p.184–206 与 F09 §5.3 p.18–19 整理；KW06 是物理论文，没有公式编号可引，因此只标节与页。

**怎么读这张表**。第一，每一行左右两端不是两个独立对象，而是同一个物理对象在两套语言里的像；所以「Wilson 线对应 Hecke 算子」这句话的严格含义是「线算子作用在膜上的函子，对应 Hecke 函子作用在层上」，是函子层面的对应，不是对象层面的相等。第二，表中有些行是「标号」而不是「对象」：'t Hooft 线在谱侧只有 Ĝ 表示作为标号，没有独立的谱侧对象，因为磁侧算子在自守侧才是丛修改，在谱侧只是它的特征值标签。第三，S-对偶本身不占一行，因为它是把表的左半边与右半边交换的对称性，而不是表中的一个条目。第四，表的空缺也是信息：单极子冒泡那一行在谱侧没有对应物，说明它纯粹是自守侧的几何现象，是 Hecke 对应的紧化，不是谱侧的对象。

表的另一个用法是反过来读：从物理对象猜数学范畴。看到「线算子在膜上的作用」，就该去自守侧找「Hecke 函子在层上的作用」；看到「本征膜」，就该去谱侧找「局部系统」；看到「边界条件的等价」，就该想到「范畴等价」。§2 的主定理之所以长成 $D(\mathrm{Bun}_G)\simeq \mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ 的样子，而不是某个向量空间的同构，正是因为物理侧的对象是函子与范畴，而不是数与态：膜与线算子只在范畴层面才有意义〔KW06 §6, p.78–102；F09 §5.3, p.18–19〕。

最后一条辨析必须写下来，以免把表读成字面相等：物理的 $B$-膜是平坦 Ĝ-丛模空间上的相干层，而主定理谱侧住的是带幂零奇异支撑的 $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$；两者不是同一个范畴，把它们等同需要整整一套技术（见 §2.4 与 §2.6）。这张表的用途是给出正确的直觉，不是替代定理。

### 4.7 't Hooft 算子 = Hecke 算子

结论先行：物理侧最硬的一条等式是：在 $\Psi=0$ 处，四维的 't Hooft 线算子在紧化后作用于二维膜，其效果**恰好就是 Hecke 算子的定义**——在 $C$ 上某点 $p$ 把 $G$-丛做一次修改。这条等式把「插入一个磁荷算子」与「沿一点做 Hecke 修改」变成同一件事，而单极子冒泡则给出 Hecke 修正空间的紧化〔KW06 §9–§10, p.123–183〕。

先看 't Hooft 算子的物理定义。它是一个沿一条线 $L=\mathbb{R}\times p$ 支撑的缺陷：在 $L$ 附近要求规范场有指定的奇异性，奇异性的类型由 GNO 磁荷给出。在 $\Psi=0$（$t=1$、$\theta=0$）时，四维理论在 $\Sigma\times C$ 上约化为靶空间 $\mathcal{M}_H$ 的 $A$-模型，而此时保持超对称的构型与时间无关，于是问题化成 $W=I\times C$ 上的 **Bogomolny 方程**

$$F=\star D\varphi_0 ,$$

带一个沿 $p$ 的 't Hooft 奇异性；其中 $\varphi_0$ 是 Higgs 场在「额外维度」方向的分量〔KW06 §9, p.123–147〕。

接着看它在丛上的效果。在 $p$ 附近取一个局部平凡化，把丛写成线丛之和 $E=\bigoplus_i L_i$；KW06 证明，类型为 $^{\hat L}w$（Ĝ 的一个最高权）的 't Hooft 算子作用后，各线丛变成

$$L_i\ \longmapsto\ L_i\otimes \mathcal{O}(p)^{m_i},$$

其中整数 $m_i$ 是权 $^{\hat L}w$ 的分量。这正是 Hecke 修改的标准定义：在 $p$ 点用 $z^{\mathrm{diag}(m_i)}$ 改变转移函数，得到的丛比原来「大」或「小」一个 Schubert 胞腔；对 $GL_n$ 而言，「修改类型」就是一个整数序列 $m_1\ge\dots\ge m_n$〔KW06 §9, p.123–147〕。这里的三重同一值得单独指出：**Ĝ 的表示 = GNO 磁荷 = Hecke 修改的类型**，三个标签说的是同一件事。

这个作用的拓扑含义也值得记下：把 $E=\bigoplus_i L_i$ 换成 $\bigoplus_i L_i\otimes\mathcal{O}(p)^{m_i}$，第一 Chern 类变成 $c_1(E)\mapsto c_1(E)+\sum_i m_i$；只要 $\sum_i m_i\ne0$，修改就把丛的拓扑型变了。这正是 't Hooft 算子改变磁通量的物理事实在几何上的样子。对非单连通群（例如 $PSU(N)$）权可以是分数，此时要用扭曲线丛 $\mathcal{O}(p)^{m_i/N}$，丛的拓扑型按 $\mathbb{Z}_N$ 平移——这与 §4.2 的离散通量是同一件事〔KW06 §9, p.123–147；§7, p.103–115〕。

为什么这两件事**是**同一件事，而不是碰巧相似？论证分三段。物理上：'t Hooft 算子的超对称构型由 Bogomolny 方程加奇异性条件刻画，这是一个椭圆问题，解空间是有限维的。几何上：这些解构成的模空间，正是「$p$ 点处该类型 Hecke 修改」的参数空间——Hecke 修正空间 $Y(^{\hat L}w)$。数学上：Hecke 算子在定义上就是「对所有修改求和」的积分核，而物理的「对所有超对称构型求和」在数学上就是「沿 Hecke 对应推前」。于是两点之间的对应不是类比，而是同一个模空间在两种描述下的出现〔KW06 §9, p.123–147；§10, p.148–183〕。

修正空间的具体形状可以算。取局部模型 $C=\mathbb{CP}^{1}$、$p=0$：对 $U(2)$，$^{\hat L}w=(1,0)$ 的修改空间是 $\mathbb{CP}^{1}$（复维 $1$，紧）；$^{\hat L}w=(2,0)$ 的修改空间非紧、复维 $2$，它的自然紧化还要加入 $(1,1)$ 型；一般地 $(a,0)$ 给复维 $a$。非紧性来自不稳定 't Hooft 算子的混合，紧化正是允许权「冒泡」：$m_i\ge m_j+2$ 时允许 $m_i\mapsto m_i-1$、$m_j\mapsto m_j+1$，这就是**单极子冒泡**〔KW06 §9, p.123–147〕。为什么非要紧化？因为 $A$-模型的状态空间是模空间的上同调，需要模空间紧。KW06 §10 用指标定理计算这些修正空间的虚拟维数，对 $G=PSU(2)$、最高权 $(a/2,-a/2)$ 得到维数 $a$，与 §9 的局部模型一致〔KW06 §10, p.148–183〕。

这些修正空间在物理上还有一个更精确的刻画：它们是 $W=I\times C$ 上带 't Hooft 奇异性的 **Bogomolny 方程模空间**，并附以椭圆边界条件——在 $E_-$ 端取 Dirichlet（固定联络），在 $E_+$ 端取协变 Neumann（$\varphi_0=0$）。这个椭圆问题的指标给出虚拟维数，解空间本身则作为（超）凯勒商出现；「把所有超对称构型模掉规范变换」就是数学上的修正空间。于是「物理上插入一条线、数一数超对称解」与「数学上取 Hecke 对应、沿它推前」是同一个操作的两种记账方式〔KW06 §10, p.148–183〕。

用仿射 Grassmann 簇 $\mathrm{Gr}_G$ 的语言说，以上内容可以排得更整齐：$\mathrm{Gr}_G$ 的一个点就是「一点处的 Hecke 修改数据」，固定磁荷的修改空间是 $\mathrm{Gr}_G$ 的一个 Schubert 胞腔，而 Hecke 修正空间是它的紧化。几何 Satake 定理把 $\mathrm{Gr}_G$ 的幂等变层范畴等同于 $\mathrm{Rep}(\hat G)$〔SCH26 定理 2.4 p.14〕——这正是 't Hooft 算子按 Ĝ 的表示分类的数学原因：它分类的是 $\mathrm{Gr}_G$ 上的 Schubert 胞腔，而后者按几何 Satake 就是 Ĝ 的表示。

还有一个必须交代的技术点：Hecke 算子必须定义在**所有** $G$-丛的叠上，而不只是半稳定丛的模空间。原因是修改一个稳定丛可能得到不稳定丛，若只在稳定部分工作，Hecke 作用就不可见。W08 §3.1 明确指出这一点，并在 §6 给出了物理解释：叠 $\mathrm{Bun}_G$ 虽然没有有限维表示，但可以用 Atiyah–Bott 的无穷维商 $Y/W$ 描述；而这个 $W$ 是 $C$ 上规范变换群，把它作用在二维 sigma 模型上时，规范群变成 $\mathrm{Maps}(\Sigma,W)=\mathrm{Maps}(\Sigma\times C,G)$——恰是四维规范理论在 $M=\Sigma\times C$ 上的规范群。**二维 sigma 模型的规范群就是四维规范理论的规范群**，这是「为什么必须从四维出发、为什么目标空间必须是叠」的最深理由〔W08 §6, p.10–14；§3.1, p.4–5〕。

{{card:kw/concept/thooft-operator}}

{{card:kw/concept/affine-grassmannian}}

### 4.8 本征膜与电特征膜：物理怎样定义「特征值」

结论先行：物理上「特征值」不是数，而是**向量空间**：线算子 $X$ 作用在膜 $B$ 上给出 $XB\cong B\otimes V$，若 $V$ 是有限维向量空间，就说 $B$ 是 $X$ 的**本征膜**，$V$ 是它的特征值。所有拓扑 Wilson 算子的共同本征膜叫**电特征膜**，所有 't Hooft 算子的共同本征膜叫**磁特征膜**——后者在数学上就是 Hecke 特征层，而它的特征值是 $\pi_1(C)\to \hat G_{\mathbb{C}}$ 的局部系统〔KW06 §6, p.78–102；§8, p.116–122〕。

先精确写出定义。拓扑线算子作用在膜上，不是把膜映成自身，而是映成「若干份自身」：

$$X\,B\ \cong\ B\otimes V .$$

若 $V=\mathbb{C}^{k}$，就是 $k$ 份 $B$。这与 Hecke 特征层的定义式 $\mathrm{add}^{*}\mathcal{F}\simeq \sigma\boxtimes\mathcal{F}$ 是同一个句式：谱侧的那个「表示空间」在这里就是 $V$；而当算子族足够大时，唯一的可能是 $V$ 来自一个局部系统。**这就是「特征值」在物理里的全部含义：它是作用在膜上的一族自同态的「比例系数」，只不过系数是向量空间而不是数**〔KW06 §6, p.78–102〕。

最重要的例子是**零膜**。取 $\mathcal{M}_H$ 的一个光滑点 $x$，对应的膜是支在 $x$ 上的零膜 $B_x$，其 Chan-Paton 丛是摩天楼层。零膜是电特征膜：Wilson 算子的作用是把 Chan-Paton 丛 $U$ 换成 $U\otimes E_p(R)$，其中 $E_p(R)$ 是 $p\in C$ 处 universal bundle 的「表示版本」，$R$ 是 $G$ 的表示；而 $E_p(R)$ 作为 $p$ 的函数是 $C$ 上的一条平坦丛（在复结构 $J$ 下，$x$ 对应的 $(E,\hat\varphi)$ 就是 $C$ 上的平坦 $G_{\mathbb{C}}$-丛），所以零膜给出的特征值正是这个平坦丛。注意 $E_p(R)$ 一般只是一个**扭曲**向量丛，扭曲由平坦 $B$-场给出，这会让离散电通量发生平移——这是 §7 通量分析的内容〔KW06 §8, p.116–122；§7, p.103–115〕。

$S$-对偶把电特征膜换成磁特征膜。零膜在 $S$-对偶下变成的膜叫 F 型膜：它支在一个 Hitchin 纤维 $F_b$ 上，带一个秩 $1$ 的平坦 Chan-Paton 丛；它对应的是 Hecke 特征层与一个 holonomic $D$-模。这一步就是物理版的「特征层」：**电侧的特征值（平坦丛）在磁侧变成特征层的支集数据**〔KW06 §8, p.116–122〕。

为什么「一组交换算子的共同特征值」一定是一个局部系统，而不是一组数？因为算子按 $C$ 上的点 $x$ 与表示 $R$ 标号，而这些算子之间必须满足相容性：$\mathcal{M}_H$ 的一个点给出的不只是每点处的一个向量空间，而是这些向量空间沿 $C$ 的一个平坦丛结构。物理上这就是「把算子插入在 $x$ 处、再让 $x$ 沿 $C$ 移动」的连续性，数学上就是 $\pi_1(C)\to \hat G_{\mathbb{C}}$ 的同态。所以「磁特征膜的特征值是局部系统」不是把「数」换成「丛」的文字游戏，而是算子族相容性的必然结果；反过来，这也解释了为什么 Hecke 特征层的「特征值」必须是一个 Ĝ-局部系统，而不能是别的什么东西〔KW06 §6, p.78–102；§8, p.116–122〕。更精细地说，电特征膜不是单个零膜，而是对所有电通量 $e_0$ 求和的扭曲零膜之并；磁特征膜要对所有拓扑分支 $m_0$ 求和。因此对应的 Hecke 特征层支在 $M(G,C)$ 的全体分支上，而不只是主分支——这一点在数学上是「特征层可约、有多个分量」的物理来源〔KW06 §7, p.103–115；§8, p.116–122〕。

数学侧有一句几乎相同的话，正好可以对照。F09 指出：平坦 Ĝ-丛 $E$ 处的摩天楼层 $\mathcal{O}_E$ 显然是 Wilson 函子的特征层（张量一个摩天楼层等于乘以该点的纤维），因此 $\mathcal{F}_E=\mathcal{C}(\mathcal{O}_E)$ 必须满足 Hecke 特征性；Hecke 特征性由此得到一个「自然的解释」〔F09 §3, p.11〕。物理与数学在这里说的是同一件事，只是物理从「膜」出发、数学从「层」出发。读到这里应当回看 §2.6 的辨析：「特征值」是谱侧的对象（局部系统），「特征层」是自守侧的对象（$D$-模），而「本征膜」是把两者打包在一起的物理化身——它既是膜（有位置与 Chan-Paton），又携带特征值（平坦丛）。三者不可混同。

{{card:kw/concept/eigenbrane}}

{{card:kw/concept/hecke-eigensheaf}}

### 4.9 收口：$A$-膜 ↔ $D$-模，以及整条链的一句话

结论先行：最后一步翻译需要一个特殊对象——**典范余各向同性膜**（canonical coisotropic brane，简称 c.c. 膜）$B_{cc}$：它是 $T^{*}\mathrm{Bun}_G$ 上带特殊联络的 $A$-膜，作用是把任意 $A$-膜 $A$ 映成 $D$-模 $\mathrm{Hom}(B_{cc},A)$。由于 $\mathrm{Hom}(B_{cc},B_{cc})$ 正是（扭化一次的）微分算子层，开弦 BRST 算子就是 $\bar\partial$，$A$-膜范畴便被翻译成 $D$-模范畴。至此物理机器在 $\mathrm{Bun}_G$ 上产出 Hecke 特征层，其特征值是 Ĝ-局部系统〔KW06 §11, p.184–206；F09 §5.3, p.18–19〕。

c.c. 膜的定义是几何的：它支在整个 $\mathcal{M}_H$ 上，其 Chan-Paton 线丛的曲率满足 $F=(\mathrm{Im}\,\tau)\,\omega_J$，联络的一个显式形式由 Higgs 场与规范场的变分给出。它的特殊之处在于同时是 $(A,B,A)$ 型膜：对复结构 $I$ 与 $K$ 它是 $A$-模型膜，对 $J$ 它是 $B$-模型膜；正因为横跨两套模型，它才能当翻译器。若 $G$ 单连通，这样的膜在扭化一个平坦线丛的意义下唯一〔KW06 §11, p.184–206〕。

为什么 $\mathrm{Hom}(B_{cc},\cdot)$ 给出微分算子？把两个 c.c. 膜之间的开弦态算出来：它们是 $K_M^{1/2}\otimes\bigoplus_j\Omega^{0,j}$ 的截面，开弦 BRST 算子就是 $\bar\partial$，于是这个开弦代数（作为层）就是 $K_M^{1/2}$ 上的微分算子层。翻译函子因此把 $A$-膜送到 $D$-模；用 BZ26 的语言，这一步是「把 $D_X$-模看成量子化余切丛上的对象」的逆过程〔KW06 §11, p.184–206；BZ26 §4.2 p.19–20〕。物理上这就是量子化：$A$-模型是辛几何，$B$-模型是复几何，而 $D$-模是「量子化后的余切丛」上的对象。

顺带记下 c.c. 膜的一个技术细节，它让「翻译器」显得不那么任意。方程 $F=(\mathrm{Im}\,\tau)\omega_J$ 还有一个解：把 $F$ 与 Chan-Paton 联络同时取反也满足同样的方程；但在扭化一个平坦线丛之后两者等价，而若 $G$ 单连通，c.c. 膜在扭化平坦线丛的意义下唯一。这份刚性很重要：翻译器若真有两三个不等价的版本，「物理预言」就会含糊；事实是它足够唯一，才撑得起一句具体的对应。这也解释了为什么 §11 的论证虽不严格、结论却如此确定：膜的数据被方程锁死了〔KW06 §11, p.184–206〕。

这里有一个必须补上的严格性说明。上述翻译严格说来要定义在**叠** $\mathrm{Bun}_G$ 上，而不只是半稳定丛的模空间 $M(G,C)$；否则 Hecke 算子不可见。W08 明确把这一点列为「通常 GLC 陈述为何住在叠上」的理由，并在 §6 用无穷维商把叠重新解释成四维理论的来源〔W08 §3.1, p.4–5；§6, p.10–14〕。数学上严格的替代路线是 Nadler–Zaslow 的 $A$-膜/$D$-模对应〔F09 §5.2, p.19〕；物理的 c.c. 膜论证不构成证明，但它准确预言了正确的范畴。

F09 还把这个两步翻译画成一个三角 (5.3)：上边是镜像对称 (5.2)，下边是范畴 Langlands (3.1)，竖边是 $A$-膜到 $D$-模的翻译 (5.4)。三角的价值不在新增一条定理，而在把「物理对偶」与「几何对应」的分工摆清楚：镜像负责把 $B$-膜搬到 $A$-膜，$B_{cc}$ 负责把 $A$-膜搬到 $D$-模，复合才是几何 Langlands。F09 明确说竖边「has not yet been made mathematically rigorous」；所以这个三角是路线图，不是证明〔F09 §5.3, p.18–19〕。

![F09 的三角 (5.3)：B-膜、A-膜与 D-模](../assets/f09-triangle.svg)

*图 4-1：F09 的三角 (5.3)，据 p.18–19 重画；三条边分别是 (5.2)、(5.4)、(3.1)。*

{{card:frenkel09/concept/gauge-theory-langlands-bridge}}

{{card:frenkel09/deriv/sdual-to-triangle}}


现在可以把 §4.2–§4.9 合成一句话：**扭化（旋钮 $\Psi$）→ 紧化到 $C$（舞台 $\mathcal{M}_H$）→ $S$-对偶变成二维镜像对称（$B(J)\simeq A(K)$）→ 线算子作用于膜、定义本征膜（特征值是局部系统）→ c.c. 膜把 $A$-膜翻译成 $\mathrm{Bun}_G$ 上的 $D$-模。** 于是物理机器在 $\mathrm{Bun}_G$ 一侧造出 Hecke 特征层，而它的特征值是 Ĝ-局部系统——这正是几何 Langlands 主定理在物理侧对应的陈述（非分歧、de Rham 版本）。物理猜对了自守侧为什么是 $D$-模：不是因为物理「想」给 $D$-模，而是因为 $A$-膜的边界条件在 c.c. 膜翻译下自然落在微分算子层上。

{{card:kw/concept/canonical-coisotropic-brane}}

### 4.10 物理预言的边界与更远的图景

结论先行：物理推导只覆盖非分歧情形，而且它停在「物理上可信」——它没有、也不应被当成证明。但这条链的每一段后来都被数学以不同方式吸收：镜像对称的 Hitchin 侧被定理化，abelian 化极限成为已证的 Dolbeault 对应，而 2024 年五部曲证的是完整陈述的非分歧情形〔BZ26 §4.1 p.18–19；SCH26 定理 2.11, p.18〕。剩下未被吸收的部分，正好标出物理图像的真实边界。

第一条边界是**非分歧**。KW06 只做非分歧情形，没有 puncture 与抛物结构；分歧情形在 W08 §4 处理驯顺分歧、§5 处理野分歧，在那里曲面上的局部系统换成带极点的亚纯联络〔W08 §4, p.5–7；§5, p.7–10〕。物理侧也有对应的入口：Gukov–Witten 的表面算子在四维里支在 $\Sigma\times x$ 上，紧化后给出带正则奇点的 Higgs 丛模空间 $\mathcal{M}_H(G,x)$，它与 Ĝ 侧的对应物仍然有对偶 Hitchin 纤维化、镜像对称仍是纤维 $T$-对偶；这与用 Kac–Moody 临界层共形场论得到的结论一致〔F09 §5.4, p.20–21〕。

第二条边界是**二维共形场论的角色**。KW06 自陈未能阐明它在几何 Langlands 中的用处；而 BZ26 指出，五部曲里最关键的构造——Kac–Moody 局部化给出的尖点层——其周期**不是拓扑的**，它依赖 $C$ 的复结构，属于共形/全纯量子场论而不是拓扑场论〔BZ26 §5.5 p.25–26〕。这正是 §3 埋下的接缝：五部曲的 Kac–Moody 机器不是从 KW 的拓扑机器里直接长出来的，物理侧缺的这块，数学侧自己补上了。与之相对，Whittaker 周期在物理上倒是有干净的入口——它对应 Nahm 极点的边界条件，微观上等于 Hitchin 截面〔BZ26 §5.4 p.23–24〕。

第三条边界是 **§12 的诚实度指标**。前面所有膜都定义在有效二维理论里；装回四维时，三类膜对应三类边界条件：零膜对应 $(B,B,B)$，Hitchin 纤维膜对应 $(B,A,A)$，c.c. 膜对应 $(A,B,A)$；四维中保持 $1/4$ 超对称的边界条件对应二维中 $1/2$ BPS 的膜。而在 Higgs 丛可约的点上，两种构造零膜的方式可能给出不同的膜，装回四维并不唯一〔KW06 §12, p.207–222〕。这就是为什么读 §11 时觉得「对应是严格的」是一种错觉：它是有效理论的严格。

那么哪些部分被数学吸收了？至少三块。其一是镜像对称的 Hitchin 侧：对偶 Hitchin 纤维化加纤维 $T$-对偶的 SYZ 图像，Hausel–Thaddeus 在 $SL_n/PGL_n$ 情形验证了它的若干推论〔F09 §5.1, p.15–17；W08 §3, p.3–5〕。其二是 Dolbeault 版（abelian 化极限）：在 Hitchin 基的一般点上，Donagi–Pantev 证明了 $\mathrm{QCoh}(\mathrm{Higgs}_G)$ 与 $\mathrm{QCoh}(\mathrm{Higgs}_{\hat G})$ 的等价，逐纤维由 Fourier–Mukai 变换给出——这正是 SYZ 镜像的代数版本，也是 KW 机器在 $\hbar\to0$ 的半经典影子〔BZ26 §4.1 p.18–19〕。其三是 Whittaker/oper 的物理入口与五部曲的接续：oper 作为特征值只占 $\mathrm{LocSys}_{\hat G}$ 的半维子簇，而任何不可约局部系统在有限多点之外都有 oper 结构，这把物理的「Hitchin 截面」与五部曲的谱侧几何接了起来〔BZ26 §5.5 p.25–26〕。

还有一块物理侧完全没有覆盖、但数学已经处理得很深的内容：**内窥（endoscopy）**。在 F09 的叙述里，最温和的一类奇点来自「带有限自同构群的平坦 Ĝ-丛」——在经典 Langlands 里正是内窥对象，用于稳定迹公式。最简单的例子是 $\hat G=PGL_2$ 里的 $O_2=\mathbb{Z}_2\ltimes\mathbb{C}^{\times}$：把平坦 $PGL_2$-丛约化到 $O_2$ 后，自同构群是 $\mathbb{Z}_2$，对应的点是 $\mathrm{LocSys}_{\hat G}$ 的 $\mathbb{Z}_2$-orbifold 点；该点处的 $B$-膜范畴是 $\mathrm{Rep}(\mathbb{Z}_2)$，有两个不可约对象 $B_\pm$。在 $A$-模型一侧，对偶的 Hitchin 纤维分裂成两个不可约分支 $F_1,F_2$，各带一个「分数」$A$-膜；两个分支无法区分——这个表面矛盾由等价函子里一个非平凡的 $\mathbb{Z}_2$-gerbe 扭曲化解，而这正说明 KW 的框架在奇异纤维处失效、需要推广。F09 还用椭圆曲线给出了二维图像：$B$ 侧纤维是一条带二重点的射影直线，$A$ 侧是两个交于两点的 $\mathbb{P}^{1}$〔F09 §6.1, p.22–24〕。物理上，内窥对应「更多的边界条件/规范群对偶」；F09 §6.2 把它与更一般边界条件的 $S$-对偶、以及 Arthur 的 $SL_2$ 联系起来〔F09 §6.2, p.25–28〕。这些内容超出 KW06 的射程，也是「物理图像不完备」最清楚的证据。

![F09 §6.1 的对偶奇异 Hitchin 纤维](../assets/f09-singular-fibers.png)

*图 4-2：F09 §6.1（p.23）的对偶奇异纤维。左：$A$-模型侧，$G=SL_2$，两条 $\mathbb{P}^{1}$ 在两点相交；右：$B$-模型侧，${}^LG=SO_3$，带二重点的射影直线。据原图重排，仅作示意。*

F09 §6.2 把内窥再推一步，给出边界条件的精确图像。设 $\sigma$ 是四维超 Yang–Mills 的额外标量；在 $B$-模型侧，BPS 方程要求 $\sigma$ 被平坦联络 $\nabla=A+i\varphi$ 杀死，所以对一般（无连续自同构）的平坦丛有 $\sigma\equiv0$。但对有连续自同构的平坦丛，$\sigma$ 必须保留。Gaiotto–Witten 的结论是：非 Abel 理论中 Neumann 边界条件的 $S$-对偶不是朴素 Dirichlet，而是 $\sigma$ 在边界有极点、并解 Nahm 方程的边界条件；这个极点由主 $\mathrm{SL}_2$ 嵌入 $\mathfrak{sl}_2\to\hat{\mathfrak g}$ 决定。于是 Arthur 的 $\mathrm{SL}_2$ 不是外加的表示论输入，而是 $S$-对偶边界条件的几何。反过来，$\operatorname{Bun}_G$ 上的常值层对应 $\varphi=0$ 的拉格朗日膜；对 $G=\mathrm{GL}_n$，它的 Hecke 特征值是 $H^\bullet(\mathbb{P}^{n-1},\mathbb{C})$ 的分次向量空间，正是主 $\mathrm{SL}_2$ 的 $n$ 维表示的分次。更一般地，增强模空间 $\widetilde{\mathcal M}_H(G)$ 与 $\widetilde{\mathcal M}_H(\hat G)$ 是 DG 叠，额外数据来自 Higgs 丛的无穷小自同构与 $\sigma$ 的非零值〔F09 §6.2, p.27–28〕。

F09 末尾还给 $S$-对偶一个更远的解释：四维 $\mathcal N=4$ 超 Yang–Mills 来自六维 $(0,2)$ 理论在椭圆曲线 $E_\tau=\mathbb{C}/(\mathbb{Z}+\mathbb{Z}\tau)$ 上的紧化；$\mathrm{SL}_2(\mathbb{Z})$ 对 $\tau$ 的作用不改变 $E_\tau$，所以耦合常数被 $\mathrm{SL}_2(\mathbb{Z})$ 联系的理论彼此等价，其中 $\tau\mapsto-1/\tau$ 就是 $S$-对偶。F09 自己把六维理论称为「mysterious」、把这段称为「elegant explanation」；它是物理启发，不是数学证明，也不能替代 §3 的五部曲〔F09 §6.2, p.29〕。


更远一点的画面里，物理启发还给出了一个 TQFT 层级：闭曲面给范畴、$S^{1}$ 给 $(\infty,2)$-范畴、$S^{2}$ 给线算子、三维流形给向量空间，它与几何 Langlands 的「点—范畴—函子」结构同形。编者按：这一层级是解释性框架与启发式，不是定理，本节不把它当作论证的一环。其中「四维 TQFT 的 $S$-对偶等价（automorphic 4d A-模型 $\Psi=0$ ↔ spectral 4d B-模型 $\Psi=\infty$）、黎曼面给二维 TQFT、边界条件给范畴、三维流形给向量空间（证得 GLC 后为 skein 模）」的规范表述见〔BZ26 §6.2 p.29–30〕；而 $S^{1}$ 给 $(\infty,2)$-范畴、$S^{2}$ 给线算子这一维度层级属于 Ben-Zvi–Nadler 的 Betti 框架，本页只作提示、不展开。

回到方法论：物理直觉在这里的正确用法是**猜定理、猜范畴、猜归一化**，而不是替代证明。它擅长回答「自守侧应该是什么范畴」「谱侧应该住什么」「Hecke 作用应该怎么对角化」这类形状问题；它不擅长回答「奇异支撑怎么处理」「特征 $p$ 怎么办」这类技术问题——后者恰恰是五部曲花掉绝大部分篇幅的地方。把这条界线记住，就不会把 §4 读成 §5 的替代品〔SCH26 定理 2.11, p.18；BZ26 §5.5 p.25–26〕。

最后必须把「物理预言与数学定理的对应关系」讲清楚，这是本节的结论之一。KW06 预言的是一个**非分歧、de Rham 版本**的范畴等价：自守侧是 $\mathrm{Bun}_G$ 上的 $D$-模，谱侧是 Ĝ-局部系统，Hecke 算子被谱侧对角化。2024 年五部曲证明的定理在特征 $0$ 时对 de Rham、Betti、étale 三个版本都成立〔SCH26 定理 2.11, p.18〕；特征 $p$ 的情形目前只在开闭的 $\mathrm{LocSys}'_{\hat G}$ 上成立〔SCH26 定理 2.12, p.18〕。因此物理预言的「射程」恰好覆盖已证定理的非分歧 de Rham 那一块，而分歧、量子（其他 $\Psi$）、相对版本都不在射程内——这些正是 §5 要谈的开放问题。

{{card:bzg/concept/physics-s-duality}}

### 4.11 小结、易错点与给 §5 的接口

结论先行：§4 的整条链可以压缩成一句话：**4d $N=4$ 超 Yang–Mills 的扭化族在黎曼面上紧化，给出 Hitchin 模空间上的二维镜像对称；线算子在二维的作用就是 Hecke 修改；c.c. 膜把 $A$-膜翻译成 $D$-模；于是物理机器在 $\mathrm{Bun}_G$ 上生产出以 Ĝ-局部系统为特征值的 Hecke 特征层。** 物理猜对了形状，数学在 2024 年补上了证明；剩下的分歧、量子与相对版本，是 §5 要谈的。

```mermaid
flowchart LR
  S["4d N=4 SYM<br/>规范群 G，复耦合 τ"] --> T["拓扑扭化<br/>一族 4d TQFT，标签 Ψ"]
  T --> C["紧化到黎曼面 C<br/>M = Σ × C"]
  C --> H["Hitchin 模空间 M_H<br/>超凯勒 I / J / K，可积系统"]
  H --> M["S-对偶 = 二维镜像对称<br/>B(J) 与 A(K) 等价"]
  M --> L["膜与线算子<br/>Wilson / 't Hooft"]
  L --> E["本征膜<br/>特征值是局部系统"]
  E --> P["Ĝ-局部系统<br/>谱侧 LocSys"]
  E --> A["c.c. 膜翻译<br/>A-膜 到 D-模"]
  A --> G["Hecke 特征层<br/>自守侧 D(Bun_G)"]
  P --> G
```

回看三个提醒：物理推导不是证明；KW06 只做非分歧；§12 与二维共形场论两处空白标出了物理图像的边界。这三条不是「免责声明」，而是本节内容的组成部分——它们决定了物理侧能猜什么、不能猜什么。

给下一节的接口只有一句：物理侧最深的两个延伸——四维 TQFT 的层级与相对 Langlands——正是 §5 要谈的开放问题；本节留下的三条接缝（Kac–Moody 局部化不是拓扑的、分歧情形未被物理覆盖、相对版本只有一点物理影子）将在那里接上。

> **易错点 / 常见误解**
>
> 1. **把 $S$-对偶当成 $G\leftrightarrow G$ 的同群对偶。** $S$-对偶交换的是 $G$ 与 Langlands 对偶群 Ĝ，两者一般不同构：$SU(N)$ 对 $PSU(N)$，$Sp(k)$ 对 $SO(2k+1)$；只有 $SO(2k)$、$E_8$ 这类自对偶群才是同群〔KW06 §2, p.6–15；W08 §2, p.2〕。
> 2. **把 $\Psi$ 当成耦合常数。** 耦合是 $\tau$；拓扑场论只依赖 $\Psi$，$\tau$ 与 $t$ 的其余信息是描述冗余，$t=\pm i$ 时 $\Psi=\infty$ 与 $\tau$ 完全无关，且任一 $\Psi$ 都能在弱耦合下实现〔KW06 §3, p.16–37〕。
> 3. **把物理推导当成证明。** KW06 每一步都是物理上高度可信的论证，但没有一步是定理；2024 年五部曲才是证明，且证的是特征 $0$ 的 de Rham/Betti/étale 三版本〔SCH26 定理 2.11, p.18〕。
> 4. **把本征膜当成普通膜或「特征向量」。** 本征膜满足 $XB\cong B\otimes V$，特征值是向量空间乃至局部系统，不是数；本征膜既是膜又携带特征值，是 Hecke 特征层的物理化身〔KW06 §6, p.78–102〕。
> 5. **把 $\mathcal{M}_H$ 当成 $\mathrm{Bun}_G$。** $\mathcal{M}_H$ 是二维 sigma 模型的靶空间与可积系统，只是「几乎」等于 $T^{*}\mathrm{Bun}_G$（含 $T^{*}M_{\mathrm{st}}$ 为 Zariski 开集）；自守侧的叠是 $\mathrm{Bun}_G$，两者靠 c.c. 膜与量子化联系〔W08 §3.1, p.4–5；KW06 §11, p.184–206〕。
> 6. **把 $N=4$ SYM 的 $S$-对偶当成已证的几何 Langlands。** $S$-对偶是有强证据的物理对偶；GLC 是已证的范畴等价；物理只给出启发式推导，且只覆盖非分歧 de Rham 情形，分歧与量子版本均超出射程〔KW06 §1, p.2–5；SCH26 定理 2.11, p.18〕。
> 7. **把 't Hooft 算子与 Wilson 算子混为一谈。** Wilson 线是电侧、按 $G$ 的表示标号、对应张量积式 Hecke 作用；'t Hooft 线是磁侧、按 Ĝ 的表示标号、对应丛修改式 Hecke 作用；$S$-对偶交换两者，$\Psi=0$ 与 $\Psi=\infty$ 是它们各自的舒适区〔KW06 §6, p.78–102；§9, p.123–147〕。
> 8. **以为镜像对称只关于 Calabi–Yau 流形。** 这里的镜像对称是超凯勒、非紧的 $\mathcal{M}_H$ 上的对偶 Hitchin 纤维化加纤维 $T$-对偶（SYZ），不是 CY 三维流形的镜像；它还对 $C$ 的复结构不敏感〔W08 §3, p.3–5；F09 §5.1, p.15–17〕。

## §5 现状与展望

**全节导读**：读完前四节，读者真正想要的是三个判断——几何 Langlands 究竟证到了哪一步？剩下的问题里哪些离五部曲最近？如果要自己做，应该从哪一篇、哪一节读起？本节先给判决和一张状态盘，只分「已证／部分／猜想／未动」四档，每行标依据；再按离五部曲技术栈由近到远排八个开放问题，并把 §4 留下的三条接缝逐一接上；然后把几何 Langlands 放回算术 Langlands、函数域 Langlands、表示论、辛几何与数学物理四张地图；接着诚实交代形式化现状；最后给四条按目的划分的阅读路线，并回到 §0 的罗塞塔石碑，区分已证与未证，给出一个可执行的下一步。

### 5.1 先给判决：一张状态盘

**本节回答**：几何 Langlands 现在究竟证到了哪一步？先给一句话判决，再用一张状态盘把每个对象钉进「已证／部分／猜想／未动」四档。

一句话判决：**2024 年五部曲把「非分歧、特征 0 曲线、层化版本」的几何 Langlands 从猜想变成了定理；函数域版本经取 Frobenius 迹也成为定理；正特征在开闭子叠 $\mathrm{LocSys}'$ 上成立；除此之外的一切——数域、局部、量子、Dolbeault 完整版、分歧、一般正特征——仍是猜想、部分结果或未动。** 三个限定词不能省：「非分歧」「特征 0」「层化」（自守侧取成 D-模或相应的层范畴，而不是函数空间）。省掉任何一个，「已证」都会变成误读。

{{card:bzg/concept/glc-overview}}

状态盘如下。状态只取四档；「部分」指已有定理但覆盖不全；依据列里，已证写定理编号，猜想写猜想编号，无法核实的判断标〔编者按〕。

| 对象或问题 | 状态 | 依据 | 备注 |
| --- | --- | --- | --- |
| 特征 0 · de Rham | 已证 | 〔SCH26 定理 2.11 p.18〕 | 五部曲主定理；$D(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\check G})$ |
| 特征 0 · Betti | 已证 | 〔SCH26 定理 2.11 p.18〕 | 谱作用近乎形式化；与 de Rham 经 Riemann–Hilbert 相通 |
| 特征 0 · étale | 已证 | 〔SCH26 定理 2.11 p.18〕 | 受限变差版本；不需要 $\mathrm{LocSys}'$ |
| 正特征 · $p$ 充分大 | 部分 | 〔SCH26 定理 2.12 p.18〕 | 等价只在开闭子叠 $\mathrm{LocSys}'\subset\mathrm{LocSys}$；$\mathrm{SL}_n$ 已知两者相等 |
| 函数域 $\mathbb{F}_q$ | 已证 | 〔SCH26 定理 1.7 p.8；定理 2.2 p.12〕 | $A_c(\mathrm{Bun}_G(\mathbb{F}_q))\cong\Gamma(\mathrm{LocSys}',\omega)$ |
| 正特征 · 一般 $p$ | 部分 | 〔BZ26 §6.1.2 p.29〕 | Gaitsgory–Raskin 2025（GR25）从特征 0 推出非分歧猜想的「一大部分」 |
| 局部几何 Langlands | 猜想 | 〔CL23 猜想 1.4.1 p.10〕 | 临界情形 FLE 已是定理〔CL23 定理 15.2.1 p.73〕 |
| 量子几何 Langlands | 猜想 | 〔CL23 猜想 1.5.1 p.11〕 | FLE 是其边界值〔CL23 §15.4 p.73–74〕 |
| Dolbeault 版 | 部分 | 〔BZ26 §6.0.4 p.27；§4.1 p.18〕 | DP12 证到一般点；PT25 提出覆盖整个 Hitchin 基的新形式 |
| 分歧情形 | 部分 | 〔BZ26 §6.0.1 p.26〕 | 驯顺几何 Satake 已证；一般驯顺 GLC 未证，野分歧更远 |
| 数域 | 未动 | 〔SCH26 问题 1.2 p.3；注 1.9 p.10〕 | 没有 $X_{\mathbb{F}_q}$ 的类比，第一步即失效 |
| 函子性、一般同态 $\check G'\to\check G$ | 未动 | 〔编者按〕 | 五部曲陈述未含；仅限同构 $G\cong\check G'$ 的情形 |

{{card:glc1/conjecture/glc-conjecture}}

三档「已证」不是同一件事。de Rham、Betti、étale 三个设定由 Riemann–Hilbert 对应与受限变差互相连接，五部曲的证明主体在 de Rham 设定〔CL23 主定理 p.76〕；Betti 版的谱作用是近乎形式化的；étale 版在 $\mathbb{C}$ 上是 Betti 与 de Rham 之间的「公共核心」〔BZ26 §5.1.1 p.22〕。函数域版本是推论：对定理 2.12 的等价取 Frobenius 迹，就得到定理 1.7 的 $T$-等变同构；而「取迹之后确实回到自守形式空间」本身并不平凡，由定理 2.2 保证〔SCH26 定理 2.2 p.12；p.19〕。

「部分」是最需要小心的一档。正特征的等价只在 $\mathrm{LocSys}'$ 上成立，$\mathrm{LocSys}'$ 是混合特征 étale 层的奇异支撑条件切出的开闭子叠；对 $\mathrm{SL}_n$ 已知它等于整个 $\mathrm{LocSys}$，一般群是猜想〔SCH26 定理 2.12 p.18〕。「分歧」也是部分：驯顺分歧的几何 Satake 已被 Bezrukavnikov 证明，并由此得到驯顺 GLC 的精确表述，但一般情形仍未证，完整的分歧版本需要先有局部几何 Langlands〔BZ26 §6.0.1 p.26〕。

「未动」不等于「无人做」。数域整体情形没有 $X_{\mathbb{F}_q}$，SCH26 说这一策略「在第一步就不可修复地失效」〔SCH26 注 1.9 p.10〕；但 $p$-进局部与实数局部已经通过 Fargues–Fontaine 曲线、twistor-$\mathbb{P}^1$ 成为非分歧几何 Langlands 的 literally 特例〔BZ26 §6.1.1 p.28；SCH26 注 2.13 p.19〕。准确的总结是：数域整体未动，数域局部已借道几何 Langlands。

> **易错点 / 常见误解**
>
> 1. **「几何 Langlands 已证」不等于「Langlands 纲领已证」。** 已证的是特征 0 曲线、非分歧、层化版本；数域原版仍是猜想〔SCH26 注 1.9 p.10〕。
> 2. **函数域版本不是第二条独立证明。** 它是定理 2.12 取 Frobenius 迹的推论〔SCH26 p.19〕；把它当成独立路线，会错过「范畴等价强于函数等式」这个要点。
> 3. **把 $\mathrm{LocSys}'$ 当成技术小瑕疵。** 它对应混合特征 étale 奇异支撑的实质困难；对一般群，$\mathrm{LocSys}'=\mathrm{LocSys}$ 本身是开放问题。
> 4. **把「未动」理解成「毫无进展」。** 数域局部与实数侧已经是非分歧 GLC 的特例〔BZ26 §6.1.1 p.28〕；未动的是整体。

### 5.2 开放问题：从五部曲身边到最远处

**本节回答**：剩下的问题里，哪些离五部曲的技术栈最近、哪些最远？每个问题该从哪里开始读？

排序标准只有一条：一个问题离五部曲的技术栈有多近——需要补的是已有机器的一个缺口，还是要另造一台机器。按此从近到远排八个问题，每个写四件事：问题是什么、为什么难、最好进展、第一步读什么。§4 结尾留下的三条接缝在这里各归其位：Kac–Moody 机器非拓扑接问题四，分歧未被物理覆盖接问题五，相对 Langlands 只有物理影子接问题八。

**问题一：谱侧的子叠何时等于整个叠（$\mathrm{LocSys}'=\mathrm{LocSys}$）？**
问题是什么：定理 2.12 的范畴等价定义在开闭子叠 $\mathrm{LocSys}'\subset\mathrm{LocSys}$ 上，$\mathrm{LocSys}'$ 由混合特征 étale 层的奇异支撑条件切出。问：对哪些 $(G,p)$ 有 $\mathrm{LocSys}'=\mathrm{LocSys}$，从而定理给出整个叠上的等价？
为什么难：正特征侧的证明用 Witt 向量提升加退化，退化极限的奇异支撑可能落在幂零锥之外，这正是 $\mathrm{LocSys}'$ 出现的原因〔SCH26 §2 p.18〕；一般群的提升与退化没有显式描述。
最好进展：$G=\mathrm{SL}_n$ 已知；文献脚注指出 $p$ 不应是 $G$ 的挠素数，这与「$p$ 充分大」是两个条件，五部曲把两者并列〔SCH26 定理 2.12 p.18〕。于是自然猜测：固定 $G$ 只有有限多个坏素数。
第一步读什么：SCH26 §2 中定理 2.12 的证明策略段（p.18–19），再读 AG15 的奇异支撑。

{{card:glc/concept/restricted-local-systems}}

**问题二：一般正特征——能否去掉「$p$ 充分大」？**
问题是什么：定理 2.12 要求 $p$ 大于由 $G$ 决定的常数。能否对一般 $p$（包括小素数）证明完整的正特征 GLC？
为什么难：正特征没有 Riemann–Hilbert 可用，Witt 提升需要 $p$ 足够大以避开挠现象与 Frobenius 退化；小 $p$ 会出现额外的幂零与挠结构，等价必须换陈述。
最好进展：GR25（arXiv:2508.02237）证出正特征非分歧猜想的一大部分〔BZ26 §6.1.2 p.29〕；「一大部分」的边界正是小素数现象。这与问题一是同一技术链条的两端：一端放宽 $p$，一端放宽子叠。
第一步读什么：BZ26 §6.1.2 p.28–29 的综述段与 GR25 引言，对照 SCH26 定理 2.12 p.18 的假设。读者应特别核对 GR25 的归约在哪些 $p$ 上失效——它的标题「从特征 0 推出正特征」已经把策略写在明面上，剩下的问题是归约每一步对 $p$ 的要求能否量化。

**问题三：Dolbeault 版与 Hitchin 系统——把退化情形补全**
问题是什么：Dolbeault 猜想断言 $\mathrm{QCoh}(\mathrm{Higgs}_G)$ 与 $\mathrm{QCoh}(\mathrm{Higgs}_{\check G})$ 逐纤维 Fourier–Mukai 等价（BZ26 的式 (4.1)）；它是 GLC 的「退化」版本，$G\leftrightarrow\check G$ 完全对称。
为什么难：Hitchin 基上有奇异纤维与整体幂零锥，逐纤维等价在奇异点不收敛为整体等价；缺的是一个整体函子，而不是更多纤维计算。
最好进展：DP12 在一般点证明；PT25 受 DT/GIT 启发提出覆盖整个 Hitchin 基的新形式〔BZ26 §6.0.4 p.27〕；SYZ 镜像给出几何直觉〔F09 §5.1 p.15–16〕。
第一步读什么：BZ26 §4.1 p.18–19 与 §6.0.4 p.27，再回 F09 §5.1。一个容易忽略的点：Dolbeault 版的陈述只用 Hitchin 模空间上的相干层，不出现 $\mathrm{IndCoh}$ 与奇异支撑，所以它既是 GLC 的退化，也是一块可以独立攻打的阵地——攻下它不必先攻下五部曲的机器，也不需要理解分歧。

{{card:bzg/concept/dolbeault-glc}}

**问题四：量子 Langlands——把 FLE 从边界推出去**
问题是什么：猜想 1.5.1 断言 $LG\text{-}\mathrm{Mod}_\kappa\simeq L\check G\text{-}\mathrm{Mod}_{\check\kappa}$ 的「几乎等价」，水平满足 $\kappa=\kappa_{\mathrm{crit}}+c\,\kappa_{\mathrm{Kil}}$、$\check\kappa=\check\kappa_{\mathrm{crit}}+c^{-1}\check\kappa_{\mathrm{Kil}}$，$c\to0$ 时退化为 FLE。能否对 $c\ne0$ 证明？
为什么难：非临界水平没有 oper 这样的显式谱侧模型；两侧都是表示论对象，缺一个几何靶；Betti（量子群）与 de Rham（仿射 Kac–Moody）两个版本还要统一。这里接上 §4 的第一条接缝：Kac–Moody 局部化只在 D-模设定存在〔SCH26 p.19〕，而物理侧是丢掉度规依赖后的拓扑理论〔BZ26 §6.2 p.29〕；所以物理的拓扑机器只能猜形状，量子化必须自己造机器。
最好进展：FLE 已证〔CL23 定理 15.2.1 p.73〕；量子局部对应的五行猜想写成表格〔CL23 §15.4 p.73–74〕；BZ26 指出量子 GLC 为仿射 Kac–Moody 与量子群的非临界表示提供整体几何语境，关键局部输入是 FLE，最精细的版本回溯到 Drinfeld–Kohno 与 Kazhdan–Lusztig〔BZ26 §6.0.4 p.27〕。
第一步读什么：CL23 §15.2–15.4 p.72–74，先读定理 15.2.1，再读 §15.4 的水平公式。

{{card:bzg/concept/quantum-glc}}

**问题五：分歧——驯顺已有一半，野分歧几乎空白**
问题是什么：一般分歧曲线的 GLC。自守侧允许分歧点处的抛物结构，谱侧是分歧局部系统；驯顺情形有精确陈述，但一般驯顺情形仍未证，完整的分歧版本需要局部几何 Langlands，野分歧更远〔BZ26 §6.0.1 p.26〕。
为什么难：分歧把整体问题归约到局部，而局部 GLC 本身是猜想（问题六）；野分歧的局部系统没有驯顺情形的轨道积分理论；物理侧只覆盖非分歧，表面算子只给出正则奇点即一阶极点的情形〔F09 §5.4 p.20–21〕。
最好进展：Bezrukavnikov 把几何 Satake 推广到驯顺分歧，并由此给出驯顺 GLC 的精确表述，但一般情形仍未证〔BZ26 §6.0.1 p.26〕；Gukov–Witten 表面算子与 Hitchin 模空间的对应给出驯顺的物理图像〔F09 §5.4 p.20–21〕。
第一步读什么：BZ26 §6.0.1 p.26，然后 F09 §5.4 p.20–21，最后看 CL23 §1.3 p.9 为什么把分歧排除在主线之外。

{{card:bzg/concept/ramified-glc}}

**问题六：局部几何 Langlands——从一行扩成一张表**
问题是什么：猜想 1.4.1 断言 $LG\text{-}\mathrm{Mod}\simeq\mathrm{QCohCat}(\mathrm{LocSys}_{\check G}(D^\circ))$ 的「几乎等价」，把球面、旗簇、整体自守、Whittaker、临界 Kac–Moody 五类对象分别对应到谱侧五种 $\mathrm{QCoh}$ 变体；取 $\mathrm{Hom}$ 范畴可恢复八条已证定理。
为什么难：两侧都是 $(\infty,2)$-范畴，$\mathrm{QCoh}$ 与其凝聚或重整化变体的不匹配正是「几乎」二字的来源；临界 FLE 只覆盖 Kac–Moody 那一行；要把一行扩成整张表，需要因子化与 Ran 空间上的相容性。
最好进展：FLE〔CL23 定理 15.2.1 p.73〕及其因子化版本〔CL23 §15.5 p.74–75〕；猜想中列出的八条已证定理——导出几何 Satake、ABG、FGKV98、Raskin 等——是它的 $\mathrm{Hom}$ 影子。
第一步读什么：CL23 §1.4 p.9–10 的猜想表格与八条恢复，再读 §15 p.71–75。还有一个技术障碍值得单独点出：「几乎」背后是 $\mathrm{QCoh}$ 该用哪个模型——普通 $\mathrm{QCoh}$、$\mathrm{IndCoh}$ 还是某种重整化版本——不同选择会改变表格里哪几行成立，而这些选择之间如何比较，目前只有零散结果。

{{card:bzg/concept/local-langlands}}

**问题七：数域——连陈述都还没有**
问题是什么：几何 Langlands 在数域上的类比物是什么？SCH26 把 Langlands 纲领的中心问题写成「描述带 Hecke 算子代数 $T$ 作用的 $A(M/\Gamma)$」〔SCH26 问题 1.2 p.3〕；几何版靠 $X_{\mathbb{F}_q}$ 这个底空间，数域没有它。
为什么难：SCH26 明说数域情形「在第一步就不可修复地失效」，且「不太可能靠范畴等价取 Frobenius 迹得到」；脚注的 3-流形类比说明函数域是圆上纤维化的 3-流形，而数域只是 3-流形〔SCH26 注 1.9 p.10〕。
最好进展：$p$-进局部（Fargues–Scholze）与实数局部（Ben-Zvi–Nadler、Scholze）已成为非分歧 GLC 的特例〔BZ26 §6.1.1 p.28；SCH26 注 2.13 p.19〕；整体仍是空白。
第一步读什么：SCH26 问题 1.2 p.3 与注 1.9 p.10，再读 BZ26 §6.1.1 p.28。因此问题不只是技术性的：要先回答数域的「曲线」应该是什么。Fargues–Fontaine 曲线只在局部给出这个底空间，整体版本仍缺一个能把所有素位装进去的几何对象。

**问题八：相对 Langlands 与 4d TQFT 层级——物理侧最深的两个延伸**
问题是什么：相对 Langlands 研究「哪些测量该配哪些测量」——periods 的匹配，$L$-函数只是最著名的一个〔BZ26 §5.2 p.22〕；4d TQFT 层级说，证完 GLC 之后应得到 3-流形上的向量空间 $A_G(M)$，它与 $\mathrm{Loc}_{\check G}(M)$ 上的函数空间对偶，量子化后成为 skein 模〔BZ26 §6.2 p.29–30〕。这两个纲领如何精确化？
为什么难：periods 是 $\mathrm{Hom}$ 空间层面的数据，需要把范畴等价升级为「带边界、带缺陷的等价」；3-流形版本要求整个范畴的映射类群作用与拼接规则，目前只有 Betti 形式有清晰表述。
最好进展：BZ26 §6.2 p.29–30 给出层级图景与 3-流形陈述；〔BZSV24；Gan〕 系统化相对纲领；内窥与 Arthur $\mathrm{SL}_2$ 在物理侧有影子〔F09 §6.1 p.22–24；§6.2 p.25–28〕但远未覆盖——这正是 §4 的第二、三条接缝。
第一步读什么：BZ26 §5.2 p.22 与 §6.2 p.29–30，再读 F09 §6 p.22–28。

{{card:bzg/concept/relative-langlands}}

> **易错点 / 常见误解**
>
> 1. **把开放问题当成「无人做」。** 每个问题都有当期进展；「开放」指没有完整证明，不是没有文献。
> 2. **把排序当成重要性排序。** 这里按技术距离排，数域问题最远不等于最不重要；相反它才是原始目标。
> 3. **把物理图景当成答案。** §4 的 TQFT 层级给的是「应该有什么」，不是构造；把物理推导当证明，是本节反复警告的错误。

### 5.3 与其它纲领的关系

**本节回答**：几何 Langlands 在算术 Langlands、函数域 Langlands、表示论、辛几何与数学物理这四张地图上分别站在哪里？

四小节各回答一句：几何 Langlands 在这张地图上的位置。每条给一到两篇文献与仓库中的中译工程路径，便于按图索骥。

#### 5.3.1 与算术 Langlands

几何 Langlands 不是算术 Langlands 的特例，而是它的「函数域加层化」类比物：对偶群、Hecke 算子、自守表示三件套逐项对应，但底空间从 $\mathrm{Spec}\,F$ 换成曲线 $X$，把函数换成层、把谱分解换成范畴等价。这个升级带来算术版没有的几何工具（Hitchin、oper、六函子），代价是失去数域；还有一种更实质的差别——几何版的谱侧是叠，局部系统可以成连续族，因此「插值」是合法操作，而算术版的谱是离散的，没有这种余地〔SCH26 p.19〕。数域版本仍是猜想且第一步失效〔SCH26 注 1.9 p.10〕；几何版的成功反而给局部算术 Langlands 提供了范式〔BZ26 §6.1.1 p.28〕。文献：SCH26；BZ26 §6.1 p.27–28。仓库：`08_source_code/SY02-45_…`（SCH26 中译工程）、`08_source_code/SY02-10_…`（BZ26 中译工程）。

#### 5.3.2 与函数域 Langlands

函数域 Langlands 已有 Drinfeld（$\mathrm{GL}_2$，1983）与 Lafforgue（$\mathrm{GL}_n$）的定理〔SCH26 §1 p.9–10〕；几何 Langlands 是它们的层化提升：把「函数空间上的等式」升级为「层范畴的等价」。严格地说方向是单向的：几何版能取迹退回函数等式，但一个函数等式不会被唯一地提升为范畴等价。定理 2.2 取 Frobenius 迹就退回函数等式，所以函数域 Langlands 是几何版的影子，而不是它的替代〔SCH26 定理 2.2 p.12；定理 1.7 p.8〕。反过来几何版促成算术成果：Ngô 基本引理、V. Lafforgue 的一方向、函数域 Tamagawa 数、de Jong 猜想都受其思想影响，AGKRRV 2021 更由几何版推出函数域非分歧猜想的强化形式〔BZ26 §6.1.2 p.28–29〕。文献：SCH26 §1–§2；BZ26 §6.1.2。仓库：`08_source_code/SY02-45_…`、`08_source_code/SY02-33_…`（CL23 中译工程）。

{{card:bzg/concept/function-field-langlands}}

#### 5.3.3 与表示论

三条线索把几何 Langlands 接到表示论：几何 Satake 把球面 Hecke 范畴等同于 $\mathrm{Rep}(\check G)$〔SCH26 定理 2.4 p.14〕；Kac–Moody 局部化把 oper 变成自守层，是「Galois 到自守」方向的关键构造性机器〔SCH26 p.19〕；FLE 把临界仿射 Kac–Moody 表示与 oper 空间上的层等同，其因子化版本与整体 Langlands 函子交换〔SCH26 定理 11.4 p.51；CL23 §15.5 p.74–75〕。表示论提供局部的「原子」，几何 Langlands 把这些原子组装成整体范畴；组装不是自动的，这正是五部曲的工作。这也解释了为什么整体的陈述必须写成因子化版本：把局部等价逐点粘贴起来并不自动给出整体等价，Ran 空间上的形式才是正确的「粘合」语言。文献：SCH26 §9–§12；CL23 §15–§16。仓库：`08_source_code/SY02-33_…`。

{{card:glc/concept/fundamental-local-equivalence}}

#### 5.3.4 与辛几何、镜像和数学物理

Hitchin 系统是几何 Langlands 的经典骨架：Dolbeault 版就是 Hitchin 基上的逐纤维 Fourier–Mukai〔BZ26 §4.1 p.18〕；Kapustin–Witten 把 $S$-对偶实现为镜像对称，给出「自守对 A-膜、谱对 B-膜」的词典（§4 已详述）。再往上，4d TQFT 层级把 GLC 解释为两个 4 维 TQFT 的等价，限制到曲面得 2d TQFT，取边界条件范畴得「曲面到范畴」的函子，变扭化参数得量子 GLC〔BZ26 §6.2 p.29–30〕。这条线索不只解释已证的定理，也预测未证的：相对 Langlands 的 3d 镜像与解析 Langlands 都是同一套 4d 框架的特殊 3d 构型〔BZ26 §6.2 p.29–30〕。物理给推导与形状，不给证明——这条界线在 §4 已划过，这里只重申。文献：KW06；BZ26 §6.2。仓库：`08_source_code/SY02-37_…`（KW06 中译工程）、`08_source_code/SY02-10_…`（BZ26 中译工程）。

> **易错点 / 常见误解**
>
> 1. **把几何 Langlands 当成算术 Langlands 的「特例」。** 它是类比物而非特例；两者共享对偶群与 Hecke 结构，但底空间与结论的形态都不同。
> 2. **把物理镜像当成数学定理的证明。** 镜像对称给的是「该有什么」的推导；数学证明要另找函子。（§4 已述）
> 3. **把局部结果直接当整体结果。** 几何 Satake 与 FLE 是局部定理，整体化需要五部曲；局部到整体的这一步不是自动的。

### 5.4 形式化：几乎空白，但陈述层已有起点

**本节回答**：几何 Langlands 在证明助手（Lean）里形式化到了什么程度？为什么几乎空白？

先给结论：**几何 Langlands 的形式化现状约等于零。** 仓库里与 Langlands 直接相关的形式化资产只有一张 gap 卡：`datasets/leanstmt/cards/statements/laumon906-g01.json`。它来源是 Laumon 的 Bourbaki 906 报告 §1 p.5 定理 1.2（$\mathrm{Aut}_E$ 的存在唯一性），字段写着 `scope="gap"`、`sorry_count=1`、`verification.status="gap"`，检查栏明写「未编译（gap 卡：占位签名，未经 lake env lean 运行）」；它只给 $\mathrm{GL}_1$ 语句骨架，连「$X$ 是光滑射影曲线」这个假设都没进语句，`RankOneLocalSystem`、`PicZero`、`abelJacobi`、`pullback`、`RigidifiedAtOrigin` 全是 opaque；gaps 三条指出 Mathlib 缺 Picard 簇与 Abel–Jacobi、缺六函子、缺 $\mathrm{Pic}^0$ 的群结构与纤维函子、缺外积 $\boxtimes$ 与乘法 $m$。换句话说：已形式化的不是任何一条几何 Langlands 定理，而是一个 $\mathrm{GL}_1$ 陈述的占位骨架。

为什么难，要分层说。第一层是地基：五部曲的技术栈包括六函子形式化、导出代数几何、$\mathrm{IndCoh}$ 与奇异支撑、$(\infty,2)$-范畴、Ran 空间与因子化；Lean 与 Mathlib 里这些大多不存在，连导出叠与六函子的基础都还在建设。第二层是对象：$\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\check G})$ 依赖整体幂零锥与奇异支撑理论（AG15 的成果），而 $\mathrm{LocSys}$ 本身是导出叠，形式化它要先形式化导出代数几何。第三层是机器：FLE 依赖仿射 Kac–Moody 表示与顶点代数，Whittaker 系数与 Eisenstein 级数依赖拓扑向量空间上的精细分析；这些方向的形式化生态比代数几何更薄。

谁在做？〔编者按〕公开可查的形式化工作主要停留在陈述层，没有团队在形式化五部曲本身；因此这里不写「某团队正在……」这类无法核实的断言。这个判断本身也是可以检验的：如果真有进展，它一定先出现在 Mathlib 的导出代数几何或凝聚层根基库里，而不是先出现在 Langlands 论文里。

一点希望：陈述层已有起点。先写语句、标 gap、用盲回译检验，是形式化社区的标准第一步；这张 gap 卡的价值不在结论，而在它诚实记录了「要写对这一条语句还缺哪些 API」。短期不会有人形式化五部曲，但把 §2 五个版本的陈述骨架逐条写出来，是可想象的中期目标〔编者按〕。对读者而言，形式化还有一个被低估的用处：能写出 Lean 语句，说明你真读懂了量词与假设——这是检验理解的好办法。

> **易错点 / 常见误解**
>
> 1. **把 gap 卡当成「已形式化」。** `scope="gap"`、`sorry_count=1`、未编译，三条都说明它是占位而不是定理。
> 2. **把「Mathlib 有范畴论」当成「能形式化导出代数几何」。** 函子性、导出极限、凝聚层与奇异支撑是不同量级的工作。
> 3. **以形式化难度判断数学价值。** 形式化难不等于数学不重要；恰恰相反，五部曲的每一定理都在等一代新基础库。

### 5.5 阅读路线：按目的分四条

**本节回答**：不同目的的读者应该先读哪一节、跳过哪一节、按什么顺序读？

先给一张总览图，再逐条说明「先读哪节、跳过哪节、为什么」。

```mermaid
flowchart TB
    R["§5 四条阅读路线"] --> A["路线 A：快速判断文献"]
    R --> B["路线 B：学证明"]
    R --> C["路线 C：物理与镜像"]
    R --> D["路线 D：局部与量子"]
    A --> A1["BZ26 p.1–30"] --> A2["SCH26 §1–§2"] --> A3["本综述 §0.1、§2.5、§5.1"]
    B --> B1["SCH26 §2–§12"] --> B2["CL23 第 9–16 章"] --> B3["GLC I 定理 1.6.2、3.5.6"] --> B4["五部曲原文"]
    C --> C1["KW06 §1–§6、§9"] --> C2["W08 §4–§6"] --> C3["F09 §5.1–§5.4"] --> C4["本综述 §4，回读 BZ26 §6.2"]
    D --> D1["CL23 §1.4–§1.5"] --> D2["CL23 §15"] --> D3["FLE 与猜想原始文献"] --> D4["SCH26 定理 11.4"]
```

**路线 A：想快速判断文献（三到四天）。** 先读 BZ26，再读 SCH26 §1–§2，最后回本综述；跳过 CL23 第 16 章与 GLC I 的范畴细节。为什么：BZ26 给叙事与物理直觉，SCH26 给精确陈述与状态，§5.1 的状态盘告诉你边界；先知道边界，再读叙事，才不会被「已证」二字带偏。

1. BZ26 全文 p.1–30（叙事）— `08_source_code/SY02-10_…` — 为什么：一篇从谱定理讲到物理的综述，先建立「两种语言」的直觉。
2. BZ26 §6 p.26–30（现状、分歧、其他 GLC、物理）— 同上 — 为什么：唯一把已证与未证放进同一叙事的地方〔BZ26 §6.0.1 p.26〕。
3. SCH26 §1–§2 p.3–21（判决）— `08_source_code/SY02-45_…` — 为什么：定理编号、假设与状态的最短权威来源。
4. SCH26 定理 2.11 p.18 与注 1.9 p.10（边界）— 同上 — 为什么：把「已证」的限定词钉死，顺便看清数域为什么不行。
5. 本综述 §0.1、§2.5、§5.1 — 为什么：用自己的语言复述一遍，检验是否真读懂。

**路线 B：想学证明（三到六个月）。** 先读 SCH26 §2–§12，再读 CL23 第 9–16 章，然后补 GLC I 的范畴细节，最后进五部曲原文；跳过 §4 物理与 BZ26 §6.0.2–§6.0.3 的低亏格例子。为什么：证明链在 SCH26 里是压缩版，CL23 是教科书式重排，GLC I 补 Betti 版，三者互补而不重复。

1. SCH26 §2–§12 p.18–53 — `08_source_code/SY02-45_…` — 为什么：五部曲的压缩版证明地图，先看全局再补细节。
2. CL23 第 9–16 章（原书 p.48–83）— `08_source_code/SY02-33_…` — 为什么：教科书写法，把每一步的函子写清楚。
3. CL23 §10 p.53–55 — 同上 — 为什么：唯一讲清「为什么谱侧必须是 $\mathrm{IndCoh}_{\mathrm{Nilp}}$」的地方。
4. GLC I 定理 1.6.2 p.14、1.6.5 p.14–15、3.5.6 p.26–27 — `08_source_code/SY02-35_…` — 为什么：补 Betti 版与四者等价。
5. 五部曲原文（I 2405.03599v3、II 2405.03648、III 2409.07051、IV 2409.08670、V 2409.09856v3）— 仓库暂无中译工程，按 arXiv 编号找原文 — 为什么：细节只能回原文，先读每篇引言与主定理。
6. BZ26 §5 p.20–26（证明策略）— `08_source_code/SY02-10_…` — 为什么：换一种叙事理解十步地图。

**路线 C：想做物理与镜像（两到四周）。** 先读 KW06，再读 W08，然后读 F09 §5.1–§5.4，接着读本综述 §4，最后回读 BZ26 §6.2；跳过五部曲的技术证明。为什么：物理侧只需要知道「镜像给出什么形状」，技术证明由 §3 负责；把 §4 与 BZ26 §6.2 连读，才能看到物理直觉怎样变成量子 GLC 的陈述。

1. KW06 §1–§6 与 §9 — `08_source_code/SY02-37_…` — 为什么：物理侧的原典，扭化、镜像与 't Hooft 算子都在这。
2. W08 §4–§6 — `08_source_code/SY05-25_…` — 为什么：短小，把 Hitchin 系统与镜像讲成一条线。
3. F09 §5.1–§5.4 — 仓库暂无中译工程，只有抽取文本 — 为什么：把 Hitchin 纤维化、膜范畴与分歧一次讲完。
4. BZ26 §6.2 p.29–30 — `08_source_code/SY02-10_…` — 为什么：4d TQFT 层级的规范出处，也是 §5.2 问题八的起点。
5. 本综述 §4（四列词典与三条接缝）— 为什么：把原典符号翻译成本项目术语，再回看接缝。

**路线 D：想做局部与量子（一到两个月）。** 先读 CL23 §1.4–§1.5 的猜想，再读 §15 的 FLE，然后读原始文献，最后回看整体交换图；跳过 §16 的整体证明。为什么：局部与量子的入口是 FLE，FLE 的证明在 §15；先建局部图像，再回整体，才不会把猜想 1.4.1 的「几乎等价」当成已证定理。

1. CL23 §1.4–§1.5 p.9–11 — `08_source_code/SY02-33_…` — 为什么：两个猜想的完整陈述与八条已证定理。
2. CL23 §15 p.71–75 — 同上 — 为什么：FLE 的证明与量子水平公式都在这里。
3. FLE 原始文献（〔Gai08；CF21；CDR21；GL19a〕）〔BZ26 §6.0.4 p.27〕— 仓库暂无中译工程 — 为什么：定理出处，读引言即可。
4. SCH26 定理 11.4 p.51（交换图）— `08_source_code/SY02-45_…` — 为什么：看 FLE 怎么嵌进整体 Langlands 函子。
5. BZ26 §6.0.4 p.27 — `08_source_code/SY02-10_…` — 为什么：量子 GLC 与 Dolbeault 的定位，以及它与经典 GLC 的关系。
6. CL23 §10 p.53–55 — `08_source_code/SY02-33_…` — 为什么：读懂「几乎」二字，需先懂谱侧为何是 IndCoh_Nilp。

> **易错点 / 常见误解**
>
> 1. **从 §1 顺序读到底。** 前四节不是按难度排的，路线 A 才是最短路径；顺序读容易在 §3 失去方向。
> 2. **跳过 BZ26 直接读五部曲。** 五部曲是证明报告，不是导论；没有 BZ26 的动机，很难判断哪一步是核心。
> 3. **把路线当严格顺序。** 交叉读更有效：读证明卡住时回 §4 看物理直觉，往往比再读一遍证明有用。

### 5.6 结语：罗塞塔石碑的另一面

**本节回答**：五部曲证完之后，「自守等于谱」这句话到底变成了什么？还剩下什么？

一句话回答「证完意味着什么」：**它把「自守等于谱」从比喻变成了定理——但只在特征 0 曲线、非分歧、层化版本上；数域原版仍是猜想。** §0 用罗塞塔石碑比喻几何 Langlands：三种文字互相对译。现在可以补第四句：石碑还有一面没刻完，而那未刻的一面正是下一批问题——数域、局部、量子、分歧、Dolbeault 的完整版。

**编者判断**（明确标为判断，不是定理）：五部曲最大的遗产可能不是定理本身，而是机器——$\mathrm{IndCoh}_{\mathrm{Nilp}}$ 与奇异支撑、ambidexterity、Kac–Moody 局部化与因子化、shtuka 与 Ran 空间技术。三个可核的例子：其一，定理 1.7 的函数域 Langlands 由定理 2.12 取 Frobenius 迹得到，这是「机器搬家」而非「再证一遍」〔SCH26 p.19〕；其二，局部 Langlands 借 factorization 与谱作用成为非分歧 GLC 的特例〔BZ26 §6.1.1 p.28〕；其三，AGKRRV 2021 由几何版推出函数域非分歧猜想的强化形式〔BZ26 §6.1.2 p.28–29〕。BZ26 自己的说法也支持这一点：除 opers 与 Kac–Moody 表示的魔力外，五部曲的主要工具「本质上是可移植的」〔BZ26 p.26〕。

还要加一句限制：这个定理没有给 $L$-函数，也没有给函数方程。§2.5 已提醒，主定理陈述里没有这两样东西；相对 Langlands 才管「哪些测量配哪些测量」〔BZ26 §5.2 p.22〕。所以它是「非阿贝尔对偶的彻底证明」，不是算术 Langlands 的终章。把它当成终章，会既低估几何侧的成就，也低估算术侧的困难。

可执行的下一步，给两类读者。给读者：用两周做一件事——取 $G=\mathrm{GL}_2$、$X=\mathbb{P}^1$，把 §2.5 版本一的等价在自守侧与谱侧各写一个具体对象，然后逐条检查定理 2.11 的假设是否满足；写不出来，说明 §2 还没读懂，回去补 §2.2–§2.4。给项目：把 §5.1 的状态盘维护成带日期与 arXiv 编号的版本化表格，因为这一行每半年就会变一次；表格比正文更适合承载流动的事实。

最后回到罗塞塔石碑。它的价值不在被翻译完，而在它让后来者知道该学哪三种语言：自守侧的层、谱侧的局部系统、以及负责翻译的六函子与 oper 机器。五部曲做到了前两种语言的互译；第三种语言——数域的、局部的、量子的——还在编写中。〔SCH26 定理 2.11 p.18；注 1.9 p.10；BZ26 §6.2 p.29–30〕

> **易错点 / 常见误解**
>
> 1. **把「证完」当成「纲领完成」。** 已证的是层化、非分歧、特征 0 的版本；数域、局部、量子都还是猜想〔SCH26 注 1.9 p.10〕。
> 2. **把定理当成 L-函数的结论。** 主定理不含 $L$-函数与函数方程；相对 Langlands 才处理测量匹配〔BZ26 §5.2 p.22〕。
> 3. **低估机器的价值。** 定理会过时，机器会被搬到别处；判断一项工作的影响，看别人拿它的工具做了什么。

{{card:glc1/concept/automorphic-category}}

## 附录 A　年表：从函数域到五部曲

本表只收**能在底本里核到出处**的事件；凡属通行说法而底本未载的，一律标〔编者按〕。各条最后给出仓库内可点的依据或资料卡。

| 年 | 事件 | 要点 | 依据 / 仓库入口 |
|---|---|---|---|
| 1967 | Langlands 致 Weil 的信 | 传统叙述以此为数论 Langlands 纲领的起点；本页底本未载此信内容，只作为「算术一栏」的历史背景 | 〔编者按：底本未载〕 |
| 1970s | Drinfeld 开始函数域上的 Langlands 纲领 | 把数域换为 $\mathbb{F}_q$ 上曲线，是「几何化」的第一步 | 〔SCH26 §1 p.2〕 |
| 1983 | Drinfeld：$\mathrm{GL}(2)$ 情形 | 构造 $\mathrm{Bun}_G$ 上的 $\ell$-进层 $F$，并用层–函数字典取迹；建立 $\pi_1$ 的 2 维 $\ell$-进表示与 $\mathrm{GL}(2)$ 自守形式的对应 | 〔SCH26 §1 p.9–10；参考文献 p.54〕 |
| 1987 | Laumon | 几何 Langlands 对应（函数域版）；提出「要取带幂零奇异支撑的层」 | 〔SCH26 §2 p.12；参考文献 p.54〕 |
| 1996 | Beilinson–Drinfeld | Hitchin 纤维化的量子化；Kac–Moody 局部化——从 opers 造自守对象，近三十年后成为五部曲的关键机器 | 〔SCH26 §2 p.19；参考文献 p.54〕 |
| 2001 | Frenkel–Gaitsgory–Vilonen | 对 $\mathrm{GL}(n)$ 构造 Hecke 特征层（BZ26 前言自述此为其工作起点之一） | 〔BZ26 p.2（前言）〕 |
| 2002 | Laumon，Bourbaki 报告 n° 906 | 系统整理几何 Langlands 对应；中译见仓库 SY02-46 | 〔LAU02〕 |
| 2004 | Gaitsgory | BZ26 前言列为该纲领早期的关键工作之一 | 〔BZ26 p.2（前言）〕 |
| 2007 | Mirković–Vilonen：几何 Satake 等价 | $\mathrm{Rep}(\check G)\cong \mathrm{Perv}_{G(\mathcal{O})}(\mathrm{Gr}_G)$；对偶群从 Hecke 作用的 Tannaka 重建中读出 | 〔SCH26 定理 2.4 p.14；BZ26 §3.3 p.16〕 |
| 2015 | Arinkin–Gaitsgory；Gaitsgory | 奇异支撑与幂零支撑：把 $\mathrm{QCoh}(\mathrm{LocSys}_{\check G})$ 换成 $\mathrm{IndCoh}_{\mathcal{N}}(\mathrm{LocSys}_{\check G})$（AG15）；$D$-模谱作用与 $\mathrm{GL}_2$ 的证明纲要（Gai15） | 〔SCH26 §2 p.13、p.17；AG15；Gai15〕 |
| 2018 | Ben-Zvi–Nadler：Betti 几何 Langlands | 自守侧正确范畴 $D_{\mathcal{N}}(\mathrm{Bun}_G)$，Betti 谱作用「几乎形式化」 | 〔SCH26 §2 p.17；BZN18〕 |
| 2019 | Nadler–Yun：Betti 谱作用 | 谱侧作用在 Betti 设定下的实现 | 〔SCH26 §2 p.17；NY19〕 |
| 2020 | AGKRRV：限制变差与幂零奇异支撑 | 带限制变差的局部系统叠 $\mathrm{LocSys}^{\mathrm{ét}}$；étale 设定的幂零奇异支撑理论 | 〔SCH26 §4 脚注 25 p.31–32；AGKRRV 2020b，arXiv:2010.01906〕 |
| 2021 | AGKRRV：自守函数作为 Frobenius 的迹 | 定理 2.2：$\mathrm{tr}(\mathrm{Fr}\mid D(\mathrm{Bun}_G))\cong A_c$ | 〔SCH26 定理 2.2 p.12；AGKRRV 2021，arXiv:2102.07906〕 |
| 2024-05 | 五部曲 I、II | I：构造 Langlands 函子 $L_G$（arXiv:2405.03599v3）；II：Kac–Moody 局部化与基本局部等价 FLE（arXiv:2405.03648） | 〔SCH26 §2 p.18；定理 2.11 p.18〕 |
| 2024-09 | 五部曲 III、IV、V | III：与抛物诱导的相容性（arXiv:2409.07051）；IV：ambidexterity（arXiv:2409.08670）；V：重数一定理（arXiv:2409.09856v3） | 〔SCH26 §2 p.18；参考文献 p.54–55〕 |
| 2025 | Gaitsgory–Raskin：正特征几何 Langlands | 把 $X$ 提升到 $W(k)$，用一般纤维推特殊纤维；得定理 2.12 中的开闭子叠 $\mathrm{LocSys}'$ | 〔SCH26 定理 2.12 p.18；GR25，arXiv:2508.02237〕 |
| 2026 | 综述时代 | Scholze 的 Bourbaki 报告 n° 1252、Ben-Zvi 的 AMS Current Events Bulletin 综述；五部曲 V 在文献表中标为 2026 | 〔SCH26；BZ26；GLC V〕 |

**怎么读这张表。** 三条线索交错：①**几何化**（1970s–1987）把数论 Langlands 逐项搬到曲线上；②**范畴化与导出化**（2007–2021）把「表示」升格为「层/范畴」，补上导出几何与幂零支撑这两层技术地基；③**证明**（2024–2025）五部曲在 char 0 一次性收口，随后推向正特征。表中最值得注意的不是哪一年，而是 2015、2018、2020 这三步：它们不是「新猜想」，而是把**陈述本身**改对——没有 $\mathrm{IndCoh}_{\mathcal{N}}$、没有限制变差，五部曲连话都说不出来。

## 附录 B　术语与记号速查

本表只收本页正文实际使用的条目；更完整的冻结术语表在工作目录 `glossary.md`，术语汉译以 `01_corpus_zh/数语规范/TERMS.tsv` 为准。

### B.1 几何与群

| 记号 | 读法 | 一句话定义 |
|---|---|---|
| $k$ | 底域 | 本页默认 $k=\mathbb{C}$（char 0），或 $k=\overline{\mathbb{F}}_q$（正特征），两者会明确区分 |
| $X$ | 曲线 | $k$ 上光滑、紧合、几何连通的曲线；函数域情形 $X/\mathbb{F}_q$ |
| $G$ | 约化群 | $k$ 上连通约化群；函数域设定常取分裂半单、单连通 |
| $\check G$ | Langlands 对偶群 | 由 $G$ 的根数据对偶得到；几何侧它从 Hecke 作用的 Tannaka 重建中「长出来」 |
| $\mathrm{Bun}_G$ | 丛模空间 | $G$-丛在 $X$ 上的模叠；不拟紧、非有限型，故自守侧必须用层范畴而非函数空间 |
| $\mathrm{LocSys}_{\check G}$ | 局部系统叠 | $\check G$-局部系统的导出叠；Betti/de Rham/étale 三个版本，正文分别记 $\mathrm{LocSys}^{\mathrm{B}}/\mathrm{LocSys}^{\mathrm{dR}}/\mathrm{LocSys}^{\mathrm{ét}}$ |
| $\mathrm{LocSys}'$ | 开闭子叠 | 正特征定理 2.12 中出现的开闭子叠；预期它等于 $\mathrm{LocSys}$，目前仅 $\mathrm{SL}_n$ 已知 |
| $\mathrm{Gr}_G$ | 仿射 Grassmann 簇 | $G(\mathcal{O})\backslash G(\mathcal{K})$；几何 Satake 的几何侧 |
| $\mathrm{Op}_{\check G}$ | oper 空间 | 带 oper 结构的平坦 $\check G$-联络；Kac–Moody 局部化的谱侧 |

### B.2 范畴与层

| 记号 | 读法 | 一句话定义 |
|---|---|---|
| $D(\mathrm{Bun}_G)$ | 自守侧范畴 | $\mathrm{Bun}_G$ 上 $D$-模（de Rham 设定）的有界导出范畴；本页简写 $D$ |
| $D_{\mathcal{N}}(\mathrm{Bun}_G)$ | 幂零自守侧 | 带幂零奇异支撑的子范畴，五部曲的等价以它为自守侧 |
| $\mathrm{IndCoh}(\mathcal{X})$ | 归纳凝聚层 | 导出叠上的「正确」凝聚层范畴；对奇异叠与 $\mathrm{QCoh}$ 不同 |
| $\mathrm{IndCoh}_{\mathcal{N}}(\mathcal{X})$ | 幂零归纳凝聚层 | 奇异支撑落在整体幂零锥 $\mathcal{N}$ 内的子范畴；谱侧的正确范畴 |
| $\mathrm{QCoh}$ / $\mathrm{Coh}$ / $\mathrm{Perf}$ | 拟凝聚 / 凝聚 / 完美 | 例：$Y=\mathrm{Spec}\,k[\varepsilon]$ 上 $\mathrm{Perf}\subsetneq \mathrm{Coh}$，可见三者不能混 |
| $D_{\mathrm{qc}}(\mathrm{LocSys}_{\check G})$ | 拟凝聚谱侧 | 作用在自守侧上的谱范畴；猜想 2.10 的「线性」指的就是它 |
| $\mathrm{Rep}(\check G)$ | 对偶群表示 | 几何 Satake 的表示侧；$\mathrm{Rep}(\check G)\cong\mathrm{Perv}_{G(\mathcal{O})}(\mathrm{Gr}_G)$ |
| $\mathrm{Perv}_{\mathrm{Gr}}$ | 反常层 | 几何 Satake 中的球 Hecke 范畴 |

### B.3 证明机器

| 术语 | 含义 |
|---|---|
| Hecke 特征层 | 满足 $\mathrm{add}^* \mathcal{F}\cong \sigma\boxtimes\mathcal{F}$ 的层 $\mathcal{F}$；定义 1.1.3（CL23 p.6） |
| 几何 Satake | $\mathrm{Rep}(\check G)\cong\mathrm{Perv}_{G(\mathcal{O})}(\mathrm{Gr}_G)$（定理 2.4，SCH26 p.14） |
| 谱作用 | $D_{\mathrm{qc}}(\mathrm{LocSys}_{\check G})$ 在 $D(\mathrm{Bun}_G)$ 上的作用（定理 2.7，SCH26 p.16） |
| 粗 Langlands 函子 | 五部曲 I 构造的 $L_G$；其右伴随为「粗」版本（定义 9.2，SCH26 p.42） |
| Whittaker 层 | 最尖的测试对象；归一化中「结构层 ↦ Whittaker 层」的右端 |
| 保守性 | 若函子在 Whittaker 侧不杀死对象则本身不杀死对象；尖点收口的关键（Færgeman–Raskin 2025） |
| Kac–Moody 局部化 | 从 opers 造自守对象的机器，只在 $D$-模设定存在；追溯到 Beilinson–Drinfeld 1996 |
| Beilinson 谱投影子 | 把 $D(\mathrm{Bun}_G)$ 投到 $D_{\mathcal{N}}(\mathrm{Bun}_G)$ 的投影子（注 7.1，SCH26 p.36） |
| shtuka | 带 Frobenius 结构的丛；用于计算 $\mathrm{tr}(\mathrm{Fr})$ 与正特征推广 |
| 因子化 | Hecke 算子交换性的来源；对偶群由此诞生（BZ26 §3.2–3.3） |

### B.4 物理侧

| 记号 / 术语 | 含义 |
|---|---|
| 4d $\mathcal{N}=4$ SYM | 四维 $\mathcal{N}=4$ 超对称 Yang–Mills；电磁对偶 $G\leftrightarrow\check G$，$\tau\mapsto-1/\tau$ |
| 扭化（twist） | 把超对称代数扭成拓扑场论的一族操作；依赖典范参数 $\Psi$ |
| 典范参数 $\Psi$ | 扭化族的参数；**不是**耦合常数，而是「理论身份」的标签 |
| Hitchin 模空间 $M_H$ | 紧化到曲线 $C$ 后二维 $\sigma$ 模型的目标；超凯勒，带 Hitchin 纤维化 |
| 镜像对称 | 在二维把 $S$-对偶翻译成 $B(J)\cong A(K)$；两套复结构 $I,J,K$ 互换 |
| A-膜 / B-膜 | 分别对应 $D$-模与凝聚层；几何 Langlands 两侧的物理影子 |
| 本征膜（eigenbrane） | 线算子作用下的本征对象；数学上就是 Hecke 特征层 |
| 't Hooft 算子 | 拓扑线算子，对应 Hecke 函子；Wilson 算子对应「张量 $E_V$」 |
| GNO 对偶 | 电荷格与磁荷格的交换；物理侧的 Langlands 对偶 |
| 单极子冒泡 | 用 Bogomolny 方程的解实现 Hecke 修改的物理机制 |

### B.5 易混五条

1. **特征值 ≠ 本征值**：本页统一写「特征值」。
2. **$\mathrm{IndCoh}\neq\mathrm{QCoh}$**：对奇异叠两者不同；谱侧必须用 $\mathrm{IndCoh}_{\mathcal{N}}$。
3. **$\mathrm{LocSys}$ 是叠**：不是概形，也不是「局部系的空间」的朴素意义。
4. **Hecke 特征层 ≠ Hecke 特征向量**：前者是层，后者是其在每点的纤维（或函数域类比中的特征函数）。
5. **「五部曲」是编者用语**：文献里没有这个正式名称，指 2024 年 I–V 五篇 arXiv 论文。

## 附录 C　文献导航

### C.1 主源与它们各自解决什么

本页的叙事、证明、物理三条线各有主源，另有若干只查证编号用的补充文献。**页码基准各不相同，引用时必须带简称**。

| 简称 | 文献 | 仓库中译本 / 资料卡 | 页码基准 | 在本页的职责 |
|---|---|---|---|---|
| BZ26 | D. Ben-Zvi, *What is the Geometric Langlands Correspondence about?*, AMS Current Events Bulletin, 2026（arXiv:2605.23167v1） | 抽取文本 `08_source_code/SY02-10_几何朗兰兹对偶是什么？/工程文件/full.txt`；资料卡 `datasets/benzvi_glc/`（42 张） | 原文页，`full.txt` 中 `===== PAGE n =====` | 罗塞塔石碑、历史直觉、谱定理类比、为什么成立（§1–§5） |
| SCH26 | P. Scholze, *Geometric Langlands [after Gaitsgory, Raskin, …]*, Séminaire Bourbaki n° 1252（2026） | 中译注本 `08_source_code/SY02-45_Scholze布尔巴基1252几何Langlands的证明/成品/`（PDF 45 页），原文打印页见 `资料卡/03-条款索引.md` | 原文印刷页（p.1–56） | 现代陈述（§1–§5）、五部曲逻辑链（§3–§12）、现状与边界 |
| CL23 | 陈麟, *Introduction to Geometric Langlands Theory*, 清华 2023 秋讲义（2025-08-08 修订；原书 85 页） | 中译注本 `08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/成品/`（PDF 110 页）；资料卡 `datasets/glc/`（154 张） | **原书页**（英文原版 `cn_gl_probe/glc2023.pdf`，85 页，PDF 页 = 书页）；中文译注本 110 页的印刷页码不同，按编号检索 | 技术细节与教学式推导（Hecke、Whittaker、Laumon、范畴猜想、§16 证明五部件） |
| GLC I–V | Gaitsgory–Raskin 等（五篇作者名单各不相同），2024–2026 五篇 arXiv 论文 | GLC I 中译 `08_source_code/SY02-35_几何Langlands猜想I_函子的构造/`；资料卡 `datasets/glc1/` | 论文页 | 原证明；只核编号与陈述，不复述论文内容 |
| KW06 | A. Kapustin, E. Witten, *Electric-magnetic duality and the geometric Langlands program*, 2006（arXiv:hep-th/0604151） | 中译注本 `08_source_code/SY02-37_电磁对偶与几何Langlands纲领（Kapustin–Witten）/成品/`（176 页，成品不公开）；资料卡 `datasets/kw06/`（67 张） | 原文印刷页（§1–§12 页表见 `工程文件/SECTION-MAP.md`） | 物理侧主底本（§4） |
| W08 | E. Witten, *Mirror Symmetry, Hitchin's Equations, and Langlands Duality*, 2008（arXiv:0802.0999） | 中译源码 `08_source_code/SY05-25_镜像对称、Hitchin 方程与朗兰兹对偶/源码/sections/`（成品不公开） | 原文页 | 镜像对称与 Hitchin 模空间的短篇入口 |
| F09 | E. Frenkel, *Gauge theory and Langlands duality*, Bourbaki n° 1010（2009，arXiv:0906.2747） | 抽取文本 `ggl_文献库/txt/38/p001.txt`–`p032.txt`（印刷页 1010–NN） | 印刷页记作 1010–NN；正文引用写 p.NN | 物理侧的「整幅画面」：Langlands → 几何化 → 范畴化 → 物理 |
| LAU02 | G. Laumon, Bourbaki n° 906（2002） | 中译 `08_source_code/SY02-46_Laumon布尔巴基906Drinfeld-Langlands对应/成品/` | 页边 `906--N` | 旧路线（Laumon–FGV 风格）对照，§3.9 |
| RAS23 | S. Raskin, *Lectures on the geometric Langlands program*（射影曲线） | 中译 `08_source_code/SY02-47_Raskin射影曲线上的几何Langlands讲义/成品/`；资料卡 `datasets/raskin_glc/`（18 张） | **书页 = PDF 页 − 1** | 局部/整体对应与 Betti 视角的补充 |

### C.1b 正文中出现的二级简称

正文除 C.1 的主源外，还使用下列二级简称——它们多数只出现一两次，只用于给某个具体断言提供出处。此处列出全名与出处，便于直接回原文；页码沿用各自文献的印刷页。

| 简称 | 全名与出处 | 在本页的位置 |
|---|---|---|
| AG15 | D. Arinkin, D. Gaitsgory, *Singular support of coherent sheaves and the geometric Langlands conjecture*, Selecta Math. 21 (2015) 1–199 | 幂零奇异支撑与谱侧修正（§2.4、§3.4） |
| AGKRRV 2020b | D. Arinkin, D. Gaitsgory, D. Kazhdan, S. Raskin, N. Rozenblyum, Y. Varshavsky, *The stack of local systems with restricted variation and geometric Langlands theory with nilpotent singular support*, arXiv:2010.01906 | 受限变差、定理 3.4 的对照（§2.3、§2.4、§3.4） |
| AGKRRV 2021 | 同上作者，*Automorphic functions as the trace of Frobenius*, arXiv:2102.07906 | 定理 2.2 的证明（§3.5、附录 A） |
| BZN18 | D. Ben-Zvi, D. Nadler, *Betti geometric Langlands*, Proc. Sympos. Pure Math. 97.2 (2018) 3–41 | Betti 版本与谱作用（§2.3、附录 A） |
| NY19 | D. Nadler, Z. Yun, *Spectral action in Betti geometric Langlands*, Israel J. Math. 232 (2019) 299–349 | Betti 谱作用（附录 A） |
| DP12 | R. Donagi, T. Pantev, *Langlands duality for Hitchin systems*, Invent. Math. 189(3) (2012) 653–735 | Dolbeault 版的一般位置（§2.3、§3.10、§5.2） |
| PT25 | M. Pădurariu, Y. Toda, *The Dolbeault geometric Langlands conjecture via limit categories*, arXiv:2508.19624 (2025) | Dolbeault 版的新形式（§5.2） |
| Ari16 | D. Arinkin, *Irreducible connections admit generic oper structures*, arXiv:1602.08989 (2016) | opers 的半维性（§3.8） |
| BKS22 | D. Beraldo, D. Kazhdan, A. Schlank, *Contractibility of the space of generic opers for classical groups*, arXiv:1801.00655 (2022) | opers 空间可缩（§3.8） |
| GR25 | D. Gaitsgory, S. Raskin, *Geometric Langlands in positive characteristic from characteristic zero*, arXiv:2508.02237 (2025) | 正特征非分歧猜想（§5.1、§5.2） |
| BZSV24 | D. Ben-Zvi, Y. Sakellaridis, A. Venkatesh, *Relative Langlands duality*, arXiv:2409.04677 (2024) | 相对 Langlands（§5.2） |
| Gan | W. T. Gan, *Relative Langlands Duality, after BZSV*, Bourbaki 2025-03-29 | 相对 Langlands（§5.2） |
| Gai08 | D. Gaitsgory, *Twisted Whittaker model and factorizable sheaves*, Selecta Math. 13 (2008) 617–659 | FLE 的局部前身（§5.2） |
| CF21 | L. Chen, Y. Fu, *An extension of the Kazhdan–Lusztig equivalence*, arXiv:2111.14606 | FLE（§5.2） |
| CDR21 | J. Campbell, G. Dhillon, S. Raskin, *Fundamental local equivalences in quantum geometric Langlands*, Compos. Math. 157 (2021) 2699–2732 | FLE（§5.2） |
| GL19a | D. Gaitsgory, S. Lysenko, *Metaplectic Whittaker category and quantum groups: the “small” FLE*, arXiv:1903.02279 | FLE（§5.2） |
| ABCCFGLRR 2024 | Arinkin–Beraldo–Campbell–Chen–Færgeman–Gaitsgory–Lin–Raskin–Rozenblyum, *Proof of the geometric Langlands conjecture II: Kac–Moody localization and the FLE*, arXiv:2405.03648 | GLC II（§3.7–§3.8、附录 E） |
| CCFGLRR 2024 | Campbell–Chen–Færgeman–Gaitsgory–Lin–Raskin–Rozenblyum, *Proof of the geometric Langlands conjecture III: compatibility with parabolic induction*, arXiv:2409.07051 | GLC III（§3.7、附录 E） |

若正文出现本表与 C.1 之外的缩写，视为待修错误：请指出行号，本文会补进此表或改成全名。

### C.2 外部对标

- **nLab**：`https://ncatlab.org/nlab/show/geometric+Langlands+correspondence` —— 结构上「Idea → Properties → References」，最值得学的是它把每一层等价写成可点击的页面链接。本页附录 D 的卡片索引承担同样的「可点知识网」功能。
- **香蕉空间**：《几何 Langlands 纲领》—— 本地克隆 `banana-space/banana-main/content/wiki/几何 Langlands 纲领/index.md`。它按「de Rham/Betti/Dolbeault/局部/量子/分歧/相对」列变体，本页 §2.3 的版本表与之呼应，但补上了每个版本的**证明状态**。

### C.3 四条阅读路线：按时间预算

| 你有多少时间 | 读什么 | 目标 |
|---|---|---|
| 15 分钟 | §0 → §1.1 → §2.5 → §5.1 | 能向别人说清「它断言什么、证明了没有」 |
| 2 小时 | 加 §1.5–1.6、§2.3–2.6、§3.1–3.4、§4.1–4.4 | 能说清「两个模空间、两个范畴、五个版本、五部曲各干什么」 |
| 一天 | 加 §3.5–3.11、§4.5–4.11、附录 A/B | 能指出证明在哪一步用哪台机器、物理与数学的边界在哪 |
| 一周 | 再挑一两个主源读原文：BZ26 全文（34 页）→ SCH26 全文（56 页）→ CL23 第 16 章 | 能自己核本页的每条编号，并判断哪些是编者判断 |

### C.4 引用格式（本页统一）

- 主源：`〔简称 编号/节, 页码〕`，例：`〔SCH26 猜想 2.10 p.17〕`、`〔BZ26 §2.4.1 p.13〕`、`〔CL23 定理 1.1.5 p.7〕`。
- 只有节或只有页时：`〔KW06 §9 pp.123–147〕`。
- 多个来源用分号：`〔SCH26 定理 2.11 p.18；CL23 p.76〕`。
- **不用 PDF 页码冒充书页**：CL23 用原书页（见 C.1 的说明）、RAS23 书页 = PDF 页 − 1、LAU02 用页边号 `906--N`；引用前先对照 C.1 的页码基准。
- 编者自己的判断一律标〔编者按〕，不伪装成文献事实。

## 附录 D　资料卡索引

本页正文共引用 **62** 张资料卡，按首次出现排序。卡片文件分布在 `datasets/benzvi_glc/`、`datasets/glc/`、`datasets/glc1/`、`datasets/kw06/`、`datasets/raskin_glc/` 之下；`{card:…}` 宏就是指向它们的链接。

- {{card:bzg/concept/glc-overview}} — **几何 Langlands 对应：非阿贝尔的范畴 Fourier 变换** — 曲线 $C$ 上 $G$-丛的自守层范畴与对偶群 $\check G$ 的谱侧范畴之间的等价，是 Fourier 变换的非阿贝尔、范畴化版本。
- {{card:bzg/concept/function-field-langlands}} — **函数域 Langlands 与 Weil 罗塞塔** — 函数域 Langlands 通过 Frobenius 迹把几何 Langlands 的范畴分解退化为经典自守形式分解。
- {{card:bzg/concept/dual-group}} — **Langlands 对偶群 $\check G$ 与根数据** — 对偶群 $\check G$ 由 $G$ 的根数据对偶得到：交换特征格与余权格，并交换根与余根。
- {{card:bzg/concept/spectral-theorem}} — **谱定理：自伴算子与直积分** — Hilbert 空间上的自伴算子可以西等价于“乘以 $t$”的算子，空间分解为 $\mathbb R$ 上的直积分。
- {{card:bzg/concept/categorical-fourier}} — **范畴化 Fourier 与 Fourier–Mukai 核** — 把积分核换成核层，积分变换就变成 Fourier–Mukai 函子；这是几何 Langlands 中“对偶”的技术原型。
- {{card:glc1/concept/automorphic-category}} — **自守范畴 $\operatorname{D\!-\!mod}^{1/2}(\operatorname{Bun}_G)$** — 几何 Langlands 的自守侧：$\operatorname{Bun}_G$ 上按 $\det_{\operatorname{Bun}_G}$ 的平方根 gerbe 扭曲的 D 模范畴，本篇的主要研究对象。
- {{card:glc/concept/global-langlands-functor}} — **整体 Langlands 函子与重整化目标** — $\mathbb L_G$ 落在幂零支撑 IndCoh，粗影 $\mathbb L_G^0$ 落在 QCoh，且 $\mathbb L_G^0=\Psi\circ\mathbb L_G$（$\Psi$ 遗忘）。
- {{card:bzg/concept/picard-jacobian}} — **$\operatorname{Pic}(C)$、$\operatorname{Jac}(C)$ 与度数** — Pic(C) ≅ Z × Jac(C)；Jac(C) 是复维 g 的阿贝尔簇（作为实拓扑群是环面 (S^1)^{2g}）。作为叠 Bun_{G_m} 还带 G_m 自同构，Z×Jac 是粗化层面的写法。
- {{card:bzg/concept/gl1-derham-glc}} — **$GL_1$ 的 de Rham 几何 Langlands** — GL_1 的 de Rham GLC：Jac(C) 上的 D-模等价于 Loc^{dR}_{GL_1} 上的凝聚层。
- {{card:bzg/concept/hecke-operators}} — **Hecke 函子：在一点修改丛** — Hecke 函子在一点 $x$ 修改 $G$-丛，并用 $\check G$ 的表示给出一族作用在 $\operatorname{Shv}(\operatorname{Bun}_G)$ 上的算子。
- {{card:glc/concept/hecke-eigensheaf-general}} — **Hecke 特征层（一般 $G$）** — 若 $\mathcal{F}\in D(\operatorname{Bun}_G)$ 对每个 $V$ 有同构 $H_V(\mathcal{F})\simeq V_E\boxtimes\mathcal{F}$，则称它以 $E$ 为特征值。
- {{card:bzg/concept/geometric-satake}} — **几何 Satake 等价** — 几何 Satake 断言 $\operatorname{Sph}_G\simeq \operatorname{Rep}(\check G)$ 为对称 monoidal 等价，从而由几何数据重构对偶群。
- {{card:glc/concept/categorical-langlands-conjecture}} — **范畴形式的几何 Langlands 猜想** — de Rham 情形下 $\operatorname{DMod}(\operatorname{Bun}_G)$ 与谱侧幂零奇异支撑的 ind-凝聚层范畴之间的等价（char 0 已证）。
- {{card:glc/concept/restricted-spectral-stack}} — **受限谱叠 $\operatorname{LocSys}^{\mathrm{restr}}_{\check G}$** — 由带右 $t$-正合条件的幺半函子给出的点函子所定义的谱叠，是可构造与 $\ell$-进情形中正确的谱对象。
- {{card:glc/concept/betti-spectral-stack}} — **Betti 谱叠 $\operatorname{Maps}(Y,B\check G)$** — 由点函子 $S\mapsto\operatorname{Maps}(S\times Y,B\check G)$ 刻画的谱叠；$Y=X(\mathbb C)$ 时就是 Betti 局部系统叠。
- {{card:glc/concept/derham-betti-elliptic-mismatch}} — **椭圆曲线上 de Rham 与 Betti 局部系统的分歧** — 对 $G=\mathbb G_m$、$X=E$，de Rham 侧是 $E^\vee$ 上的 $\mathbb A^1$-丛，Betti 侧是 $\mathbb G_m^2$；Riemann–Hilbert 只识别复点。
- {{card:glc1/concept/indcoherent-nilpotent-support}} — **幂零奇异支撑与 $\operatorname{IndCoh}_{\operatorname{Nilp}}$** — 谱侧的层范畴：$\operatorname{IndCoh}_{\operatorname{Nilp}}(\operatorname{LS}_{{}^LG})$，经 $\Psi$ 在最终余连通处等同于拟凝聚层。
- {{card:glc/concept/ind-coherent-sheaves}} — **ind-凝聚层与完美复形的差异** — 奇异导出叠上 $\operatorname{Perf}\subsetneq\operatorname{Coh}$，完备化后 $\operatorname{QCoh}\subsetneq\operatorname{IndCoh}$。
- {{card:glc/concept/nilpotent-singular-support}} — **谱侧的幂零奇异支撑** — 由切复形定出 $\operatorname{Sing}(\operatorname{LocSys}_{\check G})$ 的点 $(E,\nabla,A)$，再要求 $A_x$ 逐点幂零得 $\mathrm{Nilp}$。
- {{card:glc/concept/global-nilpotent-cone}} — **全局幂零锥** — 余切叠 $T^*\operatorname{Bun}_G=\operatorname{Higgs}_G$ 在 Hitchin 映射下零纤维；去掉正则轨迹的 $\mathrm{Nilp}_{\mathrm{irreg}}$ 恰对应反温和对象。
- {{card:glc/concept/hecke-lisse-sheaves}} — **Hecke 光滑层与幂零奇异支撑** — 所有迭代 Hecke 变换都沿曲线方向局部常值的层；在 Betti 情形，这与幂零奇异支撑等价。
- {{card:glc1/conjecture/glc-conjecture}} — **几何 Langlands 猜想（de Rham 与 Betti 两种陈述）** — 断言 Langlands 函子 $L_G$ 是等价；de Rham 与 Betti 两个版本在本篇被证明互相等价。
- {{card:glc/concept/cuspidal-de-rham}} — **尖点 de Rham 形式（猜想）** — de Rham 侧应在 $\operatorname{DMod}_{\mathrm{coh}}(\operatorname{Bun}_G)$ 尖点部分与 $\operatorname{Coh}$ 的不可约局部系统侧间有 $t$-正合等价。
- {{card:bzg/concept/proof-map}} — **五篇论文的证明架构** — 无分歧 GLC 的证明由五篇论文组成：构造 Langlands 函子、Kac–Moody 构造尖点层、Eisenstein 归纳、ambidexterity、重数一。
- {{card:bzg/concept/spectral-action}} — **谱作用定理** — QCoh(Loc_Ǧ) 作用在 Shv(Bun_G) 上，特征值由 Ǧ-局部系统给出。
- {{card:bzg/concept/indicoh-nilpotent-support}} — **$\operatorname{IndCoh}_{\mathcal N}$ 与幂零奇异支撑** — $\operatorname{IndCoh}_{\mathcal N}(\operatorname{Loc}_{\check G})$ 是允许“广义函数”的层范畴，只保留幂零方向上的奇异支撑。
- {{card:glc/concept/categorical-trace}} — **范畴迹** — 对可对偶 DG 范畴与自函子，仿向量空间迹的公式定义、落在 $\operatorname{Vect}$ 中的对象。
- {{card:glc/concept/frobenius-twisted-trace}} — **Frobenius 扭曲的迹与谱分解** — 把 $\operatorname{Fr}$ 与迭代 Hecke 变换复合后的范畴迹（取值于 $\operatorname{QLisse}(X^I)$）猜想为相应 shtuka 模空间的上同调。
- {{card:glc/concept/whittaker-conservativity}} — **Whittaker 系数的保守性** — 限制到温和部分后，重整化 Whittaker 系数函子保守——系数为零则对象本身为零；de Rham 与受限（Betti／可构造）两种形式各有一条。
- {{card:glc/concept/whittaker-equivalence}} — **Whittaker 形式与 oper 上的 IndCoh** — 临界 Whittaker 范畴 $\simeq\operatorname{IndCoh}(\operatorname{Op}_{\check G}(D^\times))$；再加「局部系统延拓到 $D$」即得 FLE 的谱侧。
- {{card:glc/concept/eisenstein-compatibility}} — **Eisenstein 函子的 Langlands 相容性** — 图表 (16.1)：自守 Eisenstein 函子 $\operatorname{Eis}_P$ 与谱侧 $\operatorname{Eis}^{\mathrm{spec}}_{\check P}$ 在 Langlands 函子下相容。
- {{card:glc/concept/eisenstein-reduction}} — **Eisenstein 生成的子范畴与尖点归约** — 设真 Levi 的 Langlands 等价已成立，则 $\mathbb L_G$ 在 Eisenstein 直和因子上是等价 (16.5)，整体问题归约到尖点部分。
- {{card:bzg/concept/kac-moody-opers}} — **Kac–Moody 局部化与 opers** — 用临界水平 Kac–Moody 表示与 Beilinson–Bernstein 局部化构造尖点层；其对偶参数是 opers。
- {{card:glc/concept/factorization-fle}} — **因子化 FLE 与谱 Poincaré 函子** — 定理 15.2.1 的 Ran 空间版本：临界 KL 范畴在 Ran 上等价于非分歧 oper 上的 IndCoh，与局部化相容。
- {{card:glc/concept/double-adjunction}} — **双伴随性与自对偶代数** — 定理 16.8.1：尖点函子的左、右伴随典范等价；由此 $\mathcal A_{G,\mathrm{irr}}$ 完美且自对偶。
- {{card:glc/concept/cuspidal-conservativity}} — **尖点函子的保守性** — 定理 16.7.1：$\mathbb L_{G,\mathrm{cusp}}$ 保守；配合左伴随，只需识别单子 $\mathbb L_{G,\mathrm{cusp}}\mathbb L^L_{G,\mathrm{cusp}}$ 为恒等。
- {{card:glc/concept/km-whittaker-duality}} — **Kac–Moody–Whittaker 对偶与常数项相容性** — 常数项相容性 (16.2) 需用 KM–Whittaker 对偶：临界 KL 范畴之间的函子由半无限上同调给出。
- {{card:glc/concept/hecke-eigensheaf-oper}} — **Beilinson–Drinfeld 定理：$\operatorname{Aut}_\sigma$ 是 Hecke 特征层** — 对每个 $V\in\operatorname{Rep}(\check G)$，$H_{V,x}$ 在 $\operatorname{Aut}_\sigma$ 上等于张量 $V_{\sigma,x}$，故它是 Hecke 特征层。
- {{card:kw/concept/n4-sym-theory}} — **$\mathcal N=4$ 超对称杨–米尔斯理论** — 十维超对称杨–米尔斯降维得到的四维最大超对称规范理论：16 个超荷、$\mathrm{SU}(4)_R$ R-对称与复耦合 $\tau$；本文对它作拓扑扭化、紧化并读出几何 Langlands。
- {{card:kw/concept/s-duality}} — **S-对偶** — 四维 $\mathcal N=4$ 的强弱对偶猜想：$\tau\mapsto-1/(n_g\tau)$，同时把 $G$ 换成 ${}^LG$、电换磁；它与 $T:\tau\mapsto\tau+1$ 生成离散群 $\Gamma$。
- {{card:kw/concept/gno-dual-group}} — **GNO 对偶群** — Goddard–Nuyts–Olive 对偶群：电核取 $G$ 的权格、磁核取对偶群 ${}^LG$ 的权格（即 $G$ 的余权格）；它把电磁对偶翻译成群论，也就是 Langlands 对偶群。
- {{card:kw/concept/topological-twist}} — **拓扑扭化** — 把自旋群对角嵌入自旋群×R-对称群，重新分解超荷表示，使某个超荷成为标量并平方为零；不是截断，理论仍是同一个 $\mathcal N=4$。
- {{card:kw/deriv/canonical-parameter}} — **典范参数 Ψ：定义、S 作用与消去 t** — 从拓扑项系数 eq (3.49) 出发，把 $t$ 与 $\tau$ 的组合定义为 $\Psi$ eq (3.50)；作用量写成 $I=\delta_tV+(i\Psi/4\pi)\int\mathrm{Tr}F\wedge F$，再用 $\delta'_t=\delta_t/\sqrt{1+t^2}$ 证明物理只依赖 $\Psi$，$S,T$ 在 $\Psi$ 上是 Möbius 变换。
- {{card:kw/concept/hitchin-moduli}} — **Hitchin 模空间** — Hitchin 方程 $F-\varphi\wedge\varphi=0,\ D\varphi=0,\ D\star\varphi=0$ 的解模规范群得到的空间 $M_H(G,C)$：复维 $(2g-2)\dim G$ 的超凯勒流形，是紧化后二维 sigma 模型的靶空间。
- {{card:kw/concept/hyperkahler-manifold}} — **超凯勒流形** — 带三个复结构 $I,J,K$（满足四元数关系）与相容度量、且三个辛形式都闭的流形；超凯勒性使同一流形上有一整族复结构，是二维 A/B 模型可以互换的几何前提。
- {{card:kw/concept/hitchin-fibration}} — **Hitchin 纤维化** — 把 $(E,\varphi)$ 送到 Casimir 不变量的映射 $\pi:M_H\to B$：底与一般纤维的复维都占一半、一般纤维是复环面，使其成为完全可积系统，也是 SYZ 镜像的几何基础。
- {{card:kw/concept/mirror-symmetry}} — **镜像对称（本文版本）** — 二维 sigma 模型的等价：A-模型与 B-模型互换。本文中 S-对偶把它实现为 $B_J(M_H(G))\cong A_K(M_H({}^LG))$，再复合 $I$ 得 $J$ 中的镜像对。
- {{card:kw/concept/thooft-operator}} — **'t Hooft 算子** — 规范理论的 disorder 算子：指定经典场奇点再积分；$U(1)$ 时按磁荷 $m$ 分类，一般群按 $^L G$ 的不可约表示 $^L R$ 分类，记 $T(^L R,S)$。
- {{card:kw/concept/affine-grassmannian}} — **仿射 Grassmannian** — 把丛在一点外固定平凡化后，Hecke 修改的空间就是仿射 Grassmannian $\mathrm{Gr}_G=G_{\mathbb C}((z))/G_{\mathbb C}[[z]]$；权 $^Lw$ 标号其 Schubert 胞腔。
- {{card:kw/concept/eigenbrane}} — **特征膜（eigenbrane）** — 线算子的特征膜：存在向量空间 $V$ 使 $XB\simeq B\otimes V$；特征值是向量空间而非数，交换的算子可同时有特征膜，$V$ 随基点连成平坦丛。
- {{card:kw/concept/hecke-eigensheaf}} — **Hecke 特征层** — $\mathrm{Bun}_G$ 上的层 $\mathcal F$，被 Hecke 算子作用后满足 $\mathbb H_x^V(\mathcal F)\cong V_E|_x\otimes\mathcal F$（族形式 $\mathbb H^V(\mathcal F)\cong V_E\boxtimes\mathcal F$）；它是几何 Langlands 中局部系统那一端的像。
- {{card:frenkel09/concept/gauge-theory-langlands-bridge}} — **（标题缺失）** — （摘要缺失）
- {{card:frenkel09/deriv/sdual-to-triangle}} — **（标题缺失）** — （摘要缺失）
- {{card:kw/concept/canonical-coisotropic-brane}} — **典范余各向同性膜（c.c. 膜）** — 空间充满的 rank-1 A-膜，曲率由几何确定：$F=(\Im\tau)\omega_J$（或反号），$(\omega^{-1}F)^2=-1$；开弦代数是微分算子，是 §11 的翻译器。
- {{card:bzg/concept/physics-s-duality}} — **S-对偶、Kapustin–Witten 与 3-流形** — Kapustin–Witten 说明 GLC 来自 4d $\mathcal N=4$ 超 Yang–Mills 的 S-对偶，经扭曲与降维得到 2d TQFT 的边界条件范畴。
- {{card:glc/concept/restricted-local-systems}} — **受限局部系统叠** — de Rham 之外层论里替换 $\operatorname{LocSys}_{\check G}$ 的受限叠，用取值在 $\operatorname{QLisse}(X)$ 里的张量函子描述。
- {{card:bzg/concept/dolbeault-glc}} — **Dolbeault 几何 Langlands** — Dolbeault GLC：Higgs_G 与 Higgs_Ǧ 上的凝聚层等价，即 Hitchin 系统的 SYZ 镜像。
- {{card:bzg/concept/quantum-glc}} — **量子几何 Langlands** — 量子 GLC 是 GLC 的形变：用扭曲 $D$-模/量子群替换通常层范畴，关于 $G$ 与 $\check G$ 对称。
- {{card:bzg/concept/ramified-glc}} — **分歧几何 Langlands** — 分歧 GLC 允许局部系统在标记点有极点/分歧；Bezrukavnikov 的 tame 几何 Satake 给出部分框架，但一般情形仍 open。
- {{card:bzg/concept/local-langlands}} — **局部 Langlands 与 Fargues–Scholze** — 局部 Langlands 把 $G(F)$ 的表示范畴与 Langlands 参数联系起来；Fargues–Scholze 把它实现为 Fargues–Fontaine 曲线上的几何 Langlands。
- {{card:bzg/concept/relative-langlands}} — **相对 Langlands 与 periods** — 相对 Langlands 研究自守形式上的“测量”（periods），并把它们与谱侧的对应测量匹配；L-函数只是其中一例。
- {{card:glc/concept/fundamental-local-equivalence}} — **基本局部等价（预期形式）** — 临界 Kazhdan–Lusztig 范畴预期等价于 $\operatorname{Op}^{\mathrm{unr}}_{\check G,x}$ 上的 $\operatorname{IndCoh}$；§14.5 构造只用到真空生成部分。

**怎么用这张表。** 每张卡是对应文献某一节的中文重写（`rights: rewritten`），带原文页码与 `[[条目]]` 互链；它不是本页的替代品，而是「想深挖某一句」时的入口。若本页与卡片冲突，以原始文献（附录 C 的 BZ26/SCH26/CL23 页码）为准，并回报勘误。

## 附录 E　证明总图

下面这张图只画**证明的依赖顺序**，不画概念关系；节点后的编号是读原文时的锚点（SCH26 为原文印刷页，CL23 为书页）。

```mermaid
flowchart TD
    Q["函数域上的问题<br/>问题 1.2 p.3"] --> C1["陈述猜想<br/>猜想 1.5 p.6 / 猜想 2.10 p.17"]
    C1 --> A1["自守侧层范畴<br/>定理 2.2 p.12、定理 2.7 p.16"]
    A1 --> A2["幂零子范畴 D_Nilp<br/>定理 3.4 p.21"]
    A2 --> S1["谱作用<br/>定理 5.1 p.26、推论 5.3 p.28、定理 5.9 p.32"]
    S1 --> S2["Beilinson 投影子 + Frobenius 迹<br/>注 7.1 p.36、定理 8.2 p.39"]
    S2 --> W1["Whittaker 层与 Langlands 函子<br/>定义 9.2 p.42、定理 9.3 p.42、定理 9.6 p.44"]
    W1 --> E1["Eisenstein 与第二伴随<br/>定理 10.1 p.47"]
    E1 --> K1["Kac–Moody 局部化与 opers<br/>定义 11.1 p.50、定理 11.4 p.51"]
    K1 --> F1["尖点收口 §12 p.52–53<br/>重数一定理"]
    F1 --> TH11["定理 2.11：char 0 成立"]
    TH11 --> TH12["定理 2.12：char p 成立（LocSys′）"]

    GR["五部曲 I–V<br/>构造 L_G、FLE、抛物相容、ambidexterity、重数一"] -.-> A1
    FR["Færgeman–Raskin 2025<br/>Whittaker 系数保守性"] -.-> F1
    KM["ABCCFGLRR 2024<br/>Kac–Moody 局部化（外部大定理）"] -.-> K1
```

**读图要点。**

1. **两条竖线**：左边是「自守侧越收越紧」——从全体层范畴收到 $D_{\mathcal{N}}$，再被投影子/$D$-模几何收口；右边是「谱侧从作用升级为等价」——谱作用只是函子，Langlands 函子才是等价的一半，另一半由 Whittaker 保守性补上。
2. **三根虚线**是「先信一次」的外部输入：没有五部曲的构造、没有 Færgeman–Raskin 的保守性、没有 Kac–Moody 局部化，这张图是断的。文中凡引这三处，都要写明它们在本页之外。
3. **尖点收口**是唯一同时用到「谱侧几何（$\mathrm{LocSys}$ 的整体截面很少）」与「自守侧显式计算（Whittaker 层的自同态）」的一步，所以它是五部曲 V 的标题，也是整条链最脆弱的一环。
4. **CL23 的五部件**（第 16 章，p.76–83）与图中节点一一对应：粗函子 $L_G^0$、重整化提升、Eisenstein 相容、Eisenstein 归纳、尖点收尾；区别只在 CL23 把「谱作用」当作已备工具，没有再拆。

## 附录 F 勘误与正负对照（v2.0.6）

2026-11-29，本综述收到一份针对 v2.0.4/v2.0.5 的独立盲审（审稿记录见 `datasets/encyclopedia/pages/work/survey-v2/_REVIEW-v3.md` 一并归档的清单 B；审稿人给出的行号对应旧版，本页按**内容**定位）。我们逐条回原文核对：成立的就改，并在此留下「旧说法—为何错—新说法—依据」四列对照；不成立或无法判定的单列说明。v2.0.6 的全部实质改动都出自这张表。

### F.1 正负对照表

| 编号 | 旧说法（v2.0.5） | 判定 | 新说法（v2.0.6） | 依据 |
| --- | --- | --- | --- | --- |
| B1 | §3 多处笼统说「主定理只对 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$ 成立」「全 $D(\mathrm{Bun}_G)$ 太大，几何 Langlands 对全范畴并不成立」 | 成立 | de Rham 情形自守侧是**完整**的 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$，不取 (ind-)holonomic 子范畴；需要取 $D_{\mathrm{Nilp}}$ 的是 Betti/étale 情形 | GLC I §0.1.2–0.1.4（$L_G$ 与 $L_{G,\mathrm{coarse}}$ 定义域均为 $D$-$\mathrm{mod}^{1/2}(\mathrm{Bun}_G)$）；SCH26 §3 p.23（de Rham 取完整导出范畴）；SCH26 §2 p.17、§3 p.22（Betti 的 $D_{\mathrm{Nilp}}$） |
| B2a | 「$\mathrm{Jac}(X)$ 是 $2g$ 维复环面」 | 成立 | 「复维 $g$ 的阿贝尔簇；作为实拓扑群是 $2g$ 维环面 $(S^1)^{2g}$」 | BZ26 §2.2.1 p.9：torus of dimension $g$，$\mathrm{Jac}(C)\cong(S^1)^{2g}$ |
| B2b | 「$\sigma$ 在 $x$ 处的局部单值」「特征值 = 局部单值」 | 成立 | 「$\sigma$ 在点 $x$ 处的**纤维（求值）**」「特征值 = 纤维求值」 | BZ26 §3.2 p.15–16 脚注 7：谱作用把表示 $V$ 送到局部常值族，其在局部系统 $E$ 处的纤维由 $x$ 处求值给出；SCH26 定理 2.7 p.16 |
| B2c | 「$\mathrm{Bun}_{\mathbb{G}_m}=\mathrm{Pic}(X)\cong\mathbb{Z}\times\mathrm{Jac}(X)$」未提自同构 | 部分成立 | 补一句：作为叠还带 $\mathbb{G}_m$ 自同构，$\mathbb{Z}\times\mathrm{Jac}$ 是粗化/刚性化层面；BZ26 指出 Jacobian 情形忽略这同一个 $\mathbb{C}^\times$ 无害 | BZ26 §2.2.2 p.9–10；§2.4 p.12 脚注 5 |
| B2d | 「$\mathrm{QCoh}((\mathbb{C}^\times)^{2g})$ 是 $\mathbb{Z}^{2g}$-分次的向量空间范畴」 | 成立 | 「$\mathrm{Rep}(\mathbb{Z}^{2g})$（即 $\mathbb{Z}^{2g}$-分次向量空间范畴）经 Fourier–Mukai 与 $\mathrm{QCoh}((\mathbb{C}^\times)^{2g})$ 等价」 | BZ26 §2.4 p.12：$\mathrm{Loc}(\mathrm{Jac}(X))=\mathrm{Rep}(\mathbb{Z}^{2g})$ 与 $\mathrm{QCoh}((\mathbb{C}^\times)^{2g})$ 的等价 |
| B2e | 同一段里把 de Rham 自守侧接到 Betti 谱侧 $(\mathbb{C}^\times)^2$ | 成立 | 明确 de Rham 谱侧为 $\mathrm{LocSys}^{\mathrm{dR}}_{\mathbb{G}_m}(X)$（$g=1$ 时是椭圆曲线上的 $\mathbb{C}$-丛/Szpiro 曲面），Betti 谱侧才是 $(\mathbb{C}^\times)^2$，并标明切换点 | BZ26 §2.3 p.11、§2.4.1 p.12–13 |
| B3 | 「可约局部系统对应非摩天层、纤维维数大于一」 | 部分成立（措辞过强） | 删去「非摩天层、纤维维数大于一」，改为「可约局部系统仍是 $\mathrm{LocSys}$ 中的参数点，对应更一般的对象；可约性与尖点/非尖点的关系需更细的局部–整体分析」；最终措辞列为本页的专家邮件素材（见 F.3） | SCH26 猜想 2.10 p.17–18（覆盖所有对象）；SCH26 注 12.1 p.53 |
| B4 | 把 Hitchin 纤维化/零纤维写在 $\mathrm{LocSys}_{\hat G}$ 上 | 成立 | Hitchin 映射定义在 $\mathrm{Higgs}_{\hat G}=T^*\mathrm{Bun}_{\hat G}$ 上，$\mathrm{Nilp}=\mathrm{Hitch}^{-1}(0)$ 在 Higgs 侧；$\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}$ 经 $\mathbb{C}^\times$-退化极限落入 $\mathrm{Higgs}_{\hat G}$ | BZ26 §4.1 p.18–19 |
| 附注 1 | 「$\mathrm{Bun}_{GL_n}$ 每个分支是有限型叠」 | 成立 | 「每个分支局部有限型但**不**拟紧（有无穷尾巴）」 | BZ26 §2.2.2 p.9–10：connected components are not (quasi)compact |
| 附注 2 | 手算只写 $G=SU(2)$ 与 $\hat g=4\pi/g$，未点明对偶群 | 成立 | 补「$SU(2)$ 的 Langlands 对偶群是 $SO(3)=PSU(2)$，故 $G$ 与 $\hat G$ Lie 代数相同、整体形式不同」 | KW06 §1 p.2–5、§2 p.6–15；GNO=Langlands 对偶群 |
| 附注 3 | 「$L_G$ 的右伴随……叫粗 Langlands 函子的导出版本」 | 成立 | 粗函子 $L_G^{\mathrm{coarse}}=\Psi_{\mathrm{Nilp},\{0\}}\circ L_G$，同时是谱作用温度化函子 $L^L_{G,\mathrm{temp}}$ 的右伴随；$L_G$ 自己的右伴随是 $L_G^R$（ambidexterity 中出现） | GLC I §0.1.4（关系式）、§1.4.5（右伴随）；SCH26 定义 9.2 p.42、定理 10.1 p.47 |

### F.2 函子与伴随关系（改对后的版本）

| 函子 | 定义域 → 靶 | 角色 |
| --- | --- | --- |
| $L_G$ | $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)\to\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ | Langlands 函子；de Rham 主定理断言它是等价 |
| $L_G^{\mathrm{coarse}}$ | $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)\to\mathrm{QCoh}(\mathrm{LocSys}_{\hat G})$ | $\Psi_{\mathrm{Nilp},\{0\}}\circ L_G$；也是 $L^L_{G,\mathrm{temp}}$ 的右伴随 |
| $L_G^R$ | $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})\to D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$ | $L_G$ 的右伴随（ambidexterity 语境） |
| $\mathrm{Eis}^P_!$ | $M$ 侧层范畴 → $\mathrm{Bun}_G$ | Eisenstein；与常数项 $\mathrm{CT}^{P^-}_!$ 构成第二组伴随 |
| $P$ | $D(\mathrm{Bun}_G)\to D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$ | Beilinson 谱投影子；保紧对象但非伴随 |

### F.3 未决与专家邮件素材

- **B3 的可约情形措辞**：可约局部系统对应的谱侧对象「一般长什么样」需要局部–整体分析（Eisenstein/尖点对应、$L$-包），本页只做了保守陈述。合适的提问：*For a reducible $\hat G$-local system $\sigma$ in the de Rham setting, what is the precise shape of the spectral-side object (e.g. as an object of $\mathrm{IndCoh}_{\mathrm{Nilp}}$ supported at $\sigma$), and how does it decompose according to the Eisenstein/parabolic structure?*
- **Bun_{G_m} 的叠结构**：忽略 $\mathbb{G}_m$ 自同构的「粗化」在 $\mathrm{GL}_1$ 主定理的归一化中是否需要额外 twist，可由专家确认；本页按 BZ26 的处理（Jacobian 情形无害）保守写出。
- 审稿意见中标注「第四版不要按这三条改」的三条具体内容未附原文，本页未处理；若后续拿到清单会并入下一次勘误。
- 数据源与公式排版：附录 D 的卡片摘要来自资料卡 JSON；卡片 `bzg/concept/picard-jacobian` 的 summary 曾写「2g 维复环面」，本版已同步改为「复维 g（实维 2g）」。

### F.4 插图来源与致谢

- 图 1-1（Mellin 变换）、图 2-1（$\mathrm{Bun}_G$ 分层）、图 2-2（Hitchin 纤维化与 Whittaker 层）三幅 Ben-Zvi 综述插图，绘者为 **Elliot Kienzle**，出自其 Langlands 画廊：<https://chessapig.github.io/art/langlands>；原图随 David Ben-Zvi, *What is the Geometric Langlands Correspondence about?*, AMS Current Events Bulletin（arXiv:2605.23167v1, 2026）发表，版权归原作者与绘者，本页按引用与教学用途使用，权利人通知即撤。
- 绘者对三幅图的官方图说标题分别是 **The Mellin transform on Sheaves**（`#slide=1mellin`：层上 Mellin 变换是 $\mathrm{Loc}(\mathbb{C}^\times)$ 与 $\mathrm{QCoh}(\mathbb{C}^\times)$ 的范畴等价；绘者画成字面「谱分解」，局部系统拆成各光谱、覆叠局部系统送单点、摩天层=「白光」）、**Moduli space of $G$-bundles**（`#slide=3bun-g`：强调分层，每一层的边界由上一层构成）、**The Hitchin fibration and the Whittaker sheaf**（`#slide=2hitchin`：$\mathrm{Bun}_G$ 出现在 Hitchin 模空间内部、住在幂零锥里但不等于整个锥、附近纤维是环面、Whittaker 层支撑在 Hitchin 截面上且与 $\mathrm{Bun}_G$ 不相交、它在谱分解中扮演「白色」故画成白色麦田）。本版已把这三段官方图说译入正文图注（图 1-1、2-1、2-2），并在图注给出画廊锚点。
- 图 4-x（F09 三角与对偶奇异纤维）出自 Frenkel, *Gauge theory and Langlands duality*（Bourbaki n° 1010, arXiv:0906.2747）的示意图，版权归原作者。
- 站点渲染版（`site/gl/geometric-langlands.html`）由 `tools/build_topics.py` 生成，图片从 `datasets/encyclopedia/assets/` 复制到 `site/gl/assets/`；仓库内 Markdown 预览时图片路径相对 `site/gl/` 解析。

### F.5 审稿记录

- 第一轮结论 `_REVIEW-v2.md`、第二轮 `_REVIEW-v2-round2.md`、本次盲审清单 B（截图与要点）与三份审稿记录一并留档；回复按 B1–B6、S1–S6、M1–M8 与原编号逐条给出。
