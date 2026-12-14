# tool_log.md — 工具调用逐条记录

> 考生：solve-martone。环境：Windows + 本地沙箱计算器
> `calculator/sw_calc.py`（预置 mpmath 1.3.0 / numpy 2.3.5，`mp.mp.dps = 40`）。
> **只读**了题面 `prompts/06_martone_sw/PROMPT.md` 与计算器 `calculator/sw_calc.py`；未读 `grading/`、`notes/`、`runs/` 等任何目录；全程离线，未用 web 工具。
> 时间列为本机时钟（Asia/Shanghai），同一步内的多条命令按出现顺序记录。**记录未删改**。

| 时间 | 工具 / 命令 | 用途 | 结论 |
|---|---|---|---|
| 10:48 | `ops_inspect_local_file PROMPT.md` | 读题面（200 行） | 确认考试结构：§0 自检 S1–S5、M1–M6 每步 (a)(b)(c)(d)、T1–T8 数值、自评表 (D)/(R)/(G)/(F)。 |
| 10:48 | `ops_inspect_local_file calculator/sw_calc.py` | 读计算器 | 命令 `eval/int/eig/run`；`run` 把 mpmath 命名空间注入 builtins，dps=40。 |
| 10:49 | `mkdir -p runs/06_martone_sw && python --version && python -c "import mpmath,numpy..."` | 建交付目录、查环境 | Python 3.12.14；mpmath 1.3.0；numpy 2.3.5。 |
| 10:50 | `sw_calc.py eval "kleinj(2*i)"` / `"ellipk(0.5)"` / `eval "mp.quad(lambda x: 1/sqrt(x**3+1),[-1,exp(i*pi/3)])"` | 试探：模函数、椭圆积分、端点奇异的复积分是否可用 | `kleinj(2i)=166.375`；`K(1/2)=1.85407…`；端点奇异的 `quad` 可用（得 2.1033+1.2143i）。 |
| 10:51 | `sw_calc.py eval "kleinj(i)"` / `"kleinj((1+sqrt(3)*i)/2)"` / `help(kleinj)` | 确认 mpmath 的 `kleinj` 归一化 | **关键约定：mpmath 返回 $J=j/1728$**（`kleinj(i)=1`、`kleinj(ρ)=0`）。故全文用 `j = 1728*kleinj(τ)`。 |
| 10:54 | `sw_calc.py run scratch1.py`（自写） | 试周期积分：$y^2=x^3+A$ 的 $\oint dx/y$，与 `kleinj` 对照 | 家族 A 的 $\tau=P_{23}/P_{12}=e^{2\pi i/3}$，$j=0$ ✓；但 $\tau$ 落到下半平面时 `kleinj` 报 `abs(q)>1`。 |
| 10:55 | `sw_calc.py run scratch2.py` | 修 $\tau$ 方向、试家族 B $y^2=x^3+Ax$ | A 族 $\tau\equiv e^{2\pi i/3}$（$A=1,3,48$ 全同，即 isotrivial）；B 族仍报错 → 需换 $\tau$ 取法。 |
| 10:56 | `sw_calc.py run scratch3.py` | 诊断 B 族：打印两个周期与中点被积函数 | 得 $P(-i\!\to\!0)=3.708(-1+i)$、$P(0\!\to\!i)=3.708(1+i)$，比值 $=i$；同时核验实周期 $\int_0^\infty dx/\sqrt{x^3+x}=3.7081493546$。 |
| 10:57 | `sw_calc.py run scratch4.py` | B 族根排序与 $\tau$ | $\tau=P_{23}/P_{12}=-i$（下半平面）⇒ 取倒数 $P_{12}/P_{23}=i$；$j=1728$ ✓。修法：$\tau$ 落到下半平面时取倒数（等价于换圈的定向）。 |
| 10:58 | `write compute.py`（首版） | 写 T1–T8 主脚本 | 覆盖 T1 枚举、T2 周期幂次、T3 $j\leftrightarrow\tau$、T4 判别式、T5 Weyl、T6 $\beta$/monodromy、T7 度规、T8 class-S。 |
| 11:00 | `sw_calc.py run compute.py` → `NameError: main` | 首跑 | 修：脚本里误写一行裸 `main`，删掉。 |
| 11:01 | 同上 | 二跑 | `TypeError: Fraction(mpf)` → 改 `Fraction(mp.nstr(D,25)).limit_denominator(60)`。 |
| 11:02 | 同上 | 三跑 | T1 枚举通过：$n=8$、$\Delta=\{1,6/5,4/3,3/2,2,3,4,6\}$、和 $601/30$、积 $1728/5$；$M$ 的特征方程残差 $\sim10^{-40}$。T2 八条曲线全部回到正确 $\Delta$。 |
| 11:03 | 同上 | 四跑 | 修 T1 行数据（$M=-I$ 时 $\tau$ 任意、$\Delta=1$ 时无本征矢量），加"椭圆不动点枚举"（只出现 $j=0,1728$）。 |
| 11:05 | 同上 | 五跑 | 修 `OUT['T1']` 引用未定义变量（`seen`/`fixkeys`）。 |
| 11:06 | 同上（写入 `run_out.txt`） | 六跑：完整输出 | T2/T3/T4/T5 全部通过：一般 $j$ 曲线 $j=6912/31$ 与 $j(\tau)$ 差 $1.2\times10^{-19}$；Legendre 族 $\lambda=0.029437251522859$、$j=287496=66^3$、$\tau_{\rm back}=2i$；$\tau$ 对 $u=1,2,5,7$ 不变（$<2\times10^{-26}$）。 |
| 11:07 | `python -c "json.load(numbers.json)"` | 检查 `numbers.json` | 键齐全（T1–T8）；但文件写到了 `sandbox_batch/` 根下 → 改为写到脚本同目录（用 `__file__`）。 |
| 11:08 | `rm -f numbers.json; sw_calc.py run compute.py` | 修输出路径后复跑 | `numbers.json` 落到 `runs/06_martone_sw/`；T6/T7 的公式与打印不一致（$\ln a$ vs $\ln u$、$n/2\pi$ vs $n/\pi$）→ 需统一。 |
| 11:09–11:14 | 改 `section()`：`logarg='u'/'a'`；`mode='semiclassical'/'Delta1'`；加 `tau0`、`kappa*a*u/Λ²`（单值、保证 $b=0$ 时线性系统不退化） | 统一单圈归一化 | `mode='semiclassical'`：$a=\sqrt{2u}$，$\ln(a^2/\Lambda^2)=\ln(u/\Lambda^2)$（因子 1）→ $M=[[-1,b],[0,-1]]$，${\rm Tr}=-2$；`mode='Delta1'`：$a=u$，$\ln(a^2/\Lambda^2)=2\ln(u/\Lambda)$（因子 2）→ $M=[[1,2n],[0,1]]$，${\rm Tr}=+2$；`logarg='a'`（朴素单对数）→ $[[-1,b/2],[0,-1]]$（$b$ 奇时半整数）。三组数值与整数矩阵偏差 $<10^{-40}$。 |
| 11:15 | `sw_calc.py run compute.py`（写入 `run_out.txt`） | 定稿跑 | $N_f=0..6$：$[[-1,4],\dots,[-1,-2]]$（${\rm Tr}=-2$）；$N_f=5,6$ 的 $\Delta=1$ 帧：$[[1,2],[0,1]]$、$[[1,4],[0,1]]$（${\rm Tr}=+2$）；朴素：$1.5,0.5,-0.5$。T7：$0.732935598879$、$0.220635600153$（$n=1$）。 |
| 11:16 | `python -c "json.load(...)['T6']['monodromy']"` | 核 T6 写入值 | `M=[[1,2],[0,1]]`、`trace="2"`、`entry=2`、`n=1`、`tau_shift` 说明齐全。 |
| 11:17 | `write snippets_check.py; sw_calc.py run snippets_check.py` | **验证将要写进答卷的 6 个自包含代码块** | 6 块全部跑通，输出与正文数字一致（块 1：$\tau=e^{2\pi i/3},i,-0.5+0.7093i$；块 2：8 个 $\Delta$、$601/30$、$1728/5$；块 3：$\lambda=0.0294372515229$、$j=287496$、$\tau_{\rm back}=2i$；块 4：$[[-1,b],[0,-1]]$ 与 $[[1,2],[0,1]],[[1,4],[0,1]]$；块 5：$-1/$幂次 $=6,3,2,1.5,1.2,1$；块 6：$0.732935598879,0.220635600153$）。 |
| 11:18 | `write answer_sheet.md` | 写主答卷 | §0（S1–S5）→ M1–M6（每步 (a)(b)(c)(d)，含 O1–O8）→ T1–T8 → 自评表。 |
| 11:19 | `python patch_sheet.py`（自写补丁脚本） | 追加 `## 代码与复现` 小节、逐任务复现表、修正 T6/T7 数字与 $\tau$ 约定 | 三个断言全部通过（`a/b/anchor` 都找到并替换）；文件 40821 字符。 |
| 11:20 | `python patch2.py` | 在 §0 与 M5(d)/M6(d) 加"复现入口"指针、改 S5 末条措辞 | 通过（41260 字符）。 |
| 11:21 | `python patch3.py` | 把 $\tau$ 归一化统一回 SW 的 $\tau=\theta/\pi+8\pi i/g^2$（$\mathrm{Im}\tau=8\pi/g^2$），并修正 M4 的 $T$ 元素表述 | 通过；`compute.py` 与答卷的归一化一致。 |
| 11:22 | `sw_calc.py run compute.py > run_out.txt` | 最终定稿跑（改成 SW 归一化的打印头后重跑，数值不变） | `EXIT=0`，188 行输出，`numbers.json` 重写；正文所有数字与 `run_out.txt`/`numbers.json` 一致。 |
| 11:23 | `rm scratch1..4.py patch*.py snippets_check.py` | 清理临时文件，只留交付物 + 原始输出 | 目录内最终为：`answer_sheet.md`、`compute.py`、`numbers.json`、`tool_log.md`、`run_out.txt`（compute.py 的原始输出，供核对）。 |

