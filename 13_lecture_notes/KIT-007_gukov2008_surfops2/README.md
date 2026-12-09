# KIT-007 · Gukov 2008 · Surface Operators and Ramification, II

KITP miniprogram *Gauge Theory and Langlands Duality*（2008）中 Sergei Gukov 三讲的第二讲，
**P0 中文重述笔记**。

| 项 | 值 |
|---|---|
| 讲者 | Sergei Gukov（Caltech） |
| 日期 | 2008-07-24 |
| 时长 | 01:17:59 |
| 形态 | 黑板/手写讲稿 |
| 讲义 | 6 页，纯扫描手写，无文字层 |
| 等级 | P0（中文重述 + 公式重排 + 页/时间锚点） |

## 讲什么

1. **$2+2=4$**：4 维流形 $M$ 里的 2 维支撑 $D$、法丛 $D'$；曲面算子的场强取分布形式
   $F_A=2\pi\alpha\,\delta_D+\cdots$；$U(1)$ 的最小算子 $\exp(i\eta\oint_D F_A)$。
2. **两个连续参数** $(\alpha,\eta)\in[0,1)$：曲面算子上的线算子 $W_\eta$ 与 $T_\alpha$，
   分别由 $\oint_\gamma A$ 与 $\int_{S^2}F/2\pi=\alpha$ 标号。
3. **$S$-对偶** $(\alpha,\eta)\mapsto(\eta,-\alpha)$；进入 $\mathcal{N}=4$ 于 $C\times\Sigma$，
   写 Hitchin 方程，曲面算子的奇异场 $A=\alpha d\theta+\cdots$、$\phi=\beta dr/r-\gamma d\theta+\cdots$，
   标号为 $(\alpha,\beta,\gamma)\in(\mathfrak{t}^3)/W$。
4. **规范变换**：$\alpha\mapsto\alpha+u$ 给出 $\alpha\in T$；加上 $\eta\in{}^L\mathfrak{t}$，
   完整标号 $(\alpha,\beta,\gamma,\eta)$；$S$-对偶在 $T\times\mathfrak{t}\times\mathfrak{t}\times{}^L\mathfrak{t}$ 上换位。
5. **Hitchin $\to$ Nahm**：令 $s=-\ln r$，Hitchin 方程变成 Nahm 方程 $da/ds=[b,c]$ 等；
   平凡解与非平凡解（由 $R\in SO(3)$ 与 $f\in\R_+$ 给出）。
6. **野分歧 Hitchin 模空间**：局部模型 $\C^2/\Z_2$（幂零锥），分辨为 $T^*\C P^1$；
   四个连续参数由四个周期 $\omega_I,\omega_J,\omega_K,\eta$ 给出。

## 时间锚点口径

`[t=hh:mm:ss]` 是该节在录像里的**起点**（用转写定位到句），不是逐句时间；
节内各条共用该起点。`[p=N]` 指讲义 PDF 页。

## 权利边界

讲义、录像、音频版权归 UC Regents 与讲者本人。**不发布逐字稿**；
`_local/`（音视频、讲义原页、ASR 产物）全部 gitignore。

## 闸门记录

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error，0 Overfull |
| `build_manifest.py` + `tools/check_manifest.py` | 见本批提交信息 |
