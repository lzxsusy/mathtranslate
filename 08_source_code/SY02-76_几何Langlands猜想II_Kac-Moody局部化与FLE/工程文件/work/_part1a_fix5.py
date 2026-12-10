# -*- coding: utf-8 -*-
import io
P = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE\源码\chunks\ch05.tex"
with io.open(P, "r", encoding="utf-8", newline="") as f:
    s = f.read()
old = r"""glossary.tsv 未收 factorization 条。工程内 ch01、ch02 作「分解」，ch03、ch04、ch06 作「分解」；本节与相邻的 ch04、ch06 保持一致，统一作「分解」，与之配套的 chiral 仍按 ch01 旧译作「手性」。[译者按（无外部依据）]"""
new = r"""glossary.tsv 未收 factorization 条；全书的译法以 definitions.tsv 的「分解范畴 / 分解代数」为准，统一作「分解」，与之配套的 chiral 按 ch01 旧译作「手性」。[译者按（无外部依据）]"""
print("hit:", s.count(old))
s = s.replace(old, new)
with io.open(P, "w", encoding="utf-8", newline="") as f:
    f.write(s)
