---
name: cex-ce3x-pipeline
description: >-
  Flujo verificado para Certificación Energética de Edificios (CE3X v2.3, España/Canarias),
  consulta Catastro REST y acotación de huecos/fachadas apoyándose en inmo-vision-core.
  Usar ante cualquier tarea en C:\Workspaces\cex o generación de certificados energéticos.
---

# SK-04: CEX / CE3X v2.3 Pipeline (`v1.0.0` — `STABLE`)

## Contrato
- **Repo canónico:** `C:\Workspaces\cex` (`carlositim-glitch/agente-certificado-energetico-subasta`).
- **Dependencia de visión:** Reutilizar el skill `facade-vision-expert` (`inmo-vision-core`) para fotogrametría de fachadas, detección de vanos y protecciones solares.
- **Entradas:** Referencia catastral (20 caracteres), fotografías de fachada/oblicuas y zona climática.
- **Salidas:** Datos catastrales validados, tabla de huecos acotados y archivo `.cex` verificable en CE3X v2.3.
- **Verificación:** `python C:\Workspaces\carlos-hq\tests\test_control_plane.py -v`
