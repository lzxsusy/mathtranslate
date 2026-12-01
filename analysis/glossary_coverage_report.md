# 几何 Langlands 术语规范与覆盖报告（2026-12-01）

## 1. 任务与范围

用户要求：以 nLab 的几何 Langlands 词条为英文基准，以香蕉空间为中文优先来源，统一本仓库各译本自行发明的术语；香蕉有译名的采用，没有的保留英文或自拟（须信达雅），最后覆盖正文。

实际扫描范围：`08_source_code` 下 81 个有术语资产的工程，`*.tex` 正文；重点为 51 个几何 Langlands 相关工程。

## 2. 底稿与数据

| 产物 | 规模 | 说明 |
|---|---:|---|
| `analysis/terms_all.tsv` | 14,683 行 | 汇总 56 份工程术语表、裁定表、termbase；按表头语义识别列 |
| `analysis/conflicts_by_foreign.tsv` | 750 个 | 一外多中 |
| `analysis/conflicts_by_zh.tsv` | 817 个 | 一中多外 |
| `analysis/nlab_terms.tsv` | 1,899 个 | 从 136 个 nLab 页面抽取 |
| `analysis/banana_results.json` | 24 组查询 | 香蕉空间 API 检索；专条 + 正文/导航用词 |
| `01_corpus_zh/数语规范/几何Langlands术语表_v2.tsv` | 146 条 | 规范主表 |
| `01_corpus_zh/数语规范/术语对照_香蕉空间_v2.tsv` | 146 条 | 英文 / 新定译名 / 香蕉依据 / 关系 |
| `01_corpus_zh/terms_frozen_几何Langlands主干.tsv` | 20 条改写 | 旧冻结表就地统一，保证 `build_norm.py` 采用新值 |
| `01_corpus_zh/terms_frozen_几何Langlands_v2.tsv` | 89 条 | 新增冻结条目 |

规范表状态：本库沿用 89、香蕉采用 25、保留英文 24、新拟 8；等级 B=25、I=121（不伪造 A 级）。

## 3. 关键裁决

- 采用香蕉：perfectoid=完全胚、diamond=钻石（仅 p 进）、tilt=斜置（仅 p 进）、adic=进制、affine Grassmannian=仿射 Grassmann 形、local field=局部域、conductor=导子、geometric Satake=几何 Satake 等价。
- 保留本库：perverse sheaf=反常层（香蕉“错致层”明列又译“反常层”）、isocrystal=等晶体（香蕉无专条；“有理晶体”易混）、stack=叠、cuspidal=尖点表示。
- 保留英文：shtuka、torsor、parahoric、gerbe、oper、affinoid、untilt。shtuka 不采用香蕉“块”（与 block 冲突）；torsor 首现括注“主齐性空间”。
- 统一拉丁：Langlands、Galois、Hecke、Higgs、Hitchin、Shimura、Weyl、Borel、Levi、Satake；不再用朗兰兹/伽罗瓦/希格斯/希钦/志村/外尔/博雷尔/列维。

## 4. 迁移结果

| 轮次 | 文件 | 处数 | 说明 |
|---|---:|---:|---|
| 全局（首轮 SY02） | 408 个 `.tex` | 2,918 | 人名/拉丁化、仿射 Grassmann 形、环路群、叠、非分歧、特征层等 |
| 全库补迁移 | 170 个 `.tex` | 1,653 | SY01/SY03/SY05/SY07/SY08/SY99 等剩余旧词 |
| p 进定向（8 工程） | 58 个 `.tex` | 774 | 完全胚、钻石、斜置、进制空间、等晶体（保留） |
| 译注与残余同步 | 28 个 `.tex` | 87 | `\yizhu`/`\footnote` 中的旧词 |
| 工程术语表 | 26 个 `glossary.tsv` | 64 格 | 只改中文列 |
| 拉丁-汉字空格 | 246 个 `.tex` | 3,395 | 2 个以上拉丁字母成词与汉字相邻时补半角空格 |
| 规范表重建 | `TERMS.tsv` / `CONFLICTS.tsv` | 2,777 / 160 行 | `tools/build_norm.py` |

相对 `atomgit/main`：691 个文件修改，627 个 `.tex`，32,164 insertions / 8,583 deletions；本轮生成的 `.tex.bak` 已删除（gitignored，不在提交中）。

