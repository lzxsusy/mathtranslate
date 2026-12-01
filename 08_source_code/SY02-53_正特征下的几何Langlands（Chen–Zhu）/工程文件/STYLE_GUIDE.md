# 体例（SY02-53，正特征下的几何 Langlands）

底本：Chen–Zhu, arXiv:1403.3981v3。原文 amsart，57 页，5 节 + 附录 A/B/C。

## 一、句子

- 一句 30–70 汉字。长句拆开，但**不许漏信息**。
- 全角标点（，。；：？！）；括号用全角（），公式内的括号保持半角。
- 汉字与英文/数字之间加半角空格：「Hitchin 纤维化」「2 次」「$G$-丛」。
- 禁「被…所…」「进行…的」「对于…而言」「作为…的」这类翻译腔。
- 不写「我们」以外的第一人称；原文 "we" 照译「我们」，"one" 译「人们」或改无主句。

## 二、术语（先查 `工程文件/术语表.tsv`，没有的按此表；仍没有的自行统一并在疑点表记一行）

| 原文 | 译文 |
|---|---|
| geometric Langlands | 几何 Langlands（对应） |
| prime characteristic | 正特征 |
| Hitchin fibration / Hitchin map | Hitchin 纤维化 / Hitchin 映射 |
| Hitchin base | Hitchin 底 |
| cameral curve | cameral 曲线 |
| Kostant section | Kostant 截面 |
| regular / regular semisimple | 正则 / 正则半单 |
| universal centralizer | 通用中心化子 |
| Picard stack | Picard 叠 |
| Beilinson 1-motive | Beilinson 1-动机 |
| multiplicative 1-form | 乘性 1-形式 |
| Azumaya algebra | Azumaya 代数 |
| gerbe | gerbe（不译「层束」） |
| twisted sheaf / twist | 扭层 / 扭转 |
| D-module | D-模 |
| crystalline differential operators | 晶体微分算子 |
| stack | 叠（algebraic stack 代数叠） |
| coarse moduli | 粗模空间 |
| abelianization | 阿贝尔化 |
| Langlands transform | Langlands 变换 |
| Fourier–Mukai transform | Fourier–Mukai 变换 |
| local system | 局部系统 |
| opers | opers（不译） |
| semisimple / reductive / unipotent | 半单 / 约化 / 幂幺 |
| Weyl group | Weyl 群 |
| root / coroot / weight | 根 / 余根 / 权 |
| Lie algebra | 李代数 |
| torsor | torsor（主齐性空间；首次可注「torsor（主齐性空间）」） |
| smooth projective curve | 光滑射影曲线 |
| genus | 亏格 |
| Jacobian / Picard variety | Jacobi 簇 / Picard 簇 |
| isogeny | 同源 |
| nilpotent cone | 幂零锥 |

## 三、记号

- 原文自定义宏一律照用（`\Bun`、`\Loc`、`\Higgs`、`\sP`、`\mD`、`\on{}`、`\breve`、`\check` 等），不展开、不改写。
- 花体/粗体/无衬线体的分工照原文（原文怎么排就怎么排，宏已保留该信息）。
- 对偶群 `\breve G` 读作「对偶群 $\breve G$」。

## 四、定理与证明

- 环境名不译；证明用 `\begin{proof}…\end{proof}`。
- 定理标题（可选参数）译成中文，方括号保留：`\begin{thm}[主定理]`。
- 原文 `\begin{coro}` 是不编号的推论，保留环境名。

## 五、译注（≤4 条/块）

只写三类，且必须有据：
1. 易错预警（如「此处 $\kappa$ 是平方根，不是 1/2 次幂」）；
2. 含糊点拨（如「原文 here 指 §2.3」）；
3. 背景直觉（一句话，不展开）。

格式：
```latex
\begin{annote}
这里是译注正文。
{\raggedleft 【来源：原书 p.23（A）】}
\end{annote}
```
