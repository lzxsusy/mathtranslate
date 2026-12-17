# W06 P1-C（续）对读译注自检（底本 p.33–48）

> 角色：W06译注员丙·续（roleId=role_14，groupId=group_4）；taskId=task_18；runId=04746db1-e6c4-45e7-9f2c-59aeebf1b17e；日期：2026-12-17。
> 范围：底本 p.33–48 全部 16 页。`pages/p033.png`–`p048.png` 逐页看图；`layout_runs.jsonl` 本段 139 个文字 run、`layout_slides.jsonl` 的 drawings/images；SY02-37 先行材料所引行号均已回读核对。
> 结论：**三份交付齐；结构、覆盖、LaTeX 平衡与回源核对全部通过；无阻塞。** 两项解释性疑点（p.34 残线成因、p.38 `${}^{L}G$` 是否省下标）标 medium 并写“待核”；其余 22 条 high。

## 1. 交付与计数

| 交付（相对工程根） | 内容 | 实测 |
|---|---|---|
| `工程文件/work/blocks/s33-s48.tsv` | BRIEF §3.1 的 11 列 TAB TSV，p.33–48 逐块英中对照 | 1 表头 + **39 块**，40 行，12288 bytes；SHA-256 `35254e9eb42abf0c66475f6c3c74efa66d4fea068fef1dce5351a27985aebb94` |
| `工程文件/work/annotations/s33-s48.tsv` | BRIEF §3.2 的 8 列 TAB TSV，批注 W06-N400–W06-N423 | 1 表头 + **24 条**，25 行，20042 bytes；SHA-256 `4852dd026f48f3b7331f34533a0c29834901f860ce88837b5383c303dcb4a87f` |
| `工程文件/work/qa/translator_C.md` | 本自检 | — |

只写以上三个工程内文件；未写 `layout_audit.tsv`，未改 `work/layout/`、他人 blocks/annotations/qa、底本/页图，未把 PDF/页图/位图拷入仓。生成脚本与放大裁片只在本机临时目录 `%TEMP%\w06_c_build`、`%TEMP%\w06_c_crops`。

### 1.1 页覆盖与块清单（39 块）

