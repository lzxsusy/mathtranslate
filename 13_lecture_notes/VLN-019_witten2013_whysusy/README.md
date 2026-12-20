# VLN-019 · Edward Witten · Why Supersymmetry is Different

> **超对称为何与众不同。** Strings 2013, Seoul（西江大学），2013 年 6 月。约 34 分钟报告 + 4 分钟问答：从玻色弦的无质量/有质量零态讲起，说明引力微子所属 Ramond 扇区的顶点内建于超几何，因此时空超对称的 Ward 恒等式不能由固定世界面上的守恒流自动得到，而要在超模空间上用 BRST/Stokes，化为边界分量求和；其中“$S_\alpha$ 加一个 $V$”定义时空超荷，另一类 Goldstone 费米子贡献允许自发破缺。
>
> **交付：** 19 页中文讲记 [PDF](notes/VLN-019_超对称为何与众不同_中译讲记_v1.pdf)（源 [main.tex](notes/main.tex)）＋ **225 块英中对照** [JSONL](source/VLN-019_en_zh.jsonl)／[双语人读版](source/VLN-019_en_zh.md)／[中文全译](source/VLN-019_zh_全译.md)＋ [术语表](source/terms.tsv)／[17 段主题时间轴](source/timeline.jsonl)／[98 个实际投屏状态对应表](source/slides_shown.tsv)／[校订与边界笔记](source/review_notes.md)。**质量等级 B（可用待校，未达 A）**。

## 元数据卡（规程 24 §4 的 14 字段）

| 字段 | 值 |
|---|---|
| `id` | VLN-019（队列新登记 `WT02`；投影幻灯片类，`frame` 是实际匹配的 PDF 页号） |
| `题名` | Why Supersymmetry is Different（超对称为何与众不同） |
| `讲者/机构` | Edward Witten / School of Natural Sciences, Institute for Advanced Study（IAS） |
| `场合` | Strings 2013, Seoul，Sogang University, Korea（会期 2013-06-24 至 06-29） |
| `日期` | 2013 年 6 月会期内；**具体报告日未从会议日程独立核实**。幻灯片 PDF Info：`creationDate D:20130627222119+09'00'`，`modDate D:20130628145626+09'00'` |
| `来源` | Bilibili 公开合集 `BV1TV41167Gf`（64 P，UP 主“尼古丁真博士”）**第 10 P**，cid `208822841`，aid `413667598`，分 P 题名 `Edward Witten - How supersymmetry is different`；链接 <https://www.bilibili.com/video/BV1TV41167Gf?p=10>。合集于 2020-07-04 上传（转载日，非报告日）。公开幻灯片镜像 <https://member.ipmu.jp/yuji.tachikawa/stringsmirrors/2013/Witten.pdf> |
| `时长` | 页面 00:38:07（2287 s）；视频容器 2285.978 s，音轨容器 2286.0968 s；讲授与致谢到约 00:34:14，问答与主持收尾到约 00:38:01 |
| `讲义规模` | 公开 Beamer PDF 共 **96 页**；录像实际显示 **p1–p94（94 个不同页面）**，p95–p96 只在 PDF 中、录像未投出。出现 4 次早期回翻/重看，共 **98 个显示状态**；对页结果为 225 块口述语料提供 `frame` 锚点 |
| `语言` | 英语讲授（RNS 超弦）；中文讲记与全译；英文层保留未改 `en_raw` 与轻校 `en` |
| `提取日期` | 2026-12-20 |
| `工具链` | requests 取 Bilibili 公开 view/playurl（DASH qn64）→ PyAV 解码；faster-whisper large-v3（CTranslate2，CUDA float16，beam 5，两段 1200 s，VAD off，condition_on_previous_text=False）→ 535 原始段；句级/长度上限合并 225 块 → AI 依上下文与 PDF 轻校英文并全译 → 5 Hz 右半屏灰度帧差 + 96 页 PDF 渲染图归一化互相关定页 → XeLaTeX ctexart 三遍；`verify_delivery.py` 离线自检 |
| `质量等级` | **B（可用待校）**：全量原始 ASR、225 块逐块英中、术语/时间轴/对页均完成；未逐句人工回听、未做 A 级 30 处以上独立公式逐符号核对 |
| `权利` | B 站公开转载 + IPMU Tachikawa 非官方镜像的公开幻灯片，未见开放许可；原录像、音频、PDF、截帧、渲染页只在本机 `_local/`，不入仓。仓内只发自己的讲记、校译、术语、时间轴与脚本。引用带时间戳并署名；权利归 Witten 与 Strings 2013 主办方 |
| `复核` | 2026-12-20 主控：来件 PDF 与公开镜像 SHA-256 一致（`0f08d0652cfdcf2418dcae002664c7314ee9f410f7cec670a20e5c9c1b6a5d85`）；B 站元数据/视频画面/PDF正文三方核对；全量校译抽检；XeLaTeX 三遍无 error/Overfull/缺字；`latex_look` 实看 p1,2,6,10,15,17,19 页面；`verify_delivery.py RESULT PASS`。边界见下与 `source/review_notes.md` |

