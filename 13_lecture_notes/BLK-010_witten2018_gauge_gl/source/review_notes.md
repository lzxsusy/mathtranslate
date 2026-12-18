# BLK-010 · 底本核验、黑板读图与校订边界

> Edward Witten, *Gauge Theory, Geometric Langlands, and All That*, PIRSA:18030085, 2018-03-22。  
> 质量等级 **B（可用待校）**。本文件记实际做过的核验与仍未消除的不确定性；不把上下文修复冒充逐字听辨。

## 1. 来源与文件实测

| 项 | 实测 |
|---|---|
| 正式档案页 | <https://pirsa.org/18030085>，页面题名、讲者 Edward Witten（IAS–SNS）、日期 March 22, 2018、PIRSA:18030085、DOI 10.48660/18030085 |
| 会议 | Gauge Theory, Geometric Langlands and Vertex Operator Algebras（Perimeter Institute，2018-03-22 至 03-24；本讲为 03-22） |
| B 站定位 | <https://www.bilibili.com/video/BV1iG41137Sq/>，view API 2026-12-18：BV1iG41137Sq、aid 430538931、cid 834670842、duration 3917、单 P，上传 2022-09-16。**仅作公开转载定位，未用于最终音频/读图**；B 站视频流只给 640×360。B 站简介链接到 PIRSA:18030085。 |
| 官方录像 | `https://interimhd.pirsa.org/18030085.mp4`，HTTP Content-Length **236,692,052** 字节；长传会中断，使用 HTTP Range 续传后字节数相符。PyAV：时长 **3916.368 s**，H.264 **640×360**、30000/1001 fps、117372 帧；AAC 48000 Hz 双声道。 |
| 官方截图 PDF | `https://pdf.pirsa.org/files/18030085.pdf`，**7,388,691** 字节、83 页。第 1 页是 PIRSA 题录（Title、Date、URL、Abstract 空）；第 **2–83 页是 82 张内嵌 JPEG 截图，每张原始 1920×1080**，不是矢量文字，也不是讲者提供的讲义。`pdftotext` 只有 PIRSA 页脚证明 PDF 无正文文字层；`pdfimages -list` 与 `pdfimages -j` 核实 82 张图。 |
| 权利 | PIRSA 页面公开可访问，但本次抓取页面中没有检出 CC 许可标识或开放许可声明；因此不转载原始录像、PDF 截图或未校 ASR。公开层只放自写中文讲记、校订中译、术语、时间轴与工具。原始文件与派生截图留在 gitignored `_local/`。 |
| 结构 | 结论：**纯黑板，无投影幻灯片**，故编号用 `BLK-010`（不是 VLN）。官方 PDF 的 82 张按约每几十秒自动截取，既有讲课全景，也有镜头移动、讲者遮挡和擦写中的过渡，不可假定每张都是完整可读公式页，也不能把 PDF 页当幻灯片页。 |

复现取流：`python tools/fetch.py`；从官方 PDF 抽快照的命令（需 Poppler `pdfimages`）：

```powershell
pdfimages -f 2 -l 83 -j _local/ref/pirsa_18030085.pdf _local/ref/raw/board
# 得 board-000.jpg … board-081.jpg；PDF 页 = 序号 + 2
```

## 2. 转写与语料对账

| 项 | 实测 |
|---|---|
| ASR | faster-whisper **large-v3**（CTranslate2，CUDA float16，beam 5，VAD 关，`condition_on_previous_text=False`）；模型目录由本机 `VLN_MODEL` 提供，不入库。 |
| 分段 | 官方 mp4 直接经 PyAV 读音轨；`tools/asr.py` 分 4 段可断点续跑：0–1200 s、1200–2400 s、2400–3600 s、3600–3916 s。墙钟分别约 462 s、354 s、404 s、47 s（共享 GPU，仅作复跑量级参考）。 |
| 原始结果 | **1083 段**，约 **7585 英文词**，末段结束 **3908.62 s**；原始 JSON/SRT 仅在 `_local/asr/v3.json`、`v3.srt`。 |
| 语义分块 | 原始小句按停顿、长度与句末标点归并为 **110 块**（不跨大停顿硬切，保留短问答）；公开 `source/BLK-010_en_zh.jsonl` 的 `t_start,t_end` 取自原始块实际起止，四舍五入到 0.01 s；`id=B0001…B0110`。 |
| 英文列 | 是**经上下文校订的英文**，不是未改 ASR：去掉明显口头填充和重复起头，补足残句，按术语纠正错听；保留讲者的犹豫、限定语、问答、个别不雅口语（dragons）、收尾致谢及不确定处。未把校订英文声称为逐字听录。 |
| 中文列 | 忠实口述全译，不是摘要；中拉丁间半角空格；数学与术语按 `terms.tsv` 统一。最终 110 块共约 **7326 英文词、14779 个中文字符（含标点）**。 |
| 证据层级 | 模型全程转写 → 文本层校订与全译 → 20 张高清截图核读 → 对照已有物理/数学知识检查术语。没有逐句复听，也没有请讲者审订，故为 B。 |

