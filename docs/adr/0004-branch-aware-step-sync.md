# ADR-0004: Sincronización Branch-Aware (`github-step-sync` v2) y Gates de CI

- **Fecha:** 2026-12-22
- **Estado:** Aceptado

## Contexto
El push directo a `main` en cada edición puede introducir código roto en `URO` (producción). Al mismo tiempo, trabajar en múltiples PCs requiere respaldo continuo en GitHub.

## Decisión
- En ramas `feat/*` y `fix/*`: auto-push continuo hacia `origin HEAD` en cada paso.
- En `main`: todo merge o push de código pasa por `scripts/sync_gate.py` (escaneo de secretos/archivos prohibidos) y CI de GitHub Actions (`test_control_plane.py` + `build_state.py` sin drift).
