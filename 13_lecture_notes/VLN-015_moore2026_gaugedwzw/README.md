# VLN-015 · Gregory Moore · Topological Sector of the Gauged WZW Model

> IAS，2026-11-30，约一小时（00:59:23）的投影幻灯片报告：规范 WZW 模型的拓扑扇区是什么？它与 GKO 陪集理论差在哪里？答案是 **WZW$(G,H,k)\cong$ GKO$(G,H,k)\otimes\!\simeq\,\End(B)$**，其中 $B$ 是 FFRS 代数对象，$\End(B)$ 是交换 Frobenius 代数；$Z$-正则是已证定理，一般紧群对是猜想。
>
> **交付：** 17 页中文讲记 [PDF](notes/VLN-015_规范WZW模型的拓扑扇区_中译讲记_v1.pdf)（源 [main.tex](notes/main.tex)）＋ **69 块英中对照语料** [JSONL](source/VLN-015_en_zh.jsonl)／[三列人读版](source/VLN-015_en_zh.md)／[中文全译稿](source/VLN-015_zh_全译.md)＋ [86 条术语](source/terms.tsv)／[36 段时间轴](source/timeline.jsonl)／[元数据](source/metadata.json)。**质量等级 B（可用待校）**。

## 元数据卡（规程 24 §4 的 14 字段）

| 字段 | 值 |
|---|---|
| `id` | VLN-015（`13_lecture_notes`，幻灯片类单场报告） |
| `题名` | *Topological Sector of the Gauged WZW Model*（规范 WZW 模型的拓扑扇区） |
| `讲者/机构` | Gregory Moore / Rutgers University；与 Eliezer Rabinovici、Ranveer Singh 的合作工作（标题页及幻灯片署名；IAS 视频页题名一致） |
| `场合` | IAS 高等研究院公开视频学术报告（IAS School of Natural Sciences video lecture；`ias.edu/video/topological-sector-gauged-wzw-model`） |
| `日期` | **2026-11-30**（录制/报告日期，标题幻灯片与 IAS 页；不是 2026-12-08 的 B 站上传日） |
| `来源` | Bilibili 用户转载 `BV1z9kozDE2T`（aid 117748088701378，单 P，cid 44266816959）；短链 `https://b23.tv/SYhHf6F`；UP 主「热爱数学的小渣渣」（mid 436609612），上传 2026-12-08 09:32 CST；简介指向 `youtube.com/@videosfromIAS/videos`；原页面 `https://www.ias.edu/video/topological-sector-gauged-wzw-model` |
| `时长` | 00:59:23（B 站页面 3563 s；PyAV 实测视频流 3562.50 s、29.97 fps，音频流 3562.89 s） |
| `讲义规模` | 录像为 **1920$\times$1080 投影幻灯片**（白色 4:3 投屏区 x=240..1679, y=0..1079，右上角讲者小窗），非黑板、非整屏手写；没有公开可下载的对应 deck PDF。每 1 s 指纹扫描得 **284 个画面变化候选**（含逐步显示 build、来回翻页与约 00:50:18–00:51:29 误入 PowerPoint 编辑界面），**284 不是页数**；人工读稳定主题态，不声称逐页转写。配套论文 37 页（arXiv:2608.11308v2）。语料 **69 块**（822 段 large-v3 ASR 原始片段）；主题时间轴 **36 段**；术语 **86 条**；中文讲记 **17 页** |
| `语言` | 音轨英语；讲记与译文中文；英文原文层保留 `en_raw`／`en`／`zh` 三层 |
| `提取日期` | 2026-12-18 |
| `工具链` | requests 调 Bilibili 公开 view/playurl（无登录、无 cookie，取公开 1080p AVC＋AAC）→ PyAV 19.1 → faster-whisper 1.2.1 `large-v3`（CTranslate2 4.9.3，CUDA float16，RTX 3060 Laptop；beam 5，VAD 关，1800 s 分两块，实际 659 s＋619 s）→ 自写 `segment.py`（≥45 s 且句末或硬上限 72 s）→ 逐块轻校英文与中译 → `scan_slides.py`（1 s、阈值 2.0、投屏区灰度指纹）＋人工联系表读图 → 对照 arXiv:2608.11308v2 → XeLaTeX/ctexart 三遍 → `verify_delivery.py` |
| `质量等级` | **B（可用待校，未达 A）**：全程 large-v3（822 段 / 7956 原始词），逐块轻校英文并中译（69 块、约 1.38 万汉字），扫描 284 个画面变化候选并读多数稳定态，主公式与定理、例子对照配套论文；未逐句人工回听，未做 A 级要求的 30 处系统逐符号公式核对 |
| `权利` | Bilibili 公开转载可转写（view API 2026-12-18：`no_reprint=0`、`download=1`、`elec=0`、`pay=0`；未绕付费/登录）。原录像/幻灯片版权归 IAS 与讲者，未见开放许可，原始媒体与截图**不入库**。配套论文 arXiv:2608.11308v2 标 CC BY 4.0（只读核对，不转载原文）。自产讲记、术语、时间轴、脚本按仓内 A 类口径（代码 MIT、自产文本 CC BY 4.0）；引用讲者原话与公式带时间锚点并署名 |
| `复核` | 2026-12-18：`python tools/verify_delivery.py --write-report` → [verification.txt](source/verification.txt)（见下方结果）；XeLaTeX 三遍：0 error、0 Overfull、0 Missing character、0 hyperref warning、21 Underfull（仅版式松紧提示）。关键式对照论文 arXiv:2608.11308v2（式 (2.31)(4.34)–(4.36)(4.39)(5.1)(5.18)、§6）。**仍为 B 级**，引用前回原录像或原文 |

