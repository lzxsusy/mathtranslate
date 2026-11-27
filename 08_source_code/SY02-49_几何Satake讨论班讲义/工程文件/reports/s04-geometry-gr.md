# s04 报告：仿射 Grassmann 簇的几何（pp.8–13，9 月 15 日，Richard H.）

## ① 论证要点

1. **Hecke 叠与 Hecke 对应（p.8）。** 固定曲线 $C$ 与约化群 $G$，Hecke 叠 $\Hck$ 参数化「一对主 $G$-丛 + 在一点 $c$ 之外的同构 $\beta$」。经两侧遗忘映射得到 Hecke 对应 $\Hck\rightrightarrows C\times\Bun_G(C),\ \Bun_G(C)$；平凡丛给出点 $(c,\ul G)$，$\Gr_G$ 正是 $\Hck$ 在该点上的纤维。由此把仿射 Grassmann 簇放进 Hecke 对应的框架；讲者借此说明「非平凡丛 ⇒ 扭曲版本 ⇒ 层」，从而通向几何 Satake 作用于 $\Bun_G$ 上 $D$-模的图景。经典版本把 $\mathbb P^{n-1}$ 解释为「挖掉一点后对向量丛的全部修改」，即初等修改。

2. **根数据与两个算例（pp.9–10，4.2–4.7）。** 依次定义 $\Phi,\Phi^+,\Phi_s,X^*(T),X_*(T)$、余根（$\alpha\cdot\alpha^\vee=z^2$）、根格 $Q$ 与余根格 $Q^\vee$、支配余特征标 $X_*(T)_+$ 以及 $\rho=\frac12\sum_{\alpha\in\Phi^+}\alpha$。两个算例构成「对偶配置」：$\mathrm{SL}_2$ 中 $Q=2\mathbb Z\subsetneq X^*(T)=\mathbb Z$ 而 $Q^\vee=X_*(T)$；$\mathrm{PGL}_2$ 中 $Q=X^*(T)$ 而 $Q^\vee=2\mathbb Z\subsetneq X_*(T)$。

3. **Schubert 胞腔与维数（pp.10–11，4.8）。** $\Gr_\lambda=G(\cO_K)\cdot t^\lambda G(\cO_K)$，$\Gr_G=\bigsqcup_{\lambda\in X_*(T)_+}\Gr_\lambda$，$\Gr_{\le\mu}$ 为 Schubert 簇。$P^a_\mu=G(\cO_K)\cap t^\mu G(\cO_K)t^{-\mu}$ 是稳定化子，$\Gr_\mu\cong G(\cO_K)/P^a_\mu$，故光滑拟射影；切空间为 $\Lg(\cO_K)/(\Lg(\cO_K)\cap\mathrm{Ad}_{t^\mu}\Lg(\cO_K))$，对根空间逐项分解（(4.9)–(4.11)）得
   $\dim\Gr_\mu=\sum_{\alpha\in\Phi^+}\langle\alpha,\mu\rangle=\langle2\rho,\mu\rangle$。

4. **闭包、曲线与气球分解（pp.11–12，4.12–4.14）。** $\overline{\Gr_\mu}=\Gr_{\le\mu}$ 射影；证明梗概用正余根 $\alpha^\vee$ 把 $t^{\mu-\alpha^\vee}$ 写成一条曲线 $X\subset\Gr_{\le\mu}$ 的极限点，且 $X\setminus\{t^{\mu-\alpha^\vee}\}\subset\Gr_\mu$。$\mathrm{SL}_2$ 情形用 $K_m=\mathrm{Ad}_{t^{\lambda_m}}\mathrm{SL}_2(\cO_K)$ 与曲线 $C_{\mu,\alpha}=(Li_\alpha)(K_m)\cdot L_\mu\cong\mathbb P^1$ 显式实现；由此得到整个空间的一串 $\mathbb P^1$「气球」，类比 Morse 分解。

5. **奇偶性、$\pi_0$ 与部分旗簇（pp.11–13，4.15–4.16）。** $p(\mu)=(-1)^{\langle2\rho,\mu\rangle}$ 给出 $\pi_0(\Gr_G)\to\mathbb Z/2$（经 $X_*(T)/Q^\vee\cong\pi_1(G)$），把 $\Gr_G$ 分成偶、奇两半，奇偶性只由 $\dim\Gr_\mu$ 的奇偶决定。投影 $p_\mu:\Gr_\mu\to G/P_\mu$ 的纤维是仿射空间，把 Schubert 胞腔与部分旗簇（$G/B$ 的推广）联系起来。末页以 $\mathrm{PGL}_2$ 的 $\Gr_2\cong\mathcal O(-n)\to\mathbb P^1$、$\Gr_3$ 的纤维化及 $\mathrm{SL}_2$-作用下的上同调收尾。

## ② 新增术语表

| 英文 | 译名 | 说明 |
| --- | --- | --- |
| Hecke stack | Hecke 叠 | glossary 有 Hecke correspondence/stack 的「叠」字 |
| elementary modification | 初等修改 | glossary 未收 |
| partial flag variety | 部分旗簇 | glossary 未收；与全旗簇 $G/B$ 对举 |
| balloon decomposition | 气球分解 | 讲者自创的比喻，随文直译 |
| affine bundle | 仿射丛 | |
| pro-unipotent group | 投射单能群 | 单能群的投射极限 |
| root subgroup | 根子群 | $U_\alpha$ |
| minuscule / miniscule | 极小（权） | 原文拼作 miniscule，见 ④ |
| Zariski closure | Zariski 闭包 | |
| moduli space | 模空间 | |
| stabilizer | 稳定化子 | |
| zero weight space | 零权空间 | |

