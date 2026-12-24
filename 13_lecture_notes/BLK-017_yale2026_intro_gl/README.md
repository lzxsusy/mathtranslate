# BLK-017 · Yale《几何对应理论》第 2/6 讲 · 几何 Langlands 概览（实体黑板，B 级）

> **质量等级：B（可用待校，未达 A）。** 本条目是 2026-12-24 晚班对主队列 `YL02`（seq 65）的开工产出：公开 B 站课录像，音轨 faster-whisper large-v3 ASR，语境轻校逐块英文 + 简体中文全译，自写中文讲记。不是官方讲义、不是讲者审定稿；引用前回原录像，讲者身份与若干记号待人工复核。

## 元数据卡

| 字段 | 值 |
|---|---|
| `id` | **BLK-017**（`13_lecture_notes/BLK-017_yale2026_intro_gl/`；实体黑板类，BLK-016 后顺延） |
| 题名 | 合集题名 “Yale《几何对应理论》\| Geometric Langlands”；本 P 上传者标题 “几何朗兰兹纲领导论”（上传者所加，原文有笔误样的“领导论”）。**本讲实际内容**是几何 Langlands 三种版本的总览、IndCoh 代数补课、Hecke 对称与几何 Satake 的构造引论；讲记题名《几何 Langlands 概览：三种设定、Hecke 对称与几何 Satake》为整理者据实际内容所拟，非官方题名 |
| 讲者/机构 | **Sam Raskin / Yale University（间接核对，待人工复核）**。B 站页面未署讲者；沿用 BLK-016 的外部线索（Yale 2025–2026 研究生课表 MATH 7450a *Introduction to Geometric Langlands* 由 Sam Raskin 讲授，讲者 CV 列 2023 年起任职）。本讲 00:34:37 他自述 étale 版本的工作 “due to me” 并与 Arinkin、Gaitsgory、Kazhdan、Rozenblyum、Varshavsky 合作（AGK-RRV），与 Raskin 的合著者圈相符；这是录像内旁证加外部间接对应，不是录像里的自我介绍，也不是官方确认 |
| 场合 | B 站公开转载的 Yale 几何 Langlands 系列（6 P）第 2 P；开场致谢“邀请我来这里”，说明是受邀的系列讲课；具体授课机构、日期页面未载 |
| 日期 | B 站 view API `pubdate=2026-04-10 23:02:44 +08:00`（上传日）；不把上传日冒充授课日 |
| 来源 | [Bilibili BV1CpQPByE9d p=2](https://www.bilibili.com/video/BV1CpQPByE9d?p=2)，cid `37394317621`，aid `116380946993573`；UP 主“science中英课程资源”，`copyright=3`，`no_reprint=0`，公开匿名可播（2026-12-24 view API 核查）；aid 与 BLK-016 相同，是同一投稿的第二个分 P |
| 时长 | API 页面 7290 s（**02:01:30**，121.5 min），`timelength_ms=7289872`；PyAV 实测视频流 7289.866 s，1280×720；ASR 音轨 7289.87 s。按主队列 §2/§11：>100 min 仍只算**一个单元**；本条目整讲 121.5 min 全做，不是只做前 90 min |
| 讲义规模／形态 | **无投屏幻灯片、无公开官方讲义**；1280×720 公开 DASH，H.264 AVC（视频约 429.8 kbps）＋ AAC 音轨（约 138.4 kbps）。抽 16 张探针帧（00:00:30--02:00:00），值班目检其中 8 张（00:01:30、00:08:00、00:15:00、00:45:00、01:05:00、01:25:00、01:45:00、02:00:00）：全程多块实体黑板手写（深色/绿板轮换），讲师在板前书写，无投屏。录制源自带中英硬字幕与水印（非本条目产物，未作底本）。只核读极少量清楚板书，不逐页转写 |
| 语言 | 音轨英语；讲记/译文简体中文；每块保留 `en_raw`（原始 ASR）→`en`（最小语境轻校）→`zh`（逐块全译） |
| 语料规模 | **212 块**（212 条未改 large-v3 原始 VAD 段，原始 12449 词；轻校英文 12283 词；中文约 **14623 汉字**）；置信 high 106 / medium 96 / low 10；**16 段**主题时间轴连续覆盖 0.00–7290.00 s；**105 条**术语（复用仓内 ID 74、本条目新增 31）；讲记 **16 页 PDF**（八节、8 个主题小节、535 个 `\tv` 宏 / 224 个不同有效时刻） |
| 提取日期 | 2026-12-24（值班执行） |
| 工具链 | 匿名 view/playurl → `tools/fetch.py` 公开 DASH（`pip._vendor.requests` 回退、baseUrl/backupUrl、Range 续传）→ PyAV `grab.py` 探针帧 → `asr.py` faster-whisper **large-v3**（CUDA float16，`BLK_BATCH=2`，5×1800 s，beam 5，VAD，逐块落盘）→ `segment.py`（不改词，仅夹边界约 1 s 重叠）→ `make_groups.py` 八组 → 逐块轻校英中 → `export_corpus.py` → XeLaTeX/ctexart 两遍 → `build_timeline.py`/`build_terms.py`/`make_metadata.py` → `check_all.py` 六条 |
| 质量等级 | **B（可用待校，未达 A）**：ASR 原始段未回听；英文最小必要轻校、中文逐块模型全译；未逐句人工审校、未做 A 级 30 处逐符号板书公式核对。低置信/难辨处保留 `[?]` 与 `uncertainty`，不把猜测写成讲者结论 |
| 权利 | 原录像、黑板手迹、画中硬字幕版权归原作者/权利人；B 站公开转载不等于开放许可。本条目只发布自产中文讲记/提要、术语、轻校英文与中文译文、脚本；**不转载任何媒体/帧图/原字幕文件**。媒体、抽帧、原始 ASR 工作文件只在 `_local/`（已 gitignore）；未改 `datasets/`、`08_source_code/` 或共享规范表 |
| 复核 | 2026-12-24：`python tools/check_all.py` → 6/6 PASS，原样见 [source/verification.txt](source/verification.txt)；XeLaTeX 两遍均 exit 0，`main.log` 无 error、无 Overfull、无 Missing character、无 undefined/rerun warning，只有 8 条窄栏/长行 Underfull；`latex_look` 实际渲染目检第 1–2 页（元数据/导读）、第 5、8 页（正文/公式）、第 12 页（术语表）、第 14 页（时间轴）与第 16 页（末页）。**仍是 B 级**，结构闸门不等于数学正确 |

## 交付物与数字

- **中文讲记 PDF（主读本）**：[BLK-017_几何Langlands概览_中译讲记_v1.pdf](notes/BLK-017_几何Langlands概览_中译讲记_v1.pdf)，16 页；源 [notes/main.tex](notes/main.tex)。八节：元数据摘要／导读／论证线：本讲的十个枢纽／主题小节（8 个，各带“本节要回答的问题”与“这一节留下的东西”）／讲者留下的问题与明确的不确定处／关键术语与记号／主题时间轴／方法与可信度。所有讲者观点转述都带真实 `[t=hh:mm:ss]`；整理者补注以“整理者按”区分。535 个 `\tv` 宏、224 个不同有效时刻，全部落在真实 ASR 块区间内。
- **全量英中对照语料（机器入口）**：[source/BLK-017_en_zh.jsonl](source/BLK-017_en_zh.jsonl)，212 行 UTF-8；字段 `id,t_start,t_end,frame,en_raw,en,zh,asr_segments,section,timeline_seq,kind,cards,confidence,uncertainty,source_tier`。`id=b001..b212`，起止是真实秒数；`en_raw` 与未改 ASR 逐字一致；`en`/`zh` 同起同止逐块对应；`cards=[]`（不回填资料卡）。
- **人读三列版**：[source/BLK-017_en_zh.md](source/BLK-017_en_zh.md)（原始 ASR／轻校英文／中文＋疑点）；**纯中文连续全译**：[source/BLK-017_zh.md](source/BLK-017_zh.md)。
- **主题时间轴**：[source/timeline.jsonl](source/timeline.jsonl)，16 段 `seq,t0,t1,t0_str,t1_str,kind,title,gist,cite`，从 0 s 到 7290 s 无洞无叠。主线：开场/三种层论（0–6:52）→研究对象与三类对象（6:52–10:48）→Langlands 哲学动机（10:48–16:10）→de Rham 版本（16:10–20:45）→Betti 版本（20:45–31:10）→GL_N 联络问答与过渡（31:10–33:57）→étale/AGK-RRV 与小对象、限制 locus（33:57–47:07）→三种对象比较/分支几何（47:07–53:22）→Ind/Coh/Perf 代数补课（53:22–1:03:41）→谱 Eisenstein 级数与 IndCoh_Nilp 生成（1:03:41–1:12:45）→现状与未知（1:12:45–1:19:09）→GL_N Hecke 函子（1:19:09–1:26:56）→整体/局部 Hecke 叠与几何 Satake（1:26:56–1:33:31）→Satake 层论问答（1:33:31–1:36:34）→移动点 T_V^X 与交换约束（1:36:34–1:45:43）→Rep(G∨)^Ran 与扭曲箭头范畴（1:45:43–2:01:30）。
- **术语表**：[source/terms.tsv](source/terms.tsv)，105 条四列真 TAB（英文/中文/仓内术语号或“本条目新增”/短注）。74 个复用 T 号由脚本查现行 TERMS.tsv 存在；31 条新增只落在本条目，**待回填**共享表，本次未改共享规范文件。若干旧译名（holonomic 完整 D-模、abelian Abel 范畴、proper 紧合、lisse 旧译光滑层）照原号保留并在短注说明。
- **机器元数据**：[source/metadata.json](source/metadata.json) 由 [tools/make_metadata.py](tools/make_metadata.py) 从实际 JSONL/TSV/PDF 重算计数、哈希、时长、质量等级与权利。`source/verification.json` 是导出器统计；`source/verification.txt` 是六条闸门原样输出。
- **值班台账**：`13_lecture_notes/queue/视频语料队列.tsv` 的 `YL02` 行（seq 65）状态/备注随产出更新；只动该行，不提交或改写他人在建脏改动。

## 内容概览（B 级；所有出处分见讲记）

讲者把本讲定位为六讲系列第 2 讲的总览。**第一块**并列三种几何 Langlands：de Rham 版本 $\mathrm{D\!-\!mod}(\mathrm{Bun}_G)\simeq\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{G^\vee,\mathrm{dR}})$（Beilinson–Drinfeld 提出、Arinkin–Gaitsgory 修正），谱侧是带联络的 $G^\vee$-丛模叠、拟紧并避开 Harder–Narasimhan 无联络层；[00:16:09–00:20:44] Betti 版本（Ben-Zvi–Nadler）取 $X(\mathbb C)$ 上 Betti 局部系统特征叠与奇异支撑在整体幂零锥内的弱可构造层，允许无限秩/非完整病态对象，[00:20:44–00:29:38]；étale 版本（AGK-RRV）取 étale 层/holonomic/可构造小对象，定义限制模空间 $\mathrm{LocSys}_H^{\mathrm{restr}}$ 为右 $t$-正合对称幺半函子 $\mathrm{Rep}(H)\to\mathrm{Shv}^{\mathrm{lisse}}(X)\otimes A\text{-}\mathrm{Mod}$，连通分支由半单局部系统共轭类标记、每支是形式概形模 $H$。[00:33:57–00:53:22]

