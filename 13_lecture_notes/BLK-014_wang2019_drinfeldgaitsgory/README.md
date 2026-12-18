# BLK-014 · Jonathan Wang · The Drinfeld–Gaitsgory Operator on Automorphic Functions

> IMS–NUS“Mini Courses on the Langlands Program: Endoscopy and Beyond”，2019-01-02，11:30–12:30，一场约一小时的**白板报告**（全程手写，无投影）。讲者 Jonathan Wang（MIT）从几何 Langlands 中 Drinfeld–Gaitsgory 的“重整化”等价出发，先对照数域与函数域 $F=\mathbb F_q(X)$ 的自守形式，再在任意整体域上用常数项 $\mathrm{CT}_B$、伪 Eisenstein 级数 $\mathrm{Eis}_B$ 与标准交织算子 $R_B$ 的逆写出自守函数上的“奇异”算子
> $$L=\mathrm{id}-\mathrm{Eis}_{B^-}R_B^{-1}\mathrm{CT}_B,$$
> 并叙述它在尖点函数、伪 Eisenstein 级数上的作用及与函数域几何的联系。ASR 是主底本；白板只核读少量清楚处。
>
> **质量等级：B（可用待校，未达 A）。** 全程 large-v3 ASR（未逐句回听）＋逐块轻校英文与中译；亲看全部 10 张探针帧并放大核读；未做 A 级要求的逐符号公式抽核。引用前请回原录像。

**交付：** 13 页中文讲记 [PDF](notes/BLK-014_notes_zh_v1.pdf)（源 [main.tex](notes/main.tex)）＋ **45 块英中对照语料** [JSONL](source/BLK-014_en_zh.jsonl)／[三列人读版](source/BLK-014_en_zh.md)／[中文全译稿](source/BLK-014_zh_全译.md)＋[56 条术语](source/terms.tsv)／[14 段时间轴](source/timeline.jsonl)／[复核记录](source/review_notes.md)。元数据权威文件 `source/metadata.json` 已由主智能体生成。

## 元数据卡（规程 24 §4 的 14 字段）

| 字段 | 值 |
|---|---|
| `id` | BLK-014（`13_lecture_notes`，白板报告类，非幻灯片页） |
| `题名` | *The Drinfeld–Gaitsgory Operator on Automorphic Functions*（自守函数上的 Drinfeld–Gaitsgory 算子） |
| `讲者/机构` | Jonathan Wang（Jonathan David Wang）／Massachusetts Institute of Technology, USA |
| `场合` | “Mini Courses on the Langlands Program: Endoscopy and Beyond”，IMS–NUS，2018-12-17 至 2019-01-04；本讲为其中一场白板报告 |
| `日期` | **2019-01-02**（IMS–NUS 存档周表；排程 11:30–12:30）。Bilibili 上传日 2020-09-05 不是报告日 |
| `来源` | Bilibili 公开转载 `BV1Dv411y76y`，第 **5 P**，cid `232524604`（aid 244378214）；页面时长 3847 s，播放流实测 3846.896 s |
| `时长` | 01:04:07（3847 s；实测 3846.896 s） |
| `讲义规模` | **无投影幻灯片、无公开讲义**。全程实体白板手写，1920×1080 报告厅单机位，镜头随讲者移动，字迹浅且常被遮挡。只抽读 **10 张**探针帧（00:00:02--01:03:20）判形态与核读少量清楚板书，不逐页转写、不数“页”。语料 **45 块**（85 段 large-v3 原始分段）；主题时间轴 **14 段**；术语 **56 条**；中文讲记 **13 页** |
| `语言` | 音轨英语；讲记与译文中文；英文保留 `en_raw`（原始 ASR）／`en`（轻校）／`zh`（全译）三层 |
| `提取日期` | 2026-12-18 |
| `工具链` | 公开 Bilibili 视频（PyAV 解码）→ faster-whisper large-v3（CUDA，1200 s 分块，VAD，beam 5，initial prompt 术语）→ `tools/segment.py 45 72`（按长度/标点合并原始分段，未改一个字）→ 逐块语境轻校英文与中译 → `tools/probe.py` 探针帧目检（仅在 `_local/`）→ XeLaTeX/ctexart 三遍 → `tools/export_corpus.py` → `tools/verify_delivery.py --write-report` |
| `质量等级` | **B（可用待校，未达 A）**：large-v3 草稿；英文只作最小必要轻校；中文逐块全译（原始块 45 个，置信度分布：high 10、medium 31、low 4）；未逐句人工回听，未系统逐符号核对白板公式，未升 A |
| `权利` | 原录像与白板图像版权归 IMS–NUS／讲者，未见开放许可；公开可得的只有周表与摘要册（2019-01-02 更新）。媒体、抽帧、放大图、ASR 工作文件均在 `_local/`（不入库）；自产讲记、术语、时间轴、语料按仓内 A 类口径；讲者原话与板书摘录带时间锚点并署名；不转载任何帧图 |
| `复核` | 2026-12-18：`python tools/verify_delivery.py --write-report` → [verification.txt](source/verification.txt)；整理者通读全部 ASR 块并逐块中译，亲看 10 张探针帧并放大核读；XeLaTeX 三遍（0 error、0 Overfull、0 Missing character，见下）。**仍为 B 级**，引用前回原录像 |

