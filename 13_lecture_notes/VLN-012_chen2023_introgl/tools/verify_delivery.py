"""VLN-012 交付自检（只读；不发布任何 _local 内容）。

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
REL = os.path.basename(ROOT)
REPO = os.path.abspath(os.path.join(ROOT, "..", ".."))
PDF = os.path.join(ROOT, "notes", "VLN-012_讲义导读_v1.pdf")
TEX = os.path.join(ROOT, "notes", "main.tex")
DURATION = 4600
PAGES = 8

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


readme = read(os.path.join(ROOT, "README.md"))
fields = ["id", "题名", "讲者/机构", "场合", "日期", "来源", "时长", "讲义规模",
          "语言", "提取日期", "工具链", "质量等级", "权利", "复核"]
check(all(("`%s`" % f) in readme for f in fields), "README 元数据卡 14 字段")
check("VLN-012" in readme and "B（可用待校）" in readme and "不出逐字稿" in readme,
      "README 编号/等级/权利口径")

# timeline
tl = [json.loads(x) for x in read(os.path.join(ROOT, "source", "timeline.jsonl")).splitlines() if x.strip()]
need = {"seq", "t0", "t1", "t0_str", "t1_str", "kind", "title", "gist", "cite"}
check(len(tl) == 15 and all(need <= set(r) for r in tl), "timeline 15 行且字段齐全")
check(all(r["t0"] == tl[i - 1]["t1"] if i else r["t0"] == 0 for i, r in enumerate(tl)), "timeline 整数秒首尾相接自 0")
check(tl[-1]["t1"] == DURATION and all(r["t1"] > r["t0"] for r in tl), "timeline 止于 4600 s 且无空段")
check(all(r["t0_str"] == hms(r["t0"]) and r["t1_str"] == hms(r["t1"]) for r in tl), "timeline t0_str/t1_str 与整数一致")
cites_ok = True
for r in tl:
    cs = r["cite"].removeprefix("t=")
    if not re.fullmatch(r"\d\d:\d\d:\d\d", cs) or not (r["t0"] <= sec(cs) <= r["t1"]):
        cites_ok = False
check(cites_ok, "timeline 每条 cite 为 hh:mm:ss 且落在本段")
check(all(len(r["gist"]) >= 20 and len(r["title"]) >= 2 for r in tl), "timeline title/gist 非占位")
check("课间休息" in [r["title"] for r in tl], "时间轴明示课间休息")

# terms
terms = list(csv.DictReader(open(os.path.join(ROOT, "source", "terms.tsv"), encoding="utf-8"), delimiter="\t"))
need_t = {"id", "en", "lang", "zh", "level", "status", "basis", "t_first", "source"}
check(len(terms) == 24 and need_t <= set(terms[0]), "terms 24 条且列齐全")
check(len({r["id"] for r in terms}) == len(terms) and all(re.fullmatch(r"VL12-\d\d", r["id"]) for r in terms), "terms ID 唯一且格式正确")
check(all(re.fullmatch(r"\d\d:\d\d:\d\d", r["t_first"]) and sec(r["t_first"]) <= DURATION for r in terms), "terms t_first 合法且在片长内")
glob = {r["术语ID"]: r for r in csv.DictReader(open(os.path.join(REPO, "01_corpus_zh", "数语规范", "TERMS.tsv"), encoding="utf-8"), delimiter="\t")}
check(all(r["source"] in ("本条登记", "01_corpus_zh/数语规范/TERMS.tsv") for r in terms), "terms source 口径声明")
linked = []
for r in terms:
    m = re.search(r"(T\d{4})", r["basis"])
    if m:
        linked.append((m.group(1), r["en"], r["zh"]))
check(len(linked) >= 12 and all(t in glob for t, _, _ in linked), "库内引用 TERM 号均存在")
norm = lambda s: re.sub(r"\s+", "", s)
check(all(t in glob and norm(glob[t]["中文"]) == norm(zh) for t, _, zh in linked), "库内引用中文名与全局表一致（忽略排版空格）")
new = [r for r in terms if r["status"] == "新词待裁定"]
check(len(new) > 0 and all(r["source"] == "本条登记" and "库内" in r["basis"] for r in new), "新词仅本条登记为待裁定")

# main.tex anchors
tex = read(TEX)
anchors = re.findall(r"\\tv\{(\d\d:\d\d:\d\d)\}", tex)
check(len(anchors) >= 30, "main.tex 讲者观点时间锚点不少于 30 个 (%d)" % len(anchors))
check(all(sec(a) <= DURATION for a in anchors), "main.tex 全部 \\tv 时间戳在片长内")
check(all(s in tex for s in ["\\section*{0\\quad 元数据摘要}", "整理者按", "thebibliography", "质量、权利与已知局限"]), "main.tex 含元数据、整理者按、局限与参考文献")
check("逐字稿全文" not in tex and "TODO" not in tex and "待补" not in tex, "main.tex 无占位/非逐字稿")

# artifacts and isolation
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
for f in ["README.md", ".gitignore", "notes/main.tex", "notes/VLN-012_讲义导读_v1.pdf",
          "source/timeline.jsonl", "source/terms.tsv", "tools/README.md", "tools/paths.py",
          "tools/probe.py", "tools/grab.py", "tools/asr.py", "tools/transcript.py", "tools/verify_delivery.py"]:
    check(os.path.isfile(os.path.join(ROOT, f)), "存在 " + f)
tool_text = "\n".join(read(os.path.join(ROOT, "tools", f)) for f in os.listdir(os.path.join(ROOT, "tools")) if f.endswith((".py", ".md")) and f != "verify_delivery.py")
check("D:\\" not in tool_text and "C:\\Users" not in tool_text, "tools 无本机绝对路径")

check(os.path.isfile(PDF) and open(PDF, "rb").read(5) == b"%PDF-", "PDF 头合法")
try:
    info = subprocess.run(["pdfinfo", PDF], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
except Exception:
    pages = -1
check(pages == PAGES, "PDF 页数 %s == %d" % (pages, PAGES))
check(os.path.getmtime(PDF) + 2 >= os.path.getmtime(TEX), "PDF 不早于 main.tex（已重编译）")
try:
    log = read(os.path.join(ROOT, "notes", "VLN-012_讲义导读_v1.log"))
    check("Output written on VLN-012_讲义导读_v1.pdf (%d pages)." % PAGES in log and not re.search(r"^!", log, re.M), "XeLaTeX 日志 8 页且 0 error")
except Exception:
    check(False, "可读 XeLaTeX 日志")

print("\nRESULT: %s (%d passed, %d failed)" % ("PASS" if not failed else "FAIL", passed, len(failed)))
sys.exit(0 if not failed else 1)
