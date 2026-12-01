# -*- coding: utf-8 -*-
"""建 13 个分块占位文件（含中文节标题，译者保留标题只译正文）。"""
import io, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "源码", "chunks")
os.makedirs(SRC, exist_ok=True)

HEAD = {
    "ch01": r"""\section{导引性动机}
\label{sec:1}

%% 本块：§1（p9）与 §2.1–2.5（p11–16）；陈述 2.1–2.20

\section{局部辛几何、复几何与凯勒几何}
\label{sec:2}
""",
    "ch02": r"""%% 本块：§2.6–2.10（p17–25）；陈述 2.21–2.54
""",
    "ch03": r"""\section{超凯勒流形}
\label{sec:3}

%% 本块：§3.1–3.2（p26–37）；陈述 2.55–3.19（含 §2.10 的尾巴）
""",
    "ch04": r"""%% 本块：§3.3–3.6（p38–47）；陈述 3.20–3.37
""",
    "ch05": r"""%% 本块：§3.7–3.8（p48–55）；陈述 3.38–3.41
""",
    "ch06": r"""%% 本块：§3.9–3.10（p56–62）；陈述 3.42–3.51
""",
    "ch07": r"""\section{向无穷维的过渡}
\label{sec:4}

%% 本块：§4.1–4.6（p63–70）；陈述 3.52–4.25
""",
    "ch08": r"""\section{向量丛的模空间}
\label{sec:5}

%% 本块：§5.1–5.3（p71–79）；陈述 4.26–5.16
""",
    "ch09": r"""%% 本块：§5.4–5.8（p80–91）；陈述 5.17–5.37
""",
    "ch10": r"""\section{Higgs 丛}
\label{sec:6}

%% 本块：§6.1–6.4（p92–99）；陈述 6.1–6.13
""",
    "ch11": r"""%% 本块：§6.5–6.9（p100–107）；陈述 6.14–6.33
""",
    "ch12": r"""%% 本块：§6.10–6.13（p108–110）与 §7.1–7.4（p111–116）；陈述 6.34–7.7

\section{度量公式}
\label{sec:7}
""",
    "ch13": r"""%% 本块：§7.5–7.7（p117–122）与参考文献（p123–125）；陈述 7.8–7.27
""",
}

for cid, head in HEAD.items():
    with io.open(os.path.join(SRC, cid + ".tex"), "w", encoding="utf-8") as fh:
        fh.write(head)
print("占位文件已写：", ", ".join(sorted(HEAD)))
