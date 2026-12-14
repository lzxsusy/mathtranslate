# tool_log.md — sy0363_scft_orbifold (blind solver)

**读到的题面文件字节数：41426 字节**（`\prompts\sy0363_scft_orbifold\PROMPT.md`）。

**只读文件声明**：全程只读取了题面 `PROMPT.md`（两次分页：1–525 行、526–602 行）和本工作目录内自己创建的文件；未读取 `sandbox_batch\notes\`、`grading\`、`papers_txt\`、`papers_pdf\`、`runs\` 其他目录、任何论文/中译稿；未调用 `web_search`/`web_fetch`；未联网。题面允许的 `sw_calc.py` 本次未调用（标准库 Python 足够；未打开该文件）。

## 读取 / 命令记录（按时间顺序）

1. `stat -c '%s' "C:/.../PROMPT.md" && mkdir -p "C:/.../runs/sy0363_scft_orbifold" && pwd`
   - 输出题面字节数 **41426**；工作目录确认 `/c/Users/admin/Desktop/sandbox_batch/runs/sy0363_scft_orbifold`；exit 0。
2. `ops_inspect_local_file PROMPT.md offset=1 limit=2000`
   - 读取题面第 1–525 行（显示 525 项，截断；注明总 602 行，省略 77 行）。
3. `ops_inspect_local_file PROMPT.md offset=526 limit=200`
   - 读取题面第 526–602 行（完整，602 行）；确认 §6 V1–V6、§7 JSON 结构、§8 自评表。
4. `write tool_log.md`（初始版）。
5. `write explore.py`（第一版 blowup BFS 草稿）。
6. `python explore.py` → 探索 24/42/224 最小解消草稿；225 无解（当时允许块集不全）。
7. `write explore.py`（第二版：允许任意 `−2` 链块）。
8. `python explore.py` → 运行超 120s 转后台 `bash-ea3161667dff48f5`；后 `job_kill` 停止。
9. `write search225.py`。
10. `timeout 100 python search225.py` → 长度≤10 无解（exit 0）。
11. `write enumerate_res.py`。
12. `timeout 100 python enumerate_res.py 24 && timeout 100 python enumerate_res.py 225`
    - 输出 `24 → (3,1,5)` 吹起 1 次；`225` 长度≤12 无解。
13. `timeout 100 python enumerate_res.py 224 && timeout 100 python enumerate_res.py 42`
    - `224 → (3,1,5,1,3,1,6)`（在旧的整块嵌入假设下）；`42 → (5,1,3)`。
14. `write bfs2.py`（允许长 `−2` 尾 NHC 块的 BFS）。
15. `timeout 100 python bfs2.py 225 11; timeout 100 python bfs2.py 225 13`
    - 状态数 35072 / 452388，均无解。
16. `timeout 110 python bfs2.py 225 14` → 状态 1641028，无解（说明此前相容规则不对）。
17. `python - <<EOF ...`（检查 225 近似一致态中失败的粘合对）
    - 失败对集中在 `(32,6),(32,5),(32,7),(32,8),(4,6),(4,5),...`；促使重新检查 F-理论 `−1` 粘合的“相邻端曲线代数”规则。
18. `timeout 110 python - <<EOF ... enumerate_res.search((2,2,5),14)`
    - 27.1s，无解（旧规则）。
19. `write bfs3.py`（改为检查每条 `−1` 两侧**相邻曲线**的规范代数，`block_info` 给出每块左右端代数；`EMBED` 极大子群表）。
20. `timeout 100 python bfs3.py 24 42 224`
    - 输出：`24 → (3,1,5)` 1 次；`42 → (5,1,3)` 1 次；`224 → (2,3,1,5)` 1 次（均为最小；225 此前单独跑）。
21. `timeout 100 python bfs3.py 225`
    - 输出 `225 → (2,3,2,1,7)`，2 次吹起，唯一最小（首吹 `(2,3,1,6)` 的 `g2⊕e6` 不嵌，二吹 `(2,3,2,1,7)` 的 `su2⊕e7` 嵌入）。
22. `python - <<EOF ...`（用 `Fraction` 连分数 + Bareiss 行列式算 V1/V2/全部 18 离群点/32,322,232/7A3,7A7）
    - 关键数字：V1a `p203,q121,det203,ord203`；V1b `p168,q139,det168,ord6`；`83:23,3,23,23`；`22422:24,17,24,4`；`25222:30,17,30,5`；`222242222:60,49,60,6`；平凡离群点 `12,82222,22422,222242222`（4 个）；`232:8,5,ord4` 唯一多曲线平凡；`7A3:156,25,ord6`、`7A7:300,49,ord6`。
23. `python - <<EOF ...`（核对 SC3：`det(13131)=0`；V4 三个 D 图 `det=4p`；`7A_N N=0..5` 线性；`A_N N=1..4`）
    - 输出 `det13131=0`；`D(2|2,2,2,4):det12,p3,q13`；`D(2|2,3,2):12,3,8`；`D(2|2,3):8,2,5`；`7A_N: p=48+36N,q=7+6N`；`A_N: p=N+1,q=N,det=N+1`。
24. `write compute.py`（仅标准库；输入链/图数据；输出 V1–V6 + self_checks，并写 `numbers.json`）。
25. `python compute.py` → 成功（exit 0），生成 `numbers.json`；打印全部表；SC1–SC6 全 `pass: true`。
26. `ops_inspect_local_file numbers.json offset=60 limit=60` → 确认 UTF-8 `⊕` 正常（`g2 ⊕ su(2)`、`su(2) ⊕ so(7) ⊕ su(2)`）与 V3/V4/V5 值。
27. `python - <<EOF ...`（json 加载核对键数）
    - 顶层键 8，递归键 total **118**；V1/V3 值核对无误。
28. `write answer_sheet.md`（完整答卷：M1–M6 四段、O1–O7、V1–V6、SC1–SC6、自评表）。
29. `write tool_log.md`（本文件，更新）。
30. `rm -f explore.py search225.py enumerate_res.py bfs2.py bfs3.py build_res.py && rm -rf __pycache__ && ls -l`
    - 清理自建临时探索脚本；目录内只保留四个交付物：`answer_sheet.md` (27382 B)、`compute.py` (15810 B)、`numbers.json` (3519 B)、`tool_log.md` (5718 B)；exit 0。
31. `edit tool_log.md`（补记第 30 条）。

## 关键结果摘要（均来自上述命令输出）

- 题面字节数：**41426**。
- V1：a `(203,121,203,203)`；b `(168,139,168,6)`。
- V2：`83=(23,3,23,23,否)`；`22422=(24,17,24,4,是)`；`25222=(30,17,30,5,否)`；`222242222=(60,49,60,6,是)`。
- V3：`24→315 [su(3),f4]`；`42→513 [f4,su(3)]`；`224→2315 [g2⊕su(2),f4]`；`225→23217 [su(2)⊕so(7)⊕su(2),e7]`。
- V4：`D5_24=(3,13,det12)`；`D4_32=(3,8,det12)`；`D3_23=(2,5,det8)`；闭式 `3/(3N−2)`、`3/(3N−4)`、`2/(2N−1)`。
- V5：alpha6, beta6, gamma2, ordered36, physical21, outliers18, D_outliers0, trivial outliers4, multi trivial1（`232`）。
- V6：isolated trivial `{3,4,6,8,12}` = 5/7；`7A: p=36N+48, q=6N+7`；`N=3 (156,25,156,6)`；`N=7 (300,49,300,6)`。
- SC1–SC6：全部通过；SC1 初设 D 型 `det=p` 差 4 倍，改为 Schur 补得 `det=4p`；SC4 初用整块代数导致 225 无解，改为相邻端曲线代数后 `2316` 失败、`23217` 通过。
- 题面疑点：V1(a) 的块 `24222`,`22322` 不在 §1.4 α/β 名单；按题面显式链定义计算。
