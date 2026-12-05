# -*- coding: utf-8 -*-
"""逐块自查：原文 work/orig/<id>.tex  vs  译文 源码/chunks/<id>.tex

检查项：
  1. 环境 begin/end 名称多重集与配对
  2. \\label / \\ref / \\eqref / \\pageref / \\cite 序列
  3. 数学片段多重集（$...$、$$...$$、\\[...\\]、\\(...\\)、equation/align/gather/multline/eqnarray/tikzcd 环境体）
  4. 汉字数、\\zhnote 条数（2–3）
  5. 汉字间半角标点
  6. 残留 TODO/待补/待核/XXX/???
用法: python check_chunk.py a01 [a02 ...]   或   python check_chunk.py --all
"""
import io
import os
import re
import sys
from collections import Counter

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ORIG = os.path.join(ROOT, "工程文件", "work", "orig")
TRANS = os.path.join(ROOT, "源码", "chunks")

MATH_ENVS = ("equation", "equation*", "align", "align*", "gather", "gather*",
             "multline", "multline*", "eqnarray", "eqnarray*", "tikzcd", "tikzcd*",
             "displaymath", "math")


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def env_seq(text: str):
    begins = [norm(m) for m in re.findall(r"\\begin\{([^}]*)\}", text)]
    ends = [norm(m) for m in re.findall(r"\\end\{([^}]*)\}", text)]
    return begins, ends


def paper_ids(cid: str):
    letter = cid[0]
    return sorted(f[:-4] for f in os.listdir(ORIG)
                  if re.match(r"^%s\d\d\.tex$" % letter, f) and f[:3] not in ("a00", "b00"))


def boundary_info(cid: str, base_dir: str):
    """按本篇顺序拼接各块，求本块「开头承接的未闭合环境」与「块尾外泄的环境」。

    返回 (inherited, leaked, balanced, complete)：balanced 指拼接后栈为空；
    complete 指本篇各块文件都存在（缺后块时无法判断外泄）。
    """
    ids = paper_ids(cid)
    stack = []
    inherited, leaked = [], []
    complete = True
    for c in ids:
        p = os.path.join(base_dir, c + ".tex")
        if not os.path.exists(p):
            complete = False
            continue
        text = io.open(p, encoding="utf-8").read()
        toks = [(m.group(1), norm(m.group(2)))
                for m in re.finditer(r"\\(begin|end)\{([^}]+)\}", text)]
        if c == cid:
            inherited = [n for (n, ch) in stack]
        for kind, name in toks:
            if kind == "begin":
                stack.append((name, c))
            else:
                for i in range(len(stack) - 1, -1, -1):
                    if stack[i][0] == name:
                        del stack[i]
                        break
        if c == cid:
            leaked = [n for (n, ch) in stack if ch == c]
    return inherited, leaked, (len(stack) == 0), complete


def own_leftover(text: str):
    """只看本文件（从空栈起）仍未闭合的环境名多重集。"""
    stack = []
    for m in re.finditer(r"\\(begin|end)\{([^}]+)\}", text):
        kind, name = m.group(1), norm(m.group(2))
        if kind == "begin":
            stack.append(name)
        else:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i] == name:
                    del stack[i]
                    break
    return Counter(stack)


def env_bodies(text: str, name: str):
    """取指定环境体（非贪婪，支持同名嵌套一层以上的常见情形）。"""
    out = []
    pat = re.compile(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (re.escape(name), re.escape(name)), re.S)
    for m in pat.finditer(text):
        out.append(norm(m.group(1)))
    return out


def math_segments(text: str):
    segs = []
    # 环境体
    for name in MATH_ENVS:
        segs += env_bodies(text, name)
    # 去掉环境体后再扫行内/行间公式，避免重复
    stripped = text
    for name in MATH_ENVS:
        stripped = re.sub(r"\\begin\{%s\}.*?\\end\{%s\}" % (re.escape(name), re.escape(name)),
                          " ", stripped, flags=re.S)
    # \[...\]
    for m in re.finditer(r"\\\[(.*?)\\\]", stripped, re.S):
        segs.append(norm(m.group(1)))
    # \(...\)
    for m in re.finditer(r"\\\((.*?)\\\)", stripped, re.S):
        segs.append(norm(m.group(1)))
    # $$...$$
    tmp = re.sub(r"\$\$(.*?)\$\$", lambda m: (segs.append(norm(m.group(1))) or " "), stripped, flags=re.S)
    # $...$（排除 \$）
    for m in re.finditer(r"(?<!\\)\$(?!\$)(.*?)(?<!\\)\$", tmp, re.S):
        segs.append(norm(m.group(1)))
    return Counter(segs)


