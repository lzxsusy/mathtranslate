# VLN-017 · 陈麟 · Introduction to Geometric Langlands Theory（2023-09-28，Hecke eigenproperty）

> **PACM 上传第 3 条（队列 V16，seq 22）；录像板书自题“Lecture 4: Hecke eigenproperty”**。承接 [VLN-013](../VLN-013_chen2023_introgl_p2/) 的极小 Hecke 特征性定义，本讲证明：带交换对称相容性的首个极小 Hecke 特征性推出全部外幂特征性。**仅自撰中文导读，不是逐字稿**。
>
> **交付**：10 页中文导读 [PDF](notes/VLN-017_讲义导读_v1.pdf)（源 [main.tex](notes/main.tex)）＋ [19 段时间轴](source/timeline.jsonl)＋ [36 条术语](source/terms.tsv)＋ [工具与复现](tools/README.md)。**质量等级 B（可用待校）**。

## 元数据卡（规程 24 §4）

| 字段 | 值 |
|---|---|
| `id` | VLN-017 |
| `题名` | *Introduction to Geometric Langlands Theory*，课堂第 4 讲“Hecke eigenproperty”（2023 秋清华课程） |
| `讲者/机构` | 陈麟（Lin Chen）／清华大学丘成桐数学科学中心（YMSC） |
| `场合` | 清华大学 2023 秋课程；PACM 课程录像页上传第 3 条；黑板自题 Lecture 4 |
| `日期` | 2023-09-28（录像画面日期戳；前一条为 2023-09-26，下一条为 2023-10-17） |
| `来源` | PACM 课程录像页 <https://archive.ymsc.tsinghua.edu.cn/pacm_course?html=Introduction_to_Geometric_Langlands_Theory.html>，文件 `2023.9.28.mp4`；课程主页 <https://windshower.github.io/linchen/teaching/f2023.html> |
| `时长` | 01:33:30（PyAV 实测 5609.80 s ≈ 93.50 min；含约一分钟开场杂音，约 01:26:00 起问答/日程；时间轴整数秒 0–5609） |
| `讲义规模` | 录像为**实体黑板手写、无投屏幻灯片**；无对应单讲 deck。只读核对课程讲义（戴文晗记录，2025-08-08 修订，85 页）第 2 章 §2.7–2.14；本条目发布 10 页导读、19 段时间轴、36 条术语；691 原始 ASR 段仅本地定位 |
| `语言` | 板书与讲授：英语；导读、术语表：中文（既有术语照库内定译，新词只在本条登记） |
| `提取日期` | 2026-12-19（取流、转写、抽帧、撰写、编译与闸门） |
| `工具链` | Python 3.12 / PyAV / faster-whisper large-v3（CTranslate2，CUDA float16，4×约 1800 s 分块，断点续跑）→ 关键帧与课程讲义只读核对 → XeLaTeX/ctexart 两遍 → `tools/verify_delivery.py` |
| `质量等级` | **B（可用待校）**：691 个原始片段、约 8,601 词只作定位；远场课堂 ASR 对术语大量误听，数学内容按关键帧与官方修订讲义互证后重述；未逐句回听，未做 A 级 30 处逐符号抽核。讲者末节还自承部分归约尚未细查 |
| `权利` | PACM 页声明不得商用、未经许可不得转载。本条目只做自撰中文导读、术语、章节时间轴、短小转述与带时间戳出处；**不出逐字稿/英中对照，不转载板书截图**。录像、抽帧、ASR、参考讲义只在 `_local/`（不入仓） |
| `复核` | 2026-12-19：XeLaTeX 两遍 0 error（10 页，0 Overfull/0 Missing character/未定义引用）；`tools/verify_delivery.py` 检查时间轴、术语、231 个时间锚点、隔离与 PDF；与官方修订讲义 §2.7–2.14 只读对照。**仍为 B 级** |

## 这一讲讲什么

