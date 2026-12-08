# SY02-130 派工书（BRIEF）

## 底本

- 作者：Davide Gaiotto、Edward Witten
- 题名：*S-Duality Of Boundary Conditions In N=4 Super Yang-Mills Theory*
- 来源：arXiv:0807.3720 [hep-th]（源包含 `ws-0807.tex`、`ws-0807.bbl`、75 个 EPS 图）
- 页数：172 页；正文 p5–p169，参考文献 p169–p172
- 底本 PDF：`工程文件/work/底本.pdf`；逐页文本：`工程文件/work/pages/`；全文：`工程文件/work/fulltext.txt`

## 分块

14 块，页界见 `工程文件/work/chunks.json`（裸数组），源块 `src_chunks/chNN.src.tex`（页界含端点，实际正文到 p169）。

| 块 | 页 | 主题 |
| --- | --- | --- |
| ch01 | 5–16 | 引言；半 BPS 边界条件的 $S$ 对偶纲要 |
| ch02 | 16–27 | 酉群的膜构造 |
| ch03 | 27–38 | $U(n)$ 边界条件 $S$ 对偶的基本论证 |
| ch04 | 38–52 | 对偶的检验：复合理论与 $T(SU(n))$ |
| ch05 | 52–66 | 正交辛箭图与 Nahm 极点 |
| ch06 | 66–79 | §6 定向折叠面与轨形 |
| ch07 | 79–91 | 定理 2 与推广函数 |
| ch08 | 91–102 | 用 O5 平面构造 $U(n)$ 边界条件 |
| ch09 | 102–113 | §7 $SO(n)$、$Sp(n)$ 的膜构造 |
| ch10 | 113–125 | 定向折叠面的实条件与 O3 算例 |
| ch11 | 125–136 | 对偶表的计算 |
| ch12 | 136–149 | O3/NS5 与半膜的算例 |
| ch13 | 149–163 | §7 后半到 §8 过渡 |
| ch14 | 163–169 | §8 theta 角与 $(p,q)$ 五膜 |

## 规范

`工程文件/work/翻译规范.md`（含末尾「排版红线」）为唯一规范；`通读笔记.md` 先于落笔；`glossary.tsv` 62 条术语、`definitions.tsv` 11 条定义；`疑点清单.tsv` 7 条全部结案；14 块契约均「已审」。

## 质检

- `xelatex -interaction=nonstopmode` 连续三遍：0 error / 0 Overfull / 0 Underfull / 0 Missing character
- `translate_kit.py gate` 与 `check` 全过
- 正文汉字 80,985；成品 121 页；75 幅图、53 条参考文献