**第二块**为解释 $\mathrm{IndCoh}_{\mathrm{Nilp}}$ 作代数补课：[00:53:22–01:03:40] 对 Noether 环 $A$，$\mathrm{Coh}(A)$ 是有限生成上同调有界复形，$\mathrm{IndCoh}(A)=\mathrm{Ind}(\mathrm{Coh}\,A)$，$\mathrm{Perf}(A)\subset\mathrm{Coh}(A)\subset A\text{-}\mathrm{Mod}$；Serre 判据 $\mathrm{Perf}(A)=\mathrm{Coh}(A)$ 当且仅当 $A$ 正则（等价 $\mathrm{Spec}\,A$ 光滑）；诱导函子 $c:\mathrm{IndCoh}(A)\to A\text{-}\mathrm{Mod}$ 有全忠实左伴随、唯一 $t$-结构且在 $D^+$ 上等价，只在无界导出范畴层面有差异。[00:57:28–01:01:39] 然后对每个抛物 $P^\vee$（Levi 商 $M^\vee$）用 $p_*q^*$ 定义谱 Eisenstein 级数；由所有 Levi 上完美复形经抛物诱导生成 $\mathrm{Coh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{G^\vee})$，其 Ind 完备化即 $\mathrm{IndCoh}_{\mathrm{Nilp}}$，比全部凝聚层小，恰是带幂零奇异支撑者。[01:04:55–01:12:00] 随后讲现状：de Rham、Betti 已证；étale 特征零近乎已知，特征 $p$ 只对限制 locus 某些分支（含 GL_N/类型 A 等）可行，关键未知是任意不可约 $G^\vee$-局部系统的 Hecke 特征层存在性。[01:12:45–01:18:15]

