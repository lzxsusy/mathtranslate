# Ben-Zvi 学生讨论班《几何 Satake》资料卡（satake17）

**一句话定位**：这是 David Ben-Zvi 主持、Arun Debray 记录的 *Fall 2017 Geometric Satake Seminar*（UT Austin，2017 秋，13 讲，**38 页**）的中文资料卡。讲义用十三讲把几何 Satake 从 Bruhat–Tits 树一路铺到 Mirković–Vilonen 的证明与 Bezrukavnikov–Finkelberg 导出版本：经典 Satake → 仿射 Grassmann 簇的几何 → 反常层与导出范畴 → 分解定理 → Tannakian 重构 → 卷积与融合积 → 证明 → 物理与导出几何。本包把它拆成 **38 张卡（29 概念 + 4 推导 + 5 勘误）**，与 `08_source_code/SY02-49_几何Satake讨论班讲义/` 的中译注本逐页对齐。

## 一张卡只回答一个问题

- **概念卡**三问：这是什么？为什么需要它？哪里容易讲错？
- **推导卡**两问：这条推导怎么走通？每一步凭什么（原文写了什么，哪一步是我们补的）？
- **勘误卡**一问：底本这一处印错了什么，怎么读才对，证据在哪？

## 底本与规模

- **A** = David Ben-Zvi (seminar), Arun Debray (notes), *Fall 2017 Geometric Satake Seminar*, UT Austin, 2017-09-01 — 2017-12-08，**印刷页 1–38**（底本 PDF 页 = 印刷页，偏移 0）。引用一律写印刷页。
- **B** = 白名单二次文献（nLab、Stacks Project）与本库译注；**C** = 原始文献（[MV] Mirković–Vilonen, *Math. Res. Lett.* **14** (2007)；[BF] Bezrukavnikov–Finkelberg, *J. Amer. Math. Soc.* **21** (2008)；[BBD] Beilinson–Bernstein–Deligne, *Astérisque* **100** (1982)；[BL] Beauville–Laszlo, *C. R. Acad. Sci. Paris* **321** (1995)；[Gi] Ginzburg, *Perverse sheaves and $\mathbb C^*$-actions* 等）。
- 规模：**38 张 = 29 概念卡 + 4 推导卡 + 5 勘误卡**，全部 `status: "dev"`、`rights: "rewritten"`；八条轨道 O/A–G，页覆盖 1–38。
- 底本没有 LaTeX 源码，是 live-TeX 课堂记录；PDF 文本层可抽取（38 页、115,176 字符），但公式文本层不可信，全部引文与公式均对回页面图核对。

## 30 秒入口

| 想看什么 | 打开 |
| --- | --- |
| 全包骨架与三条阅读路径 | `MAP.md` |
| 按轨道浏览全部卡 | `md/index.md` |
| 机器可读轻量索引 | `index.jsonl` |
| 字段规范 | `SCHEMA.md` |
| 概念卡样例 | `cards/concepts/geometric-satake.json`、`cards/concepts/affine-grassmannian.json` |
| 推导卡样例 | `cards/derivations/mv-homology.json`、`cards/derivations/tannaka-recover-g.json` |
| 勘误卡样例 | `cards/corrections/intersection-homology-indices.json` |

## 三条阅读路径

1. **只想懂主定理在说什么**（约 10 分钟）：`geometric-satake` → `langlands-dual-group` → `satake-category` → `perverse-sheaf` → `convolution`。
2. **想懂证明怎么走**：`affine-grassmannian` → `schubert-cell` → `perverse-sheaf` → `intersection-cohomology` → `decomposition-theorem` → `satake-semisimple` → `tannakian-category` → `tannaka-recover-g` → `mirkovic-vilonen` → `iwasawa-stratification` → `mv-homology`。
3. **只关心「交换性从哪来」**：`convolution` → `factorization-space` → `ula` → `fusion-product` → `hecke-correspondence` → `derived-satake`。

## 术语

与 `08_source_code/SY02-49_几何Satake讨论班讲义/工程文件/work/glossary.tsv` 同一份冻结表（122 条，已并入 `01_corpus_zh/termbase.jsonl`）。四条硬约定：

- `perverse sheaf` 一律译「反常层」：本库既定译名，不译「偏反层」「反常束」。
- `geometric Satake` 译「几何 Satake」，不译「几何佐竹」；`Satake` 是人名，保留拉丁转写。
- `fusion product` 译「融合积」，`factorization space` 译「分解空间」，二者不可互换：前者是 $\mathrm{Sat}_X$ 上的卷积，后者是 $\prod X$ 上的代数结构。
- `semismall` 译「半小」；`minuscule` 译「极小（权）」并在首现括注 `minuscule`（底本拼作 `miniscule`，照录并登记）。

## 生产与校验

```bash
python tools/lint_cards.py --allow-missing     # 字段、id、related、anchor、页码范围
python tools/build_index.py                    # 重建 index.jsonl
python tools/render_md.py                      # 重建 md/
python ../../tools/card_spec_check.py --set satake17   # 全库规范 v1.0 校验
```

改卡请直接改 JSON 后重跑上面三条（本包没有生成器脚本）；`work/` 式的临时取证脚本留在 `08_source_code/SY02-49_.../工程文件/work/`，不进本目录。

## 权利

`rights: "rewritten"`：所有中文表述、定义重写、评注与 `why` 均为本库自撰；底本 PDF 不入库，卡内只引用页码与短句。底本为讨论班讲义（记录者在个人主页公开），中译注本见 `08_source_code/SY02-49_几何Satake讨论班讲义/成品/`，登记于 `RELEASE_REGISTER.csv`。