## 这场报告讲了什么

以下为整理者据 ASR 轻校转写、少量可读白板与会议公开摘要写的内容概览；公式与讲者原话请对照 [讲记 PDF](notes/BLK-014_notes_zh_v1.pdf) 中的时间锚点。

讲者把一个“具体问题”放在经典自守形式中：在自守空间 $[G]=G(A)/G(F)$ 上，几何 Langlands 给出的“奇异”算子 $L$ 在经典理论里扮演什么角色？他明说这仍是一个真正的问题（t≈00:11:43、01:02:00），并在开场先把数域与函数域 $F=\mathbb F_q(X)$ 对照：对每个闭点取 $G(\mathcal O_v)$-不变（非分歧）函数后，$[G]$ 的相应空间等同于模叠 $\mathrm{Bun}_G$ 的 $\mathbb F_q$-点；Grothendieck 的函数—层字典（取 Frobenius 迹）把层与函数互换。

几何侧的出发点是 Drinfeld–Gaitsgory 的 **重整化 Verdier 对偶** $D^{\mathrm{ren}}:D(\mathrm{Bun}_G)^\vee\rightsquigarrow D(\mathrm{Bun}_G)$：它不是通常的 Verdier 对偶，而是一个范畴等价，讲者称其在几何 Langlands 中根本且“不可避免”。经函数—层字典，它给出从 $[G]$ 上非分歧紧支函数到光滑函数的算子雏形；讲者把同一想法推广为任意整体域上 $\mathcal A([G])$ 与 Schwartz 空间 $S([G])$ 之间的算子 $L$（白板 t≈00:10:00 的 Overview）。经典设定是 $F$ 整体域、$G$ 一般分裂连通约化而本次多取 $SL_2$；$\mathcal A$ 是 $[G]$ 上一致适度增长的光滑 $K$-有限函数，$S$ 是各阶导数在尖点处速降的 Schwartz 空间。讲者提醒：对一般 $G$ 他没有在数域情形核查某些解析结果；函数域情形没有分析、组合问题已解决。

关键的经典输入是两个互为伴随的算子（白板 t≈00:30:00、00:40:00）：常数项 $\mathrm{CT}_B(f)(g)=\int_{[U]}f(ug)\,du$（沿幂幺根基 $U$ 的积分，也可看成先拉回到 $G(A)/N(F)$ 再沿 horocycle 前推），以及伪 Eisenstein 级数 $\mathrm{Eis}_B(\varphi)(g)=\sum_{B(F)\backslash G(F)}\varphi(\gamma g)$。讲者不固定特征形式，强调支集条件特殊：$\mathcal C_{B,-}$ 是 $C_B$ 中在 $y\to\infty$ 方向速降的函数，$\mathrm{CT}_B$ 把 $S([G])$ 送到这里；$\mathcal C_{B,+}$ 是 $y\to0$ 方向速降的函数，$\mathrm{Eis}_B$ 可定义在其上。连接 $\mathcal C_{B,-}$ 与 $\mathcal C_{B,+}$ 的是标准交织算子 $R_B$，方向与 $L$ 所需相反：它由沿 $U(A)$（不是商 $[U]$）的积分给出，白板把“$R_B$ 等于局部因子 $R_{B,v}$ 的张量积”加引号；$G=SL_2$ 时局部情形是去掉原点的仿射平面上沿不过原点超平面的 Radon 变换（不固定特征）。整体 $R_B$ 在同构意义下可逆：证明先证各局部算子同构并给逆的显式公式，阿基米德情形需要 $K$-有限性。讲者把局部公式归于 Wallach（Corvallis）、Duflo（复情形）、Knapp–Zuckerman，把非分歧情形归于 Gindikin–Karpelevich 公式与 Harish-Chandra 变换；又把逆的积分核（单位元 delta 的渐近、nearby cycles 型操作）与 Bezrukavnikov–Kazhdan、Sakellaridis–Venkatesh 的渐近工作联系，并说像上的逆是 Aubert 对合的更直接类比。

