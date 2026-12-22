# [MOD: 2026-12-22 11:40] Diagnóstico rápido de paridad de nodo AGY
$ErrorActionPreference = "SilentlyContinue"
Write-Output "=== AGY FLEET DOCTOR ==="
Write-Output "HOST: $env:COMPUTERNAME | USER: $env:USERNAME"

$requiredPlugins = @("carlos-core", "github-step-sync", "firebase", "inmo-vision-core", "google-antigravity-sdk")
$plugDir = Join-Path $env:USERPROFILE ".gemini\config\plugins"
$installed = if (Test-Path $plugDir) { Get-ChildItem $plugDir -Directory | Select-Object -ExpandProperty Name } else { @() }
$missing = $requiredPlugins | Where-Object { $_ -notin $installed }
if ($missing.Count -eq 0) {
    Write-Output "[OK] Plugins requeridos instalados ($($installed.Count) totales)"
} else {
    Write-Output "[WARN] Plugins faltantes: $($missing -join ', ')"
}

if (Test-Path "C:\Workspaces") {
    $ws = (Get-ChildItem "C:\Workspaces" -Directory | Select-Object -ExpandProperty Name) -join ", "
    Write-Output "[OK] C:\Workspaces existe -> [$ws]"
} else {
    Write-Output "[FAIL] C:\Workspaces no existe"
}

$sshKey = Join-Path $env:USERPROFILE ".ssh\id_ed25519"
Write-Output "$(if (Test-Path $sshKey) { '[OK]' } else { '[WARN]' }) SSH key: $sshKey"
