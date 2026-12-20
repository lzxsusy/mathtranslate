# VLN-020 · 陈麟 · Introduction to Geometric Langlands Theory（2023-10-19，Lecture 6: Whittaker II）

> **PACM 上传第 5 条（队列 V18，seq 24）；录像黑板自题“Lecture 6: Whittaker II”**。这是 Whittaker 主题的第二讲：先把几何侧的泛型 $N/B$-约化、彩色除子与整体 Whittaker 层定义清楚，再按 $T(K)$-轨道分类全部退化 Whittaker 特征，用扩充 Piatetski-Shapiro–Shalika 定理与沿 mirabolic 的迭代 Fourier 变换解释平均定理，最后引入以凝聚层截面向量紧化的有限型模型和相继 Fourier–Deligne 变换。**仅自撰中文导读，不是逐字稿**。
>
> **交付**：13 页中文导读 [PDF](notes/VLN-020_讲义导读_v1.pdf)（源 [main.tex](notes/main.tex)）＋ [20 段时间轴](source/timeline.jsonl)＋ [36 条术语](source/terms.tsv)＋ [工具与复现](tools/README.md)。**质量等级 B（可用待校）**。

## 元数据卡（规程 24 §4）

| 字段 | 值 |
|---|---|
| `id` | VLN-020 |
| `题名` | *Introduction to Geometric Langlands Theory*，课堂第 6 讲“Whittaker II”（2023 秋清华课程） |
| `讲者/机构` | 陈麟（Lin Chen）／清华大学丘成桐数学科学中心（YMSC） |
| `场合` | 清华大学 2023 秋课程；PACM 课程录像页上传第 5 条；黑板自题 Lecture 6 Whittaker II |
| `日期` | 2023-10-19（录像右下日期戳与容器元数据；上一条 2023-10-17，下一条 2023-10-24） |
| `来源` | PACM 课程录像页 <https://archive.ymsc.tsinghua.edu.cn/pacm_course?html=Introduction_to_Geometric_Langlands_Theory.html>，文件 `2023.10.19.mp4`；课程主页 <https://windshower.github.io/linchen/teaching/f2023.html> |
| `时长` | 01:39:05（PyAV 实测 5,945.48 s ≈ 99.09 min；时间轴整数秒 0–5,945；含开场、约十分钟课间与结尾问答） |
| `讲义规模` | 录像为**实体黑板手写、无投屏幻灯片**；无对应单讲 deck。只读核对课程讲义（戴文晗记录，2025-08-08 修订，85 页）第 3 章 §3.6–3.10（印刷 pp.22–26）；本条目发布 13 页导读、20 段时间轴、36 条术语；888 个原始 ASR 片段仅本地定位 |
| `语言` | 板书与讲授：英语；导读、术语表：中文（既有术语照库内定译并照录等级/状态，新词只在本条登记） |
| `提取日期` | 2026-12-20（取流、转写、抽帧、撰写、编译与闸门） |
| `工具链` | Python 3.12 / PyAV / faster-whisper large-v3（CTranslate2，CUDA float16，3×1800 s + 545 s 分块，断点续跑）→ 关键帧与课程讲义只读核对 → XeLaTeX/ctexart 两遍 → `tools/verify_delivery.py` |
| `质量等级` | **B（可用待校）**：888 个原始片段、约 9,571 词只作定位；远场 ASR 对术语、人名和公式误听极多，数学内容按 25 个时间点板书抽读与官方修订讲义 §3.6–3.10 互证后重述；未逐句回听，未做 A 级 30 处逐符号抽核，几何路线图中的未证部分不写成已证 |
| `权利` | PACM 页声明不得商用、未经许可不得转载。本条目只做自撰中文导读、术语、章节时间轴、短小转述与带时间戳出处；**不出逐字稿/英中对照，不转载板书截图**。录像、抽帧、ASR、参考讲义只在 `_local/`（不入仓） |
| `复核` | 2026-12-20：XeLaTeX 两遍 0 error（13 页，0 Overfull、0 Missing character、0 未定义引用）；`tools/verify_delivery.py` 检查时间轴、术语、481 个正文时间锚点、隔离与 PDF；抽读 25 个时间点原帧并与官方修订讲义 §3.6–3.10 只读对照。**仍为 B 级** |

