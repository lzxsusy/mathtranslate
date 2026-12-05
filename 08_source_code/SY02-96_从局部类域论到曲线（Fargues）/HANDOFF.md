# SY02-96 交接（HANDOFF）

## 状态

**已完稿**，2026-12-05。质检门禁全部通过。

## 成品

- 路径：`成品/SY02-96_从局部类域论到曲线.pdf`
- 页数：**21 页**（底本正文 15 页；中文排版后增页）
- 字节数：**485,984**
- sha256（前 16 位）：**`4cfea23ace94e521`**

## 质检数字

- xelatex 三遍：**0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用**
- `translate_kit.py gate`：通过（通读笔记齐、疑点未解=0、术语与定义已登记、8 张契约卡已审、通读早于落笔）
- `translate_kit.py check`：通过（黑名单 0、译注来源 0 缺失、引用闭合、无残留标记；8 块 26,796 字符、译注密度 1.3 条/千字、术语 114 条）
- 结构：8 块（ch01–ch08），中文 6,661 汉字，译注 10 处
- 编号：定理 2.1、4.1–4.4；命题 4.5、5.1；定理 6.1–6.2；猜想 7.1–7.3、7.5、7.7；问题 7.4；定理 7.6；式 (1)——与原文逐一对应

## 目录结构

```
08_source_code/SY02-96_从局部类域论到曲线（Fargues）/
├── source/main.pdf              # 底本（L4，不入库）
├── 源码/
│   ├── main.tex                 # tools_build_main.py 生成
│   ├── refs.tex                 # 28 条参考文献（thebibliography，编号同原文）
│   └── chunks/ch01–ch08.tex     # 8 块重建+译文
├── 工程文件/
│   ├── BRIEF.md
│   ├── tools_build_main.py
│   ├── tools_finalize.py
│   └── work/{通读笔记.md, glossary.tsv, definitions.tsv, 疑点清单.tsv, contracts/, fulltext.txt, png/, chunks.json}
├── 成品/SY02-96_从局部类域论到曲线.pdf
├── 资料卡/{00-速览.md, 01-概念.tsv, 02-命题.tsv, 03-条款索引.md, 04-术语文献勘误.md}
└── 版权与署名.md
```

## 遗留问题 / 风险

1. **术语未与总控统一**：`perfectoid`→「完全胚」、`isocrystal`→「等晶体」是沿术语库冻结值与 SY02-79 先例；若总控改判，需全局替换（正文 3 处 + 术语表 1 条 + 资料卡 04）。
2. **无原生 LaTeX 源**：全部由 PDF 重建，个别空格、断行、斜体强调依原意补足；不影响数学内容。原文笔误 15 处已入 `资料卡/04-术语文献勘误.md` §B，其中 2 处（E03、E11）在正文以译注标出，其余按正字处理、不另注。
3. **小型大写标题**：amsart 节标题用 `\scshape`，西文词（archimedean、Fourier、Langlands）在标题行呈小型大写形态，这是版式而非转大写；目录中为正常大小写。
4. **图 p3（展开映射）与 p19（德式/澳式结构映射）**为 TikZ 重绘，非原文矢量图；语义一致、比例略有不同。
5. **未执行任何 git 操作**（红线）：台账、入库、`_meta/` 更新均由总控会话处理。
