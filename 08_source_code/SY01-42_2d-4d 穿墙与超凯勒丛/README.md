# SY01-42 2d-4d 穿墙与超凯勒丛（中英对照）

Andrew Neitzke（University of Texas at Austin，后转 Yale University）2010 年 12 月在
DESY Hamburg 所作报告 *2d-4d wall-crossing and hyperholomorphic bundles*，底本 34 张幻灯，
重排为 XeLaTeX 讲义：逐页给出英文原文与中文译文，示意图从 300 dpi 渲染页裁切。

- 底本：`_neitzke/neitzke-notes/talks/2d4d-hamburg.pdf`，34 张幻灯，
  362.835 × 272.126 pt（4:3 beamer）；取自作者公开幻灯镜像 neitzke.github.io，底本不入库。
- 成品：`成品/SY01-42_2d-4d 穿墙与超凯勒丛（中英对照）.pdf`，A4（595.28 × 841.89 pt），24 页。
- 编译：XeLaTeX + ctex（`fontset=windows`），三遍；0 error / 0 Overfull / 0 Underfull /
  0 Missing character / 0 undefined。

底本原题为 *2d-4d wall-crossing and hyperholomorphic bundles*（超全纯丛）；卷名沿用
系列目录名「2d-4d 穿墙与超凯勒丛」，正文按原题处理。

## 体例

- 每张幻灯以 `[幻灯 N]` 起头，N 为底本 PDF 的页序；底本每页即一张幻灯。
- `[幻灯 N]` 之后先排灰底小号英文原文，再排中文译文；原文按幻灯行序整理。
- 公式一律用 LaTeX 重排，不嵌公式截图；幻灯 12 的三阶矩阵连乘与 μ′ 关系式照原式排出。
- 示意图从底本 300 dpi 渲染页裁切（`kit/crop.py`），去白边、不重绘、不加图注。
- 幻灯 12 右侧两幅小相图属示意，未单独裁切，正文以一句中文说明交代（见疑点清单 D05）。
- 作者的口语插入语、合作者署名与批注照原意保留，不改写、不删削；幻灯 1 的
  “work in progress” 译作「工作进行中」。

## 结构与数量

| 项 | 数 |
|---|---:|
| 覆盖幻灯 | 34 / 34 |
| 节 / 小节 | 3 / 34 |
| 行间公式（`\[ \]`） | 38 |
| `src` 英文段 | 34 |
| 裁图 | 15 |

三节的划分：第 1 节幻灯 1–12（穿墙现象与二维理论）、第 2 节 13–22（tt\* 几何与四维穿墙）、
第 3 节 23–34（超凯勒几何、2d-4d 与超全纯丛）。

## 目录结构

```
源码/
  main.tex            封面、目录、正文入口
  preamble.tex        版式与记号：`\slideno`、灰底 `src` 原文块等
  sections/
    00_front.tex      封面与译者说明
    ch01.tex          34 张幻灯逐页对照，分 3 节
  figures/            15 张裁图（300 dpi，去白边）
  main.pdf            编译产物，24 页
成品/
  SY01-42_2d-4d 穿墙与超凯勒丛（中英对照）.pdf
  预览/               本卷未生成预览图
工程文件/work/
  reports/ch01.md     施工报告：幻灯↔页对照、裁图清单、疑点、新增术语、自检
  02_疑点清单.md      6 条疑点与一页速览
```

## 构建

```bash
cd "/d/C-Offload/Users/admin/Downloads/_audit/mathtranslate/08_source_code/SY01-42_2d-4d 穿墙与超凯勒丛/源码"
bash /d/C-Offload/Users/admin/Downloads/_neitzke/kit/build.sh main.tex
```

脚本连跑三遍 XeLaTeX，中文依赖 ctex 的 `fontset=windows`；随后核对 `main.log` 中的
error、Overfull、Underfull、Missing character、undefined，并打印页数与纸张尺寸。
当前 `main.pdf` 为 24 页 A4，上述计数均为 0。

## 已知问题

本卷共 6 条疑点，逐条核对表见 [`工程文件/work/02_疑点清单.md`](工程文件/work/02_疑点清单.md)。
最该先注意的三条：

- **D01 积分方程下标**：幻灯 25 的 `log(1 - X_γ(ζ'))` 下标印作 γ，按求和指标与通例应为 γ′；
  照原样排印并加「译者按」。
- **D02 乘积上下限**：幻灯 20 第二个乘积写作 `∏_{n=∞}^{0}`，与前一乘积 `∏_{n=0}^{∞}` 方向相反；
  照原样排印并加「译者按」。
- **D05 未裁小图**：幻灯 12 右侧两幅相位小相图未单独裁切，如需逐图对照可后补。

施工报告 `reports/ch01.md` 与成品一致（24 页 A4），页数、页码均以 `main.pdf` 实测为准。
