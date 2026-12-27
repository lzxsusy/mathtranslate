# SY02-141 第二班独立语义 QA：ch09–ch10

审读对象：`工程文件/work/src_chunks/ch09.src.tex`、`ch10.src.tex` 对 `源码/chunks/ch09.tex`、`ch10.tex`；并核读两份 `work/contracts/ch09.md`、`ch10.md`，`work/术语冻结.md`，`work/glossary.tsv`，两份 `work/handoff/ch09.md`、`ch10.md`。未参与翻译；只读核对，除本报告外未新建或改动任何文件，未动 git。全文逐段对读，非抽样。

位置记法：`译 chXX.tex:Lx` 指 `源码/chunks/chXX.tex` 的行号；`底本 N` 指 `工程文件/work/source_fr.tex` 的行号，括号内 `chXX.src:N` 是 source chunk 的行号（后者含页锚注释，故与底本行号有固定偏移）。

**结论：S=0，G=0，A=4；无阻断项。**

| 块 | S 严重数学/逻辑错误数 | G 明显误译/术语错数 | A 可选润色数 |
|---|---:|---:|---:|
| ch09（p41–p43） | 0 | 0 | 2 |
| ch10（p44–p46） | 0 | 0 | 2 |
| 合计 | 0 | 0 | 4 |

## S（严重数学/逻辑错误，0 条）

无。

## G（明显误译/术语错，0 条）

无。

## A（可选润色，4 条）

**A-01**｜译 `ch09.tex:25`｜底本 2115（ch09.src:44）｜原文「une réunion d'ouverts $\Bun_{G}^{\leq \mu}$」｜现译「一族开子集 $\Bun_{G}^{\leq \mu}$ 的并」｜问题：`Bun_G` 是叠，此处的 `ouverts` 是“开子叠”；同段下文（译 L35）已把 `ouvert dans Bun_G` 译作“是 Bun_G 中的开子叠”，此处“开子集”略不统一，字面上也容易被读成底层集合｜建议改法：把“开子集”改为“开子叠”（“一族开子叠 … 的并”）｜证据：glossary.tsv 已定 `champ → 叠`；本段后文自己的译法即“开子叠”，只是措辞统一，意义不变。

**A-02**｜译 `ch09.tex:107`｜底本 2228–2232（ch09.src:159–163）｜原文「l'ind-schéma ({\it resp.} le schéma) classifiant les mêmes données que … plus une trivialisation de $\mc{G}_{k}$」｜现译「为分类与 … 相同的数据，再加上 $\mc{G}_{k}$ 的一个平凡化的 ind-概形（相应地，概形）」｜问题：“分类……的 ind-概形”的长定语隔得较远，首次读时容易把“数据”当成“分类”的宾语而不把“的 ind-概形”的归属一次读清；意思并无错｜建议改法：改为“为分类如下数据的 ind-概形（相应地，概形）：与 … 相同的数据，再加上 $\mc{G}_{k}$ 的一个平凡化”｜证据：源文是 `classifiant les mêmes données … plus une trivialisation`，把“数据”提前断句不改数学；纯可读性。

**A-03**｜译 `ch10.tex:46`｜底本 2299（ch10.src:71）｜原文「Si les entiers $n_i$ sont assez grands en fonction des copoids $\omega_i$」｜现译「若整数 $n_i$ 相对于余权 $\omega_i$ 足够大」｜问题：`en fonction de` 明说“依……而定 / 作为……的函数”，现译“相对于”把依赖关系说得稍弱；仍不会读成错误命题，属可选精确化｜建议改法：「若整数 $n_i$ 依余权 $\omega_i$ 而定、足够大」或「若整数 $n_i$ 作为余权 $\omega_i$ 的函数足够大」｜证据：源文 `en fonction des copoids` 强调的是界可取为余权的函数，对比“相对于”更显式；不影响条件的真值。

**A-04**｜译 `ch10.tex:99–104`｜底本 2377–2382（ch10.src:150–155）｜原文「du point de … associé par la \remref{rem-apres-action-Gnx-Grass} à [gather]」｜现译「由 \remref{rem-apres-action-Gnx-Grass} 与 [gather] 相伴随的 … 的点」｜问题：“由 A 与 B 相伴随的”搭配略生硬，A（引理/注）和 B（gather 中的数据）之间的关联方向不如原句清楚；读者稍顿一下仍能读懂｜建议改法：改为“按 \remref{rem-apres-action-Gnx-Grass} 的对应，与 [gather] 相伴随的 … 的点”，或“\remref{rem-apres-action-Gnx-Grass} 将 [gather] 所伴随到的 … 点”｜证据：源文 `associé par la remarque … à [gather]` 即“the point associated to [gather] by the remark”；纯语序/搭配，不涉数学。

## 存疑（不阻断）

无。

## 交接声明、页锚与机械核验