## 这场报告讲了什么

Moore 先声明两个问题：**Q1：规范 WZW 模型 WZW$(G,H;k)$ 的二维拓扑扇区（共形维数零场构成的交换 Frobenius 代数／等价二维 TFT）是什么？Q2：它与 GKO 陪集理论 GKO$(G,H,k)$ 的精确关系是什么？**

报告的结构是“先答案后证明”：

1. **词典与问题。** $G$ 紧、level $k\in H^4(BG;\mathbb Z)$ 给 WZW$(G,k)$；$H<G$ 通过共轭非反常作用，规范且规范场无动能项得 WZW$(G,H;k)$。手征代数是 $V(G,k)$，其子代数 $V(H,\widetilde k)$ 的 commutant 为 $V_{\GKO}$；按讲者定义 GKO 理论是 $V_{\GKO}$ 的**对角模不变** CFT（不是仅用某个环面配分函数定义）。
2. **FFRS 代数对象与 $\End(B)$。** $\MTC(G,k)$、$\MTC(H,\widetilde k)$、$\MTC(G,H,k)$ 为模张量范畴；FFRS/Kapustin–Saulina：存在交换、特殊、对称、haploid Frobenius 代数对象 $B\in\MTC(G,k)\boxtimes_D\MTC(H,\widetilde k)^{\mathrm{rev}}$，其局部 $B$-模范畴 $\cong\MTC(G,H,k)$。讲者的新贡献：$\End(B)$ 自身是交换 Frobenius 代数，因而定义二维 TFT；$Z$-正则时它就是 Q1 的拓扑扇区，且 Q2 为带扭张量积 WZW$(G,H;k)\cong$ GKO$(G,H,k)\otimes\!\simeq\,\End(B)$（不是普通 QFT 张量积）。
3. **$Z$-正则与五条件。** 分支空间 $L(\lambda,\mu)$ 引选择定则、场识别、不动点分解、完备性四难题；$Z$-正则时有五条（分支空间均不可约；选择定则与场识别均来自 simple current 识别群 $G^s_{\mathrm{id}}$ 的作用；$G^s_{\mathrm{id}}$ 在 $\mathcal E$ 上无不动点；$G_k,H_{\widetilde k}$ 均非 $(E_8)_2$）。这时 $\End(B)\cong\mathbb C[Z]$，$Z=Z(G)\cap Z(H)$。
4. **圆上 Hilbert 空间与 $(*)$。** Gauss 律取环路群 $LH$-不变态；$e^2\to\infty$ 极限下有限能量规范不变态化为 WZW Hilbert 空间的 $LH$-不变量。$H,G$ 连通单连通时流算符核只在 $\mu=\widetilde\mu$ 非零、由 Ishibashi 态张成，得
   $$\mathcal H^{\WZW}(G,H,k)(S^1)\cong\bigoplus_{(\lambda,\mu)\in\mathcal E}|L(\lambda,\mu)|^2\otimes\mathbb C|\mu\rangle\!\rangle .\tag{*}$$
