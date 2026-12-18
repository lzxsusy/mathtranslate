# BLK-010 · Edward Witten · Gauge Theory, Geometric Langlands, and All That

> 2018-03-22，Perimeter Institute。一场约 65 分钟的纯黑板报告：从六维 $(2,0)$ ADE 超共形场论出发，经两重圆周约化得到强弱对偶，进入四维几乎拓扑场论与边界条件范畴，再用二维缺陷、余维二缺陷、Nahm 极点与 $T[G]$ 解释几何 Langlands 的物理图景。
>
> **交付：** 12 页中文译讲记 [PDF](notes/BLK-010_规范理论与几何Langlands_中译讲记_v1.pdf)（源 [main.tex](notes/main.tex)）＋ **110 块英中对照语料** [JSONL](source/BLK-010_en_zh.jsonl)／[可读双语版](source/BLK-010_en_zh.md)／[中文全译稿](source/BLK-010_zh_全译.md)＋ [68 条术语](source/terms.tsv)／[17 段时间轴](source/timeline.jsonl)／[校订与读图笔记](source/review_notes.md)。**质量等级 B（可用待校）**。

## 元数据卡（规程 24 §4 的 14 字段）

| 字段 | 值 |
|---|---|
| `id` | BLK-010（队列 `WT01`；试抽帧确认是纯黑板，按 §1.1 入 BLK） |
| `题名` | Gauge Theory, Geometric Langlands, and All That（规范理论、几何 Langlands，以及这一切） |
| `讲者/机构` | Edward Witten / Institute for Advanced Study (IAS), School of Natural Sciences (SNS) |
| `场合` | Conference: Gauge Theory, Geometric Langlands and Vertex Operator Algebras |
| `日期` | 2018-03-22（PIRSA 页面主日期；会议 03-22 至 03-24） |
| `来源` | 官方 PIRSA:18030085，<https://pirsa.org/18030085>，DOI 10.48660/18030085；Bilibili `BV1iG41137Sq`（cid 834670842）只作公开转载定位 |
| `时长` | 01:05:16.37（PyAV 3916.368 s；官方广角 MP4 640×360、H.264、30000/1001 fps、117372 帧；AAC 48 kHz 双声道；B 站页面圆整 01:05:17） |
| `讲义规模` | 无幻灯片；PIRSA PDF 共 83 页，其中 **82 张内嵌 1920×1080 黑板快照**（第 2–83 页）＋题录页。快照是自动抽取，不是讲者 deck，也不对应 82 个独立片段；本次逐张打开核读 **20 张** |
| `语言` | 英语讲授；中文译述；英中对照保留口述英文校订版 |
| `提取日期` | 2026-12-18 |
| `工具链` | 官方 PIRSA MP4＋PDF；requests Range 续传；PyAV；Poppler `pdfimages`/`pdftoppm`；faster-whisper large-v3（CTranslate2，CUDA float16，beam 5，四段断点）；逐块人工校订英文＋中译；XeLaTeX+ctex；自写 verify_delivery |
| `质量等级` | **B（可用待校）**：全程 1083 段 large-v3 原始 ASR，约 7585 英文词，末句 3908.62 s；110 块全文校订英译；20 张高清黑板快照核读；未逐句人工回听，未达 A 级 30 处系统逐符号核对 |
| `权利` | PIRSA 页面公开访问但本次未检出开放许可标识；版权归 Edward Witten / Perimeter Institute。原始录像、截图、未校 ASR 只留 `_local/`，仓内只发布自写讲记、校订中译、术语、时间轴与脚本 |
| `复核` | 2026-12-18，主控（lead）：官方元数据互证、82 张截图抽取清点、20 张快照读图、110 块逐段校订与全量 JSON/时间/中文非空检查；边界见下与 `source/review_notes.md` |

## 报告讲了什么

