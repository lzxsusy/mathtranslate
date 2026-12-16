# SY01-43 计数不变量与 Hitchin 系统（中英对照）

Andrew Neitzke（University of Texas at Austin，后转 Yale University）与 Davide Gaiotto、
Greg Moore 合作，2010 年 12 月在 Michigan 所作报告 *Enumerative invariants and Hitchin systems*，
底本 38 张幻灯，重排为 XeLaTeX 讲义：逐页给出英文原文与中文译文，示意图从 300 dpi 渲染页裁切。

- 底本：`_neitzke/neitzke-notes/talks/hitchin-michigan.pdf`，38 张幻灯，
  362.835 × 272.126 pt（4:3 beamer）；取自作者公开幻灯镜像 neitzke.github.io，底本不入库。
- 成品：`成品/SY01-43_计数不变量与 Hitchin 系统（中英对照）.pdf`，A4（595.28 × 841.89 pt），25 页。
- 编译：XeLaTeX + ctex（`fontset=windows`），三遍；0 error / 0 Overfull / 0 Underfull /
  0 Missing character / 0 undefined。

## 体例

- 每张幻灯以 `[幻灯 N]` 起头，N 为底本 PDF 的页序；底本每页即一张幻灯。
- `[幻灯 N]` 之后先排灰底小号英文原文，再排中文译文；原文按幻灯行序整理。
- 公式一律用 LaTeX 重排，不嵌公式截图；幻灯 23 的积分方程、幻灯 33 的双重乘积照原式排出。
- 作者手绘示意图从底本 300 dpi 渲染页裁切（`kit/crop.py`），不重绘、不加图注。
- 作者批注与口语插入语照原意保留，不改写、不删削。
- 六张提纲页（幻灯 3、13、17、21、26、35）只有高亮项不同：幻灯 3 全文照录，
  其余五张压缩为一行，并注明「本节高亮第 n 项」。
- 底本未说明的记号加「译者按」：幻灯 32 的 Ω′、幻灯 33 的乘积下标方向（见疑点清单 D09、D10）。

## 结构与数量

| 项 | 数 |
|---|---:|
| 覆盖幻灯 | 38 / 38 |
| 节 / 小节 | 4 / 38 |
| 行间公式（`\[ \]`） | 42（原文与译文各一次，不同公式 21 条） |
| `src` 英文段 | 38 |
| 裁图 | 20 |

四节的划分：第 1 节幻灯 1–8（从 Calabi–Yau 流形到 SYZ 图像）、第 2 节 9–17（K3 的 SYZ
图像与平坦联络的模空间）、第 3 节 18–28（二次微分的不变量与超凯勒度量的构造）、
第 4 节 29–38（穿墙公式、证明略述与总结）。

## 目录结构

```
源码/
  main.tex            封面、目录、正文入口
  preamble.tex        版式与记号：`\slideno`、灰底 `src` 原文块等
  sections/
    00_front.tex      封面与译者说明
    ch01.tex          38 张幻灯逐页对照，分 4 节
  figures/            20 张裁图（300 dpi，去白边）
  main.pdf            编译产物，25 页
成品/
  SY01-43_计数不变量与 Hitchin 系统（中英对照）.pdf
  预览/               本卷未生成预览图
工程文件/work/
  reports/ch01.md     施工报告：幻灯↔页对照、裁图清单、疑点、术语、自检
  02_疑点清单.md      14 条疑点与一页速览
```

## 构建

```bash
cd "/d/C-Offload/Users/admin/Downloads/_audit/mathtranslate/08_source_code/SY01-43_计数不变量与 Hitchin 系统/源码"
bash /d/C-Offload/Users/admin/Downloads/_neitzke/kit/build.sh main.tex
```

脚本连跑三遍 XeLaTeX，中文依赖 ctex 的 `fontset=windows`；随后核对 `main.log` 中的
error、Overfull、Underfull、Missing character、undefined，并打印页数与纸张尺寸。
当前 `main.pdf` 为 25 页 A4，上述计数均为 0。

## 已知问题

本卷共 14 条疑点，逐条核对表见 [`工程文件/work/02_疑点清单.md`](工程文件/work/02_疑点清单.md)。
最该先注意的三条：

- **D02 幻灯 30 的 iZ**：两幅小图右上角标有 `iZ`，底本无任何说明；正文只照录，不作解释。
- **D09 带撇的 Ω′**：幻灯 32 使用底本未定义的 Ω′；正文按「墙另一侧的不变量」处理并加「译者按」。
- **D10 乘积下标方向**：幻灯 33 第二个乘积写作 `∏_{n=∞}^{0}`；正文按 Z_γ 相位次序解释并加「译者按」。

施工报告 `reports/ch01.md` 与成品一致（25 页 A4），页数、页码均以 `main.pdf` 实测为准。
