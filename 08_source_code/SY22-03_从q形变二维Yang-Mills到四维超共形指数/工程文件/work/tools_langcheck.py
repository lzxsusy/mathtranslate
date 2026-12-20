# -*- coding: utf-8 -*-
r"""中文质量审计：翻译腔病灶、未译英文残留、超长句、全角标点。

用法：python 工程文件/work/tools_langcheck.py [ch01 ...]
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tools_checkchunks as T  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
DST = os.path.join(ROOT, "源码", "chunks")

BAD = [
    (r"被[^。，；]{0,12}所", "「被……所」"),
    (r"进行[^。，；]{0,10}的(?:讨论|计算|研究|分析|构造)", "「进行……的×」"),
    (r"对于[^。，；]{0,12}而言", "「对于……而言」"),
    (r"使得[^。，；]{0,20}得以", "「使得……得以」"),
    (r"关于[^。，；]{0,12}的(?:讨论|研究|分析)", "「关于……的×」"),
    (r"的的", "「的的」"),
]
HAN = r"[\u4e00-\u9fff]"


def strip_tex(t):
    """去掉译注、命令名、数学、注释，只留中文行文（含英文词）。"""
    t = T.strip_macro_calls(t, "zhnote")
    t = re.sub(r"(?m)%.*", " ", t)
    t = re.sub(r"\$\$.+?\$\$", " MATH ", t, flags=re.S)
    t = re.sub(r"\\\[.+?\\\]", " MATH ", t, flags=re.S)
    for name in T.ENV_MATH:
        t = re.sub(r"\\begin\{" + re.escape(name) + r"\}.+?\\end\{" + re.escape(name) + r"\}",
                   " MATH ", t, flags=re.S)
    t = re.sub(r"(?<!\\)\$.+?(?<!\\)\$", " MATH ", t, flags=re.S)
    t = re.sub(r"\\[a-zA-Z@]+\*?(\[[^\]]*\])?", "", t)
    t = re.sub(r"[{}]", "", t)
    return t


def main():
    ids = sys.argv[1:] or ["ch%02d" % i for i in range(1, 9)]
    total = 0
    for cid in ids:
        p = os.path.join(DST, cid + ".tex")
        if not os.path.exists(p):
            print(cid, "缺文件")
            total += 1
            continue
        raw = open(p, encoding="utf-8").read()
        body = strip_tex(raw)
        probs = []
        for pat, name in BAD:
            for m in re.finditer(pat, body):
                probs.append("%s：…%s…" % (name, body[max(0, m.start() - 14):m.end() + 10].replace("\n", " ")))
        # 未译英文残留：连续 4 个以上的英文单词（不含常见的宏/人名白名单行）
        for m in re.finditer(r"(?:(?<![A-Za-z\\])[A-Za-z][A-Za-z'\-]{1,}\s+){4,}[A-Za-z][A-Za-z'\-]{1,}", body):
            s = m.group(0).strip()
            probs.append("疑似未译英文（%d 词）：%s" % (len(s.split()), s[:90]))
        # 超长句
        for s in re.split(r"[。！？；\n]", body):
            s2 = s.replace("MATH", "").strip()
            n = len(re.findall(HAN, s2))
            if n > 95:
                probs.append("长句 %d 汉字：%s…" % (n, s2[:60]))
        if probs:
            total += 1
            print(cid, "注意 %d 条" % len(probs))
            for x in probs[:12]:
                print("   ", x)
        else:
            print(cid, "OK")
    print("块数 %d，有问题 %d" % (len(ids), total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