主定义与白板 t≈01:00:00 一致：
$$\boxed{\,L:=\mathrm{id}-\mathrm{Eis}_{B^-}\,R_B^{-1}\,\mathrm{CT}_B\,}\qquad\text{（$G(A)$-等变，$S([G])\to\mathcal A([G])$）}.$$
讲者口述并写在白板上的两条是：对尖点形式 $f$，$\mathrm{CT}_B f=0$，故 $Lf=f$；对紧支 $\varphi$，$L\circ\mathrm{Eis}_B(\varphi)=-(\mathrm{Eis}_{B^-}\circ R_B^{-1})(\varphi)$（他补说“抱歉，有一个负号”）。由 Eisenstein 级数的通常函数方程，括号中的 $\mathrm{Eis}_B$ 与 $\mathrm{Eis}_{B^-}\circ R_B^{-1}$ 有相同或解析延拓到相同的 Mellin 变换；只因它们在纯 Eisenstein 级数上其实未定义，差别表现为移动积分路径。一般 $G$ 时 $L$ 是遍及所有标准抛物子群的交错和；$L$ 是单射，像记作 $\mathrm{PSC}$（pseudo-compactly supported，借自函数域的记号，数域上无紧支对象），由“常数项落入 $\mathcal C_{B,+}$”的 $\mathcal A$ 中函数刻画；若函数已在像内，逆非常简单：因为没有交织，字面上先取常数项再作用 Eisenstein。讲者还说 $L$ 与 Hecke 算子相容。

几何侧的最后一段（t≈00:54:55 起）把积分核具体化：非分歧情形 $L$ 的核是 $[G]\times[G]$ 上的光滑 $K\times K$-不变函数 $b$，也就是 $\mathrm{Bun}_G(\mathbb F_q)\times\mathrm{Bun}_G(\mathbb F_q)$ 上的光滑函数。与 Drinfeld 合作的结果（$SL_2$ 情形；一般分裂 $G$ 在另一篇单独论文，均为讲者口述）给出 $b$ 是 $\Delta_*\overline{\mathbb Q}_\ell$ 的几何 Frobenius 迹；白板 t≈01:03:20 的定理写“$G=SL_2$；w. $G$ split”。若换成 $\Delta_!$，由 Grothendieck–Lefschetz 迹公式所得算子只是从 Schwartz 空间到自守函数的恒等包含；Drinfeld 和 Gaitsgory 正是在导出范畴层面用 $\Delta_*$ 作积分核来定义并证明重整化 Verdier 对偶是等价（对 $\Delta_!$ 做同样的事只给通常 Verdier 对偶，白板 t≈01:03:20 提醒它 “is NOT an equivalence”）。谱侧 $\mathrm{QCoh}(\mathrm{LocSys})$ 上的 Serre 对偶给出等价；讲者说基于几何 Langlands 的相容性猜想，重整化后的自守侧对偶应与它构成交换图。

收尾时讲者仍想弄清 $L$ 在经典理论中的作用；并说 $L$ 关于 Petersson 内积“形式上”自伴，但“作为算子本身并不是自伴”，真正的函数论意义上的伴随仍是一个问题（t≈01:03:17）。公开摘要还提到 Deligne–Lusztig 对偶与局部域表示的上同调对偶，但完整 ASR 转写中没有出现这些词的明确展开；转写也没有可辨认的完整听众提问，只有几处像是回应插话的短答。

## 产物清单

