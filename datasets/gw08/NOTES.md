# gw08 待复核清单（NOTES）

本集 64 张卡状态一律 `status = dev`。下面按类别列出**已知需要人工复核**的点；机器校验（结构、引文、锚点）通过不等于内容正确。

## 1. 与 ggl21 的关系

- [`../ggl21/`](../ggl21/README.md) 是同一篇（arXiv:0804.2902）的**旧流水线 13 卡**（9 概念 + 4 推导）：boundary-moment-map-shift、infinite-dimensional-gauge-group、nahm-moduli-complex-orbit、nahm-moduli-hyperkahler、neumann-dual-pole、osp-boundary-superconformal、pole-ordering-condition、selfdual-three-form-bc、sourced-nahm-equation；b-matrix-to-bc-family、moment-map-shift、nahm-moduli-to-orbit、selfdual-form-from-null-subspace。
- 本集**不覆盖** ggl21，两边并存：ggl21 的卡按旧 schema 写、引用格式不同；本集按 v1.0 规范重写并扩到 64 张。
- 复核点：两集对同一概念的**译名与定义措辞**是否一致。已知一致项：超对称边界条件、半 BPS、矩映射、超凯勒商、Nahm 方程、Slodowy 切片、幂零轨道、域壁、自对偶三形式。

## 2. 页码与分片归属（已处理，记录在案）

- 底本 PDF 页 = 印刷页 + 1；PDF 首页是 arXiv 封面，印刷页 1–2 为目录。
- **旧集 ggl21 的页号比印刷页大 1**（cards-a 复核）：引用 ggl21 的页码时不要与本集 `pages` 直接比较。
- **印刷页 30 的接缝**：§2.6.2「推广」尾段在 p.30 上半页，§3 标题与 (3.1) 在同页。该尾段归 `ch-a2-03.tex` 末（页锚 `\ysrc{30}` 在段首），`ch-a3-04.tex` 不再重复 p.30 锚。
- 图 12 幅目前是 fbox 占位框 + 中译图题，未重绘；`\ysrc` 页界不受图影响。

## 3. 原文笔误（译文照原 + 脚注，复核时确认处理方式）

| 位置 | 原文 | 判断 | 处理 |
|---|---|---|---|
| §3.2 首句（p.34） | 模空间记作 $\mathcal H$，§3.1 记作 $\mathcal M$ | 排版/笔误 | 照排 $\mathcal H$ + `\tn` |
| §3.2.3（p.35） | "the only independent Casimir orbit" | 疑为 invariant | 照译「Casimir 轨道」+ `\tn` |
| §4.3（p.83） | "eqn. (4.43) is equivalent to (4.45)" | 按逻辑应为 (4.42) | 照排 + `\tn` |
| §4.4（p.85） | "null subspaces of $V_8$" | $V_8$ 不存在，应为 $W_8$ | 照排 + `\tn` |
| §4.2（p.78–80） | $\Gamma_*$ 与 $\Gamma^*$ 混用 | 记号不统一 | 照原样分别排印，未统一 |
| §4.2（p.78–80） | $\Gamma_3$ 与 $\Gamma^3$ 混用 | 同上 | 照原样排印 |

## 4. 术语与译名取舍

- `hypermultiplet` = 超多重态；`vector multiplet` = 矢量多重态（不写「向量多重态」）。
- `moment map` = 矩映射（与 ggl21、SY02-61 一致）；不写「动量映射」。
- `hyper-Kähler` = 超凯勒（统一用「凯勒」，不写「卡勒」）。
- `geometric Langlands` = 几何 Langlands（按仓库既有约定，不写「几何朗兰兹」）。
- `Slodowy slice` 保留人名：Slodowy 切片。
- `domain wall` = 域壁；`folding trick` = 折叠技巧；`unfolding` = 展开。
- `vacua / vacuum moduli space` = 真空 / 真空模空间。
- `Kramers–Wannier duality` 保留人名：Kramers–Wannier 对偶。
- 新增术语已进 `08_source_code/SY02-54_.../工程文件/work/glossary.tsv`（136 条，含本批新增约 50 条）；本集卡内首次出现英文时两侧留半角空格。

## 5. 内容上待二次复核的卡

- `null-subspace-half-bps`、`symmetric-tensor-q`（§4.4）：原文论证最密，公式 (4.47)–(4.59) 的指标约定需逐符号核对。
- `general-nahm-pole`、`non-increasing-ordering`（§3.5）：一般极点的序关系与 §3.5.1 复流形分析只做了骨架，`theorems[].proof.status` 多为 `sketch`。
- `d3-ending-on-d5`（§3.4.3）：原文此处结论依赖 §3.4.2 的展开与后续文献，卡内 `gaps` 已注明。
- `ns5-nahm-moduli`（§3.9.3）：NS5 膜的模空间构造在原文中较简，卡内按原文范围写，未外推。
- `s-duality-boundary`（§3.8）：S-对偶「第一步」的边界条件映射，需与 SY02-61（Gaiotto 2016）的相应章节对照复核。

## 6. 权利与发布

- 底本为 arXiv 预印本（0804.2902v2），按仓库口径 `08_source_code` 工程可发布成品 PDF；本集卡片 `rights = rewritten`，不含原文整段英文（quote 为定位用短引）。
- 原文 PDF 未入库、未改名、未移动。
- **成品 PDF 本轮不入库**：12 幅图仍是占位框，先交源码与工程文件；重绘完成后按 `02_文献引进标准.md` 的 arXiv 底本口径在 `deliverable/` 发布。
- `08_source_code/SY02-54_.../deliverable/README.md` 记录了编译方式与校验数字。

## 7. 机器校验记录（2026-11-30 已全绿）

- `python tools/card_spec_check.py --set gw08 --strict`：见交付报告（目标 hard=0 legacy=0 warn=0）。
- `python datasets/gw08/tools/check_quotes.py`：目标 0 条 NO-HIT。
- `python datasets/gw08/tools/gen_index.py --check`、`gen_map.py --check`：目标一致。
- 工程侧：`xelatex` 三遍，0 error、0 undefined、0 overfull、0 missing character。
- 2026-11-30 实际结果：`card_spec_check.py --set gw08 --strict` → cards=64、hard=0、warn=0、legacy=0、strict=True；`check_quotes.py` → 201 条 quote、0 失败；`check_anchors.py` → 201 条 anchor（64 张卡）、0 失败；`gen_index.py --check`、`gen_map.py --check` 均 OK（index.jsonl 64 行、MAP.md 88 行）。
- 编译：60 页（扉页 1 + 目录 1 + 前置 3 + 正文 55），184 个编号公式（2.1–2.45、3.1–3.80、4.1–4.59），`\ysrc{3}`–`\ysrc{88}` 每印刷页恰一个。