## 报告讲了什么

**一句话。** 无质量内部对称性有可在固定世界面上定义的局域守恒流，所以其 Ward 恒等式到任意圈自动成立；时空超对称对应的 Ramond 费米顶点 $S_\alpha$ 却与曲面几何绑定，只能在超模空间上对退化边界求和，边界里多出的 Goldstone 费米子项使“超对称一定不破缺”不再自动。

1. **开场：为什么回头谈微扰弦论。** 弦论基础是三脚架：微扰弦论、非微扰对偶之网、规范/引力对偶。微扰弦论是“同辈中居首”，因为另两条腿所知最终要与微扰论接触；近年另两侧进展使微扰基础显得需澄清。报告只讲一件“对自己好玩”的基本事：RNS 超弦中时空超对称的起源；纯旋量表述有类比。[t=00:00:00–00:02:11]
2. **玻色弦无质量态的热身。** $(1,1)$ 初级态 $V$ 代表引力子/$B$ 场。纯规范 $V=L_{-1}W$ 或反全纯对应物给出 $V=\partial W$，故 $\int_\Sigma V=\int_\Sigma\partial W=0$。这是最初步的规范不变性证明。[t=00:02:11–00:03:50]
3. **有质量零态与 BRST。** 有质量零矢量可为 $(L_{-2}+\frac32L_{-1}^2)W$，不是全导数。改用未积分 BRST 不变顶点 $\mathcal V=\tilde c cV$（鬼数 $(1,1)$、维数 $(0,0)$），零态条件变 $\mathcal V=\{Q,\mathcal W\}$。$n$ 点世界面路径积分要 $6g-6+2n$ 个反鬼场插入，它对插入位置的依赖给出 $\mathcal M_{g,n}$ 上顶次形式 $F_{V_1,\dots,V_n}$；亏格 $g$ 振幅是其在模空间上的积分。[t=00:03:50–00:07:28]
4. **模空间上的分部积分。** 若 $V_1=\{Q,\mathcal W\}$，换 $\mathcal V_1\mapsto\mathcal W$ 使形式次数降一，且有 $F_{V_1\dots V_n}=dF_{\mathcal W,V_2\dots V_n}$。Stokes 把振幅化为 $\partial\mathcal M_{g,n}$ 上的积分；纯规范脱耦要求边界项相消（报告说无大困难，未逐项算）。遗忘一个穿刺的纤维化中，无质量零态第一步（移动 $V_1$）即得全导数；有质量零态只有最后整体积分才是恰当积分。[t=00:07:28–00:12:19]
5. **守恒律与流的自动性。** 有质量规范对称性自发破缺、无守恒律；无质量一般不破缺、有守恒律。$\mathcal W=\bar c(\epsilon\cdot\partial X)e^{ikX}$：$k\ne0$ 给无质量纯规范；$k=0$ 时 $\{Q,\mathcal W\}=0$，同一个恒等式左边平凡为零而边界分量非平凡，它们的和为零即动量/绕数守恒。玻色弦还可直接去掉鬼场：反全纯守恒流的小圈积分给荷 $q_i$，Ward 恒等式要求 $\sum q_i=0$。树图有守恒流，则同一论证在任意亏格成立：没有 Goldstone 玻色子能破坏 Ward 恒等式。**超对称不同。**[t=00:12:19–00:20:07]
6. **超弦转折：Ramond 顶点内建于几何。** NS 无质量态与玻色无本质差别；无质量 Ramond 态即引力微子。通常说奇坐标 $\theta$ 在 Ramond 插入处有平方根分支点；整体上可改述为超共形结构沿除子的退化。关键：不能移动 Ramond 顶点而不改 $\Sigma$。故引力微子零态脱耦及对应的时空超对称必须照有质量玻色零态的 BRST 办法，在**超模空间** $\mathfrak M_{g,n}$ 上做；遗忘 Ramond 穿刺的纤维化没有类比。[t=00:20:07–00:25:36]
7. **超模空间上的超对称 Ward 恒等式。** 同一套形式论证搬到超流形（积分形式/外微分/Stokes 的推广是标准事实，今天不证）。引力微子零态生成元 $\mathcal W=\exp(ik\cdot X)\zeta^\alpha S_\alpha$，$k\cdot\Gamma\zeta=0$；$k=0$ 可取 $\mathcal W=S_\alpha$ 且 $V_1=\{Q,S_\alpha\}=0$。于是 $0=\int_{\mathfrak M}F=\int_{\mathfrak M}dF_S=\int_{\partial\mathfrak M}F_S$。必须逐分量评估 $\partial\mathfrak M_{g,n}=\bigcup D_i$；多数 $D_i$ 不贡献，必要条件是在壳动量（未展开）。[t=00:25:36–00:31:02]
8. **从边界读出超荷；Goldstone 费米子与破缺。** 若边界一侧只含 $S_\alpha$ 与恰一个 $V$，左部路径积分换成线性有效算符 $\{Q_\alpha,V\}$，这定义时空超荷 $Q_\alpha$。只含这类项时得 $0=\sum_i\langle V_1\cdots\{Q_\alpha,V_i\}\cdots V_n\rangle$。但还可一侧只有 $S_\alpha$：从真空产生 Goldstone 费米子再耦到所有 $V$，使 Ward 恒等式有额外项，超对称可自发破缺。讲者引旧分析：一圈阶 SO(32) 异弦紧化到 Calabi–Yau 可出现；Dine–Ichinose–Seiberg、Atick–Dixon–Sen。最后强调：把费米顶点算子当世界面上的守恒流并不真正正确。[t=00:31:02–00:34:14]
9. **问答。** ① orbifold 的 twist 场只扭曲物质量场，抽象上无移动障碍；把 spin field 当普通 twist 场是过度简化，树图可蒙混，圈图复杂——1980 年代教训。② “没有守恒律”是指不要当世界面守恒流；时空守恒律仍在，忽略超模时流图像可用，圈图超模重要。③ picture changing 在超几何核心；超流形上所积是“积分形式”，可视为微分形式的 picture-changed 版本；对“非幂零图像变换算符如何与 Stokes 相容”的追问，讲者坦言不够确定问题，无快速答复，建议会后谈。[t=00:34:13–00:38:01]

