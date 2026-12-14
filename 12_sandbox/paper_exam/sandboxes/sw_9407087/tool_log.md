# tool_log — 每个工具调用一行

| # | 工具 | 调用（参数摘要） | 目的 / 结果 |
|---|---|---|---|
| 1 | `ops_inspect_local_file` | `path=sw_exam_blind/PROMPT.md, limit=10000` | 读取考试说明（唯一允许读的两文件之一）；得到 M1–M6 要求、数值验证清单、交付清单。 |
| 2 | `ops_inspect_local_file` | `path=sw_exam_blind/sw_calc.py, limit=10000` | 读取计算器说明；确认可用 `eval/int/eig/run`，底层为 mpmath/numpy。 |
| 3 | `write` | `compute.py`（第 1 版） | 写数值脚本：$a,a_D$ 闭式、$\tau$ 有限差分、割线积分、退化、对数拟合、渐近。 |
| 4 | `ops_bash` | `python.exe compute.py`（第 1 版） | 运行；发现 a_D 归一化与瞬子因子 $q\sim(\Lambda/a)^4$ 的幂次不自洽（多因子 2）。 |
| 5 | `write` | `compute.py`（第 2 版） | 改为 $a_D=\frac{2\sqrt2 i}{\pi}\sqrt{u+1}(K'-E')$、$\tau=iK'/K$，与 $\beta$ 函数、$q\sim(\Lambda/a)^4/16$ 自洽。 |
| 6 | `ops_bash` | `python.exe compute.py`（第 2 版） | 运行；得到 $a(3)=2.4320134$、$a_D(3)=0.9064939i$、$a(100)=14.142047$、$a_D(100)=21.088002i$、$\tau(3)=i$、$q a^4\to1/16$、$(u-a^2/2)a^2\to1/4$。 |
| 7 | `ops_bash` | `cat >> compute.py`（B-周期半周期检验）+ 运行 | 追加 $\int_0^B dx/\sqrt{(A^2-x^2)(B^2-x^2)}=K(k')/A$ 的直接数值检验（相对误差 $<3\times10^{-17}$），并复跑。 |
| 8 | `ops_bash` | `python -c "json.load(numbers.json)…"` | 抽取并核对关键数值（exam_numbers/values/instanton/monodromy）。 |
| 9 | `ops_bash` | `cat >> compute.py`（修正后的单值三元组）+ 运行 | 追加 $M_1=T^{-2}$、$M_{-1}$、$M_\infty=-T^2$ 的乘积、行列式、迹、模 2、尖点固定检验（全部通过，残差 0）。 |
| 10 | `write` | `answer_sheet.md`（初稿） | 写 M1–M6 + M7 + 自评表的完整答卷初稿。 |
| 11 | `write` | `answer_sheet.md`（终稿） | 按第 9 步的正确单值矩阵与尖点结构修正 M4/M5/M6/M7，清理推导；终稿含 (a)–(d) 四要素与自评表。 |
| 12 | `write` | `tool_log.md`（第一版） | 记录前 11 次工具调用。 |
| 13 | `ops_bash` | `python -`（字符串替换） | 修正 M6 中 B-周期引入的笔误（改为 $\oint_B dx/y=2\int_0^B dx/y$）与半周期误差界改成 $<3\times10^{-17}$。 |
| 14 | `ops_bash` | `python -`（正则扫描） | 扫描答卷中残留的公式内问号等记号，确认无残留。 |
| 15 | `ops_bash` | `python -`（字节计数） | 确认文件是单反斜杠 LaTeX（无双反斜杠）、UTF-8 编码。 |
| 16 | `ops_bash` | `python -`（打印 M4 段） | 打印时控制台 GBK 无法显示 “✓” 报 `UnicodeEncodeError`；**文件本身未受影响**（仅 stdout 失败）。 |
| 17 | `ops_grep` | `pattern=^## (M4\|M5\|自评表), path=sw_exam_blind/answer_sheet.md` | 定位章节行号。 |
| 18 | `ops_inspect_local_file` | `path=sw_exam_blind/answer_sheet.md, offset=232, limit=62` | 复核 M4 的推导与单值矩阵（内容正确；显示层面有转义）。 |
| 19 | `ops_bash` | `python -`（两次断言失败，第三次成功） | 前两次 `find`/断言未过；**均在写文件前断言失败，未改动文件**；第三次把“附：主要数值一览”移到 `## 自评表` 之前，使自评表成为末节。 |
| 20 | `ops_bash` | `python -`（去尾部 `---`） | 去掉重排后末尾多余的分隔线，答卷以自评表的总评结束。 |

| 21 | `write` | `compute_v2_check.py` | 对四次/三次曲线分别算 anharmonic 比、$j$、$dx/y$ 与 $(x^2-u)dx/y$ 的周期，验明批改者的事实 1、2。 |
| 22 | `ops_bash` | `python.exe compute_v2_check.py` | 运行；得四次曲线 $j(3)=287496$、周期比 $2i$（修正双重计数后）；三次曲线 $j(3)=1728$、$j(100)\approx640704$。 |
| 23 | `write` | `verify_v2.py` | 写最终校验脚本：两曲线的 $j_{\rm curve}$、$\tau$、$j(\tau)$、闭式 $a,a_D$、导数恒等式、周期与 $K,K'$ 的比值。 |
| 24 | `ops_bash` | `python.exe verify_v2.py` | 运行；三次曲线 $u=3$：$j=1728$、$\tau=i$、$a=2.4320134$、$a_D=0.9064939i$；$u=100$：$j=640704.3073$、$\tau=2.12777i$；且 $j_{\rm curve}=j(\tau)$ 两点均成立，$P_B/(4K/A)=1$、$P_A/(4iK'/A)=\pm1$。 |
| 25 | `write` | `answer_sheet_v2.md` | 写修正版：Errata + 保留 M1/M2/M5 + 更正 M3 曲线 + 重做 M6（三次曲线）+ M7（$j$ 与周期比逐项核对）+ 自评表 + 错误性质。 |
| 26 | `ops_bash` | `python -`（多处字符串替换） | 修正 v2 中 $\tau$ 的定向代数（$\tau=\partial a_D/\partial a=\oint_A/\oint_B=iK'/K$）、$j$ 用 anharmonic 比 $\lambda_{\rm cr}=(u-1)/(u+1)$、模参数 $u=2/k^2-1$ 的记号、以及若干笔误。 |
| 27 | `ops_bash` | `python -`（追加 tool_log 行） | 记录 v2 的全部工具调用（本段）。 |

## 说明

* 全程**只读**了 `PROMPT.md` 与 `sw_calc.py` 两个文件（题目允许的两个）；未读任何其他文件，未联网
  （未使用 `web_search`/`web_fetch`）。
* 所有数值由 `compute.py` 用本地 python + mpmath 计算（30 位精度），输出写入 `numbers.json`；
  `answer_sheet.md` 中的每个数值都能在 `numbers.json` 中找到。
* 未调用 `sw_calc.py` 本身：其 `run` 子命令与直接运行 python 等价，直接运行 `compute.py` 更便于
  保存完整 JSON 输出；`sw_calc.py` 的 mpmath 命名空间与 `compute.py` 使用的 `mpmath` 完全一致。
