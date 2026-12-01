# ch01 块报告

- 块 id：`ch01`
- 原书范围：pp. 16–24（PDF 第 28–36 页），第 1 章 §1.2–§1.5
- 源文件：`_底本\SY02-25\ch_blocks\ch01.txt`（只读）
- 产物：`源码\chunks\ch01.tex`（全文件 683 行；§1.1 为第 1–249 行，本块续写第 250–683 行，共 434 行、正文汉字 3491 字）
- 编译：`tools/check_chunk.py ch01` → **error 0 | missing char 0 | Overfull 0 | Underfull 0 | undefined 0 | 11 页**（本块内容占第 5–11 页）

## 一、范围与结构

章标题与 §1.1 为 Lead 预置，原样保留；本块自 `% —— 以下由译手续写（§1.2 起）——` 之后接写，四个 `\section` 与 `\label` 如下：

| 顺序 | 原书标题 | 译文标题 | label | 原书页 |
|---|---|---|---|---|
| 1 | Locality | `\section{局部性}` | `sec:1.2` | p.16 |
| 2 | Definition of a vertex algebra | `\section{顶点代数的定义}` | `sec:1.3` | p.20 |
| 3 | First example: commutative vertex algebras | `\section{第一个例子：交换顶点代数}` | `sec:1.4` | p.22 |
| 4 | Bibliographical notes | `\section{文献注记}` | `sec:1.5` | p.23 |

段落与断言逐条对应原书编号，无合并、无跳号：

- §1.2：1.2.1 场（含 (1.2.1)(1.2.2)、Z-分次、齐次场、共形维数、`\overline{V}`、`V_{\geq k}`）、1.2.2 场的复合、1.2.3 定义、1.2.4 另一种表述、1.2.5 命题（(1.2.3)）、1.2.6 证明（(1.2.4)、`\delta(z-w)^N_-`）、1.2.7 注（限制对偶空间 `V^\vee`）、1.2.8 解析表述（`P_i^j`、`(P\circ Q)_i^j`）、1.2.9 命题 (1)(2)(3)。
- §1.3：1.3.1 定义（四条数据 + 三条公理 + Z-分次）、1.3.2 注 1–4（含 (1.3.1) 超符号）、1.3.3 代数与顶点代数的类比、1.3.4 定义（同态 / 子代数 / 理想 / 商）、1.3.5 习题、1.3.6 引理（张量积）。
- §1.4：交换顶点代数的定义与两条互逆论证、1.4.1 注（T 作为形式加群的无穷小平移、Borcherds 的「奇异交换环」、本书的坐标观点）。
- §1.5：三段文献注记（[B1]、[FLM]、[FHL, DL]、[Kac3]、[FKRW]、[Li1]），末句照原书止于「[Li1]。」。

公式：编号式 5 个——(1.2.1)(1.2.2)(1.2.3)(1.2.4)(1.3.1)，label 为 `eq:1.2.1`…`eq:1.2.4`、`eq:1.3.1`；无编号行间式 21 个（`V=\bigoplus V_n`、`V_{\geq k}`、`\overline{V}=\prod V_n`、矩阵元 `\langle\varphi,A(z)B(w)v\rangle\in\C[[z^{\pm1},w^{\pm1}]]`、`f_{v,\varphi}`、`(z-w)^Nf_{v,\varphi}`、`(z-w)^NA(z)B(w)=(z-w)^NB(w)A(z)`、`P(z,w)\delta(z-w)^N_-`、`f_{v,\varphi}=P(z,w)/(z-w)^N`、`V^\vee`、`(z-w)^N\langle\varphi,\dots\rangle`、`P_i^j:V_i\hookrightarrow V\to\overline{V}\twoheadrightarrow V_j`、`(P\circ Q)_i^j`、`\sum\langle\varphi,P_k^jQ_i^kv\rangle`、`Y(\cdot,z):V\to\End V[[z^{\pm1}]]`、`Y(A,z)=\sum A_{(n)}z^{-n-1}`、`Y(A,z)|0\rangle\in V[[z]]`、`Y(A,z)|0\rangle|_{z=0}=A`、`[T,Y(A,z)]=\partial_zY(A,z)`、`Y(B)1=B` 链式等式、`\sum\frac{z^n}{n!}(T^nA)=e^{zT}A`）。

## 二、公式核对（对照 p-028…p-036 页面图）

逐条比对结果见 `ch01-formula-fixes.tsv`（1 行表头 + 13 行记录）。要点：

1. 文字层把 `\bigoplus` 印成 `M`、把 `\sum` 印成 `X`、把 `\prod` 印成 `\Pi`，且多处分行；本块所有求和/直和符号均以页面图为准重排。
2. `A_{(n)}` 的下标圆括号在文字层全部丢失（p.21 共 3 处），已按页面图补回——这是全书最容易误排的记号，`A_n` 与 `A_{(n)}` 语义不同。
3. `\overline{V}`（完备化）在文字层与普通 `V` 同形（p.17 两处、p.20 一处），已全部用 `\overline{V}`，并在正文中与 `V` 严格区分。
4. p.20 命题 1.2.9 的陈述写作 `A(z), B(z)`，而同命题 (1)(2)(3) 及全节其余各处一律作 `B(w)`；判为原书笔误，**照原样排** `B(z)`，紧随 `\zhnote{【原文如此】…}`，登记 tsv 第 9 行，未擅改。
5. p.18 的 `P(z,w)\delta(z-w)^N_-`：N 为上标、`-` 为下标（文字层分行），照页面图排，并加译注说明「上标 N 与下标 − 连读」。
6. p.16 的 `A_j\cdot v=0`（j 充分大）只是不锋利的界（原书自己接着给出 `j>n+K+\Delta`），非笔误，未登记、未改动。

