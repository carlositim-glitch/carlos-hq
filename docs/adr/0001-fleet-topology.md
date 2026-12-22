# ADR-0001: Topología de Flota Tailscale y Rol de Nodos

- **Fecha:** 2026-12-22
- **Estado:** Aceptado

## Contexto
El ecosistema opera en múltiples equipos Windows conectados por Tailscale (`URO`, `SIMBAIO`, `DESKTOP-4780UM1`, `cecopal`). Existía ambigüedad sobre la identidad de `simba` y deriva de configuración entre equipos.

## Decisión
- **`simba`** se registra oficialmente como alias de **`DESKTOP-4780UM1`** (`100.89.117.109`).
- **`URO`** (`100.107.237.51`) es el único nodo de producción 24/7 para daemons permanentes.
- **`SIMBAIO`** (`100.68.91.95`) es la estación de desarrollo pesado/GPU.

## Consecuencias
Todos los scripts de flota (`agy_doctor.ps1`, `bootstrap_node.ps1`) y `registry/nodes.json` usan estos identificadores canónicos.
