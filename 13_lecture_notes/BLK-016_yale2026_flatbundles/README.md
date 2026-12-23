# BLK-016 · Yale《几何对应理论》第 1/6 讲 · Geometric Langlands（黑板，B 级）

> **质量等级：B（可用待校，未达 A）。** 本条目是 2026-12-23 晚班对主队列 `YL01`（seq 64）的开工产出：公开 B 站课录像，音轨 large-v3 ASR，语境轻校逐块英文 + 简体中文全译，自写中文讲记。不是官方讲义、不是讲者审定稿；引用前回原录像，讲者身份与若干记号待人工复核。

## 元数据卡

| 字段 | 值 |
|---|---|
| `id` | **BLK-016**（`13_lecture_notes/BLK-016_yale2026_flatbundles/`；实体黑板类） |
| 题名 | B 站合集题名 “Yale《几何对应理论》\| Geometric Langlands”；本 P 上传者标题 “代数曲线平直丛与伽罗瓦表示”。**本讲实际内容**是谱作用、Whittaker 系数与 Langlands 函子的构造（题名由上传者所加，不宜当官方报告题名） |
| 讲者/机构 | **Sam Raskin / Yale University（间接核对，待人工复核）**。B 站页面未署讲者；Yale Graduate School 2025–2026 Bulletin 的 Mathematics 课表列 MATH 7450a *Introduction to Geometric Langlands* 由 Sam Raskin 讲授，讲者 Yale CV 列 2023 年起任职；这是外部间接对应，不是录像中的自我介绍，也不是官方确认 |
| 场合 | Yale 几何 Langlands 课程（B 站公开转载，6 P 合集）；本条目只做 p=1，接续“上次课”的设置回顾，非独立科普报告 |
| 日期 | B 站 view API `pubdate=2026-04-10 23:02:44 +08:00`（上传日）；录像/授课日页面未载，不把上传日冒充报告日 |
| 来源 | [Bilibili BV1CpQPByE9d p=1](https://www.bilibili.com/video/BV1CpQPByE9d?p=1)，cid `37395957316`，aid `116380946993573`；UP 主“science中英课程资源”，`copyright=3`，`no_reprint=0`，公开匿名可播（2026-12-23 核查） |
| 时长 | API 页面 6454 s＝**01:47:34**（107.57 min）；PyAV 实测视频流 6453.733 s，ASR 音轨 6453.74 s。按主队列口径 >100 min 仍只算一个单元；本条目整讲 107.6 min，不是只做前 90 min |
| 讲义规模／形态 | **无投屏幻灯片、无公开官方讲义**；1280×720 公开 DASH、25 fps 级。抽 14 张探针帧，值班目检其中 8 张（00:00:30、00:01:30、00:08:00、00:15:00、00:45:00、00:55:00、01:05:00、01:15:00）：全程多块实体绿黑板手写、讲师在板前书写。录制源自带中英硬字幕与水印（非本条目产物，未作底本）。只核读极少量清楚板书，不逐页转写 |
| 语言 | 音轨英语；讲记/译文简体中文；每块保留 `en_raw`（原始 ASR）→`en`（最小语境轻校）→`zh`（逐块全译） |
| 语料规模 | **170 块**（170 条未改 large-v3 原始 VAD 段，原始 10184 词；轻校英文 9882 词；中文约 **14018 汉字**）；置信 high 82 / medium 64 / low 24；**15 段**主题时间轴连续覆盖 0.00–6454.00 s；**72 条**术语（复用仓内 ID 53、本条目新增 19）；讲记 **11 页 PDF**（八节、342 个 `\tv` 宏 / 197 个不同有效时刻） |
| 提取日期 | 2026-12-23（值班执行） |
| 工具链 | 匿名 view/playurl → `tools/fetch.py` 公开 DASH（`pip._vendor.requests` 回退、backupUrl/续传）→ PyAV `grab.py` 探针帧 → `asr.py` faster-whisper **large-v3**（CUDA float16，`BLK_BATCH=2`，4×1800 s，beam 5，VAD，逐块落盘）→ `segment.py`（不改词，仅夹边界约 1 s 重叠）→ `make_groups.py` 八组 → 逐块轻校英中（模型校译员）→ `export_corpus.py` → XeLaTeX/ctexart 两遍 → `build_timeline.py`/`build_terms.py`/`make_metadata.py` → `check_all.py` 六条 |
| 质量等级 | **B（可用待校，未达 A）**：ASR 原始段未回听；英文最小必要轻校、中文逐块模型全译；未逐句人工审校、未做 A 级 30 处逐符号板书公式核对。低置信/难辨处保留 `[?]` 与 `uncertainty`，不把猜测写成讲者结论 |
| 权利 | 原录像、黑板手迹、画中硬字幕版权归原作者/权利人；B 站公开转载不等于开放许可。本条目只发布自产中文讲记/提要、术语、轻校英文与中文译文、脚本；**不转载任何媒体/帧图/原字幕文件**。媒体、抽帧、原始 ASR 工作文件只在 `_local/`（已 gitignore）；未改 `datasets/`、`08_source_code/` 或共享规范表 |
| 复核 | 2026-12-23：`python tools/check_all.py` → 6/6 PASS，原样见 [source/verification.txt](source/verification.txt)；XeLaTeX 两遍均 exit 0，`main.log` 无 error、无 Overfull、无 Missing character（仅 1 条窄栏 Underfull）；`latex_look` 实际渲染目检第 1、3、6、9、10、11 页（元数据、正文/公式、术语表、时间轴、末页），术语/时间表已改 raggedright 消除拉伸。**仍是 B 级**，结构闸门不等于数学正确 |

## 交付物与数字

- **中文讲记 PDF（主读本）**：[BLK-016_谱作用与Whittaker系数_中译讲记_v1.pdf](notes/BLK-016_谱作用与Whittaker系数_中译讲记_v1.pdf)，11 页；源 [notes/main.tex](notes/main.tex)。八节：元数据摘要／导读／论证线八步／主题小节（8 个，各带“本节要回答的问题”与“这一节留下的东西”）／讲者留下的问题与不确定处／关键术语与记号／主题时间轴／方法与可信度。所有讲者观点、整理者按语、公式出处都带真实 `[t=hh:mm:ss]`，整理者补注以“整理者按”区分。
- **全量英中对照语料（机器入口）**：[source/BLK-016_en_zh.jsonl](source/BLK-016_en_zh.jsonl)，170 行 UTF-8；字段 `id,t_start,t_end,frame,en_raw,en,zh,asr_segments,section,timeline_seq,kind,cards,confidence,uncertainty,source_tier`。`id=b001..b170`，起止是真实秒数；`en_raw` 与未改 ASR 逐字一致；`en`/`zh` 同起同止逐块对应；`cards=[]`（不回填资料卡）。
- **人读三列版**：[source/BLK-016_en_zh.md](source/BLK-016_en_zh.md)（原始 ASR／轻校英文／中文＋疑点）；**纯中文连续全译**：[source/BLK-016_zh.md](source/BLK-016_zh.md)。
- **主题时间轴**：[source/timeline.jsonl](source/timeline.jsonl)，15 段 `seq,t0,t1,t0_str,t1_str,kind,title,gist,cite`，从 0 s 到 6454 s 无洞无叠。主线：重温三种世界/Hecke（0–3:54）→ LocSpec 与评估丛（3:54–20:14）→ 谱问题、Drinfeld–Gaitsgory、Nadler–Yun/幂零支撑（20:14–37:32）→ D-mod_Nilp、扩域 P_σ、等价原则（37:32–57:28）→ Whittaker 系数/正规化/Kirillov/指数 D-模（57:28–1:18:16）→ Poincaré 层与 LG_coarse（1:18:16–1:30:05）→ 提升、紧生成、Whitaker 重建、三种函子等价猜想（1:30:05–1:47:34）。
- **术语表**：[source/terms.tsv](source/terms.tsv)，72 条四列真 TAB（英文/中文/仓内术语号或“本条目新增”/短注）。53 个复用 T 号由脚本查现行 [TERMS.tsv](../../01_corpus_zh/数语规范/TERMS.tsv) 存在；19 条新增只落在本条目，**待回填**共享表，本次未改脏的共享文件。若干旧译名（如 holonomic 完整 D-模、Lagrangian Lagrange 的）按原号保留并在短注说明。
- **机器元数据**：[source/metadata.json](source/metadata.json) 由 [tools/make_metadata.py](tools/make_metadata.py) 从实际 JSONL/TSV/PDF 重算计数、哈希、质量等级与权利。`source/verification.json` 是导出器统计；`source/verification.txt` 是六条闸门原样输出。
- **值班台账**：`13_lecture_notes/queue/视频语料队列.tsv` 的 `YL01` 行（seq 64）状态/备注随产出更新；只动该行，不动他人已有未提交改动。

## 内容概览（B 级；所有出处分见讲记）

讲者用范畴语言把“同时对角化 Hecke 算子”的 Langlands 直觉做成\textbf{谱问题}：先回顾 de Rham/Betti/étale 三种世界与 $\Rep(G^{\vee})^{\Ran}$ 的 Hecke 作用 [00:00:32–00:03:20]；点取值给出评估丛，三种实现装配出谱作用 [00:03:54–00:20:13]；问该作用是否经 $\Coh(\Loc_{G^\vee}(X))$ 分解 [00:20:14]。de Rham 由 Drinfeld–Gaitsgory 定理肯定回答 [00:28:17]；Betti/étale 须限制到幂零奇异支撑最大子范畴 $\operatorname{Shv}_{\Nilp}$ [00:30:00]，讲者提到 Nadler–Yun 的一方向及小特征边界 [00:33:45–00:36:37]。de Rham 的 $\Dmod_{\Nilp}$ 由扩域 $k'$ 上局部系统的 $P_\sigma$ 的像生成；扩域后遗忘可能非 holonomic，进而提出特征零下三种猜想的“等价原则” [00:43:47–00:56:30]。后半先讲 Whittaker 系数（模形式首 Fourier 系数 $a_1$ 的几何类比、$\Bun_{N,\omega}$、余根和 $\rho^\vee$、Dynkin 的 $\psi_i$、指数 D-模 $(\coh_{\mathbb A^1},d-dt)$、Kirillov 模型；[00:57:27–01:12:09]），再讲 Whittaker 正规化与 $G_m$ 的范畴化 Fourier 对易 [01:12:09–01:18:14]、Poincaré/Whittaker 层及直接计算之难 [01:18:16–01:25:42]。最后用 $\Coh(Y)$ 自对偶、内积 $R\Gamma(Y,F\otimes G)$ 和 $\Delta_*\coh_Y$，由“先谱作用、再第一 Whittaker 系数”定义 $\mathrm{LG}_{\mathrm{coarse}}$ [01:25:42–01:30:05]，讨论其到 $\Ind_{\Nilp}$ 的唯一提升、紧对象映射到有界下方对象、紧生成与所有 Whittaker 系数重建 [01:30:05–01:46:38]，收尾于三种设定下这些 Langlands 函子猜测为等价 [01:46:38–01:47:34]。

## 已知限制与不得越过的口径

1. **B 级不是谦虚话。** ASR 把大量数学词听错：de Rham→Doram/Durham/Dharam，étale→etal，$G^\vee$→G check，$\rho^\vee$→row check，QCoh→quasico，IndCoh→indco/code，LocSys→loke spec/luxus，$\Rep^{\Ran}$→Rep run，Weyl→vial，$D^+$ eventual coconnective 等；8 组模型校译员按语境做最小必要轻校并把不确定处留 `[?]`，未逐句回听，也没有第二遍独立人工校对。引用精确词句/公式要回原音/原画面。
2. **公式只在可读且有把握处作结构记录。** 讲记明确标了待核处：LocSpec 的准确拼写、Poincaré 层的对偶上标、$\rho^\vee(\omega)$ 的精确线丛、$\Ind$/$\Coh$ 归一化、Kazhdan–Lusztig 的具体措辞（ASR Kesselman–Schleicher/Kashtan Lustig 等）等。没有做 30 处逐符号板书核对，也不声称逐字转写。Betti/étale Poincaré 对象的字面 `[?]` 是诚实保留，不硬猜。
3. **源片硬字幕不可靠。** 抽帧看到画中双语硬字幕把 locally constant 译成“局部常数”、IndCoh 世界写成“intco 世界”等；本条目未把硬字幕用作转写、译文或依据，仅作为画面形态的一部分记录。版权上也不转载原字幕/帧。
4. **讲者归属间接。** “Yale + Sam Raskin + Geometric Langlands”由 Yale 2025–26 课程表与讲者 CV 支持，B 站转载未署名、标题与官方课名不完全相同；正式对外署名/升 A 前须人工看 Yale 原始课程页或录像中的身份线索。当前只作待核标注，不把相关课程表描述（如 Drinfeld eigensheaf 等）倒灌进本讲内容。
5. **范围与隔离。** 本条目只有一个视频 p01、一个单元 107.57 min；不包含 YL02–YL06，不修改 `datasets/`、`08_source_code/`、`01_corpus_zh/`。KITP 夜间批次的 `BLK-015`/KIT 文件与 G02/VLN 他人在建/脏改动不是本次产物。
6. **媒体体积与不入库。** `_local/` 当前有 audio.m4s≈110.6 MB、video.m4s≈377.8 MB、ASR/翻译中间件/探针帧，全部 gitignore；结论与哈希可由脚本/公开视频复得。若需清盘可删 `_local/media`，重新 `fetch.py` 即可；原始 ASR/翻译输出若删需重跑（译文是模型判断非确定性函数）。

## 权利声明（权属三分）

原录像、黑板手迹、源片硬字幕及其画面归原作者/权利人；本仓不是权利人，也未取得明示开放许可。这里依据公开可播的课程录像，仅作**自产中文讲记/整理提要、术语表、最小必要轻校的英文转写与中文翻译**发布；不发布录像、音频、抽帧、原字幕文件。讲者原话/公式内容包括其中受保护表达归讲者，所有引用/转述带 `[t=hh:mm:ss]` 出处并以简要转述为主；自产部分（中文讲解、提要、术语注、脚本、代码）按仓库总口径 CC BY 4.0/代码 MIT（以仓库总 README 为准）。若权利人要求撤下，按规程 24 §9 撤回本条目并在 `04_playbook` 按流程登记；不自行恢复。

## 复现

从条目根（`13_lecture_notes/BLK-016_yale2026_flatbundles/`）运行，说明与完整变量表见 [tools/README.md](tools/README.md)：

```powershell
python tools/fetch.py --max-height 720
python tools/grab.py --subdir probe --times 00:00:30 00:01:30 00:08:00 00:15:00 00:45:00 00:55:00 01:05:00 01:15:00
$env:BLK_BATCH='2'; $env:BLK_CHUNK='1800'; $env:BLK_BEAM='5'
python tools/asr.py
python tools/segment.py
python tools/make_groups.py
# 八组人工/模型校译写 _local/work/translations/groupN_out.jsonl（非确定性）
python tools/export_corpus.py
python tools/build_timeline.py
python tools/build_terms.py
cd notes; xelatex -interaction=nonstopmode -halt-on-error main.tex   # 两次
cd ..; python tools/make_metadata.py
python tools/check_all.py
```

干净 clone 不需要重跑也可读已入库 PDF/JSONL/术语/时间轴；`check_all.py` 六条在无 `_local` 时对原始 ASR 逐字项改按发布层内部校验，其余仍全跑。

## 自检结果（2026-12-23，最终以 source/verification.txt 为准）

`python tools/check_all.py` → 六条 **PASS**：①170 块结构、id/时间、`en_raw` 与本地未改 ASR 逐字一致；②英中非空、总汉字/英文词比 1.42、每块≥5 汉字、置信与疑点字段齐；③15 段时间轴 0–6454 s 连续且覆盖每块；④术语 72 条、53 个复用 ID 全部存在、新增 19 条仅条目内；⑤八节 8 主题小节、342 tv 宏/197 不同有效时刻、PDF 11 页可抽文八标题齐与命名副本同哈希；⑥发布目录无媒体/帧/字幕、`_local` 已忽略、工具无宿主绝对路径、交付文件齐。PDF 版式经 `latex_look` 实看并修正术语/时间表窄列拉伸；最终 `main.log` 只有 1 条 Underfull（不影响内容/页边）。

**复核建议（升 A 前）**：逐句回听 170 段并人工定稿 `en/zh`；回原片核对所有公式/上标与讲者归属；把本条目新增 19 术语经规范流程回填；检查 `[?]` 的 24 个 low-confidence 块（多为提问重叠/专名）；在独立环境从公开流重跑验证。未完成这些之前，**只能作为 B 级检索/课程导读草稿，不能当经审校讲义或训练金标准**。
