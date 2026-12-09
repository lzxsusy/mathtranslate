# SY05-33 Hamburg 谱网络讲义第二讲（Moore 手写稿·中英对照）

Gregory W. Moore（Rutgers University）2018 年 Hamburg 系列讲义第二讲
“Defects, Gluing, and BPS States” 的手写讲稿，逐页转录为英文、译成中文，
并把原稿上的手绘图示裁切重排进正文。

- 底本：`2018-Hamburg-L2-ClassS.pdf`（39 页手写扫描件，作者自注“这一讲我最终没能讲成”）。
- 成品：`成品/SY05-33_Hamburg谱网络讲义第二讲（中英对照）.pdf`，A4，30 页。
- 编译：XeLaTeX + ctex（`fontset=fandol`），三遍，0 error / 0 Overfull / 0 Underfull /
  0 Missing character。

## 结构

```
源码/
  main.tex          封面、目录、七节正文
  preamble.tex      版式与记号（\pageno、src 灰底原文块、\Ncal、\SU 等）
  sections/         00_front、part1–part6（底本第 1–39 页）
  figures/          8 张手绘图（200 dpi 自页面图裁切）
成品/
  SY05-33_Hamburg谱网络讲义第二讲（中英对照）.pdf
工程文件/work/
  底本.pdf          39 页手写扫描件
  pages/            200 dpi 页面图（1700×2200）
  出处与提取记录.md  来源、页序、渲染与裁切参数、体例
```

## 体例

- 每页以 `[页 N]` 标记（N 为底本扫描件页码，与 PDF 页码一致），随后是灰色小号英文
  转录，再是中文译文。
- 手写稿没有公式编号，所有公式重排但不编号；行内用 `$…$`，另行用 `\[…\]`。
- 手绘图示从 200 dpi 页面图裁切，图注标原稿页码；公式不截图。
- 连笔字按上下文整理成通顺英文；辨认存疑处脚注注明，不臆造。

## 七节（据底本第 2 页大纲）

1. 一个重要的特例：线性共形箭图（An Important Special Case: Linear Conformal Quivers）
2. 穿孔的一般描述（General Description of Punctures）
3. Gaiotto 拼接（Gaiotto Gluing）
4. 其它缺陷“算符”（Other Defect “Operators”）
5. BPS 态：一般性评述（BPS States: General Remarks）
6. 类 S BPS 态的“动物园”（A Zoo of Class S BPS States）
7. 半经典描述（Semiclassical Description of 4d BPS States）

## 构建

```bash
cd 源码
xelatex main.tex && xelatex main.tex && xelatex main.tex
```

## 说明

- 讲义为作者未正式出版的手写稿，本册只作研读用，不代替原文；引用请以作者原稿为准。
- 本机 poppler 渲染 ctex+fandol 的 PDF 会丢中文（缺 Adobe-GB1 CMap），校对请用
  MuPDF（`mutool draw`）或 SumatraPDF。
