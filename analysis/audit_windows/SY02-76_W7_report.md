# SY02-76（GLC II）ch19–ch25 语义审校报告（W7）

审校对象：`08_source_code/SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE`
（原文 `工程文件/work/source_sections/chNN.tex`，译文 `源码/chunks/chNN.tex`）
审校人：w7-glc2　日期：2026-12-02　范围：ch19–ch25 共 7 节，逐段对照

结论速览：**A 类 1 条、B 类 7 条、C 类 21 条**，共 29 条，全部 `status=open`，明细见 `SY02-76_W7.tsv`。
7 节均有正文，**没有“全注释节”需要跳过**。

---

## 1 每节规模与问题计数

| 节 | 内容 | 有效对齐段数 | A | B | C | 小计 |
|---|---|---:|---:|---:|---:|---:|
| ch19 | Spectral Poincaré functors | 252 | 0 | 1 | 6 | 7 |
| ch20 | The Langlands functor | 196 | 0 | 1 | 3 | 4 |
| ch21 | Ind-coherent sheaves in infinite type | 544 | 0 | 1 | 1 | 2 |
| ch22 | Factorization patterns | 1160 | 1 | 1 | 3 | 5 |
| ch23 | Unital structures | 1196 | 0 | 1 | 3 | 4 |
| ch24 | Chiral modules | 370 | 0 | 1 | 1 | 2 |
| ch25 | The spectral spherical category | 689 | 0 | 1 | 4 | 5 |
| **合计** |  | **4407** | **1** | **7** | **21** | **29** |

段数为“源文段落 ↔ 译文段落”的实际配对数。源文件里另有若干段是整段被 `%` 注释掉的 LaTeX、`\sssec{}`（审计用源文件把节标题清空）、`\medskip`、`\end{proof}` 等骨架行（各节 source-only 段数：ch19 0、ch20 4、ch21 6、ch22 14、ch23 17、ch24 6、ch25 11），译文不译，属正常，不计入缺译；该批条目已逐条人工核对（见第 6 节）。

## 2 最严重 3 条

**(1) ch22.tex:3552（A，唯一改动数学内容的错误）** 把 `the limit construction described in \secref{sss:fact restr limit}` 译成“所述**余极限**构造的细化”。本节 ch22.tex:3020 同一构造已译“极限”，`\secref{sss:fact restr limit}` 指向的也正是极限构造；limit/colimit 反译会让读者按余极限去重建该细化。改“极限构造的细化”。

**(2) ch24.tex:203 等 11 处（B，connective 全线译作“连接”）** ch24 把 `connective/coconnective` 一律译“连接/终余连接”“连接的交换代数”，而同书 ch21（30 处）、ch22（20 处）、ch25（10 处）一律作“连通”，ch23 仅 1 处真实用例也作“连通”。更麻烦的是 ch25 又把 `connection` 译作“连接”（ch25.tex:1948、1980）——同一个“连接”同时指连通性、联络、连接同态，三个概念撞在一个词上。这是本批唯一“整章偏离术语表”的问题，须整章改“连通”（coconnective 作“余连通/终余连通”）。

**(3) ch19.tex:168、299、1031（B，tautological 五种译法并存，波及 20 余处）** 同一词在七节内出现：不言而喻（ch19）、显然（ch19、ch20）、重言（ch21、ch23、ch24）、同义反复地/的（ch22）、重言地（ch24）五种写法；而 W1 已在 ch05–ch10 把 tautological 定为“标准的/恒等”。读者无法判断“定义使然”还是“论证省略”，且与已定稿口径冲突。统一口径即可，不必逐条裁决。

紧随其后的两条也值得优先处理：ch25.tex:12 的 **$\Spc$ 被写成 $\Sph$ 且译注与源文互相矛盾**（源 ch25.tex:9 定义 `=:\Spc_\cG^{\on{spec}}`，译注却称“原文以 $\Sph$ 记此范畴”）；ch23.tex:4037-4038 的 **tight 在同一小节内先留英文、后改“紧致”**（“紧致”在中文数学里固定指 compact，与 tight 语义相反）。

## 3 术语一致性（跨节汇总，TSV 只在首次出现处记一行）

