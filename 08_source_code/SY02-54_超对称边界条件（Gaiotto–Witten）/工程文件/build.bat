@echo off
chcp 65001 >nul
cd /d "%~dp0..\源码"
echo === pass 1 ===
xelatex -interaction=nonstopmode -halt-on-error main.tex > build1.log 2>&1
if errorlevel 1 goto fail
echo === pass 2 ===
xelatex -interaction=nonstopmode -halt-on-error main.tex > build2.log 2>&1
if errorlevel 1 goto fail
echo === pass 3 ===
xelatex -interaction=nonstopmode -halt-on-error main.tex > build3.log 2>&1
if errorlevel 1 goto fail
echo === warnings ===
findstr /C:"Overfull" /C:"Underfull" /C:"Missing character" /C:"Undefined control" main.log
echo === done ===
dir main.pdf | findstr main.pdf
goto :eof

:fail
echo === FAILED: see build3.log ===
findstr /N /C:"!" /C:"Error" main.log
exit /b 1
