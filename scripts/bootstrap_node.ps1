# [MOD: 2026-12-22 11:40] Bootstrap idempotente de nodo Windows
$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path "C:\Workspaces" | Out-Null
$srcPlugin = "C:\Workspaces\carlos-hq\.agents\plugins\carlos-core"
$dstPlugin = Join-Path $env:USERPROFILE ".gemini\config\plugins\carlos-core"
if (Test-Path $dstPlugin) { Remove-Item -Recurse -Force $dstPlugin }
Copy-Item -Recurse -Force $srcPlugin $dstPlugin
Write-Output "[OK] Plugin carlos-core instalado en $dstPlugin"
& "C:\Workspaces\carlos-hq\scripts\agy_doctor.ps1"
