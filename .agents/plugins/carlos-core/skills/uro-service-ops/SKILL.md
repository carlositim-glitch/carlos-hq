---
name: uro-service-ops
description: >-
  Protocolo operativo seguro para desplegar cambios y gestionar daemons permanentes en URO
  (SERVIDOR-ATALAY, 100.107.237.51): bot.py, cocolab_api.py, IO_v7 y espejo HA-IO.
---

# SK-03: URO Service Ops (`v1.0.0` — `STABLE`)

## Contrato
- **Nodo destino:** `Carlos@100.107.237.51` (`SERVIDOR-ATALAY`).
- **Rutas canónicas:** `C:\Workspaces\multitest` (`Documents\HA-IO`) y producción `C:\URO\apps\`.
- **Invariante crítica:** Los daemons con long-polling (`bot.py`) solo corren en `URO` para evitar `409 Conflict` en Telegram.
- **Despliegue seguro:**
  1. Asegurar commit limpio y tests verdes en `origin/main`.
  2. Ejecutar `git pull --rebase origin main` en `URO`.
  3. Recargar solo el servicio afectado y verificar salud con `agy_doctor.ps1`.
- **Verificación:** `python C:\Workspaces\carlos-hq\tests\test_control_plane.py -v`
