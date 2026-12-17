# W06 P1-B（续）对读译注自检（底本 p.17–32）

> 角色：W06译注员乙·续（roleId=role_13，groupId=group_4）；taskId=task_17；runId=72531647-3fef-4b8a-96fa-9296ca69b343
> 日期：2026-12-17。范围：底本 p.17–32，全部 16 页；`pages/p017.png`–`p032.png`（120 dpi，逐页 read_image 看图），`layout_runs.jsonl` 该段 190 个文字 run、`layout_slides.jsonl` 的 drawings/images，SY02-37 先行材料（行号均已回读核对）。
> 结论：**三份交付齐全；结构、覆盖、LaTeX 平衡与原始层对账全部通过；无阻塞。** 需统稿知悉 1 处派单线索与实测不符（p.21 加号前并非缺空格，见 §4.1），另有 p.21 ψ/Ψ 是否笔误待核（不影响转写）。

## 1. 交付与计数

| 交付（相对工程根） | 内容 | 实测 |
|---|---|---|
| `工程文件/work/blocks/s17-s32.tsv` | BRIEF §3.1 的 11 列 TSV，p.17–32 逐块英中对照 | 1 表头 + **37 块**，38 行，12068 bytes；SHA-256 `45df5e453d48bbd43bc4e2051fdb05b569d8192d50bd2031584daa142dc02d69` |
| `工程文件/work/annotations/s17-s32.tsv` | BRIEF §3.2 的 8 列 TSV，批注 W06-N200–W06-N223 | 1 表头 + **24 条**，25 行，24410 bytes；SHA-256 `dcec9d5b82702c460e0fb266988de919727cfab54d8d060c0d4715f78abeee69` |
| `工程文件/work/qa/translator_B.md` | 本自检 | — |

只写以上三个工程内文件；未写 `layout_audit.tsv`，未改 `work/layout/`、`work/annotations/layout_audit.tsv`、甲卷、底本/页图或任何仓内其它文件，未把 PDF/页图/位图拷入仓。生成脚本与切片只在本机临时目录。

### 1.1 页覆盖与块清单（37 块）

