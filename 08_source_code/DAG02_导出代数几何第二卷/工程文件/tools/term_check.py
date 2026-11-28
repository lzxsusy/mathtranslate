# -*- coding: utf-8 -*-
"""术语体检：扫描 src/ 下的 .tex，报出与 TERMINOLOGY.md 冻结表冲突的写法。

用法： python tools/term_check.py [--strict]
退出码：有 warning 时 0（除非 --strict 给 1）。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"

# (错误写法, 应写作, 说明)
RULES = [
    (r"方案", "概形", "scheme 一律译「概形」，不是「方案」"),
    (r"堆(?![栈叠])", "栈", "stack 一律译「栈」"),
    (r"归纳概形", "ind-概形", "ind- 前缀保留英文"),
    (r"无穷小概形", "inf-概形", "inf- 前缀保留英文"),
    (r"归纳极限", "余极限", "colimit = 余极限（limit = 极限）"),
    (r"余极限极限", "余极限", "笔误"),
    (r"运算子", "操作子", "operad = 操作子"),
    (r"导出场", "导出范畴", "derived category = 导出范畴"),
    (r"指标凝聚层", "Ind-凝聚层 / IndCoh", "ind-coherent 不译成「指标凝聚」"),
    (r"准凝聚", "拟凝聚", "quasi-coherent = 拟凝聚"),
    (r"准紧", "拟紧", "quasi-compact = 拟紧"),
    (r"准分离", "拟分离", "quasi-separated = 拟分离"),
    (r"平坦态射的", "平坦", "形容词冗余"),
    (r"\bformel\b", "formal", "误拼"),
]

# 必须保留英文、不许意译的词（出现在正文里的中文替换即报）
KEEP_EN = ["IndCoh", "QCoh", "ppf", "passable", "DAG"]


def main(strict=False):
    if not SRC.exists():
        print("no src/ yet — nothing to check")
        return 0
    bad = 0
    files = sorted(SRC.rglob("*.tex"))
    for f in files:
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            print(f"[skip] {f} 非 UTF-8")
            continue
        for i, line in enumerate(text.splitlines(), 1):
            for pat, good, why in RULES:
                if re.search(pat, line):
                    print(f"{f.relative_to(ROOT)}:{i}: 「{pat}」→ 应为「{good}」（{why}）")
                    bad += 1
    print(f"\n扫描 {len(files)} 个 .tex，发现 {bad} 处可疑写法。")
    return (1 if bad else 0) if strict else 0


if __name__ == "__main__":
    sys.exit(main("--strict" in sys.argv))