| 原文 | 本批译法 | 判断与建议 |
|---|---|---|
| tautologically / tautological | 不言而喻 / 显然 / 重言 / 同义反复地 / 重言地 | 五种并存；统一为“标准的”（随 W1），或统一“平凡的” |
| connective / coconnective | ch24 作“连接”，ch21/22/23/25 作“连通” | 统一“连通 / 余连通”；ch24 整章需改（11 处） |
| connection | ch25 作“连接”，ch22 作“联络形式” | 统一“联络”；ch25.tex:1948、1980、154 需改 |
| connecting morphisms | “连接态射” | 改“过渡映射”，避免与 connection 混 |
| schematic / ind-schematic | “概形性的（schematic）” / 留英文 schematic / 留英文 ind-schematic | 统一“概形的（schematic）”；ch21.tex:239、ch22.tex:980/1000/1001 |
| renormalization procedure | “重整化手续”（ch21、ch22）/“重正规化步骤”（ch25） | 统一“重整化手续” |
| intertwine | “交错”（ch20.tex:80）/“相衔接”（ch20.tex:263 等）/“相缠绕”（ch25.tex:1520 等） | 统一“使……相容” |
| tight | 留英文（ch23.tex:3975 起）/“紧致”（ch23.tex:4037-4038 起） | 保留英文或作“紧的”，**不可用“紧致”** |
| incidence divisor / variety | “入射除子”/“关联簇” | 统一“关联除子/关联簇”（ch22.tex:3046） |
| canonical | “典范地等同”（ch20）/“自然地等同”（ch21.tex:505） | 宜统一“典范地”；未单列为问题，供术语表参考 |
| IndCoh / QCoh / Dmod | 未出现中文名混用；`\IndCoh` 记号保留 | 符合工程要求 |
| passable / placid / ind-placid | 全留英文（grep“可通行/平静”0 命中） | 符合工程要求 |
| chiral / factorization | 手性 / 因子化（因子化空间、因子化代数、因子化范畴） | 一致 |
| unital / lax unital | 有单位 / 松弛有单位；“对应有单位”（unital-in-correspondences） | 一致 |
| cofree / predual / cofinal | 余自由 / 预对偶 / 共尾 | 一致 |

## 4 引用抽核（5 条，核“见/由…推出”是否被改写）

每章 `\cite` 行数与源文一致（ch19 1、ch20 5、ch21 15、ch22 35、ch23 19、ch24 9、ch25 8）；译文每章开头多出的 1 行是译者体例注释，不是正文。抽核样本：

1. ch21.tex:250 “下述论断在 `\cite[Theorems 2.2.4 or 2.2.6 and Proposition 6.3.8]{Ga5}` 中建立：” ← 源 ch21.tex:258 “The following assertion is established in …”。**保留“建立于”，未被改成“由…证明”。**
2. ch21.tex:303 “设 $\CY$ 是归纳仿射归纳概形（见 `\cite{GaRo1}`）。按 {\it loc. cit.} 中的推论 1.6.6，” ← 源 ch21.tex:313。**“见”与 loc. cit. 指向未走样。**
3. ch20.tex:32 “即其右伴随是全忠实的（例如证明见 `\cite[Corollary C.1.8 and Sect. C.1.9]{GLC4}`）。” ← 源 ch20.tex:29 “(the proof is given, e.g., in …)”。**“proof is given”未升格为“证明”。**
4. ch25.tex:58 “我们有如下断言（`\cite[Lemma 9.8.1]{Ra4}`）：” ← 源 ch25.tex:65；ch25.tex:110 “是等价（参看 `\cite[Proposition 6.2.7]{Ga5}`）。” ← 源 ch25.tex:121。**“cf.”作“参看”，未改成“由…推出”。**
5. ch22.tex:62 “（详细的讨论见 `\cite[Sect. 2]{Ro2}`）。” ← 源 ch22.tex:74；ch23.tex:95 “细节见 `\cite[Sect. C.3]{Ro2}`。” ← 源 ch23.tex:109。**两处 “see … for details” 均保持“见”。**

## 5 源文勘误（译文照录，已在 TSV 的 source_errata 列记录）

