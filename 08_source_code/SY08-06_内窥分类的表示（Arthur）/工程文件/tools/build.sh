#!/bin/bash
# 编译整本书并汇总关键信息。用法: tools/build.sh [--fresh]
set -u
cd "$(dirname "$0")/../src" || exit 1
LOG=main.log
# 第一遍
xelatex -interaction=nonstopmode -halt-on-error main.tex >/dev/null 2>&1
# 第二遍（目录/交叉引用）
xelatex -interaction=nonstopmode -halt-on-error main.tex >/dev/null 2>&1
rc=$?
echo "== exit: $rc"
if [ -f main.pdf ]; then
  pages=$(pdfinfo main.pdf 2>/dev/null | awk '/^Pages:/{print $2}')
  echo "== pages: $pages"
fi
echo "== errors:"
grep -n "^! " "$LOG" | head -20
echo "== undefined refs/cites:"
grep -c "undefined" "$LOG"
echo "== overfull (>5pt):"
grep -c "Overfull \\\\hbox" "$LOG"
echo "== warnings (top):"
grep -n "LaTeX Warning" "$LOG" | head -10