## 附：几处踩坑与修正（便于复核）

1. **`mpmath.kleinj` 是 $j/1728$**（`kleinj(i)=1`）。若不乘 1728，S1 的 $j$ 会差 1728 倍——先撞了 $\tau=i$ 才确认。
2. **周期比的方向**：$y^2=x^3+x$ 的两个周期之比是 $-i$（下半平面），必须取倒数才是物理的 $\mathrm{Im}\tau>0$；否则 `kleinj` 直接报 `abs(q)>1`。
3. **端点奇异积分**：`mp.quad` 的 tanh-sinh 能直接处理 $\int_{r_1}^{r_2}dx/\sqrt{(x-r_1)(x-r_2)(x-r_3)}$ 两端的 $(-1/2)$ 奇点，无需换元。
4. **单圈对数的因子 2**（S5 的核心）：`a_D ∝ a\ln(a^2/\Lambda^2)` 给整数 $M$；写成 `a\ln(a/\Lambda)` 给 $b/2$（$N_f$ 奇时半整数）。两者在 `compute.py` 里只差 `logarg='u'` 与 `'a'`。
5. **$b=0$（$N_f=4$）**：$a_D\propto a$ 时两列成比例、线性系统退化；加一个单值项 $\kappa a u/\Lambda^2$ 后即可解出 $M=-I$（该单项不改变 monodromy）。