**导读。** 四维规范理论中的 $S$-对偶、Kapustin–Witten 的拓扑扭曲与几何 Langlands 看起来是三套语言；Witten 的贯穿线索是：它们都来自同一个量子六维理论的不同观测方式。

1. **六维起点。** 对 ADE 型 Dynkin 图存在六维 $(2,0)$ 超共形场论；其超共形群是 $OSp(2,6|4)$，依赖 $Spin(8)$ 的三元性。六维是超共形场论的最高维数。[t=00:00:27]
2. **两种经典上不相容的性质。** 阿贝尔化给出极大环面的 gerbe，即二形式联络；在圆周上约化却给出非阿贝尔单李群 $G$ 的普通一形式规范场。经典上没有非阿贝尔二形式规范理论，矛盾恰是六维对象的量子本质。[t=00:03:15]
3. **第一次约化：$1/R$。** 取 $M_6=M_5\times S_R^1$，有效作用量 $I_{\mathrm{eff}}^{M_5}=\frac1R\int_{M_5}\Tr F^2$。$1/R$ 而非 $R$ 来自六维共形不变性，说明这不是经典纤维积分。[t=00:07:22] 若结合外自同构作扭曲约化，五维得到的是 Langlands 对偶群的规范理论；如 $G_2$ 由 $D_4$ 的三阶三元性得到。[t=00:10:06]
4. **第二圆周与 $SL(2,\ZZ)$。** 第二个半径 $S$ 的圆周是经典约化，给 $e^2=R/S$（等价 $1/e^2=S/R$）。交换两圆即 $e^2\leftrightarrow1/e^2$，是强弱耦合互换。把两个圆看成复环面，模参数 $\tau$ 与 $\theta$ 角、耦合组成复耦合，$SL(2,\ZZ)$ 作 $\tau\mapsto(a\tau+b)/(c\tau+d)$；这是全物理理论的对称性。[t=00:18:01]
5. **四维几乎拓扑族。** 通过 $Spin(n)\to Spin(5)$ 的同态构造“几乎拓扑”场论：六维没有，五维恒等，四维因 $Spin(4)=SU(2)\times SU(2)$ 有三种，分别是几何 Langlands、Vafa–Witten、$\mathcal N=2^*$。缺紧致性使它们不满足全部 TQFT 公理。Kapustin–Witten 的 $\Psi\in\mathbb{CP}^1$ 族在 $\Psi=\infty,0$ 对应经典几何 Langlands，$\Psi\to-1/\Psi$ 互换两端，一般 $\Psi$ 为量子版本；$\Psi=\infty$ 是能从五维下降的一个。[t=00:12:40]
6. **四维到二维。** 紧化在 $M_4=M_2\times C$ 上，固定 Riemann 面 $C$ 得 $M_2$ 上二维有效理论；边界条件是对象，构成范畴。几何 Langlands 是比较固定 $C$ 时不同 $\Psi$ 的边界条件范畴；部分边界条件可独立于 $C$ 普适定义。[t=00:25:34]
7. **缺陷与线算子。** 二维缺陷由 $G$ 的表示标记，余维二缺陷粗略由幂零共轭类标记。在 $T^2\times M_4$ 里把环面上的基本水平／竖直圆乘 $M_4$ 中线段嵌入，得 Wilson 线与 't Hooft 线；电磁对偶互换它们，得到边界条件范畴上的函子和几何 Hecke 算子。余维二缺陷放在 $M_2\times\{p\}$ 得绕 $p\in C$ 的分歧。[t=00:30:56]
8. **普适边界条件与 $T[G]$。** 让圆的纤维在“雪茄”尖端收缩为余维二，自动得到普适边界条件；在尖端放余维二缺陷可修改它。缺陷标号的一端是主嵌入（$SL_2^{\mathrm{Arthur}}\to G^\vee$，$SL_N$ 的 $N$ 维表示不可约），另一端 $\rho=0$ 对应 Dirichlet；其余对应 Nahm 极点。正则 Nahm 极点是最大极点，对偶于 Neumann。Neumann 可耦合带 $G$ 对称性的三维 SCFT；最小极限是 $T[G]$，带 $G\times G^\vee$ 整体对称性，$A$ 型有交换 Higgs/Coulomb 的自同构。[t=00:45:44] $T[SU(2)]$ 由 $U(1)$＋两个电荷 $1$ 超多重态实现，$A_1$ 奇点使红外对称性增强。[t=00:57:38]
9. **角上的手征代数。** 四维边界条件分成界面，在二维角上可出现手征代数；Witten 说若时间够还想讲 Jones 多项式、Khovanov 同调、量子群如何进入，但未展开。[t=01:02:33]

