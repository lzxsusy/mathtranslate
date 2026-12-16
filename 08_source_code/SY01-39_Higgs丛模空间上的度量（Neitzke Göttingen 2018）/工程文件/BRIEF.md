# SY01-39 工程简报（BRIEF）

## 一、底本

- 题名：*Metric on moduli of Higgs bundles*
- 作者：Andrew Neitzke（Yale University；成稿时任职 University of Texas at Austin）
- 出处/版本：2018 年 3 月 1–4 日 Göttingen mini-workshop “Gauge theory and Geometry” 讲座笔记，
  22 页 PDF，构建 `177ef67`（2021-11-28），取自作者主页镜像 neitzke.github.io
- 页数：原文 22 页，译本待定
- 底本类型：公开课程讲义（未出版）；底本 PDF 属 L4，只在本机留档，不入库

## 二、目标

把底本完整译为中文 LaTeX 成品：数学零改动、中文书面语、全角标点；产出可独立编译的源码、
成品 PDF、资料卡五件套与投稿元信息。

## 三、结构与文件

```
SY01-39_Higgs丛模空间上的度量（Neitzke Göttingen 2018）/
├─ 源码/            main.tex + preamble.tex + sections/ + figures/
├─ 成品/            *.pdf + 预览/
├─ 资料卡/          00-速览 01-概念 02-命题 03-条款索引 04-术语文献勘误
├─ 工程文件/
│  ├─ BRIEF.md  STYLE_GUIDE.md（继承 kit/）
│  └─ work/        01_通读笔记 02_疑点清单 03_分块与编号对账 glossary.tsv reports/
├─ 投稿信息.md
└─ 版权与署名.md
```

## 四、关键决定

- 分四块施工（每块一名子代理，互不越界），Lead 装配并统一封面/编号：
  ch01 = 底本 p1–5（§1、§2.1、§2.2）；ch02 = p6–11（§2.3–2.7）；
  ch03 = p12–17（§3、§4）；ch04 = p18–22（§5、§6）。
- 公式编号一律 `\tag{底本号}` 强制，不依赖自动计数器，杜绝漂移。
- 手绘示意图从 300 dpi 渲染页裁切（`kit/crop.py`），不重绘；正文图注照译。
- 术语以 `工程文件/work/glossary.tsv` 为准（源自 `kit/glossary.tsv`，仅追加）。
- 编译：XeLaTeX + ctex `fontset=windows`（本机 fandol 会渲染成空白，禁用），三遍。

## 五、状态

- 2026-12-14 开工：建工程、写模板、派 4 块。
