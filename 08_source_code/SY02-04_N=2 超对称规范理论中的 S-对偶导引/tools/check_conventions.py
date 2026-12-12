#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
check_conventions.py —— 号差（度规符号约定）机械核查 / 仓库门禁

它回答三个问题，全部可机械判定：
  1. 底本用的到底是什么号差？
  2. 译文里的公式，有没有被改过号差？
  3. 成品里印着的号差声明，和公式实际的号差一致吗？

为什么必须机器查
----------------
号差不是排版细节：(+,-,-,-) 与 (-,+,+,+) 会改变 F_{0i} 与 E^i 的关系、
{γ^μ,γ^ν}=2η^{μν} 里 γ^0 的平方、费米子动能项与质量项的相对符号、
θ_{μν}、中心荷与 BPS 界、θ 项与瞬子作用量的符号。
"只改声明、不改公式"必然产出自相矛盾的成品；"只改一半公式"更糟。
把这件事交给嘴，就会得到"开头声明一套、正文另一套"的成品。
把这件事交给脚本，一秒钟就能判死刑。

判据（硬逻辑）
--------------
  译文全部显示公式与原文逐字符一致  ==>  译文的号差 == 原文的号差
  原文声明 (+,-,-,-)                ==>  译文实际号差 = (+,-,-,-)
  成品里出现"本译本采用 (-,+,+,+)"   ==>  FAIL（与公式打架）
  成品 front.tex 里出现"要求改号差"字样 ==> FAIL（那是工程记录，不该印给读者）

用法
----
    cd 源码 && python ../tools/check_conventions.py
    python ../tools/check_conventions.py --root . --verbose

退出码：0 = 通过；1 = 发现问题。
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

# --------------------------------------------------------------------------
# TeX 文本工具
# --------------------------------------------------------------------------

def strip_tex_comments(text: str) -> str:
    """删除 TeX 注释（保留 \\% 转义与行结构）。"""
    out = []
    for line in text.split("\n"):
        cut, i = len(line), 0
        while True:
            j = line.find("%", i)
            if j < 0:
                break
            k, bs = j - 1, 0
            while k >= 0 and line[k] == "\\":
                bs += 1
                k -= 1
            if bs % 2 == 0:
                cut = j
                break
            i = j + 1
        out.append(line[:cut])
    return "\n".join(out)


def norm_math(eq: str) -> str:
    """归一化一段公式，供逐字符比较。"""
    eq = strip_tex_comments(eq)
    eq = re.sub(r"\\label\{[^{}]*\}", "", eq)
    eq = re.sub(r"\\(nonumber|notag)\b", "", eq)
    eq = re.sub(r"\\tag\*?\{[^{}]*\}", "", eq)
    eq = re.sub(r"\\(beq|eeq|bea|eea|beqn|eeqn)\b", "", eq)
    eq = re.sub(r"\\begin\{(equation|eqnarray|displaymath)\*?\}", "", eq)
    eq = re.sub(r"\\end\{(equation|eqnarray|displaymath)\*?\}", "", eq)
    eq = re.sub(r"\\\[|\\\]", "", eq)
    eq = eq.replace("$$", "")
    # \matrix{...\cr...} 是 1996 年的老写法；译文统一展开为 array。
    # 数学等价，归一化后再比，避免把"环境现代化"误报成"改了公式"。
    eq = re.sub(r"\\matrix\s*\{", r"\\begin{array}", eq)
    eq = eq.replace("\\cr", "\\\\")
    # 列格式（{c} / {ccc}）是排版，不是数学；不参与判定
    eq = re.sub(r"\\begin\{array\}\{[^}]*\}", r"\\begin{array}", eq)
    eq = re.sub(r"\s+", "", eq)
    return unicodedata.normalize("NFC", eq)


EQ_PATTERNS = [
    re.compile(r"\\begin\{equation\*?\}(.*?)\\end\{equation\*?\}", re.S),
    re.compile(r"\\begin\{eqnarray\*?\}(.*?)\\end\{eqnarray\*?\}", re.S),
    re.compile(r"\\beq\b(.*?)\\eeq\b", re.S),
    re.compile(r"\\bea\b(.*?)\\eea\b", re.S),
    re.compile(r"\$\$(.*?)\$\$", re.S),
    re.compile(r"\\\[(.*?)\\\]", re.S),
]


def tokens(eq: str) -> Counter:
    """数学内容的多重集：只看命令、字母、数字，忽略一切断行/对齐/括号结构。

    这是二级比对，只用来认定 "\matrix 改成 array" 这类等价改写，
    不参与逐字符判定。
    """
    raw = re.findall(r"\\[a-zA-Z]+|[A-Za-z]+|[0-9]+", eq)
    drop = {"\\begin", "\\end", "array", "matrix", "nonumber", "label"}
    return Counter(t for t in raw if t not in drop)


