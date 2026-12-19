# STYLE GUIDE — 从晶体熔化到箭图 Yangian

正式、简洁的简体中文学术论文体；“we”译“我们”，避免机翻腔，不增删原意，不加编者按到正文。中文全角标点、公式与英文专名半角。

- quiver/quiver diagram：箭图；superpotential：超势；toric Calabi–Yau threefold：环面 Calabi–Yau 三维簇；compact 4-cycle：紧致 4-闭链。
- BPS crystal melting：BPS 晶体熔化；molten crystal：熔融晶体；plane partition：平面分拆；atom/box：原子/方块；perfect matching：完美匹配；brane tiling：膜铺砌。
- affine/quiver Yangian：仿射/箭图 Yangian；grading/filtration：分次/滤过；Serre relation：Serre 关系；truncation：截断；bond factor：键因子；charge function：荷函数；vacuum charge：真空荷；triality：三重对称性。
- D-brane/D4-brane：D-膜/D4 膜；OPE 保留缩写，首次括注“算符乘积展开”；CoHA=上同调 Hall 代数。
- charge/charges h_I：荷（统一“荷参数/荷赋值/荷分配/荷函数/真空荷”，不用“电荷函数/电荷参数”）；central charge 固定作“中心荷”。
- arXiv 源公式逐字保留；不改 `\label`、`\ref`、`\eqref`、`\cite`、环境、编号。算子名 `\mathrm{sign},Tr,Res,Add,Rem` 保留。
- 编辑性约定：`$i^{\rm th}$`→“第 $i$ 种”；`$2$-色`与“双色”按中文行文选择；只为版式将一处 `\quad` 收紧为 `\,`。关系框标签紧凑为 `OPE:`、`初始：`、`Serre:`。
- 中文用 XeLaTeX + `ctex` 的 `fontset=windows`；保留原 JHEP 类；jheppub 页眉/电子邮箱/摘要、`\contentsname` 等本地化；直接 xelatex 读取预生成 `.bbl`，不跑 BibTeX。