| 页 | 块数 | 块号·kind·color·主字号·要点 |
|---:|---:|---|
| 17 | 2 | 01 body/ab1600/36，含 `$Q^2=0$`、`$Q$-上同调`、全称 topological quantum field theory；02 body/011179/36，含 `$T$`、`$Q$`、两个 en dash |
| 18 | 2 | 01 body/000000/32，`$SU(4)_R$`（有下标 R）、`$N=4$`、super-Yang-Mills、Donaldson/Vafa–EW 1994；02 body/000000/32，Marcus 1995、第三种扭化 |
| 19 | 3 | 01 body/004000/32，局部 `\emph{two}`/`\emph{两个}`，`$Q_1,Q_2$`；02 display_math/ab1600/32/center，`$Q=uQ_1+vQ_2$`；03 body/004000/32，`$u,v$` not both zero |
| 20 | 4 | 01 body/004000/32（“So working relative to the cohomology of”）；02 display_math/ab1600/32/center，`$Q=uQ_1+vQ_2$`；03 body/004000/32（续句，`$\mathbb{CP}^1$`、齐次坐标 `$u,v$`）；04 body/004000/32，非平凡 Montonen-Olive 对偶 |
| 21 | 2 | 01 body/931100/32，`$t=v/u$`、`$\tau=\theta/2\pi+4\pi i/e^2$`、`$\psi$`；02 body/931100/32/**mixed-font**，`$\psi$`、`$\Psi\to(a\Psi+b)/(c\Psi+d)$`、`$\Psi=0$`、`$\Psi=\infty$` |
| 22 | 2 | 01 item/**mixed**/32/**italic=y**，整段含黑色编号回指提纲 (2)；02 body/931100/32，BJSV/HMS 1995、`$M_4$`、`$\Sigma$`、`$\sigma$-model`、two dimensional 原无连字符 |
| 23 | 2 | 01 body/931100/**36**，`$\sigma$-model`、stable Higgs bundles、`$M_H$`；02 body/931100/**36**，余切丛、hyper-Kahler（原拼无变音）、sigma model、`$(4,4)$` |
| 24 | 2 | 01 body/aa4500/32，A- or B-model、sigma model、跨行并回的 hyper-Kahler；02 body/004000/32，跨行并回的 S-duality、a mirror symmetry |
| 25 | 2 | 01 item/**mixed**/32/**italic=y**，整段含黑色编号回指提纲 (3)；02 body/3f7600/32，直立新论述，Donaldson、local operators、descendants、句末省略号 `…` |
| 26 | 3 | 01 body/931100/32（“The important operators … ‘line operators’”无句号）；02 diagram/000000/32/center，黑色矢量手绘回环 + 深红 `S` 标签；03 body/ab1600/32（“associated with an open or closed loop $S$ in spacetime.”） |
| 27 | 2 | 01 body/004000/32，Wilson loop、path integral、trace of holonomy around `$S$`、表示 `$R$`、规范群 `$G$`；02 body/ab1600/32，Wilson 圈由 `$R$` 标记 |
| 28 | 2 | 01 body/004000/32，‘t Hooft operator、“disorder operator.”、quantized、recipe；原文末无句号；02 diagram/000000/32/center，无标签手绘黑线曲线 |
| 29 | 3 | 01 body/931100/32，Dirac 单极子奇异性；02 display_math/**image-math**/000000/32/center，位图公式 `$F=\star d\left(\frac{1}{|\vec{x}|}\right)$`；03 body/931100/32，基本 Dirac 单极子 for `$U(1)$`… |
| 30 | 2 | 01 body/931100/36，supersymmetrize、Goddard,Nuyts（原文漏空格）、`${}^{L}R$`、`${}^{L}G$`；02 body/004000/36（同一行 R13 起转绿），“So ‘t Hooft operators…” |
| 31 | 2 | 01 body/004000/36（主字号 36，首 run R01 实为 32），Electric-magnetic、`${}^{L}G$`、`$G$`；02 body/931100/36，Wilson operator of `${}^{L}G$` → ‘t Hooft operator of `$G$`，标签 `${}^{L}R$` |
| 32 | 2 | 01 item/3ca541/32/**italic=y**，整段含编号回指提纲 (4)，`${}^{L}G$`；02 body/3ca541/32，直立新论述，仅 branes 局部斜体 → `\emph{branes}`/`\emph{膜}`，有效 two-dimensional sigma model |

合计：body 29、display_math 3（p19·02、p20·02、p29·02）、item 3（p22·01、p25·01、p32·01）、diagram 2（p26·02、p28·02）。无 title/byline/reference/caption（本段原文无标题行、书目或图注；两张手绘图只有标签 S 收在 diagram 描述里）。italic=y 仅 p22·01、p25·01、p32·01；bold=y 无。flags 非空仅 2 处：p21·02 `mixed-font`（ArialMT + Cmsy10 的 ∞）、p29·02 `image-math`。color：35 块为 6 位小写 hex，2 块为 `mixed`（见 §4.4）。size_pt 仅 36（8 块）与 32（29 块）。

### 1.2 批注计数与清单（24 条）

类别：**排版 13**、物理 3、数学 3、术语 3、原文 1、关联 1。排版占 **54.2%**（≥7、≥1/3）。confidence 全 high（N207 的观察事实确定；其中“是否笔误”仅作待核问句，见 §4.2）。每条 text 2–4 句，title 最长 29 字符（≤30），无空字段。逐页条数：17:1、18:2、19:1、20:2、21:3、22:2、23:2、24:1、25:1、26:1、27:1、28:2、29:1、30:2、31:0、32:2。

| ID | 页·块 | 类别 | 标题 | confidence |
|---|---|---|---|---:|
| W06-N200 | 17·02 | 物理 | Q 上同调、平凡应力张量与拓扑场论 | high |
| W06-N201 | 18·01 | 原文 | p.16 疑漏的 R 下标在本页出现 | high |
| W06-N202 | 18·02 | 物理 | 三种扭化与第三种 GL 扭化 | high |
| W06-N203 | 19·02 | 排版 | p.19 居中红字公式由 Arial 文字 run 拼成 | high |
| W06-N204 | 20·02 | 排版 | p.20 句中红字公式用 Arial run 居中拼排 | high |
| W06-N205 | 20·03 | 数学 | CP¹ 参数族与 $t=v/u$ 的等价 | high |
| W06-N206 | 21·01 | 排版 | p.21 行内公式以 Arial 字符拼排、加号紧贴右项 | high |
| W06-N207 | 21·02 | 排版 | p.21 ψ/Ψ 混写与 ∞ 被错抽成 1 | high |
| W06-N208 | 21·02 | 数学 | 典范参数 $\Psi$ 的合成、特殊值与分式作用 | high |
| W06-N209 | 22·01 | 排版 | p.22 整段斜体回指提纲第 (2) 点 | high |
| W06-N210 | 22·02 | 关联 | p.22 的 BJSV 与 HMS 两条 1995 年文献 | high |
| W06-N211 | 23·01 | 排版 | p.23 正文 36 pt，较邻页 32 pt 突增 | high |
| W06-N212 | 23·02 | 数学 | Hitchin 模空间、超凯勒几何与镜像对称 | high |
| W06-N213 | 24·01 | 排版 | p.23–24 的 hyper-Kahler 缺变音符号 | high |
| W06-N214 | 25·01 | 排版 | p.25 整段斜体回指提纲第 (3) 点 | high |
| W06-N215 | 26·02 | 排版 | p.26 手绘回环是矢量线，标签 S 是文字 run | high |
| W06-N216 | 27·01 | 术语 | Wilson 圈：和乐的迹与表示标签 | high |
| W06-N217 | 28·01 | 术语 | 无序算子：'t Hooft 算子靠奇异性处方定义 | high |
| W06-N218 | 28·02 | 排版 | p.28 手绘曲线是无标签矢量图，正文无句号 | high |
| W06-N219 | 29·02 | 排版 | p.29 磁单极公式为黑色衬线位图 | high |
| W06-N220 | 30·01 | 排版 | p.30 三处左上标 L 的布尔失真与句中转色 | high |
| W06-N221 | 30·01 | 物理 | GNO 观察：嵌入由对偶群表示分类 | high |
| W06-N222 | 32·01 | 排版 | p.32 斜体回指 (4) 与局部斜体 branes | high |
| W06-N223 | 32·01 | 术语 | 电特征膜与基本群表示定名 | high |

每条 `basis` 均落到具体页图、run_id、`layout_slides.jsonl` 字段或仓内文件+已回读核实的行号。主要仓内依据：SY02-37 `工程文件/GLOSSARY.tsv` 第6–7、11、14、18、20、23、24、30、31、35、46–48、63、64、66–70、76、84、89、91行；SY02-37 `注疏/译注汇编.md` 第47、55、57、65、67、77、165、171、500、515–519、724、748、751、787行；SY02-37 `思路导读/思路导读.tex` 第209–210、221–224行；SY02-37 `源码/refs.tex` 第20–21、47、55行；A 卷 `W06-N020`；版式审计 `W06-N817`；`BRIEF.md` 第45、51、123、129行。p.31 的转写完整，但受 24 条上限未单列批注，其排版观察见 §4.5。

## 2. Python csv 读回自检（最终文件实测）

读法：`csv.reader(text.splitlines(), delimiter="\t")`（UTF-8）；另查原始字节、每物理行 TAB 数、SHA-256。

| 检查项 | 结果 | 实测 |
|---|---|---|
| 编码/行结束 | PASS | 两文件无 UTF-8 BOM、无 CR；LF；blocks 38 行、annotations 25 行，无 csv 引号包裹或跨行字段 |
| 表头 | PASS | blocks：`slide block kind color italic bold size_pt align flags en zh`；annotations：`id slide block kind title text basis confidence`（均 TAB 分隔） |
| 列数 | PASS | blocks 每行 **11** 字段（含表头 38 行）；annotations 每行 **8** 字段（含表头 25 行）；无空字段/错位/控制字符 |
| slide 覆盖 | PASS | blocks 的 slide 递增且集合恰为 17..32；每页 ≥1 块；分布 `{17:2,18:2,19:3,20:4,21:2,22:2,23:2,24:2,25:2,26:3,27:2,28:2,29:3,30:2,31:2,32:2}`，和 37 |
| block 连续 | PASS | 每页块号 `01`…`NN` 连续；全表无重复锚点 (slide,block) |
| 枚举/数值 | PASS | kind ∈ {body,display_math,item,diagram}；italic/bold ∈ {y,n}；align ∈ {left,center}；size_pt ∈ {36,32} 为正整数；flags 仅小写标签或空；color 35 个 `^[0-9a-f]{6}$` + 2 个 `mixed` |
| 批注 ID | PASS | W06-N200…W06-N223 连续 **24** 个，不重、不跳号，全在任务段 200–399 |
| 批注页/块锚 | PASS | slide 均 17..32；block 均为两位数字且均存在于 blocks 对应页（无 `00`）；kind ∈ 7 允许类；confidence 合法；title/text/basis 非空 |
| title/text 长度 | PASS | title 原始字符长 12–29（≤30）；text 按中文句号计 2–4 句；text 224–500 字符，无空话 |
| 实际换行/TAB | PASS | 所有字段内部无 LF/CR/TAB；tsv 物理行数 = 表头 + 数据行数 |
| 美元符/花括号 | PASS | 逐字段扫描 blocks 的 en/zh（74 字段）与批注 title/text/basis（72 字段）共 **146 字段**：跳过 `\` 转义后扫描，`$` 均偶数、花括号深度始终 ≥0 且收尾为 0，无未闭合数学 |
| 其他 LaTeX/文本卫生 | PASS | en/zh 数学外无未转义的字面 `%`、`&`、`#`；无 Markdown `*`/`**`；行内数学只用 `$...$`；强调只用 `\emph{}`；en/zh 非空 |
| 与 layout 原始层对账 | PASS | p.17–32 的 **190/190** 个 run 按阅读顺序全部归入块（p.29 位图块无文字 run；p.26 diagram 收标签 run W06-S26-R04）；其余 **34/34** 个文字块把 en 的 LaTeX 还原为原字符、忽略空白后与所辖 run 文本逐字符一致，0 处不符（p.21 R12 的 Cmsy10“1”按页图还原为 ∞）；单色块 color 等于其 run 色、多色块为 mixed；italic/bold 与“整块所有 run 均斜体/粗体”一致；主字号均为该块 run 字号的众数 |

## 3. 译名、归一化与转写约定（供统稿核对）

- **依 SY02-37 GLOSSARY 的定名**：topological field theory→拓扑场论（第24行）；supercharge→超荷（17）；scalar supercharge→标量超荷（18）；twisting→扭化（22）；GL twist→GL 扭化（23）；R-symmetry→R-对称（21）；Higgs bundle→Higgs 丛（31）；Hitchin moduli space→Hitchin 模空间（30）；hyper-Kähler manifold→超凯勒流形（35）；sigma model→**sigma 模型**（45，词表中文即拉丁字 sigma）；A-model/B-model→A-模型/B-模型（46–47）；mirror symmetry→镜像对称（48）；brane→膜（55）；eigenbrane/electric/magnetic→特征膜/电特征膜/磁特征膜（69–71）；Wilson operator→Wilson 算子（63）；'t Hooft operator→'t Hooft 算子（64）；loop operator→圈算子（66）；disorder operator→无序算子（68）；flat connection→平坦联络（89）；fundamental group→基本群（91）；geometric Langlands→几何 Langlands（84）；electric--magnetic duality→电-磁对偶（2）；Montonen--Olive duality→Montonen–Olive 对偶（3）；S-duality→S-对偶（4）；GNO dual group→GNO 双群（6）；Langlands dual group→Langlands 对偶群（7）；complexified coupling→复耦合（11，批注用）。
- **sigma 写法分层**：原文拼写 `sigma model` 译“sigma 模型”（p22·01、p23·02、p24·01）；原文用希腊字母的 `σ-model`，en 写 `$\sigma$-model`，zh 写 `$\sigma$ 模型`（p22·02、p23·01）。SY02-37 词表第45行中文栏为“sigma 模型”，与 BRIEF §4.2 示例的 `$\sigma$ 模型` 只在原文字形层区分；A 卷 QA §3 已有同样说明。
- **超对称杨–米尔斯**：p18 原文 `N=4 super-Yang-Mills`，en 照录；zh 用词表/BRIEF 的“$N=4$ 超对称杨–米尔斯理论”（GLOSSARY 第16行；中文连接号用 en dash）。p18 `super-Yang-Mills` 与 p13/16 `super Yang-Mills` 的原稿差异不改。
- **保留原拼写/大小写/标点**：`hyper-Kahler` 无 ä（p23、p24，另见 N213）；`Montonen-Olive`、`four-dimensional`、`non-trivial`、`A- or B-model` 等 en 中 ASCII 连字符照原文；中文 Montonen–Olive 用 en dash（从甲卷）。`two dimensional`（p22·02）原无连字符，未代补；p24/p25/p32 的 `hyper-`/`S-`/`four-`/`two-` 是行末断词，并回为 `hyper-Kahler`/`S-duality`/`four-dimensional`/`two-dimensional`。引号照录弯引号 `“ ” ‘ ’`（如 `‘t Hooft`、`“twist”`、`“disorder operator.”`、`‘descendants,’`）；en dash `–` 见 p17、p32·02；省略号 p25/p29 为单字符 `…`、p19 无省略号。多余空格（p18/p22/p23/p30 的双空格、p25 的 leading spaces 等）归一为单空格。
- **数学记号**：p17 `$Q^2=0$`、`$Q$`、`$T$`（普通 Arial，不用 `\mathcal`）；p18 `$SU(4)_R$`、`$N=4$`（**有**下标 R，见 §4）；p19/p20 `$Q_1,Q_2$`、`$Q=uQ_1+vQ_2$`、`$u,v$`；p20 `$\mathbb{CP}^1$`；p21 `$t=v/u$`、`$\tau=\theta/2\pi+4\pi i/e^2$`（按 BRIEF §4.1）、正文小写 `$\psi$`、变换式与端点大写 `$\Psi\to(a\Psi+b)/(c\Psi+d)$`、`$\Psi=0$`、`$\Psi=\infty$`；p22 `$M_4$`、`$\Sigma$`、`$C$`、`$\sigma$-model`；p23 `$M_H$`、`$(4,4)$`、`$\sigma$-model`、`$C$`；p27 `$S$`、`$R$`、`$G$`；p29 `$S$`、`$U(1)$`；p30/31 `${}^{L}R$`、`${}^{L}G$`（左上标 L，G/R 正体）、`$U(1)$`、`$G$`、`$R$`；p32 `${}^{L}G$`。左上标在 en 与 zh 均用 `${}^{L}…$`。
- **逐字保留（不润色）**：p20 `non-`+`trivial` 并回 `non-trivial`；p21 `+4π i/e²` 的原始视觉间距按 §4.1 处理并归一；p18 `e.g. Marcus 1995` 的 `e.g.`、p21 `There actually is one further trick`/`the really important one`、p22 `roughly speaking`、p23 `which I will call`、p28 `To be more exact` 等语气全译出；p19/p20 在公式前的句段原文无句读/句号，译文同样不补（p19·01 以“复线性组合”接公式；p20·01 只译“所以，相对于”，与公式及 p20·03“的上同调来工作……”按阅读顺序连读）。p26·01、p28·01 原文末无句号，en/zh 均不补；p26·03 zh 以“它们”回指上一块的“线算子”使跨图语句独立可读。p29·03 保留 `…`，zh 用“……”。
- **斜体/强调落点**：整块斜体三处（p22·01、p25·01、p32·01）italic=y，不在 en/zh 重复包 `\emph`；p22·01、p25·01 编号同样斜体（R01 为 Arial-ItalicMT），但颜色为黑，故 color=mixed。局部斜体两处：p19·01 `two`→en `\emph{two}`、zh `\emph{两个}`；p32·02 `branes`→en `\emph{branes}`、zh `\emph{膜}`。p32·02 en 其余直立、zh 仅“膜”强调。bold 无。
- **图与位图**：p26·02、p28·02 用 `diagram`，en 为方括号客观英文描述、zh 为对应中文描述，p26 图上标签 `$S$` 写入描述，p28 无标签照实写；不为图补公式或题注。p26·02 color=000000 取黑线主墨色（标签 S 为深红 931100 文字 run，已在描述/批注注明）；p28·02 color=000000。p29·02 `display_math` + `image-math`，color=000000（位图黑字）、size_pt=32、align=center；**图块/位图块无字体属性**，size_pt=32 是按所在页正文层级填的名义字号，align=center 按页图位置，建议构建器对 diagram/image-math 不据 size_pt 排版或按原图比例。公式 `$F=\star d\left(\frac{1}{|\vec{x}|}\right)$` 依页图，星为 `\star`，x 上为向右箭头 `\vec{x}`（非竖线内普通 x，非字母 r）。
- **中文标点**：全角标点；条目编号 zh 用全角（2）（3）（4），en 半角 `(2)`…；中英/数学与汉字间留半角空格；`'t Hooft` 中文用直撇号（甲卷及词表写法），en 保留原弯撇 `‘t`；`S-对偶`、`Wilson 圈/算子`、`'t Hooft 算子`、`Higgs 丛`、`Langlands 对偶群`等按词表。p30 zh 将原文 `Goddard,Nuyts` 的漏空格按中文顿号规范作“Goddard、Nuyts 与 Olive”，en 不动。p21 `+4π` 等原样空格不进译文公式。

## 4. 疑点、待核与需 lead/审校知悉的编码

1. **p.21 加号前空格：派单/BRIEF §2 的线索与底本实测不符（重要，不改稿）**。BRIEF 第50行称 p.21“行内公式用 Arial 拼写且 `+4π i/e²` 前缺空格”。回读 `layout_runs.jsonl` 的 `W06-S21-R03`，其 text 为 `coupling parameter τ = θ/2π +4π i/e`，π 与 + 之间确有 U+0020；另用只读 `mutool draw -F stext source.pdf 21` 复核字符原点/字宽：π 右界 x=530.08 pt，空格字 x=530.20–539.10 pt（advance 8.90 pt），+ 起于 539.19 pt，随后 4 紧接（+ 后无空格），i 前亦有正常空格。故**不是“+”前缺空格**，而是整条用 Arial 正文字符、二元加号紧贴右操作数“+4π”，没有 TeX 在运算符两侧的运算间距。批注 W06-N206 按实测记录，并在 text 中注明与 BRIEF 线索的出入；en 归一为 BRIEF §4.1 的 `$\tau=\theta/2\pi+4\pi i/e^2$` 不受影响。请审校勿据旧线索判 p.21 漏转空格。
2. **p.21 ψ/Ψ 大小写混用（W06-N207，观察 high；是否笔误待核）**。逐字符核对 run：R06“make a parameter ψ”与 R08“acts on ψ by”为 U+03C8 小写 `ψ`（ArialMT 32 pt）；R09“Ψ → (a Ψ+b)/(c Ψ+d)”三处、R11“Ψ=0 to Ψ=”两处为 U+03A8 大写 `Ψ`。en/zh 按原文分别写 `$\psi$`（两处散文）与 `$\Psi$`（变换式与端点），未统一；是作者大小写笔误还是排版习惯，仓内无明文，待核，不影响翻译取义。
3. **p.21 ∞ 的抽取陷阱（W06-N207）**。`W06-S21-R12` text 为 `1`，但 font=`Cmsy10`、32 pt、bbox [555.2,429.5,587.2,463.1]，页图上明确是 ∞；已写 `$\Psi=\infty$`，并校验原始层对账时仅此一字按页图回改。PDF 文本层若被下游重新抽取，须用 blocks 而非重抽。
4. **`mixed` 两块与图块颜色（下游请按 BRIEF 允许值处理）**：p22·01、p25·01 是“黑色编号 + 彩色正文”的整段斜体回指，与甲卷 p13·03/p14·01 同型；整段不可腰斩，故 color=`mixed`、italic=y，不把编号单独成块。其余 35 块 color 为小写 6 位 hex。p26·02 diagram 的 color=000000 是黑线墨色，标签 `S` 的 931100 只在描述/批注/QA 注明；p29·02 位图黑字记 000000（非周围正文 931100）。若成品构建器要求每块单 hex，请对 `mixed` 两块保留逐 run 设色回退，并允许 diagram/image-math 的 color 与其邻近文字不同。
5. **未单列批注的排版观察**：① p31 首句 `W06-S31-R01` “Electric-magnetic duality maps ” 是 **32 pt**，同句 `R03–R05`（G to G / while also mapping Wilson operators to ‘t Hooft operators.）却是 **36 pt**，同一行内混用两档字号；L 上标 R02 为 24 pt、superscript=True。第二段 R06–R15 全 36 pt、色 931100，第一段全 004000。本表 p31·01 主字号记 36、color004000，转写不受影响；因批注上限 24 条未单列，建议审校若允许扩到 25 条可入 W06-N224。② p30 `W06-S30-R04` 文本 `Goddard,Nuyts, and Olive (or` 在 Goddard 与 Nuyts 之间缺逗号后空格，而 Nuyts 后有空格；en 原样保留 `Goddard,Nuyts`，zh 按顿号规范，已在 W06-N221 与本节 §4.5 记录。③ p19 `W06-S19-R16` 是 32 pt 普通续句（bbox y 416.2–452.0，与正文同高）却标 superscript=True（假阳性）；p30 的 R11 L 是假阴性（见 W06-N220）；p23 R04/R07/R13 的 H 下标、p18 R03 的 R 下标、p19 R06/R08 的 1/2、p20 R03/R05 的 1/2 均 superscript=False 但靠下沉基线成下标；p20 R08 的 CP¹ 指数 1、p21 R04 的 e²、p22 R11 的 M₄ 4 等分别有 True/False 混用。均已在对应批注说明并据页图转写。④ p31 正文没有像 p22/p25/p32 那样的斜体回指，p23/p24 全直立，本段整段斜体只有 p22·01、p25·01、p32·01 三处；BRIEF 提示“p.22–24 整段斜体”按 run 实测仅在 p22 首段（p23/p24 是直立 36/32 pt），请勿据概述把 p23/p24 记 italic=y。⑤ p18 全页 ArialMT 黑、p19 绿红双色、p17 红/蓝两段、p24 赭/绿、p26 暗红/ab1600/黑线、p27 绿/红、p30 红转绿、p31 绿/暗红；均两段/两句语气分色，本表按色拆块或保留 mixed，未把语义配色抹平。
6. **无其它未解决项**：p18 的 `SU(4)_R` 与 p16 的 `SU(4)` 差异见 W06-N201（甲卷 W06-N020 已记 p16 疑漏，待核性质不变）；p23/p24 `hyper-Kahler` 缺 ä 见 W06-N213（en 照录，zh 作超凯勒）；p22 的 BJSV/HMS 与 p23/p24、p30 的物理背景均有 SY02-37 行号依据；p18 Marcus、Vafa–Witten 的年代与文献见 W06-N202（refs.tex 第47、55行）。译文/术语未发现须用户裁决之冲突，无阻塞。
