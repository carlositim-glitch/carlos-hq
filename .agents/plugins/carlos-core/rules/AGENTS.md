# Reglas Maestras del Ecosistema (`carlos-core`)

1. **Fuente Única de Verdad (`carlos-hq`):** Antes de planificar o modificar arquitectura multi-proyecto, consulta `C:\Workspaces\carlos-hq\STATE.md` y `ARCHITECTURE.md`. Nunca edites `STATE.md` ni `skills/INDEX.md` a mano; regenera con `python C:\Workspaces\carlos-hq\scripts\build_state.py`.
2. **Protección de Skills `STABLE`:** Todo skill con `"status": "STABLE"` en su `manifest.json` está protegido mecánicamente por el hook `PreToolUse` (`lock_guard.py`). Reutilízalo según su `SKILL.md`; para cambios *breaking*, crea `v2` o solicita autorización explícita (`AGY_UNLOCK_SKILL=<ID>`).
3. **Rutas Canónicas:** Usa siempre `C:\Workspaces\<repo>` en Windows (`carlos-hq`, `multitest`, `cocolab`, `cex`, `pastillero`).
4. **Unicidad de Daemons en `URO`:** Los servicios permanentes (`bot.py`, `cocolab_api.py`, motores `IO_v7`) corren de forma canónica en `URO`. Si se arrancan en otro PC para depuración, deben detenerse al terminar.
5. **Cero Secretos:** Prohibido subir `.env`, `*.db`, claves privadas, tokens o modelos pesados (`.gguf`, `.safetensors`, `.pt`).
