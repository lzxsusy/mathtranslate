# -*- coding: utf-8 -*-
"""把 s07_sec5a.tex 末尾的方框（本节要点 + 两条译注）搬到 s08_sec5b.tex 的末尾，
因为 §5 在 p55 之后仍由 s08 续写，方框应落在全节真正结束处（p58）。"""
import io, os, re

SEC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "源码", "sections")
p7 = os.path.join(SEC, "s07_sec5a.tex")
p8 = os.path.join(SEC, "s08_sec5b.tex")

s7 = io.open(p7, encoding="utf-8").read()
s8 = io.open(p8, encoding="utf-8").read()

i = s7.index("\\begin{keytakeaways}")
block = s7[i:].rstrip("\n")
assert "\\end{yizhu}" in block
# 切出 items 与 yizhu
k0 = block.index("\\begin{keytakeaways}")
k1 = block.index("\\end{keytakeaways}")
kbody = block[k0:k1].split("\\begin{keytakeaways}", 1)[1].strip("\n")
ybody = block[k1 + len("\\end{keytakeaways}"):].strip("\n")

# 1) items 并入 s08 的 keytakeaways
anchor = "\\end{keytakeaways}"
j = s8.index(anchor)
s8 = s8[:j] + kbody.rstrip("\n") + "\n" + s8[j:]
# 2) yizhu 追加到 s08 最后一个 \end{yizhu} 之后
last = s8.rindex("\\end{yizhu}") + len("\\end{yizhu}")
s8 = s8[:last] + "\n\n" + ybody + s8[last:]

# 3) 从 s07 删除
s7 = s7[:i].rstrip("\n") + "\n"
io.open(p7, "w", encoding="utf-8", newline="\n").write(s7)
io.open(p8, "w", encoding="utf-8", newline="\n").write(s8)
print("moved: %d chars" % len(block))
print("s07 keytakeaways:", s7.count("\\begin{keytakeaways}"), "end:", s7.count("\\end{keytakeaways}"))
print("s08 keytakeaways:", s8.count("\\begin{keytakeaways}"), "yizhu:", s8.count("\\begin{yizhu}"))