## 3. 黑板快照：实际逐张打开的 20 张

下表页号均为官方 PDF 的物理页序（= `pdfimages` 序号 + 2）。`_local/ref/raw/board-NNN.jpg` 是解出的原图，不再入仓。这里只记可辨识的核心文字/公式；破折号残影与不确定的粉笔字不补。

| PDF 页 | 快照 | 实见内容与读法 | 用途 |
|---:|---|---|---|
| 6 | 004 | `STORY STARTS IN D=6`；`FOR A-D-E there is a D=6 SUPERCONFORMAL FIELD THEORY`；`SO(2,6)`、`OSp(2,6|4)`。 | 六维起点、超共形群。 |
| 8 | 006 | 右板：`GEOMETRIC LANGLANDS`；`two properties that are classically incompatible`；`1) ABELIANIZE GET GERBES (2-FORM CONNECTIONS) OF MAXIMAL TORUS`；`2) REDUCE ON A CIRCLE GAUGE FIELDS OF G A-D-E`。 | 两种不相容性质最直接的板书。 |
| 10 | 008 | `M6 = M5 × S_R^1`，标圆周 `2πR`；`I_eff^{M5} = (1/R) ∫ d^5x Tr F^2`。 | 五维有效作用量的逆长度。 |
| 12 | 010 | `F = dA`；`2') TWISTED REDUCTION ON A CIRCLE`；旁有非单链、扭曲相关小字。 | 扭曲约化入口；F=dA。 |
| 14 | 012 | `TWISTED REDUCTION ON A CIRCLE`；`G2`；`SPIN(8)`；`TRIALITY (*)^3=1`；画带 twist 的圆；旁有 simply laced/automorphism 相关注字。 | G2 与 Spin(8) 三元性、阶三扭曲。 |
| 18 | 016 | `"TOPOLOGICAL" FIELD THEORIES / "T-QFT"`；六维 `NONE`；五维 `Spin(5) → Spin(5)` 恒等；四维 `Spin(4)→Spin(5)`。 | Spin(n)→Spin(5) 同态与维度限制。 |
| 20 | 018 | `In dim 4: Spin(4)→Spin(5)`；`Spin(4)=SU(2)×SU(2)`；`3 TQFT's`；下列 `Geometric Langlands`、`VW`、`SW + soft hyper (N=2*)`。 | 三条四维路线。 |
| 28 | 026 | `Underlying SYM S↔R`；`e^2 = R/S`；`e^2 ↔ 1/e^2`；`τ = θ/(2π) + 4πi/e^2`；上下两环面格点图。 | 强弱耦合互换与 τ。 |
| 32 | 030 | 平面平行四边形顶点 `0,1,τ,1+τ`；`τ→−1/τ`；`τ→(aτ+b)/(cτ+d)`，`SL(2,Z)`；带 τ 箭头的环面。 | 环面模变换。 |
| 34 | 032 | 同一环面图的更稳定视角；写 `T²=S_S^1×S_R^1`、`τ=...`、矩阵 `(a b;c d)∈SL(2,Z)`。 | 模群作为对偶对称性；与 p.28 互证。 |
| 40 | 038 | `Classical Geom Langlands`，`ψ=∞ or 0`；右上 `ψ→(aψ+b)/(cψ+d)`；`5 dim one theory`、`4 dim family param by ψ`；`M4=M2×C`；`2d effective theory on M2`；`boundary conditions in 2d "category"`。 | 经典／量子参数与边界条件范畴。 |
| 64 | 062 | `No defect: SL2^Arthur → G∨ principal`；画 `SL2^Arthur → G∨`；底部 `=0`；旁有 `regular Nahm pole` 字样渐出现。 | Arthur SL2、主嵌入、零轨道。 |
| 66 | 064 | 左侧管状曲面 `×0` 下写 `Nahm pole`；下方 `DIRICHLET (Nahm=0)`；旁写 `"FUNCTOR" ON THE CAT. OF BOUNDARY COND.`。 | Nahm 极点与 Dirichlet；函子关键词。 |
| 68 | 066 | 同上更清楚：`(Regular) Nahm pole` 以双向箭头连 `NEUMANN (b.c.) IN GAUGE THEORY`；右下 `Neumann + any 3d QFT w/ G symmetry → SCFT`。 | 正则 Nahm 极点对偶 Neumann；耦合三维 QFT。 |
| 70 | 068 | Neumann 行下写 `Neumann × SCFT w/ G sym` 与 `Neumann × T[G]`；保留 Dirichlet(Nahm=0)。 | 对偶层级开始成形。 |
| 72 | 070 | 左列已列 `Neumann × SCFT w/ G sym`、`Neumann × T[G]`；中列 `T[G]=universal kernel of geom L.`；右列 `DIRICHLET OF G∨ HAS G∨ AS GRP OF GLOBAL SYM`。 | T[G] 的普适核地位与 G∨ 整体对称性。 |
| 74 | 072 | 同左列层级；`T[G]=universal kernel of geom L.`；右板 `DIRICHLET OF G∨ HAS G∨ AS GRP OF GLOBAL SYM`；管壁图；`p: SL2^Arthur→G∨` 及 `what are these in geom L?`。 | 把 T[G]、Dirichlet 与 Arthur 参数放到同一黑板。 |
| 76 | 074 | 更稳定全景：左下 `Neumann × T[G]`；中 `T[G]=universal kernel of geom L`、`Γ[G] G×G∨ global sym`；右下 `We saw G×T∨⊂G×G∨` 与对称的 `T×G∨`；右上 Dirichlet 整体对称性。 | G×G∨ 与显式可见子群。 |
| 78 | 076 | `T[SU(2)]`；`U(1)×2 hyper of charge 1`；`A1`；上方 `U(1)×SU(2)`；两侧保留 Neumann、Dirichlet 与 T[G] 注记；右有 G×T∨⊂G×G∨。 | T[SU(2)] 具体例子与对称性增强线索。 |
| 80 | 078 | 前方较清楚：`DIRICHLET OF G∨ HAS G∨ AS GRP OF GLOBAL SYM`；`T[G] G×G∨ global sym`；下 `We saw G×T∨⊂G×G∨ / T×G∨`；`T[G]=universal kernel of geom L.`；右侧 M4×S1×S1、管状图、`No defect: SL2^Arthur→G∨ principal`、`=0`。 | 报告后段多块板书总览；与 p.64–78 交叉核对。 |