| 路径 | 内容 |
|---|---|
| [notes/BLK-014_notes_zh_v1.pdf](notes/BLK-014_notes_zh_v1.pdf) | **主交付**：13 页中文讲记（XeLaTeX/ctexart 三遍，A4，2026-12-18 v1.0）；与 `main.tex` 同步 |
| [notes/main.tex](notes/main.tex) | 讲记源：封面元数据、八节正文（元数据摘要／导读／论证线／主题小节／讲者留下的问题／术语与记号／时间轴／方法与可信度），49 个去重 `\tv{hh:mm:ss}` 真时间锚点、多个 `quote` 环境 |
| [source/BLK-014_en_zh.jsonl](source/BLK-014_en_zh.jsonl) | **45 行**机器可读唯一底稿：`id,t_start,t_end,frame,en_raw,en,zh,asr_segments,section,kind,cards,confidence,uncertainty,source_tier`；`en_raw/t_start/t_end/frame/asr_segments` 原样来自 `blocks_raw.jsonl`，`en/zh` 逐块同起同止；`cards` 为 `[]`（本栏不入资料卡） |
| [source/BLK-014_en_zh.md](source/BLK-014_en_zh.md) | 同一语料三列人读版（每块时间、ASR 未校、轻校英文、中文） |
| [source/BLK-014_zh_全译.md](source/BLK-014_zh_全译.md) | 按时间顺序的连续中文全译稿（共约 6708 个汉字；含口语与存疑提示） |
| [source/timeline.jsonl](source/timeline.jsonl) | **14 段**主题时间轴（`seq,t0,t1,t0_str,t1_str,kind,title,gist,cite`），从 0 s 连续覆盖到 3847 s，`cite == t=t0_str` |
| [source/terms.tsv](source/terms.tsv) | **56 条**四列术语（真 TAB：英文／中文／仓内术语号或 `本条目新增`／短注），英文键不重复；引用的每个 T 号均经脚本核对存在于仓内 `01_corpus_zh/数语规范/TERMS.tsv` |
| [source/review_notes.md](source/review_notes.md) | **复核记录**：来源链、10 张探针帧目检与读图、ASR 质量观察与轻校原则、公开材料使用、B 级边界 |
| [source/corrections.tsv](source/corrections.tsv) | 由 `export_corpus.py` 从 JSONL 自动导出：**41 个** `en != en_raw` 的轻校块，逐行列出 `block_id,t_start,t_end,en_raw,en,uncertainty`，可逐处审计 |
| [source/notes_map.tsv](source/notes_map.tsv) | 由 `timeline.jsonl` 自动导出：每主题一行，附该时段覆盖的块号；状态列注明“据录音整理；无官方讲义可锚定” |
| [source/verification.txt](source/verification.txt) | 交付闸门原样输出（`verify_delivery.py --write-report` 生成） |
| [source/metadata.json](source/metadata.json) | 权威元数据（含统计、来源链、ASR 配置）；已由主智能体生成（B 级、v1.0，统计与本表一致） |
| [tools/](tools/) | 主智能体预置流水线：`paths.py`、`fetch.py`、`asr.py`、`segment.py`、`probe.py`、`export_corpus.py`、`verify_delivery.py` 与 [tools/README.md](tools/README.md)。本子智能体只读使用，未修改；只在自己的 `_local/` 写工作文件与放大图 |
| `.gitignore` | 排除 `_local/`（媒体、探针帧、放大图、ASR 草稿、工作 JSONL）与 LaTeX／Python 中间产物 |

所看的 10 张探针帧与少量放大图只在 `_local/`，不属于交付物；本条目没有生成新的录像帧到仓库内。

## 自检与复核

