# 卡片派工说明（satake17 卡片集）

本文件是 `datasets/satake17/` 卡片生产的统一派工书。每位卡片手只读自己那一节，只写自己名下的文件，不改别人的卡、不改 `tools/`、不 git、不联网。

## 0. 共同必读

1. `datasets/satake17/cards/concepts/geometric-satake.json` —— 概念卡样板（字段、密度、`$\LaTeX$` 写法照它）。
2. `datasets/satake17/cards/derivations/mv-homology.json` —— 推导卡样板（`goal/setup/steps/result/gaps` 结构）。
3. `datasets/satake17/tools/lint_cards.py` —— 校验规则：ID 正则 `^satake17/(concept|deriv|correction)/[a-z0-9-]+$`；页界 1–38；`sources` 每项必填 `section`（如 `"§2"`）、`pages`（整数数组）、`anchor`（形如 `"A p.4 · 定义 2.4"`）、`quote`（原文英文逐字，含 `ﬁ` 等原样字符，不改写）；概念卡 `key_points` ≥3、`formulas` ≥1、`pitfalls` ≥1、`related` 非空；推导卡 `steps` ≥3 且每步 `no/text/why/locator/provenance`（A=原文、B=本卡补证、C=外部）。
4. `08_source_code/SY02-49_几何Satake讨论班讲义/工程文件/work/glossary.tsv` —— 术语译名，必须遵守。
5. 原文分节文本 `08_source_code/SY02-49_几何Satake讨论班讲义/工程文件/work/原文/sNN_pAA-BB.txt`；公式核对看 `.../工程文件/work/pages/pNNN.png`。
6. 全部卡片 `status="dev"`、`rights="rewritten"`。

## 1. 全套 id 清单（`related` 只准引用这里面的 id）

```
satake17/concept/geometric-satake
satake17/concept/bruhat-tits-tree
satake17/concept/lattice-in-K2
satake17/concept/hecke-operator
satake17/concept/langlands-dual-group
satake17/concept/satake-category
satake17/concept/affine-grassmannian
satake17/concept/schubert-cell
satake17/concept/ind-projective
satake17/concept/bd-grassmannian
satake17/concept/uniformization
satake17/concept/perverse-sheaf
satake17/concept/intersection-cohomology
satake17/concept/t-structure
satake17/concept/decomposition-theorem
satake17/concept/semismall
satake17/concept/springer-resolution
satake17/concept/tannakian-category
satake17/concept/algebraic-envelope
satake17/concept/reductive-iff-semisimple
satake17/concept/convolution
satake17/concept/fusion-product
satake17/concept/factorization-space
satake17/concept/ula
satake17/concept/mirkovic-vilonen
satake17/concept/hecke-correspondence
satake17/concept/wilson-line
satake17/concept/derived-satake
satake17/concept/equivariant-cohomology
satake17/deriv/mv-homology
satake17/deriv/tannaka-recover-G
satake17/deriv/satake-semisimple
satake17/deriv/iwasawa-stratification
satake17/deriv/classical-satake
satake17/correction/su-n-complexification
satake17/correction/uniformizer-p
satake17/correction/x2-should-be-xalpha
satake17/correction/gr-mu-closure-typo
satake17/correction/intersection-homology-indices
```

硬性要求：`satake17/concept/langlands-dual-group`、`satake17/concept/satake-category`、`satake17/concept/mirkovic-vilonen`、`satake17/deriv/tannaka-recover-G` 必须存在且 id 完全一致——它们已被旗舰卡 `related` 引用。

## 2. 轨道

O 总览与主定理 / A 经典 Satake 与 Bruhat–Tits 树 / B 仿射 Grassmann 簇 / C 反常层、导出范畴与分解定理 / D Tannakian 重构 / E 卷积与对称幺半 / F 证明与 Mirković–Vilonen / G 物理、Hecke 算子与导出 Satake。

## 3. 角色分工

### 角色 AB（10 张，`cards/concepts/`）

| id | 标题（可微调） | track | 主要页 |
|---|---|---|---|
| satake17/concept/bruhat-tits-tree | Bruhat–Tits 树 | A | 2–4 |
| satake17/concept/lattice-in-K2 | $K^2$ 中的格与主除子定理 | A | 3–4 |
| satake17/concept/hecke-operator | Hecke 算子与经典 Satake 定理 | A | 4–5 |
| satake17/concept/langlands-dual-group | Langlands 对偶群 | O | 1–2 |
| satake17/concept/satake-category | Satake 范畴 $\mathrm{Sat}_G$ | O | 28–29 |
| satake17/concept/affine-grassmannian | 仿射 Grassmann 簇 | B | 5–7 |
| satake17/concept/schubert-cell | Schubert 胞腔与维数公式 $\langle2\rho,\mu\rangle$ | B | 8–12 |
| satake17/concept/ind-projective | ind-射影 ind-概形 | B | 7–8 |
| satake17/concept/bd-grassmannian | Beilinson–Drinfeld Grassmann 簇 | B | 29–30 |
| satake17/concept/uniformization | 一致化定理（Beauville–Laszlo） | B | 6 |

读 `s02_p02-05.txt`、`s03_p05-08.txt`、`s04_p08-13.txt`、`s10_p28-30.txt`。

