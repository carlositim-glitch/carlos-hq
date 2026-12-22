# 🏛️ Arquitectura Global del Ecosistema (`carlos-hq`)

> **Rol:** Control Plane Federado (Fuente Única de Verdad) para todos los proyectos, agentes, skills y nodos Tailscale de Carlos (`carlositim-glitch`).

## 1. Topología de Flota (Tailscale)

| Nodo | Hostname Windows | IP Tailscale | Rol Canónico | Servicios Permanentes |
| :--- | :--- | :--- | :--- | :--- |
| **`URO`** | `URO` | `100.107.237.51` | **Servidor Principal (Producción 24/7)** | `bot.py` (`@Atalaya_casa_bot`), `cocolab_api.py`, motores `IO_v7` |
| **`SIMBAIO`** | `SimbaIo` | `100.68.91.95` | **Estación GPU / Dev Pesado** | Desarrollo local, 3D/IA, pruebas |
| **`simba`** | `DESKTOP-4780UM1` | `100.89.117.109` | **Estación Dev / Arquitectura** | Planificación, desarrollo, auditoría |
| **`cecopal`** | `cecopal` | `100.83.51.13` | **Nodo Secundario** | Desarrollo / consulta |
| **`homeassistant-1`** | `homeassistant` | `100.89.49.124` | **Domótica (Linux)** | Home Assistant OS |

## 2. Convención de Rutas Canónicas (ADR-0003)

Todos los equipos Windows exponen los repositorios bajo **`C:\Workspaces\<repo>`**:
- `C:\Workspaces\carlos-hq` — Este Control Plane (gobernanza, ADRs, `STATE.md`, plugin `carlos-core`).
- `C:\Workspaces\multitest` — `IO_v7/`, `atalaya_casa_bot/`, `casa_inteligente/`.
- `C:\Workspaces\cocolab` — CocoLab 3D (`cocolab-3d.web.app`, Firebase + Cloudflare Worker).
- `C:\Workspaces\cex` — Agente Certificador Energético CE3X v2.3 / Catastro / Subastas.
- `C:\Workspaces\pastillero` — Pastillero inteligente.
- `C:\Workspaces\botcetra` — BotCetra.

## 3. Reglas de Ingeniería (Enforcement Mecánico)

1. **`STATE.md` e `INDEX.md` nunca se editan a mano:** Se compilan automáticamente ejecutando `python scripts/build_state.py` a partir de `registry/*.json`, `state/leases/*.json` y los `manifest.json` de cada skill.
2. **Protección de Skills `STABLE`:** El hook `PreToolUse` (`scripts/lock_guard.py`) bloquea cualquier edición sobre rutas protegidas de un skill `STABLE` salvo desbloqueo explícito (`AGY_UNLOCK_SKILL=<ID>`).
3. **Unicidad de Daemons en `URO`:** Ningún daemon con estado o long-polling (Telegram bot, APIs permanentes) se deja corriendo fuera de `URO`.
4. **ADRs Inmutables:** Toda decisión arquitectónica se registra en `docs/adr/NNNN-titulo.md`.