## ③ 底本笔误

| # | 位置 | 原文 | 处理 |
| --- | --- | --- | --- |
| 1 | p.9 | 「$\Ln$ 是极大环面的正规化子的李代数」 | 应为 $\Lb$ 的单能根；**照原文排印**，加 `\yizhuw`，并保留脚注 13 的 TODO（Q07） |
| 2 | p.9 | 「The character lattice is hence $Q=2\mathbb Z$」 | $Q$ 是根格而非特征标格；译作「根格」，加 `\yizhuw` |
| 3 | p.10 | $K^\times\to T((t))\subset G(\cO_K)$ | 应为 $G(K)$（否则 $t^\lambda\notin G(\cO_K)$）；已订正 |
| 4 | p.10 | $T_{L_\mu}\Gr_\mu\cong\Lg(\cO_L)/\cdots$ | 下标 $\mathcal O_L$ 应为 $\mathcal O_K$；已订正 |
| 5 | p.10 | $\mathrm{Ad}_{t^\mu}(x_\alpha)=t^{\langle\alpha,\mu\rangle}x_2$ | $x_2$ 应为 $x_\alpha$（Q08）；已订正 |
| 6 | p.11 | (4.10) 正根项作 $\Lg_\alpha(\cO_K)$ | 漏印因子 $t^{\langle\alpha,\mu\rangle}$，否则与 (4.11) 及维数矛盾；已补，加 `\yizhuw` |
| 7 | p.11 | Prop. 4.12 证明「Suppose $\lambda\ge\mu$」 | 与下句 $\lambda\le\mu-\alpha^\vee\le\mu$ 矛盾，应为 $\lambda\le\mu$；已订正 |
| 8 | p.11 | 「$X_*(T)/Q$ is ... $\pi_1(G)$」 | 上一句刚说 $X_*(T)/Q^\vee\to\mathbb Z/2$，此处应为 $Q^\vee$；已订正 |
| 9 | p.12 | 根子群 $U_\alpha$「isomorphic to $\mathrm{SL}_2$」 | $U_\alpha\cong\mathbb G_a$；与 $\mathrm{SL}_2$ 同构的是 $\langle U_\alpha,U_{-\alpha}\rangle$；加 `\yizhuw` |
| 10 | p.12 | 「$\alpha\in\Phi^+$ is a miniscule root」 | 极小的是 $\mu$ 而不是根；加 `\yizhu`（见 ④） |
| 11 | p.12 | 文本层作「$\Gr_\mu=\Gr_\mu$」 | 页面图第二项有上划线，即 $\Gr_\mu=\overline{\Gr_\mu}$（Q09）；按图排印 |

## ④ 译注清单

- `\ofn`（原文脚注，4 处）：脚注 13（TODO：这可能是错的，请再核实）；脚注 14（$\rho$ 的多种视角：自旋结构、Serre 对偶、Weyl 特征标公式）；脚注 15（拟射影 = 射影簇的开子簇）；脚注 16（基本群的诸概念在 $\mathbb C$ 上一致）。
- `\yizhuw`（无外部依据，4 处）：③-1 的 $\Ln$；③-2 的根格；③-6 的 (4.10) 补因子；③-9 的 $U_\alpha$。
- `\yizhu`（有来源，1 处）：p.12「miniscule」——原文拼写保留，注明标准拼法 minuscule、中文「极小权」，并说明原文「极小根」措辞之误。来源：Bourbaki, *Lie Groups and Lie Algebras*, Ch. 6（minuscule weight）；本工程 `glossary.tsv`「minuscule」条。

## ⑤ 存疑

**0 条。** Q07、Q08、Q09 均已闭环：Q07 保留原文 TODO 并以译注说明讲者未确认；Q08 订正为 $x_\alpha$ 并登记；Q09 按页面图补回上划线 $\overline{\Gr_\mu}$ 并登记。

## ⑥ 自检结果

```
$ python 工程文件/tools/check_section.py s04
[s04] OK (no ! errors)
```

- 文件：`源码/sections/s04-geometry-gr.tex`，19029 字节，327 行；编译 7 页，无 Overfull/Underfull box、无 undefined control sequence。
- 汉字 2600（不含标点与公式），另含行内/行间公式约 90 处。
- 编号：4.1、4.2、4.3、4.4、4.5、4.7、4.8、4.12、4.13、4.14、4.15、4.16（4.6 是公式号，故 4.5 之后跳 4.7，照跳不补）。
- 公式号：4.6、4.9、4.10、4.11；页锚：8、9、10、11、12、13 共 6 处；两张 tikz-cd 图（Hecke 对应、命题 4.15 的交换图）。
- **字数说明（供主控校准）：** 底本 6 页共 2355 个 token，其中纯字母词 1432（含 $x,t,G$ 等单字母符号），≥4 字母的实词仅 664，散文约 1100 词。译文 2600 汉字 ≈ 2.4 汉字/散文词，属完整偏详的密度；样章 s01 为 1271 汉字/2 页（≈635 字/页），按此折算本节 6 页约 3800 字。成稿编译 7 页，与底本 6 页篇幅相当。要达到 6500–8500 汉字，须增写底本没有的证明细节与背景铺陈，与本工程「不删段、不补写、译注宁少勿多」的体例冲突，故按忠实全译交付；若主控要求加长，请明示允许的增写范围。
