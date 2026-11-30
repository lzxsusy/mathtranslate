# CHANGELOG —— SY02-65

## 2026-11-30

- **20:00 建工程**：`original/`、`drafts/`、`src/chunks/`、`cards/`、`reports/`、`tools/`；`tools/translate_pages.py` 接本机 Ollama `qwen25-7b:latest`，逐页初译存 `drafts/pageNN.txt`（temperature 0.2、num_predict 3000、num_ctx 8192）。
- **20:05 完成 ch01–ch05**：§1 三模空间与 Hodge 模空间；§2.1–2.2 四元数扭子空间与 Hitchin 扭子空间；§2.3–2.4 Deligne 粘合、定理 2.2、Goldman–Millson；§2.5 拟射影与定理 2.3/2.4；§3 HYMH 方程、定理 3.1/3.2。
- **20:12 完成 ch06–ch08，首次编译**：19 页；修掉 `\AA`/`\top`/`\vert` 宏冲突（改 `\Aff`/`\tp`/`\vrt`），修掉一次 sed 误改的 `^{top}`。
- **20:13 消除 hyperref 警告**：`ch03.tex:1`、`ch07.tex:31` 的含数学 subsection 标题改用 `\texorpdfstring`；三遍 xelatex 后 0 error、0 Overfull/Underfull、0 Missing character。
- **20:14 译者说明收页**：原「术语约定」「译注标记」两段溢出到第 3 页，压缩术语清单后收在第 2 页；页数 19→18。
- **20:19 补 §4.1 末段与猜想 4.1**：原文 p.12–13 的谱覆盖/Hitchin 纤维、Kapustin–Witten 电磁对偶、BNR 数据、SYZ 对偶纤维化、Donagi–Pantev 构造与猜想 4.1 原漏译；补入 `ch06.tex`，删临时 `ch06b.tex`；页数回到 19。
- **20:20 调整 SYZ 交换图**：`ch06.tex` 的 `tikzcd` 由 `column sep=3.2em,row sep=1.0em` 改为 `column sep=1.2em,row sep=5em`，箭头不再被标签遮挡。
- **20:22 逐句校对 ch02/ch03/ch04/ch05/ch07**：修 `ch03.tex` 把 `\tp` 错放在 `\cong` 上的问题；`ch02.tex` 删去无出处的「三个自然对合的复合」，重写 $\sigma$ 实结构译注，删去「初译稿误作正常丛」的内部说法。
- **20:26 术语统一**：`totally imaginary` 由「全虚」改为「纯虚（totally imaginary）」，`ch05.tex` 五处。
- **20:27 定稿编译**：19 页、0 error、0 Overfull/Underfull、0 Missing character、无 hyperref 警告。
- **20:30 工程文件**：`BRIEF.md`、`STYLE_GUIDE.md`、`work/glossary.tsv`、`work/reader-notes.md`、`work/疑点清单.tsv`、`work/fulltext.txt`、`work/pages/p01–p15.txt` 落盘。
- **20:40 资料卡**：25 张，`cards/` 五件套 + `kb JSONL`。
- **20:50 发布**：复制进 `08_source_code/SY02-65_扭子族与几何Langlands谱簇/`（工程文件、源码、资料卡、成品、初译稿），登记 `RELEASE_REGISTER.csv` 与 `site/catalog.json`；提交 `27926ef0`，推送 AtomGit 与 Gitee。
- **20:44 小模型方法论与机器验收**：写 `04_playbook/35_本地小模型辅助翻译方法论_v1.md`（模型只做对照层、成本停用规则、源文/译文质量分级）、`templates/小模型逐段翻译_prompt模板.md`、`tools/smallmodel_qa.py`；对 15 页初译跑验收（10 绿 / 3 黄 / 2 红；p01 术语黑名单 6 处，p09 输出 27 字即截断），报告存 `工程文件/work/qa_2026-11-30.md`、`工程文件/work/qa_2026-11-30.json`。