| 页 | 块数 | 块号·kind·color·主字号·关键内容 |
|---:|---:|---|
| 33 | 2 | 01 body/004000/32：膜由四维流形 `$M$` 边界处局部边界条件定义（four-dimensional 并回）；02 body/000000/32：二维约化为 sigma 模型普通膜，含 A-膜、B-膜与相应拓扑场论 |
| 34 | 4 | 01 body/004000/32：线算子作用于膜……（句末省略号）；02 body/931100/32：A brane (solid line)＋line operator (dashed line)→“composite” brane；03 body/011179/32：线算子对“理论”的作用比通常对态更抽象；04 diagram/000000/right/**dangling-rule**：页面最右仅两根孤立竖线（细虚线、粗实线），无膜形、连接或标签 |
| 35 | 4 | 01 body/011179/32：eigenbrane 定义，含 `$L$`、`$B$`；02 body/000000/32：In formulas；03 **display_math**/000000/32/center/**image-math**：`$LB=B\otimes V$`；04 body/000000/32：where `$V$` is a vector space |
| 36 | 2 | 01 body/931100/32：Wilson／‘t Hooft 算子的特征膜分别叫电／磁特征膜；02 body/000000/32：S-对偶交换两者 |
| 37 | 2 | 01 body/000000/32/**image-math;mixed-font**：电特征膜即零膜（各复结构下 B-膜），零膜作为 `$M_H$` 中点对应黎曼面 `$C$` 上规范群 `${}^{L}G_{\mathbb{C}}$` 的平坦丛；02 同色字型：复化源于 `$M_H$` 参数化诸对 `$(A,\phi)$`。两段原页均无末句号，照录 |
| 38 | 3 | 01 body/000000/32/**image-math;mixed-font**：基本群到 `${}^{L}G$` 的同态出现在通常几何 Langlands 对应左边；02 body/931100/32：右边是对零膜施加电-磁对偶所得（原页无末句号）；03 body/aa4500/32：Here, some more ideas are involved… |
| 39 | 3 | 01 body/000000/32：由对偶（借 SYZ torus fibration）求磁特征膜……；02 body/aa4500/32：它们是通常类型 A-膜，支撑在带平坦联络的 Lagrangian 子流形（原页无末句号）；03 body/931100/32：具体理解尚需更多工作……。 |
| 40 | 2 | 01 diagram/000000/32/center/**image-math**：两条浅蓝带（细黑轮廓、中段收窄、各含两个小钩形记号）、上下水平连线、黑点加 `$P$`、右上 `$C$`；02 **caption**/931100/**18**/left/**small-caption**：四行小字图注，`$I\times C$`、`$C$`、`$P$`，‘t Hooft，原页作 “I times C”、末作 `inserted….` |
| 41 | 2 | 01 body/000000/32：从右向左读图，从“膜”出发，指定 `$C$` 上规范丛决定全纯 `$G$`-丛 `$E$`；02 body/931100/32：向左直到越过 ‘t Hooft 算子位置才“跳跃” |
| 42 | 3 | 01 body/000000/32：跳跃称“Hecke 变换（Hecke 修正）”，第五要点；02 **item**/434cd5/**y**/32：(5) ‘t Hooft 算子↔Hecke 算子；03 body/000000/32：磁特征膜称“Hecke 特征层” |
| 43 | 2 | 01 body/000000/32：到达通常表述还差关键一步；02 **item**/d77a00/**y**/32：(6) Hitchin 模空间上余各向同性 A-膜存在，磁特征膜与右边 D-模相关联 |
| 44 | 2 | 01 body/000000/32：二维 A-模型中通常 Lagrange A-膜外可有“余各向同性”A-膜，首由 Kapustin 与 Orlov 描述，支撑高于中间维数；02 body/931100/32：Calabi-Yau 三维流形上不存在，超凯勒流形如 `$M_H$` 上存在（原拼 hyper-Kahler 无变音、无末句号） |
| 45 | 2 | 01 body/931100/32：`$M_H$` 上“典范余各向同性 A-膜”记作 `$\beta$`，`$\beta$`–`$\beta$` 弦由（非交换代数的）层描述，即 `$M_H$` 上微分算子代数（原页无末句号）；02 body/**aa4500/36**：非交换性进入的机制类似通常的 B-field（原文 B-/field 跨行，无末句号） |
| 46 | 2 | 01 body/931100/32：因膜 `$\beta$` 存在，给定任一其他 A-膜 `$\alpha$`，`$\beta$`-`$\alpha$` 弦的“sheaf”是 `$\beta$`-`$\beta$` 弦的“module”，即“D-module”；02 diagram/000000/32/center：黑色三叉曲线图，暗红标签 `$\alpha$`、`$\beta$`、`$\beta$`（无公式） |
| 47 | 1 | 01 body/0047a9/**40**/left：结论句，基本群每个表示（即电特征膜）给出一个 D-模，如几何 Langlands 对偶通常表述所断言 |
| 48 | 3 | 01 **title**/ff2700/44/center/**boxed;duplicate**：GAUGE THEORY AND GEOMETRIC LANGLANDS；02 byline/000000/32/center/**duplicate**：Edward Witten；03 byline/000000/32/center/**duplicate**：Strings 2006, Beijing（三块均与 p.1 对应块同文同样） |

合计：body 29、diagram 3（34·04、40·01、46·02）、item 2（42·02、43·02）、byline 2、display_math 1（35·03）、caption 1（40·02）、title 1（48·01）；无 reference。`italic=y` 仅 42·02、43·02；`bold=y` 无。字号：32 pt 35 块；18、36、40、44 pt 各 1 块。对齐：left 32、center 6、right 1（34·04 右缘残线）。颜色：000000×19、931100×9、aa4500×3、004000×2、011179×2、434cd5×1、d77a00×1、0047a9×1、ff2700×1。flags：空 29；`image-math;mixed-font`×3（37·01、37·02、38·01）；`image-math`×2（35·03、40·01）；`dangling-rule`、`small-caption`、`boxed;duplicate` 各 1；`duplicate`×2。

### 1.2 文字 run 与位图对账

- 本段 139 个文字 run（各页 run 数：33:9、34:9、35:6、36:6、37:17、38:8、39:10、40:4、41:9、42:9、43:10、44:11、45:12、46:10、47:5、48:4）。正文、标题、byline、图注逐 run 入块；p.46 的 R08–R10 三个图内希腊标签不出现在 46·01 的行文，而按图意写入 46·02 的 diagram 描述（`$\alpha$`、`$\beta$`、`$\beta$`）；p.37 的 21 pt 下标 H 与 32 pt M（R05–R06、R08–R09、R15–R17）、p.44 R11、p.45 R02/R08 均并回 `$M_H$`；p.45 的 β（R04、R05）与 p.46 正文 α/β 转为 `$\beta$`、`$\alpha$`。
- 本段 7 张内嵌位图全部落实：p.35 xref165→35·03 display_math `$LB=B\otimes V$`；p.37 xref175/177/179→37·01/02 的 `${}^{L}G_{\mathbb{C}}$`、`${}^{L}G$`、`$(A,\phi)$`；p.38 xref186→38·01 `${}^{L}G$`；p.40 xref196（点加 P）/xref198（C）→40·01 diagram 描述中的 `$P$`、`$C$`。均以页图与只读版面数据核对，未将位图本体入仓。
- 断行并回：p.33 `four-`/`dimensional`→four-dimensional；p.38 `electric-`/`magnetic`；p.41 ‘t / Hooft（行末空格断开）；p.43 `A-`/`brane`；p.44 `two-`/`dimensional`；p.45 `B-`/`field`；p.46 `D-`/`module`。行末连字符本身属于原词者保留，未把连字符当减号或漏字。连续空格归一如 p.37 R12 的 18 个占位空格（替换为位图公式）、p.42 R08、p.43 R07、p.46 R01/R03/R10；源文弯引号 “ ” ‘ ’、省略号 `…`、en dash `–` 与普通连字符 `-` 均照录。

### 1.3 批注清单（24 条，W06-N400–W06-N423）

类别：**排版 12**、术语 4、数学 2、物理 2、史实 2、原文 1、关联 1。排版占 **50%**（≥8、≥1/3）；七类齐备。confidence：high 22、medium 2（N401、N407）。标题最长 28 字符（≤30）；正文均为 2–3 句（1–4 句内），无空字段。逐页条数：33:1、34:1、35:1、36:1、37:2、38:2、39:1、40:2、41:1、42:2、43:1、44:2、45:3、46:2、47:1、48:1。

| ID | 锚点 | 类别 | 标题 | 置信 |
|---|---|---|---|---:|
| W06-N400 | 33·01 | 术语 | p.33 膜作为边界条件：译名与二维约化 | high |
| W06-N401 | 34·04 | 排版 | p.34 复合膜示意图疑丢失，仅剩两根竖线残片 | medium |
| W06-N402 | 35·03 | 排版 | p.35 居中公式为灰阶位图，非文字 run | high |
| W06-N403 | 36·01 | 术语 | 电特征膜与磁特征膜由两类线算子定名 | high |
| W06-N404 | 37·01 | 排版 | p.37 三处衬线位图公式嵌在 Arial 句中 | high |
| W06-N405 | 37·02 | 数学 | Hitchin 模空间参数化对与规范群复化 | high |
| W06-N406 | 38·01 | 排版 | p.38 位图跨页复用，文字层留 13 个空格 | high |
| W06-N407 | 38·01 | 原文 | p.38 位图只写 `${}^{L}G$`，未带复化下标 C | medium |
| W06-N408 | 39·01 | 史实 | SYZ 环面纤维化的文献出处与启发地位 | high |
| W06-N409 | 40·01 | 排版 | p.40 浅蓝矢量带与位图标签 C、P | high |
| W06-N410 | 40·02 | 排版 | p.40 图注仅 18 pt，写作 I times C | high |
| W06-N411 | 41·02 | 物理 | 丛在 't Hooft 算子处的跳跃即 Hecke 修正 | high |
| W06-N412 | 42·01 | 术语 | Hecke transformation 的译名处理 | high |
| W06-N413 | 42·02 | 排版 | p.42 第 (5) 点整段斜体回指提纲 | high |
| W06-N414 | 43·02 | 排版 | p.43 第 (6) 点整段斜体橙色回指提纲 | high |
| W06-N415 | 44·01 | 史实 | 余各向同性 A-膜的首创文献出处 | high |
| W06-N416 | 44·02 | 排版 | p.44 hyper-Kahler 拼写与缺末句号 | high |
| W06-N417 | 45·01 | 术语 | p.45 典范余各向同性膜的译名处理 | high |
| W06-N418 | 45·01 | 物理 | β-β 弦代数与 `$M_H$` 上的微分算子 | high |
| W06-N419 | 45·02 | 排版 | p.45 B-field 跨行断开与两段字号差 | high |
| W06-N420 | 46·01 | 数学 | β-α 弦给出模，从而得到 D-模 | high |
| W06-N421 | 46·02 | 排版 | p.46 α/β 是文字 run，α 压着右支曲线 | high |
| W06-N422 | 47·01 | 关联 | 结论把基本群表示、电特征膜与 D-模串成一线 | high |
| W06-N423 | 48·01 | 排版 | p.48 逐项重复 p.1 的封面，仅作收束 | high |

每条 `basis` 均落到页图、具体 run id、`layout_slides.jsonl` 的行与 bbox/fill/px、或仓内已回读的 SY02-37 文件行号。主要仓内依据：SY02-37 `工程文件/GLOSSARY.tsv` 第4、7、24、30、35、45、52–55、60、62–64、69–74、84、86–87、89行；`源码/zh/01-s01.tex` 第108–111行；`15-s06.tex` 第8、82行；`21-s08.tex` 第175、179行；`14-s05.tex` 第60、81、91、94行；`22-s09.tex` 第14、92行；`23-s09.tex` 第7行；`24-s09.tex` 第29行；`31-s11.tex` 第20行；`32-s11.tex` 第9–16、70–73、91–96、192–193、505–509行；`33-s11.tex` 第7、97–99行；`源码/refs.tex` 第81、82行。外部文献只写任务书/文献明确者：Kapustin–Orlov arXiv:hep-th/0109098（2001）、Strominger–Yau–Zaslow arXiv:hep-th/9606040（1996）；未编造页码或结论。

## 2. Python csv 读回自检（最终文件实测）

读法：Python 3.12 `csv.reader`（UTF-8，TAB 分隔），另查原始字节、每物理行 TAB 数、SHA-256。最终重跑结果：**ALL VALIDATIONS PASSED**。

| 检查项 | 结果 | 实测 |
|---|---|---|
| 编码/行结束 | PASS | 两文件无 UTF-8 BOM、无 CR、LF；blocks 40 物理行、annotations 25 行，与 csv 行数相等；无多余引号/跨行字段 |
| 表头/列数 | PASS | blocks 表头 `slide block kind color italic bold size_pt align flags en zh`，每行 11 列；annotations 表头 `id slide block kind title text basis confidence`，每行 8 列 |
| 页覆盖/块号 | PASS | blocks 的 slide 严格递增且恰为 33–48；每页块号从 `01` 起连续；每页块数见 §1.1，均 ≥1 |
| 批注 ID/范围/锚点 | PASS | W06-N400–W06-N423 连续、唯一，均在 400–599；与 A 卷 N001–N020、B 卷 N200–N223、版式审计 N800–N823 无交集；24 条锚点 `(slide,block)` 全部存在于 blocks，无 00 占位 |
| 字段枚举/格式 | PASS | kind/align/italic/bold/confidence 全为允许值；颜色 39 块全匹配 `[0-9a-f]{6}`；flags 各 token 均为 §3.1 所列；title 最长 28 字符；text 2–3 句 |
| 空白/控制字符 | PASS | 所有字段无 TAB、CR/LF、控制字符、首尾空白、连续双空格；en/zh/title/text/basis 无 Markdown `*`/`**` |
| 转义 | PASS | 所有字段数学外无未转义 `% & #`；en/zh 去掉 `$...$` 后无裸 `_` 或 `^` 文本模式符号 |
| `$` 与花括号 | PASS | blocks 39×2 个 en/zh 字段与 annotations 24×3 个 title/text/basis 字段：`$` 全为偶数，`{`/`}` 平衡且不中途负深度（含 `${}^{L}G_{\mathbb{C}}$`、`${}^{L}G$`、`$(A,\phi)$`、`$\mathcal{M}$`、`$K_{\mathcal{M}}^{1/2}$` 等） |
| 内容形态 | PASS | en/zh 非空；diagram 的 en/zh 以 `[` 起、`]` 止且为客观图示描述（无强造公式；p.46 仅标签 α/β）；title 仅 p.48；duplicate 仅 p.48 三块；italic=y 仅两处 item；bold 全 n |
| 回源核对 | PASS | 16 张页图逐页读过；p.1/p.48 四个 run 的文字、bbox、字体、字号、颜色、斜体、粗体、上标逐项相同；两张页图 SHA-256 实测同为 `28edac27b14b75833e57a138c940839defe1e77f2799b4cea841c3240dd48b52`；SY02-37 所引行号已回读 |

## 3. 疑点、取舍与统一处理

1. **p.34 残线（N401，medium）**：观察事实确定——砖红文字 R04–R06 说实线是膜、虚线是线算子并给出“复合”膜，而页右只有 x=721.1 的 0.6 pt 细虚线（dash [2.4 1.8]）与 x=745.1 的 2.6 pt 粗实线，同从 y=81.5 到 471.5 pt，无膜形、连线、标注。**推断**其为复合膜示意图丢失/错位后的残片、而非正常图例，成因待核，故该条 confidence=medium。转写把两根线收为 `34·04` kind=diagram、flags=dangling-rule，不当作图例，也不把它们塞入正文句。
2. **p.38 的 `${}^{L}G$` 与 p.37 的 `${}^{L}G_{\mathbb{C}}$`（N407，medium）**：p.38 xref186 与 p.37 xref177 为同一 280×200 px 位图，只写 ${}^{L}G$；p.37 明言平坦丛规范群是 ${}^{L}G_{\mathbb{C}}$、为 ${}^{L}G$ 的复化。SY02-37 既有 $\pi_1(C)\to{}^{L}G_{\mathbb{C}}$ 的写法（`源码/zh/21-s08.tex` 第175行），也有 ${}^{L}G$ 的简写（`源码/zh/31-s11.tex` 第20行），故不能断定 p.38 是笔误还是口头简写。中英转写均按位图保留 ${}^{L}G$，不擅补下标 C；列为原文疑点。
3. **p.40 “I times C”（N410）**：底本图注字面是英文词 “I times C”，不是乘号；BRIEF §4.1 明列本页归一作 `$I\times C$`、`$C$`、`$P$`，故 en/zh 采用 `$I\times C$`，同时在批注与 QA 存档字面写法，便于逐字回查。图注 18 pt 明显小于正文（32/36 pt），标 `small-caption`；四行合为一个 caption 块，不拆碎；图内 C、P 两个位图标签不入文字层，只在 diagram 描述中写出。
4. **原拼写/变音/末尾标点照录**：`hyper-Kahler`（p.44）按原拼录（标准拼作 hyper-Kähler，GLOSSARY 第35行中文“超凯勒流形”）；`zerobranes`、`eigenbrane` 连写照录；`Calabi-Yau`、`Hitchin’s`、`don’t` 等原字形保留。原页无末句号的段落（p.37 两段、p.38·02/03、p.39·01/02、p.44·02、p.45 两段）en 一律不补；zh 同样不加句末句号，以省略号收束者作“……”（原文 `….` 作“……。”）。英文原页的 `…`、`–`、`’` 等未改用 ASCII 近似。
5. **术语从 SY02-37 GLOSSARY**：brane=膜、A-/B-brane=A-/B-膜、eigenbrane=特征膜、electric/magnetic eigenbrane=电/磁特征膜、zerobrane=零膜、line operator=线算子、Wilson operator=Wilson 算子、't Hooft operator='t Hooft 算子、topological field theory=拓扑场论、sigma model=sigma 模型、A-model=A-模型、Hitchin moduli space=Hitchin 模空间、hyper-Kähler manifold=超凯勒流形、flat connection=平坦联络、fundamental group=基本群、D-module=D-模、Hecke operator=Hecke 算子、Hecke eigensheaf=Hecke 特征层、Hecke modification=Hecke 修正、coisotropic=余各向同性、canonical coisotropic A-brane=典范余各向同性 A-膜、B-field=B-场。少数处理：p.45 英文原词 “canonical coisotropic brane” 未带 A-，译文从 GLOSSARY 仍作“典范余各向同性 A-膜”（N417）；p.42 原文 “Hecke transformation” 按派单首次译“Hecke 变换（Hecke 修正）”（N412）；Lagrangian submanifold 译文从 SY02-37 `32-s11.tex` 第9–16行及 GLOSSARY 定义用“Lagrange 子流形”，英文转写保留 Lagrangian；zh 中 't Hooft 用直立撇号 `'t Hooft`，英文照录弯撇 `‘t Hooft`。
6. **无阻塞**：不等待额外输入；p.31 等他人范围未触碰，未把整项多人任务标完成。
