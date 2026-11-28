---
id: ags/deriv/finite-generation-of-exts
type: derivation
track: I
---

# Ext 的有限生成（附录 D）

> 设$Z$为拟光滑仿射 DG 概形、$\mathcal{F}_1,\mathcal{F}_2\in\mathrm{Coh}(Z)$，则$\mathrm{Hom}^{\bullet}_{\mathrm{Coh}(Z)}(\mathcal{F}_1,\mathcal{F}_2)$是有限生成分次$\Gamma(\mathrm{Sing}(Z),\mathcal{O}_{\mathrm{Sing}(Z)})$-模；证明沿一串余维一的拟光滑闭嵌入降归纳。

**问题**：为什么$\mathrm{Hom}^{\bullet}_{\mathrm{Coh}(Z)}(\mathcal{F}_1,\mathcal{F}_2)$在$\Gamma(\mathrm{Sing}(Z),\mathcal{O})$上有限生成？归纳步里的$\eta\in\mathrm{HH}^2(Z)$起什么作用？

## 目标

证明定理 D（正文定理 4.1.8）：若$Z$是拟光滑仿射 DG 概形，$\mathcal{F}_1,\mathcal{F}_2\in\mathrm{Coh}(Z)$，则分次$\Gamma(\mathrm{Sing}(Z),\mathcal{O}_{\mathrm{Sing}(Z)})$-模$\mathrm{Hom}^{\bullet}_{\mathrm{Coh}(Z)}(\mathcal{F}_1,\mathcal{F}_2)$有限生成。

## 设定

- $Z$如(6.3)所设：$Z=\mathcal{U}\times_{\mathcal{V}}\mathrm{pt}$，其中$\mathcal{U},\mathcal{V}$光滑、$\mathcal{U}\to\mathcal{V}$为态射，$\mathrm{pt}\to\mathcal{V}$为一个$k$-点。取旗$\mathrm{pt}=\mathcal{V}_0\subset\cdots\subset\mathcal{V}_n=\mathcal{V}$，由维数逐次加一的光滑闭子概形组成且$\mathcal{V}_{i-1}$在$\mathcal{V}_i$内由一个函数割出；置$Z_i:=\mathcal{V}_i\times_{\mathcal{V}}\mathcal{U}$，$g_i:Z\to Z_i$。则$Z_{i-1}$在$Z_i$内由一个函数割出，$Z_0=Z$、$Z_n=\mathcal{U}$。

## 步骤

1. 局部化并取旗：由于有限生成是 Zariski 局部的，可设$Z$与$Z_i$如上；每个$g_i:Z\to Z_i$是闭嵌入。  
   *为什么*：$\mathrm{Sing}(Z)$与$\mathrm{Hom}^{\bullet}$都可逐 Zariski 开集计算，故可把$Z$换成其仿射开覆盖中的成员。
2. 对$i$作降归纳，断言$\mathrm{Hom}^{\bullet}_{\mathrm{Coh}(Z_i)}((g_i)_*\mathcal{F}_1,(g_i)_*\mathcal{F}_2)$在$\Gamma(\mathrm{Sing}(Z_i),\mathcal{O})$上有限生成；$i=0$即所求。  
   *为什么*：$i=n$时$Z_n=\mathcal{U}$光滑，$\mathrm{Sing}(\mathcal{U})$为零截面，$\mathrm{Hom}^{\bullet}$是$\Gamma(\mathcal{O}_{\mathcal{U}})$-有限生成的；从$n$降到$0$即得$Z$。
3. 归纳步归约到单个拟光滑闭嵌入$g:Z\hookrightarrow Z'$，它装入 Cartesian 方块$Z\to Z'$、$\{0\}\to\mathbb{A}^1$；由归纳假设$\mathrm{Hom}^{\bullet}_{\mathrm{Coh}(Z')}(g_*\mathcal{F}_1,g_*\mathcal{F}_2)$在$\Gamma(\mathrm{Sing}(Z'),\mathcal{O})$上有限生成。  
   *为什么*：每一步$\mathcal{V}_{i-1}\subset\mathcal{V}_i$维数加一且由一个函数割出，故$Z_{i-1}\subset Z_i$是余维一的拟光滑闭嵌入，正属于该方块形状。
4. 取$T_{\{0\}}(\mathbb{A}^1)$的生成元给出的$\eta\in\mathrm{HH}^2(Z)$，它定义映射$\eta:\mathrm{Hom}^{\bullet}_{\mathrm{Coh}(Z)}(\mathcal{F}_1[2],\mathcal{F}_2)\to\mathrm{Hom}^{\bullet}_{\mathrm{Coh}(Z)}(\mathcal{F}_1,\mathcal{F}_2)$；由于这些分次模有下界，只需证$\mathrm{coker}(\eta)$有限生成。  
   *为什么*：分次模有下界时，$\ker\eta$与$\mathrm{coker}\eta$的有限生成性合起来等价于整个模的有限生成性。
