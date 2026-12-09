# 参考资料：Gregory Moore 谱网络/对偶讲义（2026-12-09）

> 用途：本仓几何 Langlands 与相对 Langlands 各工程在「谱网络 / WKB / Hitchin / class S / 壁穿越」这一侧的一手参考。
> 版权：讲义与幻灯为作者个人主页公开材料，**PDF 不入库**（`.gitignore` 已挡 `源码/original/*.pdf`），本文件只记 URL、本地缓存位置与用法。
> 本地缓存（仓外）：`C:/Users/admin/Desktop/数译发布/_refs/GregoryMoore_谱网络/`
> 抓取脚本：`D:/数译发布/_refs/fetch_moore_final.sh`（按 `%%EOF` 校验续传，可重跑）
> 主页：<https://www.physics.rutgers.edu/~gmoore/>

## 一、清单（已落盘）

| 本地文件 | 年份·场合 | 规模 | 主题 | 我们用得上在哪 |
|---|---|---|---|---|
| `2018-Hamburg-L3-ClassS.pdf` | 2018 Hamburg，Lecture 9（原文标 Lecture 3） | 25 页 | **谱网络**：定义与构造、界面与形式平行移动、阿贝尔化与非阿贝尔化、谱网络态射 ↔ BPS 态、应用评述 | 谱网络定义与「壁穿越 = 态射」的叙述最紧凑；做术语与陈述卡首选 |
| `2018-Hamburg-L1-ClassS.pdf` | 2018 Hamburg，Lecture 7 | 70 页 | 谱网络讲座第 7 讲（同系列） | 系统讲次，术语与图例齐 |
| `2009-GGI-L4-WKBAndSpectralNetworks.pdf` | 2009 GGI 短课 L4 | 44 页 | WKB 与谱网络 | 谱网络从 WKB 曲线长出来的原始叙述（图片型 PDF，无文本层） |
| `2009-GGI-L3-HitchinSystemsWKB.pdf` | 2009 GGI 短课 L3 | 34 页 | Hitchin 系统与 WKB | Hitchin 纤维化/WKB 的入门推导（图片型） |
| `2009-Bonn-BPSStatesHitchinSystemsWKB.pdf` | 2009 Bonn | 71 页 | BPS 态、Hitchin 系统、WKB 三者关系 | 与几何 Langlands 的 Hitchin 侧对照（图片型） |
| `2012-Caltech-SpectralNetworksAndTheirApplications.pptx` | 2012 Caltech | 1.7 MB | 谱网络及其应用（幻灯） | 图多、适合取图例；如需 PDF 用 `soffice --headless --convert-to pdf` |
| `2019-IAS-OverviewOfGMNPapers.pdf` | 2019 IAS 组会 | 38 页 | GMN 论文综述（谱网络→BPS→壁穿越） | 快速定位 GMN 各篇结论，做「文献—结论」对照 |
| `2010-PiTP-WallCrossingLectures.pdf` | 2010 PiTP | 67 页 | BPS 态与壁穿越讲义（有文本层） | 壁穿越公式（KSWCF）与「乘子」叙述的标准写法 |
| `2009-GGI-L1-BPSWallCrossingBasics.pdf` | 2009 GGI 短课 L1 | 66 页 | 壁穿越基础 | 同上，更初等 |
| `2009-GGI-L2-KSWCFAndHyperkaehler.pdf` | 2009 GGI 短课 L2 | 69 页 | KSWCF 与超凯勒几何 | 与 SY02-60 的 twistor/超凯勒侧相关 |
| `2011-SCGP-SurfaceDefectsBPSWallCrossing.pdf` | 2011 SCGP | 72 页 | 曲面缺陷、BPS、壁穿越 | class S 与曲面缺陷的标准图景 |
| `2011-Solvay-SurfaceDefectsAndBPSSpectrum.pdf` | 2011 Solvay | 63 页 | 曲面缺陷与 BPS 谱 | 同上，更短 |
| `2012-FelixKlein-6d20ToPhysicalMathematics.pdf` | 2012 Felix Klein 讲座 | 210 页 | 6d (2,0) 到物理数学（有文本层，最系统） | 需要「物理侧完整叙述」时的唯一长文 |
| `2014-Lyon-BPSStatesHitchinSystemsQuivers.pdf` | 2014 Lyon | 88 页 | BPS 态、Hitchin 系统、箭图 | Hitchin 与箭图/四维理论的桥 |
| `2018-Hamburg-L2-ClassS.pdf` | 2018 Hamburg，Lecture 8 | 39 页 | 谱网络讲座第 8 讲 | 承接 L1、L3 的中间讲 |
| `2015-Munich-Handwritten-L1..L3.pdf` | 2015 Munich | 27 + 28 + 43 页手写 | 手写讲义（3 部分） | 推导细节与板书顺序；术语的英文化写法 |
| `2008-Trieste-Handwritten-L1..L4.pdf` | 2008 Trieste | 35 + 27 + 34 + 68 页手写 | 手写讲义（4 部分，共 164 页） | 更早期、更慢的推导 |
| `2017-SCGP-Handwritten-L1..L3.pdf` | 2017 SCGP | 16 + 13 + 16 页手写 | 手写讲义（3 部分） | 与 2011 SCGP 幻灯配套 |

