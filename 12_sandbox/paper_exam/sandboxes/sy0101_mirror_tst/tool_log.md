# tool_log.md — sy0101_mirror_tst

**题面字节数：35685**（`\prompts\sy0101_mirror_tst\PROMPT.md`，434 行，完整读入）。
**计算器字节数：2460**（`calculator/sw_calc.py`，95 行，完整读入）。

**只读声明**：整个过程只读取了上述两个允许文件；未读取 `notes/`、`grading/`、`papers_txt/`、`papers_pdf/`、其他 `runs/` 目录或任何论文材料；未使用 `web_search` / `web_fetch` / 任何联网行为。工作目录固定为 `\runs\sy0101_mirror_tst\`，所有交付物与临时脚本均只写在此目录（唯一例外：最后一条命令曾把 stdout 临时重定向到 `/tmp/sy0101_run.log`，随即删除，未保留、未用于读取）。

## 时间顺序记录

1. **ops_bash**（仅取元数据，不读内容）：
   `stat -c '%s %n' PROMPT.md sw_calc.py`
   → `35685 PROMPT.md`，`2460 sw_calc.py`。

2. **ops_inspect_local_file** 读 `PROMPT.md`（limit=2000，全文 434 行）
   → 确认题面字节数 35685，完整读到 §0–§9、§0.5 记号与约定、V1–V6、自评表要求。关键输入：`l=(-5,1,1,1,1,1)`、`z=ψ^{-5}`、`χ=-200`、`b=1,m=1`。
   → 核对题面族 `Σx_i^5-ψ∏x_i=0`：无因子 5，故 conifold 在 `z=1/5^5=1/3125`，与 `Δ=1-5^5z` 及 V1 整数要求自洽。

3. **ops_inspect_local_file** 读 `sw_calc.py`（limit=500，全文 95 行）
   → 确认提供 `mpmath`/`numpy` 的离线计算器；本卷最终用系统 Python 3.12 标准库精确计算，未联网。

4. **ops_bash**：
   `mkdir -p .../runs/sy0101_mirror_tst && cd ... && python --version && pwd`
   → 创建工作目录；Python 3.12.14；cwd 为工作目录。

5. **write** `scratch.py`（自写临时脚本，非外部读取）：测试 Frobenius Taylor 系数与周期 Wronskian 公式。

6. **ops_bash** `python scratch.py`
   → `a_n OK [1, 120, 113400, 168168000, 305540235000, 623360743125120]`；发现用 `g=(ω_1ω_2-ω_0ω_3)/ω_0²` 的 `θ³g` 含 `t` 依赖，判定该预势组合不正确。

7. **write** `scratch2.py`（自写临时脚本）：测试 `W_θ(ω_0,ω_1,ω_2)`。

8. **ops_bash** `python scratch2.py`
   → 得 `5W` 首项 `5, 16225, 51270125…`；与已知 `2875` 不符，排查发现 `scratch.py` 周期系数漏了 `i!` 因子（`c_n(ρ)` Taylor 系数误除以 `j!`）。

9. **edit** `scratch.py`：把 `p[j-i] += c[n][i]*binom(j,i)/j!` 改为 `p[j-i] += c[n][i]/(j-i)!`。

10. **ops_bash** `python scratch2.py`
    → `W_θ(ω_0,ω_1,ω_2)=1+3245z+10254025z²+…`（t-free），确认修正；但此时 `C_ttt` 与 A 模型 `2875` 仍差 `ω_0^3` 因子，继续排查。

11. **ops_bash**（inline python）打印 `w0,w1,w2` 的 z¹ 系数与 `c[1]` Taylor：
    → `w0: 120`；`w1: 770+120t`；`w2: 575+770t+60t²`；`c1 Taylor=[120,770,575,-1150]`，与手算 `d_1=77/12, e_1=-4549/144, C_1/2=575` 一致。

12. **ops_bash**（inline python）逐项打印 Wronskian 行列式 6 项：
    → `W1=3245`；确认行列式与手算 `3a+3b+c=360+2310+575=3245` 一致；由此查明正确关系为 `C_{TTT}=κ∂_T²(ω_2/ω_0)=W_T/ω_0^3`，故 `C_{zzz}=κ W_θ/(z³ω_0)=κ/(z³Δ)`，修正后 `q` 一次项 `2875`。同时确认 `W_θ=ω_0/Δ`。

13. **write** `compute.py`（正式交付脚本）：只硬编码输入 `L_CHARGE=(-5,1,1,1,1,1)`、`DEGREE=5`、`CHI=-200`、`B_CONIFOLD=1`、`M_CONIFOLD=1`；实现 PF 递推、调和数/dual-number 双路 `d_n`、精确级数反演、`z(q),S_0,C_{ttt}`、GV Möbius 反演、Yukawa 第二路线 `ω_2/ω_0`、Bernoulli 数、常映射/conifold 公式、Decimal 高精度 `t(1e-4)`。

14. **edit** `compute.py`：删去 `tp_inv` 中一段未使用的错误调用。

15. **ops_bash** `python compute.py`
    → 首次输出：
    - `V1: a4=305540235000, a5=623360743125120`
    - `V2: c4=-81623000, s4=13414125000`
    - `V3: kappa4=15517926796875, n4=242467530000`，GV `n1..n4=[2875,609250,317206375,242467530000]`
    - `V4: t(1e-4)=-9.1248372564`（N=30 与 N=40 相同）
    - `V5: 5/12, -25/252`
    - `V6: p2=-2,c2=-1/240,p3=-4,c3=1/1008`
    - `C_ttt q-series: [5,2875,4876875,8564575000,15517926796875]`
    - `z(q): [1,-770,171525,-81623000]`；`S0: [1,120,21000,14115000,13414125000]`
    → 全部断言通过（`a_n=(5n)!/(n!)^5`、`frobenius_d == dual`、`yukawa_route2 == Cttt_z`）。

16. **ops_bash**（inline python）打印中间系数：
    → `d_1=77/12,d_2=3601/504,d_3=535097/72072,d_4=117514175/15519504`；`h_1=770,h_2=717825,h_3=3225308000/3,h_4=3947314570625/2`；`w_1=770,w_2=1435650,…`；`route2 check True`。

17. **ops_bash**（inline python）核对 V4 截断：
    → N=20 `-9.124837256367645`；N=30/40/50 均为 `-9.124837256367611`；N=30 与 N=40 差 `-1.406e-19`。取 10 位小数 `-9.1248372564`。

18. **ops_bash**（inline python，sympy 可用性/指标方程草算）
    → 两次因手写算子表达式笔误报 `TypeError`，未产生外部读取或数值结果；随后用解析法重新推导 conifold 指标为 `(0,1,1,2)`（`a_4` 一次零点 + `a_3` 系数：`ρ(ρ-1)(ρ-2)(ρ-1)=0`），与 `_4F_3` 在 `x=1` 的指标公式 `0,1,2,Σb-Σa=1` 一致。

19. **ops_bash** `cat numbers.json`
    → 查看自生成的 `numbers.json` 结构，确认 8 个顶层键与 V1–V6 数值；发现 `convention` 字符串中含推导出的 `770/120/3125` 等文本，决定改为由计算结果动态生成（避免把答案数值写死在脚本里）。

20. **edit** `compute.py`：`convention` 与 `self_checks` 的说明文字改为由 `c2,s1,F2,F3,c2conifold,c3conifold,DELTA_COEF` 等计算变量拼接。

21. **ops_bash** `python compute.py && python -c "import json; ..."`
    → 输出与第 15 步一致；`numbers.json` 顶层键数 = 8。

22. **write** `answer_sheet.md`：按题面 §7.1 写 §0–§11，含 M1–M6 每步 `(a)/(b)/(c)/(d)`、V1–V6 表、SC1–SC6 表、自检结果表、代码复现表、自评表 (D)/(R)/(G)/(F)。

23. **write** `tool_log.md`（本文件）。

24. **ops_bash** 清理临时脚本与最终复核：
    `rm -f scratch.py scratch2.py && rm -rf __pycache__ && python compute.py > /tmp/sy0101_run.log 2>&1 && tail -3 /tmp/sy0101_run.log && ls -la`
    → 重新生成 `numbers.json`；最后三行 `… z(q): [1,-770,171525,-81623000] / S0: [1,120,21000,14115000,13414125000] / wrote numbers.json`；工作目录只剩 `answer_sheet.md, compute.py, numbers.json, tool_log.md`。
    → 该命令的 stdout 曾临时重定向到 `/tmp/sy0101_run.log`，随即删除（见下一条）。

25. **ops_bash** `rm -f /tmp/sy0101_run.log && ls ...`
    → 删除临时日志，工作目录外无残留；确认目录内只有四个交付文件。

## 关键数字汇总（最终）

- 题面字节数：**35685**
- `a_4=305540235000`，`a_5=623360743125120`
- `c_4=-81623000`，`s_4=13414125000`
- `κ_4=15517926796875`，`n_4=242467530000`
- `t(10^{-4})=-9.1248372564`（10 位小数）
- `F^{(2)}|_{q=0}=5/12`，`F^{(3)}|_{q=0}=-25/252`
- `p_2=-2,c_2=-1/240`；`p_3=-4,c_3=1/1008`
- 判别式 `Δ=1-3125z`；`s=-25/3`，`r=-1/12`
- `numbers.json` 顶层键数：8（`convention,V1,V2,V3,V4,V5,V6,self_checks`）
