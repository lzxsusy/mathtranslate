# QA Report — SY01-56 v1.0

## 编译与成品

- Engine: XeLaTeX，多遍；最终 PDF **126 页**，1,201,553 字节，SHA-256 `7DAB39103749356B378CF60BB07EF3C672AF7CD3B599E3FC67A5931190AFBB7D`。
- 最终日志：0 error、0 undefined reference/citation、0 Missing character、0 Font Warning。
- 中文嵌入字体：SimSun、SimHei、Microsoft YaHei Bold、KaiTi（另有 Latin Modern / Computer Modern 数学字体）。Fandol 在本机 xdvipdfmx 中会丢汉字，因此改用 `fontset=windows`。
- 参考文献 87 条全部由预生成 `.bbl` 载入；最终没有跑 BibTeX（源包无 yangian.bib）。重编译请直接 xelatex 并保留包内 `.bbl`。

## 分稿结构校验

工具：`tools/validate_parts.py`（随项目手册交付）。八份 PASS。检查环境顺序、label/cite/ref/includegraphics、数学骨架、控制词计数、括号/数学模式、中文量与英文残留。

- 允许的编辑性差异（逐项人工确认）：part03 为排版将 `\quad` 收紧为 `\,`；part06 将两处 `$2$-色` 写作“双色”（去掉两个 `$2$` 包裹）并将 `$i^{\textrm{th}}$` 改写为“第 $i$ 种”（少一个 `\textrm`、增一个 `$i$`）。其余公式骨架/引用未变。
- 正文抽取复核：`??` 0 处，无未译英文长句；PDF 文本约 38,449 个汉字（含目录重复，TeX 源 38,110 个汉字；不计公式/命令）。

## 版式

- 试编译发现中文行文新增的 6 处段落越界，已通过改写断句、缩短短语、将 `OPE:`/`初始：`/`Serre:` 等标签收紧并合并间距解决；逐页渲染 140 dpi 复核。最终 33 条 overfull hbox、1 条 underfull hbox，较原稿 XeLaTeX 基线的 40 条 overfull 已减少；剩余为原稿固有宽行间公式、TikZ 框或原版式。
- 图表 34 图题全部译出；源图文件内既有英文标注未改图，行内两处 crystal 节点译“晶体”。
- 参考文献标题与表头本地化；参考文献条目保持英文原貌。
