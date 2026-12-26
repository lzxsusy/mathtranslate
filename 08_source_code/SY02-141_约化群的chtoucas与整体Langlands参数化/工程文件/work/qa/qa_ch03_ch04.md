# SY02-141 ch03–ch04 独立语义 QA

统计：**S=0；G=0；A=8**（其中 A-03、A-04 为存疑项，其余为可选润色）。

位置记法：`源码/chunks/chXX.tex:L…` 是译文 chunk 行号；`chXX.src.tex:L…` 是源 chunk 行号（括注 `source_fr.tex` 的底本行号）；页码是底本 PDF 页（`\ysrc` 页锚）。

## A 级：可选润色（含存疑）

### A-01 ch03 L87：rem 开头把「取任意分拆这一作法」写成「分拆使得」
- 位置：`源码/chunks/ch03.tex:87` / `ch03.src.tex:122`（底本 717） / p13
- 源文：`Le fait d'avoir pris une partition $(J_{1},...,J_{k})$ arbitraire permet de montrer la compatibilité entre l'isomorphisme de coalescence …`
- 译文：`取任意分拆 $(J_{1},...,J_{k})$，使得可以证明合并同构 … 与部分 Frobenius 态射的相容性，即：…`
- 问题：法文主语是「取了任意分拆这一事实」；译文「取任意分拆……使得……」的主语读成了「分拆」，句子语法也不完整。语义仍可推知。
- 建议：改为「取任意分拆 $(J_{1},...,J_{k})$ 这一做法，可用来证明……」。

### A-02 ch03 L113：公式里连接词 `et` 未汉化
- 位置：`源码/chunks/ch03.tex:113` / `ch03.src.tex:150`（底本 745） / p13
- 源文：`\zeta_{J}^{I}=(\Id_{I},\zeta_{J}): I\cup J\to I\cup \{0\} \text{ \   et   \ } \zeta_{\emptyset}^{I}=…`
- 译文：同形，仍作 `\text{ \   et   \ }`
- 问题：数学不影响；但这是正文连接词，且 ch04 的同类 `\text{de…à…}` 已改为中文，体例不一。
- 建议：改为 `\text{ \ 与 \ }`（或等价的 `\quad\text{与}\quad`）。

### A-03 ch03 L190：`strate fermée` 译作「闭层」（存疑）
- 位置：`源码/chunks/ch03.tex:190` / `ch03.src.tex:235`（底本 830） / p15
- 源文：`… (et implique donc que la strate fermée correspondante est lisse).`
- 译文：`…（从而蕴含相应的闭层是光滑的）。`
- 问题：`strate` 是（闭）分层／闭轨道，不是层论意义的层；本书 `faisceau` 一律译「层」，此处「闭层」有歧义。是否算固定译法存疑（glossary 未收 `strate`）。
- 建议：作「相应的闭分层（闭轨道）是光滑的」。若团队已约定 `strate`→「闭层」且不改，也可保留。

### A-04 ch03 L210：`étale` 与 ch04 的「平展」不一致（存疑）
- 位置：`源码/chunks/ch03.tex:210` / `ch03.src.tex:260`（底本 855） / p16
- 源文：`(qui est une correspondance finie étale)`
- 译文：`（它是一个有限 étale 对应）`；ch04 `源码/chunks/ch04.tex:156` 则作「平展对应」。
- 问题：ch03 handoff 明言保留 `étale`，故不算违冻结；但全书同词两译。
- 建议：统一为「有限平展对应」（若坚持 ch03 handoff，则至少记入全书术语一致性清单）。

### A-05 ch03 L46：「不经过模 Ξ 的商分解」略拗口
- 位置：`源码/chunks/ch03.tex:46` / `ch03.src.tex:73`（底本 668） / p12
- 源文：`Le morphisme … ne se factorise pas par le quotient par $\Xi$ …, mais c'est le cas de sa composée avec le morphisme d'oubli …`
- 译文：`态射 … 不经过模 $\Xi$ 的商分解…，但它与遗忘态射 … 的复合却经过该商分解。`
- 问题：「经过……商分解」容易读成「分解」本身，且与后句重复；数学方向（不 factoriser／factoriser）是对的。
- 建议：「不通过模 $\Xi$ 的商因子化……，但其与遗忘态射的复合却可以」。

### A-06 ch04 L23：「划分」与 ch03 的「分拆」混用
- 位置：`源码/chunks/ch04.tex:23` / `ch04.src.tex:31`（底本 882） / p16
- 源文：`on peut changer la partition $(\{1\},\{2\}, I)$ en $(\{1\},I,\{2\})$`
- 译文：`我们可以把划分 $(\{1\},\{2\}, I)$ 换成 $(\{1\},I,\{2\})$`
- 问题：partition 在 ch03 全部作「分拆」，ch02/ch04 作「划分」；glossary 未冻结此词，但宜统一。
- 建议：统一用 ch03 handoff 已定的「分拆」。