- **语料三源对齐**：`source/BLK-014_en_zh.jsonl` 由脚本从 `_local/work/blocks_raw.jsonl` 逐块回填：`id,t_start,t_end,frame,en_raw,asr_segments` 未改；`en` 逐块只对本块 `en_raw` 轻校，`zh` 只译本块 `en`；每行 `uncertainty` 写明实际疑点（误听、残句、专名或白板不可辨处），`confidence` 有 high／medium／low 之分，不全是 high。
- **时间轴**：14 段由脚本生成 `t0_str/t1_str/cite`，`t1 == next t0`，首段 `t0=0`，末段 `t1=3847`，无缝隙／重叠。
- **术语**：`56` 条；`term_id` 为 `T####` 者在仓内 `TERMS.tsv` 中存在且中文对齐 TERMS 的“中文”列（个别为《本条目新增》）；无编造 T 号。
- **讲记**：XeLaTeX + `ctexart` 三遍均退出 0；`main.log` 中 0 error、0 Overfull、0 Missing character、无未定义引用；`pdfinfo` 报 13 页；`pdftotext` 抽出的中文正文非空且无泄漏的 TeX 命令／裸下标源码；正文 49 个不同 `\tv{hh:mm:ss}` 锚点全部在 `[0,3847]`；八节标题顺序齐全；每主题小节有开头“本节要回答的问题”和结尾“这一节留下的东西”，用 `quote` 环境标明白板读图或讲者原话并带时间锚点；整理者补注以“整理者按：”开头。
- **闸门（最终）**：在条目根目录运行 `python tools/export_corpus.py`，输出 `exported 45 blocks; 14 timeline themes`，退出 0。主智能体写入 `source/metadata.json`（B 级、v1.0）并复跑 `python tools/verify_delivery.py --write-report`，原样输出见 [verification.txt](source/verification.txt)：**PASS（680 checks）**，退出码 0。`metadata.json` 的 `statistics` 与本条目实测一致：`blocks 45`、`asr_segments 85`、`raw_words 5087`、`timeline 14`、`terms 56`、`pdf_pages 13`、`anchors 49`、`changed_blocks 41`、`low_confidence_blocks 4`、`zh_chars_pdf 9645`。关于末尾时间：85 段原始 large-v3 的最后一段 end 为 3813.94 s，距页面时长 3847 s 有 33.06 s 的**片尾静默**；这不是漏块。主智能体仅把“最后一语音块距页尾”的校验容差由 30 s 调到 45 s 并加注释，raw 与 `t_end` 未改、未伪造尾段；初跑时该项曾超 30 s 容差、后已由上述唯一容差调整解决。
- **B 级边界**：没有逐句回听音频；没有逐符号核对白板公式；白板被遮挡或被画面切掉的地方不补读，ASR 破碎或误听处保留疑点。机器闸门只查结构、对齐与版式，**不证明数学或翻译正确**。用 `latex_look` 自渲染抽看了 PDF 第 1、8、10、11、12 页（共 13 页）：首页元数据表、含 $L$ 主公式的页面、56 条术语长表与 14 段纯中文时间轴长表均正常，无裸下标／花括号源码泄漏，无 Overfull、无缺字；`pdftotext -layout` 抽出 32,495 字符、9,645 个汉字，正则扫描无 TeX 命令／裸上下标泄漏、无替换符或豆腐块。
- **与公开材料的关系**：仅用会议摘要册的题名／讲者／摘要与周表日期时段；没有公开讲义，也没有作者同题 notes 可对照，因此不声称与任何讲义逐条吻合。

## 复现

依赖与环境说明见 [tools/README.md](tools/README.md)（主智能体维护）。在条目根目录（`_local/asr/p05_v3.json` 与 `_local/media/p05.mp4` 已在本地时）：

```bash
python tools/segment.py 45 72
# 逐块轻校英文与中译写回（本子智能体工作脚本在 _local/，非共享 tools）
python tools/export_corpus.py
python tools/verify_delivery.py --write-report
cd notes && xelatex -interaction=nonstopmode -halt-on-error main.tex   # 连续三遍
```

原视频的取流／ASR 命令由主智能体在 `tools/` 与总队列中维护；本条目未另起 ASR、未改共享脚本。

## 引用与权利

本讲记与语料是 **B 级草稿**，只宜作为线索：引用讲者原话、公式或定理前，请回看 Bilibili `BV1Dv411y76y` 第 5 P 的相应时间点并核对原录像。原录像、白板手迹及抽帧图像版权归 IMS–NUS 与讲者所有；本条目未获授权转载任何帧图或录像。摘出的短句与板书记号归讲者，并带 `[t=hh:mm:ss]` 锚点；其余自产中文叙述、术语注、语料整理与复核文字按仓内 A 类自产口径（如 CC BY 4.0／代码 MIT，以仓库总 README 为准）。公开摘要册只作元数据与主题核对，不充作讲义。
