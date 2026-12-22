---
name: cocolab-deploy-sync
description: >-
  Runbook verificado para desplegar y sincronizar CocoLab 3D (Firebase Hosting, Firestore,
  Cloudflare Worker y puente Telegram en URO). Usar siempre ante cambios en CocoLab o desincronización de pedidos.
---

# SK-02: CocoLab Deploy & Sync (`v1.0.0` — `STABLE`)

## Contrato
- **Repo canónico:** `C:\Workspaces\cocolab` (`carlositim-glitch/cocolab`).
- **Verificación previa:** `python C:\Workspaces\carlos-hq\scripts\sync_gate.py --repo C:\Workspaces\cocolab --check-only`
- **Flujo de despliegue:**
  1. `git pull --rebase origin main` en `C:\Workspaces\cocolab`.
  2. Validar `firestore.rules` y `firebase.json` antes de publicar.
  3. Desplegar con `npx -y firebase-tools@latest deploy --only hosting --non-interactive` cuando aplique.
  4. Verificar sincronización de pedidos con `cocolab_api.py` en `URO` (nunca duplicar daemon fuera de `URO`).
- **Verificación:** `python C:\Workspaces\carlos-hq\tests\test_control_plane.py -v`