1. **ch19.tex:412**：源 `(\iota)^{\on{glob}})^{\IndCoh}_*` 括号不配对（多一个右括号、缺 `\mf`）。
2. **ch21.tex:1820-1821**：`$$\ldots\quad \IndCoh^*(\wt\CY_2)\rightrightarrows \IndCoh^*(\CY_1),$$` 该 `\quad …` 片段在同一公式行内重复出现两遍（译文 ch21.tex:1779-1780 照录）。
3. **ch25.tex:9 / :1942-1943 / :1976-1977**：定义用 `\Spc_\cG^{\on{spec}}`，同节其余 33 处作 `\Sph_\cG^{\on{spec}}`；源文记号自身不一致，建议按 :9 的定义统一为 `\Spc`。
4. （未单列）**ch22.tex:11-14** “The datum of … attached to such $\ul{x}$ a category $\bA_{\ul{x}}$” 语句破碎；**ch22.tex:1984** `\on{ComAlg}(\Dmod(X)` 缺右括号；**ch22.tex:127** “the corresponding $\CZ$” 疑应为 `$\CT_\CZ$`。三处译文均照实转写。

## 6 漏译 / 增译核查

- 用 `\label` 锚点式对齐（banded DP，锚点区间内再逐段配对）得到 4407 对；源侧未配对的段落逐条打开核对，**未发现真漏译**：全部是 `%` 注释段、`\sssec{}`（空标题）、`\medskip`、`\end{proof}` 一类骨架行，或被并入相邻段的公式行。
- 四处“看起来整段不见了”的，都已在译文找到：ch22 源 S508-511 → ch22.tex:483；ch22 源 S3180-3182（“Hence, the essential image of the forgetful functor … generates …”）→ ch22.tex:3075 之后“因此，遗忘函子 … 的本质像生成 $\Rep(G^\alpha_S)$。”；ch24 源 S884-892（Ext¹ 反例的注）→ ch24.tex:797；ch25 源 S1265 → ch25.tex:1135。
- 增译侧（target-only）仅 4 段：ch21 1、ch22 2、ch24 1，打开核对后均为 `\medskip`/`\begin{itemize}` 一类骨架行，或“为建立上述构造的相容性，只需证明：……”这种把下一段拆开、属排版性增行，**不算增译**。
- 公式层面：逐段比较原文与译文的公式 token 多重集，ch19 仅 4 段差异、ch20 仅 3 段差异，均为 `\zhnote` 译注中额外引用的公式，正文公式无缺失。

## 7 方法与局限

- 工具：`align5.py`（`\label` LCS 锚点 + 段内 DP）产生 4407 对；`show2.py` 把行间公式折叠为 `[D]`、按英文实词数过滤，只比散文；`check2.py` 自动比对数字、否定词（not/no/never/neither/nor）、量词（any/every/only/at most/at least/exactly/both），共报提示 ch21 6、ch22 46、ch23 50、ch24 29、ch25 32 条，抽样核对均为单字否定词（非/不/无/未）与 `\eqref` 编号造成的误报。**结论只取人工逐段对照的结果。**
- 三次以上“疑似漏译/错译”经回查 `.tex` 证明是对齐漂移或过滤视图吞行（以 `$$` 开头且公式后接文字的整行会显示成 `[D]`）。凡 [ZH] 只剩“设/[D]/[D]”或整行消失，一律回原文。
- W7 审读阶段未改任何 `.tex`、未 `git commit`；随后按 lead 指示把 A/B 条落地（见 §8）。未核对 PDF 页码（源文件 `\sssec{}` 标题被清空，页眉/目录无法稳定映射，TSV 的 location 一律用 `源码/chunks/chNN.tex:行号`）。
- 建议下一批（W8）优先处理：ch24 整章 connective、ch25 的 connection/connecting、tautological 统一、ch19.tex:168 合并行的落地修改。

## 8 落地修改（2026-12-02，依 lead 指示）

把 A/B 共 8 条全部落进 `源码/chunks/`，C 条只改无歧义者；改后重编确认。

### 8.1 改了哪些文件

