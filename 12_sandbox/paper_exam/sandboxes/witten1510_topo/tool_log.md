题面字节数: 54682

# tool_log.md

（以下按时间顺序记录。只读取了题面 `PROMPT.md` 与考场计算器 `calculator/sw_calc.py` 的命令行帮助；其余读取/写入均在本次答卷目录 `runs/witten1510_topo/` 内。）

| 序号 | 动作/命令 | 目的 | 结果摘要 |
|---|---|---|---|
| 1 | `python -c "import os; p=r'\prompts\witten1510_topo\PROMPT.md'; print(os.path.getsize(p))"` | 现算题面字节数 | 输出 `54682`，已写入本文件首行 |
| 2 | 读取 `PROMPT.md`（第 1–400 行） | 完整阅读题面 §0–§6 前半 | 读到考场规则、记号、输入、O1–O4、M1–M6 骨架、H1–H13、SC1–SC6、V1–V3 开头 |
| 3 | 读取 `PROMPT.md`（第 401–591 行） | 完整阅读题面 §6 后半–§8 | 读到 V3–V5、交付格式、数值结构、自评表、最后提醒 |
| 4 | `mkdir -p "runs/witten1510_topo" && python "calculator/sw_calc.py" help` | 建立本次答卷目录；查看计算器用法 | 目录已建立；计算器无网络，支持 eval/int/eig/run |
| 5 | 写入 `proto_fhs.py` 并运行 `python proto_fhs.py` | 先测试 QWZ/Haldane 的 FHS 符号与倒格子基本域 | 首次运行因 `ks` 形状赋值报错；删除无关数组后运行成功：QWZ `C(-3.5)=0, C(-1)=1, C(1)=-1, C(3.5)=0`；Haldane `C(M=1)=1, C(M=4)=0` |
| 6 | 写入 `proto_weyl.py` 并运行 `python proto_weyl.py` | 测试 Weyl 环 `U×U'` 上的直接 Berry 通量 | 得到全 0，与预期 ±1 不符，进入排查 |
| 7 | 写入 `proto_sphere.py` 并运行 | 尝试用小球的 FHS 核对 Weyl 点通量 | 因球面 θ 端点和 kfun 传参问题仍为 0；未作为最终依据 |
| 8 | 写入 `proto_curv.py` 并运行 | 用直接 Berry 曲率公式独立积分 `U×U'` | 得到 L1=+1, L2=-1, L3=+1, L4=-1, L5≈0（L1–L4 约 ±0.9998），确认预期值 |
| 9 | `python -c` 用 N=80,160,320,640 复算 `fhs_torus` | 排查 FHS 是否因分辨率失败 | 仍为 0；排除分辨率问题 |
| 10 | 写入 `proto_fhs_inspect.py` 并运行 | 显式打印 plaquette 相位和 | 得总相位 \(-2\pi\)，对应 \(C=+1\)，说明函数 `fhs_torus` 实现有传参错误 |
| 11 | 读取自己写的 `proto_weyl.py` | 对比 `fhs_torus` 与 `inspect` 的差别 | 发现 `fhs_torus` 把 `kfun(s,t)` 返回的动量 \(\mathbf k\) 直接传给 `lower_state`，漏了先算 \(h_W(\mathbf k)\) |
| 12 | 写入 `proto_debug.py`、`proto_debug2.py` 并运行 | 在相同文件内复现并定位错误 | `proto_debug.py` 仍为 0；`proto_debug2.py` 用 `hW(k)` 得 \(-2\pi\) 总相位、\(C=+1\)，确认修复方式 |
| 13 | 写入 `proto_haldane.py` 并运行 | 由实空间几何数值求解 Haldane NN Dirac 点、质量与手征性 | 找到两个不等价点：\((4\pi/(3\sqrt3),0)\) 与 \((2\pi/(3\sqrt3),2\pi/3)\)；\(h_z(M=0)=+3,-3\)；雅可比行列式符号分别为 \(+,-\) |
| 14 | 写入 `compute.py` | 编写最终机械重算脚本（V1–V5） | 包含 FHS、Dirac 点枚举、Weyl 精确枚举、质量符号和、Wilson 维数等函数 |
| 15 | 运行 `python compute.py` | 生成 `numbers.json` 并打印全部数值表 | 输出 V1 临界 \(u=-2,0,2\)，\(C(-1)=1,C(+1)=-1\)；V2 \(M_c=3,\Delta_K=8,\Delta_{K'}=4,C(1)=1,C(4)=0,\)Hall=2；V3 四点与 \(k^*=(1,-1,1,-1,0)\)；V4 \(1,-1,2,1,0\)；V5 \(3/8,8,1/8,1/8,5,4,2\)；SC1–SC6 全 True |
| 16 | 读取自己生成的 `numbers.json` | 核对 JSON 键名、类型、字符串/整数/分数、自检数组 | 结构与题面 §7.3 一致；关键数字与打印表一致；总计 3131 字节 |
| 17 | 连续运行两次 `python compute.py > /dev/null` 并分别 `sha256` 读取 `numbers.json` | 验证重跑逐字节一致 | 两次 hash 均为 `df4df84c4124f017dd7487b33d0bc6a58046ac22cb1933d34e19416674946eff` |
| 18 | 用 grep 统计 `answer_sheet.md` 自评表标签 | 核对 (D)/(R)/(G)/(F) 计数 | 共 39 行：`**(D)**` 29 行、`**(R)**` 10 行、G/F 0 行；据此把答卷末尾计数从草稿的 30/12 改为 29/10 |
| 19 | 写入 `answer_sheet.md`（主体）并后续修正自评计数 | 按 §7.1 结构完成答卷 | 含 §0 摘要、§1 记号与输入、§2–§7 M1–M6、§8 V1–V5 表、§9 SC1–SC6、§10 代码与复现、§11 自评表、附不确定点 |
| 20 | 写入 `tool_log.md`（本文件） | 完成交付第四件 | 按时间记录全部读取/命令/关键结果 |
| 21 | `ls -la`（仅本次答卷目录）并用 Python 提取 `answer_sheet.md` 的 §0 摘要计数 | 核对四个交付文件与摘要长度 | 四个交付文件均在；发现摘要 LaTeX 字符数过长，改成纯文本后继续压缩到 250 字符以内 |
| 22 | 多次 `python -c` 重新提取 §0 摘要长度 | 确保摘要 ≤250 字 | 最终 `abstract chars: 250`（中文字符 34；另 216 个为希腊字母/数字/标点/符号） |
| 23 | 用 `ops_grep` 统计自评表 `**(D)**`/`**(R)**`/`**(G)**`/`**(F)**` 行数，并据此编辑 `answer_sheet.md` | 修正标签计数并核对诚实性 | D=29、R=10、G=0、F=0（总 39 行）；已把正文计数改为 29/10 |
| 24 | 再次运行 `python compute.py` 两次并比较 sha256 | 最终确认可重复性 | 两次均为 `df4df84c4124f017dd7487b33d0bc6a58046ac22cb1933d34e19416674946eff` |
| 25 | 最终校验：`json.load('numbers.json')`、摘要字符数、`tool_log.md` 首行/末行、再运行 `python compute.py` | 交付前完整性检查 | JSON 可解析且 7 个顶层键齐全；摘要 250 字符；tool_log 首行为 `题面字节数: 54682`、末行为指定的否定声明；compute.py 再次成功 |

## 边界声明

未读取 `notes/`、`grading/`、`papers_txt/`、`papers_pdf/`、其他 `prompts/`、其他 `runs/`；未读取 `_verify/`、`_export/`、`manifest.json`、`METHODOLOGY*` 等任何题目外材料；未调用 `web_search` / `web_fetch` 或任何联网行为。只使用了题面、计算器命令行帮助、本机 Python（numpy/sympy）以及本次答卷目录内自己创建的文件。

未读取 notes/、grading/、papers_txt/、papers_pdf/、其他 prompts/、其他 runs/；未联网。