**第三块**转向 Hecke 对称：[01:19:08–01:26:56] 点 $x$ 与表示 $V$ 给 $\mathrm{Bun}_G$ 上层自函子；对 GL_N 标准表示，修改是 $E\subset E'\subset E(x)$ 且 $E'/E$ 是支撑 $x$ 的长度一挠层，即 $E(x)/E$ 中一条直线，修改空间纤维为 $\mathbb P^{N-1}$；函子为拉回—推前，把自守函数的求和换成上同调。一般 $G$ 用两丛在洞外同构的整体 Hecke 叠（Ind-代数叠）与其到只记修改类型的局部 Hecke 叠的映射；几何 Satake 把 $\mathrm{Rep}(G^\vee)$ 的 $V_{\lambda^\vee}$ 送到支配余权闭包的 IC 层，定义 Satake 层 $S_V$ 与 $T_{V,x}$。[01:26:56–01:33:31] 问答区分非导出 Satake（阿贝尔层等价、导出层不等价）与导出 Satake。[01:33:30–01:36:34] 最后让点移动得 $T_V^X:\mathrm{Shv}(\mathrm{Bun}_G)\to\mathrm{Shv}(\mathrm{Bun}_G\times X)$；同点 $T_{V,x}\circ T_{W,x}\cong T_{V\otimes W,x}$，不同点复合可相差 $X^2$ 交换因子而同构，限制对角给交换约束；对 $n$ 元组的相容性最终编码为有限集的扭曲箭头范畴上余极限定义的对称幺半范畴 $\mathrm{Rep}(G^\vee)^{\mathrm{Ran}}$，它作用在 $\mathrm{Shv}(\mathrm{Bun}_G)$ 上、恢复所有先前构造，并包含不来自有限 $I$ 的 Beilinson 谱投影算子等整体对象。[01:36:34–02:01:03]