> 完整性：全部文件按 `%%EOF` 校验；若某文件缺失或截断，重跑 `D:/数译发布/_refs/fetch_moore.py` 即续传（Range 断点，最多 4 轮）。
> 抓取状态（2026-12-09 11:26）：**25 份全部完整落盘、共 1,263 页、约 100 MB**（24 个 PDF + 1 个 pptx）。
> 其中 210 页的 `2012-FelixKlein-6d20ToPhysicalMathematics.pdf` 是 SY03-02 那篇 ICMP 短文的「详尽版本」（见其审校批注 N1），**已于 2026-12-09 收编为中译注本 SY03-62（215 页，含 676 条译注）**。

## 二、怎么用（三条，按性价比排序）

1. **术语对照**（最省）：只取定义句原文 + 我们的中文术语，做「英—中—出处」三列，进 `04_playbook` 术语表或工程 `术语与命名.md`。例：
   - *spectral network* / 谱网络；*WKB curve* / WKB 曲线；*branch point* / 分支点；*wall crossing* / 壁穿越；*BPS state* / BPS 态；*Abelianization* / 阿贝尔化；*Hitchin system* / Hitchin 系统；*class S* / S 类理论。
2. **陈述卡**：挑「定义/定理」各一条，抄英文原文 ≤60 字 + 页锚 + 我们的译文，作为 `资料卡/` 的 `已校` 来源（符合 `17` 号「五层资产」的 L3 资料层要求）。
3. **图例参考**：谱网络图、壁穿越图，取 Caltech 幻灯或 Hamburg L3 的画法，给自己的图注统一风格（不复制原图入库）。

## 三、与在办工程的对应

| 工程 | 用得上的材料 | 用法 |
|---|---|---|
| 几何 Langlands 讲座（谱网络/WKB/Hitchin/class S 各讲） | Hamburg L3、GGI L4、Bonn、Caltech | 术语与陈述卡；讲稿里的定义顺序可对照 |
| SY02-60《相对朗兰兹对偶》§6 剪切（shearing）与 twistor 侧 | GGI L2（超凯勒）、2012 Felix Klein、2019 IAS | 译注里补「物理侧同一构造」的一句；不要整段搬 |
| 审校/术语统一 | PiTP、SCGP 2011 | 壁穿越与曲面缺陷的标准英文写法 |

## 四、边界

- 不整段翻译讲义；引用只到「定义句 + 页锚」。
- 译注引用格式：`（Moore，2018 Hamburg 讲义，第 3 页）`，并在 `资料卡` 里记 URL。
- PDF 永不入库；`_refs/` 目录在仓库之外。