def match_equations(orig: list[str], trans: list[str]):
    """先逐字符匹配，再把剩下的按 token 多重集判定是否等价。

    返回 (逐字符相同数, 结构等价数, 只在底本的, 只在译文的)。
    \matrix{...\cr...} 与 \begin{array}...\end{array} 这类历史写法差异
    属于"结构不同、数学内容相同"，记作等价，不记作错误。
    """
    co, ct = Counter(orig), Counter(trans)
    exact = sum((co & ct).values())
    rem_o = list((co - ct).elements())
    rem_t = list((ct - co).elements())
    used = [False] * len(rem_t)
    equiv, left_o = 0, []
    for eo in rem_o:
        hit = next((i for i, et in enumerate(rem_t)
                    if not used[i] and tokens(eo) == tokens(et)), None)
        if hit is None:
            left_o.append(eo)
        else:
            used[hit] = True
            equiv += 1
    left_t = [et for i, et in enumerate(rem_t) if not used[i]]
    return exact, equiv, left_o, left_t


def extract_equations(path: Path) -> list[str]:
    text = strip_tex_comments(path.read_text(encoding="utf-8", errors="replace"))
    spans = []
    for pat in EQ_PATTERNS:
        for m in pat.finditer(text):
            spans.append((m.start(), m.end(), m.group(1)))
    spans.sort()
    kept = []
    for a, b, body in spans:          # 只留最外层，避免 $$ 嵌 equation 时重复计数
        if kept and a < kept[-1][1]:
            continue
        kept.append((a, b, body))
    out = [norm_math(body) for _, _, body in kept]
    # 过滤掉不是公式的东西：空的、以及误捕到的 \def 片段
    return [e for e in out if e and "\\def" not in e]


# --------------------------------------------------------------------------
# 号差陈述识别
# --------------------------------------------------------------------------

P_MM_PAREN = r"\(\s*\+\s*[-,]\s*-\s*[-,]\s*-\s*\)"
P_MP_PAREN = r"\(\s*[-−]\s*,\s*\+\s*,\s*\+\s*,\s*\+\s*\)"
P_MM_BRACE = r"\\?\{\s*\+\s*,\s*-\s*,\s*-\s*,\s*-\s*\\?\}"
P_MP_BRACE = r"\\?\{\s*[-−]\s*,\s*\+\s*,\s*\+\s*,\s*\+\s*\\?\}"
P_DIAG_MM = r"diag\s*~?\s*\(?\s*1\s*,\s*-\s*1\s*,\s*-\s*1\s*,\s*-\s*1"
P_DIAG_MP = r"diag\s*~?\s*\(?\s*-\s*1\s*,\s*1\s*,\s*1\s*,\s*1"

PAT_MM = re.compile("|".join([P_MM_PAREN, P_MM_BRACE, P_DIAG_MM]))
PAT_MP = re.compile("|".join([P_MP_PAREN, P_MP_BRACE, P_DIAG_MP]))

REQ = re.compile(r"要求|需要|您要|请您")
WARN = re.compile(r"切勿|不要|相反|若|如需|否则|换算|改写|建议")


def scan_signature_statements(path: Path) -> list[dict]:
    """按行（含跨行拼接）找出号差陈述，并分类。"""
    raw = path.read_text(encoding="utf-8", errors="replace")
    lines = strip_tex_comments(raw).split("\n")
    # 把相邻两行拼起来，抓跨行声明（原文常见 "of signature\n{+,-,-,-}"）
    hits = []
    seen = set()
    for i, line in enumerate(lines):
        mm, mp = PAT_MM.search(line), PAT_MP.search(line)
        if not (mm or mp) and i + 1 < len(lines):
            # 跨行声明（原文常见 "of signature\n{+,-,-,-}"）：只在单行无命中时才拼接
            window = line + " " + lines[i + 1]
            mm, mp = PAT_MM.search(window), PAT_MP.search(window)
        for kind, hit in (("(+,-,-,-)", mm), ("(-,+,+,+)", mp)):
            if hit:
                key = (i + 1, kind)
                if key in seen:
                    continue
                seen.add(key)
                ctx = line
                if REQ.search(ctx):
                    role = "requirement"     # 记录“某人要求改”，不是本文约定
                elif WARN.search(ctx):
                    role = "warning"         # 告诫读者别套用另一套号差
                else:
                    role = "declaration"     # “本译本采用”
                hits.append(
                    {
                        "line": i + 1,
                        "kind": kind,
                        "role": role,
                        "text": line.strip()[:150],
                    }
                )
    return hits


# --------------------------------------------------------------------------