`TERMS.tsv` 重建后：术语 2,776、记号 76、冲突 159、宏 786；B 级 244、I 级 319、frozen 775。

## 5. 编译抽检

| 工程 | 引擎 | 页数 | 结果 |
|---|---|---:|---|
| SY02-26 局部 Langlands 对应的几何化 | xelatex | 43 | OK，2 passes |
| SY02-31 朗兰兹纲领 II | xelatex | 496 | OK，3 passes |
| SY02-41 Berkeley 讲义 | xelatex | 152 | OK，3 passes |
| SY02-29 局部 Langlands 几何化综述 | xelatex | 64 | OK，3 passes |
| SY02-70 Gaitsgory 消失猜想（main 新增） | xelatex | 71 | OK，3 passes |
| SY01-07 几何内窥与镜像对称 | xelatex | 97 | OK，3 passes |

警告均为既有 underfull/overfull 与重复 `srcpage` 标签，不涉及本轮术语替换。

## 6. 残留与例外（有意保留）

| 词 | 残留数 | 原因 |
|---|---:|---|
| 菱形 | 87 | 含菱形算子、Hodge 菱形、菱形图表等非 p 进义；p 进正文已改“钻石” |
| 倾斜 | 80 | 多为 tilting sheaf/module、倾斜对象；不是 tilt |
| 等晶体 | 112 | 本库裁决保留；香蕉无专条 |
| 无分歧 | 14 | 含“无分歧点/无分歧覆叠”等 unbranched 义，未强改 |
| 完满 | 20 | SY08-04 的 perfect field（完满域），不是 perfectoid，未改 |
| 几何朗兰兹 | 0 | 已清零 |

另有 `Hilbert 菱形` 已同步为 `Hilbert 钻石` 的 3 个资料卡/报告文件。

## 7. 已知风险

1. **p 进限定正则的边界**：`diamond` 只改 p 进工程，并排除 `Hodge 菱形`、`菱形算子`、`菱形交换图`、`Hilbert 菱形→钻石`；仍可能漏掉“Hilbert 菱形”之外的图示用法，需要人工复核 diff。
2. **shtuka/torsor/parahoric 保留英文**：与香蕉“块/主丛/抛孔”不同，是主动例外；译注需解释，避免读者以为漏译。
3. **CRLF**：多数 `.tex` 原为 CRLF，本轮写回保持 CRLF；git 提示 future checkout 会转 LF，提交时不要开 `core.autocrlf` 统一化，否则 diff 会爆炸。
4. **`.bak`**：本轮生成的 `.tex.bak` 已全部删除，未入库；若需回滚，从 AtomGit 的 `terms/glossary-v2` 分支取原文件。
5. **未覆盖**：`.md` 报告、资料卡、`工程文件/work` 下的旧术语只做了 Hilbert 一处同步；正文与术语表已覆盖，周边文档未全量清理。

## 8. 复现命令

```bash
python analysis/build_terms.py
python analysis/extract_nlab.py
python analysis/build_glossary_v2.py
python tools/term_migrate.py 08_source_code --map 01_corpus_zh/数语规范/_清洁/map_global_GL.tsv --dry-run --max-age-hours 0
python tools/term_migrate.py 08_source_code --map 01_corpus_zh/数语规范/_清洁/map_global_GL.tsv --write --max-age-hours 0
python tools/term_migrate.py 08_source_code/SY02-26_* 08_source_code/SY02-29_* 08_source_code/SY02-31_* 08_source_code/SY02-41_* --map 01_corpus_zh/数语规范/_清洁/map_padic_GL.tsv --write --max-age-hours 0
python tools/term_space_gl.py --dry-run
python tools/term_space_gl.py
python tools/term_glossary_sync.py --write
python tools/build_norm.py
```

## 9. 结论

本轮把“各工程自定术语”变成“一份 146 条总表 + 可执行迁移映射”，并对 627 个 `.tex` 做了 5,443 处术语替换（含译注）、3,395 处拉丁-汉字空格补齐，六个核心工程编译通过。香蕉空间能给的译名已经吃进来；香蕉没有或与常用义冲突的，明确保留英文或本库写法，并写清了理由。