5. **定理证明。** $Z$-正则时 GKO 不可约表示 $W_r$ 与 $G^s_{\mathrm{id}}$ 在 $\mathcal E$ 上轨道一一对应；按轨道重写 $(*)$，内层求和化为稳定子群代数 $\mathbb C[G^s_{\mathrm{id}}]=\mathbb C[Z]\cong\End(B)$。写 $\mathcal H^{\WZW}\cong\oplus_r|W_r|^2\otimes M_r$：所有 $M_r\cong\End(B)$ 仅为向量空间同构；真空模 $r=1$ 是交换 Frobenius 代数同构；$r\ne1$ 是秩 1 自由 $\End(B)$-模。$k=1$ Ising（$c=1/2$）给显式检验（论文 (4.39)）。
6. **猜想、推广、应用。** 猜想对任意紧群对 $H<G$ 成立；$H$ 连通非单连通（$H=\widetilde H/Z_H$）时分阶段对 $L\widetilde H$ 与 $\pi_0(LH)=Z_H$ 施 Gauss 律，公式只在 $Z_H$ 对优势整权无不动点时简单；Maverick $SU(3)_2/SO(3)_8$（GKO VOA 六个不可约表示、MTC 四个单对象、$\dim\End(\mathcal B)=2$）等例被检验。展望 0/1-形式对称性、二维 YM＋Majorana 费米子的非阿贝尔玻色化、非紧群与 Witten 的 $SL(2,\mathbb R)/U(1)$ 弦黑洞。
7. **问答。** large level 是否半经典？讲者怀疑，认为非 $Z$-正则现象是高度量子现象；局域 $B$-模、规范非可逆对称性、凝聚非阿贝尔任意子是同一 MTC 语言；尝试 quiche/sandwich 图像推导却得到反方向；并坦言带扭张量积 **$\otimes\!\simeq$ 作为向量空间是张量积、作为代数不是，他并不真正理解**。

完整公式、时间锚点、引文与整理者按见 17 页 PDF。

## 产物清单