## 这一讲讲什么

**上半场：把上一讲的图景写成对象。** 先用约六分钟复习经典函数域版本：$W_\sigma$ 是局部 Casselman–Shalika 解的限制直积，沿 mirabolic $Q_1=L_1\ltimes V$ 平均得到 $f_\sigma$，扩充 Piatetski-Shapiro–Shalika 自守性使 $f_\sigma$ 实际左 $G(K)$-不变 <span>[t=00:03:12]</span>。几何侧引入带泛型 $N$-约化的 $\Bun_G^{N\gen}$ 与带泛型 $B$-约化的 $\Bun_G^{B\gen}$；泛型 $N$-约化等价于诱导环面丛的泛型平凡化，也即余权幺半群的着色除子 $\operatorname{Div}_\Lambda$。固定环面丛后，扭扭曲的 $\Bun_N$ 是逐级商为 $\Omega_X^{n-i}$ 的完全旗；相邻扩张的留数求和给出 $\ell:\Bun_N\to\mathbb G_a$，拉回 Artin–Schreier 层得整体 Whittaker 层。讲者陈述几何平均函子
\[
\Av_!:\D(\Bun_G^{N\gen})^{\Wh}\xrightarrow{\ \sim\ }\D(\Bun_G^{Q_1\gen})_{\cusp}
\]
应为等价，并把它放进局部 Whittaker–Satake、手征积分、谱侧 $\delta_E$ 与 $\operatorname{QCoh}(\LocSys_{\check G})$、$\Aut_E$ 的预期图景。几何 Langlands 猜想部分只是画框架，不是本讲所证。

**中段：所有退化特征一起看。** $N(K)^\perp=\{\chi:N(\A)\to\Ql^\times\mid\chi|_{N(K)}=1\}_{\mathrm{sr}}\simeq K^{\oplus(n-1)}$。$T(K)$ 按简单根坐标作用，其轨道由哪些坐标非零决定，等价于 $J\subset\Delta$ 或标准抛物 $P\supset B$，共 $2^{n-1}$ 个；代表特征 $\Psi_P$ 在该抛物 Levi 的简单根上非零。对极大抛物 $Q$ 型 $(n-1,1)$，扩充 PSS 定理给出到所有 Fourier 系数空间的映射（不变量为 $Z_M(K)\ltimes N(\A)$，特征 $\Psi_P$）；限制到尖点部分时所有退化分量消失，只剩 $P=G$ 的非退化项，故蕴含原定理。证明沿 $Q_1$ 的向量部分 $V$ 作 Fourier 变换：$L_1(K)\simeq\mathrm{GL}_{n-1}(K)$ 在 $V(K)^\perp$ 上仅有经开特征 $\eta_{n-1}$ 的轨道（稳定子 $Q_1'$）与零特征闭轨道（稳定子 $L_1(K)$）。Fourier 分解把 $C^\infty(Q_1(K)\backslash G(\A))$ 分成相应的两块；尖点性逐层杀掉闭轨道项，开项再次是秩 $n-1$ 的 Whittaker 型空间。$n=2$ 是基点，$n\ge3$ 归纳下降，最终仅泛型 Whittaker 系数存活。

**下半场：用凝聚层紧化，让下一次 Fourier 变换有有限型底空间。** 函数论迭代的范畴影子是到“粘合扩张 Whittaker 范畴”的全忠实函子；讲者以 $\D(\mathbb A^1)\ne\D(\mathbb G_m)\times\D(\{0\})$ 说明不能只取直积。又特别警告：全忠实嵌入取迹后并不自动给函数空间的单射，他自承周二曾误用此推理。为把泛型 $Q_1$-约化的有理向量正则化，考虑 $s:\Omega_X^{n-1}\to M$ 泛型非零；得到
\[
0\to\Omega_X^{n-1}\xrightarrow{s}M\to M'\to0,
\]
其中 $M'$ 是秩 $n-1$ 的凝聚层而不必局部自由。Serre 对偶给出
\[
\Ext^1(M',\Omega_X^{n-1})^\vee\simeq\Hom(\Omega_X^{n-2},M'),
\]
它正是下一秩 Fourier 变换所在的对偶向量空间。对 $m=n,\ldots,2$ 引入带 $\Omega_X^{m-1}\to F$ 截面的紧化凝聚层叠 $\Coh'_m$ 与纤维为 $\Ext^1$ 的相对向量叠 $\mathcal E_m$，限制到泛型非零截面后逐次作 Fourier–Deligne 变换，每步降一秩，最终秩一端的对象被迫是 Whittaker 层，即 Laumon 构造所用的紧化 Whittaker 归一化。反向抬高秩回到 $\Aut_E$ 还需证明每步反常性、用中间延拓、缩到小开集 $C_k$ 并凭 Hecke 特征性扩出；讲者在结尾问答坦言这些技术细节尚未完全掌握，本导读只作预告。

