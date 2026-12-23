# SY22-10 独立审校报告（review10）

- 审校人：review10（独立只读审校员，未参与翻译、未参与改稿或编译）
- 审校日期：2026-12-23
- 工程：SY22-10_五维超对称场论非平凡不动点与弦动力学
- 底本：Nathan Seiberg, *Five Dimensional SUSY Field Theories, Non-trivial Fixed Points and String Dynamics*, arXiv:hep-th/9608111v2，13 页（PDF p1 题名摘要，p2–p13 印刷页 1–12）。
- **最终被审基线**：`成品/SY22-10_五维超对称场论非平凡不动点与弦动力学.pdf`，**8 页，330,657 字节，SHA-256 `8bf08d2684a25585bc6bd44c8a03ca60f038722e1dd3c6456417833b3cbbe44c`**。`源码/main.pdf` 与成品逐字节同一哈希；`工程文件/work/pages_png/p01–p08.png` 已随最终稿重生成，最终日志时间为 2026-12-23 20:13:35。
- **基线变更说明**：委派时的基线为 8 页、331,030 字节、SHA-256 `72aec4938ee2861943e4f5c2d35e1100c1caa626d9ccc483bf4562512c526503`，开审时实测相符。审校期间 Lead 将 ch09 末段拆为短句，并把式 (3.1) 中英文 `for` 规范为「当」，随后重编。上述最终基线是复核哈希、工具结果和重新目检页图所用的基线，以下结论均针对最终稿。旧稿上的两点（式 (3.1) 残留英文 `for`；ch09 超长句）在最终稿已经实际修复，**不再计为问题**。
- 只读声明：仅新建了本报告；未改任何 chunk、main、glossary、卡片、契约、图或 PDF，未执行 git，未重编译或改源。运行既有审计脚本时设置了不写字节码。

## 一、实际检查过程

