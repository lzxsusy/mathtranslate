#!/usr/bin/env bash
# 编译《贝蒂几何朗兰兹纲领》中文译本
# 需 TeX Live/MiKTeX：xelatex + ctex + Fandol 字体（发行版自带，无需 Noto CJK）
set -euo pipefail
cd "$(dirname "$0")"
for pass in 1 2 3; do
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error 中文译本.tex
done
echo "已生成 中文译本.pdf"
