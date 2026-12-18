# BLK-008 · Andrew Neitzke · BPS geometry（Les Houches 2024，四讲）

> **交付：** 44 页中文视频讲记 [PDF](notes/BLK-008_BPS几何_四讲视频讲记_v1.pdf)（源 [main.tex](notes/main.tex)，XeLaTeX 三遍）＋ **442 块英中对照语料** [合并 JSONL](source/BLK-008_en_zh.jsonl)／[连续中文全译稿](source/BLK-008_zh_全译.md)＋ [143 条术语](source/terms.tsv)／[102 段时间轴](source/timeline.jsonl)／[元数据](source/metadata.json)。**质量等级 B（可用待校）**。
>
> 四讲均为实体黑板（`BLK-` 黑板类，规程 `04_playbook/24_视频讲义提取与笔记规范_v1.md` §1.1）；同一份官方 preliminary notes 的仓内中译注本是 **SY01-50**，本条目只读它作术语与公式参照，不重译、不改动。

## 元数据卡（规程 24 §4）

| 字段 | 值 |
|---|---|
| `id` | BLK-008（一个条目含 p01–p04 四讲；`13_lecture_notes` 黑板系列） |
| 题名 | *BPS geometry*（BPS 几何：Les Houches 2024 四讲） |
| 讲者/机构 | Andrew Neitzke / Yale University（不是同一暑校的 Nikita Nekrasov；B 站简介署名 Lecturer: A. Neitzke，官方 week3 日程与 notes 作者一致） |
| 场合 | Les Houches 2024 Summer School *Quantum Geometry: Mathematical Methods for Gravity, Gauge Theories and Non-Perturbative Physics*，Week 3: Gauge Theories，École de Physique des Houches, France |
| 日期 | 录制日 2024-08-13、08-14、08-15、08-16（官方 `week3.html`：Week 3 为 12–16 Aug 2024；Neitzke 周二至周四 11:00–12:30、周五 09:00–10:30）。B 站上传日 2026-02-07（不是录制日期） |
| 来源 | Bilibili 公开转载 `BV1L1FxzmEhX` p1–p4；短链 `https://b23.tv/2gUm88y` 302 到该视频 `p=2`，按整系列全收四讲；UP 主 Magellanic\_Cloud。原始录像页（简介给出）：`videos.univ-grenoble-alpes.fr` Les Houches 2024 Summer School 条目。官方讲义：`https://houches24.github.io/notes/Neitzke.pdf`（*BPS geometry*, Preliminary notes, 2024-08-16, 18 页，sha256 `36684d6e3d96016e39251e276f49230e6d409cfcbc6b720f61120a51837d8a41`） |
| 时长 | 06:23:24（23004 s）：p01 01:36:47／5807 s；p02 01:34:34／5674 s；p03 01:33:54／5634 s；p04 01:38:09／5889 s |
| 讲义规模 | 官方 preliminary notes 18 页（PDF 页 1–18，非逐页对应录像）；无投屏 deck。录像分块 **442 块**（115/110/104/113），主题时间轴 **102 段**（22/24/26/30），官方小节锚点覆盖 §1.1–1.6、§2.1–2.3、§3.1–3.3（另 p03 末段预告锚到 §4.2）、§4.1–4.6；中文讲记 **44 页**（p01 第 4–12 页，p02 第 13–22 页，p03 第 23–32 页，p04 第 33–44 页；前 3 页为封面、说明、目录） |
| 语言 | 音轨英语；语料保留 en\_raw（未校 ASR）／en（轻校英文）／zh（中译）；讲记为中文，公式照讲者记法 |
| 提取日期 | 2026-12-18 |
| 工具链 | requests 调 Bilibili 公开 view/playurl API（无登录、无 cookie、公开 720p DASH AVC + m4a）→ PyAV 19.1 解码／抽帧 → faster-whisper 1.2.1 `large-v3`（CTranslate2 4.9.3，CUDA float16，beam 5，语言 en，VAD 关，1800 s 分块）→ 长度＋静音切块 → 逐块校订英译与中译 → 官方 notes／SY01-50 小节对齐与术语核对 → XeLaTeX + ctexart 三遍 → `verify_delivery.py` |
| 质量等级 | **B（可用待校，未达 A）**：全程 large-v3 转写（4781 段 ASR），逐块校订英译与中译，四讲各 8 张探针帧定形并读代表帧；未逐句人工回听，未做 A 级要求的 30 处系统逐符号公式核对 |
| 权利 | B 站公开可转写（view API 2026-12-18：rights.no\_reprint=0、download=1、elec=0、pay=0）；未绕付费或登录。官方原始录像版权归原作者/校方，未见开放许可，本仓不转载原始媒体。自产讲记、术语、时间轴、脚本按仓内 A 类口径（代码 MIT、自产文本 CC BY 4.0）；讲者原话与公式带时间戳并署名 Andrew Neitzke。视频、音频、原始帧、官方讲义 PDF、模型权重、未校 ASR 草稿只在 gitignore 的 `_local/` |
| 复核 | 2026-12-18：`python tools/verify_delivery.py --require-complete --write-report` → **PASS 202 checks**（见 [verification.txt](source/verification.txt)）；XeLaTeX 0 error／0 Overfull／0 缺字／0 undefined；但全套材料仍为 B 级，引用前回原录像或官方 notes 核对 |

