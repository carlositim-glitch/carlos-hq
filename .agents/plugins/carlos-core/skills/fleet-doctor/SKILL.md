---
name: fleet-doctor
description: >-
  Ejecuta diagnóstico de salud y paridad en cualquier nodo Windows de la flota Tailscale
  (plugins globales, rutas C:\Workspaces, estado Git y conectividad Tailscale).
---

# SK-01: Fleet Doctor (`v1.0.0` — `STABLE`)

## Contrato
- **Entradas:** Ninguna (detecta automáticamente `COMPUTERNAME`, `~/.gemini/config/plugins` y `C:\Workspaces`).
- **Salidas:** Reporte estructurado en consola con estado `OK` / `WARN` / `FAIL`.
- **Invocación:** `powershell -NoProfile -ExecutionPolicy Bypass -File C:\Workspaces\carlos-hq\scripts\agy_doctor.ps1`
- **Verificación:** `pytest C:\Workspaces\carlos-hq\tests\test_control_plane.py -q`
