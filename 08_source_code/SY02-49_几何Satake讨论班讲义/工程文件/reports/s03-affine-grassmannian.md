# s03 报告：仿射 Grassmann 簇引论（pp.5–8，9 月 8 日，Rustam）

## ① 论证要点

1. **拓扑一致化（p.5，3.1–3.2）。** 对紧连通可定向曲面 $\Sigma$、连通拓扑群 $G$，定义正环路群 $L^{\mathrm{top},+}(G)$、环路群 $L^{\mathrm{top}}(G)$ 与 $L_X(G)$，得到集合双射
   $L_X(G)\backslash L^{\mathrm{top}}(G)/L^{\mathrm{top},+}(G)\cong\Bun_G(X)$。
   机制：$X\setminus x$ 同伦于一图、$BG$ 单连通，故 $X\setminus x$ 上主丛全平凡；剩下的正是「把 $x$ 装回去」的粘接数据，即一个双重陪集。

2. **代数一致化（pp.5–6，3.3–3.4）。** 对 $\CC$ 上光滑连通射影曲线 $X$ 与半单群 $G$，以 $D_x=\Spec\CC[[t]]$、$D_x\setminus x=\Spec\CC((t))$ 定义 $L^+(G),L(G),L_X(G)$，得叠等价
   $L_XG\backslash LG/L^+G\cong\Bun_G(X)$（Beauville–Laszlo）。
   $G=\mathrm{GL}_n$ 时 $\GrG=G(K)/G(\cO_K)$ 即 $K^n$ 中满秩格之集，$G(K)$ 传递作用、稳定化子 $G(\cO_K)$。

3. **赋值与 ind-射影性（p.6，3.5–3.10）。** 格 $\Lambda$ 的赋值 $v(\Lambda)$ 定义为「某组基的行列式 $=t^n\cdot$ 单位」中的 $n$；引理 3.6 给出 $t^a\Lambda^0\subseteq\Lambda\subseteq t^{-a}\Lambda^0$。令 $\Gr^{\ell,a}_{\mathrm{GL}_n}=\{v(\Lambda)=\ell,\ (3.7)\}$，则 $\Gr_{\mathrm{GL}_n}=\bigcup_{\ell,a}\Gr^{\ell,a}$，且 $\Gr^{\ell,a}$ 经 $\Lambda\mapsto\Lambda/t^a\Lambda^0$ 嵌入 Grassmann 簇 $J_{a,n}$（$(na-\ell)$ 维子空间空间，$\cong$ 射影簇）。由此定理 3.10：$\Gr_{\mathrm{GL}_n}$ 是 ind-射影 ind-簇；注中另辨明 ind-概形不必是概形（$\varprojlim$ 与 $\colim$ 的差别，$\Gr_{\mathrm{GL}_1}\cong\ZZ$ 为例）。

4. **分层与「集合论 Satake」（p.7，(3.11)–(3.12)）。** Gauss–Jordan 消元给出
   $\mathrm{GL}_n(K)=\bigsqcup_{\lambda=(a_1\ge\cdots\ge a_n)}\mathrm{GL}_n(\cO_K)\operatorname{diag}(t^{a_1},\dots,t^{a_n})\mathrm{GL}_n(\cO_K)$，
   一般 $G$：$G(K)=\bigsqcup_{\lambda\in X_\bullet(T)_+}G(\cO_K)t^\lambda G(\cO_K)$，且 $X_\bullet(T)_+\cong X_\bullet(T)/W$。轨道都是射影簇；分解像「集合论的 Satake 定理」——$G^{\vee}$ 的有限维不可约表示给轨道编指标（$G=\mathrm{GL}_n$ 自对偶时即 (3.11)）。另有 Morse 理论进路。

5. **函子点与拓扑模型（pp.7–8，3.13 及末段）。** 点函子 $\mathrm{Gr}:\mathrm{Alg}_{\CC}\to\mathrm{Set}$ 把 $R$ 送到 $R((t))^n$ 中满足 $\Lambda\otimes_{R[[t]]}R((t))=R((t))^n$ 的有限生成投射 $R[[t]]$-子模，定理 3.13 断言它由 ind-射影 ind-概形表示；轨道分解的函子版为 $\GrG(R)=\Bun_G(D_R,D_R^0)$。拓扑上 $\GrG$ 有同伦于 $\Omega K$ 的模型，$\Omega K\simeq\Omega^2BK$ 解释为「圆盘上一点处平凡化的 $G$-丛」，$E_2$-结构（同伦 Abel 群）是几何 Satake 的关键，也是 Bott 等人用 Morse 理论进攻的入口。

