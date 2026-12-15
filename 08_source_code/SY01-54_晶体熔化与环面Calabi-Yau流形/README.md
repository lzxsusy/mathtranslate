# SY01-54《晶体熔化与环面 Calabi–Yau 流形》中文翻译工程

> 底本：Hirosi Ooguri, Masahito Yamazaki, *Crystal Melting and Toric Calabi-Yau Manifolds*（arXiv:0811.2801v2，27 页）。
> 本库按 `COMPLIANCE.md` 不收录原文 PDF；只收录中文翻译 LaTeX 源码、工程文件、资料卡与书目信息。

## 一句话

把箭图 + 膜平铺数据实现为三维晶体：原子对应 $Ae_{i_0}$ 的基、化学键对应箭头，从峰顶``熔化的位形与非交换 Donaldson–Thomas 理论的 θ-稳定模一一对应，从而计数 D6 膜上 D0/D2 的 BPS 束缚态；并阐明拓扑弦配分函数与晶体熔化配分函数之间的关系须经壁交叉。

## 目录

| 路径 | 内容 |
|---|---|
| `源码/main.tex` | 主文件（XeLaTeX + ctexart，三遍编译） |
| `源码/preamble.tex` | 版式、定理环境与数学宏 |
| `源码/chunks/` | ch01–ch06 分块译文 + `refs.tex` |
| `源码/figs/` | 9 张（fitz 从原文 PDF 抽取，300 dpi） |
| `工程文件/BRIEF.md` | 工程简报 |
| `工程文件/STYLE_GUIDE.md` | 文体与术语约定 |
| `工程文件/work/` | 术语表、译注/疑点记录、验收记录 |
| `资料卡/` | 速览、概念表、命题表、论证链 |

## 完成度

全文译出（lead 亲译，GLM-5.4 译注试验）；9 张图嵌入；66 条参考文献对齐。

## 编译（本地验证用；成品 PDF 不入库）

```bash
cd 源码
xelatex main.tex && xelatex main.tex && xelatex main.tex
```

## 权利

底本为 arXiv 预印本，著作权归原作者。本工程中文翻译源码、笔记与资料卡为学术研读用派生材料；
权利人通知即撤下。见 `版权与署名.md` 与仓库 `COMPLIANCE.md`。