完整中文展开、公式、引文、问答口径见 [讲记 PDF](notes/VLN-019_超对称为何与众不同_中译讲记_v1.pdf)。

## 产物清单

| 路径 | 内容 |
|---|---|
| [notes/VLN-019_超对称为何与众不同_中译讲记_v1.pdf](notes/VLN-019_超对称为何与众不同_中译讲记_v1.pdf) | **主交付**：19 页 XeLaTeX 讲记，8 节固定结构、7 个主题小节＋问答选记、关键公式、术语、17 段时间轴、方法边界 |
| [notes/main.tex](notes/main.tex) | 可独立 XeLaTeX 编译的中文源码 |
| [source/VLN-019_en_zh.jsonl](source/VLN-019_en_zh.jsonl) | **225 条**机器可读语料：`id,t_start,t_end,frame,en_raw,en,zh,raw_idx,asr_segments,section,kind,confidence,uncertainty,source_tier`；`B0001…B0225` |
| [source/VLN-019_en_zh.md](source/VLN-019_en_zh.md) | 同语料双语人读版，按 8 节分组，逐块起止秒、PDF 页、置信度 |
| [source/VLN-019_zh_全译.md](source/VLN-019_zh_全译.md) | 中文完整全译（约 1.08 万字符含标点，按块非摘要） |
| [source/terms.tsv](source/terms.tsv) | 四列术语：en/zh/仓内 T 号或“本条目新增”/说明；已有号逐个对 `01_corpus_zh/数语规范/TERMS.tsv` 校验 |
| [source/timeline.jsonl](source/timeline.jsonl) | 17 段连续主题时间轴，覆盖 0–2281.06 s，含 gist、起止块、cite |
| [source/slides_shown.tsv](source/slides_shown.tsv) | 98 个实际投屏状态：显示序号、匹配 PDF 页、起止秒、是否重看；是口述 `frame` 的底表 |
| [source/corrections.tsv](source/corrections.tsv) | 原始 `en_raw` 与轻校 `en` 的逐块对照（只列确有改动的块；保留原词时可查） |
| [source/metadata.json](source/metadata.json) | 权威元数据、媒体参数、来源/许可、ASR与对页参数、统计、质量口径 |
| [source/review_notes.md](source/review_notes.md) | 身份/时间/对页取证、公式核读清单、ASR 易错清单与校译置信度边界 |
| [tools/](tools/) | `paths.py`、`fetch.py`、`asr.py`、`scan_slide_changes.py`、`match_slides.py`、`build_corpus.py`、`write_metadata.py`、`verify_delivery.py`、使用说明 |
| [.gitignore](.gitignore) | 排除 `_local/`、编译中间文件、Python 缓存；只放行命名交付 PDF |