## ② 新增术语表

| 英文 | 译名 | 说明 |
| --- | --- | --- |
| positive loop group | 正环路群 | $L^{\mathrm{top},+}(G)$ / $L^+(G)$ |
| free loop space | 自由环路空间 | $LK=\mathrm{Map}(S^1,K)$ |
| two-fold loop space | 二重环路空间 | $\Omega^2BK$ |
| based loop space | 带基点环路空间 | $\Omega K$，保基点映射 $S^1\to K$ |
| groupiness | 群性 | 原文括注 $E_2$-structure，随文保留 |
| formal disc | 形式圆盘 | $D_x=\Spec\CC[[t]]$ |
| punctured disc | 去心圆盘 | $D_x\setminus x=\Spec\CC((t))$ |
| valuation | 赋值 | $v(\Lambda)$；glossary 只有「离散赋值环」 |
| double coset | 双重陪集 | 一致化的商空间 |
| transition function | 转移函数 | 两个平凡化在 $D^0$ 上的比较 |
| elementary divisors | 初等因子 | 格在 $\mathrm{GL}_n(\cO_K)$ 作用下的不变量 |
| associated vector bundle | 配连向量丛 | 主丛 + 表示 |
| moduli stack | 模叠 | $\Bun_G$ |
| chamber | 房 | Weyl 群的房 |
| dominant coweight | 支配余权 | 原文脚注误作 dominant weights，见 ③-8 |
| pointed bundle | 带基点丛 | 一点处带平凡化的丛 |

## ③ 底本笔误

| # | 位置 | 原文 | 处理 |
| --- | --- | --- | --- |
| 1 | p.5，$D_x$ 的定义 | $\Spec(\widehat{\cO}_{X,z})$ | 下标 $z$ 应为 $x$；已订正 |
| 2 | p.5，定义 3.3 第二条 | $L(G)(R):=\Hom(D_x\setminus x,G)$ | 缺底变换，应为 $\Hom((D_x\setminus x)_R,G)$（与第一条 $D_R$、第三条 $X_R$ 一致）；已订正 |
| 3 | p.6，定义 3.5 | $v(\Lambda)\in\mathbb N$ | 应为 $\mathbb Z$（如 $t^{-1}\Lambda^0$ 处取负值）；已订正，并加 `\yizhuw` |
| 4 | p.6，定义 3.5 后 | 平凡格 $\Lambda^0:=(\cO_K)^n$，$n=2$ | 应为 $v(\Lambda^0)=0$；已订正，并加 `\yizhuw` |
| 5 | p.6，$J_{a,n}$ 段 | $(na-k)$ 维子空间 | 应为 $(na-\ell)$（$k$ 未定义；由 $v(\Lambda)=\ell$ 与 (3.7) 得 $\dim\Lambda/t^a\Lambda^0=na-\ell$）；已订正 |
| 6 | p.6，脚注 10 | $\Lambda\otimes_{\cO_K}K=L^n$ | 应为 $K^n$；已订正 |
| 7 | p.6，注 | $\mathbb A^\infty=\Spec\CC[x_1,x_2,\dots]\cong\varprojlim\cO_K/t^n\cO_K$ | 右边应为 $\varprojlim_n\Spec\CC[x_1,\dots,x_n]$（$\varprojlim\CC[[t]]/t^n=\CC[[t]]\neq\mathbb A^\infty$）；已订正 |
| 8 | p.7，脚注 11 | $X_\bullet(T)_+$ 是 *dominant weights* | 按 $X_\bullet(T)$ 为余权格，应读作支配余权；正文与脚注均译作「支配余权」 |
| 9 | p.6，定理 3.4 后 | 「Semisimplicity is crucial, and means that you can't apply this to $\mathrm{GL}_1$.」 | 页面图确认原文如此（Q13）；照译，加 `\yizhu` 说明 $\mathrm{GL}_1$ 情形并无例外 |

## ④ 译注清单

- `\ofn`（原文脚注，5 处）：
  1. 脚注 8（p.5）：环路群中两个不能表为概形，$L^+(G)$ 是概形而 $L(G)$ 是 ind-概形；ind-概形定义及 $\mathbb A^\infty$ 例。
  2. 脚注 9（p.6）：仿射 Grassmann 簇之名来自仿射 Weyl 群的平移；它并不仿射，故亦称无穷/环路 Grassmann 簇。
  3. 脚注 10（p.6）：格 = $\cO_K$-子模且 $\Lambda\otimes_{\cO_K}K=K^n$。
  4. 脚注 11（p.7）：$X_\bullet(T)_+$ 是支配余权（原文作 dominant weights）。
  5. 脚注 12（p.7）：细节参见 Pressley–Segal。