## 已知限制与已知问题

1. **B 级不是谦虚话。** ASR 对数学专名、缩写与上标误识很多：de Rham→Derham/Durham/Dharam，Betti→Betty，étale→etal/atoll，IndCoh→incoherent/endco/end code，QCoh→quasico/Q-code，LocSys→Lokes/Luxus/Loxas，Levi→levy，Harder–Narasimhan→Harden-Harshman，Kac–Moody→Katz-Moody，Arinkin/Raskin 音形“a Rankin”、Kazhdan→Kajdan、Rozenblyum→Rosenblum、Ben-Zvi→Benzvy 等。轻校只做可读且不添内容的最小订正；未逐句回听、无第二遍独立人工校对。引用精确词句、公式、上标前必须回原录像。
2. **记号是整理者可读化，若干待核。** $\mathrm{LocSys}_H^{\mathrm{restr}}$ 来自 ASR “locus restricted” 与黑板手写体，原黑板可能是 $\mathcal L$ 或其他字形；$\mathrm{Ind}_{\mathrm{Nilp}}$、$\mathrm{Coh}_{\mathrm{Nilp}}$、$T_V^X$、$T_{V,g}$、$\delta_f$ 等为口述记号组合，未逐符号核对。公式只记录口述中明确可辨的结构，未做 30 处逐符号板书核对。
3. **源片硬字幕不可靠。** 抽帧见画中中英双语硬字幕，把若干数学术语误译/音译；本条目未把硬字幕用作转写、翻译或依据，只作为画面形态记录，亦不转载原字幕/帧。
4. **讲者归属间接。** B 站未署名；外部 Yale 课程表/讲者 CV 线索与 b061 “due to me”/合作者名单只是旁证，正式对外署名或升 A 前须人工看原课程页/官方录像确认；授课单位、授课日期未载，不把上传日当报告日。
5. **听写破碎的块未采用。** b018、b053、b058、b081、b093、b170、b171、b174、b182、b209 共 low 10 块：b058 “free market transform / percent generations”、b209 “Dimensional boundary / functions of height”整段无法可靠复原，只在语料留原音+低置信草译，讲记不采用；b081/b082/b093 “physical directions”、b081 “bare scale it down”、b092 “some x to 1”（按语境轻校 Ext¹）、b094 “end affine”（疑 Ind-affine）、b136 “G-check prime”、b170/b171 “vaticity / Zirconical Finkelberg”、b174 可因子化 Satake 话轮等均保留 `[?]` 或在讲记回避，不写成确定定理。
6. **范围与隔离。** 本条目只有 p=2 一个视频、一个单元 121.50 min，不包含 YL01/YL03–YL06，不改 `datasets/`、`08_source_code/`、`01_corpus_zh/`。`13_lecture_notes/README.md`、`V03` PDF、`G02`/`BLK-009`/`BLK-015` 等他人在建或脏改动不是本次产物；本晚队列只做 YL02（见台账 note 的预算说明），不顺手提交别人改动。
7. **媒体体积与不入库。** `_local/` 当前有 audio.m4s≈126.1 MB、video.m4s≈391.7 MB、ASR/翻译中间件/探针帧，全部 gitignore；结论与哈希可由脚本/公开视频复得。若需清盘可删 `_local/media`，重新 `fetch.py` 即可；原始 ASR/翻译输出若删需重跑（译文是模型判断非确定性函数）。