1. 全文通读 `工程文件/work/normalized_full.tex`（573 行）并旁校 `arxiv_src/hep-th9608111.tex` 的题名页、摘要、参考文献与关键段落；逐段对照 `源码/chunks/ch01.tex–ch09.tex`，并读 `源码/main.tex`、`frontmatter.tex`、`refs.tex`、`main.aux`、`main.log`、`工程文件/work/build_final.stdout.txt`。
2. 通读全部 `工程文件/work/pages/p001–p013.txt`；查看最终 `pages_png/p01–p08.png` 全部 8 页（更新后的 p03、p07 重新逐页目检，其余六页的 PNG 哈希与此前所看版本相同）。对照了底本 PDF 的题名摘要页 p1、正文 p2–p12 及参考文献 p13。
3. 通读 `工程文件/work/glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`通读笔记.md`、`STYLE_GUIDE.md` 及 `工程文件/work/contracts/ch01.md–ch09.md`；另用 `csv` 模块只读检查三份 TSV 的列数与空字段。
4. 实跑 `工程文件/work/tools_checkchunks.py -v` 与 `tools_matheq.py -v`，并独立以最终 `main.aux`、`main.log`、PDF 元数据和目检复算，不以脚本 PASS 代替阅读。
5. 外查 arXiv 两个摘要页（2026-12-23）：[hep-th/9608047](https://arxiv.org/abs/hep-th/9608047) 与 [hep-th/9808047](https://arxiv.org/abs/hep-th/9808047)。

## 二、机器核查实测与编译门

### 2.1 两个只读审计脚本（最终稿实跑）

`python 工程文件/work/tools_checkchunks.py -v`：9 块全部 PASS；合计 **汉字 5944、译注 2、失败项 0**；逐块汉字数为 358 / 918 / 942 / 596 / 1042 / 761 / 359 / 668 / 300（ch01→ch09）。未报半角标点、未报残留 TODO/待补/待核、未报缺来源标记。

`python 工程文件/work/tools_matheq.py -v`：9 块全部 PASS；行间公式体逐块 0 / 6 / 5 / 3 / 1 / 4 / 0 / 0 / 0，合计 **19 条**；行内数学 11 / 33 / 56 / 25 / 39 / 68 / 14 / 51 / 6，合计 **303 条**；**失败 0**，退出码 0。

脚本的边界也已考虑：`checkchunks` 的数学比对会屏蔽 `\text{...}` 内容、折叠空白，`matheq` 也屏蔽 `\text`；它不能替代对 case 文字、公式可读性和语义的目检。故 19 式另逐条目检，见第四节。

### 2.2 最终编译记录

- `源码/main.log` 末行 `Output written on main.pdf (8 pages).`；最终 PDF 元数据 CreationDate `D:20261223201335+08'00'`。
- 对最终日志检索：`^!` 0、`Overfull` 0、`Underfull` 0、`Missing character` 0、未定义 control sequence / reference / citation 0。`工程文件/work/build_final.stdout.txt` 已更新为最终哈希并记 `passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 missing_char=0 undef_ref=0 underfull_hbox=0 underfull_vbox=0`，与实物一致。
- **唯一警告**：`Package amsmath Warning: Foreign command \over;`（来自照源保留的 `1 \over g^2` 等写法）。它不是编译错误，无溢出、无缺字、无未定义引用，也没有可见版式缺陷；按「数学零改动」保留合理。未计为问题。
- `main.aux`：`cfinf/cfinfo/intterm/phidd/bpse/bpsm` 为 2.1–2.6（成品 p2）；`cone/intterme/effg/effgs/effgsb` 为 3.1–3.5（p3）；`newcurrent/centraln/central` 为 3.6–3.8（p4）；`typeIcou/effcou/conddi/conddis` 为 4.1–4.4（p5）；`conddir` 为 4.5（p6）。与底本 p5–p10 的最大编号核对，**同号、无跳号、无重号**；20 个 `\bibcite` 为 1–20 全部解析。

## 三、逐块结论表

| 块 | 底本 PDF 页 → 成品页 | 核对要点 | 结论 |
|---|---|---|---|
| ch01 引言 | p2 → p1 | 两段关系、3-膜/2-膜/4-膜论证路线、will show / will argue 语气、En 列表、五节路线图 | 通过；无缺漏、无增论；未来语气用「将表明/将论证」准确 |
| ch02 五维超对称回顾 | p2–p4 → p1–p2 | 旋量/赝实、超多重态与矢量/张量表示、库仑/Higgs 分支、预势及脚注1、式 (2.1)–(2.6)、BPS 电/磁与质量/张力 | 通过；6 式目检、脚注完整；见可选 R10-05 |
| ch03 微扰动力学 | p4–p6 → p3 | 反常来源、手征与电荷立方、a>0、式 (3.1) cases、式 (3.2) 的 ε(φ) 照源、式 (3.3)–(3.5)、强/弱条件方向 | 通过；最终式 (3.1) 两分支均为「当 …」，与式 (4.2) 一致；见 §2.1 边界说明 |
| ch04 奇特 U(1) 对称性 | p6–p7 → p4 | 流与瞬子数/荷、gauging、背景超场、脚注2、dilation、φ=0/≠0、m0 维数、Z^(0)/Z、磁单极成弦 | 通过；3 式与脚注 2 完整；见可选 R10-02、R10-04 |
| ch05 弦论考量（前） | p7–p9 → p4–p5 | I/I′ 型/IIA/杂化、定向折叠首现注英文、16 相位/16 D8、SU(Nf)/SO(2Nf)、反常环图/交叉通道、电荷 8/4/2、式 (4.1)、zhnote 3 | 通过；见可选 R10-03；zhnote 3 的依据、页码、颜色均核过 |
| ch06 弦论考量（中） | p9–p10 → p5–p6 | nL/p/nR 配置、式 (4.2) 三分段 cases、dilaton 场、式 (4.3)–(4.5)、g0→∞ 的 \emph 强调、SO(14) 到 E8 增强的 expected/预期 | 通过；无溢出；条件、量词、预期语气均保持 |
| ch07 弦论考量（末） | p10–p11 → p6 | Nf≤7 与 E_{Nf+1}、自对偶半径、Nf=0、U(1)I⊂SU(2)、Higgs 分支为例外群瞬子模空间、K3 小瞬子 | 通过；无漏句；引用完整 |
| ch08 强耦合不动点（前） | p11–p12 → p6–p7 | m_i 指标范围、m0 为无关参数 1/g^2、流向 E_p/SU(2)、与已知规范理论异同、六维/五维对照 | 通过；见可选 R10-06；未把 expected 升格为已知 |
| ch09 强耦合不动点（末） | p12 → p7 | 四/三维 E_n、复一维/椭圆曲线、三维矢量、辅助空间、It is not known 的限制、UV 自由场论、致谢、zhnote 4 | 通过；最终拆分后的三短句语义与底本一致；zhnote 4 外查成立 |

**逐段完整性结论**：九块均从底本首句译到末句，未发现漏段、漏句、漏脚注或增造论证。引用集合与规范源一致；参考文献只作英文照录，不属于未译残留。展开后的 20 条 bibitem 与底本 [1]–[20] 标题/作者/年份基本照录；[18] 的原稿笔误有译注说明。

## 四、数学保真、脚注与译注专项

### 4.1 19 个编号式逐条目检

- §2：**(2.1)** `c0 + ciAi + cijAiAj + cijkAiAjAk`，上下指标 i/j/k 与系数位置无误；**(2.2)** `1/(2g^2) A^2 + c/6 A^3`；**(2.3)** 大括号内 `φ(∂φ)^2 + φF^2_{\mu\nu} + A∧F∧F + ⋯`，前置乘数 c；**(2.4)** 求值点 `(φ)`、`∂F/∂A`、`1/g^2 φ+c/2 φ^2`；**(2.5)** `m/√2=Ze=ne(φ+ce)`；**(2.6)** `T/√2=Zm=nm(φD+cm)`。均与规范源一致，成品 p2 显示清楚，无重合、无裁切。
- §3：**(3.1)** cases 两分支 `−Nf`（U1）与 `2(8−Nf)`（SU2），最终稿文字为「当」，数学与标点未被改动；**(3.2)** `c(|φ|(∂φ)^2+|φ|F^2_{\mu\nu}+ε(φ)A∧F∧F+⋯)`，`ε(φ)` 和绝对值照源；**(3.3)** `1/g_eff^2=1/g^2+c|φ|`；**(3.4)** 减号和求和 `∑i|φ−mi|`；**(3.5)** `+16φ`、两个负求和、第二项为 `φ+mi`；**(3.6)** `j=^*(F∧F)` 的左上星号核过；**(3.7)** `Z^(0)=I3φ+Im0`；**(3.8)** `Z=(I3+cI)φ+Im0`。成品 p3–p4 清晰。
- §4：**(4.1)** 两个 `∼`、`R M_s^2/λ_I ∼ M_s/λ_{I'}`；**(4.2)** cases **三段**依次为 `1/g^2(0)+2(8−nL)φ`、`1/g_eff^2(φ_i)+2(8−nL−i)(φ−φ_i)`、`1/g_eff^2(φ_p)+2(8−nL−p)(φ−φ_p)`，区间 `0<φ<φ1`、`φ_i<φ<φ_{i+1}`、`φ_p<φ<1/R`，三个「当」都排入式内且三段完整；**(4.3)** 左边 `1/g_eff^2(φ=1/R0)` 与右边两项 `=0`；**(4.4)** `1/λ_{I'}(0) ∼ nL−8`；**(4.5)** `1/g_eff^2(φ_R)=1/g0^2+2(8−Nf)φ_R`（注意 `g0` 非 `g(0)`）。成品 p5–p6 的括号、上下标、条件和长式未越出正文边线。
- 303 条行内数学经脚本多重集一致；另对 `φ_D`、`Z_e/Z_m`、`λ_{I'}`、`R_{0h}`、`M_s`、`U(1)_I`、`E_{N_f+1}`、`Spin(2N_f)` 等关键记号目检，无被中文误并、丢失 `$` 或改号。未发现数学错误或标签/编号错误。

### 4.2 原文两条脚注 + 两条 zhnote

- **原脚注 1（预势因子 i）**：`ch02.tex:7`，成品 p2 页脚，黑色，上标 1 紧接「预势」；四要素——Ai 五维实、相对四维标准定义、重定义预势、因子 i——齐全，未增删。上标与正文位置对应，无重复。
- **原脚注 2（瞬子 dilation 零模）**：`ch04.tex:7`，成品 p4 页脚，黑色，上标 2 紧接「0-膜）」。四句全译：非紧的伸缩（dilation）零模、其量子化→连续粒子谱、费米子零模量子化→Spin(2Nf) 旋量、无质量带电场的存在使谱解释困惑。没有把 dilation 擅改为 dilaton；属于原文用词故保留。仅见可选指代建议 R10-02，不算漏译。
- **zhnote 3（反常=c）**：`ch05.tex:24`，成品 p5 页脚，蓝色【译注】，正文上标 3 在「反常（anomaly）」后。内容说原文把预势三次项系数 c 称为「反常」，与四维标准反常及三维中的类似反常类比，依据标「原书 PDF p4、p8；并见本工程疑点 y14」。核对：底本 PDF p4「We will refer to this phenomenon as an anomaly」；p8「the space-time meaning of the anomaly – the constant c」及紧接的「similar to the ordinary anomaly in four dimensions and the anomaly discussed… in three dimensions」。**依据真实、PDF 页码正确、作者归因正确、蓝色可见**。
- **zhnote 4（文献 [18] arXiv）**：`ch09.tex:4`，成品 p7 页脚，蓝色【译注】，正文上标 4 紧接 `[18]`。外查：hep-th/9608047 确为 Joseph A. Minahan、Dennis Nemeschansky，*An N=2 Superconformal Fixed Point with E6 Global Symmetry*，1996-08-08 提交，Journal ref. Nucl. Phys. B482 (1996) 142–152；相反 hep-th/9808047 是 Jifeng Yang, *On the underlying theory approach for quantum theories*，1998-08-09，与题名作者不符。译注所载日期、期刊卷页、作者名（正确拼写 Nemeschansky）、「底本疑将 96 误作 98」「参考文献照底本未改」及访问日期均属实。**来源真实、页码 PDF p13 正确**。refs.tex 的 [18] 仍照底本保留 `Nemeschanski` 与 `hep-th/9808047`；这种「正文译注外核、参考文献不回改」处理正确。
- 脚注编号：原脚注 1、2 保持原序；新增译注顺排为 3、4。成品 p2/p4/p5/p7 分别只出现对应脚注；未发现孤立上标、重复注码或脚注越界。两条 zhnote 都以蓝色排印，不是普通正文或黑色原脚注。

## 五、抽检页记录（最终成品 p1–p8 全覆盖）

| 成品页 | 对照底本 PDF 页 | 实查内容 |
|---|---|---|
| p1 | p1 题名摘要；p2 §1/§2 开头 | 中文题名、英文原题、作者/单位/邮箱/报告号/日期、关键词与 arXiv 元信息、摘要全段、§1 全节、§2 两段。关键词均用全角分号；题名与摘要无溢出；题名中的「、」只作并列顿号，未改变篇名所指。 |
| p2 | p2 §2 续；p3–p4 | 无质量表示段、Higgs 超凯勒句、预势到 (2.1)、六维张量/引力、式 (2.2)–(2.6)、脚注1。公式宽高、分式、上下标与页脚注线正常。 |
| p3 | p4–p6 §3 前半 | 全文最长页：反常段、(3.1) cases、(3.2) ε(φ) 行、有效耦合 (3.3)–(3.5)、Nf 条件。最终图可见 (3.1) 已全是中文「当」，无 `for`；行末没有伸入右边距。 |
| p4 | p6–p8 §3 小节及 §4 开头 | 上标2及 p4 页脚 footnotes；dilation 措辞；式 (3.6) 星号、(3.7)/(3.8)；「瞬子带规范荷！」；§4 开头和定向折叠首现括注 orientifold；D8/16 相位段。两栏（脚注与正文）无压行。 |
| p5 | p8–p9 反常弦图、p9 末 | 蓝色 zhnote 3 及正文上标；BPS 弦—膜对应；电荷 8−Nf/4−Nf/2−Nf、式 (4.1)、(4.2) 三行 cases 对齐、式 (4.3)/(4.4)。页脚蓝注完整未裁切，`R_{0h}^2M_s^2∼nL−8` 未挤压。 |
| p6 | p9 末–p11 §4 尾/§5 头 | 式 (4.5)、大段「膜上的理论…」、\emph 强调句、En 列举、SO(32) 杂化弦/绕模、Nf=7 E8、Higgs 分支、K3、§5 开头及形变/流。长短行和公式行距稳定，无孤行叠字。 |
| p7 | p11–p13；成品 §5 尾及 [1]–[8] | ch09 最终版「这一…。它的…。由此也强化…」可读且无挤行；zhnote 4 与上标4对应；致谢与基金号完整；参考文献 [1]–[8] 英文；页底蓝注完整。 |
| p8 | p13 References | [9]–[20] 共 12 条，连续无缺号，英文题名/作者/编号完整。正文在此页无其他内容，后半页留白是参考文献自然结束，不是漏页或异常空白；无脚注或文字出界。 |

视觉结论：最终 8 页未见文字重叠、裁切、出界、公式溢出、异常断词/断字；cases 三段与长式可读；题名/摘要/作者首页元素齐全；参考文献 [1]–[20] 齐全且为英文，仅末页自然留白。

## 六、术语、语气与语言总评

- 已按 `glossary.tsv` 抽查并全文检索：超多重态/半超多重态、矢量多重态/矢量超场、张量多重态、引力多重态、预势、库仑分支、Higgs 分支、例外整体对称性、强耦合不动点、定向折叠、杂化弦、瞬子数（I）与瞬子荷、三维矢量、无关参数、相关算符等重要区分保持一致。没有把「矢量超场」误成「矢量多重态」或把瞬子数/荷混同。
- 术语处理有分寸：Higgs、BPS、Spin、Wilson、Lorentz、Cartan、I/I′/IIA 等保留拉丁；「超凯勒」「赝实的」「定向折叠」「杂化弦」「绕模」「伸缩子场」按本工程表；ch04 的 `dilation` 与 ch06 的 `dilaton` 分清。`Nf=n−1`、`p−1`、`i=0,…,n−1`、`i=p,..,Nf` 等指标范围原样；`SU(2)_R`、`U(1)_I`、`Spin(2Nf)` 未与普通 SU(2)/U(1) 混淆。
- 语气：ch01 的 `will show / will argue`、ch06 的 `expected / should acquire / we will argue`、ch08 的 `It is expected`、ch09 的 `It is not known` 均保留未来、预期或不知的语气，没有升级为已证明。条件方向：`Nf>8` 有奇点、`Nf≤8` 无奇点之后才是 `Nf<8` 的强耦合提议；`g0→∞` 与「有限 g0」、`R` 大/小导致有限/发散、`m0` 为无关参数的方向均与源一致。
- 未检出「被……所……」「进行……的讨论/计算」「对于……而言」「使得……得以」等硬翻译腔，未见中文之间半角 `,;:!?`、TODO、??? 或未译英文散文（只保留应保留的术语、人名、数学与英文参考文献）。整体中文通顺，个别可再精确的指代/措辞列为下方可选，不构成术语严重不一致。

## 七、问题清单（可定位、可处置）

**计数：严重 0；一般 1（仅译外工作记录，不影响译文或成品）；可选 5。**

### R10-01｜一般（记录一致性，须改记录；不涉成品）

- **位置**：`工程文件/work/glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`STYLE_GUIDE.md`、`contracts/ch03.md`。
- **原文/应然与现状**：记录里的「PDF pN」与实际底本页不符；以下为最终复核实物所见（行号为文件行号）：

| 位置 | 现状（误） | 底本实际与证据 |
|---|---|---|
| glossary.tsv:40 `modulus` | `§4 PDF p8`（首次及依据均 p8） | PDF **p7**：p007.txt:68「modulus of this theory is the location in S1/Z2」 |
| glossary.tsv:45 `gauge superfield` | `§3 PDF p7` | PDF **p6**：p006.txt:61「gauge superfields [11]」 |
| glossary.tsv:46 `vector superfield` | `§2 PDF p2、§3 PDF p7` | 首见 PDF **p3**（p003.txt:6「vector superfields Ai」），后见 p6；p2 无此词 |
| glossary.tsv:47 `background field` | `§3 PDF p7` | PDF **p6**：p006.txt:59「background fields」 |
| glossary.tsv:68 `conserved` | `§3 PDF p7` | PDF **p6**：p006.txt:57「always conserved」 |
| glossary.tsv:70 `one loop` | 首次 `§3 PDF p4` | 首见 PDF **p2**：p002.txt:22「already at one loop order」；p4/p5 只是后见 |
| glossary.tsv:97 `D4-brane` | `§4 PDF p8` | PDF **p9**：p009.txt:21「our D4-brane probe」 |
| glossary.tsv:121 `supergravity` | `§2 PDF p4` | PDF **p3**：p003.txt:60「ten dimensional supergravity Lagrangian」 |
| glossary.tsv:127 `self dual radius` | `§4 PDF p11` | PDF **p10**：p010.txt:62「self dual radius」 |
| glossary.tsv:137 `short distance physics` | `§3 PDF p7` | 首见 PDF **p6**（p006.txt:80）；p7 为续见 |
| definitions.tsv:9（d08） | 「底本 §3 PDF p4，式 (3.1)」 | 式 (3.1) 在 PDF **p5**：p005.txt:5–13；p4 只有异常引入文字 |
| 疑点清单.tsv:9（y08） | 「§3 PDF p7 脚注（印刷 p6）」 | 原脚注2在 PDF **p6（印刷 p5）**：p006.txt:82–88，页脚 p006.txt:90 为 5 |
| 疑点清单.tsv:16（y15） | 「§4 PDF p8」 | 该句在 PDF **p7**：p007.txt:61–64「The latter are 16 phases」 |
| STYLE_GUIDE.md:26 | 「§3 PDF p7 瞬子零模脚注」 | 同 y08，实际 PDF **p6** |
| contracts/ch03.md:6 | 「库仑分支分别 R、R⁺/Z₂」 | 底本 p004.txt:52 及最终 `ch03.tex:3` 均为 **R/Z₂=R⁺**；R⁺/Z₂ 不正确（R⁺ 已无剩余 Z₂ 反射） |

  （`glossary.tsv:104 heterotic string` 的页码在校审过程中已由 p7 修为 p9，最终查为正确，不列入；其余以上各行在写报告前复核仍在。）
- **问题**：PDF 页码（不是印刷页码）在 TSV/指南里多处错位，且同一脚注页码错误被 `y08` 复制到风格指南；内部契约还把商空间写错。它们不会出现在最终 PDF，但会误导读者按图索骥，并使「记录已核」的可信度受损。
- **建议**：Lead 按上表把页码统一为 `work/pages/pNNN.txt` 对应的 **PDF 页**，并把 `contracts/ch03.md` 的 `R⁺/Z₂` 改为 `R/Z₂=R⁺`；不需要改任何译文、公式或重编译。建议同时用「在 pages 文本中定位原词」的方法抽检全表，而非只改示例。
- **依据/证据**：上表 `work/pages/pNNN.txt` 原文行；`main.aux` 的编号页；最终成品页图；`contracts/ch03.md:6` 对照 `chunks/ch03.tex:3`。

### R10-02｜可选（指代/物理主语，建议澄清）

- **位置**：`源码/chunks/ch04.tex:7`，原脚注 2；成品 **p4 页脚**。
- **原文**：`The quantization of the fermion zero modes makes them spinors of Spin (2N_f).`
- **现状**：「费米子零模经量子化后成为 $Spin (2N_f)$ 的旋量。」
- **问题**：原句 `them` 更自然指前文的瞬子/所产生的粒子（「连续谱」「this spectrum」的主语）；是这些粒子的量子态在费米子零模的量子化后组成 Spin(2Nf) 的旋量表示，而不是零模本身变成旋量。现译把「成为旋量」的主体写成零模，属于指代/物理主语偏移；读者结合上下文仍可猜出本意，故不升为严重。
- **建议**：改为「费米子零模的量子化使这些瞬子（粒子）成为 $Spin(2N_f)$ 的旋量。」或更展开为「费米子零模的量子化给出 $Spin(2N_f)$ 的旋量表示，使这些粒子成为该群的旋量。」
- **依据/证据**：同脚注前两句「Its quantization leads to a continuous spectrum of particles」「the interpretation of this spectrum」；fnote 2 全文已译出，此条只关主语清晰度，不指漏译。

### R10-03｜可选（指代，建议澄清）

- **位置**：`源码/chunks/ch05.tex:27`；成品 **p5 正文第三段**（「前后两段…」段）。
- **原文**：`… strings stretched between the probe and the orientifolds (vector multiplets) and D-branes (hypermultiplets).`
- **现状**：「……在圈中传播的 BPS 粒子，在弦论中来源于张在探针与定向折叠之间以及探针与 D-膜之间的弦。前者对应矢量多重态，后者对应超多重态。」
- **问题**：另起一句的「前者/后者」没有显式中心词；紧邻可指定向折叠/D-膜（对象），也可指两类弦。严格说定向折叠、D-膜本身不是多重态，是相应弦扇区给出矢量/超多重态。现译可能读成形而上对应，语义不够明确。
- **建议**：把括号附着对象显化，如「前者（探针—定向折叠之间的弦）给出矢量多重态，后者（探针—D-膜之间的弦）给出超多重态。」这也是源文括号省略所表达的方法。
- **依据/证据**：`normalized_full.tex:332–334` 的括号紧接 orientifolds、D-branes；成品 p5；可选、不阻断。

### R10-04｜可选（术语用词，建议避免歧义）

- **位置**：`源码/chunks/ch04.tex:7、:11`；成品 **p4** 正文第一、三段。
- **原文**：`gauge superfields [11] associated with gauging global symmetries`；`all U(1) symmetries whether gauged or not`。
- **现状**：「与整体对称性的规范化相联系的规范超场」；「所有 U(1) 对称性（无论是否规范化）的线性组合」。
- **问题**：用「规范化」译 gauging/gauged 并非不可，但中文「规范化」也常被理解为 normalization 或 gauge fixing，单独「是否规范化」尤其容易被读成归一化/规范固定。该词不属 glossary 冻结错译，只是专业表述有歧义，非术语严重错。
- **建议**：直译语义可加一句桥接：「与把整体对称性规范化（成为规范对称性）相联系」；「无论是否已规范（即是否为规范对称性）」。不必改任何符号或术语表。
- **依据/证据**：原文 `gauging/gauged`；ch04:7/11；成品 p4。仅建议。

### R10-05｜可选（记号表述精确性）

- **位置**：`源码/chunks/ch02.tex:7`；成品 **p2** 第二段。
- **原文**：`In the reduction to four dimensions the fifth components of the vectors A_5^i become scalars thus making φ^i complex.`
- **现状**：「约化到四维时，矢量 $A_5^i$ 的第五分量成为标量，从而使 $\phi^i$ 变为复数。」
- **问题**：$A_5^i$ 本身已是规范场的第五分量；「矢量 A_5^i 的第五分量」读起来像对一个名为 A_5^i 的矢量再取第五分量，指称递归。底本原文也略松，中文照字面后更明显，但不改公式、不影响后续移位论证。
- **建议**：「约化到四维时，矢量场的第五分量 $A_5^i$ 成为标量……」或「规范场 $A_M^i$ 的第五分量 $A_5^i$……」。这是可读性/记号精度建议，不要求换掉原源式。
- **依据/证据**：成品 p2 中「矢量 $A_5^i$ 的第五分量」；ch02:7；规范源 p3；后续紧接 `A_5^i→A_5^i+a^i`。

### R10-06｜可选（行文省略）

- **位置**：`源码/chunks/ch08.tex:18`；成品 **p7** 第一段。
- **原文**：`Furthermore, the Higgs branches are the same.`
- **现状**：「此外，它们的 Higgs 分支相同。」
- **问题**：形容词「相同」的比较对象未出现，容易读成「这些理论的 Higgs 分支彼此相同」；源文的 `the same` 也省略，语境应是与相应 E_n 理论的 Higgs 分支相同。属于继承的省略，不是误译。
- **建议**：若求零歧义，可改为「此外，它们与相应 $E_n$ 理论的 Higgs 分支相同。」或「此外，两类理论的 Higgs 分支相同。」
- **依据/证据**：前文「perhaps can be identified with some of the En theories. Furthermore, the Higgs branches are the same.」；ch08:17–18；成品 p7。

## 八、签收结论

**严重 0、一般 1、可选 5。**

- **译文与最终成品：可签收。** 未见数学错误、漏段/漏脚注、严重术语错、未定义的引文或可见版式缺陷；19 式、2 原脚注、2 蓝译注、20 条参考文献均通过独立复核，最终哈希/页数/工具/日志一致。
- 唯一「一般」项 **R10-01 是译外工作记录的页码与一处内部契约笔误**，不影响读者手里的成品，也不触发重编译；请 Lead 在归档前同步修订记录，即可销项。
- 5 条「可选」均不阻断：R10-02/R10-03 是两处指代可更明确（前者在物理上更值得澄清），R10-04 是 gauging 的用词歧义，R10-05/R10-06 是两处可读性微调。若只做一处后续润色，建议优先 R10-02。
- 审校过程中旧基线（72aec493…）的式 (3.1) 英文 `for` 与 ch09 长句两项已在最终基线（8bf08d26…）实测消失，未计入上述数字。

---

## 九、Lead 销项复核（审校后追加）

**R10-01 已销项，无仍存项；严重 0、一般 0、可选 5 维持，可签收。** 前文 R10-01 的「现状（误）」表是审校初查快照；审校告知后 Lead 已修订相关记录，本审校于 2026-12-23 20:19–20:20 再次只读复读实物，确认如下，不修改前文：`glossary.tsv` 仍为表头＋138 数据行、全部 6 列，所核页码均已改正（L32 enhanced symmetry：首见 p8、另见 p10；L36 instanton charge：§3 p7、§4 p10；L40 modulus：p7；L45 gauge superfield：p6；L46 vector superfield：p3、p6；L47 background field：p6；L68 conserved：p6；L70 one loop：首见 p2、另见 p4–p5；L97 D4-brane：p9；L104 heterotic string：p9；L119 dimensionless：p8；L121 supergravity：p3；L127 self dual radius：p10；L137 short distance physics：p6）。`definitions.tsv` 仍为表头＋17 数据行、全部 5 列；d08 为「§3 PDF p4–p5，式 (3.1)」、d14 为「§3 PDF p6–p7（脚注在 p6）」，均与 `work/pages` 实文相符。`疑点清单.tsv` 仍为表头＋16 数据行、全部 12 列；y08 已改「§3 PDF p6 脚注（印刷 p5）」、y15 已改「§4 PDF p7」。`STYLE_GUIDE.md:26` 已改为「§3 PDF p6 瞬子零模脚注」；`contracts/ch03.md:6` 已改为「${\bf R}$、${\bf R}/{\bf Z}_2={\bf R}^+$」。资料卡抽查亦与 Lead 来件一致：`01-概念.tsv:20` 的 `$U(1)_I$ 对称性` 页为「§3 p6–p8、p10」（底本 p6、p7、p8、p10 实见 `U(1)I`）；`03-条款索引.md:98` 脚注表 ch04 底本 PDF 页为 p6（成品 p4）；`04-术语文献勘误.md:32,38,46,95,127` 分别把 instanton charge 的 §4 页修为 p10、heterotic string 修为 p9、gauge superfield 修为 p6、y08 修为 p6、y15 修为 p7。上述修订均属记录层，未动译文、公式或 PDF；复核时最终成品仍为 8 页、330,657 字节、SHA-256 `8bf08d2684a25585bc6bd44c8a03ca60f038722e1dd3c6456417833b3cbbe44c`。R10-01 销项后未决问题仅余 R10-02–R10-06 五条可选建议，不阻断签收。
