# Tool log — sy0516_moduli_rs (blind solver)

## 读取记录
- 题面 `\prompts\sy0516_moduli_rs\PROMPT.md`：**41637 字节**，456 行，revision `6e96da8dfb78c3fc308e0dd1b46ff2f00a2428960ca2e8069f7d092e1e81d34c`。已通读（含 §0.5）。
- 计算器 `calculator/sw_calc.py`：**2460 字节**，95 行。只读了该文件与其 `help` 输出。
- 未读取任何其他文件；未联网。

## 命令记录
1. `pwd; ls -la; stat -c '%s' ...PROMPT.md; stat -c '%s' ...sw_calc.py`
   - 初始 cwd 为 ``；仅用 `stat` 取得题面 41637 字节、计算器 2460 字节。`ls` 只列出 Desktop 目录名，未打开任何其他文件。
2. `python .../sw_calc.py help` — 输出本地计算器用法（eval/int/eig/run/help），确认离线可用。
3. 之后每条命令继续在本文件追加。

## 工作命令记录（依次）
4. `working_directory` 设为 `\runs\sy0516_moduli_rs`。
5. 写入 `tool_log.md`；写入初版 `compute.py`（Witten–Kontsevich 递推、genus0 闭式、genus1 独立约化、V1–V6）。
6. `python compute.py`（初版）→ 因 `oddfact` 对负指数调用报 ValueError；同时发现把分母写成 `(2d_1+1)` 会与基值/弦方程不一致。修正：`tau_{-1}=0` 显式返回 0；分母改为 `(2d_1+1)!!`；删除死代码。
7. `python compute.py` → V1=(1,1/2)，V2=(7/240,11/1440,29/2880)，V3=(583/96768,607/241920,37/48384)，V4=(487/18579456,1081/2322432)；亏格 1 样本与弦/膨胀子一致。
8. `python - <<'PY' ...`（独立验证脚本）→ 验证亏格 0 闭式=Virasoro（n≤7 样本）、亏格 1 弦/膨胀子路线=Virasoro（n≤7 全部分拆）、V1–V4 换首个插入不变、含 0/1 的弦/膨胀子逐项通过。
9. 写入最终版 `compute.py`（含 `count_delta1_M04`、V5 三部分、self_checks、写 `numbers.json`）；修正一处语法遗留后运行。
10. `python compute.py` → 写出 `numbers.json`；全部 V1–V6 输出与上一致；`self_checks` SC1–SC6 均 True。修正 SC5 说明文字（`V^{WP}_{0,3}=1`、`V^{WP}_{1,1}=(L^2+4π^2)/48`、`V^{WP}_{0,4}=2π^2+½∑L_i^2`）并改 raw docstring。
11. 写入 `answer_sheet.md`（M1–M6 的 (a)/(b)/(c)/(d)、V1–V6 表、SC1–SC6 表、自评表、符号对照表、代码复现说明）；随后用 edit 修正数处措辞与公式（去掉了占位 `?`、修正 r-spin 余次与 Mumford 一般公式的幂次、清理亏格 0 核对句）。
12. `python compute.py && python - <<'PY' ...` → 最终写出 `numbers.json`；检查 JSON：顶层 8 键（convention,V1,V2,V3,V4,V5,V6,self_checks），V1–V6 共 16 键，self_checks 6 项。

## 最终交付物（均在本工作目录）
- `answer_sheet.md`
- `compute.py`
- `numbers.json`
- `tool_log.md`

未读取题面/计算器以外的任何文件；无 web_search/web_fetch；所有写文件均限于工作目录。
