#!/usr/bin/env bash
# 单块编译自检：bash tools/check_chunk.sh c05
# 产出 /tmp/sy02-180_chk/<id>/chk.pdf 与 chk.log；退出码非 0 表示有 LaTeX 错误。
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ID="${1:?usage: check_chunk.sh cNN}"
T="/tmp/sy02-180_chk/$ID"
rm -rf "$T"; mkdir -p "$T"
python - "$ROOT" "$T" "$ID" <<'PY'
import sys, os, re
root, t, cid = sys.argv[1], sys.argv[2], sys.argv[3]
main = open(os.path.join(root, "源码/main.tex"), encoding="utf-8").read()
pre = main.split("\n\\begin{document}")[0]
chunk = open(os.path.join(root, "源码/chunks", cid + ".tex"), encoding="utf-8").read()
open(os.path.join(t, "chunk.tex"), "w", encoding="utf-8").write(chunk)
open(os.path.join(t, "chk.tex"), "w", encoding="utf-8").write(
    pre + "\\begin{document}\n\\input{chunk}\n\\end{document}\n")
PY
cd "$T"
xelatex -interaction=nonstopmode -halt-on-error chk.tex > chk.log 2>&1
rc=$?
errs=$(grep -c '^!' chk.log || true)
echo "chunk=$ID exit=$rc latex_errors=$errs pages=$(pdfinfo chk.pdf 2>/dev/null | awk '/Pages/{print $2}')"
grep -n '^!' chk.log | head -8
exit $rc
