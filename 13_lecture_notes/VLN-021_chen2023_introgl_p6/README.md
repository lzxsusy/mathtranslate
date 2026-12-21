# VLN-021 · 陈麟 · Introduction to Geometric Langlands Theory（2023-10-24，Lecture 7: Laumon's sheaf）

> **PACM 上传第 6 条（队列 V19，seq 25）；课堂第 7 讲 Laumon's sheaf**。前五讲已把 Whittaker 对象、几何平均与 Fourier 下降铺好，本讲开始造 Whittaker 路线里的可控替身：对秩 $n$ 局部系统 $E$，在曲线 $X$ 的挠层叠 $\Tor$ 上定义反常层 $L_E$。上半场从 $\delta_E\to W_E\to\Aut_E$ 的困难出发，重述几何 Satake 与几何 Casselman–Shalika，说明局部 Whittaker 范畴由 $W_0$ 卷积生成，从而希望 $W_E=s_E*W_0$，其中 $s_E$ 是扭曲的正则表示型对象，并在正 Hecke 轨迹上来自某个 $L_E$。下半场定义 $\Tor$、用 Quot 图册证明 $\Tor_d\simeq[\Quot^{\circ,d}_{\cO_X^{\oplus d}}/\GL_d]$，在 $\A^1$ 上认出 $\mathfrak{gl}_d/\GL_d$，按分拆分层，构造带完全旗的 $\widetilde{\Tor}_d$ 与 Springer–Laumon 层 $\Spr_d^E=\pi_!o_d^*(E^{\boxtimes d})[d]$，最后取 $S_d$ 的平凡同型分量定义 $L_d^E=(\Spr_d^E)^{S_d}$。**仅自撰中文导读，不是逐字稿**。
>
> **交付**：12 页中文导读 [PDF](notes/VLN-021_讲义导读_v1.pdf)（源 [main.tex](notes/main.tex)）＋ [24 段时间轴](source/timeline.jsonl)＋ [36 条术语](source/terms.tsv)＋ [工具与复现](tools/README.md)。**质量等级 B（可用待校）**。

## 元数据卡（规程 24 §4）

| 字段 | 值 |
|---|---|
| `id` | VLN-021 |
| `题名` | *Introduction to Geometric Langlands Theory*，课堂第 7 讲“Laumon's sheaf”（2023 秋清华课程） |
| `讲者/机构` | 陈麟（Lin Chen）／清华大学丘成桐数学科学中心（YMSC） |
| `场合` | 清华大学 2023 秋课程；PACM 课程录像页上传第 6 条；课程主页列为 Lecture 7: Laumon's sheaf，黑板开场题 Laumon's sheaf / Construction |
| `日期` | 2023-10-24（录像右下日期戳；上一条 2023-10-19，下一条 2023-10-26） |
| `来源` | PACM 课程录像页 <https://archive.ymsc.tsinghua.edu.cn/pacm_course?html=Introduction_to_Geometric_Langlands_Theory.html>，文件 `2023.10.24.mp4`；课程主页 <https://windshower.github.io/linchen/teaching/f2023.html> |
| `时长` | 01:35:12（PyAV 实测 5,712.20 s ≈ 95.20 min；时间轴整数秒 0–5,712；含开场、约 00:45:40 的短休与收尾问答） |
| `讲义规模` | 录像为**实体黑板手写、无投屏幻灯片**；无对应单讲 deck。只读核对课程修订讲义（戴文晗记录，2025-08-08 修订，85 页）第 4 章 §4.1–4.6（印刷 pp.26–29）；本条目发布 12 页导读、24 段时间轴、36 条术语；1,031 个原始 ASR 片段仅本地定位 |
| `语言` | 板书与讲授：英语；导读、术语表：中文（既有术语照库内定译并照录等级/状态，新词只在本条登记） |
| `提取日期` | 2026-12-21（取流、全片转写、抽帧、撰写、编译与闸门） |
| `工具链` | Python 3.12 / PyAV / faster-whisper large-v3（CTranslate2，CUDA float16，4 块，断点续跑）→ 关键帧与课程修订讲义只读核对 → XeLaTeX/ctexart 两遍 → `tools/verify_delivery.py` |
| `质量等级` | **B（可用待校）**：1,031 个原始片段、约 9,096 词只作定位；远场 ASR 对术语、人名、符号误听很多，数学内容按 26 个时间点关键帧抽读与官方修订讲义 §4.1–4.6 互证后重述；未逐句回听，未做 A 级 30 处逐符号核对 |
| `权利` | PACM 页声明不得商用、未经许可不得转载。本条目只做自撰中文导读、术语、章节时间轴、短小转述与带时间戳出处；**不出逐字稿/英中对照，不转载板书截图**。录像、抽帧、ASR、参考讲义只在 `_local/`（不入仓） |
| `复核` | 2026-12-21：XeLaTeX 两遍 0 error（12 页，0 Overfull、0 Missing character、0 未定义引用）；`tools/verify_delivery.py` 检查元数据、时间轴、术语、405 个正文时间锚点（301 个去重时刻）、隔离与 PDF；实看渲染页并抽读 26 个时间点原/放大帧。**仍为 B 级** |