读图说明：

- `G∨` 板书多写成右上标 `G^∨`，部分像 `G^ν` 或花体；依上下文都是与 G 对偶的群，统一录为 G∨。`T∨` 是对偶群的极大环面，不读成别的 T。
- `A1 singularity` 的 1 在下标；`N=2*` 是星号上标。粉笔把 `T[SU(2)]` 的方括号写得近圆括号，统一为标准 T[G] 记号。
- p.64/78 上的 `p` 形记号据同段相邻页与口述读作希腊字母 ρ（幂零轨道／嵌入）；p.78/80 的 `T[G]` 手写成 Γ[G] 状，按上下文与 p.72/74/76 的清晰 T[G] 校读。
- p.64 `SL2^Arthur→G∨` 的 `G∨` 是上标，不是 G 的星号；p.80 最右略有讲者遮挡，不把被挡文字算作已核。
- 不是全部 82 张都逐字转录：20 张用于正文与公式；其余作联系表概览。未列入表的快照不作为逐符号证据。

## 4. 口述英文校订：主要例子与置信度

校订只改明显听错、拼写、标点与口语重整，数学主张以讲者口述为准。下列“A”指高置信度拼写/上下文修复，“B”指需录音再核的语义判读。

| 原 ASR（例） | 校订 | 类别／依据 |
|---|---|---|
| Dinkin diagram | Dynkin diagram | A，标准人名 |
| orthosimplectic / spinners / non-ebellion / gerbs / nonpol | orthosymplectic / spinors / nonabelian / gerbes / Nahm pole | A，术语与音近 |
| SOtota / OSP2,6 slash 4 | `SO(2,6) with a tilde (triality)` / OSp(2,6\|4) | A 结构；讲者临时记号以描述性写法保留，不臆造 LaTeX 符号 |
| Langlands-Giano | Langlands–GNO dual group | B，GNO=Goddard–Nuyts–Olive 是标准对偶群别名；也可能只是连读，主讲记简化称 Langlands 对偶群 |
| Woffer-Witten / n equals 2 star | Vafa–Witten / N=2* | A，物理标准三路线；原句句尾破碎仅保留可确认名称 |
| twisted automorphism（在圆上紧化后） | twisted compactification | B，据紧接着的 “when you make the twisted compactification” 与整体句法；notes 留原词 |
| decategorifying | 保留原词并加引号；“去范畴化” | 讲者口语/可能自纠；不擅改成 decompactifying |
| e²=R/S；theta angle | e²=R/S；θ 角 | 板书 p.28 交叉核实；英文字母大小写统一 |
| geometric line lengths / geometric angular / geometric line ones | geometric Langlands | A，同一术语的反复错听 |
| Kaposin and Salina / Coposin and Salina | Kapustin–Saulina | A，人名与段落上下文；不补论文号 |
| Davida / Davido / David（在此语境） | Davide（Gaiotto） | A，同段与 Davide 合作、其工作；口述只称名 |
| Gukov and me | Gukov and Witten | A，讲者即 Witten |
| Rosansky–Witten / cooling? | Rozansky–Witten | A 标准名；仅保留口述的“变形版本”层级，不推公式 |
| “Nikolai / Nekrasov”类误听 | 本段未见需改写的讲者所指 | 不把 ASR 无关词硬塞入 |
| rho equals zero / rows / regular nonpol | ρ=0 / ρ’s / regular Nahm pole | A，板书 p.64/68 与上下文 |
| circle of vibration | circle fibration | B，纤维化几何与 tip of cigar 上下文；notes 留原词 |
| interviewing on surface C | I meant compactifying on a surface C | B，紧接上一组“compactify on a circle”的自我更正 |
| coolant branch / hypermultiplies | Coulomb branch / hypermultiplets | A，标准术语；板书/上下文 |
| anomaly group（p3-05） | 和乐群（holonomy group） | **B，较不确定**：字面 anomaly 不通，Spin(5) 子群/约化到 Spin(5) 与 holonomy 更合；需回听。讲记正文规避该词，只说扭曲结构依赖圆周分解。 |
| SL2R3 times pi1 → G | SL(2,R)×π1 →（对偶）群 | B：ASR 的 R3 不明；数论 Arthur 参数通常 SL(2,C)，但保留 R；目标群板书写 G∨，口述曾作 G。讲记用示意 (8.2)，不当作正式定理。 |
| simple A's case / hidden U(1) | A 型单群；未硬译 hidden | B：口语残片，notes 标出；对称性增强例子按上下文保留“U(1) 对偶 × SU(2)”增强为“SU(2) 对偶 × SU(2)”的口语表述 |
| g-dole / G dual / T of G / T of SU2 | G∨ / G-dual / T[G] / T[SU(2)] | A，术语统一；`g/t` 大小写据整体对称群规范为 G,T |
| effect of action / fourth dimensional / four man fold / g-theory | effective action / four-dimensional / four-manifold / G-theory | A，音近词与术语 |
| co-evolving ophthalmology | Khovanov homology | **B，最需复核**：与 Jones polynomial、quantum groups 三项并列的标准主题组；原 ASR 音形并不接近，公开校订英文标为据上下文恢复，未称听清 |
| “…worst-involved chiral-logical sequence” 观众提问（p3-33） | **不恢复**，保留 ASR 片段并标听不清 | 无法从上下文确定专名；Witten 回答中“T[G] has G×G∨ symmetry”可懂，故只译可确认句架与回答，不编造问题 |

