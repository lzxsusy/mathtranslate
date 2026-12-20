# -*- coding: utf-8 -*-
"""review03 修订后版面重排（10 页），同步更新资料卡中的成品页码与译注摘要。"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CARD = os.path.join(ROOT, "资料卡")

REPL = {
    "02-论证地图.md": [
        ("> 成品：`成品/SY22-03_从q形变二维Yang-Mills到四维超共形指数.pdf`，10 页（正文 p3–p10；p1 题名页、p2 目录）。",
         "> 成品：`成品/SY22-03_从q形变二维Yang-Mills到四维超共形指数.pdf`，10 页（p1 题名页、p2 目录、p3–p9 正文、p9–p10 参考文献）。"),
        ("| p4–p5 | p9–p10 | §5 全节与致谢；`chunks/ch08.tex` |",
         "| p4–p5 | p9 | §5 全节与致谢；`chunks/ch08.tex` |"),
    ],
    "03-条款索引.md": [
        ("（p1 题名页、p2 目录、p3–p10 正文与参考文献）", "（p1 题名页、p2 目录、p3–p9 正文、p9–p10 参考文献）"),
        ("| $SU(2)$ generalized quivers（§2） | $SU(2)$ 广义箭图 | p2 | p4–p5 | `ch03` |", "| $SU(2)$ generalized quivers（§2） | $SU(2)$ 广义箭图 | p2 | p5 | `ch03` |"),
        ("| Two Maximal and One $U(1)$ Puncture（§3.2） | 两个极大穿刺点与一个 $U(1)$ 穿刺点 | p3 | p7 | `ch05` |", "| Two Maximal and One $U(1)$ Puncture（§3.2） | 两个极大穿刺点与一个 $U(1)$ 穿刺点 | p3 | p6–p7 | `ch05` |"),
        ("| Discussion（§5） | 讨论 | p4–p5 | p9–p10 | `ch08` |", "| Discussion（§5） | 讨论 | p4–p5 | p9 | `ch08` |"),
        ("| Acknowledgments | 致谢 | p5 | p10 | `ch08` |", "| Acknowledgments | 致谢 | p5 | p9 | `ch08` |"),
        ("| The bibliography（14 条） | 参考文献（照录，不译） | p5 | p10 | `refs.tex`（`tools_make_refs.py` 生成） |", "| The bibliography（14 条） | 参考文献（照录，不译） | p5 | p9–p10 | `refs.tex`（`tools_make_refs.py` 生成） |"),
        ("| 17 | ch06 | p8，Higgs 分支算符两族后 | 两族算符来自 $\\eta^{-1/2}$ 与 $\\chi_\\square,\\chi_{\\overline\\square}$ 三重乘积；物理检验非证明 |", "| 17 | ch06 | p7，Higgs 分支算符两族后 | 两族算符来自 $\\eta^{-1/2}$ 与 $\\chi_\\square,\\chi_{\\overline\\square}$ 三重乘积；物理检验非证明 |"),
        ("| 7 | ch03 | p5，式 (12) 后 | $[x]_q$ 的负号写法与常见对称 $q$-数同值；为 $[n]_q=\\chi_n(q^{1/2})$ 而设 |", "| 7 | ch03 | p5，式 (12) 后 | $[x]_q$ 的负号写法与常见对称 $q$-数同值；按定义可直接核对 $[n]_q=\\chi_n(q^{1/2})$ |"),
        ("| 20 | ch07 | p9，一般穿刺点因子可由 S-对偶得到后 | $\\mathcal N_\\lambda$、$\\mathcal A_{\\lambda_i}$ 原文未给显式；只写出 $E_7$ 例归一化 |", "| 20 | ch07 | p9，一般穿刺点因子可由 S-对偶得到后 | 一般穿刺点未给归一化通式，只举 $E_7$；$U(1)$ 穿刺点的 $331$、$NN1$ 显式给了前因子 |"),
        ("| 22 | ch08 | p9，首句 compelling evidence 后 | 原文是「令人信服的证据」而非已证；全文保留猜想语气 |", "| 22 | ch08 | p9，首句 compelling evidence 后 | 原文是「令人信服的证据」而非已证；正文 conjecture、摘要 identify/evaluate 各自保留 |"),
        ("| 24 | ch08 | p10，致谢基金号后 | DOE grant DEFG-0292-ER40697、NSF grant PHY-0969739 照底本录入；未补资助比例 |", "| 24 | ch08 | p9，致谢基金号后 | DOE grant DEFG-0292-ER40697、NSF grant PHY-0969739 照底本录入；未补资助比例 |"),
    ],
    "04-术语文献勘误.md": [
        ("| p3 式 (18)／成品 p7 |", "| p3 式 (18)／成品 p6 |"),
        ("| p5 致谢／成品 p10 |", "| p5 致谢／成品 p9 |"),
    ],
    "02-命题.tsv": [
        ("(18)\t§3.2（底本 p3／成品 p7）", "(18)\t§3.2（底本 p3／成品 p6）"),
    ],
}


def main():
    for fn, pairs in REPL.items():
        p = os.path.join(CARD, fn)
        t = open(p, encoding="utf-8").read()
        for old, new in pairs:
            n = t.count(old)
            if n != 1:
                raise SystemExit("count %d in %s: %r" % (n, fn, old[:70]))
            t = t.replace(old, new)
        open(p, "w", encoding="utf-8", newline="\n").write(t)
        print("updated", fn, len(pairs))


if __name__ == "__main__":
    main()
