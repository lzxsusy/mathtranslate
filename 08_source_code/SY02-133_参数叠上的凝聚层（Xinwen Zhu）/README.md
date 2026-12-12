# SY02-133《参数叠上的凝聚层》中文译注本

> 底本：Xinwen Zhu, *Coherent sheaves on the stack of Langlands parameters*, arXiv:2008.02998（2020），83 页。
> 本库按 L3（arXiv 预印本）发布成品 PDF 与源码。

## 一句话

Zhu 在这篇文章里把「算术 Langlands 参数叠上存在控制对应的凝聚层 $\frakA$」这一图像精确化：§2 构造表示空间，§3 构造局部与整体参数叠，§4 提出一串猜想并综述证据。

## 怎么编译

```bash
cd 源码
xelatex main.tex && xelatex main.tex && xelatex main.tex
```

引擎 XeLaTeX（MiKTeX），中文用 `ctexart` + `fontset=windows`。

## 目录

| 路径 | 内容 |
|---|---|
| `源码/main.tex` | 主文件，按序 \input 11 个分片 |
| `源码/preamble.tex` | 版式、定理环境（中文）、hyperref |
| `源码/macros.tex` | 从底本抽出的 287 条数学宏 |
| `源码/en/` | 底本英文分片（对照用，不参与编译） |
| `源码/sec/` | 中文译文分片 |
| `工程文件/work/` | 术语表、通读笔记、疑点清单、翻译规格 |
| `工程文件/BRIEF.md` | 项目身份与结构 |
| `投稿信息.md` | 投稿元数据 |
| `版权与署名.md` | 分层版权与署名 |

## 权利

底本为 arXiv 预印本，版权归作者；本译本是演绎作品，仅供学习研究，不替代原文；权利人通知即撤下。
