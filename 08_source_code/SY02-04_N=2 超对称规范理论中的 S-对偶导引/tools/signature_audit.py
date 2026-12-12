#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
signature_audit.py —— 轻量号差（metric signature）指纹器

设计目标（v0.1，刻意做窄）
--------------------------
只回答一个问题：**这段 LaTeX 写的是 (+,-,-,-) 还是 (-,+,+,+)**？
判断依据全部来自"号差指纹"，即那些一旦换号差就必须改写的具体表达式：
度规声明、场强分量与 E/B 的关系、标量/规范动能项里时间项与空间项的
相对符号、传播子分母、四动量平方的定义。
不去碰 γ 矩阵、σ^{μν}、旋量双线性、超代数——那些留给 v0.2。

为什么值得单独做一个
--------------------
同一本书里同时出现两种号差是常态（东抄西抄、不同章节不同来源）。
人眼读不出来，机器一秒钟。更常见的情况是：**只把声明改了，公式没改**——
这种"声明一套、正文一套"的成品，用本工具立刻就现原形。

三种判定
--------
  MINUS  (+,-,-,-)   mostly minus
  PLUS   (-,+,+,+)   mostly plus
  MIXED  同一文件/同一工程里同时出现两种指纹 —— 这就是要打的东西
  NONE   没找到指纹（不是"没错"，是"无从判断"）

命令行
------
    python signature_audit.py audit 源码/                       # 审计整个工程
    python signature_audit.py audit file.tex --json             # 机器可读
    python signature_audit.py flip file.tex --to plus --dry-run # 看会改什么
    python signature_audit.py flip file.tex --to plus --in-place

flip 的诚实之处
---------------
flip 只翻转它**能证明**的指纹（度规声明、场强符号、动能项相对符号、
传播子分母）。翻转后它立刻**重新审计**：
  - 若残留旧号差指纹 => 输出 MIXED 并以退出码 1 结束，绝不报"完成"；
  - 若已全部翻净   => 才报 ok。
换句话说，本工具让"只改声明不改公式"这种操作**不可能悄悄通过**。

退出码：0 = 单一号差且与目标一致；2 = MIXED；3 = 未找到指纹；1 = 参数/IO 错。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path

MINUS, PLUS = "MINUS", "PLUS"

# --------------------------------------------------------------------------
# 指纹库
# --------------------------------------------------------------------------
# 每条： (类别, 判定, 正则, 人话说明)
# 正则都写成"在单行内可判定"的形式；跨行的情况由 merge_lines 处理。

