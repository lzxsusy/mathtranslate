# -*- coding: utf-8 -*-
r"""六节译文的结构闸门。

用法：python 工程文件/tools/check_sections.py
读取 work/sections.json 与 源码/chunks/s01.tex … s06.tex，逐节体检：
  1. 首行必须是 \section{
  2. 不得出现 \ref \eqref \label \cite \pageref \autoref \nocite \bibliography
  3. 花括号/环境/$/\[ \] 配平
  4. \srcpage 锚：首锚=本节首页、单调不减、不缺不越界不重复
  5. \begin{...} 编号条目序列必须与 sections.json 的 seq 一致
  6. 编号条目不得带手写编号可选参数
  7. \subsection 数量 = ssec；小节标题不得未译
  8. 英文长段落 = 未译
  9. \yizhu 必须以「术语背景/原文省略/原文笔误/存疑」开头
退出码 0 = 全绿。
"""
import io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))  # 08_source_code/<工程> 的上一级不是它，见下
PROJ = os.path.dirname(os.path.dirname(HERE))  # 工程根 = tools 的上两级
CHUNKS = os.path.join(PROJ, "源码", "chunks")
WORK = os.path.join(PROJ, "工程文件", "work")

BANNED = [r"\ref", r"\eqref", r"\label", r"\cite", r"\pageref", r"\autoref", r"\nocite", r"\bibliography"]
TYPE2ENV = {
    "Theorem": "thm", "Proposition": "prop", "Lemma": "lem", "Corollary": "cor",
    "Definition": "defn", "Conjecture": "conj", "Remark": "rem", "Question": "quest",
    "Claim": "claim", "nitem": "nitem",
}
ITEMS = list(TYPE2ENV.values()) + ["rem*"]
YIZHU_HEAD = ("术语背景", "原文省略", "原文笔误", "存疑")
CJK = re.compile(r"[\u4e00-\u9fff]")


def strip_comments(t):
    return re.sub(r"(?<!\\)%.*", "", t)


def read(p):
    return io.open(p, encoding="utf-8").read()


def check_section(sec, text):
    errs = []
    body = strip_comments(text)
    # 1 首行
    first = next((l.strip() for l in text.split("\n") if l.strip()), "")
    if not first.startswith("\\section"):
        errs.append("首行不是 \\section{...}：%r" % first[:60])
    # 2 禁用命令
    for b in BANNED:
        for m in re.finditer(re.escape(b) + r"(?![a-zA-Z])", body):
            line = body[: m.start()].count("\n") + 1
            errs.append("第 %d 行出现禁用命令 %s" % (line, b))
    # 3 配平
    t2 = body.replace("\\{", "").replace("\\}", "")
    if t2.count("{") != t2.count("}"):
        errs.append("花括号不配平：{ %d 个，} %d 个" % (t2.count("{"), t2.count("}")))
    begins = re.findall(r"\\begin\{([^}]+)\}", body)
    ends = re.findall(r"\\end\{([^}]+)\}", body)
    for e in set(begins) | set(ends):
        if begins.count(e) != ends.count(e):
            errs.append("环境 %s 不配对：begin %d 次，end %d 次" % (e, begins.count(e), ends.count(e)))
    if len(re.findall(r"(?<!\\)\$", body)) % 2:
        errs.append("$ 数量为奇数（行内公式不配平）")
    nb_open = len(re.findall(r"(?<!\\)\\\[", body))
    nb_close = len(re.findall(r"(?<!\\)\\\]", body))
    if nb_open != nb_close:
        errs.append("\\[ 与 \\] 数量不等：%d vs %d" % (nb_open, nb_close))
    # 4 页码锚
    anchors = [int(x) for x in re.findall(r"\\srcpage\{(\d+)\}", body)]
    pages = sec["pages"]
    if not anchors:
        errs.append("没有任何 \\srcpage")
    else:
        if anchors[0] != pages[0]:
            errs.append("首个 \\srcpage{%d} 应为本节首页 %d" % (anchors[0], pages[0]))
        bad = [a for a in anchors if a not in pages]
        if bad:
            errs.append("\\srcpage 越界（本节页 %s）：%s" % (pages, sorted(set(bad))))
        missing = [p for p in range(pages[0], pages[-1] + 1) if p not in anchors]
        if missing:
            errs.append("\\srcpage 缺页：%s" % missing)
        if anchors != sorted(anchors):
            errs.append("\\srcpage 非单调")
        dup = [a for a in set(anchors) if anchors.count(a) > 1]
        if dup:
            errs.append("\\srcpage 重复：%s" % sorted(dup))
    # 5 条目序列
    seen = []
    pat = r"\\begin\{(" + "|".join(ITEMS) + r")\}"
    for m in re.finditer(pat, body):
        seen.append(m.group(1))
    want = [TYPE2ENV[t] for t, _ in sec["seq"]]
    if seen != want:
        errs.append("条目序列不符：\n      得到 %s\n      应为 %s" % (seen, want))
    # 6 手写编号
    for env in ITEMS:
        for m in re.finditer(r"\\begin\{%s\}\[([^\]]*)\]" % env, body):
            if re.search(r"\d+\.\d+", m.group(1)):
                errs.append("\\begin{%s}[%s] 手写了编号" % (env, m.group(1)))
    # 7 小节
    nsub = len(re.findall(r"\\subsection\*?\{", body)) + len(re.findall(r"\\untitledsubsection\b", body))
    if nsub != sec["ssec"]:
        errs.append("\\subsection 数量 %d，应为 %d" % (nsub, sec["ssec"]))
    for m in re.finditer(r"\\subsection\*?\{([^}]*)\}", body):
        title = m.group(1)
        if len(title.strip()) >= 4 and not CJK.search(title) and len(re.findall(r"[A-Za-z]", title)) >= 4:
            errs.append("小节标题未译：%r" % title[:60])
    # 8 未译段落
    for para in re.split(r"\n\s*\n", body):
        if len(para) >= 120 and not CJK.search(para):
            en = len(re.findall(r"[A-Za-z]{2,}", para))
            if en > 25:
                errs.append("疑似未译段落：%r" % para.strip()[:70])
    # 9 译注前缀
    for m in re.finditer(r"\\yizhu\{", body):
        rest = body[m.end(): m.end() + 12]
        if not rest.startswith(YIZHU_HEAD):
            errs.append("\\yizhu 未以（术语背景/原文省略/原文笔误/存疑）开头：%r" % rest)
    return errs


def main():
    secs = json.load(io.open(os.path.join(WORK, "sections.json"), encoding="utf-8"))
    total = 0
    for sec in secs:
        p = os.path.join(CHUNKS, "s%02d.tex" % sec["sec"])
        if not os.path.exists(p):
            print("✗ 缺少 %s" % p)
            total += 1
            continue
        errs = check_section(sec, read(p))
        if errs:
            print("✗ s%02d（§%d）%d 个问题" % (sec["sec"], sec["sec"], len(errs)))
            for e in errs:
                print("    - " + e)
            total += len(errs)
        else:
            print("[OK] s%02d（§%d）%d 条目、%d 页锚、\subsection %d 个" % (
                sec["sec"], sec["sec"], len(sec["seq"]),
                len(sec["pages"]), sec["ssec"]))
    refs = os.path.join(CHUNKS, "refs.tex")
    if os.path.exists(refs):
        print("[OK] refs.tex 存在（%d 字节）" % os.path.getsize(refs))
    else:
        print("✗ 缺少 refs.tex")
        total += 1
    print("—— 共 %d 个问题" % total)
    sys.exit(0 if total == 0 else 1)


if __name__ == "__main__":
    main()