上一段录像（2023-09-26）末段预告：加上交换对称相容性后，第一个极小 Hecke 算子足以推出全部极小算子。本讲兑现它。固定 $\mathrm{GL}_n$ 与 $0\le i\le n$，修改栈 $\Hecke_i^n$ 记录秩 $n$ 向量丛在一点的长度 $i$ 半单挠商；归一化算子
\[
H_i^n(\mathcal F)=(\operatorname{supp},\overrightarrow h)_!\,\overleftarrow h^*\mathcal F\,[d_i](d_i/2),\qquad d_i=i(n-i).
\]
讲者先用环路群轨道说明 $\omega_i=(1^i,0^{n-i})$ 对应闭 Grassmann 簇 $\Gr(i,n)$，所以 $d_i$ 正是相对维数；移位/Tate 扭让算子保持反常 $t$-结构并与经典积分算子的归一化匹配。随后用迹公式把层上的特征同构翻成函数论：一次项是 $\operatorname{tr}\rho$，二次项是 $\operatorname{tr}(\wedge^2\rho)$，一般项是外幂的迹，全部由特征多项式组织。

主命题说：若反常层 $\mathcal F$ 带 $H_1^n(\mathcal F)\simeq E\boxtimes\mathcal F$，且该同构在两个不同支撑点的交换 $S_2$ 下等变（迭代给 $X^i-\Delta$ 上的 $S_i$-等变同构），则所有 $H_i^n(\mathcal F)\simeq\wedge^iE\boxtimes\mathcal F$。几何 Satake 提示 $\wedge^i\mathrm{Std}$ 是张量幂的直和项，但那只是启发。证明把修改栈紧化为 $\Mod_n^{-i}$（允许任意长度 $i$ 挠商），再用记录完整长度一旗的有序消解 $\widetilde{\Mod}_n^{-i}\to\Mod_n^{-i}$；其 Springer 型核的 $\phi_!\IC$ 是中间延拓，取 $S_i$ 的符号等型分量后在极小半单修改层上给出归一化常值层。投影公式把“张量 Springer 核再前推”改写为 $i$ 次 $H_1^n$ 的对称化，取符号分量正好得到 $E^{\otimes i}$ 的交替化 $\wedge^iE$，于是主命题得证。最后十分钟讲者给出消解三条断言的归约图景（光滑局部化到 $\mathbb A^1$ 的幂零算子、完整旗与小消解），并坦言其中两步约化尚未亲自核对。

## 产物清单

| 路径 | 内容 |
|---|---|
| [notes/VLN-017_讲义导读_v1.pdf](notes/VLN-017_讲义导读_v1.pdf) | **主交付**：10 页 A4 自撰中文导读；元数据卡、导读、七步论证线、八个主题小节（每节设问）、伏笔/问答、术语表、19 段时间轴、方法与可信度、讲次衔接、参考文献 |
| [notes/main.tex](notes/main.tex) | XeLaTeX/ctexart 同步源；讲者观点用 `[t=hh:mm:ss]` 标注，超出录像的规范化记号以“整理者按”区分 |
| [source/timeline.jsonl](source/timeline.jsonl) | 19 行主题时间轴：`seq,t0,t1,t0_str,t1_str,kind,title,gist,cite`；整数秒首尾相接 0–5609，含开场杂音、问答与停课通知 |
| [source/terms.tsv](source/terms.tsv) | 36 条术语：`id,en,lang,zh,level,status,basis,t_first,source`；21 条引用库内 `TERMS.tsv` 既有行，15 条标“新词待裁定”仅本条登记，不改全局表 |
| [tools/README.md](tools/README.md)、`tools/*.py` | 探形态、抽帧、ASR（含 Windows CUDA DLL 注入）、转写整理、交付自检；路径走环境变量，无本机绝对路径 |
| `.gitignore` | 排除 `_local/`、LaTeX/Python 中间产物、模型权重 |