低风险整理（详见 `_local/translate/part{1..4}_notes.md`，不入库）：去纯填充 so/well/you know、把残句跨块接顺、统一 G₂/Spin(8)/SL(2,Z)/T[G] 排版；保留讲者自谦“I know essentially nothing about …”、保留 “where the dragons live” 的口语，保留最后感谢与“别耽误茶点”。原文 `automorphism group`（p3-26 末）按字面保留但疑为整体对称群；`simple Neumann` 与 `SL(2,R)` 等也在 notes 列入待校，未据常识静默改写。

## 5. 质量结论与下一步复核清单

- ✅ 可确认：底本来自官方 PIRSA；视频时长与流参数、PDF 页数、内嵌截图数量/分辨率已实测；完整 3916 s 音频有连续 ASR；110 块双语与中文全译覆盖 0–3908.62 s，末段后仅余致谢后的安静；术语、时间轴、讲记已互相对账。
- ⚠️ 未达 A 级：没有系统逐句回听对轴，也没有 30 处以上板书逐符号校对；尤其 p3-05 的 holonomy、p3-11 的 SL(2,R) 与目标群、p3-33 的观众提问、p4-10 的 Khovanov 属待复核。$T[G]$ 的整体对称性、显式可见阿贝尔子群、角上手征代数都是报告口述的当时图景，不是本仓补出的证明。
- 建议下一轮（升 A 前）：① 用原始音轨人工回听第 103、106、109 组；② 补查 p3-05 的原声和相邻页面；③ 对 p.28、p.40、p.64–80 的关键公式逐符号回帧并留第二人签名；④ 若公开发布，请有数学物理背景的审校者复核数论侧与 $T[G]$ 段的转述，不与正式论文译文混层。