## 产物清单

| 路径 | 内容 |
|---|---|
| [notes/VLN-020_讲义导读_v1.pdf](notes/VLN-020_讲义导读_v1.pdf) | **主交付**：13 页 A4 自撰中文导读；元数据、导读、八步论证线、八个主题小节、伏笔/问答/方法警戒、术语表、20 段时间轴、方法与可信度、参考文献 |
| [notes/main.tex](notes/main.tex) | XeLaTeX/ctexart 同步源；讲者观点以 `[t=hh:mm:ss]` 标注，超出录像口述的记号解释与提醒用“整理者按”区分；正文 481 个时间锚点、386 个不同时刻 |
| [source/timeline.jsonl](source/timeline.jsonl) | 20 行主题时间轴：`seq,t0,t1,t0_str,t1_str,kind,title,gist,cite`；整数秒首尾相接 0–5945，含开场、课间噪声边界与收尾问答 |
| [source/terms.tsv](source/terms.tsv) | 36 条术语：`id,en,lang,zh,level,status,basis,t_first,source`；19 条引用库内既有行并照录等级/状态（15 confirmed、3 frozen、1 candidate），17 条标“新词待裁定”仅本条登记，不改全局表 |
| [tools/README.md](tools/README.md)、[tools/fetch.py](tools/fetch.py)、[tools/probe.py](tools/probe.py)、[tools/grab.py](tools/grab.py)、[tools/asr.py](tools/asr.py)、[tools/transcript.py](tools/transcript.py)、[tools/paths.py](tools/paths.py)、[tools/verify_delivery.py](tools/verify_delivery.py) | 公共课程页取流（Range 续传）、判形态与抽帧、GPU ASR、仅本地转写整理、交付自检；路径走环境变量/相对位置，无本机绝对路径 |
| `.gitignore` | 排除 `_local/`、LaTeX/Python 中间产物、模型权重 |

`_local/` 本机留有录像 248,627,476 B、25 个关键帧（含拼图与只读放大图）、官方讲义 PDF/文本/参考页、888 段 ASR；均不入仓。`source/` 只发布时间轴、术语，没有 ASR 原文、逐字稿或英中对照。

## 闸门与自检（2026-12-20）

- **XeLaTeX 两遍**（jobname `VLN-020_讲义导读_v1`）：两遍均 exit 0；输出 13 页 A4；日志 0 error、0 Overfull、0 Missing character、0 undefined references；有 8 条 Underfull 断行间距提示（排版留白，不溢出、不缺字）。已用 `latex_look` 实看渲染页（封面、谱侧图页、紧化公式页、时间轴/方法页、参考文献末页），PDF 与 `main.tex` 同步。
- **条目自检**：在条目根目录运行 `python tools/verify_delivery.py`，检查元数据、时间轴连续 0–5945、20 段 cite 均落段内、术语库内对齐/新词无重名、正文 481 个锚点（386 个去重时刻）、`_local/` 未跟踪且忽略、PDF 头/页数/日志一致。实测输出 `RESULT: PASS (61 passed, 0 failed)`。
- **仓库级闸门（接手时基线已脏）**：本工作树有大量他人未提交改动（`kb/`、`11_card_audit/`、`04_playbook/`、`08_source_code/`、`site/`、`datasets/` 等）。接手基线 `python make_stats.py --check` 已 exit 1（README 统计块与实测不一致），`python tools/check_numbers.py` 已 exit 1（12 处历史数字，7 个文件），`python tools/check_manifest.py` 已 FAILED（HEAD 清单 mismatch=12、unlisted=227）。故不替他人 `--write` 全仓；本轮只提交条目目录、定向队列行及按我们提交后的 HEAD 重建的清单（若共享状态允许），所有仓库级失败如实写入值班汇报。