| 路径 | 内容 |
|---|---|
| [notes/VLN-015_规范WZW模型的拓扑扇区_中译讲记_v1.pdf](notes/VLN-015_规范WZW模型的拓扑扇区_中译讲记_v1.pdf) | **主交付**：17 页中文讲记（XeLaTeX/ctexart 三遍，A4，2026-12-18 v1.0）；与 `main.tex` 同步 |
| [notes/main.tex](notes/main.tex) | 讲记源：封面元数据、目录、7 节正文（导读／论证线／主题小节 8 个／讲者留下的问题／术语与记号／36 行时间轴长表／方法与可信度），205 个去重 `\tv{hh:mm:ss}` 真视频锚点 |
| [source/VLN-015_en_zh.jsonl](source/VLN-015_en_zh.jsonl) | **69 行**机器可读三层语料：`id,t_start,t_end,frame,en_raw,en,zh,asr_segments,source_tier`；`en_raw` 为未改 ASR，`en` 为轻校英文，`zh` 为中译 |
| [source/VLN-015_en_zh.md](source/VLN-015_en_zh.md) | 同一语料三列人读版（每块时间、ASR 未校、轻校英文、中文） |
| [source/VLN-015_zh_全译.md](source/VLN-015_zh_全译.md) | 按时间顺序的连续中文全译稿（含口语、问答与 ASR 不确定提示） |
| [source/timeline.jsonl](source/timeline.jsonl) | **36 段**主题时间轴（字段 `seq,t0,t1,t0_str,t1_str,kind,title,gist,cite`），连续覆盖 0–3563 s |
| [source/terms.tsv](source/terms.tsv) | **86 条**四列术语（英文／中文／仓内术语号或本条目新增／说明），引用的 29 个 TERM 号均在仓内 `01_corpus_zh/数语规范/TERMS.tsv` 存在 |
| [source/metadata.json](source/metadata.json) | 权威元数据、来源链、日期依据、ASR/幻灯片/统计、XeLaTeX 与核验状态 |
| [source/review_notes.md](source/review_notes.md) | **复核记录**：来源核对、读屏稳定态摘要表（sNNN/时刻）、ASR 陷阱、与 arXiv:2608.11308v2 的公式逐条对照、可信度边界 |
| [source/verification.txt](source/verification.txt) | 交付闸门原样输出（`PASS` 检查数见文末） |
| [tools/](tools/) | `paths.py`、`fetch.py`（公开 DASH 取流）、`asr.py`、`segment.py`、`scan_slides.py`、`grab.py`、`verify_delivery.py` 与 [tools/README.md](tools/README.md)；全部相对路径、无本机绝对路径 |
| `.gitignore` | 排除 `_local/`（媒体、帧、ASR 草稿、论文 PDF、工作中间件）与 LaTeX/Python 中间产物 |

`_local/`（不入库，可由 `tools/` 重建）留有：公开 1080p `video.m4s`、`audio.m4s`、原始 `v3.json/.srt`、扫描候选帧与末段核读帧（`frames/slides/`、`frames/endcheck/`）、论文 arXiv:2608.11308v2 PDF 与文本、工作 JSONL。原文不发布；原视频/幻灯片/论文均不转载。

## 交付校验（2026-12-18）

- `python tools/verify_delivery.py --write-report` → **RESULT: PASS (86 checks)**（原样输出见 [source/verification.txt](source/verification.txt)）。检查：metadata 关键字段、source/bvid/cid/日期/B 级；69 块唯一 id、时间有序无重叠、frame 在区间、`en_raw/en/zh` 分层非空、ASR 段合计 822、首块 0 s、尾块 3558.86 s（视频 3563 s）、块间最大空档 5.52 s；时间轴 36 行字段/cite/连续 0–3563；terms 86 条四列且 TERM 号存在；`main.tex` 完整、7 节正文顺序＋封面元数据、8 个主题小节每节有设问/收尾、205 个去重真视频锚点全部在块内、`(*)` 存在、无 TODO/占位；PDF 17 页、magic/EOF；XeLaTeX 0 error/Overfull/缺字/hyperref warning；工具齐全且无本机绝对路径；`.gitignore` 正确；必需产物存在。
- 视觉复核：用 `latex_look` 渲染并查看第 1 页封面/元数据、第 3 页导读、第 10 页公式页、第 13 页术语与时间轴起、第 14 页长表；中文、公式、长表无溢出、无缺字。
- **未做**：逐句人工回听；30 处系统逐符号公式抽核（所以不封 A）；未主张逐页幻灯片转写（无可发布 deck）。

## 已经知道的口径与边界（引用前请读）

