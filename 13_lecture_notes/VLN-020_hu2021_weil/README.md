# VLN-020 · 胡昊宇 · 韦伊猜想与平展上同调

> **从素数到有限域上的点数。** 南京大学本科生论坛教师系列第 13 讲，2021-06-02。约 99 分钟，沿“Riemann ζ 函数 → 品种 ζ 函数与 Weil 三问 → 平展上同调 → Lefschetz 迹公式与 Poincaré 对偶 → Deligne 的权与关键定理 → 后续版图”讲完一场本科入门导论。它不是只列名词的科普秀：前半把为什么需要上同调、Euler 乘积怎样变成点计数生成函数讲到可运算，后半给出 Weil I/II 的精确结论与证明分工，同时老师多次坦白哪些定义只是“very vague”、哪些最新方向只能点到为止。
>
> **首篇科普导论。** 本条按画面形态仍是投影幻灯片类 `VLN-`（编号接续，不另造前缀）；在栏内作为第一篇 **科普导论／本科生入门讲座** 入选，内容深度定位在“有分量的综述性导论”。入门定位不改变证据标准：**质量等级 B（可用待校，未达 A）**。
>
> **交付：** 18 页中文讲记 [PDF](notes/VLN-020_韦伊猜想与平展上同调_中文讲记_v1.pdf)（源 [main.tex](notes/main.tex)）＋ **28 块**中文讲授要点语料 [JSONL](source/VLN-020_zh.jsonl)／[人读版](source/VLN-020_zh.md)（每块同时保留未改 `zh_raw` 与整理者校订 `zh`）＋ [59 条术语](source/terms.tsv)／[28 段主题时间轴](source/timeline.jsonl)／[137 行投屏状态表](source/slides_shown.tsv)／[校订与边界笔记](source/review_notes.md)。

## 元数据卡（规程 24 §4 的 14 字段）

| 字段 | 值 |
|---|---|
| `id` | VLN-020（目录 `VLN-020_hu2021_weil`；投影幻灯片类 VLN；栏内首篇“科普导论”） |
| `题名` | Weil conjectures and étale cohomology（韦伊猜想与平展上同调） |
| `讲者/机构` | 胡昊宇（Haoyu Hu）/ 南京大学数学系；校方官方回放页署“副教授” |
| `场合` | 南京大学数学系本科生论坛·教师系列第 13 讲（2020–2021 春季学期） |
| `日期` | **2021-06-02（周三）16:00–17:30**。官方 PPT 封面印 June 2, 2021；PDF Info `creationDate=D:20210602152451+08'00'`、author `Haoyu Hu`；校方回放页发布于 2021-06-05，活动预告／学期总结给出 6 月 2 日 16:00–17:30。B 站上传 2021-07-31 是上传日，不是报告日 |
| `来源` | 用户短链 `https://b23.tv/VeyWtna` → Bilibili 官方账号 **NJU本科生论坛** `BV17M4y1N7tc`（aid 932010224），2 P：p01 cid 380136797，p02 cid 380155098。校方回放页同时嵌两段回放并附官方 PPT：<https://math.nju.edu.cn/xsbg/bkslt/20240322/i262317.html>；附件直链记录于 `source/metadata.json` |
| `时长` | B 站分 P 页码 00:54:38 + 00:44:34 = **01:39:12**（5952 s）；PyAV 实测音轨 3277.024 + 2673.684 = 5950.708 s，视频 3273.325 + 2666.754 = 5940.079 s。每段本地时间从 00:00:00 计 |
| `讲义规模` | 官方附件 Beamer PDF **90 个物理页**（39 个逻辑页框，含逐步显示叠层）；0.5 s 抽帧逐页相关匹配 + 人工复核：录屏覆盖 **89 个不同 PDF 渲染页**（p37/p38 完全相同，按 p37 计），**134 个投屏状态**（含回翻、快进、重讲），**3 段非幻灯片间隙**。原页图不入库 |
| `语言` | 幻灯片英语（少量法语、德语文献名）；讲解中文普通话；本稿中文，无英译中冒充逐字稿；英文层保留 ASR 英文／拼音转写混出现象 |
| `提取日期` | 2026-12-21 |
| `工具链` | requests 取公开 Bilibili view/playurl 与校方页面/附件 → PyAV 解码；faster-whisper large-v3（CTranslate2，CUDA float16，VAD，最终 300 s 分块、beam 1、单温度 greedy）→ 原始逐段 JSON/SRT；官方 PDF 灰度渲染 × 2160×1080 录屏中心 4:3 区域 2 Hz 归一化互相关 → 人工标间隙与平滑；整理者依据 PPT、公式与录音上下文写中文校订稿；XeLaTeX/ctexart 三遍；离线结构校验 |
| `质量等级` | **B（可用待校）**。无逐句回听、无第二审稿人、无讲者审定；ASR 原始层错听频繁，`zh` 为**校订要点／改述**而非 verbatim。适合检索、导读、课程选读；引用公式或直接引语前回录屏/官方 PDF |
| `权利` | 公开回放与官方 PPT 未见开放许可；视频、音频、原 PDF、抽帧、渲染页只在本机 `_local/`（gitignored），不入仓。仓内只放自写讲记、要点改述、术语、时间轴、对页表与脚本。引用带时间戳并署名；权利归胡昊宇、南京大学数学系及本科生论坛 |
| `复核` | 2026-12-21：官方回放页／PPT / B 站元数据互证，SHA-256 记录；全量 ASR 读完并按主题校订；对页低相关帧与三处桌面／WPS 界面人工目检；关键公式对官方 PDF 高清渲染抽核 20+ 处；XeLaTeX 无 error/Overfull/缺字；`latex_look` 目检；`tools/verify_delivery.py` 结果见 `source/verification.txt`。边界详见 `source/review_notes.md` |