`_local/` 本机留有录像 307,664,381 B、关键帧、691 段 ASR 与只读讲义文本；均不入仓。`source/` 只发布时间轴、术语，没有 ASR 原文或英中对照。

## 闸门与自检（2026-12-19）

- XeLaTeX 两遍（jobname `VLN-017_讲义导读_v1`）：0 error，输出 10 页 A4；无 Overfull、Missing character、undefined reference；已用 `latex_look` 实看渲染页。
- `python tools/verify_delivery.py`：检查时间轴连续 0–5609、19 个 cite 均落在段内且正文锚点合法；36 条术语 ID/来源/库内对齐/新词无重名；`_local/` 未跟踪且忽略；PDF 头、页数、日志一致。结果见该脚本输出。
- 仓库级 `make_stats.py --check`、`python tools/check_numbers.py`、`python build_manifest.py`、`python tools/check_manifest.py`：本轮收尾实测结果记录于提交与交接汇报；若因他人未提交改动或 HEAD 未同步失败，如实记录，不替他人 `--write` 全仓、不改 `kb/`、`08_source_code/`、`datasets/`、`site/`、`plugins/`。

## 已经知道的口径与边界

1. **B 级、非逐字稿。** PACM 权利口径只允许自撰中文导读；`[t=hh:mm:ss]` 是录像容器时间，不是右下墙上日期钟，也不是逐字引文。ASR 仅本地定位，不发布。未逐句回听，未做 A 级 30 处系统逐符号核验。
2. **ASR 误听极多。** large-v3 把 Hecke 读成“hack/Higel/Hex”，torsion 读成“portion”，Schubert 读成“supercell”，Springer 读成“stringer”，Satake 读成“sotaki”，projection formula 读成“projection boundary”，minuscule 读成“musical”等；开场还有一分钟设备杂音触发的多语种幻觉。导读以黑板关键帧和 2025-08-08 修订讲义 §2.7–2.14 互证重述，不用 ASR 字面充当公式。
3. **末节是证明路线，不是全篇严格证明。** 前面主命题的推导以三条 Springer 层断言为引理；讲者在末节约八分钟解释为什么它们成立，并明确说某些归约“尚未核对”。导读照实标注，不把演讲草图升级为已逐行核验的定理证明，更不声称本讲构造了一般 $\Aut_E$。
4. **讲次错位。** 队列 V16 的“第 3 讲”指上传第 3 条（2023-09-28）；录像自题 Lecture 4。接着停课两周，下一条为 2023-10-17 的 Lecture 5: Whittaker（[VLN-018](../VLN-018_chen2023_introgl_p4/)）。
5. **术语不回写全局。** 本轮硬约束是视频派生物只落 `13_lecture_notes/`；新术语只在 `source/terms.tsv` 登记“新词待裁定”，库内既有术语只引用不改既有行。
6. **今晚两单元时长。** 本讲实测 5609.80 s ≈ 93.50 min；第二单元 2023-10-17 实测 4722.24 s ≈ 78.70 min；合计 10332.04 s ≈ 172.20 min ≤180 min，均为实体黑板中文导读（B 级，无逐字稿）。

## 复现与引用

命令、依赖与环境变量见 [tools/README.md](tools/README.md)。交付自检在条目根目录运行 `python tools/verify_delivery.py`。

> 陈麟（Lin Chen）, *Introduction to Geometric Langlands Theory*, Lecture 4: Hecke eigenproperty（2023 秋，清华大学），PACM 录像 `2023.9.28.mp4`，2023-09-28。中文导读：数译仓库 **VLN-017**（v1.0，2026-12-19，B 级可用待校，仅中文导读）。

本条目属 `13_lecture_notes` 视频语料实验（测试项目）。自产中文叙述、术语、时间轴、脚本按仓内 A 类口径；讲者观点、板书与公式的内容权利归原作者，引用均带时间锚点；原始媒体、帧图、ASR 原件与参考讲义不转载。