1. **不是讲者审定的逐字稿，也不是论文中译。** 讲记从录像与投影幻灯片整理；`[t=hh:mm:ss]` 是 Bilibili 视频真实时间；论文式号是整理者对照 arXiv:2608.11308v2 的校注。方括号式号与补全的 Ising (4.39)、Maverick (5.18) 已注明“整理者按／论文式”；口播未念全公式之处不冒充原话。
2. **幻灯片类，但无公开 deck。** 录像为 1920×1080 投影幻灯片＋右上角讲者小窗；`scan_slides.py` 1 s 采样 284 个变化候选，含逐步显示 build、来回翻页与约 00:50:18–00:51:29 的 PowerPoint 编辑/浏览界面误入；**284 不是页数**。人工只读稳定主题态的代表帧，不逐页逐符号 OCR；关键公式对照论文。代表帧、截图、原视频不入库。
3. **ASR 质量。** large-v3 共得 822 段（7956 词），分两块 1800 s，墙钟 659 s＋619 s（GPU 共享环境）。`en_raw` 保留原始误听，如 Wess–Zumino→Vesemino、End(B)→NB/N of B、Ostrik→Ostrich、Fröhlich–Fuchs–Runkel–Schweigert 人名碎裂、GKO VOA→GKOVOA、WZW(G,H;k)→gauge WZW3、Ishibashi→ishipashi、quiche→Kish、⊗~→tensor tilde；`en` 只作透明轻校（专名、术语、少量明显重复），`zh` 为逐块中译。问答 00:50:18–00:59:23 的 `quiche/sandwich`、`trans-Simons/Turaev–Simons`、`GMO-G/G/G` 等 ASR 严重不清，讲记用概括与〔ASR 多处不清，待核〕并保留“也许／我不知道”，未把猜测当定理。
4. **B 级。** 未逐句人工回听；未做 30 处系统逐符号公式核对。ASR 时间戳是模型输出，非人工强制对齐，句界可能有一两秒差；引用的 [t=] 都在对应块区间内，但引用大公式前请回原录像或论文原文。术语、公式若与原文冲突，以原文为准。
5. **元数据。** 录制日 2026-11-30 来自标题幻灯片与 IAS 页题名（IAS 页面直接 fetch 遇 403，题名与机构由公开搜索索引＋幻灯片确认；日期以幻灯片为准）；B 站上传 2026-12-08 09:32 CST。报告为与 Eliezer Rabinovici、Ranveer Singh 合作；配套论文 v1 2026-08-11、v2 2026-10-06，37 页，CERN-TH-2026-153，CC BY 4.0；讲者提到更长手稿仍在准备。
6. **许可与红线。** Bilibili 公开转载可转写不等于开放许可；录像是 IAS 原视频的用户转载，版权归原作者/校方。原视频、音频、帧、截图、未校 ASR、论文 PDF 只在本地 `_local/`；仓内仅自写中文、术语、时间轴、校译与脚本，讲者原话与公式带时间戳并署名。若权利人要求调整，按 `04_playbook/24_视频讲义提取与笔记规范_v1.md` §9 处理。

## 复现

见 [tools/README.md](tools/README.md)。命令概览（在本条目目录下）：`python tools/fetch.py --audio-only` → `python tools/fetch.py --max-height 1080` → `VLN_MODEL=<large-v3目录> python tools/asr.py 1800` → `python tools/segment.py 45 72` →（编辑轻校/中译，写 `source/VLN-015_en_zh.jsonl` 等）→ `python tools/scan_slides.py` → `cd notes && xelatex …×3` → `python tools/verify_delivery.py --write-report`。模型权重、视频、音频、抽帧、原始 ASR、论文 PDF 均不入库。

## 引用与权利

> Gregory Moore, *Topological Sector of the Gauged WZW Model*, IAS, 2026-11-30（与 Eliezer Rabinovici、Ranveer Singh 的合作工作）。中文讲记与英中对照语料：数译仓库 **VLN-015**（v1.0，2026-12-18，B 级可用待校；转录自 Bilibili `BV1z9kozDE2T` 公开转载）。配套论文：G. W. Moore, E. Rabinovici, R. K. Singh, *A Comment On Topological Degeneracy In Gauged WZW Models*, arXiv:2608.11308v2 (2026), CC BY 4.0。

本条目属 `13_lecture_notes` 视频语料实验（测试项目）。自产中文叙述、术语、时间轴、脚本按仓内 A 类口径（代码 MIT、自产文本 CC BY 4.0）；讲者原话、公式、幻灯片内容与配套论文内容权利归原作者，引用均带时间/公式锚点；原始媒体与论文 PDF 不转载。