`_local/`（不入库）实际保留：`media/p10_video.m4s`（364930147 B）、`p10_audio.m4s`（36332312 B）、来件 PDF 与公开镜像副本、Bilibili view/playurl JSON、原始 `asr/v3.json/.srt`、`analysis/frame_trace.tsv`（11430 行）、`slide_matches.tsv`、`slide_timeline.json`、`frames/states/` 与 `deck_render/` 的本地分析图、本地校译 `translate/parts*.jsonl`。原始材料可据公开链接与 `tools/` 重建，不随仓分发。

## 视频与 PDF 对页：这次比“抽帧估页”多做了什么

- **身份不是靠标题猜。** 合集第 10 P 画面左下角始终是 Strings 2013 会标与 Sogang University, Seoul, 24–29 June, 2013 会期；右侧第一张显示 PDF p1（Why Supersymmetry is Different / Edward Witten / Strings 2013, Seoul），00:01:00 右半屏文字与 p3 一致，00:05:00 的规范不变性公式即 p24；口述依次覆盖玻色弦、BRST、超弦 Ramond，和 PDF 全部 94 张可见叠层页吻合。
- **帧差只给候选，PDF 匹配才给页号。** 5 Hz、11430 个采样；右侧投影窗灰度均差 >0.45 得 100 个候选。开场有约 15.6 s 纯讲者镜头，约 2046.0 s 导播切全屏讲者，之后无幻灯片。将每个稳定状态的代表帧（777×599 面板，下采样 263×200）与 96 页 PDF 同尺寸渲染逐页做归一化相关，最佳页从头到尾给 p1–p94；开头回翻序列 p1,2,3,4,5,6,5,4,5,6,7 保留；p59、p66 各有一个候选只是光标/鼠标移动，最佳页未变，剔除。最终 **98 个显示状态、94 个不同页、p95–96 未显示**。每块口述的 `frame` 取该块时间中点所处状态；跨界句仍只记单页，因此只作导航锚点，不是逐句精确同步。
- **手绘/位图页。** PDF p76–p82、p87–p89 含嵌入位图（边界退化示意图、$\partial\mathfrak M$ Ward 恒等式、两类边界贡献图）；它们不是文字层乱码，已打开原页核读并在讲记中文字描述（p78 的 Ward 恒等式、p81/88 两类图、p89 Goldstone fermion 与小字文献）。位图/整页原图不入库。
- **可复算。** 见 [tools/README.md](tools/README.md) 与 `source/review_notes.md`。