## 四讲在讲什么

这四讲把“BPS 指数”从一组可数的不变量，解释成穿墙公式的代数、线缺陷的物理与超凯勒几何的坐标。完整论证、公式、时间锚点与术语见 44 页 PDF；下面只是路线图。

1. **p01 · BPS 态与 Coulomb 分支**（2024-08-13）：四类输入（纯非阿贝尔紧单群、纯阿贝尔、class S 的 Riemann 面＋ADE、完备非紧 Calabi–Yau）给出四件输出：Coulomb 分支 $\mathcal B$、带斜配对 $\langle\cdot,\cdot\rangle$ 的电荷格局部系统 $\Gamma$、中心荷同态 $Z:\Gamma\to\mathbb C$、分段常值且满足穿墙公式的整数 BPS 指数 $\Omega(\gamma;u)$。以纯 $SU(2)$ 的 Seiberg–Witten 椭圆曲线和 $A_1$ 型 class S 的亚纯二次微分 $\varphi_2$、谱曲线二重覆叠为主线；讨论电磁对偶单值变换、DSZ 配对、Hilbert 空间按电荷分次、$Z_\gamma=\oint_\gamma\lambda$，最后问答谈完备性、标度极限与四维场论。
2. **p02 · BPS 态与 BPS 指数**（2024-08-14）：先讲紧流形上的婴儿模型（$L^2$ 微分形式、Lie 超代数 $\mathcal S$、短表示 $V_0^0/V_0^1$ 与长表示），把带符号指标 $\chi=\#V_0^0-\#V_0^1$ 类比成 Euler 示性数；再进入四维 $\mathcal N=2$ 超代数、小代数、BPS 界 $M\ge|Z|$、短/长多重态与第二螺旋度超迹 $\Omega$。随后用谱网络（鞍连接、闭环环域及其权）计算 $A_1$ class S 的 BPS 指数，并播放 $z^3+z$、$z^3-1$、纯 $SU(2)$ 小 $u$ 与大 $u$ 等软件动画（p02 末段为画中画）。
3. **p03 · 评注、穿墙与穿墙公式**（2024-08-15）：先比较 Nekrasov／Bridgeland 稳定性空间／Gukov 的 Borel 求和视角；说明朴素形变不变性为何在边际稳定墙失效。由 Denef–Moore 到 Kontsevich–Soibelman：代数 $\mathcal A_u$ 与自同构 $\mathcal K_\gamma$，绕参数空间回路的有序乘积为恒等；例 3.2 的内积 1 五边形恒等式、例 3.3 内积 2 的无穷乘积环域与 $\Omega=-2$ 的起源、纯 $SU(2)$ 单墙的 $-2$、精确公式与量子化猜想；末段预告第 4 讲半 BPS 线缺陷。
4. **p04 · 线缺陷、UV-IR 映射与扭量空间**（2024-08-16）：先列纯 $SU(2)$ 中 BPS 指数的至少六种几何化身（单极子、鞍连接与闭圈、特殊拉格朗日圆盘/柱面、三维闭链、2-Kronecker 箭图稳定表示上同调、分裂吸引子流）。对 $|\zeta|=1$ 引入半 BPS 子代数 $\mathcal S_\zeta$：UV 线缺陷代数 $\mathcal A_\zeta$、IR 代数 $\mathcal A^{\mathrm{IR}}_{u,\zeta}$ 与 UV–IR 映射 $\mathbf{RG}_{u,\zeta}$，其系数即 framed BPS 指数 $\overline\Omega$。近墙核–晕 Fock 图像给出穿墙公式的物理说明与单值性论证。后半把四维理论放在 $\mathbb R^3\times S^1$：三维 $\mathcal N=4$ sigma 模型的超凯勒目标空间、半平坦度量 $g^{sf}$ 与 $O(e^{-RM})$ 的 BPS 修正、Hitchin 度量检验；最后把半 BPS 线缺陷绕空间圆得到全纯函数 $F_L=\sum\overline\Omega\,\mathcal X_\gamma$，引出全纯辛形式族 $\Omega_\zeta$ 的 Darboux 坐标、墙跳变、$\zeta\to0$ 周期渐近与散场问答（非阿贝尔 Hodge、量子化与 Bonahon–Wong 量子迹、Fei Yan 合作、WKB 渐近）。