## 报告讲了什么：一条主线，八个停靠点

1. **Riemann ζ：分析如何读素数**（p01 约 00:01:14–00:10:41）。Euler 乘积架桥；函数方程与临界线提出最著名的零点问题；Dirichlet 定理与素数定理展示“经极点／避开 1 线零点”已能得到算术信息。
2. **从函数环到空间**（p01 约 00:10:41–00:22:17）。由紧 Hausdorff 空间与连续函数的对照引入仿射簇、极大理想、`Spec`、Zariski 拓扑与粘合；`Spec(Z)`、`Spec(Fq[x])`、`Spec(C[x])` 三行统一算术与几何。
3. **品种 ζ 函数是从点计数造出来的**（p01 约 00:22:17–00:45:45）。按闭点剩余域基数作 Euler 乘积；取对数得 `Z(X,T)=exp(Σ #X(Fq^m)T^m/m)`；算 `P¹` 与亏格 g 曲线。这一步把“证 ζ 的解析性质”彻底转成“控制 Frobenius 特征值”。
4. **Weil 三问**（p01 约 00:45:45–00:54:38；p02 00:00:00–00:02:12）。光滑射影 d 维簇的 Z 有理、函数方程、写成 P_i 的交替乘积且 P_i 根绝对值 `q^{-i/2}`；Weil 猜有上同调解释，Dwork 证（A），Grothendieck 学派用平展上同调拿（A）（B）及（C）的形状，标准猜想仍未解。
5. **平展上同调的最小充分画面**（p02 约 00:00:07–00:18:46）。平展=平坦+非分歧；平展层与 Galois／基本群表示；整体截面的右导出；曲线/复簇两个校验；ℓ 进逆极限；相对 Frobenius 在线性空间上的作用。
6. **迹公式与对偶**（p02 约 00:18:46–00:26:18）。Lefschetz 不动点公式 → 点数=迹之和 → `Z=∏ det(1−F*T|H^i)^{(-1)^{i+1}}`；Poincaré 对偶把 α 与 `q^d/α` 配对 → 函数方程与 ε 因子。
7. **Deligne：把大小变成权**（p02 约 00:26:18–00:32:01）。Weil I 证 P_i 整系数、与 ℓ 无关、复根绝对值 `q^{-i/2}`，猜想完成；关键定理 `R^i f_!` 使混合权至多升 i，连同对偶给（C）；Weil II、一般层 L 函数、Laumon 的 Fourier 简证。
8. **后续与明说的边界**（p02 约 00:32:01–00:44:33；p01 开场）。反常层／D模／相交同调／几何 Satake；Tate 猜想、模曲线与费马大定理、Shimura 簇、shtuka、perfectoid；晶体上同调、p 进 Hodge、motive、pro-étale、棱镜上同调。讲者开场即说自己不是所有分支的专家，定义多是 very very weak，只介绍一部分。