## 校订与已知边界（请先读）

- **B 级，不是人工听校稿。** `en_raw` 是 large-v3 原样拼接；`en` 是去掉明显 ASR 误听/口头重复、整理残句后的可读口语英文；`zh` 是逐块完整全译（含犹豫、更正、自嘲、问答）。225 块中 high 215、medium 9、low 1，全部 medium/low 条目及理由见 `source/metadata.json` 与 `source/review_notes.md`；high 只表示该块语言层校译把握，不代表数学已独立核验。唯一 low 块 B0113 是 ASR 在切块边界的重复回波，已显式标成非独立言语而不冒充译文。
- **不把讲者的报告当场外证明。** “超流形上的微分形式积分/外微分/Stokes 定理是标准事实、今天不证”；“多数 $D_i$ 不贡献，必要条件是流经奇点动量一般在壳，今天没时间解释”；“纯规范脱耦的边界项无大困难”都按报告声明记录，未补出证明。Goldstone 贡献的 SO(32) 异弦一圈例子按讲者所引旧文献记录，未在本次重新计算。
- **原文措辞留痕。** p89 写 Goldstone fermion，p93 写 Goldston boson，口述 ASR 在该处也像 boson；本稿保留两处原字面并在讲记脚注标出，不静默纠正。ASR 还把几处 Ramond 听成 Riemann/Raman/Riemold；这些是明显的同音/模型误听，英文层按上下文校正并记 uncertainty，中文不据此改写物理。
- **问答题。** 前两问较清楚；第三问起提问者与 Witten 话语在单路 ASR 中粘连，有“…”、“〔不清〕”与 uncertainty，不编造提问者身份或完整问题。讲者本人说“不够确定你到底在问什么/没有快速答复”，这是问答的明确边界。
- **没有 A 级依据。** 未逐句人工回听、未第二人独立校译、未把 30 处以上公式逐符号对照原录像。手绘图的描述为整理者据原页与口述，非讲者审定。引用关键公式、讲者认识论措辞或问答原话，请回原 PDF/录像时间锚点；本包只宜作为研究检索与导读线索。

## 复现

见 [tools/README.md](tools/README.md)。最短复核：

```powershell
cd 13_lecture_notes\VLN-019_witten2013_whysusy
python tools\verify_delivery.py                # 只读已发布层，离线结构自检
cd notes; xelatex -interaction=nonstopmode main.tex   # 三遍
```

原始权重、视频与 PDF 不在仓内；`VLN_MODEL` 指向本机合法取得的任何 faster-whisper large-v3 CTranslate2 目录。构建脚本不写死个人路径。

## 权利与引用

建议引用：

> Edward Witten, *Why Supersymmetry is Different*, Strings 2013, Sogang University, Seoul, June 2013. Slides: <https://member.ipmu.jp/yuji.tachikawa/stringsmirrors/2013/Witten.pdf>. Public video re-upload: Bilibili `BV1TV41167Gf` p10 (cid 208822841, 2020-07-04). 中文讲记与视频语料：数译仓库 VLN-019 v1.0（2026-12-20，B 级待校）。

原始录像、音频、PDF 幻灯片、截帧与未校 ASR 草稿版权归 Edward Witten / Strings 2013 主办方；本仓不发布原始媒体或幻灯片页图，只发布自写讲记、校订译文、术语、时间轴与脚本。条目属 `13_lecture_notes` 视频栏实验项目，与正式 `08_source_code/`、`datasets/` 隔离。若权利人要求调整，按 `04_playbook/24` §9 处理。

时间说明：本 README 的正文时间锚点为 `[t=hh:mm:ss]`；显示状态表与完整逐块时间以此处链接的 `source/` 文件为准。
