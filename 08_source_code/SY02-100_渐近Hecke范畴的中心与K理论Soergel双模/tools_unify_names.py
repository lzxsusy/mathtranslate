#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""统一人名体例：中国人名音译 → 拉丁原文（原规则「人名原文并附英文」）。

两类替换：
  1. 「中文（Latin）」→「Latin」，当 Latin 是已知人名（机构缩写如 DFG 保留）；
  2. 单独出现的中文音译 → 拉丁原文（按 KNOWN 表）。
幂等：可重复运行；只改 源码/chunks/*.tex。
"""
import re
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CHUNKS = ROOT / "源码" / "chunks"

# 拉丁人名 → 规范写法（去掉多余空格差异）
PERSON = {
    "Williamson", "Elias", "Lusztig", "Deligne", "Ben-Zvi", "Nadler", "Soergel",
    "Malle", "Brou\u00e9", "Broue", "Green", "Duflo", "Ostrik", "Etingof", "Zhang",
    "Tubbenhauer", "Miemitz", "Miemietz", "Mackaay", "Mazorchuk", "Drinfeld",
    "Kazhdan", "Verlinde", "Bernstein", "Lunts", "Koszul", "Bruhat", "Demazure",
    "Schubert", "Weil", "Springer", "Jantzen", "Kleshchev", "Gelfand", "Macdonald",
}

# 中文音译 → 拉丁原文（长词优先）
KNOWN = [
    ("德利涅", "Deligne"), ("吕斯蒂格", "Lusztig"), ("卢斯蒂格", "Lusztig"),
    ("威廉姆森", "Williamson"), ("埃利亚斯", "Elias"), ("伊莱亚斯", "Elias"),
    ("索尔格尔", "Soergel"), ("布鲁埃", "Brou\u00e9"), ("马勒", "Malle"),
    ("格林", "Green"), ("迪弗洛", "Duflo"), ("奥斯特里克", "Ostrik"),
    ("埃廷戈夫", "Etingof"), ("图本豪尔", "Tubbenhauer"), ("麦克凯", "Mackaay"),
    ("马佐尔丘克", "Mazorchuk"), ("米米茨", "Miemitz"), ("德林费尔德", "Drinfeld"),
    ("卡日丹", "Kazhdan"), ("韦尔兰德", "Verlinde"), ("伯恩斯坦", "Bernstein"),
    ("科斯居尔", "Koszul"), ("布吕阿", "Bruhat"), ("德马克佐尔", "Demazure"),
    ("舒伯特", "Schubert"),
]

PAIR = re.compile(r"([\u4e00-\u9fff][\u4e00-\u9fff·\u2013\-]{0,10})（([A-Za-zÀ-ÿ][A-Za-zÀ-ÿ'’.\-\u2013 ]{1,28})）")


def norm_latin(s):
    s = s.strip().replace("--", "\u2013")
    return s


def fix_text(t):
    n_pair = n_bare = 0

    def repl(m):
        nonlocal n_pair
        lat = norm_latin(m.group(2))
        base = lat.split("\u2013")[0].strip()
        if base in PERSON or lat in PERSON:
            n_pair += 1
            return lat
        return m.group(0)

    t = PAIR.sub(repl, t)
    for zh, lat in KNOWN:
        if zh in t:
            n_bare += t.count(zh)
            t = t.replace(zh, lat)
    return t, n_pair, n_bare


def main():
    total_pair = total_bare = 0
    for f in sorted(CHUNKS.glob("*.tex")):
        raw = f.read_bytes()
        crlf = b"\r\n" in raw
        t = raw.decode("utf-8", "replace").replace("\r\n", "\n")
        t2, a, b = fix_text(t)
        if t2 != t:
            out = t2.replace("\n", "\r\n") if crlf else t2
            f.write_bytes(out.encode("utf-8"))
        total_pair += a
        total_bare += b
        print("%s: pair=%d bare=%d" % (f.stem, a, b))
    print("TOTAL pair=%d bare=%d" % (total_pair, total_bare))


if __name__ == "__main__":
    main()