- `\yizhuw`（无外部依据，7 处）：
  1. 命题 3.2 后：双重陪集 ↔ 转移函数与 Čech 粘接的逐字拆解。
  2. 定义 3.3 后：$L^{\mathrm{top}}$（连续映射、拓扑群）与 $L$（函子点、ind-概形）两套环路群的分辨，约定下文记号。
  3. 定义 3.5 后：$\mathbb N$ 与「$n=2$」两处笔误的订正理由。
  4. 定理 3.10 后：ind-概形（由概形沿闭浸入滤过拼成）与 ind-射影（每层可取射影簇）是两层信息。
  5. (3.11) 后：即离散赋值环上的 Smith 标准形；(3.12) 即 Cartan 分解。
  6. $\GrG(R)=\Bun_G(D_R,D_R^0)$ 后：$G=\mathrm{GL}_n$ 时「格」与「$D$ 上向量丛 + $D^0$ 平凡化」一致，一般 $G$ 换成主丛。
  7. 主丛注后：$\mathrm{PGL}_n$-torsor/Azumaya 代数说明 Zariski 局部定义的不足，须用 fppf 拓扑。
- `\yizhu`（有来源，3 处）：
  1. 定理 3.4 后（Q13）：Beauville–Laszlo 下降引理对任意秩向量丛成立，$G=\mathrm{GL}_1$ 并无例外（此时 $\Gr_{\mathrm{GL}_1}\cong\ZZ$，一致化平凡）；讲者语应理解为「$G$ 半单」版本不覆盖环面，而非断言定理对 $\mathrm{GL}_1$ 为假。来源：Beauville–Laszlo, *Un lemme de descente*, C. R. Acad. Sci. Paris **320** (1995), 335–340。
  2. 格描述后：格 ↔ $D$ 上向量丛 + $D^0$ 上平凡化；余权 $\lambda$ 对应 $\Lambda_\lambda=\bigoplus_i t^{a_i}\cO_K e_i$，轨道由初等因子决定。来源：本库 SY02-17 §1；Mirković–Vilonen, *Geometric Langlands duality and representations of algebraic groups over commutative rings*, Ann. of Math. **166** (2007), §2。
  3. 「集合论 Satake」后：$G^{\vee}$ 的不可约表示由最高权分类，最高权与支配余权一一对应，故两种编指标方式一致。来源：Mirković–Vilonen, Ann. of Math. **166** (2007)；本库 SY02-17。

## ⑤ 存疑

**0 条。** Q13 已按页面图核对原句并闭环（照译 + `\yizhu` 说明）；③ 中 8 处笔误均已订正或按原文排印并登记；无未决问题。

## ⑥ 自检结果

```
$ python 工程文件/tools/check_section.py s03
[s03] OK (no ! errors)
```

- 文件：`源码/sections/s03-affine-grassmannian.tex`，17663 字节（CRLF），194 行；两遍 `xelatex` 编译通过，5 页，无 `!` 错误、无 Overfull/Underfull box、无 undefined control sequence、无 undefined reference。
- 汉字 3038（不含标点与公式）；另有行间公式 8 处、编号公式 3 个。
- 编号条目：3.1、3.2、3.3、3.4、3.5、3.6、3.8、3.9、3.10、3.13（3.7、3.11、3.12 为公式号，故 3.6 后跳 3.8）。
- 页锚：5、6、7、8 共 4 处，覆盖本节全部底本页；节内页界均在段落/定义边界，未用 `\srcpageinl`。
- 脚注 15 条：原文注 5 + 有源译注 3 + 无据译注 7。
- **字数说明（供主控校准）：** 按主控 2026-11-28 校准，5500–7000 字目标作废，以逐句对应为准（450–650 汉字/页）。本节底本 4 页、1835 英文词，译文 3038 汉字（约 760 字/页，含 15 条脚注），与 s04（2600 字/6 页）同属完整偏详的密度；主控已确认 2980 字/4 页可以，其后按主控要求补足 ind-概形/ind-射影的区分，增至 3038 字。
- 未改动 `preamble.tex`、`main.tex`、其他节、`glossary.tsv`、`STYLE_GUIDE.md`；未运行 git，未联网。
