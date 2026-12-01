# 几何 Langlands 专题索引（不用插件，点开仓库就能查）

这是给「第一次点开本仓库、还不会用检索插件」的读者准备的入口。
目标：让你在几分钟内知道**该读哪篇、源码在哪、引用怎么核**。

## 1. 先读哪一篇

长篇中文综述：[`datasets/encyclopedia/pages/geometric-langlands.md`](datasets/encyclopedia/pages/geometric-langlands.md)
（当前 v2.0.2，status: reviewed，两轮独立审稿后定稿；§0 导读 → §1 罗塞塔石碑/历史 → §2 现代陈述 → §3 2024 五部曲 → §4 物理侧 → §5 展望 → 附录 A–E）

| 想做什么 | 读什么 |
| --- | --- |
| 看全景（15 分钟） | §0 导读 + §2 主定理 |
| 系统读证明（一天） | §3「2024 五部曲」+ 附录 E 证明总图 |
| 看物理侧 | §4 + Kapustin–Witten 中译 |
| 只看结论与开放问题 | §0.4 诚实声明 + §5 展望 |

综述的**历史版本**完整保留在 [`datasets/encyclopedia/pages/versions/`](datasets/encyclopedia/pages/versions/)：
当前版 v2.0.2 与旧版 v1.0.1 各有一份完整快照；版本规则见
[`VERSIONS.md`](datasets/encyclopedia/pages/versions/VERSIONS.md)。

## 2. 已译文献（带 LaTeX 源码）

所有工程都在 [`08_source_code/`](08_source_code/) 下，每个目录有 `源码/`（LaTeX）、`工程文件/`
（任务书、术语、报告），部分有 `成品/`（PDF；是否公开见 [`RELEASE_REGISTER.csv`](RELEASE_REGISTER.csv)）。

### 证明与主源（综述 §1–§3 的直接底本）

| 编号 | 译注工程 | 底本 |
| --- | --- | --- |
| SY02-45 | [Scholze 布尔巴基 1252：几何 Langlands 的证明](08_source_code/SY02-45_Scholze布尔巴基1252几何Langlands的证明/) | P. Scholze, *Geometric Langlands* (Bourbaki n° 1252) |
| SY02-33 | [陈麟《几何 Langlands 理论导论》中文译注](08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/) | Lin Chen, *Introduction to Geometric Langlands Theory* |
| SY02-46 | [Laumon 布尔巴基 906：Drinfeld–Langlands 对应](08_source_code/SY02-46_Laumon布尔巴基906Drinfeld-Langlands对应/) | G. Laumon, Bourbaki n° 906 |
| SY02-47 | [Raskin：射影曲线上的几何 Langlands 讲义](08_source_code/SY02-47_Raskin射影曲线上的几何Langlands讲义/) | S. Raskin, lecture notes |
| SY02-10 | [Ben-Zvi：几何朗兰兹对偶是什么？](08_source_code/SY02-10_几何朗兰兹对偶是什么？/) | D. Ben-Zvi, AMS Current Events Bulletin 2026 |
| SY02-35 | [几何 Langlands 猜想 I：函子的构造](08_source_code/SY02-35_几何Langlands猜想I_函子的构造/) | Gaitsgory–Raskin, [arXiv:2405.03599](https://arxiv.org/abs/2405.03599)，中译 59 页 |

### 导论、讲义与基础（先建立语言）

| 编号 | 译注工程 | 底本 |
| --- | --- | --- |
| SY02-13 | [Gaitsgory：几何朗兰兹非正式导论](08_source_code/SY02-13_Gaitsgory_几何朗兰兹非正式导论_中文译注/) | D. Gaitsgory, informal introduction |
| SY02-17 | [仿射 Grassmann 簇与几何 Satake 等价](08_source_code/SY02-17_仿射Grassmann簇与几何Satake等价/) | 几何 Satake 原始文献 |
| SY02-48 | [Ben-Zvi：几何 Langlands 课程讲义](08_source_code/SY02-48_Ben-Zvi几何Langlands课程讲义/) | UT Austin M390C notes |
| SY02-41 | [局部 Langlands 几何化 Berkeley 讲义](08_source_code/SY02-41_局部Langlands几何化Berkeley讲义/) | Berkeley course notes |
| SY02-49 | [几何 Satake 讨论班讲义](08_source_code/SY02-49_几何Satake讨论班讲义/) | Fall 2017 seminar |
| SY02-31 | [朗兰兹纲领 II：朗兰兹对应的几何化](08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/) | The Langlands Program II |

### 物理侧（综述 §4）

| 编号 | 译注工程 | 底本 |
| --- | --- | --- |
| SY02-37 | [电磁对偶与几何 Langlands 纲领（Kapustin–Witten）](08_source_code/SY02-37_电磁对偶与几何Langlands纲领（Kapustin–Witten）/) | Kapustin–Witten, hep-th/0604151 |
| SY05-25 | [Witten：镜像对称、Hitchin 方程与朗兰兹对偶](<08_source_code/SY05-25_镜像对称、Hitchin 方程与朗兰兹对偶/>) | E. Witten, arXiv:0802.0999 |
| SY02-06 | [规范理论、分歧与几何朗兰兹纲领](08_source_code/SY02-06_规范理论、分歧与几何朗兰兹纲领/) | Gukov–Witten |
| SY02-05 | [电磁对偶与 Langlands 纲领之间](08_source_code/SY02-05_电磁对偶与 Langlands 纲领之间/) | D. Ben-Zvi |
| SY02-23 | [规范场论与几何朗兰兹的解析形式](08_source_code/SY02-23_规范场论与几何朗兰兹的解析形式/) | 解析形式讨论 |
| SY01-07 | [几何内窥与镜像对称](08_source_code/SY01-07_几何内窥与镜像对称/) | Frenkel–Witten |
| SY03-20 | [规范理论与几何朗兰兹续谈](08_source_code/SY03-20_规范理论与几何朗兰兹续谈/) | E. Witten |

> 完整的「62 部相关工程」表（含底本、源码文件数、发布状态）在静态站点专题页：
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

- 资料卡总入口：各 `datasets/*/cards/` 目录；几何 Langlands 相关 306 张
  （benzvi_glc / glc / glc1 / kw06 / raskin_glc / sy0246）。
- 静态站点：专题导航 [`site/gl/index.html`](site/gl/index.html)，百科专题页
  [`site/topics/index.html`](site/topics/index.html)；公开地址见 README 的 Pages 说明。
- 站点由 [`tools/build_site.py`](tools/build_site.py) 生成，**不要手改 `site/`**；
  重新生成：`python tools/build_site.py`。
