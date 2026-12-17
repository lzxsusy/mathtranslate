# W06 P1-A 对读译注自检（底本 p.1–16）

> 角色：W06对读译注员甲（roleId=role_8）；taskId=task_12；runId=ec2ea886-2daf-47e3-a6fa-dcfaa0790bb2
> 日期：2026-12-17。范围：底本 p.1–16，全部 16 页；页图 `p001.png`–`p016.png`（120 dpi），`layout_runs.jsonl` 该段 182 个文字 run，`layout_slides.jsonl` 的 drawings，SY02-37 仓内先行材料。
> 结论：**三份交付齐全；结构、覆盖、LaTeX 平衡自检全部通过；无阻塞。** 待核 1 条（p.16 疑漏下标 R，confidence=medium），派单与底本的一处出入见 §4 第1项。

## 1. 交付与计数

| 交付（相对工程根） | 内容 | 实测 |
|---|---|---|
| `工程文件/work/blocks/s01-s16.tsv` | BRIEF §3.1 的 11 列 TSV，p.1–16 逐块英中对照 | 1 表头 + **34 块**，35 行，11087 bytes；SHA-256 `e55b3f437093fe47ef36633ccda03daba1999837b148a4b6460e5f845819a1da` |
| `工程文件/work/annotations/s01-s16.tsv` | BRIEF §3.2 的 8 列 TSV，批注 W06-N001–W06-N020 | 1 表头 + **20 条**，21 行，13241 bytes；SHA-256 `31649a92374380100f6be20c94517170d9181f85a450ce53561c4b3fbcc3c161` |
| `工程文件/work/qa/translator_A.md` | 本自检 | — |

只写了以上三个工程内文件（新建 `work/blocks/`）；未改底本、页图、`work/layout/`、既有 `layout_audit.tsv` 或 group 外任何文件，未把 PDF/页图/位图拷入仓。

### 1.1 页覆盖与块清单（34 块）