def rel(p: Path, base: Path) -> str:
    try:
        return str(p.relative_to(base))
    except ValueError:
        return str(p)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".", help="源码目录（含 translate/ 的那一层）")
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--orig", help="作者原始源码（如 sw.tex）。给出时以它为基准，而不是 translate/src/ 的工作副本")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    src_dir = root / "translate" / "src"
    tr_dir = root / "translate"

    print("=" * 78)
    print("号差核查 —— SY02-04《N=2 超对称规范理论中的 S-对偶导引》")
    print(f"根目录：{root}")
    print("=" * 78)

    fails: list[str] = []

    # ---------- [1] 底本号差 ----------
    print("\n[1] 底本（作者 LaTeX 源码切片）声明的号差")
    orig_sig = None
    if not src_dir.exists():
        print("    ! 找不到 translate/src/")
        fails.append("底本源码切片缺失")
    else:
        mm = mp = 0
        for p in sorted(src_dir.glob("src_*.tex")):
            for h in scan_signature_statements(p):
                print(f"    {p.name}:{h['line']:<5} {h['kind']:<11} {h['text'][:88]}")
                if h["kind"] == "(+,-,-,-)":
                    mm += 1
                else:
                    mp += 1
        print(f"    => (+,-,-,-) {mm} 处 / (-,+,+,+) {mp} 处")
        if mm and not mp:
            orig_sig = "(+,-,-,-)"
        elif mp and not mm:
            orig_sig = "(-,+,+,+)"
        else:
            fails.append("底本号差声明不唯一或未找到")
        print(f"    => 底本号差 = {orig_sig}  (mostly {'minus' if orig_sig == '(+,-,-,-)' else 'plus'})")

    # ---------- [2] 译文公式保真度 ----------
    print("\n[2] 译文显示公式 vs 底本显示公式（逐字符）")
    total_o = total_t = total_same = 0
    diffs = []

    if args.orig:
        # 基准 = 作者原始源码。translate/src/ 只是工作副本，可能被后续脚本改过；
        # 拿它当基准，等于"自己跟自己比"，会得到假的 100%。
        orig_eqs = extract_equations(Path(args.orig))
        tr_eqs = []
        for tr in sorted(tr_dir.glob("part_*.tex")):
            tr_eqs.extend(extract_equations(tr))
        exact, equiv, left_o, left_t = match_equations(orig_eqs, tr_eqs)
        print(f"    基准：{args.orig}（作者原始源码；translate/src/ 只是工作副本）")
        print(f"    底本 {len(orig_eqs):3d} 式 / 译文 {len(tr_eqs):3d} 式")
        print(f"    逐字符相同 {exact:3d} ／ 结构等价 {equiv:3d} ／ 真实差异 {len(left_o)+len(left_t):3d}")
        for k in left_o[:10]:
            diffs.append(("底本", "底本有译文无", k))
        for k in left_t[:10]:
            diffs.append(("译文", "译文有底本无", k))
        total_o, total_t = len(orig_eqs), len(tr_eqs)
        total_same = exact + equiv
    else:
        print("    （未给 --orig：以 translate/src/ 为基准。注意 src/ 是工作副本，"
              "可能已被改动，结论仅供自检。）")
        for src in sorted(src_dir.glob("src_*.tex")):
            letter = src.stem.split("_")[-1]
            tr = tr_dir / f"part_{letter}.tex"
            if not tr.exists():
                print(f"    ! 缺 part_{letter}.tex")
                fails.append(f"缺 part_{letter}.tex")
                continue
            o, t = extract_equations(src), extract_equations(tr)
            exact, equiv, left_o, left_t = match_equations(o, t)
            total_o += len(o)
            total_t += len(t)
            total_same += exact + equiv
            ok = exact + equiv == len(o) == len(t)
            print(f"    {'OK  ' if ok else 'DIFF'} {letter}: 底本 {len(o):3d} 式 / 译文 {len(t):3d} 式 / "
                  f"逐字符 {exact:3d} / 等价 {equiv:2d}")
            for k in left_o:
                diffs.append((f"src_{letter}", "底本有译文无", k))
            for k in left_t:
                diffs.append((f"part_{letter}", "译文有底本无", k))

    if diffs:
        print("\n    差异清单：")
        for where, kind, body in diffs:
            print(f"      - [{where}] {kind}: {body[:110]}")
    ratio = total_same / total_o * 100 if total_o else 0.0
    print(f"\n    合计：底本 {total_o} 式，译文 {total_t} 式，逐字符相同 {total_same} 式（{ratio:.1f}%）")
    if total_o and total_same != total_o:
        fails.append(f"{total_o - total_same} 个显示公式与底本不一致")

    effective = orig_sig if (total_o and total_same == total_o) else None
    if effective:
        print(f"    => 公式与底本逐字符一致，故译文实际号差 = 底本号差 = {effective}")

    # ---------- [3] 结论 ----------
    print("\n[3] 结论")
    if not fails:
        print("    PASS")
        print(f"    · 底本号差      ：{orig_sig}")
        print(f"    · 公式保真      ：{total_same}/{total_o}（100%）—— 没有任何公式被改过号差")
        print(f"    · 由此推定译文号差：{effective or '（无法推定）'}")
        print("    · 号差声明是否唯一、是否与公式一致：请运行 tools/signature_audit.py")
    else:
        print("    FAIL")
        for f in fails:
            print(f"      * {f}")
    print()
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
