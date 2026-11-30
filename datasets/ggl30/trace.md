# trace：判断点与弯路

| 判断点 | 依据 | 结论与理由 | 事后确认 |
|---|---|---|---|
| 1. PDF 页与印刷页的对应 | `txt/30/p001.txt` 只有 Brandeis 封面（handle 20.500.14394/34872），p002 页脚为 1 | 全文页码统一用 PDF 页序，引用写作 p.2–p.12；卡片 pages 也填 PDF 页 | verify_pages 的 26 条 A quote 全部命中声明的 PDF 页，无偏移 |
| 2. 渲染 p007 时 PDF 路径 | 第一次命令写 `pdf/30_ggl30.pdf`，报 `pymupdf.FileNotFoundError: no such file: 'pdf/30_ggl30.pdf'` | 用 ops_glob 查 `pdf/*.pdf`，实际文件是 `pdf/30_Mirkovic-Vilonen.pdf`；改路径后渲染成功 | `out/30_ggl30/external/p007.png` 生成（1700×2200），目视核对 (3.12) 成功 |
| 3. (3.12) 的 i^0→i^* 是否笔误 | 第一行 `i^0 j_{!*}`，第二行直接写 `i^* j_{!*}`；同页 Remark 3.13 明写 `i^0=i^*[−1]` | 初判“漏写 [−1]，像笔误”；渲染 p007 后确认印刷页本身如此，且 shift 可隐含在等号中，不能证明是错。改判为“阅读提示”，不入 errata，写进两张卡的 pitfalls 与 notes | p007.png 逐字核对；notes「未入 errata 的文本问题」已记录，lint 未把它当 errata |
| 4. 期刊版卷页 | arXiv abs 页只有 Comments “Amstex, 12 pages”，没有 journal-ref | 不能从 abs 页得到卷页；改查 Scopus、zbMATH、AMS 书目三处，均为 Math. Res. Lett. 7 (2000), no. 1, 13–24，附 DOI/MR/Zbl | 三处独立书目一致，写入 notes 书目表与外部来源表第 2 行 |
| 5. E1 的置信度 | §1 写 “Theorem 4.3”，p.8 实际是 Theorem 4.4，全文无 Theorem 4.3 | 起初想判 high（内部明确不自洽）；但前身 alg-geom/9703010 可能用旧编号，且找不到第二处独立出处，按 BRIEF 降为 low，卡片保留订正并加 corrections | errata.tsv E1 为 low/open；lint 通过（low 不要求依据2）；weight-decomposition 卡 corrections 指向 E1 |
| 6. C1 的 dim G_λ=2ht(λ) 出处 | p.3 只定义 G_λ 与参数化，没有直接给维数公式；p.8 (4.6a) 给 dim(S_ν∩G_λ)=ht(ν+λ) | 不能把公式挂在 p.3；改用 (4.6a) 取 ν=λ（此时 S_λ∩G_λ 包含 λ 的开轨道），并在 provenance_note 说明这是推导而非原文直述 | 卡片 C1 的 provenance_note 已写明；audit_locators 对含 (4.6) 的 locator 校验通过 |
| 7. errata 的「影响卡片」空值 | 首轮 lint 报 `errata E2 的影响卡片 - 不存在` 等 3 条 | lint 把字段按逗号 split，`-` 被当成卡片 id；改成空字段（保留 9 列）后通过 | 重跑 lint：`[ok] 包级检查：核对节 + errata 4 条`，错误 0 |
| 8. 外部来源的 pages 怎么填 | lint 要求 pages 为 1..12，且 verify_pages 只拿 A 类 quote 比对本篇 PDF；C 类若填 Zhu 的页码会越界 | C 类来源的 pages 填本篇对应页（C6 [8,8]、C7 [9,9]、C8 [10,10]），section 写外部作品的精确定位，provenance_note 说明这一约定 | lint 通过；verify_pages 报“跳过非 A 来源 4 条”，正好对应 4 条 C 类 source |
| 9. 定理 4.4a 的 `k̸` | txt 抽取作 `k̸ = 2 ht(ν)`，像是 k 带斜杠的排版错误 | 渲染 p008 后确认排版是 `k ≠ 2ht(ν)`，不是笔误；卡片直接写 ≠ | p008.png 目视确认；C6 的 statement 与 quotes 均未把 `k̸` 当原文 |
| 10. 术语「Satake 同构」撞名 | term_index 首轮报 `classical-satake` 的别名与 `goresky04/concept/satake-parameter` 撞名 | 两者概念不同（球 Hecke 代数同构 vs Satake 参数化）；把别名改为「球 Hecke 代数同构」，并在 notes 记旧卡 id 与理由 | 重跑 term_index，撞名只剩 affine Grassmannian 一处（同一概念的合法复用） |
| 11. C9 引文里的 `ˇG` 能否过 verify | p.11 原文用 `ˇG`（caron + G），txt 里也是分开的两个字符 | 担心归一化后与页面文本不一致；仍按逐字引文写入，交给 verify_pages 判定 | verify_pages 26 条 0 问题，说明 a-z0-9 归一化把 `ˇ` 去掉了，引文匹配成功 |
| 12. Zhu 的 nLab/网页定位 | nLab `geometric+Satake+correspondence` 返回 404 | 正确页名是 `geometric+Satake+equivalence`；改抓该页，得到 DMod(Gr_G)^{L^+G}≃Rep(^L G) 与“交换约束是 additional data”两句 | notes 外部来源表第 6 行与 C5/C7 的 provenance 均引用该页，HTTP 200 |
