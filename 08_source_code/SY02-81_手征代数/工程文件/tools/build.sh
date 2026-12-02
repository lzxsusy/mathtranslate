#!/bin/bash
# 全书编译：3 遍 xelatex，输出 build.log 与 error 摘要
set -o pipefail
ROOT="/c/Users/admin/Desktop/数译发布/gitee_shuyi/08_source_code/SY02-81_手征代数"
SRC="$ROOT/源码"
cd "$SRC" || exit 1
XE="/c/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe"
for i in 1 2 3; do
  "$XE" -interaction=nonstopmode -halt-on-error main.tex > /tmp/bd_pass$i.log 2>&1
  code=$?
  echo "== pass $i exit=$code =="
  if [ $code -ne 0 ]; then
    grep -n -m 40 -E '^!|^l\.[0-9]+|Error|Undefined control|Missing|Runaway' /tmp/bd_pass$i.log | head -60
    grep -n -B2 -A6 '^!' /tmp/bd_pass$i.log | head -80
    exit $code
  fi
done
grep -c 'Overfull' main.log
pdfinfo main.pdf 2>/dev/null | grep -E 'Pages|File size'