## 分讲进度与规模

| 分讲 | 录制日期 | 时长 | cid | 板块/主题 | 块数 | ASR 段 | 纠错条数 | 时间轴 | 唯一时间锚点 | 状态 | 产物 |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---|---|
| p01 | 2024-08-13 | 01:36:47 | 35894004711 | 实体黑板 | 115 | 1159 | 60 | 22 | 102 | **完成**（B） | [source/p01](source/p01/) · [notes/lectures/p01.tex](notes/lectures/p01.tex) |
| p02 | 2024-08-14 | 01:34:34 | 35894067762 | 黑板为主；约 1:26:40 起画中画谱网络动画 | 110 | 1210 | 51 | 24 | 91 | **完成**（B） | [source/p02](source/p02/) · [notes/lectures/p02.tex](notes/lectures/p02.tex) |
| p03 | 2024-08-15 | 01:33:54 | 35894069801 | 实体黑板；末段 1:22:13 起预告第 4 讲 | 104 | 1225 | 58 | 26 | 94 | **完成**（B） | [source/p03](source/p03/) · [notes/lectures/p03.tex](notes/lectures/p03.tex) |
| p04 | 2024-08-16 | 01:38:09 | 35894133136 | 实体黑板 | 113 | 1187 | 60 | 30 | 105 | **完成**（B） | [source/p04](source/p04/) · [notes/lectures/p04.tex](notes/lectures/p04.tex) |
| **合计** | — | **06:23:24** | — | — | **442** | **4781** | **229** | **102** | — | — | — |

每讲 `source/pNN/` 五件：`BLK-008_pNN_en_zh.jsonl`（机器可读，含 `id,part,t_start,t_end,frame,en_raw,en,zh,asr_segments,source_tier,section,page,kind,confidence,anchor_note`）、`_en_zh.md`（人读三列）、`_fixes.tsv`（`id\tasr_raw\tcorrected\treason`，真 TAB）、`_notes_map.md`（官方小节↔块）、`_timeline.jsonl`（主题级时间轴，含 `seq,part,t0,t1,t0_str,t1_str,kind,title,gist,cite`）。顶层 `source/timeline.jsonl` 另加 `seq_local,t0_global,t1_global` 等系列级字段。

## 产物清单