def refs(text: str):
    out = []
    for pat in (r"\\label\{([^}]*)\}", r"\\eqref\{([^}]*)\}", r"\\pageref\{([^}]*)\}",
                r"\\ref\{([^}]*)\}", r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}"):
        out.append((pat, Counter(norm(x) for x in re.findall(pat, text))))
    return out


def cjk_count(text: str) -> int:
    return len(re.findall(r"[\u3400-\u4dbf\u4e00-\u9fff]", text))


def main():
    ids = sys.argv[1:]
    if not ids or ids == ["--all"]:
        ids = sorted(f[:-4] for f in os.listdir(TRANS) if re.match(r"^[ab]\d\d\.tex$", f) and f[:3] not in ("a00", "b00"))
    bad_total = 0
    for cid in ids:
        op = os.path.join(ORIG, cid + ".tex")
        tp = os.path.join(TRANS, cid + ".tex")
        print("=" * 60)
        print(f"[{cid}]")
        if not os.path.exists(op):
            print(f"  ✗ 缺原文 {op}")
            bad_total += 1
            continue
        if not os.path.exists(tp):
            print(f"  ✗ 缺译文 {tp}")
            bad_total += 1
            continue
        o = io.open(op, encoding="utf-8").read()
        t = io.open(tp, encoding="utf-8").read()
        bad = []
        # 1 环境
        ob, oe = env_seq(o)
        tb, te = env_seq(t)
        if Counter(ob) != Counter(tb):
            bad.append(f"begin 环境不同: 原文 {Counter(ob)} / 译文 {Counter(tb)}")
        if Counter(oe) != Counter(te):
            bad.append(f"end 环境不同: 原文 {Counter(oe)} / 译文 {Counter(te)}")
        inh_o, leak_o, balanced_o, complete_o = boundary_info(cid, ORIG)
        leftover_t = own_leftover(t)
        if Counter(ob) - Counter(oe) != Counter(leak_o) - Counter(inh_o):
            bad.append("切块边界与原文环境不符（本块 begin/end 差与相邻块不衔接）")
        if leftover_t != Counter(leak_o):
            bad.append(f"译文块尾未闭合环境 {dict(leftover_t)} 与原文应外泄 {dict(Counter(leak_o))} 不符")
        for nm in sorted(set(inh_o)):
            if Counter(oe)[nm] < 1:
                bad.append(f"译文缺承接上块的 \\end{{{nm}}}")
        if complete_o and not balanced_o:
            bad.append("原文全篇环境拼接后仍不配平")
        if inh_o or leak_o:
            print(f"  跨块环境：承接 {sorted(inh_o)}；外泄 {sorted(leak_o)}")
        # 2 label/ref/cite
        for pat, oc in refs(o):
            tc = dict(refs(t))[pat]
            if oc != tc:
                only_o = oc - tc
                only_t = tc - oc
                bad.append(f"{pat} 不一致；原文多 {dict(only_o)}，译文多 {dict(only_t)}")
        # 3 数学
        om = math_segments(o)
        tm = math_segments(t)
        if om != tm:
            miss = om - tm
            extra = tm - om
            bad.append(f"数学片段不一致：原文 {sum(om.values())} 段 / 译文 {sum(tm.values())} 段；"
                       f"缺 {list(miss)[:3]}；多 {list(extra)[:3]}")
        # 4 zhnote / 汉字
        nz = len(re.findall(r"\\zhnote\{", t))
        if nz < 2 or nz > 3:
            bad.append(f"\\zhnote 条数 {nz}（要求 2–3）")
        zh = cjk_count(t)
        if zh < 50:
            bad.append(f"汉字数偏少：{zh}")
        # 5 半角标点
        half = re.findall(r"[\u4e00-\u9fff][,;:!?][\u4e00-\u9fff]", t)
        if half:
            bad.append(f"汉字间半角标点 {len(half)} 处：{half[:5]}")
        # 6 残留
        left = re.findall(r"TODO|FIXME|待补|待核|XXX|\?\?\?", t)
        if left:
            bad.append(f"残留占位 {left[:5]}")
        # 统计
        print(f"  原文 {len(o.splitlines())} 行 / 译文 {len(t.splitlines())} 行；汉字 {zh}；\\zhnote {nz}；"
              f"数学段 {sum(tm.values())}；label {len(re.findall(r'\\\\label', t))}")
        if bad:
            bad_total += 1
            for b in bad:
                print("  ✗ " + b)
        else:
            print("  ✓ 通过")
    print("=" * 60)
    print("全部通过" if bad_total == 0 else f"{bad_total} 块未通过")
    return 1 if bad_total else 0


if __name__ == "__main__":
    sys.exit(main())
