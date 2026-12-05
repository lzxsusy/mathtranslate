# -*- coding: utf-8 -*-
"""生成两块宏文件（分组内 \input）：
 源码/macros_A.tex  —— 论文一的前导宏（去 usepackage；定理名中文化）
 源码/macros_B.tex  —— 论文二 mathfyz+mathzyw+envi 合并（DeclareMathOperator→\newcommand，
                       去字体声明/RequirePackage；定理名中文化）
两篇同名宏（\\cT、\\wt、\\sss 等 20 个）互不影响，是因为各在 \begingroup 内定义。
"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.abspath(__file__))
SR = os.path.join(ROOT, "源码", "源文")
OUT = os.path.join(ROOT, "源码")

# 定理环境名中文化（只改显示名，不改环境名/编号规则）
THM_ZH = {
    "Theorem": "定理", "Lemma": "引理", "Proposition": "命题", "Corollary": "推论",
    "Definition": "定义", "Remark": "注", "Example": "例", "Conjecture": "猜想",
    "Aim": "目标", "Problem": "问题", "Question": "问题", "Expectation": "预期",
    "Assumption": "假设", "Convention": "约定", "Outline": "提纲",
    "Criterion": "判别法", "Definition-Proposition": "定义-命题",
    "Construction": "构造", "Exercise": "练习", "Warning": "警告",
    "Example/Definition": "例/定义", "Setting": "设定",
}


def zh_thm_names(txt):
    def rep(m):
        name = m.group(2).strip()
        return m.group(1) + THM_ZH.get(name, name) + m.group(3)
    return re.sub(r"(\\newtheorem\{[^}]*\}(?:\[[^\]]*\])?\{)([^}]*)(\})", rep, txt)


def strip_pkg(txt):
    keep = []
    for ln in txt.split("\n"):
        s = ln.strip()
        if s.startswith("\\RequirePackage") or s.startswith("\\usepackage"):
            keep.append("% [包已上移导言区] " + s)
        else:
            keep.append(ln)
    return "\n".join(keep)


def _balanced(txt, i):
    """txt[i] 应为 '{'，返回与之配对的右括号之后的位置和内部内容。"""
    assert txt[i] == "{"
    depth, j = 0, i
    while j < len(txt):
        if txt[j] == "\\":
            j += 2
            continue
        if txt[j] == "{":
            depth += 1
        elif txt[j] == "}":
            depth -= 1
            if depth == 0:
                return j + 1, txt[i + 1:j]
        j += 1
    raise ValueError("unbalanced braces")


def op_to_newcommand(txt):
    pat = re.compile(r"\\DeclareMathOperator(\*?)\{\\([A-Za-z@]+)\}")
    out, pos = [], 0
    for m in pat.finditer(txt):
        end, body = _balanced(txt, m.end())
        out.append(txt[pos:m.start()])
        star, name = m.group(1), m.group(2)
        if star:
            out.append("\\newcommand*{\\%s}{\\operatorname*{%s}}" % (name, body))
        else:
            out.append("\\newcommand{\\%s}{\\operatorname{%s}}" % (name, body))
        pos = end
    out.append(txt[pos:])
    return "".join(out)


def drop_fonts(txt):
    """删掉 matha/mathx 字体与 \\obot 声明（原稿未使用 \\obot，本机也无该字体）。"""
    out, skip = [], False
    for ln in txt.split("\n"):
        s = ln.strip()
        if s.startswith("\\DeclareFontFamily{U}{matha}") or s.startswith("\\DeclareFontFamily{U}{mathx}"):
            skip = True
        if skip:
            if s.endswith("}{}"):
                skip = False
            out.append("%[字体声明已删] " + ln)
            continue
        if s.startswith("\\DeclareSymbolFont{math"):
            out.append("%[字体声明已删] " + ln)
            continue
        if s.startswith("\\DeclareMathSymbol{\\obot}"):
            out.append("%[未使用的字形] " + ln)
            continue
        out.append(ln)
    return "\n".join(out)


# 论文二与论文一/宏包同名、必须让论文二的定义生効的三处（原稿里 mathfyz 先于 stmaryrd 加载）
RELAX_FIRST = ["scr", "sslash", "xleftrightarrow"]

# 论文二的定理环境与论文一同名者加 b 前缀（\newtheorem 是全局定义，分组也隔离不了）
ENV_RENAME = ["thm", "prop", "cor", "conj"]


def rename_thm_envs(txt):
    out = txt
    # 1) envi 里的声明
    for name in ENV_RENAME:
        b = "b" + name
        out = out.replace("\\newtheorem{%s}" % name, "\\newtheorem{%s}" % b)
        out = out.replace("\\newtheorem{%s}[" % name, "\\newtheorem{%s}[" % b)
        out = out.replace("[%s]{" % name, "[%s]{" % b)
    # 2) 正文里的 \begin/\end
    for name in ENV_RENAME:
        b = "b" + name
        out = out.replace("\\begin{%s}" % name, "\\begin{%s}" % b)
        out = out.replace("\\end{%s}" % name, "\\end{%s}" % b)
    return out


def main():
    preA = open(os.path.join(SR, "_pre_A.tex"), encoding="utf-8").read()
    a = zh_thm_names(preA)
    a = ("%% 论文一宏块（源自 arXiv:2407.20593v3 导言区；\\usepackage 已上移；定理名中文化）\n"
         "%% 本文件在 \\begingroup … \\endgroup 内 \\input，局部生效。\n" + a)
    open(os.path.join(OUT, "macros_A.tex"), "w", encoding="utf-8", newline="\n").write(a)

    parts = []
    for f in ("mathfyz.sty", "mathzyw.sty", "envi.sty"):
        t = open(os.path.join(SR, f), encoding="utf-8", errors="replace").read()
        t = strip_pkg(t)
        t = drop_fonts(t)
        t = op_to_newcommand(t)
        t = rename_thm_envs(t)
        t = zh_thm_names(t)
        parts.append("%% ===== 来自 %s =====\n%s" % (f, t))
    b = ("%% 论文二宏块（源自 arXiv:2509.05526v1 的 mathfyz.sty/mathzyw.sty/envi.sty 合并；\n"
         "%% \\DeclareMathOperator 改写为 \\newcommand{\\x}{\\operatorname{...}}（导言区限定命令，须在正文内局部定义）\n"
         "%% 定理名中文化；\\RequirePackage 已上移。\n"
         "%% 下列 \\let 还原原稿加载次序（mathfyz 先于 euscript/stmaryrd/amsmath）：\n"
         + "".join("\\let\\%s\\relax\n" % n for n in RELAX_FIRST) + "\n" + "\n\n".join(parts))
    open(os.path.join(OUT, "macros_B.tex"), "w", encoding="utf-8", newline="\n").write(b)
    print("macros_A.tex", len(a), "chars; macros_B.tex", len(b), "chars")
    for tag, t in (("A", a), ("B", b)):
        print(f"  {tag}: newtheorem {t.count(chr(92) + 'newtheorem')} 个, "
              f"operatorname {t.count(chr(92) + 'operatorname')} 个")


if __name__ == "__main__":
    main()