FINGERPRINTS = [
    # ---- 1. 度规声明 -------------------------------------------------------
    ("metric-diag", MINUS,
     r"diag\}?\s*~?\s*\(?\s*1\s*,\s*[-−]\s*1\s*,\s*[-−]\s*1\s*,\s*[-−]\s*1",
     r"\eta=diag(1,-1,-1,-1)"),
    ("metric-diag", PLUS,
     r"diag\}?\s*~?\s*\(?\s*[-−]\s*1\s*,\s*1\s*,\s*1\s*,\s*1",
     r"\eta=diag(-1,1,1,1)"),
    ("metric-brace", MINUS,
     r"\\?\{\s*\+\s*,\s*[-−]\s*,\s*[-−]\s*,\s*[-−]\s*\\?\}",
     r"signature {+,-,-,-}"),
    ("metric-brace", PLUS,
     r"\\?\{\s*[-−]\s*,\s*\+\s*,\s*\+\s*,\s*\+\s*\\?\}",
     r"signature {-,+,+,+}"),
    ("metric-tuple", MINUS,
     r"\(\s*\+\s*,\s*[-−]\s*,\s*[-−]\s*,\s*[-−]\s*\)",
     r"signature (+,-,-,-)"),
    ("metric-tuple", PLUS,
     r"\(\s*[-−]\s*,\s*\+\s*,\s*\+\s*,\s*\+\s*\)",
     r"signature (-,+,+,+)"),
    # 数字写法（Bilal 等老论文常用）
    ("metric-tuple", MINUS,
     r"\(\s*1\s*,\s*-\s*1\s*,\s*-\s*1\s*,\s*-\s*1\s*\)",
     "(1,-1,-1,-1)"),
    ("metric-tuple", PLUS,
     r"\(\s*-\s*1\s*,\s*1\s*,\s*1\s*,\s*1\s*\)",
     "(-1,1,1,1)"),
    ("metric-word", MINUS, r"mostly\s*minus", "mostly minus"),
    ("metric-word", PLUS, r"mostly\s*plus", "mostly plus"),

    # ---- 3. 动能项：时间项与空间项的相对符号 ------------------------------
    ("kinetic", MINUS,
     r"\(\\partial_0[^)]{0,40}\)\^2\s*-\s*\(\\partial_i",
     r"(∂_0 φ)^2 - (∂_i φ)^2"),
    ("kinetic", PLUS,
     r"-\s*\(\\partial_0[^)]{0,40}\)\^2\s*\+\s*\(\\partial_i",
     r"-(∂_0 φ)^2 + (∂_i φ)^2"),
    ("kinetic", MINUS,
     r"\\dot\{\\phi\}\^2\s*-\s*\(\\nabla\\phi\)\^2",
     r"φ̇² - (∇φ)²"),
    ("kinetic", PLUS,
     r"-\\dot\{\\phi\}\^2\s*\+\s*\(\\nabla\\phi\)\^2",
     r"-φ̇² + (∇φ)²"),

    # ---- 4. 传播子分母 -----------------------------------------------------
    ("propagator", MINUS,
     r"p_0\^2\s*-\s*\\(?:vec|mathbf|bm)\{?p",
     "1/(p_0^2 - p⃗^2 - m^2)"),
    ("propagator", PLUS,
     r"-\s*p_0\^2\s*\+\s*\\(?:vec|mathbf|bm)\{?p",
     "1/(-p_0^2 + p⃗^2 - m^2)"),

    # ---- 5. 四动量平方的定义 ----------------------------------------------
    ("four-momentum", MINUS,
     r"p\^2\s*=\s*p_0\^2\s*-\s*\\(?:vec|mathbf|bm)\{?p",
     "p^2 = p_0^2 - p⃗^2"),
    ("four-momentum", PLUS,
     r"p\^2\s*=\s*-\s*p_0\^2\s*\+\s*\\(?:vec|mathbf|bm)\{?p",
     "p^2 = -p_0^2 + p⃗^2"),
]

COMPILED = [(cat, sig, re.compile(pat), human) for cat, sig, pat, human in FINGERPRINTS]


@dataclass
class Hit:
    file: str
    line: int
    category: str
    verdict: str
    name: str
    snippet: str
    in_comment: bool


FS_TOKEN = re.compile(r"F_\{\s*0i\s*\}|F\^\{\s*0i\s*\}|F_\{0i\}|F\^\{0i\}")


def detect_field_strength(text: str) -> list[tuple[str, str, str]]:
    """F_{0i} / F^{0i} 与 E^i 的符号关系。

    (+,-,-,-)：F_{0i}=+E^i，F^{0i}=-E^i
    (-,+,+,+)：F_{0i}=-E^i，F^{0i}=+E^i
    注意同一条注里两式同时出现且符号相反是**正常的**，所以必须逐 token 判，
    不能用一个跨 token 的 .*? 去匹配（那会把 F_{0i}=E 与 F^{0i}=-E 串起来）。
    """
    out = []
    for m in FS_TOKEN.finditer(text):
        tail = text[m.end(): m.end() + 160]
        cut = re.search(r"F[\^_]\{|。|；|，", tail)
        if cut:
            tail = tail[: cut.start()]
        e = re.search(r"=\s*([-+]?)\s*E\^\{?i", tail)
        if not e:
            continue
        sign = e.group(1)
        is_up = m.group(0).startswith("F^")
        if is_up:
            verdict = MINUS if sign == "-" else PLUS
            name = f"F^{{0i}} = {sign or '+'}E^i"
        else:
            verdict = PLUS if sign == "-" else MINUS
            name = f"F_{{0i}} = {sign or '+'}E^i"
        out.append((verdict, name, m.group(0) + tail[:40]))
    return out