## 三、图（原书 p.16，TikZ 重画）

`\section{局部性}` 之后、1.2.1 之前内联一幅 TikZ 图：粗横轴 → 右（`$z$ 的幂`）、粗竖轴 ↑（`$w$ 的幂`），距轴一格处各一条细边界线（x=-1、y=-1），影线按原图分三块——`{y\ge-1}` 与 `{x\ge-1,y\le-1}` 为单斜线、右上块 `{x\ge-1,y\ge-1}` 再叠反斜线成交叉，左下开象限留白。TikZ 用 `\clip` + `\foreach` 手绘影线（preamble 未加载 patterns 库），图下 `{\small\srcpage{16}}`。

**未加 `\caption` / `\label`**：原书此图无图注、无图号，正文也不引用它，加注即属杜撰。契约 §记号约定 要求「图：figure 环境 + `\caption` + `\label`」，此处按「图注照译」原则从无处理；若 Lead 要求全书图统一编号，需另行给一句图注（本块未擅自拟文）。

## 四、译注（2 条，均 ≤4 行、带来源）

1. 证明 1.2.6 后（`源码\chunks\ch01.tex:416` 附近）：`\delta(z-w)^N_-` 是原书写法，上标 N 与下标 − 连读，指 `(\delta(z-w)_-)^N`，即 `1/(z-w)^N` 在 `|z|>|w|` 内的展开，**不是**「先取幂再取负部」。[来源：原书 p.18 证明中的括注]
2. 命题 1.2.9 的 `$B(z)$` 后：`【原文如此】` 说明此处与 (1)(2)(3) 的 `B(w)` 不一致，按上下文应为 `B(w)`，译文照原样排。[来源：原书 p.20 命题 1.2.9 与其后三项]

密度：本块 9 页仅 2 条，低于「每 2–3 页 ≤1 条」的上限。原计划的「极点阶数一致有界」与「真空公理指标换算」两条最终未写：前者已由 1.2.4 的 N 与 1.2.5 的陈述自明，后者原书紧接着用「换言之」把 `A_{(n)}|0\rangle=0\ (n\ge0)`、`A_{(-1)}|0\rangle=A` 写全，再注即属重复。

## 五、术语

- `\term` 共 4 处（均为全书正文首现）：`field`→场（p.16）、`locality`→局部性（p.17）、`conformal dimension`→共形维数（p.16）、`commutative vertex algebra`→交换顶点代数（p.22）。
- **未**给 `vertex algebra`、`vertex operator` 加 `\term`：二者已由 `intro_a` 在原书 p.1 首现处加过（见 `work\handoff\intro_a.md` §3），本块原稿误加的一处已删。
- 新增术语 6 条（glossary.tsv 中尚无，**本块未改动 glossary.tsv**，按任务书「只许四个文件」执行，请 Lead 合并）：
  1. space of states → 状态空间（p.20）
  2. translation operator → 平移算子（p.20）
  3. vertex algebra homomorphism → 顶点代数同态（p.22）
  4. vertex algebra ideal → 顶点代数理想（p.22）
  5. restricted dual space → 限制对偶空间（p.19）
  6. operator-valued meromorphic function → 算子值亚纯函数（p.20）
- 其余一律照既表：场、局部性、共形维数、顶点代数、顶点算子、真空向量、态–场对应、交换顶点代数、顶点子代数、理想、导子、分次（的）、齐次的、次数、结合代数、李代数、Monster 群。人名不音译（Borcherds、Frenkel、Lepowsky、Meurman、Kac、Sokolov 未出现）。

## 六、与契约 / 规范的出入（须记录）

1. **契约断言清单**列有「态–场对应、Borcherds 恒等式」，但原书 §1.3 的实际公理是真空、平移、局部性三条，本章没有以 Borcherds 恒等式形式出现的公理（该形式在后面章节）。本块按原书正文译全三条公理，未补写契约里提到而原文没有的内容。
2. **glossary.tsv 未追加**（任务书限定四个文件），新词已在上文与 handoff 列全，待 Lead 合并。
3. **图无 `\caption`/`\label`**，理由见第三节。
4. **文献引用**（[B1]、[FLM]、[FHL]、[DL]、[Kac3]、[FKRW]、[Li1]）按原书方括号字面排，未用 `\cite`——全书参考文献表不在本块内，单块编译时字面排可保证输出稳定。

## 七、遗留与交接

- 本块在 §1.5 末句「…的计算取自 [Li1]。」完整收束，下一块 `ch02a` 直接从原书 p.25 的 §2 起译，无需接续半句。详见 `work\handoff\ch01.md`。
- 跨块引用均为字面排（`\S1.2.1`、`\S3.2`、`\S18.4.6`、命题 3.2.5），本块内 `\ref`/`\eqref` 只指向已存在的 `sec:1.4`、`eq:1.1.9`、`eq:1.2.1`–`eq:1.2.4`、`eq:1.2.3`，故单块编译 undefined 为 0；合书时若各块建立了 `sec:3.2` 等 label，可再改为 `\ref`。
- 本块未触碰 `preamble.tex`、`main.tex`、其他 chunk、任何既有 `\label`；未做 git 操作；未把底本 PDF/页面图复制入库。