### A-07 ch04 L153：「光滑性开轨迹」措辞不顺
- 位置：`源码/chunks/ch04.tex:153` / `ch04.src.tex:168`（底本 1019） / p19
- 源文：`Donc les ouverts de lissité … sont les images inverses de … où … désigne l'ouvert de lissité de …`
- 译文：`因此光滑性开轨迹 … 是 … 的逆像，其中 … 表示 … 的光滑性开子概形。`
- 问题：「光滑性开轨迹」不是常见说法，且同句「光滑性开子概形」也拗口；意思（smooth locus）仍清楚。
- 建议：统一作「光滑轨迹（光滑开集）」「…的光滑轨迹」。

### A-08 ch03 L27：「与关于 ζ 的复合相容」双「关于」累赘
- 位置：`源码/chunks/ch03.tex:27` / `ch03.src.tex:37`（底本 632） / p11
- 源文：`qui est fonctoriel en $W$ et compatible avec la composition pour $\zeta$.`
- 译文：`它关于 $W$ 函子式，并与关于 $\zeta$ 的复合相容。`
- 问题：可读但不顺；意思是「对 ζ 的复合相容」。
- 建议：改为「它关于 $W$ 具有函子性，并与 $\zeta$ 的复合相容」。

## 已核通过项

- **对读范围**：逐段全文对读，非抽样。ch03 译文 215 行 ↔ `ch03.src.tex` 267 行（底本 603–857）；ch04 译文 204 行 ↔ `ch04.src.tex` 272 行（底本 858–1118）。去掉页锚注释后源 chunk 与 `source_fr.tex` 对应区间逐行相同。
- **结构/编号/引用**：ch03 `\label` 14/14、`\cite` 3/3、环境 begin/end 各 21/21、全部 ref 类宏 37/37；ch04 `\label` 9/9、`\cite` 5/5、环境 begin/end 各 21/21、全部 ref 类宏 21/21，参数逐字一致；ref 顺序的少量不同只来自中文语序，逐处核对了指认对象（含 `\thmref`、`\remref`、`\propref`、`\corref`、`\defiref`）。页锚 ch03 6 个（11–16）、ch04 5 个（17–21）与源页码相符。
- **公式/符号**：抽取全部行内与行间数学段 ch03 206=206、ch04 178=178；空白与 `\left`/`\right` 归一后，两边数学 token 多重集完全相同（上下标、下标集合、`\ta`、`\restr`、`\sm`、`\wh` 等均未变）。只有 `\text{}` 内粘合词按散文改译（ch04「由…延拓到…」）；ch03 的 `et` 残留见 A-02。xymatrix/CD 图逐格同源。
- **正文数字引用**：命题 6.3、引理 3.9、定理 2.1、命题 6.1、第 7 节等 numerals 与源一致；`\eqref` 的 label 指向逐处相符。
- **数学内容/量词**：`satake-geom-thm` a)–d)、`defi-HNIW-can`、合并同构定义及 `rem-coalescence-frob-compat`、造腿/灭腿两条复合链、`S_{V,v}` 四段定义、`prop-coal-frob-cas-part-intro`、A)/B) 两条（上同调对应方向、支撑 $\mc Y_2/\mc Y_1$、上下行与 $q^{-d/2}$）、`Eichler-Shimura-intro` 的求和式与次数 $\dim(V)$、`lem-Dr-intro` 及 `rem-lem-Dr` 均已逐段核；全称/存在量词、「充分大」「不可约」「minuscule」「$\deg(v)=1$」等假设未丢，直像/逆像、左/右、上下行等方向一致。未发现增补原文没有的数学断言（ch04「常值层 $E$ 的上同调平移」的「上同调」只是把 `décalé` 的平移类型说清，义仍正确）。
- **术语冻结**：`修正`、`相对位置`、`合并同构`、`造腿态射/灭腿态射`、`部分 Frobenius 态射`、`上同调对应`、`反常层/相交层/可构造层`、`紧合基变换`、`支配权`、`特殊化同态/特殊化映射`、`主丛`、`叠/子叠`、`粗商`等均按冻结；`minuscule` 照 handoff 保留原文。ch04 的「level 结构」在 ch01 已首现「level（级）」，可接受。
- **源文自身的小疵不算译文错**：`T(h_{\Lambda^{i}V,,v})` 的双逗号照录；p18 `s'étend un isomorphisme` 脱 `en`，译文按义作「延拓为…同构」；`% ===== PDF PAGE n =====` 已按题意视为页锚，均未计入问题。
