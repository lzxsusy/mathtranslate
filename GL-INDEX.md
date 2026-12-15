# 几何 Langlands 专题索引（不用插件，点开仓库就能查）

这是给「第一次点开本仓库、还不会用检索插件」的读者准备的入口。
目标：让你在几分钟内知道**该读哪篇、源码在哪、引用怎么核**。

## 1. 先读哪一篇

两篇长篇中文综述并排（数学版 + 物理版）：

- **数学版** —— [`datasets/encyclopedia/pages/geometric-langlands.md`](datasets/encyclopedia/pages/geometric-langlands.md)：从数学侧建立几何 Langlands 的现代陈述、2024 五部曲证明与现状（当前 v2.0.7（2026-11-29），status: reviewed；§0 导读 → §1 罗塞塔石碑/历史 → §2 现代陈述 → §3 2024 五部曲 → §4 物理侧 → §5 展望 → 附录 A–F）；站点入口 [`site/gl/geometric-langlands.html`](site/gl/geometric-langlands.html)。
- **物理版** —— [`datasets/encyclopedia/pages/geometric-langlands-physics.md`](datasets/encyclopedia/pages/geometric-langlands-physics.md)：从物理侧出发，沿 4d N=4 SYM 的 S-对偶、GL 扭化、Hitchin 模空间、镜像对称、膜与 Hecke 特征层走到量子 Langlands、六维起源与 2024 数学证明（v1.0.0（2026-12-15），status: reviewed；§0–§11 + 附录 A–F，207 页，36 张图版，阅读路线见其附录 C）；站点入口 [`site/gl/geometric-langlands-physics.html`](site/gl/geometric-langlands-physics.html)。

| 想做什么 | 读什么 |
| --- | --- |
| 看全景（15 分钟） | §0 导读 + §2 主定理 |
| 系统读证明（一天） | §3「2024 五部曲」+ 附录 E 证明总图 |
| 看物理侧 | §4 + Kapustin–Witten 中译 |
| 只看结论与开放问题 | §0.4 诚实声明 + §5 展望 |

综述的**历史版本**完整保留在 [`datasets/encyclopedia/pages/versions/`](datasets/encyclopedia/pages/versions/)：
当前版 v2.0.7 与 6 个历史快照（v1.0.1、v2.0.2–v2.0.6）；版本规则见
[`VERSIONS.md`](datasets/encyclopedia/pages/versions/VERSIONS.md)。

## 2. 已译文献（按数学侧 / 物理侧 / 跨侧分组）

所有工程都在 [`08_source_code/`](08_source_code/) 下，每个目录有 `源码/`（LaTeX）、`工程文件/`
（任务书、术语、报告），部分有 `成品/`（PDF；是否公开见 [`RELEASE_REGISTER.csv`](RELEASE_REGISTER.csv)）。

分类主数据在 [`_meta/gl_taxonomy.json`](_meta/gl_taxonomy.json)，判据与逐条理由见
[`04_playbook/34_几何Langlands资料分类_v1.md`](04_playbook/34_几何Langlands资料分类_v1.md)。
全量 **81 部**：数学侧 56、物理侧 22、跨侧 3；其中 6 部已翻译、待入库（站点标「待入库」）。
下表的编号都能在静态站点专题页 [`site/gl/index.html`](site/gl/index.html) 点到详情页与源码目录；
这里只列组与编号，避免和站点维护两份链接。

### 数学侧（56 部）

以数学对象与定理为主。综述 §2–§3 的底本都在这一侧。

| 组 | 部数 | 编号 | 一句话 |
| --- | --- | --- | --- |
| M1 证明与主源 | 8 | SY02-35、45、33、46、47、52、53、50 | 综述直接引用的原始证明与主源 |
| M2 导论、讲义与综述 | 15 | SY02-08、09、10、13、16、21、24、29、31、38、41、43、48、49、SY99-04 | 从零建立语言，含中文导读与研究生课程 |
| M3 几何 Satake、Hecke 与量子 Langlands | 9 | SY02-17、20、36、40、44、69、70、71、74 | Satake 等价、Hecke 特征层、Whittaker 与消失猜想 |
| M4 shtuka、局部 Langlands 与函数域 | 9 | SY02-15、18、19、26、28、30、32、39、72 | shtuka、Fargues–Scholze 路线、迹公式与函子性 |
| M5 Hitchin、Higgs 与谱簇 | 4 | SY02-14、34、65、66 | 物理侧 S-对偶的数学落点 |
| M6 范畴、叠与 D-模工具 | 9 | SY02-12、22、27、64、73、76、77、78、79 | 做证明要用的机器 |
| M7 顶点代数与手征代数 | 2 | SY02-25、80 | 接共形场论与量子 Langlands 的代数线 |

