# SY05-31 谱网络及其应用（Moore 演讲·中英对照）

Gregory W. Moore（Rutgers University）2012 年 3 月在 Caltech 会议
“N=4 Super Yang-Mills Theory, 35 Years After” 上的报告幻灯，重排为 XeLaTeX 讲义，
逐页给出英文原文与中文译文对照，并把幻灯中的示意图裁切重排进正文。

- 底本：`2012-Caltech-SpectralNetworksAndTheirApplications.pptx`（61 页幻灯），
  由 `工程文件/work/底本.pdf`（61 页）固定版式。
- 成品：`成品/SY05-31_谱网络及其应用（中英对照）.pdf`，A4，30 页。
- 编译：XeLaTeX + ctex（`fontset=fandol`），三遍，无 error / Overfull / Underfull /
  Missing character。

## 结构

```
源码/
  main.tex          封面、目录、七节正文
  preamble.tex      版式与记号（\slideno、src 灰底原文块、\Ncal、\SU 等）
  sections/         00_front … 07_conclusion，共 7 节
  figures/          20 张图（300 dpi 自幻灯渲染裁切，或原 PPT 内嵌位图）
成品/
  SY05-31_谱网络及其应用（中英对照）.pdf
  预览/p1.png、p07.png
工程文件/work/
  底本.pdf          61 页幻灯（PDF 固定版式）
  出处与提取记录.md  PPTX 来源、解码、渲染与裁切参数
```

## 体例

- 每段幻灯以 `[幻灯 N]` 小标记开头；随后是灰色小号英文原文（按幻灯行序整理，
  公式用 LaTeX 重排），紧接着是中文译文。
- 幻灯页脚编号与 PDF 页码不一致：`[幻灯 N]` 用原 PPT 的页脚编号，PDF 页码见页眉。
- 公式全部重排，不用截图的公式；示意图（弦网、谱网络、柱面、环面、谱线图等）
  从幻灯 300 dpi 渲染中裁切。
- 幻灯 49 的动画链接保留为原文 URL；幻灯 54 的整页大字保留其强调式排版；
  幻灯 51、57 以整幅图件呈现，不强行补写原文。

## 构建

```bash
cd 源码
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
xelatex -interaction=nonstopmode main.tex
```

## 说明与局限

- 这是**研读用对照讲义**，不是出版级译本：口语插入语、玩笑页（如幻灯 5 的
  “OOPS….”、幻灯 61 的插图）按原意保留或略作说明，个别幻灯只译其要点。
- 图件来源与裁切框见 `工程文件/work/出处与提取记录.md`，可复现。
- 本工程尚未写入 `RELEASE_REGISTER.csv`，也未生成 `03_translations_meta` 投稿信息，
  属未入册草稿；若转正式入库，需按仓库合规流程补登记、资料卡与验收。