完整论证、公式、术语表和按时间锚点整理的时间轴见中文讲记 PDF。

## 产物清单

| 路径 | 内容 |
|---|---|
| [notes/BLK-010_规范理论与几何Langlands_中译讲记_v1.pdf](notes/BLK-010_规范理论与几何Langlands_中译讲记_v1.pdf) | **主交付**：12 页 XeLaTeX 成品，与 `main.tex` 同步 |
| [notes/main.tex](notes/main.tex) | 可独立编译的中文讲记：八节主体、编号公式、20 张板书快照选读、完整时间表、方法与边界 |
| [source/BLK-010_en_zh.jsonl](source/BLK-010_en_zh.jsonl) | **110 条**机器可读英中对照：`id,t_start,t_end,frame,en,zh,source_tier`；`id=B0001…B0110`；`frame` 对纯黑板且快照无精确对轴者为 `null` |
| [source/BLK-010_en_zh.md](source/BLK-010_en_zh.md) | 同语料人读版，每块有起止秒与校订英文／中文 |
| [source/BLK-010_zh_全译.md](source/BLK-010_zh_全译.md) | 按时间顺序的中文全译稿；约 14,779 字符（含标点） |
| [source/terms.tsv](source/terms.tsv) | 68 条术语，四列：英文／中文／仓内术语号或状态／说明 |
| [source/timeline.jsonl](source/timeline.jsonl) | 17 段连续主题时间轴，`t0..t1` 覆盖 0–3916 s，含 gist 与引用锚 |
| [source/metadata.json](source/metadata.json) | 权威元数据、来源、许可、流参数、统计与质量口径 |
| [source/review_notes.md](source/review_notes.md) | 来源实测、20 张快照逐张读图、ASR 校订表、B 级不确定项 |
| [tools/](tools/) | `paths.py`、`fetch.py`、`grab.py`、`asr.py`、`build_corpus.py`、`verify_delivery.py`；命令见 [tools/README.md](tools/README.md) |
| `.gitignore` | 排除 `_local/`、LaTeX 中间文件、编译 stdout、Python 缓存 |

`_local/`（不入库）实际保留：官方 MP4、PIRSA PDF、`pdfimages -j` 解出的 `board-000…081.jpg`、读图渲染/联系表、原始 ASR `v3.json`/`.srt`、四段校译 JSONL 与分项校订笔记、LaTeX 编译输出副本。原始资料可由公开 URL 与 `tools/` 重建，不随仓分发。

## 校订与已知边界（请先读）