## 这一讲讲什么

**开场与动机（00:00–00:30）。** 固定光滑射影连通曲线 $X$ 上秩 $n$ 的局部系统 $E$，记 $\Tor$ 为 $X$ 上挠层叠；本讲要定义并解释 $L_E\in\Perv(\Tor)$ `[t=00:00:00]` `[t=00:00:30]` `[t=00:01:10]`。上一轮图景希望从谱侧摩天层 $\delta_E$ 出发，经整体化得 Whittaker 对象 $W_E$，再沿平均得到 $\Aut_E$ `[t=00:03:13]`。但直接用无界导出范畴定义的 $W_E$ 是无限维对象，当时缺少可用的 $t$-结构/同调工具，无法计算 `[t=00:04:20]` `[t=00:05:03]` `[t=00:21:31]`。于是 FGKV 那一代改用几何 Satake 造可控反常层 $L_E$，作为 $W_E$ 的替身 `[t=00:05:37]` `[t=00:36:40]`。

**局部输入（00:06–00:30）。** 几何 Satake 给幺半等价 $\Perv_{G(\cO_x)}(\Gr_{G,x})\simeq\Rep(\check G)$，支配余权 $\lambda$ 的 Schubert IC 层对应最高权表示 $V^\lambda$ `[t=00:06:32]` `[t=00:08:43]`。几何 Casselman–Shalika 给 $\Wh(\dot{\Gr}_{G,x})\simeq\Rep(\check G)$，$W_\lambda\leftrightarrow V^\lambda$，且与卷积作用相容 `[t=00:10:08]` `[t=00:10:44]`。Whittaker 轨道写作 $S^\lambda=\dot N(K_x)t_x^\lambda\dot G(\cO_x)/\dot G(\cO_x)$；其上存在 Whittaker 等变局部系 iff $\lambda$ 支配，等价于稳定化子含于特征核 `[t=00:12:24]` `[t=00:14:43]`。支配时该层唯一到张量一维局部系，并有清洁延拓 $j_!W_\lambda\simeq j_*W_\lambda$ `[t=00:16:29]` `[t=00:23:18]`；一维模型是 $\A^1\subset\mathbb P^1$ 上 Artin–Schreier 层的边界茎消失 `[t=00:18:36]` `[t=00:19:24]`。FGKV 用 $W_0$ 与表示侧对象卷积证明了整个局部图景，所以局部 Whittaker 范畴由 $W_0$ 生成 `[t=00:25:19]` `[t=00:29:54]`。

**整体化的愿望与正部分（00:30–00:46）。** 因而希望 $W_E\simeq s_E*W_0$，其中 $s_E$ 是在每点纤维像 $\cO(\check G)$、随点移动被 $E$ 扭曲的正则表示型对象 `[t=00:30:23]` `[t=00:32:24]`。把 $\cO(\check G)$ 当 ind-对象作几何 Satake，得到局部球 Hecke 核；整体化应在分类“两丛+泛型等同”的 Hecke 叠上 `[t=00:34:17]` `[t=00:35:10]`。只取由正则映射给出的正 Hecke 轨迹，其普遍核从 $\Tor$ 上一个层拉回，这就是 $L_E$ `[t=00:35:51]` `[t=00:36:23]`。$\GL_n$ 的正部分是 $\mathrm{Mat}_{n\times n}(\cO_x)\cap\GL_n(K_x)$ 模 $\GL_n(\cO_x)$，允许逆有极点；可用中心移位覆盖整个仿射 Grassmann 形 `[t=00:40:24]` `[t=00:40:42]` `[t=00:43:27]`，但此法直接用 $\GL_n$，不直接对 $\SL_n$ `[t=00:44:39]`。

