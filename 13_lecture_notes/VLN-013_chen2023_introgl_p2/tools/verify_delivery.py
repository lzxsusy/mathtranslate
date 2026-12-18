"""VLN-013 交付自检（只读；不发布任何 _local 内容）。

usage: python tools/verify_delivery.py
"""
import csv
import json
import os
import re
import subprocess
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
REPO = os.path.abspath(os.path.join(ROOT, "..", ".."))
PDF = os.path.join(ROOT, "notes", "VLN-013_讲义导读_v1.pdf")
TEX = os.path.join(ROOT, "notes", "main.tex")
LOG = os.path.join(ROOT, "notes", "VLN-013_讲义导读_v1.log")
DURATION = 5830
PAGES = 11
TL_COUNT = 17
TERM_COUNT = 36

passed = 0
failed = []


def check(cond, msg):
    global passed
    if cond:
        passed += 1
        print("PASS", msg)
    else:
        failed.append(msg)
        print("FAIL", msg)


def sec(s):
    h, m, s = (int(x) for x in s.split(":"))
    return h * 3600 + m * 60 + s


def hms(t):
    return "%02d:%02d:%02d" % (t // 3600, (t % 3600) // 60, t % 60)


def read(p):
    return open(p, encoding="utf-8").read()


norm = lambda s: re.sub(r"\s+", "", s)
readme = read(os.path.join(ROOT, "README.md"))
fields = ["id", "题名", "讲者/机构", "场合", "日期", "来源", "时长", "讲义规模",
          "语言", "提取日期", "工具链", "质量等级", "权利", "复核"]
check(all(("`%s`" % f) in readme for f in fields), "README 元数据卡 14 字段")
check("VLN-013" in readme and "B（可用待校）" in readme and "不出逐字稿" in readme,
      "README 编号/等级/权利口径")
check("01:37:10" in readme and "5830.32" in readme and "11 页" in readme, "README 时长/页数口径")
check("2023-09-26" in readme and "第 3 讲" in readme and "上传第 2 条" in readme, "README 讲次与上传序号区分")

# timeline
tl = [json.loads(x) for x in read(os.path.join(ROOT, "source", "timeline.jsonl")).splitlines() if x.strip()]
need = {"seq", "t0", "t1", "t0_str", "t1_str", "kind", "title", "gist", "cite"}
check(len(tl) == TL_COUNT and all(need <= set(r) for r in tl), "timeline 17 行且字段齐全")
check([r["seq"] for r in tl] == list(range(1, TL_COUNT + 1)), "timeline seq 1..17 有序")
check(all((r["t0"] == (tl[i - 1]["t1"] if i else 0)) for i, r in enumerate(tl)), "timeline 整数秒首尾相接自 0")
check(tl[-1]["t1"] == DURATION and all(r["t1"] > r["t0"] for r in tl), "timeline 止于 5830 s 且无空段")
check(all(r["t0_str"] == hms(r["t0"]) and r["t1_str"] == hms(r["t1"]) for r in tl), "timeline t0_str/t1_str 与整数一致")
cites_ok = True
for r in tl:
    cs = r["cite"].removeprefix("t=")
    if not re.fullmatch(r"\d\d:\d\d:\d\d", cs) or not (r["t0"] <= sec(cs) <= r["t1"]):
        cites_ok = False
        print("  bad cite", r["seq"], r["cite"], r["t0"], r["t1"])
check(cites_ok, "timeline 每条 cite 为 hh:mm:ss 且落在本段")
check(all(len(r["gist"]) >= 40 and len(r["title"]) >= 3 for r in tl), "timeline title/gist 非占位")
check(any(r["kind"] == "break" for r in tl) and "休息" in next(r["title"] for r in tl if r["kind"] == "break"), "时间轴明示课间休息")
check(sum(r["t1"] - r["t0"] for r in tl) == DURATION, "时间轴覆盖 0–5830 无重叠")

# terms
terms = list(csv.DictReader(open(os.path.join(ROOT, "source", "terms.tsv"), encoding="utf-8"), delimiter="\t"))
need_t = {"id", "en", "lang", "zh", "level", "status", "basis", "t_first", "source"}
check(len(terms) == TERM_COUNT and need_t <= set(terms[0]), "terms 36 条且列齐全")
check(len({r["id"] for r in terms}) == len(terms) and [r["id"] for r in terms] == ["VL13-%02d" % i for i in range(1, TERM_COUNT + 1)], "terms ID 唯一且连续")
check(all(re.fullmatch(r"\d\d:\d\d:\d\d", r["t_first"]) and sec(r["t_first"]) <= DURATION for r in terms), "terms t_first 合法且在片长内")
check(all(r["source"] in ("本条登记", "01_corpus_zh/数语规范/TERMS.tsv") for r in terms), "terms source 口径声明")
glob = {r["术语ID"]: r for r in csv.DictReader(open(os.path.join(REPO, "01_corpus_zh", "数语规范", "TERMS.tsv"), encoding="utf-8"), delimiter="\t")}
lib = [r for r in terms if r["source"] == "01_corpus_zh/数语规范/TERMS.tsv"]
new = [r for r in terms if r["source"] == "本条登记"]
check(len(lib) == 17 and len(new) == 19, "已有术语 17 条，新词 19 条")
lib_ok = True
for r in lib:
    m = re.search(r"T\d{4}", r["basis"])
    if not m or m.group(0) not in glob:
        lib_ok = False
        print("  missing TERM", r["id"])
        continue
    g = glob[m.group(0)]
    if norm(g["中文"]) != norm(r["zh"]) or g["等级"] != r["level"]:
        lib_ok = False
        print("  mismatch", r["id"], g["中文"], r["zh"], g["等级"], r["level"])
check(lib_ok, "库内引用 TERM 号存在、中文名（忽略排版空格）与等级一致")
check(all(r["status"] == "新词待裁定" and "库内无" in r["basis"] for r in new), "新词仅本条登记为待裁定")
check(all(r["status"] == "confirmed" and r["basis"].startswith("库内 T") for r in lib), "已有术语仅引用不改全局状态")
check(all(r["lang"] == "en" for r in terms), "terms lang 列一致")

# main.tex anchors and structure
tex = read(TEX)
anchors = re.findall(r"\\tv\{(\d\d):(\d\d):(\d\d)\}", tex)
check(len(anchors) >= 150, "main.tex 讲者观点时间锚点不少于 150 个 (%d)" % len(anchors))
secs = [int(h) * 3600 + int(m) * 60 + int(s) for h, m, s in anchors]
check(all(t <= DURATION for t in secs), "main.tex 全部 \\tv 时间戳在片长内")
check(len(set(secs)) >= 80, "main.tex 时间锚点覆盖多个可定位时刻 (%d 去重)" % len(set(secs)))
check(all(not re.search(r"\\tv\{[^0-9]", line) for line in tex.splitlines() if "\\verb|" not in line), "main.tex 无占位 \\tv 或缺字")
check(all(s in tex for s in ["\\section*{0\\quad 元数据摘要}", "\\section{导读}", "\\section{论证线", "整理者按", "\\section{讲者留下的伏笔", "\\section{术语与记号简表}", "\\section{时间轴", "\\section{方法与可信度", "\\begin{thebibliography}"]), "main.tex 八个规定板块齐全")
check(len(re.findall(r"\\subsection\{", tex)) == 8, "main.tex 八个主题小节")
check(tex.count("本节要回答的问题") >= 8 and tex.count("\\zm{") >= 2 and "整理者按：" in tex, "各主题小节有设问，整理者补充可区分")
check("TODO" not in tex and "待补" not in tex and "01:13?" not in tex and not re.search(r"\]\(\.\./", tex), "main.tex 无占位/Markdown 链接残留")

# publication and isolation
src_files = []
for d, _, fs in os.walk(os.path.join(ROOT, "source")):
    src_files += [os.path.relpath(os.path.join(d, f), ROOT).replace("\\", "/") for f in fs]
check(set(src_files) == {"source/timeline.jsonl", "source/terms.tsv"}, "source/ 只发布时间轴与术语；无 ASR/逐字稿")
check(os.path.isfile(os.path.join(ROOT, ".gitignore")) and "_local/" in read(os.path.join(ROOT, ".gitignore")), ".gitignore 排除 _local/")
try:
    rel_repo = os.path.relpath(ROOT, REPO).replace("\\", "/")
    tracked = subprocess.run(["git", "-C", REPO, "ls-files", rel_repo + "/_local"], capture_output=True, text=True).stdout.strip()
    ignored = subprocess.run(["git", "-C", REPO, "check-ignore", "-q", rel_repo + "/_local/asr/l1.json"]).returncode == 0
except Exception:
    tracked, ignored = "", False
check(tracked == "" and ignored, "_local 未被 git 跟踪且命中忽略")
for f in ["README.md", ".gitignore", "notes/main.tex", "notes/VLN-013_讲义导读_v1.pdf",
          "source/timeline.jsonl", "source/terms.tsv", "tools/README.md", "tools/paths.py",
          "tools/probe.py", "tools/grab.py", "tools/asr.py", "tools/transcript.py", "tools/verify_delivery.py"]:
    check(os.path.isfile(os.path.join(ROOT, f)), "存在 " + f)
tool_text = "\n".join(read(os.path.join(ROOT, "tools", f)) for f in os.listdir(os.path.join(ROOT, "tools")) if f.endswith((".py", ".md")) and f != "verify_delivery.py")
check("D:\\" not in tool_text and "C:\\Users" not in tool_text and "D:/" not in tool_text, "tools 无本机绝对路径")

# PDF and compile evidence
check(os.path.isfile(PDF) and open(PDF, "rb").read(5) == b"%PDF-", "PDF 头合法")
try:
    info = subprocess.run(["pdfinfo", PDF], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
except Exception:
    pages = -1
check(pages == PAGES, "PDF 页数 %s == %d" % (pages, PAGES))
check(os.path.getmtime(PDF) + 2 >= os.path.getmtime(TEX), "PDF 不早于 main.tex（已重编译）")
try:
    log = read(LOG)
    check("Output written on VLN-013_讲义导读_v1.pdf (%d pages)." % PAGES in log and not re.search(r"^!", log, re.M), "XeLaTeX 日志 11 页且 0 error")
    check(not re.search(r"Overfull \\hbox|Missing character|undefined references|Reference `.*?' on page", log), "XeLaTeX 无 Overfull/缺字/未定义引用")
except Exception:
    check(False, "可读 XeLaTeX 日志")

print("\nRESULT: %s (%d passed, %d failed)" % ("PASS" if not failed else "FAIL", passed, len(failed)))
sys.exit(0 if not failed else 1)
