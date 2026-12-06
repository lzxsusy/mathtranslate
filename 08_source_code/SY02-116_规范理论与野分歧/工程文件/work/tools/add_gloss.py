# -*- coding: utf-8 -*-
"""追加译手回报的新增术语（去重）。"""
import io
ADD = r"""holonomy	和乐	通行	与 monodromy（单值性）并列时用；见 §2.1
extended monodromy manifolds	扩充单值流形	通行	§2.8 p17
special Lagrangian fibration	特殊拉格朗日纤维化	通行	SYZ 镜像的一半数据；§2.9 p18
complex simple Lie group	复单 Lie 群	通行	
SYZ mirror symmetry	SYZ 镜像对称	通行	Strominger–Yau–Zaslow
abelian solutions	交换解	原文	§1 p2；指分量相互交换、$d\Phi=\Phi^2=0$ 的解，与 §3.2「近似交换结构」不同
leading singularity	最高阶奇点	通行	§1 p2
punctured Riemann surface	去心黎曼面	通行	§1 p2
"""
path = "工程文件/work/glossary.tsv"
lines = io.open(path, encoding="utf-8").read().rstrip("\n").split("\n")
have = set(l.split("\t")[0].strip().lower() for l in lines[1:])
n = 0
for r in ADD.strip("\n").split("\n"):
    en = r.split("\t")[0].strip().lower()
    if en in have:
        continue
    lines.append(r)
    n += 1
io.open(path, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
print("glossary 追加 %d 条，现 %d 条" % (n, len(lines) - 1))