- **B 级，不是逐字人工听校。** 英文 `en` 是校订稿：去掉无意义填充，整理残句，纠正音近术语；保留讲者的犹豫、自谦、问答、口语比喻和结束语。中文 `zh` 是完整口述全译，不是摘要。原始逐段 ASR 只在 `_local/asr/`，不是发布层。
- **讲者没有提供论文，PIRSA PDF 也不是幻灯片。** 它是 82 张自动截取的黑板快照；镜头会移动、讲者会遮挡、粉笔会擦写，且没有快照时间戳。讲记用 `[t=…]` 给口述时间、用“PDF p.N”给快照页序，**两者不是同一坐标系**；不声称每个公式都能精确对到某张快照，也不把快照当逐页讲义复制。读图只记清楚的词、图和式，残影与〔不清〕不猜补。
- **最需复核的听写。** `source/review_notes.md` §4 列全部类型：p3-05 的 `anomaly/holonomy group` 是较不确定的语义修复；p3-11 的 `SL(2,R)×π1` 与目标群 $G$ 或 $G^\vee$ 只按口述/板书示意；p3-33 观众提问严重误识别，公开校订稿保留 ASR 片段并标听不清，不编造问题；末段 `Khovanov homology` 是据 Jones 多项式、量子群并列主题的上下文恢复，不是听清的音。`decategorifying`、`twisted compactification`、`GNO dual group`、`automaton/automorphism group` 等也列 confidence。
- **讲者的认识论。** 多处是 “what people call”“is supposed to”“it turns out”“I hate to throw this assertion”，包括 $T[G]$ 的普适核说法、交换 Higgs/Coulomb 的自同构、对非阿贝尔局部系统的应用、角上的手征代数；本文保留为报告性/当时进行中的图景，不冒充已证定理。$T[SU(2)]$ 的红外对称性增强只按 Witten 口述解释，未独立算配分函数。$SL(2,R)$ 与通常 Arthur 参数 $SL(2,\mathbb C)$ 的差别是待核读法，不是我们的数学断言。
- **未达 A 的理由。** 未逐句人工回听，未做 30 处以上板书逐符号独立核对，板书没有讲者签发的官方文字对照。任何引用关键公式前请回官方档案核对。

## 复现

环境：Windows／Python 3.12／`requests`、`PyAV`、`faster-whisper`、`CTranslate2`、NumPy、Pillow／XeLaTeX（ctex、amsmath、booktabs、longtable、hyperref）／Poppler `pdfimages`、`pdfinfo`。脚本不硬编码本机路径，环境变量见 `tools/README.md`。最小流程：

```powershell
python tools/fetch.py                         # 官方 MP4 + PDF → _local
pdfimages -f 2 -l 83 -j _local/ref/pirsa_18030085.pdf _local/ref/raw/board
$env:VLN_MODEL = '<本机 CTranslate2 large-v3 权重目录>'
python tools/asr.py                            # 四段可续跑 → _local/asr/v3.json/.srt
# 口述校订、分块与全译另存 _local/translate/part{1..4}.jsonl
python tools/build_corpus.py                   # → source/BLK-010_{en_zh.jsonl,en_zh.md,zh_全译.md}
cd notes; xelatex -interaction=nonstopmode -halt-on-error main.tex  # 三遍
Copy-Item main.pdf 'BLK-010_规范理论与几何Langlands_中译讲记_v1.pdf'
cd ..; python tools/verify_delivery.py         # 轻量自检，不调用网络或模型
```

`build_corpus.py` 的输入 `raw_part*_final.json` 与 `part*.jsonl` 是本地校订层（不在 git）；本仓的公开三份文本已由它生成并入库。`verify_delivery.py` 只检查已发布包（行数、ID、时间单调、EN/ZH 非空、时间轴连续、术语四列、PDF 页数/魔数、无占位、工具不含本机绝对路径）。

## 权利与引用

建议引用：

> Edward Witten, *Gauge Theory, Geometric Langlands, and All That*, Perimeter Institute, 2018-03-22. PIRSA:18030085, DOI 10.48660/18030085. 中文整理：数译仓库 BLK-010 v1.0（2026-12-18，B 级待校）。

原始录像、音轨、截图与未校 ASR 版权归 Edward Witten / Perimeter Institute；本仓不发布原始媒体或截图，只发布自写讲记与整理语料。条目属于 `13_lecture_notes` 视频栏实验项目，与正式 `08_source_code/`、`datasets/` 隔离。若权利人提出调整，按 `04_playbook/24` 的权利规则处理。
