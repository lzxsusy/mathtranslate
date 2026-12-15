# SY01-51《D-膜、箭图与 ALE 瞬子》中文翻译工程

> 底本：Michael R. Douglas, Gregory W. Moore, *D-branes, Quivers, and ALE Instantons*（arXiv:hep-th/9603167，50 页）。
> 本库按 `COMPLIANCE.md` 不收录原文 PDF；只收录中文翻译 LaTeX 源码、工程文件、资料卡与书目信息。

## 一句话

箭图规范理论的奠基论文：在 ALE（渐近局部欧氏）引力瞬子上构造 D-膜，证明其低能理论由 Kleinian 奇点的 McKay 对应所确定的箭图规范理论描述，并给出 I 型/II 型箭图与 Kronheimer–Nakajima 瞬子模空间的对应。

## 目录

| 路径 | 内容 |
|---|---|
| `源码/main.tex` | 主文件（XeLaTeX + ctexart，三遍编译） |
| `源码/preamble.tex` | 版式、定理环境与数学宏 |
| `源码/chunks/` | ch01–ch10 + appA 分块译文 + `refs.tex` |
| `源码/figs/` | 11 张（fitz 从原文 PDF 抽取，300 dpi） |
| `工程文件/BRIEF.md` | 工程简报 |
| `工程文件/STYLE_GUIDE.md` | 文体与术语约定 |
| `工程文件/work/` | 术语表、译注/疑点记录、验收记录 |
| `资料卡/` | 速览、概念表、命题表、论证链 |

## 完成度

全文译出；11 张图已嵌入；引用已逐条回原文核对（初译曾有 5 处编造引用，lead 已改正，见验收报告）。

## 编译（本地验证用；成品 PDF 不入库）

```bash
cd 源码
xelatex main.tex && xelatex main.tex && xelatex main.tex
```

## 权利

底本为 arXiv 预印本，著作权归原作者。本工程中文翻译源码、笔记与资料卡为学术研读用派生材料；
权利人通知即撤下。见 `版权与署名.md` 与仓库 `COMPLIANCE.md`。
