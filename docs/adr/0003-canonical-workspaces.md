# ADR-0003: Rutas Canónicas de Workspace (`C:\Workspaces\<repo>`)

- **Fecha:** 2026-12-22
- **Estado:** Aceptado

## Contexto
La auditoría detectó rutas divergentes entre equipos (ej. `C:\Hume.es` en `SIMBAIO` vs `C:\Users\Carlos\Documents\Cocolab` en `simba`), rompiendo scripts y referencias cruzadas.

## Decisión
Todos los nodos Windows exponen cada repositorio en **`C:\Workspaces\<repo>`** (usando *Directory Junctions* `mklink /J` durante la transición para compatibilidad retroactiva sin duplicar datos).

## Consecuencias
Los scripts, tests y skills pueden referenciar `C:\Workspaces\<repo>` de forma determinista en cualquier PC.
