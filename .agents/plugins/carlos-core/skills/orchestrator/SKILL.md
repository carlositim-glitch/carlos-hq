---
name: orchestrator
description: >-
  Orquestador y Arquitecto central del ecosistema carlos-hq. Úsalo para planificar bloques de trabajo,
  auditar el estado global (STATE.md), evitar duplicación de skills STABLE y delegar tareas atómicas
  a subagentes nativos o nodos Tailscale (URO, SIMBAIO, simba).
---

# SK-00: Orquestador y Arquitecto (`v1.0.0` — `STABLE`)

## Contrato
- **Propósito:** Mantener la coherencia arquitectónica entre `carlos-hq` y los repos de dominio sin escribir código de producción ad-hoc antes de validar contratos.
- **Lectura obligatoria inicial:** `C:\Workspaces\carlos-hq\STATE.md`, `ARCHITECTURE.md` y `skills/INDEX.md`.
- **Protección de Skills:** Reutilizar cualquier skill `STABLE` vía su `SKILL.md`. Prohibido reescribirlo sin autorización explícita (`AGY_UNLOCK_SKILL`).
- **Delegación:**
  - En el mismo PC: usar `invoke_subagent` (con `Workspace: "share"` para ediciones aisladas) o `run_workflow`.
  - Entre PCs distintos (`simba` ↔ `SIMBAIO` ↔ `URO`): crear un lease en `state/leases/<nodo>-<tarea>.json` y regenerar `STATE.md` con `python C:\Workspaces\carlos-hq\scripts\build_state.py`.
- **Verificación de cierre:** `pytest C:\Workspaces\carlos-hq\tests\test_control_plane.py -q`
