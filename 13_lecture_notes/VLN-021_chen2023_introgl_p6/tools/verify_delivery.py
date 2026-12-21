# -*- coding: utf-8 -*-
"""VLN-021 交付自检（只读仓内产物；不发布 _local 内容）。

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
NAME = "VLN-021_讲义导读_v1"
PDF = os.path.join(ROOT, "notes", NAME + ".pdf")
TEX = os.path.join(ROOT, "notes", "main.tex")
LOG = os.path.join(ROOT, "notes", NAME + ".log")
DURATION, PAGES, TL_COUNT, TERM_COUNT, LIB_COUNT, NEW_COUNT = 5712, 12, 24, 36, 20, 16
ANCHOR_COUNT, UNIQUE_ANCHOR_COUNT = 405, 301
passed, failed = 0, []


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
fields = ["id", "题名", "讲者/机构", "场合", "日期", "来源", "时长", "讲义规模", "语言",
          "提取日期", "工具链", "质量等级", "权利", "复核"]
check(all(("`%s`" % f) in readme for f in fields), "README 元数据卡 14 字段")
check("VLN-021" in readme and "B（可用待校）" in readme and "不出逐字稿" in readme,
      "README 编号/等级/权利口径")
check("01:35:12" in readme and "5,712.20" in readme and "12 页" in readme,
      "README 时长/页数口径")
check("2023-10-24" in readme and "Lecture 7" in readme and "上传第 6 条" in readme,
      "README 讲次与上传序号区分")
check("V20" in readme and "104.92" in readme and "200.12" in readme and "顺延" in readme,
      "README 记录第二单元实测超时顺延")
check("13 A confirmed" in readme and "16 条" in readme,
      "README 术语库内引用与新词计数口径")

# timeline
tl = [json.loads(x) for x in read(os.path.join(ROOT, "source", "timeline.jsonl")).splitlines() if x.strip()]
need = {"seq", "t0", "t1", "t0_str", "t1_str", "kind", "title", "gist", "cite"}
check(len(tl) == TL_COUNT and all(need <= set(r) for r in tl), "timeline 24 行且字段齐全")
check([r["seq"] for r in tl] == list(range(1, TL_COUNT + 1)), "timeline seq 1..24 有序")
check(all(r["t0"] == (tl[i - 1]["t1"] if i else 0) for i, r in enumerate(tl)),
      "timeline 整数秒首尾相接自 0")
check(tl[-1]["t1"] == DURATION and all(r["t1"] > r["t0"] for r in tl),
      "timeline 止于 5712 s 且无空段")
check(all(r["t0_str"] == hms(r["t0"]) and r["t1_str"] == hms(r["t1"]) for r in tl),
      "timeline t0_str/t1_str 与整数一致")
bad = []
for r in tl:
    cs = r["cite"].removeprefix("t=")
    if not re.fullmatch(r"\d\d:\d\d:\d\d", cs) or not (r["t0"] <= sec(cs) <= r["t1"]):
        bad.append((r["seq"], r["cite"]))
check(not bad, "timeline 每条 cite 为 hh:mm:ss 且落在本段")
check(all(len(r["gist"]) >= 40 and len(r["title"]) >= 3 for r in tl),
      "timeline title/gist 非占位")
check(any(r["kind"] == "qa" for r in tl) and any(r["kind"] == "intro" for r in tl)
      and any(r["kind"] == "break" for r in tl),
      "时间轴含开场、问答、短休")
check(sum(r["t1"] - r["t0"] for r in tl) == DURATION, "时间轴覆盖 0–5712 无重叠")

# terms
terms = list(csv.DictReader(open(os.path.join(ROOT, "source", "terms.tsv"), encoding="utf-8"), delimiter="\t"))
need_t = {"id", "en", "lang", "zh", "level", "status", "basis", "t_first", "source"}
check(len(terms) == TERM_COUNT and need_t <= set(terms[0]), "terms 36 条且列齐全")
check(len({r["id"] for r in terms}) == len(terms)
      and [r["id"] for r in terms] == ["VL21-%02d" % i for i in range(1, TERM_COUNT + 1)],
      "terms ID 唯一且连续")
check(all(re.fullmatch(r"\d\d:\d\d:\d\d", r["t_first"]) and sec(r["t_first"]) <= DURATION for r in terms),
      "terms t_first 合法且在片长内")
check(all(r["source"] in ("本条登记", "01_corpus_zh/数语规范/TERMS.tsv") for r in terms),
      "terms source 口径声明")
glob = {}
for g in csv.DictReader(open(os.path.join(REPO, "01_corpus_zh", "数语规范", "TERMS.tsv"), encoding="utf-8"),
                        delimiter="\t"):
    glob.setdefault(g["术语ID"], g)
lib = [r for r in terms if r["source"] == "01_corpus_zh/数语规范/TERMS.tsv"]
new = [r for r in terms if r["source"] == "本条登记"]
check(len(lib) == LIB_COUNT and len(new) == NEW_COUNT, "已有术语 20 条，新词 16 条")
lib_ok = True
for r in lib:
    m = re.search(r"T\d{4}", r["basis"])
    if not m or m.group(0) not in glob:
        lib_ok = False
        print("  missing TERM", r["id"])
        continue
    g = glob[m.group(0)]
    if norm(g["中文"]) != norm(r["zh"]) or g["等级"] != r["level"] or g["状态"] != r["status"]:
        lib_ok = False
        print("  mismatch", r["id"], g["中文"], r["zh"], g["等级"], r["level"], g["状态"], r["status"])
check(lib_ok, "库内引用 TERM 号存在，中文名、等级、状态与全局行一致（含 frozen/candidate 照录）")
glob_pairs = {(norm(g["外文"]).lower(), norm(g["中文"]).lower()) for g in glob.values()}
new_ok = all(r["status"] == "新词待裁定" and "库内无" in r["basis"]
             and (norm(r["en"]).lower(), norm(r["zh"]).lower()) not in glob_pairs for r in new)
check(new_ok, "新词仅本条登记为待裁定、库内无同外文/中文重名配对")
check(all(len(r["basis"]) >= 8 for r in terms) and all(r["lang"] == "en" for r in terms),
      "terms lang/依据非空")

# tex
tex = read(TEX)
anchors = re.findall(r"\\tv\{(\d\d):(\d\d):(\d\d)\}", tex)
check(len(anchors) == ANCHOR_COUNT, "main.tex 讲者观点时间锚点 %d 个" % ANCHOR_COUNT)
secs = [int(h) * 3600 + int(m) * 60 + int(s) for h, m, s in anchors]
check(max(secs) <= DURATION and len(set(secs)) == UNIQUE_ANCHOR_COUNT,
      "main.tex 全部锚点在片长内且覆盖 %d 个不同时刻" % UNIQUE_ANCHOR_COUNT)
check("**" not in tex and all(not re.search(r"\\tv\{[^0-9]", line) for line in tex.splitlines()),
      "main.tex 无 Markdown 粗体残留或坏 \\tv")
for s in ["\\section*{0\\quad 元数据摘要}", "\\section{导读}", "\\section{论证线：十步看懂本讲}", "\\section{主题小节}",
          "\\section{讲者留下的伏笔、问答与方法警戒}", "\\section{术语与记号简表}", "\\section{时间轴}",
          "\\section{方法与可信度}", "\\begin{thebibliography}"]:
    check(s in tex, "main.tex 规定板块存在: " + s[:34])
check(len(re.findall(r"\\subsection\{", tex)) == 8, "main.tex 八个主题小节")
check(tex.count("本节要回答的问题") >= 8 and tex.count("\\zm{") >= 2,
      "各主题小节有设问，整理者补充可区分")
check("TODO" not in tex and "待补" not in tex and "01:13?" not in tex, "main.tex 无占位残留")
check("2025-08-08" in tex and "\\S4.1--4.6" in tex, "讲义版本与只读核对范围写明")
check("\\Spr_d^E:=\\pi_!" in tex and "(\\Spr_d^E)^{S_d}" in tex and "\\triv" in tex,
      "main.tex 含 Springer–Laumon 层与平凡同型分量定义")
check("01:24:29" in tex and "01:32:46" in tex and "01:34:44" in tex,
      "main.tex 标出只讲定义、取平凡表示、下次计算纤维的关键时刻")

# isolation
src_files = []
for d, _, fs in os.walk(os.path.join(ROOT, "source")):
    src_files += [os.path.relpath(os.path.join(d, f), ROOT).replace("\\", "/") for f in fs]
check(set(src_files) == {"source/timeline.jsonl", "source/terms.tsv"},
      "source/ 只发布时间轴与术语；无 ASR/逐字稿")
check(os.path.isfile(os.path.join(ROOT, ".gitignore")) and "_local/" in read(os.path.join(ROOT, ".gitignore")),
      ".gitignore 排除 _local/")
try:
    rel_repo = os.path.relpath(ROOT, REPO).replace("\\", "/")
    tracked = subprocess.run(["git", "-C", REPO, "ls-files", rel_repo + "/_local"],
                             capture_output=True, text=True).stdout.strip()
    ignored = subprocess.run(["git", "-C", REPO, "check-ignore", "-q", rel_repo + "/_local/asr/l1.json"]).returncode == 0
except Exception:
    tracked, ignored = "", False
check(tracked == "" and ignored, "_local 未被 git 跟踪且命中忽略")
for f in ["README.md", ".gitignore", "notes/main.tex", "notes/" + NAME + ".pdf",
          "source/timeline.jsonl", "source/terms.tsv", "tools/README.md", "tools/paths.py",
          "tools/fetch.py", "tools/probe.py", "tools/grab.py", "tools/asr.py", "tools/transcript.py",
          "tools/verify_delivery.py"]:
    check(os.path.isfile(os.path.join(ROOT, f)), "存在 " + f)
tool_text = "\n".join(read(os.path.join(ROOT, "tools", f)) for f in os.listdir(os.path.join(ROOT, "tools"))
                      if f.endswith((".py", ".md")) and f != "verify_delivery.py")
check("D:\\" not in tool_text and "C:\\Users" not in tool_text and "D:/" not in tool_text,
      "tools 无本机绝对路径")

# pdf / log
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
    check(("Output written on %s.pdf (%d pages)." % (NAME, PAGES)) in log
          and not re.search(r"^!", log, re.M), "XeLaTeX 日志 12 页且 0 error")
    check(not re.search(r"Overfull \\hbox|Missing character|undefined references|Reference `.*?' on page", log),
          "XeLaTeX 无 Overfull/缺字/未定义引用")
except Exception:
    check(False, "可读 XeLaTeX 日志")
print("\nRESULT: %s (%d passed, %d failed)" % ("PASS" if not failed else "FAIL", passed, len(failed)))
sys.exit(0 if not failed else 1)