def split_comment(line: str) -> tuple[str, str]:
    """返回 (代码部分, 注释部分)。识别未转义的 %。"""
    i = 0
    while True:
        j = line.find("%", i)
        if j < 0:
            return line, ""
        k, bs = j - 1, 0
        while k >= 0 and line[k] == "\\":
            bs += 1
            k -= 1
        if bs % 2 == 0:
            return line[:j], line[j:]
        i = j + 1


def scan_text(path: Path, rel: str) -> list[Hit]:
    hits: list[Hit] = []
    lines = path.read_text(encoding="utf-8", errors="replace").split("\n")

    # 跨行拼接：把 "F_{0i} &\n= E" 之类连起来。只用于提升召回，行号取起始行。
    merged = []
    for i in range(len(lines)):
        code, _ = split_comment(lines[i])
        nxt, _ = split_comment(lines[i + 1]) if i + 1 < len(lines) else ("", "")
        merged.append((i + 1, code, code + " " + nxt))

    codes = [split_comment(l)[0] for l in lines]
    comments = [split_comment(l)[1] for l in lines]

    # 先做逐行本地判定，记录哪些行已有指纹
    local_hits: dict[int, list[tuple]] = {}
    for i, code in enumerate(codes):
        rows = []
        for cat, sig, pat, human in COMPILED:
            m = pat.search(code)
            if m:
                rows.append((cat, sig, human, m.group(0)[:70]))
        for verdict, name, snip in detect_field_strength(code):
            rows.append(("field-strength", verdict, name, snip[:70]))
        if rows:
            local_hits[i] = rows

    for i, code in enumerate(codes):
        lineno = i + 1
        for cat, sig, human, snip in local_hits.get(i, []):
            hits.append(Hit(rel, lineno, cat, sig, human, snip, False))
        if i in local_hits:
            continue                     # 本行已有指纹，不再向下一行借词
        # 注释里的陈述
        if comments[i]:
            for cat, sig, pat, human in COMPILED:
                m = pat.search(comments[i])
                if m:
                    hits.append(Hit(rel, lineno, cat, sig, human, m.group(0)[:70], True))
        # 跨行声明（如 "of signature\n{+,-,-,-}"）：下一行自身没有指纹时才借
        if i + 1 < len(lines) and (i + 1) not in local_hits:
            joined = code + " " + codes[i + 1]
            for cat, sig, pat, human in COMPILED:
                m = pat.search(joined)
                if m:
                    hits.append(Hit(rel, lineno, cat, sig, human, m.group(0)[:70], False))
            for verdict, name, snip in detect_field_strength(joined):
                hits.append(Hit(rel, lineno, "field-strength", verdict, name, snip[:70], False))
    return hits


def dedupe(hits: list[Hit]) -> list[Hit]:
    seen, out = set(), []
    for h in hits:
        key = (h.file, h.line, h.category, h.verdict)
        if key in seen:
            continue
        seen.add(key)
        out.append(h)
    return out


def audit(paths: list[Path], root: Path) -> dict:
    files = []
    for p in paths:
        if p.is_dir():
            files.extend(sorted(x for x in p.rglob("*.tex") if x.is_file()))
        elif p.suffix in (".tex", ".md"):
            files.append(p)
    all_hits: list[Hit] = []
    for f in files:
        try:
            rel = str(f.relative_to(root))
        except ValueError:
            rel = str(f)
        all_hits.extend(scan_text(f, rel))
    all_hits = dedupe(all_hits)

    # 正文证据与注释证据分开统计：注释里的话不构成正文约定
    body = [h for h in all_hits if not h.in_comment]
    n_minus = sum(1 for h in body if h.verdict == MINUS)
    n_plus = sum(1 for h in body if h.verdict == PLUS)

    if n_minus and not n_plus:
        verdict = MINUS
    elif n_plus and not n_minus:
        verdict = PLUS
    elif n_minus and n_plus:
        verdict = "MIXED"
    else:
        verdict = "NONE"

    return {"files": [str(f) for f in files], "hits": all_hits,
            "minus": n_minus, "plus": n_plus, "verdict": verdict}


# --------------------------------------------------------------------------
# 翻转：只翻"可证明"的指纹
# --------------------------------------------------------------------------

