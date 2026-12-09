# SY05-32 Hamburg 谱网络讲义第三讲（Moore 手写稿·中英对照）

Gregory W. Moore（Rutgers University）2018 年 Hamburg 系列讲义第三讲的手写讲稿，
逐页转录为英文、译成中文，并把原稿上的手绘图示裁切重排进正文。

- 底本：`2018-Hamburg-L3-ClassS.pdf`（25 页手写扫描件，作者自注“这一讲我最终没能讲成”）。
- 成品：`成品/SY05-32_Hamburg谱网络讲义第三讲（中英对照）.pdf`，A4，20 页。
- 编译：XeLaTeX + ctex（`fontset=fandol`），三遍，0 error / 0 Overfull / 0 Underfull /
  0 Missing character。

## 结构

```
源码/
  main.tex          封面、目录、五节正文
  preamble.tex      版式与记号（\pageno、src 灰底原文块、\Ncal、\SU 等）
  sections/         00_front、part1–part5（底本第 1–25 页）
  figures/          9 张手绘图（200 dpi 自页面图裁切）
成品/
  SY05-32_Hamburg谱网络讲义第三讲（中英对照）.pdf
工程文件/work/
  底本.pdf          25 页手写扫描件
  pages/            200 dpi 页面图（1700×2200）
  出处与提取记录.md  来源、页序、渲染与裁切参数、体例
```

## 体例

- 每页以 `[页 N]` 标记（N 为底本扫描件页码，与 PDF 页码一致），随后是灰色小号英文
  转录，再是中文译文。
- 手写稿没有公式编号，所有公式重排但不编号；行内用 `$…$`，另行用 `\[…\]`。
- 手绘图示从 200 dpi 页面图裁切，图注标明原稿页码；公式不截图。
- 连笔字按上下文整理成通顺英文，口语插话（“You could complain…”、“Oops”等）照译；
  辨认存疑处在脚注注明，不臆造。

## 五节

1. 谱网络的定义与构造（Definition and Construction of Spectral Networks）
2. 界面与形式平行移动（Interfaces and Formal Parallel Transport）
3. 阿贝尔化、非阿贝尔化与真正的平行移动
   （Abelianization, Nonabelianization and True Parallel Transport）
4. BPS 态 ⇔ 谱网络的态射（BPS States ⇔ Morphisms of Spectral Networks）
5. 评论与应用（Comments and Applications）

## 构建

```bash
cd 源码
xelatex main.tex && xelatex main.tex && xelatex main.tex
```

## 说明

- 讲义为作者未正式出版的手写稿，本册只作研读用，不代替原文；引用请以作者原稿为准。
- 本机 poppler 渲染 ctex+fandol 的 PDF 会丢中文（缺 Adobe-GB1 CMap），校对请用
  MuPDF（`mutool draw`）或 SumatraPDF。
