# build.ps1 —— SY08-04《算术几何》一键编译
# 用法： powershell -ExecutionPolicy Bypass -File build.ps1
#        powershell -ExecutionPolicy Bypass -File build.ps1 -Clean   # 先清产物
param([switch]$Clean)

$ErrorActionPreference = "Stop"
$here = $PSScriptRoot
$src  = Join-Path (Split-Path $here -Parent) "源码"
$out  = Join-Path $src "_build"

# 1. 找 latexmk / xelatex
$binCands = @(
  "$env:LOCALAPPDATA\Programs\MiKTeX\miktex\bin\x64",
  "C:\texlive\2026\bin\windows",
  "C:\texlive\2025\bin\windows"
)
$bin = $null
foreach ($c in $binCands) { if (Test-Path (Join-Path $c "latexmk.exe")) { $bin = $c; break } }
if (-not $bin) {
  $cmd = Get-Command latexmk -ErrorAction SilentlyContinue
  if ($cmd) { $bin = Split-Path $cmd.Source -Parent }
}
if (-not $bin) { Write-Host "FATAL: latexmk not found (需要 MiKTeX 或 TeX Live)"; exit 1 }
$env:PATH = "$bin;$env:PATH"

if ($Clean -and (Test-Path $out)) { Remove-Item $out -Recurse -Force }

# 2. 三遍编译（目录/交叉引用）
Push-Location $src
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=_build main.tex
$code = $LASTEXITCODE
Pop-Location

# 3. 结果
$pdf = Join-Path $out "main.pdf"
if ($code -ne 0 -or -not (Test-Path $pdf)) { Write-Host "BUILD FAILED (exit=$code)"; exit 1 }
$size = (Get-Item $pdf).Length
Write-Host ("PDF ok  {0}  {1:N0} bytes" -f $pdf, $size)

# 4. 日志要点
$log = Join-Path $out "main.log"
if (Test-Path $log) {
  $t = Get-Content $log -Raw -Encoding UTF8
  $err  = ([regex]::Matches($t, "(?m)^! ")).Count
  $miss = ([regex]::Matches($t, "Missing character")).Count
  $over = ([regex]::Matches($t, "Overfull \\hbox")).Count
  Write-Host ("LOG  fatal={0}  missingchar={1}  overfull={2}" -f $err, $miss, $over)
  if ($err -eq 0 -and $miss -eq 0) { Write-Host "BUILD OK" } else { Write-Host "BUILD HAS ERRORS" }
}