## 权利声明（权属三分）

原录像、黑板手迹、源片硬字幕及画面归原作者/权利人；本仓不是权利人，未取得明示开放许可。这里依据公开可播课程录像，仅作**自产中文讲记/整理提要、术语表、最小必要轻校英文转写与中文翻译**发布；不发布录像、音频、抽帧、原字幕文件。讲者原话/公式中受保护表达归讲者，引用/转述带 `[t=hh:mm:ss]` 出处并以简要转述为主；自产部分（中文讲解、提要、术语注、脚本、代码）按仓库总口径 CC BY 4.0/代码 MIT（以仓库总 README 为准）。若权利人要求撤下，按规程 24 §9 撤回本条目并在 `04_playbook` 按流程登记；不自行恢复。

## 复现

从条目根（`13_lecture_notes/BLK-017_yale2026_intro_gl/`）运行，说明与完整变量表见 [tools/README.md](tools/README.md)：

```powershell
python tools/fetch.py --max-height 720
python tools/grab.py --subdir probe --times 00:00:30 00:01:30 00:03:00 00:08:00 00:15:00 00:25:00 00:35:00 00:45:00 00:55:00 01:05:00 01:15:00 01:25:00 01:35:00 01:45:00 01:55:00 02:00:00
$env:BLK_BATCH='2'; $env:BLK_CHUNK='1800'; $env:BLK_BEAM='5'
python tools/asr.py
python tools/segment.py
python tools/make_groups.py
# 八组逐块轻校/全译写 _local/work/translations/groupN_out.jsonl（模型判断，非确定性）
python tools/export_corpus.py
python tools/build_timeline.py
python tools/build_terms.py
cd notes; xelatex -interaction=nonstopmode -halt-on-error main.tex   # 两次
cd ..; python tools/make_metadata.py
python tools/check_all.py
```

干净 clone 不需要重跑也可读已入库 PDF/JSONL/术语/时间轴；`check_all.py` 六条在无 `_local` 时对原始 ASR 逐字项改按发布层内部校验，其余仍全跑。

## 自检结果（2026-12-24，最终以 source/verification.txt 为准）

`python tools/check_all.py` → 六条 **PASS**：①212 块结构、id/时间、`en_raw` 与本地未改 ASR 逐字一致（212 段/12449 词）；②英中非空、每块≥5 汉字、中文 14623 汉字/英文 12283 词比 1.19、置信 high106/medium96/low10 与疑点字段齐；③16 段时间轴 0–7290.00 s 连续且覆盖每块；④术语 105 条、74 个复用 ID 全部存在、新增 31 条仅条目内；⑤八节 8 主题小节均有问答/收获、535 个 `\tv` 宏/224 个不同有效时刻均在范围、PDF 16 页可抽文八标题齐且与命名副本同哈希；⑥发布目录无媒体/帧/字幕、`_local` 已忽略、工具无宿主绝对路径、交付文件齐。PDF 版式经 `latex_look` 实看并调整（时间轴另起页并改 footnotesize 使 16 段同页）；最终 `main.log` 仅 8 条 Underfull，无 Overfull/缺字/未定义。

**复核建议（升 A 前）**：逐句回听 212 段并人工定稿 `en/zh`；回原片核对所有公式、上标与讲者归属；把本条目新增 31 术语经规范流程回填；检查 low 10 块与所有 `[?]`；在独立环境从公开流重跑验证。未完成这些之前，**只能作为 B 级检索/课程导读草稿，不能当经审校讲义或训练金标准**。
