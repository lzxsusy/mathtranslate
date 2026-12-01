# trace：判断点与弯路

| 判断点 | 依据 | 结论与理由 | 事后确认 |
| --- | --- | --- | --- |
| 1. 页码用 PDF 页还是印刷页 | 用户交代「p002 页眉 2，p013 页眉 13」 | PDF 页 = 印刷页，`sources.pages` 直接用 1..13 | 逐页读 `txt/41/p001–p013` 首页行：奇页页眉 "ELLIPTIC SPRINGER THEORY"、偶页页眉是页码，13 页对得上 |
| 2. txt 里 `p̄` 变 `p`、矩阵成乱码，是抽取问题还是原文笔误 | p10 的句子前后矛盾（同段首句 $p:\Bun_B\to\Bun_G$，末句改成 $\Bun_H$） | 先怀疑 OCR；下载 arXiv 源包解压 TeX（1450 行），第 1089 行原文就是 `\Bun_H` | **真弯路**：确认是作者笔误而非抽取错误，登记 errata E1，并在 p10 卡片加 `corrections` |
| 3. 「特征层」按哪个意思译 | 旧卡 `gaits04/concept/character-sheaf` 的定义（交换群上一维局部系统、Lang 同态/Artin–Schreier） | 起初准备照旧卡写「ℓ-进特征层」；读旧卡正文后改判：本篇是 Springer 型（奇异支撑在幂零锥的非相交层），与 ℓ-进无关 | **真弯路**：terms.tsv 与卡片 pitfalls 都加「同名不同义」注，notes §4 外部来源第 6 条留痕 |
| 4. anchor/locator 能不能写式号 `(2.2)` | 读 `audit_locators.py`：同时含 `p.N` 与 `(x.y)` 的段会按括号式号回查该页 | 本篇**无编号公式**（grep 全文无 `(1.2)` 类），一律写 `A p.N §x.y`，绝不写括号式号 | 重跑 audit 确认 0 mismatch；`sources.anchor` 全部匹配 `^[A-D] p\.\d+` |
| 5. 引文怎么截才「12–120 字符且逐字」 | 公式乱码会把字符索引带偏半个词（第一次截出 "lliptic"） | 改为：连字展开 + 小写 + 去非字母数字的 norm 校验，逐条回查 `txt/41` 页 | **真弯路**：`external/qcheck.txt` 记录 34 条 OK、2 条 MISS（一条 122 字超限、一条页内找不到），按记录换掉 |
| 6. `related` 能不能指向别的包（如 `glc/concept/springer-resolution`） | lint 报「related 指向不存在的卡」，它只认本包 id | 改为本包 9+3 张互链；外部接口改记在 D 类 `sources.section` 与 `provenance_note` 里 | **真弯路**：首轮 lint 22 个错误里一半是跨包 related，改完归零 |
| 7. 推导卡 id 能不能带大写 | lint 的 id 正则只允许 `[a-z0-9-]` | `smallness-of-mu-E` 不合法，改名 `smallness-of-mu-e`，删旧文件 | lint 通过；`ggl41/deriv/smallness-of-mu-e` 与 related 引用同步 |
| 8. $S_{E,L}$ 要不要补 $[\dim]$ | 经典 $S_N=\mu_{N!}\mathbb C_{\tilde N}[\dim N]$ 的记忆 | 本篇 $\dim B_E=\dim G_E$，Cor 2.4 与 §2 的写法都不移位；补了就不是反常层 | 卡片 `pitfalls` 明写「不要补 $[\dim]$」 |
| 9. $\mu_E$ 的紧合性来自「度零半稳定的紧性」还是 Hecke 有界 | 模叠 $\Bun_G$ 本身不紧，度零半稳定也不紧 | 紧合性来自 $B$-结构的度被 $H$-丛度钉死 + Lemma 4.1（扭转得正次数子丛会破坏半稳定），即 Lemma 4.2 | 卡片定义与 d1 第 2 步改写为「度由 $H$-丛固定」 |
| 10. arXiv 13 页与期刊版 17 页，按哪个做 | arXiv abs 页写 "13 pages"；INSPIRE 记 `number_of_pages: 17` | 按 arXiv v1 的 13 页做，页码标注统一用 1..13；期刊版页差写入 notes §4 | `lint --max-pages 13` 通过 |
| 11. XREF 的 arXiv 元数据抓取失败怎么办 | 工作区 `out/41_ggl41/XREF.md` 只有模板，没有元数据 | 用 web_fetch 直连 `arxiv.org/abs/1302.7053` 与 INSPIRE API（recid 1221792），人工核标题/作者/期刊卷页/参考文献数 | 两条独立记录互相印证，notes §4 外部来源第 1、2 条 |
| 12. 外部校正找不到 nLab 条目 | 试搜 nLab 「elliptic Springer theory」「elliptic character sheaf」均无独立条目 | 改用 [BG02] 原文（arXiv 源包第 866–870 行命题 `reprpince`）＋库内旧卡（satake17、ags、sy02-31）作第二、第三处独立出处 | notes §4 外部来源共 6 条，其中 3 条是论文原文级核对 |
| 13. 「小性」定义用严格不等式还是闭区间 | p8 写 `codim f(X_k) > 2k`（small），p11 写 `≥ 2k`（semi-small） | 两处都要保留：small 用严格 `>`，semi-small 用 `≥`；卡片 `small-map` 同时给两式并说明「半小 ≠ 小」 | 与旧卡 `satake17/concept/semismall`（$\dim X\times_YX=\dim X$）对照一致 |
| 14. $W_E$ 与双仿射 Weyl 群的关系要不要展开 | 摘要只说 "elliptic (double affine) Weyl group"，正文未给显式同构 | 只说「把仿射方向的 $\Lambda_H^\vee$ 换成 $\pi_1(E)\otimes\Lambda_H$」，标为类比并写进 notes §5 不懂第 1 条 | 卡片 `elliptic-weyl-group` 的 `provenance_note` 标 B/C |
