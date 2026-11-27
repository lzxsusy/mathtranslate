# SY02-49 BRIEF —— 几何 Satake 讨论班讲义（Ben-Zvi, Fall 2017）

## 1. 书目

| 项 | 内容 |
|---|---|
| 书名 | *Fall 2017 Geometric Satake Seminar* |
| 中译名 | 几何 Satake 讨论班讲义——2017 年秋 UT Austin 学生讨论班 |
| 主持 | David Ben-Zvi（UT Austin） |
| 记录/排版 | Arun Debray（live-TeX，vim） |
| 形态 | 学生讨论班讲义，非正式出版；2017-12-16 生成 |
| 篇幅 | 38 页（印刷页 = PDF 页，偏移 0），13 讲 |
| 底本文件 | `89e745157ca7b218f08a1394f11ae3e0.pdf`（用户提供，不入仓） |
| 权利 | 演绎作品；底本权利归主持者与记录者；权利人通知即撤下（L2） |
| 编号 | SY02-49（`03_translations_meta/` 续接 SY02-48） |
| 主题 | 几何 Satake 定理：仿射 Grassmann 簇 → 反常层 → 卷积 → Tannaka 重构 → Mirković–Vilonen 证明 → 物理与导出几何 |

## 2. 结构页表

| 节 | 讲者 | 日期 | 底本页 | 主题 | 译文章节文件 |
|---|---|---|---|---|---|
| 1 | Ben-Zvi | 9/1 | 1–2 | 几何 Satake 定理概览、对偶群、课程日程 | `s01-overview.tex` |
| 2 | Tom Gannon | 9/1 | 2–5 | Bruhat–Tits 树、格、经典 Satake | `s02-bruhat-tits.tex` |
| 3 | Rustam | 9/8 | 5–8 | 仿射 Grassmann 簇引论（拓扑与代数环路群、Beauville–Laszlo、ind-射影性） | `s03-affine-grassmannian.tex` |
| 4 | Richard H. | 9/15 | 8–13 | 仿射 Grassmann 簇的几何（Hecke 叠、根数据、Schubert 胞腔、维数、奇偶） | `s04-geometry-gr.tex` |
| 5 | Sebastian | 9/22 | 13–16 | 反常层（局部系统、分层、相交复形、Goresky–MacPherson） | `s05-perverse.tex` |
| 6 | Arun | 9/29 | 16–20 | 导出范畴与六函子、t-结构、反常 t-结构、分解定理预备 | `s06-derived.tex` |
| 7 | （Ben-Zvi 班） | 10/13 | 20–22 | 中性 Tannakian 范畴与 Tannaka 重构 | `s07-tannakian-neutral.tex` |
| 8 | Yan | 10/20 | 22–25 | 反常分解定理、硬 Lefschetz、半小、Springer 理论 | `s08-decomposition.tex` |
| 9 | Yuri | 10/27 | 25–28 | Tannakian 范畴：敌或友（$G_m$、Hodge 结构、Lurie 对偶、半单判据） | `s09-tannakian-friend.tex` |
| 10 | Richard W. | 11/3 | 28–30 | 卷积与几何 Satake 范畴、BD Grassmann 簇 | `s10-convolution.tex` |
| 11 | Vaibhav | 11/17 | 30–32 | Satake 范畴的对称幺半结构、融合积 | `s11-symmetric-monoidal.tex` |
| 12 | Rok | 12/1 | 32–34 | 几何 Satake 定理的证明、Mirković–Vilonen | `s12-proof.tex` |
| 13 | Ben-Zvi | 12/8 | 34–38 | 几何 Satake、物理与导出几何（Kapustin–Witten、BF 导出 Satake） | `s13-physics.tex` |

## 3. 关键决定

1. **编号 SY02-49**：续接 `03_translations_meta/` 现有最大号 SY02-48；与 SY02-17（朱歆文，严谨版）互补而非重复。
2. **页锚**：`\srcpage{N}` 放页首，页界落句中用 `\srcpageinl{N}`；底本无页码偏移。
3. **定理编号手写**：`\numthm{3.10}` + `\label{thm:3.10}`，与底本完全一致（含跳号），不用自动编号。
4. **公式重建**：PDF 文本层公式不可信，全部按上下文重建并对照 `工程文件/work/pages/pNNN.png`；原文有编号的公式用 `\tag{}` 保留编号。
5. **原文脚注与译注分离**：`\ofn{}`（原文注）/ `\yizhu{}{}`（有来源译注）/ `\yizhuw{}`（无外部依据）；译注只注「不注会读错」处。
6. **`(TODO: …)` 一律保留**：译作「（TODO：…）」，不补写不删除；底本笔误登记在 `资料卡/04-术语文献勘误.md`，正文照原文排印。
7. **Figure 1 用 TikZ 重绘**（原图取自 tex.stackexchange，不直接嵌入），图注保留原始出处。
8. **术语**：以 `01_corpus_zh/termbase.jsonl` 为准；本工程新增/改定记 `工程文件/work/glossary.tsv`，完工并入 termbase。
9. **单节施工**：每节独立 `.tex` + `工程文件/tools/check_section.py` 自检；主控统一编译 `源码/main.tex` 三遍。

## 4. 状态

- [x] 底本通读（38 页逐页）+ 通读笔记与疑点清单
- [x] 工程骨架、preamble、STYLE_GUIDE、glossary、BRIEF
- [x] §1 译注（样章，语气与体例基准）
- [x] §2–§13 译注（32,779 汉字，逐节 check_section 0 error）
- [x] 三遍 xelatex 0 error（66 页，0 missing char），成品 PDF 已生成
- [x] 资料卡五件套（00/01/02/03/04，03 = 133 条条款索引）
- [x] `datasets/satake17/` 38 张卡（29 概念 + 4 推导 + 5 勘误）+ index.jsonl + md/
- [x] `01_corpus_zh/` 段落 495 段 + termbase 121 条已并入
- [x] `03_translations_meta/SY02-49/投稿信息.md` + `RELEASE_REGISTER.csv` 一行
- [x] `09_thinking/` 思考链 `SY02-49-WF01` + index.csv 行
- [x] README「最近更新」+ `_meta/stats.json`（CHANGELOG 另有前 session 未提交条目，本次不并入提交）
- [ ] 推送 atomgit(main) + gitee(master)
