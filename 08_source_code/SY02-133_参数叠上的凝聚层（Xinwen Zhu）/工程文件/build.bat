@echo off
cd /d "%~dp0..\源码"
for /l %%i in (1,1,3) do xelatex -interaction=nonstopmode main.tex > nul
echo done
