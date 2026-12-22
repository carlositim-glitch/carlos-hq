# ADR-0002: Control Plane Federado (`carlos-hq`) en lugar de Monorepo Monolítico

- **Fecha:** 2026-12-22
- **Estado:** Aceptado

## Contexto
Los proyectos abarcan stacks heterogéneos (Firebase/Cloudflare en `cocolab`, PyTorch/LoRA/HA en `multitest`, CE3X/Catastro en `cex`, hardware en `pastillero`). Un monorepo único aumentaría el *blast radius* y complicaría los despliegues.

## Decisión
Crear un repositorio ligero dedicado **`carlos-hq`** como Control Plane para gobernanza, ADRs, manifiestos, `STATE.md` autogenerado y el plugin nativo `carlos-core`, manteniendo desacoplados los repositorios de dominio.

## Consecuencias
- Cero acoplamiento entre despliegues de Firebase, CEX y `IO_v7`.
- Un único punto de sincronización rápida (`< 5 MB`) para cualquier nodo nuevo.