## 已经知道的口径与边界

1. **B 级、非逐字稿。** PACM 权利口径只允许自撰中文导读；`[t=hh:mm:ss]` 是录像容器时间，不是右下墙上日期钟，也不是逐字引文。ASR 仅本地定位，不发布。未逐句回听，未做 A 级 30 处系统逐符号核验。
2. **ASR 误听极多，课间有噪声。** large-v3 把 mirabolic 读成 metapolytic／mirror-phonic，把 Piatetski-Shapiro 读成多串无意义词，把 shriek/star 读成 shrink/strict，把 perverse sheaf 读成 pick engine shift，把 Serre duality 读成 Sargon-P 等；约 00:48–00:51 的转写还混入 “Thank you” 重复与结尾数数幻觉。已按字幕时间识别噪声边界，时间轴第 9 段仅记课间，不复述噪声。
3. **讲义 2025 修订版比随堂口述更规范。** 本导读公式按官方讲义 §3.6–3.10（pp.22–26）排写；第 3.9 粘合扩张 Whittaker 范畴的精确定义课堂未给，只保留结构描述；第 3.10 的相对向量叠箭头与 Fourier–Deligne 归一化按讲义，正文已注明建议引用前回原讲义。反向抬高秩回 $\Aut_E$、$C_k$ 小开集与延拓是后续课程，本讲只给策略与困难，不冒称已证明。
4. **讲次错位。** 队列 V18 的“第 5 讲”指 PACM 上传第 5 条（2023-10-19）；录像自题 Lecture 6“Whittaker II”。上一条 V17（2023-10-17，队列写第 4 讲）自题 Lecture 5“Whittaker”。本条目按录像自题称第 6 讲，同时保留队列上传序号，不改旧行。
5. **术语不回写全局。** 新词只在 `source/terms.tsv` 登记“新词待裁定”；库内既有条目仅引用，冻结/候选等级与状态照录，不改全局既有行。
6. **今晚只有第一单元完成，第二单元按规则顺延。** V18（本单元）实测 5,945.48 s＝99.09 min，不超过 100 min，仍按一个单元计；其后续排列的 V19 是 PACM 下一条 `2023.10.24.mp4`，远端 PyAV 实测 5,712.2 s＝95.20 min。两单元实长合计 194.29 min＞180 min，且第二单元自身 95.20 min 并未超过 100，问题是两单元总和超限；依 §2/§11“先完整做完第一个，总时长≤180，超了把第二个顺延”，**V19 未开工、status 保持 `排队`、note 记顺延原因，不跳号找更短替代**。因此本晚仅完成一个单元，不虚报两单元。
7. **队列脏行的归属。** 接手时 `queue/视频语料队列.tsv` 已有他人未提交的 G02（BLK-009）新增行及若干旧档段落后改；本条目只改 V18 行并追记 V19 顺延备注，提交时用仅含本行变更的补丁入索引，不带走 G02 或他人文档改动。

## 复现与引用

命令、依赖与环境变量见 [tools/README.md](tools/README.md)。交付自检在条目根目录运行 `python tools/verify_delivery.py`。

> 陈麟（Lin Chen）, *Introduction to Geometric Langlands Theory*, Lecture 6: Whittaker II（2023 秋，清华大学），PACM 录像 `2023.10.19.mp4`，2023-10-19。中文导读：数译仓库 **VLN-020**（v1.0，2026-12-20，B 级可用待校，仅中文导读）。

本条目属 `13_lecture_notes` 视频语料实验（测试项目）。自产中文叙述、术语、时间轴、脚本按仓内 A 类口径；讲者观点、板书与公式的内容权利归原作者，引用均带时间锚点；原始媒体、帧图、ASR 原件与参考讲义不转载。