更完整推导、逐条时间锚点、原片疑似笔误说明与本科先修建议见 [讲记 PDF](notes/VLN-020_韦伊猜想与平展上同调_中文讲记_v1.pdf)。

## 产物清单

| 路径 | 内容 |
|---|---|
| [notes/VLN-020_韦伊猜想与平展上同调_中文讲记_v1.pdf](notes/VLN-020_韦伊猜想与平展上同调_中文讲记_v1.pdf) | **主交付**：18 页中文讲记；固定八节、8 个主题小节、关键公式、59 行术语、28 段可查时间轴、方法与可信度 |
| [notes/main.tex](notes/main.tex) | XeLaTeX/ctexart 自包含源码 |
| [source/VLN-020_zh.jsonl](source/VLN-020_zh.jsonl) | **语料唯一底稿**：28 块，字段 `id,part,t_start,t_end,frame,logical_frame,zh_raw,zh,raw_idx,raw_segments,section,kind,confidence,uncertainty,source_tier,asr_mean_logprob` |
| [source/VLN-020_zh.md](source/VLN-020_zh.md) | JSONL 自动导出的人读版，逐块列校订要点与未改原始 ASR |
| [source/terms.tsv](source/terms.tsv) | 真四列 TAB：`en,zh,term_id,note`，59 条；32 条用仓内既有 T 号（逐个验证存在），其余明示“本条目新增” |
| [source/timeline.jsonl](source/timeline.jsonl) | 28 段主题时间轴，两段各自连续到音轨端点；字段 `seq,part,t0,t1,title,gist,cite,topic` |
| [source/slides_shown.tsv](source/slides_shown.tsv) | 137 行：134 个投屏状态 + 3 个间隙；PDF 页、逻辑页脚、分 P 本地起止、相关范围、采样数、人工备注 |
| [source/corrections.tsv](source/corrections.tsv) | ASR 高频误听→规范词对照与解释边界（不是假装的逐词 diff） |
| [source/metadata.json](source/metadata.json) | 来源、日期、哈希、媒体参数、对页与 ASR 参数、统计、质量口径的机读底表 |
| [source/review_notes.md](source/review_notes.md) | 身份与日期取证、对页异常、公式抽核、ASR 错误形态、B 级边界 |
| [source/verification.txt](source/verification.txt) | 离线自检实跑输出 |
| [tools/](tools/) | `paths.py`、`fetch.py`、`asr.py`、`scan_slides.py`、`build_states.py`、`build_corpus.py`、`verify_delivery.py`、[使用说明](tools/README.md) |
| [.gitignore](.gitignore) | 排除 `_local/`、编译中间物与缓存；只放行命名 PDF |

`_local/`（不入库）保留：两 P DASH 原视频/音频、校方原 PDF、view/playurl/校方页面、raw ASR `p01_v3.json/.srt` 与 `p02_v3.json/.srt`、扫描 trace `slide_trace.tsv`、少量本地校读渲染/对帧。任何拿到公开源并装好模型的人可按 `tools/README.md` 重建。

## 这是“语料”还是“笔记”？——本条的科普型适配

仓库既有的英文报告条目是“ASR 英文轻校 + 逐块中文全译”。本条有两个不同：讲的是中文；目标是本科生科普导论而不是前沿论文报告。若硬做逐字稿，large-v3 把 `Riemann zeta` 写成“Nimant Zeta”、把 `cohomology` 写成“Columnology series”，逐词猜改会制造虚假精确。因此本条采用**双轨、明示来源**：