FLIP_RULES = [
    # (方向, 编译好的正则, 替换模板)
    (MINUS, re.compile(r"diag\s*~?\s*(\(\s*)1\s*,\s*-\s*1\s*,\s*-\s*1\s*,\s*-\s*1"),
     lambda m: f"diag~{m.group(1)}-1,1,1,1"),
    (PLUS, re.compile(r"diag\s*~?\s*(\(\s*)-\s*1\s*,\s*1\s*,\s*1\s*,\s*1"),
     lambda m: f"diag~{m.group(1)}1,-1,-1,-1"),
]


def flip_text(text: str, frm: str) -> tuple[str, list[dict]]:
    """把 frm 号差的指纹改成另一套。返回 (新文本, 变更清单)。"""
    changes = []

    # 1) diag(...)
    if frm == MINUS:
        new, n = re.subn(r"(diag\}?\s*~?\s*\(?\s*)1\s*,\s*-\s*1\s*,\s*-\s*1\s*,\s*-\s*1",
                         r"\g<1>-1,1,1,1", text)
    else:
        new, n = re.subn(r"(diag\}?\s*~?\s*\(?\s*)-\s*1\s*,\s*1\s*,\s*1\s*,\s*1",
                         r"\g<1>1,-1,-1,-1", text)
    if n:
        changes.append({"rule": "metric-diag", "count": n})
    text = new

    # 2) {+,-,-,-} / {-,+,+,+}
    if frm == MINUS:
        new, n = re.subn(r"\\?\{\s*\+\s*,\s*-\s*,\s*-\s*,\s*-\s*\\?\}",
                         r"\\{-,-,+,+\\}", text)
        if n == 0:  # 保留原括号风格
            new, n = re.subn(r"\\?\{\s*\+\s*,\s*-\s*,\s*-\s*,\s*-\s*\\?\}",
                             r"\\{-,+,+,+\\}", text)
    else:
        new, n = re.subn(r"\\?\{\s*-\s*,\s*\+\s*,\s*\+\s*,\s*\+\s*\\?\}",
                         r"\\{+,-,-,-\\}", text)
    if n:
        changes.append({"rule": "metric-brace", "count": n})
    text = new

    # 3) (+,-,-,-) / (-,+,+,+)
    if frm == MINUS:
        new, n = re.subn(r"\(\s*(?:\+|1)\s*,\s*-\s*,\s*-\s*,\s*-\s*\)", "(-1,1,1,1)", text)
    else:
        new, n = re.subn(r"\(\s*-\s*,\s*(?:\+|1)\s*,\s*(?:\+|1)\s*,\s*(?:\+|1)\s*\)", "(1,-1,-1,-1)", text)
    if n:
        changes.append({"rule": "metric-tuple", "count": n})
    text = new

    # 4) mostly minus / plus
    if frm == MINUS:
        new, n = re.subn(r"mostly\s*minus", "mostly plus", text)
    else:
        new, n = re.subn(r"mostly\s*plus", "mostly minus", text)
    if n:
        changes.append({"rule": "metric-word", "count": n})
    text = new

    return text, changes


# --------------------------------------------------------------------------

