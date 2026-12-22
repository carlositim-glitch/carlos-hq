---
name: ha-domotica-ops
description: >-
  Protocolo verificado para auditar, validar y desplegar automatizaciones YAML, dashboards
  y flujos Node-RED en Home Assistant (100.89.49.124) manteniendo autonomía offline local.
---

# SK-05: Home Assistant Domótica Ops (`v1.0.0` — `STABLE`)

## Contrato
- **Nodo destino:** `homeassistant-1` (`100.89.49.124`, Linux) y manifiestos en `C:\Workspaces\multitest`.
- **Principio offline-first:** Priorizar siempre integraciones locales (Zigbee/ZHA, WiFi LAN) frente a nubes externas para garantizar operación ante caída de fibra.
- **Flujo seguro:**
  1. Editar YAML/JSON en `C:\Workspaces\multitest` y validar sintaxis antes de desplegar.
  2. Nunca subir `test_token.txt`, `.env` ni capturas temporales (`*.jpg`) al repositorio Git.
  3. Verificar entidades vivas y recargar automatizaciones tras despliegue.
- **Verificación:** `python C:\Workspaces\carlos-hq\tests\test_control_plane.py -v`