### 物理侧（22 部）

以场论为主。综述 §4 的物理落点，读之前需要一点 QFT 语言。

| 组 | 部数 | 编号 | 一句话 |
| --- | --- | --- | --- |
| P1 S-对偶与拓扑场论（KW 主线） | 12 | SY02-37、06、62、SY03-20、23、54、61、57、07、51、05、SY99-02 | N=4 SYM 的 S-对偶 ↔ 几何 Langlands |
| P2 镜像对称、Hitchin 与几何内窥 | 3 | SY05-25、SY01-07、SY99-03 | 与几何 Langlands 平行的物理路线 |
| P3 超对称规范理论前史 | 4 | SY02-03、04、01、02 | 读 KW 之前要有的 N=2 语言 |
| P4 量子 Langlands 的物理构造 | 3 | SY02-67、63、75 | 边界条件与顶点代数的物理实现 |

### 跨侧与桥梁（3 部）

| 组 | 部数 | 编号 | 一句话 |
| --- | --- | --- | --- |
| X1 物理 ↔ 数学的翻译 | 3 | SY02-11、42、SY03-21 | 两侧都重，单独成组避免归错边 |

### 先读三篇

| 想做什么 | 读什么 |
| --- | --- |
| 15 分钟知道几何 Langlands 是什么 | [SY02-10 Ben-Zvi《几何朗兰兹对偶是什么？》](<08_source_code/SY02-10_几何朗兰兹对偶是什么？/>) |
| 系统入门（研究生课程） | [SY02-48 Ben-Zvi 几何 Langlands 课程讲义](08_source_code/SY02-48_Ben-Zvi几何Langlands课程讲义/) |
| 看物理侧源头 | [SY02-37 Kapustin–Witten](<08_source_code/SY02-37_电磁对偶与几何Langlands纲领（Kapustin–Witten）/>) |

> 完整的「81 部相关工程」表（含底本、源码文件数、发布状态）在静态站点专题页：
> [`site/gl/index.html`](site/gl/index.html)。工程总表：[`site/p/index.html`](site/p/index.html)。

## 3. 五篇证明原文（arXiv，本站未翻译）

| 论文 | 标题 | 作者 | arXiv |
| --- | --- | --- | --- |
| GLC I | Proof of the geometric Langlands conjecture I: construction of the functor | Gaitsgory–Raskin | [2405.03599](https://arxiv.org/abs/2405.03599) |
| GLC II | Proof … II: Kac–Moody localization and the FLE | Arinkin–Beraldo–Campbell–Chen–Færgeman–Gaitsgory–Lin–Raskin–Rozenblyum | [2405.03648](https://arxiv.org/abs/2405.03648) |
| GLC III | Proof … III: compatibility with parabolic induction | Campbell–Chen–Færgeman–Gaitsgory–Lin–Raskin–Rozenblyum | [2409.07051](https://arxiv.org/abs/2409.07051) |
| GLC IV | Proof … IV: ambidexterity | Arinkin–Beraldo–Chen–Færgeman–Gaitsgory–Lin–Raskin–Rozenblyum | [2409.08670](https://arxiv.org/abs/2409.08670) |
| GLC V | Proof … V: the multiplicity one theorem | Gaitsgory–Raskin | [2409.09856](https://arxiv.org/abs/2409.09856) |
| char p | Geometric Langlands in positive characteristic from characteristic zero | Gaitsgory–Raskin | [2508.02237](https://arxiv.org/abs/2508.02237) |

## 4. 引用怎么核

- 综述正文的〔简称 编号/节, 页码〕就是出处；简称表与页码基准见综述 **§0.5** 与**附录 C**。
- CL23 的页码用**英文原书页**（`glc2023.pdf`，85 页，PDF 页 = 书页）；中译注本的印刷页码是另一套，不要混用。
- SCH26 的页码用**原文印刷页** p.1–56；KW06 用原文节 + 印刷页；F09 印刷页记作 `1010–NN`，正文引用写 `p.NN`。
- 有编号的定理/定义给编号；BZ26 这类无编号综述给节 + 页码。

## 5. 资料卡与站点

- 资料卡总入口：各 `datasets/*/cards/` 目录；几何 Langlands 相关 308 张
  （benzvi_glc / glc / glc1 / kw06 / raskin_glc / sy0246 / frenkel09）。
- 静态站点：专题导航 [`site/gl/index.html`](site/gl/index.html)，百科专题页
  [`site/topics/index.html`](site/topics/index.html)；公开地址见 README 的 Pages 说明。
- 站点由 [`tools/build_site.py`](tools/build_site.py) 生成，**不要手改 `site/`**；
  重新生成：`python tools/build_site.py`。