| 路径 | 内容 |
|---|---|
| [书单.md](书单.md) | **阅读单**：官方 notes 的 12 条参考文献照录＋按四讲分阶段的最短路线、补充书单与仓内配套资源（2026-12-18） |
| [notes/BLK-008_BPS几何_四讲视频讲记_v1.pdf](notes/BLK-008_BPS几何_四讲视频讲记_v1.pdf) | **主交付**：44 页中文讲记（XeLaTeX/ctexart 三遍，2026-12-18，v1.0）；与 `main.tex` 同步 |
| [notes/main.tex](notes/main.tex) | 讲记总源：封面元数据、说明、目录、`\input{lectures/p01..p04.tex}`；每讲固定八节（元数据摘要／导读／论证线／主题小节／讲者留下的问题／术语与记号／时间轴／方法与可信度） |
| `notes/lectures/p0N.tex` | 四讲正文（已展开的数据表；p01 7 个主题小节，p02 8，p03 8，p04 8） |
| [source/BLK-008_en_zh.jsonl](source/BLK-008_en_zh.jsonl) | **442 行**系列合并英中对照（带 `global_index,global_t_start,global_t_end`），三列原文分层 `en_raw`／`en`／`zh` |
| [source/BLK-008_zh_全译.md](source/BLK-008_zh_全译.md) | 按四讲与时间顺序连续排列的中文全译稿（含口语与问答） |
| [source/timeline.jsonl](source/timeline.jsonl) | 102 段主题时间轴（四讲 22/24/26/30，全局连续覆盖 0–23004 s） |
| [source/terms.tsv](source/terms.tsv) | 143 条四列术语（英文／中文／仓内术语号或依据／说明），32 个引用的 TERM 号均在仓内 `01_corpus_zh/数语规范/TERMS.tsv` 存在 |
| [source/metadata.json](source/metadata.json) | 权威元数据、来源链与日期依据、许可、逐块统计、ASR 配置、XeLaTeX 汇总 |
| [source/verification.txt](source/verification.txt) | 交付闸门原样输出：**RESULT: PASS (202 checks)** |
| [tools/](tools/) | 13 个 Python 脚本 + [tools/README.md](tools/README.md)：`fetch.py`（公开 DASH 取流）、`probe_frames.py`、`grab.py`、`asr.py`、`segment.py`、`make_batches.py`、`merge_translation.py`、`align.py`、`build_notes.py`、`compile_pdf.py`、`build_aggregate.py`、`verify_delivery.py`、`paths.py`；脚本无本机绝对路径，路径由 `paths.py` 推导 |
| `.gitignore` | 排除 `_local/`（媒体、帧、未校 ASR、官方 PDF、模型、模板备份）与 LaTeX 中间文件 |

`_local/`（不入库，可由 `tools/` 重建）留有：四讲音视频 DASH、原始 `v3.json/.srt`、四讲各 8 张探针帧与 p02 末段加抽帧、442 张代表帧、官方 PDF、工作模板与分批判定中间件。

## 交付校验（2026-12-18）

- 自检：`verify_delivery.py --require-complete --write-report` → **PASS (202 checks)**。检查含：四讲 metadata/cid/时长；每讲块数、唯一 id、时间有序无重叠、frame 落在块内、静音缺口 ≤35 s；`en_raw/en/zh` 分层非空；`section/page/kind/confidence` 合法且覆盖官方小节；时间轴字段/字符串/cite/首尾连续；notes_map、fixes（≥20 条、四列、id 有效）；每讲八节顺序固定、主题小节 4–8、每节有设问与收尾、≥30 个真实时间锚点且落在转写块区间内（p01–p04 唯一锚点 102/91/94/105，p04 达 105）；`[p=N]` 在官方 1–18 页；terms 4 列 143 条且 TERM 号存在；`main.tex` 完整且有四讲；PDF magic/EOF、44 页≥4×8；XeLaTeX 0 error／0 Overfull／0 缺字／0 undefined；无本机绝对路径；`_local/` 未被 git 跟踪。
- 编译：`python tools/compile_pdf.py --passes 3` → 44 页，errors 0，overfull 0，missing\_characters 0，undefined 0（underfull 70 为排版松紧提示）。
- 视觉复核：`latex_look` 渲染封面/目录页、第 1 讲讲记、第 4 讲起始页与时间轴/末页，检查中文、公式、长表无溢出、无缺字（详见 `_local/work/` 与本次交接记录，不入库）。
- **未做**：逐句人工回听、30 处系统逐符号公式抽核；因此不升 A。

## 已经知道的口径与边界（引用前请读）