| 文件 | 改动 | 主要内容 |
|---|---|---|
| ch19.tex | 14 处 | tautological 5 处（不言而喻→标准的/按定义）、schematic→概形的（schematic）、与自对偶性的互动→相容性、L^glob 仿射空间改写、3 处公式内 `\text{ and }`→`\text{ 与 }`、:897 公式内句号 |
| ch20.tex | 19 处 | intertwine 全部改“使……相容”（含“交错”“相衔接”共 19 个位置）、`其中线`→`其中一维线`、`在复合函子 Γ 之后`→`在与函子 Γ 复合之后`、删译注中的“[来源：…]”标签 |
| ch21.tex | 4 处 | `schematic 态射`→`概形的（schematic）态射`、`重言函子`/`重言同构`→`标准的`、删除重复的 \quad 公式片段 |
| ch22.tex | 18 处 | 同义反复系列→标准的/按定义、`ind-schematic`→`归纳概形的`、关联除子、Weil 限制句、万有性句、(A,C) 总体、**余极限→极限（A 条）** |
| ch23.tex | 26+2 处 | 重言→标准的（9 处）、删 3 处“分别地。”、`在右端态射`、`由两个事实得到`、`n 次复合`、tight 8 处（紧致→tight） |
| ch24.tex | 17 处 | 连接→连通 12 处、重言→标准的/按定义 4 处、`m 次复合` |
| ch25.tex | 31 处 | `\Spc` 按源文 3 处、连接→联络 3 处、连接态射→过渡映射、重整化手续、预复合、相缠绕→使……相容 10 处 |

合计 129 处替换（`apply.py` 逐条干跑后执行），另加 3 处收尾（ch19 删一个多余空行、ch23 两处 `tight` 前后空格）。

### 8.2 A 类（1 条，已改）

`ch22.tex:3552`：`所述余极限构造的细化` → `所述极限构造的细化`（源 `limit construction`；同节 :3020 本来就作“极限”）。

### 8.3 B 类（7 条，已改）

1. tautological 统一：形容词一律“标准的”，恒等型态射用“恒等”，副词 tautologically 用“按定义”（“标准地”不成话，故取“按定义”）；覆盖 ch19 5 处、ch21 2 处、ch22 9 处、ch23 11 处、ch24 5 处。W1 在 ch05–ch10 的口径是“标准的/恒等”，与此一致。
2. `schematic`：ch21.tex:239 →“概形的（schematic）态射”；ch22.tex:980/1000/1001 的 `ind-schematic`→“归纳概形的”；与 ch19.tex:180 的统一。
3. `intertwine`：ch20.tex:80/87/267/280/286/437/501/509/516 及同类共 19 处，统一“使……相容”。
4. `connective`：ch24 全章 12 处“连接”→ “连通”（coconnective 随之为“终余连通”），与 ch21/ch22/ch25 一致。
5. `connection`：ch25.tex:154/1948/1980 的“连接”→“联络”，与 ch22.tex:1059“联络形式”一致，不再与 connective 撞车。
6. `tight`：ch23.tex:4037-4038/4042/4057/4065-4066/4081/4087/4107 八处“紧致”→保留英文 tight，与 placid/ind-placid 的处理一致（“紧致”在中文固定指 compact）。
7. `\Spc`/`\Sph`：按源文，ch25.tex:12（定义处）与 :1730、:1761 改作 `\Spc_\cG^{\on{spec}}`，其余保持 `\Sph`；译注改写为“源文在此处及下文两处作 \Spc…其余各处作 \Sph…译文按源文保留这一差异”，与源文不再矛盾。

### 8.4 C 类（21 条）

20 条已改（无歧义的文字/语序/术语修正，未动数学内容）；1 条 **hold**：`ch19.tex:412` 的源文记号 `(\iota)^{\on{glob}})^{\IndCoh}_*` 括号不配对、缺 `\mf` 上标，无法确定原意，保留原记号与译者注，待源文核实（已记入 TSV 的 source_errata）。

### 8.5 重编结果

在独立副本（`chunks/` + `main.tex` + `preamble.tex`）中用 XeTeX 连续编译两遍：**0 error**（`grep -c '^!'` 为 0）、无 undefined control sequence、`Output written on main.pdf (513 pages)`。共用 `源码/` 目录当时有另一构建在跑（`main.pdf` 一度为 0 字节），为免互相覆盖，验证在副本完成，未改动共用目录的 aux/pdf。

### 8.6 未做

未 `git commit`；未改其它工程；除 §8.4 的 hold 项外，未改任何数学记号。