- **页锚真实**：ch09 的 `\ysrc{41}`、`\ysrc{42}`、`\ysrc{43}` 位于译 L4、L37、L66，与源 chunk 的页注（L7、L58、L98；底本行 2079、2129、2168）按内容落位一致；ch10 的 `\ysrc{44}`、`\ysrc{45}`、`\ysrc{46}` 位于译 L2、L32、L67，与源注（L7、L49、L104；底本行 2237、2278、2332）一致。特别核了跨句的 ch09 第 43 页锚（落在“条件”与 `iii$')_{\underline{\omega}}$` 之间）和 ch10 第 45 页锚（在 `\begin{rem}` 后），均与底本的分页所示一致。`page_anchors.tsv` 的 41–46 行也相符。
- **标签/引用**：ch09 `\label` 10/10、`\ref` 1、`\eqref` 3、`\cite` 12，名称与出现次序完全同；ch10 `\label` 9/9、`\ref` 3、`\eqref` 4、`\cite` 10，`\lemref`/`\remref`/`\defiref` 各 1，名称与次序完全同。环境 `\begin`/`\end` 名称序列逐项同（ch09 12 对，ch10 15 对）；`\nonumber` 各 1；没有新增、漏失或改动 `\label`。`\cite` 键中如 `brav-var` 前的空格也照源。没有残留 TODO/待译。
- **数字引用**：底本正文所有编号类文字均保留（如 2.4、2.7 c)、3.1、lemme A.3、2.3.7、2.12.1、2.3.4、1 à 3 等）；仅变的数字是译文新增的 `\ysrc` 页码。
- **公式**：遮罩 `\text{…}` 后按 token 全量比较，ch09 的 5 个 `gather` 环境、5 个 `$$…$$`、161 个 `$…$` 单元以及 ch10 的 5 个 `gather`＋1 个 `gather*`、5 个 `$$…$$`、169 个 `$…$` 单元全部一致（上下标、负号、系数、量词、括号、`\nonumber`、`\label` 均同）。唯一差别在译 L11：源文 `\{G\text{-torseur sur }X\times S, \text{localement trivial…}\}` 的逗号在数学段内，中译把它并入 `\text{…}` 文字边界（`…X\times S\text{ 上，对平展拓扑局部平凡}`）；只是标点随语序移位，不是符号改动。`\text` 的 4 处（ch09）+1 处（ch10）法文唯语法文字转写均核过：`G-torseur sur`、`localement trivial pour la topologie étale`、`pour tout point géométrique`、`toute $B$-structure…et tout`、`et`，语义均正确；内嵌的 `$B$`、`$\mc B$`、`$\mc G_s$` 等数学 token 未动。
- **交接声明**：ch09 自检的 label/ref/eqref/cite 数、环境 12/12、三条页锚；ch10 的 label 9、ref 3、eqref 4、cite 10、remref/lemref/defiref 各 1、`$` 数 358 为偶、三条页锚，均复核为真。汉字数约数在计数口径内（我用 CJK 正则得 ch09 含首行注释 1182，与交接同；ch10 得 1086 对“约 1083”）。`verify_chunk.py` 未重跑（该脚本会写 `源码/main_verify_*.tex`，与只读约束冲突）；只确认已有 `工程文件/work/_verify/ch09.pdf`、`ch10.pdf` 产物存在，不冒称独立重编译。
- **交接口径的一处小注记（非译误、不计 G）**：`work/qa/math_compare_batch2_raw.txt` 显示 ch09 的 `display envs 5 5`，但 `disp missing: 1 extra: 1`。原因是 `math_compare.py` 把 `\text{…}` 整块换成占位；中译把 $\mc G_s$、$B$ 等本来在文字外的符号移进了 `\text{…}` 内（中文语序），整块遮罩连它们一起抹去，于是产生伪差异。逐 token 比较该 `defi-Harder-Naram-split` gather（源/译各 95 个 token）完全一致，故不是数学改动。交接所称“公式片段 158/158 一致”仅对应脚本的 inline atoms 数；建议补注“行间公式按 token 级比较一致，原文文字重排会使整块遮罩法出现 1 对伪差异”。

## 核验范围

- **逐段读完**：`ch09.src.tex` 全 167 行、`ch09.tex` 全 110 行；`ch10.src.tex` 全 158 行、`ch10.tex` 全 106 行，从节标题到 `G(F_x)/G(\mc O_x)` 句末、从 `notation-disque-epointe` 到 `defi-beta-avant-Grass-lissite-lesssim` 末端，全部段、句、公式、环境、引用均逐项对读；未抽样。另读了两份契约、术语冻结、glossary、两份交接。
- **逐句语义**：所有法文分句都有中文对应，未发现漏译、增译、漏量词/换量词、条件或让步被删、注/猜想被写成定理、局部写成整体、单向条件写成充要。`pour tout` / `il existe` / `assez grands en fonction de` / `au-dessus de` / `pourvu que` / `donc sans doute pas` / `même à réduction près` / `sans chercher à donner un sens` / `de manière arbitraire` 等均按原强度保留；`resp.` 对的双方均在。没有把 `resp.` 的概形与 ind-概形颠倒；没有把 `G^{der}` 单连通时的断言推广为一般情形（一般情形仍保留 `il serait égal` 的“应当”语气）。
- **术语**：核过冻结表/词表相关项：Hecke 叠、几何 Satake 等价、仿射 Grassmann 形、光滑射影几何不可约曲线、约化群、分裂群、主丛、level、既约（子叠/闭子概形）、支配余权、余根格、截断、遗忘态射、formel voisinage（形式邻域）、穿孔邻域、Artin 叠、修正、有界、Weil 限制、张量函子、凝聚模、一致化子等均一致；未发现违反冻结译名或前后不一致。`Harder-Naramsimhan`、`Harder-Naramsinham-Shatz` 等源文拼写、`\overline{\omega}` 的源头笔误均照源，没有擅改。

## 整体评价

两章译文对源文高度忠实：数学内容、条件量词、指代、公式符号、环境与全部交叉引用未见实质偏差，术语与冻结表一致；未发现 S 或 G，也没有阻断项。仅有 4 条可选措辞润色（A），均不改变数学含义，可按需采纳，不采纳也不妨碍交付。
