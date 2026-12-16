# SY01-41 2d-4d 穿墙公式（中英对照）

Andrew Neitzke（University of Texas at Austin，后转 Yale University）2011 年 7 月在
Cetraro 所作报告 *A wall-crossing formula for 2d-4d DT invariants*，底本 37 张幻灯，
重排为 XeLaTeX 讲义：逐页给出英文原文与中文译文，示意图从 300 dpi 渲染页裁切。

- 底本：`_neitzke/neitzke-notes/talks/2d4d-cetraro.pdf`，37 张幻灯，
  362.835 × 272.126 pt（4:3 beamer）；取自作者公开幻灯镜像 neitzke.github.io，底本不入库。
- 成品：`成品/SY01-41_2d-4d 穿墙公式（中英对照）.pdf`，A4（595.28 × 841.89 pt），26 页。
- 编译：XeLaTeX + ctex（`fontset=windows`），三遍；0 error / 0 Overfull / 0 Underfull /
  0 Missing character / 0 undefined。

## 体例

- 每张幻灯以 `[幻灯 N]` 起头，N 为底本 PDF 的页序；因重排，成品页码与幻灯号不同。
- `[幻灯 N]` 之后先排灰底小号英文原文，再排中文译文；原文按幻灯行序整理。
- 公式一律用 LaTeX 重排，不嵌公式截图；行内公式、`cases` 分支、乘积上下限均照底本。
- 示意图从底本 300 dpi 渲染页裁切（`kit/crop.py`），去白边、不重绘、不加图注。
- 作者手写批注照录：幻灯 10 的两段手写 Ω 值转录为 `src` 段，幻灯 22 图内手写结论另加中文说明。
- 标记点在幻灯 5 记作 ℓ，幻灯 18 起改用 n；幻灯 28 的 n 又指覆盖重数。底本符号复用，
  译文不统一，详见疑点清单 D05。

## 结构与数量

| 项 | 数 |
|---|---:|
| 覆盖幻灯 | 37 / 37 |
| 节 / 小节 | 4 / 37 |
| 行间公式（`\[ \]`） | 44 |
| `src` 英文段 | 39（幻灯 10 拆三段） |
| 裁图 | 20 |

四节的划分：第 1 节幻灯 1–10（引言）、第 2 节 11–22（从 Kontsevich–Soibelman 公式到
2d-4d 不变量）、第 3 节 23–30（2d-4d 穿墙公式与网络）、第 4 节 31–37（几何应用与一般情形）。

## 目录结构

```
源码/
  main.tex            封面、目录、正文入口
  preamble.tex        版式与记号：`\slideno`、灰底 `src` 原文块等
  sections/
    00_front.tex      封面与译者说明
    ch01.tex          37 张幻灯逐页对照，分 4 节
  figures/            20 张裁图（300 dpi，去白边）
  main.pdf            编译产物，26 页
成品/
  SY01-41_2d-4d 穿墙公式（中英对照）.pdf
  预览/               本卷未生成预览图
工程文件/work/
  reports/ch01.md     施工报告：幻灯↔页对照、裁图清单、疑点、新增术语、自检
  02_疑点清单.md      12 条疑点与一页速览
```

## 构建

```bash
cd "/d/C-Offload/Users/admin/Downloads/_audit/mathtranslate/08_source_code/SY01-41_2d-4d 穿墙公式/源码"
bash /d/C-Offload/Users/admin/Downloads/_neitzke/kit/build.sh main.tex
```

脚本连跑三遍 XeLaTeX，中文依赖 ctex 的 `fontset=windows`；随后核对 `main.log` 中的
error、Overfull、Underfull、Missing character、undefined，并打印页数与纸张尺寸。
当前 `main.pdf` 为 26 页 A4，上述计数均为 0。

## 已知问题

本卷共 12 条疑点，逐条核对表见 [`工程文件/work/02_疑点清单.md`](工程文件/work/02_疑点清单.md)。
最该先注意的三条：

- **D01 留数幂次**：幻灯 5 作 `m_i^2`，幻灯 6 作 `m_i`；两处照录，按二阶极点留数判幻灯 6 为笔误。
- **D02 μ(γ) 应为 μ(γ_ij)**：幻灯 22 正文写 `μ(γ)`，同页图内手写为 `μ(γ_ij)`；照录并保留译文原样。
- **D06 规范群**：幻灯 32 写 `SU(n)`，幻灯 33 写 `SU(k)`；底本如此，未统一。

施工报告 `reports/ch01.md` 记成品 25 页，与实测不符；本 README 与疑点清单的页数、页码
均以 `main.pdf` 的 26 页为准。