| 页 | 块数 | 块号·kind·color·主字号·要点 |
|---:|---:|---|
| 1 | 3 | 01 title/ff2700/44/center/boxed（两行合一，原大写）；02–03 byline/000000/32/center，作者与会议在框外 |
| 2 | 2 | 01 body/031ca9/36，句内 `\emph{Langlands program}`；02 body/00a7a9/36 |
| 3 | 4 | 01 body/031ca9/32 首段；02–03 body/031ca9/32 两行数论—几何类比；04 body/031ca9/32 尾段 |
| 4 | 2 | 01 body/000000/32；02 body/aa7941/32 |
| 5 | 1 | 01 body/d71f00/32，含 `${}^{L}G$`、`$SU(N)/\mathbb{Z}_N$`、`$E_8$`、`$SO(2n+1)$`、`$Sp(n)$` |
| 6 | 2 | 01 body/**mixed**/32（首句 000000→424100）；02 body/ff2700/32 |
| 7 | 2 | 01 body/011179/32（两处 `${}^{L}G$`）；02 body/aa7941/32（一处 `${}^{L}G$`） |
| 8 | 1 | 01 body/031ca9/36 |
| 9 | 1 | 01 body/424100/36，含 24 pt 上标 L 的 `${}^{L}G$` |
| 10 | 1 | 01 body/aa4500/36/boxed（淡橙点线框，据页图） |
| 11 | 1 | 01 body/aa4500/36，含 `level $k=-h$` |
| 12 | 5 | 01 body/aa4500/32 引句；02 reference/000000/24/bold=y 题名；03 reference/**mixed**/24/link-underline 作者、单位、日期；04 reference/000000/24，`\textbf{hep-th/0604151}`；05 body/aa4500/32 续句 |
| 13 | 3 | 01 body/000000/28 总起；02 item/aa4500/28 第(1)点；03 item/**mixed**/28 第(2)点（黑编号+434cd5 正文） |
| 14 | 2 | 01 item/**mixed**/32 第(3)点（黑编号+3f7600 正文）；02 item/3ca541/32 第(4)点 |
| 15 | 2 | 01 item/434cd5/32/boxed 第(5)点；02 item/d77a00/32/boxed 第(6)点（同一个蓝框） |
| 16 | 2 | 01 item/aa4500/32/**italic=y** 斜体回指第(1)点；02 body/000000/32 直立新论述 |

合计：title 1、byline 2、body 21、item 7、reference 3（无 display_math/caption/diagram：本段无独立展示公式行、图注或图示，p.3 两行类比是文字陈述，p.12 引文按 reference 拆三块）。item 7 块 = p.13–15 的六点各一块 + p.16 斜体回指 (1) 一块。flags 非空 5 处：p1·01 boxed；p10·01 boxed；p12·03 link-underline；p15·01、p15·02 boxed。全段 italic=y 仅 p16·01，bold=y 仅 p12·02。

### 1.2 批注计数与清单（20 条）

类别：**排版 10**、原文 1、术语 4、物理 1、数学 2、史实 1、关联 1。排版占 50%（≥1/3、≥6）。confidence：high 19、medium 1（仅 W06-N020）。`text` 每条 2–3 句（按中文句号计），`title` 最长 27 字符（≤30）。

| ID | 页·块 | 类别 | 标题 | confidence |
|---|---|---|---|---:|
| W06-N001 | 1·01 | 排版 | 封面的红橙 44 pt 题名与青色细框 | high |
| W06-N002 | 2·01 | 术语 | Langlands program 的译名与局部斜体 | high |
| W06-N003 | 5·01 | 排版 | p.5 左上标 L 与下标 N、8 的定位 | high |
| W06-N004 | 6·01 | 排版 | p.6 首句在左上标处由纯黑转暗橄榄 | high |
| W06-N005 | 6·01 | 术语 | Langlands 对偶群与 GNO 磁群同群 | high |
| W06-N006 | 6·01 | 史实 | GNO 年份：原文作 1976，期刊 1977 | high |
| W06-N007 | 7·01 | 排版 | p.7 三处左上标 L 均为 21 pt 小 run | high |
| W06-N008 | 9·01 | 物理 | 平坦联络：能量最低、超对称最多 | high |
| W06-N009 | 10·01 | 数学 | 自守表示、共形块与流代数的对应 | high |
| W06-N010 | 10·01 | 排版 | p.10 淡橙点线框与原始层白线不一致 | high |
| W06-N011 | 11·01 | 数学 | 水平 $k=-h$：临界水平的特殊行为 | high |
| W06-N012 | 12·03 | 排版 | p.12 青色下划线只标姓名与单位 | high |
| W06-N013 | 12·03 | 排版 | p.12 书目 24 pt 偏小与括号后多空格 | high |
| W06-N014 | 12·04 | 关联 | p.12 所指论文即仓内 SY02-37 的 KW06 | high |
| W06-N015 | 13·03 | 排版 | 六点提纲跨页字号分层与 (2) 黑编号 | high |
| W06-N016 | 14·01 | 术语 | eigenbrane 定名特征膜，电/磁分列 | high |
| W06-N017 | 15·01 | 排版 | p.15 蓝框同套 (5)(6) 而两项异色 | high |
| W06-N018 | 15·02 | 术语 | 余各向同性 A-膜与 D-模的定名 | high |
| W06-N019 | 16·01 | 排版 | p.16 回指段：整段斜体加提纲色 | high |
| W06-N020 | 16·02 | 原文 | p.16 的 SU(4) 疑漏 R 下标 | medium |

每条 `basis` 均有页图、具体 run id、坐标/字号/色值，或仓内文件+行号；未用“常识/网上”。主要仓内依据：SY02-37 `工程文件/GLOSSARY.tsv` 第6–7、17、21、24、30、45、52–53、69–71、73、84–86、89、91行；SY02-37 `注疏/原文疑误表.md` 第9行；SY02-37 `注疏/译注汇编.md` 第888–889行；SY02-37 `源码/refs.tex` 第12行；SY02-37 `工程文件/SPEC.md` 第78行；本工程 `BRIEF.md` 第23、27–29、45、48、114、129行；`layout_audit.tsv` 的 W06-N804、N806、N808 作为交叉引用。

## 2. Python csv 读回自检（最终文件实测）

读法：`csv.reader(open(path, encoding="utf-8", newline=""), delimiter="\t")`；另检查原始字节、每行 TAB 数与 SHA-256。

| 检查项 | 结果 | 实测 |
|---|---|---|
| 编码/行结束 | PASS | 两文件无 UTF-8 BOM；CRLF=0；LF 分别 35、21；每行恰 10 / 7 个 TAB |
| 表头 | PASS | blocks：`slide block kind color italic bold size_pt align flags en zh`；annotations：`id slide block kind title text basis confidence`（均以 TAB 分隔） |
| 列数 | PASS | blocks 35 行含表头，每行 **11** 字段；annotations 21 行含表头，每行 **8** 字段；无空字段/错位/控制字符 |
| slide 覆盖 | PASS | blocks 的 slide 为 1,1,1,2,2,…,16,16，递增且集合恰为 1..16；每页 ≥1 块；分布 `{1:3,2:2,3:4,4:2,5:1,6:2,7:2,8:1,9:1,10:1,11:1,12:5,13:3,14:2,15:2,16:2}`，和 34 |
| block 连续 | PASS | 每页块号为 `01`…`0N` 连续；全表无重复锚点（slide,block） |
| 枚举/数值 | PASS | kind 均在 8 个允许值内；italic/bold 均 y/n；align 均 left/center（p.1 居中，其余左对齐）；size_pt ∈ {44,36,32,28,24}；color 30 处为 6 位小写 hex、4 处为 `mixed` |
| 批注 ID | PASS | W06-N001…W06-N020 连续 20 个，不重、不跳号，全在任务段 W06-N001–W06-N199 |
| 批注页/块锚 | PASS | slide ∈ 1..16；block 均存在于对应页的 blocks 表（本文件无整页级 `00`）；kind 均在 7 类内；confidence 合法；每条 title/text/basis 非空 |
| 实际换行/TAB | PASS | 所有字段内部无 LF/CR/TAB；TSV 的物理行数 = 表头 + 数据行数，无跨行字段或 csv 引号包裹 |
| 美元符/花括号 | PASS | blocks 的 en/zh 共 68 字段、批注 title/text 共 40 字段：`$` 均为偶数；逐字符扫描（跳过 `\` 转义）花括号深度始终 ≥0、结尾为 0 |
| 其他 LaTeX/文本卫生 | PASS | en/zh 无未转义的字面 `%`、`&`、`#`；无 Markdown `**`；数学仅用行内 `$...$`，无独立公式环境；en/zh 均非空 |
| 与 layout 原始层对账 | PASS | p.1–16 的 **182/182** 个 run 恰好各归入 1 块；去 LaTeX 标记后的 en 与该块 run 文本逐字符一致（仅合并断行空白、保留原拼写/大小写/标点），34/34 通过；单色块 color 等于该块唯一 run 色，多色块为 mixed；size_pt 等于该块出现最多的字号；italic/bold 与“整块所有 run 均斜体/粗体”一致 |

## 3. 译名与归一化约定（供统稿核对）

- **派单后的术语补充已核**：GLOSSARY 已有条目以其中文为准。本段实际出现者——拓扑场论、超对称杨–米尔斯理论、余各向同性、R-对称、超荷、特征膜、D-模、sigma 模型——均已按词表（见下）；p.15 原文是 Hecke operators，定名“Hecke 算子”，本段无 Hecke transformation，故不涉“Hecke 修正”；本段也没有 hyper-Kähler、典范余各向同性 A-膜、B-field 或 zerobrane 原词。
- **依 SY02-37 GLOSSARY**：Langlands program→Langlands 纲领（第85行）；geometric Langlands→几何 Langlands（84）；Langlands dual group→Langlands 对偶群（7）；GNO dual group→GNO 双群（6，批注用）；twisting→扭化（22）；topological field theory→拓扑场论（24）；Hitchin moduli space→Hitchin 模空间（30）；sigma model→**sigma 模型**（45，从词表而非 BRIEF 示例的 `$\sigma$ 模型`）；brane→膜（55）；eigenbrane→特征膜（69）；electric/magnetic eigenbrane→电特征膜/磁特征膜（70–71）；Hecke operator→Hecke 算子（73）；D-module→D-模（86）；coisotropic→余各向同性（52）；A-brane→A-膜（53）；flat connection→平坦联络（89）；fundamental group→基本群（91）；supercharge→超荷（17）；R-symmetry→R-对称（21）。未用“拓扑量子场论”“余迷向”“本征膜”等变体。
- **GLOSSARY 无专条者从 BRIEF §4.2（第129行）**：automorphic representation→自守表示；conformal blocks→共形块；current algebra→流代数；gauge group→规范群；gauge theory→规范理论。S-duality→S-对偶见 SY02-37 `工程文件/GLOSSARY.tsv` 第4行。$N=4$ super Yang–Mills→$N=4$ 超对称杨–米尔斯理论（中文用 en dash 连接“杨–米尔斯”；en 保留底本 ASCII `Yang-Mills`）。`Riemann surface` 作“黎曼面”（SY02-37 `工程文件/SPEC.md` 第78行）。p.11 `level k=-h` 作“水平 $k=-h$”，与 SY02-37 `注疏/译注汇编.md` 第888–889行“二维流代数取临界水平 $k=-h$”一致，不译作能量“能级”。
- **专名**：Langlands、Witten、Goddard、Nuyts、Olive、Montonen–Olive、Wilson、't Hooft、Hitchin、Hecke、Beilinson、Drinfeld、Frenkel、Gaitsgory、Calabi 均保留原文写法；中文里的 't Hooft 用直撇号 `'t Hooft`（词表写法），en 按底本保留左弯撇 `‘t Hooft`。中文 `Montonen–Olive` 用 en dash；en 保留原文 ASCII 连字符 `Montonen-Olive`。
- **斜体/粗体落在文内**：p2·01 整块 italic=n，仅 `\emph{...}` 标句内两词，en 与 zh 都保留强调；p16·01 整块 italic=y。p12·02 整块 bold=y；p12·04 整块 bold=n，只有编号用 `\textbf{hep-th/0604151}`（en/zh 均标）。
- **逐字保留（不润色）**：p12 题名的 `Electric-Magnetic Duality And The Geometric Langlands Program.` 大小写与句末句点；p12 作者行的 `) ,`、`) .` 空格（en 照录，zh 标点按中文规范归整）；p2 的 `….`（U+2026 后再有 period）、p5 的单个 `…`、p11 `Gaitsgory…)`；p2/p8/p11 的 en dash `–`；p3 两行的三连 ASCII 连字符 `---`（不是 em dash，也不是公式，故保留为 body）；p12 `Apr 2006. 225pp.`、p14 `four-dimensional`、p15 `“coisotropic A-brane”` 的跨行连字符并回为词内连字符。p13/16 的第(1)点、p16 尾句原文无结尾句点，en/zh 均不补；p12 引句/续句本来就是一个跨书目的句子，按版式分成两块、译文也不强行补句号。
- **数学**：p13/p16 的 `N=4`、p16 的 `SU(4)`、`Q` 是普通 Arial run，但按 BRIEF §4.1 写 `$N=4$`、`$SU(4)$`、`$Q$`，p13 不用 `\mathcal{N}`；p16 `R^4` 用 `$R^4$`（底本是普通 R 加 21 pt 上标 4，不升级成 `\mathbb{R}^4`）；p16 的 `SU(4)` 不加下标 R。`${}^{L}G$` 的 L 在 p5/p6/p7/p9/p14 是上标小 run（p5/p7/p9/p14 的 G 正体，均按原样）；`\mathbb{Z}_N`、`E_8` 下标按页图。p13/p16 `CP^1` 写 `\mathbb{CP}^1`；p11 的 `k=-h` 用 ASCII `-`。
- **中文标点**：中文全角标点；提纲编号 zh 用全角括号（1）–（6），en 保留半角 `(1)`–`(6)`；数学与汉字/英文之间留半角空格；p8 首现 QFT 译文展开作“量子场论（QFT）”；p16 `SYM` 作为原文缩写保留。

## 4. 疑点、待核与需 lead 知悉的编码

1. **派单提到“p.9/11 的 k=-h”，但 p.9 无此式**：逐看图 `p009.png` 与 `W06-S09-R01–R09`，p.9 只有平坦联络、规范群 `${}^{L}G$`（L 为 24 pt raised run，R05）、least energy/most supersymmetry 等；全段唯一含 `level k=-h` 的是 **p.11·01** 的 `W06-S11-R08`。故只在 p.11 转写 `$k=-h$`（并在 W06-N011 说明），p.9 未添原文没有的公式。请统稿/测试按页图核此项，勿据派单摘要判 p.9 漏转。
2. **`mixed` 4 块（下游渲染请按 BRIEF 允许值处理）**：p6·01 首句由 000000 在抬高的 L 处转 424100（整句不可腰斩，W06-N004）；p12·03 作者行 00a7a9 链接词与黑色括号/标点混排（W06-N012）；p13·03 第(2)点编号黑 000000、正文 434cd5（W06-N015）；p14·01 第(3)点编号黑 000000、正文 3f7600（W06-N015）。其余 30 块 color 为单一小写 hex。若成品构建器只接受 hex，需对这 4 块保留 `mixed` 的逐 run 设色回退，不建议在真值里强填单色而掩盖底本现象。
3. **p.16 `SU(4)` 疑漏 R 下标（W06-N020，medium）**：原文语境是 R-对称群，p.16 作 `SU(4)`；p.18 对应处为 `SU(4)_R`（`W06-S18-R02` 后接下沉的 21 pt `W06-S18-R03` 的 R）。译文照录 `$SU(4)$`，未补 R；是否作者笔误/漏下标待核。
4. **p.6 GNO 年份（W06-N006）**：幻灯片原文 1976，仓内 SY02-37 `注疏/原文疑误表.md` 第9行记期刊卷年为 Nuclear Phys. B125 (1977) 1–28，并称 1976 应为预印本流传年份。译文照录 1976，不改数字。
5. **p.10 框的抽取层差异（W06-N010）**：120 dpi 页图是淡橙点线框；`layout_slides.jsonl slide=10` 原始记录为白描边 0.8 pt 实线，另有画布外不可见橙线记录。本表据页图标 `boxed`，未改原始层；与已有 W06-N804 一致。p.15 蓝框两点的 flags、p.12 链接色/下划线均据页图与 drawings 双核。
6. **p.13–15 清单字号不统一（W06-N015）**：p.13 总起及 (1)(2) 为 28 pt（CP^1 上标 19 pt），p.14–15 的 (3)–(6) 为 32 pt；第(2)(3)点编号黑、正文有色。均按原页分别记主字号与 mixed/hex，未自动统一。
7. **无其他未解决项**：p.5 的 L 上标/ N、8 下沉（W06-N003）、p.15 同一蓝框两异色点（W06-N017）等只是需在成品中保真的版式事实，均已有具体 run/坐标依据；译文与术语未发现待裁决冲突。若 lead 后续统一全片 p.1/p.48 或 `mixed` 渲染策略，本段可随单一真值脚本重建，无需手改 TSV。