**挠层、分层、旗标与定义（00:46–01:35）。** $\Tor(S)$ 是 $S$-平坦且几何纤维皆挠的凝聚层叠，按长度 $\Tor=\bigsqcup_d\Tor_d$ `[t=00:46:55]` `[t=00:48:04]`。由 Quot 概形开部分 $H^0$ 同构，$\Tor_d\simeq[\Quot^{\circ,d}_{\cO_X^{\oplus d}}/\GL_d]$ `[t=00:49:26]` `[t=00:52:07]`；$X=\A^1$ 时 $\Tor_d\simeq\mathfrak{gl}_d/\GL_d$ `[t=00:53:16]` `[t=00:55:12]`，因而按整数分拆分层就是 Jordan 分块图景 `[t=00:57:41]` `[t=00:59:11]`。单块开轨迹对应正则幂零方向，正则半单是支撑无重、远离对角线的开轨迹 `[t=01:04:03]` `[t=01:05:07]`。模仿 Grothendieck–Springer/Springer，设 $\widetilde{\Tor}_d$ 分类长度 1 逐级商的完全旗，忘旗映射 $\pi:\widetilde{\Tor}_d\to\Tor_d$ 正常，有序支撑映射 $o_d:\widetilde{\Tor}_d\to X^d$ 与 $s_d,r_d$ 构成交换图 `[t=01:16:44]` `[t=01:18:31]`。定义
\[
\Spr_d^E:=\pi_!\,o_d^*(E^{\boxtimes d})[d]\in\D_c^b(\Tor_d),
\]
它应为 $\Tor_d^{\rss}$ 上局部系统的中间延拓 `[t=01:18:57]` `[t:01:19:28]` `[t:01:20:44]`。该层带 $S_d$ 单值作用，最后定义
\[
L_d^E:=\Hom_{S_d}(\triv,\Spr_d^E)=(\Spr_d^E)^{S_d}\in\Perv(\Tor_d),\qquad L_E|_{\Tor_d}=L_d^E
\]
`[t=01:22:13]` `[t=01:22:38]` `[t=01:23:10]`。讲者在 `[t=01:24:29]` 明说时间不够，讲到这里就停；`[t=01:34:44]` 再次说下一次计算 $L_E$ 在各轨迹上的茎/纤维。**本讲没有给出局部公式或证明其纤维像对偶群正则表示；那属于下一讲。** 官方修订讲义 §4.7–4.11 的后续内容只作范围辨识，未冒充本讲成果。

## 产物清单

| 路径 | 内容 |
|---|---|
| [notes/VLN-021_讲义导读_v1.pdf](notes/VLN-021_讲义导读_v1.pdf) | **主交付**：12 页 A4 自撰中文导读；元数据、导读、十步论证线、八个主题小节、伏笔/问答/方法警戒、术语表、24 段时间轴、方法与可信度、参考文献 |
| [notes/main.tex](notes/main.tex) | XeLaTeX/ctexart 同步源；讲者观点以 `[t=hh:mm:ss]` 标注，超出录像口述的记号解释与提醒用“整理者按”区分；正文 405 个时间锚点、301 个不同时刻 |
| [source/timeline.jsonl](source/timeline.jsonl) | 24 行主题时间轴：`seq,t0,t1,t0_str,t1_str,kind,title,gist,cite`；整数秒首尾相接 0–5712，含开场、短休、问答 |
| [source/terms.tsv](source/terms.tsv) | 36 条术语：`id,en,lang,zh,level,status,basis,t_first,source`；20 条引用库内既有行并照录等级/状态（13 A confirmed、1 A frozen、2 I frozen、2 B frozen、1 B candidate、1 D candidate），16 条标“新词待裁定”仅本条登记，不改全局表 |
| [tools/README.md](tools/README.md)、[tools/fetch.py](tools/fetch.py)、[tools/probe.py](tools/probe.py)、[tools/grab.py](tools/grab.py)、[tools/asr.py](tools/asr.py)、[tools/transcript.py](tools/transcript.py)、[tools/paths.py](tools/paths.py)、[tools/verify_delivery.py](tools/verify_delivery.py) | 公共课程页取流（标准库 Range 续传）、判形态与抽帧、GPU ASR、仅本地转写整理、交付自检；路径走环境变量/相对位置，无本机绝对路径 |
| `.gitignore` | 排除 `_local/`、LaTeX/Python 中间产物、模型权重 |

`_local/` 本机留有录像 223,899,654 B、8 张探针帧、24 张抽帧与 24 张只读放大图、官方修订讲义 PDF/文本、1,031 原始段 ASR；均不入仓。`source/` 只发布时间轴、术语，没有 ASR 原文、逐字稿或英中对照。

## 闸门与自检（2026-12-21）

- **XeLaTeX 两遍**（jobname `VLN-021_讲义导读_v1`）：两遍均 exit 0；输出 12 页 A4；日志 0 error、0 Overfull、0 Missing character、0 undefined references。有少量 Underfull 断行间距提示（排版留白，不溢出、不缺字）与 hyperref 对含数学的中文节标题的书签 Unicode 提示。已用 `latex_look` 实看渲染页（封面/元数据、正文公式页、术语表与参考文献末页），PDF 与 `main.tex` 同步。
- **条目自检**：在条目根目录运行 `python tools/verify_delivery.py`，检查元数据、时间轴连续 0–5712、24 段 cite 均落段内、术语库内对齐/新词无重名、正文 405 个锚点（301 个去重时刻）、`_local/` 未跟踪且忽略、PDF 头/页数/日志一致。实测输出 `RESULT: PASS (64 passed, 0 failed)`。
- **仓库级闸门**：本工作树接手时已有大量他人未提交改动（`08_source_code/`、`datasets/`、`04_playbook/`、`kb/`、`11_card_audit/`、`site/`、`plugins/` 等），且 `13_lecture_notes/` 下已有他人的未提交队列/文档/条目改动。故不替他人 `--write` 全仓；本轮只提交条目目录、定向队列行及按我们提交后的 HEAD 重建的清单（若共享状态允许），所有仓库级结果如实写入值班汇报。