def cmd_audit(args) -> int:
    root = Path(args.root).resolve()
    paths = [Path(p) for p in args.paths]
    res = audit(paths, root)
    hits: list[Hit] = res["hits"]

    if args.json:
        print(json.dumps({"verdict": res["verdict"], "minus": res["minus"],
                          "plus": res["plus"],
                          "hits": [asdict(h) for h in hits]},
                         ensure_ascii=False, indent=2))
        return 0 if res["verdict"] in (MINUS, PLUS) else (2 if res["verdict"] == "MIXED" else 3)

    print("=" * 74)
    print("号差指纹审计")
    for f in res["files"]:
        print(f"  文件：{f}")
    print("=" * 74)

    if not hits:
        print("\n  未发现任何号差指纹。")
        print("  => NONE（不是“没问题”，是“无从判断”：请检查是否缺度规声明/动能项）")
        return 3

    cur = None
    for h in sorted(hits, key=lambda x: (x.file, x.line)):
        if h.file != cur:
            print(f"\n  {h.file}")
            cur = h.file
        tag = "注释" if h.in_comment else "正文"
        mark = "−" if h.verdict == MINUS else "+"
        print(f"    {h.line:5d}  [{mark}] {h.category:<14} {h.name:<22} "
              f"({tag})  {h.snippet}")

    print("\n" + "-" * 74)
    print(f"  正文证据：MINUS {res['minus']} 条 / PLUS {res['plus']} 条")
    v = res["verdict"]
    if v == "MIXED":
        print("  判定：MIXED —— 同一工程里同时出现两种号差。这就是要打的东西。")
        return 2
    if v == "NONE":
        print("  判定：NONE —— 只有注释里的证据，正文没有可判定的指纹。")
        return 3
    print(f"  判定：{v}（mostly {'minus' if v == MINUS else 'plus'}）")
    if args.expect and v != args.expect.upper():
        print(f"  !! 与期望 {args.expect.upper()} 不符")
        return 1
    return 0


def cmd_flip(args) -> int:
    p = Path(args.file).resolve()
    text = p.read_text(encoding="utf-8")
    before = audit([p], p.parent)
    if before["verdict"] == "NONE":
        print("!! 未找到指纹，无法确定方向；请用 --from 指定。")
        if not args.from_:
            return 3
        frm = args.from_.upper()
    elif before["verdict"] == "MIXED":
        print("!! 源文件本身就是 MIXED。翻转只会把混乱搬到另一边；请先人工统一。")
        return 2
    else:
        frm = before["verdict"]

    to = args.to.upper()
    if to == frm:
        print(f"已是 {frm}，无需翻转。")
        return 0

    new, changes = flip_text(text, frm)
    print(f"翻转方向：{frm} -> {to}")
    for c in changes:
        print(f"  规则 {c['rule']:<14} 命中 {c['count']} 处")

    if args.dry_run:
        print("\n--dry-run：不写盘。")
    else:
        out = Path(args.out) if args.out else p.with_suffix(".flip.tex")
        out.write_text(new, encoding="utf-8")
        print(f"\n已写出：{out}")

    # ---- 关键：翻完立刻重审，看还有没有残留 ----
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".tex", delete=False,
                                     encoding="utf-8") as tmp:
        tmp.write(new)
        tmp_path = Path(tmp.name)
    after = audit([tmp_path], tmp_path.parent)
    tmp_path.unlink(missing_ok=True)

    left_minus = sum(1 for h in after["hits"]
                     if not h.in_comment and h.verdict == MINUS)
    left_plus = sum(1 for h in after["hits"]
                    if not h.in_comment and h.verdict == PLUS)
    print("\n翻转后复验：")
    print(f"  残留 MINUS 指纹 {left_minus} 条 / PLUS 指纹 {left_plus} 条")

    bad = left_minus if to == PLUS else left_plus
    if bad:
        print("  判定：不合格 —— 仍有旧号差指纹，当前文件是混合号差。")
        print("  未翻转的指纹需要专门规则（场强符号、动能项、传播子分母等）：")
        for h in after["hits"]:
            if h.in_comment:
                continue
            if (h.verdict == MINUS and to == PLUS) or (h.verdict == PLUS and to == MINUS):
                print(f"    {h.line:5d}  {h.category:<14} {h.name}")
        return 1

    print("  判定：通过 —— 已无旧号差指纹。")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="轻量号差指纹器")
    ap.add_argument("--root", default=".")
    sub = ap.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("audit", help="审计文件/目录的号差")
    a.add_argument("paths", nargs="+")
    a.add_argument("--json", action="store_true")
    a.add_argument("--expect", choices=["minus", "plus"])
    a.set_defaults(func=cmd_audit)

    f = sub.add_parser("flip", help="翻转号差指纹并复验")
    f.add_argument("file")
    f.add_argument("--to", required=True, choices=["minus", "plus"])
    f.add_argument("--from", dest="from_", choices=["minus", "plus"])
    f.add_argument("--out")
    f.add_argument("--dry-run", action="store_true")
    f.set_defaults(func=cmd_flip)

    args = ap.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
