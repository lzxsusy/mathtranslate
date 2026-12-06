# -*- coding: utf-8 -*-
"""统稿统一化：术语表补录 + 正文口径统一（只改中文散文，不碰数学）。"""
import glob
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "工程文件", "work")
CH = os.path.join(ROOT, "源码", "chunks")

# ---------- 1. 术语表补录 ----------
NEW = [
    ("distinguished boundary condition", "特异边界条件", "自拟（B）", "§4.4 p19 首现；与「特异三角」同一口径，全篇统一，弃「特殊/区分」"),
    ("distinguished surface operator", "特异曲面算子", "自拟（B）", "§5.4 p25"),
    ("periodic scalar", "周期标量", "自拟（B）", "§1 p2；圆上约化的和乐标量"),
    ("nonlocal observable", "非局部可观测量", "自拟（B）", "§1 p2"),
    ("principal bundle", "主丛", "全局表（I）", "§3 p13"),
    ("magnetic charge", "磁荷", "自拟（B）", "§3 p14"),
    ("Hodge star operator", "Hodge 星算子", "自拟（B）", "§3 p14；2 维记 $\\stard$，4 维记 $\\star$"),
    ("superconnection", "超联络", "自拟（B）", "§4.3 p18"),
    ("conormal bundle", "余法丛", "自拟（B）", "§4.2 p17"),
    ("free resolution", "自由消解", "自拟（B）", "§4.3 p18"),
    ("cochain map", "上链映射", "自拟（B）", "§4.3 p18"),
    ("graded manifold", "分次流形", "自拟（B）", "§4.5 p20"),
    ("graded line", "分次直线", "自拟（B）", "$\\CC[2]$ 的说法"),
    ("sheaf of categories", "范畴层", "自拟（B）", "§4.5 p20"),
    ("derived categorical sheaf", "导出范畴层", "自拟（B）", "§4.5 p20"),
    ("stalk", "茎", "自拟（B）", "§4.5 p20"),
    ("collar neighborhood", "领状邻域", "自拟（B）", "§2.2 p6"),
    ("parity reversal", "宇称反转", "自拟（B）", "§2.2 p7"),
    ("invisible defect line", "不可见缺陷线", "自拟（B）", "§2.2 p8"),
    ("quasi-commutative", "拟交换", "自拟（B）", "§2.4 p12；作者对「编织」的通俗说法"),
    ("weight", "权", "全局表（I）", "§2.2 p7"),
    ("boundary-changing line operator", "换边界线算子", "自拟（B）", "§4.5 p20"),
    ("bound state", "束缚态", "自拟（B）", "§4.3 p18"),
    ("purely even", "纯偶", "自拟（B）", "§4.5 p20"),
    ("overdetermined", "超定", "自拟（B）", "§4.3 p17"),
    ("A-brane", "A 膜", "自拟（B）", "§6.4 p33"),
    ("A-type gauge theory", "A 型规范理论", "自拟（B）", "§6.3 p29"),
    ("A-type 2d gauge theory", "A 型二维规范理论", "自拟（B）", "§6.3 p29"),
    ("modified A-model", "修改的 A 模型", "自拟（B）", "§6.3 p29"),
    ("R-current", "R 流", "自拟（B）", "§6.3 p29"),
    ("R-symmetry", "R 对称性", "自拟（B）", "§6.3 p29"),
    ("R-charge", "R 荷", "自拟（B）", "§6.3 p29"),
    ("winding sector", "缠绕扇区", "自拟（B）", "§6.3 p30"),
    ("correlator", "关联函数", "自拟（B）", "§6.3 p30"),
    ("constant mode", "常数模", "自拟（B）", "§6.2 p28"),
    ("Lagrangian submanifold", "Lagrange 子流形", "自拟（B）", "§2.1 p5"),
    ("unitary vector bundle", "酉向量丛", "自拟（B）", "§2.1 p5"),
    ("holomorphic volume form", "全纯体积形式", "自拟（B）", "§2.1 p5"),
    ("marked point", "带标记的点", "自拟（B）", "§2.1 p5"),
    ("categorical level", "范畴层级", "自拟（B）", "§1 p2"),
    ("Wilson loop", "Wilson 圈", "SY02-113（I）", "§6.2 p28"),
    ("junction", "交汇处", "自拟（B）", "§5.3 p24"),
    ("particle-vortex duality", "粒子–涡旋对偶", "自拟（B）", "§6.4 p35"),
]

gp = os.path.join(WORK, "glossary.tsv")
rows = [l for l in open(gp, encoding="utf-8").read().splitlines() if l.strip()]
head, body = rows[0], rows[1:]
have = {l.split("\t")[0].strip().lower() for l in body}
added = 0
for en, zh, basis, note in NEW:
    if en.strip().lower() in have:
        continue
    body.append("\t".join([en, zh, basis, note]))
    added += 1
open(gp, "w", encoding="utf-8", newline="\n").write("\n".join([head] + body) + "\n")
print("glossary: +%d 条，共 %d 条" % (added, len(body)))

# ---------- 2. 正文口径统一（只动中文散文，跳过数学） ----------
SUBS = [
    ("特殊边界条件", "特异边界条件"),
    ("区分边界条件", "特异边界条件"),
    ("超凯勒", "超 Kähler"),
    ("2-cateory", "2-范畴"),
]
NUM = {"4d": "四维", "3d": "三维", "2d": "二维", "1d": "一维"}


def split_math(s):
    """把字符串切成 [(is_math, text)]，识别 $..$、$$..$$、\\(..\\)、\\[..\\] 与数学环境。"""
    pat = re.compile(
        r"(\$\$.+?\$\$"
        r"|(?<!\$)\$(?!\$).+?(?<!\$)\$(?!\$)"
        r"|\\\(.+?\\\)"
        r"|\\\[.+?\\\]"
        r"|\\begin\{(equation\*?|align\*?|gather\*?|eqnarray\*?|multline\*?|split|pmatrix|matrix|array)\}.*?\\end\{\2\})",
        re.S,
    )
    out, pos = [], 0
    for m in pat.finditer(s):
        if m.start() > pos:
            out.append((False, s[pos:m.start()]))
        out.append((True, m.group(0)))
        pos = m.end()
    if pos < len(s):
        out.append((False, s[pos:]))
    return out


stats = {}
for f in sorted(glob.glob(os.path.join(CH, "*.tex"))):
    s = open(f, encoding="utf-8").read()
    pieces = split_math(s)
    n_sub = n_num = 0
    new = []
    for is_math, txt in pieces:
        if is_math:
            new.append(txt)
            continue
        for a, b in SUBS:
            if a in txt:
                n_sub += txt.count(a)
                txt = txt.replace(a, b)
        for a, b in NUM.items():
            pat = re.compile(r"(?<![A-Za-z0-9$\\])" + a + r"(?![A-Za-z0-9])")
            n_num += len(pat.findall(txt))
            txt = pat.sub(b, txt)
        new.append(txt)
    out = "".join(new)
    if out != s:
        open(f, "w", encoding="utf-8", newline="\n").write(out)
    stats[os.path.basename(f)] = (n_sub, n_num)
for k, v in stats.items():
    print("  %-8s 术语替换 %d，数字单位 %d" % (k, v[0], v[1]))