## 已经知道的口径与边界

1. **B 级、非逐字稿。** PACM 权利口径只允许自撰中文导读；`[t=hh:mm:ss]` 是录像容器时间，不是右下墙上日期钟，也不是逐字引文。ASR 仅本地定位，不发布。未逐句回听，未做 A 级 30 处系统逐符号核验。
2. **ASR 误听很多。** large-v3 把 Laumon 写成 Lamont，把 Grothendieck–Springer、flag、clean、nilpotent、semisimple、Quot 等词写成多种无意义串，把 $j_!$、$j_*$、$\rho$、$S_d$、$\wedge$ 等符号读乱；约 01:32 的符号/平凡表示讨论仅有部分可辨。已按黑板与修订讲义纠正常规术语，无法逐字复原的归一化移位公式只在整理者按中说明，不猜写。
3. **本讲只讲到定义。** 录像 01:24:53 之后是问答与收尾，没有进入官方讲义 §4.7–4.11 的局部分解、与仿射 Grassmann 形 Schubert 层的比较及 Springer 理论证明。本讲者明确说下一次计算 $L_E$ 的纤维/茎；本条目未把后续书面内容当成本讲已完成。
4. **讲次错位。** 队列 V19 的“第 6 讲”指 PACM 上传第 6 条（2023-10-24）；课程主页与黑板题名表明课堂是 Lecture 7“Laumon's sheaf”。上一条 V18 自题 Lecture 6“Whittaker II”，下一条 V20 对应 2023-10-26（课程主页 Lecture 8“Laumon's sheaf II”）。本条目按课程主页/黑板称第 7 讲，同时保留队列上传序号，不改旧行。
5. **编号只增不改。** 接手时 `13_lecture_notes/` 已有两个目录同为 VLN-020（旧 2023-10-19 陈麟条目与 2026-12-21 19:16 新建的胡昊宇科普条目）；不重命名、不改旧行，本条目取当前最大号的下一可用号 **VLN-021**，只新增本目录。BLK 号未动。
6. **术语不回写全局。** 新词只在 `source/terms.tsv` 登记“新词待裁定”；库内既有条目仅引用，冻结/候选等级与状态照录，不改全局既有行。
7. **今晚只完成第一单元，第二单元按规则顺延。** V19（本单元）实测 5,712.20 s＝95.20 min，不超过 100 min，仍按一个单元计。其后续排列的 V20 是 PACM 下一条 `2023.10.26.mp4`，2026-12-21 22:31 远端 PyAV 实测容器 6,295.16 s＝104.92 min（>100 min）。两单元实长合计 12,007.36 s＝200.12 min＞180 min；依 §2/§11“先完整做完第一个，总时长≤180，超了把第二个顺延”，**V20 未开工、status 保持 `排队`，note 记实测时长与顺延原因，不跳号找更短替代**。因此本晚只交付一个完成单元，不虚报两单元。
8. **队列共享脏行的归属。** 接手时 `queue/视频语料队列.tsv` 已有他人未提交的 G02（BLK-009）新增行及旧档段落后改；本条目只改 V19 行（进行中→已完成）并给 V20 追记顺延实测备注，提交时用仅含本两行变更的补丁/独立 blob 入索引，不带走 G02 或他人文档/统计改动。同理，`13_lecture_notes/README.md` 已有他人未提交的 BLK-009 行与空行改动；若追加本条目索引行，也只入索引本行 hunk，其余留在工作树。

## 复现与引用

命令、依赖与环境变量见 [tools/README.md](tools/README.md)。交付自检在条目根目录运行 `python tools/verify_delivery.py`。

> 陈麟（Lin Chen）, *Introduction to Geometric Langlands Theory*, Lecture 7: Laumon's sheaf（2023 秋，清华大学），PACM 录像 `2023.10.24.mp4`，2023-10-24。中文导读：数译仓库 **VLN-021**（v1.0，2026-12-21，B 级可用待校，仅中文导读）。

本条目属 `13_lecture_notes` 视频语料实验（测试项目）。自产中文叙述、术语、时间轴、脚本按仓内 A 类口径；讲者观点、板书与公式的内容权利归原作者，引用均带时间锚点；原始媒体、帧图、ASR 原件与参考讲义不转载。