### 角色 CD（9 张概念 + 1 张推导）

概念卡（`cards/concepts/`）：

| id | 标题 | track | 页 |
|---|---|---|---|
| satake17/concept/perverse-sheaf | 反常层 | C | 13–15 |
| satake17/concept/intersection-cohomology | 相交上同调与相交复形 | C | 14–16 |
| satake17/concept/t-structure | t-结构与心 | C | 16–18 |
| satake17/concept/decomposition-theorem | 反常分解定理 | C | 22–24 |
| satake17/concept/semismall | 半小映射 | C | 23 |
| satake17/concept/springer-resolution | Springer 消解与 Steinberg 簇 | C | 24–25 |
| satake17/concept/tannakian-category | 中性 Tannakian 范畴 | D | 20–22 |
| satake17/concept/algebraic-envelope | 代数包络 | D | 26 |
| satake17/concept/reductive-iff-semisimple | 约化 $\iff$ 表示范畴半单 | D | 27 |

推导卡（`cards/derivations/`）：`satake17/deriv/tannaka-recover-G` 用 Tannaka 重构认出 $G^\vee$，track D，pp.32–33。

读 `s05_p13-16.txt`、`s06_p16-20.txt`、`s07_p20-22.txt`、`s08_p22-25.txt`、`s09_p25-28.txt`。

### 角色 EFG（9 张概念 + 2 张推导）

概念卡（`cards/concepts/`）：

| id | 标题 | track | 页 |
|---|---|---|---|
| satake17/concept/convolution | 反常层的卷积 $\star$ | E | 28–30 |
| satake17/concept/fusion-product | 融合积 | E | 31–32 |
| satake17/concept/factorization-space | 分解空间 | E | 30–31 |
| satake17/concept/ula | 泛局部无环（ULA）层 | E | 31 |
| satake17/concept/mirkovic-vilonen | Mirković–Vilonen 定理 | F | 33–34 |
| satake17/concept/hecke-correspondence | Hecke 对应与几何 Langlands | G | 34–35 |
| satake17/concept/wilson-line | Wilson 线与算子 | G | 35 |
| satake17/concept/derived-satake | 导出几何 Satake（Bezrukavnikov–Finkelberg） | G | 36–37 |
| satake17/concept/equivariant-cohomology | 等变上同调与库仑分支 | G | 36 |

推导卡（`cards/derivations/`）：`satake17/deriv/satake-semisimple`（$\mathrm{Sat}_G$ 半单性与单对象 $IC_\mu$，F，pp.32–33）、`satake17/deriv/iwasawa-stratification`（岩泽分解作为分层，F，p.34）。与已有的 `satake17/deriv/mv-homology` 互补，不要重复。

读 `s10_p28-30.txt`、`s11_p30-32.txt`、`s12_p32-34.txt`、`s13_p34-38.txt`。

### 角色 CORR（5 张，`cards/corrections/`）

| id | 位置 | 问题 |
|---|---|---|
| satake17/correction/su-n-complexification | p.2 例 1.2 前 | 把紧群 $SU_n$ 与复化群 $GL_n,SL_n,PGL_n,Sp_n$ 并列称「compact groups 的复化」，$SU_n$ 本身不是复化 |
| satake17/correction/uniformizer-p | p.3 §2 | 素元被排成 `p`，同页下文用 `π` |
| satake17/correction/x2-should-be-xalpha | p.10 §4 | 证明中 $x_2$ 应为 $x_\alpha$ |
| satake17/correction/gr-mu-closure-typo | p.12 §4 例 4.16 | 「$Gr_\mu=Gr_\mu$」应为 $Gr_{\le\mu}=Gr_\mu$ |
| satake17/correction/intersection-homology-indices | p.15 §5 例 5.7 | 悬垂例中 $I^0H^1$ 与 $I^1H^1$ 指标混排 |

correction 卡字段：`id, type="correction", rights="rewritten", status="dev", title, track, summary, question, location, original（原文英文逐字，保留错误）, corrected（含 LaTeX）, why（同页上下文/定义/数学一致性依据）, note（译文照改/照录+译注/不擅改，以及是否影响卡片）, related（2–4）, sources[{text,section,pages,anchor,quote}], provenance_note`。
track：su-n=O，uniformizer=A，x2 与 gr-mu=B，intersection-homology=C。
参照 `08_source_code/SY02-49_几何Satake讨论班讲义/资料卡/04-术语文献勘误.md` 的登记表，内容要一致。

## 4. 交付前自检

```bash
cd "C:/Users/admin/Desktop/数译发布/gitee_shuyi/datasets/satake17"
"C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe" tools/lint_cards.py --allow-missing
cd "C:/Users/admin/Desktop/数译发布/gitee_shuyi"
"C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe" tools/card_spec_check.py --set satake17
```

hard 错误清零；`related_broken` 若指向别人尚未写完的卡，在返回里列明即可。

## 5. 内容标准

- `summary` 3–5 句：是什么、为什么重要、在全书哪一步被用。
- `key_points` 写机制与判据，不写空话；每条一个完整判断。
- `pitfalls` 写真易错点（符号、命名、适用范围、底本笔误）。
- `question` 是这张卡要回答的**一个**问题，不要写成主题词。
- 中文学术语体，数学用 `$\LaTeX$`，与样板一致。