5. 由映射复形的长正合列，$\mathrm{coker}(\eta)$是$\mathrm{Hom}^{\bullet}_{\mathrm{Coh}(Z)}(\mathrm{Cone}(\mathcal{F}_1\xrightarrow{\eta}\mathcal{F}_1[2]),\mathcal{F}_2[1])$的子模，记为(D.1)。  
   *为什么*：对三角$\mathcal{F}_1\xrightarrow{\eta}\mathcal{F}_1[2]\to\mathrm{Cone}(\eta)\to$取$\mathrm{Hom}^{\bullet}(-,\mathcal{F}_2)$的长正合列，余核即其中一个子商。
6. 识别$\mathrm{Cone}(\mathcal{F}\xrightarrow{\eta}\mathcal{F}[2])\simeq g^*g_*(\mathcal{F})$，于是(D.1)$\simeq\mathrm{Hom}^{\bullet}_{\mathrm{Coh}(Z)}(g^*g_*\mathcal{F}_1,\mathcal{F}_2)\simeq\mathrm{Hom}^{\bullet}_{\mathrm{Coh}(Z')}(g_*\mathcal{F}_1,g_*\mathcal{F}_2)$（(D.2)）。  
   *为什么*：$\eta$正是闭嵌入$g$的 Euler 类，故上三角由$g^*g_*$给出；(D.2)用$g$紧合时的投影公式与伴随。
7. 作用分解：$\mathrm{Hom}^{\bullet}_{\mathrm{Coh}(Z')}(g_*\mathcal{F}_1,g_*\mathcal{F}_2)$受$\Gamma(\mathrm{Sing}(Z'),\mathcal{O})$作用，该作用经满射$\Gamma(\mathrm{Sing}(Z'),\mathcal{O})\twoheadrightarrow\Gamma(\mathrm{Sing}(Z')_Z,\mathcal{O})$分解，从而经闭嵌入$\mathrm{Sing}(g):\mathrm{Sing}(Z')_Z\hookrightarrow\mathrm{Sing}(Z)$给出$\Gamma(\mathrm{Sing}(Z),\mathcal{O})$的作用，且与(D.1)左端的典范作用相容。  
   *为什么*：$\mathrm{Sing}(g)$把$Z'$的奇点概形限制到$Z$上；满射来自闭子概形的定义，限制模结构不改变有限生成性。
8. 由归纳假设，(D.2)在$\Gamma(\mathrm{Sing}(Z'),\mathcal{O})$上有限生成，故在$\Gamma(\mathrm{Sing}(Z),\mathcal{O})$上有限生成，于是(D.1)与$\mathrm{coker}(\eta)$、最终$\mathrm{Hom}^{\bullet}_{\mathrm{Coh}(Z)}(\mathcal{F}_1,\mathcal{F}_2)$都有限生成。  
   *为什么*：$\Gamma(\mathrm{Sing}(Z),\mathcal{O})$是 Noether 环（有限型仿射概形的坐标环），其上的子模与商模保持有限生成。

## 结果

定理 D 成立：$\mathrm{Hom}^{\bullet}_{\mathrm{Coh}(Z)}(\mathcal{F}_1,\mathcal{F}_2)$是有限生成分次$\Gamma(\mathrm{Sing}(Z),\mathcal{O}_{\mathrm{Sing}(Z)})$-模。它就是正文定理 4.1.8；引理 4.1.7 把$\mathrm{SingSupp}(\mathcal{F})$等同于$\mathrm{End}^{\bullet}_{\mathrm{Coh}(Z)}(\mathcal{F})$的支撑，其有限性正由本定理保证。

## 缺口

- 经典情形（$Z$为经典概形）归功 Gulliksen [Gul]，另见 [BIK, Theorem 11.3]；从经典情形到 DG 概形的推广底本只写「straightforward」（p.135），未给细节。
- 证明用到$\Gamma(\mathrm{Sing}(Z),\mathcal{O})$是 Noether 环，这由$\mathrm{Sing}(Z)$为有限型仿射概形得到；底本直接使用而未单列。
- 步骤 4 与 6 中$\eta\in\mathrm{HH}^2(Z)$与闭嵌入$g$的 Euler 类的等同，底本只给结论，未展开构造。

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），App. D，p.135-136，`源码/sections/sD-finite-generation.tex:L7-L98`
  > If Z is classical, this is due to Gulliksen [Gul], and the extension to DG schemes is straightforward.

## 制作说明

按底本 App. D（p.135–136）重建；D.1–D.4 的段落编号照录，步骤切分是编者所加。

## 关联

- `ags/concept/singular-support`
- `ags/concept/scheme-of-singularities`
- `ags/concept/hochschild-cochains-dg-scheme`