- `zh_raw`：ASR 原始输出逐段保留，可核查、可重跑；不从发布层删掉坏证据。
- `zh`：整理者对照官方 PPT、已核公式与录音上下文写的**讲授要点校订稿／改述**，不是 verbatim，也不冒称讲者原话。README、讲记、导出页、metadata 四处同一声明。
- 讲记中的直接引语只取录音上下文清楚的短句，并注明“据录音整理”；数学公式主要来自官方高清 PDF 与印刷／视觉核读，不取 ASR。

因此它是 **B 级科普导论条目**：适合搜索、课程预习、术语与路线索引；不能当逐字口语训练金标，也不能当已同行评审的教材。

## 校订与已知边界（先读）

- **B 不是 A。** 未逐句回听原始音轨，未让第二人独立校订，未逐符号核对全部公式，也没有讲者审订。公式抽核清单见 `source/review_notes.md`。
- **ASR 原始层噪声高。** 中文口语夹大量英文数学词；官方 PPT 给了正确拼写，但只用于校订，不改 `zh_raw`。`avg_logprob` 不是事实正确率；`confidence` 是整理者对改述主题对应与措辞把握的粗分，不是逐字识别概率。
- **定义从简是报告本身的选择。** 平展景定义被讲者／幻灯片称为 very vague；本稿不把它升级为严格定义。导出函子、下降、六函子、权重论证的完整证明均未展开，补的“整理者按”只作定位。
- **未证明的猜想没有被宣布解决。** Riemann 猜想、Grothendieck 标准猜想到报告时仍开放；报告完成的是有限域代数簇的 Weil 猜想。Tate 猜想等 p74–p88 只是路线图。
- **原片疑似笔误留痕。** p30 分母 `P_0(X)`（按同页定义应为 `P_0(T)`）、p51 定义几何纤维后显示公式仍写 `X`（应为 `Xbar`）、p62 “complex conjugations”措辞等均在讲记脚注标明，不静默改正；有的只是排版简写。
- **录屏不是全程干净投屏。** p01 有两次、p02 一次桌面／WPS 界面间隙；还有低相关时段是 WPS 缩略条恰好盖在页面底部，自动对页仍读出同一主题页，未把它们误记为换页。详见 `review_notes.md`。

## 复现最短路径

```powershell
cd 13_lecture_notes\VLN-020_hu2021_weil
# 只读发布层结构与词表/章节/PDF 自检（无需模型、原视频；离线）
python tools\verify_delivery.py
# 从已校订 JSONL 自动导出人读版并校验块覆盖
python tools\build_corpus.py
# 重编讲记（三遍；PDF 交付名由构建者复制为 notes\VLN-020_..._v1.pdf）
cd notes
xelatex -interaction=nonstopmode main.tex
```

完整取流、原始转写、对页与命名细节见 [tools/README.md](tools/README.md)。模型权重、录像与官方 PDF 不入仓；`VLN_MODEL` 可指向本机合法取得的 faster-whisper large-v3 CTranslate2 目录。

## 权利与引用

建议引用：

> 胡昊宇，《韦伊猜想与平展上同调》，南京大学本科生论坛教师系列第 13 讲，2021-06-02。官方回放与 PPT：<https://math.nju.edu.cn/xsbg/bkslt/20240322/i262317.html>；Bilibili 公开回放 `BV17M4y1N7tc`。中文讲记与视频语料：数译仓库 `VLN-020` v1.0（2026-12-21，B 级待校）。

原始录像、音频、PPT 与截帧版权归讲者及南京大学数学系／论坛主办方；本仓不发布原媒体、原 PPT 或页图，只发布自写讲记、要点改述、术语、时间轴与脚本。本条属 `13_lecture_notes` 可搬移实验项目，与正式 `08_source_code/`、`datasets/` 隔离。若权利人要求调整，按 `04_playbook/24` §9 处理。