1. **不是讲义 PDF 的再译，也不是讲者审定的逐字稿。** 官方 preliminary notes（18 页，2024-08-16）是综述性预印稿，与录像不是逐页对应；`[p=N]` 只指官方 PDF 页（本条目已把 SY01-50 的印刷页换算为 PDF 页）；`[t=hh:mm:ss]` 指各 Bilibili 分 P 内部真实录像时间，每讲从 00:00:00 起算。
2. **黑板形态、无投屏 deck。** 四讲各 8 张探针帧判为实体黑板（1280×720 AVC 公开 720p）；p02 约自 t≈1:26:40 起为画中画，右侧叠加软件谱网络动画窗口，仍按 BLK 记，动画段以口述与官方 notes 为准，不据动画猜公式。公式来自口述转写＋官方 notes／SY01-50 交叉核对，不是对每帧板书逐字 OCR；未逐句回听，**B 级**，引用前回原视频。
3. **ASR 分层。** `en_raw` 保留 large-v3 原始误听（如 Seiberg–Witten→cyborg and Whitman、monodromy→monitor me、Kontsevich–Soibelman→Kinsevich and Soibleman 等），不冒充讲稿；`en` 为轻校可读英文，`zh` 为中文翻译。`fixes.tsv` 逐讲 60/51/58/60 条实质纠错，保留原→改→理由。含〔?〕不确定标记的块 6/7/9/13（合计 35）。
4. **官方 notes 本身是 preliminary。** 有编辑占位（§4.1 `[fig]`，p16 关于“为何是 Darboux 坐标？／class S 情形”的 `[explain...]`，p17 `[also theorems about asymptotics...]`），例 4.4 停在 “path lifting…” 未成句；p11 把 $\mathcal A_u$ 排作 field；p14 指标式省写 ζ、p15 晕荷与录像总荷记号冲突。本注用“官方讲义原文 [p=N]”“原文如此”标明，不静默改写；凡是仅据预印稿的公式（实条件、积分方程、Ω 端点式）与录像口述分开。
5. **伴行译本 SY01-50 只读。** 仓内 `08_source_code/SY01-50_BPS几何（Les Houches 2024）` 是同一官方 notes 的中译注本（成品 19 页＝封面 1＋印刷页 18；印刷页＝PDF 页−1）。它登记 Q-32：底本 p9 顶部三行未译（其疑点清单记已补入 ch02 末，README 仍标待补，宜请维护者复核）。本条目只用它的术语、公式、结构作参照，不改 SY01-50，不把它当独立验证，也不把它的页码当录像页码。
6. **术语与记号照录。** 讲者记法保留（如 $\mathcal B_{\mathrm{reg}}$、$\mathcal A^{\mathrm{IR}}_{u,\zeta}$、$\overline{\Omega}$、$\mathcal X_\gamma$、$\zeta$、$I_\zeta$、$\Omega_\zeta$）；口述与官方排印不一致时分别标明。讲者明言不确定/猜想/“在许多例子中”“但愿总是”等限定均保留，不升级为定理；听不清用〔?〕。
7. **日期与来源。** 录制日取官方 week3 日程 2024-08-13 至 08-16；B 站 UP 主 Magellanic\_Cloud 上传于 2026-02-07（用户转载），短链 `b23.tv/2gUm88y` 落点是 `p=2`，本条目按整系列取 p1–p4。官方原始录像页见元数据 `original_recording_page_in_description`；未见开放许可，原始媒体不入库。
8. **复现环境。** 工具按条目目录运行，路径自 `tools/paths.py` 推导，无本机绝对路径。本机 `_local/work/pXX_notes_template.tex` 是未展开的正文模板（gitignore）；干净 clone 没有 `_local` 时，`notes/lectures/pXX.tex` 已是展开后的源，直接改它并重编译即可（`build_notes.py` 对已展开文件幂等）；如在本工作副本重跑 `build_notes.py`，它优先读 `_local/work` 模板，改正文须同步改模板或删备份。命令见 [tools/README.md](tools/README.md)。
9. **仓级闸门。** 本条目产物只落在 `13_lecture_notes/BLK-008_*`、队列 TSV 与栏目索引；不进入 `08_source_code`/`01_corpus_zh`/`datasets`。提交前按仓库 README 跑 `make_stats.py --check`、`tools/check_numbers.py`、`build_manifest.py`、`tools/check_manifest.py`，只解自己的冲突，不清理他人未提交改动。

## 引用

> Andrew Neitzke, *BPS geometry*, Les Houches 2024 Summer School（Week 3: Gauge Theories），2024-08-13 至 2024-08-16，四讲。整理讲记与英中对照语料：数译仓库 **BLK-008**（v1.0，2026-12-18，B 级可用待校；转录自 Bilibili `BV1L1FxzmEhX` p1–p4 公开转载；官方 preliminary notes 2024-08-16，18 页）。

本条目属 `13_lecture_notes` 视频语料实验（测试项目）；自产中文叙述、术语、时间轴、脚本按仓内 A 类口径（代码 MIT、自产文本 CC BY 4.0）；讲者原话、公式与官方 notes 内容权利归 Andrew Neitzke／原出版方，引用均带时间/页码锚点。若权利人提出调整，按 `04_playbook/24_视频讲义提取与笔记规范_v1.md` §9 处理。
